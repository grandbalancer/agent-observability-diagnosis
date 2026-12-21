from collections import Counter
from contextvars import ContextVar
from dataclasses import dataclass
from datetime import datetime, timezone
from time import perf_counter
from uuid import uuid4

capture = ContextVar("capture", default=None)


class ToolError(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(code)


@dataclass(frozen=True)
class Limits:
    steps: int = 32
    replays: int = 30
    seconds: float = 1800.0
    usd: float = 0.65
    hypotheses: int = 3


class Runtime:
    TIMEOUTS = {"get_trace": 2.0, "read_source": 2.0, "read_index": 2.0,
                "check_version": 2.0, "replay": 10.0, "select_hypotheses": 20.0, "propose_reference": 20.0}
    CALL_LIMITS = {"get_trace": 1, "read_source": 1, "read_index": 1,
                   "check_version": 1, "select_hypotheses": 2, "propose_reference": 1}
    MODEL_TOOLS = {"select_hypotheses", "propose_reference"}

    def __init__(self, limits=None):
        self.limits = limits or Limits()
        self.started = perf_counter()
        self.observer = capture.get()
        if self.observer:
            self.observer.started = self.started
            self.observer.timestamp = datetime.now(timezone.utc).isoformat()
        self.events = []
        self.calls = Counter()
        self.cost = 0.0
        self.replays = 0
        self.stop = None
        self.analysis_id = uuid4().hex
        if self.observer:
            self.observer.intake_ms = (perf_counter() - self.started) * 1000

    def check(self, reserve=0.0):
        if self.stop is None:
            if perf_counter() - self.started >= self.limits.seconds:
                self.stop = "wall_budget"
            elif len(self.events) >= self.limits.steps:
                self.stop = "step_budget"
            elif self.cost + reserve > self.limits.usd:
                self.stop = "cost_budget"
        if self.stop:
            raise ToolError("budget_exhausted")

    def fits_replays(self, count, estimate):
        return (self.replays + count <= self.limits.replays
                and len(self.events) + count <= self.limits.steps
                and self.cost + count * estimate.usd <= self.limits.usd
                and perf_counter() - self.started + count * estimate.seconds <= self.limits.seconds)

    def call(self, name, function, *args, reserve=0.0, **kwargs):
        self.check(reserve)
        if name in self.CALL_LIMITS and self.calls[name] >= self.CALL_LIMITS[name]:
            self.stop = "tool_call_budget"
            raise ToolError("budget_exhausted")
        self.calls[name] += 1
        if name == "replay":
            if self.replays >= self.limits.replays:
                self.stop = "replay_budget"
                raise ToolError("budget_exhausted")
            self.replays += 1
        remaining = self.limits.seconds - (perf_counter() - self.started)
        timeout = min(self.TIMEOUTS[name], remaining)
        started = perf_counter()
        event = {"name": name, "status": "ok", "error": None,
                 "input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0}
        result = None
        try:
            result = function(*args, **({"timeout": timeout} if name in self.MODEL_TOOLS else {}), **kwargs)
            if name == "replay":
                event["cost_usd"] = result.get("cost_usd", 0.0)
                for span in result["spans"].values():
                    usage = span.get("usage", {})
                    event["input_tokens"] += usage.get("input_tokens", 0)
                    event["output_tokens"] += usage.get("output_tokens", 0)
                self.cost += event["cost_usd"]
            if name in self.MODEL_TOOLS:
                event.update(result["usage"])
                self.cost += event["cost_usd"]
                if result["error"]:
                    event.update(status="error", error=result["error"])
            if perf_counter() - started > timeout:
                if perf_counter() - self.started >= self.limits.seconds:
                    self.stop = "wall_budget"
                raise ToolError("timeout")
            if self.cost > self.limits.usd:
                self.stop = "cost_budget"
                raise ToolError("budget_exhausted")
            return result
        except ToolError as exc:
            event.update(status="error", error=exc.code)
            if exc.code == "rate_limit":
                event["retry_after"] = getattr(exc, "retry_after", 60)
                raise
            if name in self.MODEL_TOOLS and event["cost_usd"] == 0:
                event["cost_usd"] = reserve
                event["cost_kind"] = "reserved_upper_bound"
                self.cost += reserve
            raise
        except Exception:
            # Непредвиденное падение внутри вызова: помечаем вызов ошибкой, исключение уходит выше.
            event.update(status="error", error="service_error")
            raise
        finally:
            event["duration_ms"] = (perf_counter() - started) * 1000
            self.events.append(event)
            if self.observer:
                self.observer.tool(self, started, event, args, result)

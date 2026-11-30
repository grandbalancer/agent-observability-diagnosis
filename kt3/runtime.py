from dataclasses import dataclass
from collections import Counter
from time import perf_counter
from uuid import uuid4

from .common import GENERATIONS, STEPS, TOOL_STEPS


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
        self.events = []
        self.calls = Counter()
        self.cost = 0.0
        self.replays = 0
        self.stop = None
        self.analysis_id = uuid4().hex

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
            if name in self.MODEL_TOOLS and event["cost_usd"] == 0:
                event["cost_usd"] = reserve
                event["cost_kind"] = "reserved_upper_bound"
                self.cost += reserve
            raise
        finally:
            event["duration_ms"] = (perf_counter() - started) * 1000
            self.events.append(event)


class Sandbox:
    """Изолированный адаптер оценщика. Поломки и эталоны КТ-2 закрыты от диагноста."""

    def __init__(self, agent, request, faults, variant=None, *, replay_timeouts=0, fault_schedule=None):
        self._agent = agent
        self._request = request
        self._faults = faults
        self._variant = variant or {}
        self._replay_timeouts = replay_timeouts
        self._fault_schedule = fault_schedule
        self.trace, self._snapshot = agent.run(request, faults, variant=variant)
        if fault_schedule is not None:
            for span in self.trace["spans"].values():
                if "model_parameters" in span:
                    span["model_parameters"]["temperature"] = 0.5
        self._replay_count = 0

    def get_trace(self, trace_id):
        if trace_id != self.trace["trace_id"]:
            raise ToolError("not_found")
        return self.trace

    def read_source(self):
        if not self._variant.get("source_access", True):
            raise ToolError("unavailable")
        return self._agent.fixtures[self._request["fixture_id"]]

    def read_index(self, version):
        if not self._variant.get("index_snapshot", True) or version != self.trace["metadata"]["index_version"]:
            raise ToolError("unavailable")
        return {key: {field: row.get(field) for field in (
            "uploaded_at", "content_events", "searchable", "duplicate_of", "owner_id", "format",
        )} for key, row in self._snapshot.items()}

    def check_version(self, version):
        return version == self._agent.version

    def replay(self, overrides):
        if (not self._variant.get("git_sha", True) or not self._variant.get("index_snapshot", True)
                or not self._variant.get("source_access", True)):
            raise ToolError("unavailable")
        if (not isinstance(overrides, dict) or set(overrides).difference(STEPS)
                or any(not isinstance(value, dict) for value in overrides.values())):
            raise ToolError("invalid_arguments")
        self._replay_count += 1
        if self._replay_count <= self._replay_timeouts:
            raise ToolError("timeout")
        faults = self._faults
        if self._fault_schedule is not None and not self._fault_schedule[(self._replay_count - 1) % len(self._fault_schedule)]:
            faults = ()
        trace, _ = self._agent.run(self._request, faults, overrides=overrides)
        return trace


def missing_io(trace):
    spans = trace["spans"]
    labels = []
    if not trace["metadata"].get("git_sha"):
        labels.append("git_sha")
    for names, label in [(GENERATION_STEPS, "generation_io"), (TOOL_STEPS, "tool_io")]:
        if any(name in names and ("input" not in span or "output" not in span)
               for name, span in spans.items()):
            labels.append(label)
    if any(name not in spans for name in ("build_parse_prompt", "parse_query", "compose_answer")):
        labels.append("required_spans")
    return labels


GENERATION_STEPS = GENERATIONS | {"build_parse_prompt", "build_answer_prompt"}

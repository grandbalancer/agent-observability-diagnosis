"""Контракт между диагностом и агентом. Порядок steps определяет первый неверный шаг."""
from dataclasses import dataclass, field
from typing import Callable
from typing import Protocol
from math import isfinite


@dataclass(frozen=True)
class ReferenceContract:
    prompt: str
    payload: Callable
    parse: Callable
    schema: type
    rank: Callable


@dataclass(frozen=True)
class ConfirmationRule:
    """Серия из n запусков: подтверждение, если до подстановки ошибок не меньше high, после — не больше low."""
    n: int
    high: int
    low: int

    def __post_init__(self):
        if not (isinstance(self.n, int) and isinstance(self.high, int) and isinstance(self.low, int)
                and 0 <= self.low < self.high <= self.n):
            raise ValueError("Правило подтверждения требует 0 <= low < high <= n")


# §8.2: 3/3/0 для воспроизводимого агента, 7/6/1 по умолчанию для стохастического.
DETERMINISTIC_RULE = ConfirmationRule(3, 3, 0)
STOCHASTIC_RULE = ConfirmationRule(7, 6, 1)


@dataclass(frozen=True)
class AgentDescription:
    steps: tuple[str, ...]
    failure_types: dict[str, str]
    generations: set[str]
    tools: set[str]
    consumers: dict[str, tuple[str, ...]] = field(default_factory=dict)
    reference: ReferenceContract | None = None
    equivalent: Callable | None = None
    deterministic_rule: ConfirmationRule = DETERMINISTIC_RULE
    stochastic_rule: ConfirmationRule = STOCHASTIC_RULE
    same_version: Callable | None = None

    def confirmation_rule(self, deterministic):
        return self.deterministic_rule if deterministic else self.stochastic_rule

    def missing_io(self, trace, *, prompts=(), required=()):
        spans = trace["spans"]
        labels = [] if trace["metadata"].get("git_sha") else ["git_sha"]
        for names, label in [(self.generations.union(prompts), "generation_io"), (self.tools, "tool_io")]:
            if any(not {"input", "output"} <= spans[name].keys() for name in names.intersection(spans)):
                labels.append(label)
        if set(required).difference(spans):
            labels.append("required_spans")
        return labels

    def masked_by(self, step, trace, value, remaining):
        downstream = set()
        pending = list(self.consumers.get(step, ()))
        while pending:
            name = pending.pop()
            if name not in downstream:
                downstream.add(name)
                pending.extend(self.consumers.get(name, ()))
        blocked = [name for name in remaining if name in downstream]
        if blocked and self.equivalent and self.equivalent(step, trace, value):
            return []
        return blocked


@dataclass(frozen=True)
class ReplayEstimate:
    usd: float
    seconds: float

    def __post_init__(self):
        if not all(isfinite(v) and v >= 0 for v in (self.usd, self.seconds)):
            raise ValueError("Оценки повтора должны быть конечными и неотрицательными")


class AgentAdapter(Protocol):
    description: AgentDescription

    def get_trace(self, trace_id: str) -> dict: ...
    def check_version(self, version: str) -> bool: ...
    def read_source(self) -> dict: ...
    def read_index(self, version: str | None) -> dict: ...
    def missing_io(self, trace: dict) -> list[str]: ...
    def is_deterministic(self, trace: dict) -> bool: ...
    def estimate_replay(self) -> ReplayEstimate: ...
    def replay(self, overrides: dict) -> dict: ...

    def observe(self, trace, source, index, complaint, *, advanced, code_available, reference=None) -> dict: ...
    def rules_reference(self, trace, source, complaint) -> dict | None: ...
    def model_context(self, trace, source) -> dict: ...
    def accept_reference(self, trace, source, reference, proposal) -> tuple: ...
    def complete_reference(self, reference) -> bool: ...
    def target(self, trace, source, complaint, reference): ...
    def correct(self, trace, source, target, reference) -> bool: ...
    def replacement(self, step, trace, source, target, reference): ...
    def evidence(self, trace, source, index, code_available, complaint, findings, verdicts, failure_type) -> tuple: ...

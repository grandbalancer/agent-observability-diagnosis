"""Необязательные проверки команды. Статус и ссылки на значения проверяет диагност."""

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class Finding:
    step: int
    category: str
    path: str
    reason: str
    next_check: str


@dataclass
class Inspection:
    trace: dict
    findings: list[Finding] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    details: str = ""
    facts: dict = field(default_factory=dict)
    sources: dict = field(default_factory=dict)
    allow_review: bool = True


class Adapter(Protocol):
    def inspect(self, row: dict | None, *, trace_id: str | None, complaint: str) -> Inspection: ...

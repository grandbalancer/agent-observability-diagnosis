"""Диагностика одного запуска по профилю команды."""

from .core import analyze
from .project import Profile

__all__ = ["Profile", "analyze"]

"""Набор кейсов прогона: dev по умолчанию или файл holdout из сводки.

Модуль отдельно от common.py: тот входит в отпечаток кода агента.
"""
from pathlib import Path

from .common import ROOT


def case_file(summary):
    """В сводках до holdout путь не записан, это dev."""
    path = Path(summary.get("service_eval_file", "kt2/service_eval/dev.jsonl"))
    return path if path.is_absolute() else ROOT / path


def portable_path(path):
    """Путь внутри репозитория пишем относительно корня, внешний — полностью."""
    path = Path(path).resolve()
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)

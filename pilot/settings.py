"""Настройки проверок Junkie из settings.json.

Ключи steps задают допустимые шаги диагноза. Окно измеряем в токенах индекса.
Для PDF проверяем число и долю фрагментов из одной буквы.
Для списка задач берём запрос на выбранном языке. Слова из checklist_common
сами по себе не определяют тему. Если ключ из checklist_markers есть в запросе,
в документе нужен этот ключ или все указанные для него строки с учётом регистра.
Пустой checklist_suffix отключает проверку списка.
"""

from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class Settings(BaseModel, extra="forbid"):
    steps: dict[str, str] = Field(min_length=1)
    window: int = Field(gt=0)
    pdf_min_letters: int = Field(gt=0)
    pdf_min_fraction: float = Field(gt=0, le=1)
    checklist_language: Literal["en", "ru"]
    checklist_suffix: str
    checklist_common: set[str]
    checklist_markers: dict[str, list[str]]


settings = Settings.model_validate_json(Path(__file__).with_suffix(".json").read_bytes())

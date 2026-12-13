"""Настройки проверок Junkie из settings.json.

Ключи steps задают допустимые шаги диагноза. Окно измеряем в токенах индекса.
Для PDF проверяем число и долю фрагментов из одной буквы.
"""

from pathlib import Path

from pydantic import BaseModel, Field


class Settings(BaseModel, extra="forbid"):
    steps: dict[str, str] = Field(min_length=1)
    window: int = Field(gt=0)
    pdf_min_letters: int = Field(gt=0)
    pdf_min_fraction: float = Field(gt=0, le=1)


settings = Settings.model_validate_json(Path(__file__).with_suffix(".json").read_bytes())

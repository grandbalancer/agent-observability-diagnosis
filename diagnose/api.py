"""Локальная очередь разборов для проектов, подключённых при запуске сервера."""

import argparse
import json
import logging
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal
from uuid import UUID, uuid4

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field, StrictBool, model_validator

from .check import check_profile
from .project import Profile
from .service import Project, save_report

logger = logging.getLogger(__name__)


class ProfileRequest(BaseModel, extra="forbid"):
    profile: Profile
    traces: list[dict] = Field(min_length=1)


class AnalysisRequest(BaseModel, extra="forbid"):
    """Укажите один источник. Передайте trace_id для загрузки или trace для анализа готовой записи."""

    project: str
    trace_id: str | None = None
    trace: dict | None = None
    complaint: str = ""
    failed_check: StrictBool = False

    @model_validator(mode="after")
    def check_source(self):
        if (self.trace_id is None) == (self.trace is None):
            raise ValueError("Укажите один источник трейса")
        if not self.project.strip() or (self.trace_id is not None and not self.trace_id.strip()):
            raise ValueError("Пустой идентификатор")
        return self


class AnalysisStatus(BaseModel):
    analysis_id: UUID
    status: Literal["queued", "running", "completed", "failed"]
    report: dict | None = None
    error: str | None = None


def create_app(projects: dict[str, Project], out: Path, workers: int = 2) -> FastAPI:
    out.mkdir(parents=True, exist_ok=True)
    pool = ThreadPoolExecutor(max_workers=workers)
    active = {}

    @asynccontextmanager
    async def lifespan(app):
        with pool:
            yield

    app = FastAPI(lifespan=lifespan)

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request, error):
        # Стандартный ответ валидации может содержать весь присланный трейс.
        if request.url.path == "/profiles/check":
            problem = error.errors()[0]
            field = ".".join(map(str, problem["loc"][1:]))
            message = f"Проверьте поле {field}" if field else "Нужны профиль и примеры трейсов"
            if problem["type"] == "value_error" and field.startswith("profile"):
                message = str(problem["ctx"]["error"])
            return JSONResponse({"detail": message}, status_code=422)
        message = "Нужны project и один из trace_id или trace. Допустимы complaint и логическое поле failed_check."
        return JSONResponse({"detail": message}, status_code=422)

    def execute(analysis_id, project, body):
        folder = out / str(analysis_id)
        active[analysis_id] = "running"
        report = project.analyze(body.trace, trace_id=body.trace_id, complaint=body.complaint,
                                 failed_check=body.failed_check)
        save_report(report, project.profile, folder)
        (folder / "completed").touch()

    def finish(analysis_id, future):
        if error := future.exception():
            # Текст ошибки провайдера или адаптера может содержать данные запроса.
            logger.error("Разбор %s прерван (%s)", analysis_id, type(error).__name__)
        active.pop(analysis_id, None)

    def status(analysis_id):
        if current := active.get(analysis_id):
            return current
        folder = out / str(analysis_id)
        if not folder.is_dir():
            raise HTTPException(404, "Разбор не найден")
        # После перезапуска сервера незавершённые отчёты выдавать нельзя.
        return "completed" if (folder / "completed").is_file() else "failed"

    @app.get("/setup", response_class=FileResponse)
    def setup():
        return FileResponse(Path(__file__).with_name("setup.html"), media_type="text/html")

    @app.post("/profiles/check")
    def check(body: ProfileRequest) -> dict:
        """Проверить профиль без модели, доступа к коду и сохранения примеров."""
        return check_profile(body.profile, body.traces)

    @app.get("/projects")
    def list_projects() -> dict[str, str]:
        return {key: project.profile.name for key, project in projects.items()}

    @app.post("/analyses", status_code=202, response_model_exclude_none=True)
    def submit(body: AnalysisRequest) -> AnalysisStatus:
        project = projects.get(body.project)
        if project is None:
            raise HTTPException(404, "Проект не подключён")
        analysis_id = uuid4()
        (out / str(analysis_id)).mkdir(mode=0o700)
        active[analysis_id] = "queued"
        task = pool.submit(execute, analysis_id, project, body)
        task.add_done_callback(lambda job: finish(analysis_id, job))
        return AnalysisStatus(analysis_id=analysis_id, status="queued")

    @app.get("/analyses/{analysis_id:uuid}", response_model_exclude_none=True)
    def result(analysis_id: UUID) -> AnalysisStatus:
        data = AnalysisStatus(analysis_id=analysis_id, status=status(analysis_id))
        if data.status == "completed":
            data.report = json.loads((out / str(analysis_id) / "report.json").read_bytes())
        elif data.status == "failed":
            data.error = "Разбор не завершён. Проверьте входные данные и настройки проекта."
        return data

    @app.get("/analyses/{analysis_id:uuid}/report.{extension}", response_class=FileResponse,
             responses={200: {"content": {"text/markdown": {}, "text/html": {}}}})
    def download(analysis_id: UUID, extension: str):
        formats = {"md": "text/markdown", "html": "text/html"}
        if extension not in formats:
            raise HTTPException(404, "Неизвестный формат отчёта")
        if status(analysis_id) != "completed":
            raise HTTPException(409, "Готового отчёта нет")
        path = out / str(analysis_id) / f"report.{extension}"
        if not path.is_file():
            raise HTTPException(404, "Файл отчёта не найден")
        return FileResponse(path, media_type=formats[extension], headers={"Cache-Control": "no-store"})

    return app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", action="append", default=[], metavar="NAME=FILE")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--workers", type=int, default=2, help="Сколько разборов выполнять одновременно")
    args = parser.parse_args()
    projects = {}
    for value in args.project:
        name, _, path = value.partition("=")
        if not name.strip() or not path or name in projects:
            parser.error("Для каждого проекта нужен уникальный псевдоним и файл настроек NAME=FILE")
        try:
            projects[name] = Project.load(Path(path))
        except (OSError, ValueError, TypeError):
            parser.error(f"Не удалось загрузить проект {name}")
    if args.workers < 1:
        parser.error("Нужен хотя бы один обработчик")
    app = create_app(projects, args.out, args.workers)
    uvicorn.run(app, host=args.host, port=args.port, access_log=False)


if __name__ == "__main__":
    main()

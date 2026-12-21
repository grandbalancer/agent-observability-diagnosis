"""Локальная очередь разборов для проектов, подключённых при запуске сервера."""

import argparse
import asyncio
import json
import logging
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager
from dataclasses import replace
from pathlib import Path
from threading import BoundedSemaphore, Lock
from time import perf_counter
from typing import Literal
from uuid import UUID, uuid4

import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse, Response
from pydantic import BaseModel, Field, StrictBool, model_validator

from .check import check_profile
from .common import write_json
from .project import Profile, digest, prepare_trace
from .service import Project, save_report
from .view import stylesheet

logger = logging.getLogger(__name__)
MAX_BODY = 64 * 1024 * 1024
UPLOAD_SECONDS = 60
TOO_LARGE = "Лимит тела запроса 64 МиБ"


class ProfileRequest(BaseModel, extra="forbid"):
    profile: Profile
    traces: list[dict] | None = Field(default=None, min_length=1)
    project: str | None = None
    trace_id: str | None = None

    @model_validator(mode="after")
    def check_source(self):
        if self.traces is None:
            if not self.project or not self.trace_id:
                raise ValueError("Укажите проект и пример")
        elif self.project is not None or self.trace_id is not None:
            raise ValueError("Выберите один источник примеров")
        return self


class ProfileUpdate(BaseModel, extra="forbid"):
    profile: Profile
    trace_id: str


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
    error_code: str | None = None
    timing_ms: dict[str, float] | None = None


def limit_uploads(app, slots):
    """Резервируем место до чтения JSON, в том числе при отправке частями."""
    async def handle(scope, receive, send):
        if scope["type"] != "http" or scope["method"] not in {"POST", "PUT"}:
            return await app(scope, receive, send)
        request = Request(scope)
        length = request.headers.get("content-length", "0")
        if not length.isdecimal() or len(length) > 10 or int(length) > MAX_BODY:
            response = JSONResponse({"detail": TOO_LARGE}, 413)
            return await response(scope, receive, send)
        if not slots.acquire(blocking=False):
            response = JSONResponse({"detail": "Очередь заполнена"}, 429, headers={"Retry-After": "1"})
            return await response(scope, receive, send)

        request.state.arrived = perf_counter()
        size = 0

        async def read_chunk():
            nonlocal size
            left = UPLOAD_SECONDS - (perf_counter() - request.state.arrived)
            try:
                message = await asyncio.wait_for(receive(), left)
            except asyncio.TimeoutError:
                raise HTTPException(408, "Время загрузки истекло") from None
            size += len(message.get("body", b""))
            if size > MAX_BODY:
                raise HTTPException(413, TOO_LARGE)
            return message

        try:
            await app(scope, read_chunk, send)
        finally:
            if not getattr(request.state, "queued", False):
                slots.release()

    return handle


async def invalid_request(request: Request, error: RequestValidationError):
    # Стандартный ответ валидации может содержать весь присланный трейс.
    message = "Нужны project и один из trace_id или trace. Допустимы complaint и логическое поле failed_check."
    if request.url.path.startswith("/profiles/"):
        # Путь и текст исключения валидатора тоже могут содержать данные пользователя.
        location = error.errors()[0]["loc"][1:]
        message = "Нужны профиль и примеры трейсов"
        if location and location[0] in ProfileRequest.model_fields:
            field = location[0]
            if field == "profile" and len(location) > 1 and location[1] in Profile.model_fields:
                field += "." + location[1]
            message = f"Проверьте поле {field}"
    return JSONResponse({"detail": message}, status_code=422)


def project_info(project, editable, overridden):
    adapter = project.adapter
    profile = project.profile
    sample = bool(project.examples and callable(getattr(adapter, "sample", None)))
    live = getattr(adapter, "live", False)
    info = {
        "name": profile.name, "langfuse": bool(project.langfuse), "file": bool(project.traces),
        "by_id": bool(project.langfuse or project.traces or adapter or project.preset),
        "examples": project.examples, "taxonomy": profile.taxonomy,
        "adapter": bool(adapter), "preset": bool(project.preset),
        "replay": bool(project.runner or project.preset or getattr(adapter, "replay", False)),
        "code": bool(project.repo or getattr(adapter, "uses_code", False)),
        "live": bool(project.model or getattr(project.preset, "model", None) or live),
        "model_name": getattr(adapter, "model_name", None), "sample": sample,
    }
    if sample:
        info.update(profile=profile.model_dump(include={"name", "tools", "taxonomy"}),
                    editable=editable, overridden=overridden)
    return info


def create_app(projects: dict[str, Project], out: Path, workers: int = 2, queue_size: int = 2,
               *, save_response: bool = False, edit_profiles: bool = False) -> FastAPI:
    if workers < 1 or queue_size < 0:
        raise ValueError("Нужен хотя бы один обработчик и неотрицательный размер очереди")
    if save_response and any(getattr(p.adapter, "live", False) or p.handoff_model for p in projects.values()):
        raise ValueError("--save-response не сохраняет ответы адаптера и дополнительного разбора")
    out.mkdir(parents=True, exist_ok=True)
    pool = ThreadPoolExecutor(max_workers=workers)
    slots = BoundedSemaphore(workers + queue_size)
    active = {}
    original = projects.copy()
    projects = projects.copy()

    def profile_path(key):
        version = digest([key, original[key].profile.model_dump(mode="json")])
        return out / "profiles" / f"{version}.json"

    def with_descriptions(key, taxonomy):
        project = original[key]
        if taxonomy.keys() != project.profile.taxonomy.keys():
            raise HTTPException(422, "Коды сбоев должны совпадать с профилем проекта")
        profile = Profile.model_validate({**project.profile.model_dump(), "taxonomy": taxonomy})
        return replace(project, profile=profile)

    if edit_profiles:
        for key in projects:
            path = profile_path(key)
            if path.is_file():
                projects[key] = with_descriptions(key, json.loads(path.read_bytes()))

    @asynccontextmanager
    async def lifespan(app):
        with pool:
            yield

    app = FastAPI(lifespan=lifespan, exception_handlers={RequestValidationError: invalid_request})
    app.add_middleware(limit_uploads, slots=slots)

    def execute(analysis_id, project, body, arrived, queued):
        started = perf_counter()
        folder = out / str(analysis_id)
        active[analysis_id] = "running"
        code = None
        try:
            if save_response and project.model is not None:
                project = project.with_recording(folder)
            report = project.analyze(body.trace, trace_id=body.trace_id, complaint=body.complaint,
                                     failed_check=body.failed_check, analysis_id=str(analysis_id))
            save_report(report, project.profile, folder)
        except (TypeError, ValueError):
            code = "invalid_data"
        except Exception:
            code = "service_error"
        finished = perf_counter()
        times = {"admission": queued - arrived, "queue": started - queued,
                 "work": finished - started, "total": finished - arrived}
        timing_ms = {key: round(seconds * 1000, 3) for key, seconds in times.items()}
        write_json(folder / "timing.json", {"error_code": code, "timing_ms": timing_ms})
        if code:
            logger.error("Разбор %s прерван (%s)", analysis_id, code)
        else:
            (folder / "completed").touch()

    def finish(analysis_id, future):
        if future.exception():
            logger.error("Не удалось записать итог разбора %s", analysis_id)
        active.pop(analysis_id, None)
        slots.release()

    def status(analysis_id):
        if current := active.get(analysis_id):
            return current
        folder = out / str(analysis_id)
        if not folder.is_dir():
            raise HTTPException(404, "Разбор не найден")
        # После перезапуска сервера незавершённые отчёты выдавать нельзя.
        return "completed" if (folder / "completed").is_file() else "failed"

    @app.get("/", response_class=FileResponse, include_in_schema=False)
    def home():
        return FileResponse(Path(__file__).with_name("index.html"), media_type="text/html")

    @app.get("/app.css", include_in_schema=False)
    def theme():
        return Response(stylesheet(), media_type="text/css")

    @app.get("/shell.js", response_class=FileResponse, include_in_schema=False)
    def navigation():
        return FileResponse(Path(__file__).with_name("shell.js"), media_type="text/javascript")

    @app.get("/setup", response_class=FileResponse)
    def setup():
        return FileResponse(Path(__file__).with_name("setup.html"), media_type="text/html")

    def sample_project(key, trace_id, profile):
        project = projects.get(key)
        if not project or trace_id not in project.examples or not callable(getattr(project.adapter, "sample", None)):
            raise HTTPException(404, "У проекта нет такого примера")
        if (profile.name != project.profile.name or profile.tools != project.profile.tools
                or profile.model_fields_set - {"name", "taxonomy", "tools"}):
            raise HTTPException(422, "Для подключённого проекта можно менять описания сбоев")
        candidate = with_descriptions(key, profile.taxonomy)
        try:
            row = project.adapter.sample(trace_id)
            trace, _ = prepare_trace(row, candidate.profile)
        except (OSError, ValueError, TypeError):
            raise HTTPException(422, "Не удалось прочитать пример из проекта") from None
        result = check_profile(candidate.profile, [row])
        result["sequence"] = [step["name"] for step in trace["steps"]]
        return candidate, result

    @app.post("/profiles/check")
    def check(body: ProfileRequest) -> dict:
        """Проверить профиль без модели, доступа к коду и сохранения примеров."""
        if body.traces is not None:
            return check_profile(body.profile, body.traces)
        return sample_project(body.project, body.trace_id, body.profile)[1]

    def details_for(key):
        return project_info(projects[key], edit_profiles, projects[key].profile != original[key].profile)

    if edit_profiles:
        profile_lock = Lock()

        @app.put("/profiles/{key}")
        def update_profile(key: str, body: ProfileUpdate) -> dict:
            """Изменить описания сбоев для следующих разборов. Подключения остаются на сервере."""
            candidate, _ = sample_project(key, body.trace_id, body.profile)
            with profile_lock:
                write_json(profile_path(key), candidate.profile.taxonomy)
                projects[key] = candidate
                return details_for(key)

        @app.delete("/profiles/{key}")
        def restore_profile(key: str) -> dict:
            if key not in original:
                raise HTTPException(404, "Проект не подключён")
            with profile_lock:
                profile_path(key).unlink(missing_ok=True)
                projects[key] = original[key]
                return details_for(key)

    @app.get("/projects")
    def list_projects(details: bool = False) -> dict:
        if details:
            return {key: details_for(key) for key in projects}
        return {key: project.profile.name for key, project in projects.items()}

    @app.post("/analyses", status_code=202, response_model_exclude_none=True)
    async def submit(request: Request, body: AnalysisRequest) -> AnalysisStatus:
        project = projects.get(body.project)
        if project is None:
            raise HTTPException(404, "Проект не подключён")
        analysis_id = uuid4()
        (out / str(analysis_id)).mkdir(mode=0o700)
        active[analysis_id] = "queued"
        task = pool.submit(execute, analysis_id, project, body, request.state.arrived, perf_counter())
        request.state.queued = True
        task.add_done_callback(lambda job: finish(analysis_id, job))
        return AnalysisStatus(analysis_id=analysis_id, status="queued")

    @app.get("/analyses/{analysis_id:uuid}", response_model_exclude_none=True)
    def result(analysis_id: UUID, brief: bool = False) -> AnalysisStatus:
        data = AnalysisStatus(analysis_id=analysis_id, status=status(analysis_id))
        if data.status in {"queued", "running"}:
            return data
        folder = out / str(analysis_id)
        try:
            path = folder / "timing.json"
            if path.is_file():
                measured = json.loads(path.read_bytes())
                data.timing_ms = measured["timing_ms"]
                data.error_code = measured["error_code"]
            if data.status == "completed":
                data.report = json.loads((folder / "report.json").read_bytes())
                if brief:
                    keys = ("trace_id", "project", "complaint", "status", "root_step")
                    data.report = {key: data.report.get(key) for key in keys}
        except (OSError, ValueError, KeyError, TypeError):
            data.status = "failed"
            data.error_code = "report_unavailable"
        if data.status == "failed":
            data.error_code = data.error_code or "interrupted"
            data.error = "Разбор не завершён. Проверьте входные данные и настройки проекта."
        return data

    @app.get("/analyses/{analysis_id:uuid}/report.{extension}", response_class=FileResponse,
             responses={200: {"content": {"text/markdown": {}, "text/html": {}}}})
    def download(analysis_id: UUID, extension: str):
        formats = {"md": "text/markdown", "html": "text/html", "json": "application/json"}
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
    parser.add_argument("--queue-size", type=int, default=2, help="Сколько разборов могут ждать в очереди")
    parser.add_argument("--save-response", action="store_true", help="Сохранить ответ модели для повтора на диске")
    parser.add_argument("--edit-profiles", action="store_true", help="Сохранять описания сбоев в каталоге отчётов")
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
    if args.workers < 1 or args.queue_size < 0:
        parser.error("Нужен хотя бы один обработчик и неотрицательный размер очереди")
    if args.edit_profiles and args.host not in {"127.0.0.1", "localhost", "::1"}:
        parser.error("Настройка профилей доступна при локальном запуске")
    app = create_app(projects, args.out, args.workers, args.queue_size, save_response=args.save_response,
                     edit_profiles=args.edit_profiles)
    uvicorn.run(app, host=args.host, port=args.port, access_log=False)


if __name__ == "__main__":
    main()

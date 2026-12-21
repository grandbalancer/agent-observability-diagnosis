"""Получить ответы модели на открытых данных. Сверка с эталонами идёт отдельно."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Event

from .common import ToolError, append_row, json_bytes, sha256
from .model import ask, cache, fingerprint
from .project import model_data, normalize, snapshot
from .service import Project, read_rows


def pending_requests(args, project):
    profile = project.profile
    done = cache(args.out)
    pending = {}
    for item in read_rows(args.input):
        row, _ = project.load_trace(item, complaint=args.complaint)
        trace = normalize(row, profile)
        if trace.get("order_ambiguous"):
            raise ValueError("Для запроса к модели нужен определённый порядок вызовов")
        files, problem = snapshot(project.repo, trace["sha"], profile.source)
        if problem and project.repo:
            raise ValueError(problem)
        data = model_data(trace, profile, args.complaint, files, failed_check=args.failed_check)
        key = fingerprint(data)
        if key not in done:
            pending[key] = data
        elif done[key]["usage"].get("request_sha256") != sha256(json_bytes(project.model.request(data))):
            raise ValueError("В файле уже есть ответы с другими параметрами. Выберите новый --out")
    return pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--model-config", type=Path)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--complaint", default="")
    parser.add_argument("--failed-check", action="store_true", help="Независимая проверка уже выявила сбой")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--live", action="store_true", required=True)
    args = parser.parse_args()
    try:
        if args.workers < 1:
            parser.error("Нужен хотя бы один обработчик")
        project = Project.load(args.project, repo=args.repo, model_config=args.model_config, live=True)
        pending = pending_requests(args, project)
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
    if not pending:
        return

    paused = Event()

    def propose(data):
        if paused.is_set():
            return None
        try:
            return ask(project.model, data)
        except (ToolError, ValueError) as exc:
            code = getattr(exc, "code", "invalid_response")
            if code == "retry_later":
                paused.set()
            print(fingerprint(data), code, flush=True)
            return None

    with ThreadPoolExecutor(args.workers) as pool:
        saved = 0
        for answer in pool.map(propose, pending.values()):
            if answer:
                append_row(args.out, answer)
                saved += 1
                print(saved, "/", len(pending), flush=True)
    if paused.is_set():
        parser.error("Сервер попросил паузу. Готовые ответы сохранены. Позже повторите команду с тем же файлом")
    if not pending.keys() <= cache(args.out).keys():
        parser.error("Часть ответов отсутствует, запустите команду ещё раз с тем же файлом")


if __name__ == "__main__":
    main()

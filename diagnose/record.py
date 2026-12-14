"""Получить ответы модели на открытых данных. Сверка с эталонами идёт отдельно."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from kt3.common import jsonl
from kt3.model import append_row
from kt3.runtime import ToolError

from .model import ask, cache, client, fingerprint
from .project import Profile, model_data, normalize, snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--model-config", type=Path, help="Настройки модели для --live")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=3)
    parser.add_argument("--live", action="store_true", required=True)
    args = parser.parse_args()
    profile = Profile.model_validate_json(args.project.read_bytes())
    done = cache(args.out)
    pending = {}
    for row in jsonl(args.input):
        trace = normalize(row, profile)
        files, problem = snapshot(args.repo, trace["sha"], profile.source)
        if problem and args.repo:
            parser.error(problem)
        data = model_data(trace, profile, "", files)
        key = fingerprint(data)
        if key not in done:
            pending[key] = data
    if not pending:
        return
    model = client(args.model_config)

    def propose(data):
        try:
            return ask(model, data)
        except (ToolError, ValueError) as exc:
            print(fingerprint(data), getattr(exc, "code", "invalid_response"), flush=True)
            return None

    with ThreadPoolExecutor(args.workers) as pool:
        for i, answer in enumerate(pool.map(propose, pending.values()), 1):
            if answer:
                append_row(args.out, answer)
            print(i, "/", len(pending), flush=True)
    if not pending.keys() <= cache(args.out).keys():
        parser.error("Часть ответов отсутствует, запустите команду ещё раз с тем же файлом")


if __name__ == "__main__":
    main()

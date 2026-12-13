"""TrajErrBench, поддержка магазина. export КАТАЛОГ, затем score КАТАЛОГ ПРОГНОЗЫ.jsonl."""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

REVISION = "5b04f98b1995ec758d9aba70940d17bb7d2d169b"
SOURCE = f"https://raw.githubusercontent.com/THU-KEG/TrajDebug/{REVISION}/data/trajerrbench/"
PREFIX = "en/tau2bench/retail_failed_gpt-5_"
COUNT = 76
DATA_SHA256 = "cb750b9e86e092437a8ba3c66eea30785e586651fe0980b3c5a3c7692da1ab8f"


def download(path):
    with urlopen(SOURCE + path, timeout=30) as response:
        return response.read()


def fetch(folder: Path) -> None:
    rows = (json.loads(line) for line in download("manifest.jsonl").splitlines())
    paths = [r["en_path"] for r in rows
             if r["source_benchmark"] == "tau2bench" and r["en_path"].startswith(PREFIX)]
    if len(set(paths)) != COUNT or len(paths) != COUNT:
        raise ValueError("В манифесте ожидалось 76 разных диалогов")
    folder.mkdir(parents=True, exist_ok=True)

    def save(path):
        target = folder / (sha256(path.encode()).hexdigest() + ".json")
        if not target.exists():
            part = target.with_suffix(".part")
            part.write_bytes(download(path))
            part.replace(target)

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(save, paths))


def sources(folder):
    paths = sorted((folder / "source").glob("*.json"))
    if len(paths) != COUNT:
        raise ValueError("Нужна полная выгрузка из 76 диалогов")
    raw = {p.stem: p.read_bytes() for p in paths}
    digest = sha256(b"".join(key.encode() + data for key, data in raw.items()))
    if digest.hexdigest() != DATA_SHA256:
        raise ValueError("Исходные диалоги изменились")
    return {key: json.loads(data) for key, data in raw.items()}


def last_reply(messages):
    return max(i for i, m in enumerate(messages, 1)
               if m["role"] == "assistant" and not m["content"].startswith("[tool_calls]"))


def trace(trace_id, messages):
    steps = [{"name": m["role"], "input": None, "output": m["content"]} for m in messages]
    query = next(m["content"] for m in messages if m["role"] == "user")
    final = messages[last_reply(messages) - 1]["content"]
    return dict(trace_id=trace_id, query=query, steps=steps, final=final)


def export(folder):
    if len(list((folder / "source").glob("*.json"))) < COUNT:
        fetch(folder / "source")
    data = sources(folder)
    part = folder / "traces.jsonl.part"
    with part.open("w", encoding="utf-8", newline="\n") as file:
        for key, raw in data.items():
            print(json.dumps(trace(key, raw["messages"]), ensure_ascii=False), file=file)
    part.replace(folder / "traces.jsonl")


def score(folder: Path, predictions: Path) -> dict[str, int | float]:
    rows = [json.loads(line) for line in predictions.read_text(encoding="utf-8").splitlines()]
    answers = {row["trace_id"]: row for row in rows}
    data = sources(folder)
    if len(rows) != COUNT or answers.keys() != data.keys():
        raise ValueError("Нужен один прогноз на каждый диалог")

    exact = near = covered = baseline = 0
    for key, raw in data.items():
        messages = raw["messages"]
        critical = raw["metadata"]["annotation"]["critical_error_step"]
        gold = next(i for i, m in enumerate(messages, 1) if m["step"] == critical)
        baseline += last_reply(messages) == gold
        answer = answers[key]
        step = answer["root_step"]
        if step is None or answer["status"] == "unresolved":
            continue
        if type(step) is not int or not 1 <= step <= len(messages):
            raise ValueError(f"Недопустимый номер шага в {key}")
        covered += 1
        exact += step == gold
        near += abs(step - gold) <= 1

    return dict(total=COUNT, covered=covered, coverage=covered / COUNT, exact=exact,
                exact_rate=exact / COUNT, within_one=near, within_one_rate=near / COUNT,
                last_reply_exact=baseline, last_reply_rate=baseline / COUNT)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("export").add_argument("folder", type=Path)
    evaluate = commands.add_parser("score")
    evaluate.add_argument("folder", type=Path)
    evaluate.add_argument("predictions", type=Path)
    args = parser.parse_args()
    if args.command == "export":
        export(args.folder)
    else:
        print(json.dumps(score(args.folder, args.predictions), indent=2))


if __name__ == "__main__":
    main()

"""TrajErrBench. Для авиакомпании добавьте --airline к командам export и score."""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

REVISION = "5b04f98b1995ec758d9aba70940d17bb7d2d169b"
SOURCE = f"https://raw.githubusercontent.com/THU-KEG/TrajDebug/{REVISION}/data/trajerrbench/"
DATASETS = {
    "retail": (76, "cb750b9e86e092437a8ba3c66eea30785e586651fe0980b3c5a3c7692da1ab8f"),
    "airline": (70, "e5744c3276bb69dbd3bd493b7b4675c0ac1ae3462e9f506cdf398b661e0bfeaa"),
}


def download(path):
    with urlopen(SOURCE + path, timeout=30) as response:
        return response.read()


def fetch(folder: Path, domain: str = "retail") -> None:
    count, _ = DATASETS[domain]
    prefix = f"en/tau2bench/{domain}_failed_gpt-5_"
    rows = (json.loads(line) for line in download("manifest.jsonl").splitlines())
    paths = [r["en_path"] for r in rows
             if r["source_benchmark"] == "tau2bench" and r["en_path"].startswith(prefix)]
    if len(set(paths)) != count or len(paths) != count:
        raise ValueError(f"В манифесте ожидалось {count} разных диалогов")
    folder.mkdir(parents=True, exist_ok=True)

    def save(path):
        target = folder / (sha256(path.encode()).hexdigest() + ".json")
        if not target.exists():
            part = target.with_suffix(".part")
            part.write_bytes(download(path))
            part.replace(target)

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(save, paths))


def sources(folder, domain="retail"):
    count, expected = DATASETS[domain]
    paths = sorted((folder / "source").glob("*.json"))
    if len(paths) != count:
        raise ValueError(f"Для {domain} нужен отдельный каталог с {count} диалогами")
    raw = {p.stem: p.read_bytes() for p in paths}
    digest = sha256(b"".join(key.encode() + data for key, data in raw.items()))
    if digest.hexdigest() != expected:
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


def export(folder, domain="retail"):
    count, _ = DATASETS[domain]
    source = folder / "source"
    if not (folder / "traces.jsonl").exists() and len(list(source.glob("*.json"))) < count:
        fetch(source, domain)
    data = sources(folder, domain)
    part = folder / "traces.jsonl.part"
    with part.open("w", encoding="utf-8", newline="\n") as file:
        for key, raw in data.items():
            print(json.dumps(trace(key, raw["messages"]), ensure_ascii=False), file=file)
    part.replace(folder / "traces.jsonl")


def score(folder: Path, predictions: Path, domain: str = "retail") -> dict[str, int | float]:
    rows = [json.loads(line) for line in predictions.read_text(encoding="utf-8").splitlines()]
    answers = {row["trace_id"]: row for row in rows}
    data = sources(folder, domain)
    total = len(data)
    if len(rows) != total or answers.keys() != data.keys():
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

    return dict(total=total, covered=covered, coverage=covered / total, exact=exact,
                exact_rate=exact / total, within_one=near, within_one_rate=near / total,
                last_reply_exact=baseline, last_reply_rate=baseline / total)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare = commands.add_parser("export")
    evaluate = commands.add_parser("score")
    for command in (prepare, evaluate):
        command.add_argument("folder", type=Path)
        command.add_argument("--airline", dest="domain", action="store_const", const="airline", default="retail")
    evaluate.add_argument("predictions", type=Path)
    args = parser.parse_args()
    if args.command == "export":
        export(args.folder, args.domain)
    else:
        print(json.dumps(score(args.folder, args.predictions, args.domain), indent=2))


if __name__ == "__main__":
    main()

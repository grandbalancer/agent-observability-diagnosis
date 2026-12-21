"""Повторная сверка фрагментов и слов запроса с файлами Junkie."""
import argparse
import json
import os
from pathlib import Path

from benchmarks.harness.adapters.junkie_documents import inspect_source
from benchmarks.harness.common import JUNKIE_COMMIT, sha256
from benchmarks.harness.corpus import Corpus
from benchmarks.harness.suite import agent_file, case_file


def checked(path, digest):
    data = path.read_bytes()
    if sha256(data) != digest:
        raise ValueError(f"Изменён файл {path.name}")
    return data


def rows(path, digest):
    return (json.loads(line) for line in checked(path, digest).splitlines() if line.strip())


def check(folder, corpus):
    summary = json.loads((folder / "summary.json").read_bytes())
    if not summary.get("verify_source"):
        raise ValueError(f"{folder.name} запущен без --verify-source")
    if corpus.digest != summary["corpus_sha256"]:
        raise ValueError("Корпус отличается от использованного в прогоне")
    cases = {r["id"]: r for r in rows(case_file(summary), summary["service_dev_sha256"])}
    fixtures = {r["id"]: r["fixture_id"] for r in rows(agent_file(summary), summary["agent_dev_sha256"])}
    hashes = json.loads(checked(folder / "trace-hashes.json", summary["trace_manifest_sha256"]))
    traces = {path.stem: path for path in (folder / "traces").glob("*.json")}
    if traces.keys() != hashes.keys() or len(traces) != summary["preflight"]["admitted"]:
        raise ValueError(f"{folder.name}. Список трейсов не совпал со сводкой")

    unavailable = excerpts = missing = 0
    for key, path in traces.items():
        saved = json.loads(checked(path, hashes[key]))
        case = cases[key]
        expected = None
        if case["trace_variant"].get("source_access", True):
            source = corpus.fixture(fixtures[case["agent_case"]["junkie_id"]])
            expected = inspect_source(corpus, saved["trace"], source)
        else:
            unavailable += 1
        if saved["source_manifest"] != expected:
            raise ValueError(f"{folder.name}, {key}. Снимок источника не совпал с архивом")
        for doc in (expected or {}).values():
            if "excerpt" in doc:
                excerpts += 1
                missing += doc["excerpt"]["page"] is None
    print(f"{folder.name}. Проверено трейсов {len(traces)}, без доступа к источнику {unavailable}. "
          f"Фрагментов без совпадения в исходном файле {missing} из {excerpts}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="+")
    archive = Path.home() / "Downloads" / f"junkie-{JUNKIE_COMMIT}.zip"
    parser.add_argument("--junkie", type=Path, default=os.getenv("JUNKIE_ZIP", str(archive)))
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    try:
        corpus = Corpus(args.junkie, args.cache)
        for folder in args.runs:
            check(folder, corpus)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))

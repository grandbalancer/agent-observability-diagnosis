"""Повтор трёх записанных серий из открытого dev Junkie. Сеть и оценщик не нужны."""
import argparse
import gzip
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from public_source import CODE, DIGEST, SNAPSHOTS, digest


def indexed(groups):
    result = {}
    for trace_id, (root, spans) in groups.items():
        attrs = root["attributes"]
        if attrs["dataset"] == "search" and attrs["variant"] == "Junkie":
            key = (attrs["series"], attrs["case"])
            if key in result:
                raise ValueError("Дублируется запрос в серии")
            result[key] = trace_id, spans
    return result


def signature(spans):
    # Идентификаторы привязаны к запуску, время и расход токенов к провайдеру.
    positions = {s["span_id"]: i for i, s in enumerate(spans)}
    skip = {"e2e_ms", "model", "input_tokens", "output_tokens", "cost_usd", "ttft_ms", "finish_reason",
            "langfuse.observation.model.name", "langfuse.observation.usage_details", "langfuse.observation.cost_details"}
    return [(s["name"], positions.get(s["parent_id"]), s["status"],
             {k: v for k, v in s["attributes"].items() if k not in skip}) for s in spans]


def archives_for(root, fixtures):
    from junkie.archive import build_archive

    env = json.loads((root / "eval/fixtures/environment.json").read_text())["fixtures"]
    docs = list(map(json.loads, (root / "eval/documents.jsonl").read_text().splitlines()))
    return {k: build_archive(root / "eval", docs, env[k]) for k in fixtures}


def replay(root, out):
    if digest(root) != DIGEST:
        raise ValueError("Нужны исходники и открытые данные Junkie на закреплённых версиях")
    sys.path.insert(0, str(root.resolve()))
    from junkie.run import search_rows
    from junkie.service import Service, QUERY_PROMPT, CHOOSE_PROMPT
    from junkie.telemetry import recording, run_scope
    from kt4.dashboard import traces
    from kt4.replay import RecordedModel

    snapshot, plans = (root / name for name in SNAPSHOTS)
    with ZipFile(snapshot) as archive:
        protocol = json.loads(archive.read("protocol.json"))
    frozen = json.loads(gzip.decompress(plans.read_bytes()))
    if protocol["split"] != "dev" or not protocol["git"] == frozen["source"] == CODE:
        raise ValueError("Исходный код и записи не совпадают")
    original = indexed(traces(snapshot))
    cases = list(map(json.loads, (root / "inputs.jsonl").read_text().splitlines()))
    archives = archives_for(root, {c["fixture_id"] for c in cases})
    rows = {}
    with TemporaryDirectory() as folder:
        with recording(Path(folder) / "spans.jsonl"):
            for i, plans in enumerate(frozen["trials"], 1):
                series = f"Junkie-{i:02}"
                with run_scope(series):
                    for case in cases:
                        steps = plans[case["id"]]
                        client = RecordedModel([{"trace": {"model_steps": steps}}])
                        row = next(search_rows([case], archives, Service, "Junkie", client, ingestion_timeout_s=120))
                        if client.remaining or len(client.calls) != len(steps) or not row["trace"]["complete"]:
                            raise ValueError("Состав вызовов модели или их входы изменились")
                        rows[series, case["id"]] = case, row
        repeated = indexed(traces(Path(folder)))

    if not original.keys() == rows.keys() == repeated.keys():
        raise ValueError("Изменился состав запусков")
    links = {}
    for key, (session, row) in rows.items():
        trace_id, before = original[key]
        _, after = repeated[key]
        if signature(before) != signature(after):
            raise ValueError(f"Поля спанов расходятся в {trace_id}")
        # Сохраняем ID исходного запуска, без локальных длительностей и признаков оценщика.
        links[trace_id] = key
        row["id"] = row["trace_id"] = trace_id
        row.pop("elapsed_ms")
        row.pop("llm_usage")
        by_id = {a["span_id"]: b["span_id"] for a, b in zip(after, before, strict=True)}
        for step in row["trace"]["calls"] + row["trace"]["model_steps"]:
            step["span_id"] = by_id[step["span_id"]]
            step.pop("duration_ms", None)

    out.mkdir(parents=True)
    prompts = [{"name": "query", "text": QUERY_PROMPT}, {"name": "choose", "text": CHOOSE_PROMPT}]
    with (out / "records.jsonl").open("w", encoding="utf-8") as file:
        for (series, _), (session, row) in rows.items():
            run = {"git_commit": CODE, "run_id": series, "prompts": prompts}
            record = {"run": run, "session": dict(session, id=row["id"]), "row": row}
            print(json.dumps(record, ensure_ascii=False, sort_keys=True), file=file)
    (out / "key.json").write_text(json.dumps(links, indent=2))
    print("Совпали поля спанов в", len(rows), "запусках")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    replay(args.root, args.out)

"""Карточки H0 из сохранённых запусков без отчётов диагноста."""
import argparse
import json
import re
from pathlib import Path

from benchmarks.datasets.service_eval.scripts.make_cards import INDEX_COLUMNS, catalog
from benchmarks.harness.adapters.junkie_schema import STEPS
from benchmarks.harness.common import json_bytes, sha256, write_json

# Только поля исходного запуска. Не копируем новые служебные поля автоматически.
FIELDS = set("""
    query context role content has_more result_doc_ids git_sha user_id now timezone index_version
    input output level status_message metadata prompt_version db attempts read_doc_ids results_count
    action filters order_by search_text selected_ids limit status error results doc_ids count
    doc_id title source uploaded_at format filename source_type doc_type content_date event gte lt ne
    schema template data prompt text parse_template answer_template parse_schema path sha256
    columns rows kind date
""".split())


def public(value):
    if isinstance(value, list):
        return [public(item) for item in value]
    if isinstance(value, str):
        # Техническое имя файла в учебном каталоге раскрывает механизм поломки.
        value = value.replace("_injection.", "_sample.")
        return re.sub(r"https?://\S+", "[ссылка]", value)
    if not isinstance(value, dict):
        return value
    result = {k: public(v) for k, v in value.items() if k in FIELDS}
    # Системная инструкция тоже может содержать текст документа.
    if "system" in value:
        result["system_sha256"] = sha256(value["system"].encode())
    for field in ("snippet", "document_excerpts"):
        if field in value:
            result[field + "_sha256"] = sha256(json_bytes(value[field]))
    return result


def card(artifact):
    trace = artifact["trace"]
    return {
        "complaint": public(artifact["request"]["complaint"]),
        "session": public(trace["session"]),
        "metadata": public(trace["metadata"]),
        "steps": {step: public(trace["spans"][step]) for step in STEPS if step in trace["spans"]},
        "final": public(trace["final"]),
        "source": public(catalog(artifact["source_manifest"])),
        "index": public(catalog(artifact["index_snapshot"], INDEX_COLUMNS)),
        "code_reference": public(artifact["code_reference"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--cases", nargs="+", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    manifest = (args.run / "trace-hashes.json").read_bytes()
    summary = json.loads((args.run / "summary.json").read_bytes())
    if sha256(manifest) != summary["trace_manifest_sha256"]:
        parser.error("Изменён манифест трейсов")
    hashes = json.loads(manifest)
    if len(set(args.cases)) != len(args.cases):
        parser.error("Список содержит повторные заявки")
    cards = []
    for name in args.cases:
        if name not in hashes or Path(name).name != name:
            parser.error(f"Неизвестная заявка {name}")
        data = (args.run / "traces" / f"{name}.json").read_bytes()
        if sha256(data) != hashes[name]:
            parser.error(f"Изменён трейс {name}")
        cards.append(card(json.loads(data)))

    if args.out.exists():
        parser.error("Укажите новую папку для карточек")
    args.out.mkdir(parents=True)
    for n, item in enumerate(cards, 1):
        write_json(args.out / f"card-{n:02}.json", item)


if __name__ == "__main__":
    main()

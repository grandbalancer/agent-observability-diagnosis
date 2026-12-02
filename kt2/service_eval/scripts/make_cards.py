"""Собрать одинаковые слепые карточки из артефактов dev-прогона КТ-3."""
import argparse
import csv
import io
import json
import random
from pathlib import Path

SERVICE = Path(__file__).resolve().parents[1]
SAMPLE = ("S01 S04 S21 S06 S09 S24 S11 S12 S13 S16 S17 S30 S33 S34 S36 S37 S38 S54 S39 S18").split()


SOURCE_COLUMNS = ["doc_id", "owner_id", "path", "format", "source_type", "uploaded_at", "searchable", "duplicate_of", "content_events"]
# Снимок индекса хранит только эти поля; пустые колонки path/source_type сбивали бы разметчика.
INDEX_COLUMNS = ["doc_id", "owner_id", "format", "uploaded_at", "searchable", "duplicate_of", "content_events"]


def catalog(rows, columns=SOURCE_COLUMNS):
    if rows is None:
        return None
    return {"columns": columns, "rows": [[key, *(row.get(c) for c in columns[1:])] for key, row in sorted(rows.items())]}


def make_cards(run, out, sample=None, prefix="A", shuffle=True):
    cases = {c["id"]: c for c in map(json.loads, (SERVICE / "dev.jsonl").read_text(encoding="utf-8").splitlines())}
    sample = list(sample or SAMPLE)
    if shuffle:
        random.Random(42).shuffle(sample)
    cards = []
    for n, key in enumerate(sample, 1):
        artifact = json.loads((run / "traces" / f"{key}.json").read_text(encoding="utf-8"))
        trace = artifact["trace"]
        steps = {}
        for step, span in trace["spans"].items():
            observed = {k: span[k] for k in ("input", "output", "level", "status_message") if k in span}
            metadata = span.get("metadata", {})
            observed["metadata"] = {k: metadata[k] for k in ("prompt_version", "index_version", "db", "attempts", "read_doc_ids", "results_count") if k in metadata}
            steps[step] = observed
        cards.append({"id": f"{prefix}{n:02}", "complaint": cases[key]["complaint"], "session": trace["session"],
                      "metadata": {k: trace["metadata"].get(k) for k in ("git_sha", "user_id", "now", "timezone", "index_version")},
                      "steps": steps, "final": trace["final"], "source": catalog(artifact["source_manifest"]),
                      "index": catalog(artifact["index_snapshot"], INDEX_COLUMNS), "code_reference": artifact["code_reference"]})
    out.mkdir(parents=True, exist_ok=True)
    encode = lambda obj: json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    (out / "blind_cards.jsonl").write_text("".join(encode(c) + "\n" for c in cards), encoding="utf-8")
    title = "Карточки пилота H0" if prefix != "A" else "Карточки независимой разметки"
    instruction = ("Запишите вид сбоя и первый неверный шаг." if prefix == "H" else
                   "Для каждого ID запишите вид сбоя, корневой шаг и готовность к проверке.")
    lines = [f"# {title}", "", instruction + " Поле null обозначает недоступное значение. Каталоги приведены в формате columns/rows.", ""]
    for card in cards:
        lines.extend([f"## {card['id']}", "", card["complaint"], ""])
        for field in ("session", "metadata", "steps", "final", "source", "index", "code_reference"):
            lines.extend([f"<details><summary>{field}</summary>", "", "````json", json.dumps(card[field], ensure_ascii=False, indent=1), "````", "", "</details>", ""])
    (out / "cards.md").write_text("\n".join(lines), encoding="utf-8")
    if prefix == "H":
        return
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["id", "failure_type", "root_step", "replay_readiness"])
    writer.writerows((c["id"], "", "", "") for c in cards)
    (out / "labels_template.csv").write_text(buf.getvalue(), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--out", type=Path, default=SERVICE / "annotation")
    parser.add_argument("--cases", nargs="+", help="Свой набор кейсов, например для пилота H0")
    parser.add_argument("--prefix", default="A", help="Префикс слепых ID")
    args = parser.parse_args()
    make_cards(args.run, args.out, args.cases, args.prefix, shuffle=not args.cases)

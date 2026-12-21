"""Сжать журнал и добавить к исходным поискам статус вложенного обращения к БД."""
import argparse
import gzip
import json
from pathlib import Path

from benchmarks.harness.adapters.junkie_telemetry import error_code, public_io
from benchmarks.harness.common import json_bytes, sha256
from .restore_path import records


def pack(folder, target):
    hashes = json.loads((folder / "trace-hashes.json").read_bytes())
    with gzip.open(target, "wb") as stream:
        for row in records(folder / "events.jsonl"):
            case = row["metadata"]["case_id"]
            if case in hashes and row["agents"]:
                data = (folder / "traces" / f"{case}.json").read_bytes()
                if sha256(data) != hashes[case]:
                    raise ValueError(f"Изменён трейс {case}")
                trace = json.loads(data)["trace"]
                agent = row["agents"][0]
                if agent["trace_id"] != trace["trace_id"]:
                    raise ValueError(f"Неверный trace_id у {case}")
                for span in agent["spans"]:
                    tool = trace["spans"][span["name"]]
                    db = tool["metadata"].get("db", {}).get("query")
                    if not db:
                        continue
                    span["db"] = {"input": public_io(db.get("input")), "level": db.get("level"),
                                  "status_message": error_code(db.get("status_message"))}
                    status = tool.get("output", {}).get("status")
                    if status in ("ok", "error"):
                        span["output"]["status"] = status
            stream.write(json_bytes(row) + b"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    pack(args.run, args.target)

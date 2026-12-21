import hashlib
import json
from pathlib import Path


HARNESS = Path(__file__).resolve().parent
ROOT = HARNESS.parent.parent
DATASETS = HARNESS.parent / "datasets"
AGENT_EVAL = DATASETS / "agent_eval"
SERVICE_EVAL = DATASETS / "service_eval"
JUNKIE_COMMIT = "8f890da7a2e0f978eaf2ae74bf4b448334a420fb"
SEED = 42


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def text_sha256(path):
    """Хеш текстового файла без учёта CRLF/LF, чтобы версия не зависела от ОС."""
    return sha256(path.read_bytes().replace(b"\r\n", b"\n"))


def json_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True).encode("utf-8")


def jsonl(path):
    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def prompt(name):
    path = HARNESS / "prompts" / f"{name}.md"
    return {"path": f"prompts/{name}.md", "sha256": text_sha256(path),
            "text": path.read_text(encoding="utf-8")}


PROMPTS = {name: prompt(name) for name in ("parse", "answer", "diagnose", "reference")}


def source_version():
    return sha256(json_bytes({
        p.relative_to(HARNESS).as_posix(): text_sha256(p) for p in HARNESS.rglob("*.py")
        if not p.name.startswith("test_")
    } | {p["path"]: p["sha256"] for p in PROMPTS.values()}))


def agent_version():
    files = ("agent.py", "common.py", "corpus.py", "query.py", "adapters/junkie_schema.py")
    return sha256(json_bytes({name: text_sha256(HARNESS / name) for name in files}
                            | {name: PROMPTS[name]["sha256"] for name in ("parse", "answer")}))


def bounded_history(context):
    start = 0
    while len(context) - start > 12 or len(json_bytes(context[start:])) > 8192:
        start += 1
        while start < len(context) and context[start]["role"] != "user":
            start += 1
    return context[start:]


def load_agent_inputs(row):
    return {key: row[key] for key in ("query", "user_id", "fixture_id", "now", "timezone", "context")}


def filename(path):
    return path.rsplit("/", 1)[-1]

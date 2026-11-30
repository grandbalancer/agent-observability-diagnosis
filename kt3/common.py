import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
KT3 = ROOT / "kt3"
AGENT_EVAL = ROOT / "kt2" / "agent_eval"
SERVICE_EVAL = ROOT / "kt2" / "service_eval"
JUNKIE_COMMIT = "8f890da7a2e0f978eaf2ae74bf4b448334a420fb"
SEED = 42
AGENT_MODEL = "junkie-ref-rules-v1"
SCHEMA = ["format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"]
STEPS = (
    "build_parse_prompt", "parse_query", "search_documents.rank", "search_documents",
    "build_answer_prompt", "compose_answer",
)
TYPES = dict(zip(STEPS, ("prompt", "model", "retrieval", "tool", "prompt", "model")))
GENERATIONS = {"parse_query", "compose_answer"}
TOOL_STEPS = {"search_documents", "search_documents.rank"}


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
    path = KT3 / "prompts" / f"{name}.md"
    return {"path": f"prompts/{name}.md", "sha256": text_sha256(path),
            "text": path.read_text(encoding="utf-8")}


PROMPTS = {name: prompt(name) for name in ("parse", "answer", "diagnose", "reference")}


def source_version():
    return sha256(json_bytes({
        p.name: text_sha256(p) for p in KT3.glob("*.py")
        if p.name != "test_kt3.py"
    } | {p["path"]: p["sha256"] for p in PROMPTS.values()}))


def agent_version():
    files = ("agent.py", "common.py", "corpus.py", "query.py")
    return sha256(json_bytes({name: text_sha256(KT3 / name) for name in files}
                            | {name: PROMPTS[name]["sha256"] for name in ("parse", "answer")}))


def bounded_history(context):
    start = 0
    while len(context) - start > 12 or len(json_bytes(context[start:])) > 8192:
        start += 1
        while start < len(context) and context[start]["role"] != "user":
            start += 1
    return context[start:]


def normalized_root(steps):
    return sorted(steps, key=STEPS.index)


def load_agent_inputs(row):
    return {key: row[key] for key in ("query", "user_id", "fixture_id", "now", "timezone", "context")}


def filename(path):
    return path.rsplit("/", 1)[-1]

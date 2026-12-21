"""Подготовка открытого прогона Junkie из GitHub Actions 49117253824."""
import argparse
import base64
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

CASES = Path(__file__).resolve().parents[2] / "datasets/agent_eval/dev.jsonl"
CODE = "305d6b4ce4db8e1573b943389190fd4444387b24"
DATA = "3657688fde433bf2b78ba9c309d6b0428670ab80"
CORPUS = "8f890da7a2e0f978eaf2ae74bf4b448334a420fb"
DIGEST = "c9d62ad710796b07b649b2e6e5158a048979b618a493ea1b5806f4c47227d915"
SOURCE = """
pyproject.toml uv.lock kt4/__init__.py kt4/dashboard.py kt4/replay.py
eval/kt3/__init__.py eval/kt3/common.py eval/kt3/contracts.py eval/kt3/evaluate.py
eval/kt3/ingestion.py eval/kt3/judge.py eval/kt3/search.py eval/kt3/telemetry.py eval/metrics/score.py
junkie/__init__.py junkie/archive.py junkie/openrouter.py junkie/retrieval.py junkie/rules.py
junkie/run.py junkie/schemas.py junkie/service.py junkie/telemetry.py junkie/prompts/choose.txt
junkie/prompts/metadata.txt junkie/prompts/query.txt
""".split()
SNAPSHOTS = ("kt4/results/dev-02.zip", "kt4/results/dev-plans.json.gz")
FIELDS = ("id", "query", "context", "now", "timezone", "user_id", "fixture_id")


def files(root):
    names = ["eval/documents.jsonl", "eval/ingestion/source_text.py", "eval/fixtures/environment.json",
             "eval/fixtures/headscale_injection.md", "eval/fixtures/user_b/apple.txt",
             "eval/fixtures/user_b/private_notes.md"]
    docs = (root / "eval/documents.jsonl").read_text().splitlines()
    return names + ["eval/" + json.loads(line)["path"] for line in docs]


def digest(root):
    check = sha256()
    for name in sorted([*SOURCE, *SNAPSHOTS, "inputs.jsonl", *files(root)]):
        check.update(name.encode() + b"\0" + sha256((root / name).read_bytes()).digest())
    return check.hexdigest()


def save(root, name, data):
    path = root / name
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("Путь за пределами каталога")
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_bytes(data)


def prepare(root, corpus, cases):
    root.mkdir(parents=True)
    with ZipFile(corpus) as archive:
        prefix = f"junkie-{CORPUS}/"
        name = "eval/documents.jsonl"
        save(root, name, archive.read(prefix + name))
        for name in files(root)[1:]:
            save(root, name, archive.read(prefix + name))
    with (root / "inputs.jsonl").open("w", encoding="utf-8") as stream:
        for case in map(json.loads, cases.read_text().splitlines()):
            print(json.dumps({k: case[k] for k in FIELDS}, ensure_ascii=False), file=stream)

    def download(name):
        rev = DATA if name in SNAPSHOTS else CODE
        url = f"repos/qrvmil/junkie/contents/{name}?ref={rev}"
        blob = subprocess.check_output(["gh", "api", url, "--jq", ".content"], timeout=90)
        save(root, name, base64.b64decode(blob))

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(download, [*SOURCE, *SNAPSHOTS]))
    if digest(root) != DIGEST:
        raise ValueError("Код или данные Junkie изменились")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--corpus", type=Path, required=True)
    parser.add_argument("--cases", type=Path, default=CASES)
    args = parser.parse_args()
    prepare(args.root, args.corpus, args.cases)

"""Локальное сравнение карточек. На диск записываются только хеши и оценки."""

import json
import os
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

REVISION = "953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e"
RANKS = Path(__file__).parent / "data/ranks.jsonl"


def key(pair):
    return sha256(json.dumps(pair, ensure_ascii=False).encode()).hexdigest()


def pairs(trace, cards):
    session = trace["session"]
    previous = [turn["content"] for turn in session["context"] if turn["role"] == "user"]
    question = " ".join(previous[-1:] + [session["query"]])
    return {c["doc_id"]: [question, c["title"] + " " + c["snippet"]] for c in cards}


def recorded(path=RANKS):
    if not path.exists():
        return {}
    rows = map(json.loads, path.read_text(encoding="utf-8").splitlines())
    return {r["key"]: r["logit"] for r in rows if r["revision"] == REVISION}


def local(items, model_path, python=sys.executable):
    # Отдельный интерпретатор позволяет оставить torch за пределами зависимостей КТ4.
    if not items:
        return {}
    if Path(model_path).resolve().name != REVISION:
        raise ValueError(f"Укажите каталог снимка BAAI/bge-reranker-v2-m3 {REVISION}")
    result = subprocess.run(
        [python, __file__, str(model_path)], input=json.dumps(items), text=True,
        stdout=subprocess.PIPE, timeout=1800, check=True, env=dict(os.environ, HF_HUB_OFFLINE="1",
            TRANSFORMERS_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1", TOKENIZERS_PARALLELISM="false")
    )
    return json.loads(result.stdout)


def score(items, folder):
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    torch.set_num_threads(5)
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(folder, local_files_only=True)
    model = AutoModelForSequenceClassification.from_pretrained(
        folder, use_safetensors=True, local_files_only=True
    ).eval().to(device)
    values = {}
    ordered = sorted(items, key=lambda k: (len(items[k][1]), items[k]))
    with torch.inference_mode():
        for start in range(0, len(ordered), 8):
            keys = ordered[start:start + 8]
            inputs = tokenizer([items[k] for k in keys], padding=True, truncation=True,
                               max_length=256, return_tensors="pt")
            logits = model(**inputs.to(device)).logits.flatten().cpu().tolist()
            for k, logit in zip(keys, logits, strict=True):
                values[k] = round(logit, 5)
    return values


if __name__ == "__main__":
    print(json.dumps(score(json.load(sys.stdin), sys.argv[1]), allow_nan=False))

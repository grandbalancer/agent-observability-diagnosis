"""Локальная оценка пары вопроса и карточки через Turion Jev 0.8B Q4_K_M."""

import json
import subprocess
import sys
from contextlib import closing
from hashlib import sha256
from pathlib import Path

REVISION = "f87b931c179edf65462c853b110e35e6bce09f55843585f8e7027460f6e4bb4f"
RANKS = Path(__file__).parent / "data/turion.jsonl"
TEMPERATURE = 1.2641144543984097
REPEAT_MAX_CHARS = 12000
CONTEXT = 1536
QUESTION = "Is this document relevant to the user's request? A shared word alone is insufficient."


def prompt(query, card):
    # Формат noul v2 и температура из turion-ai/turion-jev-0.8b-GGUF, ревизия 1b45882.
    system = ("You are a decision engine. Read the state, then answer the question by choosing "
              "exactly one option. Reply with the option code only.")
    turn = (f"Questions about this state:\n- {QUESTION}\n\n"
            f"State:\nUser request: {query}\nDocument title and excerpt: {card}\n\n"
            f"Question:\n{QUESTION}\nAnswer yes or no.\n\nOptions:\nA) yes\nB) no\n\n"
            "Answer with the code of one option (A to B).")
    if len(turn) <= REPEAT_MAX_CHARS:
        turn += "\n\nThe same request again:\n\n" + turn
    return (f"<|im_start|>system\n{system}<|im_end|>\n<|im_start|>user\n{turn}<|im_end|>\n"
            "<|im_start|>assistant\n<think>\n\n</think>\n\n")


def recorded(path=RANKS):
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as file:
        return {r["key"]: r["logit"] for r in map(json.loads, file) if r["revision"] == REVISION}


def local(items, model_path, python=sys.executable):
    if not items:
        return {}
    result = subprocess.run(
        [python, __file__, str(model_path)], input=json.dumps(items), text=True,
        stdout=subprocess.PIPE, timeout=1800, check=True
    )
    return json.loads(result.stdout)


def score(items, path):
    digest = sha256()
    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != REVISION:
        raise ValueError("Не совпал SHA-256 файла turion-jev-0.8b-Q4_K_M.gguf")

    from llama_cpp import Llama

    values = {}
    model = Llama(model_path=str(path), n_threads=2, n_threads_batch=2, n_ctx=CONTEXT,
                  n_batch=1024, n_gpu_layers=-1, logits_all=False, verbose=False)
    with closing(model):
        [yes] = model.tokenize(b"A", add_bos=False)
        [no] = model.tokenize(b"B", add_bos=False)
        for key, pair in items.items():
            tokens = model.tokenize(prompt(*pair).encode(), add_bos=False, special=True)
            if len(tokens) >= model.n_ctx():
                raise ValueError(f"Карточка {key} не помещается в контекст Turion")
            model.reset()
            model.eval(tokens)
            logits = model._ctx.get_logits_ith(-1)
            values[key] = round((logits[yes] - logits[no]) / TEMPERATURE, 5)
    return values


if __name__ == "__main__":
    print(json.dumps(score(json.load(sys.stdin), sys.argv[1]), allow_nan=False))

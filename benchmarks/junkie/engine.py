"""Локальный повтор поиска и формирования ответа без обращений к модели."""

import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from benchmarks.harness.common import JUNKIE_COMMIT, jsonl, sha256, text_sha256
from benchmarks.analysis.real_junkie import DOCUMENTS, SOURCE_HASH

from .prepare import COMMIT, load_code


class Divergence(ValueError):
    """Первое расхождение записи и повтора на той же версии."""

    def __init__(self, step, path, saved, repeated):
        super().__init__(f"При повторе отличается {path}")
        self.step = step
        self.path = path
        self.saved = saved
        self.repeated = repeated


def compare(step, path, saved, repeated):
    if saved == repeated:
        return
    if isinstance(saved, dict) and isinstance(repeated, dict):
        for key in sorted(saved.keys() & repeated.keys()):
            compare(step, f"{path}/{key}", saved[key], repeated[key])
    raise Divergence(step, path, saved, repeated)


def unpack(corpus_zip, root):
    if text_sha256(DOCUMENTS) != SOURCE_HASH:
        raise ValueError("Изменился манифест корпуса")
    documents = jsonl(DOCUMENTS)
    with ZipFile(corpus_zip) as archive:
        for doc in documents:
            path = root / doc["path"]
            data = archive.read(f"junkie-{JUNKIE_COMMIT}/eval/{doc['path']}")
            if sha256(data) != doc["sha256"]:
                raise ValueError(f"Изменился документ {doc['doc_id']}")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    return documents


class RecordedClient:
    def __init__(self, steps, change):
        self.steps = steps
        self.change = change
        self.calls = []

    def complete_json(self, messages, *, max_tokens, purpose):
        if len(self.calls) >= len(self.steps):
            raise ValueError(f"Нет записи {purpose}")
        saved = self.steps[len(self.calls)]
        if not isinstance(saved.get("output"), dict) or not isinstance(saved.get("input"), dict):
            raise ValueError(f"Нет входа или выхода {purpose}")
        if (purpose != saved.get("purpose") or purpose not in {"query", "choose"}
                or sha256(messages[0]["content"].encode()) != saved.get("prompt_sha256")):
            raise ValueError(f"Не совпал вызов или версия промпта {purpose}")
        incoming = json.loads(messages[-1]["content"])
        if self.change is not None and incoming != saved["input"]:
            raise ValueError(f"Для нового входа {purpose} нужен новый ответ модели")
        step = "build_parse_prompt" if purpose == "query" else "build_answer_prompt"
        compare(step, f"/model_steps/{len(self.calls)}/input", saved["input"], incoming)
        if "response_sha256" in saved:
            digest = saved["response_sha256"]
            if not isinstance(digest, str) or len(digest) != 64 or digest.strip("0123456789abcdef"):
                raise ValueError("Неверная контрольная сумма ответа модели")
            compare("parse_query" if purpose == "query" else "choose",
                    f"/model_steps/{len(self.calls)}/output_sha256", saved["output_sha256"], digest)
        self.calls.append(purpose)
        if purpose == "choose" and self.change and "choose" in self.change:
            doc_id = self.change["choose"]
            if doc_id not in {c["doc_id"] for c in saved["input"]["candidates"]}:
                raise ValueError("Файл отсутствовал среди кандидатов")
            return {"action": "open", "doc_id": doc_id}
        if purpose == "query" and self.change and "choose" not in self.change:
            return saved["output"] | self.change
        return saved["output"]


def verify_search(trace, pos, arguments, attempt):
    if pos >= len(trace["calls"]) or trace["calls"][pos]["name"] != "search_documents":
        raise ValueError("Не совпала последовательность инструментов")
    call = trace["calls"][pos]
    compare("search_arguments", f"/calls/{pos}/arguments", call["arguments"], arguments)
    fields = {"result_doc_ids": "ids", "has_more": "has_more", "after_filters": "after_filters"}
    for name, key in fields.items():
        if name in call.get("output", {}):
            compare("search_documents", f"/calls/{pos}/output/{name}", call["output"][name], attempt[key])


def verify(trace, result):
    if len(trace["model_steps"]) != len(result["trace"]["model_steps"]):
        raise ValueError("Не совпала последовательность вызовов модели")
    keys = ("name", "arguments", "status", "read_doc_ids", "filename_fallback", "error_code")
    original, repeated = trace["calls"], result["trace"]["calls"]
    if len(original) != len(repeated) or any(
        a.get(key) != b.get(key) for a, b in zip(original, repeated) for key in keys
    ):
        raise ValueError("Не совпали вызовы инструментов")
    for key in ("status", "action", "result_doc_ids", "has_more", "error_code"):
        if key not in trace["final"] and result.get(key) is not None:
            raise ValueError(f"В записи нет поля {key}")
        if result.get(key) != trace["final"].get(key) and any(
            c["name"] == "search_documents" and "result_doc_ids" not in c.get("output", {}) for c in original
        ):
            raise ValueError("Итог отличается, но в записи нет выдачи до сборки ответа")
        compare("answer", f"/final/{key}", trace["final"].get(key), result.get(key))


class Engine:
    def __init__(self, code: Path, corpus_zip: Path):
        self.folder = TemporaryDirectory()
        root = Path(self.folder.name)
        module, self.service = load_code(Path(code), root / "src")
        documents = unpack(corpus_zip, root)
        self.archive = module.build_archive(root, documents)
        self.matches = module._matches
        self.tokenize = module.tokenize
        self.units = module.units
        if any(self.archive.documents[d["doc_id"]]["searchable"] != d["searchable"] for d in documents):
            raise ValueError("Не удалось восстановить индекс")

    def run(self, trace: dict, change: dict | None = None, *, repair=None) -> dict:
        metadata = trace["metadata"]
        if not trace.get("model_steps"):
            raise ValueError("Нет записи модели")
        if (metadata.get("run_git_commit") != COMMIT or metadata.get("git_sha") not in (None, COMMIT)
                or metadata.get("fixture_id") != "base"):
            raise ValueError("Нужна версия и окружение full-02 base")
        if change is not None:
            if set(change) not in ({"query"}, {"filters"}, {"choose"}, {"filters", "query"}):
                raise ValueError("Нужна строка поиска, замена фильтра или выбор кандидата")
            self.run(trace)
            plan = trace["model_steps"][0]["output"]
            if plan["action"] != "search":
                raise ValueError("В исходном плане нет поиска")
            if "choose" in change and "choose" not in trace["spans"]:
                raise ValueError("В записи нет шага выбора")
            if "filters" in change:
                before, after = plan.get("filters", {}), change["filters"]
                if not isinstance(after, dict) or sum(
                    before.get(key) != after.get(key) for key in before.keys() | after.keys()
                ) != 1:
                    raise ValueError("Меняем только один фильтр")

        archive = self.archive.clone()
        if repair is not None:
            if change is None:
                self.run(trace)
            if len(repair) != 1:
                raise ValueError("За один запуск меняем текст одного файла")
            doc_id, text = next(iter(repair.items()))
            doc = archive.documents.get(doc_id)
            if not doc or doc["owner_id"] != metadata["user_id"] or not doc["searchable"]:
                raise ValueError("Файл недоступен")
            doc["text"] = text
            doc["terms"] = Counter(self.tokenize(Path(doc["path"]).name + " " + text))
            doc["length"] = sum(doc["terms"].values())
        search = archive.search
        attempts = []

        def record_search(**args):
            found = search(**args)
            count = sum(self.matches(archive.documents[i], args["filters"]) for i in found["read_doc_ids"])
            attempts.append({"ids": [item["doc_id"] for item in found["results"]],
                             "has_more": found["has_more"], "after_filters": count,
                             "filename_fallback": args.get("fuzzy_filename", False)})
            if change is None and repair is None:
                # До choose, чтобы ошибка выдачи не выглядела сменой входа модели.
                calls = agent.tool_calls
                verify_search(trace, len(calls) - 1, calls[-1]["arguments"], attempts[-1])
            return found

        archive.search = record_search
        client = RecordedClient(trace["model_steps"], change)
        agent = self.service(archive, "Junkie", client)
        session = trace["session"]
        result = agent.query(session["query"], metadata["user_id"], metadata["now"],
                             metadata["timezone"], session["context"])
        if result["status"] != "ok":
            raise ValueError("Ошибка локального запуска")
        if change and "choose" in change and "choose" not in client.calls:
            raise ValueError("Шаг выбора не был вызван")
        if change is None and repair is None:
            verify(trace, result)
        return {"action": result["action"], "result_doc_ids": result["result_doc_ids"],
                "has_more": result.get("has_more"), "attempts": attempts}

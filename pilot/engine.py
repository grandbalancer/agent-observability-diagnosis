"""Локальный повтор поиска и формирования ответа без обращений к модели."""

import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from kt3.common import JUNKIE_COMMIT, jsonl, sha256, text_sha256
from kt4.real_junkie import DOCUMENTS, SOURCE_HASH

from .prepare import COMMIT, load_code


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
                or sha256(messages[0]["content"].encode()) != saved.get("prompt_sha256")
                or json.loads(messages[-1]["content"]) != saved["input"]):
            raise ValueError(f"Изменился вход {purpose}")
        self.calls.append(purpose)
        if purpose == "choose" and self.change and "choose" in self.change:
            doc_id = self.change["choose"]
            if doc_id not in {c["doc_id"] for c in saved["input"]["candidates"]}:
                raise ValueError("Файл отсутствовал среди кандидатов")
            return {"action": "open", "doc_id": doc_id}
        if purpose == "query" and self.change and "choose" not in self.change:
            return saved["output"] | self.change
        return saved["output"]


def verify(trace, result, attempts):
    if len(trace["model_steps"]) != len(result["trace"]["model_steps"]):
        raise ValueError("Не совпала последовательность вызовов модели")
    keys = ("name", "arguments", "status", "read_doc_ids", "filename_fallback", "error_code")
    original, repeated = trace["calls"], result["trace"]["calls"]
    if len(original) != len(repeated) or any(
        a.get(key) != b.get(key) for a, b in zip(original, repeated) for key in keys
    ):
        raise ValueError("Не совпали вызовы инструментов")
    searches = [call for call in original if call["name"] == "search_documents"]
    fields = {"result_doc_ids": "ids", "has_more": "has_more", "after_filters": "after_filters"}
    for call, attempt in zip(searches, attempts, strict=True):
        saved = call.get("output", {})
        for name, key in fields.items():
            if name in saved and saved[name] != attempt[key]:
                raise ValueError(f"Не совпала выдача поиска {name}")
    for key in ("status", "action", "result_doc_ids", "has_more", "error_code"):
        if result.get(key) != trace["final"].get(key):
            raise ValueError(f"Не совпал итог {key}")


class Engine:
    def __init__(self, code: Path, corpus_zip: Path):
        self.folder = TemporaryDirectory()
        root = Path(self.folder.name)
        module, self.service = load_code(Path(code), root / "src")
        documents = unpack(corpus_zip, root)
        self.archive = module.build_archive(root, documents)
        self.matches = module._matches
        self.tokenize = module.tokenize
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
            verify(trace, result, attempts)
        return {"action": result["action"], "result_doc_ids": result["result_doc_ids"],
                "has_more": result.get("has_more"), "attempts": attempts}

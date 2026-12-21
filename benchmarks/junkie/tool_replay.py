"""Локальный повтор search_documents для full-01. В этом архиве нет записей модели."""

import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from benchmarks.harness.common import sha256

from .checks import date_change
from .engine import unpack
from .prepare import FILES

COMMIT = "cc92f4e0854b919e4067674bddd52fdc3aa4f30a"
SOURCES = {
    "junkie/archive.py": "0d70c3dcce0bfba64041e0b0f2a5897be7d083c97e796a1272a6b968d235e8b9",
    "junkie/rules.py": FILES["junkie/rules.py"],
    "eval/ingestion/source_text.py": FILES["eval/ingestion/source_text.py"],
}


def prepare(folder: Path, source: Path | None = None):
    for name, digest in SOURCES.items():
        if source is None:
            url = f"repos/qrvmil/junkie/contents/{name}?ref={COMMIT}"
            gh = shutil.which("gh")
            if not gh:
                raise RuntimeError("Для загрузки исходников нужен GitHub CLI")
            data = subprocess.check_output([gh, "api", url, "-H", "Accept: application/vnd.github.raw+json"],
                                           timeout=60)
        else:
            data = (Path(source) / name).read_bytes()
        if sha256(data) != digest:
            raise ValueError(f"Не совпал SHA-256 файла {name}")
        path = Path(folder) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=path.parent) as temp:
            copy = Path(temp) / path.name
            copy.write_bytes(data)
            copy.replace(path)


def one_typo(left, right):
    """Замена, пропуск, вставка или перестановка двух соседних букв."""
    if len(left) > len(right):
        left, right = right, left
    if left == right or len(right) - len(left) > 1:
        return False
    pos = next((i for i, (a, b) in enumerate(zip(left, right)) if a != b), len(left))
    if len(left) < len(right):
        return left[pos:] == right[pos + 1:]
    return (left[pos + 1:] == right[pos + 1:] or
            left[pos:pos + 2] == right[pos:pos + 2][::-1] and left[pos + 2:] == right[pos + 2:])


def correction(trace, call, documents, policy, rules):
    query = trace["session"]["query"]
    filters = call["arguments"]["filters"]
    wanted = filters.get("filename")
    if wanted and query.strip() == wanted:
        names = [Path(documents[key]["path"]).name for key in call["read_doc_ids"]]
        if not re.match(r"^\d{3}_", wanted):
            names = [re.sub(r"^\d{3}_", "", name) for name in names]
        candidates = [name for name in names if Path(name).suffix == Path(wanted).suffix and one_typo(wanted, name)]
        if wanted not in names and len(candidates) == 1:
            return {"filename": candidates[0]}
    if policy == "current" and not re.search(r"прошл|предыдущ|last year|previous", query, re.IGNORECASE):
        shift = date_change(trace, query, filters)
        if shift:
            meta = trace["metadata"]
            expected = rules.parse_query(query, meta["now"], meta["timezone"])["filters"].get("uploaded_at")
            if expected == shift[1]["filters"]["uploaded_at"]:
                return {"uploaded_at": expected}
    return {}


def observation(scope, reason, before=None, change=None, after=None):
    kind = None
    if change:
        kind = "filename" if "filename" in change else "year"
    found = bool(after and after["result_doc_ids"])
    if found:
        reason += " После замены фильтра появились файлы. Вход и выход модели не записаны."
    elif after:
        reason += " Выдача осталась пустой."
    return {"scope": scope, "status": "probable" if found else "unresolved",
            "step": "search_documents" if found else None, "kind": kind, "reason": reason,
            "before": before, "change": change or {}, "after": after}


def has_search(trace):
    calls = trace["calls"]
    names = [call["name"] for call in calls]
    return (trace.get("complete") and trace["final"]["status"] == "ok"
            and names in (["search_documents"], ["search_documents", "get_document"])
            and all(call["status"] == "ok" for call in calls))


def verify_open(call, final, ids):
    # В ответе остался один открытый документ. Остальную страницу сверить нельзя.
    if (not ids or call["arguments"]["doc_id"] != ids[0] or call["read_doc_ids"] != ids[:1]
            or final["result_doc_ids"] != ids[:1] or final["action"] != "search" or final["has_more"]):
        raise ValueError("Первый файл не совпал с открытым")


class ToolReplay:
    def __init__(self, code: Path, corpus_zip: Path):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            prepare(root, code)
            # Две версии archive.py в одном процессе. Извлечение текста у них одинаковое.
            (root / "junkie").rename(root / "junkie_full01")
            for package in ("junkie_full01", "eval", "eval/ingestion"):
                (root / package / "__init__.py").touch()
            sys.path.insert(0, folder)
            try:
                from junkie_full01 import archive, rules
            finally:
                sys.path.pop(0)
            self.rules = rules
            self.archive = archive.build_archive(root, unpack(corpus_zip, root))

    def search(self, call, user_id, change, cards=None):
        args = call["arguments"]
        filters = args["filters"] | change
        page = self.archive.search(query=args["query"], filters=filters, user_id=user_id,
                                   order_by=args["order_by"], limit=args["limit"])
        if page["read_doc_ids"] != call["read_doc_ids"]:
            raise ValueError("Список прочитанных файлов не совпал с трейсом")
        if cards is not None:
            visible = [{k: row[k] for k in ("doc_id", "title", "snippet")} for row in page["results"]]
            if cards != visible:
                raise ValueError("Карточки выдачи не совпали с ответом агента")
        return {"result_doc_ids": [row["doc_id"] for row in page["results"]], "has_more": page["has_more"]}

    def run(self, trace, year_policy="unknown"):
        meta = trace["metadata"]
        if (meta["run_git_commit"] != COMMIT or meta.get("git_sha") not in (None, COMMIT)
                or meta.get("fixture_id") != "base"):
            raise ValueError("Нужна версия и окружение full-01 base")
        if year_policy not in {"unknown", "current"}:
            raise ValueError("Ожидается политика года unknown или current")
        if not has_search(trace):
            return observation("unavailable", "Нет отдельного успешного вызова поиска.")
        calls, final = trace["calls"], trace["final"]
        call = calls[0]
        cards = trace.get("cards") if len(calls) == 1 else None
        before = self.search(call, meta["user_id"], {}, cards)
        ids = before["result_doc_ids"]
        if len(calls) == 2:
            verify_open(calls[1], final, ids)
            return observation("first", "Проверено только первое место выдачи.", before)
        if any(final[k] != v for k, v in before.items()) or final["action"] != ("search" if ids else "no_result"):
            raise ValueError("Исходная выдача поиска не совпала с ответом агента")
        if ids:
            return observation("page", "Выдача воспроизведена.", before)
        change = correction(trace, call, self.archive.documents, year_policy, self.rules)
        if not change:
            return observation("page", "Пустая выдача воспроизведена, оснований для замены нет.", before)
        after = self.search(call, meta["user_id"], change)
        reason = ("Только одно имя файла можно получить одной правкой." if "filename" in change
                  else "Год не указан. По настройке взяли год обращения.")
        return observation("page", reason, before, change, after)

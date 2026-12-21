import io
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from copy import deepcopy
from html.parser import HTMLParser
from math import log
from pathlib import Path
from zipfile import ZipFile

from .common import AGENT_EVAL, JUNKIE_COMMIT, filename, json_bytes, jsonl, sha256, write_json


class HTMLText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"head", "script", "style"}:
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in {"head", "script", "style"}:
            self.hidden = max(0, self.hidden - 1)

    def handle_data(self, data):
        if not self.hidden and data.strip():
            self.parts.append(data.strip())


def extract(data, path):
    ext = Path(path).suffix.lower()
    if ext == ".pdf":
        from pypdf import PdfReader

        return [page.extract_text() or "" for page in PdfReader(io.BytesIO(data)).pages]
    if ext in {".docx", ".pptx"}:
        with ZipFile(io.BytesIO(data)) as archive:
            files = ["word/document.xml"] if ext == ".docx" else sorted(
                name for name in archive.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)
            )
            return [" ".join(node.text or "" for node in ET.fromstring(archive.read(name)).iter()
                             if node.tag.endswith("}t")) for name in files]
    text = data.decode("utf-8-sig")
    if ext == ".html":
        parser = HTMLText()
        parser.feed(text)
        return parser.parts
    return [text]


STOP = set(("что какой какие где почему это для про при мой моя мои как на в и из с по к "
            "от найди найди покажи открой нужна нужны нужен есть дать дай у нас мне ли "
            "только все всех документ документы файл файлы сохраненные сохранённые "
            "инструкция правила был была было то тот эту these what was in the is of on how "
            "to for a and left needs was разрешены проверки действия робота описано лишний").split())
ALIASES = {
    "яблочный": "яблоко", "яблоками": "яблоко", "яблоки": "яблоко",
    "шарлотка": "пирог", "шарлотки": "пирог", "леробота": "lerobot",
    "эпизод": "episode", "записанный": "record", "recording": "record", "records": "record",
    "обучение": "training", "обучения": "training", "игнорирует": "ignore",
    "лекторский": "лекция", "воркшоп": "workshop", "леробот": "lerobot",
    "мл1": "ml1", "экзамен": "exam", "матстату": "матстат",
    "elective": "выбору", "replacement": "замене", "form": "заявление",
    "лабораторная": "lab", "лаборатории": "lab", "подключение": "подключ",
    "подключиться": "подключ", "источников": "источник", "курсовой": "курсов",
    "курсовых": "курсов", "тейлора": "тейлор",
}


def words(text, semantic=True):
    text = re.sub(r"([a-zа-яё])([A-ZА-ЯЁ])", r"\1 \2", text)
    tokens = re.findall(r"[^\W_]+", text.casefold())
    if semantic:
        return [ALIASES.get(word, word) for word in tokens if word not in STOP and len(word) > 1]
    return [word for word in tokens if word not in STOP and len(word) > 1]


def compact(text):
    return " ".join(text.split())


def in_range(value, limits):
    return bool(value and ("gte" not in limits or value >= limits["gte"])
                and ("lt" not in limits or value < limits["lt"]))


def matches(doc, filters):
    for key, value in filters.items():
        if key == "filename":
            title = filename(doc["path"]).casefold()
            if value.casefold() not in {title, re.sub(r"^\d{3}_", "", title)}:
                return False
        elif key == "content_date":
            if not any((not value.get("event") or event["kind"] == value["event"])
                       and in_range(event["date"], value) for event in doc.get("content_events", [])):
                return False
        elif key == "uploaded_at":
            if not in_range(doc.get(key), value):
                return False
        elif doc.get(key) != value:
            return False
    return True


class Corpus:
    def __init__(self, path, cache=None):
        self.docs = {row["doc_id"]: row for row in jsonl(AGENT_EVAL / "documents.jsonl")}
        self.fixtures = json.loads((AGENT_EVAL / "fixtures" / "environment.json").read_text(
            encoding="utf-8"))["fixtures"]
        entries = list(self.docs.values())
        for fixture in self.fixtures.values():
            entries.extend(fixture.get("additional_documents", []))
            entries.extend(d for d in fixture.get("document_overrides", {}).values() if "path" in d)
        entries = {d["path"]: d for d in entries if d.get("searchable", True)}
        from pypdf import __version__ as pdf_version

        self.pdf_version = pdf_version
        self.digest = sha256(json_bytes({p: d["sha256"] for p, d in entries.items()}))
        fingerprint = {"corpus": self.digest, "pdf": pdf_version,
                       "extractor": sha256(Path(__file__).read_bytes())}
        self.pages = {}
        self.terms = {}
        cached = {}
        if cache and cache.is_file():
            record = json.loads(cache.read_text(encoding="utf-8"))
            if record.get("fingerprint") == fingerprint:
                cached = record["pages"]

        def read_pages(read):
            for name, doc in entries.items():
                data = read(name)
                if sha256(data) != doc["sha256"]:
                    raise ValueError(f"SHA-256 корпуса не совпал: {name}")
                self.pages[name] = cached[name] if name in cached else extract(data, name)

        if path.is_dir():
            eval_root = path / "eval" if (path / "eval").is_dir() else path
            read_pages(lambda name: (eval_root / name).read_bytes())
        else:
            with ZipFile(path) as archive:
                roots = {name.split("/")[0] for name in archive.namelist()}
                if len(roots) != 1 or not next(iter(roots)).endswith(JUNKIE_COMMIT):
                    raise ValueError("Нужен архив закреплённого коммита Junkie")
                prefix = next(iter(roots)) + "/eval/"
                read_pages(lambda name: archive.read(prefix + name))
        if cache and not cached:
            write_json(cache, {"fingerprint": fingerprint, "pages": self.pages})
        for name, pages in self.pages.items():
            title = filename(name)
            full_text = " ".join(pages)
            self.terms[name] = {
                "semantic": Counter(words(full_text)),
                "lexical": Counter(words(full_text, False)),
                "first_page": Counter(words(pages[0] if pages else "")),
                "title": set(words(title)),
            }

    def fixture(self, fixture_id):
        fixture = self.fixtures[fixture_id]
        docs = deepcopy(self.docs)
        for doc_id, updates in fixture.get("document_overrides", {}).items():
            docs[doc_id].update(updates)
        docs.update({doc["doc_id"]: deepcopy(doc) for doc in fixture.get("additional_documents", [])})
        return docs

    def snippet(self, doc, query):
        pages = self.pages.get(doc["path"], [])
        query_words = set(words(query))
        best_score, best = -1, ""
        for page in pages:
            if not page.strip():
                continue
            # Только фрагменты документа. Слова из запроса не вставляются в цитату.
            for part in re.split(r"\n\s*\n|(?<=[.!?])\s+", page):
                score = len(query_words.intersection(words(part[:1000])))
                if score > best_score:
                    best_score, best = score, compact(part)
                if query_words and score == len(query_words):
                    return best[:240]
            if not query_words or (best_score > 0 and len(pages) > 50):
                break
        return best[:240] or filename(doc["path"])

    def rank(self, docs, query, selected, order_by, *, lexical=False, fuzzy=True, title=True,
             first_page=False, top_k=None, english_only=False, exact_filename=False):
        if selected:
            return [doc_id for doc_id in selected if doc_id in docs]
        if not query:
            ids = sorted(docs)
            if order_by == "uploaded_at_desc":
                ids.sort(key=lambda doc_id: docs[doc_id]["uploaded_at"] or "", reverse=True)
            return ids
        query_words = set(words(query, not lexical))
        query_name = query.strip().casefold()
        file_query = exact_filename or bool(re.search(r"\.[a-z0-9]{2,5}$", query_name))
        scored = []
        for doc_id, doc in docs.items():
            name = filename(doc["path"]).casefold()
            if english_only and re.search(r"[а-яё]", name):
                continue
            base_name = re.sub(r"^\d{3}_", "", name)
            if file_query:
                if not title:
                    continue
                if query_name in {name, base_name}:
                    score = 100.0
                elif fuzzy and not exact_filename:
                    from difflib import SequenceMatcher

                    score = SequenceMatcher(None, query_name, base_name).ratio()
                    if score < 0.87:
                        continue
                else:
                    continue
            else:
                tokens = self.terms[doc["path"]]
                field = "first_page" if first_page and doc["format"] == "pdf" else "lexical" if lexical else "semantic"
                fields = tokens[field]
                name_hits = query_words & tokens["title"] if title else set()
                hits = query_words & fields.keys()
                min_hits = len(query_words) if lexical else min(2, len(query_words))
                if not query_words:
                    continue
                if len(hits | name_hits) < min_hits:
                    continue
                score = 3 * len(name_hits) + sum(1 + min(log(fields[k]), 1.5) / 3 for k in hits)
                if len(query_words) > 3 and hits:
                    score += len(hits) ** 2 / 3
            scored.append((-score, doc_id))
        scored.sort()
        if file_query and scored and scored[0][0] == -100.0:
            scored = [item for item in scored if item[0] == -100.0]
        elif scored and not file_query:
            best = -scored[0][0]
            scored = [item for item in scored if -item[0] >= best * (0.77 if len(query_words) >= 5 else 0.62)]
        return [doc_id for _, doc_id in scored[:top_k]]

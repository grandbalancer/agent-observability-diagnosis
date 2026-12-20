"""Связать предложение с проверенным изменением и показать риск для исходной выдачи."""

from .content import WINDOW


def fragment(engine, doc_id, terms):
    """Самый полный фрагмент по разным основам слов. Повтор одного слова ничего не добавляет."""
    tokens = engine.tokenize(engine.archive.documents[doc_id]["text"])
    window, best = {}, {}
    for pos, word in enumerate(tokens):
        if word not in terms:
            continue
        window[word] = pos
        window = {w: p for w, p in window.items() if pos - p < WINDOW}
        if len(window) > len(best):
            best = window.copy()
    return dict(candidate=doc_id, terms=sorted(best), offset=min(best.values(), default=None))


def check_candidate(engine, report, item, trial):
    page = report["before"]["result_doc_ids"]
    changed = trial["after"]["result_doc_ids"]
    words = [trial["change"]["query"], *report["plan"].get("terms", {}).values()]
    terms = {w for w in engine.tokenize(" ".join(words)) if len(w) >= 3}
    if not page or not changed or len(terms) < 3:
        return
    fragments = {doc: fragment(engine, doc, terms) for doc in dict.fromkeys(page + changed)}
    sizes = {doc: len(hit["terms"]) for doc, hit in fragments.items()}
    best = max(sizes, key=sizes.get)
    if sizes[best] < 3 or list(sizes.values()).count(sizes[best]) != 1:
        return
    if best == page[0]:
        item["reason"] += " Самый полный фрагмент по словам запроса уже на первом месте."
        item["next"] = f"Сначала проверить исходный файл {best}."
        item["evidence"]["original_fragment"] = fragments[best]
        item["status"] = "unresolved"
    elif best == changed[0] and best not in page and item["evidence"].get("candidate"):
        item.update(reason=f"После расширения запроса на первое место вышел {best}. "
                           "В нём больше разных слов запроса в одном фрагменте, чем в остальных файлах.",
                    next=f"Сверить фрагмент {best} с вопросом пользователя.",
                    evidence=fragments[best])


def review(report, engine):
    step = report["root_step"]
    if not step or not report["before"]:
        return
    item = next(f for f in report["findings"] if f["step"] == step and f["status"] == "probable")
    trials = {t["kind"]: t for t in report["trials"] if t.get("after") and t["effect"] in {"changed", "returned"}}
    if "recovered_terms" in item["evidence"]:
        doc = item["evidence"]["doc_id"]
        report["recommendation"] = next((kind for kind, t in trials.items()
                                         if kind.startswith("pdf_repair") and doc in t["after"]["result_doc_ids"]), None)
    elif report.get("recommendation") == "without_type":
        trial = trials.get("without_type")
        if not trial:
            report["recommendation"] = None
            return
        lost = sorted(set(report["before"]["result_doc_ids"]) - set(trial["after"]["result_doc_ids"]))
        if lost:
            item["status"] = "unresolved"
            item["evidence"]["lost"] = lost
            item["reason"] += " Из выдачи исчезли " + ", ".join(lost) + "."
            item["next"] = "Проверить новый файл отдельно. Сохранить фильтр до проверки исходной выдачи."
    elif step == "search_documents.rank":
        trial = trials.get("mixed")
        report["recommendation"] = None
        if trial:
            check_candidate(engine, report, item, trial)
            if item["evidence"].get("candidate") in trial["after"]["result_doc_ids"]:
                report["recommendation"] = "mixed"
    if item["status"] == "unresolved":
        report.update(status="unresolved", root_step=None, recommendation=None)

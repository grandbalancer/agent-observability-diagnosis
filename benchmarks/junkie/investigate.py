"""Проверки на одном трейсе. Вход модели и оценка результата разделены."""

from diagnose.core import decision
from benchmarks.harness.common import json_bytes, sha256

from . import turion
from .checks import change_for, expectation, inspect_steps
from .choice import choice_finding
from .constraints import constraint_probe
from .content import content_finding
from .diagnose import locate, observe, outcome, references
from .engine import Divergence
from .index import index_finding
from .prepare import FILES
from .report import NEXT, REASONS
from .search import comparison, inputs, ranking_finding, variants
from .settings import settings


def constraint(trace, engine, before, target, policy, plan):
    fallback = change_for(trace, target, None)
    probe = constraint_probe(trace, engine, before, policy)
    if fallback and (not probe or fallback[0] == "selection"):
        kind, change = fallback
        if kind == "year" or kind == "selection" and target["basis"] == "history":
            return
        probe = dict(kind=kind, change=change, reason=REASONS[kind], next=NEXT[kind], evidence={})
    if not probe:
        return
    kind = probe["kind"]
    change = probe["change"]
    trial = dict(kind=kind, change=change, after=engine.run(trace, change))
    effect = outcome(before, trial["after"], target)
    confirmed = effect == "returned" or (
        effect == "changed" and kind in {"year", "duplicate", "explicit", "empty_filter", "unsupported_filter"}
    )
    if kind in {"unsupported_filter", "empty_filter", "year", "duplicate"}:
        confirmed = confirmed and bool(trial["after"]["result_doc_ids"])
    trials = [trial]
    step = "choose" if kind == "selection" else "parse_query"
    if kind == "unsupported_filter":
        probe["next"] = "Согласовать типы в промпте разбора и в правилах индексации."
        value = probe["evidence"]["actual"]
        prompt = trace["spans"]["parse_query"].get("metadata", {}).get("prompt_sha256")
        if prompt == FILES["junkie/prompts/query.txt"]:
            text = (engine.archive.root / "src/junkie/prompts/query.txt").read_text(encoding="utf-8")
            if value in text:
                step = "metadata"
                probe["reason"] += f" При этом {value} есть в подсказке к запросу."
        # Отдельно проверяем язык при исходном фильтре и после его снятия.
        args = trace["spans"]["parse_query"]["output"]
        options = variants(trace, engine, plan)
        if options and not args.get("open_first") and probe["evidence"]["after_count"]:
            query = options[1]["query"]
            for label, fields in (("mixed", {}), ("filter_mixed", change)):
                patch = dict(fields, query=query)
                trials.append(dict(kind=label, change=patch, after=engine.run(trace, patch)))
            probe["reason"] += " Снятие фильтра открывает поиск. Релевантность результатов проверяется отдельно."
    if kind == "year":
        probe["next"] = "Сверить год обращения с правилом проекта для неполной даты."
    elif kind == "duplicate":
        probe["next"] = NEXT[kind]
    elif kind == "explicit":
        probe["next"] = "Проверить разбор явного условия на запросах с тем же фильтром."
    if target and target["basis"] in {"name", "complaint"} and effect != "returned":
        confirmed = False
    if effect == "unchanged":
        probe["reason"] += " Замена не повлияла на итог."
    return dict(step=step, status="probable" if confirmed else "unresolved",
                reason=probe["reason"], next=probe["next"], evidence=probe["evidence"], trials=trials)


def second_opinion(content, options, judge):
    scores = judge(inputs(options)) if callable(judge) else judge
    compared = comparison(options, scores)
    if not compared or not all(compared):
        return
    maxima = [max(page.values()) for page in compared]
    content["evidence"]["turion"] = {"max_logits": maxima, "revision": turion.REVISION}
    if max(maxima) < 0:
        content["status"] = "probable"
        content["reason"] += " Turion отклонила все карточки исходной и расширенной выдачи."


def search_findings(trace, engine, before, plan, scores, report, scorer, judge):
    args = trace["spans"].get("parse_query", {}).get("output", {})
    if not before["attempts"] or args.get("action") != "search":
        return
    options = variants(trace, engine, plan)
    checks = []
    compared = []
    if options:
        old, mixed = options
        if old["ids"] != before["attempts"][0]["ids"]:
            raise ValueError("Исходная пятёрка не совпала с повтором")
        change = {"query": mixed["query"]}
        trial = dict(kind="mixed", change=change, ids=mixed["ids"], after=None)
        if args.get("open_first") and len(mixed["ids"]) > 1:
            trial["scope"] = "candidates"
        else:
            trial["after"] = engine.run(trace, change)
        checks.append(trial)
        if not args.get("open_first"):
            if scorer:
                scores = scorer(inputs(options))
            compared = comparison(options, scores)
            if not compared:
                report["missing"].append("Нет локальных оценок BGE для этой пары выдач")
            else:
                trial["logits"] = compared
    intent = plan.get("intent", {})
    choice = choice_finding(trace, engine, before, options)
    if choice and "change" in choice:
        change = choice.pop("change")
        checks.append(dict(kind="selection", change=change, after=engine.run(trace, change)))
    index = index_finding(trace, engine, before, plan)
    ranking = ranking_finding(engine, intent, options, compared)
    content = content_finding(trace, engine, before, intent)
    if ranking and ranking["status"] == "probable":
        content = None
    elif (content and content["status"] == "unresolved" and intent.get("task") == "artifact"
          and options and judge):
        second_opinion(content, options, judge)
    findings = [item for item in (choice, index, ranking, content) if item]
    report["trials"].extend(checks)
    for found in findings:
        report["trials"].extend(found.pop("trials", []))
    return findings


def inspect_replay(trace, engine, plan, scores, report, policy, scorer, judge):
    before = engine.run(trace)
    report["before"] = before
    target = expectation(trace, engine, report["expected_doc"])
    report["target"] = target
    report["location"] = locate(trace, engine, before, target)
    if target and target["basis"] in {"complaint", "name"} and report["location"] == "present":
        return
    probe = constraint(trace, engine, before, target, policy, plan)
    if probe:
        report["trials"].extend(probe.pop("trials"))
        report["findings"].append(probe)
        if probe["status"] == "probable":
            return
    more = search_findings(trace, engine, before, plan, scores, report, scorer, judge)
    if target and target["basis"] in {"complaint", "name"}:
        # При известном ID посторонний кандидат не объясняет пропажу.
        for item in more or []:
            doc = item["evidence"].get("candidate") or item["evidence"].get("doc_id")
            if doc not in target["ids"]:
                item["status"] = "unresolved"
    report["findings"].extend(more or [])


def investigate(trace, engine=None, plan=None, scores=None, *, complaint="", expected_doc=None,
                year_policy="current", scorer=None, judge=None, check_passages=False, review_changes=False):
    plan = plan or {}
    report = dict(trace_id=trace["trace_id"], complaint=complaint, expected_doc=expected_doc,
                  status="unresolved", root_step=None, before=None, target=None, location=None,
                  trials=[], findings=[], missing=[], plan=plan, year_policy=year_policy)
    if engine and trace["complete"]:
        try:
            inspect_replay(trace, engine, plan, scores or {}, report, year_policy, scorer, judge)
            if check_passages or review_changes:
                from .support import compare_pages

                compare_pages(trace, engine, report)
        except Divergence as exc:
            if report["before"]:
                report["missing"].append("Для изменения нужен новый вызов модели")
            else:
                boundary = exc.path.endswith("/output_sha256")
                report["findings"].append(dict(
                    step=exc.step, status="probable",
                    reason=("После обработки ответа модели изменился JSON." if boundary else str(exc) + "."),
                    evidence=dict(path=exc.path, recorded=exc.saved, replayed=exc.repeated),
                    next=("Проверить преобразование ответа в план. Изменение может быть штатным."
                          if boundary else "Сверить поле с логом шага и версию данных с моментом обращения.")))
                report["divergence"] = exc.path
        except ValueError as exc:
            report["missing"].append(str(exc))
    else:
        report["missing"].append("Нет признака полноты трейса" if engine else "Локальный повтор выключен")
    before = report["before"]
    verdicts, checks = inspect_steps(trace, before)
    if "divergence" in report:
        checks.append(("Совпадение с исполнением кода", False, report["divergence"]))
        if report["divergence"].endswith("/output_sha256"):
            source = report["divergence"].replace("/output_sha256", "/response_sha256")
            checks.append(("Совпадение с ответом модели", False, source))
    failed = next((k for k, v in verdicts.items() if v == "fail"), None)
    if failed:
        report["findings"].insert(0, dict(
            step=failed, status="probable", reason="В записи нарушен контракт шага.",
            next="Проверить вход и код ошибки вызова.", evidence={"step": failed}))
    report.update(decision(report["findings"], set(settings.steps)))
    for trial in report["trials"]:
        trial["effect"] = outcome(before, trial["after"], report["target"])
    if review_changes:
        from .advice import review

        review(report, engine)
    report.update(observation=observe(trace, before), checks=checks, references=references(trace, checks))
    if trace.get("cards"):
        report["card_hashes"] = {c["doc_id"]: sha256(json_bytes(c)) for c in trace["cards"]}
    return report

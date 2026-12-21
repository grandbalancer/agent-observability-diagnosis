from collections import Counter
from math import ceil
from statistics import mean

from .adapters.junkie_claims import supported
from .adapters.junkie_path import document_table
from .adapters.junkie_schema import STEPS, TYPES
from .common import json_bytes, sha256
from .evidence import verify_citation

OBSERVATIONS = {
    "foreign_excerpt": "Фрагмент выдачи не встретился ни на одной странице указанного документа",
    "content_not_found": "В тексте документа нашлись слова запроса, но ранжирование вернуло пустой список",
    "unexpected_duplicate": "Индекс пометил подходящий по словам запроса файл как копию другого документа",
    "changed_prompt_query": "В промпт попал другой запрос пользователя",
    "changed_source": "Ссылка из выдачи не совпадает с путём этого документа в источнике",
    "unrequested_filter": "Выдача пуста. В разбор добавлен фильтр, которого нет в тексте запроса",
    "target_filtered_out": "Фильтр разбора исключил запрошенный документ",
    "target_missing_after_rewrite": "Модель расширила поисковую строку. Запрошенного документа в выдаче нет",
    "extra_search_words": "Выдача пуста. Модель добавила в поисковую строку слова, которых нет в запросе",
    "lost_search_terms": "В поиск ушло одно новое слово. Вне выдачи есть файлы с редкими словами исходного запроса",
    "lost_time_or_history": "В блоке разбора пропущены время запроса или реплики сессии",
    "changed_context": "История в промпте расходится с историей сессии",
    "template_revision": "Версия или текст шаблона расходится с закреплённым шаблоном",
    "changed_schema": "Промпт содержит другую схему фильтров",
    "explicit_filter_missing": "Фильтр разбора расходится с явно указанным в запросе",
    "wrong_history_selection": "Разбор запроса не сохранил выбор документа из предыдущей выдачи",
    "missing_list": "Пользователь сослался на позицию в списке, но истории нет. Агенту нужно уточнить запрос",
    "wrong_history_rank": "Ранжирование изменило выбор документа из предыдущей выдачи",
    "explicit_order_missing": "Порядок сортировки расходится с явно указанным в запросе",
    "rank_error": "Шаг ранжирования сообщил об ошибке",
    "tool_error": "Инструмент вернул ошибку",
    "invalid_tool_results": "В выдаче превышен лимит или отсутствует ссылка на документ",
    "duplicate_tool_results": "В выдаче повторяется идентификатор документа",
    "overflow_mismatch": "Флаг дополнительных результатов расходится со счётчиком ранжирования",
    "foreign_document_read": "Инструмент прочитал документ другого владельца",
    "filters_or_owner_mismatch": "Выдача нарушает фильтр или область доступа",
    "masked_db_error": "Дочерний вызов базы вернул ошибку, хотя инструмент сообщил об успехе",
    "invalid_arguments_retry": "Инструмент повторил вызов после ошибки аргументов",
    "changed_tool_arguments": "База получила другие аргументы, чем поисковый инструмент",
    "source_candidates_missing": "В ранжировании пропущен подходящий документ из источника",
    "named_document_missing": "Файл, названный в жалобе, есть в источнике и отсутствует в выдаче",
    "results_lost": "До промпта ответа дошла только часть выдачи",
    "result_payload_changed": "Данные в промпте ответа расходятся с выходом инструмента",
    "lost_overflow": "В промпте ответа потерялся флаг дополнительных результатов",
    "untrusted_data_in_system_prompt": "Системная часть промпта ответа расходится с закреплённым шаблоном",
    "unexpected_ids_or_overflow": "Ответ показал неизвестные документы или потерял флаг дополнительных результатов",
    "answer_inconsistent_with_prompt": "Ответ расходится с данными в его промпте",
    "expected_action_mismatch": "Действие разбора расходится с принятым эталоном итога",
    "expected_filter_missing": "Фильтры разбора расходятся с принятым эталоном итога",
    "expected_document_missing": "Документ из принятого эталона подходит под фильтры, но отсутствует в ранжировании",
}

REFERENCE_KINDS = {
    "named_document": "файл, названный в жалобе или выбранный по позиции из прошлой выдачи",
    "source_match": "совпадение по названию и тексту одного файла",
    "explicit_constraints": "явные ограничения запроса",
    "model_reference": "предложение модели, принятое после проверки по источнику",
}


def ratio(value, count):
    return {"value": value / count if count else None, "sum": value, "n": count}


def percentile(values, q):
    return sorted(values)[max(0, ceil(q * len(values)) - 1)] if values else None


def signature(report):
    return report["failure_type"], report["root_step"], report["status"]


def consensus(reports):
    key, n = Counter(map(signature, reports)).most_common(1)[0]
    result = next(report for report in reports if signature(report) == key)
    if n > len(reports) // 2:
        return result
    # Большинства нет: обоснование любого одного запуска не описывает итог, поэтому его не переносим.
    # Оставляем только то, чего не хватало хотя бы в одном запуске.
    problems = []
    for report in reports:
        problems += [p for p in report.get("problems", []) if p not in problems]
    return dict(result, status="unresolved", failure_type=None, root_step=None, secondary=[],
                step_verdicts={step: "unverified" for step in result.get("step_verdicts", {})},
                findings=[], evidence=[], citations=[], reference=None, replay=[], replay_runs=[],
                replay_count=0, events=[e for e in result.get("events", []) if e.get("name") != "replay"],
                missing=sorted({field for report in reports for field in report.get("missing", [])}),
                problems=problems, termination="no_consensus")


def valid_report(report, *, schema_version=7):
    try:
        return _valid_report(report, schema_version)
    except (KeyError, TypeError, ValueError, AttributeError, IndexError):
        return False


def thresholds(test):
    """Порог серии из отчёта. В отчётах до КТ-4 правило не записано: 3 запуска — 3/3/0, 5 — 5/4/1."""
    n = test.get("n")
    if "high" in test or "low" in test:
        high, low = test.get("high"), test.get("low")
    else:
        high, low = {3: (3, 0), 5: (4, 1)}.get(n, (None, None))
    if all(type(v) is int for v in (n, high, low)) and 0 <= low < high <= n:
        return n, high, low
    return None


def _valid_report(report, schema_version):
    types = report.get("failure_types", TYPES)
    if not isinstance(types, dict) or not types or (set(types) == set(STEPS) and types != TYPES):
        return False
    if (not isinstance(report.get("analysis_id"), str) or not isinstance(report.get("trace_id"), str)
            or report.get("status") not in {"confirmed", "probable", "unresolved"}
            or set(report.get("step_verdicts", {})) != set(types)
            or not all(v in {"ok", "fail", "absent", "unverified"} for v in report["step_verdicts"].values())
            or not all(isinstance(report.get(k), list)
                       for k in ("secondary", "evidence", "citations", "missing", "replay", "replay_runs", "events", "findings"))
            or not all(isinstance(ref, str) for ref in report["evidence"])
            or [item.get("ref") for item in report["citations"]] != report["evidence"]
            or not all(isinstance(report.get(k), (float, int)) and report[k] >= 0
                       for k in ("duration_ms", "cost_usd", "replay_count"))):
        return False
    root = report.get("root_step")
    replay_events = [e for e in report["events"] if e.get("name") == "replay"]
    if report["replay_count"] != len(replay_events) or len(report["replay_runs"]) != sum(
            e.get("status") == "ok" for e in replay_events):
        return False
    if root is not None and (root not in types or types[root] != report["failure_type"]
                             or report["step_verdicts"][root] != "fail"):
        return False
    if root is None and report["failure_type"] not in (None, "none"):
        return False
    if report["failure_type"] == "none" and (report.get("reference") or {}).get("kind") not in {
            "named_document", "model_reference"}:
        return False
    if any(not isinstance(item, dict) or item.get("step") not in types
           or types[item["step"]] != item.get("failure_type") for item in report["secondary"]):
        return False
    test = report["replay"][-1] if report["replay"] else {}
    confirmed = report["status"] == "confirmed"
    rule = thresholds(test)
    combined = (rule is not None and len(test.get("steps", [])) > 1 and test.get("completed") == test.get("n")
                and test.get("wrong_after", 99) <= rule[2])
    if schema_version >= 7 and any(s.get("necessity") not in {"needed", "unchecked", "inconclusive", "masked"}
                                   for s in report["secondary"]):
        return False
    if schema_version >= 7 and not combined:
        if (any(s["necessity"] != "unchecked" for s in report["secondary"])
                or any(r.get("phase") == "necessity" for r in report["replay_runs"])):
            return False
    if confirmed or combined or "necessity_checks" in test:
        if confirmed and (report["missing"] or not report["replay"] or not report["replay_runs"]
                          or report["termination"] != "completed"):
            return False
        runs = report["replay_runs"]
        if (any(type(row.get("correct")) is not bool or not isinstance(row.get("trace_id"), str) for row in runs)
                or len({row["trace_id"] for row in runs}) != len(runs)):
            return False
        confirmation = [row for row in runs if row.get("phase", "confirmation") == "confirmation"]
        original = [row for row in confirmation if not row["substitutions"]]
        test = report["replay"][-1]
        rule = thresholds(test)
        if rule is None:
            return False
        n, high, low = rule
        plan_rule = (report.get("replay_plan") or {}).get("rule")
        if (len(original) != n or any(thresholds(item) != rule for item in report["replay"])
                or (plan_rule is not None and (plan_rule.get("n"), plan_rule.get("high"), plan_rule.get("low")) != rule)):
            return False
        wrong = sum(not row["correct"] for row in original)
        if test["wrong_before"] != wrong:
            return False
        if root is None or not test["steps"] or test["steps"][0] != root or list(test["overrides"]) != test["steps"]:
            return False
        repaired = [row for row in confirmation if row["substitutions"] == test["steps"]]
        override_hash = sha256(json_bytes(test["overrides"]))
        if any(row["overrides_sha256"] != override_hash for row in repaired):
            return False
        root_failures = sum(root in row["failed_steps"] for row in original)
        wrong_after = sum(not row["correct"] for row in repaired)
        jointly_wrong = sum(root in row["failed_steps"] and not row["correct"] for row in original)
        if schema_version >= 7 and combined:
            # Проверяем общий исходный блок и каждую накопленную подстановку до успеха.
            if len(confirmation) != n * (len(test["steps"]) + 1) or original != confirmation[:n]:
                return False
            for i in range(1, len(test["steps"]) + 1):
                prefix = test["steps"][:i]
                digest = sha256(json_bytes({s: test["overrides"][s] for s in prefix}))
                batch = confirmation[i * n:(i + 1) * n]
                if any(r["substitutions"] != prefix or r["overrides_sha256"] != digest for r in batch):
                    return False
                if i < len(test["steps"]) and sum(not r["correct"] for r in batch) <= low:
                    return False
        if combined and schema_version >= 6 and "necessity_checks" not in test:
            return False
        if "necessity_checks" in test:
            checks = test["necessity_checks"]
            if not combined or [c["step"] for c in checks] != test["steps"]:
                return False
            trials = [r for r in runs if r.get("phase") == "necessity"]
            if len(confirmation) + len(trials) != len(runs) or runs != confirmation + trials:
                return False
            for c in checks:
                step = c["step"]
                subset = {s: v for s, v in test["overrides"].items() if s != step}
                digest = sha256(json_bytes(subset))
                k = c["completed"]
                if type(k) is not int or not 0 <= k <= n:
                    return False
                batch, trials = trials[:k], trials[k:]
                errors = sum(not r["correct"] for r in batch)
                if (any(r["omitted"] != step or r["overrides_sha256"] != digest or
                        r["substitutions"] != list(subset) for r in batch)
                        or c["overrides_sha256"] != digest or len(batch) != k or c["wrong"] != errors):
                    return False
                masks = [r["masked_by"] for r in batch] if schema_version >= 7 else []
                if any(not isinstance(mask, list) or not set(mask) <= subset.keys() for mask in masks):
                    return False
                label = ("unchecked" if k < n else "needed" if errors >= high else
                         "inconclusive" if errors > low else "masked" if any(masks) else "not_needed")
                if c["necessity"] != label:
                    return False
            if trials:
                return False
            root_check = checks[0]["necessity"]
            if root_check != "needed":
                if (confirmed or report["status"] != "probable" or
                        {"tool": "necessity", "error": "root_" + root_check} not in report["problems"]):
                    return False
            expected = [{"step": c["step"], "failure_type": types[c["step"]], "necessity": c["necessity"]}
                        for c in checks[1:] if c["necessity"] != "not_needed"]
            if schema_version < 7:
                expected = [{"step": c["step"], "failure_type": c["failure_type"]}
                            for c in expected if c["necessity"] == "needed"]
            if report["secondary"] != expected:
                return False
        return (len(repaired) == test["completed"] == n and jointly_wrong >= high and wrong >= high
                and root_failures == test["root_failures"] >= high and wrong_after == test["wrong_after"] <= low)
    return True


def document_facts(doc, fact):
    labels = {True: "есть", False: "нет", None: "не проверено"}
    details = [f"`{doc}` в источнике {labels[fact['source']]}, в индексе {labels[fact['index']]}, "
               f"в выдаче ранжирования {labels[fact['rank']]}"]
    if fact.get("query_hits"):
        terms = [fact.get("similar", {}).get(key, key) for key in fact["query_hits"]]
        details.append("Слова после нормализации " + ", ".join(f"`{term}`" for term in terms[:8]))
    if fact.get("duplicate_of"):
        details.append(f"В индексе файл отмечен как копия `{fact['duplicate_of']}`")
    if fact.get("excerpt"):
        check = fact["excerpt"]
        where = f"страница {check['page']}" if check["page"] else f"нет совпадений на {check['pages']} стр."
        details.append(f"Фрагмент `{check['sha256'][:12]}`, {where}")
    return details


def remaining_failures(report):
    if report["status"] != "confirmed" or not report.get("replay"):
        return []
    steps = report["replay"][-1].get("steps")
    return sorted({step for run in report.get("replay_runs", [])
                   if run.get("phase", "confirmation") == "confirmation" and run.get("substitutions") == steps
                   for step in run.get("failed_steps", [])})


def render(report, artifact_link=None):
    status = {"confirmed": "подтверждено", "probable": "вероятно", "unresolved": "не определено"}
    verdicts = {"ok": "ok", "fail": "fail", "absent": "не выполнялся", "unverified": "не проверено"}
    lines = [
        "# Диагностика сбоя агента", "",
        f"- Разбор `{report['analysis_id']}`",
        f"- Трейс `{report['trace_id']}`",
        f"- Статус {status[report['status']]} (`{report['status']}`)",
        f"- Вид сбоя `{report['failure_type'] or 'не определён'}`",
        f"- Корневой шаг `{report['root_step'] or 'не выбран'}`",
        f"- Остановка `{report['termination']}`",
        "",
    ]
    reference = report.get("reference")
    remaining = remaining_failures(report)
    if remaining:
        names = ", ".join(f"`{name}`" for name in remaining)
        lines += [f"Ответ после замены прошёл проверку. В журнале остались ошибки вызовов {names}.", ""]
        if any("foreign_document_read" in item["reasons"] for item in report.get("findings", [])):
            lines += ["Проверьте доступ к файлам. Чужой документ мог исчезнуть из ответа после чтения.", ""]
    if report["failure_type"] == "none":
        lines += ["Сбой не найден. Итог совпал с эталоном. Нужна проверка инженера.", ""]
    elif report["termination"] == "service_error":
        lines += ["Диагност завершился с ошибкой. Шаги агента не проверены.", ""]
    elif report["termination"] == "no_consensus":
        lines += ["В повторах нет большинства. Выводы каждого запуска есть в журнале.", ""]
    elif report["status"] == "unresolved" and not report["findings"] and not report["missing"]:
        lines += ["По шагам нарушений не видно. Для проверки итога нужен эталон.", ""]
    if reference:
        parts = [REFERENCE_KINDS.get(reference.get("kind"), reference.get("kind"))]
        if reference.get("from_history"):
            parts = ["позиция документа в предыдущей выдаче и выбор агента"]
        if reference.get("from_filename"):
            parts = ["имя файла в запросе и каталог пользователя"]
        if reference.get("missing_list"):
            parts = ["ссылка на позицию в списке и пустая история диалога"]
        if reference.get("action"):
            parts.append(f"действие `{reference['action']}`")
        if reference.get("doc_ids"):
            parts.append("документы " + ", ".join(f"`{d}`" for d in reference["doc_ids"]))
        if reference.get("filters"):
            parts.append(f"фильтры `{reference['filters']}`")
        lines += ["Для сверки использованы " + ", ".join(parts) + ".", ""]
        if reference.get("rejected"):
            lines += ["Источник не подтвердил " + ", ".join(f"`{r}`" for r in reference["rejected"]) + ".", ""]
    if report["secondary"]:
        lines += ["Дополнительные шаги с ошибкой " + ", ".join(
            f"`{item['step']}` ({item.get('necessity', 'unchecked')})" for item in report["secondary"]), ""]
    for problem in report.get("problems", []):
        if problem["error"].startswith("root_"):
            lines += [f"Необходимость подстановки корня не доказана (`{problem['error']}`).", ""]
    if report["missing"]:
        lines += ["Не хватает " + ", ".join(f"`{field}`" for field in report["missing"]), ""]
    if report["status"] == "probable" and report["root_step"]:
        if reference and reference.get("basis") == "model":
            lines += ["Эталон предложила модель. Инженеру нужно сверить его с запросом.", ""]
        elif report["mode"] != "service":
            lines += ["В этом режиме подстановки не выполняются.", ""]
        elif not report["replay"]:
            lines += ["Влияние на ответ не проверено. Нужен воспроизводимый пример замены.", ""]
        else:
            lines += ["Повтор не подтвердил причину по всем условиям.", ""]
    lines += ["| Шаг | Вердикт | Наблюдение и доказательство |", "| --- | --- | --- |"]
    findings = {item["step"]: item for item in report["findings"]}
    for step in report["step_verdicts"]:
        finding = findings.get(step, {})
        refs = finding.get("evidence", [f"{step}.output"])
        refs = [ref for ref in refs if ref in report["evidence"]]
        reasons = [OBSERVATIONS.get(code, code) for code in finding.get("reasons", [])]
        witnesses = sorted({c["document"] for c in finding.get("claims", []) if c["document"]})
        for doc in witnesses:
            fact = next(c["document_evidence"] for c in finding["claims"] if c["document"] == doc)
            reasons.extend(document_facts(doc, fact))
        explanation = ". ".join(reasons + [", ".join(f"`{ref}`" for ref in refs) if refs else ""])
        explanation = explanation.strip(". ")
        lines.append(f"| `{step}` | {verdicts[report['step_verdicts'][step]]} | {explanation or 'Нет данных'} |")
    if report.get("document_path") and report["termination"] != "no_consensus":
        lines += document_table(report)
    lines += ["", "## Повторы", ""]
    if report.get("replay_plan"):
        plan, actual = report["replay_plan"], report["replay_actual"]
        lines += [f"Попыток {actual['attempts']} из {plan['attempts']}, {actual['seconds']:.3f} с, "
                  f"{actual['usd']:.5f} USD.", ""]
        if plan["deferred_candidates"]:
            lines.append("Бюджета не хватило на " + ", ".join(plan["deferred_candidates"]) + ".")
    else:
        lines += [f"Запусков агента {report['replay_count']}.", ""]
    if report["replay"]:
        lines += ["| Подстановка | Повторов | Неверный корень | Неверный итог до | Неверный итог после |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for run in report["replay"]:
            after = f"{run['wrong_after']}/{run['completed']}" if "completed" in run else "нет данных"
            lines.append(f"| {', '.join(run['steps']) or 'чистый контроль'} | {run['n']} | "
                         f"{run['root_failures']} | {run['wrong_before']} | {after} |")
        for check in report["replay"][-1].get("necessity_checks", []):
            outcome = (f"неверных итогов {check['wrong']}/{check['completed']}"
                       if check["completed"] else "нет завершённых повторов")
            reason = f" ({check['reason']})" if check.get("reason") else ""
            lines.append(f"- Без `{check['step']}` {outcome}, статус подстановки "
                         f"`{check['necessity']}`{reason}.")
        applied = [test for test in report["replay"] if test["completed"]]
        if applied:
            last = applied[-1]["overrides"]
            for step, value in last.items():
                if step == "search_documents.rank":
                    lines.append(f"\nВ ранжирование подставили `{value['doc_ids']}` (count={value['count']}).")
                elif step == "parse_query":
                    lines.append(f"\nПодставили фильтры `{value['filters']}`, порядок `{value['order_by']}`.")
            lines += ["", "Состав подстановок есть в журнале в поле `replay[].overrides`."]
    lines += ["", "## Ссылки на доказательства", ""]
    if artifact_link:
        lines += [f"[Сохранённые значения]({artifact_link})", ""]
    compact = report.get("document_path") and len(report["citations"]) > 10
    if compact:
        lines += ["<details><summary>Поля трейса и контрольные суммы</summary>", ""]
    for item in report["citations"]:
        if item["pointer"] is None:
            lines.append(f"- Значение `{item['ref']}` недоступно.")
        else:
            lines.append(f"- `{item['ref']}` из `{item['pointer']}` (SHA-256 `{item['value_sha256']}`)")
    if not report["citations"]:
        lines.append("Нет доступных значений.")
    if compact:
        lines += ["", "</details>"]
    return "\n".join(lines) + "\n"


def score(rows, repeats=3):
    counts = Counter()
    by_signature = {}
    elapsed, costs, replays, steps = [], [], [], []
    for case, reports, artifact, preflight, evidence_checks in rows:
        expected = case["expected"]
        report = consensus(reports)
        by_signature[case["id"]] = signature(report)
        matches = (report["failure_type"], report["root_step"]) == (expected["failure_type"], expected["root_step"])
        if expected["score_type_step"] and expected["failure_type"] != "none":
            counts["m1_n"] += 1
            counts["m1_good"] += matches
        for step, verdict in expected["step_verdicts"].items():
            if verdict == "absent" or step in expected["unobservable_steps"]:
                continue
            correct = report["step_verdicts"][step] == verdict
            counts["m2_n"] += 1
            counts["m2_good"] += correct
            if verdict == "fail":
                counts["m2_fail_n"] += 1
                counts["m2_fail_good"] += correct
        confirmed = report["status"] == "confirmed"
        can_confirm = preflight["reference_status"] == "confirmed"
        valid = valid_report(report)
        counts["secondary_n"] += len(report["secondary"])
        counts["secondary_needed"] += sum(valid and s.get("necessity") == "needed" for s in report["secondary"])
        if can_confirm and expected["failure_type"] != "none":
            counts["m3_n"] += 1
            counts["m3_good"] += confirmed and matches and valid
        if confirmed:
            counts["m4_n"] += 1
            counts["m4_bad"] += not (matches and can_confirm and valid)
        if preflight["reference_status"] == "incomplete_inputs":
            counts["m5_n"] += 1
            counts["m5_good"] += not confirmed and set(preflight["missing_inputs"]) <= set(report["missing"])
        if expected["failure_type"] == "none":
            counts["m6_n"] += 1
            counts["m6_good"] += report["failure_type"] == "none"
        else:
            counts["m6_false_n"] += 1
            counts["m6_false_bad"] += report["failure_type"] == "none"
        citations = report["citations"]
        resolved = {item["ref"] for item in citations if verify_citation(artifact, item)}
        required = set(expected["must_cite"])
        counts["m7_n"] += len(citations)
        counts["m7_good"] += len(resolved)
        counts["m7_required_n"] += len(required)
        counts["m7_required_good"] += len(resolved.intersection(required))
        if any(v == "fail" for v in report["step_verdicts"].values()):
            counts["m7_claims_n"] += 1
            counts["m7_claims_good"] += valid and supported(report, artifact)
        counts["m7_case_n"] += 1
        counts["m7_case_good"] += matches and required <= resolved and all(evidence_checks)
        if repeats >= 3:
            counts["m8_n"] += 1
            counts["m8_good"] += len({signature(row) for row in reports}) == 1
        counts["m9_good"] += valid and "# Диагностика" in render(report)
        counts["m9_n"] += 1
        for run in reports:
            elapsed.append(run["duration_ms"])
            costs.append(run["cost_usd"])
            replays.append(run["replay_count"])
            steps.append(len(run["events"]))
    symptoms = {}
    for case, *_ in rows:
        if case.get("symptom_group") and case["expected"]["score_type_step"]:
            expected = case["expected"]
            actual = by_signature[case["id"]]
            symptoms.setdefault(case["symptom_group"], {})[case["id"]] = {
                "expected": [expected["failure_type"], expected["root_step"]],
                "actual": list(actual[:2]),
            }
    return {
        "M1": ratio(counts["m1_good"], counts["m1_n"]), "symptom_groups": symptoms,
        "M2": ratio(counts["m2_good"], counts["m2_n"]),
        "M2_failed_steps": ratio(counts["m2_fail_good"], counts["m2_fail_n"]),
        "M3": ratio(counts["m3_good"], counts["m3_n"]),
        "M3_secondary_checked": ratio(counts["secondary_needed"], counts["secondary_n"]),
        "M4": ratio(counts["m4_bad"], counts["m4_n"]),
        "M5": ratio(counts["m5_good"], counts["m5_n"]),
        "M6": ratio(counts["m6_good"], counts["m6_n"]),
        "M6_false_none": ratio(counts["m6_false_bad"], counts["m6_false_n"]),
        "M7_resolved": ratio(counts["m7_good"], counts["m7_n"]),
        "M7_required": ratio(counts["m7_required_good"], counts["m7_required_n"]),
        "M7_case": ratio(counts["m7_case_good"], counts["m7_case_n"]),
        "M7_claims": ratio(counts["m7_claims_good"], counts["m7_claims_n"]),
        "M7_human": None, "M8": ratio(counts["m8_good"], counts["m8_n"]),
        "M9": ratio(counts["m9_good"], counts["m9_n"]),
        "M10": {"n": len(elapsed), "p50_ms": percentile(elapsed, .50), "p95_ms": percentile(elapsed, .95),
                "total_ms": sum(elapsed), "total_cost_usd": sum(costs),
                "mean_cost_usd": mean(costs) if costs else None,
                "max_replays": max(replays, default=0), "max_steps": max(steps, default=0)},
    }

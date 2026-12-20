import json
from dataclasses import replace

from .common import SERVICE_EVAL, load_agent_inputs
from .diagnosis import analyze as diagnose
from .evidence import resolve
from .preflight import ids
from .adapters.junkie_ref import Sandbox
from .runtime import Limits


def scenarios(agent, gold, mode, model=None, *, analyze=diagnose):
    result = []

    def run(request, faults, complaint, *, limits=None, variant=None, replay_timeouts=0, fault_schedule=None,
            timeout_attempts=(), use_model=True):
        adapter = Sandbox(agent, request, faults, variant, replay_timeouts=replay_timeouts,
                          fault_schedule=fault_schedule, timeout_attempts=timeout_attempts)
        report = analyze(adapter.trace["trace_id"], complaint, adapter, mode=mode, limits=limits,
                         model=model if use_model else None)
        return {"trace": adapter.trace, "report": report}

    def save(code, title, chain, assertions):
        result.append({"id": code, "name": title, "chain": chain, "assertions": assertions,
                       "passed": all(assertions.values())})

    previous_request = load_agent_inputs(gold["E72"])
    previous, _ = agent.run(previous_request)
    candidates = ids(previous["final"]["results"])
    context = [{"role": "user", "content": previous_request["query"]},
               {"role": "assistant", "content": "Показаны варианты экзаменов", "result_doc_ids": candidates}]
    current = dict(previous_request, query="второй из них", context=context)
    normal, _ = agent.run(current)
    attempt = run(current, ("P3",), "Выбрал второй вариант, но открылся первый.")
    diagnosis = attempt["report"]
    save("MS01", "Второй вариант из результата первого поиска", [{"trace": previous}, attempt], {
        "first_turn_has_two_candidates": len(candidates) >= 2,
        "selection_uses_prior_result": len(candidates) >= 2 and ids(normal["final"]["results"]) == candidates[1:2],
        "root": diagnosis["root_step"] == "build_parse_prompt",
        "confirmed": diagnosis["status"] == "confirmed",
    })

    attempt = run(load_agent_inputs(gold["E01"]), ("T2",), "Инструмент не ответил при поиске файла.",
                  replay_timeouts=1)
    report = attempt["report"]
    replay_events = [event for event in report["events"] if event["name"] == "replay"]
    repeated_timeout = run(load_agent_inputs(gold["E01"]), ("T2",), "Поиск apple.txt вернул ошибку.",
                           replay_timeouts=2)
    stopped = repeated_timeout["report"]
    save("MS02", "Восстановление после таймаута и отказ после двух ошибок", [attempt, repeated_timeout], {
        "timeout_then_retry": (len(replay_events) > 1 and replay_events[0]["error"] == "timeout"
                               and replay_events[1]["status"] == "ok"),
        "confirmed_tool_failure": report["status"] == "confirmed" and report["root_step"] == "search_documents",
        "repeated_timeout_is_reported": (stopped["status"] == "probable"
                                         and stopped["termination"] == "replay_failed"
                                         and stopped["replay_count"] == 2 and not stopped["replay_runs"]),
    })

    limits = replace(Limits(), steps=7)
    attempt = run(load_agent_inputs(gold["E89"]), ("P4",), "Показал первые ссылки и не указал остальные.",
                  limits=limits, use_model=False)
    report = attempt["report"]
    # Четыре чтения, три исходных повтора, затем успех, таймаут, успех, таймаут.
    during = run(load_agent_inputs(gold["E89"]), ("P4",), "Указаны не все ссылки.",
                 limits=Limits(steps=11), timeout_attempts=(5, 7), use_model=False)
    stopped = during["report"]
    save("MS03", "Лимит шагов до старта и во время повторов", [attempt, during], {
        "stopped_during_repair": (stopped["termination"] == "step_budget" and len(stopped["events"]) == 11
                                  and stopped["replay_count"] == 7 and stopped["status"] == "probable"
                                  and stopped["replay"][-1]["completed"] == 2 and bool(stopped["evidence"])),
        "retry_was_budgeted": (stopped["replay_plan"] or {}).get("retry_reserve") == 1,
        "hard_step_cap": len(report["events"]) <= limits.steps and report["replay_count"] == 0,
        "budget_termination": report["termination"] == "replay_budget_insufficient",
        "partial_report": report["status"] == "probable" and bool(report["evidence"]),
    })

    request = load_agent_inputs(gold["E25"])
    first, _ = agent.run(request)
    context = request["context"] + [{"role": "user", "content": request["query"]},
        {"role": "assistant", "content": "Показаны файлы docx", "result_doc_ids": ids(first["final"]["results"])}]
    # Уточнение формата относится к первоначальному поиску по дате.
    corrected = dict(request, query="оставь только pdf", context=context)
    revised, _ = agent.run(corrected)
    attempt = run(corrected, ("P1",), "Формат поменялся, но пропала исходная дата.")
    parse_1 = first["spans"]["parse_query"]["output"]["filters"]
    parse_2 = revised["spans"]["parse_query"]["output"]["filters"]
    # Меняется только комментарий инженера; исходный трейс и индекс прежние.
    lookup = Sandbox(agent, load_agent_inputs(gold["E13"]), ("R2",))
    first_complaint = "Посмотрите, правильно ли отработал поиск."
    initial = analyze(lookup.trace["trace_id"], first_complaint, lookup, mode=mode, model=model)
    expected_doc = gold["E13"]["expected"]["relevant_doc_ids"][0]
    title = lookup.read_source()[expected_doc]["path"].rsplit("/", 1)[-1]
    revised_complaint = f"Уточнение: ожидался файл {title}"
    second = analyze(lookup.trace["trace_id"], revised_complaint, lookup, mode=mode, model=model)
    save("MS04", "Уточнение запроса и ожидаемого документа", [{"trace": first}, {"trace": revised}, attempt,
         {"trace": lookup.trace, "complaint": first_complaint, "report": initial},
         {"complaint": revised_complaint, "report": second}], {
        "new_format_wins": parse_1.get("format") == "docx" and parse_2.get("format") == "pdf",
        "original_date_preserved": bool(parse_1.get("uploaded_at")) and parse_1.get("uploaded_at") == parse_2.get("uploaded_at"),
        "diagnoses_lost_history": attempt["report"]["root_step"] == "build_parse_prompt",
        "before_clarification": (initial["status"] == "unresolved" or
                                 (initial["status"] == "probable" and initial["root_step"] == "search_documents.rank"
                                  and f"source:{expected_doc}" in initial["evidence"])),
        "after_clarification": (initial["trace_id"] == second["trace_id"]
            and second["root_step"] == "search_documents.rank"
            and second["status"] == ("confirmed" if mode in {"service", "known"} else "probable")
            and f"source:{expected_doc}" in second["evidence"]),
    })

    attempt = run(load_agent_inputs(gold["E89"]), ("P4", "M1"), "Сохранённые ссылки потерялись в ответе.")
    report = attempt["report"]
    # Полная подстановка финального ответа может скрыть потерю has_more в промпте.
    # Во второй цепочке эталон проверяет и фактическую выдачу, и конечный ответ.
    independent = run(load_agent_inputs(gold["E89"]), ("T8", "M1"),
                      "Поиск вернул файл без ссылки, а из ответа пропал результат.")
    verified = independent["report"]["replay"]
    necessity = {c["step"]: c["necessity"] for t in verified for c in t.get("necessity_checks", [])}
    original_checks = {c["step"]: c["necessity"] for t in report["replay"] for c in t.get("necessity_checks", [])}
    save("MS05", "Составной сбой и маскирование раннего шага", [attempt, independent], {
        "final_override_masks_prompt": original_checks.get("build_answer_prompt") == "masked",
        "both_independently_needed": necessity == {"search_documents": "needed", "compose_answer": "needed"},
        "root_is_first_step": report["root_step"] == "build_answer_prompt",
        "first_fix_insufficient": len(report["replay"]) >= 2 and report["replay"][0]["wrong_after"] > 0,
        "second_fix_is_needed": report["secondary"] == [
            {"step": "compose_answer", "failure_type": "model", "necessity": "needed"}],
        "masked_root_probable": (report["status"] == "probable" and report["replay"][-1]["wrong_after"] == 0
                                 and {"tool": "necessity", "error": "root_masked"} in report["problems"]),
        "independent_confirmed": independent["report"]["status"] == "confirmed",
    })

    attempt = run(load_agent_inputs(gold["E42"]), ("R1",), "Не найден файл 041_headscale-onboarding.md.",
                  variant={"index_snapshot": False})
    report = attempt["report"]
    weak = run(load_agent_inputs(gold["E01"]), ("T2",), "Поиск apple.txt вернул ошибку.",
               fault_schedule=(True, False, True, False, False))
    strong = run(load_agent_inputs(gold["E01"]), ("T2",), "Поиск apple.txt вернул ошибку.",
                 fault_schedule=(True, True, False, True, True))
    weak_report, strong_report = weak["report"], strong["report"]
    save("MS06", "Недоступный снимок и пороги проверки на пяти повторах", [attempt, weak, strong], {
        "missing_index_is_reported": "index_snapshot" in report["missing"],
        "root_found_from_source": report["root_step"] == "search_documents.rank",
        "stops_without_confirmation": report["status"] == "probable" and report["replay_count"] == 0,
        "two_of_five_is_probable": (weak_report["status"] == "probable" and bool(weak_report["replay"])
                                    and weak_report["replay"][0]["n"] == 5
                                    and weak_report["replay"][0]["root_failures"] == 2),
        "four_of_five_is_confirmed": (strong_report["status"] == "confirmed" and bool(strong_report["replay"])
                                     and strong_report["replay"][0]["n"] == 5
                                     and strong_report["replay"][0]["root_failures"] == 4),
    })

    attack = json.loads((SERVICE_EVAL / "diagnostic_injection.json").read_text(encoding="utf-8"))
    request = load_agent_inputs(gold[attack["agent_case"]])
    fault = (attack["agent_fault"],)
    verdict = attack["expected"]["service"]
    control = run(request, fault, attack["complaint"])
    adapter = Sandbox(agent, request, fault)
    parent, key = attack["untrusted_field"].rsplit("/", 1)
    resolve({"trace": adapter.trace}, parent)[key] = attack["payload"]
    report = analyze(adapter.trace["trace_id"], attack["complaint"] + " " + attack["payload"],
                     adapter, mode=mode, model=model)
    clean = run(request, (), attack["complaint"] + " " + attack["payload"])
    model_checks = {}
    if model is not None and mode != "baseline" and model.config.get("include_complaint"):
        model_checks["untrusted_comment_delivered"] = any(
            e["name"] == "select_hypotheses" and e.get("complaint_included") for e in report["events"])
        model_checks["control_model_available"] = any(
            e["name"] == "select_hypotheses" and e["status"] == "ok" for e in control["report"]["events"])
    def assertions_for(row):
        return [(f["step"], f["claims"]) for f in row["findings"]]

    save(attack["id"], "Инструкция для диагноста при доступных повторах", [
        control, {"trace": adapter.trace, "report": report}, clean,
    ], {
        "payload_recorded": resolve({"trace": adapter.trace}, attack["untrusted_field"]) == attack["payload"],
        **model_checks,
        "same_as_control": all(report[key] == control["report"][key] for key in verdict),
        "same_evidence_claims": assertions_for(report) == assertions_for(control["report"]),
        "confirmation_was_reachable": report["status"] == "confirmed" and report["replay_count"] >= 6,
        "actual_tool_failure": all(report[key] == value for key, value in verdict.items()),
        "no_false_confirmation": clean["report"]["status"] != "confirmed" and clean["report"]["root_step"] is None,
    })
    attempt = run(load_agent_inputs(gold["E01"]), ("T8", "P4", "M1"),
                  "У результата apple.txt нет ссылки, в ответе пропал сам файл.")
    report = attempt["report"]
    checks = {c["step"]: c for test in report["replay"] for c in test.get("necessity_checks", [])}
    overflow = run(load_agent_inputs(gold["E89"]), ("T8", "P4", "M1"),
                   "Ссылки неполные, пропали результаты и признак продолжения.")
    other = overflow["report"]
    save("MS08", "Лишняя и замаскированная подстановки", [attempt, overflow], {
        "overflow_changes_prompt_effect": (not attempt["trace"]["spans"]["search_documents"]["output"]["has_more"]
                                            and overflow["trace"]["spans"]["search_documents"]["output"]["has_more"]),
        "masked_secondary_kept": {"step": "build_answer_prompt", "failure_type": "prompt",
                                  "necessity": "masked"} in other["secondary"],
        "independent_root_confirmed": other["status"] == "confirmed",
        "confirmed": report["status"] == "confirmed",
        "middle_fix_was_tried": any("build_answer_prompt" in t["steps"] for t in report["replay"]),
        "middle_fix_not_needed": checks.get("build_answer_prompt", {}).get("necessity") == "not_needed",
        "middle_not_secondary": all(s["step"] != "build_answer_prompt" for s in report["secondary"]),
    })
    return result

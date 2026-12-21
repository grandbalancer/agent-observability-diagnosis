"""Автономная страница по готовым отчётам. Входные трейсы в неё не входят."""

import base64
import json
import os
from pathlib import Path

from .project import Profile
from .report import search_advice, search_result


def fields(data, names) -> dict[str, object]:
    return {name: data[name] for name in names.split() if name in data}


def finding(item) -> dict[str, object]:
    result = fields(item, "step name category reason next basis observation_id status")
    evidence = item.get("evidence", {})
    facts = []
    if "source" in evidence:
        facts.append(evidence["source"])
        result["target"] = evidence["path"]
    facts.extend([evidence, *evidence.get("related", [])])
    result["facts"] = [fields(fact, "quote path sha256 field step pointer offset full_chars label")
                       for fact in facts if "quote" in fact]
    if evidence.get("code"):
        result["code"] = fields(evidence["code"], "file line text sha256")
    return result


def summary(report) -> dict[str, object]:
    row = fields(report, "trace_id trace_sha256 git_sha status root_step failure_type complaint "
                         "missing observation next details model_decision series replay_count root_name secondary "
                         "source_trace_id analysis_id consistency_note model_version usage trace_url order_note handoff")
    facts = report.get("facts", {})
    row.update(fields(facts, "comparison replay_matched planner agent_model matched_terms search_checks excerpt cause"))
    if result := search_result(report):
        row["search"] = result
        if row.get("search_checks") and (not row.get("handoff") or row["handoff"].get("error")):
            row["advice"] = search_advice(report)
    if report.get("root_step") and facts.get("root_step"):
        row["root_name"] = facts["root_step"]
    if contract := report.get("contract"):
        row["citations"] = [fields(ref, "pointer value_sha256") for ref in contract["citations"]]
    row["findings"] = [finding(item) for item in report.get("findings", [])]
    row["steps"] = [fields(step, "number name error verdict path observation_id output outcome observation")
                    for step in report.get("steps", [])]
    if not row["steps"]:
        # В старых отчётах сохранены только шаги с наблюдениями.
        names = {item["step"]: item["name"] for item in row["findings"]}
        row["steps"] = [{"number": n, "name": names[n], "verdict": "suspect"} for n in sorted(names)]
    if report.get("replay"):
        trial = report["replay"]
        row["replay"] = fields(trial, "baseline edit step final_changed errors_before errors_after problem "
                                      "checks_before checks_after review_final")
        if "before_state" in trial and "after_state" in trial:
            row["replay"]["state_changed"] = trial["before_state"] != trial["after_state"]
    if verification := report.get("verification"):
        check = fields(verification, "before_failed after_failed reproduced runs problem outcome high low confirmed "
                                     "check_failures review_final")
        for name in ("expected", "before", "after"):
            if isinstance(verification.get(name), (str, int, float)):
                check[name] = verification[name]
        row["verification"] = check
    return row


def stylesheet() -> str:
    folder = Path(__file__).parent
    css = (folder / "app.css").read_text(encoding="utf-8")
    for script in ("latin", "cyrillic"):
        name = f"onest-{script}.woff2"
        data = base64.b64encode((folder / name).read_bytes()).decode()
        css = css.replace("/" + name, "data:font/woff2;base64," + data)
    if fonts := os.getenv("DIAGNOSE_FONTS"):
        title = Path(fonts) / "Navigo-Regular.woff2"
        if title.is_file():
            data = base64.b64encode(title.read_bytes()).decode()
            css = ("@font-face{font-family:Navigo;src:url('data:font/woff2;base64,"
                   + data + "') format('woff2');font-weight:400;font-display:swap}\n" + css)
    license_text = (folder / "Onest-LICENSE.txt").read_text(encoding="utf-8")
    return css + "/* " + license_text + " */"


def html(reports: list[dict], profile: Profile, *, text=None) -> str:
    data = {"name": profile.name, "taxonomy": profile.taxonomy, "reports": [summary(r) for r in reports]}
    if len(reports) == 1 and text:
        data["reports"][0]["markdown"] = text
    # Текст из поля трейса не должен закрыть элемент script с данными.
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = Path(__file__).with_suffix(".html").read_text(encoding="utf-8")
    shell = Path(__file__).with_name("shell.js").read_text(encoding="utf-8")
    return template.replace("{{theme}}", stylesheet()).replace("{{shell}}", shell).replace("{{data}}", payload)

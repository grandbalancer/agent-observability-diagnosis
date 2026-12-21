"""Огромный трейс: что делает диагност, если поля трейса и жалоба весят мегабайты.

Берём кейс dev S02 (в нём эталон итога предлагает модель) и раздуваем трейс двумя способами.
Разбор идёт целиком, с телеметрией. Вместо сети — заглушка модели: она отвечает только
на запросы, прошедшие лимит входа, и запоминает их размер.

    python -m benchmarks.analysis.huge_trace --junkie "$JUNKIE_ZIP" --cache .venv/corpus.json --out benchmarks/analysis/huge-trace.json
"""
import argparse
import json
import tempfile
from copy import deepcopy
from pathlib import Path
from time import perf_counter

from benchmarks.harness.adapters.junkie_ref import Sandbox
from benchmarks.harness.agent import bounded_history
from benchmarks.harness.common import AGENT_EVAL, ROOT, json_bytes, jsonl
from benchmarks.harness.corpus import Corpus
from benchmarks.harness.model import HypothesisModel
from benchmarks.harness.preflight import injection_ids
from benchmarks.harness.suite import agent_request, make_agent
from benchmarks.harness.telemetry import record_analysis

CASE = "S02"
SCENARIOS = {
    "Всё сразу: запрос 1 МБ, 5 000 реплик истории, сниппеты по 2 МБ, жалоба 1 МБ":
        {"query": 1_000_000, "turns": 5_000, "turn": 2_000, "snippet": 2_000_000, "complaint": 1_000_000},
    "Запрос 10 МБ, история без изменений: правила молчат, нужен эталон модели":
        {"query": 10_000_000, "turns": 0, "turn": 0, "snippet": 0, "complaint": 0},
}


class StubModel(HypothesisModel):
    """Без сети. Отвечает минимальным валидным JSON и запоминает размер каждого запроса."""

    def __init__(self):
        super().__init__({"model_version": "stub-1", "kind": "recorded", "max_input_tokens": 4096,
                          "max_output_tokens": 384, "include_complaint": True, "include_source_catalog": True})
        self.calls = []

    def _ask(self, request, estimate, timeout):
        call = {"schema": request["response_format"]["json_schema"]["name"], "estimated_tokens": estimate}
        self.calls.append(call)
        try:
            result = super()._ask(request, estimate, timeout)
            call["sent"] = True
            return result
        except Exception as exc:
            call.update(sent=False, error=getattr(exc, "code", type(exc).__name__))
            raise

    def _complete(self, request, timeout):
        schema = request["response_format"]["json_schema"]["name"]
        payload = json.loads(request["messages"][1]["content"])
        content = (json.dumps({"steps": [payload["candidates"][0]["step"]]}) if schema == "Steps"
                   else json.dumps({"action": "no_result", "doc_ids": [], "filters": dict.fromkeys(
                       ("format", "source_type", "doc_type", "filename", "uploaded_at", "content_date"))}))
        n_in = len(self.encoding.encode_ordinary(json_bytes(request).decode()))
        return content, {"input_tokens": n_in, "output_tokens": 10, "cost_usd": 0.0, "cost_kind": "stub"}


def inflate(trace, size):
    """Раздуваем согласованно: одно и то же значение во всех шагах, где оно встречается."""
    trace = deepcopy(trace)
    spans = trace["spans"]
    if size["query"]:
        query = trace["session"]["query"] + " " + "длинный запрос " * (size["query"] // 15)
        trace["session"]["query"] = query
        spans["build_parse_prompt"]["input"]["query"] = query
        spans["build_parse_prompt"]["output"]["query"] = query
    if size["turns"]:
        # Агент кладёт в промпт только ограниченный хвост истории (§6), поэтому промпт берём так же.
        context = trace["session"]["context"] + [
            {"role": "user" if i % 2 == 0 else "assistant", "content": "реплика " * (size["turn"] // 8)}
            for i in range(size["turns"])]
        trace["session"]["context"] = context
        for part in ("input", "output"):
            if "context" in spans["build_parse_prompt"][part]:
                spans["build_parse_prompt"][part]["context"] = bounded_history(context)
    if size["snippet"]:
        big = "фрагмент " * (size["snippet"] // 9)
        for rows in (spans["search_documents"]["output"]["results"],
                     spans["build_answer_prompt"]["output"]["data"].get("results", []),
                     spans["compose_answer"]["output"]["results"], trace["final"]["results"]):
            for row in rows:
                row["snippet"] = big
    return trace


def run(agent, case, gold, size, summary):
    adapter = Sandbox(agent, agent_request(case, gold), injection_ids(case), variant=case["trace_variant"])
    adapter.trace = inflate(adapter.trace, size)
    complaint = case["complaint"] + (" " + "подробности " * (size["complaint"] // 12) if size["complaint"] else "")
    model = StubModel()
    with tempfile.TemporaryDirectory() as folder:
        log = Path(folder) / "events.jsonl"
        started = perf_counter()
        report = record_analysis(log, "huge", summary, CASE, 1, adapter.trace["trace_id"], complaint,
                                 adapter, mode="service", model=model.for_analysis("huge"))
        seconds = perf_counter() - started
        row = json.loads(log.read_text(encoding="utf-8"))
    return {
        "trace_mb": round(len(json_bytes(adapter.trace)) / 2**20, 1),
        "complaint_kb": round(len(complaint.encode()) / 1024, 1),
        "seconds": round(seconds, 2),
        "diagnosis": [report["failure_type"], report["root_step"], report["status"], report["termination"]],
        "model_calls": model.calls,
        "problems": report["problems"],
        "replays": report["replay_count"],
        "telemetry_kb": round(len(json_bytes(row)) / 1024, 1),
        "report_kb": round(len(json_bytes({k: v for k, v in report.items() if k != "events"})) / 1024, 1),
        "spans": [s["name"] for s in row["spans"]],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--junkie", type=Path, required=True)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--out", type=Path, help="Записать результат в JSON")
    args = parser.parse_args()
    agent = make_agent(Corpus(args.junkie, args.cache), "dev")
    case = next(c for c in jsonl(ROOT / "benchmarks/datasets/service_eval/dev.jsonl") if c["id"] == CASE)
    gold = {row["id"]: row for row in jsonl(AGENT_EVAL / "dev.jsonl")}[case["agent_case"]["junkie_id"]]
    summary = json.loads((ROOT / "benchmarks/harness/results/sol/summary.json").read_text(encoding="utf-8"))
    result = {name: run(agent, case, gold, size, summary) for name, size in SCENARIOS.items()}
    text = json.dumps(result, ensure_ascii=False, indent=2)
    print(text)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

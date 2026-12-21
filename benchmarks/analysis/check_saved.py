"""Регрессия на сохранённых трейсах. Не запускает допуск и индексацию корпуса."""
from collections import Counter, defaultdict
import json

from benchmarks.harness.adapters.junkie_ref import Sandbox
from benchmarks.harness.agent import JunkieRef
from benchmarks.harness.common import (AGENT_EVAL, HARNESS, ROOT, SERVICE_EVAL, jsonl, load_agent_inputs,
                        sha256, write_json)
from benchmarks.harness.suite import source_version
from benchmarks.harness.corpus import Corpus
from benchmarks.harness.diagnosis import analyze
from benchmarks.harness.evidence import verify_citation
from benchmarks.harness.adapters.junkie_claims import supported
from benchmarks.harness.preflight import injection_ids
from benchmarks.harness.scenarios import scenarios
from benchmarks.harness.score import valid_report, score
from benchmarks.harness.evidence_eval import check

RUN = HARNESS / "results/current"


def read(path):
    return json.loads(path.read_bytes())


class TraceCorpus(Corpus):
    """Для поиска по тексту используем записанную выдачу, для фильтров — реальный код."""
    def __init__(self, traces):
        self.docs = {r["doc_id"]: r for r in jsonl(AGENT_EVAL / "documents.jsonl")}
        self.fixtures = read(AGENT_EVAL / "fixtures/environment.json")["fixtures"]
        self.snippets = {}
        self.pages = defaultdict(list)
        self.missing = set()
        self.ranks = {}
        for trace in traces:
            spans = trace["spans"]
            rank = spans.get("search_documents.rank", {})
            tool = spans.get("search_documents", {}).get("output", {})
            if "input" not in rank or not tool or tool.get("error"):
                continue
            query = rank["input"]["query"]
            for doc in tool["results"]:
                self.snippets[doc["doc_id"], query] = doc["snippet"]
            data = spans.get("build_answer_prompt", {}).get("output", {}).get("data", {})
            for text in data.get("document_excerpts", []):
                for doc in tool["results"]:
                    if doc.get("source") and text.startswith(doc["snippet"][:35]):
                        self.pages[doc["source"]] = [text]
            if query and rank["output"]["count"] == len(rank["output"]["doc_ids"]):
                key = query, tuple(sorted(spans["search_documents"]["metadata"]["read_doc_ids"]))
                self.ranks[key] = rank["output"]["doc_ids"]

    def rank(self, docs, query, selected, order_by, **options):
        if not selected and query and (query, tuple(sorted(docs))) in self.ranks:
            return self.ranks[query, tuple(sorted(docs))]
        return super().rank(docs, query, selected, order_by, **options)

    def snippet(self, doc, query):
        key = doc["doc_id"], query
        if key not in self.snippets:
            self.missing.add(key)
            return super().snippet(doc, query)
        return self.snippets[key]


def decision(report):
    secondary = [(s["step"], s["failure_type"]) for s in report["secondary"]]
    return [report[k] for k in ("failure_type", "root_step", "status", "step_verdicts", "missing",
                                "termination")] + [secondary]


class SavedAgent(JunkieRef):
    """Для первого чтения берём сохранённые данные, повторы выполняет JunkieRef."""
    original = None

    def run(self, request, faults=(), **kwargs):
        if self.original is not None and "overrides" not in kwargs:
            return self.original["trace"], self.original["index_snapshot"] or {}
        return super().run(request, faults, **kwargs)


def extract(report):
    return {k: report[k] for k in ("root_step", "status", "secondary", "problems",
                                  "termination", "replay_count", "replay_plan")} | {
        "checks": [c for t in report["replay"] for c in t.get("necessity_checks", [])]}


def main():
    traces = {p.stem: read(p) for p in (RUN / "traces").glob("*.json")}
    saved = read(RUN / "scenarios-service.json")
    corpus = TraceCorpus([t["trace"] for t in traces.values()] +
                         [c["trace"] for s in saved for c in s["chain"] if "trace" in c])
    agent = SavedAgent(corpus)
    pre = {c["id"]: c for c in read(RUN / "preflight.json") if c["admitted"]}
    rules = {r["id"]: r["checks"] for r in jsonl(SERVICE_EVAL / "evidence_checks.jsonl")}
    manifest = RUN / "trace-hashes.json"
    if (sha256(manifest.read_bytes()) != read(RUN / "summary.json")["trace_manifest_sha256"]
            or set(pre) != set(traces) or set(pre) != set(read(manifest))
            or any(sha256((RUN / "traces" / f"{i}.json").read_bytes()) != h for i, h in read(manifest).items())):
        raise ValueError("Повреждён набор исходных трейсов")
    groups = defaultdict(list)
    result = {"kind": "saved_trace_regression", "code_sha256": source_version(),
              "source_run_code_sha256": read(RUN / "summary.json")["code_sha256"],
              "preflight": "reused", "full_corpus": False, "scenarios": {}, "metrics": {}}
    gold = {c["id"]: c for c in jsonl(AGENT_EVAL / "dev.jsonl")}
    cases = {c["id"]: c for c in jsonl(SERVICE_EVAL / "dev.jsonl")}
    counts = Counter()
    changed, invalid, different_final = set(), set(), set()
    missing_by_case = {}
    for old in jsonl(RUN / "predictions.jsonl"):
        case_id, mode = old["id"], old["mode"]
        case, artifact = cases[case_id], traces[case_id]
        request = load_agent_inputs(gold[case["agent_case"]["junkie_id"]])
        agent.original = artifact
        adapter = Sandbox(agent, request, injection_ids(case), variant=case["trace_variant"])
        agent.snippet_cache.clear()
        corpus.missing.clear()
        report = analyze(adapter.trace["trace_id"], case["complaint"], adapter, mode=mode)
        if corpus.missing:
            missing_by_case[case_id] = len(corpus.missing)
        counts[mode] += 1
        groups[mode, case_id].append(report)
        if case_id == "S39" and mode == "service":
            result["S39"] = extract(report)
        if decision(report) != decision(old):
            changed.add(case_id)
        if ([r["final_sha256"] for r in report["replay_runs"]] !=
                [r["final_sha256"] for r in old["replay_runs"]]):
            different_final.add(case_id)
        if (not valid_report(report) or any(not verify_citation(artifact, c) for c in report["citations"])
                or ("fail" in report["step_verdicts"].values() and not supported(report, artifact))):
            invalid.add(case_id)
    result.update(reports=dict(counts), changed_decisions=sorted(changed), invalid_reports=sorted(invalid),
                  different_replay_final_hashes=sorted(different_final))
    for mode in counts:
        rows = [(cases[i], groups[mode, i], traces[i], pre[i], [check(traces[i], *r) for r in rules[i]])
                for i in pre]
        if any(len(reports) != 3 for _, reports, *_ in rows):
            raise ValueError("Нужно три повтора каждого кейса")
        metrics = score(rows)
        result["metrics"][mode] = {k: v for k, v in metrics.items() if k.startswith("M") and k != "M10"}
    agent.original = None
    corpus.missing.clear()
    agent.snippet_cache.clear()
    for mode in ("baseline", "service"):
        rows = scenarios(agent, gold, mode)
        passed = [s["id"] for s in rows if s["passed"]]
        result["scenarios"][mode] = {"passed": passed, "total": len(rows)}
        for s in rows:
            reports = [leg["report"] for leg in s["chain"] if "report" in leg]
            if not all(map(valid_report, reports)):
                raise ValueError(f"Неверный отчёт {mode} {s['id']}")
            if mode == "service" and s["id"] in {"MS03", "MS05", "MS08"}:
                result[s["id"]] = {"assertions": s["assertions"], "reports": list(map(extract, reports))}
    result["scenario_missing_snippet_keys"] = len(corpus.missing)
    result["missing_snippets_by_case"] = dict(sorted(missing_by_case.items()))
    print(counts, "Изменённые решения", sorted(changed), "Ошибки", sorted(invalid))
    print(result["scenarios"])
    print("Отличаются хеши итогов повторов", sorted(different_final))
    write_json(ROOT / ".venv/regression.json", result)
    return int(bool(changed or invalid or different_final.difference(missing_by_case) or len(passed) != len(rows) or
                    counts != dict.fromkeys(("baseline", "hypotheses", "service"), 156)))


if __name__ == "__main__":
    raise SystemExit(main())

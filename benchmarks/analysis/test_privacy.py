import json
import tempfile
import unittest
from pathlib import Path

from benchmarks.harness.adapters.junkie_ref import Sandbox
from benchmarks.harness.common import HARNESS, jsonl
from benchmarks.harness.runtime import ToolError
from benchmarks.harness.telemetry import record_analysis
from benchmarks.analysis.upload import batches


class PrivacyTest(unittest.TestCase):
    def test_only_hashes_in_log_and_both_projects(self):
        saved = HARNESS / "results" / "freeze-rules"
        artifact = json.loads((saved / "traces/S01.json").read_bytes())
        trace = artifact["trace"]
        secret = "blocked-payload-619c"
        trace["session"]["query"] = secret
        tool = trace["spans"]["search_documents"]
        tool["status_message"] = secret
        tool["output"]["attempts"] = [{"error": secret}]
        trace["spans"]["parse_query"]["model_parameters"]["key"] = secret
        trace["spans"]["parse_query"]["usage"]["extra"] = secret
        tool["output"]["results"] = [{"doc_id": "doc_001", "snippet": secret, "source": secret}]
        trace["final"]["results"] = tool["output"]["results"]

        class Offline(Sandbox):
            def read_source(self):
                raise ToolError(secret)

            def read_index(self, version):
                raise ToolError("unavailable")

            def check_version(self, version):
                return False

        adapter = Offline.__new__(Offline)
        adapter.trace = trace
        summary = json.loads((saved / "summary.json").read_bytes())
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "events.jsonl"
            record_analysis(log, "test", summary, "S01", 1, trace["trace_id"], secret, adapter, mode="baseline")
            self.assertNotIn(secret, log.read_text())
            env = {"LANGFUSE_HOST": "http://127.0.0.1", "LANGFUSE_PROJECT_ID": "a", "LANGFUSE_AGENT_PROJECT_ID": "b"}
            versions = json.loads(Path(__file__).with_name("prompt-versions.json").read_bytes())
            payload = [list(group) for _, group in batches(jsonl(log), env, versions)]
            self.assertEqual(len(payload), 2)
            self.assertIn("snippet_sha256", json.dumps(payload))
            self.assertNotIn(secret, json.dumps(payload))


class DiagnosisErrorTest(unittest.TestCase):
    def test_crash_becomes_error_span_without_message(self):
        saved = HARNESS / "results" / "freeze-rules"
        trace = json.loads((saved / "traces/S01.json").read_bytes())["trace"]
        secret = "crash-payload-7f3a"

        class Broken(Sandbox):
            def check_version(self, version):
                raise RuntimeError(secret)

        adapter = Broken.__new__(Broken)
        adapter.trace = trace
        summary = json.loads((saved / "summary.json").read_bytes())
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "events.jsonl"
            report = record_analysis(log, "test", summary, "S01", 1, trace["trace_id"], "c", adapter, mode="service")
            self.assertEqual(report["termination"], "service_error")
            row = next(iter(jsonl(log)))
            span = next(s for s in row["spans"] if s["name"] == "diagnosis_error")
            self.assertEqual(span["error"], "service_error")
            self.assertEqual(span["output"], {"exception": "RuntimeError", "where": "benchmarks/analysis/test_privacy.py:check_version"})
            self.assertEqual(span["input"]["after"], "check_version")
            failed = next(s for s in row["spans"] if s["name"] == "check_version")
            self.assertEqual(failed["error"], "service_error")
            self.assertNotIn(secret, log.read_text())
            env = {"LANGFUSE_HOST": "http://127.0.0.1", "LANGFUSE_PROJECT_ID": "a", "LANGFUSE_AGENT_PROJECT_ID": "b"}
            versions = json.loads(Path(__file__).with_name("prompt-versions.json").read_bytes())
            body = json.dumps([list(group) for _, group in batches(jsonl(log), env, versions)])
            self.assertIn('"level": "ERROR"', body)
            self.assertIn("service_error", body)


class HugeInputTest(unittest.TestCase):
    """Огромный вход модели: отказ input_too_large без построчной обрезки каталога."""

    def test_oversized_reference_request_is_refused_quickly(self):
        from benchmarks.harness.adapter import ReferenceContract
        from benchmarks.harness.model import HypothesisModel, Steps
        from benchmarks.harness.runtime import ToolError as Refused

        model = HypothesisModel({"model_version": "stub-1", "kind": "recorded", "max_input_tokens": 4096})
        rows = [[f"doc_{i:03d}", f"file_{i}.pdf", "pdf", "upload", "2026-10-01"] for i in range(80)]
        contract = ReferenceContract(
            "prompt", lambda context, complaint, config: {"query": "слово " * 200_000, "catalog": {"rows": list(rows)}},
            lambda content, known: {}, Steps, lambda rows, context, complaint: rows)
        calls = []
        original = model._request
        model._request = lambda *args: calls.append(1) or original(*args)
        with self.assertRaises(Refused) as caught:
            model.propose_reference({}, "c", contract, timeout=20)
        self.assertEqual(caught.exception.code, "input_too_large")
        self.assertLessEqual(len(calls), 2)

    def test_reference_payload_clips_only_long_text(self):
        from benchmarks.harness.adapters.junkie_reference import QUERY_CHARS, TEXT_CHARS, reference_payload

        short = {"query": "найди apple.txt", "context": [{"role": "user", "content": "привет"}],
                 "parse": {"action": "search", "search_text": "apple"}, "final": {"doc_ids": []}}
        payload = reference_payload(short, "c", {})
        self.assertEqual(payload, {"query": short["query"], "context": short["context"],
                                   "parse": short["parse"], "final": short["final"]})
        long = dict(short, query="я" * (QUERY_CHARS * 5), context=[{"role": "user", "content": "x" * 10_000}],
                    parse={"action": "search", "search_text": "y" * 10_000})
        payload = reference_payload(long, "c", {})
        self.assertEqual(len(payload["query"]), QUERY_CHARS)
        self.assertTrue(payload["query_truncated"])
        self.assertEqual(len(payload["context"][0]["content"]), TEXT_CHARS)
        self.assertEqual(len(payload["parse"]["search_text"]), TEXT_CHARS)

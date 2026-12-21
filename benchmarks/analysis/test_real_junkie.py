import json
import tempfile
import unittest
from pathlib import Path

from benchmarks.harness.adapters import junkie_ref
from benchmarks.harness.adapters.junkie_live import JunkieLive, PURPOSES, model_span
from benchmarks.harness.common import jsonl
from benchmarks.harness.runtime import ToolError
from .compare_junkie import read_answers
from .real_junkie import DATA, SAMPLE, diagnose, write_cards


class LiveJunkieTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.traces = jsonl(DATA / "traces.jsonl")

    def test_reuse_rules_and_reports(self):
        self.assertIs(JunkieLive.observe, junkie_ref.observe)
        reports = jsonl(DATA / "predictions.jsonl")
        self.assertEqual(len(reports), 10)
        for key, trace, expected in zip(SAMPLE, self.traces, reports, strict=True):
            report = diagnose(trace)
            self.assertTrue(trace["trace_id"].endswith(key[2:]))
            for field in ("findings", "status", "root_step", "failure_type", "missing", "citations"):
                self.assertEqual(report[field], expected[field])
            self.assertEqual(report["status"], "probable" if key == "02/E16" else "unresolved")
            self.assertEqual(report["termination"], "insufficient_data")
            self.assertEqual(report["replay_count"], 0)
            self.assertTrue({"git_sha", "prompt_version", "index_version", "index_snapshot"} <= set(report["missing"]))
            self.assertEqual("generation_io" in report["missing"], key.startswith("01/"))

    def test_no_evaluator_or_snippets_in_input(self):
        raw = json.dumps(self.traces)
        for key in ("expected", "gold_steps", "expected_calls", "observations", "snippet", "checks", "metrics"):
            self.assertNotIn(f'"{key}"', raw)

    def test_unavailable_and_missing_trace(self):
        adapter = JunkieLive(self.traces[0])
        with self.assertRaisesRegex(ToolError, "unavailable"):
            adapter.replay({})
        with self.assertRaisesRegex(ToolError, "unavailable"):
            adapter.read_index(None)
        with self.assertRaisesRegex(ToolError, "not_found"):
            adapter.get_trace("unknown")

    def test_steps_and_prompt_hash(self):
        self.assertEqual(PURPOSES, {"query": "parse_query", "choose": "choose", "metadata": "metadata"})
        self.assertEqual(set(PURPOSES.values()), JunkieLive.description.generations)
        step = {"purpose": "query", "input": {}, "output": {"filters": {}}, "prompt_sha256": "invalid"}
        with self.assertRaises(ValueError):
            model_span(step, {"query": "changed"})

    def test_blind_materials(self):
        with tempfile.TemporaryDirectory() as folder:
            rebuilt = Path(folder) / "participant"
            write_cards(rebuilt, self.traces)
            for path in rebuilt.iterdir():
                for participant in ("P3", "P4"):
                    self.assertEqual(path.read_bytes(), (DATA / participant / path.name).read_bytes())
            cards = (rebuilt / "cards.md").read_text(encoding="utf-8")
            self.assertEqual(cards.count("## J"), 10)
            self.assertNotRegex(cards, r"\bE\d+\b|explicit_filter_missing|probable|gold_steps|expected|snippet")
            with self.assertRaises(ValueError):
                read_answers(rebuilt / "answers.csv")

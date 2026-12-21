import ast
from pathlib import Path
import unittest
from uuid import uuid4

from .adapter import AgentDescription, ConfirmationRule, ReplayEstimate, STOCHASTIC_RULE
from .diagnosis import analyze
from .runtime import Limits, ToolError
from .score import render, valid_report


class CounterAdapter:
    """Счётчик должен вернуть единицу, затем она попадает в ответ."""
    description = AgentDescription(("count", "emit"), {"count": "tool", "emit": "model"}, {"emit"}, {"count"})

    def get_trace(self, trace_id):
        return {"trace_id": trace_id, "metadata": {"git_sha": "fixture", "index_version": "v1"},
                "spans": {"count": {"input": [], "output": 0}, "emit": {"input": 0, "output": 0}}, "final": 0}

    def check_version(self, version): return version == "fixture"
    def read_source(self): return {"count": 1}
    def read_index(self, version): return {}
    def missing_io(self, trace): return []
    def rules_reference(self, trace, source, complaint): return None
    def is_deterministic(self, trace): return True
    def estimate_replay(self): return ReplayEstimate(0.01, 0.02)
    def target(self, trace, source, complaint, reference): return source["count"]
    def correct(self, trace, source, target, reference): return trace["final"] == target
    def replacement(self, step, trace, source, target, reference): return target
    def evidence(self, *args): return [], []

    def observe(self, trace, source, index, complaint, **kwargs):
        if trace["spans"]["count"]["output"] == 1:
            return {}
        return {"count": {"step": "count", "reasons": ["wrong_count"], "claims": [], "evidence": []}}

    def replay(self, overrides):
        trace = self.get_trace(uuid4().hex)
        value = overrides.get("count", 0)
        trace["spans"]["count"]["output"] = value
        trace["spans"]["emit"] = {"input": value, "output": value}
        return dict(trace, final=value)


class AdapterTests(unittest.TestCase):
    def test_core_has_no_transitive_agent_import(self):
        folder = Path(__file__).parent
        pending = ["diagnosis", "runtime", "adapter", "model"]
        checked = set()
        while pending:
            module = pending.pop()
            if module in checked:
                continue
            checked.add(module)
            tree = ast.parse((folder / (module + ".py")).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    names = [node.module] if node.module else [a.name for a in node.names]
                elif isinstance(node, ast.Import):
                    names = [a.name for a in node.names]
                else:
                    continue
                for name in names:
                    name = name.removeprefix("benchmarks.harness.")
                    self.assertNotIn(name.split(".")[0], {"adapters", "agent", "reference", "query", "corpus"})
                    if (folder / (name + ".py")).is_file():
                        pending.append(name)

    def test_two_step_agent(self):
        report = analyze("counter", "Ожидалась единица", CounterAdapter())
        self.assertEqual((report["root_step"], report["failure_type"], report["status"]),
                         ("count", "tool", "confirmed"))
        self.assertTrue(valid_report(report))
        self.assertIn("wrong_count", render(report))
        self.assertEqual(report["step_verdicts"], {"count": "fail", "emit": "ok"})

    def test_mid_series_exhaustion(self):
        class WithTimeout(CounterAdapter):
            attempts = 0

            def replay(self, overrides):
                self.attempts += 1
                if self.attempts in {5, 7}:
                    raise ToolError("timeout")
                return super().replay(overrides)

        report = analyze("counter", "", WithTimeout(), limits=Limits(steps=11))
        self.assertEqual(report["termination"], "step_budget")
        self.assertEqual(report["status"], "probable")
        self.assertEqual(report["replay_plan"]["retry_reserve"], 1)
        self.assertEqual(report["replay_plan"]["attempts"], report["replay_actual"]["attempts"])
        self.assertAlmostEqual(report["replay_plan"]["usd"], .07)
        self.assertAlmostEqual(report["replay_plan"]["seconds"], .14)
        self.assertEqual(report["replay"][-1]["completed"], 2)
        self.assertTrue(valid_report(report))

    def test_unaffordable_series_never_starts(self):
        for limits in (Limits(usd=0.05), Limits(seconds=0.10), Limits(replays=5), Limits(steps=9)):
            with self.subTest(limits=limits):
                report = analyze("counter", "", CounterAdapter(), limits=limits)
                self.assertEqual(report["termination"], "replay_budget_insufficient")
                self.assertEqual(report["replay_actual"]["attempts"], 0)
                self.assertEqual(report["replay_plan"]["deferred_candidates"], ["count"])

    def test_stochastic_rule_comes_from_description(self):
        class Stochastic(CounterAdapter):
            def is_deterministic(self, trace): return False

        report = analyze("counter", "", Stochastic())
        test = report["replay"][-1]
        self.assertEqual((test["n"], test["high"], test["low"]), (7, 6, 1))
        self.assertEqual(report["replay_plan"]["rule"], {"n": 7, "high": 6, "low": 1})
        self.assertEqual(report["status"], "confirmed")
        self.assertTrue(valid_report(report))
        forged = dict(report, replay=[dict(test, low=3)])
        self.assertFalse(valid_report(forged))

    def test_junkie_ref_keeps_control_rule(self):
        from .adapters.junkie_ref import DESCRIPTION
        self.assertEqual(DESCRIPTION.stochastic_rule, ConfirmationRule(5, 4, 1))
        self.assertEqual(DESCRIPTION.deterministic_rule, ConfirmationRule(3, 3, 0))
        self.assertEqual(STOCHASTIC_RULE, ConfirmationRule(7, 6, 1))
        for bad in ((5, 1, 4), (3, 4, 0), (3, 3, 3)):
            with self.assertRaises(ValueError):
                ConfirmationRule(*bad)

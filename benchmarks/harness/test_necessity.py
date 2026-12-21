"""Регрессии проверки составного сбоя без модели и внешнего корпуса."""
from copy import deepcopy
from dataclasses import replace
import unittest

from .adapters.junkie_ref import DESCRIPTION
from .diagnosis import analyze
from .runtime import Limits
from .score import valid_report, render
from .test_adapter import CounterAdapter


class Pair(CounterAdapter):
    # Оба шага имеют локальные дефекты. Независимый контроль может требовать оба исправления.
    independent = True
    ambiguous = False
    omissions = 0

    def observe(self, trace, *args, **kwargs):
        return {s: {"step": s, "reasons": ["wrong_count"], "claims": [], "evidence": []}
                for s in self.description.steps if trace["spans"][s]["output"] != 1}

    def replay(self, overrides):
        row = super().replay(overrides)
        row["spans"]["emit"]["output"] = overrides.get("emit", 0)
        row["final"] = int("emit" in overrides and ("count" in overrides or not self.independent))
        if self.ambiguous and list(overrides) == ["count"]:
            self.omissions += 1
            row["final"] = int(self.omissions == 4)
        return row


class NecessityTests(unittest.TestCase):
    def run_pair(self, *, independent=True, masked=False, ambiguous=False, budget=30):
        agent = Pair()
        agent.independent, agent.ambiguous = independent, ambiguous
        if masked:
            agent.description = replace(agent.description, consumers={"count": ("emit",)})
        report = analyze("pair", "", agent, limits=Limits(replays=budget))
        self.assertTrue(valid_report(report))
        return report

    def test_masked_and_redundant_roots_are_probable(self):
        for masked, reason in [(False, "not_needed"), (True, "masked")]:
            report = self.run_pair(independent=False, masked=masked)
            self.assertEqual(report["status"], "probable")
            self.assertIn({"tool": "necessity", "error": "root_" + reason}, report["problems"])
            self.assertFalse(valid_report(dict(report, status="confirmed")))
            self.assertEqual(report["secondary"][0]["necessity"], "needed")

    def test_omission_journal_is_required(self):
        report = self.run_pair()
        self.assertEqual(report["status"], "confirmed")
        forged = deepcopy(report)
        del forged["replay"][-1]["necessity_checks"]
        self.assertFalse(valid_report(forged))
        report["replay_runs"][-1]["overrides_sha256"] = "fake"
        self.assertFalse(valid_report(report))

    def test_budget_before_root_and_before_secondary(self):
        for budget, status in [(9, "probable"), (12, "confirmed")]:
            report = self.run_pair(budget=budget)
            self.assertEqual(report["status"], status)
            self.assertEqual(report["secondary"][0]["necessity"], "unchecked")
            self.assertIn("unchecked", render(report))
            self.assertFalse(valid_report(dict(report, secondary=[])))

    def test_consumer_effect_depends_on_overflow(self):
        step = "build_answer_prompt"
        row = {"spans": {step: {"output": {"data": {}}},
                         "compose_answer": {"input": {"action": "search"}}}}
        for flag, expected in [(True, ["compose_answer"]), (False, [])]:
            value = {"data": {"has_more": flag}}
            self.assertEqual(DESCRIPTION.masked_by(step, row, value, {"compose_answer": {}}), expected)
            self.assertEqual(DESCRIPTION.masked_by(step, row, value, {}), [])

    def test_forged_prefix_and_secondary_rejected(self):
        report = self.run_pair()
        forged = deepcopy(report)
        forged["replay_runs"][3]["substitutions"] = ["emit"]
        self.assertFalse(valid_report(forged))
        report["secondary"][0]["necessity"] = "unchecked"
        self.assertFalse(valid_report(report))

    def test_ambiguous_secondary(self):
        report = self.run_pair(ambiguous=True)
        self.assertEqual(report["secondary"][0]["necessity"], "inconclusive")
        self.assertFalse(valid_report(dict(report, secondary=[])))

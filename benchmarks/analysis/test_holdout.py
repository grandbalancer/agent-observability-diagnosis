import json
import unittest
from collections import Counter

from benchmarks.harness.common import SERVICE_EVAL
from benchmarks.analysis.holdout import convert
from benchmarks.analysis.north_star import assign, correct, quotas, select


class HoldoutTest(unittest.TestCase):
    def test_quotas_follow_manifest_classes(self):
        counts = json.loads((SERVICE_EVAL / "holdout" / "manifest.json").read_text(encoding="utf-8"))["counts"]
        result = quotas(counts, 20)
        self.assertEqual(sum(result.values()), 20)
        self.assertEqual(result, {"retrieval": 4, "prompt": 4, "model": 4, "tool": 4,
                                  "no_failure": 2, "incomplete": 1, "compound": 1})

    def test_each_case_in_both_modes_and_ten_per_mode(self):
        classes = {f"H{i:02}": cls for i, cls in enumerate(
            ["retrieval"] * 4 + ["prompt"] * 4 + ["model"] * 4 + ["tool"] * 4
            + ["no_failure"] * 2 + ["incomplete", "compound"], 1)}
        plan = assign(list(classes), classes, 42)
        for person in ("P1", "P2"):
            self.assertEqual(Counter(plan[person].values()), {"H0": 10, "service": 10})
        self.assertTrue(all(plan["P1"][c] != plan["P2"][c] for c in classes))

    def test_selection_uses_only_admitted_cases(self):
        cases = [{"id": f"H{i:02}", "failure_class": "tool"} for i in range(1, 6)]
        self.assertEqual(len(select(cases, {"H01", "H02", "H03"}, 2, 42)), 2)
        self.assertTrue(set(select(cases, {"H01", "H02", "H03"}, 2, 42)) <= {"H01", "H02", "H03"})

    def test_unresolved_counts_only_where_gold_is_not_scored(self):
        scored = {"failure_type": "retrieval", "root_step": "search_documents.rank", "score_type_step": True}
        self.assertFalse(correct({"failure_type": "unresolved", "root_step": ""}, scored))
        self.assertTrue(correct({"failure_type": "unresolved", "root_step": ""}, dict(scored, score_type_step=False)))
        self.assertTrue(correct({"failure_type": "retrieval", "root_step": "search_documents.rank"}, scored))

    def test_convert_keeps_old_status_aside(self):
        row = {"id": "H01", "expected": {"failure_type": "tool", "status": "confirmed", "confirmable": True}}
        new = convert([row])[0]
        self.assertEqual(new["expected"], {"failure_type": "tool"})
        self.assertEqual(new["historical"], {"status": "confirmed", "confirmable": True})



class HoldoutAgentTest(unittest.TestCase):
    def test_garbled_detects_cp1251_mojibake_only(self):
        from benchmarks.harness.holdout_agent import garbled, mojibake
        self.assertTrue(garbled(mojibake("запись камер и IMU")))
        self.assertFalse(garbled("запись камер и IMU"))
        self.assertFalse(garbled(mojibake("ASCII only")))

    def test_reference_parse_takes_gold_fields_over_rules(self):
        from benchmarks.harness.holdout_agent import reference_parse, same_query
        clean = {"action": "search", "search_text": "открой", "filters": {"format": "pdf"},
                 "order_by": "relevance", "selected_ids": []}
        ref = {"action": "clarify", "search": False, "filters": {}, "order_by": "relevance",
               "search_text_contains": None}
        parsed = reference_parse(clean, ref)
        self.assertEqual((parsed["action"], parsed["filters"]), ("clarify", {}))
        self.assertTrue(same_query(parsed, dict(parsed)))
        self.assertFalse(same_query(parsed, dict(parsed, search_text="linux")))

    def test_new_symptoms_in_both_directions(self):
        from benchmarks.harness.preflight import complaint_visible
        docs = {"doc_1": {"path": "corpus/a.pdf"}}
        gold = {"expected": {"relevant_doc_ids": ["doc_1"], "filters": {}}}
        row = {"doc_id": "doc_1", "snippet": "a", "source": "corpus/a.pdf", "title": "a.pdf"}

        def trace(action="search", results=(), has_more=False, tool=None):
            return {"final": {"action": action, "results": list(results), "has_more": has_more},
                    "spans": {"search_documents": {"output": {"results": tool if tool is not None else list(results)}}}}

        clarify, search = trace("clarify"), trace("search", [row])
        self.assertTrue(complaint_visible("clarify", clarify, search, gold, docs))
        self.assertTrue(complaint_visible("has_more", trace(), trace(has_more=True), gold, docs))
        invented = dict(row, doc_id="doc_x")
        self.assertTrue(complaint_visible("invented_doc", search, trace("search", [row, invented], tool=[row]), gold, docs))
        self.assertTrue(complaint_visible("wrong_snippet", search, trace("search", [dict(row, snippet="b")]), gold, docs))
        self.assertTrue(complaint_visible("overflow", search, trace("search", [row] * 1 + [dict(row, doc_id=f"d{i}") for i in range(6)]), gold, docs))



class HoldoutFixesTest(unittest.TestCase):
    """Исправления после разборов 3.6 на сохранённых трейсах holdout."""

    def observe(self, case):
        from benchmarks.harness.adapters.junkie_ref import observe
        from benchmarks.harness.common import ROOT
        artifact = json.loads((ROOT / "benchmarks/harness/results/holdout-rules/traces" / f"{case}.json").read_text(encoding="utf-8"))
        return observe(artifact["trace"], artifact["source_manifest"], artifact["index_snapshot"],
                       artifact["request"]["complaint"], advanced=True)

    def test_h24_string_results_is_tool_finding(self):
        findings = self.observe("H24")
        self.assertIn("invalid_tool_results", findings["search_documents"]["reasons"])

    def test_h15_no_retry_claim_without_second_attempt(self):
        findings = self.observe("H15")
        self.assertNotIn("invalid_arguments_retry", findings["search_documents"]["reasons"])
        self.assertIn("tool_error", findings["search_documents"]["reasons"])


if __name__ == "__main__":
    unittest.main()

import json
import unittest
from collections import Counter

from kt3.common import SERVICE_EVAL
from kt4.holdout import convert
from kt4.north_star import assign, correct, quotas, select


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


if __name__ == "__main__":
    unittest.main()

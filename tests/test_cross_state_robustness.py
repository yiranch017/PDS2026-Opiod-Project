import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analyze_policy import MORTALITY, SHIPMENTS
from cross_state_robustness import build_matrix, temporal_results


class RobustnessMatrixTests(unittest.TestCase):
    def test_matrix_keeps_outcome_specific_cells_and_result_types(self):
        details = pd.DataFrame([
            ("main", "Florida", SHIPMENTS, -0.2),
            ("main", "Washington", SHIPMENTS, -0.1),
            ("exclude_flagged_shipments", "Florida", SHIPMENTS, -0.05),
            ("conditional_did_high", "Washington", MORTALITY, 6.4),
        ], columns=["specification_id", "treated_state", "outcome", "estimate"])
        matrix = build_matrix(details).set_index("specification_id")

        self.assertEqual(matrix.loc["main", "wa_shipment"], -0.1)
        self.assertTrue(pd.isna(matrix.loc["exclude_flagged_shipments", "fl_mortality"]))
        self.assertTrue(pd.isna(matrix.loc["conditional_did_high", "wa_shipment"]))
        self.assertEqual(matrix.loc["conditional_did_high", "wa_mortality"], 6.4)
        self.assertEqual(matrix.loc["conditional_did_high", "result_type"], "bound_upper")

    def test_temporal_checks_change_one_window_and_exclude_rollout_from_real_benchmark(self):
        annual = pd.DataFrame(
            {"treated": [0, 2, 4, 6, 80, 12, 13, 14, 15, 16], "controls": 0},
            index=pd.Index(range(2006, 2016), name="year"),
        ).assign(gap=lambda data: data.treated - data.controls)

        rows, horizons, placebos, event = temporal_results(annual, 2010, {})
        estimates = {row["specification_id"]: row["estimate"] for row in rows}
        self.assertEqual(estimates, {
            "last_three_pre_full_post": 10,
            "matched_three_pre_and_post": 9,
            "latest_placebo": 4,
            "placebo_real_benchmark": 7.5,
        })
        self.assertEqual([row["estimate"] for row in horizons if row["pre_window"] == "full_pre"], [9, 9.5, 10])
        self.assertEqual(placebos[0]["placebo_post_end_year"], 2009)
        self.assertEqual(event.loc[event.event_year.eq(0), "period"].item(), "transition")

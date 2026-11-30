import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analyze_policy import MORTALITY, SHIPMENTS
from cross_state_robustness import build_matrix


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

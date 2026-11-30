import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from audit_mortality_missingness import D1, validate_support


class MortalityMissingnessAuditTests(unittest.TestCase):
    def test_both_endpoints_exclude_missing_source_and_incompatible_geography(self):
        sample = pd.DataFrame({
            f"{D1}_status": ["reported", "not_in_export", "explicit_missing",
                             "no_source_county_year", "boundary_not_comparable"],
            D1: [20, None, None, None, None],
            f"{D1}_lower": [20, 0, None, None, None],
            f"{D1}_upper": [20, 9, None, None, None],
            f"{D1}_reported_subtotal": [20, None, None, None, 12],
            "mortality_primary_eligible": [True, False, False, False, False],
            "has_mortality_source_row": [True, True, True, False, True],
            "mortality_geography_comparable": [True, True, True, True, False],
            "mortality_source_components": [1, 1, 1, 0, 1],
        })
        observed, bounded = validate_support(sample)
        self.assertEqual(observed.tolist(), [True, False, False, False, False])
        self.assertEqual(bounded.tolist(), [True, True, False, False, False])

        for row in (2, 3, 4):
            with self.subTest(row=row):
                invalid = sample.copy()
                invalid.loc[row, [f"{D1}_lower", f"{D1}_upper"]] = [0, 9]
                with self.assertRaisesRegex(ValueError, "common bound support"):
                    validate_support(invalid)

        sample.loc[1, f"{D1}_upper"] = None
        with self.assertRaisesRegex(ValueError, "common bound support"):
            validate_support(sample)

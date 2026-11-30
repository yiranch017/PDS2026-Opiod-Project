import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from washington_validation import validate_washington, validate_estimates


class WashingtonValidationTests(unittest.TestCase):
    def test_rejects_florida_results(self):
        #make a small washington example
        controls = pd.DataFrame({
            "state_fips": ["45", "23", "49"],
            "selected": [True, True, True],
        })

        rates = {
            "mortality": pd.DataFrame({
                "year": [2011, 2012, 2013] * 4,
                "state_fips": ["53"] * 3 + ["45"] * 3
                              + ["23"] * 3 + ["49"] * 3,
                "rate": [10, 11, 12, 8, 8, 8, 9, 9, 9, 7, 7, 7],
            })
        }

        annual = pd.DataFrame({
            "outcome": ["mortality"] * 3,
            "year": [2011, 2012, 2013],
            "event_year": [-1, 0, 1],
            "treated": [10, 11, 12],
            "controls": [8, 8, 8],
            "gap": [2, 3, 4],
            "gap_change_vs_last_pre": [0, 1, 2],
        })

        #washington should pass
        validate_washington(annual, controls, rates)

        #florida results should not be labeled washington
        annual["treated"] = [20, 21, 22]
        with self.assertRaises(ValueError):
            validate_washington(annual, controls, rates)

        #wrong intervention year should also fail
        annual["treated"] = [10, 11, 12]
        annual["event_year"] = [1, 2, 3]
        with self.assertRaises(ValueError):
            validate_washington(annual, controls, rates)
    
    def test_rejects_mixed_estimates(self):
        years = list(range(2006, 2016))

        annual = pd.DataFrame({
            "outcome": ["mortality"] * 10,
            "year": years,
            "gap": [2] * 6 + [3, 4, 5, 6],
        })

        estimates = pd.DataFrame({
            "outcome": ["mortality"],
            "scenario": ["main"],
            "did": [3.0],
        })

        # Washington estimate matches its annual trends
        validate_estimates(estimates, annual)

        # Florida estimate substituted into Washington inputs
        estimates["did"] = -6.26

        with self.assertRaises(ValueError):
            validate_estimates(estimates, annual)



if __name__ == "__main__":
    unittest.main()
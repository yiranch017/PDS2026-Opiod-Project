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
        from analyze_policy import ELIGIBILITY, comparison, contrasts

        controls = pd.DataFrame({
            "state_fips": ["45", "23", "49"],
            "selected": [True, True, True],
        })
        selected = ["45", "23", "49"]
        years = list(range(2006, 2016))

        rates = {}
        annual_rows = []
        estimates_rows = []
        for outcome in ELIGIBILITY:
            rows = []
            for fips, start, slope in [
                ("53", 10.0, 0.3),
                ("45", 8.0, 0.2),
                ("23", 9.0, 0.1),
                ("49", 7.0, 0.25),
            ]:
                for year in years:
                    rows.append({
                        "state_fips": fips,
                        "year": year,
                        "rate": start + slope * (year - 2006),
                        "county_jackknife_se": 0.1,
                    })
            rates[outcome] = pd.DataFrame(rows)
            for scenario, states in [
                ("main", selected),
                ("omit_45", ["23", "49"]),
                ("omit_23", ["45", "49"]),
                ("omit_49", ["45", "23"]),
            ]:
                compare = comparison(rates[outcome], "53", states)
                estimates_rows.append({
                    "outcome": outcome,
                    "scenario": scenario,
                    **contrasts(compare, 2012),
                })
                if scenario == "main":
                    annual_rows.append(
                        compare.reset_index().assign(outcome=outcome)
                    )

        annual = pd.concat(annual_rows, ignore_index=True)
        estimates = pd.DataFrame(estimates_rows)

        # All matching estimates pass.
        validate_estimates(estimates, annual, controls, rates)

        # An unrecognized leave-one-out row must not appear in the report.
        unexpected = estimates.loc[estimates["scenario"].eq("omit_23")].assign(scenario="omit_12")
        with self.assertRaisesRegex(ValueError, "unexpected Washington scenario"):
            validate_estimates(pd.concat([estimates, unexpected]), annual, controls, rates)

        # Swapping only a "Without Maine" estimate must fail.
        wrong = estimates.copy()
        mask = wrong["scenario"].eq("omit_23")
        wrong.loc[mask, "did"] += 1
        with self.assertRaises(ValueError):
            validate_estimates(wrong, annual, controls, rates)

        # Changing the reported trend-adjusted estimate must fail.
        wrong = estimates.copy()
        mask = wrong["scenario"].eq("main")
        wrong.loc[mask, "did_after_extrapolating_pre_gap_trend"] += 1
        with self.assertRaises(ValueError):
            validate_estimates(wrong, annual, controls, rates)

        # Dropping mortality from BOTH files must fail.
        no_mortality = next(iter(ELIGIBILITY))
        for outcome in ELIGIBILITY:
            if "deaths_" in outcome:
                no_mortality = outcome
        with self.assertRaises(ValueError):
            validate_estimates(
                estimates[estimates["outcome"].ne(no_mortality)],
                annual[annual["outcome"].ne(no_mortality)],
                controls,
                rates,
            )


if __name__ == "__main__":
    unittest.main()

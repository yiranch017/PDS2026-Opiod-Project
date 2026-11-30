import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analyze_policy import ELIGIBILITY, YEARS, comparison, contrasts
from compare_state_results import controls_without_post_adoptions, read_results


class CrossStateResultsTests(unittest.TestCase):
    def test_policy_screen_requires_known_no_adoption_in_each_post_year(self):
        states = ["01", "02", "04", "05", "06", "08", "09"]
        ranking = pd.DataFrame({"score": [1, 2, 3, 4, 5, 6, None]}, index=states)
        rows = [
            (state, year, state == "04" and year == 2015,
             None if state == "05" and year == 2015 else state == "08" and year == 2012)
            for state in states for year in range(2012, 2016)
            if (state, year) != ("06", 2013)
        ]
        policies = pd.DataFrame(rows, columns=[
            "state_fips", "year", "pdmp_access_adopted", "naloxone_access_adopted",
        ])

        self.assertEqual(controls_without_post_adoptions(ranking, policies, 2012), ["01", "02", "08"])

    def test_rejects_mixed_estimates_even_when_annual_file_matches(self):
        treated, intervention, controls = "12", 2010, ["10", "26", "42"]
        rates = {
            outcome: pd.DataFrame([
                {"state_fips": fips, "year": year, "rate": base + .2 * (year - 2006),
                 "county_jackknife_se": .1}
                for fips, base in zip([treated, *controls], [10, 8, 7, 6])
                for year in YEARS
            ])
            for outcome in ELIGIBILITY
        }
        rows, frames = [], []
        for outcome, table in rates.items():
            annual = comparison(table, treated, controls)
            rows.append({"outcome": outcome, "scenario": "main", **contrasts(annual, intervention)})
            frames.append(annual.assign(
                outcome=outcome, event_year=annual.index - intervention,
                gap_change_vs_last_pre=annual.gap - annual.loc[intervention - 1, "gap"],
            ).reset_index())

        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            pd.DataFrame({"state_fips": controls, "selected": True}).to_csv(
                folder / "control_selection.csv", index=False,
            )
            pd.concat(frames).to_csv(folder / "annual_trends.csv", index=False)
            pd.DataFrame(rows).to_csv(folder / "estimates.csv", index=False)
            read_results(folder, intervention, controls, rates, treated)

            rows[0]["did"] += 1
            pd.DataFrame(rows).to_csv(folder / "estimates.csv", index=False)
            with self.assertRaisesRegex(ValueError, "main estimates do not match"):
                read_results(folder, intervention, controls, rates, treated)

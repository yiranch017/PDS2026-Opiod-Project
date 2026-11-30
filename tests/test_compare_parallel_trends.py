import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from compare_parallel_trends import event_time_gaps, gap_diagnostics, placebo_diagnostics


class ParallelTrendsTests(unittest.TestCase):
    def test_gap_slope_and_detrended_rmse_use_distinct_features(self):
        # The residuals sum to zero and are orthogonal to the fitted linear trend.
        gap = pd.Series([2, 2, 4, 8], index=[2006, 2007, 2008, 2009])
        metrics, trend = gap_diagnostics(gap, 2010)

        self.assertAlmostEqual(metrics["pre_gap_slope_per_year"], 2)
        self.assertAlmostEqual(metrics["detrended_gap_rmse"], 1)
        self.assertAlmostEqual(metrics["pre_gap_change_first_to_last"], 6)
        self.assertAlmostEqual(trend[1], 9)

    def test_event_time_uses_last_pre_year_and_marks_transition(self):
        annual = pd.DataFrame({"gap": [2, 4, 10, 3]}, index=pd.Index(range(2008, 2012), name="year"))
        result = event_time_gaps(annual, 2010, trend=(2, 6))

        self.assertEqual(result.event_year.tolist(), [-2, -1, 0, 1])
        self.assertEqual(result.period.tolist(), ["pre", "pre", "transition", "post"])
        self.assertEqual(result.gap_change_vs_last_pre.tolist(), [-2, 0, 6, -1])
        self.assertEqual(result.extrapolated_pre_gap.tolist(), [2, 4, 6, 8])

    def test_placebo_windows_stay_before_actual_intervention(self):
        gap = pd.Series([0, 1, 2, 3, 6, 7, 100, 9, 12, 500], index=range(2006, 2016))
        washington = list(placebo_diagnostics(gap, 2012))
        self.assertEqual([row["placebo_first_post_year"] for row in washington], [2008, 2009, 2010])
        self.assertEqual([row["placebo_did"] for row in washington], [2, 3, 4])
        self.assertEqual([row["last_four_pre_years"] for row in washington], [False, False, True])
        self.assertEqual(washington[-1]["placebo_post_end_year"], 2011)
        self.assertEqual(washington[-1]["real_two_year_did"], 4)

        florida = list(placebo_diagnostics(gap, 2010))
        self.assertEqual(len(florida), 1)
        self.assertEqual(florida[0]["placebo_post_end_year"], 2009)
        self.assertTrue(florida[0]["last_four_pre_years"])

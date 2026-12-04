import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from make_report_assets import fit_periods


class ReportFitTests(unittest.TestCase):
    def test_rollout_outlier_does_not_enter_either_fitted_period(self):
        years = pd.Index(range(2006, 2016), name="year")
        values = np.where(years < 2010, 10 + 2 * (years - 2010), 20 - 3 * (years - 2010)).astype(float)
        values[years == 2010] = 1000000
        annual = pd.DataFrame({"treated": values, "controls": 2 * values}, index=years)
        fits = fit_periods(annual, 2010).set_index(["series", "period"])
        for column, multiplier in [("treated", 1), ("controls", 2)]:
            self.assertAlmostEqual(fits.loc[(column, "pre"), "annual_slope"], 2 * multiplier)
            self.assertAlmostEqual(fits.loc[(column, "post"), "annual_slope"], -3 * multiplier)
            self.assertAlmostEqual(fits.loc[(column, "pre"), "intercept_at_rollout"], 10 * multiplier)
            self.assertAlmostEqual(fits.loc[(column, "post"), "intercept_at_rollout"], 20 * multiplier)
            self.assertEqual(fits.loc[(column, "pre"), "n_years"], 4)
            self.assertEqual(fits.loc[(column, "post"), "n_years"], 5)


if __name__ == "__main__":
    unittest.main()

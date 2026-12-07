"""Compare pre-policy gaps and counterfactual trend sensitivity in both state studies."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_policy import (
    ELIGIBILITY, comparison, contrasts, fit_gap_trend, read_inputs, select_controls, state_rates,
)
from compare_state_results import CONTROL_COUNT, EXCLUDE, STUDIES, UNITS, control_columns, read_results
from plot_state_comparison import draw_prepolicy_gaps, draw_prepolicy_rates


def gap_diagnostics(pre_gap, intervention):
    """Fit the pre-policy gap and measure deviations in the outcome's original units."""
    slope, intercept = fit_gap_trend(pre_gap, intervention)
    fitted = intercept + slope * (pre_gap.index - intervention)
    return {
        "pre_gap_slope_per_year": slope,
        "detrended_gap_rmse": np.sqrt(np.mean((pre_gap - fitted) ** 2)),
        "pre_gap_change_first_to_last": pre_gap.iloc[-1] - pre_gap.iloc[0],
        "max_abs_pre_gap_from_last_pre": (pre_gap - pre_gap.iloc[-1]).abs().max(),
    }, (slope, intercept)


def estimate_columns(annual, intervention):
    estimates = contrasts(annual, intervention)
    return {
        "standard_did": estimates["did"],
        "pretrend_extrapolated_did": estimates["did_after_extrapolating_pre_gap_trend"],
    }


def control_pretrends(table, treated, controls, ranking, intervention, pooled_metrics):
    """Compare each control alone and measure how omitting it changes the pooled result."""
    summaries, paths = [], []
    for fips in controls:
        remaining = [control for control in controls if control != fips]
        for group, members in [("individual", [fips]), ("leave_one_out", remaining)]:
            annual = comparison(table, treated, members)
            pre = annual.loc[:intervention - 1]
            metrics, trend = gap_diagnostics(pre.gap, intervention)
            group_columns = {
                "comparison_group": group,
                **control_columns(members, ranking),
            }
            summaries.append({
                **group_columns,
                "focal_control_fips": fips,
                "focal_control": ranking.loc[fips, "state_name"],
                **metrics,
                "slope_difference_from_pooled": (
                    metrics["pre_gap_slope_per_year"] - pooled_metrics["pre_gap_slope_per_year"]
                ),
                **estimate_columns(annual, intervention),
            })
            if group == "individual":
                paths.append(event_time_gaps(pre, intervention, trend).assign(**group_columns))
    return summaries, paths


def event_time_gaps(annual, intervention, trend):
    """Anchor annual gaps at event year −1 and identify the transition separately."""
    event_year = annual.index - intervention
    slope, intercept = trend
    reference = annual.loc[intervention - 1, "gap"]
    return annual.assign(
        event_year=event_year,
        period=np.select([event_year < 0, event_year == 0], ["pre", "transition"], default="post"),
        gap_change_vs_last_pre=annual.gap - reference,
        extrapolated_pre_gap=intercept + slope * event_year,
    ).reset_index()


def placebo_diagnostics(gap, intervention):
    """Compare adjacent two-year means entirely within the actual pre-policy period."""
    pre = gap.loc[:intervention - 1]
    real_pre = pre.iloc[-2:]
    real_post = gap.loc[intervention + 1:intervention + 2]
    for start in range(len(pre) - 3):
        window = pre.iloc[start:start + 4]
        placebo_pre, placebo_post = window.iloc[:2], window.iloc[2:]
        yield {
            "placebo_first_post_year": placebo_post.index[0],
            "placebo_pre_start_year": placebo_pre.index[0],
            "placebo_pre_end_year": placebo_pre.index[-1],
            "placebo_post_end_year": placebo_post.index[-1],
            "last_four_pre_years": placebo_post.index[-1] == intervention - 1,
            "placebo_did": placebo_post.mean() - placebo_pre.mean(),
            "real_two_year_pre_mean_gap": real_pre.mean(),
            "real_two_year_post_mean_gap": real_post.mean(),
            "real_two_year_did": real_post.mean() - real_pre.mean(),
        }


def summarize(inputs, result_folders):
    panel, policies, context = read_inputs(inputs)
    rates = {outcome: state_rates(panel, outcome, panel[flag]) for outcome, flag in ELIGIBILITY.items()}
    summaries, controls_summary, events, placebos = [], [], [], []
    for state, (treated, intervention) in STUDIES.items():
        controls, ranking = select_controls(
            policies, context, rates, treated, intervention, EXCLUDE, CONTROL_COUNT,
        )
        read_results(result_folders[state], intervention, controls, rates, treated)

        for outcome, table in rates.items():
            study = {"treated_state": state, "treated_fips": treated, "outcome": outcome,
                     "unit": UNITS[outcome], "intervention_year": intervention}
            pooled = {**study, **control_columns(controls, ranking)}
            annual = comparison(table, treated, controls)
            pre = annual.loc[:intervention - 1, "gap"]
            metrics, trend = gap_diagnostics(pre, intervention)
            # Compare both states over the same number of years before their interventions.
            matched_metrics, _ = gap_diagnostics(pre.iloc[-4:], intervention)
            estimates = estimate_columns(annual, intervention)
            summaries.append({
                **pooled,
                "pre_start_year": pre.index[0],
                "pre_end_year": pre.index[-1],
                "n_pre_years": len(pre),
                **metrics,
                "last_four_pre_gap_slope_per_year": matched_metrics["pre_gap_slope_per_year"],
                "last_four_detrended_gap_rmse": matched_metrics["detrended_gap_rmse"],
                **estimates,
                "did_change_after_extrapolation": estimates["pretrend_extrapolated_did"] - estimates["standard_did"],
            })
            control_rows, control_paths = control_pretrends(table, treated, controls, ranking, intervention, metrics)
            controls_summary.extend({**study, **row} for row in control_rows)
            events.append(event_time_gaps(annual, intervention, trend).assign(**pooled, comparison_group="pooled"))
            events.extend(path.assign(**study) for path in control_paths)
            placebos.extend({**pooled, **row} for row in placebo_diagnostics(annual.gap, intervention))

    event_time = pd.concat(events, ignore_index=True)
    event_keys = ["treated_state", "treated_fips", "outcome", "unit", "comparison_group",
                  "control_states", "year", "event_year", "period"]
    return {
        "pretrend_diagnostics": pd.DataFrame(summaries),
        "individual_control_pretrends": pd.DataFrame(controls_summary),
        "pretrend_event_time": event_time[[*event_keys, *event_time.columns.difference(event_keys, sort=False)]],
        "placebo_diagnostics": pd.DataFrame(placebos),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"), help="Prepared Parquet input directory")
    parser.add_argument("--florida", type=Path, default=Path("outputs/florida_analysis"))
    parser.add_argument("--washington", type=Path, default=Path("outputs/washington_analysis"))
    parser.add_argument("--output", type=Path, default=Path("outputs/cross_state_analysis"))
    args = parser.parse_args()

    tables = summarize(args.inputs, {"Florida": args.florida, "Washington": args.washington})
    args.output.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(args.output / f"{name}.csv", index=False, float_format="%.8f")
    pre = tables["pretrend_event_time"].loc[lambda data: data.period.eq("pre")]
    draw_prepolicy_rates(pre.loc[pre.comparison_group.eq("pooled")], args.output / "pretrend_comparison.png")
    draw_prepolicy_gaps(pre, args.output / "prepolicy_gap_trends.png")


if __name__ == "__main__":
    main()

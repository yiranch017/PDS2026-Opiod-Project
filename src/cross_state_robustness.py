"""Recompute the Florida and Washington robustness matrix from the prepared panel."""

import argparse
from pathlib import Path

import pandas as pd

from analyze_policy import (
    ELIGIBILITY, MORTALITY, SHIPMENTS, YEARS, contrasts, fit_gap_trend, policy_estimates, read_inputs, state_rates,
)
from compare_parallel_trends import event_time_gaps, placebo_diagnostics
from compare_state_results import (
    MATCHED_POST, NO_POST_POLICY, NO_POST_PRESCRIBING, STUDIES, UNITS, control_columns,
    robustness_results, study_control_sets,
)
from plot_state_comparison import draw_outcome_robustness

MODEL = "Model specification"
CONTROLS = "Control groups"
TIME = "Time windows"
QUALITY = "Data quality"

# Order follows the research priorities in the report. Each check addresses one risk.
SPECIFICATIONS = {
    "main": (MODEL, "Baseline DiD", "Reference specification", "estimate"),
    "pretrend_extrapolation": (MODEL, "Pretrend extrapolation", "Persistent pre-policy gap trends", "estimate"),
    **{
        f"omit_rank_{rank}": (
            CONTROLS, f"Omit baseline control ranked {rank}", "Influence of a single comparison state", "estimate",
        )
        for rank in (1, 2, 3)
    },
    "add_population": (CONTROLS, "Add population to control ranking", "State size differences", "estimate"),
    "context_priority": (CONTROLS, "Give state context 50% weight",
                         "Sensitivity to how comparability is scored", "estimate"),
    NO_POST_PRESCRIBING: (CONTROLS, "Exclude later prescribing adoptions",
                          "Changes in prescribing policies among controls", "estimate"),
    NO_POST_POLICY: (CONTROLS, "Exclude later adoptions in five tracked categories",
                     "Concurrent prescribing or overdose-response policies among controls", "estimate"),
    "first_full_post_year": (TIME, "First full post-policy year",
                             "Timing of changes after the rollout", "estimate"),
    MATCHED_POST: (TIME, "First three full post-policy years", "Unequal follow-up length", "estimate"),
    "last_three_pre_full_post": (TIME, "Last three pre-policy years with full follow-up",
                                 "Sensitivity to the pre-policy reference period", "estimate"),
    "matched_three_pre_and_post": (TIME, "Three pre-policy and three post-policy years",
                                   "Unequal pre-policy and post-policy window lengths", "estimate"),
    "include_transition_in_post": (TIME, "Include transition year in follow-up",
                                  "Timing of initial policy exposure", "estimate"),
    "latest_placebo": (TIME, "Latest pre-policy placebo",
                       "Similar gap changes before the intervention", "placebo"),
    "placebo_real_benchmark": (TIME, "Real two-year benchmark for the placebo",
                               "Unequal window lengths when comparing real and placebo values", "benchmark"),
    "complete_counties": (QUALITY, "Counties eligible in every year",
                          "Changing county coverage", "estimate"),
    "conditional_did_low": (QUALITY, "Conditional mortality bound: lower",
                            "Unknown counts in eligible absent mortality records", "bound_lower"),
    "conditional_did_high": (QUALITY, "Conditional mortality bound: upper",
                             "Unknown counts in eligible absent mortality records", "bound_upper"),
    "exclude_flagged_shipments": (QUALITY, "Exclude flagged shipment county-years",
                                  "Influence of unusually large or concentrated shipments", "estimate"),
}

MATRIX_COLUMNS = {
    ("Florida", SHIPMENTS): "fl_shipment",
    ("Washington", SHIPMENTS): "wa_shipment",
    ("Florida", MORTALITY): "fl_mortality",
    ("Washington", MORTALITY): "wa_mortality",
}
PLOT_ROWS = [
    ("Baseline DiD", ["main"], "point"),
    ("Pretrend extrapolation", ["pretrend_extrapolation"], "point"),
    ("Omit one control", [f"omit_rank_{rank}" for rank in (1, 2, 3)], "solid"),
    ("50% state context in ranking", ["context_priority"], "point"),
    ("No later adoption in five categories", [NO_POST_POLICY], "point"),
    ("First full post-policy year", ["first_full_post_year"], "point"),
    ("First three full post-policy years", [MATCHED_POST], "point"),
    ("Last three pre years, full follow-up", ["last_three_pre_full_post"], "point"),
    ("Three pre and three post years", ["matched_three_pre_and_post"], "point"),
    ("Counties eligible in every year", ["complete_counties"], "point"),
]


def specification_metadata():
    return pd.DataFrame.from_dict(
        SPECIFICATIONS, orient="index", columns=["category", "specification", "analytical_risk", "result_type"],
    ).rename_axis("specification_id")


def existing_specifications(robustness, controls, ranking, state, intervention):
    """Map each existing sensitivity to a shared row and retain the actual comparison set."""
    omitted_ids = {f"omit_{fips}": f"omit_rank_{rank}" for rank, fips in enumerate(controls, 1)}
    estimates = robustness.assign(specification_id=robustness.scenario.replace(omitted_ids))
    estimates = estimates.loc[estimates.specification_id.isin(SPECIFICATIONS) & estimates.outcome.isin(ELIGIBILITY)]
    estimates = estimates.assign(
        pretrend_extrapolated_estimate=estimates.did_after_extrapolating_pre_gap_trend.where(
            ~estimates.specification_id.isin(["conditional_did_low", "conditional_did_high"]),
        ),
    )
    fits = estimates.loc[estimates.specification_id.eq("main")].assign(
        specification_id="pretrend_extrapolation",
        did=lambda rows: rows.did_after_extrapolating_pre_gap_trend,
    )
    fields = [
        "specification_id", "scenario", "outcome", "unit", "control_fips", "control_states",
        "did", "post_start_year", "post_end_year", "pretrend_extrapolated_estimate",
    ]
    return pd.concat([estimates, fits], ignore_index=True)[fields].rename(columns={
        "scenario": "source_scenario", "did": "estimate",
    }).assign(
        treated_state=state, treated_fips=STUDIES[state][0], intervention_year=intervention,
        pre_start_year=YEARS[0], pre_end_year=intervention - 1,
        omitted_control=lambda rows: rows.source_scenario.map({
            scenario: ranking.loc[scenario.removeprefix("omit_"), "state_name"] for scenario in omitted_ids
        }),
    )


def build_matrix(details):
    """Pivot without aggregating, leaving outcome-specific or unavailable cells blank."""
    values = details.pivot(index="specification_id", columns=["treated_state", "outcome"], values="estimate")
    values = values.reindex(columns=pd.MultiIndex.from_tuples(MATRIX_COLUMNS))
    values.columns = list(MATRIX_COLUMNS.values())
    return specification_metadata().join(values).reset_index()


def window_estimate(annual, intervention, pre_start, post_end):
    result = contrasts(annual, intervention, last_year=post_end, pre_start_year=pre_start)
    return {
        "pre_start_year": pre_start, "pre_end_year": intervention - 1,
        "post_start_year": intervention + 1, "post_end_year": post_end,
        "estimate": result["did"],
        "pretrend_extrapolated_estimate": result["did_after_extrapolating_pre_gap_trend"],
    }


def temporal_results(annual, intervention, study):
    """Vary the windows with the same outcomes and controls, then retain annual gaps."""
    recent_start = intervention - 3
    horizons = [
        {**study, "pre_window": label, "post_years": horizon,
         **window_estimate(annual, intervention, start, intervention + horizon)}
        for label, start in [("full_pre", YEARS[0]), ("last_three_pre", recent_start)]
        for horizon in (1, 2, 3)
    ]
    alternative_pre = {
        **study, **window_estimate(annual, intervention, recent_start, YEARS[-1]),
        "specification_id": "last_three_pre_full_post", "source_scenario": "shorter_pre_window",
    }
    balanced = {
        **horizons[-1], "specification_id": "matched_three_pre_and_post", "source_scenario": "balanced_windows",
    }

    real_window = {
        "real_pre_start_year": intervention - 2, "real_pre_end_year": intervention - 1,
        "real_post_start_year": intervention + 1, "real_post_end_year": intervention + 2,
    }
    placebos = [{**study, **real_window, **row} for row in placebo_diagnostics(annual.gap, intervention)]
    latest = placebos[-1]
    placebo = {
        **study, "specification_id": "latest_placebo", "source_scenario": "last_four_pre_years",
        "pre_start_year": latest["placebo_pre_start_year"], "pre_end_year": latest["placebo_pre_end_year"],
        "post_start_year": latest["placebo_first_post_year"], "post_end_year": latest["placebo_post_end_year"],
        "estimate": latest["placebo_did"],
    }
    real = {
        **study, **{field.removeprefix("real_"): year for field, year in real_window.items()},
        "specification_id": "placebo_real_benchmark", "source_scenario": "real_two_year_did",
        "estimate": latest["real_two_year_did"],
    }
    pre = annual.loc[:intervention - 1, "gap"]
    event = event_time_gaps(annual, intervention, fit_gap_trend(pre, intervention)).assign(**study)
    return [alternative_pre, balanced, placebo, real], horizons, placebos, event


def summarize(inputs):
    panel, policies, context = read_inputs(inputs)
    rates = {outcome: state_rates(panel, outcome, panel[flag]) for outcome, flag in ELIGIBILITY.items()}
    details, horizons, placebos, event_paths = [], [], [], []
    for state, (treated, intervention) in STUDIES.items():
        sets, ranking = study_control_sets(policies, context, rates, treated, intervention)
        controls = sets["main"]
        sample = panel.loc[panel.state_fips.isin([treated, *controls])]
        annual, estimates = policy_estimates(
            sample, rates, treated, controls, sets.get(NO_POST_PRESCRIBING, []), intervention,
        )
        robustness = robustness_results(estimates, sets, ranking, rates, treated, intervention)
        details.append(existing_specifications(robustness, controls, ranking, state, intervention))
        for outcome, series in annual.items():
            study = {"treated_state": state, "treated_fips": treated, "outcome": outcome, "unit": UNITS[outcome],
                     "intervention_year": intervention, **control_columns(controls, ranking)}
            new_details, windows, checks, event = temporal_results(series, intervention, study)
            details.append(pd.DataFrame(new_details))
            horizons.extend(windows)
            placebos.extend(checks)
            event_paths.append(event)

    details = pd.concat(details, ignore_index=True).drop(
        columns=["pre_window", "post_years"],
    ).join(specification_metadata(), on="specification_id")
    return {
        "robustness_matrix": build_matrix(details),
        "robustness_details": details,
        "common_horizon_estimates": pd.DataFrame(horizons),
        "placebo_estimates": pd.DataFrame(placebos),
        "robustness_event_time": pd.concat(event_paths, ignore_index=True),
    }


def draw_figures(matrix, output):
    shipment_columns = {state: MATRIX_COLUMNS[state, SHIPMENTS] for state in STUDIES}
    mortality_columns = {state: MATRIX_COLUMNS[state, MORTALITY] for state in STUDIES}
    draw_outcome_robustness(
        matrix, shipment_columns, [*PLOT_ROWS, ("Exclude flagged shipments", ["exclude_flagged_shipments"], "point")],
        "Robustness of recorded opioid shipment estimates", UNITS[SHIPMENTS],
        "Solid segments show the range after omitting one control at a time.",
        output / "shipment_robustness.png",
    )
    draw_outcome_robustness(
        matrix, mortality_columns,
        [*PLOT_ROWS, ("Conditional missing-count bounds", ["conditional_did_low", "conditional_did_high"], "dotted")],
        "Robustness of unintentional drug overdose mortality estimates", UNITS[MORTALITY],
        "Solid segments show control-omission ranges. Dotted segments show conditional missing-count bounds.",
        output / "mortality_robustness.png",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"), help="Prepared Parquet input directory")
    parser.add_argument("--output", type=Path, default=Path("outputs/cross_state_analysis"))
    args = parser.parse_args()

    tables = summarize(args.inputs)
    args.output.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(args.output / f"{name}.csv", index=False, float_format="%.8f")
    draw_figures(tables["robustness_matrix"], args.output)


if __name__ == "__main__":
    main()

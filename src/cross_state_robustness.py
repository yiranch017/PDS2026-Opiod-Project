"""Recompute the Florida and Washington robustness matrix from the prepared panel."""

import argparse
from pathlib import Path

import pandas as pd

from analyze_policy import ELIGIBILITY, MORTALITY, SHIPMENTS, YEARS, policy_estimates, read_inputs, state_rates
from compare_state_results import (
    NO_POST_POLICY, NO_POST_PRESCRIBING, STUDIES, robustness_results, study_control_sets,
)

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


def specification_metadata():
    return pd.DataFrame.from_dict(
        SPECIFICATIONS, orient="index", columns=["category", "specification", "analytical_risk", "result_type"],
    ).rename_axis("specification_id")


def existing_specifications(robustness, controls, ranking, state, intervention):
    """Map each existing sensitivity to a shared row and retain the actual comparison set."""
    omitted_ids = {f"omit_{fips}": f"omit_rank_{rank}" for rank, fips in enumerate(controls, 1)}
    estimates = robustness.assign(specification_id=robustness.scenario.replace(omitted_ids))
    estimates = estimates.loc[estimates.specification_id.isin(SPECIFICATIONS) & estimates.outcome.isin(ELIGIBILITY)]
    fits = estimates.loc[estimates.specification_id.eq("main")].assign(
        specification_id="pretrend_extrapolation",
        did=lambda rows: rows.did_after_extrapolating_pre_gap_trend,
    )
    fields = [
        "specification_id", "scenario", "outcome", "unit", "control_fips", "control_states",
        "did", "post_start_year", "post_end_year",
    ]
    return pd.concat([estimates, fits], ignore_index=True)[fields].rename(columns={
        "scenario": "source_scenario", "did": "estimate",
    }).assign(
        treated_state=state, intervention_year=intervention,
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


def summarize(inputs):
    panel, policies, context = read_inputs(inputs)
    rates = {outcome: state_rates(panel, outcome, panel[flag]) for outcome, flag in ELIGIBILITY.items()}
    details = []
    for state, (treated, intervention) in STUDIES.items():
        sets, ranking = study_control_sets(policies, context, rates, treated, intervention)
        controls = sets["main"]
        sample = panel.loc[panel.state_fips.isin([treated, *controls])]
        _, estimates = policy_estimates(sample, rates, treated, controls, sets.get(NO_POST_PRESCRIBING, []), intervention)
        robustness = robustness_results(estimates, sets, ranking, rates, treated, intervention)
        details.append(existing_specifications(robustness, controls, ranking, state, intervention))

    details = pd.concat(details, ignore_index=True).join(specification_metadata(), on="specification_id")
    return {"robustness_matrix": build_matrix(details), "robustness_details": details}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"), help="Prepared Parquet input directory")
    parser.add_argument("--output", type=Path, default=Path("outputs/cross_state_analysis"))
    args = parser.parse_args()

    tables = summarize(args.inputs)
    args.output.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(args.output / f"{name}.csv", index=False, float_format="%.8f")


if __name__ == "__main__":
    main()

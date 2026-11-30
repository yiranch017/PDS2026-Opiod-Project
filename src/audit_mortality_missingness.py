"""Audit D1 mortality population coverage and independently reconcile both bound endpoints."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_policy import ELIGIBILITY, MORTALITY, read_inputs, select_controls, state_rates
from compare_state_results import CONTROL_COUNT, EXCLUDE, STUDIES

D1 = "deaths_unintentional"
STATUSES = ("reported", "not_in_export", "explicit_missing", "no_source_county_year", "boundary_not_comparable")
CASE_ESTIMATES = ("main", "complete_counties", "conditional_did_low", "conditional_did_high")


def validate_support(sample):
    """Check that only reported and eligible absent D1 rows have count endpoints."""
    status = sample[f"{D1}_status"]
    observed, absent = status.eq("reported"), status.eq("not_in_export")
    counts = sample[D1]
    lower, upper = sample[f"{D1}_lower"], sample[f"{D1}_upper"]
    has_bounds = lower.notna() & upper.notna()
    eligible = sample.mortality_primary_eligible
    if not status.isin(STATUSES).all() or eligible.isna().any() or observed.ne(eligible).any():
        raise ValueError("D1 status or primary eligibility is inconsistent")
    if (counts.notna().ne(observed).any() or has_bounds.ne(observed | absent).any()
            or lower.notna().ne(upper.notna()).any()):
        raise ValueError("D1 observed counts or common bound support is inconsistent")
    if (not counts[observed].ge(10).all()
            or not lower[observed].eq(counts[observed]).all()
            or not upper[observed].eq(counts[observed]).all()
            or not sample.loc[observed, "has_mortality_source_row"].all()
            or not sample.loc[observed, "mortality_geography_comparable"].all()):
        raise ValueError("Reported D1 counts require a comparable source record and fixed endpoints")
    if (not lower[absent].eq(0).all() or not upper[absent].eq(9).all()
            or not sample.loc[absent, "has_mortality_source_row"].all()
            or not sample.loc[absent, "mortality_geography_comparable"].all()
            or not sample.loc[absent, "mortality_source_components"].eq(1).all()
            or sample.loc[absent, f"{D1}_reported_subtotal"].notna().any()):
        raise ValueError("D1 bounds require an absent cause in a comparable county-year with one source component")
    return observed, has_bounds


def summarize_study(sample, treated, intervention, controls, names):
    """Compute sample coverage with the full county population as denominator."""
    observed, bounded = validate_support(sample)
    complete = observed.groupby(sample.county_fips).transform("all")
    coverage_rows, rate_rows = [], []
    sample = sample.assign(observed=observed, complete=complete, bounded=bounded)
    pre_years = intervention - sample.year.min()
    post_years = sample.year.max() - intervention
    for (fips, year), rows in sample.groupby(["state_fips", "year"]):
        population = rows.population.sum()
        population_bounded = rows.loc[rows.bounded, "population"].sum()
        coverage = {
            "state_fips": fips, "state": names[fips], "role": "treated" if fips == treated else "control",
            "year": year, "period": "pre" if year < intervention else "transition" if year == intervention else "post",
            "total_counties": len(rows), "total_population": population,
        }
        for label, mask in {
            "reported": rows.observed, "complete": rows.complete, "bounded": rows.bounded,
            **{status: rows[f"{D1}_status"].eq(status) for status in STATUSES[1:]},
        }.items():
            represented = rows.loc[mask, "population"].sum()
            coverage.update({
                f"{label}_counties": int(mask.sum()), f"{label}_population": represented,
                f"{label}_population_share": represented / population,
            })
        coverage_rows.append(coverage)
        # Use counts over population independently of the production rate-weighting code.
        if year == intervention:
            continue
        if min(coverage["reported_population"], coverage["complete_population"], population_bounded) <= 0:
            raise ValueError(f"A mortality sensitivity has an empty denominator for {fips}, {year}")
        state_weight = 1 if fips == treated else -1 / len(controls)
        n_years = pre_years if year < intervention else post_years
        coefficient = state_weight * (-1 if year < intervention else 1) / n_years
        rate_rows.append({
            "coefficient": coefficient,
            "main": rows.loc[rows.observed, D1].sum() / coverage["reported_population"] * 100_000,
            "complete_counties": rows.loc[rows.complete, D1].sum() / coverage["complete_population"] * 100_000,
            "conditional_did_low": rows.loc[rows.bounded, f"{D1}_{'lower' if coefficient > 0 else 'upper'}"].sum()
            / population_bounded * 100_000,
            "conditional_did_high": rows.loc[rows.bounded, f"{D1}_{'upper' if coefficient > 0 else 'lower'}"].sum()
            / population_bounded * 100_000,
        })
    cells = pd.DataFrame(rate_rows)
    estimates = cells[list(CASE_ESTIMATES)].multiply(cells.coefficient, axis=0).sum(skipna=False)
    return pd.DataFrame(coverage_rows), estimates


def check_references(folder, coverage, estimates):
    stored = pd.read_csv(folder / "coverage.csv", dtype={"state_fips": str})
    stored = stored.loc[stored.outcome.eq(MORTALITY)].set_index(["state_fips", "year"]).sort_index()
    coverage = coverage.set_index(["state_fips", "year"]).sort_index()
    pd.testing.assert_index_equal(stored.index, coverage.index)
    for saved, audited in [("counties", "reported_counties"), ("population_covered", "reported_population"),
                           ("population_share", "reported_population_share")]:
        np.testing.assert_allclose(stored[saved], coverage[audited], atol=1e-8, rtol=0)
    stored_estimates = pd.read_csv(folder / "estimates.csv")
    recorded = stored_estimates.loc[stored_estimates.outcome.eq(MORTALITY)].set_index("scenario").did
    np.testing.assert_allclose(recorded.loc[list(CASE_ESTIMATES)], estimates, atol=1e-8, rtol=0)


def audit(inputs):
    panel, policies, context = read_inputs(inputs)
    rates = {outcome: state_rates(panel, outcome, panel[flag]) for outcome, flag in ELIGIBILITY.items()}
    yearly, endpoints = [], []
    for state, (treated, intervention) in STUDIES.items():
        controls, ranking = select_controls(policies, context, rates, treated, intervention, EXCLUDE, CONTROL_COUNT)
        sample = panel.loc[panel.state_fips.isin([treated, *controls])]
        coverage, estimates = summarize_study(sample, treated, intervention, controls, ranking.state_name)
        check_references(inputs / f"{state.lower()}_analysis", coverage, estimates)
        yearly.append(coverage.assign(study=state))
        endpoints.append({"study": state, **estimates.to_dict()})
    coverage = pd.concat(yearly, ignore_index=True)
    coverage = coverage[["study", *coverage.columns.drop("study")]]
    return coverage, pd.DataFrame(endpoints)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"))
    parser.add_argument("--output", type=Path, default=Path("outputs/cross_state_analysis"))
    args = parser.parse_args()
    coverage, endpoints = audit(args.inputs)
    args.output.mkdir(parents=True, exist_ok=True)
    coverage.to_csv(args.output / "mortality_population_coverage.csv", index=False, float_format="%.8f")
    endpoints.to_csv(args.output / "mortality_bounds_audit.csv", index=False, float_format="%.8f")


if __name__ == "__main__":
    main()

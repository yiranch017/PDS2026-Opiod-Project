"""Compare the Florida and Washington policy analyses and audit their controls."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_policy import (
    ELIGIBILITY, MORTALITY, SHIPMENTS, YEARS, comparison, contrasts, fit_gap_trend, read_inputs,
    select_controls, state_rates,
)
from compare_control_screens import SCREEN_SCORES, compare_screens, screen_control_sets
from plot_state_comparison import draw_did, draw_event_time, draw_robustness

STUDIES = {"Florida": ("12", 2010), "Washington": ("53", 2012)}
CONTROL_COUNT = 3
EXCLUDE = {"02", "11", "12", "53"}
NO_POST_PRESCRIBING = "controls_with_no_post_prescribing_adoption"
NO_POST_POLICY = "controls_with_no_post_tracked_adoption"
MATCHED_POST = "first_three_full_post_years"
PLOT_SCENARIOS = {
    "main": "Baseline",
    "add_population": "Add population to screen",
    "context_priority": "50% state context",
    NO_POST_PRESCRIBING: "No later prescribing adoption",
    NO_POST_POLICY: "No later adoption in five categories",
    "include_transition_in_post": "Include transition year",
    MATCHED_POST: "First three full post-policy years",
    "complete_counties": "Counties observed in every year",
    "equal_county_weights": "Equal county weights",
}
UNITS = {
    SHIPMENTS: "grams per resident",
    MORTALITY: "deaths per 100,000 residents",
    "hydrocodone_oxycodone_g_per_person": "grams per resident",
}


def read_results(folder, intervention, baseline, rates, treated):
    """Read saved results and check the study identity, annual gaps and main estimates."""
    ranking = pd.read_csv(folder / "control_selection.csv", dtype={"state_fips": str})
    selected = ranking.loc[ranking.selected.eq(True), "state_fips"].tolist()
    if selected != baseline:
        raise ValueError(f"{folder}: selected controls do not match the baseline screen")

    annual = pd.read_csv(folder / "annual_trends.csv").set_index(["outcome", "year"])
    estimates = pd.read_csv(folder / "estimates.csv")
    main = estimates.loc[estimates.scenario.eq("main")].set_index("outcome")
    expected_keys = pd.MultiIndex.from_product([ELIGIBILITY, YEARS])
    if (annual.index.has_duplicates or set(annual.index) != set(expected_keys)
            or estimates.duplicated(["outcome", "scenario"]).any()
            or set(main.index) != set(ELIGIBILITY)):
        raise ValueError(f"{folder}: incomplete or duplicate analysis results")

    for outcome, table in rates.items():
        expected = comparison(table, treated, baseline)
        expected["event_year"] = expected.index - intervention
        expected["gap_change_vs_last_pre"] = expected.gap - expected.loc[intervention - 1, "gap"]
        actual = annual.loc[outcome].reindex(YEARS)
        metrics = pd.Series(contrasts(expected, intervention))
        if (not np.allclose(actual[expected.columns], expected, rtol=1e-7, atol=1e-7)
                or not np.allclose(main.loc[outcome, metrics.index].astype(float), metrics, atol=1e-7)):
            raise ValueError(f"{folder}: annual trends or main estimates do not match {outcome} source rates")
    return estimates, annual.reset_index()


def control_columns(states, ranking):
    return {
        "control_fips": ", ".join(states),
        "control_states": ", ".join(ranking.loc[states, "state_name"]),
    }


def controls_without_post_adoptions(ranking, policies, intervention):
    """Require complete post-policy coverage and no adoption across all tracked categories."""
    columns = [column for column in policies if column.endswith("_adopted")]
    post = policies.loc[policies.year.between(intervention + 1, YEARS[-1])]
    known_no_adoption = post[columns].eq(False).fillna(False).all(axis=1)
    known_years = known_no_adoption.groupby(post.state_fips).sum()
    eligible = known_years.reindex(ranking.index).eq(YEARS[-1] - intervention)
    return ranking.index[ranking.score.notna() & eligible][:CONTROL_COUNT].tolist()


def robustness_results(estimates, sets, ranking, rates, treated, intervention):
    """Keep each saved sensitivity and add the alternative rankings and matched window."""
    baseline = sets["main"]
    control_groups = dict(sets)
    control_groups.update({f"omit_{fips}": [other for other in baseline if other != fips] for fips in baseline})
    alternative_screens = {
        scenario: states for scenario, states in sets.items()
        if scenario in ("add_population", "context_priority", NO_POST_POLICY)
    }
    indexed = estimates.set_index(["outcome", "scenario"])
    additions = []
    for outcome, table in rates.items():
        for scenario, states in control_groups.items():
            if scenario == "main" or scenario in alternative_screens:
                continue
            expected = pd.Series(contrasts(comparison(table, treated, states), intervention))
            key = (outcome, scenario)
            if key not in indexed.index or not np.allclose(
                indexed.loc[key, expected.index].astype(float), expected, atol=1e-7,
            ):
                raise ValueError(f"{treated}: missing or inconsistent {outcome} estimates for {scenario}")
        baseline_rates = comparison(table, treated, baseline)
        additions.append({
            "outcome": outcome, "scenario": MATCHED_POST,
            **contrasts(baseline_rates, intervention, last_year=intervention + 3),
        })
        for scenario, states in alternative_screens.items():
            additions.append({
                "outcome": outcome, "scenario": scenario,
                **contrasts(comparison(table, treated, states), intervention),
            })
    estimates = pd.concat([estimates, pd.DataFrame(additions)], ignore_index=True)
    is_control_sensitivity = estimates.scenario.str.startswith("omit_") | estimates.scenario.eq(NO_POST_PRESCRIBING)
    if not estimates.loc[is_control_sensitivity, "scenario"].isin(control_groups).all():
        raise ValueError(f"{treated}: unrecognized comparison-state sensitivity")

    metadata = pd.DataFrame([
        control_columns(control_groups.get(scenario, baseline), ranking) for scenario in estimates.scenario
    ])
    main = indexed.xs("main", level="scenario").did
    post_end = {
        "first_full_post_year": intervention + 1,
        "first_two_full_post_years": intervention + 2,
        MATCHED_POST: intervention + 3,
    }
    return pd.concat([estimates, metadata], axis=1).assign(
        unit=estimates.outcome.map(UNITS),
        post_start_year=np.where(estimates.scenario.eq("include_transition_in_post"), intervention, intervention + 1),
        post_end_year=estimates.scenario.map(post_end).fillna(YEARS[-1]).astype(int),
        did_change_vs_main=estimates.did - estimates.outcome.map(main),
    )


def pretrend_results(sets, ranking, rates, treated, intervention):
    """Report pre-policy gap paths and slopes for pooled and individual controls."""
    groups = [(scenario, "pooled", states) for scenario, states in sets.items()]
    groups.extend(("main", "individual", [fips]) for fips in sets["main"])
    frames = []
    for outcome, table in rates.items():
        for scenario, group, states in groups:
            annual = comparison(table, treated, states).loc[:intervention - 1]
            frames.append(annual[["treated", "controls", "gap"]].assign(
                outcome=outcome, unit=UNITS[outcome], scenario=scenario, comparison_group=group,
                **control_columns(states, ranking), event_year=annual.index - intervention,
                gap_change_since_first_pre=annual.gap - annual.gap.iloc[0],
                pre_gap_slope_per_year=fit_gap_trend(annual.gap, intervention)[0],
            ).reset_index())
    return pd.concat(frames, ignore_index=True)


def policy_history(sets, ranking, policies, intervention):
    """Preserve annual active and adopted flags, including unknown status, for each control set."""
    flags = [column for column in policies if column.endswith(("_active", "_adopted"))]
    frames = []
    for scenario, states in sets.items():
        history = policies.loc[policies.state_fips.isin(states), ["state_fips", "year", *flags]].copy()
        score = SCREEN_SCORES.get(scenario, "score")
        history.insert(1, "control_state", history.state_fips.map(ranking.state_name))
        history.insert(2, "scenario", scenario)
        history.insert(3, "ranking_score", history.state_fips.map(ranking[score]))
        history.insert(4, "period", np.select(
            [history.year.lt(intervention), history.year.eq(intervention)],
            ["pre", "transition"], default="post",
        ))
        for outcome in ELIGIBILITY:
            name = f"{outcome}_min_pre_population_share"
            history[name] = history.state_fips.map(ranking[name])
        frames.append(history)
    return pd.concat(frames, ignore_index=True)


def study_control_sets(policies, context, rates, treated, intervention):
    """Build the baseline and alternative sets on the same pre-policy score and screen."""
    _, ranking = select_controls(policies, context, rates, treated, intervention, EXCLUDE, CONTROL_COUNT)
    ranking = compare_screens(ranking, context, treated, intervention)
    sets = screen_control_sets(ranking, CONTROL_COUNT)
    alternate = ranking.index[ranking.score.notna() & ranking.no_post_prescribing_adoption][:CONTROL_COUNT].tolist()
    if len(alternate) == CONTROL_COUNT:
        sets[NO_POST_PRESCRIBING] = alternate
    no_post_adoptions = controls_without_post_adoptions(ranking, policies, intervention)
    if len(no_post_adoptions) == CONTROL_COUNT:
        sets[NO_POST_POLICY] = no_post_adoptions
    return sets, ranking


def summarize(inputs, result_folders):
    panel, policies, context = read_inputs(inputs)
    rates = {outcome: state_rates(panel, outcome, panel[flag]) for outcome, flag in ELIGIBILITY.items()}
    estimates_by_state, robustness, pretrends, histories, trends = [], [], [], [], []
    for state, (treated, intervention) in STUDIES.items():
        sets, ranking = study_control_sets(policies, context, rates, treated, intervention)
        estimates, annual = read_results(result_folders[state], intervention, sets["main"], rates, treated)

        robust = robustness_results(estimates, sets, ranking, rates, treated, intervention).assign(
            treated_state=state, treated_fips=treated,
        )
        main = robust.loc[robust.scenario.eq("main")].drop(columns="scenario").assign(
            intervention_year=intervention, pre_start_year=YEARS[0], pre_end_year=intervention - 1,
        ).drop(columns="did_change_vs_main")
        estimates_by_state.append(main)
        robustness.append(robust)
        pretrends.append(pretrend_results(sets, ranking, rates, treated, intervention).assign(treated_state=state))
        histories.append(policy_history(sets, ranking, policies, intervention).assign(treated_state=state))
        trends.append(annual.assign(treated_state=state))

    key_columns = (
        ["treated_state", "treated_fips", "outcome", "unit", "intervention_year",
         "pre_start_year", "pre_end_year", "post_start_year", "post_end_year",
         "control_fips", "control_states", "did", "did_after_extrapolating_pre_gap_trend"],
        ["treated_state", "treated_fips", "outcome", "unit", "scenario", "control_fips",
         "control_states", "did", "did_change_vs_main", "did_after_extrapolating_pre_gap_trend"],
        ["treated_state", "outcome", "unit", "scenario", "comparison_group", "control_fips", "control_states", "year"],
        ["treated_state", "scenario", "state_fips", "control_state", "year", "period"],
        ["treated_state", "outcome", "year"],
    )
    summaries = []
    for frames, columns in zip((estimates_by_state, robustness, pretrends, histories, trends), key_columns):
        table = pd.concat(frames, ignore_index=True)
        summaries.append(table[[*columns, *table.columns.difference(columns, sort=False)]])
    return summaries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"), help="Prepared Parquet input directory")
    parser.add_argument("--florida", type=Path, default=Path("outputs/florida_analysis"))
    parser.add_argument("--washington", type=Path, default=Path("outputs/washington_analysis"))
    parser.add_argument("--output", type=Path, default=Path("outputs/cross_state_analysis"))
    args = parser.parse_args()
    estimates, robustness, pretrends, histories, trends = summarize(
        args.inputs, {"Florida": args.florida, "Washington": args.washington},
    )
    args.output.mkdir(parents=True, exist_ok=True)
    tables = {
        "cross_state_estimates": estimates, "robustness_summary": robustness,
        "pretrend_comparison": pretrends, "control_policy_history": histories,
    }
    for name, table in tables.items():
        table.to_csv(args.output / f"{name}.csv", index=False, float_format="%.8f")
    draw_did(trends, estimates, args.output / "cross_state_did.png")
    draw_robustness(robustness, PLOT_SCENARIOS, args.output / "robustness_comparison.png")
    draw_event_time(trends, estimates, args.output / "event_time_comparison.png")


if __name__ == "__main__":
    main()

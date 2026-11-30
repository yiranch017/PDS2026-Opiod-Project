"""Compare alternative pre-policy control screens for Florida and Washington."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_policy import (
    CONTEXT, ELIGIBILITY, MORTALITY, OUTCOMES, SHIPMENTS, STATE_YEAR,
    comparison, plt, read_inputs, select_controls, state_rates,
)


SCREEN_SCORES = {
    "main": "score",
    "add_population": "score_with_population",
    "context_priority": "score_context_priority",
}
SCREEN_LABELS = {
    "main": "PR #8 baseline",
    "add_population": "Add population",
    "context_priority": "50% state context",
}


def compare_screens(ranking, context, treated, intervention):
    """Keep the PR #8 eligibility screen and vary only the ranking features and weights."""
    eligible = ranking.index[ranking.score.notna()]
    pre = context[context.year.lt(intervention)]
    population = pre.groupby("state_fips").state_population.mean().rename("pre_mean_population")
    ranking = ranking.join(population)
    if "physician_population_coverage_share" in pre:
        coverage = pre.groupby("state_fips").physician_population_coverage_share.min()
        ranking = ranking.join(coverage.rename("pre_min_physician_coverage"))

    # Log population compares proportional size differences. Scale each feature
    # using eligible controls so the units do not determine the ranking.
    features = ranking[[f"pre_mean_{column}" for column in CONTEXT]].assign(log_population=np.log(population))
    scale = features.loc[eligible].std().replace(0, 1)
    distance = ((features - features.loc[treated]) / scale).pow(2).mean(axis=1, skipna=False).pow(.5)
    ranking["context_with_population_distance"] = distance.where(ranking.score.notna())
    trend_a = ranking[f"{SHIPMENTS}_distance"]
    trend_b = ranking[f"{MORTALITY}_distance"]
    ranking["score_with_population"] = .4 * trend_a + .4 * trend_b + .2 * ranking.context_with_population_distance
    ranking["score_context_priority"] = .25 * trend_a + .25 * trend_b + .5 * ranking.context_with_population_distance
    return ranking


def screen_control_sets(ranking, count):
    """Return the lowest-scoring eligible states for each ranking method."""
    sets = {}
    for scenario, score in SCREEN_SCORES.items():
        selected = ranking.dropna(subset=[score]).sort_values([score, "state_name"]).index[:count].tolist()
        if len(selected) != count:
            raise ValueError(f"Fewer than {count} eligible controls for {scenario}")
        sets[scenario] = selected
    return sets


def draw_pre_policy(outcomes, scenarios, treated, name, intervention, output):
    """Show the pre-policy gap relative to 2006, combining identical control sets."""
    figure, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    for axis, (outcome, table) in zip(axes, outcomes.items()):
        plotted = {}
        for label, states in scenarios.items():
            key = tuple(sorted(states))
            if key in plotted:
                line = plotted[key]
                line.set_label(f"{line.get_label()} / {label}")
                continue
            gap = comparison(table, treated, states).gap.loc[lambda values: values.index < intervention]
            plotted[key], = axis.plot(gap.index, gap - gap.iloc[0], marker="o", label=label)
        axis.axhline(0, color="#777777", linewidth=.8)
        axis.set_xticks(range(2006, intervention))
        axis.set_title(OUTCOMES[outcome])
        axis.set_xlabel("Year")
    axes[0].set_ylabel("Change in treated–control gap\nsince 2006")
    axes[1].legend(fontsize=8)
    figure.suptitle(f"{name}: pre-policy gaps by control screen")
    figure.savefig(output, dpi=150)
    plt.close(figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"))
    parser.add_argument("--coverage-context", type=Path,
                        help="Optional PR #7 state context Parquet for physician coverage diagnostics")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    panel, policies, context = read_inputs(args.inputs)
    if args.coverage_context:
        coverage = pd.read_parquet(args.coverage_context, columns=STATE_YEAR + ["physician_population_coverage_share"])
        context = context.drop(columns="physician_population_coverage_share", errors="ignore").merge(
            coverage, on=STATE_YEAR, how="left", validate="one_to_one"
        )

    # Apply both ranking alternatives to the same outcome rates and candidate pool.
    rates = {outcome: state_rates(panel, outcome, panel[flag]) for outcome, flag in ELIGIBILITY.items()}
    args.output.mkdir(parents=True, exist_ok=False)
    for treated, name, intervention in [("12", "Florida", 2010), ("53", "Washington", 2012)]:
        _, ranking = select_controls(policies, context, rates, treated, intervention,
                                     {"02", "11", "12", "53"}, 3)
        ranking = compare_screens(ranking, context, treated, intervention)
        sets = screen_control_sets(ranking, 3)
        for scenario in ("add_population", "context_priority"):
            ranking[f"selected_{SCREEN_SCORES[scenario]}"] = ranking.index.isin(sets[scenario])
        scenarios = {SCREEN_LABELS[scenario]: states for scenario, states in sets.items()}
        for label, states in scenarios.items():
            print(f"{name} / {label}: {', '.join(ranking.loc[states, 'state_name'])}")
        ranking.to_csv(args.output / f"{name.lower()}_control_rankings.csv")
        draw_pre_policy(rates, scenarios, treated, name, intervention,
                        args.output / f"{name.lower()}_pre_policy_gaps.png")


if __name__ == "__main__":
    main()

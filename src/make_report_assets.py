"""Recompute the report evidence and draw annual rates with separate linear fits."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

from analyze_policy import (
    CONTEXT, ELIGIBILITY, MORTALITY, SHIPMENTS, comparison, contrasts,
    policy_estimates, read_inputs, state_rates, plt,
)
from audit_mortality_missingness import audit
from compare_parallel_trends import gap_diagnostics
from compare_state_results import NO_POST_PRESCRIBING, STUDIES, study_control_sets
from cross_state_robustness import summarize as robustness_tables


COLORS = {"Florida": "#146C70", "Washington": "#944531"}
GREY = "#626876"
LABELS = {
    SHIPMENTS: "Recorded base-weight grams\nper resident of included counties",
    MORTALITY: "Unintentional overdose deaths\nper 100,000 reporting-county residents",
}


def fit_periods(annual, intervention, columns=("treated", "controls")):
    """Fit OLS separately on either side of the rollout, with no rollout observation."""
    rows = []
    for column in columns:
        for period, selected in [("pre", annual.index < intervention),
                                 ("post", annual.index > intervention)]:
            observations = annual.loc[selected, column]
            if len(observations) < 2 or not np.isfinite(observations).all():
                raise ValueError("Each fitted period requires two finite annual observations")
            x = observations.index.to_numpy(dtype=float) - intervention
            design = np.column_stack([np.ones(len(x)), x])
            intercept, slope = np.linalg.lstsq(design, observations.to_numpy(), rcond=None)[0]
            rows.append({
                "series": column, "period": period,
                "first_year": int(observations.index.min()),
                "last_year": int(observations.index.max()), "n_years": len(x),
                "intercept_at_rollout": intercept, "annual_slope": slope,
            })
    return pd.DataFrame(rows)


def style_axis(axis, intervention):
    axis.spines[["top", "right"]].set_visible(False)
    axis.grid(axis="y", color="#E2E6E9", linewidth=.65)
    axis.set_axisbelow(True)
    axis.axvspan(intervention - .16, intervention + .16, color="#E7E8EA", zorder=0)
    axis.axvline(intervention, color="#7A8189", linestyle=":", linewidth=.9)
    axis.set_xticks([2006, 2009, 2012, 2015])
    axis.tick_params(labelsize=9)
    axis.set_xlabel("Calendar year", fontsize=10)


def add_fitted_series(axis, annual, coefficients, column, color, marker, label):
    for period in ("pre", "post"):
        fit = coefficients.loc[coefficients.series.eq(column) & coefficients.period.eq(period)].iloc[0]
        years = annual.index[annual.index.to_series().between(fit.first_year, fit.last_year)]
        rollout = int(annual.attrs["intervention"])
        predicted = fit.intercept_at_rollout + fit.annual_slope * (years - rollout)
        axis.plot(years, predicted, color=color, linewidth=1.65,
                  linestyle="-" if column == "treated" else "--")
        axis.scatter(years, annual.loc[years, column], color=color, marker=marker, s=20, zorder=3)
    year = annual.attrs["intervention"]
    axis.scatter([year], [annual.loc[year, column]], marker=marker, s=23,
                 edgecolors=color, facecolors="white", zorder=4)
    return Line2D([], [], color=color, marker=marker, label=label,
                  linestyle="-" if column == "treated" else "--", markersize=4)


def draw_outcome(annuals, coefficients, outcome, path):
    figure, axes = plt.subplots(1, 2, figsize=(7.55, 3.35), sharey=True, layout="constrained")
    for axis, (state, (_, intervention)) in zip(axes, STUDIES.items()):
        annual = annuals[state][outcome]
        fits = coefficients.loc[coefficients.study.eq(state) & coefficients.outcome.eq(outcome)]
        handles = [
            add_fitted_series(axis, annual, fits, "treated", COLORS[state], "o", state),
            add_fitted_series(axis, annual, fits, "controls", GREY, "s", "Comparison-state average"),
        ]
        style_axis(axis, intervention)
        axis.set_title(f"{state}   rollout {intervention}", fontsize=11, fontweight="bold", loc="left")
        axis.legend(handles=handles, fontsize=8, frameon=False, loc="best")
    axes[0].set_ylabel(LABELS[outcome], fontsize=10)
    figure.savefig(path, dpi=220)
    plt.close(figure)


def draw_pre_post(annuals, coefficients, state, intervention, path):
    figure, axes = plt.subplots(1, 2, figsize=(7.55, 3.35), layout="constrained")
    for axis, outcome in zip(axes, ELIGIBILITY):
        annual = annuals[state][outcome]
        fits = coefficients.loc[coefficients.study.eq(state) & coefficients.outcome.eq(outcome)]
        add_fitted_series(axis, annual, fits, "treated", COLORS[state], "o", state)
        style_axis(axis, intervention)
        axis.set_title("Recorded legal opioid supply" if outcome == SHIPMENTS else "Reported overdose mortality",
                       fontsize=10.5, fontweight="bold", loc="left")
        axis.set_ylabel(LABELS[outcome], fontsize=9)
    figure.savefig(path, dpi=220)
    plt.close(figure)


def draw_pretrends(paths, outcome, path):
    figure, axes = plt.subplots(1, 2, figsize=(7.55, 3.35), sharey=True, layout="constrained")
    for axis, (state, (_, intervention)) in zip(axes, STUDIES.items()):
        data = paths.loc[paths.study.eq(state) & paths.outcome.eq(outcome)]
        for (control, points), color, line in zip(
            data.groupby("comparison", sort=False),
            ["#1B263B", "#357887", "#915782", "#AD711C"], ["-", "--", "-.", ":"],
        ):
            axis.plot(points.year, points.change_in_gap, marker="o", markersize=3,
                      color=color, linestyle=line, linewidth=1.4, label=control)
        axis.axhline(0, color="#AAAEB4", linewidth=.8)
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", color="#E2E6E9", linewidth=.65)
        axis.set_xticks(range(2006, intervention))
        axis.tick_params(labelsize=8.5)
        axis.set_title(f"{state} before {intervention}", fontsize=11, loc="left", fontweight="bold")
        axis.set_xlabel("Calendar year", fontsize=10)
        axis.legend(frameon=False, fontsize=8, loc="best")
    axes[0].set_ylabel("Change in treated-minus-comparison gap\n" +
                       ("Grams per resident" if outcome == SHIPMENTS else "Deaths per 100,000 reporting-county residents"),
                       fontsize=9)
    figure.savefig(path, dpi=220)
    plt.close(figure)


def build(inputs, output):
    output.mkdir(parents=True, exist_ok=True)
    panel, policies, context = read_inputs(inputs)
    rates = {outcome: state_rates(panel, outcome, panel[flag]) for outcome, flag in ELIGIBILITY.items()}
    annuals, fits, baseline, diagnostics, paths, context_rows, selected_sets = {}, [], [], [], [], [], []
    for state, (treated, intervention) in STUDIES.items():
        sets, ranking = study_control_sets(policies, context, rates, treated, intervention)
        controls = sets["main"]
        sample = panel.loc[panel.state_fips.isin([treated, *controls])]
        annual, _ = policy_estimates(sample, rates, treated, controls, sets.get(NO_POST_PRESCRIBING, []), intervention)
        annuals[state] = annual
        ranking.to_csv(output / f"{state.lower()}_rankings.csv", float_format="%.8f")
        for scenario, members in sets.items():
            selected_sets.append({"study": state, "scenario": scenario,
                                  "control_states": ", ".join(ranking.loc[members, "state_name"]),
                                  "control_fips": ", ".join(members)})
        for fips in [treated, *controls]:
            record = ranking.loc[fips]
            context_rows.append({
                "study": state, "state": record.state_name, "state_fips": fips,
                "role": "treated" if fips == treated else "comparison",
                "rank": 0 if fips == treated else controls.index(fips) + 1,
                **{feature: record[f"pre_mean_{feature}"] for feature in CONTEXT},
                "score": record.score,
            })
        for outcome, table in annual.items():
            table.attrs["intervention"] = intervention
            fits.append(fit_periods(table, intervention).assign(study=state, outcome=outcome,
                                                               intervention_year=intervention))
            baseline.append({"treated_state": state, "outcome": outcome, **contrasts(table, intervention)})
            for label, members in [("Pooled controls", controls), *[(ranking.loc[c, "state_name"], [c]) for c in controls]]:
                series = comparison(rates[outcome], treated, members)
                pre = series.loc[:intervention - 1]
                metrics, _ = gap_diagnostics(pre.gap, intervention)
                diagnostics.append({"study": state, "outcome": outcome, "comparison": label,
                                    **metrics,
                                    "trajectory_rms_from_2006": np.sqrt(np.mean((pre.gap - pre.gap.iloc[0]) ** 2)),
                                    "pre_mean_treated": pre.treated.mean(),
                                    "pre_mean_controls": pre.controls.mean()})
                paths.append(pre.assign(study=state, outcome=outcome, comparison=label,
                                        change_in_gap=pre.gap - pre.gap.iloc[0]).reset_index())

    baseline = pd.DataFrame(baseline)
    stored = pd.read_csv(inputs / "cross_state_analysis/cross_state_estimates.csv")
    keys = ["treated_state", "outcome"]
    check = baseline.set_index(keys).sort_index()
    saved = stored.set_index(keys).sort_index()
    np.testing.assert_allclose(check.astype(float), saved[check.columns].astype(float), atol=1e-8, rtol=0)
    baseline.to_csv(output / "baseline_results.csv", index=False, float_format="%.8f")
    fits = pd.concat(fits, ignore_index=True)
    fits.to_csv(output / "fitted_lines.csv", index=False, float_format="%.10f")
    pd.DataFrame(context_rows).to_csv(output / "comparison_context.csv", index=False, float_format="%.8f")
    pd.DataFrame(selected_sets).to_csv(output / "control_sets.csv", index=False)
    pd.DataFrame(diagnostics).to_csv(output / "pretrend_diagnostics.csv", index=False, float_format="%.8f")
    paths = pd.concat(paths, ignore_index=True)
    paths.to_csv(output / "pretrend_paths.csv", index=False, float_format="%.8f")
    for name, table in robustness_tables(inputs).items():
        table.to_csv(output / f"{name}.csv", index=False, float_format="%.8f")
    coverage, endpoints = audit(inputs)
    coverage.to_csv(output / "mortality_population_coverage.csv", index=False, float_format="%.8f")
    endpoints.to_csv(output / "mortality_bounds_audit.csv", index=False, float_format="%.8f")
    for outcome, name in [(SHIPMENTS, "shipments"), (MORTALITY, "mortality")]:
        draw_outcome(annuals, fits, outcome, output / f"{name}_trends.png")
        draw_pretrends(paths, outcome, output / f"{name}_pretrends.png")
    for state, (_, intervention) in STUDIES.items():
        draw_pre_post(annuals, fits, state, intervention, output / f"{state.lower()}_pre_post.png")
    print("Recomputed report estimates, control diagnostics, mortality audit, and 16 separate OLS fits.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"))
    parser.add_argument("--output", type=Path, default=Path("outputs/report_revision"))
    args = parser.parse_args()
    build(args.inputs, args.output)


if __name__ == "__main__":
    main()

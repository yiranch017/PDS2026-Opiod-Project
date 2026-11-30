"""Draw the Florida–Washington comparisons with consistent units and periods."""

from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

from analyze_policy import MORTALITY, SHIPMENTS, plt

OUTCOME_TITLES = {
    SHIPMENTS: "Recorded opioid shipments",
    MORTALITY: "Unintentional drug overdose mortality",
}
STATE_STYLES = {
    "Florida": ("#146C70", "o"),
    "Washington": ("#944531", "D"),
}
COMPARISON_COLOR = "#626876"


def style_axis(axis, grid):
    axis.spines[["top", "right"]].set_visible(False)
    axis.grid(axis=grid, color="#E2E6E9", linewidth=.75)
    axis.set_axisbelow(True)


def plot_periods(axis, data, value, color, marker, band=None):
    """Keep the rollout-year point separate from the pre- and post-policy series."""
    for period in (data[data.event_year.lt(0)], data[data.event_year.gt(0)]):
        axis.plot(period.event_year, period[value], color=color, marker=marker,
                  markersize=4, linewidth=1.6)
        if band:
            axis.fill_between(period.event_year, period[value] - period[band],
                              period[value] + period[band], color=color, alpha=.15, linewidth=0)
    transition = data[data.event_year.eq(0)]
    axis.scatter(transition.event_year, transition[value], s=24, edgecolors=color,
                 marker=marker, facecolors="white", zorder=4)


def draw_did(trends, estimates, output):
    figure, axes = plt.subplots(2, 2, figsize=(11, 7.1), sharex=True, sharey="col", layout="constrained")
    for row, (state, (color, marker)) in zip(axes, STATE_STYLES.items()):
        for axis, (outcome, title) in zip(row, OUTCOME_TITLES.items()):
            result = estimates.loc[estimates.treated_state.eq(state) & estimates.outcome.eq(outcome)].iloc[0]
            data = trends.loc[trends.treated_state.eq(state) & trends.outcome.eq(outcome)].sort_values("event_year")
            plot_periods(axis, data, "treated", color, marker, "treated_se")
            plot_periods(axis, data, "controls", COMPARISON_COLOR, "s", "controls_se")
            axis.axvline(0, color="#7A8189", linestyle=":", linewidth=1)
            axis.set_title(f"{state} · {title}", loc="left", fontsize=10.5, fontweight="bold")
            axis.set_ylabel(result.unit, fontsize=9)
            axis.set_xticks(range(-6, 6))
            style_axis(axis, "y")
    for axis in axes[-1]:
        axis.set_xlabel("Years from the intervention")
    legend = [
        Line2D([], [], label=state, color=color, marker=marker, markersize=4)
        for state, (color, marker) in STATE_STYLES.items()
    ]
    legend.append(Line2D([], [], label="Comparison-state average", color=COMPARISON_COLOR, marker="s", markersize=4))
    axes[0, 0].legend(handles=legend, loc="best", fontsize=8, frameon=False)
    figure.suptitle("Florida and Washington compared with their selected controls", fontweight="bold")
    figure.supxlabel(
        "Shading shows ±1 descriptive standard error. Open markers show the transition year, excluded from baseline estimates.",
        fontsize=8,
    )
    figure.savefig(output, dpi=160)
    plt.close(figure)


def draw_robustness(robustness, scenarios, output):
    figure, axes = plt.subplots(1, 2, figsize=(11.1, 5), sharey=True, layout="constrained")
    positions = range(len(scenarios))
    for axis, (outcome, title) in zip(axes, OUTCOME_TITLES.items()):
        data = robustness.loc[robustness.outcome.eq(outcome)]
        axis.axhspan(-.42, .42, color="#F3F5F6", zorder=0)
        axis.axvline(0, color="#7A8189", linestyle=":", linewidth=1)
        for offset, (state, (color, marker)) in zip((-.13, .13), STATE_STYLES.items()):
            estimates = data.loc[data.treated_state.eq(state)].set_index("scenario").reindex(scenarios)
            axis.scatter(estimates.did, [position + offset for position in positions],
                         color=color, marker=marker, s=35, label=state, zorder=3)
        axis.set_title(title, loc="left", fontsize=10.5, fontweight="bold")
        axis.set_xlabel(data.unit.iloc[0], fontsize=9)
        axis.set_yticks(positions, list(scenarios.values()))
        axis.xaxis.set_major_locator(MaxNLocator(nbins=6))
        style_axis(axis, "x")
    axes[0].set_ylim(len(scenarios) - .5, -.5)
    axes[1].legend(frameon=False, loc="lower right", fontsize=9)
    figure.suptitle("How comparison choices change the DiD estimates", fontweight="bold")
    figure.supxlabel(
        "Points are descriptive estimates. The full sensitivity table also includes leave-one-out checks and conditional mortality bounds.",
        fontsize=8,
    )
    figure.savefig(output, dpi=160)
    plt.close(figure)


def draw_event_time(trends, estimates, output):
    figure, axes = plt.subplots(1, 2, figsize=(11, 4.4), layout="constrained")
    for axis, (outcome, title) in zip(axes, OUTCOME_TITLES.items()):
        for state, (color, marker) in STATE_STYLES.items():
            data = trends.loc[trends.treated_state.eq(state) & trends.outcome.eq(outcome)].sort_values("event_year")
            plot_periods(axis, data, "gap_change_vs_last_pre", color, marker)
        axis.axhline(0, color="#7A8189", linewidth=.8)
        axis.axvline(0, color="#7A8189", linestyle=":", linewidth=1)
        axis.set_title(title, loc="left", fontsize=10.5, fontweight="bold")
        axis.set_ylabel(estimates.loc[estimates.outcome.eq(outcome), "unit"].iloc[0], fontsize=9)
        axis.set_xticks(range(-6, 6))
        axis.set_xlabel("Years from the intervention")
        style_axis(axis, "y")
    handles = [
        Line2D([], [], label=state, color=color, marker=marker, markersize=4)
        for state, (color, marker) in STATE_STYLES.items()
    ]
    axes[1].legend(handles=handles, frameon=False, loc="best", fontsize=9)
    figure.suptitle("Treated–control gaps relative to each state's last pre-policy year", fontweight="bold")
    figure.supxlabel(
        "Each series equals zero in year −1. Open markers show the transition year. Longer follow-up is available for Florida.",
        fontsize=8,
    )
    figure.savefig(output, dpi=160)
    plt.close(figure)

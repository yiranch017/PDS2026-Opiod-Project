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


def prepolicy_panels(pre):
    figure, axes = plt.subplots(2, 2, figsize=(11, 6.6), sharex=True, sharey="col", layout="constrained")
    panels = []
    for row, state in zip(axes, STATE_STYLES):
        for axis, (outcome, title) in zip(row, OUTCOME_TITLES.items()):
            data = pre.loc[pre.treated_state.eq(state) & pre.outcome.eq(outcome)]
            axis.set_title(f"{state} · {title}", loc="left", fontsize=10.5, fontweight="bold")
            axis.set_ylabel(data.unit.iloc[0], fontsize=9)
            axis.set_xticks(range(int(pre.event_year.min()), 0))
            style_axis(axis, "y")
            panels.append((axis, state, data))
    for axis in axes[-1]:
        axis.set_xlabel("Years before the intervention")
    return figure, panels


def draw_prepolicy_rates(pre, output):
    figure, panels = prepolicy_panels(pre)
    for axis, state, data in panels:
        color, marker = STATE_STYLES[state]
        for column, label, line_color, symbol in [
            ("treated", state, color, marker),
            ("controls", "Pooled controls", COMPARISON_COLOR, "s"),
        ]:
            rate, se = data[column], data[f"{column}_se"]
            axis.plot(data.event_year, rate, color=line_color, marker=symbol,
                      markersize=4, linewidth=1.6, label=label)
            axis.fill_between(data.event_year, rate - se, rate + se, color=line_color, alpha=.15, linewidth=0)
        axis.legend(frameon=False, loc="upper left", fontsize=8)
    figure.suptitle("Pre-policy outcome trends in treated and comparison states", fontweight="bold")
    figure.supxlabel("Shading shows ±1 descriptive standard error for the annual rates.", fontsize=8)
    figure.savefig(output, dpi=160)
    plt.close(figure)


def draw_prepolicy_gaps(pre, output):
    figure, panels = prepolicy_panels(pre)
    control_colors = ("#357887", "#915782", "#AD711C")
    for axis, _, data in panels:
        axis.axhline(0, color="#7A8189", linewidth=.8)
        pooled = data.loc[data.comparison_group.eq("pooled")]
        axis.plot(pooled.event_year, pooled.gap_change_vs_last_pre, color="#232D3D",
                  marker="o", markersize=4, linewidth=2, label="Pooled controls")
        individuals = data.loc[data.comparison_group.eq("individual")].groupby("control_states", sort=False)
        for (control, path), color, linestyle in zip(individuals, control_colors, ("--", "-.", ":")):
            axis.plot(path.event_year, path.gap_change_vs_last_pre, color=color, linestyle=linestyle,
                      marker=".", markersize=5, linewidth=1.6, label=control)
        axis.legend(frameon=False, loc="best", fontsize=8, ncol=2)
    figure.suptitle("Pre-policy gaps with pooled and individual controls", fontweight="bold")
    figure.supxlabel("Each treated-minus-control gap is centered on the last pre-policy year (year −1).", fontsize=8)
    figure.savefig(output, dpi=160)
    plt.close(figure)


def draw_outcome_robustness(matrix, columns, rows, title, unit, note, output):
    """Plot selected specifications, using separate marks for ranges and point estimates."""
    figure, axis = plt.subplots(figsize=(10, 6.2), layout="constrained")
    values = matrix.set_index("specification_id")
    axis.axhspan(-.45, .45, color="#F3F5F6", zorder=0)
    axis.axvline(0, color="#7A8189", linestyle=":", linewidth=1)
    for offset, (state, (color, marker)) in zip((-.13, .13), STATE_STYLES.items()):
        for position, (_, keys, style) in enumerate(rows):
            estimates = values.loc[keys, columns[state]]
            if estimates.isna().any():
                continue
            y = position + offset
            if style == "point":
                axis.scatter(estimates.iloc[0], y, color=color, marker=marker, s=42, zorder=3)
            else:
                endpoints = [estimates.min(), estimates.max()]
                axis.hlines(y, *endpoints, colors=color, linestyles=style, linewidth=1.6, zorder=3)
                axis.scatter(endpoints, [y, y], color=color, marker="|", s=36, zorder=4)
    axis.set_yticks(range(len(rows)), [label for label, _, _ in rows])
    axis.set_ylim(len(rows) - .5, -.5)
    axis.set_xlabel(unit)
    axis.xaxis.set_major_locator(MaxNLocator(nbins=7))
    axis.margins(x=.07)
    style_axis(axis, "x")
    handles = [
        Line2D([], [], label=state, color=color, marker=marker, markersize=5, linestyle="none")
        for state, (color, marker) in STATE_STYLES.items()
    ]
    axis.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, 1.01),
                ncol=2, frameon=False, borderaxespad=0)
    figure.suptitle(title, fontweight="bold")
    figure.supxlabel(note, fontsize=8)
    figure.savefig(output, dpi=160)
    plt.close(figure)

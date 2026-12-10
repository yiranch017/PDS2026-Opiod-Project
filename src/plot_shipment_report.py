"""Reproduce the policy report's shipment figure from the baseline annual rates."""

import argparse
from io import StringIO
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_policy import SHIPMENTS, YEARS, plt
from compare_state_results import STUDIES
from plot_state_comparison import style_axis


def draw_shipment_trends(annual_by_state):
    figure, axes = plt.subplots(
        1, 2, figsize=(10.5, 4.37), sharey=True, layout="constrained"
    )
    for axis, (state, (_, rollout)) in zip(axes, STUDIES.items()):
        annual = annual_by_state[state].set_index("year").sort_index()
        axis.axvline(rollout, color="#75838D", linestyle=":", linewidth=1.2)
        for column, label, color, marker, linestyle in (
            ("treated", state, "#005986", "o", "-"),
            ("controls", "Comparison-state average", "#A54D00", "s", "--"),
        ):
            rates = annual[column].dropna()
            rollout_rate = rates.loc[rates.index == rollout]
            axis.scatter(rollout_rate.index, rollout_rate, s=38, facecolors="white",
                         edgecolors=color, marker=marker, zorder=4)
            for period, legend_label in (
                (rates.loc[rates.index < rollout], label),
                (rates.loc[rates.index > rollout], None),
            ):
                years = period.index.to_numpy()
                centered_years = years - rollout
                coefficients = np.polyfit(centered_years, period, 1)
                fitted = np.polyval(coefficients, centered_years)
                axis.plot(years, fitted, color=color, linestyle=linestyle, linewidth=1.85,
                          label=legend_label)
                axis.scatter(years, period, s=27, color=color, marker=marker, zorder=3)

                if len(years) > 2:
                    grid = np.linspace(years.min(), years.max(), 32)
                    grid_fit = np.polyval(coefficients, grid - rollout)
                    residual_sd = np.sqrt(np.sum((period - fitted) ** 2) / (len(years) - 2))
                    year_mean = years.mean()
                    year_ss = np.sum((years - year_mean) ** 2)
                    mean_se = residual_sd * np.sqrt(1 / len(years) + (grid - year_mean) ** 2 / year_ss)
                    axis.fill_between(grid, grid_fit - mean_se, grid_fit + mean_se,
                                      color=color, alpha=.13, linewidth=0)

        axis.set_title(f"{state}  ·  rollout {rollout}", loc="left",
                       fontsize=13, fontweight="bold")
        axis.set_xticks([*YEARS[:-1:2], YEARS[-1]])
        axis.set_xlabel("Calendar year", fontsize=12)
        axis.tick_params(labelsize=11, colors="#465763")
        style_axis(axis, "y")
        axis.legend(loc="lower left", framealpha=.96, edgecolor="none", fontsize=10)
    axes[0].set_ylabel("Opioid shipments (grams per resident)", fontsize=12)
    return figure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--florida", type=Path, default=Path("outputs/florida_analysis"))
    parser.add_argument("--washington", type=Path, default=Path("outputs/washington_analysis"))
    parser.add_argument("--output", type=Path, default=Path("docs/figures"))
    args = parser.parse_args()

    annual_by_state = {}
    for state, folder in (("Florida", args.florida), ("Washington", args.washington)):
        annual = pd.read_csv(folder / "annual_trends.csv")
        annual_by_state[state] = annual.loc[annual.outcome.eq(SHIPMENTS)]

    args.output.mkdir(parents=True, exist_ok=True)
    figure = draw_shipment_trends(annual_by_state)
    title = "Recorded opioid shipments before and after policy rollout"
    description = (
        "Two panels show annual shipment rates and separate pre- and post-policy OLS fits "
        "for Florida, Washington, and their respective comparison-state averages."
    )
    svg = StringIO()
    with plt.rc_context({"svg.hashsalt": "shipments-comparison", "svg.fonttype": "none"}):
        figure.savefig(svg, format="svg",
                       metadata={"Title": title, "Description": description, "Date": None})
    svg_lines = (line.rstrip() for line in svg.getvalue().splitlines())
    (args.output / "shipments-comparison.svg").write_text("\n".join(svg_lines) + "\n", encoding="utf-8")
    with plt.rc_context({"pdf.fonttype": 42}):
        figure.savefig(args.output / "shipments-comparison-ols.pdf",
                       metadata={"Title": title, "Subject": description, "CreationDate": None})
    plt.close(figure)


if __name__ == "__main__":
    main()

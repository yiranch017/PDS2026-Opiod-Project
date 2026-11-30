from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from analyze_policy import ELIGIBILITY, read_inputs, state_rates
from washington_validation import validate_washington, validate_estimates


output = Path("outputs/washington_analysis")
output.mkdir(parents=True, exist_ok=True)

#read washington results
estimates = pd.read_csv(output / "estimates.csv")
controls = pd.read_csv(
    output / "control_selection.csv",
    dtype={"state_fips": str}
)
annual = pd.read_csv(output / "annual_trends.csv")

#load county data to compare individual state trends
panel, policies, context = read_inputs(Path("outputs"))

#check that the files are from the washington run
rates = {
    outcome: state_rates(panel, outcome, panel[flag])
    for outcome, flag in ELIGIBILITY.items()
}

validate_washington(annual, controls, rates)
validate_estimates(estimates, annual, controls, rates)

#check selected comparison states
selected = controls.loc[controls["selected"]].copy()
selected["state_fips"] = selected["state_fips"].str.zfill(2)

control_fips = selected["state_fips"].tolist()
state_names = dict(
    zip(selected["state_fips"], selected["state_name"])
)

print("\nSELECTED CONTROLS")
print(selected[["state_name", "score"]].to_string(index=False))


#check main did results
main = estimates[estimates["scenario"] == "main"]

print("\nWASHINGTON MAIN RESULTS")
print(
    main[
        [
            "outcome",
            "did",
            "pre_gap_slope_per_year",
            "did_after_extrapolating_pre_gap_trend",
        ]
    ].to_string(index=False)
)


#check results when removing each control state
summary = estimates[
    (estimates["scenario"] == "main")
    | estimates["scenario"].str.startswith("omit_")
].copy()


def describe_scenario(scenario):
    if scenario == "main":
        return "All selected controls"

    fips = scenario.replace("omit_", "").zfill(2)
    return "Without " + state_names.get(fips, fips)


summary["comparison"] = summary["scenario"].apply(
    describe_scenario
)

summary = summary[
    [
        "outcome",
        "comparison",
        "did",
        "pre_gap_slope_per_year",
        "did_after_extrapolating_pre_gap_trend",
    ]
]

summary.to_csv(
    output / "washington_sensitivity_summary.csv",
    index=False
)

print("\nSENSITIVITY RESULTS")
print(summary.to_string(index=False))

pretrend_results = []
pretrend_gaps = {}

for outcome, flag in ELIGIBILITY.items():

    #calculate population weighted state rates
    rates_outcome = rates[outcome]

    rates_outcome = rates_outcome[
        rates_outcome["state_fips"].isin(["53"] + control_fips)
    ]

    wide = rates_outcome.pivot(
        index="year",
        columns="state_fips",
        values="rate"
    )

    #use 2006-2011 as the pre policy period
    pre = wide.loc[2006:2011]

    for fips in control_fips:
        state = state_names[fips]

        #calculate washington minus control gap
        gap = pre["53"] - pre[fips]

        #estimate how the gap changed each year
        slope = np.polyfit(
            gap.index.to_numpy(),
            gap.to_numpy(),
            1
        )[0]

        #compare each year to the initial 2006 gap
        gap_change = gap - gap.loc[2006]

        pretrend_results.append({
            "outcome": outcome,
            "control_state": state,
            "pre_gap_slope_per_year": slope,
            "gap_2006": gap.loc[2006],
            "gap_2011": gap.loc[2011],
            "gap_change_2006_2011": (
                gap.loc[2011] - gap.loc[2006]
            ),
            "max_abs_gap_change_from_2006": (
                gap_change.abs().max()
            ),
        })

        pretrend_gaps[(outcome, state)] = gap_change


#save pre policy diagnostics
pretrends = pd.DataFrame(pretrend_results)

pretrends.to_csv(
    output / "washington_individual_pretrends.csv",
    index=False
)

print("\nINDIVIDUAL STATE PRETRENDS")
print(pretrends.to_string(index=False))


#plot pre policy gap for each control state
fig, axes = plt.subplots(
    1, 2, figsize=(12, 4.5), layout="constrained"
)

for ax, outcome in zip(axes, ELIGIBILITY):

    for state in selected["state_name"]:
        gap = pretrend_gaps[(outcome, state)]
        ax.plot(
            gap.index,
            gap.values,
            marker="o",
            label=state
        )

    ax.axhline(0, color="gray", linestyle="--")
    ax.set_title(
        "Opioid shipments" if "base_weight" in outcome
        else "Unintentional drug overdose deaths"
    )
    ax.set_xlabel("Year")
    ax.set_ylabel(
        "Change in gap (grams/resident)" if "base_weight" in outcome
        else "Change in gap (deaths/100,000)"
    )
    ax.legend()

fig.suptitle("Washington: individual control pre-policy gaps")

fig.savefig(
    output / "washington_individual_pretrends.png",
    dpi=160
)
plt.close(fig)


#check changes in the gap after 2012
#compare each post policy year to 2011
event_results = annual[
    annual["year"].isin([2013, 2014, 2015])
].copy()

event_results = event_results[
    [
        "outcome",
        "year",
        "event_year",
        "treated",
        "controls",
        "gap",
        "gap_change_vs_last_pre",
    ]
]

event_results = event_results.rename(
    columns={
        "treated": "washington_rate",
        "controls": "control_rate",
        "gap": "washington_control_gap",
        "gap_change_vs_last_pre": "gap_change_vs_2011",
    }
)

event_results.to_csv(
    output / "washington_event_time_summary.csv",
    index=False
)

print("\nPOST POLICY YEARLY GAP CHANGES")
print(event_results.to_string(index=False))

print("\nSaved sensitivity, pretrend, and event-time results.")
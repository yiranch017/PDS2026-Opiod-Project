import numpy as np


def validate_washington(annual, controls, rates):
    # Confirm that the event-year axis is centered on the 2012 intervention.
    if not (annual["event_year"] == annual["year"] - 2012).all():
        raise ValueError("Expected Washington intervention year 2012")

    selected = controls.loc[controls["selected"], "state_fips"].str.zfill(2).tolist()

    if len(selected) != 3 or "53" in selected:
        raise ValueError("Invalid Washington comparison states")

    # Compare reported rates and gaps with Washington and its selected controls.
    for outcome, group in annual.groupby("outcome"):
        table = rates[outcome].pivot(
            index="year", columns="state_fips", values="rate"
        )

        expected_wa = table.loc[group["year"], "53"].to_numpy()
        expected_controls = table.loc[group["year"], selected].mean(axis=1).to_numpy()

        if not (
            np.allclose(group["treated"], expected_wa, rtol=1e-6)
            and np.allclose(group["controls"], expected_controls, rtol=1e-6)
            and np.allclose(group["gap"], expected_wa - expected_controls, rtol=1e-6, atol=1e-7)
        ):
            raise ValueError("Inputs do not match Washington or its selected controls")

        # Confirm that annual gap changes use 2011 as their reference.
        baseline = group.loc[group["year"] == 2011, "gap"]
        if len(baseline) != 1 or not np.allclose(
            group["gap_change_vs_last_pre"],
            group["gap"] - baseline.iloc[0],
            rtol=1e-6,
            atol=1e-7,
        ):
            raise ValueError("Expected 2011 as the pre-policy reference year")


def validate_estimates(estimates, annual, controls, rates):
    # Recompute every printed estimate from Washington rates and selected controls.
    import pandas as pd
    from analyze_policy import ELIGIBILITY, comparison, contrasts

    if set(annual["outcome"]) != set(ELIGIBILITY):
        raise ValueError("Both Washington outcomes must be present")

    selected = controls.loc[controls["selected"], "state_fips"].str.zfill(2).tolist()
    if len(selected) != 3 or len(set(selected)) != 3 or "53" in selected:
        raise ValueError("Expected three distinct Washington controls")

    scenarios = ["main"] + [f"omit_{fips}" for fips in selected]
    required = {(outcome, scenario) for outcome in ELIGIBILITY for scenario in scenarios}
    reported = estimates["scenario"].eq("main") | estimates["scenario"].str.startswith("omit_")
    checked = estimates.loc[reported]
    keys = list(zip(checked["outcome"], checked["scenario"]))
    if len(keys) != len(required) or set(keys) != required:
        raise ValueError("Missing, duplicate, or unexpected Washington scenario estimates")

    for outcome in ELIGIBILITY:
        group = annual.loc[annual["outcome"] == outcome].set_index("year")
        if len(group) != 10 or set(group.index) != set(range(2006, 2016)):
            raise ValueError("Missing or duplicate Washington annual results")

        for scenario in scenarios:
            states = selected if scenario == "main" else [
                fips for fips in selected if f"omit_{fips}" != scenario
            ]
            expected = contrasts(comparison(rates[outcome], "53", states), 2012)
            row = checked.loc[
                checked["outcome"].eq(outcome) & checked["scenario"].eq(scenario)
            ].iloc[0]
            for metric, value in expected.items():
                actual = row[metric]
                matches = (pd.isna(value) and pd.isna(actual)) or (
                    pd.notna(value) and pd.notna(actual)
                    and np.isclose(actual, value, rtol=1e-6, atol=1e-7)
                )
                if not matches:
                    raise ValueError(
                        f"Washington {outcome} {scenario} {metric} does not match source rates"
                    )

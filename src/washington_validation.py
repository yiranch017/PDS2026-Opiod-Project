import numpy as np


def validate_washington(annual, controls, rates):
    #check the intervention year and selected states
    if not (annual["event_year"] == annual["year"] - 2012).all():
        raise ValueError("Expected Washington intervention year 2012")

    selected = controls.loc[controls["selected"], "state_fips"].str.zfill(2).tolist()

    if len(selected) != 3 or "53" in selected:
        raise ValueError("Invalid Washington comparison states")

    #check the rates against washington and the selected controls
    for outcome, group in annual.groupby("outcome"):
        table = rates[outcome].pivot(
            index="year", columns="state_fips", values="rate"
        )

        expected_wa = table.loc[group["year"], "53"].to_numpy()
        expected_controls = table.loc[group["year"], selected].mean(axis=1).to_numpy()

        if not (
            np.allclose(group["treated"], expected_wa, rtol=1e-6)
            and np.allclose(group["controls"], expected_controls, rtol=1e-6)
        ):
            raise ValueError("Inputs do not match Washington or its selected controls")

        #check the last pre policy year
        baseline = group.loc[group["year"] == 2011, "gap"]
        if len(baseline) != 1 or not np.allclose(
            group["gap_change_vs_last_pre"],
            group["gap"] - baseline.iloc[0],
            rtol=1e-6,
            atol=1e-7,
        ):
            raise ValueError("Expected 2011 as the pre-policy reference year")
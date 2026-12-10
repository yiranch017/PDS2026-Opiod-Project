# Treatment and control design

Use the three baseline controls for both outcomes within each study. Keep alternative controls as sensitivity checks. The baseline screen balances the two pre-policy trajectories and state context, while the year-by-year review shows the cost of accepting later control-state policy changes.

## Treatment years and analysis windows

| Treated state | FIPS | Pre-policy years | Transition year | Post-policy years | Baseline controls in rank order |
| --- | --- | --- | --- | --- | --- |
| Florida | 12 | 2006–2009 | 2010 | 2011–2015 | Delaware, Pennsylvania, Michigan |
| Washington | 53 | 2006–2011 | 2012 | 2013–2015 | South Carolina, Maine, Utah |

For Florida, 2010 marks the start of a multi-year package of registration, enforcement, and prescribing changes. For Washington, the chronic noncancer pain prescribing rules took effect January 2, 2012. Each intervention year is treated as a transition and excluded from the baseline contrast. Including the transition year remains a timing sensitivity. The annual SPPD fields additionally flag Florida PDMP access in 2011 and Washington PDMP access in 2012. The estimates describe changes around these policy periods. [CDC account of the Florida rollout](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6326a3.htm) · [Washington State Register](https://lawfilesext.leg.wa.gov/law/wsr/2011/12/11-12-025.htm)

## Fixed selection and weighting rule

1. Exclude Florida, Washington, Alaska, and DC from either donor pool. Require known annual adoption status across the five tracked categories in the intervention year and the preceding and following years. Require known pain-clinic status in the intervention year. Exclude any candidate with a tracked adoption in that three-year window or an active pain-clinic law in the intervention year. The windows are 2009–2011 for Florida and 2011–2013 for Washington.
2. Require a usable state rate for **both** outcomes in every year from 2006 through 2015. For each outcome, require eligible counties to cover at least **50% of the state population in every pre-policy year**. A complete series supports the DiD and the time-window sensitivities. The 50% floor applies to the pre-policy years.
3. Require pre-policy state context for unemployment, median household income, age 65+ share, and active non-federal physicians per 10,000 residents. Use the common observed physician years, 2006–2008 for Florida and 2006–2008 plus 2010–2011 for Washington.
4. Rank eligible states with **40% shipment trajectory distance, 40% mortality trajectory distance, and 20% state context distance**. Outcome distances use changes from 2006 for each subsequent pre-policy year. Context distances use pre-policy averages. The component distances are root mean squares of differences from the treated state after scaling each feature by its standard deviation among eligible controls. The ranking uses pre-policy outcomes and context. Full-period availability is an eligibility rule.
5. Select the three lowest scores, breaking ties alphabetically by state name. The rule yields 15 eligible candidates for Florida and nine for Washington in the prepared data. Population weights apply within state-years. The DiD uses equal weights across the three controls and across years within each period. These weights serve different purposes from the ranking weights. [Florida ranking](../outputs/florida_analysis/control_selection.csv) · [Washington ranking](../outputs/washington_analysis/control_selection.csv)

Matching on shipment trajectories helps approximate how recorded legal supply would have evolved without the focal reform. Matching on mortality trajectories supports the DiD assumption of parallel changes in overdose death rates absent reform. The state context features supplement those trajectories. Unemployment and income capture economic conditions linked to overdose risk, age composition can affect chronic pain and prescription opioid use, and physician density approximates access to prescribers. [Hollingsworth et al. (2017)](https://pubmed.ncbi.nlm.nih.gov/29128677/) · [Frenk et al. (2015)](https://www.cdc.gov/nchs/products/databriefs/db189.htm) · [Guy et al. (2017)](https://www.cdc.gov/mmwr/volumes/66/wr/mm6626a4.htm)

## Why three comparison states?

Three meets the project minimum. We checked whether a larger comparison group better tracked the focal state by rerunning both studies with the top four and top five eligible states. Each group uses the same 40/40/20 ranking and equal state weights, with the same controls for both outcomes. The groups are nested, so the only change is how many ranked states enter the comparison average.

Pre-policy deviation is the root mean square change in the treated-minus-control gap from its 2006 value, including 2006. Lower values mean the observed gap was more stable. Shipment values are in grams per resident and mortality values are in deaths per 100,000 residents.

| Study | Controls | State added at this step | Shipment deviation | Mortality deviation | Shipment DiD | Mortality DiD |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| Florida | 3 | Baseline | 0.0664 | 0.269 | −0.184 | −6.26 |
| Florida | 4 | Arizona | 0.0728 | 0.478 | −0.180 | −5.67 |
| Florida | 5 | New Mexico | 0.0767 | 0.634 | −0.171 | −5.17 |
| Washington | 3 | Baseline | 0.0410 | 1.330 | −0.078 | −4.20 |
| Washington | 4 | Missouri | 0.0439 | 1.578 | −0.091 | −4.11 |
| Washington | 5 | New Hampshire | 0.0449 | 1.487 | −0.088 | −5.45 |

Both larger groups had worse observed pre-policy fit for both outcomes in both studies. All six unadjusted DiD comparisons for each outcome retain a negative sign, with some variation in magnitude. This supports using three as the baseline among the group sizes checked. The estimates use the same pre-policy observations for matching and fit assessment, so the fit comparison is descriptive.

Run from the repository root with the prepared inputs and project dependencies to reproduce the table:

```bash
python - <<'PY'
from pathlib import Path

import numpy as np

from src.analyze_policy import (
    ELIGIBILITY, comparison, contrasts, read_inputs, select_controls, state_rates,
)

panel, policies, context = read_inputs(Path("outputs"))
rates = {
    outcome: state_rates(panel, outcome, panel[eligibility])
    for outcome, eligibility in ELIGIBILITY.items()
}
excluded = {"02", "11", "12", "53"}

for study, treated, intervention in (("Florida", "12", 2010), ("Washington", "53", 2012)):
    for count in (3, 4, 5):
        controls, ranking = select_controls(
            policies, context, rates, treated, intervention, excluded, count
        )
        names = ", ".join(ranking.loc[controls, "state_name"])
        print(f"{study}, {count} controls: {names}")
        for outcome, table in rates.items():
            annual = comparison(table, treated, controls)
            pre_gap = annual.loc[:intervention - 1, "gap"]
            deviation = np.sqrt(np.mean((pre_gap - pre_gap.loc[2006]) ** 2))
            did = contrasts(annual, intervention)["did"]
            print(f"  {outcome}: pre-policy deviation={deviation:.4f}, DiD={did:.4f}")
PY
```

## Review shipments and mortality separately

| Study | Baseline control | Minimum pre-policy shipment coverage | Minimum pre-policy mortality coverage | Shipment gap slope per year | Mortality gap slope per year |
| --- | --- | ---: | ---: | ---: | ---: |
| Florida | Delaware | 100.0% | 78.8% | +0.0112 | −0.767 |
| Florida | Pennsylvania | 100.0% | 80.6% | +0.0567 | +0.329 |
| Florida | Michigan | 99.98% | 60.4% | +0.0564 | +0.352 |
| Washington | South Carolina | 100.0% | 63.6% | −0.0236 | −0.405 |
| Washington | Maine | 100.0% | 55.7% | −0.0199 | +0.469 |
| Washington | Utah | 99.90% | 56.0% | −0.0066 | −1.492 |

Shipment slopes are in grams per resident per year. Mortality slopes are in deaths per 100,000 residents per year. Slopes summarize the direction of the gap, while the annual paths show departures from a straight line. [Pre-policy gap paths](../outputs/cross_state_analysis/prepolicy_gap_trends.png) · [Individual and leave-one-out results](../outputs/cross_state_analysis/individual_control_pretrends.csv) · [Mortality coverage audit](mortality_missingness_audit.md)

- **Florida.** The shipment gap rises against all three controls. Ranking candidates by shipment trajectory alone returns the same three states in a different order. Ranking on mortality alone returns Pennsylvania, Colorado, and Georgia. The small baseline pooled mortality slope (−0.028) masks different individual slopes. Dropping Delaware moves it to +0.341.
- **Washington.** Utah has the smallest individual shipment gap slope in absolute terms, and the best shipment trajectory score among eligible candidates. Its mortality gap slope has the largest absolute magnitude of the three baseline controls. Dropping Utah moves the pooled mortality slope from −0.476 to +0.032, while the remaining gap fluctuates around its fitted line by more. Ranking on shipments alone returns Utah, Missouri, and South Carolina. Ranking on mortality alone returns Michigan, Pennsylvania, and South Carolina.

Using a common set within each study preserves the same comparison for both outcomes. The outcome-only rankings expose the trade-off in that decision. They are diagnostics for the fixed donor pool.

## Annual policy history and the cost of retaining controls

The audit rebuilt all 510 SPPD state-year rows from the checksum-matched v1.3.1 input and reconciled every active and adopted flag in the 300 published baseline and alternative control rows. The annual file records PDMP access, PDMP mandate, pain-clinic regulation, naloxone access, and overdose Good Samaritan laws. A law can be active for part of the year or carry forward from prior years. A recorded adoption is a change from inactive in the previous year to active in the current year. [Annual control-state policy flags](../outputs/cross_state_analysis/control_policy_history.csv) · [SPPD replication files](https://github.com/SPPDindex/SPPD-State-Policy-Index) · [SPPD field definitions](https://dornsife.usc.edu/cesr/wp-content/uploads/sites/54/2025/03/State-Policy-Politics-Database-SPPD2.pdf)

| Baseline control | Relevant policy history and cost of retention |
| --- | --- |
| Delaware | The PDMP launched in 2012 and SPPD also changes its mandate flag that year. Good Samaritan protection follows in 2013 and naloxone access in 2014. These add prescribing and overdose-response changes during Florida's follow-up. [PDMP launch](https://www.ojp.gov/ncjrs/virtual-library/abstracts/prescription-drug-monitoring-program-delaware-state-profile) · [Good Samaritan law](https://www.legis.delaware.gov/BillDetail/22863) · [Naloxone law](https://legis.delaware.gov/SessionLaws/Chapter?id=16273) |
| Pennsylvania | SPPD flags naloxone access and Good Samaritan protection in 2014, adding overdose-response policy changes late in Florida's follow-up. [Pennsylvania Act 139](https://www.legis.state.pa.us/cfdocs/legis/li/uconsCheck.cfm?act=139&sessInd=0&yr=2014) |
| Michigan | PDMP access was already active at the start of the panel. Naloxone access changes in 2014. Michigan also has lower D1 reporting coverage than Florida or the other controls. [Michigan Public Act 311](https://legislature.mi.gov/documents/2013-2014/publicact/htm/2014-PA-0311.htm) |
| South Carolina | SPPD records PDMP access in 2008 and naloxone access in 2015. The latter falls in Washington's final post-policy year. [South Carolina Overdose Prevention Act](https://www.scstatehouse.gov/sess121_2015-2016/bills/3083.htm) |
| Maine | PDMP access was already active in 2006. Naloxone access changes in 2014. Maine receives the same weight as the other controls despite its lower D1 coverage. [Maine Public Law 579](https://www.legislature.maine.gov/doc/9333) |
| Utah | SPPD flags PDMP access in 2006 and naloxone access and Good Samaritan protection in 2014. Retaining Utah supports shipment comparability while contributing a large mortality pretrend difference and later overdose-response changes. [Utah naloxone law](https://le.utah.gov/~2014/bills/static/HB0119.html) · [Utah overdose reporting law](https://le.utah.gov/~2014/htmdoc/hbillhtm/HB0011.htm) |

None of the six baseline controls has an active pain-clinic flag in the audited 2006–2015 records. All six have a naloxone adoption flag during their respective post-policy period. These changes may influence the counterfactual mortality path, and the DiD does not isolate changes due to the focal rules from concurrent policies.

**Delaware PDMP coding.** SPPD marks both access and mandate in 2012. The CDC's October 2015 assessment reports that Delaware did not require consultation before an initial opioid prescription. The source scope differs from a general first-prescription query requirement, so the analysis retains the versioned SPPD flag and describes it as a coded indicator. Turning off just the Delaware mandate flag in an audit copy leaves both studies' baseline and alternative control sets and scores identical. Delaware's later PDMP access remains sufficient to exclude it under the no-later-prescribing screen. [CDC Delaware Prevention Status Report](https://stacks.cdc.gov/view/cdc/95496/cdc_95496_DS1.pdf)

## Alternatives and baseline decision

| Alternative | Florida control set | Washington control set |
| --- | --- | --- |
| Add log population to context, retain 40/40/20 weighting | Delaware, Pennsylvania, Michigan | South Carolina, Maine, Utah |
| Increase context weight to 50%, with 25% per outcome | Pennsylvania, Delaware, Arizona | Missouri, South Carolina, Utah |
| Exclude later PDMP access, mandate, or pain-clinic adoption | Pennsylvania, Michigan, Arizona | South Carolina, Maine, Utah |
| Exclude later adoption across all five categories | Arizona, New Mexico, Missouri | Missouri, Arizona, New Mexico |

Arizona's PDMP access change and New Mexico's Good Samaritan change predate both follow-up windows. New Mexico also starts the panel with PDMP and naloxone access active. The strict alternative screens for new recorded post-policy adoption.

As a check on the full annual path, the table reports the root mean square change in the pooled treated-minus-control gap from its 2006 value over all pre-policy years. Lower values indicate less departure from the initial gap in the observed pre-policy period.

| Study | Scenario | Shipment trajectory deviation | Mortality trajectory deviation |
| --- | --- | ---: | ---: |
| Florida | Baseline | 0.0664 | 0.269 |
| Florida | 50% context weight | 0.0668 | 0.252 |
| Florida | No later prescribing adoption | 0.0917 | 1.007 |
| Florida | No later adoption across five categories | 0.1010 | 1.446 |
| Washington | Baseline | 0.0410 | 1.330 |
| Washington | 50% context weight | 0.0416 | 2.489 |
| Washington | No later prescribing adoption | 0.0410 | 1.330 |
| Washington | No later adoption across five categories | 0.0703 | 1.704 |

The stricter five-category rule worsens observed pre-policy fit for both outcomes in both states. It also changes mortality DiD from −6.26 to −4.18 in Florida and from −4.20 to −2.32 in Washington. Florida's 50% context alternative slightly improves mortality path fit, with similar shipment fit and continued Delaware exposure. Washington's context-weighted alternative worsens mortality fit and leaves the shipment trajectory nearly unchanged. Retain the baseline rule as the reference and show these estimates alongside it. The comparison remains descriptive given the visible pre-policy divergence and later control-state policies. [Annual gap trajectories by scenario](../outputs/cross_state_analysis/pretrend_comparison.csv) · [Robustness matrix](../outputs/cross_state_analysis/robustness_matrix.csv)

Reproduce the two state outputs and cross-state tables using the [README commands](../README.md#reproduce-the-cross-state-comparison).

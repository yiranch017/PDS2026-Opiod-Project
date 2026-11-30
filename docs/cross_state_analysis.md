# Florida and Washington opioid policy comparisons

For state health department surveillance teams, both baseline comparisons show relative declines in recorded opioid shipments and unintentional drug overdose mortality after the policy years. The shipment result is sensitive to the assumed pre-policy trajectory, particularly in Washington, and the Washington mortality result is sensitive to reporting coverage and comparison-state choice. These comparisons describe changes in recorded outcomes. They cannot isolate the effect of a single prescribing rule or trace changes in illicit opioid use.

## Study design and baseline results

| Design | Florida | Washington |
| --- | --- | --- |
| Intervention year, treated as a transition | 2010 | 2012 |
| Pre-policy years | 2006–2009 | 2006–2011 |
| Post-policy years | 2011–2015 | 2013–2015 |
| Baseline comparison states | Delaware, Pennsylvania, Michigan | South Carolina, Maine, Utah |

Florida introduced registration, enforcement, and prescribing changes over several years. Washington's chronic noncancer pain rules took effect on January 2, 2012. The Washington analysis treats that year as a transition to allow time for prescribing and downstream outcomes to respond. Both baseline analyses exclude the transition year and test including it. [CDC account of the Florida rollout](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6326a3.htm) · [Washington State Register](https://lawfilesext.leg.wa.gov/law/wsr/2011/12/11-12-025.htm)

Each state-year rate weights eligible counties by population. The comparison average gives each control state equal weight, and each year receives equal weight within its period. DiD subtracts the comparison states' pre-to-post change from the treated state's change. Shipments measure recorded opioid base-weight grams per resident. Mortality measures unintentional drug overdose deaths per 100,000 residents among counties with eligible data. The mortality series does not identify the drug involved.

The [generated baseline table](../outputs/cross_state_analysis/cross_state_estimates.csv) includes both DiD estimates and both treated-only pre-post changes. The shipment DiD is −0.184 grams per resident in Florida and −0.078 in Washington. Extrapolating each pre-policy gap trend yields −0.411 and +0.014, respectively. The mortality DiD is −6.26 and −4.20 deaths per 100,000, compared with −6.10 and −1.58 after extrapolation. A linear extrapolation is a sensitivity check that depends on the estimated pre-policy slope.

![Florida and Washington annual rates alongside their selected controls](../outputs/cross_state_analysis/cross_state_did.png)

The shaded bands represent one descriptive standard error on either side of the annual rates. The treated-state bands use a leave-one-county jackknife. The control bands use the standard error of the mean across the three state rates. Neither band provides policy-effect inference with one treated state per comparison.

| Reproducible result | Florida | Washington |
| --- | --- | --- |
| Main DiD figure | [Florida](../outputs/florida_analysis/difference_in_differences.png) | [Washington](../outputs/washington_analysis/difference_in_differences.png) |
| Pre-post appendix | [Florida](../outputs/florida_analysis/appendix_pre_post.png) | [Washington](../outputs/washington_analysis/appendix_pre_post.png) |
| Estimates and sensitivity checks | [Florida](../outputs/florida_analysis/estimates.csv) | [Washington](../outputs/washington_analysis/estimates.csv) |
| Candidate rankings and eligibility | [Florida](../outputs/florida_analysis/control_selection.csv) | [Washington](../outputs/washington_analysis/control_selection.csv) |
| Outcome coverage | [Florida](../outputs/florida_analysis/coverage.csv) | [Washington](../outputs/washington_analysis/coverage.csv) |

## Control-state policy audit

The baseline screen excludes the two focal states, Alaska, and DC. Candidates need known policy coverage with no tracked adoption in the intervention year or the adjacent years, and no active pain-clinic law in the intervention year. Each candidate must have both outcomes in all ten years, at least 50% population coverage for each outcome in every pre-policy year, and the required pre-policy state context. The ranking weights similarity in pre-policy trajectories at 40% per outcome and state context at 20%. The baseline uses the three lowest-scoring eligible states, meeting the course minimum while keeping the comparison group small. [Policy definitions and source coverage](state_policy.md) · [SPPD replication files](https://github.com/SPPDindex/SPPD-State-Policy-Index)

The [treatment and control design record](treatment_control_design.md) gives the frozen analysis windows and compares the pre-policy paths for both outcomes under the baseline and alternative control sets.

The [generated policy history](../outputs/cross_state_analysis/control_policy_history.csv) shows annual active and adopted flags across five categories and preserves missing policy information. These are the tracked adoptions for the baseline controls.

| Focal study | Control | Pre-policy adoptions | Post-policy adoptions |
| --- | --- | --- | --- |
| Florida | Delaware | None recorded | PDMP access and mandate (2012), Good Samaritan (2013), naloxone access (2014) |
| Florida | Pennsylvania | None recorded | Naloxone access and Good Samaritan (2014) |
| Florida | Michigan | None recorded | Naloxone access (2014) |
| Washington | South Carolina | PDMP access (2008) | Naloxone access (2015) |
| Washington | Maine | None recorded | Naloxone access (2014) |
| Washington | Utah | PDMP access (2006) | Naloxone access and Good Samaritan (2014) |

PDMP stands for prescription drug monitoring program. All six baseline controls adopted naloxone access during their respective study's post-policy period. A policy can remain active without a new recorded adoption. The annual SPPD indicators can also miss amendments, enforcement changes, and policies outside the five tracked categories.

## Pre-policy trends and sensitivity

The [parallel-trends report](parallel_trends.md) compares all four state-outcome pairs using the same slope, detrended RMSE, leave-one-out, and placebo diagnostics.

The [pre-policy trend table](../outputs/cross_state_analysis/pretrend_comparison.csv) shows annual treated-minus-control gaps, their changes from 2006, and the linear pre-policy slopes for pooled and individual controls. The pooled Florida shipment gap rose by 0.041 grams per resident per year, while Washington's fell by 0.017. Florida's near-flat pooled mortality slope (−0.03 deaths per 100,000 per year) masks opposing movements with individual controls. Washington's pooled mortality slope was −0.48, with individual slopes ranging from −1.49 against Utah to +0.47 against Maine. These differences limit how confidently the baseline groups represent untreated trends.

![Policy-year-aligned shipment and mortality gaps](../outputs/cross_state_analysis/event_time_comparison.png)

The gap plot uses each state's final pre-policy year as its reference. Florida has five full post-policy years and Washington has three. Restricting both to their first three full post-policy years moves Florida's shipment and mortality DiD to −0.144 and −4.91. The states still have different calendar years and pre-policy periods.

- **Change the ranking.** Adding log population at the original weights keeps both baseline sets. Giving state context 50% weight replaces Michigan with Arizona for Florida and Maine with Missouri for Washington. In Washington, the mortality DiD remains negative (−3.85) while the trend-extrapolated result becomes positive (+1.56).
- **Exclude later adoptions.** The narrower screen excludes post-policy PDMP or pain-clinic adoptions. It replaces Delaware with Arizona for Florida and keeps the Washington baseline controls. A stricter screen requires known coverage and no recorded post-policy adoption across all five categories in every post-policy year. It takes the three best baseline-ranked candidates that pass, Arizona, Missouri, and New Mexico in both studies. Mortality DiD is −4.18 in Florida and −2.32 in Washington, while the absolute pre-policy mortality gap slope increases in both studies. This illustrates the trade-off between policy stability and pre-policy fit.
- **Check reporting coverage.** Maine's eligible counties cover approximately 65–70% of its population in 2013–2015 despite Maine receiving one-third of the Washington comparison weight. Restricting both analyses to counties eligible in every year gives mortality estimates of −6.17 in Florida and −4.72 in Washington. The conditional missing-count bounds are −10.37 to −1.61 in Florida and −13.56 to +6.38 in Washington. The bounds show sensitivity to the assumed range for eligible absent counts. They are distinct from sampling uncertainty.
- **Check shipment extremes.** Excluding flagged county-years moves the shipment DiD from −0.184 to −0.072 grams per resident in Florida and from −0.078 to −0.064 in Washington.

![DiD estimates across control screens and sample choices](../outputs/cross_state_analysis/robustness_comparison.png)

The [generated sensitivity table](../outputs/cross_state_analysis/robustness_summary.csv) includes the exact controls, post-policy windows, differences from baseline, leave-one-control-out results, and outcome-specific checks. See the [Florida memo](florida_analysis.md) and [Washington memo](washington_analysis.md) for state-specific interpretation. Run the commands in the [README](../README.md#reproduce-the-cross-state-comparison) to regenerate the tables and figures from the prepared county and state data.

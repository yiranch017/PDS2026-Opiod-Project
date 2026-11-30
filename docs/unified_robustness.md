# Robustness of the Florida and Washington policy comparisons

Florida's recorded opioid shipment decline varies substantially with the follow-up period and the treatment of unusually large shipments. Washington's estimated shipment decline is especially sensitive to the counterfactual trend. For mortality, Florida's conditional missing-count bounds remain below zero, while Washington's span both negative and positive values. The scope is descriptive because each comparison follows one treated state and a small selected set of controls.

## Research risks and checks

| Priority | Research risk | Comparison |
| --- | --- | --- |
| 1. Model specification | The pre-policy outcome gap was already changing | Standard DiD and DiD after extrapolating the linear pre-policy gap |
| 2. Control groups | A single state, the ranking rules, or later control-state policies could drive the contrast | Drop each baseline control in turn, vary the ranking weights, and screen for later prescribing or overdose-response policy adoptions |
| 3. Time windows | Different years of follow-up, choice of pre-policy reference, rollout timing, or similar changes before the policy | Hold controls fixed and vary one window at a time, align both windows, compare placebo windows with a real two-year benchmark, and inspect annual event-time gaps |
| 4. Data quality | Changing county coverage, suppressed mortality counts, or extreme shipment observations | Use counties eligible in every year, apply conditional mortality bounds, and exclude flagged shipment county-years |

The analysis uses the same county-year inputs, outcome definitions, population weights, and baseline control groups as the [cross-state comparison](cross_state_analysis.md). The [parallel-trends diagnostics](parallel_trends.md) motivate the model and control checks. The [generated matrix](../outputs/cross_state_analysis/robustness_matrix.csv) places all four state-outcome estimates side by side. Its [specification details](../outputs/cross_state_analysis/robustness_details.csv) identify the exact years and controls for each value, including the omitted state. Blank cells indicate that the check applies only to the other outcome or that the required comparison set is unavailable.

## Selected estimates

Shipment estimates are in recorded base-weight grams per resident. Mortality estimates are in unintentional drug overdose deaths per 100,000 residents.

| Specification | Florida shipments | Washington shipments | Florida mortality | Washington mortality |
| --- | ---: | ---: | ---: | ---: |
| Baseline DiD | −0.184 | −0.078 | −6.26 | −4.20 |
| Pretrend extrapolation | −0.411 | +0.014 | −6.10 | −1.58 |
| First full post-policy year | −0.021 | −0.077 | −2.95 | −1.86 |
| First three full post-policy years | −0.144 | −0.078 | −4.91 | −4.20 |
| Last three pre-policy years, full follow-up | −0.198 | −0.051 | −6.32 | −3.32 |
| Three pre-policy and three post-policy years | −0.159 | −0.051 | −4.97 | −3.32 |
| Controls with no later adoption in five tracked categories | −0.160 | −0.095 | −4.18 | −2.32 |
| Counties eligible in every year | −0.183 | −0.078 | −6.17 | −4.72 |
| Exclude flagged shipment county-years | −0.072 | −0.064 | — | — |
| Conditional missing mortality bounds | — | — | [−10.37, −1.61] | [−13.56, +6.38] |

The complete-case shipment row uses the same rule as mortality, applied to shipment eligibility. The matrix stores the lower and upper mortality bounds as separate numeric rows. The shipment flag and mortality bound rows apply to different outcomes.

## Interpretation by risk

### Model specification

Florida shipments stay negative under both counterfactuals, with a larger decline after the pre-policy gap trend is extrapolated. Washington shipments change sign, from −0.078 to +0.014. The Washington mortality estimate also shrinks from −4.20 to −1.58. These specifications impose different paths for the untreated gap. The extrapolated estimate depends on extending a fitted pre-policy line into later years. [Rambachan and Roth on sensitivity to parallel-trends assumptions](https://academic.oup.com/restud/article-abstract/90/5/2555/7039335)

![Florida and Washington shipment estimates under selected specifications](../outputs/cross_state_analysis/shipment_robustness.png)

### Control groups

Removing one control at a time gives a narrow range for Florida shipments (−0.186 to −0.182) and a wider range for Washington (−0.107 to −0.049). Adding population to the original ranking retains both baseline control sets. Increasing the context weight replaces Michigan with Arizona for Florida and Maine with Missouri for Washington. The most restrictive later-adoption screen chooses Arizona, Missouri, and New Mexico for both states and reduces the magnitude of the mortality contrasts. This group avoids new recorded policies in the five tracked categories, with weaker pre-policy mortality trend fit in both studies. Two-state leave-one-out results diagnose influence within the three-control design. [Control histories and eligibility](cross_state_analysis.md#control-state-policy-audit)

### Time windows

The common three-year follow-up uses 2011–2013 in Florida and 2013–2015 in Washington. The one-factor pre-window check drops the earliest pre-policy observations while keeping all baseline post-policy years and the original controls. The balanced check uses the final three pre-policy years and the first three full post-policy years in both studies. The dates remain different even when window lengths match. Annual gaps are relative to the final pre-policy year and show when each contrast emerged. The annual gaps use a single-year reference, while the horizon table compares period averages. [Horizon estimates](../outputs/cross_state_analysis/common_horizon_estimates.csv) · [Event-time gaps](../outputs/cross_state_analysis/robustness_event_time.csv)

The latest placebo compares two years with the next two years entirely before each policy. With the same two-year window lengths, Washington's shipment placebo was −0.056 versus a real-window estimate of −0.038. A separate Washington mortality placebo reaches −2.00, close to its real-window estimate of −2.07. The overlapping placebo windows and the control selection from those same pre-policy years make this a descriptive timing check. [Placebo estimates and real benchmarks](../outputs/cross_state_analysis/placebo_estimates.csv)

### Data quality

For shipments, the flagged-county-year exclusion drops observations flagged for an unusually high total or a dominant transaction. Florida's shipment estimate moves much closer to zero under this exclusion. For mortality, complete-case counties have eligible data in every study year. This keeps county membership fixed and can change which residents are represented.

The mortality bounds allow 0–9 deaths only where an absent D1 count has an upstream bound. Explicitly missing counts, counties without source rows for that year, and noncomparable geographies remain outside the sensitivity sample. The resulting range represents assumptions about missing counts on that support. Washington's range spans zero, while Florida's remains negative. The solid ranges in the figures show control-omission variation. The dotted ranges show conditional missing-count bounds.

The [mortality missingness audit](mortality_missingness_audit.md) shows annual population coverage for each treated and comparison state, verifies that both endpoints use the same county-years, and documents the raw-data replay.

![Florida and Washington mortality estimates with control-omission ranges and conditional bounds](../outputs/cross_state_analysis/mortality_robustness.png)

## Reproduction

Run `python src/cross_state_robustness.py` from the repository root. The command calculates the matrix and figures directly from the prepared Parquet files using the shared estimators. The original long-form [Phase 1 robustness summary](../outputs/cross_state_analysis/robustness_summary.csv) remains the output of the cross-state comparison command. The Phase 2 matrix and detailed specifications have separate filenames. [Reproduction commands](../README.md#reproduce-the-unified-robustness-analysis)

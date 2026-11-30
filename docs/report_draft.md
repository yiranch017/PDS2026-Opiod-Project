# Opioid prescribing restrictions and overdose mortality in Florida and Washington

IDS 720 Practical Data Science | Working draft

## Introduction

Restrictions on opioid prescribing are intended to reduce access to drugs that can contribute to dependence and overdose. Evaluating these policies requires attention to both the supply of prescription opioids and subsequent health outcomes. A decline in recorded distribution may indicate a change in prescribing practices, but its implications for mortality also depend on the drugs people use and the care available to them. This makes the relationship between supply and harm an empirical question.

Existing research provides reasons to expect changes in both outcomes, while also suggesting that the two may move differently. Rutkow et al. (2015) associate Florida's prescription drug monitoring program and pill mill laws with reductions in opioid prescribing and use, particularly among patients and prescribers with high baseline use. Franklin et al. (2012) find declines in high-dose prescribing and opioid-related deaths among Washington workers' compensation patients following an earlier dosing guideline introduced in 2007. That study concerns a specific patient population and an intervention preceding the 2012 rules examined here. Research on the 2010 reformulation of OxyContin also identifies substitution toward heroin following restrictions on an abusable prescription product (Alpert et al., 2018). Together, these studies motivate examining distribution and mortality separately, without assuming that a reduction in one establishes an improvement in the other.

This project examines changes around Florida's prescribing and enforcement reforms beginning in 2010 and Washington's prescribing rules implemented in 2012. We combine county-level shipment, mortality, and population data for 2006–2015 and compare each state with three states selected using pre-policy outcomes, state characteristics, and policy history. The analysis asks whether recorded opioid shipments and unintentional drug overdose mortality changed differently in the focal states after their interventions.

The baseline comparisons show lower relative shipments and mortality in both states. Florida's relative shipment decline is larger and remains negative across the specifications examined. Washington's shipment estimate changes sign when its existing pre-policy gap trend is extended into the post-policy period. Missing mortality counts also matter more to the direction of Washington's result. These differences suggest that the evidence is more consistent with a relative decline in Florida, although neither comparison cleanly isolates the causal effect of prescribing restrictions.

## Policy context

Florida's intervention developed through several measures. Pain clinics were required to register with the state in early 2010, and enforcement expanded during 2010 and 2011. Further restrictions on physician dispensing and mandatory reporting to the state's prescription drug monitoring program followed in 2011 (Johnson et al., 2014). We use 2010 as the intervention year, while recognizing that the comparison captures a policy period containing several changes. It cannot identify the contribution of each component.

Washington's chronic noncancer pain management rules took effect on January 2, 2012. They established requirements concerning dosing, consultation, clinical progress, and monitoring opioid use (Washington State Department of Health, 2011). We treat 2012 as the transition year. Excluding that year allows the baseline to compare full calendar years before and after implementation; it does not imply that the policy was inactive during 2012. For both states, including the transition year is examined as a sensitivity check.

## Data and outcome measures

The underlying panel contains 31,130 county-year observations across 3,113 counties and county equivalents over ten years, excluding Alaska and territories. Annual Census population estimates provide the geographic reference. Shipment and mortality records are joined using five-digit county FIPS codes and year. Keeping the population universe independent of the outcome files allows counties with missing records to remain visible in the panel. Outcome eligibility is then defined separately for shipments and mortality.

The shipment measure comes from the public ARCOS transaction data distributed by The Washington Post. We retain sales to community pharmacies and practitioners and aggregate the base weight of the 14 opioid drug codes in the release. The primary outcome is grams per resident. This measure describes recorded incoming supply within the selected channels. It does not directly count prescriptions, patient consumption, or illicit drugs. Grams of different opioids also represent different potencies, so the combined measure should not be interpreted as an equivalent clinical dose. Hydrocodone and oxycodone are retained as a secondary measure, with individual drug totals available for decomposition.

The mortality outcome is unintentional drug overdose deaths per 100,000 residents, calculated from the course-provided Vital Statistics extract. The extract distinguishes intent but does not identify the drug involved. The analysis therefore concerns a broader mortality outcome than opioid-specific overdose deaths. Unreported counts remain missing. A county absent from the mortality export is not assigned zero deaths, and an absent cause within an observed county-year is distinguished from the absence of any source record for that year.

Annual state rates use the population of eligible counties as their denominator. Consequently, mortality rates describe reporting counties and their residents, with representation changing when different counties report counts. Known boundary comparability problems are excluded from the default outcome samples. The detailed cleaning records and coverage audits accompany the analysis; the main concern here is how these choices affect the interpretation of the rates.

## Comparison strategy

We first calculate each focal state's change between its pre-policy and post-policy period. The difference-in-differences comparison subtracts the corresponding change in the average of its three comparison states:

DiD = (treated post-policy mean − treated pre-policy mean) − (comparison post-policy mean − comparison pre-policy mean).

Population weights apply within each state-year. Each comparison state receives one-third of the control-group weight, and years receive equal weight within each period. State characteristics guide comparison-state selection; they are not additional regression adjustments. The treated-only pre-post figures are presented in Appendix A.

| Study | Pre-policy period | Transition year | Post-policy period | Comparison states |
| --- | --- | --- | --- | --- |
| Florida | 2006–2009 | 2010 | 2011–2015 | Delaware, Pennsylvania, Michigan |
| Washington | 2006–2011 | 2012 | 2013–2015 | South Carolina, Maine, Utah |

Table 1. Baseline analysis windows and comparison groups. The states have different lengths of follow-up, which we address with common-window checks.

Control selection balances similarity with the availability of usable data. Candidates must have no new adoption across five tracked policy categories in the intervention year or the adjacent years, and no active pain-clinic law in the intervention year. The categories cover PDMP access, PDMP mandates, pain-clinic regulation, naloxone access, and Good Samaritan laws, using SPPD version 1.3.1. Candidates must also have both outcomes available in every study year, at least 50% population coverage for each outcome in every pre-policy year, and the required state characteristics.

Among eligible states, the ranking assigns 40% weight to similarity in pre-policy shipment trajectories, 40% to mortality trajectories, and 20% to state context. Context includes unemployment, household income, the population share aged 65 and over, and physician availability, using common observed physician years. The three lowest scores are selected. This gives a small comparison group while retaining three controls in each study. The same states are used for both outcomes, making the shipment and mortality comparisons easier to relate to one another. Alternative rankings examine the consequences of this choice.

A causal interpretation would require the selected controls to represent how the treated state's outcomes would have changed without the intervention. Similar pre-policy trends provide some evidence about that assumption, but cannot establish it. Later policy changes, unequal reporting, and developments specific to each state may also change the gaps. We therefore assess the pre-policy paths and sensitivity of the estimates before interpreting them as evidence about policy effectiveness.

## Changes in shipments and mortality

![Annual shipment and mortality rates in the treated and comparison states](../outputs/proposal_figures/difference_in_differences.png)

Figure 1. Annual outcome rates in Florida and Washington alongside their comparison-state averages. Shipments are measured in grams per resident and mortality in deaths per 100,000 residents of reporting counties. Open points mark transition years. The shaded bands show one descriptive standard error around annual rates; they are not confidence intervals for a policy effect.

| State and outcome | Treated pre | Treated post | Comparison pre | Comparison post | DiD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Florida shipments | 0.598 | 0.538 | 0.477 | 0.600 | −0.184 |
| Washington shipments | 0.473 | 0.429 | 0.467 | 0.501 | −0.078 |
| Florida mortality | 13.19 | 11.85 | 10.99 | 15.91 | −6.26 |
| Washington mortality | 11.83 | 11.96 | 10.14 | 14.47 | −4.20 |

Table 2. Period means and baseline difference-in-differences estimates. Shipment and mortality rows use different units and outcome-specific eligible counties. Negative estimates indicate a lower post-policy change relative to the comparison group.

Florida's shipment rate falls from 0.598 to 0.538 grams per resident, while the comparison average rises from 0.477 to 0.600. The resulting DiD is −0.184 grams per resident. Oxycodone contributes approximately 73% of this net difference by weight. This decomposition helps identify which recorded drugs account for the pattern, although it does not measure their relative contribution to overdose risk.

Florida's reported mortality rate falls by 1.34 deaths per 100,000 between the two periods, while the comparison average rises by 4.92. The relative difference is −6.26 deaths per 100,000. The annual pattern is less uniform than the period averages suggest: Florida's rate declines through 2013 and subsequently rises, reaching about 13.9 in 2015, close to its 2009 rate of 14.1. The comparison average increases from about 12.0 to 19.9 over those same years. The negative DiD therefore reflects both Florida's earlier decline and the larger increase in its controls.

Washington's shipment rate falls by 0.044 grams per resident while its comparison average rises by 0.033, producing a DiD of −0.078. Its mortality rate, however, increases slightly between the period means, from 11.83 to 11.96. The mortality DiD is negative because mortality rises more substantially in the comparison states. A relative decline in this case does not mean that Washington experienced an absolute reduction in its average reported death rate.

## Pre-policy trends and alternative comparisons

![Pre-policy outcome gaps for pooled and individual controls](../outputs/cross_state_analysis/prepolicy_gap_trends.png)

Figure 2. Pre-policy treated-minus-control gaps, centered on the final pre-policy year. Separate control-state paths show differences that may be hidden by the pooled comparison. A stable gap would be consistent with parallel observed trends.

Florida's shipment gap is already increasing before the intervention, by approximately 0.041 grams per resident per year. Washington's is decreasing by about 0.017. The baseline DiD measures the change in average gaps without accounting for this earlier direction. Extending a fitted linear pre-policy gap into the post-policy years changes Florida's shipment estimate to −0.411 and Washington's to +0.014. The extrapolation imposes its own assumption about the untreated path, but Washington's change in sign shows that the shipment result is sensitive to that assumption.

The mortality pretrend is also different across studies. Florida's pooled gap has a small fitted slope of −0.028 deaths per 100,000 per year. This apparent stability partly combines opposing individual trends: the gap against Delaware falls, while those against Pennsylvania and Michigan rise. Washington's pooled mortality gap is already falling by about 0.476 deaths per 100,000 annually, with particularly strong divergence against Utah. Extrapolating the pre-policy gaps gives mortality estimates of −6.10 for Florida and −1.58 for Washington.

| Specification | Florida shipments | Washington shipments | Florida mortality | Washington mortality |
| --- | ---: | ---: | ---: | ---: |
| Baseline | −0.184 | −0.078 | −6.26 | −4.20 |
| Pre-policy trend extrapolated | −0.411 | +0.014 | −6.10 | −1.58 |
| First full post-policy year | −0.021 | −0.077 | −2.95 | −1.86 |
| First three full post-policy years | −0.144 | −0.078 | −4.91 | −4.20 |
| Three pre-policy and three post-policy years | −0.159 | −0.051 | −4.97 | −3.32 |
| No later adoption in five tracked categories | −0.160 | −0.095 | −4.18 | −2.32 |
| Counties eligible in every year | −0.183 | −0.078 | −6.17 | −4.72 |
| Exclude flagged shipment county-years | −0.072 | −0.064 | — | — |
| Conditional mortality bounds | — | — | [−10.37, −1.61] | [−13.56, +6.38] |

Table 3. Selected sensitivity estimates in the outcome units used in Table 2. The conditional bounds represent missing-count assumptions on an expanded sample and do not measure statistical uncertainty. Dashes indicate checks specific to the other outcome.

Time-window checks show a gradual emergence of Florida's relative shipment decline. Using only 2011 gives −0.021 grams per resident; the first three full post-policy years give −0.144. Washington's three-year estimate equals its baseline because only three full post-policy years are observed. Restricting both studies to three years before and three years after the intervention reduces the difference between their follow-up designs, while leaving the calendar periods different. The shipment estimates remain negative, at −0.159 for Florida and −0.051 for Washington.

Placebo comparisons provide a further check on timing. Washington's latest four-year pre-policy window yields a shipment contrast of −0.056, compared with −0.038 in its real two-year pre/post benchmark. One earlier Washington mortality placebo gives −2.00 deaths per 100,000, close to the real benchmark of −2.07. Similar movements before implementation make it difficult to assign all later divergence to the policy. These overlapping windows use controls selected partly from the same pre-policy observations, which limits their interpretation to a descriptive check on timing.

Control-state policies create another concern. All six baseline controls have a naloxone adoption flag during their respective post-policy periods. Delaware also acquires PDMP access during Florida's follow-up. The baseline screen avoids policy changes around implementation but does not produce controls without later changes. A stricter screen excluding later adoptions across all five categories selects Arizona, Missouri, and New Mexico for both studies. Mortality estimates become −4.18 for Florida and −2.32 for Washington, while pre-policy fit worsens for both outcomes in both studies. This is a trade-off between similarity and policy stability that the baseline cannot fully resolve.

## Reporting coverage and data sensitivity

Mortality coverage is consistently higher in the treated states than in several controls. During the post-policy years, reporting counties cover approximately 93–95% of Florida's population but 70–75% of Michigan's. Washington's coverage is about 88–90%, compared with 65–70% in Maine. Each control still contributes one-third of the comparison rate. Differences in who is represented may therefore affect the estimates even when rates are population weighted within states.

Restricting mortality to counties eligible in every study year gives −6.17 deaths per 100,000 in Florida and −4.72 in Washington. This keeps county membership fixed, but it also excludes more residents and does not establish that the remaining counties are representative. We additionally allow 0–9 deaths for an absent unintentional-overdose count only when the county-year is present in the source and has a usable upstream bound. Explicitly missing counts, county-years with no mortality source records, and incompatible geography remain excluded from both endpoints.

The resulting conditional DiD range is −10.37 to −1.61 for Florida and −13.56 to +6.38 for Washington. Both endpoints use the same county-year support. The bounds allow missing counts to vary according to their contribution to the contrast, and use a different sample from the reported-count baseline. Florida's range remains negative, while Washington's crosses zero. This supports a more cautious interpretation of the direction of Washington's mortality result. Neither range is a confidence interval or a bound on a causal effect under all possible sources of bias.

Shipment measurement also affects magnitude. Excluding county-years flagged for unusually large shipment totals or a dominant transaction moves Florida's estimate from −0.184 to −0.072 grams per resident. Washington's changes from −0.078 to −0.064. Large recorded shipments may be real, so this exclusion examines how much they contribute to the result. Florida's pattern remains negative, but its size depends substantially on whether these observations are retained.

## Discussion and conclusion

The two state comparisons provide different levels of support for the expectation that prescribing restrictions coincide with lower recorded opioid supply. Florida shows a larger relative shipment decline that remains negative across the examined checks. Its mortality contrast also remains negative under the conditional missing-count exercise. Washington's baseline estimates are negative, but its shipment result changes sign under pretrend extrapolation and its mortality bounds include positive values. These findings make a simple ranking of policy effectiveness difficult.

Several limitations concern the counterfactual itself. The states were not randomly assigned to adopt restrictions, and the selected controls do not follow identical pre-policy paths. Later overdose-response policies may affect their mortality trends, while other state-specific changes remain outside the five-category policy file. A small number of states and the descriptive annual bands also limit claims about statistical uncertainty. The analysis identifies patterns associated with the intervention periods, without establishing how much of each pattern the focal policies caused.

The outcomes leave further questions open. Shipment weight describes a selected part of the legal supply, and broad unintentional overdose mortality cannot distinguish prescription opioids from heroin, fentanyl, or other drugs. Our results therefore cannot show whether reduced legal supply caused substitution to illicit substances, nor whether treatment access changed that relationship. The substitution mechanism identified by Alpert et al. (2018) remains a reason to examine those outcomes with more specific data.

For health departments, the practical implication is to evaluate supply and harm together while maintaining separate measures of each. Florida's experience is consistent with a sustained relative reduction in recorded shipments around a package of prescribing and enforcement changes. Washington's comparison leaves more uncertainty about an additional reduction beyond its earlier trajectory. Drug-specific mortality, treatment access, and better information on concurrent policies would help determine whether the observed changes translated into broader improvements in health.

## References

Alpert, A., Powell, D., & Pacula, R. L. (2018). Supply-side drug policy in the presence of substitutes: Evidence from the introduction of abuse-deterrent opioids. *American Economic Journal: Economic Policy, 10*(4), 1–35. https://doi.org/10.1257/pol.20170082

Franklin, G. M., Mai, J., Turner, J., Sullivan, M., Wickizer, T., & Fulton-Kehoe, D. (2012). Bending the prescription opioid dosing and mortality curves: Impact of the Washington State opioid dosing guideline. *American Journal of Industrial Medicine, 55*(4), 325–331. https://doi.org/10.1002/ajim.21998

Johnson, H., Paulozzi, L., Porucznik, C., Mack, K., & Herter, B. (2014). Decline in drug overdose deaths after state policy changes—Florida, 2010–2012. *Morbidity and Mortality Weekly Report, 63*(26), 569–574. https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6326a3.htm

Rutkow, L., Chang, H.-Y., Daubresse, M., Webster, D. W., Stuart, E. A., & Alexander, G. C. (2015). Effect of Florida's prescription drug monitoring program and pill mill laws on opioid prescribing and use. *JAMA Internal Medicine, 175*(10), 1642–1649. https://doi.org/10.1001/jamainternmed.2015.3931

Washington State Department of Health. (2011). *WSR 11-12-025: Permanent rules for chronic noncancer pain management*, effective January 2, 2012. https://lawfilesext.leg.wa.gov/law/wsr/2011/12/11-12-025.htm

### Data sources

The Washington Post. (n.d.). *ARCOS data and documentation*. https://github.com/wpinvestigative/arcos

U.S. Census Bureau. (n.d.). *County population estimates: 2000–2010 intercensal estimates and Vintage 2019*. https://www.census.gov/programs-surveys/popest.html

State Policy & Politics Database. (n.d.). *SPPD version 1.3.1 replication input*. https://github.com/SPPDindex/SPPD-State-Policy-Index

Course mortality extract. (n.d.). *US_VitalStatistics.zip* [County-level overdose counts supplied for IDS 720].

## Appendix A Pre-post comparisons

The pre-post comparison uses the same treated-state rates and calendar windows as the main analysis. Florida's period means decline by 0.060 grams per resident and 1.34 reported deaths per 100,000. Washington's shipment mean declines by 0.044 grams per resident, while its mortality mean rises by 0.13 deaths per 100,000. These changes summarize what happened within each state. The main DiD additionally accounts for the change in its selected comparison states.

![Florida pre-post shipment and mortality trends](../outputs/proposal_figures/florida_pre_post.png)

Figure A1. Florida's annual outcome rates, with separate lines fitted before and after the intervention. The 2010 transition year is excluded from the fitted periods and period-average estimates. Shading shows descriptive annual variability.

![Washington pre-post shipment and mortality trends](../outputs/proposal_figures/washington_pre_post.png)

Figure A2. Washington's annual outcome rates, with separate lines fitted before and after the intervention. The 2012 transition year is excluded from the fitted periods and period-average estimates. These fitted lines summarize the annual paths; the reported DiD estimates compare period means.

## Appendix B Analysis materials

The [baseline results](../outputs/proposal_figures/baseline_results.csv) contain the values used in Table 2. The [sensitivity results](../outputs/proposal_figures/sensitivity_results.csv) include alternative controls, time windows, and outcome-specific checks. To regenerate both files, Figure 1, and the Appendix A figures from the prepared inputs, run the [Python script](../src/make_proposal_figures.py) from the repository root.

```bash
python src/make_proposal_figures.py
```

The [shared design record](treatment_control_design.md) documents control eligibility, ranking weights, and annual policy histories. The [robustness matrix](../outputs/cross_state_analysis/robustness_matrix.csv) and [specification details](../outputs/cross_state_analysis/robustness_details.csv) give all checks, exact analysis windows, and control sets. The [mortality audit](mortality_missingness_audit.md) reports annual population coverage and the common support of the conditional endpoints. Cleaning decisions, source checks, and reproduction commands are available in the [project repository](https://github.com/yiranch017/PDS2026-Opiod-Project).

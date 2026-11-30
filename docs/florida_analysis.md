# Florida's opioid prescribing crackdown

**Policy memo for the Florida Department of Health overdose prevention team**

From 2006–2009 to 2011–2015, Florida's recorded opioid shipments fell by **0.184 grams per resident** relative to Delaware, Pennsylvania, and Michigan. The estimated relative decline was **0.072 grams per resident** after excluding county-years flagged for high shipment totals or a dominant single transaction, and **0.021 grams per resident** when 2011 was the only post-policy year. Florida's shipment rate was already rising faster than the comparison average before 2010, so these estimates describe relative changes whose magnitude depends on the sample and time window.

Over the same periods, Florida's unintentional drug overdose mortality fell by **6.26 deaths per 100,000 residents** relative to the same states, among counties with reported counts. The analysis covers a series of policy and enforcement changes, so it cannot isolate any one measure's effect.

| Outcome | Change in Florida | Change in comparison states | Florida change minus comparison change |
| --- | ---: | ---: | ---: |
| Recorded opioid shipments, grams per resident | −0.060 | +0.123 | **−0.184** |
| Unintentional drug overdose deaths per 100,000 residents in reporting counties | −1.34 | +4.92 | **−6.26** |

![Annual shipments and overdose death rates in Florida and three comparison states](../outputs/florida_analysis/difference_in_differences.png)

Florida's shipment rate peaked in 2010 and was below the comparison average by 2012. Oxycodone accounted for about 73% of the net shipment difference by weight. Florida's observed overdose death rate fell through 2013, then rose to 13.9 in 2015, close to its 2009 rate of 14.1. The comparison average rose from 12.0 to 19.9 over those same years.

**What this means for surveillance.** Track opioid shipments and overdose mortality separately when evaluating prescribing rules. For questions about substitution to illicit opioids, pair shipment monitoring with drug-specific mortality and treatment access measures. The shipment records cover purchases by community pharmacies and practitioners and are measured in base-weight grams. They cannot measure patient prescriptions, potency-adjusted doses, or illicit supply. The available mortality data group unintentional overdoses by intent and cannot identify the substances involved.

## How the comparison was built

Florida began a series of enforcement and prescribing changes in 2010, with major additional steps in 2011. The main comparison uses 2006–2009 and 2011–2015, with 2010 treated as a transition year. The plots include 2010 for context. [CDC account of Florida's rollout](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6326a3.htm)

The analysis reuses the county policy panel, state policy history, state context, and drug-level Parquet outputs prepared in PR #6 at `77b2f9c`. County eligibility is outcome-specific. County rates use annual population weights within each state-year, and each comparison state and each year within a period receives equal weight. The pre-post is the change in Florida's period means. The DiD subtracts the comparison states' average change, equivalent to the interaction coefficient from a saturated two-group, two-period regression weighted to give equal weight to years within each group-period. County-year eligibility and population coverage are available in the [coverage table](../outputs/florida_analysis/coverage.csv).

**Eligibility.** The screen excludes Alaska, DC, the two focal states, states with unknown policy coverage near the intervention, states with any of the five tracked adoptions in 2009–2011, and states with an active pain-clinic law in 2010. For each outcome separately, a candidate must have at least one eligible county observation in every year from 2006 through 2015. It must also have at least 50% of its population covered for each outcome in every pre-policy year and have the required pre-policy state characteristics. A missing outcome in a post-policy year can therefore rule a state out.

**Pre-policy ranking.** The score for eligible states uses only pre-policy outcomes and context. It compares each year's change from 2006 for shipments and mortality (40% each) and average pre-policy unemployment, median household income, age 65+ share, and physician availability (20%). Average physician availability uses 2006–2008 because 2009 is missing for all states. Each feature is scaled by its standard deviation among eligible states. See the [full candidate ranking and adoption history](../outputs/florida_analysis/control_selection.csv).

Among eligible controls, only Missouri had no tracked adoption from 2006 through 2015. SPPD flags Delaware's PDMP access and mandate fields in 2012, its Good Samaritan law in 2013, and its naloxone access law in 2014. Pennsylvania adopted naloxone access and Good Samaritan laws in 2014, and Michigan adopted a naloxone access law in 2014. The policy screen covers five categories and can miss amendments, enforcement changes, and other policies. The [design record](treatment_control_design.md#annual-policy-history-and-the-cost-of-retaining-controls) documents the scope of Delaware's coded mandate and the policy sensitivity.

## How much confidence to place in the comparison

- **Shipments.** The gap between Florida and the controls was growing by about 0.041 grams per resident per year before the crackdown. Extending that linear pre-policy trend into the post-policy years yields −0.411 grams per resident. This check shows how strongly the estimate depends on the assumed path of the gap without the policy.
- **Deaths.** The pre-policy mortality gap was comparatively stable. Reported counts cover about 89–95% of Florida's population and 60–75% of Michigan's population over the study. Restricting to counties with observed counts in every year gives −6.17 deaths per 100,000. A sensitivity exercise allowing 0–9 deaths only for absent D1 counts with an upstream bound yields a conditional DiD range of −10.37 to −1.61. Explicitly missing counts, county-years absent from the source, and noncomparable geographies stay excluded. This range reflects the assumed missing-count limits on an expanded sample and does not quantify statistical uncertainty.
- **Timing and comparison states.** Counting 2010 as post yields −0.123 grams per resident and −5.35 deaths per 100,000. When 2011 is the only post-policy year, the mortality estimate is −2.95 per 100,000. The selected controls had no additional tracked adoptions by that year. Restricting to controls with no later tracked prescribing-policy adoptions gives −0.178 and −5.41. See [all checks](../outputs/florida_analysis/estimates.csv).
- **Uncertainty.** Figure bands show one descriptive standard error on each side of the annual rate, using a leave-one-county jackknife for Florida and variation across the three comparison states for their average. They describe annual rate variability under those calculations. A comparison with one treated state and three selected controls cannot use those bands to establish policy-effect significance.

## Appendix and reproduction

![Florida-only pre-post trends for shipments and overdose deaths](../outputs/florida_analysis/appendix_pre_post.png)

Run from the repository root using the checked-in analysis inputs.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/analyze_policy.py --output outputs/florida_analysis
```

The script also writes [annual rates and gaps relative to 2009](../outputs/florida_analysis/annual_trends.csv) and the [14-code shipment decomposition](../outputs/florida_analysis/drug_shipment_estimates.csv). The drug-specific estimates use the same county-year support as total shipments and sum to the total estimate. A missing drug record contributes zero recorded grams only within an eligible county-year with shipment data.

Use `--treated 53 --intervention 2012` and a separate output directory to reproduce the Washington baseline. The [shared design record](treatment_control_design.md) specifies both states' analysis windows, comparison sets, and eligibility rules.

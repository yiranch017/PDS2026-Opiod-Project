# Prescribing restrictions and overdose harm in Florida and Washington

Prepared for state health department policy directors advising on opioid prescribing restrictions

Ciera Simon, Yiran Chen, Haoye Xu, and Yihan Chen

IDS 720 Practical Data Science, December 4, 2026

## Executive summary

State health departments advising on prescribing restrictions need to establish whether reductions in legal opioid supply are accompanied by lower overdose mortality. A fall in shipments alone cannot establish that a restriction has reduced deaths. This report examines Florida's reforms beginning in 2010 and Washington's 2012 prescribing rules to assess what these experiences can support in recommendations to adopt or strengthen similar measures.

We compare changes in recorded legal opioid shipments and unintentional drug overdose mortality with changes in three comparison states for each intervention. The comparison helps distinguish state-specific changes from movements shared with other states. Florida's relative changes are negative for both outcomes: -0.184 base-weight grams per resident and -6.26 deaths per 100,000 residents of reporting counties. Washington's corresponding changes are -0.078 grams and -4.20 deaths, although its own average reported mortality rate rises slightly. Washington's shipment result reverses sign when its earlier trend is extended forward; its mortality result can also change direction under the missing-count assumptions examined.

**Recommendation:** use Florida's experience as evidence of a relative decline around a package of reforms, with substantial uncertainty about attribution and magnitude. Do not use either state's shipment decline by itself to claim that prescribing restrictions prevented overdose deaths. Before recommending expansion on mortality grounds, obtain drug-specific mortality evidence and assess reporting coverage, earlier trends, and concurrent policies.

## 1 The policy decision and the evidence it requires

The decision addressed here is whether a state health department can recommend adopting or strengthening opioid prescribing restrictions on the basis of evidence that they reduce overdose harm. Two questions must be distinguished: did recorded pharmaceutical supply decline, and did deaths decline relative to a credible comparison? Restricting distribution may reduce exposure to prescription opioids, while people already using them may face changes in the substances available to them. Alpert, Powell, and Pacula (2018), studying OxyContin reformulation, find that states more exposed to the product before reformulation subsequently experienced larger increases in heroin deaths. That evidence motivates examining mortality alongside supply. Our aggregate data cannot identify whether substitution occurred in either state.

The interventions also differ. Florida required pain-clinic registration in early 2010 and expanded enforcement; restrictions on physician dispensing and PDMP reporting followed in 2011 (Johnson et al., 2014). Our Florida comparison concerns this sequence of measures. Washington's chronic noncancer pain rules took effect on January 2, 2012 and addressed dosing, consultation, documentation, and monitoring (Washington State Department of Health, 2011). They followed an earlier dosing guideline introduced in 2007 (Franklin et al., 2012), so our pre-period does not represent an absence of opioid policy. We exclude each rollout year from the baseline to avoid combining implementation with full post-policy years. The annual data cannot identify an individual Florida measure's effect or the precise month when practices changed.

Previous Florida research links its PDMP and pill-mill laws to reductions in prescribing, especially among high-use patients and prescribers (Rutkow et al., 2015). Our contribution is a transparent comparison of both supply and mortality over a longer annual window, with explicit checks on comparison-state trends and missing deaths. The purpose is to establish which claims these data can sustain before those claims enter a policy recommendation.

## 2 What we measure and how we compare changes

### Legal opioid supply and reported overdose mortality

The analysis links DEA ARCOS distribution records, the course-provided Vital Statistics extract, and annual Census population estimates for 2006-2015. The underlying panel has 31,130 observations for 3,113 counties and county equivalents, excluding Alaska and territories. State policy histories come from the State Policy & Politics Database, version 1.3.1. Appendix A documents sample construction and selection.

**Shipments measure recorded legal distribution to community pharmacies and practitioners.** We sum base-weight grams across all 14 opioid drug codes in the public release, including oxycodone, hydrocodone, and pharmaceutical fentanyl, and divide by the population of included counties. The measure captures incoming sales within those channels. It does not count prescriptions filled, doses taken, or illicit fentanyl. Different drugs have different potencies; their summed grams are a distribution measure, not an equivalent clinical dose. Hospital, treatment-program, and other separately classified channels are outside the primary measure.

**Mortality measures unintentional drug overdose deaths across all substances.** The source's D1 category identifies intent, not the substance involved. We retain only reported counts on comparable geography in the main analysis. For each state and year, the rate is:

Reported unintentional overdose deaths in reporting counties / population of those same reporting counties, multiplied by 100,000.

If a county's count is missing, both its deaths and its population are excluded from that year's main rate. For example, 20 reported deaths among 100,000 residents imply a rate of 20. Adding 50,000 residents from a county with an unknown count would incorrectly lower the calculated rate to 13.3. We do not make that denominator change. Because the reporting counties can change across years, these are rates for the represented population, not necessarily the whole state. Section 4 and Appendix B explain how we assess the consequences of missing records.

### Why a comparison is needed

A before-and-after decline can reflect changes beyond state legislation. Nationally, prescribed opioid volume fell from 782 to 640 morphine milligram equivalents per resident between 2010 and 2015 (Guy et al., 2017). Changes in prescribing guidance and clinicians' awareness could therefore produce a decline even in a state without the focal restriction. Economic conditions may also change overdose risk: Hollingsworth, Ruhm, and Simon (2017) associate a one-percentage-point increase in county unemployment with a 3.6% increase in opioid mortality. A simple pre-post comparison cannot separate such changes from the state intervention.

Difference-in-differences subtracts the comparison states' average change from the focal state's change. It accounts for a shared movement to the extent that both groups would have experienced the same change without the intervention. It also removes a stable difference in their outcome levels. Its central assumption is that their untreated trends would have been parallel; it does not remove a state-specific change in illicit drug supply, a different economic recovery, or a concurrent policy affecting one group differently (Wing, Simon, and Bello-Gomez, 2018). We examine those concerns through pre-policy paths, policy histories, and alternative comparisons.

| Study | Pre-policy years | Rollout year excluded | Post-policy years | Comparison states |
| --- | --- | --- | --- | --- |
| Florida | 2006-2009 | 2010 | 2011-2015 | Delaware, Pennsylvania, Michigan |
| Washington | 2006-2011 | 2012 | 2013-2015 | South Carolina, Maine, Utah |

Table 1. Analysis windows and comparison groups. Florida has five full post-policy years and Washington has three; Appendix C also compares equal-length windows.

County populations weight each annual state rate. Each comparison state receives one-third of the comparison-group weight, and each year receives equal weight within its pre-policy or post-policy period. The reported estimates compare period means. Separate linear regressions summarise the annual paths in Figures 1 and 2; their fitted lines do not replace the period-mean estimator.

### Why these comparison states

We prioritise similarity in the outcomes whose changes we seek to compare. After excluding candidates with inadequate data or policy changes near the focal rollout, we rank states by shipment changes from their 2006 level (40% of the score), mortality changes from their 2006 level (40%), and pre-policy economic, demographic, and clinical context (20%). The three lowest scores determine each comparison group. This rule selects the states listed in Table 1 from 15 eligible candidates for Florida and nine for Washington. Three controls meet the course requirement while limiting the addition of progressively less similar states.

The background measures have specific purposes. Unemployment and income describe economic conditions that may affect exposure to overdose risk; age composition describes differences in prescription use; physician availability approximates clinical access and opportunities for prescribing. The supporting research and limitations of each proxy are set out in Appendix A. These factors receive less weight than the observed outcome trajectories. The literature motivates considering them; it does not validate these six states or establish the numerical scoring weights.

The selected states remain imperfect comparisons. Florida's shipment gap rises against all three controls before 2010. Its nearly flat pooled mortality gap combines a falling gap against Delaware with rising gaps against Pennsylvania and Michigan. For Washington, Utah has the smallest shipment gap slope but the largest mortality divergence of its three controls. Figures A1 and A2 show these differences. We use the selected groups to estimate and test relative changes, while treating the observed divergence as a restriction on causal interpretation.

## 3 Changes in legal supply and overdose mortality

| State and outcome | Change in focal state | Change in comparison average | Relative change or DiD |
| --- | ---: | ---: | ---: |
| Florida shipments, grams per resident | -0.060 | +0.123 | -0.184 |
| Washington shipments, grams per resident | -0.044 | +0.033 | -0.078 |
| Florida mortality, deaths per 100,000 reporting-county residents | -1.34 | +4.92 | -6.26 |
| Washington mortality, deaths per 100,000 reporting-county residents | +0.13 | +4.33 | -4.20 |

Table 2. Observed changes between the periods in Table 1, rounded after calculation. A negative DiD indicates a lower change relative to the comparison average. It does not establish that the focal state's own rate fell or that the policy caused the relative difference. Shipment denominators are populations of included counties; mortality denominators are populations of counties reporting the relevant death count.

![Legal opioid supply in Florida and Washington with fitted pre-policy and post-policy lines](../../outputs/report_revision/shipments_trends.png)

Figure 1. Recorded legal opioid supply fell after both rollout periods, while Washington's gap was already narrowing beforehand. Dots and squares are annual population-weighted state rates and equal-weight comparison-state averages. Lines are separate ordinary least-squares fits before and after each rollout. Open markers identify the excluded rollout year. No line represents a confidence interval or an estimate of the untreated counterfactual.

Florida's shipment rate falls from 0.598 to 0.538 grams per resident between the period means, while its comparison average rises from 0.477 to 0.600. The DiD is -0.184 grams per resident. Florida's rate peaks in the 2010 rollout year and is below its comparison average by 2012. Oxycodone accounts for approximately 73% of the net relative difference by base weight. That decomposition identifies the drug contributing most to the distribution pattern; it does not allocate overdose risk across drugs.

Washington's shipment rate falls from 0.473 to 0.429 grams per resident, against an increase from 0.467 to 0.501 in its comparison group. The DiD is -0.078. However, Washington's gap had already been narrowing before 2012. The main question is therefore whether the later difference represents an additional change beyond the path already in progress.

![Unintentional overdose mortality in Florida and Washington with fitted pre-policy and post-policy lines](../../outputs/report_revision/mortality_trends.png)

Figure 2. Florida's reported mortality fell and then rebounded; Washington's post-policy rate rose while its comparison average rose faster. Rates describe deaths per 100,000 residents of reporting counties. The observation and fitting conventions match Figure 1. The annual dots reveal Florida's rebound, which a single fitted post-policy line cannot fully represent. Changing county coverage can also change the represented population.

Florida's mean reported mortality falls from 13.19 to 11.85 deaths per 100,000, while its comparison average rises from 10.99 to 15.91. The DiD is -6.26. Within Florida, the annual rate declines through 2013 and then rises to 13.9 in 2015, close to its 2009 value of 14.1. The comparison average rises from about 12.0 to 19.9 between those same endpoint years. The period-average improvement therefore coexists with a late increase within Florida.

Washington's mean reported mortality rises from 11.83 to 11.96 deaths per 100,000. Its comparison average rises more, from 10.14 to 14.47, producing a DiD of -4.20. Describing this finding as a fall in Washington's deaths would be incorrect: it is a smaller increase relative to the comparison group. The distinction matters when advising whether the rules should be credited with reducing overdose harm.

## 4 What limits confidence in the comparison

### Earlier trends and later policies

Before implementation, Florida's shipment gap rises by 0.041 grams per resident annually and Washington's falls by 0.017. If those fitted pre-policy gap trends are extended into the post-policy years, the relative shipment estimates become -0.411 and +0.014, respectively. Extrapolation is an alternative assumption about what would have happened without the intervention. Washington's change in sign demonstrates how strongly the conclusion depends on that assumption.

Washington's mortality gap is also already falling, by about 0.476 deaths per 100,000 annually before 2012. Trend extrapolation changes its mortality estimate from -4.20 to -1.58; Florida's changes from -6.26 to -6.10. Similar movements in entirely pre-policy placebo windows further weaken a claim that all later divergence began with the rules. These checks diagnose the comparison's limitations; they do not establish a preferred causal estimate.

All six baseline comparison states acquire a naloxone access indicator during their respective follow-up periods, and Delaware also acquires PDMP access. These recorded changes could affect mortality or prescribing independently of the focal reforms. Using Arizona, Missouri, and New Mexico, which have no new adoption during follow-up across the five tracked policy categories, reduces the mortality contrasts to -4.18 for Florida and -2.32 for Washington. Their pre-policy outcome fit is worse in both studies. The trade-off between earlier similarity and later policy stability prevents either set from providing an unambiguous counterfactual.

### Missing mortality counts

Excluding a county with an unknown count avoids treating missing deaths as zero, but it changes who is represented. In the post-policy years, reporting counties cover 92.7-95.5% of Florida's population and 69.9-75.3% of Michigan's; Washington's coverage is 87.7-90.3%, compared with 65.3-69.5% in Maine. Michigan and Maine still each contribute one-third of their respective comparison averages. Their rates consequently represent less of their states' populations than the focal-state rates do.

We use two explicit checks. First, we retain only counties with a usable mortality count in all ten years, holding county membership fixed. The mortality DiD is then -6.17 for Florida and -4.72 for Washington. This reduces concern about changing membership among observed counties, while leaving persistently unreported counties unrepresented.

Second, we assess selected missing counts under a stated range of possible values. When a comparable county-year has other mortality records but no unintentional-overdose row, we allow its unknown count to lie between zero and nine. This is a conditional assumption motivated by small-count suppression; the export cannot establish that every absent row was suppressed. Counts explicitly marked missing, county-years with no source records, and incompatible geographies receive no assigned value. Appendix B explains the construction and its exclusions.

Allowing those selected counts to vary yields a relative mortality range of -10.37 to -1.61 for Florida and -13.56 to +6.38 for Washington. Under that assumption, Florida's relative change stays negative, while Washington can have either a lower or a higher change than its controls. The endpoints use the same expanded county sample, which differs from the reported-count baseline. They have no confidence level and do not account for bias from different trends, concurrent policies, or excluded records.

### Shipment measurement and statistical uncertainty

Removing county-years flagged for unusually large shipment totals or a dominant transaction changes Florida's shipment DiD from -0.184 to -0.072 grams per resident; Washington's changes from -0.078 to -0.064. Flagged records may be genuine sales, so the exclusion measures their influence. Florida's direction is stable in this check, but its magnitude is sensitive to those observations.

Each study has one treated state and three selected comparison states. The many county observations do not create many independent state policy interventions. Adoption was also a response to existing problems, not random assignment; Florida's 2010 shipment peak makes the distinction especially consequential. Cross-state purchases or diversion could transmit changes beyond the focal state, a possibility these aggregate records cannot test. We therefore report descriptive contrasts and sensitivity results without policy-effect significance claims or estimates of deaths prevented. Appendix C explains each specification, its result, and the assumption it changes.

## 5 Implications for a policy recommendation

**Evaluate distribution and mortality as separate claims.** A recommendation to adopt or strengthen prescribing restrictions should distinguish a predicted reduction in recorded legal supply from evidence of reduced overdose deaths. Florida's relative decline across the examined specifications is consistent with an improvement around a package of reforms. The analysis cannot attribute that improvement to an individual measure, isolate the full package from concurrent changes, or establish that the same result would occur in another state. Washington provides especially weak grounds for a mortality-benefit claim because its earlier trends and missing-count assumptions materially affect the comparison.

**Specify the evidence needed before making the stronger claim.** For Florida, an evaluation team should examine which counties and substances account for the 2014-2015 increase, using matched annual population coverage, and verify the high-volume shipment records influencing the estimated supply decline. For Washington, the priority is to obtain more complete county death counts and drug-specific mortality, then reassess the 2012 comparison against controls with defensible earlier mortality trajectories and documented concurrent policies. These tasks address the particular ambiguities identified here; neither requires assuming that a shipment decline itself demonstrates reduced harm.

**Keep the recommendation within the evidence.** The findings support reporting a relative decline around Florida's reforms and a more assumption-sensitive comparison in Washington. They do not establish that prescribing restrictions alone are sufficient to reduce overdose mortality, nor that the Washington rules failed. The data end in 2015 and do not establish effects under current drug-market conditions. We also do not measure access to pain care, so this is not a complete assessment of the policies' benefits and harms. Departmental advice on expansion should combine these results with drug-specific evaluations and evidence on design and implementation. The unresolved question is the mortality change attributable to the restrictions, not whether recorded pharmaceutical distribution fell.

## References

Alpert, A., Powell, D., & Pacula, R. L. (2018). Supply-side drug policy in the presence of substitutes: Evidence from the introduction of abuse-deterrent opioids. *American Economic Journal: Economic Policy, 10*(4), 1-35. https://doi.org/10.1257/pol.20170082

Centers for Disease Control and Prevention. (n.d.). *Underlying cause of death, 1999-2020: Data documentation*. https://wonder.cdc.gov/wonder/help/ucd.html

Frenk, S. M., Porter, K. S., & Paulozzi, L. J. (2015). Prescription opioid analgesic use among adults: United States, 1999-2012. *NCHS Data Brief*, 189. https://www.cdc.gov/nchs/products/databriefs/db189.htm

Franklin, G. M., Mai, J., Turner, J., Sullivan, M., Wickizer, T., & Fulton-Kehoe, D. (2012). Bending the prescription opioid dosing and mortality curves: Impact of the Washington State opioid dosing guideline. *American Journal of Industrial Medicine, 55*(4), 325-331. https://doi.org/10.1002/ajim.21998

Guy, G. P., Jr., Zhang, K., Bohm, M. K., Losby, J., Lewis, B., Young, R., Murphy, L. B., & Dowell, D. (2017). Vital signs: Changes in opioid prescribing in the United States, 2006-2015. *Morbidity and Mortality Weekly Report, 66*(26), 697-704. https://doi.org/10.15585/mmwr.mm6626a4

Hollingsworth, A., Ruhm, C. J., & Simon, K. (2017). Macroeconomic conditions and opioid abuse. *Journal of Health Economics, 56*, 222-233. https://doi.org/10.1016/j.jhealeco.2017.07.009

Johnson, H., Paulozzi, L. J., Porucznik, C. J., Mack, K. A., & Herter, B. (2014). Decline in drug overdose deaths after state policy changes: Florida, 2010-2012. *Morbidity and Mortality Weekly Report, 63*(26), 569-574. https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6326a3.htm

Ruhm, C. J. (2019). Drivers of the fatal drug epidemic. *Journal of Health Economics, 64*, 25-42. https://doi.org/10.1016/j.jhealeco.2019.01.001

Rutkow, L., Chang, H.-Y., Daubresse, M., Webster, D. W., Stuart, E. A., & Alexander, G. C. (2015). Effect of Florida's prescription drug monitoring program and pill mill laws on opioid prescribing and use. *JAMA Internal Medicine, 175*(10), 1642-1649. https://doi.org/10.1001/jamainternmed.2015.3931

Washington State Department of Health. (2011). *WSR 11-12-025: Chronic noncancer pain management rules*, effective January 2, 2012. https://lawfilesext.leg.wa.gov/law/wsr/2011/12/11-12-025.htm

Wing, C., Simon, K., & Bello-Gomez, R. A. (2018). Designing difference in difference studies: Best practices for public health policy research. *Annual Review of Public Health, 39*, 453-469. https://doi.org/10.1146/annurev-publhealth-040617-013507

### Data documentation

The Washington Post. (n.d.). *ARCOS data and documentation*. https://github.com/wpinvestigative/arcos

U.S. Census Bureau. (n.d.). *County population estimates: Intercensal 2000-2010 and Vintage 2019*. https://www.census.gov/programs-surveys/popest.html

State Policy & Politics Database. (n.d.). *SPPD version 1.3.1 replication data*. https://github.com/SPPDindex/SPPD-State-Policy-Index

U.S. Bureau of Labor Statistics. (n.d.). *Local Area Unemployment Statistics*. https://www.bls.gov/lau/

U.S. Census Bureau. (n.d.). *Small Area Income and Poverty Estimates*. https://www.census.gov/programs-surveys/saipe.html

Health Resources and Services Administration. (n.d.). *Area Health Resources Files*. https://data.hrsa.gov/topics/health-workforce/ahrf

Course mortality extract. (n.d.). *US_VitalStatistics.zip* [County-level mortality records supplied for IDS 720].

## Appendix A Comparison-state selection and its evidentiary limits

### A1 Eligibility and ranking

Both studies exclude Florida, Washington, Alaska, and DC from the comparison pool. Candidates must have known adoption indicators for PDMP access, PDMP mandates, pain-clinic laws, naloxone access, and Good Samaritan laws in the rollout year and the adjacent years. Any new adoption in that window, or an active pain-clinic law in the rollout year, excludes the state. These windows are 2009-2011 for Florida and 2011-2013 for Washington. The screen reduces directly overlapping recorded interventions; it does not establish the absence of every relevant policy or implementation change.

Each candidate must have usable annual rates for both outcomes in every year from 2006 to 2015, at least half of its population represented for each outcome in every pre-policy year, and complete values for the selected pre-policy context measures. Full-period availability is an eligibility rule using post-policy reporting information; the ranking itself uses only pre-policy outcome values and context. These rules leave 15 candidates for Florida and nine for Washington. The 50% floor is a pragmatic coverage screen, not a claim that the reporting counties are representative of their state.

For each outcome, we calculate a state's annual changes from its 2006 level, subtract the corresponding treated-state changes, scale each year's difference by its standard deviation among eligible states, and take the root mean square. Context distance applies the same standardisation to four pre-policy averages. The final score assigns 40% to each outcome distance and 20% to context distance. The three lowest scores are chosen, with alphabetical tie-breaking. Giving each outcome equal weight reflects the two research questions; reserving most of the score for outcomes prioritises observed trajectories. The weights are a transparent discretionary rule, not estimated probabilities or a literature-validated optimum. Selection was exploratory and was not preregistered.

### A2 Why the context measures are considered

**Unemployment and household income.** Economic conditions may affect the populations exposed to overdose risk and their capacity to respond to a shared recession or recovery. The unemployment association reported by Hollingsworth et al. (2017) motivates considering economic exposure. However, Ruhm (2019) finds that economic changes explain less than one-tenth of the growth in drug mortality in preferred specifications. We therefore use unemployment and income as secondary context proxies, without claiming that they account for the epidemic or establish common trends. Income is the nominal state household median; these averages do not directly match each state's response to the Great Recession.

**Population aged 65 and over.** Frenk, Porter, and Paulozzi (2015) report prescription opioid use of 7.9% among adults aged 60 and over, compared with 4.7% at ages 20-39 during 2007-2012. Age structure may therefore affect the mix of prescription use to which a restriction applies. Our 65-and-over share is a coarse proxy, with a different cutoff from that study. It does not capture the full age distribution or establish the age profile of overdose deaths.

**Physician availability.** Guy et al. (2017) associate greater physician and dentist density with higher county prescribing after adjustment. This motivates considering differences in access to prescribing. Our HRSA measure covers active non-federal M.D.s per 10,000 residents, including specialties beyond primary care. It measures neither opioid prescribers specifically nor prescribing intensity. It is therefore an imperfect access proxy. Missing 2009 observations are not imputed: Florida's physician averages use 2006-2008; Washington's use those years plus 2010-2011. The same observed years are used across candidates within each study.

These studies motivate the proposed mechanisms and variables. Most evidence concerns prescribing levels or economic associations, not proof that matched state averages predict parallel future changes. Pain burden, insurance, treatment availability, urbanisation, prescriber practices, and illicit supply remain incompletely represented. Actual pre-policy outcome fit is consequently the primary diagnostic.

| Study and state | Unemployment, % | Household income, dollars | Population 65+, % | Active M.D.s per 10,000 |
| --- | ---: | ---: | ---: | ---: |
| Florida, treated | 5.95 | 46,464 | 16.82 | 23.58 |
| Delaware | 5.00 | 56,267 | 13.84 | 24.16 |
| Pennsylvania | 5.68 | 48,755 | 15.24 | 29.48 |
| Michigan | 8.93 | 47,245 | 13.10 | 24.69 |
| Washington, treated | 7.22 | 55,859 | 12.01 | 25.93 |
| South Carolina | 8.53 | 42,764 | 13.35 | 22.13 |
| Maine | 6.55 | 45,579 | 15.46 | 26.72 |
| Utah | 5.30 | 54,856 | 8.91 | 20.97 |

Table A1. Pre-policy context averages used in selection. Unemployment, income, and age use 2006-2009 for Florida's study and 2006-2011 for Washington's. Physician years differ as stated above. The differences show why the selected states should not be described as demographically interchangeable. Sources: BLS LAUS, Census SAIPE and Population Estimates, and HRSA AHRF; exact values are exported in comparison_context.csv.

### A3 Observed outcome comparability

| Study and comparison | Shipment gap slope, grams per resident per year | Mortality gap slope, deaths per 100,000 per year |
| --- | ---: | ---: |
| Florida vs pooled controls | +0.0414 | -0.028 |
| Florida vs Delaware | +0.0112 | -0.767 |
| Florida vs Pennsylvania | +0.0567 | +0.329 |
| Florida vs Michigan | +0.0564 | +0.352 |
| Washington vs pooled controls | -0.0167 | -0.476 |
| Washington vs South Carolina | -0.0236 | -0.405 |
| Washington vs Maine | -0.0199 | +0.469 |
| Washington vs Utah | -0.0066 | -1.492 |

Table A2. Linear slopes of the treated-minus-comparison gap over each full pre-policy period. Mortality denominators include reporting counties only. A slope near zero describes little fitted linear divergence; the full annual path can still fluctuate. Different outcome units should not be compared numerically.

![Pre-policy shipment gaps for each selected control and the pooled comparison](../../outputs/report_revision/shipments_pretrends.png)

Figure A1. Washington's shipment gap is most stable against Utah; Florida's rises against every selected control. Each series is the treated-minus-comparison gap after subtracting its 2006 value. A flat series indicates the same observed change since 2006. These paths use only pre-policy observations and are not fitted policy effects.

![Pre-policy mortality gaps for each selected control and the pooled comparison](../../outputs/report_revision/mortality_pretrends.png)

Figure A2. Pooling hides opposing mortality paths in Florida and substantial divergence against Utah in Washington. Rates use reporting-county populations; series are centred on their own 2006 gaps. The figures diagnose comparability, without proving parallel untreated trends after adoption.

Delaware has Florida's closest individual shipment path by the trajectory measure, while Pennsylvania's mortality path is closer than Delaware's or Michigan's. Michigan is third under the combined score, with a rising mortality gap partially offsetting Delaware's falling gap. Its higher unemployment also shows that the ranking balances competing dimensions. In Washington, South Carolina has a smaller absolute mortality slope than Maine or Utah, while Utah has the closest shipment trajectory. Maine has a positive mortality gap slope, partly offsetting negative slopes against the other controls. The common comparison set preserves the same state contrast across the two research questions, at a cost in outcome-specific fit.

Adding log pre-policy population to context leaves both baseline sets unchanged. Increasing the context weight to 50%, while including log population and assigning 25% to each outcome, replaces Michigan with Arizona for Florida and Maine with Missouri for Washington. These checks alter the selection rule; they do not select controls according to the desired post-policy result. The joint change in context features and weights means the latter is not a pure test of the weights alone.

### A4 Later policy histories

| Comparison state | New recorded policy indicators during the relevant follow-up |
| --- | --- |
| Delaware, Florida study | PDMP access and coded mandate, 2012; Good Samaritan, 2013; naloxone, 2014 |
| Pennsylvania, Florida study | Naloxone and Good Samaritan, 2014 |
| Michigan, Florida study | Naloxone, 2014 |
| South Carolina, Washington study | Naloxone, 2015 |
| Maine, Washington study | Naloxone, 2014 |
| Utah, Washington study | Naloxone and Good Samaritan, 2014 |

Table A3. SPPD version 1.3.1 adoption flags in the baseline follow-up periods. Delaware's mandate is retained as the source-coded indicator; it should not be read as a universal initial-prescription query requirement. Annual adoption flags do not measure enforcement, amendments within active categories, or every opioid-related policy. The versioned history is documented in the treatment and control design record.

Excluding later adoption across all five categories selects Arizona, New Mexico, and Missouri for Florida, and the same three states in a different order for Washington. Their root mean square departure from the 2006 pooled gap is larger for both outcomes: for Florida, shipment departure rises from 0.0664 to 0.1010 grams and mortality departure from 0.269 to 1.446 deaths per 100,000; Washington's corresponding values rise from 0.0410 to 0.0703 and from 1.330 to 1.704. This metric measures the annual path, not just its fitted slope. The cleaner recorded adoption history comes with worse earlier fit.

## Appendix B Missing mortality records and the denominator

### B1 Main-analysis rule

For each state-year, we add reported unintentional-overdose deaths across comparable counties and divide by the population of those same counties. We retain county-level missingness categories through the merge with the Census population universe. Nationally, the panel has 6,291 comparable county-years with reported counts and 344 county-years with no mortality source record. These are different forms of missingness and are not treated as zeros.

| Source situation | Main analysis | Conditional 0-9 exercise |
| --- | --- | --- |
| Reported unintentional-overdose count on comparable geography | Include reported deaths and county population | Include the same observed count and population |
| Cause row absent, but the comparable county-year has other mortality records | Exclude deaths and population | Include population; allow the unknown count to be 0-9 under the stated assumption |
| Count explicitly marked missing | Exclude deaths and population | Remain excluded |
| No mortality records for the county-year | Exclude deaths and population | Remain excluded |
| County boundaries not comparable | Exclude deaths and population | Remain excluded |

Table B1. Treatment of each missingness category. The D1 source label refers throughout to unintentional drug overdose across all substances.

CDC WONDER suppresses small death counts, which motivates examining a 0-9 range (CDC, n.d.). The course export does not distinguish zero counts from suppressed small counts among absent cause rows. We therefore state the range as an assumption for selected absences, not a verified description of every missing record. A mechanism producing larger missing counts would fall outside this exercise.

### B2 Population representation and the fixed-county check

| Study and state | Reported population share before rollout | Reported population share after rollout | Fixed-county population share after rollout |
| --- | --- | --- | --- |
| Florida | 89.4-93.4% | 92.7-95.5% | 86.8-86.9% |
| Delaware | 78.8-100.0% | 100.0% | 58.8-59.7% |
| Pennsylvania | 80.6-84.3% | 85.8-94.4% | 75.3-75.5% |
| Michigan | 60.4-75.2% | 69.9-75.3% | 60.3-60.6% |
| Washington | 87.4-89.7% | 87.7-90.3% | 84.8-85.0% |
| South Carolina | 63.6-73.3% | 73.7-78.6% | 64.5-65.1% |
| Maine | 55.7-70.4% | 65.3-69.5% | 36.5-36.9% |
| Utah | 56.0-82.1% | 80.7-86.8% | 56.2-56.3% |

Table B2. Minimum and maximum annual shares of the Census state population represented. Each state's coverage is calculated before averaging the three control-state rates. The fixed-county check retains only counties with usable D1 counts in all ten years, including the rollout year. It keeps membership fixed while allowing annual population to change. It does not recover deaths in omitted counties or establish representativeness.

### B3 Conditional endpoints

The DiD increases with treated-post and control-pre deaths, and decreases with treated-pre and control-post deaths. To obtain the lowest conditional DiD, assign 0 to eligible unknown counts in treated-post and control-pre cells and 9 in treated-pre and control-post cells. Reverse those assignments for the highest DiD. Simply assigning every missing count 0 in one run and 9 in another would not find these endpoints. Observed counts remain unchanged, denominators and included county-years are identical across endpoints, and the rollout year has no weight in the contrast.

Across all ten years, the Florida study's conditional sample contains 900 reported county-years plus 1,300 otherwise observed county-years with absent D1 rows. The Washington study contains 401 reported plus 889 such absent-D1 county-years. Ten Utah county-years have no mortality source record and remain excluded; no other county-years in these eight states are excluded from the conditional sample. These counts include rollout years, which are retained in coverage summaries but excluded from estimation.

| Mortality comparison, deaths per 100,000 | Florida | Washington |
| --- | ---: | ---: |
| Main reported-count DiD | -6.26 | -4.20 |
| Same reporting counties in all ten years | -6.17 | -4.72 |
| Lowest DiD under selected 0-9 assumptions | -10.37 | -13.56 |
| Highest DiD under selected 0-9 assumptions | -1.61 | +6.38 |

Table B3. Missing-data checks with different population definitions. The conditional endpoints do not estimate a probability or confidence level. They vary unknown counts on an expanded sample while holding the comparison design fixed. They are not bounds on the causal policy effect. The independent mortality audit recalculates state rates from summed counts and matching populations and reproduces all four contrasts.

## Appendix C What each sensitivity check changes

Each check below addresses a particular concern. Unless specified otherwise, it retains the baseline comparison states and the periods in Table 1. S denotes base-weight grams per resident; M denotes unintentional overdose deaths per 100,000 reporting-county residents, except that conditional bounds use the expanded populations described in Appendix B. Negative values indicate relative declines. The detailed machine-readable tables identify every state, year, and specification.

### C1 Earlier trends and choice of comparison states

| Check | Florida S | Washington S | Florida M | Washington M |
| --- | ---: | ---: | ---: | ---: |
| Main period-mean contrast | -0.184 | -0.078 | -6.26 | -4.20 |
| Extend the fitted pre-policy gap into follow-up | -0.411 | +0.014 | -6.10 | -1.58 |
| Omit each baseline control in turn, minimum to maximum | -0.186 to -0.182 | -0.107 to -0.049 | -6.85 to -5.77 | -5.65 to -3.09 |
| Add log population to the context features | -0.184 | -0.078 | -6.26 | -4.20 |
| Give expanded context 50% of the ranking score | -0.178 | -0.115 | -5.87 | -3.85 |
| Exclude new prescribing-policy adoptions during follow-up | -0.178 | -0.078 | -5.41 | -4.20 |
| Exclude new adoptions in all five tracked categories | -0.160 | -0.095 | -4.18 | -2.32 |

Table C1. Sensitivity to the untreated path and the comparison group.

**Trend extrapolation** fits a line to the pre-policy treated-minus-control gap and subtracts its predicted post-policy gap from the observed gap, averaging over follow-up. It assumes the prior divergence would have continued. It provides a contrast to a constant-gap counterfactual, not an independently identified correction. **Control omission** estimates three separate two-control comparisons to show the influence of each selected state; it is a diagnostic, not a replacement for the three-control baseline. **Adding log population** tests whether state size changes the ranking. **Expanded context at 50%** changes both the context features and their weight, as explained in Appendix A. **No new prescribing adoption** excludes later PDMP access, mandate, or pain-clinic adoptions; its Florida controls are Pennsylvania, Michigan, and Arizona, while Washington's remain South Carolina, Maine, and Utah. **No new adoption in five categories** also excludes naloxone and Good Samaritan adoptions and yields the Arizona-Missouri-New Mexico set. Active earlier policies can remain in force in both alternatives.

### C2 Choice of years and placebo timing

| Window or timing check | Florida S | Washington S | Florida M | Washington M |
| --- | ---: | ---: | ---: | ---: |
| First full post-policy year only | -0.021 | -0.077 | -2.95 | -1.86 |
| First three full post-policy years | -0.144 | -0.078 | -4.91 | -4.20 |
| Last three pre-policy years and all full post-policy years | -0.198 | -0.051 | -6.32 | -3.32 |
| Last three pre-policy and first three full post-policy years | -0.159 | -0.051 | -4.97 | -3.32 |
| Include the rollout year in the post-policy period | -0.123 | -0.079 | -5.35 | -3.61 |
| Latest four-year placebo entirely before rollout | +0.081 | -0.056 | -0.17 | -1.15 |
| Actual two-year pre/post benchmark for the placebo | -0.144 | -0.038 | -3.74 | -2.07 |

Table C2. Sensitivity to period length and timing. The first five rows use ordinary period-mean comparisons. The last two rows use adjacent two-year averages as explained below.

The **first-year** check uses 2011 for Florida and 2013 for Washington, retaining the full baseline pre-period. The **first-three-year** check uses 2011-2013 and 2013-2015. The **shorter-pre** check uses 2007-2009 for Florida and 2009-2011 for Washington, keeping each study's complete follow-up. The **balanced** check uses those same three-year pre-periods and each first three full post-policy years. These changes separate dependence on the pre-policy reference from unequal lengths of follow-up. Including 2010 or 2012 tests the treatment of the rollout year.

The latest **placebo** compares 2006-2007 with 2008-2009 for Florida, and 2008-2009 with 2010-2011 for Washington. All are before the actual rollout. The **real benchmark** compares 2008-2009 with 2011-2012 for Florida and 2010-2011 with 2013-2014 for Washington, excluding the rollout. Matching the two-year period lengths avoids comparing differently sized windows. Other overlapping Washington placebo windows are retained in placebo_estimates.csv; one yields a mortality contrast of -2.00, close to the real -2.07. These are timing diagnostics using observations also involved in selecting the controls, without an independent reference distribution or placebo p-value.

### C3 Data quality and sample definition

| Sample check | Florida S | Washington S | Florida M | Washington M |
| --- | ---: | ---: | ---: | ---: |
| Counties usable for the outcome in every year | -0.183 | -0.078 | -6.17 | -4.72 |
| Exclude flagged shipment county-years | -0.072 | -0.064 | Not applicable | Not applicable |
| Conditional low mortality endpoint | Not applicable | Not applicable | -10.37 | -13.56 |
| Conditional high mortality endpoint | Not applicable | Not applicable | -1.61 | +6.38 |

Table C3. Sensitivity to changing membership, extreme shipment records, and selected missing death counts.

The **fixed-county** sample is defined separately for each outcome and requires an eligible observation in all ten years. **Flagged shipments** include county-years containing a drug total in the highest 1% within its drug-year, or a total for which one transaction accounts for at least half of the weight across ten or more transactions. Excluding the affected county-year removes its shipment weight and population. The flags screen unusual observations; they do not verify an error. The **conditional mortality endpoints** follow Appendix B and cannot be compared as if they were confidence limits around the reported-count estimate.

## Appendix D State-only comparisons and fitted models

![Florida state-only pre-policy and post-policy fitted trends](../../outputs/report_revision/florida_pre_post.png)

Figure D1. Florida's shipment mean falls by 0.060 grams per resident and its reported mortality mean by 1.34 deaths per 100,000 between the baseline periods. The annual mortality points also show the late rebound. These within-state changes do not subtract changes elsewhere. Lines fit each period separately, and open markers identify 2010, which is excluded from fitting and period means.

![Washington state-only pre-policy and post-policy fitted trends](../../outputs/report_revision/washington_pre_post.png)

Figure D2. Washington's shipment mean falls by 0.044 grams per resident while its reported mortality mean rises by 0.13 deaths per 100,000. These changes explain why a negative relative mortality estimate can coexist with a higher within-state mean. The 2012 rollout is excluded from fitted periods and means.

For each outcome, we fit ordinary least squares separately to each focal-state series and its pooled comparison series before and after rollout: annual rate equals an intercept plus a coefficient on calendar year centred at rollout. Each annual observation receives equal weight. There are 16 fitted lines across two studies, two outcomes, two series, and two periods. The two periods have independent intercepts and slopes, with no continuity restriction or rollout-year observation. Coefficients, fitted-period endpoints, and observation counts are exported in fitted_lines.csv. This is a descriptive segmented linear model of state rates; it supplies the regression fits in the figures and does not furnish an additional policy-effect significance test.

The period-mean DiD uses equal year weights within each of the four treated/control by pre/post cells. Equivalently, it is the interaction coefficient in a saturated two-group, two-period regression on those cell means. The identifying assumption concerns equal absolute changes in the stated rate units; proportional or log-scale counterfactuals are not evaluated. A regression on unweighted county observations would change the weighting and the estimand. We do not interpret the large county count as independent treatment replication, and the analysis does not provide a state-clustered confidence interval with one treated state and three selected controls.

## Appendix E Reproducibility

The report uses the shared county-year policy panel, annual policy table, and state context table. The asset command recomputes the baseline contrasts, the full robustness matrix, control diagnostics, conditional mortality audit, and figures from these prepared inputs. It checks the main estimates against the versioned reference results. All reported comparisons retain the existing outcome definitions and control-selection rule.

Run `python src/make_report_assets.py` from the repository root, followed by `python src/build_report.py`. The latter produces an editable Word file from this Markdown document using python-docx. Install the optional Word-building dependency from requirements-report.txt. Open the Word file to edit it or export it as PDF. Run `python -m unittest discover -s tests -v` for the project checks, including a regression test that an extreme rollout-year value cannot affect either fitted period. The report assets are in outputs/report_revision; source files, cleaning decisions, hashes, and the original-data replay instructions are documented in the repository.

# Parallel-trends diagnostics for Florida and Washington

Florida's recorded opioid shipments diverged more from its comparison states before the policy than Washington's did. For unintentional drug overdose mortality, Florida's pooled comparison tracked the treated trend more closely than Washington's, but individual Florida controls moved in opposing directions. Both findings qualify how state surveillance teams should read the post-policy estimates.

## Four comparisons on the baseline samples

The diagnostics use the same 2006–2015 county panel, outcome-specific eligibility, population-weighted state rates, and three equally weighted comparison states as the baseline DiD. Florida's pre-policy period is 2006–2009 and Washington's is 2006–2011. The transition years are excluded from the baseline estimates. [Cross-state design and policy audit](cross_state_analysis.md)

![Pre-policy treated and pooled control outcome rates for both states](../outputs/cross_state_analysis/pretrend_comparison.png)

The rate plots show one descriptive standard error on either side of each annual rate. The treated-state band uses a leave-one-county jackknife, and the pooled-control band uses the standard error across the three control rates. These bands summarize variability in the rates.

For each outcome and state, subtract the pooled control rate from the treated rate and regress that gap on an intercept and year using only pre-policy observations. The slope describes systematic movement in the gap. Detrended RMSE is the square root of the mean squared residual across those same observations. A small RMSE means the linear fit follows the observed gap closely. Even a straight gap can be rising or falling. The generated CSV also reports slopes and RMSE for the final four pre-policy years of both states for a comparison over equal-length windows.

| Study and outcome | Pre-policy slope per year | Detrended RMSE | Standard DiD | Pretrend-extrapolated DiD |
| --- | ---: | ---: | ---: | ---: |
| Florida shipments, grams per resident | +0.0414 | 0.0202 | −0.184 | −0.411 |
| Washington shipments, grams per resident | −0.0167 | 0.0133 | −0.078 | +0.014 |
| Florida mortality, deaths per 100,000 residents | −0.028 | 0.203 | −6.26 | −6.10 |
| Washington mortality, deaths per 100,000 residents | −0.476 | 0.632 | −4.20 | −1.58 |

The figures use a common scale within each outcome. Comparing RMSE across outcomes would mix different units. Differences in baseline levels are compatible with parallel trends. The concern is whether the treated and comparison rates would have changed similarly without the policy. The pre-policy paths give indirect evidence about that unobserved comparison. [Generated diagnostic table](../outputs/cross_state_analysis/pretrend_diagnostics.csv)

## Which control states matter?

![Pre-policy gaps relative to the final pre-policy year for pooled and individual controls](../outputs/cross_state_analysis/prepolicy_gap_trends.png)

- **Florida shipments.** All three individual slopes are positive, from +0.011 with Delaware to about +0.057 with Pennsylvania or Michigan. Omitting any one control leaves a positive pooled slope (+0.034 to +0.057). The divergence is shared across controls.
- **Washington shipments.** All three individual slopes are negative (−0.024 to −0.007), and every leave-one-out slope stays negative. The pooled slope is −0.029 in the final four pre-policy years, closer in magnitude to Florida's +0.041 than the full-window comparison suggests. The post-policy trend-extrapolated estimate is sensitive to Maine. Omitting it changes the adjusted estimate from +0.014 to −0.024 grams per resident.
- **Florida mortality.** Delaware's slope (−0.77) offsets the positive slopes against Pennsylvania (+0.33) and Michigan (+0.35). Omitting Delaware moves the pooled slope from −0.03 to +0.34 deaths per 100,000 per year. The standard mortality DiD stays negative across the omissions (−6.85 to −5.77), while the apparently flat pooled pretrend depends on the control mix.
- **Washington mortality.** Utah's slope (−1.49) contributes the most to the negative pooled slope. Omitting Utah moves the pooled slope from −0.48 to +0.03, while the detrended RMSE rises from 0.63 to 0.79. Omitting Maine makes the slope steeper (−0.95) and changes the trend-extrapolated DiD from −1.58 to +1.35 deaths per 100,000. Slope, annual fluctuations, and choice of controls all matter.

The two-control estimates are influence checks for the original three-state comparisons. The [individual and leave-one-out table](../outputs/cross_state_analysis/individual_control_pretrends.csv) reports the subset, slope, RMSE, and both DiD estimates. The [event-time table](../outputs/cross_state_analysis/pretrend_event_time.csv) includes annual pooled gaps before and after the policy and annual individual gaps in the pre-policy period. Centered gaps use year −1, the last pre-policy year, as zero. The fitted gap is on the original gap scale, and year 0 is marked as the transition.

## Pre-policy placebo windows

Each placebo compares the first two years with the last two years of a four-year block drawn entirely before the real policy. The placebo year is the first year of the second block. It stays in the analysis so both states can contribute a two-year comparison on either side. Florida has one eligible block, with a 2008 placebo year. Washington has three overlapping blocks, with placebo years 2008, 2009, and 2010. The latest block uses event years −4 through −1 in both states. The real-policy comparison in the table uses the last two pre-policy years and the first two full post-policy years, excluding the actual transition.

| Study and outcome | Latest placebo DiD | Real two-year DiD |
| --- | ---: | ---: |
| Florida shipments | +0.081 | −0.144 |
| Washington shipments | −0.056 | −0.038 |
| Florida mortality | −0.17 | −3.74 |
| Washington mortality | −1.15 | −2.07 |

Florida's shipment placebo runs in the opposite direction from its real two-year change, consistent with a rising pre-policy gap. Florida's mortality placebo is much smaller than its real comparison. In Washington, a shipment decline at least as large as the real short-window decline appears before the policy. Its mortality placebo reaches −2.00 in the 2009 block, close to the real two-year estimate of −2.07. The three Washington windows overlap, and the controls were selected partly on the same pre-policy observations. These are descriptive checks of timing, without an independent reference distribution. [All placebo windows](../outputs/cross_state_analysis/placebo_diagnostics.csv)

## How to interpret the baseline estimates

Washington's shipment estimate is especially sensitive because its sign depends on whether the pre-policy gap trend is extrapolated. Washington's mortality estimate shrinks under extrapolation and also varies with control composition and missing-count assumptions. Florida's shipment estimate stays negative under extrapolation, with a substantially larger magnitude. Florida's pooled mortality estimate changes least under extrapolation, though its pre-policy averages conceal the opposing control-specific trends.

Standard DiD uses the average pre-policy gap as the counterfactual average post-policy gap. Trend extrapolation assumes the fitted linear pre-policy gap would continue through every post-policy year. The data cannot establish which counterfactual is closer to the truth. With one treated state per study, a few selected controls, and four or six pre-policy observations, the report emphasizes effect sizes, annual paths, and sensitivity instead of formal pretrend p-values. [Roth, *Pretest with Caution*](https://www.jonathandroth.com/assets/files/roth_pretrends_testing.pdf)

Run `python src/compare_parallel_trends.py` from the repository root to regenerate the diagnostic tables and figures. Use the [README](../README.md#reproduce-the-parallel-trends-diagnostics) to locate the baseline inputs and reproduction commands.

The [unified robustness analysis](unified_robustness.md) groups these findings with control, timing, and data-quality checks and records the exact specification for every estimate.

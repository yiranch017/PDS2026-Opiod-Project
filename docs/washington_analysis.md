## Individual Comparison-State Pretrends

To assess the parallel-trends assumption, I examined Washington's outcome gaps relative to South Carolina, Maine, and Utah separately during the 2006–2011 pre-policy period.

For opioid shipments, all three individual comparisons showed negative pre-policy gap slopes:

| Comparison state | Annual gap slope (grams/resident) |
|---|---:|
| South Carolina | −0.0236 |
| Maine | −0.0199 |
| Utah | −0.0066 |

Utah had the smallest absolute shipment gap slope, suggesting less linear pre-policy divergence relative to Washington. South Carolina exhibited the largest divergence.

For unintentional drug overdose mortality, the corresponding slopes were:

| Comparison state | Annual gap slope (deaths/100,000) |
|---|---:|
| South Carolina | −0.4052 |
| Maine | +0.4694 |
| Utah | −1.4915 |

South Carolina exhibited the smallest absolute linear mortality gap slope, whereas Utah had the largest. The mortality results also showed differences between fitted slopes and endpoint changes, indicating that some annual trends were nonlinear.

Together, these findings suggest that control-state suitability differs by outcome. None of the individual slope comparisons establishes the parallel-trends assumption, and the complete pre-policy trajectories require consideration.

## Post-Policy Event-Time Patterns

I compared Washington's annual outcome gaps with the comparison-state average in 2013, 2014, and 2015, using 2011 as the final pre-policy reference year.

| Year | Shipments gap change (grams/resident) | Mortality gap change (deaths/100,000) |
|---|---:|---:|
| 2013 | −0.0204 | −1.4386 |
| 2014 | −0.0221 | −4.0937 |
| 2015 | −0.0203 | −5.8010 |

The shipment gap remained approximately 0.02 grams per resident below its 2011 value throughout 2013–2015, suggesting a relatively stable post-policy difference.

The mortality gap became increasingly negative over the same period. By 2015, Washington's mortality gap relative to the comparison states was approximately 5.80 deaths per 100,000 lower than in 2011.

Although this pattern indicates increasing divergence in mortality outcomes, it does not establish a causal policy effect. Washington and its comparison states already exhibited differences in pre-policy trends.

These results should therefore be interpreted as descriptive comparisons rather than formal causal event-study estimates.

## Mortality Coverage and Sensitivity

Mortality reporting coverage differs across the treatment and comparison states. Counties with eligible unintentional overdose mortality data represent approximately 87–90% of Washington's population, compared with approximately 36–70% of Maine's population across study years.

Maine receives one-third of the comparison-group weight despite this lower coverage. In 2011, its reported mortality rate is based on six counties covering approximately 70% of the state population. During 2013–2015, eligible counties covered about 65–70% of Maine's population, according to `coverage.csv`.

To assess the effect of missing observations, I compared the baseline mortality DiD with the existing sensitivity analyses:

| Analysis | Mortality DiD (deaths/100,000) |
|---|---:|
| Baseline | −4.20 |
| Counties eligible in every year | −4.72 |
| Conditional lower-bound scenario | −13.56 |
| Conditional upper-bound scenario | +6.38 |

The negative estimate remains when restricting the analysis to consistently observed counties. However, the conditional missing-count sensitivity range crosses zero, indicating that the direction of the result is sensitive to assumptions about missing mortality counts. These bounds are not a statistical confidence interval.

## Intervention Timing

Washington's chronic noncancer pain management rules took effect on January 2, 2012, according to Washington State Register WSR 11-12-025.

I excluded 2012 from the baseline post-policy period to allow time for changes in prescribing practices and downstream outcomes to emerge. This is a modeling choice rather than a claim that the policy was not active during 2012.

As a sensitivity check, including 2012 in the post-policy period changes the mortality DiD estimate from −4.20 to approximately −3.61 deaths per 100,000. The direction remains negative.

Source: https://lawfilesext.leg.wa.gov/law/wsr/2011/12/11-12-025.htm

## Alternative Control Selection

PR #9 also evaluated comparison-state rankings using population and alternative weighting of state characteristics.

Adding population at the original weights did not change Washington's three selected controls. Increasing the weight assigned to state context replaced Maine with Missouri, but the alternative had a steeper pre-policy mortality gap.

Therefore, alternative control selection does not clearly resolve the parallel-trends concern.

South Carolina adopted naloxone access in 2015, while Maine and Utah adopted naloxone access laws in 2014. These changes occurred during Washington's 2013–2015 post-policy comparison period and could influence overdose mortality trends in the comparison states. The estimated DiD therefore cannot isolate Washington's prescribing rules from these concurrent policies.

## Reproducing the Analysis

From the repository root, with the prepared county-panel, policy, context, and drug-shipment inputs available, run:

```bash
python src/analyze_policy.py --treated 53 --intervention 2012 --output outputs/washington_analysis
python src/washington_results.py
```

The first command generates the Washington DiD inputs. The second validates those inputs and produces Washington-specific pretrend, sensitivity, and event-time diagnostics.

Run all tests with:

```bash
python -m unittest discover -s tests
```

## Final Interpretation

The results suggest lower relative recorded opioid shipments and unintentional drug overdose mortality in Washington after 2012 under the baseline comparison.

However, differences in pre-policy trends, variation in mortality reporting coverage, and sensitivity to missing-count assumptions prevent a strong causal interpretation. In particular, the shipment estimate changes sign under pretrend extrapolation, and the conditional mortality sensitivity range spans both negative and positive values.

# Match opioid regulation to the source of harm

**Florida and Washington · Opioid shipments and overdose mortality · 2006–2015**

How did recorded opioid shipments and unintentional drug overdose deaths change around Florida’s 2010 rollout and Washington’s 2012 prescribing rules? This project compares each state with three comparison states and examines how the results change when we account for earlier trends, influential shipments, and incomplete mortality reporting. The policy memo is written for state health department directors deciding where to focus prescribing oversight, overdose prevention, and evaluation.

[Findings](#findings) · [Study design](#study-design) · [Reproduce the analysis](#reproduce-the-cross-state-comparison) · [Data](#data-and-outcome-definitions)

## Findings

| Outcome and sensitivity check | Florida | Washington |
| --- | ---: | ---: |
| **Recorded shipments, baseline** (grams per resident) | **−0.184** | **−0.078** |
| Extend the fitted pre-policy shipment gap into follow-up | −0.411 | +0.014 |
| Exclude flagged high-volume shipment county-years | −0.072 | −0.064 |
| **Reported overdose mortality, baseline** (deaths per 100,000) | **−6.26** | **−4.20** |
| Restrict mortality to the same reporting counties in all ten years | −6.17 | −4.72 |
| Mortality range under selected missing-count scenarios | −10.37 to −1.61 | −13.56 to +6.38 |

Each baseline estimate subtracts the change in the comparison-state average from the change in the focal state. The checks use the same units as the corresponding baseline outcome. The mortality ranges describe conditional sensitivity to eligible missing counts. [Baseline estimates](outputs/cross_state_analysis/cross_state_estimates.csv) · [Robustness matrix](outputs/cross_state_analysis/robustness_matrix.csv) · [Mortality bounds](outputs/cross_state_analysis/mortality_bounds_audit.csv)

- **Florida’s reported mortality declined relative to its comparisons across the tested missing-count scenarios.** The state’s period-average rate fell by 1.34 deaths per 100,000 while the comparison average rose by 4.92. Florida’s own rate rebounded after 2013. Its estimated shipment decline was substantially smaller when flagged county-years were excluded. [Florida analysis](docs/florida_analysis.md) · [Annual rates](outputs/florida_analysis/annual_trends.csv)
- **Washington’s reported mortality rose slightly while its comparison average rose faster.** The state’s rate rose by 0.13 deaths per 100,000 versus 4.33 in the comparisons. Its mortality result can change direction under the missing-count scenarios, and its shipment result reverses when the earlier shipment gap trend is extended. Washington’s 2007 dosing guidance also falls within the baseline pre-policy period for the 2012 rules. [Washington analysis](docs/washington_analysis.md) · [Annual rates](outputs/washington_analysis/annual_trends.csv)

### Unintentional drug overdose mortality

![Florida’s reported overdose mortality falls and then rebounds. Washington’s comparison-state average rises faster than Washington’s rate.](docs/figures/mortality-comparison.svg)

Separate pre- and post-policy lines show fitted trends, with bands of ±1 standard error of the fitted mean.

### Recorded opioid shipments

![Recorded opioid shipments fall after the rollout in both Florida and Washington. Dashed lines and square markers identify their comparison groups.](docs/figures/shipments-comparison.svg)

Markers show observed annual shipment rates. Lines show separate pre- and post-policy ordinary least squares fits for each focal state and its comparison-state average. Bands show ±1 standard error of the fitted mean. In both figures, open markers show rollout years excluded from the fits and baseline estimates. [Report figure (PDF)](docs/figures/shipments-comparison-ols.pdf)

[Annual comparison figure](outputs/cross_state_analysis/cross_state_did.png) · [Shipment sensitivity figure](outputs/cross_state_analysis/shipment_robustness.png) · [Mortality sensitivity figure](outputs/cross_state_analysis/mortality_robustness.png)

## Policy implications

- **Target oversight where local records document clinic-based diversion.** Focus licensing, inspection, and dispensing controls on the identified channel, with a plan for continuity of care.
- **Prioritise overdose response where illicit opioids drive deaths.** Maintain safe-prescribing safeguards and direct prevention resources toward naloxone and access to treatment for opioid use disorder.
- **Build evaluation into implementation.** Investigate the counties and substances involved in Florida’s post-2013 rebound. Check Washington’s reporting coverage and the outcome-specific pre-policy fit of its comparison states before attributing changes to the 2012 rules.

These are recommendations from the course policy memo. The state comparisons describe changes around the rollouts. Earlier policy changes, uneven mortality reporting, and differences in comparison-state trends limit causal attribution. The aggregate data cannot identify whether the same people moved from prescription opioids to illicit opioids. [Cross-state interpretation](docs/cross_state_analysis.md) · [Parallel-trends diagnostics](docs/parallel_trends.md) · [Mortality missingness audit](docs/mortality_missingness_audit.md)

## Study design

| Study | Before | Transition year excluded | After | Baseline comparison states |
| --- | --- | --- | --- | --- |
| Florida | 2006–2009 | 2010 | 2011–2015 | Delaware, Pennsylvania, Michigan |
| Washington | 2006–2011 | 2012 | 2013–2015 | South Carolina, Maine, Utah |

The difference-in-differences design weights eligible counties by population within each state-year, then weights comparison states and years within each period equally. The baseline screen checks policy history and data coverage. It ranks eligible states using their pre-policy shipment trajectories (40%), mortality trajectories (40%), and state context (20%). Each study uses the same comparison states for both outcomes. Utah illustrates the trade-off in Washington: it had the closest fitted shipment-gap slope and the largest absolute mortality-gap slope among the three selected controls. [Treatment and control design](docs/treatment_control_design.md) · [Individual comparison-state diagnostics](outputs/cross_state_analysis/individual_control_pretrends.csv)

## Data and outcome definitions

The prepared panel contains **31,130 county-years across 3,113 counties and county equivalents**. It combines DEA ARCOS shipment records, the course-provided Vital Statistics mortality extract, and annual Census population estimates. State-level inputs add policy indicators from SPPD v1.3.1 and context from BLS, Census, and HRSA. [Data cleaning decisions](docs/data_cleaning.md) · [State policy inputs](docs/state_policy.md) · [State context inputs](docs/state_context.md)

| Outcome | How it is measured |
| --- | --- |
| **Recorded opioid shipments** | Base-weight grams per resident across 14 ARCOS drug codes for sales to community pharmacies and practitioners. The measure captures recorded distribution. |
| **Reported unintentional drug overdose mortality** | D1 deaths per 100,000 residents of eligible reporting counties in each year. D1 includes unintentional overdoses across substances. |

The main mortality rate uses deaths and population from the same reporting counties. The conditional check varies counts from zero to nine only for comparable county-years with other mortality records and an absent D1 row. Explicitly missing counts, county-years with no mortality records, and incompatible geographies stay outside that check. [Coverage by state and year](outputs/cross_state_analysis/mortality_population_coverage.csv) · [Missingness audit and replay](docs/mortality_missingness_audit.md)

| Prepared inputs | Contents |
| --- | --- |
| [County-year panel](outputs/county_panel/county_year.parquet) · [CSV](outputs/county_panel/county_year.csv) · [Data dictionary](outputs/county_panel/columns.csv) | Outcomes, population, geographic keys, eligibility, and missingness fields |
| [Panel with policy indicators](outputs/state_policy/county_year_with_policies.parquet) · [State-year policies](outputs/state_policy/state_year_policies.parquet) | County outcomes with linked policy indicators, and annual state policy histories |
| [State-year context](outputs/state_context/state_year_context.parquet) | Unemployment, income, population, age, and physician measures |
| [Drug-specific shipment rates](outputs/county_panel/shipments_drug_rates.parquet) | County-year shipment rates by ARCOS drug code |

Join county-level records on `county_fips` and `year`, and state-level records on `state_fips` and `year`. Read FIPS columns as strings to preserve leading zeros.

## Reproduce the cross-state comparison

From the repository root, install the [Python dependencies](requirements.txt) and run both baseline studies. The commands use the prepared Parquet files in `outputs/` and write regenerated results to a temporary directory.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v

run_dir=$(mktemp -d)
python src/analyze_policy.py --treated 12 --intervention 2010 --output "$run_dir/florida"
python src/analyze_policy.py --treated 53 --intervention 2012 --output "$run_dir/washington"
python src/compare_state_results.py \
  --florida "$run_dir/florida" --washington "$run_dir/washington" \
  --output "$run_dir/cross_state"
python src/plot_shipment_report.py \
  --florida "$run_dir/florida" --washington "$run_dir/washington" \
  --output "$run_dir/report_figures"
```

[Florida outputs](outputs/florida_analysis) · [Washington outputs](outputs/washington_analysis) · [Cross-state outputs](outputs/cross_state_analysis)

### Reproduce the parallel-trends diagnostics

In the same shell, use the baseline runs to check pre-policy gaps, individual and leave-one-out controls, and placebo windows.

```bash
python src/compare_parallel_trends.py \
  --florida "$run_dir/florida" --washington "$run_dir/washington" \
  --output "$run_dir/cross_state"
```

[Methods and interpretation](docs/parallel_trends.md) · [Pre-policy gap paths](outputs/cross_state_analysis/prepolicy_gap_trends.png)

### Reproduce the unified robustness analysis

```bash
python src/cross_state_robustness.py --output "$run_dir/cross_state"
python src/audit_mortality_missingness.py --output "$run_dir/cross_state"
python src/compare_control_screens.py --output "$run_dir/control_screen_trial"
```

These commands recompute the sensitivity matrix, independently reconcile the mortality estimates and ranges, and examine alternative comparison-state rankings. [Robustness specifications](docs/unified_robustness.md) · [Mortality audit](docs/mortality_missingness_audit.md)

### Rebuild the prepared data

Rebuilding requires the source ARCOS ZIP, the course Vital Statistics ZIP, SPPD v1.3.1, and the state context inputs. Use the [shipment and panel cleaning notes](docs/data_cleaning.md), [mortality cleaning notes](docs/mortality_cleaning.md), [policy inputs](docs/state_policy.md), and [state context build instructions](docs/state_context.md) for source and schema details.

```bash
arcos_zip=/path/to/arcos_all.zip
mortality_zip=/path/to/US_VitalStatistics.zip
sppd=/path/to/SPPD_V1_3.1.dta
build_dir=$(mktemp -d)

python src/clean_population.py --download --output "$build_dir/population_clean"
python src/process_arcos.py --zip "$arcos_zip" --output "$build_dir/arcos_full" --full
python src/clean_shipments.py --shipments "$build_dir/arcos_full/shipments_by_buyer_type.parquet" \
  --mortality-zip "$mortality_zip" --population "$build_dir/population_clean/population_county_year.parquet" \
  --output "$build_dir/shipments_clean_final"
python src/build_county_panel.py --population "$build_dir/population_clean/population_county_year.parquet" \
  --shipments-dir "$build_dir/shipments_clean_final" --mortality-zip "$mortality_zip" \
  --output "$build_dir/county_panel"
python src/merge_state_policies.py --sppd "$sppd" \
  --county-panel "$build_dir/county_panel/county_year.parquet" --output "$build_dir/state_policy"
```

Build the state context table under `"$build_dir/state_context"` before using `--inputs "$build_dir"` in the analysis commands. The mortality audit also shows how to replay the comparison with a rebuilt mortality panel and the prepared shipment inputs. [State context build](docs/state_context.md) · [Mortality archive replay](docs/mortality_missingness_audit.md#recompute-from-the-original-mortality-archive)

## Project team

Ciera Simon, Yiran Chen, Haoye Xu, and Yihan Chen

IDS 720 Practical Data Science · Duke University · December 2026

Professor Nicholas Eubank

# Opioid Prescribing Policy in Florida and Washington

An IDS 720 Practical Data Science project for state health department policy directors advising on prescribing restrictions. We use 2006–2015 county-year data to examine how recorded opioid shipments and unintentional drug overdose mortality changed around Florida’s prescribing and enforcement reforms beginning in 2010 and Washington state’s 2012 chronic pain prescribing rules.

## Findings

Both states had lower shipment and mortality rates relative to their selected comparison states after the policy years. The sensitivity checks show where the size or direction of those differences depends on the study design.

| State | Pre-policy years | Transition year | Post-policy years | Comparison states | Shipment DiD (g per resident) | Mortality DiD (deaths per 100,000 residents) |
| --- | --- | --- | --- | --- | ---: | ---: |
| Florida | 2006–2009 | 2010 | 2011–2015 | Delaware, Pennsylvania, Michigan | −0.184 | −6.26 |
| Washington | 2006–2011 | 2012 | 2013–2015 | South Carolina, Maine, Utah | −0.078 | −4.20 |

- **Florida.** The shipment estimate shrinks to −0.072 g per resident when flagged county-years are excluded. The conditional mortality bounds remain below zero (−10.37 to −1.61 deaths per 100,000 residents).
- **Washington.** The shipment estimate changes sign to +0.014 g per resident when the pre-policy gap trend is extrapolated. The conditional mortality bounds span zero (−13.56 to +6.38 deaths per 100,000 residents).

These difference-in-differences (DiD) estimates describe relative changes around each policy period. Pre-policy trends, later policy changes in comparison states, and incomplete mortality reporting limit causal interpretation. The mortality bounds reflect assumptions about eligible missing counts and have no confidence level. [Baseline estimates](outputs/cross_state_analysis/cross_state_estimates.csv) · [Robustness matrix](outputs/cross_state_analysis/robustness_matrix.csv)

![Annual opioid shipment and unintentional overdose mortality rates in Florida and Washington and their comparison states](outputs/cross_state_analysis/cross_state_did.png)

## Analysis and report status

Both state analyses, the cross-state comparison, the parallel-trends diagnostics, the unified robustness analysis, and the mortality missingness audit are available on `main`. The revised integrated report is available as an [editable Word draft](docs/integrated_report/IDS720_Opioid_Policy.docx), a [PDF](docs/integrated_report/IDS720_Opioid_Policy.pdf), and [Markdown source](docs/integrated_report/report.md). It explains the policy question, comparison-state choices, mortality missingness, and sensitivity results; its main figures include separate fitted pre-policy and post-policy lines. [Report files and build instructions](docs/integrated_report/README.md).

| Resource | What it covers |
| --- | --- |
| [Florida memo](docs/florida_analysis.md) and [Washington memo](docs/washington_analysis.md) | Policy context, state-specific estimates, and sensitivity checks |
| [Treatment and control design](docs/treatment_control_design.md) | Analysis windows, eligibility, control ranking, and weighting |
| [Cross-state analysis](docs/cross_state_analysis.md) | Baseline results, annual gaps, and comparison-state policy histories |
| [Parallel-trends diagnostics](docs/parallel_trends.md) | Pre-policy gap trends, individual and leave-one-out controls, and placebo windows |
| [Unified robustness analysis](docs/unified_robustness.md) | Alternative controls, matched follow-up windows, pretrend extrapolation, and data-quality checks |
| [Mortality missingness audit](docs/mortality_missingness_audit.md) | Reporting coverage, conditional bounds, and reproduction from the original course archive |

## Reproduce the cross-state comparison

Run these commands from the repository root. The analysis uses the prepared Parquet inputs already in `outputs/`. The commands below write regenerated results to a temporary directory.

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
```

Each state run writes estimates, control rankings, annual trends, coverage, and figures. The cross-state run combines the state results and adds policy histories and sensitivity summaries. [Florida outputs](outputs/florida_analysis) · [Washington outputs](outputs/washington_analysis) · [Cross-state outputs](outputs/cross_state_analysis)

### Reproduce the parallel-trends diagnostics

```bash
python src/compare_parallel_trends.py \
  --florida "$run_dir/florida" --washington "$run_dir/washington" \
  --output "$run_dir/cross_state"
```

This checks the baseline estimates and control selections before generating the diagnostic figures and tables. Omit the state arguments to use the checked-in baseline runs.

### Reproduce the unified robustness analysis

```bash
python src/cross_state_robustness.py --output "$run_dir/cross_state"
python src/audit_mortality_missingness.py --output "$run_dir/cross_state"
```

The robustness script recomputes all four state-outcome comparisons from the prepared data. The audit independently recomputes mortality estimates and conditional bounds, with annual population coverage by state. The optional control-ranking script tests adding log pre-policy population and giving state context greater weight.

```bash
python src/compare_control_screens.py --output "$run_dir/control_screen_trial"
```

## Data and outcome definitions

The 2006–2015 county panel contains 31,130 rows for 3,113 counties and county equivalents, excluding Alaska and U.S. territories. It combines DEA ARCOS shipment records, the course-provided Vital Statistics mortality extract, and annual Census population estimates. The state tables add five opioid policy categories from the State Policy & Politics Database (SPPD) and context from BLS LAUS, Census SAIPE and Population Estimates, and HRSA Area Health Resources Files.

- **Shipments** measure recorded opioid base-weight grams per resident across 14 ARCOS drug codes for sales to community pharmacies and practitioners. The measure captures distribution to buyers and cannot establish patient use, dose potency, or illicit supply.
- **Mortality** measures unintentional drug overdose deaths (D1) per 100,000 residents in eligible reporting counties. D1 classifies deaths by intent, so it includes overdoses involving drugs other than opioids and cannot identify substances.
- **Comparison design.** County rates are population-weighted within each state-year. The comparison average weights each selected state equally, and period means weight each year equally. The baseline excludes each policy’s transition year. The control screen checks policy history and outcome coverage, then ranks eligible states by pre-policy trends and state context. [Design record](docs/treatment_control_design.md)

## Analysis inputs

| File | Use |
| --- | --- |
| [County-year panel](outputs/county_panel/county_year.parquet) ([CSV](outputs/county_panel/county_year.csv)) | Use for shipment, mortality, and population summaries. The panel has 31,130 rows across 3,113 counties and county equivalents. |
| [County-year panel with policy indicators](outputs/state_policy/county_year_with_policies.parquet) | Use when comparing the same county-year outcomes with state policy history. |
| [State-year policy table](outputs/state_policy/state_year_policies.parquet) | Review five policy categories and their annual adoption indicators. See the [policy notes](docs/state_policy.md). |
| [State-year background table](outputs/state_context/state_year_context.parquet) | Compare annual unemployment, median household income, population, age 65+ share, and active non-federal M.D.s per 10,000 residents. See the [context notes](docs/state_context.md). |
| [Drug-specific shipment rates](outputs/county_panel/shipments_drug_rates.parquet) | Compare base-weight grams per resident separately for each of the 14 ARCOS drug codes. |

Join county tables on `county_fips` and `year`. Join the state-year background table to the policy panel on `state_fips` and `year`. When reading CSV, specify `dtype={"county_fips": "string", "state_fips": "string"}` to preserve leading zeros.

### Main fields

| Field | Meaning |
| --- | --- |
| `population` | Annual July 1 Census population |
| `base_weight_g_per_person` | Primary shipment outcome, total retained opioid base-weight grams per resident |
| `hydrocodone_oxycodone_g_per_person` | Secondary outcome for these two drugs, base-weight grams per resident |
| `deaths_unintentional_per_100k` | Reported unintentional drug overdose deaths per 100,000 residents |
| `deaths_unintentional_status` | Reported, cause absent, explicitly missing, no mortality source rows for the county-year, or boundary problem |
| `deaths_unintentional_lower_per_100k`, `deaths_unintentional_upper_per_100k` | Sensitivity bounds for absent causes when the county-year is present in the export |
| `has_shipment_record` | Whether any retained community-pharmacy/practitioner shipment was found |
| `shipment_single_transaction_flag` | At least one drug total dominated by one shipment |
| `mortality_primary_eligible`, `shipments_primary_eligible`, `joint_primary_eligible` | Availability/geography checks, separately by outcome |
| `joint_complete_2006_2015` | Optional consistent county sample; both primary outcomes available in all ten years |

Missing outcomes stay null, and eligibility flags define the usable sample for each outcome. The mortality bounds apply only where an absent D1 count has a defined upstream bound. Compare the HRSA physician series over common observed years. The series has a gap in 2009. [Data cleaning decisions](docs/data_cleaning.md#final-checks-and-decisions) · [State context notes](docs/state_context.md)

### Additional data outputs

- [Population table and audit](outputs/population_clean)
- [Shipment tables and reviews](outputs/shipments_clean_final)
- [Merged-data audit](outputs/county_panel/panel_audit.json)
- [State/year coverage](outputs/county_panel/coverage_by_state_year.csv)
- [Large-shipment decisions](outputs/county_panel/shipment_review_decisions.csv)

## Rebuild the prepared data

The checked-in outputs are sufficient for reproducing the analysis. To rebuild from source, obtain the ARCOS archive, the course mortality ZIP, and the state policy and context inputs listed in the documentation. Raw inputs and intermediate outputs stay outside version control.

| Step | Script and documentation |
| --- | --- |
| Aggregate ARCOS transactions from the ZIP and match retained shipments to county FIPS | [Streaming script](src/process_arcos.py), [shipment cleaning script](src/clean_shipments.py), and [cleaning notes](docs/data_cleaning.md) |
| Prepare Census county populations and clean D1 mortality counts | [Population script](src/clean_population.py), [mortality script](src/clean_mortality.py), and [mortality cleaning notes](docs/mortality_cleaning.md) |
| Join outcomes and population into the county-year panel, with coverage and missingness audits | [Panel builder](src/build_county_panel.py) and [panel audit](outputs/county_panel/panel_audit.json) |
| Add policy histories and build state-year context | [Policy merge and input instructions](docs/state_policy.md) and [context input instructions](docs/state_context.md) |

From the repository root, with the dependencies installed, the core rebuild commands are:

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

For a standalone mortality run, use `python src/clean_mortality.py --zip "$mortality_zip" --output "$build_dir/mortality_clean"`. The state context notes list its source files and build command. The mortality audit documents how to replay the state analyses with rebuilt inputs. [State context rebuild](docs/state_context.md) · [Mortality audit replay](docs/mortality_missingness_audit.md#recompute-from-the-original-mortality-archive)

## Tests

```bash
python -m unittest discover -s tests -v
```

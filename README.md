# Opioid Policy Project

We examine changes in recorded opioid shipments and unintentional drug overdose mortality following prescribing policy changes in Florida (2010) and Washington state (2012). The study uses county-year data from 2006–2015 and is intended for state health department overdose prevention and surveillance teams.

## Analysis and report status

- **Florida** uses Delaware, Pennsylvania, and Michigan as comparison states. The main analysis compares 2006–2009 with 2011–2015 and treats 2010 as a transition year. The [Florida policy memo](docs/florida_analysis.md) explains the results, pre-policy trends, and sensitivity checks.
- **Washington** compares 2006–2011 with 2013–2015 (2012 is a transition year), using South Carolina, Maine, and Utah as initial controls. See the [Washington analysis and limitations](docs/washington_analysis.md).
- **Team report**: the [working draft](docs/report_draft.md) brings together both state analyses, sensitivity checks, and the pre-post appendix.

The [treatment and control design record](docs/treatment_control_design.md) specifies the baseline windows, eligibility screen, ranking weights, comparison states, and policy trade-offs.

## Reproduce the cross-state comparison

After installing `requirements.txt`, run the same baseline pipeline for both states and then combine their results.

```bash
python src/analyze_policy.py --treated 12 --intervention 2010 --output outputs/florida_analysis_local
python src/analyze_policy.py --treated 53 --intervention 2012 --output outputs/washington_analysis_local
python src/compare_state_results.py --florida outputs/florida_analysis_local --washington outputs/washington_analysis_local
python -m unittest discover -s tests -v
```

Each baseline run produces `estimates.csv`, `control_selection.csv`, `difference_in_differences.png`, and `appendix_pre_post.png` using the same outcome definitions and figure conventions. The comparison command writes the [cross-state tables and figures](outputs/cross_state_analysis). Run it without arguments to use the checked-in state results, or pass `--output` to write to a separate directory.

See the [cross-state results and control-state audit](docs/cross_state_analysis.md) for the design, policy histories, pre-policy trends, and sensitivity findings.

## Reproduce the parallel-trends diagnostics

```bash
python src/compare_parallel_trends.py
```

The command uses the prepared Parquet data and checks the saved baseline estimates and control selections before generating diagnostics for both outcomes in both states. It accepts the same `--inputs`, `--florida`, `--washington`, and `--output` options as the cross-state comparison. The [parallel-trends report](docs/parallel_trends.md) explains the policy-year alignment, pre-policy fits, individual and leave-one-out controls, and placebo windows.

## Reproduce the unified robustness analysis

```bash
python src/cross_state_robustness.py
python -m unittest discover -s tests -v
```

The command recomputes the four state-outcome comparisons and all checks from the prepared county and state inputs. It writes the [robustness matrix](outputs/cross_state_analysis/robustness_matrix.csv), detailed specifications, common horizons, placebo windows, event-time gaps, and separate figures for shipments and mortality. Pass `--inputs` to use a different prepared input directory and `--output` to generate the files separately. See the [robustness report](docs/unified_robustness.md) for the evidence and interpretation.

Run `python src/audit_mortality_missingness.py` to check annual population coverage and independently reconcile the mortality estimates and conditional bounds. The [mortality missingness audit](docs/mortality_missingness_audit.md) includes commands to replay the analysis from the course mortality archive.

## Compare alternative control rankings

Run from the repository root after installing the analysis dependencies:

```bash
python src/compare_control_screens.py --output outputs/control_screen_trial
```

This exploratory run compares Florida (2006–2009 pre-policy) and Washington state (2006–2011 pre-policy) using the PR #8 candidate screen. It writes separate rankings and pre-policy gap plots for each state. It compares the original 40% shipment trend / 40% D1 trend / 20% state context score with two alternatives: adding log pre-policy state population at the original weights, and raising the augmented context weight to 50% (25% for each outcome trend). The rankings are candidate screens for further review.

Use `--coverage-context /path/to/state_year_context.parquet` with the PR #7 context file to include minimum observed pre-policy physician population coverage in the ranking tables. Coverage is diagnostic and does not change the scores. The gap plots center each treated-minus-control series on its 2006 value.

## Reproduce the Florida analysis

From the repository root, create a virtual environment, install the dependencies, run the tests, and run the [analysis script](src/analyze_policy.py). The analysis reads the checked-in Parquet files described below.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/analyze_policy.py --output outputs/florida_analysis_local
```

If you already have a project virtual environment, activate it and start with dependency installation. The analysis command writes to a separate directory so the checked-in results remain available for comparison. Start with the [difference-in-differences figure](outputs/florida_analysis/difference_in_differences.png), [pre-post figure](outputs/florida_analysis/appendix_pre_post.png), and [estimates and sensitivity checks](outputs/florida_analysis/estimates.csv). The [analysis output folder](outputs/florida_analysis) also contains the control-state ranking, coverage, annual trends, and drug-level shipment estimates.

## Reproduce the Washington analysis

Using the prepared `outputs/state_policy/`, `outputs/state_context/`, and `outputs/county_panel/` inputs:

```bash
python src/analyze_policy.py --treated 53 --intervention 2012 --output outputs/washington_analysis
python src/washington_results.py
python -m unittest discover -s tests -v
```

The [Washington memo](docs/washington_analysis.md) describes control selection, pre-policy trends, mortality coverage, sensitivity results, and limitations. The first command regenerates the [DiD figure](outputs/washington_analysis/difference_in_differences.png), [pre-post figure](outputs/washington_analysis/appendix_pre_post.png), and [estimates and sensitivity checks](outputs/washington_analysis/estimates.csv). The second command checks input consistency and saves additional Washington diagnostics locally.

## Data

- DEA ARCOS shipment records
- County-level Vital Statistics mortality records
- County population estimates
- State opioid policy indicators from the State Policy & Politics Database (SPPD)
- State background measures from BLS LAUS, Census SAIPE and Population Estimates, and HRSA Area Health Resources Files

## Analysis inputs

| File | Use |
| --- | --- |
| [County-year panel](outputs/county_panel/county_year.parquet) ([CSV](outputs/county_panel/county_year.csv)) | Use for shipment, mortality, and population summaries. The panel has 31,130 rows across 3,113 counties and county equivalents. |
| [County-year panel with policy indicators](outputs/state_policy/county_year_with_policies.parquet) | Use when comparing the same county-year outcomes with state policy history. |
| [State-year policy table](outputs/state_policy/state_year_policies.parquet) | Review five policy categories and their annual adoption indicators. See the [policy notes](docs/state_policy.md). |
| [State-year background table](outputs/state_context/state_year_context.parquet) | Compare annual unemployment, median household income, population, age 65+ share, and active non-federal M.D.s per 10,000 residents. See the [context notes](docs/state_context.md). |
| [Drug-specific shipment rates](outputs/county_panel/shipments_drug_rates.parquet) | Compare base-weight grams per resident separately for each of the 14 ARCOS drug codes. |

Join county tables on `county_fips` and `year`. Join the state-year background table to the policy panel on `state_fips` and `year`. When reading CSV, specify `dtype={"county_fips": "string", "state_fips": "string"}` to preserve leading zeros.

Main fields:

| Field | Meaning |
| --- | --- |
| `population` | Annual July 1 Census population |
| `base_weight_g_per_person` | Primary shipment outcome, total retained opioid base-weight grams per resident |
| `hydrocodone_oxycodone_g_per_person` | Secondary outcome for these two drugs, base-weight grams per resident |
| `deaths_unintentional_per_100k` | Reported unintentional drug-overdose deaths per 100,000; not opioid-specific |
| `deaths_unintentional_status` | Reported, cause absent, explicitly missing, no mortality source rows for the county-year, or boundary problem |
| `deaths_unintentional_lower_per_100k`, `deaths_unintentional_upper_per_100k` | Sensitivity bounds for absent causes when the county-year is present in the export |
| `has_shipment_record` | Whether any retained community-pharmacy/practitioner shipment was found |
| `shipment_single_transaction_flag` | At least one drug total dominated by one shipment |
| `mortality_primary_eligible`, `shipments_primary_eligible`, `joint_primary_eligible` | Availability/geography checks, separately by outcome |
| `joint_complete_2006_2015` | Optional consistent county sample; both primary outcomes available in all ten years |

Missing counts and shipments stay missing. All counties remain in the file; eligibility flags let us choose the analysis sample explicitly. The [cleaning notes](docs/data_cleaning.md#final-checks-and-decisions) explain the exclusions, geography changes, and remaining source limitations. No control states are chosen by the cleaning code.

The shipment outcome covers all 14 opioid codes in the public ARCOS release within the retained buyer and transaction scope. The mortality outcome is D1 unintentional drug-overdose mortality. The source groups deaths by intent and does not identify the drug involved. County-years with no mortality source rows have null sensitivity bounds.

The HRSA physician series has gaps, including 2009. Use comparable observed years when comparing states. The state policy table records adoptions in five tracked categories. Review policy timing and similarity when selecting controls. Control selection and the treatment, post-policy, and event-time variables belong to the analysis stage.

Other shared files:

- [Population table and audit](outputs/population_clean)
- [Shipment tables and reviews](outputs/shipments_clean_final)
- [Merged-data audit](outputs/county_panel/panel_audit.json)
- [State/year coverage](outputs/county_panel/coverage_by_state_year.csv)
- [Large-shipment decisions](outputs/county_panel/shipment_review_decisions.csv)

## Process shipments

Install the dependencies in `requirements.txt`, then run a sample:

```bash
python src/process_arcos.py --zip /path/to/arcos_all.zip --output outputs/arcos_pilot
```

To process the full archive:

```bash
python src/process_arcos.py --zip /path/to/arcos_all.zip --output outputs/arcos_full --full
```

Use a new output directory for each run. The script reads the ZIP directly in 50,000-row chunks and combines the aggregated Parquet files.

Shipments are grouped by buyer state, county name, year, drug code, and buyer type. Processing keeps sale transactions (`S`) from 2006–2015 outside Alaska. Missing, nonfinite, and negative weights are excluded and recorded in the audit.

## Clean shipments

Download and clean annual population first:

```bash
python src/clean_population.py --download --output outputs/population_clean
```

This uses Census annual estimates for 2006–2015, checks county sums against state totals, and handles Shannon/Oglala Lakota and Bedford geography changes. It reads the 2006–2009 estimates from the intercensal file and 2010–2015 from Vintage 2019. Source files stay in `data/raw/`.

Place the provided Vital Statistics ZIP in `data/raw/US_VitalStatistics.zip`, then run:

```bash
python src/clean_shipments.py --shipments outputs/arcos_full/shipments_by_buyer_type.parquet --mortality-zip data/raw/US_VitalStatistics.zip --population outputs/population_clean/population_county_year.parquet --output outputs/shipments_clean_final
```

The main measure includes community pharmacies and practitioners. Other buyer types are retained separately. County names are matched to five-digit FIPS using the Census population reference. [Cleaning decisions](docs/data_cleaning.md) describes the choices and remaining limitations.

To create the merged table using Haoye's mortality cleaning:

```bash
python src/build_county_panel.py --population outputs/population_clean/population_county_year.parquet --shipments-dir outputs/shipments_clean_final --mortality-zip data/raw/US_VitalStatistics.zip --output outputs/county_panel
```

Use new output directories when rerunning these steps; the shared outputs are already provided.

## Outputs

The shipment tables and review files are in [outputs/shipments_clean_final](outputs/shipments_clean_final). [shipments_county_year.parquet](outputs/shipments_clean_final/shipments_county_year.parquet) now uses the full Census county-year universe: 31,130 rows, keyed by `county_fips` and `year`.

| File | Contents |
| --- | --- |
| `shipments_by_buyer_type.parquet` | Shipment totals by source location, year, drug, and buyer type |
| `audit.json` | Processing status, exclusions, and validation results |
| `drug_labels.csv` | Drug codes and names in the source data |
| `shipments_county_year.parquet` | Main shipment measure keyed by `county_fips` and `year` |
| `shipments_county_year_drug.parquet` | Main shipment measure with separate drug codes |
| `shipments_by_buyer_type_fips.parquet` | All retained buyer channels, with geographic matching results |
| `cleaning_audit.json` | Cleaning exclusions and reconciliation checks |

Cleaning also produces CSV files for unmatched locations, missing county-years, buyer types, drug-label disagreements, and large shipments requiring review. Use a cleaned output only when `cleaning_audit.json` reports `status: complete` and `validated: true`. The shared cleaned outputs are tracked; raw data and intermediate runs stay outside version control.

## Clean mortality

From the repository root, run:

```bash
python src/clean_mortality.py --zip data/raw/US_VitalStatistics.zip --output outputs/mortality_clean
```

If the supplied ZIP is beside the repository, use `--zip "../US_VitalStatistics.zip"`.

| File in `outputs/mortality_clean/` | Contents |
| --- | --- |
| `mortality_county_year.parquet` | County-year table for merging, with five-character text FIPS codes |
| `mortality_county_year.csv` | CSV copy with blank cells for missing counts |
| `mortality_audit.json` | Source exclusions and reporting coverage by state, year, and cause |

The supplied ZIP produces 30,796 county-year rows for 2006–2015, excluding Alaska and territories. D1 represents unintentional drug overdose deaths. The per-cause status fields distinguish reported counts (`reported`), source rows marked missing (`explicit_missing`), and rows absent from the export (`not_in_export`). Both missing states keep the count null. The export cannot distinguish suppressed counts from zeros when a row is absent.

Join the mortality and shipment tables on `county_fips` and `year`, checking that each key is unique on both sides. Join annual county population before computing rates. See the [mortality cleaning notes](docs/mortality_cleaning.md) for the outcome definitions and limitations.

## Tests

```bash
python -m unittest discover -s tests -v
```

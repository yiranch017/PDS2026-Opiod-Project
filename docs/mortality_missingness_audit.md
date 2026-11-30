# Mortality missingness and bound sample audit

The original mortality ZIP and the production scripts reproduce the Florida and Washington mortality estimates. Population coverage is consistently higher in the treated states than in most of their baseline controls. The conditional mortality bounds remain below zero for Florida and span zero for Washington.

## Population coverage in the baseline comparisons

Each share divides the annual population in eligible counties by the total population in that state's county panel for that year. Reported D1 is the main unintentional drug overdose mortality outcome. The table gives the minimum and maximum annual shares within each period. Florida uses 2006–2009 and 2011–2015, while Washington uses 2006–2011 and 2013–2015. The complete-case column is the annual share from counties with eligible D1 data in every study year. The [state-year audit CSV](../outputs/cross_state_analysis/mortality_population_coverage.csv) includes the transition year, coverage counts and populations, and separate missingness categories.

| Study | State | Reported D1 before policy | Reported D1 after policy | Complete-case share after policy |
| --- | --- | ---: | ---: | ---: |
| Florida | Florida | 89.4%–93.4% | 92.7%–95.5% | 86.8%–86.9% |
| Florida | Delaware | 78.8%–100.0% | 100.0% | 58.8%–59.7% |
| Florida | Pennsylvania | 80.6%–84.3% | 85.8%–94.4% | 75.3%–75.5% |
| Florida | Michigan | 60.4%–75.2% | 69.9%–75.3% | 60.3%–60.6% |
| Washington | Washington | 87.4%–89.7% | 87.7%–90.3% | 84.8%–85.0% |
| Washington | South Carolina | 63.6%–73.3% | 73.7%–78.6% | 64.5%–65.1% |
| Washington | Maine | 55.7%–70.4% | 65.3%–69.5% | 36.5%–36.9% |
| Washington | Utah | 56.0%–82.1% | 80.7%–86.8% | 56.2%–56.3% |

Each control contributes one-third of the comparison rate regardless of its reporting coverage. Michigan has the lowest observed post-policy coverage in the Florida comparison. Maine has the lowest observed and complete-case post-policy coverage in the Washington comparison. Delaware's post-policy coverage is complete in the reported sample, but the ten-year complete-case rule excludes counties missing D1 in earlier years. Utah's reported coverage rises markedly between the early pre-policy years and the post-policy years.

## County-year support for the lower and upper bounds

- **Reported D1.** Both endpoints keep the same observed count in every reported, geographically comparable county-year.
- **D1 absent from an observed county-year.** Both endpoints include the row when a comparable county-year is present in the course export and D1 is absent. All such rows in these eight states have one source component and no reported D1 subtotal. The sensitivity assigns 0 or 9 deaths to these rows. Zero and suppressed small counts are indistinguishable in the course export. [CDC WONDER data documentation](https://wonder.cdc.gov/wonder/help/ucd.html)
- **Excluded from both endpoints.** County-years without any mortality source row, rows explicitly marked missing, and noncomparable boundary cases retain missing endpoints. Among the eight states, the only exclusions for the bounds were ten Utah county-years with no mortality source row. Utah's bounded population share across all study years ranges from 99.88% to 100%. The other seven states reach 100% in the conditional sample.

Across all ten years, including the transition, Florida's comparison uses 900 reported county-years and adds 1,300 eligible absent-D1 county-years for both endpoints. Washington's comparison uses 401 reported county-years and adds 889 eligible absent-D1 county-years for both endpoints. The transition year appears in the coverage audit and carries zero weight in the DiD.

The lower DiD uses the lower count endpoint in treated-post and control-pre cells and the upper count endpoint in treated-pre and control-post cells. The upper DiD reverses those assignments. The county-year support and annual state denominators match across the endpoints. The baseline and bounded estimates use different samples. These are conditional sensitivity bounds in deaths per 100,000, with the policy comparison and assumptions held fixed.

| Study | Reported D1 DiD | Complete-case DiD | Conditional lower | Conditional upper |
| --- | ---: | ---: | ---: | ---: |
| Florida | −6.26 | −6.17 | −10.37 | −1.61 |
| Washington | −4.20 | −4.72 | −13.56 | +6.38 |

The audit independently calculates state rates as summed counts divided by represented population, then applies the DiD weights to the state-year rates. The results reconcile with the production estimates and the coverage counts. [Recomputed estimates](../outputs/cross_state_analysis/mortality_bounds_audit.csv)

## Recompute from the original mortality archive

The audit used the course-provided `US_VitalStatistics.zip`. Its SHA-256 is `1154c225238e078e18f52c911385a4343b9ed53bc6e43b90543be961c32b6bc1`, as recorded in the [county-panel audit](../outputs/county_panel/panel_audit.json). Use the original course archive and the public [SPPD replication input](https://github.com/SPPDindex/SPPD-State-Policy-Index/blob/main/SPPD_V1_3.1.dta). The SPPD checksum matches the [policy audit](../outputs/state_policy/state_policy_audit.json). The replay starts from the checked-in prepared shipments, population, and state context files.

With the dependencies installed, run these commands from the repository root after setting the input paths.

```bash
archive=/path/to/US_VitalStatistics.zip
sppd=/path/to/SPPD_V1_3.1.dta
replay=$(mktemp -d)

python src/clean_mortality.py --zip "$archive" --output "$replay/mortality_clean"
python src/build_county_panel.py --mortality-zip "$archive" \
    --population outputs/population_clean/population_county_year.parquet \
    --shipments-dir outputs/shipments_clean_final --output "$replay/county_panel"
python src/merge_state_policies.py --sppd "$sppd" \
    --county-panel "$replay/county_panel/county_year.parquet" --output "$replay/state_policy"
ln -s "$PWD/outputs/state_context" "$replay/state_context"
python src/analyze_policy.py --inputs "$replay" --treated 12 --intervention 2010 --output "$replay/florida_analysis"
python src/analyze_policy.py --inputs "$replay" --treated 53 --intervention 2012 --output "$replay/washington_analysis"
python src/cross_state_robustness.py --inputs "$replay" --output "$replay/cross_state"
python src/audit_mortality_missingness.py --inputs "$replay" --output "$replay/cross_state"
```

The replay matched every value in the 30,796-row cleaned mortality table, the 31,130-row county panel, the 510-row state policy table, and the 31,130-row policy-joined county panel. Both states' estimate and coverage CSVs, the robustness matrix, and both audit CSVs matched byte for byte.

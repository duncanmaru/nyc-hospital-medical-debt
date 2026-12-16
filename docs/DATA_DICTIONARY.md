# Data dictionary

All files are UTF-8 CSV with a header row. Blank cells mean "not filed" or "not in this group",
never zero. Money is in US dollars unless the column name ends in `_musd` ($ millions).
Percentages are 0 to 100.

## Common columns

| Column | Meaning |
|--------|---------|
| `opcert` | NYS operating certificate number. One row per certificate; a certificate can cover several campuses. Blank for one Lown hospital (NYP Brooklyn Methodist) whose 2019 entry is not matched to a 2024 certificate. |
| `hospital` | Display name used in the charts. |
| `group` | `NYC Health + Hospitals`, `Other safety net` or `Not safety net` (see `docs/METHODS.md`). |

## `data/1_proportional_share_index_2024.csv` — question 1 (32 hospitals)

| Column | Meaning |
|--------|---------|
| `psi` | Proportional Share Index, 2 decimals. 1.0 is a fair share. |
| `medicaid_selfpay_discharges` | SPARCS 2024 inpatient discharges with Medicaid or Self-Pay as primary payer. |
| `medicaid_discharges` | Of those, Medicaid. |
| `selfpay_discharges` | Of those, Self-Pay (uninsured). |
| `all_discharges` | All SPARCS 2024 inpatient discharges under the certificate. |
| `share_of_nyc_medicaid_selfpay_pct` | Hospital's share of the NYC total of Medicaid + Self-Pay discharges. |
| `beds` | Certified beds (total beds where certified is blank), 2024 cost report. |
| `share_of_nyc_beds_pct` | Hospital's share of NYC beds in the same market. |

## `data/2_free_care_share_of_operating_expenses_2024.csv` — question 2 (36)

| Column | Meaning |
|--------|---------|
| `pct` | `uninsured_pct` + `insured_pct`. |
| `uninsured_pct` | Cost of charity care for uninsured patients ÷ operating expenses. |
| `insured_pct` | Cost of help with insured patients' deductibles and copays ÷ operating expenses. |
| `charity_care_cost_uninsured_usd` | Exhibit 49 line 123, column 1. |
| `charity_care_cost_insured_usd` | Exhibit 49 line 123, column 2. |
| `operating_expenses_usd` | Total operating expenses. |

## `data/3_unpaid_bills_forgiven_vs_written_off_2024.csv` — question 3 (36)

| Column | Meaning |
|--------|---------|
| `forgiven_pct` | Charity care cost ÷ (charity care cost + non-Medicare bad debt cost). |
| `written_off_pct` | 100 − `forgiven_pct`. |
| `charity_care_cost_usd` | Exhibit 49 line 123, all patients. |
| `bad_debt_cost_non_medicare_usd` | Exhibit 49 line 129, all patients. |

## `data/4_financial_aid_denied_pending_incomplete_2024.csv` — question 4 (37)

| Column | Meaning |
|--------|---------|
| `not_approved_pct` | (applications − approved) ÷ applications. |
| `denied_pct`, `pending_pct`, `incomplete_pct` | Each ÷ applications. |
| `not_broken_out_pct` | Not approved but not filed as denied, pending or incomplete. 0 for every hospital in 2024. |
| `applications`, `approved`, `denied`, `pending`, `incomplete` | Counts from Exhibit 50, all-county total. Blank = line left blank in the filing. |

## `data/5_lown_fair_share_spending_2019.csv` — question 5 (21)

| Column | Meaning |
|--------|---------|
| `lown_name` | Hospital name as Lown published it. |
| `fair_share_musd` | Community investment − tax exemption value, $ millions. Negative = deficit. |
| `tax_exemption_musd` | Lown's estimate of the value of the tax exemption, $ millions. |
| `community_investment_musd` | Lown's community investment, $ millions. |

## `data/hospital_groups.csv` (40)

| Column | Meaning |
|--------|---------|
| `specialty` | `True` for specialty hospitals left out of question 1. |
| `note` | Why a hospital's group needs a word: a safety-net campus inside the certificate, or not on the safety-net list. |

## `data/icr_raw_values_2022_audited_2024_reported.csv` (80 = 40 hospitals × 2 years)

Raw cost report values from `sql/1_icr_by_hospital_2024_reported_2022_audited.sql`.

| Column | Meaning |
|--------|---------|
| `year`, `basis` | `2024 reported` (as filed, unaudited) or `2022 audited`. Never mix. |
| `cc_unins`, `cc_ins`, `cc_total` | Exhibit 49 line 123 cost of charity care: uninsured (class 4805), insured cost-sharing (4806), total (4804). |
| `opex` | Total operating expenses (Exhibit 26, class 308 line 25). |
| `mcaid_dc`, `total_dc` | Exhibit 32 discharges: Medicaid subtotal (class 270 line 270) and total (line 211). Not used in the five measures. |
| `applied`, `approved`, `denied`, `pending`, `incomplete` | Exhibit 50 financial aid counts. |

## `datawrapper/chart*.csv`

Made from the files above by `build/datawrapper_csvs.py`, sorted as shown in the charts.
Datawrapper colors stacked bars by column, so each group gets its own columns and a hospital has
values only in its group's columns. The column names (for example `H+H: uninsured`) are the
legend labels.

| File | Columns after `Hospital` |
|------|--------------------------|
| `chart1_share_of_medicaid_uninsured_2024.csv` | PSI, one column per group |
| `chart2_free_care_2024.csv` | `uninsured` and `insured copays` per group, % of operating spending, 1 decimal |
| `chart3_forgiven_vs_written_off_2024.csv` | `forgiven` and `written off` per group, % |
| `chart4_aid_denied_pending_incomplete_2024.csv` | `denied`, `pending` and `incomplete` per group, % of applications |
| `chart5_lown_fair_share_2019.csv` | Fair share in $ millions, `Other safety net` and `Not safety net` (H+H is not scored), 1 decimal |

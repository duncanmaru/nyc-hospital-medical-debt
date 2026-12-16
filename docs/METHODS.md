# Methods

How each of the five measures is defined, which hospitals are in it, and what to keep in mind
when reading it. Code references point to `build/build3.py`.

## Hospitals and groups

- **Unit.** One row per NYS operating certificate (`opcert`) in the five boroughs. A certificate
  can cover more than one campus, and the cost report is filed for the whole certificate.
- **Groups.** From the DOHMH safety-net hospital list:
  - *NYC Health + Hospitals* (11 certificates): the public system and the benchmark.
  - *Other safety net* (17): on the list, not H+H.
  - *Not safety net*: everything else.
- **Mixed certificates.** Five "not safety net" certificates include a campus that is on the
  safety-net list: Mount Sinai Hospital (Mount Sinai Queens), Mount Sinai West and Morningside
  (Mount Sinai Morningside), NewYork-Presbyterian (NYP Allen), NYU Langone (NYU Langone
  Brooklyn) and Long Island Jewish (LIJ Forest Hills). They are grouped by their main campus;
  the `note` column of `data/hospital_groups.csv` says which.
- **Specialty hospitals** (hospice, long-term acute, orthopedic, cancer, eye, psychiatric,
  research): Calvary, Henry J. Carter (NYC H+H), Hospital for Special Surgery, Memorial Sloan
  Kettering, NY Eye and Ear (Mount Sinai), Gracie Square and Rockefeller University Hospital.
  They are left out of question 1 only, as in the published PSI method.
- **Benchmark.** H+H in every chart. The lead-in page and the summary tiles show each group's
  median hospital.

## 1. Serving their share of Medicaid and uninsured patients? (2024)

**Proportional Share Index (PSI)**

```
PSI = (hospital's Medicaid + self-pay discharges ÷ NYC total Medicaid + self-pay discharges)
      ÷ (hospital's beds ÷ NYC total beds)
```

- **Discharges:** SPARCS 2024 inpatient discharges in the five boroughs, by operating
  certificate, where the primary payer is Medicaid or Self-Pay (self-pay stands in for
  uninsured). Query: `sql/4_psi_sparcs_2024.sql`.
- **Beds:** certified beds from the 2024 cost report, or total beds where certified beds are blank.
- **Market:** general acute hospitals that appear in both SPARCS and the cost report. Both
  totals are over this same set. Specialty hospitals are left out. Mount Sinai Brooklyn has no
  SPARCS rows under its own certificate, so it is not shown.
- **Reading it:** 1.0 is a fair share. A hospital with 5% of the city's beds and 5% of these
  stays scores 1.0; below 1.0 means it serves fewer than its size suggests.
- **Caveats:** inpatient stays only. Primary payer only. A multi-campus certificate is scored as one.
- **Method:** Maru et al., "Measuring equitable care in multi-hospital markets," *Health Affairs
  Scholar*, 2025.

## 2. Giving free care to patients who can't pay? (2024)

```
Free care % = (Exhibit 49 line 123, column 1 uninsured + column 2 insured) ÷ total operating expenses
```

- **Source:** NY Institutional Cost Report 2024 as filed.
  - Exhibit 49, all patients, line 123, cost of charity care: column 1 is uninsured patients
    (class 4805), column 2 is insured patients' deductibles and copays (class 4806).
  - Total operating expenses from the same report (Exhibit 26, class 308 line 25; the line is
    still to be confirmed).
  - Query: `sql/1_icr_by_hospital_2024_reported_2022_audited.sql`.
- **Valued at cost**, not charges.
- **Left out** (nothing filed on line 123): Calvary, Henry J. Carter (NYC H+H), Mount Sinai
  Brooklyn and Rockefeller University Hospital.
- **Caveat:** multi-campus systems file one report for all campuses.

## 3. Forgiving unpaid bills, or writing them off as bad debt? (2024)

```
Forgiven % = line 123 cost of charity care ÷ (line 123 + line 129 cost of non-Medicare bad debt)
Written off % = 100 − forgiven %
```

- **Source:** NY Institutional Cost Report 2024 as filed, Exhibit 49, all patients (class 4804).
  Query: `sql/6_icr_forgiven_vs_bad_debt_2024.sql`.
- **Left out:**
  - The rule: no charity care line, negative bad debt, or under $1M in the two lines combined.
  - Hospitals: Calvary, Henry J. Carter (NYC H+H), Mount Sinai Brooklyn and Rockefeller University Hospital.
- **Medicare bad debt is not counted.** Medicare partly repays it.
- **Read it with question 4.** Collecting harder lowers bad debt and so raises this share.
  Hospitals with wealthier patients also tend to have less bad debt.

## 4. Denying or stalling financial assistance? (2024)

```
Not approved % = (applications − approved) ÷ applications
               = denied % + pending % + incomplete %
```

- **Source:** NY Institutional Cost Report 2024 as filed, Exhibit 50 (Patient Financial Aid
  Report), all-county total.
- **Pending and incomplete** are counted at year end.
- **Check:** for every hospital shown, denied + pending + incomplete equals applications minus
  approved. The `not_broken_out_pct` column is 0 throughout.
- **Left out** (no applications or no approved count): Harlem (NYC H+H), Gracie Square and
  Rockefeller University Hospital.
- **Caveats:**
  - Nine hospitals report every application approved (0%). Several of them leave the denied,
    pending and incomplete lines blank. That may reflect how they fill in the form rather than
    what happened.
  - Very small counts swing widely. The `applications` column gives the count.

## 5. Giving back as much as their tax breaks are worth? (2019)

```
Fair share = community investment − value of tax exemption   ($ millions; below zero is a deficit)
```

- **Source:** Lown Institute, "Are NYC hospitals earning their tax breaks?" (November 2022),
  2019 data from IRS Form 990 Schedule H and Lown's tax estimates. The figures are reproduced
  as published, not recalculated. They are typed in `build/lown_nyc_2019.py`.
- **Who is scored:** private nonprofits only. H+H is public and gets no tax break, so the
  benchmark is break even at $0.
- **What Lown counts:**
  - *Community investment:* financial assistance at cost, community health programs,
    subsidized services, cash gifts and community building. It leaves out Medicaid shortfall,
    research and teaching.
  - *Tax exemption:* federal, state and local taxes, tax-exempt bonds and donations.
- **Names:** Mount Sinai West and Morningside was Mount Sinai St. Luke's and Roosevelt in 2019.
- **Caveat:** Lown's figures change from year to year. Its newest national edition (2023 data)
  puts NYU Langone at −$294M and NewYork-Presbyterian at −$248M.
- **Chart 5 file:** values are rounded to one decimal. Lenox Hill's +$0.254M shows as 0.3.

## Data status

- **2024 cost report values** are as filed by hospitals and not yet audited by NYS DOH.
- **2022 audited values** are in `data/icr_raw_values_2022_audited_2024_reported.csv` for
  comparison.
- **Never mix the two bases** in one measure.

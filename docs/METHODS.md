# Methods

How each of the four measures is defined, which hospitals are in it, and what to keep in mind
when reading it. Code references point to `build/build3.py`. For a short, plain-language version
with each measure's strengths, limits and better data, see the [Notes tab](https://nychealthsystems.github.io/nyc-hospital-medical-debt/notes.html).

## Hospitals and groups

- **Unit.** One row per NYS operating certificate (`opcert`) in the five boroughs. A certificate
  can cover more than one campus, and the cost report is filed for the whole certificate.
- **Groups.** From the DOHMH safety-net hospital list:
  - *NYC Health + Hospitals* (11 certificates): the public system.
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
  They are left out of question 3 only, as in the published PSI method.
- **Benchmarks.** Each chart marks a proposed benchmark with a dashed line: 10% or fewer (question 1),
  5% (question 2), 1.0 (question 3) and $0 (question 4). These are simple estimates for
  discussion, not standards. Best performers are on top in every chart. The lead-in page of the
  printable version shows each group's median hospital against the benchmark.

## 1. Denying or stalling financial assistance? (2024)

**Why it matters:** New York law already requires hospitals to offer financial assistance. Debt still builds when hospitals don't screen patients and bill people who qualify.

```
Not approved % = (applications − approved) ÷ applications
               = denied % + pending % + incomplete %
```

- **Source:** NY Institutional Cost Report 2024 (audited), Exhibit 50 (Patient Financial Aid
  Report), all-county total.
- **Benchmark:** 10% or fewer.
- **Pending and incomplete** are counted at year end.
- **Not used yet:** Exhibit 50 line 7 reports the Medicaid applications each hospital helped
  patients file, and their outcomes.
- **Check:** for every hospital shown, denied + pending + incomplete equals applications minus
  approved. The `not_broken_out_pct` column is 0 throughout.
- **Left out** (no applications or no approved count): Harlem (NYC H+H), Gracie Square and
  Rockefeller University Hospital.
- **Not shown in the chart:** NYC Health + Hospitals facilities, and hospitals that reported
  nothing denied, pending or incomplete (Jamaica, Flushing, Richmond University, St. John's
  Episcopal, SBH Health System, SUNY Downstate). Their figures stay in the data file.
- **Caveats:**
  - Nine hospitals report every application approved (0%). Several of them leave the denied,
    pending and incomplete lines blank. That may reflect how they fill in the form rather than
    what happened.
  - Very small counts swing widely. The `applications` column gives the count.

## 2. Giving free care to patients who can't pay? (2024)

```
Free care % = (Exhibit 49 line 123, column 1 uninsured + column 2 insured) ÷ total operating expenses
```

- **Source:** NY Institutional Cost Report 2024 (audited).
  - Exhibit 49, all patients, line 123, cost of charity care: column 1 is uninsured patients
    (class 4805), column 2 is insured patients' deductibles and copays (class 4806).
  - Total operating expenses from the same report (Exhibit 26, class 308 line 25). For all 40
    NYC filers in 2024 it equals total operating expenses on the statement of revenue and
    expenses (class 285 line 6), about $70 billion citywide.
  - Query: `sql/1_icr_by_hospital_2024_2022_audited.sql`.
- **Benchmark:** 5% or more.
- **Valued at cost**, not charges.
- **Left out** (nothing filed on line 123): Calvary, Henry J. Carter (NYC H+H), Mount Sinai
  Brooklyn and Rockefeller University Hospital.
- **Caveat:** multi-campus systems file one report for all campuses.

## 3. Treating their share of patients who can't pay? (2024)

**Why it matters:** Medicaid prevents medical debt. Uninsured NYC adults are nearly 3 times as likely as
adults with public coverage to owe over $500 in medical bills (NYC Health Department, JAMA Network Open
2026). A hospital that treats its share of Medicaid and uninsured patients, and helps them enroll,
prevents that debt.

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
- **Benchmark:** 1.0 or more.
- **Reading it:** 1.0 is a fair share. A hospital with 5% of the city's beds and 5% of these
  stays scores 1.0; below 1.0 means it serves fewer than its size suggests.
- **Caveats:** inpatient stays only. Primary payer only. A multi-campus certificate is scored as one.
- **Method:** Maru et al., "Measuring equitable care in multi-hospital markets," *Health Affairs
  Scholar*, 2025.

## 4. Providing care worth at least their tax break? (2023)

**Why it matters:** Nonprofit hospitals get their tax break in return for caring for their community,
starting with patients who can't pay. The two furthest below $0, NYU Langone (−$294M) and
NewYork-Presbyterian (−$248M), fall short by over $540M together, and both have a PSI below 1.0
in 2024 (0.8 and 0.7). The two measures come from different years (2023 and 2024).

```
Fair share = spending on care and services for the community − value of tax exemption
             ($ millions; below zero means less care than its fair share)
```

- **Source:** Lown Institute, [Fair Share Spending, 2026](https://lownhospitalsindex.org/hospital-fair-share-spending-2026/),
  fiscal year 2023 data from IRS Form 990 Schedule H, Medicare cost reports and local property
  assessments. The figures are reproduced as published in Lown's hospital table (read Dec 16, 2026),
  not recalculated. They are typed in `build/lown_nyc_2026.py`.
- **Who is scored:** every NYC hospital on the dashboard list that Lown scores (26). H+H and SUNY
  Downstate are public and have no tax exemption, so they are not scored. Lown does not list NYP
  Brooklyn Methodist or Rockefeller University Hospital separately. The proposed benchmark is $0
  (at least a fair share).
- **What Lown counts:**
  - *Community investment:* financial assistance at cost (not bad debt), subsidized services,
    community health programs, cash gifts and community building. It leaves out Medicaid
    shortfall, research and teaching.
  - *Tax exemption:* federal and state income tax, sales tax, property tax, tax-exempt bonds,
    tax-exempt donations and federal unemployment tax.
  - *Systems:* where a system files one Form 990, Lown splits community investment across its
    hospitals by each hospital's share of the system's financial assistance.
- **Names:** Lown lists NYU Langone as "Tisch Hospital", Montefiore as "Montefiore Hospital Moses
  Campus", Brookdale as "One Brooklyn Health" and Mount Sinai West and Morningside as "Mount Sinai
  Morningside-West".
- **Earlier data:** this chart used Lown's NYC analysis of 2019 data ("Are NYC hospitals earning
  their tax breaks?", November 2022, 21 hospitals) until Dec 16, 2026. That version is in the git
  history and `build/lown_nyc_2019.py`.
- **Chart 4 file:** values are rounded to one decimal; the charts show whole millions. Mount Sinai Hospital is −$0.23M, which the charts show as −<$1M.

## Data status

- **2024 cost report values** are audited. They replaced the as-filed values on December 17, 2026;
  `docs/AUDIT_CHANGES.md` lists what moved.
- **2022 audited values** are in `data/icr_raw_values_2022_2024_audited.csv` for
  comparison.
- **Never mix the two bases** in one measure.

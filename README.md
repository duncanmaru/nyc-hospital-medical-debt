# Medical Debt Prevention Dashboard Draft

> **Draft for discussion, not for distribution.** This is a working mockup of a by-hospital
> dashboard. The 2024 cost report figures are the audited versions, loaded December 17, 2026.
> Numbers and wording will change.

**Live dashboard:** [https://nychealthsystems.github.io/nyc-hospital-medical-debt/](https://nychealthsystems.github.io/nyc-hospital-medical-debt/): a Summary tab, one tab per question, and a [Notes tab](https://nychealthsystems.github.io/nyc-hospital-medical-debt/#notes)
(data sources, strengths, limits and better data for each question). The Print button prints every tab.

**Why now:** Over 750,000 New Yorkers, about 1 in 8 adults, carry medical debt (NYC Health Department). Under H.R. 1,
nearly 1 million New Yorkers are expected to lose Medicaid or Essential Plan coverage (NYS Comptroller,
Dec 2025), and uninsured adults are nearly 3 times as likely to carry medical debt (NYC Health Department,
JAMA Network Open 2026). Hospitals can work with public health to prevent medical debt: improve their
financial assistance practices, provide more care to the uninsured, and use their large public subsidies
to make health care more affordable for all.

A four-question dashboard on what New York City hospitals do to keep patients out of medical
debt. It sits under the healthcare affordability agenda, medical debt prevention pillar. The
questions ask whether each hospital meets its obligations to patients who can't pay:

| # | Question | Measure | Year | Benchmark |
|---|----------|---------|------|-----------|
| 1 | Denying or stalling financial assistance? | Financial assistance applications denied, left pending or incomplete, as a % of all applications. | 2024 | 10% or fewer |
| 2 | Giving free care to patients who can't pay? | Cost of free and discounted care as a % of operating spending, split into uninsured patients and insured patients' deductibles and copays. | 2024 | 5% or more |
| 3 | Treating their share of patients who can't pay? | Proportional Share Index (PSI): share of the city's Medicaid and uninsured inpatient stays ÷ share of the city's beds. 1.0 is a fair share. | 2024 | 1.0 or more |
| 4 | Providing care worth at least their tax break? | Lown Institute fair share: spending on care and services for the community minus the hospital's fair share (the value of its tax exemption), $ millions. Below zero means less than the tax break is worth. | 2023 | $0 or more |

**Benchmarks and order.** Each chart puts the best performers on top and marks a proposed
benchmark with a dashed line: 10% or fewer, 5%, 1.0, and $0. These are simple estimates for
discussion, not standards. Hospitals are colored in three groups, using the DOHMH safety-net hospital list:

| Group | Color | Lighter tints (stacked parts) |
|-------|-------|-------------------------------|
| NYC Health + Hospitals | `#257de0` blue | `#7fb1ec`, `#c3dbf6` |
| Other safety net | `#00a383` green | `#5fcdb5`, `#b0e7da` |
| Not safety net | `#5d6672` gray | `#9ba2ab`, `#d3d7dc` |

## What's in this repository

```
index.html                  The dashboard: Summary, one tab per question (embedded Datawrapper chart), Notes; Print prints all tabs
printable.html              The earlier one-file printable mockup (lead-in + one letter page per question, SVG charts)
charts.html, notes.html,    Old links; they forward to the matching tab of index.html
  methods.html
data/                       One tidy file per question, plus hospital groups and raw cost report values.
                            File numbers follow the first draft's order (1 = PSI, 3 = financial assistance).
datawrapper/                The exact files behind the four Datawrapper charts, and the chart specs
  CHARTS.md                 Titles, descriptions, notes, sources and colors for each chart
build/                      Python that turns the query results into data/, datawrapper/, index.html and printable.html
  site.py, notes_body.html  The dashboard layout and the Notes tab text (edit notes_body.html to change the Notes tab)
sql/                        The queries that pulled the source data
docs/
  METHODS.md                Definitions, formulas, inclusion rules and caveats for each question
  DATA_DICTIONARY.md        Every column in every file
  AUDIT_CHANGES.md          What changed when the 2024 cost reports switched to the audited versions
```

## Datawrapper charts

Four charts, one per question, built in Datawrapper from the files in `datawrapper/`. All four are
published, and each question tab of [`index.html`](https://nychealthsystems.github.io/nyc-hospital-medical-debt/) embeds one, served by GitHub Pages. When printing,
each tab shows Datawrapper's static image of the chart (`https://datawrapper.dwcdn.net/<id>/full.png`) instead.
See [`datawrapper/CHARTS.md`](datawrapper/CHARTS.md) for every
setting, so the charts can be rebuilt or restyled the same way.

## Rebuild

Python 3, standard library only.

```
python build/build3.py            # data/*.csv and build/chart_data3.json
python build/page3.py             # index.html (dashboard), printable.html, and the old-link forwards
python build/datawrapper_csvs.py  # datawrapper/chart*.csv
```

The source numbers are copied into `build/icr_raw.py`, `build/v2_raw.py` and
`build/lown_nyc_2026.py` (Lown figures, read from Lown's public table), so the build runs without a database. To refresh
them, run the queries in `sql/` against the "health" database in GrayTrail (NY Institutional
Cost Reports and SPARCS) and update those three files.

## Sources

- **NY Institutional Cost Reports (ICR), 2024**, audited: Exhibit 49 (cost
  of charity care), Exhibit 50 (Patient Financial Aid Report), operating expenses
  and bed counts. 2022 audited values are kept in `data/` for comparison.
- **SPARCS 2024** inpatient discharges in the five boroughs, by primary payer.
- **Lown Institute**, "[Fair Share Spending, 2026](https://lownhospitalsindex.org/hospital-fair-share-spending-2026/)",
  fiscal year 2023 data, reproduced as published from its hospital table.
- **PSI method**: Maru et al., "Measuring equitable care in multi-hospital markets," *Health
  Affairs Scholar*, 2025.

## What these four can't show yet

- Medical debt itself, which needs court records and surveys.
- State indigent care pool money next to the free care it pays for.
- Audited 2024 figures, and proof that hospitals fill in the cost report the same way.

See [`docs/METHODS.md`](docs/METHODS.md) for the caveats on each question, and the
[Notes tab](https://nychealthsystems.github.io/nyc-hospital-medical-debt/#notes) for new or better data that could fill these gaps.

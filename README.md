# How NYC hospitals prevent medical debt

> **Draft for discussion, not for distribution.** This is a working mockup of a by-hospital
> dashboard. The 2024 cost report figures are as filed by hospitals and have not yet been
> audited by the NYS Department of Health. Numbers and wording will change.

A five-question dashboard on what New York City hospitals do to keep patients out of medical
debt. It sits under the healthcare affordability agenda, medical debt prevention pillar. The
questions follow a patient's path, from who a hospital serves to what it gives back:

| # | Question | Measure | Year | Benchmark |
|---|----------|---------|------|-----------|
| 1 | Serving their share of Medicaid and uninsured patients? | Proportional Share Index (PSI): share of the city's Medicaid and uninsured inpatient stays ÷ share of the city's beds. 1.0 is a fair share. | 2024 | 1.0, and H+H |
| 2 | Giving free care to patients who can't pay? | Cost of free and discounted care as a % of operating spending, split into uninsured patients and insured patients' deductibles and copays. | 2024 | H+H |
| 3 | Forgiving unpaid bills, or writing them off as bad debt? | Of the cost of bills patients did not pay, the % forgiven as financial assistance rather than written off as bad debt. | 2024 | H+H |
| 4 | Denying or stalling financial assistance? | Financial assistance applications denied, left pending or incomplete, as a % of all applications. | 2024 | H+H |
| 5 | Giving back as much as their tax breaks are worth? | Lown Institute fair share: community spending minus the value of the tax exemption, $ millions. Below zero is a deficit. | 2019 | Break even at $0, like H+H (public, no tax break) |

**Benchmark.** NYC Health + Hospitals (H+H), the city's public system, is the benchmark in every
chart. Hospitals are colored in three groups, using the DOHMH safety-net hospital list:

| Group | Color | Lighter tints (stacked parts) |
|-------|-------|-------------------------------|
| NYC Health + Hospitals | `#257de0` blue | `#7fb1ec`, `#c3dbf6` |
| Other safety net | `#00a383` green | `#5fcdb5`, `#b0e7da` |
| Not safety net | `#5d6672` gray | `#9ba2ab`, `#d3d7dc` |

## What's in this repository

```
index.html                  The dashboard as one printable page (6 pages: lead-in + one per question)
charts.html                 One web page that embeds the five published Datawrapper charts
data/                       One tidy file per question, plus hospital groups and raw cost report values
datawrapper/                The exact files behind the five Datawrapper charts, and the chart specs
  CHARTS.md                 Titles, descriptions, notes, sources and colors for each chart
build/                      Python that turns the query results into data/, datawrapper/ and index.html
sql/                        The queries that pulled the source data
docs/
  METHODS.md                Definitions, formulas, inclusion rules and caveats for each question
  DATA_DICTIONARY.md        Every column in every file
```

## Datawrapper charts

Five charts, one per question, built in Datawrapper from the files in `datawrapper/`. All five are
published, and [`charts.html`](charts.html) embeds them on one page; serve the repository with
GitHub Pages to get a single link. Each page of `index.html` also links to its interactive chart.
See [`datawrapper/CHARTS.md`](datawrapper/CHARTS.md) for every
setting, so the charts can be rebuilt or restyled the same way.

## Rebuild

Python 3, standard library only.

```
python build/build3.py            # data/*.csv and build/chart_data3.json
python build/page3.py             # index.html
python build/datawrapper_csvs.py  # datawrapper/chart*.csv
```

The source numbers are copied into `build/icr_raw.py`, `build/v2_raw.py` and
`build/lown_nyc_2019.py` from query results, so the build runs without a database. To refresh
them, run the queries in `sql/` against the "health" database in GrayTrail (NY Institutional
Cost Reports and SPARCS) and update those three files.

## Sources

- **NY Institutional Cost Reports (ICR), 2024**, as filed and not yet audited: Exhibit 49 (cost
  of charity care and bad debt), Exhibit 50 (Patient Financial Aid Report), operating expenses
  and bed counts. 2022 audited values are kept in `data/` for comparison.
- **SPARCS 2024** inpatient discharges in the five boroughs, by primary payer.
- **Lown Institute**, "[Are NYC hospitals earning their tax breaks?](https://lowninstitute.org/projects/are-nyc-hospitals-earning-their-tax-breaks/)"
  (November 2022), 2019 data, reproduced as published.
- **PSI method**: Maru et al., "Measuring equitable care in multi-hospital markets," *Health
  Affairs Scholar*, 2025.

## What these five can't show yet

- Medical debt itself. Bad debt on a cost report is not patients in debt; that needs court
  records and surveys.
- Lown's fair share for 2024, and state indigent care pool money next to the free care it pays for.
- Audited 2024 figures, and proof that hospitals fill in the cost report the same way.

See [`docs/METHODS.md`](docs/METHODS.md) for the caveats on each question.

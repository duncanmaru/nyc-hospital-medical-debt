# Datawrapper charts

Four charts, one per question, built in Datawrapper from the `chart*.csv` files in this folder.
All four are published. Anyone with a link can open them; Datawrapper does not list them
publicly. Each chart carries the note "Draft for discussion, not for distribution."

| # | Chart | Link |
|---|-------|------|
| 1 | Denying or stalling financial assistance? | https://datawrapper.dwcdn.net/8IoC0/10/ |
| 2 | Giving free care to patients who can't pay? | https://datawrapper.dwcdn.net/l8mcl/5/ |
| 3 | Treating their share of patients who can't pay? | https://datawrapper.dwcdn.net/Sthr9/7/ |
| 4 | Providing care worth at least their tax break? | https://datawrapper.dwcdn.net/reeIS/8/ |

Each question tab of [`../index.html`](../index.html) embeds one chart. When a chart is republished,
Datawrapper may bump the version number in its link (`/1/`, `/2/`, ...); copy the newest link from
its Publish step into the `DW` dictionary in `build/page3.py` and rebuild. The Print button uses each
chart's static image (`full.png`), which always shows the latest published version.

## Shared settings

| Setting | Value |
|---------|-------|
| Chart type | Stacked bars (Datawrapper "Stacked Bars") |
| Width | 600 px |
| Number format | `0%` on charts 1 and 2; `0.0` (one decimal) on the PSI chart; chart 4 totals use custom `$0` with `M` appended to both data columns in Check & Describe |
| Totals | Shown after the bars (free care and financial assistance charts, where a bar has more than one part) |
| Legend | One entry per column, using the column names |
| Notes | Year and unit first, then caveats, ending "Draft for discussion, not for distribution." |
| Order | Best performers on top |
| Benchmark | Dashed 2 px `#2e2e2e` line (Annotate > Highlight range, type Line) plus a bold label "Benchmark: ..." beside it: 10%, 5%, 1.0, $0 |

**Colors.** Each group has one hue; the parts of a stacked bar step from dark to light.

| Group | 1st part | 2nd part | 3rd part |
|-------|----------|----------|----------|
| NYC Health + Hospitals | `#257de0` | `#7fb1ec` | `#c3dbf6` |
| Other safety net | `#00a383` | `#5fcdb5` | `#b0e7da` |
| Not safety net | `#5d6672` | `#9ba2ab` | `#d3d7dc` |

Order of parts: free care uninsured, insured copays; financial assistance denied, pending, incomplete.
The PSI and Lown charts have one part per group and use the first color.

## 1. Denying or stalling financial assistance?

- **Datawrapper ID:** `8IoC0`
- **Data:** `chart3_aid_denied_pending_incomplete_2024.csv`, 21 hospitals, lowest first (best on top). Leaves out NYC H+H and hospitals that reported nothing denied, pending or incomplete
- **Description:** New York law already requires hospitals to offer financial assistance. Debt still builds when hospitals don't screen patients and bill people who qualify. Financial assistance applications denied, pending or incomplete, % of all applications.
  Dashed line: benchmark of 10% or fewer.
- **Notes:** 2024. Not shown: NYC Health + Hospitals, and hospitals that reported nothing denied,
  pending or incomplete. Draft for discussion, not for distribution.
- **Source:** NY Institutional Cost Reports 2024 (Exhibit 50), audited

## 2. Giving free care to patients who can't pay?

- **Datawrapper ID:** `l8mcl`
- **Data:** `chart2_free_care_2024.csv`, 36 hospitals, highest total first
- **Description:** Cost of free and discounted care, % of operating spending. Darker: uninsured; lighter:
  insured patients' bills. Dashed line: benchmark of 5%.
- **Notes:** 2024. Draft for discussion, not for distribution.
- **Source:** NY Institutional Cost Reports 2024 (Exhibit 49), audited

## 3. Treating their share of patients who can't pay?

- **Datawrapper ID:** `Sthr9`
- **Data:** `chart1_share_of_medicaid_uninsured_2024.csv`, 32 hospitals, highest first
- **Description:** Medicaid prevents medical debt: uninsured NYC adults are nearly 3 times as likely as
  adults with public coverage to owe over $500 in medical bills (JAMA Network Open 2026). Share of the
  city's Medicaid and uninsured inpatient stays ÷ share of its beds. Dashed line: benchmark of 1.0, a fair share.
- **Notes:** 2024. General hospitals in NYC. Draft for discussion, not for distribution.
- **Source:** NYS SPARCS 2024 discharges; NY Institutional Cost Reports 2024, audited (beds)

## 4. Providing care worth at least their tax break?

- **Datawrapper ID:** `reeIS`
- **Data:** `chart4_lown_fair_share_2023.csv`, 26 private nonprofits, highest first (best on top)
- **Layout:** values below zero run left of the $0 line, so the bars diverge around $0.
  Value labels off, totals shown after the bars.
- **Description:** Nonprofit hospitals get their tax break in return for caring for their community, starting
  with patients who can't pay. Spending on care and services for the community minus the value of the tax exemption
  (Lown Institute fair share), $ millions. Below zero means less than the tax break is worth.
  Dashed line: benchmark of $0.
- **Notes:** 2023 (Lown's 2026 report). Lown scores private nonprofits only, so public NYC Health + Hospitals is not shown.
  Draft for discussion, not for distribution. (Lown's definitions are in `docs/METHODS.md`.)
- **Source:** Lown Institute, Fair Share Spending 2026 (2023 data), reproduced as published

## Dropped chart

A fifth chart on unpaid bills forgiven versus written off as bad debt (Datawrapper `0VKHk`) was
dropped on Dec 16, 2026 because it read as confusing. It is no longer linked from the dashboard.

## Rebuilding a chart

1. In Datawrapper, create a chart and paste the CSV (or link it to the raw file on GitHub).
2. Chart type: Stacked Bars.
3. Refine: number format `0%` (charts 1 and 2), `0.0` (PSI chart), custom `$0` plus an `M` column append (chart 4); turn totals on and place them after the bars; customize colors
   with the table above.
4. Annotate: copy the title, description, notes and source from this file, then add the
   benchmark line and label (see Shared settings).

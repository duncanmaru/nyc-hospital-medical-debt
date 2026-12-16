# Datawrapper charts

Five charts, one per question, built in Datawrapper from the `chart*.csv` files in this folder.
All five are published. Anyone with a link can open them; Datawrapper does not list them
publicly. Each chart carries the note "Draft for discussion, not for distribution."

| # | Chart | Link |
|---|-------|------|
| 1 | Serving their share of Medicaid and uninsured patients? | https://datawrapper.dwcdn.net/Sthr9/1/ |
| 2 | Giving free care to patients who can't pay? | https://datawrapper.dwcdn.net/l8mcl/1/ |
| 3 | Forgiving unpaid bills, or writing them off as bad debt? | https://datawrapper.dwcdn.net/0VKHk/1/ |
| 4 | Denying or stalling financial assistance? | https://datawrapper.dwcdn.net/8IoC0/1/ |
| 5 | Giving back as much as their tax breaks are worth? | https://datawrapper.dwcdn.net/reeIS/1/ |

[`../charts.html`](../charts.html) embeds all five on one page. When a chart is republished,
Datawrapper may bump the version number in its link (`/1/`, `/2/`, ...); copy the newest link from
its Publish step into `charts.html` and `build/page3.py`.

## Shared settings

| Setting | Value |
|---------|-------|
| Chart type | Stacked bars (Datawrapper "Stacked Bars") |
| Width | 600 px |
| Number format | `0.0` (chart 1 shows two decimals, as in the data) |
| Totals | Shown after the bars (charts 2 and 4, where a bar has more than one part) |
| Legend | One entry per column, using the column names |
| Notes | Year and unit first, then caveats, ending "Draft for discussion, not for distribution." |
| Benchmark | Every description ends "Benchmark: NYC Health + Hospitals (H+H)." (chart 5: break even at $0) |

**Colors.** Each group has one hue; the parts of a stacked bar step from dark to light.

| Group | 1st part | 2nd part | 3rd part |
|-------|----------|----------|----------|
| NYC Health + Hospitals | `#257de0` | `#7fb1ec` | `#c3dbf6` |
| Other safety net | `#00a383` | `#5fcdb5` | `#b0e7da` |
| Not safety net | `#5d6672` | `#9ba2ab` | `#d3d7dc` |

Order of parts: chart 2 uninsured, insured copays; chart 3 forgiven, written off; chart 4 denied,
pending, incomplete. Charts 1 and 5 have one part per group and use the first color.

## 1. Serving their share of Medicaid and uninsured patients?

- **Datawrapper ID:** `Sthr9`
- **Data:** `chart1_share_of_medicaid_uninsured_2024.csv`, 32 hospitals, highest first
- **Description:** Each hospital's share of the city's Medicaid and uninsured inpatient stays,
  divided by its share of the city's beds (the Proportional Share Index). 1.0 is a fair share.
  Benchmark: NYC Health + Hospitals (H+H).
- **Notes:** 2024. General acute hospitals in NYC; specialty hospitals excluded. Draft for
  discussion, not for distribution.
- **Source:** NYS SPARCS 2024 discharges; NY Institutional Cost Reports (beds)

## 2. Giving free care to patients who can't pay?

- **Datawrapper ID:** `l8mcl`
- **Data:** `chart2_free_care_2024.csv`, 36 hospitals, highest total first
- **Description:** Cost of free and discounted care, as a share of the hospital's operating
  spending. The darker part is care for uninsured patients; the lighter part is help with insured
  patients' deductibles and copays. Benchmark: NYC Health + Hospitals (H+H).
- **Notes:** 2024, % of operating expenses. Draft for discussion, not for distribution.
- **Source:** NY Institutional Cost Reports 2024 (Exhibit 49)

## 3. Forgiving unpaid bills, or writing them off as bad debt?

- **Datawrapper ID:** `0VKHk`
- **Data:** `chart3_forgiven_vs_written_off_2024.csv`, 36 hospitals, highest forgiven share first
- **Description:** Of the cost of bills patients did not pay, the share the hospital forgave as
  financial assistance rather than wrote off as bad debt. Benchmark: NYC Health + Hospitals (H+H).
- **Notes:** 2024, % of unpaid-bill cost. Medicare bad debt excluded; read alongside question 4.
  Draft for discussion, not for distribution.
- **Source:** NY Institutional Cost Reports 2024 (Exhibit 49)

## 4. Denying or stalling financial assistance?

- **Datawrapper ID:** `8IoC0`
- **Data:** `chart4_aid_denied_pending_incomplete_2024.csv`, 37 hospitals, highest first
- **Description:** Financial assistance applications denied, pending or incomplete, as a share of
  all applications. Benchmark: NYC Health + Hospitals (H+H).
- **Notes:** 2024, % of applications. Pending and incomplete are counted at year end. Hospitals at
  0% report every application approved; some leave these lines blank, which may reflect how they
  fill in the form. Draft for discussion, not for distribution.
- **Source:** NY Institutional Cost Reports 2024 (Exhibit 50), as filed

## 5. Giving back as much as their tax breaks are worth?

- **Datawrapper ID:** `reeIS`
- **Data:** `chart5_lown_fair_share_2019.csv`, 21 private nonprofits, largest deficit first
- **Layout:** values below zero run left of the $0 line, so the bars diverge around break even.
  Value labels off, totals shown after the bars.
- **Description:** The Lown Institute's fair share: what a nonprofit hospital spends on its
  community minus the value of its tax exemption, in millions of dollars. Below zero is a deficit.
  Benchmark: break even at $0, like NYC Health + Hospitals (H+H), which is public and gets no tax
  break.
- **Notes:** 2019, $ millions. Lown scores private nonprofits only. Spending counts financial
  assistance at cost, community health programs, subsidized services, cash gifts and community
  building; it leaves out Medicaid shortfall, research and teaching. Tax exemption counts federal,
  state and local taxes, tax-exempt bonds and donations. Mount Sinai West and Morningside was
  Mount Sinai St. Luke's and Roosevelt in 2019. Draft for discussion, not for distribution.
- **Source:** Lown Institute, "Are NYC hospitals earning their tax breaks?" (Nov 2022), 2019 data,
  reproduced as published

## Rebuilding a chart

1. In Datawrapper, create a chart and paste the CSV (or link it to the raw file on GitHub).
2. Chart type: Stacked Bars.
3. Refine: number format `0.0`; turn totals on and place them after the bars; customize colors
   with the table above.
4. Annotate: copy the title, description, notes and source from this file.

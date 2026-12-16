"""Make the four Datawrapper chart files from the metric files in data/.

Datawrapper colors a stacked bar by column, so each group (and each part of a bar)
gets its own column, and a hospital has values only in its own group's columns.
Run after build3.py:  python build/datawrapper_csvs.py
"""
import csv, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "datawrapper")
GROUPS = [("NYC Health + Hospitals", "H+H"), ("Other safety net", "Other safety net"),
          ("Not safety net", "Not safety net")]


def read(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))


def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} hospitals")


def wide(rows, parts, fmt=lambda v: v):
    """One row per hospital; columns are group x part, blank outside its group."""
    header = ["Hospital"] + [f"{short}: {label}" for _, short in GROUPS for _, label in parts]
    out = []
    for r in rows:
        cells = [r["hospital"]]
        for group, _ in GROUPS:
            for col, _ in parts:
                cells.append(fmt(r[col]) if r["group"] == group else "")
        out.append(cells)
    return header, out


def one_decimal(v):
    return "" if v == "" else f"{float(v):.1f}"


os.makedirs(OUT, exist_ok=True)

# 1. Proportional Share Index: one bar per hospital, one column per group.
r = sorted(read("1_proportional_share_index_2024.csv"), key=lambda x: -float(x["psi"]))
write("chart1_share_of_medicaid_uninsured_2024.csv",
      ["Hospital"] + [g for g, _ in GROUPS],
      [[x["hospital"]] + [x["psi"] if x["group"] == g else "" for g, _ in GROUPS] for x in r])

# 2. Free care: uninsured + insured copays, stacked.
r = sorted(read("2_free_care_share_of_operating_expenses_2024.csv"), key=lambda x: -float(x["pct"]))
write("chart2_free_care_2024.csv",
      *wide(r, [("uninsured_pct", "uninsured"), ("insured_pct", "insured copays")], one_decimal))

# 3. Financial aid applications: denied + pending + incomplete, stacked.
# Leaves out NYC H+H and hospitals that reported nothing denied, pending or incomplete.
r = sorted(read("3_financial_aid_denied_pending_incomplete_2024.csv"), key=lambda x: (float(x["not_approved_pct"]), -float(x.get("applications") or 0)))
r = [x for x in r if x["group"] != "NYC Health + Hospitals"
     and sum(float(x[c] or 0) for c in ("denied_pct", "pending_pct", "incomplete_pct")) > 0]
h, rows = wide(r, [("denied_pct", "denied"), ("pending_pct", "pending"), ("incomplete_pct", "incomplete")])
write("chart3_aid_denied_pending_incomplete_2024.csv", [h[0]] + h[4:], [x[:1] + x[4:] for x in rows])

# 4. Lown fair share: diverging bars around $0. H+H is public, so Lown does not score it.
r = sorted(read("4_lown_fair_share_spending_2019.csv"), key=lambda x: -float(x["fair_share_musd"]))
write("chart4_lown_fair_share_2019.csv", ["Hospital", "Other safety net", "Not safety net"],
      [[x["hospital"]] + [one_decimal(x["fair_share_musd"]) if x["group"] == g else "" for g in ("Other safety net", "Not safety net")] for x in r])

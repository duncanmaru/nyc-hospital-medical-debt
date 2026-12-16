"""v3 data build: four published metrics in patient order (the forgiven-vs-bad-debt measure is still computed but no longer published), with safety-net groups from the DOHMH safety-net hospital list (Dec 15, 2026)."""
import csv, json, statistics, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icr_raw import ROWS, NAMES
from v2_raw import SPARCS, ICR
from lown_nyc_2019 import BD
from lown_nyc_2026 import LOWN
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(OUT, "data"); os.makedirs(D, exist_ok=True)
cols = ["opcert","year","basis","cc_unins","cc_ins","cc_total","opex","mcaid_dc","total_dc","applied","approved","denied","pending","incomplete"]
cur = {r[0]: dict(zip(cols, r)) for r in ROWS if r[1] == 2024}

# Groups from the DOHMH "Safety Net Hospitals" list. One operating certificate can cover several campuses.
HH = {"7002001","7003000","7002009","7000002","7001016","7000008","7002021","7003007","7001009","7001045","7002050"}
SN = {"7000001","7001003","7001024","7001020","7001008","7003001","7003003","7000006","7002002","7001041","7002026",
      "7003010","7001002","7004010","7000014","7001037","7001035"}
MIXED = {"7002024":"includes Mount Sinai Queens (safety net)", "7002032":"includes Mount Sinai Morningside (safety net)",
         "7002054":"includes NYP Allen (safety net)", "7002053":"includes NYU Langone Brooklyn (safety net)",
         "7003004":"includes LIJ Forest Hills (safety net)"}
NOT_ON_LIST = {"7002043","7002031"}  # Gracie Square, Rockefeller
SPECIALTY = {"7000011","7002050","7002012","7002020","7002026","7002043","7002031"}  # hospice, long-term acute, ortho, cancer, eye, psych, research
def group(o): return "hh" if o in HH else ("sn" if o in SN else "other")
GROUP_LABEL = {"hh":"NYC Health + Hospitals","sn":"Other safety net","other":"Not safety net"}
def base(o): return dict(opcert=o, hospital=NAMES[o], group=GROUP_LABEL[group(o)], g=group(o))
def pct(a,b): return None if a is None or not b else 100.0*a/b

# 1. PSI: share of NYC Medicaid + self-pay discharges / share of NYC beds. General acute hospitals only.
mkt = [o for o in SPARCS if o in ICR and o not in SPECIALTY]
beds = lambda o: ICR[o][1] or ICR[o][0]
T = sum(SPARCS[o][1]+SPARCS[o][2] for o in mkt); Bt = sum(beds(o) for o in mkt)
m1 = []
for o in mkt:
    lo = SPARCS[o][1]+SPARCS[o][2]
    m1.append(dict(base(o), psi=round((lo/T)/(beds(o)/Bt),2), medicaid_selfpay_discharges=lo, medicaid_discharges=SPARCS[o][1],
        selfpay_discharges=SPARCS[o][2], all_discharges=SPARCS[o][0], share_of_nyc_medicaid_selfpay_pct=round(100*lo/T,2),
        beds=beds(o), share_of_nyc_beds_pct=round(100*beds(o)/Bt,2)))
m1.sort(key=lambda x:-x["psi"])
miss1 = sorted(NAMES[o] for o in cur if o not in mkt and o not in SPECIALTY)
spec1 = sorted(NAMES[o] for o in cur if o in SPECIALTY)

# 2. Free and discounted care, % of operating expenses: uninsured patients plus insured patients' deductibles and copays (stacked).
m2=[]; miss23=[]
for o,r in cur.items():
    if r["cc_unins"] is None and r["cc_ins"] is None: miss23.append(NAMES[o]); continue
    u=pct(r["cc_unins"] or 0, r["opex"]); i=pct(r["cc_ins"] or 0, r["opex"])
    m2.append(dict(base(o), pct=round(u+i,2), uninsured_pct=round(u,2), insured_pct=round(i,3),
        charity_care_cost_uninsured_usd=r["cc_unins"], charity_care_cost_insured_usd=r["cc_ins"], operating_expenses_usd=r["opex"]))
m2.sort(key=lambda x:-x["pct"])

# Not published (dropped Dec 16, 2026). Unpaid bills forgiven vs written off: cost of charity care / (cost of charity care + cost of non-Medicare bad debt), all patients.
m3=[]; miss3=[]
for o in cur:
    cc,bd=BD.get(o,(None,None))
    if not cc or bd is None or bd<0 or cc+bd<1_000_000: miss3.append(NAMES[o]); continue
    f=100*cc/(cc+bd)
    m3.append(dict(base(o), forgiven_pct=round(f,1), written_off_pct=round(100-f,1), charity_care_cost_usd=cc, bad_debt_cost_non_medicare_usd=bd))
m3.sort(key=lambda x:-x["forgiven_pct"])

# 4. Applications denied, left pending or incomplete, % of applications
m4=[]; miss4=[]; mismatch=[]
for o,r in cur.items():
    if not r["applied"] or r["approved"] is None: miss4.append(NAMES[o]); continue
    a=r["applied"]; d,p,i=(r["denied"] or 0),(r["pending"] or 0),(r["incomplete"] or 0)
    other=max(a-r["approved"]-d-p-i,0)
    if a-r["approved"]!=d+p+i: mismatch.append((NAMES[o], a-r["approved"], d+p+i))
    m4.append(dict(base(o), not_approved_pct=round(pct(a-r["approved"],a),1), denied_pct=round(pct(d,a),2), pending_pct=round(pct(p,a),2),
        incomplete_pct=round(pct(i,a),2), not_broken_out_pct=round(pct(other,a),2), applications=a, approved=r["approved"],
        denied=r["denied"], pending=r["pending"], incomplete=r["incomplete"]))
m4.sort(key=lambda x:(-x["not_approved_pct"], -x["applications"]))
tot_a=sum(x["applications"] for x in m4); tot_ap=sum(x["approved"] for x in m4)

# 5. Lown Institute fair share spending, Fair Share Spending 2026 (FYE 2023 data). Private nonprofits only.
m5=[]
for name,g,o,tax,ci,fs in LOWN:
    assert group(o)==g, (name,group(o),g)
    m5.append(dict(opcert=o, hospital=NAMES[o], lown_name=name, group=GROUP_LABEL[g], g=g,
        fair_share_musd=round(fs,1), tax_exemption_musd=round(tax,1), community_investment_musd=round(ci,1)))
m5.sort(key=lambda x:x["fair_share_musd"])
ex5=[]

def write(fn, recs):
    keys=[k for k in recs[0] if k!="g"]
    with open(os.path.join(D,fn),"w",newline="") as f:
        w=csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(recs)
for old in os.listdir(D):
    if old[0].isdigit(): os.remove(os.path.join(D,old))
write("1_proportional_share_index_2024.csv", m1)
write("2_free_care_share_of_operating_expenses_2024.csv", m2)
write("3_financial_aid_denied_pending_incomplete_2024.csv", m4)
write("4_lown_fair_share_spending_2023.csv", m5)
with open(os.path.join(D,"hospital_groups.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["opcert","hospital","group","specialty","note"])
    for o in sorted(NAMES, key=lambda k:NAMES[k]):
        if o in cur: w.writerow([o,NAMES[o],GROUP_LABEL[group(o)],o in SPECIALTY,MIXED.get(o,"not on the list" if o in NOT_ON_LIST else "")])

def med(xs): return statistics.median(xs) if xs else None
def gmed(rows,f): return {g:med([r[f] for r in rows if r["g"]==g and r[f] is not None]) for g in ("hh","sn","other")} | {"all":med([r[f] for r in rows if r[f] is not None])}
summary=dict(
  psi=gmed(m1,"psi"), unins=gmed(m2,"pct"), forg=gmed(m3,"forgiven_pct"), notapp=gmed(m4,"not_approved_pct"),
  unins_hh_range=[min(r["pct"] for r in m2 if r["g"]=="hh"), max(r["pct"] for r in m2 if r["g"]=="hh")],
  unins_nonhh_max=max(r["pct"] for r in m2 if r["g"]!="hh"),
  ins_city=100*sum(r["charity_care_cost_insured_usd"] or 0 for r in m2)/sum(r["operating_expenses_usd"] for r in m2),
  forg_city=100*sum(r["charity_care_cost_usd"] for r in m3)/sum(r["charity_care_cost_usd"]+r["bad_debt_cost_non_medicare_usd"] for r in m3),
  bd_total=sum(r["bad_debt_cost_non_medicare_usd"] for r in m3),
  forg_below50=sum(1 for r in m3 if r["forgiven_pct"]<50), forg_n=len(m3),
  lown_deficit_n=sum(1 for r in m5 if r["fair_share_musd"]<0), lown_n=len(m5),
  lown_deficit_total=sum(r["fair_share_musd"] for r in m5 if r["fair_share_musd"]<0),
  lown_sn_med=statistics.median([r["fair_share_musd"] for r in m5 if r["g"]=="sn"]),
  lown_other_med=statistics.median([r["fair_share_musd"] for r in m5 if r["g"]=="other"]),
  apps=tot_a, apps_not=tot_a-tot_ap, psi_below1=sum(1 for r in m1 if r["psi"]<1), psi_n=len(m1),
  )
json.dump(dict(m1=m1,m2=m2,m3=m3,m4=m4,m5=m5,miss1=miss1,spec1=spec1,miss23=miss23,miss3=miss3,miss4=miss4,ex5=ex5,mixed={NAMES[k]:v for k,v in MIXED.items()},
  summary=summary, name_by_opcert={o:NAMES[o] for o in cur}, group_by_opcert={o:group(o) for o in cur}),
  open(os.path.join(OUT,"build","chart_data3.json"),"w"), indent=1)
print(json.dumps(summary,indent=1)); print("mismatch",mismatch); print("miss1",miss1,"spec",spec1); print("miss4",miss4); print("ex5",ex5)
for r in m3: print(r["hospital"], r["g"], r["forgiven_pct"])

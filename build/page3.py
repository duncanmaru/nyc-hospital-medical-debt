"""v3 page: lead-in plus five metric pages, colored by safety-net group."""
import json, os, html
B=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(B)
d=json.load(open(os.path.join(B,"chart_data3.json"))); S=d["summary"]
E=html.escape
COL={"hh":["#257de0","#7fb1ec","#c3dbf6"],"sn":["#00a383","#5fcdb5","#b0e7da"],"other":["#5d6672","#9ba2ab","#d3d7dc"]}
TXT={"hh":"#1b64b8","sn":"#00745d","other":"#4d5866"}
GL={"hh":"NYC Health + Hospitals","sn":"Other safety net","other":"Not safety net"}
MIX=set(d["mixed"]); NPAGES=6
def short(n): return n.replace("(NYC H+H)","(H+H)")+(" †" if n in MIX else "")
def pct(v):
    if v is None: return ""
    if v==0: return "0%"
    if v<0.1: return "<0.1%"
    if v<10: return f"{v:.1f}%"
    return f"{v:.0f}%"
def kround(n):
    if n<1000: return f"{n:,}"
    if n<10000: return f"{n/1000:.1f}K"
    if n<1_000_000: return f"{n/1000:.0f}K"
    return f"{n/1e6:.1f}M"
def usd(v): return f"${v:.2f}"
def big(v): return f"${v/1e9:.1f}B" if v>=1e9 else f"${v/1e6:.0f}M"

def chart(rows, segs, label_fn, maxv, tickfmt, ref=None, ref_label="", VW=70, extra_fn=None, ticks=5):
    n=len(rows); W=720; LW=250; PW=W-LW-VW; top=22; avail=540
    bh=min(20, avail/n); bar=max(8, bh*0.66); H=int(top+n*bh+30)
    s=[f'<svg class="chart" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">']
    for t in range(ticks+1):
        x=LW+PW*t/ticks
        s.append(f'<line x1="{x:.1f}" y1="{top-4}" x2="{x:.1f}" y2="{top+n*bh:.1f}" class="grid"/>')
        s.append(f'<text x="{x:.1f}" y="{top-9}" class="tick" text-anchor="middle">{E(tickfmt(maxv*t/ticks))}</text>')
    for i,r in enumerate(rows):
        y=top+i*bh; cy=y+bh/2; g=r["g"]
        s.append(f'<g class="row {g}" data-key="{E(r["opcert"])}"><title>{E(r["hospital"])} ({GL[g]}): {E(label_fn(r))}</title>')
        s.append(f'<rect x="0" y="{y:.1f}" width="{W}" height="{bh:.1f}" class="hit{" alt" if i%2 else ""}"/>')
        s.append(f'<circle cx="{LW-8}" cy="{cy:.1f}" r="3.5" fill="{COL[g][0]}"/>')
        s.append(f'<text x="{LW-16}" y="{cy+4:.1f}" class="name" text-anchor="end">{E(short(r["hospital"]))}</text>')
        x=LW
        for j,f in enumerate(segs):
            v=min(r[f] or 0, maxv-(x-LW)/PW*maxv); w=PW*v/maxv
            if w<=0: continue
            gap=1.5 if j>0 else 0
            s.append(f'<rect x="{x+gap:.1f}" y="{cy-bar/2:.1f}" width="{max(w-gap,1.5):.1f}" height="{bar:.1f}" rx="3" fill="{COL[g][j]}" class="bar s{j}"/>')
            x+=w
        extra=f'<tspan class="muted"> {E(extra_fn(r))}</tspan>' if extra_fn else ""
        s.append(f'<text x="{x+6:.1f}" y="{cy+4:.1f}" class="val">{E(label_fn(r))}{extra}</text></g>')
    if ref is not None:
        mx=LW+PW*ref/maxv; yb=top+n*bh
        s.append(f'<line x1="{mx:.1f}" y1="{top-4}" x2="{mx:.1f}" y2="{yb+4:.1f}" class="ref"/>')
        s.append(f'<text x="{mx:.1f}" y="{yb+19:.1f}" class="medlab" text-anchor="middle">{E(ref_label)}</text>')
    s.append('</svg>'); return "\n".join(s)

def vs_bench(v,b):
    if not b: return ""
    x=v/b
    if abs(x-1)<0.05: return "about the same as the benchmark"
    if x<1: return f"{x*100:.0f}% of the benchmark"
    return f"{x:.1f} times the benchmark"
def tiles(key, fmt, label="median"):
    m=S[key]; b=m["hh"]
    t=[f'<div class="tile hh bench"><div class="tl">Benchmark: H+H</div><div class="tv">{E(fmt(b))}</div><div class="tn">median</div></div>']
    for g in ("sn","other"):
        t.append(f'<div class="tile {g}"><div class="tl">{E(GL[g])}</div><div class="tv">{E(fmt(m[g]))}</div><div class="tn">median, {E(vs_bench(m[g],b))}</div></div>')
    return '<div class="tiles">'+"".join(t)+'</div>'

LEG=''.join(f'<span><i style="background:{COL[g][0]}"></i>{GL[g]}</span>' for g in ("hh","sn","other"))
def seglegend(names): return ''.join(f'<span class="lt"><i style="background:{COL["other"][j]}"></i>{E(n)}</span>' for j,n in enumerate(names))
GROUPNOTE="Groups follow the DOHMH safety-net hospital list. † One operating certificate covers several campuses; it is grouped by its main campus."

# Published Datawrapper versions of each chart (see datawrapper/CHARTS.md)
DW={1:'Sthr9',2:'l8mcl',3:'0VKHk',4:'8IoC0',5:'reeIS'}

def page(pno, num, title, sub, tiles_html, legend, chart_svg, notes, source):
    return (f'<section class="page" id="m{num}">'
      f'<header class="band"><span>NYC Hospital Accountability Dashboard</span><span>Draft, page {pno} of {NPAGES}</span></header>'
      f'<div class="kicker">Question {num} of 5 · <a href="https://datawrapper.dwcdn.net/{DW[num]}/1/">Interactive chart</a></div><h2>{E(title)}</h2><p class="sub">{sub}</p>{tiles_html}'
      f'<div class="legend">{legend}</div><div class="plot">{chart_svg}</div>'
      f'<div class="foot"><p class="notes">{notes}</p><p class="notes">{GROUPNOTE}</p><p class="src">{source}</p></div></section>')

# ---------- lead-in ----------
def minibars(key, fmt, maxv, ref=None):
    m=S[key]; W=250; LW=0; rows=[]
    for i,g in enumerate(("hh","sn","other")):
        v=m[g]; w=max(2, 200*min(v,maxv)/maxv); y=6+i*22
        rows.append(f'<rect x="0" y="{y}" width="{w:.1f}" height="14" rx="3" fill="{COL[g][0]}"/><text x="{w+6:.1f}" y="{y+11}" class="mv">{E(fmt(v))}</text>')
    refl=""
    if ref is not None:
        rx=200*ref/maxv; refl=f'<line x1="{rx:.1f}" y1="2" x2="{rx:.1f}" y2="72" class="ref"/>'
    return f'<svg viewBox="0 0 {W} 74" width="{W}" height="74" class="mini" role="img" aria-label="Medians by group">{refl}{"".join(rows)}</svg>'

def minilown():
    W=250; z=125; sc=100/60; rows=[]
    rows.append(f'<text x="{z}" y="17" class="mv" text-anchor="middle">Benchmark: $0 (H+H)</text>')
    for i,(g,v) in enumerate((("sn",S["lown_sn_med"]),("other",S["lown_other_med"]))):
        y=28+i*22; w=max(2,abs(v)*sc); x=z if v>=0 else z-w
        lab=f'{"+" if v>=0 else "−"}${abs(v):.0f}M'
        tx=z+w+5 if v>=0 else z-w-5; anc="start" if v>=0 else "end"
        rows.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="14" rx="3" fill="{COL[g][0]}"/><text x="{tx:.1f}" y="{y+11}" class="mv" text-anchor="{anc}">{lab}</text>')
    return f'<svg viewBox="0 0 {W} 74" width="{W}" height="74" class="mini" role="img" aria-label="Median fair share by group"><line x1="{z}" y1="24" x2="{z}" y2="72" class="ref"/>{"".join(rows)}</svg>'

def dchart(rows, f, lo, hi, step):
    n=len(rows); W=720; LW=250; RW=60; PW=W-LW-RW; top=22; bh=min(20,540/n); bar=max(8,bh*0.66); H=int(top+n*bh+30)
    X=lambda v: LW+PW*(v-lo)/(hi-lo)
    s=[f'<svg class="chart" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">']
    v=lo
    while v<=hi+1e-9:
        s.append(f'<line x1="{X(v):.1f}" y1="{top-4}" x2="{X(v):.1f}" y2="{top+n*bh:.1f}" class="grid"/>')
        s.append(f'<text x="{X(v):.1f}" y="{top-9}" class="tick" text-anchor="middle">{"−" if v<0 else ("+" if v>0 else "")}${abs(v):.0f}M</text>'); v+=step
    for i,r in enumerate(rows):
        y=top+i*bh; cy=y+bh/2; g=r["g"]; val=r[f]
        lab=f'{"+" if val>=0 else "−"}${abs(val):.0f}M' if abs(val)>=1 else f'{"+" if val>=0 else "−"}${abs(val):.1f}M'
        s.append(f'<g class="row {g}" data-key="{E(r["opcert"])}"><title>{E(r["hospital"])} ({GL[g]}): {lab}</title>')
        s.append(f'<rect x="0" y="{y:.1f}" width="{W}" height="{bh:.1f}" class="hit{" alt" if i%2 else ""}"/>')
        s.append(f'<circle cx="{LW-8}" cy="{cy:.1f}" r="3.5" fill="{COL[g][0]}"/>')
        s.append(f'<text x="{LW-16}" y="{cy+4:.1f}" class="name" text-anchor="end">{E(short(r["hospital"]))}</text>')
        x0=X(0); x1=X(max(lo,min(hi,val))); xa,xb=min(x0,x1),max(x0,x1)
        s.append(f'<rect x="{xa:.1f}" y="{cy-bar/2:.1f}" width="{max(xb-xa,1.5):.1f}" height="{bar:.1f}" rx="3" fill="{COL[g][0]}" class="bar s0"/>')
        if val<0: s.append(f'<text x="{xa-6:.1f}" y="{cy+4:.1f}" class="val" text-anchor="end">{lab}</text></g>')
        else: s.append(f'<text x="{xb+6:.1f}" y="{cy+4:.1f}" class="val">{lab}</text></g>')
    s.append(f'<line x1="{X(0):.1f}" y1="{top-4}" x2="{X(0):.1f}" y2="{top+n*bh+4:.1f}" class="ref"/>')
    s.append(f'<text x="{X(0):.1f}" y="{top+n*bh+19:.1f}" class="medlab" text-anchor="middle">Benchmark: break even, $0 (H+H)</text>')
    s.append('</svg>'); return "\n".join(s)

def lowntiles():
    t=['<div class="tile hh bench"><div class="tl">Benchmark: break even (H+H)</div><div class="tv">$0</div><div class="tn">public, with no tax break to repay</div></div>']
    for g,k in (("sn","lown_sn_med"),("other","lown_other_med")):
        v=S[k]; t.append(f'<div class="tile {g}"><div class="tl">{E(GL[g])}</div><div class="tv">{"+" if v>=0 else "−"}${abs(v):.0f}M</div><div class="tn">median, {"above" if v>=0 else "below"} the benchmark</div></div>')
    return '<div class="tiles">'+"".join(t)+'</div>'

Q={1:"Serving their share of Medicaid and uninsured patients?",
 2:"Giving free care to patients who can't pay?",
 3:"Forgiving unpaid bills, or writing them off as bad debt?",
 4:"Denying or stalling financial assistance?",
 5:"Giving back as much as their tax breaks are worth?"}
M={1:"Each hospital's share of the city's Medicaid and uninsured inpatient stays, divided by its share of the city's beds (the Proportional Share Index). 1.0 is a fair share.",
 2:"Cost of free and discounted care, as a share of the hospital's operating spending. The darker part is care for uninsured patients; the lighter part is help with insured patients' deductibles and copays.",
 3:"Of the cost of bills patients did not pay, the share the hospital forgave as financial assistance rather than wrote off as bad debt.",
 4:"Financial assistance applications denied, pending or incomplete, as a share of all applications.",
 5:"The Lown Institute's fair share: what a nonprofit hospital spends on its community minus the value of its tax exemption, in millions of dollars. Below zero is a deficit."}
steps=[
 (1,Q[1],M[1],
  f'{S["psi_below1"]} of {S["psi_n"]} general hospitals serve less than their share',minibars("psi",lambda v:f"{v:.2f}",2.0,ref=1.0)),
 (2,Q[2],M[2],
  f'Public hospitals spend {S["unins_hh_range"][0]:.0f}% to {S["unins_hh_range"][1]:.0f}%; no other hospital tops {S["unins_nonhh_max"]:.0f}%',minibars("unins",pct,14)),
 (3,Q[3],M[3],
  f'Citywide, {S["forg_city"]:.0f}% forgiven and {big(S["bd_total"])} written off as bad debt',minibars("forg",lambda v:f"{v:.0f}%",100)),
 (4,Q[4],M[4],
  f'{kround(S["apps_not"])} of {kround(S["apps"])} applications were not approved',minibars("notapp",pct,30)),
 (5,Q[5],M[5],
  f'{S["lown_deficit_n"]} of {S["lown_n"]} nonprofits fall short, by ${-S["lown_deficit_total"]:.0f}M combined',minilown()),
]
cards=[]
for i,(n,q,m,h,svg) in enumerate(steps):
    cards.append(f'<a class="step" href="#m{n}"><div class="num">{n}</div><div class="stxt"><div class="q">{E(q)}</div><div class="m">{E(m)}</div><div class="h">{E(h)}</div></div><div class="sviz">{svg}</div></a>')
    if i<4: cards.append('<div class="arrow" aria-hidden="true"><svg width="18" height="12" viewBox="0 0 18 12"><path d="M2 2 L9 9 L16 2" fill="none" stroke="#9aa5b3" stroke-width="2.2" stroke-linecap="round"/></svg></div>')
lead=(f'<section class="page lead" id="m0"><header class="band"><span>NYC Hospital Accountability Dashboard</span><span>Draft, page 1 of {NPAGES}</span></header>'
 '<div class="kicker">Healthcare affordability: medical debt prevention</div><h2>How NYC hospitals prevent medical debt</h2>'
 '<p class="sub">Medical debt starts when patients get bills they cannot afford. Five questions follow a patient\'s path: who a hospital serves, whether it gives free care, whether it forgives unpaid bills, whether asking for help works, and whether nonprofits give back what their tax breaks are worth. Bars show each group\'s median hospital in 2024 (question 5: 2019). NYC Health + Hospitals (H+H), the public system, is the benchmark.</p>'
 f'<div class="legend">{LEG}</div><div class="flow">{"".join(cards)}</div>'
 '<div class="gap"><b>What these five can\'t show yet.</b> Medical debt itself: bad debt on a cost report is not patients in debt, so that needs court records and surveys. '
 'Lown\'s fair share for 2024, and state indigent care pool money next to the free care it pays for. Audited 2024 figures, and proof that hospitals fill in the cost report the same way.</div>'
 '<div class="foot"><p class="src">Sources: NY Institutional Cost Reports 2024 as filed (not yet audited by NYS DOH); SPARCS 2024 inpatient discharges; Lown Institute fair share, 2019 data. PSI method from Maru et al., Health Affairs Scholar 2025. Group medians only; see each page for every hospital.</p></div></section>')

# ---------- metric pages ----------
m1,m2,m3,m4,m5=d["m1"],d["m2"],d["m3"],d["m4"],d["m5"]
c1=chart(m1,["psi"],lambda r:f'{r["psi"]:.2f}',2.0,lambda v:f"{v:.1f}",ref=1.0,ref_label="Fair share = 1.0")
p1=page(2,1,Q[1],
 M[1]+" 2024. A hospital with 5% of the city's beds and 5% of these stays scores 1.0; below 1.0 means it serves fewer than its size suggests.",
 tiles("psi",lambda v:f"{v:.2f}"),LEG,c1,
 "PSI = (hospital's share of NYC Medicaid and self-pay, that is uninsured, discharges) ÷ (hospital's share of NYC beds). Specialty hospitals are left out, as in the published method: "+", ".join(d["spec1"])+". Not in SPARCS under its own certificate: "+", ".join(d["miss1"])+". Beds are certified beds from the cost report, or total beds where certified beds are blank. Inpatient stays only.",
 "Sources: SPARCS 2024 inpatient discharges in the five boroughs, by primary payer; NY Institutional Cost Report 2024 bed counts. Method: Maru et al., \"Measuring equitable care in multi-hospital markets,\" Health Affairs Scholar 2025.")

c2=chart(m2,["uninsured_pct","insured_pct"],lambda r:pct(r["pct"]),22,lambda v:f"{v:.0f}%")
p2=page(3,2,Q[2],
 M[2]+" 2024.",
 tiles("unins",pct),LEG+seglegend(["Uninsured patients","Insured patients' deductibles and copays"]),c2,
 "Not in the 2024 filing: "+", ".join(d["miss23"])+". Valued at cost, not charges. Multi-campus systems file one report for all campuses.",
 "Source: NY Institutional Cost Report 2024 as filed (not yet audited): Exhibit 49 line 123, uninsured and insured columns, divided by total operating expenses.")

c3=chart(m3,["forgiven_pct","written_off_pct"],lambda r:f'{r["forgiven_pct"]:.0f}% forgiven',100,lambda v:f"{v:.0f}%",VW=110)
p3=page(4,3,Q[3],
 M[3]+" 2024. A higher share means fewer unpaid bills are left as bad debt, where medical debt starts.",
 tiles("forg",lambda v:f"{v:.0f}%"),LEG+seglegend(["Forgiven (financial assistance)","Written off (bad debt)"]),c3,
 "Left out: "+", ".join(d["miss3"])+" (no charity care line, negative bad debt, or under $1M in total). Bad debt is at cost and leaves out Medicare bad debt, which Medicare partly repays. Collecting harder lowers bad debt and raises this share, so read it with question 4. Hospitals with wealthier patients also tend to have less bad debt.",
 "Source: NY Institutional Cost Report 2024 as filed (not yet audited): Exhibit 49, all patients, line 123 cost of charity care and line 129 cost of non-Medicare bad debt.")

c4=chart(m4,["denied_pct","pending_pct","incomplete_pct"],lambda r:pct(r["not_approved_pct"]),100,lambda v:f"{v:.0f}%",VW=120,
 extra_fn=lambda r:f'of {kround(r["applications"])}')
p4=page(5,4,Q[4],
 M[4]+" 2024. Pending and incomplete are counted at year end. The grey figure is the number of applications.",
 tiles("notapp",pct),LEG+seglegend(["Denied","Pending","Incomplete"]),c4,
 "Not in the 2024 filing: "+", ".join(d["miss4"])+". Hospitals at 0% report every application approved; several of them leave the denied, pending and incomplete lines blank, which may reflect how they fill in the form rather than what happened. Very small counts swing widely.",
 "Source: NY Institutional Cost Report 2024 as filed (not yet audited): Exhibit 50 (Patient Financial Aid Report), all-county total.")

c5=dchart(m5,"fair_share_musd",-500,100,100)
p5=page(6,5,Q[5],
 M[5]+" 2019 data, the latest NYC analysis Lown has published.",
 lowntiles(),LEG,c5,
 f"Lown scores private nonprofits only. Spending counts financial assistance at cost, community health programs, subsidized services, cash gifts and community building; it leaves out Medicaid shortfall, research and teaching. Tax exemption counts federal, state and local taxes, tax-exempt bonds and donations. {S['lown_deficit_n']} hospitals fall short by ${-S['lown_deficit_total']:.0f}M combined. Lown's figures change from year to year: its newest national edition (2023 data) puts NYU Langone at −$294M and NewYork-Presbyterian at −$248M. Mount Sinai West and Morningside was Mount Sinai St. Luke's and Roosevelt in 2019.",
 "Source: Lown Institute, \"Are NYC hospitals earning their tax breaks?\" (November 2022), 2019 data from IRS Form 990 Schedule H and Lown's tax estimates. Reproduced as published.")

opts="".join(f'<option value="{E(k)}">{E(v)}</option>' for k,v in sorted(d["name_by_opcert"].items(), key=lambda kv: kv[1]))
css=open(os.path.join(B,"style3.css")).read()
doc=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<title>NYC hospital metrics: printable mockup</title>
<meta name="claude:search" content="A printable draft dashboard on how NYC hospitals prevent medical debt: a lead-in page and five question pages, one per letter-size sheet, each a bar chart of every hospital. The questions cover share of Medicaid and uninsured patients (Proportional Share Index), free care, unpaid bills forgiven versus written off, financial assistance denied or stalled, and the Lown Institute fair share. Hospitals are colored as NYC Health + Hospitals, other safety net or not safety net, and each page links to an interactive Datawrapper chart.">
<style>{css}</style></head><body>
<div class="toolbar"><label>Highlight a hospital <select id="hl"><option value="">None</option>{opts}</select></label>
<button onclick="window.print()">Print {NPAGES} pages</button><span class="hint">The lead-in and each question print on their own 8.5 × 11 page.</span></div>
<div class="intro"><b>Draft mockup for discussion.</b> Numbers come from each hospital's own 2024 filings, SPARCS and the Lown Institute. Pick a hospital above to highlight it on every page before printing.</div>
{lead}{p1}{p2}{p3}{p4}{p5}
<script>
document.getElementById('hl').addEventListener('change', e => {{
  const k = e.target.value;
  document.querySelectorAll('.row').forEach(r => r.classList.toggle('hl', k !== '' && r.dataset.key === k));
}});
</script>
</body></html>'''
open(os.path.join(OUT,"index.html"),"w").write(doc); print("ok", len(doc))

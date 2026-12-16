"""v3 page: lead-in plus four metric pages, colored by safety-net group."""
import json, os, html
B=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(B)
d=json.load(open(os.path.join(B,"chart_data3.json"))); S=d["summary"]
E=html.escape
COL={"hh":["#257de0","#7fb1ec","#c3dbf6"],"sn":["#00a383","#5fcdb5","#b0e7da"],"other":["#5d6672","#9ba2ab","#d3d7dc"]}
TXT={"hh":"#1b64b8","sn":"#00745d","other":"#4d5866"}
GL={"hh":"NYC Health + Hospitals","sn":"Other safety net","other":"Not safety net"}
MIX=set(d["mixed"]); NPAGES=5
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

def chart(rows, segs, label_fn, maxv, tickfmt, ref=None, ref_label="", VW=70, extra_fn=None, ticks=5, avail=540):
    n=len(rows); W=720; LW=250; PW=W-LW-VW; top=22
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

# Benchmarks Duncan set on Dec 16, 2026 (simple, proposed): higher is better except question 1.
BENCH={1:50.0, 2:5.0, 3:1.0, 4:0.0}
BTXT={1:"50%", 2:"5%", 3:"1.0", 4:"$0"}
BNOTE={1:"or fewer not approved", 2:"or more of operating spending", 3:"1.0 is a fair share", 4:"or more: care worth at least the tax break"}
def meets(num,v): return v<=BENCH[num] if num==1 else v>=BENCH[num]
def btile(num):
    return f'<div class="tile bench"><div class="tl">Benchmark</div><div class="tv">{E(BTXT[num])}</div><div class="tn">{E(BNOTE[num])}</div></div>'
def gtile(num,g,v,fmt):
    ok=meets(num,v)
    return f'<div class="tile {g}"><div class="tl">{E(GL[g])}</div><div class="tv">{E(fmt(v))}</div><div class="tn">median · <b class="{"ok" if ok else "short"}">{"meets benchmark" if ok else "falls short"}</b></div></div>'
def tiles(num, key, fmt):
    m=S[key]
    t=btile(num)+"".join(gtile(num,g,m[g],fmt) for g in ("hh","sn","other") if g in m)
    if "hh" not in m: t+='<div class="tile hh"><div class="tl">NYC Health + Hospitals</div><div class="tv">n/a</div><div class="tn">not shown</div></div>'
    return '<div class="tiles">'+t+'</div>'

LEG=''.join(f'<span><i style="background:{COL[g][0]}"></i>{GL[g]}</span>' for g in ("hh","sn","other"))
def seglegend(names): return ''.join(f'<span class="lt"><i style="background:{COL["other"][j]}"></i>{E(n)}</span>' for j,n in enumerate(names))
GROUPNOTE="Groups: DOHMH safety-net hospital list. † One certificate covers several campuses; grouped by its main campus."

# Published Datawrapper versions of each chart (see datawrapper/CHARTS.md)
DW={1:'8IoC0/6',2:'l8mcl/2',3:'Sthr9/5',4:'reeIS/5'}

def page(pno, num, title, sub, tiles_html, legend, chart_svg, notes, source):
    return (f'<section class="page" id="m{num}">'
      f'<header class="band"><span>NYC Hospital Accountability Dashboard</span><span>Draft, page {pno} of {NPAGES}</span></header>'
      f'<div class="kicker">Question {num} of 4 · <a href="https://datawrapper.dwcdn.net/{DW[num]}/">Interactive chart</a></div><h2>{E(title)}</h2><p class="sub">{sub}</p>{tiles_html}'
      f'<div class="legend">{legend}</div><div class="plot">{chart_svg}</div>'
      f'<div class="foot"><p class="notes">{notes}</p><p class="notes">{GROUPNOTE}</p><p class="src">{source}</p></div></section>')

# ---------- lead-in ----------
def minibars(num, key, fmt, maxv):
    m=S[key]; W=250; rows=[]; ref=BENCH[num]; rx=200*ref/maxv
    for i,g in enumerate([g for g in ("hh","sn","other") if g in m]):
        v=m[g]; w=max(2, 200*min(v,maxv)/maxv); y=18+i*20
        rows.append(f'<rect x="0" y="{y}" width="{w:.1f}" height="13" rx="3" fill="{COL[g][0]}"/><text x="{w+6:.1f}" y="{y+10.5}" class="mv">{E(fmt(v))}</text>')
    refl=(f'<line x1="{rx:.1f}" y1="14" x2="{rx:.1f}" y2="78" class="ref"/>'
          f'<text x="{rx:.1f}" y="10" class="mb" text-anchor="middle">Benchmark {E(BTXT[num])}</text>')
    return f'<svg viewBox="0 0 {W} 80" width="{W}" height="80" class="mini" role="img" aria-label="Group medians against the benchmark">{refl}{"".join(rows)}</svg>'

def minilown():
    W=250; z=125; sc=100/60; rows=[]
    for i,(g,v) in enumerate((("sn",S["lown_sn_med"]),("other",S["lown_other_med"]))):
        y=24+i*22; w=max(2,abs(v)*sc); x=z if v>=0 else z-w
        lab=f'{"+" if v>=0 else "−"}${abs(v):.0f}M'
        tx=z+w+5 if v>=0 else z-w-5; anc="start" if v>=0 else "end"
        rows.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="14" rx="3" fill="{COL[g][0]}"/><text x="{tx:.1f}" y="{y+11}" class="mv" text-anchor="{anc}">{lab}</text>')
    return (f'<svg viewBox="0 0 {W} 80" width="{W}" height="80" class="mini" role="img" aria-label="Group medians against the benchmark">'
            f'<line x1="{z}" y1="14" x2="{z}" y2="74" class="ref"/><text x="{z}" y="10" class="mb" text-anchor="middle">Benchmark $0</text>{"".join(rows)}</svg>')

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
    s.append(f'<text x="{X(0):.1f}" y="{top+n*bh+19:.1f}" class="medlab" text-anchor="middle">Benchmark: $0</text>')
    s.append('</svg>'); return "\n".join(s)

def lowntiles():
    t=[btile(4)]
    for g,k in (("sn","lown_sn_med"),("other","lown_other_med")):
        v=S[k]; t.append(gtile(4,g,v,lambda v:f'{"+" if v>=0 else "−"}${abs(v):.0f}M'))
    t.append('<div class="tile hh"><div class="tl">NYC Health + Hospitals</div><div class="tv">n/a</div><div class="tn">public, so not scored</div></div>')
    return '<div class="tiles">'+"".join(t)+'</div>'

Q={1:"Denying or stalling financial assistance?",
 2:"Giving free care to patients who can't pay?",
 3:"Treating their share of patients who can't pay?",
 4:"Providing care worth at least their tax break?"}
M={1:"Applications denied, pending or incomplete, % of all applications.",
 2:"Cost of free and discounted care, % of operating spending.",
 3:"Share of the city's Medicaid and uninsured inpatient stays ÷ share of its beds.",
 4:"Lown Institute: care and services for the community minus the value of the tax exemption, $ millions."}

NOTE="Over 750,000 New Yorkers, about 1 in 8 adults, carry medical debt. Under H.R. 1, nearly 1 million New Yorkers are expected to lose Medicaid or Essential Plan coverage, and uninsured adults are nearly 3 times as likely to carry medical debt. Hospitals can work with public health to prevent medical debt: improve their financial assistance practices, provide more care to the uninsured, and use their large public subsidies to make health care more affordable for all."
SRC='Medical debt: NYC Health Department, JAMA Network Open 2026. Coverage loss: NYS Comptroller, Dec 2025.'
W1="<b>Why it matters:</b> New York law already requires hospitals to offer financial assistance. Debt still builds when hospitals don't screen patients and bill people who qualify."
W3='<b>Why it matters:</b> Medicaid prevents medical debt. Uninsured NYC adults are nearly 3 times as likely as adults with public coverage to owe over $500 in medical bills (NYC Health Department, JAMA Network Open 2026). A hospital that treats its share of Medicaid and uninsured patients, and helps them enroll, prevents that debt.'
W4="<b>Why it matters:</b> Nonprofit hospitals get their tax break in return for caring for their community, starting with patients who can't pay. Of the six furthest below $0, the five with data also treat less than their share of Medicaid and uninsured patients (question 3)."
# ---------- metric pages ----------
m1,m2,m4,m5=d["m1"],d["m2"],d["m4"],d["m5"]
m1=sorted(m1,key=lambda r:-r["psi"]); m2=sorted(m2,key=lambda r:-r["pct"])
m4=sorted(m4,key=lambda r:(r["not_approved_pct"],-r["applications"])); m5=sorted(m5,key=lambda r:-r["fair_share_musd"])
# Question 3 leaves out NYC H+H and hospitals that reported nothing denied, pending or incomplete.
def _blank4(r): return (r["denied_pct"] or 0)+(r["pending_pct"] or 0)+(r["incomplete_pct"] or 0)==0
nodata4=[r["hospital"] for r in m4 if r["g"]!="hh" and _blank4(r)]
m4=[r for r in m4 if r["g"]!="hh" and not _blank4(r)]
def _med(v):
    v=sorted(v); n=len(v); return v[n//2] if n%2 else (v[n//2-1]+v[n//2])/2
S["notapp"]={g:_med([r["not_approved_pct"] for r in m4 if r["g"]==g]) for g in ("sn","other")}
def short_of(num, rows, f):
    k=sum(1 for r in rows if not meets(num,r[f])); return k, len(rows)
k1,n1=short_of(3,m1,"psi"); k2,n2=short_of(2,m2,"pct"); k3,n3=short_of(1,m4,"not_approved_pct"); k4,n4=short_of(4,m5,"fair_share_musd")
steps=[
 (1,Q[1],M[1],f'{k3} of {n3} hospitals fall short',minibars(1,"notapp",pct,60)),
 (2,Q[2],M[2],f'{k2} of {n2} hospitals fall short; all {sum(1 for r in m2 if r["g"]=="hh")} public hospitals meet it',minibars(2,"unins",pct,14)),
 (3,Q[3],M[3],f'{k1} of {n1} general hospitals fall short',minibars(3,"psi",lambda v:f"{v:.2f}",2.0)),
 (4,Q[4],M[4],f'{k4} of {n4} nonprofits fall short, ${-S["lown_deficit_total"]:.0f}M combined',minilown()),
]
cards=[]
for i,(n,q,m,h,svg) in enumerate(steps):
    cards.append(f'<a class="step" href="#m{n}"><div class="num">{n}</div><div class="stxt"><div class="q">{E(q)}</div><div class="m">{E(m)}</div><div class="h">{E(h)}</div></div><div class="sviz">{svg}</div></a>')
    if i<len(steps)-1: cards.append('<div class="arrow" aria-hidden="true"><svg width="18" height="12" viewBox="0 0 18 12"><path d="M2 2 L9 9 L16 2" fill="none" stroke="#9aa5b3" stroke-width="2.2" stroke-linecap="round"/></svg></div>')
lead=(f'<section class="page lead" id="m0"><header class="band"><span>NYC Hospital Accountability Dashboard</span><span>Draft, page 1 of {NPAGES}</span></header>'
 '<div class="kicker">Healthcare affordability: medical debt prevention</div><h2>How NYC hospitals can prevent medical debt</h2>'
 '<p class="note">'+E(NOTE)+'</p>'
 '<p class="sub">Four questions on whether hospitals meet their obligations to patients who can\'t pay, each with a simple benchmark. Bars show each group\'s median hospital; the dashed line is the benchmark.</p>'
 f'<div class="legend">{LEG}</div><div class="flow">{"".join(cards)}</div>'
 '<div class="gap"><b>Not shown yet:</b> medical debt itself (court records, surveys), Lown\'s fair share for 2024, and audited 2024 figures.</div>'
 '<div class="foot"><p class="src">Sources: NY Institutional Cost Reports 2024 as filed, not yet audited; SPARCS 2024; Lown Institute, 2019 data. '+E(SRC)+' Benchmarks are proposed for discussion.</p></div></section>')

c1=chart(m1,["psi"],lambda r:f'{r["psi"]:.2f}',2.0,lambda v:f"{v:.1f}",ref=1.0,ref_label="Benchmark: 1.0",avail=470)
p1=page(4,3,Q[3], M[3]+" 2024. Benchmark 1.0, a fair share.</p><p class=\"sub why\">"+W3+"",
 tiles(3,"psi",lambda v:f"{v:.2f}"),LEG,c1,
 "Proportional Share Index: Medicaid and self-pay (uninsured) discharges. Specialty hospitals left out: "+", ".join(d["spec1"])+". Not in SPARCS: "+", ".join(d["miss1"])+".",
 "Sources: SPARCS 2024; NY Institutional Cost Report 2024 (beds). Method: Maru et al., Health Affairs Scholar 2025.")

c2=chart(m2,["uninsured_pct","insured_pct"],lambda r:pct(r["pct"]),22,lambda v:f"{v:.0f}%",ref=5.0,ref_label="Benchmark: 5%")
p2=page(3,2,Q[2], M[2]+" 2024. Benchmark 5%.",
 tiles(2,"unins",pct),LEG+seglegend(["Uninsured patients","Insured patients' deductibles and copays"]),c2,
 "Not in the 2024 filing: "+", ".join(d["miss23"])+". Valued at cost.",
 "Source: NY Institutional Cost Report 2024 as filed, Exhibit 49 line 123 ÷ operating expenses.")

c4=chart(m4,["denied_pct","pending_pct","incomplete_pct"],lambda r:pct(r["not_approved_pct"]),100,lambda v:f"{v:.0f}%",VW=120,
 extra_fn=lambda r:f'of {kround(r["applications"])}',ref=50.0,ref_label="Benchmark: 50%")
p3=page(2,1,Q[1], M[1]+" 2024. Benchmark 50% or fewer. Grey figure: applications.</p><p class=\"sub why\">"+W1+"",
 tiles(1,"notapp",pct),LEG+seglegend(["Denied","Pending","Incomplete"]),c4,
 "Not shown: NYC Health + Hospitals; hospitals that reported nothing denied, pending or incomplete ("+", ".join(nodata4)+"); and those not in the 2024 filing ("+", ".join(x for x in d["miss4"] if "H+H" not in x)+"). Pending and incomplete counted at year end.",
 "Source: NY Institutional Cost Report 2024 as filed, Exhibit 50.")

c5=dchart(m5,"fair_share_musd",-500,100,100)
p4=page(5,4,Q[4], M[4]+" 2019. Benchmark $0.</p><p class=\"sub why\">"+W4+"",
 lowntiles(),LEG,c5,
 "Private nonprofits only. Counts financial assistance, community programs and subsidized services, not Medicaid shortfall, research or teaching. Mount Sinai West and Morningside was St. Luke's and Roosevelt in 2019.",
 "Source: Lown Institute (Nov 2022), 2019 data, reproduced as published.")

opts="".join(f'<option value="{E(k)}">{E(v)}</option>' for k,v in sorted(d["name_by_opcert"].items(), key=lambda kv: kv[1]))
css=open(os.path.join(B,"style3.css")).read()
doc=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<title>NYC hospital metrics: printable mockup</title>
<meta name="claude:search" content="A printable draft dashboard on how NYC hospitals can prevent medical debt: a lead-in page and four question pages, one per letter-size sheet, each a bar chart of every hospital. The questions cover financial assistance denied or stalled, free care, treating a share of patients who can't pay (Proportional Share Index), and whether nonprofits provide care worth at least their tax break (Lown Institute), each against a simple benchmark, best performers on top. Hospitals are colored as NYC Health + Hospitals, other safety net or not safety net, and each page links to an interactive Datawrapper chart.">
<style>{css}</style></head><body>
<div class="toolbar"><label>Highlight a hospital <select id="hl"><option value="">None</option>{opts}</select></label>
<button onclick="window.print()">Print {NPAGES} pages</button><span class="hint">The lead-in and each question print on their own 8.5 × 11 page.</span></div>
<div class="intro"><b>Draft mockup for discussion.</b> Numbers come from each hospital's own 2024 filings, SPARCS and the Lown Institute. Pick a hospital above to highlight it on every page before printing.</div>
{lead}{p3}{p2}{p1}{p4}
<script>
document.getElementById('hl').addEventListener('change', e => {{
  const k = e.target.value;
  document.querySelectorAll('.row').forEach(r => r.classList.toggle('hl', k !== '' && r.dataset.key === k));
}});
</script>
</body></html>'''
open(os.path.join(OUT,"index.html"),"w").write(doc); print("ok", len(doc))

# ---------- overview section on charts.html (same cards, linking to each embedded chart) ----------
import re
ocards=[]
for i,(n,q,m,h,svg) in enumerate(steps):
    ocards.append(f'<a class="step" href="#q{n}"><div class="num">{n}</div><div class="stxt"><div class="q">{E(q)}</div><div class="m">{E(m)}</div><div class="h">{E(h)}</div></div><div class="sviz">{svg}</div></a>')
    if i<len(steps)-1: ocards.append('<div class="arrow" aria-hidden="true"><svg width="18" height="12" viewBox="0 0 18 12"><path d="M2 2 L9 9 L16 2" fill="none" stroke="#9aa5b3" stroke-width="2.2" stroke-linecap="round"/></svg></div>')
ocss=('<style id="ovcss">#overview h2{font-size:20px;margin:0 0 4px;color:var(--navy)}#overview .osub{color:var(--muted);font-size:14px;margin:0 0 10px}'
 '#overview .legend{font-size:13px;margin-bottom:4px}#overview .flow{display:flex;flex-direction:column;margin-top:8px}'
 '#overview .step{display:grid;grid-template-columns:40px 1fr 250px;gap:14px;align-items:center;padding:12px 14px;border:1px solid #dfe4ea;border-radius:12px;color:inherit;text-decoration:none;background:#fff}'
 '#overview .step:hover{border-color:#9fb6d3;background:#f8fbff}'
 '#overview .num{width:34px;height:34px;border-radius:50%;background:var(--navy);color:#fff;font-weight:700;font-size:16px;display:flex;align-items:center;justify-content:center}'
 '#overview .q{font-size:15.5px;font-weight:700;line-height:1.25}#overview .m{font-size:12.5px;color:var(--muted);line-height:1.4;margin:3px 0 5px}'
 '#overview .h{font-size:13px;font-weight:600;color:#1b2b40}#overview .arrow{display:flex;justify-content:center;padding:3px 0}'
 '#overview .mini{width:100%;max-width:250px;height:auto}#overview .mini .mv{font-size:11px;font-weight:600;fill:#333}#overview .mini .mb{font-size:10px;font-weight:700;fill:var(--ink)}'
 '#overview .ref{stroke:var(--ink);stroke-width:1.6;stroke-dasharray:5 3}'
 '#overview .gap{margin-top:12px;background:#fff8e6;border:1px solid #f1dfae;border-radius:10px;padding:10px 13px;font-size:13px;line-height:1.45;color:#3d3420}'
 '@media (max-width:620px){#overview .step{grid-template-columns:34px 1fr;gap:10px}#overview .sviz{grid-column:1/-1}}</style>')
ov=('<!--overview-->'+ocss+'<section id="overview"><h2>Overview</h2>'
 '<p class="osub">Four questions on whether hospitals meet their obligations to patients who can\'t pay, each with a simple benchmark. Bars show each group\'s median hospital; the dashed line is the benchmark. Tap a question to see every hospital.</p>'
 f'<div class="legend">{LEG}</div><div class="flow">{"".join(ocards)}</div>'
 '<div class="gap"><b>Not shown yet:</b> medical debt itself (court records, surveys), Lown\'s fair share for 2024, and audited 2024 figures.</div></section><!--/overview-->')
cp=os.path.join(OUT,"charts.html"); ch=open(cp).read()
if '<!--overview-->' in ch: ch=re.sub(r'<!--overview-->.*?<!--/overview-->', lambda _:ov, ch, flags=re.S)
else: ch=ch.replace('<section id="q1">', ov+'\n<section id="q1">',1)
open(cp,"w").write(ch); print("charts overview ok")

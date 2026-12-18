# Builds index.html: the Medical Debt Prevention Dashboard Draft.
# Run through page3.py (python build/page3.py), which defines the data, questions and counts used here.
# Tabs: Summary, one per question (embedded Datawrapper chart), Notes. Print shows every tab,
# with Datawrapper's static chart image in place of each interactive chart.

TITLE = "Medical Debt Prevention Dashboard Draft"
DRAFT = "Draft for discussion, not for distribution."
GH = "https://github.com/nychealthsystems/nyc-hospital-medical-debt"
HEIGHT = {1: 710, 2: 1039, 3: 959, 4: 842}

nhh = sum(1 for r in m2 if r["g"] == "hh")
W2 = ("<b>Why it matters:</b> Free and discounted care means patients who can't pay are not billed in the first place, "
      "so the bill never turns into debt.")

# (tab id, tab label, question number, finding headline, why line, what it can't show, source line)
TABS = [
 ("assistance", "Financial assistance", 1,
  f"At {k3} of {n3} hospitals, more than 1 in 10 applications for help are denied, still pending or incomplete",
  W1,
  "Hospitals fill in the form differently, and it misses patients who were never told about help or never applied.",
  "Source: NY Institutional Cost Reports 2024, audited (Exhibit 50)."),
 ("freecare", "Free care", 2,
  f"{k2} of {n2} hospitals spend less than 5% on free care. All {nhh} public hospitals meet it",
  W2,
  "How many patients were helped.",
  "Source: NY Institutional Cost Reports 2024, audited (Exhibit 49), ÷ operating spending."),
 ("share", "Share of patients", 3,
  f"{k1} of {n1} general hospitals treat less than their share of Medicaid and uninsured patients",
  W3,
  "Emergency room and clinic visits. It counts overnight stays only.",
  "Sources: SPARCS 2024 inpatient discharges; NY Institutional Cost Reports 2024, audited (beds)."),
 ("taxbreak", "Tax break", 4,
  f"{k4} of {n4} nonprofits provide less care than their tax break is worth, ${sig2(-S['lown_deficit_total']):.0f}M combined",
  W4,
  "Lown's figures are for 2023, and the tax break is an estimate.",
  "Source: Lown Institute, Fair Share Spending 2026 (2023 data), as published."),
]

ARROW = ('<div class="arrow" aria-hidden="true"><svg width="18" height="12" viewBox="0 0 18 12">'
         '<path d="M2 2 L9 9 L16 2" fill="none" stroke="#9aa5b3" stroke-width="2.2" stroke-linecap="round"/></svg></div>')
tid = {t[2]: t[0] for t in TABS}
cards = []
for i, (n, q, m, h, svg) in enumerate(steps):
    cards.append(f'<a class="step" href="#{tid[n]}"><div class="num">{n}</div><div class="stxt"><div class="q">{E(q)}</div>'
                 f'<div class="m">{E(m)}</div><div class="h">{E(h)}</div></div><div class="sviz">{svg}</div></a>')
    if i < len(steps) - 1:
        cards.append(ARROW)

PBAND = f'<div class="pband"><span>{TITLE}</span><span>{DRAFT}</span></div>'

summary = (f'<div class="panel" id="summary"><section class="page">{PBAND}'
  f'<h1>{TITLE}</h1><p class="note">{E(NOTE)}</p>'
  f'<div class="flow">{"".join(cards)}</div><div class="legend">{LEG}</div>'
  '<div class="foot"><p class="src">Sources: NY Institutional Cost Reports 2024, audited; SPARCS 2024 inpatient discharges; '
  'Lown Institute, 2023 data (2026 report). ' + E(SRC) + ' Benchmarks are proposed for discussion. '
  f'{DRAFT} How each question is calculated: <a href="#notes">Notes tab</a>.</p></div></section></div>')

panels = [summary]
for t, label, n, head, why, gap, src in TABS:
    dw = DW[n]; cid = dw.split("/")[0]
    panels.append(
      f'<div class="panel" id="{t}"><section class="page">{PBAND}'
      f'<div class="kicker">Question {n} of 4</div><h2>{E(head)}</h2><p class="why">{why}</p>'
      f'<iframe title="{n}. {E(Q[n])}" aria-label="Stacked Bars" id="datawrapper-chart-{cid}" data-src="https://datawrapper.dwcdn.net/{dw}/" '
      f'scrolling="no" frameborder="0" style="width:0;min-width:100%!important;border:none;" height="{HEIGHT[n]}" data-external="1"></iframe>'
      f'<img class="pimg" src="https://datawrapper.dwcdn.net/{cid}/full.png" alt="{n}. {E(Q[n])} (chart)">'
      f'<p class="gap"><b>What it can\'t show:</b> {E(gap)}</p>'
      f'<div class="foot"><p class="src">{E(src)} How it\'s calculated: <a href="#notes">Notes tab</a>. {DRAFT}</p></div>'
      '</section></div>')

notes_body = open(os.path.join(B, "notes_body.html")).read()
panels.append(f'<div class="panel" id="notes"><section class="page notes">{PBAND}<h2 class="nh">Notes</h2>{notes_body}'
              f'<div class="foot"><p class="src">{DRAFT}</p></div></section></div>')

nav = ('<a href="#summary" data-t="summary">Summary</a>'
       + "".join(f'<a href="#{t}" data-t="{t}">{n} {label}</a>' for t, label, n, *_ in TABS)
       + '<a href="#notes" data-t="notes">Notes</a>')

SITE_CSS = r'''
:root{--ink:#14181f;--muted:#5b6573;--navy:#0f2a4a;--good:#0b7a5c;--warn:#9a5a00;--accent:#1b64b8}
*{box-sizing:border-box}
body{margin:0;background:#e9edf2;font:16px/1.55 Inter,"Helvetica Neue",Arial,sans-serif;color:var(--ink)}
.top{position:sticky;top:0;z-index:5;background:var(--navy);color:#fff;padding:10px 16px;display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.top .ttl{font-weight:700;font-size:14px;margin-right:6px}
.tabs{display:flex;flex-wrap:wrap;gap:6px;flex:1}
.tabs a{color:#fff;text-decoration:none;font-size:13px;font-weight:600;border:1px solid rgba(255,255,255,.4);border-radius:6px;padding:3px 10px}
.tabs a.on{background:#fff;color:var(--navy);border-color:#fff}
.printbtn{font:600 13px Inter,Arial,sans-serif;background:#fff;color:var(--navy);border:0;border-radius:6px;padding:5px 14px;cursor:pointer;text-decoration:none;display:inline-block}
main{max-width:800px;margin:0 auto;padding:16px}
.page{background:#fff;border-radius:10px;box-shadow:0 2px 10px rgba(15,42,74,.10);padding:22px;margin:0 0 16px}
.pband{display:none}
h1{font-size:30px;line-height:1.15;margin:0 0 10px;color:var(--navy)}
h2{font-size:22px;line-height:1.25;margin:4px 0 8px;color:var(--navy)}
.kicker{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.note{margin:0;font-size:16px}
.why{margin:0 0 12px;font-size:15px;color:#2b3440}
.gap{margin:12px 0 0;font-size:14px;background:#fff8e6;border:1px solid #f1dfae;border-radius:8px;padding:8px 12px;color:#3d3420}
.pimg{display:none}
.foot{margin-top:14px;border-top:1px solid #e3e7ec;padding-top:10px}
.src{font-size:12.5px;color:var(--muted);margin:0}
a{color:var(--accent)}
.legend{display:flex;flex-wrap:wrap;gap:16px;font-size:13px;margin-top:12px}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.flow{display:flex;flex-direction:column;margin-top:16px}
.step{display:grid;grid-template-columns:40px 1fr 250px;gap:14px;align-items:center;padding:12px 14px;border:1px solid #dfe4ea;border-radius:12px;color:inherit;text-decoration:none;background:#fff}
.step:hover{border-color:#9fb6d3;background:#f8fbff}
.num{width:34px;height:34px;border-radius:50%;background:var(--navy);color:#fff;font-weight:700;font-size:16px;display:flex;align-items:center;justify-content:center}
.q{font-size:15.5px;font-weight:700;line-height:1.25}
.m{font-size:12.5px;color:var(--muted);line-height:1.4;margin:3px 0 5px}
.h{font-size:13px;font-weight:600;color:#1b2b40}
.arrow{display:flex;justify-content:center;padding:3px 0}
.mini{width:100%;max-width:250px;height:auto}.mini .mv{font-size:11px;font-weight:600;fill:#333}.mini .mb{font-size:10px;font-weight:700;fill:var(--ink)}
.ref{stroke:var(--ink);stroke-width:1.6;stroke-dasharray:5 3}
.notes section{margin:0 0 22px}
.notes h2{font-size:19px}
.nh{font-size:26px!important}
.what{margin:0 0 4px}
.links{margin:0;line-height:1.8}
.facts{font-size:14px;color:var(--muted);margin:0 0 10px}
.facts b{color:var(--ink);font-weight:600}
.calc{font-size:14px;margin:0 0 12px}
.plain{margin:0;padding-left:20px;font-size:15px;line-height:1.5}.plain li{margin:0 0 6px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.col{border-radius:8px;padding:12px 14px;background:#f5f7fa;border-top:4px solid var(--muted)}
.col.s{border-top-color:var(--good)}.col.l{border-top-color:var(--warn)}.col.o{border-top-color:var(--accent)}
.col h3{margin:0 0 6px;font-size:13px;letter-spacing:.06em;text-transform:uppercase}
.col.s h3{color:var(--good)}.col.l h3{color:var(--warn)}.col.o h3{color:var(--accent)}
.col ul{margin:0;padding-left:18px;font-size:14px;line-height:1.45}.col li{margin:0 0 6px}
@media (max-width:720px){.grid{grid-template-columns:1fr}}
@media (max-width:620px){.step{grid-template-columns:34px 1fr;gap:10px}.sviz{grid-column:1/-1}main{padding:10px}.page{padding:16px}h1{font-size:25px}h2{font-size:19px}}
@page{size:letter;margin:0.45in}
@media print{
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 body{background:#fff;font-size:13px}
 .top,iframe{display:none!important}
 main{max-width:none;padding:0}
 .panel,.panel[hidden]{display:block!important}
 .panel+.panel{break-before:page}
 .page{box-shadow:none;border-radius:0;padding:0;margin:0}
 .pband{display:flex;justify-content:space-between;gap:12px;background:var(--navy);color:#fff;font-size:10.5px;font-weight:600;padding:5px 10px;margin:0 0 10px}
 .pimg{display:block;max-width:100%;max-height:7.15in;margin:0 auto;object-fit:contain}
 h1{font-size:24px}h2{font-size:18px}
 .step{break-inside:avoid;padding:8px 12px}
 .notes section,.col,.gap{break-inside:avoid}
 a{color:inherit;text-decoration:none}
}
'''

SITE_JS = r'''
(function(){
 var panels=[].slice.call(document.querySelectorAll('.panel')), links=[].slice.call(document.querySelectorAll('.tabs a'));
 var alias={q1:'assistance',q2:'freecare',q3:'share',q4:'taxbreak',m1:'assistance',m2:'freecare',m3:'share',m4:'taxbreak'};
 function load(p){var f=p.querySelector('iframe[data-src]'); if(f){f.src=f.getAttribute('data-src'); f.removeAttribute('data-src');}}
 function show(id,scroll){
  id=alias[id]||id; if(!document.getElementById(id)||!document.getElementById(id).classList.contains('panel')) id='summary';
  panels.forEach(function(p){p.hidden=(p.id!==id); if(p.id===id) load(p);});
  links.forEach(function(a){a.classList.toggle('on',a.getAttribute('data-t')===id); if(a.getAttribute('data-t')===id) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current');});
  if(scroll) window.scrollTo(0,0);
 }
 window.addEventListener('hashchange',function(){show(location.hash.slice(1),true);});
 show(location.hash.slice(1),false);
 window.addEventListener('message',function(e){var h=e.data&&e.data['datawrapper-height']; if(h===void 0) return;
  var fs=document.querySelectorAll('iframe'); for(var k in h) for(var i=0;i<fs.length;i++) if(fs[i].contentWindow===e.source) fs[i].style.height=h[k]+'px';});
})();
'''

site = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{SITE_CSS}</style></head><body>
<header class="top"><span class="ttl">{TITLE}</span><nav class="tabs" aria-label="Dashboard tabs">{nav}</nav>
<a class="printbtn" id="printall" href="printable.html" title="Letter-size version, one page per metric, with hospital highlight">Print</a></header>
<main>
{"".join(panels)}
</main>
<script>{SITE_JS}</script>
</body></html>
'''
open(os.path.join(OUT, "index.html"), "w").write(site); print("dashboard ok", len(site))

# Old addresses forward to the matching tab.
def fwd(name, target):
    open(os.path.join(OUT, name), "w").write(
      f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>'
      f'<link rel="canonical" href="index.html{target}"><meta http-equiv="refresh" content="0; url=index.html{target}">'
      f'<script>location.replace("index.html"+(location.hash||"{target}"));</script></head>'
      f'<body><a href="index.html{target}">{TITLE}</a></body></html>\n')
fwd("charts.html", "#summary"); fwd("notes.html", "#notes"); fwd("methods.html", "#notes")
print("redirects ok")

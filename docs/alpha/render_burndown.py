#!/usr/bin/env python3
"""Render elapsed verified Alpha burndown only; never display future or imputed actuals."""
import csv
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "relay-alpha-burndown.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
dates = [date.fromisoformat(r["date"]) for r in rows]
assert dates == sorted(set(dates))
assert dates[0] == date(2026, 12, 1)
ideal = [float(r["ideal_remaining"]) if r["ideal_remaining"].strip() else None for r in rows]
actual = [int(r["verified_actual_remaining"]) if r["verified_actual_remaining"].strip() else None for r in rows]
assert all(v >= 0 for v in ideal + actual if v is not None)
known = [(i, v) for i, v in enumerate(actual) if v is not None]
assert known, "No verified baseline"
last = known[-1][0]
baseline = next(i for i,v in enumerate(ideal) if v is not None)
assert baseline == dates.index(date(2026,12,27))
assert actual[baseline] == 11
assert all(v is None for v in actual[:baseline])
top = max(11, max(v for _,v in known))
W,H,L,R,T,B = 1080,560,84,90,105,80
pw,ph = W-L-R,H-T-B
span = max(1,(dates[last]-dates[0]).days)
x = lambda i: L+pw*(dates[i]-dates[0]).days/span
y = lambda v: T+ph*(1-v/top)
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Project Relay Alpha release burndown, verified progress only">',
     '<title>Project Relay Alpha release burndown</title>',
     f'<desc>Elapsed dates through {dates[last]:%B %d, %Y}. No comparable observations before December 27, 2026. Future progress is not plotted.</desc>',
     '<rect width="100%" height="100%" fill="#fff"/>',
     '<g font-family="system-ui, sans-serif" fill="#172a39">',
     '<text x="30" y="38" font-size="25" font-weight="700">Project Relay | Alpha release burndown</text>',
     f'<text x="30" y="65" font-size="14" fill="#53616e">Dec 1, 2026 to {dates[last]:%b %d, %Y} | Conditional target: Feb 1, 2027</text>',
     f'<rect x="{L}" y="{T}" width="{x(baseline)-L:.1f}" height="{ph}" fill="#f1f4f6"/>']
for v in range(top+1):
    p += [f'<line x1="{L}" y1="{y(v):.1f}" x2="{W-R}" y2="{y(v):.1f}" stroke="#e0e6eb"/>',
          f'<text x="{L-13}" y="{y(v)+4:.1f}" font-size="12" text-anchor="end">{v}</text>']
ticks = sorted(set([0,last]+list(range(7,last-3,7))))
for i in ticks:
    p.append(f'<text x="{x(i):.1f}" y="{H-B+23}" font-size="12" text-anchor="middle">{dates[i]:%b %d}</text>')
p += [f'<text x="20" y="{T+ph/2}" font-size="13" text-anchor="middle" transform="rotate(-90 20 {T+ph/2})">Remaining acceptance gates</text>',
      f'<text x="{(L+x(baseline))/2:.1f}" y="{T+ph/2-8}" font-size="15" fill="#53616e" text-anchor="middle">No comparable daily observations</text>',
      f'<text x="{(L+x(baseline))/2:.1f}" y="{T+ph/2+16}" font-size="13" fill="#53616e" text-anchor="middle">Dec 1–26</text>']
ref = [(i,ideal[i]) for i in range(baseline,last+1) if ideal[i] is not None]
if len(ref)>1:
    p.append('<polyline points="'+' '.join(f'{x(i):.1f},{y(v):.1f}' for i,v in ref)+'" fill="none" stroke="#687783" stroke-width="2.5" stroke-dasharray="7 5"/>')
for (i,v),(j,w) in zip(known,known[1:]):
    if j == i+1:
        p.append(f'<line x1="{x(i):.1f}" y1="{y(v):.1f}" x2="{x(j):.1f}" y2="{y(w):.1f}" stroke="#15803d" stroke-width="3"/>')
for i,v in known:
    p.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="5" fill="#15803d" stroke="#fff" stroke-width="1.5"/>')
v=actual[last]
p.append(f'<text x="{x(last)-10:.1f}" y="{y(v)-12:.1f}" font-size="13" fill="#166534" text-anchor="end">Actual: {v}'+(' (baseline = ideal)' if last==baseline else '')+'</text>')
for lx,color,label,dash in [(84,"#687783","Elapsed ideal pace",True),(350,"#15803d","Verified actual",False)]:
    p.append(f'<line x1="{lx}" y1="538" x2="{lx+32}" y2="538" stroke="{color}" stroke-width="3"'+(' stroke-dasharray="7 5"' if dash else '')+'/>')
    p.append(f'<text x="{lx+42}" y="543" font-size="13">{label}</text>')
p.append('</g></svg>')
(root / "relay-alpha-burndown.svg").write_text("\n".join(p)+"\n",encoding="utf-8")

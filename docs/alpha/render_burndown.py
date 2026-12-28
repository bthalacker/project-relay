#!/usr/bin/env python3
"""Render the public Alpha burndown from its CSV using the standard library."""
import csv
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "relay-alpha-burndown.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
dates = [date.fromisoformat(r["date"]) for r in rows]
assert dates == sorted(set(dates)) and len(dates) > 1
ideal = [float(r["ideal_remaining"]) for r in rows]
plan = [int(r["planned_remaining"]) for r in rows]
actual = [int(r["verified_actual_remaining"]) if r["verified_actual_remaining"].strip() else None for r in rows]
assert all(v >= 0 for v in ideal + plan + [v for v in actual if v is not None])
known = [(i, v) for i, v in enumerate(actual) if v is not None]
top = max(1, int(max(ideal + plan + [v for _, v in known]) + .999999))
W, H, L, R, T, B = 1080, 560, 84, 54, 100, 80
pw, ph = W-L-R, H-T-B
span = (dates[-1]-dates[0]).days
x = lambda i: L+pw*(dates[i]-dates[0]).days/span
y = lambda v: T+ph*(1-v/top)
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Project Relay Alpha release burndown">',
     '<title>Project Relay Alpha release burndown</title>',
     '<rect width="100%" height="100%" fill="#fff"/>',
     '<g font-family="system-ui, sans-serif" fill="#172a39">',
     '<text x="30" y="38" font-size="25" font-weight="700">Project Relay | Alpha release burndown</text>',
     f'<text x="30" y="65" font-size="14" fill="#53616e">{dates[0]:%b %d, %Y} to {dates[-1]:%b %d, %Y} | Conditional target</text>',
     f'<path d="M{L} {y(ideal[0])} L{W-R} {y(ideal[-1])} L{W-R} {T} L{L} {T} Z" fill="#fef2f2"/>',
     f'<path d="M{L} {y(ideal[0])} L{W-R} {y(ideal[-1])} L{W-R} {H-B} L{L} {H-B} Z" fill="#f0fdf4"/>']
for v in range(top+1):
    p += [f'<line x1="{L}" y1="{y(v):.1f}" x2="{W-R}" y2="{y(v):.1f}" stroke="#e0e6eb"/>',
          f'<text x="{L-13}" y="{y(v)+4:.1f}" font-size="12" text-anchor="end">{v}</text>']
for i in sorted(set([0, len(rows)-1] + list(range(7,len(rows)-3,7)))):
    p.append(f'<text x="{x(i):.1f}" y="{H-B+23}" font-size="12" text-anchor="middle">{dates[i]:%b %d}</text>')
p += [f'<text x="20" y="{T+ph/2}" font-size="13" text-anchor="middle" transform="rotate(-90 20 {T+ph/2})">Remaining acceptance gates</text>',
      '<text x="810" y="145" font-size="15" fill="#a33b3b" text-anchor="middle">Behind ideal pace</text>',
      '<text x="280" y="440" font-size="15" fill="#166534" text-anchor="middle">Ahead of ideal pace</text>',
      '<polyline points="'+' '.join(f'{x(i):.1f},{y(v):.1f}' for i,v in enumerate(ideal))+'" fill="none" stroke="#687783" stroke-width="2.5" stroke-dasharray="7 5"/>']
step = f'M{x(0):.1f} {y(plan[0]):.1f}'
for i in range(1,len(rows)):
    step += f' H{x(i):.1f} V{y(plan[i]):.1f}'
p.append(f'<path d="{step}" fill="none" stroke="#23659a" stroke-width="3"/>')
if len(known)>1:
    p.append('<polyline points="'+' '.join(f'{x(i):.1f},{y(v):.1f}' for i,v in known)+'" fill="none" stroke="#15803d" stroke-width="3"/>')
for i,v in known:
    p.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="5" fill="#15803d" stroke="#fff" stroke-width="1.5"/>')
for lx,color,label,dash in [(84,"#687783","Linear ideal",True),(300,"#23659a","Milestone plan",False),(545,"#15803d","Verified actual",False)]:
    p.append(f'<line x1="{lx}" y1="538" x2="{lx+32}" y2="538" stroke="{color}" stroke-width="3"'+(' stroke-dasharray="7 5"' if dash else '')+'/>')
    p.append(f'<text x="{lx+42}" y="543" font-size="13">{label}</text>')
p.append('</g></svg>')
(root / "relay-alpha-burndown.svg").write_text("\n".join(p)+"\n",encoding="utf-8")

#!/usr/bin/env python3
"""Render a retrospective selected-milestone burndown plus live Alpha gate observations."""
import csv
from datetime import date, timedelta
from pathlib import Path

root = Path(__file__).resolve().parent
def read(name):
    with (root / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

history = read("retrospective-milestones.csv")
daily = read("relay-alpha-burndown.csv")
start, baseline, target = date(2026,12,1), date(2026,12,27), date(2027,2,1)
historic_dates = [date.fromisoformat(r["documented_by"]) for r in history]
assert len({r["id"] for r in history}) == len(history)
assert all(start <= d <= baseline for d in historic_dates)
initial = len(history) + 11
live = [(date.fromisoformat(r["date"]), int(r["verified_actual_remaining"]))
        for r in daily if r["verified_actual_remaining"].strip()]
assert live and live[0] == (baseline, 11)
assert live == sorted(live) and all(d >= baseline and n >= 0 for d,n in live)
last = live[-1][0]
historic = [(d, initial-sum(v<=d for v in historic_dates)) for d in sorted(set(historic_dates))]
assert historic[-1] == (baseline,11)
W,H,L,R,T,B = 1080,590,84,78,110,110
pw,ph = W-L-R,H-T-B
top = max(initial, max(n for _,n in live))
x = lambda d: L+pw*(d-start).days/max(1,(last-start).days)
y = lambda n: T+ph*(1-n/top)
ideal = lambda d: max(0,initial*(target-d).days/(target-start).days)
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Retrospective and current Alpha milestone burndown">',
 '<title>Project Relay | Retrospective Alpha milestone burndown</title>',
 '<desc>Selected scope reconstructed after the fact. Historical points use documentation dates; no actual observation is invented at December 1. The official release baseline begins December 27. Future dates are not plotted.</desc>',
 '<rect width="100%" height="100%" fill="white"/>',
 '<g font-family="system-ui,sans-serif" fill="#172a39">',
 '<text x="30" y="34" font-size="24" font-weight="700">Project Relay | Alpha milestone burndown</text>',
 f'<text x="30" y="60" font-size="14">Dec 1, 2026 to {last:%b %d, %Y} | Conditional target: Feb 1, 2027</text>',
 f'<text x="30" y="81" font-size="13" fill="#53616e">Retrospective selected scope: {len(history)} documented foundation milestones + 11 release gates</text>']
for n in sorted(set([0,top]+list(range(3,top,3)))):
    p += [f'<line x1="{L}" y1="{y(n):.1f}" x2="{W-R}" y2="{y(n):.1f}" stroke="#e0e6eb"/>',
          f'<text x="{L-12}" y="{y(n)+4:.1f}" font-size="12" text-anchor="end">{n}</text>']
p.append(f'<text x="20" y="{T+ph/2}" font-size="13" text-anchor="middle" transform="rotate(-90 20 {T+ph/2})">Selected outcomes remaining</text>')
ticks = sorted(set([start,last]+[start+timedelta(days=i) for i in range(7,(last-start).days-3,7)]))
for d in ticks:
    p.append(f'<text x="{x(d):.1f}" y="{H-B+23}" font-size="12" text-anchor="middle">{d:%b %d}</text>')
p += [f'<line x1="{x(start):.1f}" y1="{y(ideal(start)):.1f}" x2="{x(last):.1f}" y2="{y(ideal(last)):.1f}" stroke="#687783" stroke-width="2.5" stroke-dasharray="7 5"/>',
      f'<line x1="{x(baseline):.1f}" y1="{T}" x2="{x(baseline):.1f}" y2="{H-B}" stroke="#9aa8b3" stroke-dasharray="3 4"/>',
      f'<text x="{x(baseline)-8:.1f}" y="{T+17}" font-size="12" text-anchor="end" fill="#53616e">Official baseline: Dec 27</text>',
      f'<text x="{(x(start)+x(historic[0][0]))/2:.1f}" y="{T+ph*.48:.1f}" font-size="13" text-anchor="middle" fill="#53616e">No dated observations</text>']
# The staircase represents documentation dates, not reconstructed daily measurements.
path = f'M{x(historic[0][0]):.1f} {y(historic[0][1]):.1f}'
for d,n in historic[1:]:
    path += f' H{x(d):.1f} V{y(n):.1f}'
p.append(f'<path d="{path}" fill="none" stroke="#23659a" stroke-width="2.5" stroke-dasharray="4 3"/>')
for d,n in historic:
    p.append(f'<circle cx="{x(d):.1f}" cy="{y(n):.1f}" r="5" fill="#23659a" stroke="white" stroke-width="1"/>')
for (d,n),(e,m) in zip(live,live[1:]):
    if (e-d).days == 1:
        p.append(f'<line x1="{x(d):.1f}" y1="{y(n):.1f}" x2="{x(e):.1f}" y2="{y(m):.1f}" stroke="#15803d" stroke-width="3"/>')
for d,n in live:
    p.append(f'<circle cx="{x(d):.1f}" cy="{y(n):.1f}" r="5" fill="#15803d" stroke="white" stroke-width="1"/>')
p.append(f'<text x="{x(last)-9:.1f}" y="{y(live[-1][1])+20:.1f}" text-anchor="end" font-size="13" fill="#166534">Verified remaining: {live[-1][1]}</text>')
for lx,c,label,dash in [(84,"#687783","Retrospective ideal",True),(375,"#23659a","Documented milestones",True),(700,"#15803d","Verified release gates",False)]:
    p.append(f'<line x1="{lx}" y1="535" x2="{lx+30}" y2="535" stroke="{c}" stroke-width="3"'+(' stroke-dasharray="5 4"' if dash else '')+'/>')
    p.append(f'<text x="{lx+40}" y="539" font-size="13">{label}</text>')
p.append('<text x="84" y="566" font-size="12" fill="#53616e">Historical counts use documented-by dates, not daily observations. The ideal was calculated retrospectively.</text>')
p.append('</g></svg>')
(root/"retrospective-burndown.svg").write_text("\n".join(p)+"\n",encoding="utf-8")

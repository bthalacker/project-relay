#!/usr/bin/env python3
"""Fixed native Alpha baseline, elapsed dates and observed actuals only."""
import csv
from datetime import date
from pathlib import Path
root=Path(__file__).resolve().parent
with (root/"native-alpha-burndown.csv").open(newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
start,target=date(2027,1,1),date(2027,2,1)
dates=[date.fromisoformat(r["date"]) for r in rows]
assert dates==sorted(set(dates)) and dates[0]==start and dates[-1]==target
assert all(abs(float(r["ideal_remaining"])-10*(target-d).days/31)<=0.00051 for r,d in zip(rows,dates))
known=[(d,int(r["verified_actual_remaining"])) for r,d in zip(rows,dates) if r["verified_actual_remaining"].strip()]
assert known[0]==(start,10) and all(0<=n<=16 for d,n in known)
last=known[-1][0]
W,H,L,R,T,B=960,460,72,55,100,72
pw,ph=W-L-R,H-T-B
x=lambda d:L+pw*(d-start).days/max(1,(last-start).days)
top=max(10, max(n for _,n in known))
y=lambda n:T+ph*(1-n/top)
p=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Native Alpha burndown"><title>Native Alpha burndown</title><rect width="100%" height="100%" fill="white"/><g font-family="system-ui,sans-serif" fill="#172a39">',
'<text x="30" y="35" font-size="24" font-weight="700">Project Relay | Native Alpha burndown</text>',
f'<text x="30" y="62" font-size="14">Jan 1 baseline | Observed through {last:%b %d, %Y} | Conditional target Feb 1</text>']
for n in sorted(set(range(0,top+1,2)) | {top}):
    p.extend([f'<line x1="{L}" y1="{y(n):.2f}" x2="{W-R}" y2="{y(n):.2f}" stroke="#dfe6eb"/>',f'<text x="{L-10}" y="{y(n)+4:.2f}" text-anchor="end" font-size="12">{n}</text>'])
if last>start:
    p.append(f'<line x1="{x(start):.2f}" y1="{y(10):.2f}" x2="{x(last):.2f}" y2="{y(10*(target-last).days/31):.2f}" stroke="#687783" stroke-dasharray="7 5" stroke-width="2.5"/>')
for (a,n),(b,m) in zip(known,known[1:]):
    if (b-a).days==1:p.append(f'<line x1="{x(a):.2f}" y1="{y(n):.2f}" x2="{x(b):.2f}" y2="{y(m):.2f}" stroke="#15803d" stroke-width="3"/>')
for d,n in known:
    p.append(f'<circle cx="{x(d):.2f}" cy="{y(n):.2f}" r="6" fill="#15803d" stroke="white" stroke-width="1.5"/>')
for d in sorted(set([start,last]+[d for d in dates if d<=last and (d-start).days%7==0])):
    p.append(f'<text x="{x(d):.2f}" y="{H-B+22}" font-size="12" text-anchor="middle">{d:%b %d}</text>')
p.append(f'<text x="{min(W-70,x(last)+12):.2f}" y="{y(known[-1][1])-12:.2f}" font-size="13" fill="#166534" text-anchor="{"end" if last>start else "start"}">Actual: {known[-1][1]}</text>')
p.append('<text x="72" y="438" font-size="13" fill="#53616e">Dashed: elapsed fixed ideal | Green: verified actual | Gate count, not effort</text></g></svg>')
(root/"native-alpha-burndown.svg").write_text("\n".join(p)+"\n",encoding="utf-8")

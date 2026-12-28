# Project Relay | Alpha release burndown

**Working target: February 1, 2027.** This is a conditional planning target, not an announced public availability date. Project Relay remains pre-alpha; external testing and downloads are closed.

## Current position

As of December 27, 2026 (baseline):

| Measure | Value |
| --- | ---: |
| Days to target | 36 |
| Baseline acceptance gates | 11 |
| Verified closed since baseline | 0 |
| Remaining | 11 |
| Linear ideal remaining | 11.00 |
| Planned remaining | 11 |
| Actual minus ideal | 0.00 |
| Actual minus plan | 0 |
| Schedule status | On baseline |
| Forecast | Insufficient observations |

![Alpha release burndown](relay-alpha-burndown.svg)

The chart begins December 1, 2026 and ends at the latest verified observation. December 1–26 has no comparable observations for this acceptance-gate scope; those dates remain blank. The verified 11-gate baseline and ideal reference begin December 27. The chart displays only actual observations and the elapsed portion of the ideal line. Above the ideal means behind schedule; below means ahead. At baseline the two values coincide. Future milestone dates remain in the planning register and CSV, not on the chart. February 1 is the conditional target, not an observed outcome.

## Release acceptance inventory

| ID | Gate | Planned close |
| --- | --- | --- |
| A01 | Independent dialogue ownership | Jan 2 |
| A02 | Automatic audio carry publication | Jan 4 |
| A03 | Automatic fade publication | Jan 5 |
| A04 | Terminal audio-only continuation | Jan 7 |
| A05 | Second distinct edit after adoption | Jan 8 |
| A06 | Targeted audible playback QC | Jan 10 |
| A07 | Blind customer workflow acceptance | Jan 17 |
| A08 | Full playback qualification | Jan 22 |
| A09 | Native export qualification | Jan 25 |
| A10 | Single-frame mitigation acceptance | Jan 28 |
| A11 | Alpha release readiness sign-off | Feb 1 |

The [gate register](release-gates.csv) defines the acceptance criteria and current status. The 11 gates are equally counted requirements, not equal estimates of engineering effort, overall product completion, or a reliability percentage. The baseline and intermediate dates are planning estimates. Release readiness takes precedence over the date.

## Verified progress and limitations

**December 27, 2026:** In a bounded disposable development fixture, the installed GUI independently applied an exact repeat with machine-generated evidence. The saved result reopened in the native editor, and contribution checks passed. A live cumulative append preserved prior contributions, added a linked picture/audio pair, reopened, and adopted the result. Bounded recovery and duplicate-operation prevention passed. Eight focused regression tests passed in the latest reported run, with no human interventions during that run. Separate customer-reviewed audio corrections were accepted in the earlier qualification material.

These results do not establish general unattended editing, independent dialogue ownership, automatic carry or fade publication, repeated independent editing after adoption, terminal audio-only continuation, audible transition quality, full playback or native export acceptance. The longstanding unwanted single-frame issue remains provisionally mitigated. Held-out customer testing remains on hold.

## Daily updates

- [Daily burndown data](relay-alpha-burndown.csv)
- [Acceptance gate register](release-gates.csv)
- [Chart generator](render_burndown.py)
- [Historical project progress](../PROJECT_PROGRESS.md)

Record verified gate closure or reopening against its acceptance criterion; never close a gate solely because its planned date passed. Preserve previous dated observations, and record scope changes separately from closures. A day without a verified update stays blank in the actual column, rather than implying a confirmed unchanged count. Keep future observations and unverified historical observations blank. Do not backdate the approved planning baseline. Regenerate the SVG from the CSV after each evidence-supported update, displaying only December 1 through the latest verified observation. Do not display future dates, future ideal segments, milestone steps or forecasts on the public chart. Do not connect actual observations across missing dates.

For a verified date, schedule variance = actual remaining minus ideal remaining; a positive value means behind the linear reference. Also report variance against the stepped milestone plan. Estimate completion only when sufficient comparable observations exist, and label any extrapolation as uncertain.

Only aggregate, public-safe facts are published here. Private project evidence, local paths, copyrighted source material, implementation details and account quota data are excluded.

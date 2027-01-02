# Project Relay | Native Alpha acceptance

Owner-approved January 1, 2027. Conditional internal Alpha target: February 1, 2027. External Beta target: March 1, 2027. No external testing or downloads are open.

## Current position

As of January 2, 2027 UTC (dated engineering evidence).

| Measure | Value |
| --- | ---: |
| Total native acceptance gates | 16 |
| Accepted at baseline (bounded engineering) | 6 |
| Accepted to date | 7 |
| Open | 9 |
| Fixed ideal remaining | 9.68 |
| Actual minus ideal | -0.68 (ahead of ideal) |
| Days to target | 30 |
| Required weekly closure pace | 2.10 |
| Forecast | Insufficient observations |

![Native Alpha burndown](native-alpha-burndown.svg)

The baseline is 10 remaining at January 1, with the fixed straight ideal reaching zero February 1. Actual observations are recorded only when supported; future actuals remain blank. Six pre-baseline engineering accomplishments were accepted on January 1, not retroactively plotted. Gate counts are not estimates of equal effort, product completeness, reliability or release probability.

| Gate | Requirement | Status |
| --- | --- | --- |
| N01 | Project creation and reopening | Accepted, bounded engineering |
| N02 | Persistent preferences | Accepted, bounded engineering |
| N03 | Practical media import | Accepted, bounded paired MKV/MP4 profile |
| N04 | Exact timeline inspection | Open |
| N05 | Approval and mutation safeguards | Accepted, bounded engineering |
| N06 | Interrupted transaction recovery | Accepted, bounded engineering |
| N07 | Append alignment | Accepted, bounded engineering |
| N08 | Selective restoration | Accepted, bounded engineering |
| N09 | Independent audio treatment | Open |
| N10 | Reviewed audio fades | Open |
| N11 | Verified export | Open |
| N12 | Physical playback | Open |
| N13 | Editorial detection | Open |
| N14 | Dialogue ownership safeguards | Open |
| N15 | Owner workflow | Open |
| N16 | Internal release decision | Open |

[Gate register](release-gates.csv) · [Daily series](native-alpha-burndown.csv) · [Chart generator](render_burndown.py)

## Scope and transition

The six baseline engineering gates cover the specific tested creation/reopening, preferences, approval, recovery, append and selective restoration workflows. They do not establish general customer operation, arbitrary recovery, automatic dialogue ownership or production delivery. N03 now covers a bounded representative paired-container import profile; full-episode and arbitrary media support remain unqualified. Reviewed fades, exact and independently verified delivery, physical playback, held-out editorial evaluation and rigorous internal owner workflow remain required. Independent external acceptance is a separate [Beta requirement](../beta/README.md). No external release is authorized by this baseline.

The [original historical Alpha tracker](../alpha/README.md) is frozen at January 1, 2027: one of eleven gates closed within its original supported scope, ten open. Its original observations, fixed ideal and scoped receipts remain unchanged. Different criteria are not combined into one line.

## Daily observations

| Date | Accepted | Open | Evidence |
| --- | ---: | ---: | --- |
| 2027-01-01 | 6 | 10 | Owner-approved baseline based on reviewed stage 8/9 bounded engineering evidence; remaining criteria open. |
| 2027-01-02 | 7 | 9 | N03: paired representative MKV/MP4 engineering profile; all 320 source RGB frames and 588,588 stereo pairs matched; approved trim and reopening verified 240 frames and 441,441 pairs, with 20 targeted holds. No general media, production delivery, audio ownership or owner acceptance credit. |

The first lossless render inherited an unwanted chapter track and was preserved; a separate two-stream copy passed exact verification. The renderer now suppresses inherited chapters and metadata. Four exact still inspections took 11.22 seconds in a batch versus 35.64 seconds separately in one paired measurement. The 4,096-frame guard remains; full episodes, physical playback, reviewed independent audio and production delivery remain open. Beta remains 0 of 10 accepted.

**Stage 20 engineering checkpoint:** Full read-only indexing passed on one representative 23-minute-51-second source, covering 34,303 picture frames and paired correspondence for 63,095,720 selected stereo sample pairs. An interrupted picture scan was completed using five overlap-verified continuation blocks. A separate two-source, 4,160-frame (173.507-second) edited timeline passed exact lossless RGB, timing and 7,651,644-pair PCM verification and saved reopening. Ten targeted rejection controls passed. Full-episode editing remains held because picture and audio endpoints differ; direct compressed-audio seeking and one near-ending picture preroll discrepancy remain unqualified. A pinned read-only owner inspection launcher passed background startup only. Physical playback, independent audio treatments and production delivery remain held. No new acceptance gate closed; seven native Alpha gates accepted, nine open, all ten Beta checks open. No change to the dated burndown series.

**Stage 21 engineering checkpoint:** Full-source admission and one approved leading edit passed on the previously indexed representative episode. The experimental terminal profile preserves independent picture and audio endpoints, with no rounding, padding or truncation. Following a controlled interruption, recovery adopted the approved revision exactly once. Source-backed verification covered all 34,223 retained picture digests and 62,948,573 stereo sample pairs without rendering a complete episode. Seventeen mathematical endpoint checks and thirteen additional rejection checks passed. Earlier two-source evidence remained intact. The new profile is limited to a single terminal source and a bounded approved leading edit; arbitrary editing, detached audio, reviewed fades, production output and physical playback remain unqualified. Three focused picture seeks passed, but the earlier unexplained preroll discrepancy remains recorded. No new acceptance gate closed: seven native Alpha gates accepted, nine open, all ten external Beta checks open. The burndown observations and historical series remain unchanged.

**Stage 22 engineering checkpoint:** A second separately approved leading trim passed in a disposable derivative bound to the original saved project and first approval receipt. The derivative retained independent picture and audio endpoints and both timeline origins. A fresh process verified all 34,143 retained picture digests and 62,801,426 stereo sample pairs from the previously established source evidence. Old, fractional, unapproved, stale and duplicate requests were rejected; the derivative has one new committed receipt and no pending operation. The first receipt is preserved in the original project. Further derivatives, arbitrary editing geometry, detached audio, fades, output and physical playback remain held. This is source-backed timeline verification, not rendered-output qualification. No gate closed; seven native Alpha gates accepted, nine open, all ten Beta checks open. The dated burndown and historical series remain unchanged.

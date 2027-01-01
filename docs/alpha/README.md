# Project Relay | Alpha release burndown

**Internal Alpha target: February 1, 2027.** External Beta has a separate conditional target of March 1, 2027. Alpha is for internal testing and refinement. Project Relay remains pre-alpha; external testing and downloads are closed. See the [Beta readiness plan](../beta/README.md). The original Alpha baseline, ideal line, acceptance criteria and observed counts are unchanged.

## December development history

![Retrospective Alpha milestone burndown](retrospective-burndown.svg)

This expanded historical view selects **21 outcomes** after the fact: ten documented foundation milestones and the unchanged eleven Alpha acceptance gates. Ten foundation milestones have recorded completion evidence within their narrow scopes; one Alpha acceptance gate has closed for supported linked repeats and ten remain open. It is not a percentage of total product completion.

| Documented by | Selected milestones recorded complete | Selected outcomes not yet recorded complete |
| --- | ---: | ---: |
| Dec 1–12 | No comparable dated observations | Unknown |
| Dec 13 | 1 | 20 |
| Dec 14 | 4 | 17 |
| Dec 26 | 6 | 15 |
| Dec 27 | 10 | 11 |
| Dec 28 | 11 | 10 |
| Dec 29 | 11 | 10 |
| Dec 30 | 11 | 10 |
| Dec 31 | 11 | 10 |

The dates identify when the evidence is documented or reported, not necessarily when the work was performed. In particular, the December 14 report summarizes evidence through December 13. The dashed historical staircase represents accumulated documented milestones, not a daily progress measurement. December 1 is the chosen start of the retrospective ideal, not an observed backlog count or a date on which this plan was originally adopted. The ideal is a retrospective linear reference over the selected scope to February 1; it must not be interpreted as a contemporaneous schedule. Only elapsed dates appear. The official release schedule and its 11-gate denominator still begin on December 27.

[Historical milestone register](retrospective-milestones.csv) · [December 14 public evidence report](../QA_MILESTONE_2026-12-14.md) · [Retrospective chart generator](render_retrospective.py)

## Official Alpha release tracker

## Current position

As of December 31, 2026:

| Measure | Value |
| --- | ---: |
| Days to target | 32 |
| Baseline acceptance gates | 11 |
| Verified closed since baseline | 1 |
| Remaining | 10 |
| Linear ideal remaining | 9.78 |
| Planned remaining | 11 |
| Actual minus ideal | +0.22 |
| Actual minus plan | -1 |
| Schedule status | Behind linear ideal; ahead of milestone plan |
| Required weekly closure pace | 2.19 |
| Forecast | Insufficient observations |

![Alpha release burndown](relay-alpha-burndown.svg)

This separate official chart begins December 1, 2026 and ends at the latest verified observation. December 1–26 has no comparable observations for the original 11-gate scope; those dates remain blank here. The historical chart above records selected foundation milestones separately. The verified 11-gate baseline and ideal reference begin December 27. The chart displays only actual observations and the elapsed portion of the ideal line. Above the ideal means behind schedule; below means ahead. At baseline the two values coincide. Future milestone dates remain in the planning register and CSV, not on the chart. February 1 is the conditional target, not an observed outcome.

## Release acceptance inventory

| ID | Gate | Planned close |
| --- | --- | --- |
| A01 | Independent dialogue ownership | Jan 2 |
| A02 | Automatic audio carry publication | Jan 4 |
| A03 | Automatic fade publication | Jan 5 |
| A04 | Terminal audio-only continuation | Jan 7 |
| A05 | Second distinct edit after adoption | Jan 8 (closed Dec 28, supported linked repeats) |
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

**December 28, 2026:** A05 closed within the defined supported linked-repeat scope. A separate synthetic speech fixture demonstrated two distinct independently detected and applied linked repeats, with preservation of all eight expected final contributions. The ordinary GUI's inline confirmation reopened the second saved result in 33.9 seconds, verified its identity and duration, and adopted it as the active revision. The starting disposable was opened through a guarded native workflow. Previous decisions, duplicate-operation safeguards and scoped recovery evidence remain valid. Four affected regression tests passed in the final qualification run. This does not qualify independent detached audio treatment or fully unattended arbitrary editing.

Independent dialogue ownership, automatic carries, terminal tail creation and fades remain held. The full overlap check rejected incoming speech after an initially quiet interval. Subjective listening, full playback, production export and customer acceptance remain outstanding. Single-frame mitigation remains provisional and held-out testing remains closed.

**December 28, 2026, subsequent development checkpoint:** Source-end audio boundary handling was corrected and complete terminal audio retention was verified in an isolated fixture. Standalone terminal edit planning passed, but native publication, adoption and recovery for that operation remain unqualified. All four existing scoped publication receipts remain valid. A local exploratory speech-alignment prototype failed editorial accuracy requirements; no independent dialogue ownership was established. The proposed pretrained model was not evaluated. The two latest runs reported 16 passing focused test executions in total. A05 remains closed for supported linked repeats; ten release gates remain open. The next step is an explicitly isolated native terminal qualification. Ordinary publication of this new operation and external testing remain blocked.

**December 29, 2026:** An isolated, expressly authorized native edit successfully removed redundant terminal picture while preserving the complete corresponding audio interval and unchanged overall project duration. Native save, independent reopen, adoption, bounded recovery and duplicate-operation rejection passed for that fixture. A separate reusable decision review passed preflight; ordinary publication is not qualified. A subsequent continuation control verified the incoming source, retained prior contributions and checked the complete overlap, but stopped before dispatch because a native acquisition prerequisite was unavailable. A correction is awaiting a native retry. The two reported development runs passed 37 focused test executions in total; all four existing scoped publication receipts remain valid. A02 and A04 advanced but remain open. A05 remains the only closed release gate. Independent dialogue ownership, general automatic carries and fades, subjective listening, full playback, production export and held-out customer acceptance remain outstanding. External testing remains closed.

**December 29, 2026, subsequent development checkpoint:** The isolated terminal continuation passed native verification and adoption. Relay corrected an unintended picture gap while retaining the complete previously verified audio interval and all prior contributions. The completed continuation preserved source-relative timing, and duplicate execution safeguards passed. A distinct standalone qualification fixture passed preflight and awaits its authorized native publication. Eleven focused test executions passed across these two runs, and the four existing scoped publication receipts remain valid. A02 and A04 remain open; ordinary publication of the new operation is still unqualified. External testing remains closed.

**December 29, 2026, later development checkpoint:** Standalone terminal editing now has a scoped writer qualification supported by two distinct native controls. The ordinary GUI successfully published and adopted a disposable terminal edit, preserving the entire selected audio interval and independently verifying the saved native result. Recovery from an interrupted reopen and duplicate-operation refusal passed. Ordinary continuation passed preflight but was stopped before execution; native continuation, independent carry publication and general semantic dialogue ownership remain unqualified. Twenty focused tests passed in the latest run. All five scoped publication receipts remain valid. A02 and A04 remain open; A05 remains closed within its supported linked-repeat scope. No additional release gate closed. Subjective listening, full playback, production export and customer acceptance remain outstanding. External testing remains closed.

**December 29, 2026, continuation checkpoint:** Ordinary disposable terminal continuation completed native verification and adoption after owner-assisted recovery from an editor interaction problem. The corrected result preserved all seven contributions, complete selected audio coverage, source-relative timing and the intended picture join. Duplicate-operation refusal passed. The cause of the interaction problem remains unknown; independent recovery and unassisted ordinary execution are not yet qualified. Twenty focused test executions passed across the two latest runs, and all five scoped publication receipts remain valid. A04 and A02 remain open; A05 remains closed within its supported scope. No additional release gate closed. Subjective listening, full playback, production export and formal customer acceptance remain outstanding. External release testing remains closed.

**December 29, 2026, workflow clarification checkpoint:** A disposable terminal edit and its native adoption were independently reconciled against saved project evidence. Complete selected audio retention and expected native geometry passed. The customer-facing status now identifies the adopted result and the next permitted operation; an intermediate timeline position is no longer presented as the project duration. Five focused checks passed and all five scoped publication receipts remain valid. Subsequent continuation passed preflight, but unassisted execution remains pending. A02 and A04 remain open, A05 remains closed within its supported scope, and no additional release gate closed. Playback review, production export and formal customer acceptance remain outstanding. External release testing remains closed.

**December 29, 2026, continuation review checkpoint:** A separate disposable continuation reached the saved intermediate state. Engineering review confirmed preservation of all seven contributions and complete selected outgoing audio coverage, with verified silence throughout the incoming overlap. The intended picture join remains pending, and fresh native safety verification is required before correction. No additional release gate closed. A04 and A02 remain open; A05 remains closed within its supported scope. Unassisted completion, playback review, production export and formal customer acceptance remain outstanding. External release testing remains closed.

**December 30, 2026:** A supervised disposable continuation passed native reopening and adoption. All seven contributions, complete selected outgoing audio, incoming picture and audio coverage, and source-relative timing were preserved. Duplicate-operation safeguards passed. Three focused checks passed and all five scoped receipts remain valid. Independent operator execution could not be established from the available records; a distinct disposable exercise was prepared. A04 and A02 remain open, A05 remains closed within its supported linked-repeat scope, and ten gates remain open. Subjective listening, full playback, production export and formal customer acceptance remain outstanding. External testing remains closed.

**December 30, 2026, later customer-preparation checkpoint (Mountain Time):** A distinct follow-up exercise was stopped before Relay verification because the initial native assembly had the sources in the wrong order. The stopped assembly was preserved, and the customer procedure now requires individually ordered imports to the timeline with verification after each placement. The prior successful supervised continuation remains valid within its documented technical scope. Independent execution of the new exercise remains pending. All five scoped receipts remain valid; A02 and A04 remain open, A05 remains closed within its supported scope, and ten gates remain open. Playback, production export and formal acceptance remain outstanding. External testing remains closed.

**December 31, 2026:** A distinct supervised independent disposable exercise verified terminal repeat removal, full selected audio retention, native reopening and adoption. The continuation append preserved all seven contributions and verified both incoming audio channels throughout the overlap. Final gap closure stopped before dispatch on a native safety check. The held result passed independent engineering audit, a focused correction passed twelve tests, and a separate disposable gap-removal control passed native reopening. Live customer closure, final adoption and qualification reconciliation remain pending. All five scoped publication receipts remain valid. A02 and A04 remain open; A05 remains closed within its supported linked-repeat scope. No additional gate closed. Subjective listening, full playback, production export and formal customer acceptance remain outstanding. External testing remains closed.

**December 31, 2026, later checkpoint:** A further isolated terminal closure passed native reopening and seven-contribution reconciliation, with duplicate protection verified. The intermittent customer failure condition did not recur in that control, so further customer retries are paused. The held customer result remains preserved. Exploratory synthetic media verification also passed within its limited research scope; it does not qualify production playback, export or customer acceptance. All five scoped receipts remain valid, A02 and A04 remain open, and A05 remains closed within its supported linked-repeat scope. Ten release gates remain open. The conditional Alpha target and external testing restrictions are unchanged.

**December 31, 2026, research checkpoint:** Twelve isolated timeline tests passed, including preservation of prior contributions, precise continuation, saved revision checks and rejection of stale and duplicate operations. An injected interruption held further writes; actual process-interruption recovery and independent approval binding remain unqualified. Short synthetic playback and export checks established bounded results only; compressed audio endpoints and physical playback timing remain unqualified. All five existing scoped receipts remain valid. No new release gate closed. External testing remains closed.

**December 31, 2026, integrated engineering checkpoint:** A separate synthetic engineering workflow bound an explicit reviewed decision to execution, preserved all seven contributions, reopened and adopted the result, and independently matched all 888 picture frames and 1,777,776 stereo sample pairs. Five controlled process-interruption cases preserved the accepted parent and either left it unchanged or completed the same authorized revision once; duplicate requests, a competing writer and damaged partial output were blocked. Eight negative approval cases passed. These results are isolated engineering evidence, not independent customer acceptance, production playback or export qualification. The installed customer workflow and selective recovery preserving later unrelated work remain outstanding. All five existing scoped receipts remain valid; A02, A04 and A07 remain open. Ten Alpha gates remain open. External testing remains closed.

**December 31, 2026, selective recovery checkpoint:** A separate disposable engineering control restored an earlier approved edit while preserving a later unrelated edit. Independent output verification matched all 864 picture frames and 1,729,728 stereo sample pairs; the complete outgoing audio tail remained intact. Controlled process interruption and eight rejection checks passed within the tested scope. Seven historical revision and receipt files remained unchanged. Exploratory scene-association checks produced review candidates but no independent dialogue ownership decisions. A graphical inspection control verified the selected audio stream and exact boundary; graphical approval, recovery and audible playback remain unqualified. A01, A02, A04 and A07 remain open; A05 retains its existing supported linked-repeat qualification only. All five scoped receipts remain valid. Ten gates remain open. External testing remains closed.

**December 31, 2026, graphical engineering checkpoint:** A separate engineering-controlled graphical workflow passed 12 checks across 26 application button invocations. Two reviewed edits were applied, and the earlier edit was selectively restored while preserving the later unrelated edit. A controlled worker interruption required recovery; the reopened interface completed the authorized restoration. Independent verification matched all seven contributions, 864 picture frames and 1,729,728 stereo sample pairs, including the complete outgoing audio tail. Both output files matched the prior verified controls byte for byte. These are engineering checks with supplied confirmation responses, not independent customer acceptance. Physical playback, subjective listening and production export remain unqualified. A01, A02, A04 and A07 remain open; A05 retains its existing supported linked-repeat scope. All five scoped receipts remain valid; ten gates remain open. External testing remains closed.

**December 31, 2026, fresh-project engineering checkpoint:** A separate synthetic workflow created a project from ordered sources, preserved explicit stream selections and settings across restarts, then reviewed, applied, verified and reopened an approved edit. The continuous-picture result matched the reference byte for byte; independent decoding verified 888 picture frames, 1,777,776 stereo sample pairs and the complete outgoing audio tail. Alternate approved placements with intentional picture gaps remained held from export. Five restart steps and six safety checks were reported; three new isolated transaction receipts had no pending journals. These engineering results do not establish customer operation, dialogue ownership, physical playback or production export qualification. All five existing scoped receipts remain valid. Ten gates remain open, and external testing remains closed.

**December 31, 2026, integrated native editing checkpoint:** A synthetic engineering workflow created a fresh project, applied an approved continuation and two linked trims, then restored the earlier trim while preserving the later edit. Independent decoding verified every picture frame and stereo sample pair, and both outputs matched earlier references byte for byte. The restored result retained 864 picture frames, 1,729,728 stereo sample pairs and the complete outgoing audio tail. Recovery of an interrupted adoption passed within the tested scope; a test logger lost the interrupted step's timing, but saved transaction evidence supported recovery. Four receipts remained with no pending journals. A separate experimental owner preview was prepared; interactive use is not yet qualified. All five existing scoped receipts remain valid and ten gates remain open. External testing remains closed. The existing acceptance register is retained while native Alpha and Beta criteria are reviewed; no gate has been reclassified or closed.

**December 31, 2026, native media and acceptance review checkpoint:** A short synthetic 1920×1080 H.264 MP4 with explicitly selected stereo PCM audio was imported directly, trimmed through the reviewed native workflow and reopened. Independent decoding verified all 89 retained picture frames and 178,178 stereo sample pairs. Source hashes remained unchanged, and the saved project had one receipt with no pending journals. This is a narrow engineering subcase, not general MP4 compatibility, representative-media qualification or production delivery. A focused telemetry correction passed success and injected-failure checks without dispatching a mutation. A proposed native Alpha and external Beta acceptance inventory is under owner review. No acceptance criteria or gate status have changed; the original register and historical ideal line remain intact. Ten gates remain open and external testing remains closed.

**December 31, 2026, bounded media scalability checkpoint:** Separate synthetic compressed-media controls verified ordered MP4 sources and a separate MKV source, with explicit audio selection and exact decoded picture and audio correspondence after a reviewed leading trim. The MP4 result retained 601 picture frames and 1,203,202 stereo sample pairs; the MKV result retained 293 frames and 562,560 pairs. Original source identities were preserved. These bounded controls do not establish full-episode scalability, general format compatibility, automatic editorial decisions or production delivery. A reviewed audio fade proposal remains unexecuted. The proposed native acceptance inventory and evidence index await owner approval. Ten original gates remain open; external testing remains closed.

**December 31, 2026, bounded media scaling checkpoint:** Two synthetic compressed-media projects exercised ordered MP4 sources and a separate MKV manual-edit path. Independent decoding matched every retained picture frame and stereo sample pair: 601 frames and 1,203,202 pairs for the ordered MP4 project; 293 frames and 562,560 pairs for the MKV project. Five negative controls passed. Both projects reopened with one receipt each and no pending journals. A memory-intensive hashing path was corrected; full-episode performance, general codec coverage and production delivery remain unqualified. One unsupported detector clock was held, and the separate manual-edit result earns no detector qualification. A reviewed audio proposal was recorded without execution. Six proposed native engineering gate candidates remain pending owner approval; the existing acceptance register, historical baseline and ideal line remain unchanged. Ten gates remain open and external testing remains closed.

## Daily updates

- [Daily burndown data](relay-alpha-burndown.csv)
- [Acceptance gate register](release-gates.csv)
- [Chart generator](render_burndown.py)
- [Historical project progress](../PROJECT_PROGRESS.md)

Record verified gate closure or reopening against its acceptance criterion; never close a gate solely because its planned date passed. Preserve previous dated observations, and record scope changes separately from closures. A day without a verified update stays blank in the actual column, rather than implying a confirmed unchanged count. Keep future observations and unverified historical observations blank. Do not backdate the approved planning baseline. Regenerate the SVG from the CSV after each evidence-supported update, displaying only December 1 through the latest verified observation. Do not display future dates, future ideal segments, milestone steps or forecasts on the public chart. Do not connect actual observations across missing dates. Regenerate the retrospective chart from its historical register and the same official actual observations after each update; do not alter the retrospective scope or documented dates without new evidence and an explicit recorded correction. The official schedule variance remains based on the December 27 baseline.

For a verified date, schedule variance = actual remaining minus ideal remaining; a positive value means behind the linear reference. Also report variance against the stepped milestone plan. Estimate completion only when sufficient comparable observations exist, and label any extrapolation as uncertain.

Only aggregate, public-safe facts are published here. Private project evidence, local paths, copyrighted source material, implementation details and account quota data are excluded.

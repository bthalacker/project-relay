# Project progress

**Current Alpha tracker:** See the [February 1, 2027 conditional Alpha burndown](alpha/README.md) for the new owner-authorized release planning baseline, daily evidence-supported observations and acceptance-gate register. The December 14 work-item register below is a separate historical proposed scope; its counts must not be combined with the Alpha tracker.

**December 14, 2026 · Proposed selected work-item baseline · Pending owner approval**

This proposed register selects twelve explicitly defined work items from existing milestone evidence. Three have recorded outcomes that meet the stated narrow criteria; nine remain open. These counts are not an approved release scope, an effort-weighted estimate or a measure of total product completion. The owner must approve the tracking scope before it becomes the official baseline.

![Proposed tracker: three recorded complete work items, nine open](assets/analytics/milestone_tracker.svg)

| ID | Selected item | Status | Acceptance criterion |
| --- | --- | --- | --- |
| P01 | Supervised preview-trim sequence | Completed against acceptance criteria | Nine approved preview trims saved and cumulative project independently reopened |
| P02 | Synthetic native timeline assembly | Completed against acceptance criteria | Two-source disposable saved with expected contributions and duration |
| P03 | Document qualification baseline | Completed against acceptance criteria | Record a version- and scope-bound baseline |
| P04 | General native output verification | Blocked | Representative native picture and audio acceptance against independently defined intent |
| P05 | Ordinary customer Apply | Blocked | Current-version qualification for supported customer operations and recovery |
| P06 | Repeat detection generalization | In development (experimental) | Independent holdout acceptance including negative cases and retained content |
| P07 | Selective restoration qualification | Implemented, awaiting qualification | Representative independent later-work preservation and conflict handling |
| P08 | Subtitle review qualification | Implemented, awaiting qualification | Representative verified timing and formatting against approved references |
| P09 | Subtitle workflow integration | In development | Qualified review through verified output on representative inputs |
| P10 | Mixed-frame-rate acceptance | Implemented, awaiting qualification | Representative end-to-end acceptance with independent source project and export settings |
| P11 | Standalone supported workflow | Planned | Representative customer workflow without continuous development assistance |
| P12 | Independent productivity comparison | Planned | Comparable manual and assisted workloads with time and acceptance recorded |

## Burndown

![Proposed initial observation on December 14: nine selected work items remaining](assets/analytics/burndown_baseline.svg)

## Burnup

![Proposed initial observation on December 14: three recorded complete and twelve total selected work items](assets/analytics/burnup_baseline.svg)

Only one candidate snapshot is available. No historical trend or approved target schedule exists. Do not fabricate a line of progress from this single observation. Actual completion dates are left blank where not established. The first two completed items are specific recorded operations, not complete capabilities.

| Snapshot | Selected scope | Recorded complete | Remaining | Approval |
| --- | ---: | ---: | ---: | --- |
| December 14 | 12 | 3 | 9 | Proposed |

## Maintenance

The [register](data/analytics/progress_register.csv) and [snapshot](data/analytics/progress_snapshots.csv) preserve the starting point. Maintain stable task identifiers and evidence references. Treat implementation, technical qualification, editorial acceptance and release approval separately.

At each owner-approved update, reconcile new tasks, completed tasks, reopened tasks and removed/superseded requirements. Remaining = approved in-scope items minus items meeting acceptance criteria. Removed requirements reduce scope but are not completions. Reopen invalidated work, retain its history and do not silently erase prior snapshots. Record unknown dates as missing. Compare only like scopes. Plot actual observations as they accumulate, and add a target trajectory only after a schedule is approved.

See [Engineering analytics](ENGINEERING_ANALYTICS.md), [Development status](DEVELOPMENT_STATUS.md) and [Roadmap](../ROADMAP.md).

## Major workstreams

These positions describe workstream scope, not percentages or completion dates. A bounded result does not complete its parent milestone.

| Workstream | Current position | Completed evidence / outstanding requirement |
| --- | --- | --- |
| Foundation and source analysis | Qualified within defined scope | Synthetic two-source assembly recorded; broader input coverage remains open. |
| Guided editing | In development | Nine supervised trims and reopen recorded; general customer Apply remains gated. |
| Adaptive automation | In development | Repeat locators exist; independent holdout and negative-case generalization remain open. |
| Integrated QC | In development | Bounded review workflows demonstrated; representative native-output equivalence remains open. |
| Selective restoration | Implemented, awaiting qualification | Bounded demonstration exists; broader conflict and later-work preservation qualification remains open. |
| Native output verification | Blocked | Bounded synthetic picture controls exist; broader picture/audio output verification remains incomplete. |
| Subtitle processing and integration | In development | Source-only baseline recorded; timing, formatting and integrated output need further qualification. |
| Standalone usability | Planned | Complete customer operation without development assistance remains unqualified. |
| Independent productivity benchmarking | Planned | Comparable manual and assisted workload measurements remain pending. |
| External testing readiness | Planned | External testing is closed; supported workflows, privacy and recovery prerequisites remain. |
| Future editor integrations | Planned | Additional adapters require separate development and qualification. |

Register lifecycle values: Planned; In development; Implemented, awaiting qualification; Blocked; Qualified within defined scope; Completed against acceptance criteria; Superseded; Reopened following regression. Experimental is a scope qualifier, not a completion category. Blank dates and reasons mean unknown or not applicable; no prior snapshot or approved scope is implied.

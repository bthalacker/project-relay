# Engineering analytics

**Evidence through December 13, 2026 · Pre-alpha · Documentation update December 14**

These dashboards describe recorded engineering campaigns. They do not establish production readiness, overall reliability or measured time savings. The [source table](data/analytics/metrics.csv) records the underlying counts and scopes. Existing evidence was reviewed, not rerun.

## Historical evidence coverage

![59 of 94 historical records reconstructable; 35 gated; 65 of 65 protected hashes matched](assets/analytics/evidence_coverage.svg)

| Metric | Count | Share |
| --- | ---: | ---: |
| Reconstructable records | 59/94 | 62.8% |
| Evidence-gated records | 35/94 | 37.2% |
| Protected hashes matching | 65/65 | 100% |

Reconstructability is not execution or editorial acceptance. Hash preservation applies only to the protected October campaign files. [October 27 milestone](QA_MILESTONE_2026-10-27.md).

## November editorial decision outcomes

![22 decisions: 13 unchanged, 2 objective corrections, 3 preference changes, 2 unresolved, 2 insufficient evidence](assets/analytics/editorial_outcomes.svg)

| Outcome | Count | Share of 22 |
| --- | ---: | ---: |
| Unchanged | 13 | 59.1% |
| Objective corrections | 2 | 9.1% |
| Preference changes | 3 | 13.6% |
| Unresolved | 2 | 9.1% |
| Insufficient evidence | 2 | 9.1% |

Five previously unseen sources, 21 removal intervals, 29,219 picture frames removed in the initial snapshot and 17 sampled native windows. These outcomes are not an overall accuracy score. [November 22 milestone](QA_MILESTONE_2026-11-22.md).

## Regression campaigns

![Seven campaigns with 263, 82, 117, 45, 49, 108 and 31 passing tests respectively](assets/analytics/regression_campaigns.svg)

| Campaign | Recorded passing tests |
| --- | ---: |
| October 27 QC | 263 |
| October 27 launcher smoke | 82 |
| November 13 focused regression | 117 |
| November 22 batch | 45 |
| November focused timing | 49 |
| December available-fixture suite | 108 |
| December focused checkpoint | 31 |

Different, potentially overlapping scopes. Do not add counts into a unique test total or infer trends in reliability. A historical private fixture was unavailable in December. See [October 27](QA_MILESTONE_2026-10-27.md), [November 13](QA_MILESTONE_2026-11-13.md), [November 22](QA_MILESTONE_2026-11-22.md) and [December 14](QA_MILESTONE_2026-12-14.md).

## December supervised execution methods

![Seven of nine trims used an existing Relay transaction route; two used a visible native-editor workflow](assets/analytics/execution_methods.svg)

| Method | Count | Share |
| --- | ---: | ---: |
| Existing Relay transaction route | 7 | 77.8% |
| Visible native-editor workflow | 2 | 22.2% |

Nine specific approved preview trims within a ten-source supervised comparison. The cumulative saved project independently reopened. AI development assistance and human editorial review were required. This is not a project-wide automation rate. A separate synthetic test checked 192 native picture frames within its stated normalization. [December milestone](QA_MILESTONE_2026-12-14.md).

## Subtitle accuracy baseline

![One of 17 events matched every approved reference property; 20 of 34 timing boundaries matched](assets/analytics/subtitle_baseline.svg)

| Measure | Count | Share |
| --- | ---: | ---: |
| Events matching every approved reference property | 1/17 | 5.9% |
| Matching timing boundaries | 20/34 | 58.8% |

Different denominators and acceptance criteria. No combined accuracy score. [November 22 milestone](QA_MILESTONE_2026-11-22.md).

## Future productivity measures

| Measure | Status |
| --- | --- |
| Manual editing active labor and elapsed time | Pending |
| Assisted editing active labor and elapsed time | Pending |
| Human review and correction time | Pending |
| Processing and waiting time | Pending |
| Net time savings | Pending |
| First-pass acceptance | Pending |
| Native-output discrepancy rate | Pending |
| Recovery success rate | Pending |
| AI usage and cost per completed video | Pending |
| Labor cost savings | Pending |

Measure comparable workloads and acceptance criteria. Net active labor savings = manual active labor minus assisted active labor, including review and correction. Report total elapsed time separately. Do not count waiting as active labor unless the operator must actively attend it. Do not substitute zeroes or estimates for missing observations.

See [Project progress](PROJECT_PROGRESS.md) for the proposed tracking baseline and [Development status](DEVELOPMENT_STATUS.md) for limitations.

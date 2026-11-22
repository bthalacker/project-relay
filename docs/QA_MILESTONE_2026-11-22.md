# November 22, 2026 — Blind Editing and Forced-Subtitle Development

**Pre-alpha · No public download, open beta or announced release date**

## Purpose and scope

This milestone extends the [November 13 report](QA_MILESTONE_2026-11-13.md)
with a bounded blind editing trial on previously unseen footage and a separate
source-only forced-subtitle experiment. Both aim to reduce repetitive work while
keeping editorial choices and review with the user. Neither establishes a
production-ready or fully autonomous workflow.

## Blind editing trial

The trial used five source episodes and an unedited assembly without prior
project cuts or episode guides. Its trial record contains 22 editorial cut decisions, 21 distinct removal
intervals and 29,219 removed picture frames in the initial review snapshot. One
decision was only partly applied. The recorded retained picture duration was
approximately 1 hour 37 minutes 40 seconds; later review changed the saved
composition, so that figure is not a final manual-save runtime claim.

Saved-project structure and source relationships were reconciled. Seventeen
short native-output windows from the first-pass project were checked against
intended source picture and selected English audio. The checks are sampled;
similar adjacent frames can be ambiguous, and perceptual listening and
sample-exact audio were outside their measured scope. Subsequent manual changes
were structurally examined, but the final manual save did not receive a fresh
native render in that audit. Structural verification is not human final approval.

The post-review audit classified the 22 decisions separately:

| Review classification | Decisions |
| --- | ---: |
| Accepted unchanged | 13 |
| Objective corrections | 2 |
| Preference adjustments | 3 |
| Still unresolved | 2 |
| Held for insufficient evidence | 2 |

These categories are not an overall accuracy score. An initially automatic
selection, a later human correction, a sampled technical check and final editorial
acceptance are different facts. Remaining holds include uncertain story context
and picture/audio treatment. The trial demonstrates bounded progress on
unfamiliar footage, not reliable judgment across arbitrary projects.

## Standalone forced-subtitle workflow

Translated labels and character cards require editors to decide when text appears
and disappears, how it fades, where the translation fits, and how names, titles
and organizations should be arranged. Relay is developing a local Python
workflow to discover and extract English ASS subtitle tracks, distinguish signs
from lyrics, apply terminology and structured layouts, associate candidates with
their source videos, analyze source-picture timing and fades, and render-check
ASS output. It can process multiple source videos and skip empty output. These
capabilities assist review; they do not infer every artistic choice.

In a five-episode source-only batch, 17 retained sign events produced three
nonempty candidate files. One episode's 76 lyric events were excluded and another
had no retained events; neither received an empty placeholder. The three
candidate video associations were checked in a subtitle editor. The batch passed
45 automated tests. A later focused timing checkpoint passed 49 tests; these
checkpoints may overlap and are not added together.

## Failure classifications and limitations

The independent source-only candidates did not reproduce all approved formatting,
timing, fades and placement: only **1 of 17** events matched all compared
properties, and **20 of 34** timing boundaries matched the reference. Renderer
checks against a candidate's chosen timing do not independently prove that the
chosen timing is correct. The first full batch did not qualify for production.
Human-reviewed reference files and later case-specific corrections are not proof
of automatic reconstruction.

A later source-picture experiment improved the estimated entrances of two faint
animated signs, but each remained one frame from its practical review target.
A wider cached probe suggested possible regressions, and no new full-batch
comparison was claimed. Faint outlines, glow, animated backgrounds, placement and
fade onset remain difficult. The experimental detector and subtitle output
require further qualification and human review.

Encoding approved subtitles with selected audio is a separate development
activity. A complete one-click subtitle-to-encoded-video workflow and production
encoding have not been qualified. No general picture, audio, recovery or
unattended editing guarantee follows from these trials.

## Next engineering priorities

Improve story-boundary and audio-ownership evidence; resolve held decisions;
broaden native audiovisual checks and supported recovery; improve subtitle
classification, timing, placement and faint-fade analysis; and evaluate the
separate encoding integration. Preserve source material and user decisions while
testing on representative unfamiliar material.

[README](../README.md) · [Development status](DEVELOPMENT_STATUS.md) ·
[Roadmap](../ROADMAP.md) · [November 13 milestone](QA_MILESTONE_2026-11-13.md)

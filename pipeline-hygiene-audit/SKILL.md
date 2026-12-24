---
name: pipeline-hygiene-audit
description: Finds the dead deals, stale stages and missing dates that make a CRM pipeline unreliable, and separates real pipeline from wishful pipeline. Use when a forecast or board update is due, or when the number in the CRM has stopped resembling reality.
---

# Pipeline Hygiene Audit

## Use this skill when

The pipeline number is quoted in meetings and nobody quite believes it.

Pipeline decays quietly. A deal that was real in March sits in Proposal in August because nobody wants to be the person who closes it as lost. Multiply that by a year and the total at the top of the report stops meaning anything, which is usually discovered during a forecast conversation with someone senior.

Run this before the forecast, not after it goes wrong.

## Required input

- A deal export of OPEN deals, with at minimum: deal name or id, stage, value, created date, and last activity date. Closed won and closed lost rows are left out of the totals by the script and listed, so a stage named "Closed Won" is never counted as pipeline.
- What the stages are supposed to mean.

Better with:

- expected close date, and whether it has been changed before
- owner
- source
- historical conversion rate between stages
- typical sales cycle length

## Analysis workflow

1. Run `../scripts/pipeline_hygiene.py` over the export. Counting stale deals, measuring how long deals have been open and comparing close dates against the sales cycle are arithmetic, and doing it by eye across a few hundred deals produces numbers that feel right and are not. "Now" is today: for an export taken earlier, pass `--as-of YYYY-MM-DD` with the date it was taken, because the script never takes the reference date from the file. Read the date it prints and the NOTE lines first: closed rows left out, dates after the reference date ignored, slash dates such as 03/04/2026 not used (rerun with `--date-order dmy` or `mdy`), dates in other layouts not used, values such as 1,234 or 1.234 left out because the file does not say which number style it uses (rerun with `--number-format us` or `eu`), and values it could not read. A PARTIAL line means some deals have no readable value and every total covers only the deals with a known value; NO TOTAL means no value was readable and no total can be quoted.
2. Age every deal against the typical sales cycle. The script measures days open since the created date and does not read a stage-entry field, so it does not measure time in the current stage. A deal open for several times the normal cycle has usually stopped moving rather than slowed down. Pick the multiplier from this store's own cycle rather than a rule of thumb. Time in the current stage needs the stage-change history from the CRM.
3. Find deals with no activity inside a reasonable window. No activity is the single strongest predictor of a deal that will never close, and it is usually visible months before anyone acts on it.
4. Check the close dates. Dates in the past, dates that have been pushed more than twice, and dates that cluster suspiciously on the last day of a quarter each tell a different story about how the forecast is being constructed.
5. Check stage definitions against stage behaviour. If deals routinely skip a stage or sit in one for a day, the stage is not doing any work and the pipeline reporting inherits that.
6. Split the pipeline into what is defensible, what is decoration and what is unverified (no readable activity date), and give all three with their scope. The gap between reported and defensible is the actual finding; the unverified part is stated, not folded into either side.
7. Produce a specific list to review, deal by deal, rather than a recommendation to "clean up the CRM", which never happens.

## Decision rules

- No activity plus days open beyond the cycle equals a close-lost candidate, whatever the owner says about it.
- Never delete or alter deals. This produces a review list; a human decides.
- A pushed close date is information, not a problem in itself. Three pushes on the same deal is a pattern.
- If stage definitions are missing or contradictory, fix that before trusting any conversion rate calculated from them.
- Do not report a forecast number this skill has not been given the inputs to support. Quote the defensible subset instead, and say how many deals it leaves out because their value or activity date is unknown.

## Output format

### Reported, defensible and unverified

Total pipeline as reported, defensible pipeline after removing stale and inactive deals, and the unverified amount set aside because the activity date is unknown. State what was removed and why, and how many deals have no readable value and are in none of the totals.

### Hygiene table

| Issue | Deals | Value | What it means |
|---|---|---|---|
| No activity beyond window | | | |
| Open longer than cycle (from created date) | | | |
| Close date in the past | | | |
| Close date pushed 3+ times | | | |
| Missing required field | | | |

### Review list

The specific deals to look at, ordered by value, with a recommended action each: close lost, re-engage, re-date, or leave.

### Stage health

Where deals actually get stuck, and whether any stage is doing no work.

### What to fix in the process

The one or two changes that would stop this recurring, such as an activity-based ageing rule.

## Practical example

Illustrative made-up case, not a real company.

An export of 340 open deals taken today. Ten deals have no readable value, so the totals cover 330 deals and show 4.1M in pipeline; the output says so.

The script finds 96 deals with no activity in over 90 days, worth 1.3M, and a further 40 whose close date has passed, worth 0.4M. Another 25 have no readable activity date, worth 0.3M: they are reported as unverified rather than counted as healthy. The days-open column shows Proposal holding deals for a median of 71 days against a stated 21-day sales cycle.

The defensible number is 2.1M of the 4.1M, with 0.3M unverified, and that gap is the whole finding. It is a partial figure: the ten deals without a value are in none of the numbers. The review list leads with the eleven highest-value inactive deals rather than asking anyone to review all 96. The process fix is a rule that flags a deal at 45 days without activity, which would have caught most of these while they were still recoverable.

## Guardrails

- Do not modify CRM records.
- Do not report a hygiene-adjusted number as a forecast. It is a cleaner input to one.
- Do not name individual owners in a way that turns a data exercise into a performance review.
- Do not assume a missing field means a bad deal. Missing data is missing data.
- Do not treat a single quarter as the sales cycle if the data covers less than two full cycles.

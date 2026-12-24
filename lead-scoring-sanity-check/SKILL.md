---
name: lead-scoring-sanity-check
description: Tests B2B lead scoring rules against real CRM outcomes, sales feedback, qualification stages and revenue signals. Use when high scores stop predicting closed deals, or before letting scoring decide routing.
---

# Lead Scoring Sanity Check

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to lead scoring sanity check.
- the next decision could change targeting, qualification, scoring, follow-up, sales handoff or budget.
- lead volume looks acceptable but SQL, opportunity, closed-won, rejection or response-speed data raises doubt.

Do not use this skill for broad lead-generation advice without source, CRM, sales or qualification evidence. Use it when a real B2B lead quality decision is on the table.

## Required input

- business model, ICP, offer, ACV or deal value range, sales cycle and main conversion goal.
- ad, landing page, lead form, CRM, call note, email or campaign data relevant to this diagnostic.
- time window, traffic source, lead volume and downstream outcomes where available.
- what decision the user is trying to make next: create, fix, scale, pause, brief sales or investigate.
- If an input is missing, continue with a clearly marked assumption instead of inventing data.

## Analysis workflow

1. Inventory current scoring factors, point values, thresholds and MQL/SQL handoff rules.
2. Compare score buckets with MQL, SQL, opportunity, closed-won, closed-lost and disqualified outcomes.
3. Calculate or estimate false positives, false negatives, source bias, firmographic bias and activity bias.
4. Use sales rejection reasons to identify misleading scoring signals.
5. Recommend keep, recalibrate, split scoring by segment, remove weak factors or add missing revenue-linked signals.

## Diagnostic rubric

Use this table when the user provides scoring and CRM outcome data:

| Score bucket | Lead volume | MQL rate | SQL rate | Opportunity rate | Closed-won rate | Rejection pattern | Scoring verdict |
|---|---:|---:|---:|---:|---:|---|---|
| Score range or lifecycle tier | Count and source mix | Percent or missing-data marker | Percent or missing-data marker | Percent or missing-data marker | Percent or missing-data marker | Common sales reason or disqualification reason | Keep / lower / raise / split / remove factor |

Then call out:

- False positives: high-score leads rejected by sales or stuck before opportunity.
- False negatives: low-score leads that become SQLs, opportunities or closed-won.
- Bias source: activity, source, firmographic, title, company size or form type.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Test the score against outcomes on a mature cohort: qualified rate by score band. A score that does not separate bands is decoration.
- Read a band only with 30+ leads [heuristic]. Merge bands until each clears it.
- Check what drives points. Activity points (opens, visits) reward engagement, not fit. Fit and intent should be separate columns.
- Never change a live scoring model. Propose one change and a test.

## Output format

| Finding | Evidence | Lead quality impact | Recommended action | Confidence |
|---|---|---|---|---|
| Specific diagnostic claim | Data, screenshot, report, note or missing-data marker | Business or signal consequence | Smallest useful next step and owner | High / Medium / Low |

End with:

- `Decision:` fix / test / monitor / ask for data / do not act yet
- `Approval needed:` yes/no and what would change if approved
- `Missing data:` only the inputs that would materially change the recommendation

## Practical example

Illustrative made-up account, not a real advertiser.

Input: 400 mature leads, scored 0 to 100. Bands: 0 to 30: 160 leads, 8 qualified. 31 to 60: 170 leads, 12 qualified. 61 to 100: 70 leads, 6 qualified. Points come mostly from email opens and page views.

| Band | Leads | Qualified | Rate |
|---|---|---|---|
| 0 to 30 | 160 | 8 | 5.0% |
| 31 to 60 | 170 | 12 | 7.1% |
| 61 to 100 | 70 | 6 | 8.6% |

Bands barely separate (5.0% to 8.6%, and only 26 outcomes in total). Score is mostly engagement. Decision: propose a fit column (size, role) next to intent, then test for one cohort. Approval needed: yes. Missing data: the full list of scoring rules.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

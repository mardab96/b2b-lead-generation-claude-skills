---
name: weekly-b2b-lead-gen-readout
description: Summarizes facts, hypotheses, next actions and approvals for the week. Use when a reporting week ends, or when someone needs one page on what happened and what needs approval.
---

# Weekly B2B Lead Gen Readout

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to weekly b2b lead gen readout.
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

1. Summarize the week by source: spend, leads, CPL, MQL, SQL, meetings, opportunities and known revenue where available.
2. Call out changes in lead quality, sales feedback, follow-up speed and tracking confidence.
3. Separate facts, likely causes and decisions that need approval.
4. Highlight one bottleneck that matters most for pipeline, not just volume.
5. Return a short founder/operator readout with next actions and owners.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Report volume and quality separately. Leads this week are volume. Quality comes from mature cohorts and is reported with its cohort date.
- Apply the floors in `crm-lead-source-quality-audit` to every quality claim. Say `directional` or `no verdict` when it applies.
- One highest-priority action, with owner and a stated check date. A readout with five equal actions has no priority.
- Do not report a trend from fewer than 3 mature cohorts [heuristic].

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

Input: this week 62 leads (last week 55). Mature cohort from 8 weeks ago: 70 leads, 10 qualified (14%). Spend flat. Median first touch rose from 3 to 7 hours.

| Item | Read | Confidence |
|---|---|---|
| Volume | 62 vs 55, +13% | medium, one week |
| Quality (cohort 8 weeks ago) | 10 of 70 qualified, 14% | directional: 10 outcomes, one cohort, no trend |
| Follow-up | median first touch 3 to 7 hours | high |

Highest-priority action: find why first touch slowed (rep leave, routing change). Owner: sales lead. Check date: next Monday. Approval ask: none. Missing data: cohorts from the 2 weeks before, to read a trend.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

---
name: crm-lead-source-quality-audit
description: Ranks lead sources by downstream stage, value and close rate. Use when two channels look equally good on cost per lead, or before moving budget between sources.
---

# CRM Lead Source Quality Audit

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to crm lead source quality audit.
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

1. Normalize lead source, campaign, channel and timestamp fields before comparing performance.
2. Rank sources by lead volume, MQL rate, SQL rate, opportunity rate, close rate, revenue and sales rejection patterns.
3. Separate source quality from follow-up speed, routing, offer and tracking issues.
4. Flag sources where CPL looks good but qualified pipeline or revenue is weak.
5. Recommend budget, targeting, follow-up or tracking actions by source.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Sample floor: a source or campaign gets a firm verdict only with 30+ leads AND 10+ qualified or closed outcomes in the window. Below that the read is `directional`. Below 30 leads it is `no verdict` [heuristic]. This is the one home for this floor. Other lead quality skills cite it.
- Maturity rule: only judge lead cohorts older than the account's typical lead-to-opportunity time. When that time is unknown, use 60 days and say so [heuristic]. Younger leads are still moving, so leave them out of quality rates.
- Judge sources on cost per qualified lead from the mature cohort, not cost per lead.
- Budget moves from this audit are capped at 20% per week per source [heuristic]. Bigger moves are an approval ask with a stated reason.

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

Input: CRM export for leads created 90 to 150 days ago. Typical lead-to-opportunity time 45 days, so this cohort is mature. Newer leads are excluded.

| Source | Spend | Leads | Qualified | Rate | Cost per qualified | Read |
|---|---|---|---|---|---|---|
| Google Search | $9,600 | 120 | 18 | 15.0% | $533 | firm: 120 leads, 18 outcomes |
| LinkedIn | $7,040 | 64 | 6 | 9.4% | $1,173 | directional: only 6 outcomes |
| Meta | n/a | 28 | 1 | 3.6% | n/a | no verdict: under 30 leads |

Decision: monitor. Do not move budget on the LinkedIn gap yet. Recheck after 10+ outcomes. Approval needed: no change proposed. Missing data: Meta spend `[MISSING - to verify]`, and how "qualified" is defined in the CRM.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

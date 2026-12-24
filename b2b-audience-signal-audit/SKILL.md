---
name: b2b-audience-signal-audit
description: Reviews targeting signals for job titles, industries, intent and exclusions. Use when the wrong job titles keep filling the form, or before widening targeting on a campaign that already brings mixed leads.
---

# B2B Audience Signal Audit

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to b2b audience signal audit.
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

1. List current audience signals: job titles, seniority, industries, company size, intent, exclusions, lookalikes and remarketing.
2. Map each signal to the buying committee role it is supposed to reach: decision maker, operator, influencer or researcher.
3. Compare audience signals with CRM outcomes and sales rejection patterns.
4. Flag broad signals that generate volume without qualification and narrow signals that may block high-value accounts.
5. Recommend audience cleanup, segmentation, exclusions or CRM-backed validation before scaling.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Judge each audience by downstream outcome, not click-through rate. Apply `crm-lead-source-quality-audit`.
- Separate who was targeted from what they saw. A weak audience with weak creative is two findings, not one.
- Check overlap between audiences. Two audiences sharing most of their reach cannot be compared as independent tests.
- Say which targeting facts are self-reported (job title typed by the member) and which are inferred. Self-reported fields drift.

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

Input: LinkedIn, two audiences, mature cohort. A: job title "Head of Marketing", 52 leads, 11 qualified (21%). B: skill "SEO", 41 leads, 3 qualified (7%). Reach overlap between A and B reported at about 15%.

| Audience | Leads | Qualified | Rate | Read |
|---|---|---|---|---|
| A | 52 | 11 | 21% | firm: 52 leads, 11 outcomes |
| B | 41 | 3 | 7% | directional: only 3 outcomes |

Overlap is low, so the two can be compared. Decision: keep A, test one tighter B variant before cutting it. Approval needed: yes for any budget move. Missing data: spend per audience `[MISSING - to verify]`.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

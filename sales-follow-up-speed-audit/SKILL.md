---
name: sales-follow-up-speed-audit
description: Measures response time impact on qualification and conversion. Use when leads go cold between form fill and first contact, or when nobody knows how fast follow-up actually happens.
---

# Sales Follow Up Speed Audit

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to sales follow up speed audit.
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

1. Group leads by source, score, owner, timestamp, first response time and response channel.
2. Compare response speed with contact rate, meeting booked rate, SQL rate and disqualification reasons.
3. Find routing delays, owner gaps, weekend/after-hours leaks and SLA misses.
4. Separate lead quality problems from speed-to-lead problems.
5. Recommend SLA, routing, alerting or prioritization fixes before changing acquisition spend.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Measure time to first real touch (call, personal email) per lead, not auto-replies. Report the median and a slow-tail percentile.
- Count business hours separately from clock hours, otherwise weekends read as slow responses.
- Compare qualified rate by response band on a mature cohort, and note the confound: fast bands often get better leads or sources. Do not state a causal effect from this alone.
- Do not quote outside benchmarks as fact. Use this account's own bands.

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

Input: mature cohort. First real touch within 1 hour: 60 leads, 14 qualified (23%). Over 24 hours: 45 leads, 5 qualified (11%). Median first touch 9 hours. Fast bands come mostly from the demo-request form.

| Band | Leads | Qualified | Rate |
|---|---|---|---|
| Within 1 hour | 60 | 14 | 23% |
| Over 24 hours | 45 | 5 | 11% |

Confound: demo-request leads are faster and warmer, so speed alone is not proven as the cause. Decision: test an alert plus a 1-hour response rule on the slow forms for one mature cohort. Approval needed: yes, sales process. Missing data: source mix per band, business-hours median.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

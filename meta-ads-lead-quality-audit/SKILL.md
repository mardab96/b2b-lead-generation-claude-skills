---
name: meta-ads-lead-quality-audit
description: Reviews Meta lead forms and ads for qualification strength and signal fit. Use when Meta lead forms deliver cheap volume that sales cannot use, or before turning on instant forms.
---

# Meta Ads Lead Quality Audit

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to meta ads lead quality audit.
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

1. Map campaign objective, creative angle, audience, lead form, landing page and follow-up step.
2. Compare Meta lead volume and CPL with contact rate, qualification, meeting rate and rejection reasons.
3. Check whether creative promise or instant forms over-attract low-intent leads.
4. Review form questions, friction, disclaimers and proof for qualification strength.
5. Recommend form, creative, audience or follow-up changes before scaling spend.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Instant forms are easy to submit, so fake or low-intent leads are common. Check junk rate (invalid email, duplicates, nonsense names) first.
- Compare form types, ad sets and placements on mature-cohort qualified rate, using the floors in `crm-lead-source-quality-audit`.
- A form with more friction can raise quality at lower volume. Name the tradeoff.
- Check lead speed. Slow follow-up depresses quality on any source, so test it before blaming Meta.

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

Input: one Meta instant-form campaign, mature cohort. 180 leads. 27 invalid or duplicate (15%). Of the 153 valid, 9 qualified (5.9%). Median first touch 26 hours.

| Finding | Evidence | Lead quality impact | Action | Confidence |
|---|---|---|---|---|
| 15% junk | 27 of 180 | wastes sales time and optimization | add a "higher intent" step or a confirmation question | medium |
| Qualified 5.9% of valid | 9 of 153 | directional: 9 outcomes | read again with 10+ outcomes | low |
| 26-hour median first touch | CRM | suppresses quality on any source | test faster follow-up before changing targeting | medium |

Decision: fix follow-up and the form, then monitor. Approval needed: yes. Missing data: spend `[MISSING - to verify]`.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

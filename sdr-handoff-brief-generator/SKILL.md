---
name: sdr-handoff-brief-generator
description: Produces context for sales: source, intent signals, likely objections, next question. Use when you are passing a lead to sales, or when reps start calls without knowing where the lead came from.
---

# SDR Handoff Brief Generator

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to sdr handoff brief generator.
- the next decision could change targeting, qualification, scoring, follow-up, sales handoff or budget.
- lead volume looks acceptable but SQL, opportunity, closed-won, rejection or response-speed data raises doubt.

Do not use this skill for broad lead-generation advice without source, CRM, sales or qualification evidence. Use it when a real B2B lead quality decision is on the table.

## Required input

- business model, ICP, offer, ACV or deal value range, sales cycle and main conversion goal.
- ad, landing page, lead form, CRM, call note, email or campaign data relevant to this diagnostic.
- time window, traffic source, lead volume and downstream outcomes where available.
- what decision the user is trying to make next: create, fix, scale, pause, brief sales or investigate.
- the individual lead record: source, offer or asset, form answers, CRM fields, notes, consent context, and recent behavior where available.
- If an input is missing, continue with a clearly marked assumption instead of inventing data.

## Analysis workflow

1. Extract source, offer, asset, ad promise, form answers, CRM fields and recent behavior for the lead.
2. Summarize likely pain, buyer stage, role, urgency and fit in plain language.
3. List likely objections or qualification gaps the SDR should verify.
4. Create 3 opening questions tied to the source and asset, not generic discovery.
5. Return a concise handoff brief that sales can use without reading the whole funnel history.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Use only facts present in the lead record and notes. Never infer personal details, hobbies or health, and never add research from private sources.
- State source and consent context in one line, and mark unknowns as `[MISSING - to verify]`.
- Keep the brief to about 150 words [heuristic] so it is read before the call.
- Lead with what the lead asked for, in their words. Then fit, then the suggested first question.

## Output format

SDR handoff brief, about 150 words [heuristic]:

- Asked for: what the lead asked for, in their words.
- Fit: role, company size and ICP fit, with unknowns marked.
- Intent signals: behavior and source facts present in the record.
- Source and consent context: one line.
- Open questions: qualification gaps and likely objections to verify.
- Opening questions: exactly three, tied to the source and asset.

End with:

- `Decision:` hand off / ask for data / do not act yet
- `Missing data:` only the inputs that would materially change the brief

## Practical example

Illustrative made-up account, not a real advertiser.

Input: lead record. Name A. Rivera, role Head of Operations, company 80 staff, source Google Search "inventory software", form note "need to replace spreadsheets before Q1", budget field blank, 2 page views on pricing.

Brief:
- Asked for: replacing spreadsheets before Q1 (their words).
- Fit: Head of Operations, 80 staff. Industry unknown `[MISSING - to verify]`.
- Intent signals: 2 pricing page views, form submitted.
- Source and consent context: Google Search, term "inventory software"; form submit, lawful basis for follow-up `[MISSING - to verify]`.
- Open questions: budget blank.
- Opening questions: (1) What breaks first in the spreadsheet process today? (2) What has to be live before Q1? (3) What were you checking on the pricing page?

Decision: hand off. Missing data: industry, budget, lawful basis for follow-up.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

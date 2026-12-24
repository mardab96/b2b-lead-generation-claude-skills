---
name: ad-to-landing-promise-match
description: Verifies that ads, landing page and CTA promise the same thing. Use when click-through looks fine but the page converts badly, or when leads arrive confused about what was offered.
---

# Ad To Landing Promise Match

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to ad to landing promise match.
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

1. Extract the exact promise, audience, pain, proof, CTA and next step from each ad.
2. Extract the same elements from the landing page hero, form, CTA and first proof block.
3. Mark mismatches by severity: audience mismatch, outcome mismatch, offer mismatch, proof gap, CTA gap or commitment mismatch.
4. Estimate the likely consequence: lower CVR, worse lead quality, higher bounce, form abandonment or sales confusion.
5. Prioritize the smallest copy, CTA or page section fix that restores promise continuity.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Compare in a fixed order: audience, outcome, offer, proof, CTA, commitment. Report the first break, because later ones may follow from it.
- Contradiction beats omission beats tone drift. Only contradictions and omissions justify page or ad changes.
- Check the exact URL the ad sends to, on mobile, after any redirect. A page that differs from the one the team reviews is a finding.
- The commitment asked must not exceed the commitment promised. A "free audit" ad that lands on a "book a demo with budget" form is a commitment mismatch.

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

Input: LinkedIn ad "Free audit of your onboarding emails, no call needed". Landing page headline "Book a demo". Form asks company size, role and monthly budget. Leads say they "did not expect a sales call".

| Mismatch | Type | Evidence | Fix |
|---|---|---|---|
| Ad promises a free audit, page headline sells a demo | offer | ad copy vs page | headline repeats the audit offer |
| "No call needed" vs a demo booking path | commitment | CTA text | audit form with email and website only |
| Budget field before any value | commitment | form | remove or move to the follow-up step |

Decision: fix the page, then monitor lead quality over one mature cohort. Approval needed: yes, page and form change. Missing data: lead-to-qualified rate before the change.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

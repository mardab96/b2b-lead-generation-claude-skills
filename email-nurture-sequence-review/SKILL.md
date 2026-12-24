---
name: email-nurture-sequence-review
description: Checks follow-up emails for relevance, timing and call-to-action clarity. Use when a sequence gets opened but never answered, or before adding more emails to a flow that already underperforms.
---

# Email Nurture Sequence Review

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to email nurture sequence review.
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

1. Map sequence steps, timing, sender, subject, CTA and target stage after the lead magnet or form.
2. Check whether each email advances pain, proof, urgency, qualification or next step.
3. Identify gaps: generic education, weak CTA, no segmentation, no sales context or poor timing.
4. Compare email engagement and replies with source, asset and lead quality where available.
5. Recommend sequence edits, segmentation or sales handoff changes.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Check the lawful basis and opt-out for the list first. Say what is unknown. Do not give legal advice. Consent questions go to the owner.
- One goal per email, and the goal matches the reader's stage. A trial-stage reader does not need a company story.
- Read replies, unsubscribes and complaints before opens. Opens are a soft signal because mail clients can load the pixel automatically.
- Judge a sequence on downstream stage movement for mature cohorts, using the rules in `crm-lead-source-quality-audit`.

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

Input: 6-email nurture to webinar registrants, sent over 21 days. Each email asks for a demo. Unsubscribes rise from email 4. No consent note in the export.

| Finding | Evidence | Lead quality impact | Action | Confidence |
|---|---|---|---|---|
| Same demo ask in all six | sequence text | no stepping stone, reader stage ignored | email 1 to 3 teach, email 4 offers a short call | medium |
| Unsubscribes rise from email 4 | export | list is being pushed too hard | cut email 5, ask for a one-line reply instead | medium |
| Lawful basis unknown | no note | compliance unknown | owner confirms the basis for webinar registrants | high |

Decision: fix. Approval needed: yes, the sequence is live. Missing data: unsubscribe and reply counts per email.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

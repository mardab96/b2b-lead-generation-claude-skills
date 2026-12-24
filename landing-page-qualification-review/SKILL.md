---
name: landing-page-qualification-review
description: Diagnoses whether the page attracts the right leads or just more leads. Use when the page fills the pipeline with the wrong people, or before sending paid traffic to it.
---

# Landing Page Qualification Review

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to landing page qualification review.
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

1. Identify what the page qualifies for: budget, urgency, company fit, role fit, pain, use case or implementation readiness.
2. Check whether the hero and offer attract the right buyer or just any interested visitor.
3. Review the form, proof, objections and CTA for qualification signals or lack of friction.
4. Compare page promise with sales acceptance, disqualification reasons and lead-to-opportunity drop-off.
5. Recommend qualification copy, form, proof or CTA changes that improve lead quality without adding unnecessary friction.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- A qualifying page should repel as well as attract. Look for who it is for, who it is not for, price range or minimum, and what happens after submit.
- Judge from the lead data: which wrong-fit leads arrived, and what on the page invited them.
- Do not remove friction blindly. If the problem is lead quality, one qualifying question can raise quality at lower volume.
- Name the volume tradeoff in the recommendation.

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

Input: page for a consulting offer. Headline "Grow your business". No price range. Form has email only. Leads are mostly sole traders.

| Finding | Evidence | Lead quality impact | Action | Confidence |
|---|---|---|---|---|
| Headline names no buyer | page text | any business feels invited | name the buyer: "for B2B teams of 10 to 200" | medium |
| No price signal | page | price-sensitive leads self-select in | state a starting price range | medium |
| Email-only form | form | no qualification data | add company size | medium |

Tradeoff: volume will fall. Decision: test on one campaign for one mature cohort. Approval needed: yes, page change. Missing data: current qualified rate.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

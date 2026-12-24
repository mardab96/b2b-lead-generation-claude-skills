---
name: competitor-lead-angle-review
description: Reverse-engineers competitor angles you are losing to. Use when a competitor keeps winning the same deals, or when your angle stopped landing and nobody can say what changed.
---

# Competitor Lead Angle Review

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to competitor lead angle review.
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

1. List competitor promises, proof, offers, CTAs, pricing cues and audience focus from available ads/pages.
2. Compare competitor angles with your own ad, page and sales promise.
3. Identify where competitors win on specificity, proof, speed, risk reversal, category framing or pain intensity.
4. Separate useful positioning gaps from imitation risks.
5. Recommend 3 testable lead gen angles with ICP, proof needed and expected lead quality risk.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Use only public material the user supplied or that is openly visible: ads libraries, public pages, public pricing. No scraping behind logins, no private data.
- Compare angles (promise, proof, audience, price framing), not wording. Never recommend copying copy.
- Every claim about a competitor needs a source link or screenshot. Otherwise label it `hypothesis`.
- End with a gap the user could test, written as a hypothesis and one test, not a verdict that the competitor is winning.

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

Input: three competitor LinkedIn ads from the public ads library (screenshots supplied). All three lead with speed ("live in 7 days"). None shows a customer named on the ad. User's own ad leads with a feature list.

| Finding | Evidence | Lead quality impact | Action | Confidence |
|---|---|---|---|---|
| All three promise speed | 3 screenshots | a crowded angle, may attract low-intent buyers | test an outcome angle once | low |
| None names a customer | 3 screenshots | proof gap in the space | test one ad with a named customer, with permission | low |
| User's ad lists features | own ad | no stated outcome | rewrite the first line around one outcome | medium |

Decision: test. Hypothesis, not a verdict: an outcome plus named proof will beat speed claims. Approval needed: yes for any customer name. Missing data: competitors' actual results, which are not visible.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

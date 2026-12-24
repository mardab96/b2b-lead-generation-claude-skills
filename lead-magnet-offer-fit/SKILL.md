---
name: lead-magnet-offer-fit
description: Reviews a proposed or existing B2B lead magnet for buyer-stage fit, pain relevance, qualification strength and follow-up value. Use when you are about to build a new lead magnet, or when downloads are high and nothing moves after them.
---

# Lead Magnet Offer Fit

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to lead magnet offer fit.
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

1. Classify the asset by buyer stage: problem-aware, solution-aware, vendor-aware or implementation-ready.
2. Compare the promised outcome with ICP pain intensity, buying urgency and the next commercial step.
3. Check whether the asset attracts budget owners, operators, researchers, students or low-intent downloaders.
4. Review the asset title, landing page, form, thank-you step and follow-up for one coherent promise.
5. Score qualification strength using specificity, business pain, implementation effort, proof and follow-up relevance.
6. Recommend keep, sharpen, reposition, gate differently, pair with a stronger CTA or retire.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Match the magnet to the buyer stage. A broad checklist attracts early readers, a pricing calculator attracts late ones.
- Compare magnets by qualified rate on mature cohorts, using the floors in `crm-lead-source-quality-audit`, not by downloads.
- Check the promise on the ad, the page and the delivered file match. A different file than promised is a trust break.
- Do not claim content performance without the downstream data.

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

Input: two magnets, mature cohort. "Industry trends report": 210 downloads, 6 qualified (2.9%). "ROI calculator": 45 downloads, 9 qualified (20%).

| Magnet | Downloads | Qualified | Rate | Read |
|---|---|---|---|---|
| Trends report | 210 | 6 | 2.9% | directional: 6 outcomes |
| ROI calculator | 45 | 9 | 20% | directional: 45 leads, 9 outcomes |

Reading: the calculator draws fewer but later-stage leads. Decision: collect spend, tracking-confidence, and follow-up-capacity data before considering a 20% calculator-budget test. Approval needed: no budget change proposed. Missing data: spend per magnet, tracking confidence, and follow-up capacity `[MISSING - to verify]`.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

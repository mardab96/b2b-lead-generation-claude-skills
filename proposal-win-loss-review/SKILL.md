---
name: proposal-win-loss-review
description: Learns from won and lost deals to fix upstream targeting and messaging. Use when a run of losses feels similar, or when you keep reaching proposal stage with people who never buy.
---

# Proposal Win Loss Review

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to proposal win loss review.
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

1. Collect won/lost proposal notes, source, segment, deal size, competitor, objections and close reason.
2. Cluster win/loss reasons into fit, pain, pricing, authority, timing, proof, implementation, competitor and trust.
3. Map repeated loss reasons back to lead source, ad promise, page promise and qualification step.
4. Identify which upstream messages attract deals you can actually win.
5. Recommend targeting, proof, offer, qualification or sales collateral changes.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Need 10+ decided proposals (won plus lost) before calling a pattern [heuristic]. Below that, list cases, do not generalise.
- Compare wins and losses on price, timeline, champion, competitor, and how late the decision-maker joined.
- Treat buyer-stated reasons and seller-assumed reasons as two columns. When they differ, say so.
- Do not name individual sellers or buyers.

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

Input: 16 decided proposals in 12 months. 6 won, 10 lost. In 7 of 10 losses the decision-maker first appeared after the proposal. In all 6 wins the decision-maker joined a call before it. Seller notes blame price in 8 of 10 losses. Buyer feedback exists for only 3.

| Finding | Evidence | Action | Confidence |
|---|---|---|---|
| Late decision-maker in losses | 7 of 10 vs 0 of 6 | require a decision-maker call before sending a proposal | medium |
| Price blamed by sellers | 8 of 10 notes, 3 buyer confirmations | collect buyer reasons, do not cut prices yet | low |

16 decided clears the 10 floor. Decision: process test. Approval needed: yes, sales process change. Missing data: buyer reasons for the other 7 losses.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

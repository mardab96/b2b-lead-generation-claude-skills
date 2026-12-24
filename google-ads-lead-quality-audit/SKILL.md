---
name: google-ads-lead-quality-audit
description: Separates search intent quality from keyword bloat and match-type leaks. Use when Google Ads volume is fine and quality is not, or when the search terms report stops matching who you sell to.
---

# Google Ads Lead Quality Audit

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to google ads lead quality audit.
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

1. Group leads by campaign, keyword/search term, match type, landing page, device and conversion action.
2. Compare query intent with downstream qualification, sales notes and opportunity rate.
3. Flag broad match, PMax/search themes, competitor, informational and low-intent query leaks.
4. Check whether the conversion action optimizes for form fills instead of qualified pipeline.
5. Recommend negatives, intent splits, landing page changes or conversion signal changes.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Judge campaigns and search terms by qualified leads on a mature cohort, not form fills. Use the floor and maturity rules in `crm-lead-source-quality-audit`.
- Check whether qualified outcomes are sent back to Google Ads, through offline conversion import or enhanced conversions for leads (the setup Google's help currently recommends first; the upload route has been moving to the Data Manager API, so confirm the current method in Google's help before advising a setup). Without it, Google Ads sees form fills but not which ones became qualified, and form fills are not quality.
- Read search terms for intent: job seekers, students, vendors, competitor staff.
- Do not pause a campaign on cost per lead alone. Cost per qualified lead decides.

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

Input: two Search campaigns, mature cohort. Brand: 40 leads, 12 qualified (30%), $2,000. Non-brand "crm software": 95 leads, 7 qualified (7%), $6,650. No offline import, optimizing form fills.

| Campaign | Leads | Qualified | Rate | Spend | Cost per qualified | Read |
|---|---|---|---|---|---|---|
| Brand | 40 | 12 | 30% | $2,000 | $167 | firm |
| Non-brand | 95 | 7 | 7% | $6,650 | $950 | directional: 7 outcomes |

Search terms show job-seeker and "free" terms inside non-brand. Decision: fix the negative list and add a qualified-outcome feedback to Google Ads (offline conversion import or enhanced conversions for leads), then monitor. Approval needed: yes. Missing data: the CRM definition of qualified and import lag.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

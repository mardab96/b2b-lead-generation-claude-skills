---
name: b2b-form-friction-finder
description: Finds fields, steps and UX patterns that kill form completion. Use when traffic reaches the form and stops there, or before adding another qualifying field.
---

# B2B Form Friction Finder

Use the shared quality bar in `../references/output-standard.md` and `../references/skill-design-principles.md` when those files are available.

## Use this skill when

- the user shares lead source, CRM stage, sales note, form, landing page or campaign data tied to form friction finder.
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

1. List every field, step, required answer, validation rule and hidden field in the form.
2. Classify each field as essential for routing, qualification, sales context, compliance or nice-to-have.
3. Compare form friction with buyer intent, offer value and traffic source temperature.
4. Look for mobile-specific friction: keyboard type, dropdown length, field order, error messages and page scroll.
5. Recommend remove, reorder, make optional, split, prefill or explain fields based on conversion and lead quality risk.

## Decision rules

- If the data does not connect to revenue, pipeline, qualified leads or conversion quality, label the recommendation as a hypothesis.
- If platform metrics and downstream data disagree, trust the downstream source for business quality and platform data for delivery mechanics.
- If the issue could be tracking, offer, audience, page or follow-up, do not collapse it into one cause without evidence.
- Do not recommend more budget until lead quality, follow-up and tracking confidence are separated.
- Every field must feed a decision: routing, qualification or follow-up. A field nobody reads is cost with no return.
- Friction is not always bad. If lead quality is the problem, adding one qualifying question can help. Decide from the lead quality data first.
- Test the form yourself on a phone, with keyboard open and autofill on.
- Read completion rate only with 200+ form starts per variant [heuristic]. Below that, report the finding as qualitative.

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

Input: a 9-field B2B form (name, email, phone, company, size, role, budget, country, message). Completion rate 11%, 310 starts. Sales says leads are weak. Test on a phone shows the keyboard hides the submit button.

| Field | Used by | Keep |
|---|---|---|
| Name, email | follow-up | yes |
| Phone | nobody calls | no, make optional |
| Company, size, role | routing and qualification | yes |
| Budget | none yet | move to the first call |
| Country | routing | yes |
| Message | rarely read | optional |

Mobile submit button hidden is a blocker. Decision: fix the button, trim to 6 fields, then monitor quality on a mature cohort. 310 starts clears the 200 floor for a before and after read. Approval needed: yes, live form change.

## Guardrails

- Do not make changes to live campaigns, pages, tags, containers, CRM fields or customer messages.
- Do not claim performance impact without evidence.
- Mark missing data clearly.
- Keep recommendations practical for a performance operator, founder or owner with a real advertising problem.

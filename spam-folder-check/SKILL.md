---
name: spam-folder-check
description: Looks for likely reasons cold emails are not reaching inboxes by reading pasted SPF, DKIM and DMARC records, message headers where supplied, sending volume, bounce and complaint rates. Use when reply rates fall without the copy changing, when a new domain starts sending, or when someone asks whether their emails are going to spam.
---

# Spam Folder Check

## Use this skill when

Someone suspects their emails are not arriving, and nobody has checked.

The tell is almost always the same: reply rates drop, the copy did not change, the list did not change, and the team's first instinct is to rewrite the subject line. Subject lines do not matter to a message that never renders in an inbox.

Run this before anyone rewrites anything.

Do not use it to diagnose weak copy on a campaign that is demonstrably being delivered and opened. That is `cold-outbound-sequence-review`.

## Required input

At minimum, the sending domain. That alone does not show whether mail authenticates: that needs the records, and above all the `Authentication-Results` header of a delivered message.

Better, add whatever of this exists:

- the DNS TXT records for SPF, DKIM and DMARC, pasted, or permission to read them
- the `Authentication-Results` header of a delivered message, if one is available
- sending volume per day per mailbox, and how long the domain has been sending
- bounce rate, split into hard and soft if the tool reports it
- spam complaint rate
- whether the sending domain is the main company domain or a lookalike bought for outbound
- the sending tool and whether mailbox warmup is switched on
- open rate history, with the caveat below

If someone hands over only a screenshot of a sequence dashboard, say what is missing and check what can be checked.

## Analysis workflow

1. Run `../scripts/email_auth_check.py` over the pasted records. It reads record text only: it counts the DNS-querying terms in the SPF record, reads the qualifier on `all` (a bare `all` means `+all`), spots DKIM test mode and a revoked or malformed key, and tells `p=none` from `p=reject`. Those are mechanical and eyeballing them is how a record passes an inspection with a defect in it. Pass the records with `--spf`, `--dkim` and `--dmarc`, or a file with one per line. The SPF count is for that one record and does not follow `include:` targets, so the total a receiver reaches can be higher. The helper queries no DNS, reads no message headers, verifies no signature and checks no alignment, and it does not assess DKIM key size.
2. Read what it returns and say plainly which of the three is missing, malformed or permissive in the record text. SPF that ends in `~all` with eleven includes and DMARC set to `p=none` are two different problems with two different fixes. Whether a message actually passed SPF, DKIM and DMARC, and whether either aligns with the From domain, is not in the records: it is in the `Authentication-Results` header of a delivered message. If no header was supplied, mark that as `Missing data` and do not conclude either way.
3. Check the domain age and reputation posture. A domain that started sending in volume three weeks after registration behaves differently from one sending for four years, and the fix is patience, not configuration.
4. Compare volume per mailbox against a conservative ceiling. Most cold outbound problems are volume problems wearing a copy problem's clothes.
5. Read the bounce rate as a list-quality signal first and a reputation signal second. A hard bounce rate above a few percent is a list that was never verified, and it damages the domain for months after the campaign ends.
6. Read the complaint rate as the strongest available proxy for whether recipients consider this spam. It matters more than any other number here.
7. Separate what is broken from what is merely unproven. Open rates cannot confirm delivery. Where a recipient has Apple's Protect Mail Activity enabled, Apple Mail downloads remote content such as tracking pixels in the background when a message arrives, whether or not it is read, so on a list with many Apple Mail users the open number is inflated by an unknown amount. Do not build a delivery conclusion on it.
8. Name the one fix that comes first, and say what it will not fix.

## Decision rules

- Authentication failures observed in a delivered message's headers outrank everything. There is no point tuning volume while SPF, DKIM or DMARC are failing for the sending domain. Clean records alone are not that evidence and do not clear authentication as a cause.
- A brand new domain sending at volume is a warmup problem, and no configuration change substitutes for time.
- If the main company domain is being used for cold outbound, say so plainly: the downside is the entire company's email, not just the campaign.
- If nothing is technically wrong, say that too, and hand the problem back to targeting and copy rather than inventing a deliverability cause.
- Never state a deliverability rate as measured unless a seed test or provider data supports it. Everything else is inference.

## Output format

### Verdict

One line: are the emails likely arriving, likely filtered, or unknowable from what was supplied.

### Authentication

| Record | Present | Record text problems | Message result (from headers, or `not evaluated`) | Fix |
|---|---|---|---|---|
| SPF | | | | |
| DKIM | | | | |
| DMARC | | | | |

### Sending posture

Domain age, volume per mailbox, warmup status, bounce rate, complaint rate, each with a plain read.

### Fix order

Numbered, first fix first, with what each one will and will not solve.

End with:

- `Decision:` fix now / warm up and wait / stop sending / this is not a deliverability problem
- `Missing data:` only what would change the answer
- Where a seed test would settle the question, say so

## Practical example

Illustrative made-up case, not a real company.

Someone says replies fell from a steady trickle to nothing over two weeks, and nothing about the campaign changed.

The check finds DMARC absent, the SPF record within the lexical term limit, and a delivered message whose headers show DKIM passing, the domain four months old, and volume raised from 30 to 120 emails per mailbox per day eleven days ago.

The answer is not the missing DMARC record, even though it should be added. The answer is that the volume quadrupled on a young domain, and the fix is to drop back below the previous level, hold it, and stop treating send volume as a growth lever on a domain this young. The DMARC fix goes second, because it protects the domain rather than rescuing this campaign.

## Guardrails

- Do not change DNS records. Produce the record to add and hand it to whoever owns the domain.
- Do not promise an inbox placement rate. Nobody outside the receiving provider can measure it directly.
- Do not treat open rate as proof of delivery.
- Do not recommend buying more domains as the default fix. It hides the cause and multiplies it.
- Do not advise on cold outbound legality here. Deliverability and lawfulness are separate questions and this skill answers only the first.

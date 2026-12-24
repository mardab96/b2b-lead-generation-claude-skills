# Scripts

Two of the thirty skills do arithmetic over dates and records rather than
reading text. Those two ship a script, because a model counting stale deals
across a few hundred rows produces a number that feels right and is not.

| Script | Used by | What it takes out of the model's hands |
|---|---|---|
| `pipeline_hygiene.py` | Pipeline Hygiene Audit | Days open since created, inactivity windows, defensible versus reported pipeline over open deals, with the scope of each total stated |
| `email_auth_check.py` | Spam Folder Check | Reading pasted SPF, DKIM and DMARC records: a lexical count of SPF DNS-querying terms, the `all` qualifier, DKIM key type and test mode, DMARC policy. It does not evaluate message authentication |

Python 3 standard library only. No network, no writes, no credentials.

```bash
python3 scripts/pipeline_hygiene.py deals.csv --inactive-days 90 --cycle-days 45
python3 scripts/pipeline_hygiene.py old_export.csv --as-of 2026-03-31
python3 scripts/email_auth_check.py --spf "v=spf1 include:_spf.google.com -all" --dmarc "v=DMARC1; p=reject; rua=mailto:a@b.c"
```

Add `--json` to either for the full machine-readable output.

The other twenty-eight skills read text and produce text. A script there would
be ceremony rather than rigour, and this file says so rather than leaving the
asymmetry unexplained.

## The guarantees

**"Now" is today, or the date you give, never the newest date in the file.**
`pipeline_hygiene.py` measures inactivity, days open and overdue close dates
against today. For a historical export, pass `--as-of YYYY-MM-DD`; an invalid date
exits 2. The output prints the date used and whether it came from today or
`--as-of`. Taking "now" from the newest activity in the file made an export whose
every deal had gone quiet read as freshly touched. Close dates are projections
and are never used as "now". A created or last-activity date after the reference
date cannot have happened by then, so it is ignored and counted.

**A deal is subtracted once.** A deal that is both quiet and past its close date
counts against defensible pipeline a single time.

**A missing signal is announced.** No last-activity column means the strongest
predictor of a dead deal is absent. The output says so, and no deal is called
defensible: every deal with a known value is reported as unverified.

**Unknown activity is not certified.** A deal whose last-activity date is blank,
unreadable or ambiguous is neither defensible nor removed. It is reported as
unverified, with its deal count and value next to the defensible figure.

**An unknown value is not a zero.** A value that is blank, unreadable or
ambiguous is left out of every total and counted. When any deal is left out, the
output and the JSON (`value_scope`) say the totals cover only the deals with a
known value. When none has a readable value, no total is given. A value written
as `0` is a known zero. The totals are a partial figure, not a forecast.

**Closed deals are not pipeline.** The input is open deals. A row whose stage
contains the word closed, won or lost is left out of every total and reported
with its stage names and value, so a wrong match shows.

**Age means days open, not time in stage.** The helper measures days since the
created date (`open_longer_than_cycle`, `median_days_open`) and does not read a
stage-entry field. Its output says time in the current stage is not measured.
The median of an even count is the mean of the two middle ages, so it can end
in .5.

**Numbers and dates the file does not settle are not guessed.** `1.234,56` and
`1,234.56` are both read when the file shows which style it uses. A lone `1,234`
or `1.234` could be 1234 or 1.234: when no other value settles it, it is left out
of the totals and counted, until `--number-format us|eu` is given. An unreadable
value is left out of the totals and counted, not turned into zero. A slash date
such as `03/04/2026` is used only when another date in the file settles
day-first or month-first, or when `--date-order dmy|mdy` is given; otherwise it
is not used and the output counts it. A date in a layout the helper does not read
(`5 Mar 2026`, `12-03-2026`) is counted too, not folded into "missing".

**An SPF record over the lookup limit is critical, not cosmetic.** Eleven
DNS-querying terms in one record (`include`, `a`, `mx`, `ptr`, `exists`,
`redirect`; bare `a` and `mx` count) cannot all be evaluated: the receiver gets
permerror (RFC 7208 section 4.6.4), no usable SPF result, and what happens to the
mail is the receiver's policy. The helper counts terms in the pasted record only.
It does not follow `include:` targets, so nested terms are not counted and the
number a receiver reaches can be higher. A bare `all` means `+all` and is
critical.

**Pasted records are not message authentication.** The helper never says mail
passes authentication and never rules authentication out as a cause of filtering:
it queries no DNS, reads no headers, verifies no signature and checks no
alignment, and every output says so. DKIM key size is not assessed, because the
length of the base64 text does not tell RSA from Ed25519 (RFC 8463: the Ed25519
key is 32 bytes). To confirm authentication, read `Authentication-Results` in a
delivered message or use a provider or seed test.

**Nothing here measures inbox placement.** These scripts read what you paste.
Only a seed test or the receiving provider can tell you where mail landed, and
the output repeats that rather than implying otherwise.

## Testing

```bash
python3 scripts/selftest.py
python3 scripts/validate-skills.py
```

Regression checks over the two analysis scripts, covering what a user can see in
their output and the uncertainty it states, plus the pack validator over all
thirty skills. Run both before shipping any change.

## Exit codes

`0` ran, `2` could not run (file unreadable, required columns absent, or no
records supplied).

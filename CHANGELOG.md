# Changelog

## [2.1.0] - 2026-10-12

Refresh.

### Changed
- 20 skills: stub examples replaced with labelled illustrative cases; tagged decision rules added.
- One home for sample and maturity rules in `crm-lead-source-quality-audit`: 30+ leads and 10+ outcomes for a firm verdict, 60-day maturity default, 20% weekly budget cap. All `[heuristic]`.
- 4 hand-written skills labelled as illustrative; `cold-outbound-sequence-review` and `pipeline-hygiene-audit` examples tightened.
- README: install block no longer copies `AGENTS.md` or helpers; paste note added.
- Semantic corrections (2026-10-12 review): `ad-to-landing-promise-match`, `b2b-audience-signal-audit`, `disqualification-reason-miner`, `icp-reality-check` and `lead-magnet-offer-fit` examples and rules made consistent with their own stated thresholds; `sdr-handoff-brief-generator` now takes the individual lead record and outputs one fixed brief (about 150 words [heuristic], exactly three opening questions, a decision line).
- `spam-folder-check` and `cold-outbound-sequence-review`: Apple Mail Privacy Protection described as Apple's Protect Mail Activity, where enabled, per Apple's published description; the "on by default since 2021" wording is removed because Apple's page does not state it.
- `scripts/email_auth_check.py`, `scripts/README.md`, `scripts/selftest.py`, `spam-folder-check`, README row: the helper now reports on pasted record text only and says in every output that message authentication was not evaluated. The `authenticated` result field and the "authentication is not the reason" conclusion are removed. SPF terms are counted lexically per record (bare `a` and `mx` included, terms after `all` and an ignored `redirect=` excluded) with no claim of a full recursive count; a bare `all` is critical; over-limit wording follows RFC 7208 section 4.6.4 (permerror, receiver decides what happens to the mail). DKIM no longer guesses key size from base64 length: a valid Ed25519 key (RFC 8463) raises nothing and RSA size is not assessed. The skill sends the reader to `Authentication-Results` in a delivered message for any pass or fail claim. Selftests now assert consumer-visible behaviour and uncertainty only.
- `scripts/pipeline_hygiene.py`, `scripts/selftest.py`, `scripts/README.md`, `pipeline-hygiene-audit`: closed won and closed lost rows are left out of open pipeline and reported; European decimal commas (`1,5`, `1.234,56`) are read correctly and unreadable values are counted instead of becoming zero; ambiguous slash dates such as `03/04/2026` are not guessed (settled by the file or `--date-order dmy|mdy`, otherwise counted and unused); created or last-activity dates after today no longer move the reference date; the `stage_age_over_cycle` flag and `median_age_days` column are renamed `open_longer_than_cycle` and `median_days_open` because the export has no stage-entry date and the helper measures days since created.
- `scripts/pipeline_hygiene.py`, `scripts/selftest.py`, `scripts/README.md`, `pipeline-hygiene-audit`: a lone `1,234` or `1.234` that the file does not settle is no longer read as US-style; it is left out of the totals and counted until `--number-format us|eu` is passed. Dates in a layout the helper does not read (`5 Mar 2026`, `12-03-2026`) are now counted and noted instead of being folded into missing.
- `scripts/pipeline_hygiene.py`, `scripts/selftest.py`, `scripts/README.md`, `pipeline-hygiene-audit` (2026-10-12 contract fix): the reference date is today, or `--as-of YYYY-MM-DD` for a historical export (invalid date exits 2), and is printed with its source; it is no longer taken from the newest date in the file, which made an all-old export read as fresh. A blank, unreadable or ambiguous value is an unknown value, not a zero: it is left out of every total and counted, the text and JSON (`value_scope`) say the totals cover only the known-value deals, and no total is given when no value is readable. A deal with no readable activity date is reported as unverified (`unverified_pipeline`) instead of staying inside defensible pipeline. The median of an even count is the mean of the two middle ages (10 and 100 give 55) and keeps its fraction in the text report. Helper and docs now say the helper does not read a stage-entry field, rather than that the export has none. The old max-activity and truncated-median assertions are deleted, not repinned.
- `scripts/pipeline_hygiene.py` (2026-12-24): a `Total` row is left out and named. Before, it was counted as one more deal, which doubled the pipeline.
- `google-ads-lead-quality-audit`: feedback of qualified outcomes now names offline conversion import or enhanced conversions for leads and tells the reader to confirm the current upload method, per Google Ads Help "About offline conversion imports".

### Renamed
- Skill folder and `name` `form-friction-finder` are now `b2b-form-friction-finder`, because the landing-pages pack ships a different skill called `form-friction-finder` and the later install overwrote the earlier. The heading reads "B2B Form Friction Finder"; the body is unchanged. The README table and the `cp -r ...*-*` install line already pick up the new folder.
- Upgrading: an older install may hold a folder `form-friction-finder` that came from either pack. Compare its `SKILL.md` `description:` line (this pack: "Finds fields, steps and UX patterns that kill form completion"; landing-pages: "Finds the fields, validation rules, error states and steps...") before removing or keeping it. Nothing here deletes it for you.

## [2.0.0] - 2026-07-28

### Added

Skills 21 to 30. The first twenty all assume a lead arrives: an ad is clicked, a
form is filled, a record appears in the CRM. These ten cover the week when that
does not happen and you have to go out yourself, plus what happens after the
call that the first twenty never touched.

- 21 Spam Folder Check
- 22 What to Say to This Company
- 23 Meeting Prep in Five Minutes
- 24 Ghosted After the Demo
- 25 Write the Follow-Up
- 26 Objection Cheat Sheet
- 27 Won Deal to Case Study
- 28 Cold Outbound Sequence Review
- 29 Discovery Call Gap Analysis
- 30 Pipeline Hygiene Audit

Most of them need nothing exported. A pasted thread, a transcript or a company
name is enough, which is deliberate: the first twenty are gated on having CRM
data assembled, and that is where they stop being used.

- `scripts/pipeline_hygiene.py` separates defensible pipeline from decoration.
- `scripts/email_auth_check.py` reads SPF, DKIM and DMARC and says which of the
  three actually protects the domain.
- `scripts/selftest.py`, eleven regression checks over both scripts.
- MIT `LICENSE`, which the README had been claiming without the file.
- `AGENTS.md`.

### Changed

- The install command now creates the skills directory and copies the skill
  folders plus `scripts/` and `references/`, rather than copying the whole repo
  including its README into the skills directory.
- Removed em dashes from the README.

### Known

Skills 1 to 20 share a visible template: the same sentence closes the practical
example in all twenty, and the first section of each carries the skill's own
name pasted into a stock phrase. The new ten are not written that way. Rewriting
the original twenty is a separate job.

#!/usr/bin/env python3
"""Separate defensible pipeline from decoration in a CRM deal export.

Used by: pipeline-hygiene-audit

Why this exists: the pipeline number quoted in meetings is a sum, and sums are
easy. What is hard is the ageing: which deals have been open longer than the
cycle allows, which have gone quiet, which close dates have already passed.
Doing that by eye over a few hundred deals produces a number that feels right,
and feeling right is exactly the problem this skill exists to fix.

Input: one CSV with a row per OPEN deal.

  deal, stage, value                 required
  created_date                       strongly recommended
  last_activity_date                 the single best predictor of a dead deal
  close_date                         optional
  owner, source                      optional

usage:
  python3 scripts/pipeline_hygiene.py deals.csv
  python3 scripts/pipeline_hygiene.py deals.csv --inactive-days 90 --cycle-days 45 --json
  python3 scripts/pipeline_hygiene.py old_export.csv --as-of 2026-03-31
  python3 scripts/pipeline_hygiene.py deals.csv --date-order dmy --number-format eu

The reference date is today, or the date given with --as-of YYYY-MM-DD when the
export is a historical snapshot. It is never inferred from the newest date in
the file: an old export would then read as if it had just been touched. The
date used and where it came from are printed. Close dates are projections and
may be after it; they are never used as "now", so healthy deals are not marked
overdue. A created or last-activity date after the reference date cannot have
happened by then: it is ignored, counted and reported, because one mistyped year
would otherwise make a deal look freshly touched.

What the export can and cannot say:
  Closed rows. A row whose stage reads as closed (closed, won or lost, as a
  word of the stage name) is not open pipeline. It is left out of every total and
  reported with its stage names and value, so a wrong match is visible.
  Age. Days open run from the created date. This helper does not read a
  stage-entry field, so it does not measure how long a deal has sat in its
  current stage. The median of an even count is the mean of the two middle
  ages, so it can end in .5.
  Values. A deal whose value is blank, unreadable or ambiguous has an unknown
  value. It adds nothing to any total, and the output says the totals are
  partial and how many deals they leave out. When no deal has a readable value,
  no total is given at all.
  Activity. Defensible pipeline counts only deals with a known value and a
  readable last-activity date inside the window. A known-value deal whose
  activity date is missing or unreadable is reported as unverified: it is
  neither defensible nor removed.
  Numbers. 1,234.56 and 1.234,56 are both read correctly when the file shows
  which convention it uses. A lone 1,234 or 1.234 is 1234 or 1.234, and when no
  other value in the file settles it the value is left out of the totals and
  counted, unless --number-format us|eu is given. A value that cannot be read is
  left out of the totals and counted; it is never guessed and never becomes zero.
  Dates. 03/04/2026 is 3 April or 4 March. It is read only when the file settles
  the order (some date has a first part above 12, or a second part above 12) or
  when --date-order is given. Otherwise it is not used and is counted. A date in
  any other layout (5 Mar 2026, 12-03-2026) is not used and is counted too.

exit 0 = ran, 2 = could not run.
"""
import argparse
import csv
import json
import re
import statistics
import sys
from datetime import date, datetime

ALIASES = {
    "deal": ["deal", "deal name", "name", "opportunity", "id", "deal id"],
    "stage": ["stage", "deal stage", "status", "pipeline stage"],
    "value": ["value", "amount", "deal value", "revenue", "acv", "arr"],
    "created_date": ["created date", "created", "create date", "created_at", "open date"],
    "last_activity_date": ["last activity date", "last activity", "last contacted",
                           "last touch", "last_activity", "last engagement"],
    "close_date": ["close date", "expected close date", "closing date", "close_date"],
    "owner": ["owner", "deal owner", "rep", "assigned to"],
    "source": ["source", "lead source", "channel"],
}
DATE_FORMATS = ["%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y", "%Y-%m-%dT%H:%M:%S"]
SLASH_DATE = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")
CLOSED_WORDS = {"closed", "won", "lost"}
AMBIGUOUS = object()


def norm(s):
    return " ".join(str(s or "").strip().lower().replace("_", " ").split())


def is_closed_stage(stage):
    return bool(CLOSED_WORDS & set(re.findall(r"[a-z]+", norm(stage))))


def clean_date(raw):
    s = str(raw or "").strip()
    if not s:
        return ""
    s = s.replace("Z", "").split("+")[0].strip()
    if " " in s and "T" not in s:
        s = s.split(" ")[0]
    return s


def slash_parts(raw):
    match = SLASH_DATE.match(clean_date(raw))
    return tuple(int(g) for g in match.groups()) if match else None


def parse_date(raw, order=None):
    """A date, None when blank or unreadable, or AMBIGUOUS when a slash date could
    be day-first or month-first and nothing says which."""
    s = clean_date(raw)
    if not s:
        return None
    parts = slash_parts(s)
    if parts:
        a, b, year = parts
        if a > 12 and b <= 12:
            day, month = a, b
        elif b > 12 and a <= 12:
            day, month = b, a
        elif a == b:
            day, month = a, b
        elif a <= 12 and b <= 12:
            if order is None:
                return AMBIGUOUS
            day, month = (a, b) if order == "dmy" else (b, a)
        else:
            return None
        try:
            return date(year, month, day)
        except ValueError:
            return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def infer_date_order(raws):
    """'dmy' or 'mdy' when the file shows exactly one, else None."""
    dmy = mdy = False
    for raw in raws:
        parts = slash_parts(raw)
        if parts:
            dmy = dmy or (parts[0] > 12 and parts[1] <= 12)
            mdy = mdy or (parts[1] > 12 and parts[0] <= 12)
    return "dmy" if dmy and not mdy else "mdy" if mdy and not dmy else None


def number_text(raw):
    """(negative, digits-and-separators) or None when the cell is not a number."""
    s = str(raw or "").strip()
    neg = s.startswith("(") and s.endswith(")")
    for ch in "()$£€\u00a0 ":
        s = s.replace(ch, "")
    if s.startswith("-"):
        neg, s = True, s[1:]
    return (neg, s) if re.fullmatch(r"[0-9]+([.,][0-9]+)*", s) else None


def number_style(s):
    """'us' (comma thousands, point decimal), 'eu' (point thousands, comma
    decimal), 'plain' (no separator) or 'ambiguous' (one separator, three digits
    after it: 1,234 or 1.234)."""
    comma, dot = "," in s, "." in s
    if comma and dot:
        return "eu" if s.rfind(",") > s.rfind(".") else "us"
    if comma:
        return "us" if s.count(",") > 1 else ("ambiguous" if len(s.split(",")[1]) == 3 else "eu")
    if dot:
        return "eu" if s.count(".") > 1 else ("ambiguous" if len(s.split(".")[1]) == 3 else "us")
    return "plain"


def infer_number_format(raws):
    """'us', 'eu', 'conflict' or None (nothing in the file settles it)."""
    seen = set()
    for raw in raws:
        parsed = number_text(raw)
        if parsed:
            style = number_style(parsed[1])
            if style in ("us", "eu"):
                seen.add(style)
    return "conflict" if len(seen) == 2 else (seen.pop() if seen else None)


def money(raw, file_format=None):
    """(value, status): status is 'ok', 'blank', 'unreadable' or 'ambiguous'
    (1,234 or 1.234 and the file does not say which style it uses)."""
    if not str(raw or "").strip():
        return 0.0, "blank"
    parsed = number_text(raw)
    if not parsed:
        return 0.0, "unreadable"
    neg, s = parsed
    style = number_style(s)
    if style == "ambiguous":
        if file_format not in ("us", "eu"):
            return 0.0, "ambiguous"
        style = file_format
    if style == "eu":
        s = s.replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        v = float(s)
    except ValueError:
        return 0.0, "unreadable"
    return (-v if neg else v), "ok"


def iso_date(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError("%r is not a date; use YYYY-MM-DD" % text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--inactive-days", type=int, default=90,
                    help="days without activity before a deal is flagged (default 90)")
    ap.add_argument("--cycle-days", type=int, default=None,
                    help="typical sales cycle in days; deals open longer than this, "
                         "counted from the created date, are flagged")
    ap.add_argument("--date-order", choices=("dmy", "mdy"), default=None,
                    help="how to read slash dates such as 03/04/2026 when the file does not settle it")
    ap.add_argument("--number-format", choices=("us", "eu"), default=None,
                    help="us = 1,234.56 and eu = 1.234,56; settles a lone 1,234 when the file does not")
    ap.add_argument("--as-of", type=iso_date, default=None, metavar="YYYY-MM-DD",
                    help="reference date for a historical snapshot; default is today")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    try:
        with open(args.csv_path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
    except OSError as exc:
        print("could not read %s: %s" % (args.csv_path, exc), file=sys.stderr)
        return 2
    if not rows:
        print("no rows", file=sys.stderr)
        return 2

    header = {norm(h): h for h in rows[0].keys()}
    cm = {}
    for key, aliases in ALIASES.items():
        for alias in aliases:
            if alias in header:
                cm[key] = header[alias]
                break
    missing = [k for k in ("deal", "stage", "value") if k not in cm]
    if missing:
        print("missing required columns: %s" % ", ".join(missing), file=sys.stderr)
        print("columns found: %s" % ", ".join(rows[0].keys()), file=sys.stderr)
        return 2

    date_cols = [cm[k] for k in ("created_date", "last_activity_date", "close_date") if cm.get(k)]
    date_order = args.date_order or infer_date_order(
        row.get(col) for row in rows for col in date_cols)
    number_format = args.number_format or infer_number_format(
        row.get(cm["value"]) for row in rows)
    as_of = args.as_of or date.today()
    as_of_source = "--as-of" if args.as_of else "today"

    deals, skipped = [], 0
    closed = []
    future_dates = ambiguous_dates = unreadable_dates = 0

    def read_date(row, key, past_only):
        nonlocal future_dates, ambiguous_dates, unreadable_dates
        if not cm.get(key):
            return None
        raw = row.get(cm[key])
        d = parse_date(raw, date_order)
        if d is AMBIGUOUS:
            ambiguous_dates += 1
            return None
        if d is None:
            if str(raw or "").strip():
                unreadable_dates += 1
            return None
        if past_only and d > as_of:
            future_dates += 1
            return None
        return d

    for row in rows:
        name = str(row.get(cm["deal"], "")).strip()
        if not name:
            skipped += 1
            continue
        label = name.casefold()
        if label in ("total", "totals", "grand total") or label.startswith(("total:", "total of ")):
            # The export's own sum is not a deal; it would double the pipeline.
            print("NOTE: totals row left out: %s" % name, file=sys.stderr)
            continue
        # A created or activity date after the reference date cannot have happened
        # by then, so it is dropped. close_date is a projection and may be later.
        created = read_date(row, "created_date", True)
        activity = read_date(row, "last_activity_date", True)
        close = read_date(row, "close_date", False)
        stage = str(row.get(cm["stage"], "")).strip() or "(no stage)"
        value, value_status = money(row.get(cm["value"]), number_format)
        if is_closed_stage(stage):
            closed.append({"deal": name, "stage": stage, "value": value,
                           "value_status": value_status})
            continue
        deals.append({
            "deal": name, "stage": stage,
            "value": value, "value_status": value_status,
            "created": created, "activity": activity, "close": close,
            "owner": str(row.get(cm.get("owner", ""), "")).strip() if cm.get("owner") else "",
        })
    if not deals:
        print("no open deals to analyse (%d closed rows excluded, %d rows without a name)"
              % (len(closed), skipped), file=sys.stderr)
        return 2

    # A value that is blank, unreadable or ambiguous is unknown, not zero. It is
    # kept out of every total, and the output says how many deals that leaves out.
    known = [d for d in deals if d["value_status"] == "ok"]
    unknown_value = [d for d in deals if d["value_status"] != "ok"]
    total_value = sum(d["value"] for d in known)

    flags = {"no_activity": [], "close_date_passed": [], "open_longer_than_cycle": [],
             "missing_activity_date": [], "missing_value": [], "unreadable_value": [],
             "ambiguous_value": []}

    for d in deals:
        if not cm.get("last_activity_date") or d["activity"] is None:
            flags["missing_activity_date"].append(d)
        elif (as_of - d["activity"]).days > args.inactive_days:
            d["days_inactive"] = (as_of - d["activity"]).days
            flags["no_activity"].append(d)
        if d["close"] and d["close"] < as_of:
            flags["close_date_passed"].append(d)
        if args.cycle_days and d["created"]:
            age = (as_of - d["created"]).days
            if age > args.cycle_days:
                d["days_open"] = age
                flags["open_longer_than_cycle"].append(d)
        if d["value_status"] == "unreadable":
            flags["unreadable_value"].append(d)
        elif d["value_status"] == "ambiguous":
            flags["ambiguous_value"].append(d)
        elif d["value_status"] == "blank":
            flags["missing_value"].append(d)

    # A deal counts against defensible pipeline once, however many flags it has.
    undefendable = {id(d) for d in flags["no_activity"]} | {id(d) for d in flags["close_date_passed"]}
    unverified_ids = {id(d) for d in flags["missing_activity_date"]} - undefendable
    removed_value = sum(d["value"] for d in known if id(d) in undefendable)
    unverified_value = sum(d["value"] for d in known if id(d) in unverified_ids)
    defensible = total_value - removed_value - unverified_value
    unverified_deals = sum(1 for d in known if id(d) in unverified_ids)

    by_stage = {}
    for d in deals:
        s = by_stage.setdefault(d["stage"], {"deals": 0, "value": 0.0, "value_unknown_deals": 0,
                                             "ages": []})
        s["deals"] += 1
        if d["value_status"] == "ok":
            s["value"] += d["value"]
        else:
            s["value_unknown_deals"] += 1
        if d["created"]:
            s["ages"].append((as_of - d["created"]).days)
    for s in by_stage.values():
        s["median_days_open"] = statistics.median(s["ages"]) if s["ages"] else None
        del s["ages"]

    review = sorted((d for d in deals if id(d) in undefendable),
                    key=lambda d: -d["value"])

    has_value = bool(known)

    def total(v):
        return round(v, 2) if has_value else None

    closed_known = [c for c in closed if c["value_status"] == "ok"]
    result = {
        "as_of": as_of.isoformat(), "as_of_source": as_of_source,
        "deals": len(deals), "rows_skipped": skipped,
        "value_scope": {
            "complete": not unknown_value,
            "deals_with_known_value": len(known),
            "deals_value_unknown": len(unknown_value),
            "note": ("every deal has a readable value" if not unknown_value else
                     "no deal has a readable value: no total is given" if not known else
                     "totals cover only the deals with a known value; the %d deal(s) with an "
                     "unknown value are in none of them" % len(unknown_value)),
        },
        "reported_pipeline": total(total_value),
        "defensible_pipeline": total(defensible),
        "removed_value": total(removed_value),
        "unverified_pipeline": {"deals": unverified_deals, "value": total(unverified_value)},
        "inactive_days_threshold": args.inactive_days,
        "closed_rows_excluded": {
            "deals": len(closed),
            "value": round(sum(c["value"] for c in closed_known), 2),
            "value_unknown_rows": len(closed) - len(closed_known),
            "stages": sorted({c["stage"] for c in closed}),
        },
        "future_dates_ignored": future_dates,
        "ambiguous_dates_unused": ambiguous_dates,
        "unreadable_dates_unused": unreadable_dates,
        "date_order": date_order,
        "number_format": number_format,
        "flags": {k: {"deals": len(v), "value": round(sum(x["value"] for x in v), 2)}
                  for k, v in flags.items()},
        "by_stage": {k: {"deals": v["deals"], "value": round(v["value"], 2),
                         "value_unknown_deals": v["value_unknown_deals"],
                         "median_days_open": v["median_days_open"]}
                     for k, v in sorted(by_stage.items(), key=lambda kv: -kv[1]["value"])},
        "review_list": [{"deal": d["deal"], "stage": d["stage"],
                         "value": round(d["value"], 2) if d["value_status"] == "ok" else None,
                         "days_inactive": d.get("days_inactive"),
                         "close_date_passed": bool(d["close"] and d["close"] < as_of)}
                        for d in review[:50]],
    }

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    print("deals: %d   reference date: %s (%s)" % (len(deals), as_of, as_of_source))
    if not cm.get("last_activity_date"):
        print("WARNING: no last-activity column. The strongest predictor of a dead "
              "deal is missing, so no deal can be called defensible: every deal with a "
              "known value is listed as unverified.")
    if closed:
        print("NOTE: %d closed row(s) worth %.2f left out of every total (stages: %s)%s. "
              "If any of those are open deals, rename the stage." % (
                  len(closed), result["closed_rows_excluded"]["value"],
                  ", ".join(result["closed_rows_excluded"]["stages"]),
                  "; %d of them have no readable value" % result["closed_rows_excluded"]["value_unknown_rows"]
                  if result["closed_rows_excluded"]["value_unknown_rows"] else ""))
    if future_dates:
        print("NOTE: %d created or last-activity date(s) are after the reference date %s and "
              "were ignored." % (future_dates, as_of))
    if ambiguous_dates:
        print("NOTE: %d slash date(s) could be day-first or month-first and were not used. "
              "Pass --date-order dmy or --date-order mdy." % ambiguous_dates)
    if unreadable_dates:
        print("NOTE: %d date(s) are in a layout this helper does not read (for example "
              "5 Mar 2026 or 12-03-2026) and were not used. Use YYYY-MM-DD or dd.mm.yyyy."
              % unreadable_dates)
    if flags["ambiguous_value"]:
        print("NOTE: %d value(s) such as 1,234 or 1.234 could be 1234 or 1.234 and nothing "
              "in the file settles which. They are left out of the totals. Pass "
              "--number-format us or --number-format eu." % len(flags["ambiguous_value"]))
    if flags["unreadable_value"]:
        print("NOTE: %d value(s) could not be read and are left out of the totals."
              % len(flags["unreadable_value"]))
    if not has_value:
        print("NO TOTAL: none of the %d deal(s) has a readable value, so no pipeline "
              "total can be given." % len(deals))
    elif unknown_value:
        print("PARTIAL: %d of %d deal(s) have no readable value and are in no total or "
              "value below. The totals cover the %d deal(s) with a known value and "
              "understate the pipeline by an amount this file cannot tell."
              % (len(unknown_value), len(deals), len(known)))
    print()

    def amount(v):
        return "not computable" if v is None else "%.2f" % v

    print("reported pipeline:   %14s" % amount(result["reported_pipeline"]))
    print("defensible pipeline: %14s" % amount(result["defensible_pipeline"]))
    print("unverified:          %14s   (%d deal(s) with no readable activity date)"
          % (amount(result["unverified_pipeline"]["value"]), unverified_deals))
    print("removed:             %14s   (quiet, or close date passed)"
          % amount(None if result["removed_value"] is None else -result["removed_value"]))
    print()
    print("%-28s %8s %14s" % ("flag", "deals", "value"))
    for k, v in result["flags"].items():
        if v["deals"]:
            print("%-28s %8d %14.2f" % (k, v["deals"], v["value"]))
    print()
    print("%-24s %8s %14s %16s" % ("stage", "deals", "value", "median days open"))
    for stage, s in result["by_stage"].items():
        print("%-24s %8d %14.2f %16s"
              % (stage[:24], s["deals"], s["value"],
                 "-" if s["median_days_open"] is None else "%gd" % s["median_days_open"]))
    if result["review_list"]:
        print()
        print("review these first (highest value, flagged):")
        for d in result["review_list"][:12]:
            why = []
            if d["days_inactive"]:
                why.append("%dd quiet" % d["days_inactive"])
            if d["close_date_passed"]:
                why.append("close date passed")
            print("  %-32s %12s  %s" % (d["deal"][:32], amount(d["value"]) if d["value"] is not None
                                        else "value unknown", ", ".join(why)))
        if len(review) > 12:
            print("  ... %d more, use --json for the full list" % (len(review) - 12))
    print()
    print("Defensible pipeline is not a forecast. Among deals with a known value, it is")
    print("what is left after removing deals that have gone quiet or whose close date has")
    print("already passed, and setting aside deals whose last activity could not be read.")
    print("Days open run from the created date; this helper does not read a stage-entry")
    print("field, so time in the current stage is not measured.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

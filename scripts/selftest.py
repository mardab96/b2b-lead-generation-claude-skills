#!/usr/bin/env python3
"""Regression tests for the analysis scripts.

    python3 scripts/selftest.py

Each case is a defect that was found by running a script against a fixture
rather than by reading it. They live here so the same defect cannot come back
unnoticed. Run this before and after changing anything in scripts/.

exit 0 = every guarantee holds, 1 = one broke.
"""
import csv
import json
import os
import subprocess
import sys
import tempfile
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
FAILURES = []


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(rows)


def run(script, *args):
    proc = subprocess.run([sys.executable, os.path.join(HERE, script)] + list(args),
                          capture_output=True, text=True)
    return proc.returncode, proc.stdout, proc.stderr


def run_json(script, *args):
    rc, out, err = run(script, *(args + ("--json",)))
    return (rc, json.loads(out), err) if rc == 0 else (rc, None, err)


def check(name, condition, detail=""):
    if condition:
        print("  pass  %s" % name)
    else:
        print("  FAIL  %s %s" % (name, detail))
        FAILURES.append(name)


def test_pipeline(tmp):
    print("pipeline_hygiene.py")
    today = date.today()
    hdr = ["Deal name", "Stage", "Amount", "Created date", "Last activity date"]
    d = today.isoformat()

    def ago(days):
        return (today - timedelta(days=days)).isoformat()

    # A future close date must not become the reference date for "now".
    # It did once, and it marked 117 of 120 healthy deals as overdue.
    path = os.path.join(tmp, "future.csv")
    write_csv(path, [
        hdr + ["Close date"],
        ["A", "Proposal", 1000, ago(20), ago(2), (today + timedelta(days=180)).isoformat()],
        ["B", "Proposal", 1000, ago(20), ago(2), (today + timedelta(days=200)).isoformat()],
    ])
    rc, data, err = run_json("pipeline_hygiene.py", path)
    if rc != 0:
        return check("future close dates do not anchor now", False, err)
    check("healthy deals with future close dates are not flagged as overdue",
          data["flags"]["close_date_passed"]["deals"] == 0, data["flags"]["close_date_passed"])
    check("nothing is removed from defensible pipeline without cause",
          data["defensible_pipeline"] == data["reported_pipeline"] == 2000,
          "%s vs %s" % (data["defensible_pipeline"], data["reported_pipeline"]))

    # The reference date is today, never the newest date in the file. An export
    # whose every activity is old used to read as freshly touched.
    path = os.path.join(tmp, "old.csv")
    write_csv(path, [
        hdr + ["Close date"],
        ["A", "Proposal", 1000, "2025-01-10", "2025-02-01", "2025-06-01"],
        ["B", "Proposal", 2000, "2025-01-12", "2025-02-03", ""],
    ])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("the default reference date is today, not the newest date in the file",
          rc == 0 and data["as_of"] == d and data["as_of_source"] == "today",
          data and (data["as_of"], data["as_of_source"]))
    check("an export whose activity is all old is not read as fresh",
          data["flags"]["no_activity"]["deals"] == 2 and data["defensible_pipeline"] == 0
          and data["removed_value"] == 3000 and data["flags"]["close_date_passed"]["deals"] == 1,
          data and (data["flags"], data["defensible_pipeline"]))
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report prints the reference date and where it came from",
          rc == 0 and "reference date: %s (today)" % d in out, out[:120])
    rc, data, _ = run_json("pipeline_hygiene.py", path, "--as-of", "2025-02-05")
    check("--as-of reads a historical snapshot as of that date and says so",
          rc == 0 and data["as_of"] == "2025-02-05" and data["as_of_source"] == "--as-of"
          and data["flags"]["no_activity"]["deals"] == 0 and data["defensible_pipeline"] == 3000
          and data["flags"]["close_date_passed"]["deals"] == 0, data)
    rc, out, _ = run("pipeline_hygiene.py", path, "--as-of", "2025-02-05")
    check("the text report names an explicit --as-of date",
          rc == 0 and "reference date: 2025-02-05 (--as-of)" in out, out[:120])
    rc, _, _ = run("pipeline_hygiene.py", path, "--as-of", "last tuesday")
    check("an invalid --as-of exits 2", rc == 2, "rc=%d" % rc)
    rc, data, _ = run_json("pipeline_hygiene.py", path, "--as-of", "2025-01-11")
    check("dates after an explicit --as-of are ignored and counted, not used",
          rc == 0 and data["future_dates_ignored"] == 3, data and data["future_dates_ignored"])

    # A deal flagged twice must only be subtracted once.
    path = os.path.join(tmp, "double.csv")
    write_csv(path, [
        hdr + ["Close date"],
        ["Quiet and overdue", "Proposal", 5000, ago(300), ago(200), ago(50)],
        ["Healthy", "Proposal", 5000, ago(10), d, (today + timedelta(days=30)).isoformat()],
    ])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("a deal with two flags is subtracted once, not twice",
          data["defensible_pipeline"] == 5000, data["defensible_pipeline"])

    # No activity column at all: nothing can be called defensible, and it says so.
    path = os.path.join(tmp, "noactivity.csv")
    write_csv(path, [["Deal name", "Stage", "Amount"], ["A", "Proposal", 1000]])
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("a missing activity column is called out",
          rc == 0 and "no last-activity column" in out.lower(), out[:120])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("without an activity column no deal is certified defensible",
          data["defensible_pipeline"] == 0 and data["unverified_pipeline"]["deals"] == 1
          and data["unverified_pipeline"]["value"] == 1000, data)

    # Unknown activity dates are reported, never certified.
    path = os.path.join(tmp, "unknownactivity.csv")
    write_csv(path, [hdr, ["A", "Proposal", 100, ago(5), d],
                     ["B", "Proposal", 400, ago(5), ""],
                     ["C", "Proposal", 900, ago(5), "5 Mar 2026"]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("deals whose activity date is missing or unreadable are unverified, not defensible",
          rc == 0 and data["reported_pipeline"] == 1400 and data["defensible_pipeline"] == 100
          and data["unverified_pipeline"] == {"deals": 2, "value": 1300}, data)
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report shows the unverified amount next to the defensible one",
          rc == 0 and "unverified:" in out and "no readable activity date" in out, out[:400])

    rc, _, _ = run("pipeline_hygiene.py", os.path.join(tmp, "nope.csv"))
    check("a missing file exits 2", rc == 2, "rc=%d" % rc)

    # European decimal commas must not be read as thousands separators.
    path = os.path.join(tmp, "eu.csv")
    write_csv(path, [hdr,
                     ["A", "Proposal", "1,5", d, d],
                     ["B", "Proposal", "1.234,56", d, d],
                     ["C", "Proposal", "10", d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("1,5 and 1.234,56 are read as 1.5 and 1234.56, not 15 and 1.23456",
          rc == 0 and data["reported_pipeline"] == 1246.06,
          data and data["reported_pipeline"])
    path = os.path.join(tmp, "us.csv")
    write_csv(path, [hdr, ["A", "Proposal", "1,234.50", d, d],
                     ["B", "Proposal", "$2,000", d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("US-style 1,234.50 and 2,000 still read correctly",
          rc == 0 and data["reported_pipeline"] == 3234.5,
          data and data["reported_pipeline"])

    # An unknown value is not a zero. Totals cover the known deals only and say so.
    path = os.path.join(tmp, "badnum.csv")
    write_csv(path, [hdr, ["A", "Proposal", "about 5k", d, d],
                     ["B", "Proposal", "100", d, d],
                     ["C", "Proposal", "", d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("unreadable and blank values are counted as unknown, not as a real zero",
          rc == 0 and data["flags"]["unreadable_value"]["deals"] == 1
          and data["flags"]["missing_value"]["deals"] == 1
          and data["value_scope"]["deals_value_unknown"] == 2
          and data["value_scope"]["deals_with_known_value"] == 1, data and data["value_scope"])
    check("the JSON says the totals cover only the known-value deals",
          data["value_scope"]["complete"] is False and data["reported_pipeline"] == 100
          and data["defensible_pipeline"] == 100
          and "only the deals with a known value" in data["value_scope"]["note"],
          data["value_scope"])
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report says the totals are partial and how many deals they leave out",
          rc == 0 and "PARTIAL: 2 of 3" in out, out[:400])
    path = os.path.join(tmp, "zero.csv")
    write_csv(path, [hdr, ["A", "Proposal", "0", d, d], ["B", "Proposal", "100", d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("a value written as 0 counts as known and the totals are complete",
          rc == 0 and data["value_scope"]["complete"] is True and data["reported_pipeline"] == 100,
          data and data["value_scope"])
    path = os.path.join(tmp, "novalues.csv")
    write_csv(path, [hdr, ["A", "Proposal", "", d, d], ["B", "Proposal", "n/a", d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("when no deal has a readable value no total is given, not a zero",
          rc == 0 and data["reported_pipeline"] is None and data["defensible_pipeline"] is None
          and data["removed_value"] is None and data["value_scope"]["deals_with_known_value"] == 0,
          data)
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report says no total can be given",
          rc == 0 and "NO TOTAL" in out and "not computable" in out, out[:400])

    # 1.234 alone is 1234 in some locales and 1.234 in others. Nothing in the file
    # says which, so the helper must not choose.
    path = os.path.join(tmp, "lone.csv")
    write_csv(path, [hdr, ["A", "Proposal", "1.234", d, d],
                     ["B", "Proposal", "12.500", d, d],
                     ["C", "Proposal", "100", d, d]])
    rc, data, out = run_json("pipeline_hygiene.py", path)
    check("values like 1.234 and 12.500 are left out of the totals and counted, not guessed",
          rc == 0 and data["flags"]["ambiguous_value"]["deals"] == 2
          and data["reported_pipeline"] == 100 and data["value_scope"]["deals_value_unknown"] == 2,
          data and data["reported_pipeline"])
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report tells the reader to pass --number-format",
          rc == 0 and "--number-format" in out, out[:300])
    rc, data, _ = run_json("pipeline_hygiene.py", path, "--number-format", "eu")
    check("--number-format eu reads 1.234 and 12.500 as 1234 and 12500",
          rc == 0 and data["reported_pipeline"] == 13834
          and data["flags"]["ambiguous_value"]["deals"] == 0
          and data["value_scope"]["complete"] is True,
          data and data["reported_pipeline"])
    rc, data, _ = run_json("pipeline_hygiene.py", path, "--number-format", "us")
    check("--number-format us reads 1.234 and 12.500 as decimals",
          rc == 0 and data["reported_pipeline"] == 113.73,
          data and data["reported_pipeline"])

    # 03/04/2026 is 3 April or 4 March. The helper must not pick one silently.
    path = os.path.join(tmp, "ambiguous.csv")
    write_csv(path, [hdr, ["A", "Proposal", 100, "03/04/2026", "03/04/2026"],
                     ["B", "Proposal", 100, d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("an ambiguous slash date is not used and is counted",
          rc == 0 and data["ambiguous_dates_unused"] == 2
          and data["flags"]["no_activity"]["deals"] == 0, data and data["ambiguous_dates_unused"])
    rc, data, _ = run_json("pipeline_hygiene.py", path, "--date-order", "dmy")
    check("--date-order settles an ambiguous date and nothing is left unused",
          rc == 0 and data["ambiguous_dates_unused"] == 0
          and data["flags"]["no_activity"]["deals"] == 1, data and data["flags"])
    path = os.path.join(tmp, "oddformat.csv")
    write_csv(path, [hdr, ["A", "Proposal", 100, "5 Mar 2026", "12-03-2026"],
                     ["B", "Proposal", 100, d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("dates in a layout the helper does not read are counted, not silently missing",
          rc == 0 and data["unreadable_dates_unused"] == 2, data and data["unreadable_dates_unused"])
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report names the unreadable dates",
          rc == 0 and "layout this helper does not read" in out, out[:300])
    path = os.path.join(tmp, "dayfirst.csv")
    write_csv(path, [hdr, ["A", "Proposal", 100, "13/04/2026", "03/04/2026"],
                     ["B", "Proposal", 100, d, d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("a day above 12 elsewhere in the file settles the order",
          rc == 0 and data["date_order"] == "dmy" and data["ambiguous_dates_unused"] == 0,
          data and data["date_order"])

    # A mistyped future activity date must not make a deal look freshly touched.
    path = os.path.join(tmp, "futureactivity.csv")
    next_year = (today + timedelta(days=365)).isoformat()
    write_csv(path, [hdr, ["A", "Proposal", 100, d, d],
                     ["B", "Proposal", 100, d, next_year]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("a future last-activity date is ignored, counted, and the deal is unverified",
          rc == 0 and data["future_dates_ignored"] == 1
          and data["unverified_pipeline"]["deals"] == 1 and data["defensible_pipeline"] == 100,
          data)

    # Age is measured from creation. The median of an even count is the mean of
    # the two middle ages.
    path = os.path.join(tmp, "age.csv")
    write_csv(path, [hdr, ["A", "Proposal", 100, ago(100), d]])
    rc, data, out = run_json("pipeline_hygiene.py", path, "--cycle-days", "45")
    check("age is reported as days open since creation",
          rc == 0 and data["flags"]["open_longer_than_cycle"]["deals"] == 1
          and data["by_stage"]["Proposal"]["median_days_open"] == 100, data)
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report says time in the current stage is not measured, without claiming the export lacks a field",
          rc == 0 and "does not read a stage-entry" in out and "not measured" in out
          and "median days open" in out and "export has no" not in out, out[-300:])
    path = os.path.join(tmp, "median.csv")
    write_csv(path, [hdr, ["A", "Proposal", 1, ago(10), d], ["B", "Proposal", 1, ago(100), d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("the median of ages 10 and 100 is 55, the mean of the middle two",
          rc == 0 and data["by_stage"]["Proposal"]["median_days_open"] == 55, data and data["by_stage"])
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("the text report shows the median as 55d", rc == 0 and "55d" in out, out[-400:])
    write_csv(path, [hdr, ["A", "Proposal", 1, ago(10), d], ["B", "Proposal", 1, ago(101), d]])
    rc, data, _ = run_json("pipeline_hygiene.py", path)
    check("a fractional median keeps its fraction in JSON",
          rc == 0 and data["by_stage"]["Proposal"]["median_days_open"] == 55.5, data and data["by_stage"])
    rc, out, _ = run("pipeline_hygiene.py", path)
    check("a fractional median keeps its fraction in the text report",
          rc == 0 and "55.5d" in out, out[-400:])

    # Closed deals are not open pipeline, even when the file contains them.
    path = os.path.join(tmp, "closed.csv")
    write_csv(path, [hdr, ["A", "Closed Won", 500, d, d],
                     ["B", "closed-lost", 200, d, d],
                     ["C", "Proposal", 100, d, d]])
    rc, data, out = run_json("pipeline_hygiene.py", path)
    check("closed won and closed lost rows are left out of the pipeline and reported",
          rc == 0 and data["reported_pipeline"] == 100 and data["deals"] == 1
          and data["closed_rows_excluded"]["deals"] == 2
          and data["closed_rows_excluded"]["value"] == 700, data)
    path = os.path.join(tmp, "onlyclosed.csv")
    write_csv(path, [hdr, ["A", "Closed Won", 500, d, d]])
    rc, _, err = run("pipeline_hygiene.py", path)
    check("a file with only closed rows exits 2 and says so", rc == 2 and "closed" in err, err)

    # A CRM export's own sum is not a deal.
    path = os.path.join(tmp, "totals.csv")
    write_csv(path, [hdr, ["A", "Proposal", 100, d, d], ["B", "Proposal", 200, d, d],
                     ["Total", "", 300, "", ""]])
    rc, data, err = run_json("pipeline_hygiene.py", path)
    check("a totals row is left out and named",
          rc == 0 and data["deals"] == 2 and data["reported_pipeline"] == 300
          and "totals row left out" in err, (data, err))


def test_email_auth(tmp):
    print("email_auth_check.py")
    script = "email_auth_check.py"

    def critical(issues):
        return [msg for sev, msg in issues if sev == "critical"]

    # The helper reads pasted records. It must never claim message authentication
    # passes, and must never rule it out as a cause of filtering.
    rc, data, _ = run_json(
        script,
        "--spf", "v=spf1 include:_spf.google.com -all",
        "--dkim", "v=DKIM1; k=rsa; p=" + "A" * 300,
        "--dmarc", "v=DMARC1; p=reject; rua=mailto:dmarc@example.com")
    check("JSON says message authentication was not evaluated and has no verdict field",
          data["message_authentication"] == "not_evaluated" and "authenticated" not in data,
          sorted(data))
    rc, out, _ = run(script,
                     "--spf", "v=spf1 include:_spf.google.com -all",
                     "--dmarc", "v=DMARC1; p=reject; rua=mailto:dmarc@example.com")
    check("clean records still print that authentication was not evaluated",
          "not evaluated" in out, out)

    # Ten is the limit on DNS-querying terms. Bare `a` and `mx` count, and the
    # lexical count is for the pasted record only.
    spf_11 = "v=spf1 " + " ".join("include:v%d.com" % i for i in range(11)) + " ~all"
    rc, data, err = run_json(script, "--spf", spf_11)
    check("eleven include terms in one record is critical",
          data and data["spf"]["dns_querying_terms"] == 11 and critical(data["spf"]["issues"]),
          err)
    rc, data, _ = run_json(script, "--spf", "v=spf1 " + "a mx " * 6 + "-all")
    check("bare a and mx terms are counted",
          data["spf"]["dns_querying_terms"] == 12 and critical(data["spf"]["issues"]),
          data["spf"])
    rc, data, _ = run_json(script, "--spf", "v=spf1 a:x.com/24 mx/24 ip4:192.0.2.0/24 exp=e.example.com -all")
    check("a and mx with arguments count, ip4 and exp do not",
          data["spf"]["dns_querying_terms"] == 2, data["spf"])
    check("the count is declared lexical for the pasted record, not a full evaluation",
          "not resolved" in data["spf"]["lookup_count_scope"], data["spf"])
    rc, data, _ = run_json(script, "--spf", "v=spf1 -all " + " ".join("include:v%d.com" % i for i in range(11)))
    check("terms after all are not counted and are flagged",
          data["spf"]["dns_querying_terms"] == 0 and not critical(data["spf"]["issues"])
          and any(sev == "warning" and "after" in msg for sev, msg in data["spf"]["issues"]),
          data["spf"])

    # An open `all` authorises the whole internet, whether or not the + is written.
    for record in ("v=spf1 +all", "v=spf1 all", "v=spf1 include:a.com all"):
        rc, data, _ = run_json(script, "--spf", record)
        check("open all is critical: %s" % record,
              data["spf"]["all_policy"] == "pass" and critical(data["spf"]["issues"]),
              data["spf"])
    rc, data, _ = run_json(script, "--spf", "v=spf1 -all")
    check("'-all' alone raises no critical issue", not critical(data["spf"]["issues"]), data["spf"])

    # A valid Ed25519 key is 32 bytes (RFC 8463). Its length must not be read as
    # a weak RSA key, and no key size is claimed for any key.
    rc, data, _ = run_json(
        script, "--dkim", "v=DKIM1; k=ed25519; p=11qYAYKxCrfVS/7TyWQHOg7hcvPapiMlrwIaaPcHURo=")
    check("a valid ed25519 DKIM record raises no issue",
          data["dkim"]["key_type"] == "ed25519" and data["dkim"]["issues"] == [], data["dkim"])
    rc, data, _ = run_json(script, "--dkim", "v=DKIM1; k=ed25519; p=AAAA")
    check("an ed25519 key that is not 32 bytes is critical",
          bool(critical(data["dkim"]["issues"])), data["dkim"])
    rc, data, _ = run_json(script, "--dkim", "v=DKIM1; k=rsa; p=" + "A" * 300)
    check("an RSA key gets no size verdict",
          data["dkim"]["key_size"] == "not assessed"
          and not any(sev == "warning" for sev, _ in data["dkim"]["issues"]),
          data["dkim"])
    rc, data, _ = run_json(script, "--dkim", "v=DKIM1; k=rsa; p=not base64!")
    check("a p= value that is not base64 is critical", bool(critical(data["dkim"]["issues"])), data["dkim"])
    rc, data, _ = run_json(script, "--dkim", "v=DKIM1; k=rsa; p=")
    check("an empty p= is critical (revoked)", bool(critical(data["dkim"]["issues"])), data["dkim"])

    # p=none monitors and enforces nothing; that must be visible.
    rc, data, _ = run_json(script, "--dmarc", "v=DMARC1; p=none; rua=mailto:a@b.c")
    check("p=none is flagged as monitoring only",
          data["dmarc"]["policy"] == "none"
          and any(sev == "warning" for sev, _ in data["dmarc"]["issues"]),
          data["dmarc"]["issues"])

    # dig prints long TXT records as several quoted strings that a receiver joins.
    path = os.path.join(tmp, "dig.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write('"v=spf1 include:a.com" " -all"\n')
    rc, data, _ = run_json(script, path)
    check("quoted multi-string records are joined",
          data and data["spf"]["record"] == "v=spf1 include:a.com -all", data)

    # Nothing supplied at all is a usage error, not a clean bill of health.
    rc, _, _ = run(script)
    check("supplying no records exits 2 rather than passing", rc == 2, "rc=%d" % rc)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        for fn in (test_pipeline, test_email_auth):
            fn(tmp)
            print()
    if FAILURES:
        print("FAIL: %d checked behavior(s) failed: %s" % (len(FAILURES), ", ".join(FAILURES)))
        return 1
    print("OK: all checked behaviors passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

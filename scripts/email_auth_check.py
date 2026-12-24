#!/usr/bin/env python3
"""Read pasted SPF, DKIM and DMARC DNS records and report problems in the records.

Used by: spam-folder-check

Scope, stated once and repeated in every output: this reads TXT record text that
you paste. It queries no DNS, reads no message headers, verifies no signature and
checks no alignment. It cannot say that mail from a domain passes authentication,
and it cannot rule authentication out as a cause of filtering. That needs the
Authentication-Results header of a delivered message or a provider test.

What it does report, from the record text alone:
  SPF    the terms in this record, a lexical count of DNS-querying terms, the
         `all` qualifier (a bare `all` means `+all`), terms that are never evaluated
  DKIM   key type, whether the p= value is valid base64 (and 32 bytes for
         ed25519), test mode, revoked key. Key size is not assessed.
  DMARC  the policy, pct, and whether aggregate reports are requested

The SPF count is lexical and covers this one record. `include:` and `redirect=`
targets are not resolved, so nested terms are not counted and the number a
receiver reaches can be higher. A receiver may also stop earlier, at the first
matching term. Treat the count as a floor for what evaluation can cost.

Input: the records, pasted. Either as a file with one record per line, or via
flags. Nothing here queries DNS, so it runs anywhere and touches nothing.

  python3 scripts/email_auth_check.py --spf "v=spf1 include:_spf.google.com ~all" \\
                                      --dmarc "v=DMARC1; p=none; rua=mailto:x@y.com"
  python3 scripts/email_auth_check.py records.txt --json

To collect the records:
  dig +short TXT example.com
  dig +short TXT selector._domainkey.example.com
  dig +short TXT _dmarc.example.com

The DKIM selector is not discoverable from the domain. Take it from the s= tag of
the DKIM-Signature header of a delivered message.

exit 0 = ran, 2 = could not run.
"""
import argparse
import base64
import binascii
import json
import re
import sys

# RFC 7208 section 4.6.4: at most 10 terms that cause DNS queries are evaluated:
# include, a, mx, ptr, exists and the redirect modifier. Past it a receiver
# returns permerror.
SPF_DNS_TERMS = ("include", "a", "mx", "ptr", "exists", "redirect")
SPF_MECHANISMS = ("all", "include", "a", "mx", "ptr", "ip4", "ip6", "exists")
SPF_LOOKUP_LIMIT = 10
SPF_COUNT_SCOPE = ("lexical count for this record only; include: and redirect= targets are not "
                   "resolved, so nested terms are not counted and the count a receiver reaches "
                   "can be higher")

SCOPE = ("pasted DNS TXT records only. No DNS was queried and no message headers, signatures "
         "or alignment were evaluated.")

QUALIFIER_POLICY = {"-": "fail", "~": "softfail", "+": "pass", "?": "neutral"}


def normalize(line):
    """Strip quoting. `dig +short` prints long records as several quoted strings,
    which a receiver joins without a separator."""
    line = line.strip()
    parts = re.findall(r'"([^"]*)"', line)
    return ("".join(parts) if parts else line).strip()


def find_records(lines, prefix):
    found = []
    for line in lines:
        clean = normalize(line)
        if clean.lower().startswith(prefix):
            found.append(clean)
    return found


def parse_tags(record):
    tags = {}
    for part in record.split(";"):
        if "=" in part:
            name, value = part.split("=", 1)
            tags.setdefault(name.strip().lower(), value.strip())
    return tags


def parse_spf_terms(record):
    """Split an SPF record into (qualifier, name, is_modifier, token) tuples."""
    terms = []
    for token in record.split()[1:]:
        match = re.match(r"^([+\-~?])?([A-Za-z0-9_.-]+?)([:=/].*)?$", token)
        if not match:
            terms.append((None, token.lower(), False, token))
            continue
        qualifier, name, rest = match.group(1), match.group(2).lower(), match.group(3) or ""
        terms.append((qualifier, name, rest.startswith("="), token))
    return terms


def check_spf(record, duplicates=0):
    out = {"record": record, "present": bool(record), "issues": [],
           "dns_querying_terms": None, "lookup_count_scope": None, "all_policy": None}
    if not record:
        out["issues"].append(("critical", "No SPF record supplied. If the DNS lookup returned none, "
                              "receivers cannot verify which servers may send for this domain."))
        return out
    if record.split()[0].lower() != "v=spf1":
        out["issues"].append(("critical", "The record does not begin with v=spf1, so it is not an SPF record."))
        return out

    terms = parse_spf_terms(record)
    all_index = next((i for i, t in enumerate(terms) if t[1] == "all" and not t[2]), None)

    if all_index is not None:
        _, _, _, all_token = terms[all_index]
        qualifier = terms[all_index][0] or "+"
        out["all_policy"] = QUALIFIER_POLICY[qualifier]
        written = "bare 'all', which means '+all'" if terms[all_index][0] is None else "'%s'" % all_token
        if qualifier == "+":
            out["issues"].append(("critical", "%s authorises the entire internet to send as this domain." % written))
        elif qualifier == "?":
            out["issues"].append(("warning", "'?all' is neutral, which provides no protection."))
        elif qualifier == "~":
            out["issues"].append(("info", "'~all' is softfail. Normal while testing, weaker than '-all' once the sending sources are known."))
        after = [t[3] for t in terms[all_index + 1:] if not t[2]]
        if after:
            out["issues"].append(("warning", "Mechanisms after 'all' are never evaluated (RFC 7208 section 5.1): %s."
                                  % ", ".join(after)))
        if any(t[1] == "redirect" and t[2] for t in terms):
            out["issues"].append(("warning", "A redirect= modifier is ignored when the record also has an 'all' mechanism (RFC 7208 section 6.1)."))
    else:
        out["issues"].append(("warning", "No 'all' mechanism, so the record does not say what to do with everything else."))

    counted = 0
    for i, (_, name, is_modifier, token) in enumerate(terms):
        if name not in SPF_DNS_TERMS:
            continue
        if all_index is not None and (i > all_index or name == "redirect"):
            continue
        if name == "redirect" and not is_modifier:
            continue
        counted += 1
    out["dns_querying_terms"] = counted
    out["lookup_count_scope"] = SPF_COUNT_SCOPE
    if counted > SPF_LOOKUP_LIMIT:
        out["issues"].append(("critical",
                              "%d DNS-querying terms in this record, over the limit of %d. When evaluation "
                              "reaches all of them the result is permerror, which gives the receiver no usable "
                              "SPF result; what happens to the mail is the receiver's policy. Nested includes "
                              "are not counted here." % (counted, SPF_LOOKUP_LIMIT)))
    elif counted >= 8:
        out["issues"].append(("warning",
                              "%d DNS-querying terms in this record. The limit is %d, nested includes are "
                              "not counted here, and each new vendor adds at least one."
                              % (counted, SPF_LOOKUP_LIMIT)))

    for qualifier, name, is_modifier, token in terms:
        if not is_modifier and name not in SPF_MECHANISMS:
            out["issues"].append(("warning", "'%s' is not a recognised SPF mechanism." % token))
    if duplicates or record.lower().count("v=spf1") > 1:
        out["issues"].append(("critical", "More than one SPF record. Receivers treat this as permerror."))
    return out


def check_dkim(record):
    out = {"record": record, "present": bool(record), "issues": [], "key_type": None,
           "key_size": "not assessed"}
    if not record:
        out["issues"].append(("warning", "No DKIM record supplied. The selector is not discoverable from the "
                              "domain, so this does not show DKIM is missing. Take the selector from the s= tag "
                              "of the DKIM-Signature header of a delivered message and look that record up."))
        return out
    tags = parse_tags(record)
    if "p" not in tags:
        out["issues"].append(("critical", "No p= public key tag in the record."))
        return out
    key = re.sub(r"\s+", "", tags["p"])
    out["key_type"] = tags.get("k", "rsa").lower()
    if not key:
        out["issues"].append(("critical", "Empty p= value, which means the selector is revoked."))
        return out
    try:
        raw = base64.b64decode(key, validate=True)
    except (binascii.Error, ValueError):
        out["issues"].append(("critical", "The p= value is not valid base64, so the record cannot hold a usable key."))
        return out
    if out["key_type"] == "ed25519":
        if len(raw) != 32:
            out["issues"].append(("critical", "k=ed25519 needs a 32-byte public key (RFC 8463); this one decodes to %d bytes." % len(raw)))
    elif out["key_type"] == "rsa":
        out["issues"].append(("info", "RSA key size is not assessed here. Confirm it with the sending provider or the DKIM tool that generated the key."))
    else:
        out["issues"].append(("warning", "Unrecognised key type k=%s." % out["key_type"]))
    if "y" in [flag.strip().lower() for flag in tags.get("t", "").split(":")]:
        out["issues"].append(("warning", "DKIM is in test mode (t=y), so receivers are told to treat failures as if the message were unsigned."))
    return out


def check_dmarc(record):
    out = {"record": record, "present": bool(record), "issues": [], "policy": None, "pct": 100}
    if not record:
        out["issues"].append(("critical", "No DMARC record supplied. If the DNS lookup returned none, nothing "
                              "tells receivers what to do when SPF and DKIM fail, and nobody is being sent reports."))
        return out
    match = re.search(r"\bp=(none|quarantine|reject)\b", record, re.I)
    if not match:
        out["issues"].append(("critical", "No policy (p=) in the DMARC record."))
    else:
        out["policy"] = match.group(1).lower()
        if out["policy"] == "none":
            out["issues"].append(("warning", "p=none monitors but enforces nothing. Fine as a first step, not a destination."))
    pct = re.search(r"\bpct=(\d+)", record)
    if pct:
        out["pct"] = int(pct.group(1))
        if out["pct"] == 0:
            # pct=0 on p=reject enforces nothing at all, which is p=none wearing
            # a stricter label. It must not read as enforcement.
            out["issues"].append(("warning",
                                  "pct=0 means the policy applies to no mail at all. "
                                  "Whatever p= says, nothing is being enforced."))
        elif out["pct"] < 100:
            out["issues"].append(("info", "Policy applies to %s%% of mail." % out["pct"]))
    if "rua=" not in record.lower():
        out["issues"].append(("warning", "No rua= address, so aggregate reports go nowhere and nobody will notice a problem."))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("records_file", nargs="?", help="file with one DNS TXT record per line")
    ap.add_argument("--spf")
    ap.add_argument("--dkim")
    ap.add_argument("--dmarc")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    lines = []
    if args.records_file:
        try:
            with open(args.records_file, encoding="utf-8") as fh:
                lines = fh.readlines()
        except OSError as exc:
            print("could not read %s: %s" % (args.records_file, exc), file=sys.stderr)
            return 2

    spf_all = [normalize(args.spf)] if args.spf else find_records(lines, "v=spf1")
    spf = spf_all[0] if spf_all else None
    dkim = normalize(args.dkim) if args.dkim else (find_records(lines, "v=dkim1") or [None])[0]
    dmarc = normalize(args.dmarc) if args.dmarc else (find_records(lines, "v=dmarc1") or [None])[0]

    if not any([spf, dkim, dmarc]):
        print("no SPF, DKIM or DMARC record found. Pass them with --spf/--dkim/--dmarc "
              "or in a file, one record per line.", file=sys.stderr)
        return 2

    result = {"scope": SCOPE,
              "message_authentication": "not_evaluated",
              "spf": check_spf(spf, duplicates=max(len(spf_all) - 1, 0)),
              "dkim": check_dkim(dkim),
              "dmarc": check_dmarc(dmarc)}
    all_issues = [(k, sev, msg) for k in ("spf", "dkim", "dmarc") for sev, msg in result[k]["issues"]]
    result["critical_count"] = sum(1 for _, sev, _ in all_issues if sev == "critical")
    result["warning_count"] = sum(1 for _, sev, _ in all_issues if sev == "warning")

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    print("SPF   %s" % ("supplied" if spf else "NOT SUPPLIED"))
    print("DKIM  %s" % ("supplied" if dkim else "NOT SUPPLIED"))
    print("DMARC %s%s" % ("supplied" if dmarc else "NOT SUPPLIED",
                          "" if not result["dmarc"]["policy"] else " (p=%s)" % result["dmarc"]["policy"]))
    if spf and result["spf"]["dns_querying_terms"] is not None:
        print("SPF DNS-querying terms in this record: %d (%s)" % (result["spf"]["dns_querying_terms"], SPF_COUNT_SCOPE))
    print()
    for record_name in ("spf", "dkim", "dmarc"):
        for sev, msg in result[record_name]["issues"]:
            print("%-9s %-6s %s" % (sev.upper(), record_name.upper(), msg))
    print()
    if result["critical_count"]:
        print("Critical problems in the pasted records can make authentication fail. Fix them")
        print("before changing copy or volume, then confirm with a delivered message's headers.")
    else:
        print("No critical problems were found in the pasted records. That does not show that")
        print("mail from this domain passes authentication, and it does not rule authentication")
        print("out as a cause: message authentication was not evaluated.")
    print()
    print("Scope: %s" % SCOPE)
    print("To confirm authentication, read Authentication-Results in a delivered message's")
    print("headers or use a provider or seed test. This cannot measure inbox placement either.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

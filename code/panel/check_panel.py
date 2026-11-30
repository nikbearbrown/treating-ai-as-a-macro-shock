"""Step 3. Check the panel against the SEC's company-facts file.

    python check_panel.py PANEL_DIR COMPANYFACTS_ZIP

The panel is built from the Financial Statement Data Sets. The company-facts
archive is a separate SEC file with the same filings in a different layout:
one JSON per firm, with real start and end dates for every number. This script
rebuilds quarterly values for ten named firms from that file, with its own
code, and compares them with the panel.

What this can show: mistakes in our extract, joins, choice between filings and
year-to-date subtraction. What it cannot show: errors in the filings' own XBRL
tags, since both files come from the same filings, or a wrong choice of tag
for a concept, since both sides use concepts.py. Checking numbers against the
printed statements is a separate job for a person; the report lists ten
firm-quarters with their filing numbers for that.

Writes PANEL_DIR/check-report.txt.
"""
import datetime as dt
import json
import os
import sys
import zipfile

import duckdb

from concepts import FLOW, STOCK

FIRMS = {320193: "Apple", 789019: "Microsoft", 104169: "Walmart", 34088: "Exxon Mobil",
         19617: "JPMorgan Chase", 78003: "Pfizer", 1045810: "Nvidia", 18230: "Caterpillar",
         1108524: "Salesforce", 909832: "Costco"}
CONCEPTS = ["revenue", "sga", "rd", "operating_income", "net_income", "capex",
            "operating_cash_flow", "total_assets", "cash"]
FORMS = {"10-Q", "10-K", "10-Q/A", "10-K/A", "10-QT", "10-KT"}

panel_dir, cf_zip = sys.argv[1], sys.argv[2]
out = []


def say(*a):
    line = " ".join(str(x) for x in a)
    print(line, flush=True)
    out.append(line)


def month(d):
    """Month index of a date rounded to the nearest month end."""
    y, m, day = int(d[:4]), int(d[5:7]), int(d[8:10])
    idx = y * 12 + m - 1
    return idx - 1 if day <= 15 else idx


def rebuild(facts, concept):
    """Quarterly values {month: value} for one concept from company-facts JSON."""
    is_flow = concept in FLOW
    result = {}
    for prio, tag in enumerate((FLOW if is_flow else STOCK)[concept]):
        rows = facts.get("us-gaap", {}).get(tag, {}).get("units", {}).get("USD", [])
        best = {}  # (month, span) -> (filed, accn, value)
        for r in rows:
            if r.get("form") not in FORMS:
                continue
            m = month(r["end"])
            if is_flow:
                if "start" not in r:
                    continue
                days = (dt.date.fromisoformat(r["end"]) - dt.date.fromisoformat(r["start"])).days
                span = round(days / 91.3)
                if span < 1 or span > 4:
                    continue
            else:
                span = 0
            key = (m, span)
            cand = (r["filed"].replace("-", ""), r["accn"], r["val"])
            if key not in best or cand[:2] > best[key][:2]:
                best[key] = cand
        tagq = {}
        for (m, span), (_, _, v) in best.items():
            if span <= 1:
                tagq.setdefault(m, (span, v))
        for (m, span), (_, _, v) in sorted(best.items(), key=lambda kv: kv[0][1]):
            if span >= 2 and m not in tagq and (m - 3, span - 1) in best:
                tagq[m] = (span, v - best[(m - 3, span - 1)][2])
        for m, (_, v) in tagq.items():
            if m not in result:
                result[m] = v
    return result


con = duckdb.connect()
panel = con.execute(f"""
    SELECT cik, year(period_end)*12 + month(period_end) - 1 AS m, period_end, form, adsh,
           {", ".join(CONCEPTS)}
    FROM read_parquet('{panel_dir}/panel.parquet') WHERE cik IN ({",".join(map(str, FIRMS))})
""").fetchall()

z = zipfile.ZipFile(cf_zip)
total = {"match": 0, "differ": 0, "panel only": 0, "facts only": 0, "both empty": 0}
differ_rows, samples = [], []
say("Panel check against SEC company facts,", dt.date.today().isoformat())
say("")
say(f"{'firm':16} {'quarters':>8} {'match':>7} {'differ':>7} {'panel only':>11} {'facts only':>11}")
for cik, name in FIRMS.items():
    facts = json.loads(z.read(f"CIK{cik:010d}.json"))["facts"]
    rebuilt = {c: rebuild(facts, c) for c in CONCEPTS}
    rows = [r for r in panel if r[0] == cik]
    tally = dict.fromkeys(total, 0)
    for r in rows:
        m = r[1]
        for i, c in enumerate(CONCEPTS):
            pv, fv = r[5 + i], rebuilt[c].get(m)
            if pv is None and fv is None:
                k = "both empty"
            elif pv is None:
                k = "facts only"
            elif fv is None:
                k = "panel only"
            elif abs(pv - fv) <= 0.5:
                k = "match"
            else:
                k = "differ"
                differ_rows.append((name, r[2], c, pv, fv))
            tally[k] += 1
    for k in total:
        total[k] += tally[k]
    say(f"{name:16} {len(rows):8d} {tally['match']:7d} {tally['differ']:7d} {tally['panel only']:11d} {tally['facts only']:11d}")
    mid = [r for r in rows if str(r[2]) >= "2019-01-01" and r[5] is not None]
    if mid:
        samples.append((name, mid[len(mid) // 2]))
say("")
say("Totals over", len(CONCEPTS), "line items:", total)
say("Line items compared:", ", ".join(CONCEPTS))
say("")
say("Values that differ (firm, period end, line item, panel, company facts):")
for d in differ_rows[:60]:
    say("  ", *d)
if len(differ_rows) > 60:
    say("   ... and", len(differ_rows) - 60, "more")
if not differ_rows:
    say("   none")
say("")
say("Ten firm-quarters for a person to check against the filed statement")
say("(firm, period end, form, filing number, revenue, operating income, total assets):")
for name, r in samples:
    say("  ", name, r[2], r[3], r[4], r[5], r[8], r[12])

with open(os.path.join(panel_dir, "check-report.txt"), "w") as f:
    f.write("\n".join(out) + "\n")

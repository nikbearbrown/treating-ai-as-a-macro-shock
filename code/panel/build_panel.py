"""Step 2. Build the firm-quarter panel from the extracted filings and numbers.

    python build_panel.py EXTRACT_DIR OUT_DIR

Writes to OUT_DIR:
    facts.parquet          one value per firm, tag, period end and span, after
                           choosing between filings that report the same fact
    quarterly.parquet      one row per firm, concept and period: the quarterly
                           value and how it was obtained
    panel.parquet          one row per firm and fiscal quarter, one column per concept
    build-summary.txt      counts printed during the build

The rules, in order:

1. Dates. The SEC data rounds every period end to the nearest month end. A
   period is identified by that month.

1b. Two sources. Numbers come from the Financial Statement Data Sets. That
   data leaves out the statements of some filings (for example an annual
   report that includes them by reference to an exhibit), so numbers the
   statement data lacks for a filing are filled in from the SEC company-facts
   archive (extract_companyfacts.py).

2. One value per fact, as originally reported. The same fact (firm, tag,
   period end, span) is reported in several filings: first in the report for
   its own period, later as a comparison figure, sometimes restated. The panel
   uses the value from the report for the fact's own period (`value_own`; if
   that report was amended, the amendment's value). When no such report holds
   the fact, it falls back to the most recently filed value (`value`).
   facts.parquet keeps both, plus the first-filed value and a count of the
   distinct values reported.

   Why not the latest value: a fourth quarter is a full-year figure minus a
   nine-month figure. After a spin-off or other restatement the full year is
   restated in later reports and the nine months often is not, so the latest
   values describe two different companies and the difference is wrong.
   Values from the reports for their own periods belong together.

3. Quarterly flows. Income-statement and cash-flow items are reported for
   spans of 1, 2, 3 or 4 quarters. The quarterly value for the period ending
   in month m is, in this order of preference:
     direct   the 1-quarter value ending m
     ytd2     the 2-quarter value ending m minus the 1-quarter value ending m-3
     ytd3     the 3-quarter value ending m minus the 2-quarter value ending m-3
     ytd4     the 4-quarter value ending m minus the 3-quarter value ending m-3
   ytd4 is how the fourth quarter is obtained, because firms do not file one.
   Both values in a subtraction must carry the same tag. Both are taken as
   originally reported when both exist that way (pairing 'own'); otherwise
   both are the latest values (pairing 'latest'). A restatement between the
   third-quarter report and the annual report still breaks the subtraction,
   and nothing here can repair that. The panel column n_computed counts the
   flow items in a row that come from a subtraction.

4. Concepts. For each firm and period, a concept takes the first tag in its
   list (concepts.py) that has a value.

5. Rows. A firm has a row for each period for which it filed a 10-Q or 10-K
   (or an amendment or transition report). Comparison figures for periods
   before a firm's first filing in this data are in quarterly.parquet but get
   no panel row.

6. Total debt is debt_combined when the firm reports it. Otherwise it is
   long-term debt plus short-term borrowings and commercial paper, where
   long-term debt is the total-including-current-portion tag if present, else
   non-current plus current portions. It is null when no long-term debt tag
   and no short-term tag is present. Firms tag debt in many ways; treat this
   column as approximate and use the component columns to rebuild it.

7. Combined SG&A. Only about a third of rows report SG&A as one tagged
   figure. sga_combined fills it in, and sga_method says how:
     reported   the firm's own SellingGeneralAndAdministrativeExpense
     parts      general and administrative expense plus selling expense, where
                selling expense is SellingAndMarketingExpense if present, else
                SellingExpense plus MarketingExpense (either may be missing)
     ga_only    general and administrative expense alone, for firms that tag
                no selling line
   Nothing is filled in for a firm that tags a selling line and no general
   and administrative line. ga_only is the largest group and the weakest: it
   is right for a firm with no selling costs and too low for a firm that
   puts them under a tag this build does not read. Filter on sga_method to
   leave it out.
"""
import os
import sys

import duckdb

from concepts import FLOW, STOCK

extract_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
con = duckdb.connect()
con.execute("SET threads TO %d" % int(os.environ.get("SLURM_CPUS_PER_TASK", "4")))
con.execute("SET preserve_insertion_order = false")
summary = []


def say(label, sql):
    v = con.execute(sql).fetchall()
    line = f"{label}: {v[0][0] if len(v) == 1 and len(v[0]) == 1 else v}"
    print(line, flush=True)
    summary.append(line)


def month_index(col):
    """Months since year 0 for a yyyymmdd string."""
    return f"(CAST(substr({col},1,4) AS INTEGER)*12 + CAST(substr({col},5,2) AS INTEGER) - 1)"


# ---- filings -------------------------------------------------------------
con.execute(f"""
CREATE TABLE sub AS
SELECT adsh, CAST(cik AS BIGINT) AS cik, name, sic, countryba, stprba, countryinc, stprinc,
       fye, form, period, fy, fp, filed, {month_index('period')} AS m
FROM read_parquet('{extract_dir}/sub/*.parquet')
WHERE length(period) = 8
""")
say("filings (10-Q, 10-K, amendments, transition reports)", "SELECT count(*) FROM sub")
say("firms with a filing", "SELECT count(DISTINCT cik) FROM sub")

# ---- one value per fact --------------------------------------------------
con.execute(f"""
CREATE TABLE facts AS
WITH fsds AS (
  SELECT s.cik, n.tag, {month_index('n.ddate')} AS m, n.qtrs, n.value, s.filed, n.adsh, s.m AS report_m,
         'statement data' AS source
  FROM read_parquet('{extract_dir}/num/*.parquet') n JOIN sub s USING (adsh)
  WHERE length(n.ddate) = 8 AND n.qtrs BETWEEN 0 AND 4
),
-- Company facts fill gaps only: a number the statement data does not have
-- for the same filing, tag, period end and span.
gaps AS (
  SELECT s.cik, c.tag, c.m, c.qtrs, c.value, s.filed, c.adsh, s.m AS report_m, 'company facts' AS source
  FROM read_parquet('{extract_dir}/companyfacts.parquet') c JOIN sub s USING (adsh)
  ANTI JOIN fsds f ON f.adsh = c.adsh AND f.tag = c.tag AND f.m = c.m AND f.qtrs = c.qtrs
),
raw AS (SELECT * FROM fsds UNION ALL SELECT * FROM gaps)
SELECT cik, tag, m, qtrs,
       arg_max(value, (filed, adsh))  AS value,
       arg_max(value, (filed, adsh)) FILTER (WHERE report_m = m) AS value_own,
       arg_max(source, (filed, adsh)) FILTER (WHERE report_m = m) AS source_own,
       count(*) FILTER (WHERE source = 'company facts') AS n_from_company_facts,
       arg_min(value, (filed, adsh))  AS value_first,
       max(filed)                     AS filed_last,
       min(filed)                     AS filed_first,
       count(DISTINCT value)          AS n_values,
       count(*)                       AS n_reports
FROM raw GROUP BY cik, tag, m, qtrs
""")
say("numbers kept after extract", f"SELECT count(*) FROM read_parquet('{extract_dir}/num/*.parquet')")
say("distinct facts", "SELECT count(*) FROM facts")
say("facts reported with more than one value (restated)", "SELECT count(*) FROM facts WHERE n_values > 1")
say("distinct facts found only in company facts", "SELECT count(*) FROM facts WHERE n_from_company_facts = n_reports")
say("own-period values that come from company facts", "SELECT count(*) FROM facts WHERE source_own = 'company facts'")
say("facts with a value from the report for their own period", "SELECT count(*) FROM facts WHERE value_own IS NOT NULL")
say("of those, facts where the latest value differs", "SELECT count(*) FROM facts WHERE value_own IS NOT NULL AND value_own <> value")
con.execute(f"COPY facts TO '{out_dir}/facts.parquet' (FORMAT parquet, COMPRESSION zstd)")

# ---- concept map ---------------------------------------------------------
rows = []
for kind, table in (("flow", FLOW), ("stock", STOCK)):
    for concept, tags in table.items():
        for prio, tag in enumerate(tags):
            rows.append((concept, kind, tag, prio))
con.execute("CREATE TABLE cmap (concept VARCHAR, kind VARCHAR, tag VARCHAR, prio INTEGER)")
con.executemany("INSERT INTO cmap VALUES (?,?,?,?)", rows)

# ---- quarterly values, by tag -------------------------------------------
con.execute("""
CREATE TABLE tagq AS
WITH f AS (SELECT cik, tag, m, qtrs, value, value_own FROM facts JOIN cmap USING (tag) WHERE kind = 'flow' AND qtrs >= 1),
cand AS (
  SELECT cik, tag, m, coalesce(value_own, value) AS value, 'direct' AS method,
         CASE WHEN value_own IS NOT NULL THEN 'own' ELSE 'latest' END AS pairing, 1 AS pref
  FROM f WHERE qtrs = 1
  UNION ALL
  SELECT a.cik, a.tag, a.m,
         CASE WHEN a.value_own IS NOT NULL AND b.value_own IS NOT NULL THEN a.value_own - b.value_own
              ELSE a.value - b.value END,
         'ytd' || a.qtrs,
         CASE WHEN a.value_own IS NOT NULL AND b.value_own IS NOT NULL THEN 'own' ELSE 'latest' END,
         a.qtrs
  FROM f a JOIN f b ON a.cik = b.cik AND a.tag = b.tag AND b.m = a.m - 3 AND b.qtrs = a.qtrs - 1
  WHERE a.qtrs >= 2
)
SELECT cik, tag, m, arg_min(value, pref) AS value, arg_min(method, pref) AS method, arg_min(pairing, pref) AS pairing
FROM cand GROUP BY cik, tag, m
UNION ALL
SELECT cik, tag, m, coalesce(value_own, value), 'balance', CASE WHEN value_own IS NOT NULL THEN 'own' ELSE 'latest' END
FROM facts JOIN cmap USING (tag) WHERE kind = 'stock' AND qtrs = 0
""")

# ---- concepts: first tag with a value -----------------------------------
con.execute("""
CREATE TABLE quarterly AS
SELECT t.cik, c.concept, t.m,
       arg_min(t.value, c.prio)  AS value,
       arg_min(t.tag, c.prio)    AS tag,
       arg_min(t.method, c.prio) AS method,
       arg_min(t.pairing, c.prio) AS pairing
FROM tagq t JOIN cmap c USING (tag)
GROUP BY t.cik, c.concept, t.m
""")
con.execute(f"COPY quarterly TO '{out_dir}/quarterly.parquet' (FORMAT parquet, COMPRESSION zstd)")
say("firm-concept-period values", "SELECT count(*) FROM quarterly")
say("flow values by method", "SELECT method, count(*) FROM quarterly WHERE method <> 'balance' GROUP BY 1 ORDER BY 1")
say("values by method and pairing", "SELECT method, pairing, count(*) FROM quarterly GROUP BY 1, 2 ORDER BY 1, 2")
say("share negative, by line item and method (revenue, sga, general_admin, sales_marketing)", """
    SELECT concept, method, count(*), round(100.0 * avg((value < 0)::INT), 2) FROM quarterly
    WHERE concept IN ('revenue', 'sga', 'general_admin', 'sales_marketing') GROUP BY 1, 2 ORDER BY 1, 2""")
say("share negative among computed fourth quarters, by pairing", """
    SELECT concept, pairing, count(*), round(100.0 * avg((value < 0)::INT), 2) FROM quarterly
    WHERE concept IN ('revenue', 'sga') AND method = 'ytd4' GROUP BY 1, 2 ORDER BY 1, 2""")
say("computed fourth-quarter revenue: share negative, by absolute size of the value", """
    SELECT CASE WHEN abs(value) < 2.5e5 THEN 'a under 0.25m' WHEN abs(value) < 2.5e6 THEN 'b 0.25-2.5m'
                WHEN abs(value) < 2.5e7 THEN 'c 2.5-25m' ELSE 'd over 25m' END, count(*),
           round(100.0 * avg((value < 0)::INT), 2)
    FROM quarterly WHERE concept = 'revenue' AND method = 'ytd4' GROUP BY 1 ORDER BY 1""")

# ---- rows: one per firm and filed period ---------------------------------
# For each firm and period, describe it from the original report when there
# is one, else from the earliest amendment.
con.execute("""
CREATE TABLE periods AS
SELECT cik, m,
       arg_min(form,   (CASE WHEN form IN ('10-Q','10-K','10-QT','10-KT') THEN 0 ELSE 1 END, filed, adsh)) AS form,
       arg_min(adsh,   (CASE WHEN form IN ('10-Q','10-K','10-QT','10-KT') THEN 0 ELSE 1 END, filed, adsh)) AS adsh,
       arg_min(fy,     (CASE WHEN form IN ('10-Q','10-K','10-QT','10-KT') THEN 0 ELSE 1 END, filed, adsh)) AS fy,
       arg_min(fp,     (CASE WHEN form IN ('10-Q','10-K','10-QT','10-KT') THEN 0 ELSE 1 END, filed, adsh)) AS fp,
       arg_min(fye,    (CASE WHEN form IN ('10-Q','10-K','10-QT','10-KT') THEN 0 ELSE 1 END, filed, adsh)) AS fye,
       min(filed) AS filed_first,
       arg_max(name, (filed, adsh)) AS name,
       arg_max(sic, (filed, adsh)) AS sic,
       arg_max(countryba, (filed, adsh)) AS countryba,
       arg_max(stprba, (filed, adsh)) AS stprba,
       arg_max(countryinc, (filed, adsh)) AS countryinc,
       count(*) AS n_filings
FROM sub GROUP BY cik, m
""")

concepts = list(FLOW) + list(STOCK)
pivot_cols = ",\n".join(f"max(value) FILTER (WHERE concept = '{c}') AS {c}" for c in concepts)
con.execute(f"""CREATE TABLE wide AS SELECT cik, m, {pivot_cols},
    count(*) FILTER (WHERE method LIKE 'ytd%') AS n_computed
    FROM quarterly GROUP BY cik, m""")

con.execute(f"""
CREATE TABLE panel AS
SELECT p.cik, p.name, p.sic, p.countryba, p.stprba, p.countryinc,
       last_day(make_date(CAST(p.m // 12 AS INTEGER), CAST(p.m % 12 + 1 AS INTEGER), 1)) AS period_end,
       CAST(p.m // 12 AS INTEGER) AS cal_year,
       CAST((p.m % 12) // 3 + 1 AS INTEGER) AS cal_quarter,
       p.form, p.fy, p.fp, p.fye,
       strptime(p.filed_first, '%Y%m%d')::DATE AS filed_first,
       p.adsh, p.n_filings,
       {", ".join("w." + c for c in concepts)},
       CASE WHEN w.debt_combined IS NOT NULL THEN w.debt_combined
            WHEN coalesce(w.long_term_debt_total, w.long_term_debt_noncurrent, w.long_term_debt_current,
                          w.short_term_borrowings, w.commercial_paper) IS NULL THEN NULL
            ELSE coalesce(w.long_term_debt_total,
                          coalesce(w.long_term_debt_noncurrent, 0) + coalesce(w.long_term_debt_current, 0))
                 + coalesce(w.short_term_borrowings, 0) + coalesce(w.commercial_paper, 0)
       END AS total_debt,
       CASE WHEN w.sga IS NOT NULL THEN w.sga
            WHEN w.general_admin IS NULL THEN NULL
            ELSE w.general_admin + coalesce(w.sales_marketing,
                                            coalesce(w.selling, 0) + coalesce(w.marketing, 0))
       END AS sga_combined,
       CASE WHEN w.sga IS NOT NULL THEN 'reported'
            WHEN w.general_admin IS NULL THEN NULL
            WHEN coalesce(w.sales_marketing, w.selling, w.marketing) IS NOT NULL THEN 'parts'
            ELSE 'ga_only'
       END AS sga_method,
       coalesce(w.n_computed, 0) AS n_computed
FROM periods p LEFT JOIN wide w USING (cik, m)
ORDER BY cik, period_end
""")
con.execute(f"COPY panel TO '{out_dir}/panel.parquet' (FORMAT parquet, COMPRESSION zstd)")

say("panel rows (firm-quarters)", "SELECT count(*) FROM panel")
say("panel firms", "SELECT count(DISTINCT cik) FROM panel")
say("first and last period end", "SELECT min(period_end), max(period_end) FROM panel")
say("rows with a US business address", "SELECT count(*) FROM panel WHERE countryba = 'US'")
say("rows by form", "SELECT form, count(*) FROM panel GROUP BY 1 ORDER BY 2 DESC")
for c in concepts + ["total_debt", "sga_combined"]:
    say(f"share of rows with {c}", f"SELECT round(avg(CASE WHEN {c} IS NOT NULL THEN 1.0 ELSE 0 END), 3) FROM panel")
# ---- combined SG&A: coverage and tests -----------------------------------
PARTS = "(general_admin + coalesce(sales_marketing, coalesce(selling, 0) + coalesce(marketing, 0)))"
HAS_SELLING = "coalesce(sales_marketing, selling, marketing) IS NOT NULL"
say("sga_combined rows by method", "SELECT sga_method, count(*) FROM panel GROUP BY 1 ORDER BY 2 DESC")
say("sga_combined rows by method, rows with revenue only",
    "SELECT sga_method, count(*) FROM panel WHERE revenue IS NOT NULL GROUP BY 1 ORDER BY 2 DESC")
say("share of rows with sga_combined, by calendar year (all methods | without ga_only)", """
    SELECT cal_year, round(avg((sga_combined IS NOT NULL)::INT), 3),
           round(avg((sga_method IN ('reported','parts'))::INT), 3)
    FROM panel WHERE cal_year >= 2010 GROUP BY 1 ORDER BY 1""")
# Test of 'parts': rows where the firm reports SG&A and also both parts.
say("test of parts: rows with reported SG&A, G&A and a selling line", f"""
    SELECT count(*) FROM panel WHERE sga IS NOT NULL AND general_admin IS NOT NULL AND {HAS_SELLING} AND sga <> 0""")
say("test of parts: share of those rows where parts sum to within 1% of reported SG&A", f"""
    SELECT round(avg((abs({PARTS} - sga) <= 0.01 * abs(sga))::INT), 3)
    FROM panel WHERE sga IS NOT NULL AND general_admin IS NOT NULL AND {HAS_SELLING} AND sga <> 0""")
say("test of parts: quartiles of parts / reported SG&A", f"""
    SELECT quantile_cont({PARTS} / sga, [0.1, 0.25, 0.5, 0.75, 0.9])
    FROM panel WHERE sga IS NOT NULL AND general_admin IS NOT NULL AND {HAS_SELLING} AND sga <> 0""")
# Test of 'ga_only': rows where the firm reports SG&A and G&A but no selling line.
say("test of ga_only: rows with reported SG&A and G&A, no selling line", f"""
    SELECT count(*) FROM panel WHERE sga IS NOT NULL AND general_admin IS NOT NULL AND NOT ({HAS_SELLING}) AND sga <> 0""")
say("test of ga_only: quantiles (10, 25, 50, 75, 90) of G&A / reported SG&A", f"""
    SELECT quantile_cont(general_admin / sga, [0.1, 0.25, 0.5, 0.75, 0.9])
    FROM panel WHERE sga IS NOT NULL AND general_admin IS NOT NULL AND NOT ({HAS_SELLING}) AND sga <> 0""")
say("firms with sga_combined in at least one row", "SELECT count(DISTINCT cik) FROM panel WHERE sga_combined IS NOT NULL")
say("of those, firms whose method changes over time", """
    SELECT count(*) FROM (SELECT cik FROM panel WHERE sga_method IS NOT NULL GROUP BY cik HAVING count(DISTINCT sga_method) > 1)""")
say("rows with negative sga_combined", "SELECT count(*) FROM panel WHERE sga_combined < 0")
say("ga_only rows by first SIC digit", """
    SELECT substr(sic, 1, 1), count(*) FROM panel WHERE sga_method = 'ga_only' GROUP BY 1 ORDER BY 2 DESC""")
say("ga_only rows: share with R&D, share with revenue", """
    SELECT round(avg((rd IS NOT NULL)::INT), 3), round(avg((revenue IS NOT NULL)::INT), 3)
    FROM panel WHERE sga_method = 'ga_only'""")

say("rows per calendar year", "SELECT cal_year, count(*) FROM panel GROUP BY 1 ORDER BY 1")

with open(os.path.join(out_dir, "build-summary.txt"), "w") as f:
    f.write("\n".join(summary) + "\n")

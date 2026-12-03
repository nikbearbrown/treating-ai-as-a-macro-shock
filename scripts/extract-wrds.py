"""Export WRDS inputs for the macro-shock study without displaying licensed rows.

Run under your own authorized WRDS Cloud account. This file contains no data.
The default is a 2005 pilot. Full extraction requires --full.
"""
import argparse
import csv
import gzip
import hashlib
import json
import os
import re
import tempfile
from datetime import date, datetime, timezone
from pathlib import Path

SPECS = {
    "crsp-daily": (
        ("dsf_v2", "wrds_dsfv2_query", "stkdlysecuritydata"),
        ("crsp", "crsp_a_stock", "crspa"),
        "dlycaldt", ("permno", "permco", "dlycaldt", "dlyret", "dlyprc"),
        ("dlycap", "dlyvol", "ticker", "primaryexch", "conditionaltype",
         "tradingstatusflg", "securitytype", "securitysubtype", "sharetype",
         "usincflg", "issuertype", "dlydelflg", "securityenddt"), 2000,
    ),
    "compustat-quarterly": (
        ("fundq",), ("comp_na_daily_all", "comp"),
        "datadate", ("gvkey", "datadate", "fyearq", "fqtr", "indfmt", "datafmt",
                    "popsrc", "consol", "revtq", "atq"),
        ("tic", "rdq", "curcdq", "cogsq", "xsgaq", "xrdq", "oiadpq",
         "oibdpq", "cheq", "dlcq", "dlttq", "capxy", "oancfy", "dvy",
         "prstkcy", "xinty"), 1990,
    ),
    "compustat-annual": (
        ("funda",), ("comp_na_daily_all", "comp"),
        "datadate", ("gvkey", "datadate", "fyear", "indfmt", "datafmt",
                    "popsrc", "consol"),
        ("tic", "curcd", "emp", "revt", "xsga", "xrd", "capx", "oancf",
         "at", "che", "dlc", "dltt", "xint"), 1990,
    ),
    "ccm-links": (
        ("ccmxpf_lnkhist",), ("crsp", "crsp_a_ccm"), None,
        ("gvkey", "lpermno", "lpermco", "linkdt", "linkenddt", "linktype", "linkprim"),
        (), None,
    ),
}
END = date(2026, 10, 1)  # exclusive; align to the SEC panel cutoff
IDENT = re.compile(r"^[a-z_][a-z_0-9]*$")


def quote(name):
    if not IDENT.fullmatch(name):
        raise ValueError("Unexpected SQL identifier")
    return '"' + name + '"'


def resolve(db, tables, schemas, required, optional):
    meta = db.raw_sql(
        """SELECT table_schema, table_name, column_name
           FROM information_schema.columns
           WHERE table_name IN %(tables)s AND table_schema IN %(schemas)s""",
        params={"tables": tuple(tables), "schemas": tuple(schemas)},
    )
    catalog = {}
    for schema, table, column in meta.itertuples(index=False, name=None):
        catalog.setdefault((schema, table), set()).add(column)
    diagnostics = []
    for table in tables:
        for schema in schemas:
            present = catalog.get((schema, table))
            if not present:
                continue
            missing = sorted(set(required) - present)
            if not missing:
                rel = quote(schema) + "." + quote(table)
                cols = tuple(required) + tuple(x for x in optional if x in present)
                return rel, cols, tuple(x for x in optional if x not in present)
            diagnostics.append(f"{schema}.{table} lacks {', '.join(missing)}")
    if not diagnostics:
        diagnostics.append("none of the candidate tables are visible in the expected schemas")
    raise RuntimeError(
        f"Could not resolve {', '.join(tables)} in {', '.join(schemas)}: "
        + "; ".join(diagnostics)
    )


def write_part(db, folder, name, sql, params, cols):
    temp = folder / (name + ".csv.gz.partial")
    dest = folder / (name + ".csv.gz")
    n = 0
    with gzip.open(temp, "xt", encoding="utf-8", newline="") as out:
        csv.writer(out, lineterminator="\n").writerow(cols)
        for part in db.raw_sql(sql, params=params, chunksize=100_000,
                               return_iter=True, coerce_float=False):
            if tuple(part.columns) != tuple(cols):
                raise RuntimeError("Query result columns do not match the export spec")
            part.to_csv(out, index=False, header=False, lineterminator="\n")
            n += len(part)
    if n == 0:
        raise RuntimeError(f"No rows for {name}; partial output retained privately")
    temp.rename(dest)
    with dest.open("rb") as data:
        checksum = hashlib.file_digest(data, "sha256").hexdigest()
    return {"file": dest.name, "rows": n, "sha256": checksum,
            "bytes": dest.stat().st_size}


def run(db, *, full=False, products=("crsp-daily", "compustat-quarterly", "ccm-links")):
    os.umask(0o077)
    folder = Path(tempfile.mkdtemp(prefix="macro-shock-wrds-", dir=Path.home()))
    manifest = {"utc": datetime.now(timezone.utc).isoformat(),
                "mode": "full" if full else "pilot", "parts": []}
    pending = folder / "manifest-incomplete.json"
    print(f"Private WRDS output: {folder}", flush=True)
    for product in products:
        tbl, schemas, dt, req, opt, first = SPECS[product]
        rel, cols, omitted = resolve(db, tbl, schemas, req, opt)
        print(f"{product}: using {rel}", flush=True)
        base = f"SELECT {', '.join(map(quote, cols))} FROM {rel}"
        where = []  # no equity survivorship filter and no automatic link selection
        if product.startswith("compustat-"):
            where.append("indfmt='INDL' AND datafmt='STD' AND popsrc='D' AND consol='C'")
        if dt is None:
            # A small date-effective link test for Microsoft's March 2005 record.
            if not full:
                where.append("lpermno=10107 AND (linkdt IS NULL OR linkdt <= DATE '2005-03-31') "
                             "AND (linkenddt IS NULL OR linkenddt >= DATE '2005-03-31')")
            bounds = [(None, None)]
        elif not full:
            if product == "crsp-daily":
                where.append("permno=10107")
                bounds = [(date(2005, 3, 21), date(2005, 3, 29))]
            else:
                where.append("gvkey='012141'")
                bounds = [(date(2005, 1, 1), date(2006, 1, 1) if product.endswith("annual")
                           else date(2005, 4, 1))]
        else:
            bounds = [(date(y, 1, 1), min(END, date(y + 1, 1, 1)))
                      for y in range(first, END.year + 1)]
        for start, end in bounds:
            parts = list(where)
            params = {}
            if dt:
                parts.append(f"{quote(dt)} >= %(start)s AND {quote(dt)} < %(end)s")
                params.update(start=start, end=end)
            sql = base + (" WHERE " + " AND ".join(f"({w})" for w in parts) if parts else "")
            name = product + (f"-{start.year}" if start else "")
            record = write_part(db, folder, name, sql, params, cols)
            record.update(source=rel, columns=cols, missing_optional_columns=omitted,
                          sql=sql, start=str(start) if start else None,
                          end_exclusive=str(end) if end else None)
            manifest["parts"].append(record)
            pending.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
            print(f"{name}: {record['rows']:,} rows", flush=True)
    pending.rename(folder / "manifest.json")
    print("Extraction complete. Keep raw files private.", flush=True)
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--product", action="append", choices=SPECS,
                        help="Repeat to select products. Run one at a time if storage is limited.")
    args = parser.parse_args()
    import wrds
    with wrds.Connection() as db:
        run(db, full=args.full, **({"products": tuple(args.product)} if args.product else {}))

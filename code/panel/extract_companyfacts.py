"""Step 1b. Pull the same tagged numbers out of the SEC company-facts archive.

    python extract_companyfacts.py COMPANYFACTS_ZIP OUT_DIR

Why a second source: the Financial Statement Data Sets leave out the financial
statements of some filings. For example, when an annual report includes its
statements by reference to an exhibit, only the cover-page numbers are there.
The company-facts archive has those numbers. build_panel.py uses this file
only to fill gaps: a number is taken from here when the statement data has no
value for the same filing, tag, period end and span.

Company facts carry real start and end dates. To match the statement data,
the end date is rounded to the nearest month end and the span is rounded to a
whole number of quarters (0 for a balance at a date).

Writes OUT_DIR/companyfacts.parquet: cik, adsh, tag, m (month index of the
period end), qtrs, value, filed, form.
"""
import datetime as dt
import json
import os
import sys
import zipfile

import pyarrow as pa
import pyarrow.parquet as pq

from concepts import ALL_TAGS, FORMS

cf_zip, out_dir = sys.argv[1], sys.argv[2]
FORMS = set(FORMS)
SCHEMA = pa.schema([("cik", pa.int64()), ("adsh", pa.string()), ("tag", pa.string()), ("m", pa.int32()),
                    ("qtrs", pa.int32()), ("value", pa.float64()), ("filed", pa.string()), ("form", pa.string())])


def month(d):
    y, mo, day = int(d[:4]), int(d[5:7]), int(d[8:10])
    idx = y * 12 + mo - 1
    return idx - 1 if day <= 15 else idx


os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "companyfacts.parquet")
z = zipfile.ZipFile(cf_zip)
cols = {f.name: [] for f in SCHEMA}
n_files = n_rows = 0
with pq.ParquetWriter(out + ".part", SCHEMA, compression="zstd") as writer:
    def flush():
        global cols
        if cols["cik"]:
            writer.write_table(pa.table(cols, schema=SCHEMA))
            cols = {f.name: [] for f in SCHEMA}

    for name in z.namelist():
        if not name.startswith("CIK"):
            continue
        n_files += 1
        try:
            doc = json.loads(z.read(name))
        except ValueError:
            continue
        gaap = doc.get("facts", {}).get("us-gaap", {})
        cik = int(doc.get("cik", name[3:13]))
        for tag in ALL_TAGS:
            for r in gaap.get(tag, {}).get("units", {}).get("USD", []):
                if r.get("form") not in FORMS or r.get("val") is None:
                    continue
                if "start" in r:
                    days = (dt.date.fromisoformat(r["end"]) - dt.date.fromisoformat(r["start"])).days
                    qtrs = round(days / 91.3125)
                    if qtrs < 1 or qtrs > 4:
                        continue
                else:
                    qtrs = 0
                cols["cik"].append(cik); cols["adsh"].append(r["accn"]); cols["tag"].append(tag)
                cols["m"].append(month(r["end"])); cols["qtrs"].append(qtrs); cols["value"].append(float(r["val"]))
                cols["filed"].append(r["filed"].replace("-", "")); cols["form"].append(r["form"])
                n_rows += 1
        if len(cols["cik"]) > 2_000_000:
            flush()
        if n_files % 5000 == 0:
            print(n_files, "firms read,", n_rows, "numbers kept", flush=True)
    flush()
os.replace(out + ".part", out)
print("company facts:", n_files, "firms read,", n_rows, "numbers kept")

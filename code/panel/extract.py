"""Step 1. Pull the filings and tagged numbers the panel needs out of the SEC
Financial Statement Data Sets, one quarterly archive at a time.

    python extract.py RAW_DIR OUT_DIR [2009q1 2009q2 ...]

RAW_DIR holds the SEC archives (2009q1.zip ...). For each archive this writes
    OUT_DIR/sub/<quarter>.parquet   one row per 10-Q or 10-K filing
    OUT_DIR/num/<quarter>.parquet   one row per number kept

A number is kept when all of these hold:
  - its filing is a form in concepts.FORMS;
  - its tag is in concepts.ALL_TAGS and comes from a us-gaap taxonomy;
  - it is in US dollars;
  - it has no segment and no co-registrant, so it is the consolidated figure.
Nothing is changed. Archives already extracted are skipped.
"""
import io
import os
import sys
import zipfile

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as pv
import pyarrow.parquet as pq

from concepts import ALL_TAGS, FORMS

SUB_COLS = ["adsh", "cik", "name", "sic", "countryba", "stprba", "countryinc", "stprinc",
            "fye", "form", "period", "fy", "fp", "filed", "prevrpt"]
NUM_COLS = ["adsh", "tag", "version", "ddate", "qtrs", "uom", "segments", "coreg", "value"]


SKIPPED = []


def skip_bad_row(row):
    """A few rows have a tab inside the segments text, so they split into too
    many columns. Every such row is a segment-level number, which the panel
    drops anyway. Count them and move on."""
    SKIPPED.append(row.actual_columns)
    return "skip"


def read_options(cols):
    parse = pv.ParseOptions(delimiter="\t", quote_char=False, newlines_in_values=False,
                            invalid_row_handler=skip_bad_row)
    conv = pv.ConvertOptions(include_columns=cols, column_types={c: pa.string() for c in cols},
                             strings_can_be_null=False)
    return parse, conv


def extract(zip_path, out_dir, quarter):
    sub_out = os.path.join(out_dir, "sub", quarter + ".parquet")
    num_out = os.path.join(out_dir, "num", quarter + ".parquet")
    if os.path.exists(sub_out) and os.path.exists(num_out):
        print(quarter, "already done")
        return
    z = zipfile.ZipFile(zip_path)
    SKIPPED.clear()

    parse, conv = read_options(SUB_COLS)
    sub = pv.read_csv(io.BytesIO(z.read("sub.txt")), parse_options=parse, convert_options=conv,
                      read_options=pv.ReadOptions(encoding="latin1"))
    n_filings = sub.num_rows
    sub = sub.filter(pc.is_in(sub["form"], value_set=pa.array(FORMS)))
    keep_adsh = pa.array(sub["adsh"].to_pylist())

    has_segments = b"segments" in z.open("num.txt").readline()
    cols = NUM_COLS if has_segments else [c for c in NUM_COLS if c != "segments"]
    parse, conv = read_options(cols)
    tags = pa.array(ALL_TAGS)
    kept, n_num = [], 0
    with z.open("num.txt") as f:
        reader = pv.open_csv(f, parse_options=parse, convert_options=conv,
                             read_options=pv.ReadOptions(block_size=64 << 20, encoding="latin1"))
        for batch in reader:
            n_num += batch.num_rows
            t = pa.Table.from_batches([batch])
            m = pc.and_(pc.is_in(t["tag"], value_set=tags), pc.equal(t["uom"], "USD"))
            m = pc.and_(m, pc.starts_with(t["version"], "us-gaap"))
            m = pc.and_(m, pc.equal(t["coreg"], ""))
            if has_segments:
                m = pc.and_(m, pc.equal(t["segments"], ""))
            m = pc.and_(m, pc.not_equal(t["value"], ""))
            t = t.filter(m)
            t = t.filter(pc.is_in(t["adsh"], value_set=keep_adsh))
            kept.append(t.select(["adsh", "tag", "ddate", "qtrs", "value"]))
    if not kept:  # 2009q1 holds a header and no numbers
        kept = [pa.table({c: pa.array([], pa.string()) for c in ["adsh", "tag", "ddate", "qtrs", "value"]})]
    num = pa.concat_tables(kept)
    num = num.set_column(num.schema.get_field_index("value"), "value", pc.cast(num["value"], pa.float64()))
    num = num.set_column(num.schema.get_field_index("qtrs"), "qtrs", pc.cast(num["qtrs"], pa.int32()))

    os.makedirs(os.path.dirname(sub_out), exist_ok=True)
    os.makedirs(os.path.dirname(num_out), exist_ok=True)
    pq.write_table(sub, sub_out + ".part")
    pq.write_table(num, num_out + ".part")
    os.replace(sub_out + ".part", sub_out)
    os.replace(num_out + ".part", num_out)
    print(f"{quarter} filings {n_filings} kept {sub.num_rows} | numbers {n_num} kept {num.num_rows}"
          f" | malformed rows skipped {len(SKIPPED)}", flush=True)


if __name__ == "__main__":
    raw_dir, out_dir = sys.argv[1], sys.argv[2]
    quarters = sys.argv[3:] or sorted(f[:-4] for f in os.listdir(raw_dir) if f.endswith(".zip"))
    for q in quarters:
        extract(os.path.join(raw_dir, q + ".zip"), out_dir, q)

#!/usr/bin/env bash
# Fetch the free, public data for the paper into DATA_DIR.
#
#   bash scripts/fetch_free_data.sh [DATA_DIR] [group ...]
#
# DATA_DIR defaults to ./data. Groups: sec-fs sec-bulk fred macro french.
# With no group, all are fetched. A file that already exists is skipped, so
# the script can be re-run after a failure. To refresh a file, move the old
# copy aside first; this script never overwrites or deletes data.
#
# Each folder gets a MANIFEST.tsv with one row per file:
#   file, source URL, UTC download time, bytes, sha256
#
# The SEC asks for at most 10 requests per second. This script makes one
# request at a time and waits one second between SEC files.
set -uo pipefail

DATA_DIR="${1:-data}"; shift || true
GROUPS_WANTED="${*:-sec-fs sec-bulk fred macro french}"
UA="${FETCH_USER_AGENT:-research-data-fetch/1.0}"
FAILED=0

sha() { if command -v sha256sum >/dev/null; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi; }

# fetch DIR FILE URL [pause-seconds]
fetch() {
  local dir="$DATA_DIR/$1" file="$2" url="$3" pause="${4:-0}"
  mkdir -p "$dir"
  if [ -s "$dir/$file" ]; then echo "have  $1/$file"; return 0; fi
  if curl -fsSL --retry 3 --retry-delay 5 -A "$UA" -o "$dir/$file.part" "$url"; then
    mv "$dir/$file.part" "$dir/$file"
    printf '%s\t%s\t%s\t%s\t%s\n' "$file" "$url" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
      "$(wc -c < "$dir/$file" | tr -d ' ')" "$(sha "$dir/$file")" >> "$dir/MANIFEST.tsv"
    echo "got   $1/$file"
  else
    rm -f "$dir/$file.part"; echo "FAIL  $1/$file  $url"; FAILED=$((FAILED+1))
  fi
  sleep "$pause"
}

want() { case " $GROUPS_WANTED " in *" $1 "*) return 0;; *) return 1;; esac; }

# SEC Financial Statement Data Sets, one archive per quarter.
# Listed at https://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets
if want sec-fs; then
  LAST_YEAR="${SEC_FS_LAST_YEAR:-2026}"; LAST_Q="${SEC_FS_LAST_QUARTER:-3}"
  for y in $(seq 2009 "$LAST_YEAR"); do for q in 1 2 3 4; do
    if [ "$y" -eq "$LAST_YEAR" ] && [ "$q" -gt "$LAST_Q" ]; then continue; fi
    fetch sec-financial-statements "${y}q${q}.zip" \
      "https://www.sec.gov/files/dera/data/financial-statement-data-sets/${y}q${q}.zip" 1
  done; done
fi

# SEC EDGAR bulk archives, rebuilt nightly by the SEC.
# Listed at https://www.sec.gov/search-filings/edgar-application-programming-interfaces
if want sec-bulk; then
  fetch sec-edgar-bulk company_tickers.json "https://www.sec.gov/files/company_tickers.json" 1
  fetch sec-edgar-bulk submissions.zip  "https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip" 1
  fetch sec-edgar-bulk companyfacts.zip "https://www.sec.gov/Archives/edgar/daily-index/xbrl/companyfacts.zip" 1
fi

# FRED series, as CSV from the public graph endpoint (no key needed).
if want fred; then
  for s in FEDFUNDS TB3MS DGS2 DGS10 BAA10Y AAA10Y VIXCLS DCOILWTICO \
           GDPC1 GDPDEF PNFI NEWORDER INDPRO UNRATE CPIAUCSL PCEPILFE USREC; do
    fetch fred "$s.csv" "https://fred.stlouisfed.org/graph/fredgraph.csv?id=$s" 1
  done
fi

# Published shock series and indexes.
if want macro; then
  # Bauer and Swanson monetary policy surprises, updated by the San Francisco Fed.
  # https://www.frbsf.org/research-and-insights/data-and-indicators/monetary-policy-surprises/
  fetch macro-shocks monetary-policy-surprises-data.xlsx \
    "https://www.frbsf.org/wp-content/uploads/monetary-policy-surprises-data.xlsx"
  # Baker, Bloom and Davis economic policy uncertainty. https://www.policyuncertainty.com/us_monthly.html
  fetch macro-shocks US_Policy_Uncertainty_Data.xlsx "https://www.policyuncertainty.com/media/US_Policy_Uncertainty_Data.xlsx"
  fetch macro-shocks Categorical_EPU_Data.xlsx       "https://www.policyuncertainty.com/media/Categorical_EPU_Data.xlsx"
  fetch macro-shocks All_Daily_Policy_Data.csv       "https://www.policyuncertainty.com/media/All_Daily_Policy_Data.csv"
  # Baumeister and Hamilton (2019) monthly structural oil supply and demand shocks.
  # https://sites.google.com/site/cjsbaumeister/datasets
  fetch macro-shocks baumeister-hamilton-oil-supply-shocks.xlsx "https://drive.google.com/uc?export=download&id=1OsA8btgm2rmDucUFngiLkwv4uywTDmya"
  fetch macro-shocks baumeister-hamilton-oil-demand-shocks.xlsx "https://drive.google.com/uc?export=download&id=1neFXLrIvGwggebQRwjmtrWK-dfQZ9NH8"
  # Baumeister (2023) market-based oil price shocks, 1986M1-2023M4 (not updated).
  fetch macro-shocks baumeister-market-based-oil-price-shocks.xlsx "https://drive.google.com/uc?export=download&id=1_LMvR279GJl7U64wY0EsbZ4Kjv-if7N4"
  # Kilian index of global real economic activity. https://www.dallasfed.org/research/igrea
  fetch macro-shocks kilian-igrea.xlsx "https://www.dallasfed.org/-/media/Documents/research/igrea/igrea.xlsx"
  # Gilchrist and Zakrajsek excess bond premium, updated by the Federal Reserve Board.
  fetch macro-shocks ebp_csv.csv "https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv"
fi

# Kenneth French data library factor and industry returns.
# https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
if want french; then
  for f in F-F_Research_Data_Factors_daily_CSV.zip F-F_Research_Data_Factors_CSV.zip \
           F-F_Research_Data_5_Factors_2x3_daily_CSV.zip F-F_Research_Data_5_Factors_2x3_CSV.zip \
           F-F_Momentum_Factor_daily_CSV.zip F-F_Momentum_Factor_CSV.zip \
           49_Industry_Portfolios_daily_CSV.zip 49_Industry_Portfolios_CSV.zip; do
    fetch returns/french "$f" "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/$f" 1
  done
fi

echo "done, $FAILED failed"
[ "$FAILED" -eq 0 ]

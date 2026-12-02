#!/bin/bash
#SBATCH --job-name=ai-macro-panel
#SBATCH --partition=short
#SBATCH --time=04:00:00
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --output=logs/panel-%j.log
#
# Build the firm-quarter panel on Explorer. Submit from the paper folder:
#   sbatch code/panel/build-panel.sbatch [step ...]
# Steps: extract extractcf build check. With no step, all four run in order.
# Needs the Python environment in ./env (duckdb, pyarrow, pandas).
set -euo pipefail
module load python/3.13.5
ROOT="$PWD"
PY="$ROOT/env/bin/python"
STEPS="${*:-extract extractcf build check}"
cd "$ROOT/code/panel"
for s in $STEPS; do
  echo "== $s $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  case "$s" in
    extract) "$PY" extract.py "$ROOT/data/sec-financial-statements" "$ROOT/derived/extract" ;;
    extractcf) "$PY" extract_companyfacts.py "$ROOT/data/sec-edgar-bulk/companyfacts.zip" "$ROOT/derived/extract" ;;
    build)   "$PY" build_panel.py "$ROOT/derived/extract" "$ROOT/derived/firm-quarter-panel" ;;
    check)   "$PY" check_panel.py "$ROOT/derived/firm-quarter-panel" "$ROOT/data/sec-edgar-bulk/companyfacts.zip" "$ROOT/derived/extract" ;;
    *) echo "unknown step $s"; exit 2 ;;
  esac
done
echo "== done $(date -u +%Y-%m-%dT%H:%M:%SZ)"

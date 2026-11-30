# The firm-quarter panel

A first build of the panel the design needs: one row per firm and fiscal quarter, with the financial-statement line items as columns. Built on 2026-11-30 from the SEC Financial Statement Data Sets. It is raw material, not an analysis sample.

## Summary

- **Size:** 396,837 firm-quarters for 15,210 firms. Coverage is thin in 2009 and 2010, when only the largest firms filed in XBRL, and full from 2011. The last period end is August 2026.
- **Sample:** every firm that filed a 10-Q or 10-K. 365,275 rows (92%) have a US business address. The rest are kept and can be dropped with the `countryba` column.
- **Checked against a second SEC file** for ten large firms: 5,229 values match and 3 differ. No number has been compared with a printed statement by a person.
- **Not done:** no cleaning, no seasonal adjustment, no inflation adjustment, no screens for shell companies or financial firms, no employee counts, no intangible adjustment.
- **Where it is:** `/projects/aiskunks/Papers/treating-ai-as-a-macro-shock/derived/firm-quarter-panel/` on Explorer. It is not in this repository.

## Files

| File | What it holds |
|---|---|
| `panel.parquet` | One row per firm and fiscal quarter, one column per line item |
| `quarterly.parquet` | One row per firm, line item and period: the value, the tag it came from, and how it was obtained |
| `facts.parquet` | One row per reported fact after choosing between filings, with the latest and the first-filed value |
| `build-summary.txt` | Counts from the build, including the share of rows that have each line item |
| `check-report.txt` | The comparison with SEC company facts |

## How to rebuild it

On Explorer, from the paper folder:

```bash
sbatch code/panel/build-panel.sbatch
```

The job runs three steps in [code/panel](../code/panel): `extract.py`, `build_panel.py` and `check_panel.py`. It took under five minutes and about 10 GB of memory. The line items and their tags are in [concepts.py](../code/panel/concepts.py).

## The rules

1. **Which numbers.** Only consolidated US-dollar figures with standard us-gaap tags, from 10-Q and 10-K filings, their amendments and transition reports. Segment figures and company-specific tags are dropped.
2. **Dates.** The SEC data rounds each period end to the nearest month end. A period is identified by that month. `cal_year` and `cal_quarter` are the calendar quarter that month falls in, so a quarter ending in January is counted in the first calendar quarter.
3. **Restated figures replace originals.** The same fact appears in several filings. The panel takes the value from the most recent filing. About 7% of facts (618,052 of 8.8 million) were reported with more than one value. The first-filed value is kept in `facts.parquet`.
4. **Quarterly flows.** A quarterly value is taken directly when the firm reports a three-month figure. Otherwise it is a year-to-date figure minus the previous year-to-date figure. This is how every fourth quarter is obtained, because firms do not file one. Of 4.1 million flow values, 63% are direct and 37% come from a subtraction.
5. **Line items.** Firms use different tags for the same thing. Each line item has an ordered list of tags, and the first one with a value is used.
6. **Rows.** A firm has a row for each period it filed a report for. `filed_first` is the date that report was first filed.

## Coverage of each line item

Share of the 396,837 rows that have a value:

| Line item | Share | Line item | Share |
|---|---|---|---|
| Total assets | 98% | Depreciation and amortization | 62% |
| Net income | 97% | Interest expense | 61% |
| Operating cash flow | 97% | General and administrative | 48% |
| Equity | 95% | Cost of revenue | 47% |
| Cash | 92% | Total debt (approximate) | 42% |
| Total liabilities | 80% | SG&A, as one figure | 32% |
| Operating income | 75% | Repurchases | 30% |
| Revenue | 75% | Dividends | 29% |
| Capital expenditure | 65% | R&D | 29% |
| Stock compensation | 64% | Sales and marketing | 13% |

## What to know before using it

- **SG&A is the weak column, and it is the paper's main outcome.** Only 32% of rows have SG&A as a single tagged figure. Many firms report selling and general expenses on separate lines. A combined measure has to be built from the parts, and the rule for doing so is a design choice that is not yet made.
- **Total debt is approximate.** Firms tag debt in many ways. The rule is in `build_panel.py`, and the component columns are in the panel so it can be rebuilt.
- **Revenue is missing for a quarter of rows.** Some are firms with no revenue, such as shells and early-stage companies. Some use tags not in the list, including many banks and insurers. The split between the two has not been measured.
- **Employee counts are not here.** They are not in these SEC tables as a financial number. Revenue per employee needs another source.
- **Fiscal quarters differ across firms.** Rows are fiscal quarters. Nothing has been aligned to a common calendar beyond `cal_quarter`.
- **A missing value is not a zero.** A firm that pays no dividend usually has no dividend tag.

## The check

`check_panel.py` rebuilds quarterly values for ten firms from the SEC's company-facts archive, which holds the same filings in a different layout with real start and end dates, and compares nine line items with the panel.

| | Count |
|---|---|
| Values that match | 5,229 |
| Values that differ | 3 |
| In the panel but not rebuilt from company facts | 7 |
| In company facts but missing from the panel | 0 |

The ten firms are Apple, Microsoft, Walmart, Exxon Mobil, JPMorgan Chase, Pfizer, Nvidia, Caterpillar, Salesforce and Costco. The three differences are two JPMorgan fourth-quarter revenue figures (2013 and 2014) and one Salesforce operating cash flow figure (July 2015). They have not been explained. The seven panel-only values are all Exxon Mobil and have not been looked at.

Limits of this check:

- **It tests our code, not the filings.** Both files come from the same XBRL filings, and both sides use the same tag lists. A wrong tag choice or an error in a filing would pass.
- **Ten large firms.** Small firms, firms that changed fiscal year, and firms with messy tagging are not covered.
- **Nobody has compared a number with a printed statement.** `check-report.txt` lists ten firm-quarters with their filing numbers for that job.

# The firm-quarter panel

A first build of the panel the design needs: one row per firm and fiscal quarter, with the financial-statement line items as columns. Built on 2026-11-30 from the SEC Financial Statement Data Sets; a combined SG&A column was added on 2026-12-02. It is raw material, not an analysis sample.

## Summary

- **Size:** 396,837 firm-quarters for 15,210 firms. Coverage is thin in 2009 and 2010, when only the largest firms filed in XBRL, and full from 2011. The last period end is August 2026.
- **Sample:** every firm that filed a 10-Q or 10-K. 365,275 rows (92%) have a US business address. The rest are kept and can be dropped with the `countryba` column.
- **Checked against a second SEC file** for ten large firms: 5,229 values match and 3 differ. No number has been compared with a printed statement by a person.
- **Combined SG&A** now covers 79% of rows, up from 32%. Only 47% rest on a reported figure or a sum of parts; the other 32% use general and administrative expense alone. See [Combined SG&A](#combined-sga).
- **Computed fourth quarters have a known defect.** About 2% of them are negative for revenue and SG&A, against 0.2% of directly reported quarters. See [Computed quarters that come out negative](#computed-quarters-that-come-out-negative).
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
7. **Combined SG&A.** `sga_combined` is the firm's own SG&A figure when it reports one, else the sum of its general and selling expense lines, else general and administrative expense alone. `sga_method` says which. Details are below.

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
| SG&A, combined | 79% | | |
| Operating income | 75% | Repurchases | 30% |
| Revenue | 75% | Dividends | 29% |
| Capital expenditure | 65% | R&D | 29% |
| Stock compensation | 64% | Sales and marketing | 13% |

## What to know before using it

- **SG&A is the weak column, and it is the paper's main outcome.** Only 32% of rows have SG&A as a single tagged figure. `sga_combined` raises that to 79%, but the added rows are not as reliable as the reported ones. Read [Combined SG&A](#combined-sga) before using it.
- **Total debt is approximate.** Firms tag debt in many ways. The rule is in `build_panel.py`, and the component columns are in the panel so it can be rebuilt.
- **Revenue is missing for a quarter of rows.** Some are firms with no revenue, such as shells and early-stage companies. Some use tags not in the list, including many banks and insurers. The split between the two has not been measured.
- **Employee counts are not here.** They are not in these SEC tables as a financial number. Revenue per employee needs another source.
- **Fiscal quarters differ across firms.** Rows are fiscal quarters. Nothing has been aligned to a common calendar beyond `cal_quarter`.
- **A missing value is not a zero.** A firm that pays no dividend usually has no dividend tag.

## Combined SG&A

Firms report selling and general expenses in three main ways. `sga_combined` handles each, and `sga_method` records which was used.

| `sga_method` | What `sga_combined` is | Rows | Share of all rows |
|---|---|---|---|
| `reported` | The firm's own SG&A figure | 127,623 | 32% |
| `parts` | General and administrative expense plus selling expense. Selling expense is the selling-and-marketing line if there is one, else the selling line plus the marketing line | 57,853 | 15% |
| `ga_only` | General and administrative expense alone, for a firm with no selling line | 126,272 | 32% |
| (empty) | Nothing: the firm tags none of these, or a selling line with no general line | 85,089 | 21% |

The three groups are different kinds of firm. Among rows with revenue, the median `reported` firm has quarterly revenue of $208 million; the median `parts` firm, $37 million; the median `ga_only` firm, $17 million. More than a third of `ga_only` rows have no revenue at all, and the largest industry group among them is finance, insurance and real estate.

### How well the rule holds where it can be tested

A small number of filings tag SG&A and its parts for the same period, so the rule can be compared with the firm's own total. These filings are unusual, and they are not the firms the rule is applied to, so the tests are a guide and not a validation.

- **`parts`: never too high, often a little low.** In 1,828 cases from 582 filings, the sum of the parts was within 1% of reported SG&A in 46%. At the 90th percentile it was exactly equal, so it is rarely if ever above. The median sum was 98% of reported SG&A, and one case in ten was below 70%. Firms that break SG&A down often have a third line the rule does not read.
- **`ga_only`: not supported.** In 3,341 cases from 1,114 filings that tag both SG&A and general and administrative expense with no selling line, the two were equal in 4%. General and administrative expense was the smaller in 66%, and the median was 64% of SG&A. In the rest it was larger than SG&A, which means the two tags were being used for different things. This does not show `ga_only` is wrong for firms that tag only the general line, because a firm that tags both has a reason to. It does show the two tags are not interchangeable.

### What this means for the paper

- **A safer sample is `reported` plus `parts`:** 185,476 rows, 47% of the panel. Filter with `sga_method IN ('reported', 'parts')`.
- **`ga_only` is a separate decision.** Including it adds 126,272 rows and brings in small, low-revenue and financial firms. Whether those firms belong in a study of SG&A is a design choice, not a data fix.
- **Method changes within a firm.** 1,697 of the 12,308 firms with a value use more than one method over time. A switch can put a break in the firm's series that is not a change in spending.
- **Selling and general expense tags not read:** professional fees, labor and related expense, advertising, and "other" general expense. Small firms use them as line items. Adding them risks double counting, so they are left out.

## Computed quarters that come out negative

A quarter computed by subtraction (rule 4) can be wrong when the two figures being subtracted do not belong together. One sign is a negative result for an item that should be positive.

| Line item | Directly reported quarters that are negative | Computed fourth quarters that are negative |
|---|---|---|
| Revenue | 0.2% | 2.4% |
| SG&A | 0.2% | 2.0% |
| General and administrative | 0.4% | 3.6% |
| Sales and marketing | 0.2% | 2.2% |

`sga_combined` is negative in 2,717 rows, most of them computed fourth quarters.

Part of the cause is restatement. The panel takes the latest value of each figure, and a full-year figure and a nine-month figure can be restated at different times. In a test on revenue, SG&A and general expense tags, 8.2% of the subtractions were negative when either figure had been restated, and 1.4% when neither had. Using first-filed values on both sides lowered the overall rate only from 2.6% to 2.1%, so restatement is not the whole story. The rest is unexplained.

Negative results are only the visible part. A subtraction can also be wrong and still positive, and that share is unknown. Until this is fixed, treat computed fourth quarters with care. The method for each value is in `quarterly.parquet`.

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

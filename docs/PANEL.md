# The firm-quarter panel

A first build of the panel the design needs: one row per firm and fiscal quarter, with the financial-statement line items as columns. First built on 2026-11-30 from the SEC Financial Statement Data Sets. On 2026-12-02 a combined SG&A column was added, the panel was changed to use figures as originally reported, and gaps were filled from the SEC company-facts archive. It is raw material, not an analysis sample.

## Summary

- **Size:** 396,837 firm-quarters for 15,210 firms. Coverage is thin in 2009 and 2010, when only the largest firms filed in XBRL, and full from 2011. The last period end is August 2026.
- **Sample:** every firm that filed a 10-Q or 10-K. 365,275 rows (92%) have a US business address. The rest are kept and can be dropped with the `countryba` column.
- **Checked against a second SEC file** for ten large firms: all 5,232 values compared match. That file now also fills gaps in the panel, so the check is less independent than it was. No number has been compared with a printed statement by a person.
- **Combined SG&A** now covers 79% of rows, up from 32%. Only 47% rest on a reported figure or a sum of parts; the other 32% use general and administrative expense alone. See [Combined SG&A](#combined-sga).
- **Computed fourth quarters are improved, not clean.** Two causes of wrong fourth quarters were fixed. About 2% of computed fourth-quarter revenue figures are still negative, mostly at very small firms; for figures over $25 million the share is 0.7%. See [Computed fourth quarters](#computed-fourth-quarters).
- **Not done:** no cleaning, no seasonal adjustment, no inflation adjustment, no screens for shell companies or financial firms, no employee counts, no intangible adjustment.
- **Where it is:** `/projects/aiskunks/Papers/treating-ai-as-a-macro-shock/derived/firm-quarter-panel/` on Explorer. It is not in this repository.

## Files

| File | What it holds |
|---|---|
| `panel.parquet` | One row per firm and fiscal quarter, one column per line item |
| `quarterly.parquet` | One row per firm, line item and period: the value, the tag it came from, how it was obtained (`method`) and which figures were used (`pairing`) |
| `facts.parquet` | One row per reported fact, with the value from the report for its own period, the latest value, the first-filed value and where the own-period value came from |
| `build-summary.txt` | Counts from the build, including the share of rows that have each line item |
| `check-report.txt` | The comparison with SEC company facts |

## How to rebuild it

On Explorer, from the paper folder:

```bash
sbatch code/panel/build-panel.sbatch
```

The job runs four steps in [code/panel](../code/panel): `extract.py`, `extract_companyfacts.py`, `build_panel.py` and `check_panel.py`. The last three took about eight minutes and 13 GB of memory; the first takes about four minutes more. The line items and their tags are in [concepts.py](../code/panel/concepts.py).

## The rules

1. **Which numbers.** Only consolidated US-dollar figures with standard us-gaap tags, from 10-Q and 10-K filings, their amendments and transition reports. Segment figures and company-specific tags are dropped. The numbers come from the Financial Statement Data Sets. Where that data has no value for a filing, tag and period, the value is filled in from the SEC company-facts archive: 417,868 of 9.2 million facts are found only there.
2. **Dates.** The SEC data rounds each period end to the nearest month end. A period is identified by that month. `cal_year` and `cal_quarter` are the calendar quarter that month falls in, so a quarter ending in January is counted in the first calendar quarter.
3. **Figures are as originally reported.** The same fact appears in several filings: first in the report for its own period, later as a comparison figure, sometimes restated. The panel takes the value from the report for the fact's own period, or from an amendment of that report. If no such report holds the fact, it takes the latest value. About 7% of own-period values (576,656 of 7.8 million) differ from the latest value. Both are kept in `facts.parquet`. The first build used the latest value; [Computed fourth quarters](#computed-fourth-quarters) explains the change.
4. **Quarterly flows.** A quarterly value is taken directly when the firm reports a three-month figure. Otherwise it is a year-to-date figure minus the previous year-to-date figure. This is how every fourth quarter is obtained, because firms do not file one. Of 4.2 million flow values, 63% are direct and 37% come from a subtraction. Both figures in a subtraction are taken as originally reported when both exist that way.
5. **Line items.** Firms use different tags for the same thing. Each line item has an ordered list of tags, and the first one with a value is used.
6. **Rows.** A firm has a row for each period it filed a report for. `filed_first` is the date that report was first filed.
7. **Combined SG&A.** `sga_combined` is the firm's own SG&A figure when it reports one, else the sum of its general and selling expense lines, else general and administrative expense alone. `sga_method` says which. Details are below.

## Coverage of each line item

Share of the 396,837 rows that have a value:

| Line item | Share | Line item | Share |
|---|---|---|---|
| Total assets | 98% | Depreciation and amortization | 64% |
| Net income | 97% | Interest expense | 64% |
| Operating cash flow | 97% | Total debt (approximate) | 49% |
| Equity | 95% | General and administrative | 48% |
| Cash | 92% | Cost of revenue | 47% |
| Total liabilities | 80% | SG&A, as one figure | 33% |
| SG&A, combined | 79% | Repurchases | 30% |
| Operating income | 76% | R&D | 30% |
| Revenue | 76% | Dividends | 29% |
| Capital expenditure | 66% | Sales and marketing | 13% |
| Stock compensation | 65% | | |

## What to know before using it

- **SG&A is the weak column, and it is the paper's main outcome.** Only 33% of rows have SG&A as a single tagged figure. `sga_combined` raises that to 79%, but the added rows are not as reliable as the reported ones. Read [Combined SG&A](#combined-sga) before using it.
- **Total debt is approximate.** Firms tag debt in many ways. The rule is in `build_panel.py`, and the component columns are in the panel so it can be rebuilt.
- **Revenue is missing for a quarter of rows.** Some are firms with no revenue, such as shells and early-stage companies. Some use tags not in the list, including many banks and insurers. The split between the two has not been measured.
- **Employee counts are not here.** They are not in these SEC tables as a financial number. Revenue per employee needs another source.
- **Fiscal quarters differ across firms.** Rows are fiscal quarters. Nothing has been aligned to a common calendar beyond `cal_quarter`.
- **A missing value is not a zero.** A firm that pays no dividend usually has no dividend tag.

## Combined SG&A

Firms report selling and general expenses in three main ways. `sga_combined` handles each, and `sga_method` records which was used.

| `sga_method` | What `sga_combined` is | Rows | Share of all rows |
|---|---|---|---|
| `reported` | The firm's own SG&A figure | 128,779 | 32% |
| `parts` | General and administrative expense plus selling expense. Selling expense is the selling-and-marketing line if there is one, else the selling line plus the marketing line | 58,041 | 15% |
| `ga_only` | General and administrative expense alone, for a firm with no selling line | 126,387 | 32% |
| (empty) | Nothing: the firm tags none of these, or a selling line with no general line | 83,630 | 21% |

The three groups are different kinds of firm. These figures were measured on the build before the fourth-quarter fix and have not been recomputed. Among rows with revenue, the median `reported` firm has quarterly revenue of $208 million; the median `parts` firm, $37 million; the median `ga_only` firm, $17 million. More than a third of `ga_only` rows have no revenue at all, and the largest industry group among them is finance, insurance and real estate.

### How well the rule holds where it can be tested

A small number of filings tag SG&A and its parts for the same period, so the rule can be compared with the firm's own total. These filings are unusual, and they are not the firms the rule is applied to, so the tests are a guide and not a validation.

- **`parts`: never too high, often a little low.** In 1,828 cases from 582 filings, the sum of the parts was within 1% of reported SG&A in 46%. At the 90th percentile it was exactly equal, so it is rarely if ever above. The median sum was 98% of reported SG&A, and one case in ten was below 70%. Firms that break SG&A down often have a third line the rule does not read.
- **`ga_only`: not supported.** In 3,341 cases from 1,114 filings that tag both SG&A and general and administrative expense with no selling line, the two were equal in 4%. General and administrative expense was the smaller in 66%, and the median was 64% of SG&A. In the rest it was larger than SG&A, which means the two tags were being used for different things. This does not show `ga_only` is wrong for firms that tag only the general line, because a firm that tags both has a reason to. It does show the two tags are not interchangeable.

### What this means for the paper

- **A safer sample is `reported` plus `parts`:** 186,820 rows, 47% of the panel. Filter with `sga_method IN ('reported', 'parts')`.
- **`ga_only` is a separate decision.** Including it adds 126,387 rows and brings in small, low-revenue and financial firms. Whether those firms belong in a study of SG&A is a design choice, not a data fix.
- **Method changes within a firm.** 1,829 of the 12,387 firms with a value use more than one method over time. A switch can put a break in the firm's series that is not a change in spending.
- **Selling and general expense tags not read:** professional fees, labor and related expense, advertising, and "other" general expense. Small firms use them as line items. Adding them risks double counting, so they are left out.

## Computed fourth quarters

A fourth quarter is a full-year figure minus a nine-month figure. It is wrong when the two figures do not describe the same company. On 2026-12-02 two causes were found and fixed, and a third remains.

**Cause 1, fixed: restated figures paired with original ones.** After a spin-off or similar change, a firm restates its full-year figure in later reports and often leaves the nine-month figure alone. The first build took the latest value of each, so it subtracted an original from a restated figure. The panel now takes every figure as originally reported (rule 3). For 85% of fourth-quarter subtractions both figures are available that way. Among those, the new rule changes the result by more than 1% in 10% of cases and by more than 10% in 7%.

**Cause 2, fixed: annual reports missing from the statement data.** The SEC Financial Statement Data Sets hold only cover-page numbers for some annual reports, for example Pfizer's for 2019, whose statements sit in an exhibit. With the original annual figure missing, the build fell back to a restated one and gave Pfizer fourth-quarter revenue of $1.8 billion for 2019 where the right figure is $12.7 billion. The first check missed this because both sides made the same mistake. The gaps are now filled from the SEC company-facts archive (rule 1). It supplies the annual figure for 23,066 fourth-quarter subtractions.

**Cause 3, not fixed: restatement inside the year, and small-firm filings.** When a firm restates between its third-quarter report and its annual report, the two original figures still do not match, and no choice of filing repairs that. Separately, very small firms have erratic figures. Neither group has been classified one by one.

What is left, measured by results that are negative where they should not be:

| Line item | Directly reported quarters | Computed fourth quarters, before | Computed fourth quarters, now |
|---|---|---|---|
| Revenue | 0.2% | 2.4% | 2.1% |
| SG&A | 0.2% | 2.0% | 1.4% |
| General and administrative | 0.5% | 3.6% | 3.3% |
| Sales and marketing | 0.2% | 2.2% | 1.8% |

The overall rate fell only a little because most of what remains is small firms. For computed fourth-quarter revenue, the share negative by the size of the figure:

| Size of the fourth-quarter revenue figure | Share negative |
|---|---|
| Under $0.25 million | 4.8% |
| $0.25 to $2.5 million | 3.4% |
| $2.5 to $25 million | 1.8% |
| Over $25 million | 0.7% |

For firms with annual revenue of $100 million or more, the share fell from 1.3% to 0.5%.

Negative results are only the visible errors. A subtraction can be wrong and still positive, and that share is unknown. `sga_combined` is still negative in 2,538 rows. A size screen or a rule that drops implausible fourth quarters is a cleaning decision that has not been made. In `quarterly.parquet`, `method` says whether a value was computed and `pairing` says whether it used original figures (`own`) or fell back to the latest ones (`latest`).

## The check

`check_panel.py` rebuilds quarterly values for ten firms from the SEC's company-facts archive, which holds the same filings in a different layout with real start and end dates, and compares nine line items with the panel.

| | Count |
|---|---|
| Values that match | 5,232 |
| Values that differ | 0 |
| In the panel but not rebuilt from company facts | 7 |
| In company facts but missing from the panel | 0 |

The ten firms are Apple, Microsoft, Walmart, Exxon Mobil, JPMorgan Chase, Pfizer, Nvidia, Caterpillar, Salesforce and Costco. The first build showed three differences; with the as-originally-reported rule there are none. The check follows the same rule as the build, with its own code. The seven panel-only values are all Exxon Mobil and have not been looked at.

Limits of this check:

- **It tests our code, not the filings.** Both files come from the same XBRL filings, and both sides use the same tag lists. A wrong tag choice or an error in a filing would pass.
- **It is no longer fully independent.** The company-facts archive now fills gaps in the panel, so a filled value is compared with its own source. The check also reads the period each report covers from the same filing list as the build.
- **A shared mistake passes.** The first check agreed with a Pfizer fourth quarter that was wrong by $10.8 billion, because both sides used the same restated figure.
- **Ten large firms.** Small firms, firms that changed fiscal year, and firms with messy tagging are not covered.
- **Nobody has compared a number with a printed statement.** `check-report.txt` lists ten firm-quarters with their filing numbers for that job.

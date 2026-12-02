# Data to collect

This is the list of data the design in the [research brief](../paper/research-brief.md) needs, where each piece comes from, and what is still undecided. The free SEC, FRED, macro shock and factor-return data were downloaded to the cluster on 2026-11-30; see [What is on the cluster](#what-is-on-the-cluster). A first firm-quarter panel has been built from the SEC data; see [the panel](PANEL.md). Nothing has been cleaned or analysed. For everything not yet downloaded, source names and access terms below are from memory and must be confirmed on each source's own page before a download script is written.

## Summary

- **Seven kinds of data are needed:** firm financial statements, firm identifiers and sectors, stock returns, an AI exposure measure, the inputs to an AI shock series, the known macro shock series, and a hand-built list of AI events and firm groups.
- **Most of it is free and public.** SEC filings, FRED, the published macro shock series, O\*NET and BLS tables can all be fetched to the cluster with scripts.
- **Three pieces may need a licence:** daily stock returns (CRSP), financial statements before 2009 (Compustat), and firm-level workforce data for exposure. Each has a free substitute that weakens one part of the design. See [Decisions](#decisions-that-change-what-we-collect).
- **Where it goes:** `/projects/aiskunks/Papers/treating-ai-as-a-macro-shock/data/` on Explorer, one folder per source, each with a `README.txt` giving the source URL, download date, sha256 and licence. Data is not committed to this repository.

## What is on the cluster

Downloaded on 2026-11-30 by [scripts/fetch_free_data.sh](../scripts/fetch_free_data.sh) to `/projects/aiskunks/Papers/treating-ai-as-a-macro-shock/data/`. Every file downloaded without error, and every archive was opened to confirm it is complete. Each folder has a `README.txt` and a `MANIFEST.tsv` with the source URL, download time, size and sha256 of each file.

| Folder | What it holds | Size |
|---|---|---|
| `sec-financial-statements` | SEC Financial Statement Data Sets, 71 quarterly archives, 2009q1 to 2026q3 | 5.4 GB |
| `sec-edgar-bulk` | `companyfacts.zip`, `submissions.zip` and the ticker-to-CIK file, as of 2026-11-30 | 2.9 GB |
| `fred` | 17 series: policy rate, Treasury yields, credit spreads, VIX, oil price, GDP, investment, core capital goods orders, industrial production, unemployment, prices, recession dates | 1.3 MB |
| `macro-shocks` | Bauer and Swanson monetary policy surprises (San Francisco Fed update); Baker, Bloom and Davis policy uncertainty; Baumeister and Hamilton oil supply and demand shocks; Kilian's activity index; the excess bond premium | 0.9 MB |
| `returns/french` | Kenneth French 3-factor, 5-factor, momentum and 49-industry returns, daily and monthly | 4.9 MB |

Three things to know:

- **Oil shocks are Baumeister and Hamilton's, not Kilian's.** No ready-made file of Kilian's shock series was found. The Baumeister and Hamilton (2019) shocks are published and updated monthly. Kilian's activity index is there if we want to rebuild his shocks.
- **FRED series are current values,** revised since first release. Real-time vintages were not fetched.
- **Licences were checked only on the pages the script names.** The policy uncertainty page states CC BY 4.0. The others state none, and the FRED terms page could not be opened. Do not redistribute any of these files.

Still to collect: firm-level stock returns, everything for AI exposure, and the inputs to the AI shock series.

## What to collect

### 1. Firm financial statements, by quarter

The outcome variables and most firm traits.

| Need | Source | Access | Notes |
|---|---|---|---|
| Quarterly line items for all US filers, 2009 onward | SEC Financial Statement Data Sets (quarterly archives of XBRL numbers from 10-Q and 10-K) | Free, public | The main panel. One archive per quarter. |
| The same facts by company, for checks and gaps | SEC EDGAR bulk `companyfacts` archive | Free, public | Used to check ten firm-quarters against the filed statements. |
| Statements before 2009 | Compustat quarterly, through WRDS | Licensed | Needed for the 2004–06 placebo and for longer expense histories. XBRL filing began in 2009 for the largest filers and later for the rest. |

Line items to extract: revenue; cost of revenue; SG&A, and where reported its parts (sales and marketing, general and administrative); R&D; operating income; capital expenditure; operating cash flow; share repurchases; dividends; total assets; total debt; cash; interest expense; employee count.

Known problems, from the brief: the fourth quarter is not filed separately, cash-flow items in a 10-Q are year-to-date, and flows are seasonal. One more: **employee count is annual** (it is reported in the 10-K), and many firms report it in text, not as a tagged number. Revenue per employee will be an annual series unless a better source is found.

### 2. Firm identifiers, sector and age

| Need | Source | Access |
|---|---|---|
| CIK, ticker, name, SIC code, state, fiscal year end | SEC EDGAR bulk `submissions` archive and the ticker-to-CIK file | Free, public |
| SIC to NAICS mapping, to join industry-level tables | Census Bureau concordance | Free, public |
| Firm age | First EDGAR filing date as a floor; founding or listing year from a published IPO dataset | Free; the IPO dataset's terms to confirm |
| Durable-goods classification | The industry classification used by Gomes, Kogan and Yogo (2009), built from the BEA input-output tables | Free; rebuild from the paper |

### 3. Stock returns

Needed for the market-based AI shock, firm AI betas, event windows around model releases, and two firm traits (distress and equity duration).

| Need | Source | Access |
|---|---|---|
| Daily returns for all US listed firms, including delisted ones, 2000 onward | CRSP, through WRDS | Licensed |
| Free substitute | A public daily price source | Free, but usually without delisted firms, which biases any long-run comparison |
| Factor returns, to strip market, size and value from the AI factor | Kenneth French data library | Free, public |

### 4. AI exposure, measured before the shock

The brief requires exposure built only from information before 2020.

| Need | Source | Access | Notes |
|---|---|---|---|
| Occupation-level AI exposure scores | Published occupation scores, for example Felten, Raj and Seamans's AI Occupational Exposure, and Eloundou and coauthors' language-model exposure scores | Public; terms to confirm | Eloundou's scores were written in 2023 about 2023 models. They rate occupations as they were, but the rating itself is post-shock. Say so. |
| Occupation mix by industry, 2019 | BLS Occupational Employment and Wage Statistics, industry by occupation tables | Free, public | Gives **industry-level** exposure, which is then assigned to each firm by its industry. |
| Occupation mix by firm | A workforce data vendor (job-profile or job-posting data) | Licensed | Gives true **firm-level** exposure. Without it, exposure varies only across industries, and sector-by-quarter fixed effects will absorb much of it. |
| Task content of occupations | O\*NET | Free, public | Already on the cluster at `/projects/aiskunks/onet`. |
| Published firm-level exposure measures | Replication files of the firm-level AI exposure papers the brief cites | To confirm | Check whether each paper posts its firm-level scores. |

### 5. Inputs to the AI shock series

The brief asks for at least two of three constructions, compared with each other.

| Construction | What to collect | Access |
|---|---|---|
| **Events** | A dated list of frontier model releases, price cuts and major launches, 2018 onward, each with a primary source link. Built by hand, kept in this repository. | Ours |
| **Market** | Built from the returns in section 3 and the exposure in section 4: the return on a portfolio long high-exposure and short low-exposure firms, around the event dates. | Derived |
| **Text** | Monthly counts of AI news coverage from a public news index; AI patent counts from USPTO PatentsView. | Free, public |
| **Price** | A history of price per token and of benchmark capability by model and date, from a public dataset of model releases or from archived provider price pages. | Public; terms to confirm |

### 6. Known macro shocks and macro series

These enter the same regression as the AI shock, so that the AI effect is estimated net of them.

| Need | Source | Access |
|---|---|---|
| Monetary policy surprises (Bauer and Swanson) | The authors' published data file | Free |
| Economic policy uncertainty index (Baker, Bloom and Davis) | The authors' website | Free |
| Oil supply and demand shocks (Kilian) | The author's published series, or the updated versions | Free |
| Policy rate, Treasury yields, GDP, core capital goods orders, credit spreads | FRED | Free, public |

### 7. Groups and adjustments we build ourselves

- **Builder, adopter and disrupted groups.** A rule and a firm list, written down before any result is run, kept in this repository.
- **Intangible-adjusted series.** Capitalized SG&A and R&D by the Peters and Taylor method. It needs each firm's full history of those expenses. With XBRL alone the history starts in 2009, so the starting stock has to be assumed for older firms. Compustat removes that assumption.
- **Firm traits at a fixed date** (leverage, a distress measure, R&D intensity, 2021 hiring growth), computed from sections 1 to 3.

## Decisions that change what we collect

1. **WRDS access verified for CRSP Daily Stock File (CIZ) and Compustat North America Fundamentals Quarterly.** On December 2 both historical test queries succeeded for one issuer in 2005. The full pull and date-effective CCM linkage are pending. Keep the 2004–06 placebo in the design, subject to verifying wider pre-2009 coverage. See the [WRDS acquisition plan](wrds-acquisition-plan.md) for extract scope, storage rules, and related datasets.
2. **Firm-level or industry-level exposure?** Industry-level exposure is free but leaves little variation inside a sector. Firm-level exposure needs a vendor's workforce data or a published firm-level measure.
3. **Which firms? Decided 2026-11-30: all US filers** (Nik). The panel is built from every filer in the SEC data, with no size cutoff.

## Order of work

1. Fetch the free SEC, FRED and macro shock data to the cluster (done 2026-11-30) and build the firm-quarter panel (first build done 2026-11-30; see [the panel](PANEL.md)).
2. Build the event list by hand.
3. Settle decisions 1 and 2, then collect returns and exposure.
4. Build the shock series and compare the constructions.

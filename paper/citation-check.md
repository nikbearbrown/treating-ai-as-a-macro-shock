# Citation check, 2026-11-29

A check of every reference in the [research brief](research-brief.md) against a page on the web, and of the brief's one-line descriptions of those papers against their abstracts.

## Summary

- **All 66 references in the original list exist.** None was invented. No author, year or journal was wrong.
- **Eleven claims in the text were wrong or overstated** and are corrected in the brief. They are listed below.
- **The gap claim was too strong** and is narrowed. Firm-level studies of AI and company fundamentals exist. What a short search did not find is this design: an aggregate AI shock, interacted with pre-shock exposure, in a firm-panel local projection on financial-statement line items.
- **Four references were added:** two the brief leaned on without naming, one it attributed to the wrong paper, and one found in the search for the gap.
- **This is a first pass, done by AI agents.** Descriptions were checked against abstracts, not full texts, and nobody has re-read the agents' sources. The open items are at the end.

## How it was done

Four Claude agents each took one part of the reference list. Each was told not to rely on memory, to open a primary page for every reference (publisher, AEA, NBER, arXiv, central bank, or a RePEc record), and to report anything it could not find. The corrections were then applied to the brief by Claude. No person has reviewed the result.

## Claims corrected in the brief

| Where | The brief said | What the source supports |
|---|---|---|
| Opening and Part 3 | The AI-beta paper measures sensitivity to "AI news" | Borri, Liu and Tsyvinski build their factor from realized token consumption, not news |
| Opening and Part 3, the gap | Nobody has done the firm-level version; all prior studies stop at stock returns or macro aggregates | Eisfeldt, Schubert and Zhang's January 2026 revision examines labor demand and profitability. David, de Souza and Schommer (2026) run firm-level local projections on Compustat outcomes. The gap is narrower than stated |
| Part 4, section 5 | Babina, He and Jiang measure organization capital "through capitalized SG&A" | Their abstract describes a measure "based on workers' job descriptions". It does not mention SG&A |
| Part 4, section 3 | "Babina et al." instrumented AI investment with the local supply of university AI graduates | That is a different paper, Babina, Fedyk, He and Hodson (2024). The instrument is firms' earlier hiring ties to universities strong in AI research, not local supply |
| Part 1 and Part 4, section 5 | Eisfeldt and Papanikolaou, and Peters and Taylor, capitalize "a share" of SG&A | Eisfeldt and Papanikolaou (2013) capitalize all of SG&A. Peters and Taylor (2017) capitalize 30% of SG&A and all of R&D |
| Part 1, intangibles | Corrado, Hulten and Sichel cited for intangibles showing up as SG&A | The paper's claim is about national accounts: most intangible investment is left out of measured GDP |
| Part 1 table, tax row | Romer and Romer (2010) cited for depreciation incentives | It estimates the aggregate output effect of tax changes. Removed from that row |
| Part 1 table, monetary row | "Tightening hits harder than easing helps", with no source in the row | Supported by Perez-Orive and Timmer (2023), now cited there |
| Part 2, long-run restrictions | "Only technology permanently affects productivity" cited to Blanchard and Quah and to Galí | That restriction is Galí's. Blanchard and Quah restrict demand shocks to have no permanent effect on output |
| Part 2, shift-share list | Callaway and coauthors: continuous exposure needs a stronger parallel-trends assumption | The stronger assumption is needed to compare effects across doses |
| Part 4, section 2 | J-curve: "costs rise first" | Brynjolfsson, Rock and Syverson describe measured productivity, understated early and overstated later |

One claim is marked in the brief and not fixed: Gomes, Kogan and Yogo (2009) supports "makers of durable goods" only. The business-cycle row's claims about operating leverage, capital goods and construction still need a source.

## References corrected

- **Authors added:** the arXiv paper is Borri, Liu and Tsyvinski (2026). The Federal Reserve note is Perez-Orive and Timmer (June 23, 2023).
- **Title and series added:** Gazzani and Natoli (2026), "The Macroeconomic Effects of AI Technology Shocks", Banca d'Italia Temi di discussione No. 1542. One secondary source gives the title as "The Macroeconomic Effects of AI-based Innovation"; the title used is from the RePEc record.
- **Venue added:** Callaway, Goodman-Bacon and Sant'Anna (2024) is NBER Working Paper 32117. Bauer and Swanson is in *NBER Macroeconomics Annual 2022*, volume 37.
- **Subtitles restored** on 17 titles.

## References added

- Drechsel, Lewis, Melcangi and Pilossoph (2026), CEPR Discussion Paper 22000: the "recent CEPR paper" in Part 1.
- McElheran, Yang, Kroff and Brynjolfsson (2025), Census CES-WP-25-27: the "McElheran et al." in Part 4.
- Babina, Fedyk, He and Hodson (2024), *Journal of Financial Economics* 151: the instrument paper in Part 4.
- David, de Souza and Schommer (2026), Chicago Fed Letter 518: the closest method found.

## The gap search

Four web searches combined firm-level panel local projections, AI shock or AI news shock, the accounting outcomes (SG&A, margins, capex, revenue per employee), Compustat, and ChatGPT event studies. Closest papers found:

| Paper | How it differs from this design |
|---|---|
| David, de Souza and Schommer (2026), Chicago Fed Letter 518 | Firm-level local projections on employment, revenue, capital and productivity. Treatment is the firm's own AI patent value. No SG&A or margins |
| Eisfeldt, Schubert and Zhang, January 2026 revision | Labor demand and profitability after ChatGPT. One event, before and after |
| Babina, Fedyk, He and Hodson (2024) | Long-difference instrumental-variable regressions on AI investment |
| Babina, He and Jiang (2026) | Firm productivity on AI-skilled hiring |
| Morse and Nain (March 2026), working paper | Local projections on firm AI patent counts; outcome is employment. Seen in search results only |
| "AI Adoption in S&P 500 Firms", arXiv:2607.08920 | Static panel regressions on a 10-K text adoption score. Seen in search results only |

Four searches is not a literature review. The gap is not yet contradicted; it is not proven.

## Not checked

- **Full texts.** Descriptions were checked against abstracts. The full Pagliari and Babina, He and Jiang PDFs were too large to open, so two things rest on weaker evidence: that Pagliari names Gazzani and Natoli as the closest prior work (search result only), and whether Babina, He and Jiang use capitalized SG&A as a secondary measure.
- **The Drechsel et al. description.** The record supports "most firms barely respond" (about 5% of firm-period observations respond strongly). "Observable characteristics explain little" was not confirmed.
- **Greenwood, Hercowitz and Krusell (1997).** The "falling relative price of equipment" attribution is standard, but the full text is paywalled and it was not confirmed on a page.
- **Two Part 2 corrections** (Blanchard and Quah; the note on Sims 1980) rest on knowledge of the papers, not on a page opened in this check.
- **Publisher pages.** About a third of the references were confirmed on RePEc records, not the publisher's own page.
- **First names** of David, de Souza and Schommer, and the two papers seen only in search results.
- **Numbers and facts in the brief that carry no citation,** such as the size of AI capital spending and its contribution to GDP.

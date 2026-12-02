# Treating AI as a Macro Shock

**Applying macro-finance methods to company financial statements**

[Read the research brief](paper/research-brief.md) · [Data plan](docs/DATA.md) · [Panel](docs/PANEL.md) · [Citation check](paper/citation-check.md) · [Help with the paper](CONTRIBUTING.md)

*Treating AI as a Macro Shock* asks whether the methods macroeconomists use to measure how interest-rate, oil and trade shocks reach individual companies can measure how AI reaches them. This repository holds the research brief and the proposed design. There is no manuscript and no result yet. The free public data is downloaded and a first firm-quarter panel is built from it.

**We're inviting collaborators.** Check one citation, challenge one design choice, build one data series, or tell us about a paper that has already done this. You don't need to review the whole brief to help.

## Abstract

*Working abstract. It describes a plan. Nothing here has been estimated.*

Macroeconomists have well-tested methods for measuring how an economy-wide shock reaches individual firms: identify a shock series, then estimate firm-level responses with panel local projections that interact the shock with a firm characteristic. Recent work has begun to treat AI the same way, building AI news shocks from equity prices and estimating firm-level sensitivities to AI news, but that work stops at stock returns and macro aggregates. Firm-level studies of AI and company fundamentals use a firm's own patents, hiring or investment as the treatment, or a single event. This paper proposes the firm-level, financial-statement version with an aggregate shock. It would interact an AI shock series with each firm's exposure to AI, measured before the shock, and trace the response of SG&A, revenue per employee, capital expenditure and margins over 16 or more quarters, using quarterly filings. Monetary, uncertainty and oil shocks enter the same regression, interacted with the firm traits known to govern their transmission, so the AI channel is estimated net of the 2022–23 tightening. The design addresses six ways AI differs from a standard macro shock: it has no discrete announcement, it is permanent and cumulative, adoption is a choice, it has opposite effects on builders, adopters and disrupted firms, most of the investment is expensed and so hidden in the accounts, and reallocation between firms may dominate. The estimates would be relative effects between more and less exposed firms. They would not show whether AI raised or lowered all firms together.

## Where the draft is

There is no manuscript yet. The closest document is the [research brief](paper/research-brief.md). It covers what is accepted about macro effects on firms, how those effects are measured, what transfers to AI, what AI does differently, a concrete specification with a code sketch, five tests that would separate AI from known macro shocks, and the reference list.

## What needs to be done

- **Finish the citation check.** A first pass on 2026-11-29 found every reference and corrected eleven claims. It read abstracts, not full texts. The [citation check](paper/citation-check.md) lists what is still unchecked.
- **Test the gap claim properly.** A short search found close papers but none with this design. Do a full literature search, starting from the papers that cite the ones in the [gap table](paper/citation-check.md#the-gap-search).
- **Confirm CCM access and choose firm-level or industry-level exposure.** CRSP Daily and Compustat Quarterly access passed small historical tests; the full licensed pull is pending. See the [WRDS acquisition plan](docs/wrds-acquisition-plan.md). The sample is decided: all US filers.
- **Build the AI shock series** from at least two of the three sources the brief names: market data, text, and the price of model capability.
- **Finish the firm-quarter panel.** A [first build](docs/PANEL.md) has 396,837 firm-quarters. A combined SG&A column covers 79% of rows; 47% rest on a reported figure or a sum of parts. Still to do: decide whether firms that tag only general and administrative expense belong in the sample, set a cleaning rule for computed fourth quarters (two causes of error are fixed; about 2% of fourth-quarter revenue figures are still negative, mostly at very small firms), employee counts, a person's check of numbers against filed statements, and the cleaning rules.
- **Choose and build the exposure measure,** using only information from before 2020.
- **Write the manuscript,** starting with the design and the placebo tests, before any result is run.

## How to contribute

Start with [Getting started](CONTRIBUTING.md#getting-started) in the [contributor guide](CONTRIBUTING.md): read the brief, pick one thing to do, and email Nik to be added as a collaborator. The guide lists each kind of contribution with where to start and what to send, how to submit, and how credit and authorship work.

- **A quick contribution:** open an issue about one claim, source or design choice. You don't need to review the whole brief.
- **To become an author:** take on a component of the work, help write the paper, approve the final version and agree to be accountable for it. The guide explains each step.

## What is here

| Path | What it holds |
|---|---|
| [paper/research-brief.md](paper/research-brief.md) | The research brief: literature, design, specification, tests and references |
| [docs/DATA.md](docs/DATA.md) | The data the design needs, where each piece comes from, and the open decisions |
| [paper/citation-check.md](paper/citation-check.md) | What was checked in the brief on 2026-11-29, what was corrected, and what is still unchecked |
| [docs/PANEL.md](docs/PANEL.md) | The firm-quarter panel: what it holds, the rules, coverage, the check and its limits |
| [code/panel](code/panel) | The code that builds and checks the panel |
| [scripts/fetch_free_data.sh](scripts/fetch_free_data.sh) | The script that downloads the free public data |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Ways to help check, build and write the paper |

## Status and open decisions

- **Stage: research brief.** The free SEC, FRED, macro shock and factor-return data were downloaded on 2026-11-30. A first firm-quarter panel was built the same day and checked against a second SEC file for ten firms. No regression has been run.
- **The citations have had one pass.** Every reference exists. The descriptions were checked against abstracts by AI agents and no person has reviewed the result. See the [citation check](paper/citation-check.md).
- **Cluster folder:** `/projects/aiskunks/Papers/treating-ai-as-a-macro-shock` on Explorer holds a clone of this repository and the downloaded data. The [data plan](docs/DATA.md#what-is-on-the-cluster) lists what is there.
- **The code in the brief is a sketch.** It has not been run.
- **Authorship and venue are not decided.**
- **Open for collaborators.** See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Copyright (c) 2026 Humanitarians AI Incorporated.

- **Code:** MIT, in [LICENSE](LICENSE).
- **Documentation and the research brief:** CC BY 4.0, in [LICENSE-CC-BY.md](LICENSE-CC-BY.md).

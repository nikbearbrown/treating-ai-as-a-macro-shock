# Treating AI as a Macro Shock

**Applying macro-finance methods to company financial statements**

[Read the research brief](paper/research-brief.md) · [Help with the paper](CONTRIBUTING.md)

*Treating AI as a Macro Shock* asks whether the methods macroeconomists use to measure how interest-rate, oil and trade shocks reach individual companies can measure how AI reaches them. This repository holds the research brief and the proposed design. There is no manuscript, no data and no result yet.

**We're inviting collaborators.** Check one citation, challenge one design choice, build one data series, or tell us about a paper that has already done this. You don't need to review the whole brief to help.

## Abstract

*Working abstract. It describes a plan. Nothing here has been estimated.*

Macroeconomists have well-tested methods for measuring how an economy-wide shock reaches individual firms: identify a shock series, then estimate firm-level responses with panel local projections that interact the shock with a firm characteristic. Recent work has begun to treat AI the same way, building AI news shocks from equity prices and estimating firm-level sensitivities to AI news, but that work stops at stock returns and macro aggregates. This paper proposes the firm-level, financial-statement version. It would interact an AI shock series with each firm's exposure to AI, measured before the shock, and trace the response of SG&A, revenue per employee, capital expenditure and margins over 16 or more quarters, using quarterly filings. Monetary, uncertainty and oil shocks enter the same regression, interacted with the firm traits known to govern their transmission, so the AI channel is estimated net of the 2022–23 tightening. The design addresses six ways AI differs from a standard macro shock: it has no discrete announcement, it is permanent and cumulative, adoption is a choice, it has opposite effects on builders, adopters and disrupted firms, most of the investment is expensed and so hidden in the accounts, and reallocation between firms may dominate. The estimates would be relative effects between more and less exposed firms. They would not show whether AI raised or lowered all firms together.

## Where the draft is

There is no manuscript yet. The closest document is the [research brief](paper/research-brief.md). It covers what is accepted about macro effects on firms, how those effects are measured, what transfers to AI, what AI does differently, a concrete specification with a code sketch, five tests that would separate AI from known macro shocks, and the reference list.

## What needs to be done

- **Check every citation in the brief.** None has been checked against its source in this repository. Start with the five papers under "AI treated as a shock", because the claim that a gap exists rests on them.
- **Test the gap claim.** Search for any paper that already estimates firm-level financial-statement responses to an AI shock. If one exists, the paper's contribution changes.
- **Build the AI shock series** from at least two of the three sources the brief names: market data, text, and the price of model capability.
- **Build the firm-quarter panel** from SEC XBRL filings, handling the fourth-quarter and year-to-date problems the brief lists.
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
| [CONTRIBUTING.md](CONTRIBUTING.md) | Ways to help check, build and write the paper |

## Status and open decisions

- **Stage: research brief.** No data has been gathered and no regression has been run.
- **The citations are unchecked.** Treat every reference in the brief as a lead until someone confirms it.
- **The code in the brief is a sketch.** It has not been run.
- **Authorship and venue are not decided.**
- **Open for collaborators.** See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Copyright (c) 2026 Humanitarians AI Incorporated.

- **Code:** MIT, in [LICENSE](LICENSE).
- **Documentation and the research brief:** CC BY 4.0, in [LICENSE-CC-BY.md](LICENSE-CC-BY.md).

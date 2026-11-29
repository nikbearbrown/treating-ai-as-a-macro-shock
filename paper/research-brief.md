# Treating AI as a Macroeconomic Shock: Applying Macro-Finance Methods to Financial Statements

## The core idea, and the short answer

Yes. Macroeconomists have spent forty years building methods to measure how economy-wide shocks reach individual companies, and those methods transfer to AI. Some researchers are already applying them:

- One 2026 paper builds an "AI news shock" from stock-market data. It then traces the shock's effect on US investment and output with exactly the toolkit used for monetary policy (Pagliari 2026).
- Another builds firm-level "AI betas," measuring how sensitive each stock is to an AI factor built from realized token consumption (Borri, Liu & Tsyvinski 2026). It finds that AI shocks behave differently from the classic investment-technology shock in asset pricing.

**What we have not found** is the firm-level, financial-statement version of the same analysis. That would trace how an aggregate AI shock moves SG&A, revenue per employee, capex, and margins, using the same panel methods that established how interest rates move corporate investment. Firm-level studies of AI and fundamentals exist, but a November 2026 search found none with this design (see "The gap" in Part 3).

Three caveats before borrowing the toolkit wholesale:

1. **Cross-firm comparisons only show relative effects.** They tell you how exposed firms move compared with unexposed firms. They cannot tell you whether AI raised or lowered every firm at once. Macroeconomists call this the "missing intercept" problem. If AI lifts all firms equally, a cross-sectional design shows nothing.
2. **AI differs from standard macro shocks in at least six ways** (Part 4). Each changes the design.
3. **AI contaminates the macro controls themselves.** AI capex has boosted GDP and possibly long-term interest rates. If you "control for macro conditions," you remove part of the AI effect along with them.

---

## Part 1: What is widely accepted about macro effects on companies

The table summarizes the consensus findings for each type of shock. The notes that follow it mark where the consensus ends and the disputes begin.

| Shock | Accepted firm-level effect | Who is most affected | Key references |
|---|---|---|---|
| **Monetary tightening** | Investment, sales, and hiring fall, with lags of several quarters; tightening hits harder than easing helps | Firms with financial frictions: small, young, highly leveraged, distressed, floating-rate borrowers | Gertler & Gilchrist 1994; Kashyap, Stein & Wilcox 1993; Bernanke & Gertler 1995; Ottonello & Winberry 2020; Cloyne et al. 2023; Ippolito, Ozdagli & Perez-Orive 2018; Perez-Orive & Timmer 2023 (the asymmetry) |
| **Business cycle / demand** | Sales and earnings move with GDP; operating leverage makes earnings swing more than sales | Makers of durable goods and capital goods; construction | Gomes, Kogan & Yogo 2009 (durable goods only; the operating-leverage, capital-goods and construction claims still need a source) |
| **Uncertainty** | Firms pause hiring and investment, because waiting keeps their options open | Firms with irreversible investment | Bloom 2009; Baker, Bloom & Davis 2016 |
| **Energy price** | Costs and demand shift, and the effect depends on *why* oil prices moved | Energy-intensive industries | Hamilton 1983; Kilian 2009 |
| **Trade competition** | Exposed firms cut employment and innovation | Manufacturers facing import competition | Autor, Dorn & Hanson 2013; Pierce & Schott 2016; Autor et al. 2020 |
| **Tax incentives** | Investment responds strongly to depreciation incentives | Small and cash-constrained firms | Zwick & Mahon 2017 |
| **Technology (general purpose)** | Diffusion is slow; firms must make complementary intangible investments first; measured productivity lags | Firms with strong management and organizational capacity | David 1990; Bresnahan & Trajtenberg 1995; Brynjolfsson & Hitt 2003; Bloom, Sadun & Van Reenen 2012; Brynjolfsson, Rock & Syverson 2021 |
| **Automation** | Employment falls in exposed labor markets; adopting firms grow while their competitors shrink | Routine-task industries | Acemoglu & Restrepo 2020; Acemoglu, Lelarge & Restrepo 2020; Koch, Manuylov & Smolka 2021 |

### Where the consensus ends

**Monetary policy: which firms respond most is disputed.** Everyone agrees the response varies across firms. They disagree about the dimension that matters:
- Small or financially constrained firms (Gertler & Gilchrist 1994)
- Firms with *low* default risk (Ottonello & Winberry 2020)
- Young firms that pay no dividends (Cloyne et al. 2023)
- Distressed firms (Perez-Orive & Timmer 2023, a Federal Reserve note; the result is for tightening shocks)

A recent CEPR paper estimates the full distribution of firm investment responses (Drechsel, Lewis, Melcangi & Pilossoph 2026). It finds that most firms barely respond in most periods, and that observable firm characteristics explain little of the variation. That limits how cleanly you can strip macro effects out of firm data.

**Technology shocks: the short-run effect on hours worked is contested.** Galí (1999) and Basu, Fernald & Kimball (2006) find that good technology shocks can *reduce* hours worked in the short run. Others dispute this.

**News versus realization.** Stock prices move on technology news years before productivity changes (Beaudry & Portier 2006). This matters directly for AI: valuations moved in November 2022, but financial statements will lag.

**Intangibles are mismeasured.** Investment in software, data, training, and process redesign is mostly expensed rather than capitalized. As a result it shows up as SG&A or R&D expense, not investment. Corrado, Hulten & Sichel (2009) show the national-accounts version: most intangible investment is left out of measured GDP. Finance researchers correct for this by capitalizing all of SG&A (Eisfeldt & Papanikolaou 2013) or 30% of SG&A together with all of R&D (Peters & Taylor 2017).

---

## Part 2: How macroeconomists study macro effects on companies

The workflow has two stages. First you identify the shock: an unanticipated change that isn't itself a reaction to the economy. Then you estimate how that shock spreads to outcomes. Ramey (2016) is the master survey of both stages.

### Stage A: Identify the shock

| Method | Idea | Canonical examples |
|---|---|---|
| **Narrative** | Read the historical record to isolate policy changes made for reasons unrelated to current conditions | Romer & Romer 2004 (monetary), 2010 (tax) |
| **High-frequency** | Measure the market-price change in a narrow window, often 30 minutes, around an announcement | Kuttner 2001; Gürkaynak, Sack & Swanson 2005; Gertler & Karadi 2015; Nakamura & Steinsson 2018; Bauer & Swanson 2023 |
| **Structural VAR** | Fit a system of macro variables, then impose theory-based restrictions to separate the shocks | Sims 1980 (the VAR itself); Christiano, Eichenbaum & Evans 1999 (the restrictions) |
| ↳ sign restrictions | The shock must move certain variables in certain directions | Uhlig 2005 |
| ↳ long-run restrictions | Only supply shocks permanently affect output (Blanchard & Quah 1989); only technology permanently affects productivity (Galí 1999) | Blanchard & Quah 1989; Galí 1999 |
| **External instruments** | Use a narrative or high-frequency series as an instrument inside a VAR | Stock & Watson 2018 |
| **Text and measurement** | Build the shock from counts of books, patents, or news articles | Alexopoulos 2011; Kelly et al. 2021; Baker, Bloom & Davis 2016 |
| **Relative prices** | Investment-specific technology shows up as a falling quality-adjusted price of equipment | Greenwood, Hercowitz & Krusell 1997 |

### Stage B: Estimate how the shock spreads

**1. Impulse responses.** These trace an outcome's path over the quarters after a shock. Two estimation methods are standard: VARs, and local projections (Jordà 2005). The two estimate the same population object (Plagborg-Møller & Wolf 2021). Local projections are easier to run on firm panels.

**2. Firm-level panel local projections.** This is the workhorse for "macro effects on firms." For each horizon *h*, regress the firm's outcome change on the shock interacted with a firm characteristic, plus firm and time fixed effects:

```
y(i, t+h) − y(i, t−1) = α_i + γ_t + β_h · (Shock_t × Characteristic_i) + controls + ε
```

The time fixed effect absorbs the economy-wide effect. β_h measures how much *more* firms with the characteristic respond. This is how researchers established that leverage, age, and default risk shape monetary transmission (Ottonello & Winberry 2020; Cloyne et al. 2023).

**3. Exposure (shift-share) designs.** Here the shock is aggregate, but each unit's exposure is built from its pre-existing composition: industry mix, occupation mix, import exposure. Prominent applications include the China shock (Autor, Dorn & Hanson 2013) and robots (Acemoglu & Restrepo 2020). The methods literature covers this design in detail:
- Goldsmith-Pinkham, Sorkin & Swift 2020: identification from initial shares
- Borusyak, Hull & Jaravel 2022: identification from shocks
- Adão, Kolesár & Morales 2019: inference
- Callaway, Goodman-Bacon & Sant'Anna 2024: when treatment is continuous, comparing effects across doses needs a stronger parallel-trends assumption

**4. Asset pricing.** These methods measure macro sensitivity through stock prices:
- Firm betas to macro factors (Chen, Roll & Ross 1986)
- Event studies around announcements (Bernanke & Kuttner 2005)
- Cash-flow betas, which measure how a firm's *fundamentals* move with aggregate news (Campbell, Polk & Vuolteenaho 2010)

**5. Counterfactual construction.** Synthetic control builds a weighted combination of untreated units that tracks the treated unit before the shock (Abadie, Diamond & Hainmueller 2010). It's useful for single-company case studies, such as Chegg after ChatGPT.

### The caveat every macroeconomist knows: the missing intercept

Panel designs with time fixed effects identify *relative* effects only. Turning a relative effect into an aggregate one requires extra assumptions or a general-equilibrium model (Nakamura & Steinsson 2018, JEP; Chodorow-Reich 2020; Wolf 2023).

For AI this matters more than for monetary policy. The robots literature shows what can happen: adopting firms grow while their competitors shrink. A cross-sectional comparison then shows a large winner-versus-loser gap while the aggregate effect is small, zero, or unknown.

---

## Part 3: What transfers directly to AI

Every element of the monetary-policy design has an AI counterpart:

| Monetary-policy element | AI counterpart |
|---|---|
| Monetary shock series (Bauer–Swanson surprises) | AI news shock series |
| Firm characteristic (leverage, age) | Pre-2022 AI exposure: occupation mix, industry, published firm measures |
| Outcome (investment, employment) | Financial-statement ratios: SG&A/revenue, revenue per employee, capex/revenue, gross margin |
| Event window around an FOMC meeting | Event window around a frontier model release |

### Existing work that has already made the transfer

- **High-frequency event study.** Eisfeldt, Schubert & Zhang (2023) measure returns in the two weeks after ChatGPT's release for firms with different workforce exposure. This is the AI analog of a high-frequency monetary study.
- **AI betas.** Borri, Liu & Tsyvinski (2026, arXiv 2606.30583) estimate each firm's sensitivity to an AI factor built from realized token consumption, not from news. They find that firms with high AI exposure earn higher future returns. They also find the AI shock is distinct from the investment-specific technology shock, and that returns react strongly around frontier model releases.
- **Structural VAR plus local projections.** Pagliari (2026) does the following:
  1. Builds a daily long–short AI equity factor.
  2. Identifies an AI news shock in a Bayesian VAR, using sign restrictions, magnitude restrictions, and narrative restrictions around AI events.
  3. Traces the shock's effect with monthly local projections.

  In the US, orders for core capital goods start rising about eight months after a positive AI news shock and peak at about month 29. Pagliari explicitly warns against reading good AI news as a conventional positive supply shock. Pagliari cites Gazzani & Natoli (2026) as the closest prior work, which uses a patent-based measure.

### The gap

The shock-style studies (Borri, Liu & Tsyvinski; Pagliari; Gazzani & Natoli) stop at stock returns or macro aggregates. Firm-level work on AI and fundamentals exists, but with different designs:

- **Eisfeldt, Schubert & Zhang.** Their January 2026 revision examines firms' labor demand and profitability after ChatGPT's release. It is a single-event comparison, not a shock series.
- **David, de Souza & Schommer (2026).** They run firm-level local projections on Compustat employment, revenue, capital and productivity. The treatment is the firm's own AI patent value, not an aggregate shock interacted with exposure. This is the closest method.
- **Babina, Fedyk, He & Hodson (2024) and Babina, He & Jiang (2026).** They relate firm outcomes to the firm's own AI investment or hiring.

A search in November 2026 found no paper that inserts an aggregate AI shock series into the panel local projection above, interacted with pre-shock exposure, with financial-statement line items as outcomes. The search was four queries. Treat the gap as not yet contradicted, not as proven.

---

## Part 4: What AI does differently

### 1. There is no discrete announcement

The Fed meets on a schedule, so a monetary surprise can be measured in a 30-minute window. AI arrives as a stream of model releases, price cuts, benchmark results, enterprise launches, and regulatory news. Much of it is anticipated, and none of it is cleanly timed.

**Design response:** construct the shock from one or more of these sources:
- **Market data:** an AI factor, or returns on a portfolio long high-exposure firms and short low-exposure firms, measured around release dates.
- **Text:** news counts, patents, or job-posting language.
- **Prices:** the falling price per token or per unit of benchmark capability. This is the AI version of the falling relative price of equipment in Greenwood, Hercowitz & Krusell.

Use several and check whether they agree.

### 2. The shock is permanent and cumulative

The effect of a rate surprise decays, so its impulse response returns to zero. A technology shock persists, and with a J-curve its measured sign can flip: measured productivity is understated first, while firms invest in unmeasured complements, and the gains show up later (Brynjolfsson, Rock & Syverson 2021; McElheran et al. 2025 on manufacturing AI).

**Design response:** use long horizons, at least 16 to 20 quarters. Expect a response that doesn't revert to zero. Consider long-run restrictions in the style of Galí for the aggregate version. Don't read an early negative coefficient as "AI hurts margins."

### 3. Adoption is a choice

A rate hike hits every borrower whether it wants the hit or not. AI affects a firm only if the firm adopts it, and the firms that adopt are a selected group.

**Design response:** interact the shock with *exposure*, not adoption. That gives an intent-to-treat estimate. If you want effects of actual adoption, instrument it. Babina, Fedyk, He & Hodson (2024) instrumented AI investment with firms' earlier hiring ties to universities that were historically strong in AI research.

### 4. One shock with opposite effects

AI hits three groups of firms in three different ways:
- **Builders** get a positive *demand* shock from the investment boom.
- **Adopters** get a *supply* shock: productivity and cost.
- **Disrupted firms** get a negative demand shock.

The demand shock is already large enough to matter at the national level. Estimates of AI investment's contribution to US GDP growth vary widely with definitions and with how imported hardware is treated.

**Design response:** estimate separate responses by channel. A pooled β averages positive and negative effects toward zero.

### 5. The investment is mostly invisible in the accounts

Adopters invest mainly in organization capital: process redesign, data, training, internal tools. Accounting expenses almost all of it. Early on, that investment depresses reported margins and inflates SG&A, the opposite of the "AI cuts costs" story, even when the investment is paying off. Babina, He & Jiang (2026) find AI-investing firms build organization capital, which they measure from workers' job descriptions.

**Design response:** build an adjusted series that capitalizes all of R&D and 30% of SG&A (the Peters & Taylor method). Run every outcome both raw and adjusted. The gap between the two is itself a finding.

### 6. Reallocation dominates

If AI mainly shifts market share from non-adopters to adopters, cross-sectional designs will show large relative effects. Those relative effects say nothing about the aggregate.

**Design response:** report within-industry relative effects and industry-level totals separately. Don't add the cross-sectional β up into an economy-wide claim. If you need an aggregate number, frame it with a model (Wolf 2023).

### Plus: AI arrived during an unusual monetary shock

The 2022–23 tightening came unusually fast and started from near-zero rates. High AI exposure correlates with the traits that make firms sensitive to interest rates. That calls for a horse race: estimate the AI and monetary channels *in the same regression* (Part 5).

---

## Part 5: A concrete specification

### The horse-race panel local projection

For firm *i*, quarter *t*, horizon *h* = 0…16:

```
y(i,t+h) − y(i,t−1) = α_i + γ_(sector,t)
                     + β_h · (AIShock_t × AIExposure_i)
                     + Σ_m θ_(m,h) · (MacroShock_(m,t) × Z_(m,i))
                     + ε
```

| Term | Contents | What it captures |
|---|---|---|
| `AIShock_t` | Quarterly AI news shock (constructed as in Part 4.1) | AI news in quarter *t* |
| `AIExposure_i` | Measured before 2020 | How exposed the firm is to AI |
| `MacroShock_m` | Bauer–Swanson monetary surprises, the Baker–Bloom–Davis uncertainty index, Kilian oil shocks | Known macro shocks |
| `Z_m` | Leverage, distress, firm age, equity duration, durables share, R&D intensity, 2021 hiring growth | The traits that literature says govern each macro shock's transmission |
| `γ_(sector,t)` | Sector-by-quarter fixed effects | Anything hitting a whole sector in a quarter, including aggregate AI effects |

β_h is the relative response of exposed firms to AI news, net of the known macro channels.

### Code sketch

```python
import pandas as pd
import pyfixest as pf

# panel: firm-quarter rows (cik, t, sector, y), where y is e.g. sga_share
# shocks: quarterly series indexed by t: ai_shock, mp_shock (e.g., Bauer–Swanson)
# chars: pre-2020, time-invariant firm traits: ai_exp, leverage, distress, rnd_intensity

df = (panel.merge(shocks, on="t")
           .merge(chars, on="cik")
           .sort_values(["cik", "t"]))

df["ai_x"] = df.ai_shock * df.ai_exp
df["mp_lev"] = df.mp_shock * df.leverage
df["mp_dis"] = df.mp_shock * df.distress
df["mp_rnd"] = df.mp_shock * df.rnd_intensity

g = df.groupby("cik")["y"]
irf = []
for h in range(17):
    df["dy"] = g.shift(-h) - g.shift(1)
    fit = pf.feols(
        "dy ~ ai_x + mp_lev + mp_dis + mp_rnd | cik + sector^t",
        data=df,
        vcov={"CRV1": "cik+t"},  # shocks are aggregate, so cluster by time as well as firm
    )
    irf.append({"h": h,
                "ai_b": fit.coef()["ai_x"], "ai_se": fit.se()["ai_x"],
                "mp_b": fit.coef()["mp_lev"], "mp_se": fit.se()["mp_lev"]})
irf = pd.DataFrame(irf)
```

The firm-trait main effects aren't in the formula because the firm fixed effects absorb them. Only the interactions are identified.

### Data gotchas for quarterly XBRL

- **Q4 isn't filed separately.** The 10-K reports the full year, so Q4 = annual − (Q1 + Q2 + Q3).
- **10-Q cash flow statements are year-to-date.** Difference consecutive quarters to get single-quarter flows. This affects capex, buybacks, and operating cash flow.
- **Flows are seasonal.** Use four-quarter changes, or add quarter-of-year fixed effects.
- **Power is limited.** The AI shock series has meaningful variance only from late 2022, which gives roughly 15 post-shock quarters. Small AI news shocks before 2022, such as GPT-3, provide useful variation and act as a natural placebo period.

---

## Part 6: What would show AI is "doing something different"

Each of these is a testable signature that separates AI from known macro shocks.

1. **Sign reversal against the macro prediction.** Using pre-2020 sensitivities, predict each firm's 2023–26 capex from the realized path of interest rates and demand. Rate-sensitive, long-duration firms should have cut capex. AI builders roughly doubled it. The gap between predicted and actual is a direct measure of the AI effect on builders.
2. **A different response shape.** Monetary impulse responses are hump-shaped and revert. An AI response that keeps growing at long horizons is a different kind of shock.
3. **A different line-item fingerprint.** Rate shocks hit capex and hiring broadly. AI should hit specific lines in specific exposure groups:
   - sales and marketing
   - the support portion of cost of revenue
   - G&A

   Those changes should be partly offset by capitalized-SG&A investment.
4. **Residual explanatory power.** After all the macro-shock × trait interactions are included, AI exposure still explains post-2022 variation.
5. **Placebo in past tightening cycles.** Apply today's exposure measure to the 2004–06 and 2015–18 hiking cycles. If high-exposure firms diverged then too, the post-2022 divergence is probably rates, not AI.

---

## Part 7: Charts suited to the macro framing

1. **AI versus monetary impulse responses.** Plot β_h and θ_h for the same outcome on one chart, with horizon in quarters on the x-axis and confidence bands. This puts the footprint of AI next to the footprint of interest rates.
2. **Predicted versus actual fan chart.** For builders' capex, show a band of what macro sensitivities predicted, with the actual line breaking out of it.
3. **Decomposition bar.** Split each cohort's post-2022 change in a metric into four parts: explained by macro channels, explained by AI exposure, sector-wide, and unexplained.
4. **Raw versus intangible-adjusted margins.** Plot the two series for high-exposure adopters. The wedge between them is the organization-capital investment that the accounts hide.

---

## Reference lineage

### Surveys and identification overviews
- Ramey, V. (2016). "Macroeconomic Shocks and Their Propagation." *Handbook of Macroeconomics* 2.
- Nakamura, E. & Steinsson, J. (2018). "Identification in Macroeconomics." *Journal of Economic Perspectives* 32(3).
- Christiano, L., Eichenbaum, M. & Evans, C. (1999). "Monetary Policy Shocks: What Have We Learned and to What End?" *Handbook of Macroeconomics* 1.

### Shock identification
- Sims, C. (1980). "Macroeconomics and Reality." *Econometrica*.
- Blanchard, O. & Quah, D. (1989). "The Dynamic Effects of Aggregate Demand and Supply Disturbances." *AER*.
- Kuttner, K. (2001). "Monetary Policy Surprises and Interest Rates: Evidence from the Fed Funds Futures Market." *Journal of Monetary Economics*.
- Romer, C. & Romer, D. (2004). "A New Measure of Monetary Shocks: Derivation and Implications." *AER*.
- Gürkaynak, R., Sack, B. & Swanson, E. (2005). "Do Actions Speak Louder Than Words? The Response of Asset Prices to Monetary Policy Actions and Statements." *International Journal of Central Banking*.
- Uhlig, H. (2005). "What Are the Effects of Monetary Policy on Output? Results from an Agnostic Identification Procedure." *Journal of Monetary Economics*.
- Romer, C. & Romer, D. (2010). "The Macroeconomic Effects of Tax Changes: Estimates Based on a New Measure of Fiscal Shocks." *AER*.
- Gertler, M. & Karadi, P. (2015). "Monetary Policy Surprises, Credit Costs, and Economic Activity." *AEJ: Macroeconomics*.
- Nakamura, E. & Steinsson, J. (2018). "High-Frequency Identification of Monetary Non-Neutrality: The Information Effect." *QJE*.
- Stock, J. & Watson, M. (2018). "Identification and Estimation of Dynamic Causal Effects in Macroeconomics Using External Instruments." *Economic Journal*.
- Bauer, M. & Swanson, E. (2023). "A Reassessment of Monetary Policy Surprises and High-Frequency Identification." *NBER Macroeconomics Annual 2022*, vol. 37.

### Estimation
- Jordà, Ò. (2005). "Estimation and Inference of Impulse Responses by Local Projections." *AER*.
- Plagborg-Møller, M. & Wolf, C. (2021). "Local Projections and VARs Estimate the Same Impulse Responses." *Econometrica*.
- Abadie, A., Diamond, A. & Hainmueller, J. (2010). "Synthetic Control Methods for Comparative Case Studies: Estimating the Effect of California's Tobacco Control Program." *JASA*.
- Adão, R., Kolesár, M. & Morales, E. (2019). "Shift-Share Designs: Theory and Inference." *QJE*.
- Goldsmith-Pinkham, P., Sorkin, I. & Swift, H. (2020). "Bartik Instruments: What, When, Why, and How." *AER*.
- Borusyak, K., Hull, P. & Jaravel, X. (2022). "Quasi-Experimental Shift-Share Research Designs." *Review of Economic Studies*.
- Callaway, B., Goodman-Bacon, A. & Sant'Anna, P. (2024). "Difference-in-Differences with a Continuous Treatment." NBER Working Paper 32117.

### Aggregation (the missing intercept)
- Chodorow-Reich, G. (2020). "Regional Data in Macroeconomics: Some Advice for Practitioners." *Journal of Economic Dynamics and Control*.
- Wolf, C. (2023). "The Missing Intercept: A Demand Equivalence Approach." *AER*.

### Monetary transmission to firms
- Kashyap, A., Stein, J. & Wilcox, D. (1993). "Monetary Policy and Credit Conditions: Evidence from the Composition of External Finance." *AER*.
- Gertler, M. & Gilchrist, S. (1994). "Monetary Policy, Business Cycles, and the Behavior of Small Manufacturing Firms." *QJE*.
- Bernanke, B. & Gertler, M. (1995). "Inside the Black Box: The Credit Channel of Monetary Policy Transmission." *JEP*.
- Bernanke, B. & Kuttner, K. (2005). "What Explains the Stock Market's Reaction to Federal Reserve Policy?" *Journal of Finance*.
- Ippolito, F., Ozdagli, A. & Perez-Orive, A. (2018). "The Transmission of Monetary Policy Through Bank Lending: The Floating Rate Channel." *Journal of Monetary Economics*.
- Ottonello, P. & Winberry, T. (2020). "Financial Heterogeneity and the Investment Channel of Monetary Policy." *Econometrica*.
- Cloyne, J., Ferreira, C., Froemel, M. & Surico, P. (2023). "Monetary Policy, Corporate Finance, and Investment." *Journal of the European Economic Association*.
- Perez-Orive, A. & Timmer, Y. (2023). "Distressed Firms and the Large Effects of Monetary Policy Tightenings." FEDS Notes, Board of Governors of the Federal Reserve System, June 23.
- Drechsel, T., Lewis, D., Melcangi, D. & Pilossoph, L. (2026). "The Investment Channel of Monetary Policy: Disentangling Firm Heterogeneity." CEPR Discussion Paper 22000.
- Gormsen, N. & Lazarus, E. (2023). "Duration-Driven Returns." *Journal of Finance*.

### Other macro shocks
- Hamilton, J. (1983). "Oil and the Macroeconomy since World War II." *JPE*.
- Chen, N., Roll, R. & Ross, S. (1986). "Economic Forces and the Stock Market." *Journal of Business*.
- Bloom, N. (2009). "The Impact of Uncertainty Shocks." *Econometrica*.
- Gomes, J., Kogan, L. & Yogo, M. (2009). "Durability of Output and Expected Stock Returns." *JPE*.
- Kilian, L. (2009). "Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market." *AER*.
- Campbell, J., Polk, C. & Vuolteenaho, T. (2010). "Growth or Glamour? Fundamentals and Systematic Risk in Stock Returns." *Review of Financial Studies*.
- Autor, D., Dorn, D. & Hanson, G. (2013). "The China Syndrome: Local Labor Market Effects of Import Competition in the United States." *AER*.
- Baker, S., Bloom, N. & Davis, S. (2016). "Measuring Economic Policy Uncertainty." *QJE*.
- Pierce, J. & Schott, P. (2016). "The Surprisingly Swift Decline of US Manufacturing Employment." *AER*.
- Zwick, E. & Mahon, J. (2017). "Tax Policy and Heterogeneous Investment Behavior." *AER*.
- Autor, D., Dorn, D., Hanson, G., Pisano, G. & Shu, P. (2020). "Foreign Competition and Domestic Innovation: Evidence from US Patents." *AER: Insights*.

### Technology, general-purpose technologies, and intangibles
- David, P. (1990). "The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox." *AER Papers & Proceedings*.
- Bresnahan, T. & Trajtenberg, M. (1995). "General Purpose Technologies: 'Engines of Growth'?" *Journal of Econometrics*.
- Greenwood, J., Hercowitz, Z. & Krusell, P. (1997). "Long-Run Implications of Investment-Specific Technological Change." *AER*.
- Galí, J. (1999). "Technology, Employment, and the Business Cycle: Do Technology Shocks Explain Aggregate Fluctuations?" *AER*.
- Brynjolfsson, E. & Hitt, L. (2003). "Computing Productivity: Firm-Level Evidence." *Review of Economics and Statistics*.
- Basu, S., Fernald, J. & Kimball, M. (2006). "Are Technology Improvements Contractionary?" *AER*.
- Beaudry, P. & Portier, F. (2006). "Stock Prices, News, and Economic Fluctuations." *AER*.
- Corrado, C., Hulten, C. & Sichel, D. (2009). "Intangible Capital and U.S. Economic Growth." *Review of Income and Wealth*.
- Alexopoulos, M. (2011). "Read All About It!! What Happens Following a Technology Shock?" *AER*.
- Bloom, N., Sadun, R. & Van Reenen, J. (2012). "Americans Do IT Better: US Multinationals and the Productivity Miracle." *AER*.
- Eisfeldt, A. & Papanikolaou, D. (2013). "Organization Capital and the Cross-Section of Expected Returns." *Journal of Finance*.
- Kogan, L., Papanikolaou, D., Seru, A. & Stoffman, N. (2017). "Technological Innovation, Resource Allocation, and Growth." *QJE*.
- Peters, R. & Taylor, L. (2017). "Intangible Capital and the Investment-q Relation." *Journal of Financial Economics*.
- Acemoglu, D. & Restrepo, P. (2020). "Robots and Jobs: Evidence from US Labor Markets." *JPE*.
- Acemoglu, D., Lelarge, C. & Restrepo, P. (2020). "Competing with Robots: Firm-Level Evidence from France." *AEA Papers & Proceedings*.
- Brynjolfsson, E., Rock, D. & Syverson, C. (2021). "The Productivity J-Curve: How Intangibles Complement General Purpose Technologies." *AEJ: Macroeconomics*.
- Kelly, B., Papanikolaou, D., Seru, A. & Taddy, M. (2021). "Measuring Technological Innovation over the Long Run." *AER: Insights*.
- Koch, M., Manuylov, I. & Smolka, M. (2021). "Robots and Firms." *Economic Journal*.
- McElheran, K., Yang, M.-J., Kroff, Z. & Brynjolfsson, E. (2025). "The Rise of Industrial AI in America: Microfoundations of the Productivity J-curve(s)." US Census Bureau, CES-WP-25-27.

### AI treated as a shock
- Eisfeldt, A., Schubert, G. & Zhang, M. (2023). "Generative AI and Firm Values." NBER WP 31222, revised January 2026.
- Babina, T., Fedyk, A., He, A. & Hodson, J. (2024). "Artificial Intelligence, Firm Growth, and Product Innovation." *Journal of Financial Economics* 151.
- Borri, N., Liu, Y. & Tsyvinski, A. (2026). "The Cross-Section of Stock Returns and AI Exposure." arXiv:2606.30583.
- Pagliari, M. S. (2026). "Do Markets Dream of Artificial Intelligence? Macroeconomic Effects and International Spillovers of AI News Shocks." De Nederlandsche Bank Working Paper No. 871.
- Gazzani, A. G. & Natoli, F. (2026). "The Macroeconomic Effects of AI Technology Shocks." Banca d'Italia Temi di discussione No. 1542.
- David, de Souza & Schommer (2026). "Firm Growth from the Artificial Intelligence Boom." Chicago Fed Letter 518.
- Babina, T., He, A. & Jiang, R. (2026). "Canaries in the Gold Mine: Early Productivity Gains from Artificial Intelligence Creating Organization Capital." NBER WP 35684.

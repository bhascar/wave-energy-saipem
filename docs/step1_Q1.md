Per tenere il deck snello e professionale, la divisione migliore è lasciare tutta la **metodologia, le formule e l'interpretazione dettagliata grafico per grafico nella Technical Appendix**, mentre nel **Main Deck (User Needs)** entrano solo i numeri chiave e le implicazioni strategiche per Saipem (*"so what?"*).

---

## 1. Main Deck — Bisogni del Cliente (Saipem)

Per la slide di apertura dello Step 1, l'accoppiata più efficace è **`q1_volume.png`** (Cina vs fuori Cina) affiancata a una mini-tabella con i 3 CAGR principali (lasciando `q1_total.png`, `q1_wave_vs_all.png` e `q1_growth_path.png` in appendice, oppure inserendo `q1_growth_path.png` al posto della tabella).

**Slide Title (Action Title):**

> **Wave energy is a niche sector (9,170 families) whose post-2009 growth is entirely China-driven, while Western patenting has halved**

**Key Takeaways (testo della slide):**

> * **A small, volatile market after an early hype wave:** Wave energy totals **9,170 DOCDB families** (2000–2022). During the 2000–2009 boom, it grew nearly **10× faster** than global patenting (**+17.9%** vs. **+1.8%** CAGR), expanding from 106 to 466 families/year.
> * **Sharp slowdown relative to global innovation since 2009:** Between 2009 and 2022, sector growth decelerated to **+2.2% CAGR**—roughly one-third the pace of all global patents (**+6.7% CAGR**)—peaking in 2020 before easing to 619 families in 2022.
> 
> 
> * **Two opposite trajectories behind the headline curve:** Filings **outside China** peaked in 2009 (356 families) and **halved by 2022** (178 families; **-5.2% CAGR**). Meanwhile, filings **in China** surged from 7 families in 2000 (6.6% of annual volume) to 441 in 2022 (**71.2%**), overtaking the rest of the world in 2014.
> 
> 
> * **What it means for Saipem:** Wave energy is **not** a crowded, high-momentum race in Europe or the US. Western patent contraction signals commercial shakeout and capital discipline—creating a **buyer's market** where Saipem can scout proven IP or distressed niche developers without paying hype-cycle premiums, while avoiding over-interpreting Chinese domestic volume as global competition *(see Appendix A.X)*.
> 
> 

**Footnote della slide:**

> *Source: PATSTAT Global (PROD), 9,170 wave energy DOCDB families vs. global invention-patent families (`ipr_type = 'PI'`), earliest priority years 2000–2022 (2023–2025 excluded due to 18-month publication lag). See Appendix A.X for formulas and full benchmark.*

---

## 2. Technical Appendix — Report Tecnico (Q1: Sector Size & Growth Dynamics)

> ### 1.1 Sector Size, Growth Trajectory, and Global Benchmark
> 
> 
> #### 1. Methodology and Data Hygiene
> 
> 
> To measure the scale and maturity of the wave energy patent landscape without double-counting multi-office filings, we use the **DOCDB patent family** as our unit of analysis across the canonical Step 0 dataset (**9,170 families**). Each family is anchored to its **earliest priority year** (`family_year`), which best approximates the actual timing of invention rather than administrative grant dates.
> Three methodological safeguards ensure analytical consistency:
> * **Truncation-bias control:** Patent applications are published 18 months after earliest priority. Accordingly, the observation window is cut off at **2000–2022**, excluding 2023–2025 to prevent artificial end-of-series drops caused by unpublished filings.
> * **China vs. ex-China decomposition:** Because post-2010 patent surges in clean energy are heavily influenced by Chinese domestic filing incentives, each family is partitioned into *filed in China* (at least one application at `CN`) vs. *not filed in China* (no `CN` filing).
> * **Clean global benchmark (`all patents`):** To evaluate whether wave energy grew faster or slower than overall patenting activity, we extracted all invention-patent families worldwide (`TLS201_APPLN`, `ipr_type = 'PI'`) from PATSTAT Global (`PROD`). Dummy/placeholder records (`appln_id >= 900000000`, `earliest_filing_year = 9999`) were excluded, and each `docdb_family_id` was first collapsed to a single earliest filing year via `MIN(earliest_filing_year)` before counting families per year—preventing multi-year family double-counting.
> 
> 
> #### 2. Formulas
> 
> 
> Growth dynamics are quantified using two complementary metrics:
> 1. **Compound Annual Growth Rate (CAGR)** between start year $t_0$ and end year $t_1$, measuring annualized velocity across distinct market regimes (2000–2009 boom, 2009–2022 post-peak phase, and 2000–2022 full window):
> 
> $$\text{CAGR}(t_0, t_1) = \left( \frac{N_{t_1}}{N_{t_0}} \right)^{\frac{1}{t_1 - t_0}} - 1$$
> 
> 
> 2. **Normalized Total Growth since 2000 (%)**, used to compare series operating at different orders of magnitude ($10^2$ wave energy families vs. $10^6$ global families) on a common vertical axis starting at $0\%$ in the base year 2000:
> 
> $$g(t) = \left( \frac{N_t}{N_{2000}} - 1 \right) \times 100$$
> 
> 
> 
> *(Equivalently, the full-period volume multiplier is $M = N_{2022} / N_{2000} = 1 + g(2022)/100$.)*
> 
> 
> #### 3. Quantitative Summary
> 
> 
> | Series | 2000 | 2009 | 2022 | CAGR 2000–09 | CAGR 2009–22 | CAGR 2000–22 | 2022 / 2000 | Total Growth since 2000 (2022) |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | **Wave energy (all)** | 106 | 466 | 619 | **+17.9%** | **+2.2%** | **+8.4%** | **×5.8** | +484.0% |
> | **Wave energy (not in CN)** | 99 | 356 | 178 | **+15.3%** | **-5.2%** | **+2.7%** | **×1.8** | +79.8% |
> | **All patents (global)** | 800,986 | 941,216 | 2,196,024 | **+1.8%** | **+6.7%** | **+4.7%** | **×2.7** | +174.2% |
> 
> 
> #### 4. Interpretation of Charts and Tables
> 
> 
> * **Overall Volume Trajectory (`q1_total.png`):** Total annual output rose steeply from 106 families in 2000 to a first plateau around 466 families in 2009, fluctuated between 460 and 585 families throughout the 2010s, reached a historical peak in 2020 (nearly 700 families), and stood at 619 in 2022. Across the full 22-year span, wave energy expanded **×5.8** (+8.4% CAGR), confirming steady long-term accumulation within a relatively compact global niche.
> 
> 
> * **Structural Divergence: China vs. Rest of the World (`q1_volume.png`):** Disaggregating total volume reveals two opposing cycles. Outside China, patenting surged during the 2000–2009 clean-tech wave (+15.3% CAGR, peaking at 356 families in 2009) and then entered a sustained contraction (-5.2% CAGR), losing exactly **50.0%** of its annual output by 2022 (178 families)—reflecting high offshore CAPEX, early commercial failures (e.g., Pelamis, Aquamarine Power), and capital reallocation toward mature offshore wind. Conversely, filings including China climbed from 7 families in 2000 (6.6% of annual total) to 110 in 2009 (23.6%), overtook non-Chinese filings for the first time in 2014, and reached 441 families in 2022 (**71.2%** of annual volume).
> 
> 
> * **Benchmark vs. All Patents (`q1_wave_vs_all.png` & `q1_growth_path.png`):** Comparing absolute series side-by-side (`q1_wave_vs_all.png`) and on a normalized common axis (`q1_growth_path.png`, *Total growth since 2000 (%)*) clarifies two distinct phases:
> 1. **2000–2009 outperformance:** Wave energy jumped **+340%** (from 106 to 466) while global patenting grew only **+17.5%** (from 801k to 941k), outpacing the global benchmark by nearly an order of magnitude (+17.9% vs. +1.8% CAGR).
> 2. **2009–2022 reversal:** Global patenting accelerated sharply (+6.7% CAGR, reaching +174.2% cumulative growth in 2022). Wave energy's total curve remained visually *above* the global benchmark in 2022 (+484.0% vs. +174.2%) solely due to the cumulative lead built before 2009; on a period-specific basis, its growth rate (+2.2% CAGR) lagged global patenting by **4.5 percentage points per year**. *(Methodological note: on a linear normalized scale, equal vertical jumps after 2009 represent smaller percentage gains for a series already at a higher base; hence, CAGR values must be read alongside the chart to avoid overstating post-2009 momentum.)* Meanwhile, wave energy outside China fell below the global benchmark curve around 2016 and closed 2022 at just **+79.8%** vs. **+174.2%** for all patents.
> 
> 
> 
> 

---

## 3. Traccia parlata per il Pitch (~35 secondi)

> *"Let's start with market size and momentum. Wave energy is a compact niche of 9,170 patent families between 2000 and 2022. Between 2000 and 2009, the sector boomed—growing at nearly 18% a year, almost ten times faster than global patenting. After 2009, however, the story split in two: overall growth slowed to 2.2%—well behind global patenting at 6.7%—and patenting outside China actually halved, declining by 5% a year. All post-2009 volume growth has come from China, which now represents over 70% of annual filings. For Saipem, this is good news: the Western wave market is post-hype and uncrowded, making selective IP scouting far more attractive than entering an overheated race."*

---

Con questo hai chiuso in modo completo **Q1 (Size & Growth)**, **Q2/Q3 (Technology Mix)** e **Q4 (Geography)** dello Step 1. L'unico pezzetto rimasto dello Step 1 è **Q5 (Patent-heavy vs. Secrecy-heavy)** — un breve paragrafo qualitativo/strategico per valutare quanto i brevetti coprano davvero l'innovazione del wave energy rispetto al segreto industriale. Vuoi che lo scriviamo subito così archivi completamente lo Step 1?
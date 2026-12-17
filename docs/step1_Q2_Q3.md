I testi qui sotto sono pronti da incollare in **inglese** (coerenti con i notebook e le slide del corso), separati tra taglio executive per il board di **Saipem** (*Main Deck*) e documentazione rigorosa (*Technical Appendix*).

> **Due soli numeri da completare con l'output del tuo notebook:** i campi tra parentesi quadre `[...]` riguardano (1) la percentuale assorbita da `Y* + F05B` stampata dalla tua Cella 1 (`raw_tag_pct`) e (2) i delta `2000–2007 vs 2016–2022` della tua Cella 5 (che non mi hai ancora incollato). Tutto il resto è già allineato ai tuoi output definitivi.

---

## 1. Main Deck — Bisogni del Cliente (Saipem)

Per restare nel limite delle 20 slide, puoi usare **1 slide** (affiancando i grafici `q2_wec_subsystems.png` e `q2_prime_mover_arch.png`, lasciando la tabella CPC completa in Appendice) oppure **2 slide leggere** (una sul mix CPC/sottosistemi e una sullo zoom Prime Mover).

**Slide Title (Action Title):**

> **No single dominant design yet, but patenting converges on oscillating bodies and offshore balance-of-plant subsystems adjacent to Saipem**

**Key Takeaways (testo della slide):**

> * **Core mechanics dominate, with clear system-level adjacencies:** Once EPO climate tags are stripped out, hydraulic conversion (**F03B, 69.6%**) leads a highly concentrated core (top 8 CPC subclasses = **90.5%**), surrounded by marine structures (**B63B, 5.1%**), electrical generators (**H02K, 4.3%**), wind integration (**F03D, 3.9%**), and coastal engineering (**E02B, 3.4%**).
> * **Oscillating bodies lead a still-fragmented field:** Unlike mature offshore wind, wave energy remains pre-dominant-design—yet **Oscillating Body Converters** account for **55.9%** of all prime-mover families (**70.9%** of specifically classified architectures), with fixed-reaction designs (**40.6%**) outnumbering floating/self-reacting systems (**15.3%**) by **2.7×**, well ahead of direct-flow (**11.3%**), OWC (**8.5%**), and overtopping (**1.8%**).
> * **Subsystems mirror offshore engineering bottlenecks:** Beyond prime movers (**66.8%** of all families), innovation clusters in **structures, mooring & coastal works (10.4%)**, **electrical PTO (7.7%)**, **hybrid wind-wave platforms (7.5%)**, and **control (4.5%)**. Non-conventional **TENG/piezo** micro-harvesters (**3.0%**) remain a niche distinct from utility-scale power.
> * **What it means for Saipem:** High prime-mover fragmentation makes betting early on a single hull concept risky—whereas **mooring, marine structures, and hybrid wind-wave integration (18% combined footprint)** map directly onto Saipem's existing offshore engineering and subsea assets *(see Appendix A.X)*.
> 
> 

**Footnote della slide:**

> *Source: PATSTAT Global (PROD), 9,170 DOCDB families (2000–2022; 2023–2025 excluded for 18-month lag). Core CPC shares computed on 6,660 families with technical CPC codes (excluding EPO Y* tagging and F05B indexing schemes); prime-mover split on 6,129 families in F03B 13/14–24 (see Appendix A.X).*

---

## 2. Technical Appendix — Report Tecnico (Step 1: Technology Landscape)

Questo blocco integra direttamente la tua analisi qualitativa iniziale (tassonomia WEC e regola di precedenza CPC) con i risultati empirici puliti, includendo i riferimenti teorici chiave del corso (IRENA 2014; *dominant design* di Utterback & Abernathy, 1975).

> ### 1.X Technological Structure and Evolution of the Wave Energy Sector
> 
> 
> #### 1. Sector Architecture and Qualitative-First Mapping
> 
> 
> Wave energy encompasses technologies that harvest the kinetic and potential energy of surface waves and convert it into electricity or useful mechanical work. Unlike mature renewables such as wind—which have long converged onto a single dominant design (Utterback & Abernathy, 1975)—wave energy remains in a fluid, pre-dominant-design phase characterized by high architectural heterogeneity across shoreline, nearshore, and offshore regimes (IRENA, 2014).
> From a systems-engineering standpoint, a Wave Energy Converter (WEC) comprises four interdependent functional subsystems: **(i) structure and prime mover**, **(ii) foundation or mooring**, **(iii) Power Take-Off (PTO)** (air/hydraulic turbines, linear or rotary electrical generators, or non-conventional transducers), and **(iv) control and power-conditioning systems**, alongside **hybrid multi-platform architectures** integrating WECs with offshore wind turbines or breakwaters to share CAPEX.
> Following a *qualitative-first, patents-second* methodology, we mapped this architecture onto the Cooperative Patent Classification (CPC). The hydrodynamic core resides in the six wave-energy groups **F03B 13/14–24** (under F03B 13/12), which classify prime movers by physical and kinematic principle with higher granularity than standard industry taxonomies (distinguishing static OWC `13/142`, overtopping `13/144–147`, hydrostatic pressure differential `13/148`, fixed-reaction oscillating bodies `13/18`, floating/self-reacting bodies `13/20`, direct water flow `13/22`, and non-static pneumatic/OWC `13/24`). Crucially, CPC classification rules establish a **precedence rule**: when the core inventive contribution lies in an enabling subsystem rather than the hydrodynamic prime mover, the patent is classified in the dedicated technical subclass—such as electrical generators (`H02K`), electrostatic/triboelectric or piezoelectric transducers (`H02N 1–2`), control (`F03B 15/00`, `H02P 9/00`), power conditioning/storage (`H02J`), moorings and marine structures (`B63B 21/00`, `B63B 35/44`, `E02B 3/06`, `E02B 9/08`), or hybrid wind-wave systems (`F03D`).
> #### 2. Data Cleaning and Removal of EPO Tagging Bias
> 
> 
> Full compact CPC symbols were extracted from PATSTAT (`TLS224_APPLN_CPC` joined to `TLS201_APPLN`, filtering `ipr_type = 'PI'` and excluding dummy records `appln_id >= 900000000`) across all **9,170 DOCDB families** (2000–2022; 2023–2025 excluded due to the 18-month publication lag). Of these, **9,039 families** carry at least one CPC code, while **131 families (1.4%)** have no CPC assignment in PATSTAT.
> A critical methodological safeguard was required prior to computing technology shares: in raw CPC counts, EPO cross-cutting climate tags (`Y*`, mainly `Y02E 10/30` and `Y02A`) and secondary indexing schemes (`F05B`) absorbed **[inserire raw_tag_pct]%** of total fractional weight. Because `Y02E` tags are applied less systematically to non-European domestic filings (particularly post-2014 Chinese filings) and suffer from reclassification delays in recent years, retaining them creates an artificial post-2015 decline in `Y02E` that could be misread as genuine technological diversification. We therefore **stripped all `Y*` and `F05B` codes prior to fractional counting** (so that each remaining family's weights sum to 1 across its distinct technical categories). The resulting clean technical dataset covers **6,660 families** with core technical CPC codes (while 2,379 families carry exclusively `Y*`/`F05B` tags and 131 carry no CPC).
> #### 3. Empirical Results: Three-Level Technology Breakdown
> 
> 
> **Level 1 — Core CPC Subclass Concentration and Shift**
> Removing tagging artifacts reveals a far more concentrated technical core than raw counts suggest: the **top 8 subclasses account for 90.5%** of fractional family volume across 179 core subclasses.
> | CPC Subclass | Fractional Share | Official CPC Definition |
> | --- | --- | --- |
> | **F03B** | **69.6%** | Machines or engines for liquids |
> | **B63B** | **5.1%** | Ships or other waterborne vessels; equipment for shipping |
> | **H02K** | **4.3%** | Dynamo-electric machines |
> | **F03D** | **3.9%** | Wind motors |
> | **E02B** | **3.4%** | Hydraulic engineering |
> | **H02N** | **1.9%** | Electric machines not otherwise provided for (incl. TENG / piezoelectric) |
> | **H02J** | **1.2%** | Electric power networks; distribution and energy storage systems |
> | **F03G** | **1.1%** | Spring, weight, inertia or like motors; mechanical-power mechanisms N.O.P. |
> | **Other** *(171 subclasses)* | **9.5%** | All remaining technical subclasses |
> 
> 
> Over the three sub-periods (**2000–2007**, **2008–2015**, and **2016–2022**), **[inserire sintesi di 1–2 righe dalla tua Cella 5: es. `F03B` passa da X% a Y% (delta pp), mentre crescono/calano `H02N`, `F03D`, `B63B`, ecc.]**. Notably, removing `Y02E`/`F05B` surfaces three previously hidden engineering domains in the Top 8: non-conventional transducers (**H02N, 1.9%**), grid integration and power smoothing/storage (**H02J, 1.2%**), and inertial/pendulum mechanisms (**F03G, 1.1%**).
> **Level 2A — WEC Functional Subsystems**
> Mapping full CPC subgroups onto our systems-engineering taxonomy covers **6,422 families** (**70.0%** of all 9,170 families, and **96.4%** of the 6,660 core-CPC families). Within this set, **6,129 families (66.8%)** contain a prime-mover code (`F03B 13/14–24`), while **293 families** are pure subsystem innovations captured solely via the CPC precedence rule. Because a single family can innovate across multiple subsystems, presence percentages below are non-exclusive:
> | WEC Subsystem (CPC Prefix Mapping) | Families | % of All 9,170 Families |
> | --- | --- | --- |
> | **1. Prime mover** (`F03B 13/14–24`) | 6,129 | 66.8% |
> | **3. Structures, mooring & coastal** (`B63B 21/, 35/44`; `E02B 3/06, 9/08`) | 957 | 10.4% |
> | **2a. PTO — Electrical generators** (`H02K`) | 709 | 7.7% |
> | **5. Hybrid wind-wave platforms** (`F03D`) | 687 | 7.5% |
> | **4. Control & regulation** (`F03B 15/`; `H02P 9/`) | 409 | 4.5% |
> | **2b. PTO — TENG / Piezo transducers** (`H02N 1–2`) | 276 | 3.0% |
> 
> 
> Separating conventional electrical PTO (**H02K, 7.7%**) from triboelectric/piezoelectric harvesters (**H02N 1–2, 3.0%**) is essential for client relevance: `H02N` largely reflects low-power blue-energy micro-harvesting (e.g., autonomous marine sensors) rather than utility-scale power generation. Conversely, the substantial footprint in **structures/mooring (10.4%)** and **hybrid wind-wave systems (7.5%, 687 families)** signals growing engineering effort toward offshore survivability and infrastructure cost-sharing.
> **Level 2B — Prime Mover Architectures (`F03B 13/14–24`)**
> Zooming into the **6,129 families** carrying prime-mover codes—and removing parent-child dilution by dropping generic parent tags (`F03B 13/14`, `13/16`) whenever a family also holds a specific architectural subgroup—quantifies the balance among competing conversion concepts:
> | Prime Mover Architecture (CPC Group) | Fractional Families | Share of Prime Movers |
> | --- | --- | --- |
> | **Oscillating body — fixed reaction member** (`13/18`) | 2,491.0 | **40.6%** |
> | **General / parent node only** (`13/14`, `13/16`) | 1,295.0 | **21.1%** |
> | **Oscillating body — floating / self-reacting** (`13/20`) | 937.9 | **15.3%** |
> | **Direct water flow** (`13/22`) | 693.6 | **11.3%** |
> | **OWC & pneumatic** (`13/142`, `13/24`) | 521.8 | **8.5%** |
> | **Overtopping** (`13/144–147`) | 109.3 | **1.8%** |
> | **Hydrostatic pressure differential** (`13/148`) | 80.4 | **1.3%** |
> 
> 
> Two findings stand out. First, **Oscillating Body Converters dominate patenting**: combining `13/18` and `13/20` yields **55.9%** of all prime-mover families (**70.9%** of families assigned to a specific architecture), whereas **OWC (8.5%)** and **overtopping (1.8%)** play a far smaller patenting role than their prominence in early demonstration literature. Second, **fixed-reaction designs (`13/18`, 40.6%) outnumber fully floating/self-reacting bodies (`13/20`, 15.3%) by 2.7×**, underscoring the central engineering challenge of anchoring and reacting wave forces in deep water.
> #### 4. Strategic Implications for Saipem
> 
> 
> For Saipem, the technology mix points to three strategic takeaways that guide competitive scouting in Steps 2–6:
> 1. **Avoid premature single-architecture lock-in:** Although oscillating bodies lead patent volume, the persistence of multiple architectures—and the 2.7× gap between seabed-reacted and deep-water floating concepts—confirms that no universal dominant design has emerged yet.
> 2. **Leverage complementary offshore assets:** Over **10.4%** of families focus on marine structures, moorings, and coastal integration, and **7.5%** target **hybrid wind-wave platforms**—two domains where Saipem's offshore installation fleet, subsea engineering, and offshore wind footprint provide immediate complementary assets (Teece, 1986).
> 3. **Filter utility-scale vs. micro-harvesting in Step 2–3:** Distinguishing utility-scale WEC/PTO developers (`F03B 13/18–20`, `H02K`, `F03D`, `B63B`) from academic TENG micro-harvesting (`H02N`) will prevent volume-driven distortion when identifying acquisition or partnership targets.
> 
> 

---

## 3. Traccia parlata per il Pitch (~35 secondi)

> *"Technologically, wave energy still has no single dominant design—unlike offshore wind. Once we strip out EPO climate-tagging noise, hydraulic conversion drives nearly 70% of core patents, and oscillating bodies account for over 70% of specifically classified prime movers—with seabed-reacted designs outnumbering floating ones almost three to one. For Saipem, the real insight lies in the balance of plant: more than 10% of patents target offshore structures and moorings, and 7.5% focus on hybrid wind-wave platforms—areas that align directly with Saipem's existing offshore capabilities."*

---

Se mi incolli i numeri della **Cella 5** (i 3 periodi `2000–2007`, `2008–2015`, `2016–2022` + `raw_tag_pct` di Cella 1), ti riempio subito i due campi `[...]`. Altrimenti possiamo chiudere lo Step 1 con **Q5 (Patent-heavy vs Secrecy-heavy)** o passare all'audit dello **Step 2**.
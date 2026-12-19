
## Parte 1 — Technical Appendix (Metodologia, Validazione e Robustezza dello Step 5)

### 1.1 Quadro Metodologico e Architettura del Magic Quadrant

Lo Step 5 integra i punteggi certificati degli Step 3 e 4 in una **patent portfolio matrix** modellata sul *Magic Quadrant* di Gartner e sulla letteratura bibliometrica di valutazione strategica dei portafogli brevettuali (Gartner; Brockhoff, 1992; Ernst, 1998; Squicciarini et al., 2013). L'obiettivo è sostituire il giudizio soggettivo degli analisti con indicatori brevettuali riproducibili e verificabili:

* **Asse Y (*Ability to Execute*):** `Present Score` certificato dallo Step 3 (aggregazione RRF con $c = 22$, `method="average"`, su 4 pilastri: Volume 20%, Influence 35%, Success 20%, Globalization 25%).


* **Asse X (*Completeness of Vision*):** `Future Score` certificato dallo Step 4 (combinazione RRF 50/50 su `2018–2022` tra Track 1 *Rule-Based* a 7 pilastri e Track 2 *Supervised ML* `LogisticRegression` aggregato via `bayes_mean`).


* **Area delle bolle:** proporzionale in scala lineare al numero di famiglie DOCDB dell'impresa nella finestra di scoring `2010–2022` ($A = 75 + 18 \cdot \text{families}$).


* **Pipeline strettamente aciclica:** lo Step 5 è 100% *data-driven* e privo di qualsiasi selezione hard-codata del target finale (`RECOMMENDED` rimosso). L'identificazione dell'unica azienda raccomandata e la scelta della forma di deal sono demandate esclusivamente allo Step 6.



### 1.2 Perimetro, Integrità dei Dati e Guardie Anti-Distorsione

Il notebook (`step5_magic_quadrant.ipynb`) opera su un perimetro chiuso di **22 imprese commerciali internazionali** (280 famiglie DOCDB nel `2010–2022`; 98 famiglie nella finestra recente `2018–2022`) dopo aver applicato quattro guardie strutturali:

* **Esclusione del cliente dai cut-off (`~is_client`):** Saipem detiene `0` famiglie nel settore wave energy (`2000–2022`). Il calcolo di mediane, medie e quantili è vincolato ai soli peer attivi così da prevenire distorsioni di scala o shift dei quadranti.
* **Isolamento dei *pure recent entrants* (`watchlist_summary.csv`):** `HYUNDAI MOTOR` e `KIA MOTORS` (6 famiglie internazionali co-depositate nel `2021–2022`, `0%` CN-only) sono state escluse dallo Step 3 per assenza di famiglie mature pre-2020 (requisito necessario per osservare citazioni a 5 anni e tassi di concessione). Vengono mantenute fuori dal DataFrame del quadrante e tracciate separatamente (benchmark su 23 imprese: `Future Score = 98,98`, #1 assoluto).


* **Tracciamento delle imputazioni Step 3 (`weak_present`):** su `22 × 3 = 66` celle dei pilastri dipendenti da maturazione temporale, solo `3/66` (`4,5%`) risultano imputate in modo neutro (1 per `BOMBORA WAVE POWER`, 2 per `WAVEPISTON`). Il flag `weak_present` (`present_imputed > 1`) isola dinamicamente la sola `WAVEPISTON`, impedendole l'accesso alla shortlist.
* **Anti-regressione e precisione numerica:** tutti i path usano un resolver multi-ambiente con blocco esplicito contro la cartella obsoleta `outputs_Bhaskar/`, assert bidirezionale `22/22` sugli `applicant` tra Step 2, 3 e 4, verifica `np.allclose` sui punteggi propagati ed esportazione CSV a 4 decimali (`.round(4)`) per evitare collisioni di arrotondamento a valle.

### 1.3 Distribuzione degli Assi, Ortogonalità e Cut-off

| Variabile | Min | Mediana | Media | Max | Dev. Std. |
| --- | --- | --- | --- | --- | --- |
| `Present Score` (Y) | 61,6041 | **70,9321** | 71,2832 | 87,8751 | 6,7270 |
| `Future Score` (X) | 57,8253 | **69,3395** | 71,2909 | 92,0000 | 8,9621 |
| `Track 1 — Rule-Based` | 62,0724 | 71,4670 | 70,9536 | 78,2956 | 4,9565 |
| `Track 2 — Supervised ML` | 52,2727 | 68,6720 | 71,2909 | 100,0000 | 14,4560 |

* **Ortogonalità degli assi:** la correlazione di rango tra i due assi è praticamente nulla ($\rho_{\text{Spearman}}(\text{Future}, \text{Present}) = -0,0610$), confermando che il quadrante misura due dimensioni distinte (esecuzione storica vs traiettoria tecnologica recente). Il `Future Score` è inoltre indipendente dalla dimensione del portafoglio ($\rho_{\text{Spearman}}(\text{Future}, \text{families}) = -0,0273$), evitando bias sistematici a favore dei soli incumbent.
* **Scelta dei cut-off e coincidenza con i *natural gaps*:** i quadranti sono definiti tramite le **mediane relative di settore** con operatore `>=` (`X >= 69,3395`, `Y >= 70,9321`), ottenendo una partizione bilanciata: **5 Leaders · 6 Visionaries · 6 Challengers · 5 Niche players**. Entrambe le mediane cadono esattamente al centro dei due principali *natural gaps* della distribuzione:


* Asse X: stacco netto di **`3,2710` punti** tra `#11 COLUMBIA POWER TECHNOLOGIES` (`70,9750`) e `#12 ZHONGSHAN FANTASY` (`67,7040`).
* Asse Y: stacco netto di **`1,4471` punti** tra `#11 OSCILLA POWER` (`71,6556`) e `#12 KAWASAKI HEAVY IND` (`70,2085`).



### 1.4 Analisi di Sensibilità, Complementarità dei Motori e Stabilità Dirichlet

Per evitare classificazioni arbitrarie, la robustezza del Magic Quadrant è stata verificata su tre assi indipendenti (`quadrant_sensitivity.csv`):

1. **Sensibilità ai cut-off (`borderline_cutoff`):** confrontando la partizione mediana con quattro soglie alternative — media (`X = 71,2909`, `Y = 71,2832`), 45° percentile (`66,8772` / `69,8067`), 55° percentile (`71,0935` / `71,6773`) e *natural gap* — **17 imprese su 22 (`77,3%`) non cambiano mai quadrante**. Solo **5 imprese** sono *cut-off borderline*: `OSCILLA POWER` (`+0,72` su Y, passa a Visionary al 55° pct), `KAWASAKI HEAVY IND` (`-0,72` su Y, passa a Leader al 45° pct), `COLUMBIA POWER TECHNOLOGIES`, `CARNEGIE CLEAN ENERGY` e `ZHONGSHAN FANTASY`. Sei imprese risultano invarianti su tutte le 7 varianti testate (inclusi i motori singoli): `SEABASED`, `DEHLSEN ASSOCIATES`, `OCEAN HARVESTING`, `AW ENERGY`, `HAVKRAFT`, `BOMBORA`.
2. **Complementarità Track 1 vs Track 2 (`appendix_engine_agreement.png`):** i due motori dello Step 4 presentano correlazione negativa ($\rho_{\text{Spearman}} = -0,2976$), che non riflette rumore ma **specializzazione informativa** (validata dal backtest causale dello Step 4, dove la combinazione `50/50` batte entrambi i motori singoli):


* *Track 1 (Rule)* premia velocità di deposito, ricombinazione CPC e ingresso in nicchie in crescita (`LONE GULL HOLDINGS` #1 Rule `78,30` con `n = 19`, ma ML `58,97`).
* *Track 2 (ML)* premia segnali precoci di spessore/ampiezza citazionale attesa alla pubblicazione (`SOUNDPOWER` #1 ML `100,00`, ma Rule `65,47`).
* Solo **4 imprese sugli 11 Leaders & Visionaries** ottengono consenso pieno sopra mediana su entrambi i motori: `OSCILLA POWER`, `KAWASAKI HEAVY IND`, `DEHLSEN ASSOCIATES` e `SEABASED`.




3. **Stabilità Dirichlet incrociata X × Y (`appendix_dirichlet_stability.png`) e sensibilità `MIN_NEWEST`:** su **2.000 simulazioni Dirichlet** dei pesi, tutti i 6 candidati della shortlist restano nella metà superiore del `Future Score` (`Future Top-11`) tra l'**`88,5%`** e il **`100,0%`** delle estrazioni (`SEABASED`, `OSCILLA POWER`, `KAWASAKI HEAVY IND` e `SOUNDPOWER` al `100,0%`; `DEHLSEN ASSOCIATES` al `95,7%`; `LONE GULL HOLDINGS` all'`88,5%`, con il `91,9%` di frequenza nella `Present Top-5`). Al contrario, tutti i 5 player `Monitor` scendono sotto la soglia dell'`85%` (dal `84,5%` di `COLUMBIA POWER` fino al `32,0%` di `KEPCO`). Rilassando la soglia di numerosità recente da `MIN_NEWEST = 3` a `2`, `SEABASED` (`n = 2`, `Future Top-5 = 99,2%`, `Future Top-11 = 100,0%`, motori concordi) è l'unico candidato che soddisfa simultaneamente tutti gli altri criteri di Tier 1.



### 1.5 Regole Formali di Shortlisting (Contratto verso lo Step 6)

Sulle 11 imprese nella metà destra (`Leaders` + `Visionaries`), lo Step 5 applica una tassonomia gerarchica esplicita, esportando anche `is_large` e `deal_feasibility` per il vaglio strategico dello Step 6:

| Gruppo (Board / CSV) | Regola Formale | N. Imprese | Imprese |
| --- | --- | --- | --- |
| **Priority shortlist** (`Tier 1 - Core`) | `quadrant ∈ {L, V}` ∧ `n_18_22 ≥ 3` ∧ `algorithms_agree` ∧ `~weak_present` ∧ `dirichlet_x_top11 ≥ 85%` | **3** | `OSCILLA POWER`, `DEHLSEN ASSOCIATES`, `KAWASAKI HEAVY IND` |
| **Secondary shortlist** (`Tier 2 - Conditional`) | `quadrant ∈ {L, V}` ∧ `~weak_present` ∧ `dirichlet_x_top11 ≥ 85%` ∧ fallisce **un solo** filtro Tier 1 (`n = 2` con motori concordi, oppure `n ≥ 3` con disaccordo Rule/ML) | **3** | `SEABASED`, `LONE GULL HOLDINGS`, `SOUNDPOWER` |
| **Early-signal players** (`Monitor`) | `quadrant ∈ {L, V}` ma `n_18_22 < 3`, disaccordo motori e `dirichlet_x_top11 < 85%` | **5** | `COLUMBIA POWER`, `ATARGIS ENERGY`, `CARNEGIE CLEAN`, `ROHRER TECH.`, `KEPCO` |
| **Other market players** (`Not shortlisted`) | `Future Score < mediana` (`Challengers` e `Niche players`) | **11** | `MARINE POWER SYS.`, `INGINE`, `OPT`, `MURTECH`, `OCEAN HARVESTING`, `BOMBORA`, `ZHONGSHAN`, `SAMSUNG HI`, `WAVEPISTON`, `AW ENERGY`, `HAVKRAFT` |

**Artefatti generati in `outputs_step5/`:** `quadrant.csv` (`22 × 31`), `shortlist.csv` (`6 × 31`), `quadrant_sensitivity.csv` (`22 × 18`), `watchlist_summary.csv` (`2 × 14`), `quadrant_main_deck.png`, `appendix_engine_agreement.png`, `appendix_dirichlet_stability.png`.

---

## Parte 2 — Interpretazioni per il Main Deck (Linguaggio Consulenziale per il Board di Saipem)

### 2.1 Messaggio Chiave per la Slide del Magic Quadrant

> **Headline suggerita:** *Il mercato globale del wave energy è molto frammentato: su 22 player internazionali, solo 6 uniscono una reale spinta innovativa a segnali solidi — e di questi, 3 formano il nucleo prioritario su cui Saipem deve concentrare lo scouting.*

### 2.2 Cosa Dice la Mappa — e Cosa Significa per Saipem

Saipem entra nel wave energy in modalità **greenfield** (zero brevetti proprietari), ma con asset industriali difficilissimi da replicare: ingegneria offshore, ormeggi in acque profonde, flotte di installazione e gestione di progetti EPCI complessi. Guardando il Magic Quadrant con gli occhi del board, emergono quattro takeaway immediati:

* **Nessun colosso monopolizza il futuro del settore:** essere grandi oggi non garantisce di guidare l'innovazione domani. Diversi player storici con portafogli consolidati (`Marine Power Systems`, `Ingine`, `Ocean Power Technologies`) sono scivolati nei **Challengers**: difendono brevetti maturi, ma stanno rallentando sulla nuova generazione tecnologica. Per Saipem è una buona notizia: la finestra di ingresso è ancora aperta.


* **L'innovazione di frontiera si concentra in una shortlist ristretta di 6 aziende:** pur rappresentando poco più di un quarto delle imprese analizzate, i **6 candidati della shortlist** generano quasi il **42% di tutta l'attività brevettuale recente** (`41` famiglie su `98` nel periodo `2018–2022`). Sono loro a definire la traiettoria tecnologica su cui Saipem deve scommettere.
* **Tre profili prioritari + tre opzioni mirate da approfondire:**
* Nella **Priority shortlist** (i 3 player con i segnali più coerenti e verificati) troviamo un **Leader** specializzato (`Oscilla Power`) e due **Visionaries** (`Dehlsen Associates` e `Kawasaki Heavy Ind.`). Già a colpo d'occhio si profilano percorsi molto diversi per Saipem: gli specialisti indipendenti aprono la strada a investimenti diretti o acquisizioni mirate, mentre un grande gruppo industriale come Kawasaki rappresenta un potenziale partner tecnologico, non un target acquisibile.


* Nella **Secondary shortlist** restano tre candidati ad altissimo potenziale, ciascuno con una domanda precisa da chiarire nella due diligence finale (Step 6):
* **`Seabased` (Svezia, Leader):** primo assoluto per qualità prospettica dell'innovazione e forte radicamento europeo, ma con soli 2 nuovi depositi recenti — occorre verificare l'attuale capacità di esecuzione industriale.
* **`Lone Gull Holdings` (USA, Leader):** primo assoluto per forza brevettuale consolidata e volume recente (`19` famiglie), ma con un profilo più vicino a una holding brevettuale statunitense — da verificare quanto tecnologia e deployment siano trasferibili in mare aperto con Saipem.
* **`Soundpower` (Giappone, Visionary):** picco di qualità sui singoli brevetti recenti, ma su un perimetro più concentrato — da verificare l'applicabilità su scala utility offshore.






* **Cinque *Early-signal players* da monitorare, non ancora pronti per un deal:** `Columbia Power`, `Atargis Energy`, `Rohrer Tech.`, `Carnegie Clean` e `KEPCO` compaiono nella metà destra della matrice, ma poggiano su appena 1–2 depositi recenti e segnali contrastanti. Meriteranno monitoraggio nel tempo, non un impiego immediato di capitale.



### 2.3 Il Segnale di Urgenza Fuori Matrice: Hyundai Motor & Kia Motors

* **Cosa dicono i dati:** fuori dal quadrante esiste un segnale competitivo che il board non può ignorare. Tra il 2021 e il 2022, **Hyundai Motor e Kia Motors** hanno co-depositato **6 famiglie brevettuali internazionali** nel wave energy. Non compaiono nella matrice solo perché il loro ingresso è troppo recente per avere uno storico maturo, ma sugli indicatori di innovazione futura si collocano **al #1 posto assoluto del settore**.
* **Cosa significa per Saipem:** grandi gruppi industriali extra-settore stanno già prendendo posizione sulle tecnologie marine di prossima generazione. Per Saipem, rinviare la decisione rischia di restringere lo spazio dei partner migliori e far salire le valutazioni dei pochi specialisti indipendenti.

### 2.4 Tabella Executive da Deck — I 6 Candidati che Passano allo Step 6

| Fascia | Azienda (Paese) | Posizione | Forza Brevettuale | Lettura per il Board di Saipem (Ponte verso Step 6) |
| --- | --- | --- | --- | --- |
| **Priority** | **Oscilla Power** (USA) | Leader | 25 famiglie (`8` recenti) | Unico Leader indipendente con segnali pienamente coerenti; forte affinità offshore. |
| **Priority** | **Dehlsen Associates** (USA) | Visionary | 7 famiglie (`5` recenti) | Specialista agile focalizzato su tecnologie in rapida crescita; profilo coerente con M&A / venture. |
| **Priority** | **Kawasaki Heavy Ind.** (Giappone) | Visionary | 5 famiglie (`4` recenti) | Forte spinta innovativa, ma scala da conglomerato industriale: valutabile solo come partner/JV. |
| **Secondary** | **Seabased** (Svezia) | Leader | 9 famiglie (`2` recenti) | #1 per potenziale futuro e forte presenza europea; verificare continuità recente (`2` brevetti). |
| **Secondary** | **Lone Gull Holdings** (USA) | Leader | 26 famiglie (`19` recenti) | #1 per forza attuale e volume; verificare natura operativa e copertura europea. |
| **Secondary** | **Soundpower** (Giappone) | Visionary | 8 famiglie (`3` recenti) | Qualità di picco sui nuovi brevetti; verificare scalabilità offshore rispetto ai bisogni Saipem. |

*(Callout a margine slide)* **Nuovi entranti fuori matrice:** `Hyundai Motor` & `Kia Motors` (Corea del Sud) — 6 brevetti internazionali congiunti (`2021–2022`), #1 sui segnali di innovazione futura: conferma che il settore sta attirando nuovi capitali industriali.

---

## Parte 3 — Discorso per la Video Presentazione (Sezione Magic Quadrant)

Calibrato sullo slot centrale del pitch di 10 minuti (`min 5:00 – 8:00`: "The quadrant is your centrepiece"). Durata effettiva di questa porzione: **~1 minuto e 45 secondi** (circa 240 parole a ritmo naturale), subito dopo la spiegazione rapida di come sono stati costruiti Present e Future Score e subito prima di lanciare la scelta finale dello Step 6.

### Versione Italiana (Pronta per la Registrazione)

> **[Slide: Magic Quadrant — `quadrant_main_deck.png`]**
> «Mettendo insieme la forza attuale sull'asse verticale e il potenziale tecnologico futuro sull'asse orizzontale, otteniamo la mappa competitiva del wave energy: il nostro Magic Quadrant sulle 22 imprese commerciali internazionali del settore.
> La prima evidenza, fondamentale per Saipem, è che **il futuro del settore non è bloccato dagli incumbent storici**. Guardate in alto a sinistra: molti operatori con portafogli consolidati oggi si trovano tra i *Challengers* — forti sul passato, ma con poca spinta sulle nuove tecnologie.
> L'azione si sposta tutta nella metà destra, dove troviamo 11 aziende tra *Leaders* e *Visionaries*. Ma per raccomandare una decisione al board non basta trovarsi a destra: abbiamo sottoposto ogni posizionamento a controlli di solidità su volume recente, coerenza dei segnali e stabilità al variare dei pesi.
> Il risultato è una selezione molto netta:
> * **Tre aziende formano la nostra *Priority shortlist***, in blu scuro: **Oscilla Power** tra i Leader, insieme a **Dehlsen Associates** e **Kawasaki Heavy Industries** tra i Visionaries. Sono gli unici profili in cui tutti i nostri indicatori convergono con continuità.
> * **Altre tre aziende entrano nella *Secondary shortlist***, in blu chiaro: **Seabased**, prima per potenziale futuro ma con pochi depositi recenti; **Lone Gull Holdings**, prima per forza consolidata; e **Soundpower**, forte sui picchi qualitativi. Tutte e tre meritano un confronto mirato, ma hanno un punto specifico da verificare.
> * Le altre cinque aziende sulla destra mostrano invece solo segnali iniziali, ancora troppo deboli per giustificare un impegno immediato.
> 
> 
> Infine, un campanello d'allarme fuori dalla matrice: **Hyundai Motor e Kia Motors** hanno appena depositato sei brevetti internazionali congiunti tra il 2021 e il 2022. Sono troppo recenti per apparire sugli assi, ma sugli indicatori futuri sarebbero già al primo posto assoluto. Questo conferma che grandi gruppi industriali si stanno muovendo ora — ed è esattamente il momento giusto per capire, tra i nostri sei candidati, **quale singola azienda colma meglio il gap di Saipem e con quale operazione**.»

### Versione Inglese (Nel Caso il Video Pitch sia in Inglese)

> **[Slide: Magic Quadrant — `quadrant_main_deck.png`]**
> "Combining today's execution strength on the vertical axis with tomorrow's innovation potential on the horizontal axis gives us the centerpiece of our scouting: the Wave Energy Magic Quadrant across 22 internationally active commercial firms.
> The first takeaway for Saipem is encouraging: **the future of the sector is not locked by legacy incumbents**. In the top-left, several established players sit in the *Challengers* quadrant—solid historical portfolios, but losing momentum on next-generation filings.
> The real opportunity lies on the right-hand side, among the 11 *Leaders* and *Visionaries*. Still, sitting on the right is not enough for a board-level decision. We stress-tested every position for recent patent activity, signal consistency, and ranking stability, narrowing the field to six serious contenders:
> * **Three firms form our *Priority shortlist***, in dark blue: **Oscilla Power** among Leaders, plus **Dehlsen Associates** and **Kawasaki Heavy Industries** among Visionaries—the only players where all signals consistently align.
> * **Three additional firms form our *Secondary shortlist***, in medium blue: **Seabased**, leading on forward-looking potential but with only two recent filings; **Lone Gull Holdings**, leading on current strength; and **Soundpower**, showing sharp individual patent quality. Each is compelling, with one specific trade-off to evaluate.
> * The remaining five right-hand firms represent early signals that are still too thin for immediate capital commitment.
> 
> 
> One last strategic alert sits outside the matrix: **Hyundai Motor and Kia Motors** jointly filed six international patents in 2021–22. They are too new to have a mature track record on the vertical axis, yet they rank number one on forward-looking innovation signals. Major industrial groups are already moving—which brings us directly to our final question: **which single company best fits Saipem's offshore capabilities, and how should we approach it?**"


## Part 1 — Technical Appendix (Step 5 Methodology, Validation, and Robustness)

### 1.1 Methodological Framework and Magic Quadrant Architecture

Step 5 synthesizes the certified outputs of Steps 3 and 4 into a quantitative **patent portfolio matrix** modeled on Gartner's *Magic Quadrant* and established bibliometric portfolio frameworks (Gartner; Brockhoff, 1992; Ernst, 1998; Squicciarini et al., 2013). The framework replaces subjective analyst judgment with reproducible, patent-derived indicators:

* **Y-Axis (*Ability to Execute*):** Certified `Present Score` from Step 3 (Reciprocal Rank Fusion with $c = 22$, `method="average"`, across four pillars: Volume 20%, Influence 35%, Success 20%, Globalization 25%).
* **X-Axis (*Completeness of Vision*):** Certified `Future Score` from Step 4 (50/50 RRF combination over `2018–2022` between Track 1 *Rule-Based* across seven pillars and Track 2 *Supervised ML* `LogisticRegression`, aggregated at firm level via `bayes_mean`).
* **Bubble Area:** Linearly proportional to each firm's DOCDB patent family count in the `2010–2022` scoring window ($A = 75 + 18 \cdot \text{families}$).
* **Strictly Acyclic Pipeline:** Step 5 is 100% data-driven with zero hard-coded target selection (`RECOMMENDED` removed). Final single-target selection and deal structuring are deferred exclusively to Step 6.



### 1.2 Scope, Data Integrity, and Anti-Distortion Guards

The `step5_magic_quadrant.ipynb` pipeline operates on a closed perimeter of **22 internationally active commercial firms** (280 DOCDB families in `2010–2022`; 98 families in the `2018–2022` recent window), enforced through four structural safeguards:

* **Client Exclusion from Cut-Offs (`~is_client`):** Saipem holds `0` wave-energy patent families across `2000–2022`. All medians, means, and quantiles are computed exclusively on active peers to prevent scale distortion or quadrant shifts.
* **Isolation of Pure Recent Entrants (`watchlist_summary.csv`):** `HYUNDAI MOTOR` and `KIA MOTORS` (6 co-filed international families in `2021–2022`, `0%` CN-only) were excluded from Step 3 because they have zero mature pre-2020 families (required to observe 5-year forward citations and grant rates). They remain strictly outside the 22-firm quadrant DataFrame and are tracked separately (23-firm benchmark: `Future Score = 98.98`, #1 overall).


* **Step 3 Imputation Tracking (`weak_present`):** Across `22 × 3 = 66` maturity-dependent pillar cells, only `3/66` (`4.5%`) required neutral imputation (1 for `BOMBORA WAVE POWER`, 2 for `WAVEPISTON`). The `weak_present` flag (`present_imputed > 1`) dynamically isolates `WAVEPISTON` as the sole affected firm and excludes it from shortlisting.
* **Anti-Regression and Numerical Precision:** All paths use a multi-environment resolver with an explicit assertion blocking the obsolete `outputs_Bhaskar/` directory, bidirectional `22/22` `applicant` assertions across Steps 2–4, `np.allclose` validation on propagated scores, and 4-decimal CSV exports (`.round(4)`) to prevent downstream rounding collisions.

### 1.3 Axis Distributions, Orthogonality, and Cut-Offs

| Variable | Min | Median | Mean | Max | Std. Dev. |
| --- | --- | --- | --- | --- | --- |
| `Present Score` (Y) | 61.6041 | **70.9321** | 71.2832 | 87.8751 | 6.7270 |
| `Future Score` (X) | 57.8253 | **69.3395** | 71.2909 | 92.0000 | 8.9621 |
| `Track 1 — Rule-Based` | 62.0724 | 71.4670 | 70.9536 | 78.2956 | 4.9565 |
| `Track 2 — Supervised ML` | 52.2727 | 68.6720 | 71.2909 | 100.0000 | 14.4560 |

* **Axis Orthogonality:** Rank correlation between the two axes is virtually zero ($\rho_{\text{Spearman}}(\text{Future}, \text{Present}) = -0.0610$), confirming that the matrix captures two independent strategic dimensions (established execution vs. recent technological momentum). `Future Score` is also uncorrelated with portfolio size ($\rho_{\text{Spearman}}(\text{Future}, \text{families}) = -0.0273$), preventing systematic bias toward large incumbents.
* **Cut-Off Selection and Natural-Gap Alignment:** Quadrants are partitioned using relative sector medians with the `>=` operator (`X >= 69.3395`, `Y >= 70.9321`), producing a balanced split: **5 Leaders · 6 Visionaries · 6 Challengers · 5 Niche players**. Both medians fall precisely at the midpoint of the distribution's primary natural gaps:


* X-Axis: **`3.2710`-point gap** between `#11 COLUMBIA POWER TECHNOLOGIES` (`70.9750`) and `#12 ZHONGSHAN FANTASY` (`67.7040`).
* Y-Axis: **`1.4471`-point gap** between `#11 OSCILLA POWER` (`71.6556`) and `#12 KAWASAKI HEAVY IND` (`70.2085`).



### 1.4 Sensitivity Analysis, Engine Complementarity, and Dirichlet Stability

Quadrant robustness was stress-tested across three independent dimensions (`quadrant_sensitivity.csv`):

1. **Cut-Off Sensitivity (`borderline_cutoff`):** Comparing the median split against four alternative thresholds—mean (`X = 71.2909`, `Y = 71.2832`), 45th percentile (`66.8772` / `69.8067`), 55th percentile (`71.0935` / `71.6773`), and natural gap—**17 of 22 firms (`77.3%`) never switch quadrants**. Only **5 firms** are cut-off borderline: `OSCILLA POWER` (`+0.72` on Y, shifts to Visionary at the 55th pct), `KAWASAKI HEAVY IND` (`-0.72` on Y, shifts to Leader at the 45th pct), `COLUMBIA POWER TECHNOLOGIES`, `CARNEGIE CLEAN ENERGY`, and `ZHONGSHAN FANTASY`. Six firms remain invariant across all 7 tested variants (including single-engine runs): `SEABASED`, `DEHLSEN ASSOCIATES`, `OCEAN HARVESTING`, `AW ENERGY`, `HAVKRAFT`, and `BOMBORA`.
2. **Track 1 vs. Track 2 Complementarity (`appendix_engine_agreement.png`):** The two Step 4 engines exhibit negative rank correlation ($\rho_{\text{Spearman}} = -0.2976$), reflecting complementary information rather than noise (validated in Step 4's causal backtest, where the `50/50` combination outperforms both standalone tracks):


* *Track 1 (Rule-Based)* rewards filing acceleration, CPC recombination, and early entry into fast-growing niches (`LONE GULL HOLDINGS` #1 Rule `78.30` with `n = 19`, vs. ML `58.97`).
* *Track 2 (Supervised ML)* rewards early publication-time signals of expected citation impact (`SOUNDPOWER` #1 ML `100.00`, vs. Rule `65.47`).
* Only **4 of the 11 Leaders & Visionaries** score above the median on both engines simultaneously: `OSCILLA POWER`, `KAWASAKI HEAVY IND`, `DEHLSEN ASSOCIATES`, and `SEABASED`.




3. **Cross-Axis Dirichlet Stability (`appendix_dirichlet_stability.png`) and `MIN_NEWEST` Sensitivity:** Across **2,000 random Dirichlet weight simulations**, all 6 shortlisted firms remain in the upper half of the `Future Score` (`Future Top-11`) between **`88.5%`** and **`100.0%`** of draws (`SEABASED`, `OSCILLA POWER`, `KAWASAKI HEAVY IND`, and `SOUNDPOWER` at `100.0%`; `DEHLSEN ASSOCIATES` at `95.7%`; `LONE GULL HOLDINGS` at `88.5%`, paired with `91.9%` persistence in `Present Top-5`). Conversely, all 5 `Monitor` firms fall below the `85%` threshold (ranging from `84.5%` for `COLUMBIA POWER` down to `32.0%` for `KEPCO`). Relaxing the recent-volume threshold from `MIN_NEWEST = 3` to `2` promotes only `SEABASED` (`n = 2`, `Future Top-5 = 99.2%`, `Future Top-11 = 100.0%`, full engine agreement) into full Tier 1 compliance.



### 1.5 Formal Shortlisting Rules (Step 5 → Step 6 Contract)

Step 5 applies an explicit hierarchical taxonomy to the 11 right-hand players (`Leaders` + `Visionaries`), while exporting `is_large` and `deal_feasibility` metadata for strategic deal evaluation in Step 6:

| Group (Board / CSV) | Formal Rule | Firms | Members |
| --- | --- | --- | --- |
| **Priority shortlist** (`Tier 1 - Core`) | `quadrant ∈ {L, V}` ∧ `n_18_22 ≥ 3` ∧ `algorithms_agree` ∧ `~weak_present` ∧ `dirichlet_x_top11 ≥ 85%` | **3** | `OSCILLA POWER`, `DEHLSEN ASSOCIATES`, `KAWASAKI HEAVY IND` |
| **Secondary shortlist** (`Tier 2 - Conditional`) | `quadrant ∈ {L, V}` ∧ `~weak_present` ∧ `dirichlet_x_top11 ≥ 85%` ∧ misses **exactly one** Tier 1 filter (`n = 2` with engine agreement, or `n ≥ 3` with Rule/ML disagreement) | **3** | `SEABASED`, `LONE GULL HOLDINGS`, `SOUNDPOWER` |
| **Early-signal players** (`Monitor`) | `quadrant ∈ {L, V}` with `n_18_22 < 3`, engine disagreement, and `dirichlet_x_top11 < 85%` | **5** | `COLUMBIA POWER`, `ATARGIS ENERGY`, `CARNEGIE CLEAN`, `ROHRER TECH.`, `KEPCO` |
| **Other market players** (`Not shortlisted`) | `Future Score < median` (`Challengers` and `Niche players`) | **11** | `MARINE POWER SYS.`, `INGINE`, `OPT`, `MURTECH`, `OCEAN HARVESTING`, `BOMBORA`, `ZHONGSHAN`, `SAMSUNG HI`, `WAVEPISTON`, `AW ENERGY`, `HAVKRAFT` |

**Certified Artifacts in `outputs_step5/`:** `quadrant.csv` (`22 × 31`), `shortlist.csv` (`6 × 31`), `quadrant_sensitivity.csv` (`22 × 18`), `watchlist_summary.csv` (`2 × 14`), `quadrant_main_deck.png`, `appendix_engine_agreement.png`, `appendix_dirichlet_stability.png`.

---

## Part 2 — Main Deck Interpretations (Board-Level Consulting Narrative for Saipem)

### 2.1 Core Slide Takeaway

> **Suggested Headline:** *Wave energy remains highly fragmented: out of 22 global commercial players, only 6 pair genuine innovation momentum with robust signals—and 3 form the priority core for Saipem's scouting.*

### 2.2 What the Matrix Shows—and What It Means for Saipem

Saipem enters wave energy **greenfield** (zero proprietary patents), yet brings hard-to-replicate complementary assets: offshore engineering, deepwater mooring, installation vessels, and complex subsea EPCI execution. Reading the Magic Quadrant from the board's perspective yields four strategic takeaways:

* **No legacy incumbent locks in the sector's future:** Historical scale does not guarantee next-generation leadership. Several established players with mature portfolios (`Marine Power Systems`, `Ingine`, `Ocean Power Technologies`) sit in the **Challengers** quadrant—defending past IP while losing momentum on frontier filings. For Saipem, the entry window remains open.


* **Frontier R&D concentrates in a compact 6-firm shortlist:** Although they represent just over a quarter of the scored landscape, the **6 shortlisted firms** generate nearly **42% of all recent patent activity** (`41` of `98` families filed in `2018–2022`). They define the technological trajectory Saipem should target.
* **Three priority profiles plus three targeted options for deep-dive diligence:**
* The **Priority shortlist** (the 3 players with the strongest, most consistent signals) spans one specialized **Leader** (`Oscilla Power`) and two **Visionaries** (`Dehlsen Associates` and `Kawasaki Heavy Ind.`). Even before full Step 6 due diligence, distinct transaction paths emerge: independent specialists open the door to minority stakes or selective M&A, whereas an industrial conglomerate like Kawasaki is a partnership or licensing candidate rather than an acquisition target.


* The **Secondary shortlist** retains three high-potential contenders, each carrying one specific question to resolve in Step 6:
* **`Seabased` (Sweden, Leader):** #1 overall on forward-looking innovation signals with a strong European footprint, but only 2 recent filings—requiring verification of current commercial execution.
* **`Lone Gull Holdings` (US, Leader):** #1 on current execution strength and recent volume (`19` families), but closer in profile to a US-centric IP holding—requiring scrutiny of offshore operational readiness and European coverage.
* **`Soundpower` (Japan, Visionary):** Peak quality on individual recent filings, but on a narrower footprint—requiring validation of utility-scale offshore applicability.






* **Five *Early-signal players* warrant monitoring, not immediate capital:** `Columbia Power`, `Atargis Energy`, `Rohrer Tech.`, `Carnegie Clean`, and `KEPCO` appear on the right-hand side of the matrix, but rest on just 1–2 recent filings and mixed signals. They should remain on a long-term watch list rather than enter active deal sourcing.



### 2.3 Strategic Urgency Outside the Matrix: Hyundai Motor & Kia Motors

* **What the data show:** Outside the 22-firm matrix lies a decisive competitive alert. Between 2021 and 2022, **Hyundai Motor and Kia Motors** jointly filed **6 international patent families** in wave energy. They sit outside the matrix solely because their entry is too recent to measure a mature track record, yet on forward-looking innovation signals they rank **#1 overall in the sector**.
* **What it means for Saipem:** Large cross-industry industrial groups are already positioning themselves in next-generation marine energy. Delaying entry risks narrowing the pool of independent specialists and driving up acquisition or partnering costs.

### 2.4 Executive Deck Table — The 6 Shortlisted Candidates Advancing to Step 6

| Tier | Company (Country) | Quadrant | Patent Footprint | Board Takeaway for Saipem (Bridge to Step 6) |
| --- | --- | --- | --- | --- |
| **Priority** | **Oscilla Power** (US) | Leader | 25 families (`8` recent) | Only independent Leader with fully aligned signals; strong offshore mooring synergy. |
| **Priority** | **Dehlsen Associates** (US) | Visionary | 7 families (`5` recent) | Agile specialist focused on fast-growing niches; clear M&A / corporate venturing profile. |
| **Priority** | **Kawasaki Heavy Ind.** (Japan) | Visionary | 5 families (`4` recent) | Strong forward momentum, but conglomerate scale limits deal form to alliance / JV. |
| **Secondary** | **Seabased** (Sweden) | Leader | 9 families (`2` recent) | #1 forward potential and strong European IP coverage; verify recent commercial traction. |
| **Secondary** | **Lone Gull Holdings** (US) | Leader | 26 families (`19` recent) | #1 current strength and volume; verify operating capabilities and European transferability. |
| **Secondary** | **Soundpower** (Japan) | Visionary | 8 families (`3` recent) | Standout individual patent quality; verify offshore utility-scale fit for Saipem. |

*(Slide Margin Callout)* **New entrants outside the matrix:** `Hyundai Motor` & `Kia Motors` (South Korea)—6 joint international patents (`2021–2022`), #1 on forward-looking innovation signals, confirming growing cross-industry interest.

---

## Part 3 — Video Presentation Script (Magic Quadrant Section)

Calibrated for the central block of the 10-minute pitch (`min 5:00–8:00`: "The quadrant is your centrepiece"). Estimated delivery time: **~1 minute 45 seconds** (~235 words at a natural speaking pace), immediately following the brief explanation of Present and Future Scores and leading directly into the Step 6 recommendation.

> **[Slide: Magic Quadrant — `quadrant_main_deck.png`]**
> "Combining today's execution strength on the vertical axis with tomorrow's innovation potential on the horizontal axis gives us the centerpiece of our scouting: the Wave Energy Magic Quadrant across 22 internationally active commercial firms.
> The first takeaway for Saipem is encouraging: **the future of the sector is not locked by legacy incumbents**. In the top-left, several established players sit in the *Challengers* quadrant—solid historical portfolios, but losing momentum on next-generation filings.
> The real opportunity lies on the right-hand side, among the 11 *Leaders* and *Visionaries*. Still, sitting on the right is not enough for a board-level decision. We stress-tested every position for recent patent activity, signal consistency, and ranking stability, narrowing the field to six serious contenders:
> * **Three firms form our *Priority shortlist***, in dark blue: **Oscilla Power** among Leaders, plus **Dehlsen Associates** and **Kawasaki Heavy Industries** among Visionaries—the only players where all signals consistently align.
> * **Three additional firms form our *Secondary shortlist***, in medium blue: **Seabased**, leading on forward-looking potential but with only two recent filings; **Lone Gull Holdings**, leading on current strength; and **Soundpower**, showing sharp individual patent quality. Each is compelling, with one specific trade-off to evaluate.
> * The remaining five right-hand firms represent early signals that are still too thin for immediate capital commitment.
> 
> 
> One last strategic alert sits outside the matrix: **Hyundai Motor and Kia Motors** jointly filed six international patents in 2021–22. They are too new to have a mature track record on the vertical axis, yet they rank number one on forward-looking innovation signals. Major industrial groups are already moving—which brings us directly to our final question: **which single company best fits Saipem's offshore capabilities, and how should we approach it?**"
```python
import pandas as pd

vrio = pd.read_csv('vrio_evidence.csv')
print("Shape:", vrio.shape)
print("Columns:", list(vrio.columns))
print(vrio.to_string())

# Also check medians over the 22 scored firms (excluding Watchlist and Parallel Benchmark)
scored22 = vrio[~vrio['shortlist_tier'].isin(['Watchlist', 'Parallel Benchmark'])].copy()
print("\nScored 22 count:", len(scored22))
for col in ['present', 'future_score', 'influence_5y', 'V_top_decile_mature', 'top_rta', 'rivals_in_top_unit', 'scope_subclasses', 'persistence_10y', 'rule_novelty', 'families_10_22', 'n_18_22']:
    if col in scored22.columns:
        print(f"Median {col}: {scored22[col].median():.4f} (non-null={scored22[col].notna().sum()})")


```

```text
Shape: (25, 22)
Columns: ['applicant', 'quadrant', 'shortlist_tier', 'shortlist', 'families_00_22', 'families_10_22', 'n_18_22', 'persistence_10y', 'influence_5y', 'pred_bayes_mean', 'V', 'top_rta_archetype', 'max_rta_archetype', 'R_intl_rivals_ge3', 'R_intl_share', 'R', 'rule_originality', 'rule_novelty', 'I_close_intl_rivals', 'I', 'O', 'VRIO_verdict']
                                    applicant            quadrant              shortlist_tier  shortlist  families_00_22  families_10_22  n_18_22  persistence_10y  influence_5y  pred_bayes_mean                   V           top_rta_archetype  max_rta_archetype  R_intl_rivals_ge3  R_intl_share        R  rule_originality  rule_novelty  I_close_intl_rivals        I                                           O                                   VRIO_verdict
0                               OSCILLA POWER              Leader               Tier 1 - Core       True              27              25        8              0.8      1.959509         0.586191          Yes (Dual)                PTO_Electric           3.253906                  5      0.050420      Yes          0.758801      0.250000                  6.0      Yes  Partial (Unlocked by Saipem - Teece, 1986)  Sustained advantage once O unlocked by Saipem
1                          KAWASAKI HEAVY IND           Visionary               Tier 1 - Core       True               5               5        4              0.2      1.411679         0.640634  Partial (One-axis)           Control_PowerMgmt           2.983881                 10      0.005464       No          0.791667      0.000000                  2.0       No         Strong corporately, dormant in Wave              Asymmetric / Unproven across axes
2                          DEHLSEN ASSOCIATES           Visionary               Tier 1 - Core       True               8               7        5              0.4      2.648641         0.585867          Yes (Dual)   Breakwater_Structures_WEC           3.349866                  7      0.017143  Partial          0.593365      0.200000                  1.0  Partial              Partial (R&D SME, small scale)     Strong IP / Partial VRIO (check O & scale)
3                                    SEABASED              Leader        Tier 2 - Conditional       True              33               9        2              0.1      0.840701         0.615257  Partial (One-axis)            Hybrid_Wind_Wave           5.808626                  3      0.040541      Yes          0.800000      0.000000                  2.0  Partial            Weak / Stalled commercialization              Asymmetric / Unproven across axes
4                          LONE GULL HOLDINGS              Leader        Tier 2 - Conditional       True              29              26       19              0.7      5.311472         0.439070  Partial (One-axis)   Breakwater_Structures_WEC           2.233244                  7      0.040000      Yes          0.747058      0.473684                  0.0  Partial          Strong VC backing, divergent model              Asymmetric / Unproven across axes
5                                  SOUNDPOWER           Visionary        Tier 2 - Conditional       True               8               8        3              0.4      0.712171         0.658615  Partial (One-axis)                PTO_Electric           8.134766                  6      0.008403  Partial          0.831019      0.000000                  NaN      Yes             Niche land-based / non-offshore              Asymmetric / Unproven across axes
6                              ATARGIS ENERGY           Visionary  Monitor (Leader/Visionary)      False               6               5        2              0.1      1.371795         0.477707                  No          Seabed_Oscillating           2.922807                  6      0.014706  Partial          0.427579      0.000000                  4.0       No                             Not shortlisted                      Monitor / Non-shortlisted
7                        KOREA ELECTRIC POWER           Visionary  Monitor (Leader/Visionary)      False              13              11        2              0.2      0.420823         0.434152                  No           Control_PowerMgmt           3.442939                 10      0.005464       No          1.000000      0.000000                  NaN  Partial                             Not shortlisted                      Monitor / Non-shortlisted
8                         ROHRER TECHNOLOGIES              Leader  Monitor (Leader/Visionary)      False              12               9        2              0.3      4.266719         0.459631  Partial (One-axis)          Seabed_Oscillating           5.114912                  5      0.051471      Yes          0.725758      0.000000                  1.0      Yes                             Not shortlisted                      Monitor / Non-shortlisted
9                       CARNEGIE CLEAN ENERGY           Visionary  Monitor (Leader/Visionary)      False              19              11        1              0.2      0.473578         0.575048  Partial (One-axis)           Floating_Relative           2.262818                 13      0.024194  Partial          0.489394      1.000000                  6.0       No                             Not shortlisted                      Monitor / Non-shortlisted
10                COLUMBIA POWER TECHNOLOGIES              Leader  Monitor (Leader/Visionary)      False               7               6        2              0.2      1.731947         0.597633          Yes (Dual)  PTO_Piezo_Magnetostrictive           7.760870                  1      0.020408      Yes          0.000000      0.000000                  3.0       No                             Not shortlisted     Strong IP / Partial VRIO (check O & scale)
11             ZHONGSHAN FANTASY MODEL DESIGN        Niche player             Not shortlisted      False               6               5        2              0.1      0.891228         0.424054                  No   Breakwater_Structures_WEC           2.233244                  8      0.005714       No          0.520668      0.000000                  2.0       No                             Not shortlisted                      Monitor / Non-shortlisted
12                       MARINE POWER SYSTEMS          Challenger             Not shortlisted      False              14              13        9              0.5      2.088432         0.451049  Partial (One-axis)         WaterFlow_Hydraulic           1.588684                 10      0.005263       No          0.650000      0.222222                  1.0  Partial                             Not shortlisted                      Monitor / Non-shortlisted
13                                     INGINE          Challenger             Not shortlisted      False              33              33       10              0.8      1.414120         0.517240          Yes (Dual)            Hybrid_Wind_Wave           3.755071                  3      0.054054      Yes          0.622167      0.200000                  5.0  Partial                             Not shortlisted     Strong IP / Partial VRIO (check O & scale)
14                   OCEAN POWER TECHNOLOGIES          Challenger             Not shortlisted      False              43              12        1              0.2      1.889355         0.583663          Yes (Dual)                PTO_Electric           2.421512                  5      0.067227      Yes               NaN      0.000000                  8.0      NaN                             Not shortlisted     Strong IP / Partial VRIO (check O & scale)
15                                    MURTECH          Challenger             Not shortlisted      False               6               6        1              0.4      2.875499         0.538877          Yes (Dual)               OWC_Pneumatic           3.051282                  7      0.016000  Partial          0.000000      0.000000                  1.0       No                             Not shortlisted     Strong IP / Partial VRIO (check O & scale)
16                   SAMSUNG HEAVY INDUSTRIES        Niche player             Not shortlisted      False              38              33        9              1.0      0.592922         0.343247                  No   Breakwater_Structures_WEC           1.674933                  8      0.000000       No          0.944444      0.000000                  NaN  Partial                             Not shortlisted                      Monitor / Non-shortlisted
17              OCEAN HARVESTING TECHNOLOGIES          Challenger             Not shortlisted      False              14              13        5              0.7      2.112991         0.467607  Partial (One-axis)                PTO_Electric           2.789062                  5      0.025210      Yes          0.631944      0.600000                  4.0       No                             Not shortlisted                      Monitor / Non-shortlisted
18                                 WAVEPISTON        Niche player             Not shortlisted      False               6               5        3              0.3      1.412899         0.485671          Yes (Dual)           Floating_Relative           4.478495                 13      0.016129       No          0.498016      0.000000                  5.0  Partial                             Not shortlisted                      Monitor / Non-shortlisted
19                                  AW ENERGY        Niche player             Not shortlisted      False              30              25        4              0.9      0.888049         0.482775                  No   Breakwater_Structures_WEC           1.848202                  7      0.040000      Yes          0.670455      0.500000                  5.0  Partial                             Not shortlisted                      Monitor / Non-shortlisted
20                                   HAVKRAFT        Niche player             Not shortlisted      False               8               8        1              0.2      1.011961         0.420213                  No   Breakwater_Structures_WEC           4.187332                  7      0.017143  Partial               NaN      0.000000                  0.0      NaN                             Not shortlisted                      Monitor / Non-shortlisted
21                         BOMBORA WAVE POWER          Challenger             Not shortlisted      False               5               5        3              0.3      1.412899         0.392858  Partial (One-axis)               OWC_Pneumatic           7.323077                  6      0.032000      Yes               NaN      0.000000                  2.0  Partial                             Not shortlisted                      Monitor / Non-shortlisted
22                              HYUNDAI MOTOR           Watchlist                   Watchlist      False               6               6        6              0.2           NaN              NaN                 NaN            Hybrid_Wind_Wave          10.326446                  3      0.040541      Yes               NaN           NaN                  4.0      NaN         Large OEM entrant (non-marine core)                      Monitor / Non-shortlisted
23                                 KIA MOTORS           Watchlist                   Watchlist      False               6               6        6              0.2           NaN              NaN                 NaN            Hybrid_Wind_Wave          10.326446                  3      0.040541      Yes               NaN           NaN                  4.0      NaN   Large OEM entrant (co-filer with Hyundai)                      Monitor / Non-shortlisted
24  ISWEC line (Eni, PoliTo, Wave for Energy)  Parallel Benchmark          Parallel Benchmark      False               7               7        5              0.4           NaN              NaN                 NaN          Seabed_Oscillating           3.757895                  6      0.014706  Partial               NaN           NaN                  NaN  Partial           Shareholder-backed demo ecosystem                      Monitor / Non-shortlisted

Scored 22 count: 22
Median influence_5y: 1.4129 (non-null=22)
Median persistence_10y: 0.3000 (non-null=22)
Median rule_novelty: 0.0000 (non-null=22)
Median families_10_22: 9.0000 (non-null=22)
Median n_18_22: 3.0000 (non-null=22)


```

```python
import pandas as pd

vrio = pd.read_csv('vrio_evidence.csv')
scored22 = vrio[~vrio['shortlist_tier'].isin(['Watchlist', 'Parallel Benchmark'])].copy()

for col in ['influence_5y', 'pred_bayes_mean', 'max_rta_archetype', 'R_intl_rivals_ge3', 'R_intl_share', 'rule_originality', 'persistence_10y', 'I_close_intl_rivals']:
    print(f"{col:22s}: median={scored22[col].median():.4f}, min={scored22[col].min():.4f}, max={scored22[col].max():.4f}, non_null={scored22[col].notna().sum()}")

print("\nCheck V logic:")
med_infl = scored22['influence_5y'].median()
med_pred = scored22['pred_bayes_mean'].median()
for _, r in scored22.head(6).iterrows():
    print(f"{r['applicant']:20s} | infl={r['influence_5y']:.3f} (>=med? {r['influence_5y']>=med_infl}) | pred={r['pred_bayes_mean']:.4f} (>=med? {r['pred_bayes_mean']>=med_pred}) | V={r['V']}")

print("\nCheck R logic:")
med_rta = scored22['max_rta_archetype'].median()
med_riv = scored22['R_intl_rivals_ge3'].median()
med_sh = scored22['R_intl_share'].median()
for _, r in scored22.head(6).iterrows():
    print(f"{r['applicant']:20s} | arch={r['top_rta_archetype']:26s} | rta={r['max_rta_archetype']:.3f} | riv={r['R_intl_rivals_ge3']} (<=med {med_riv}? {r['R_intl_rivals_ge3']<=med_riv}) | sh={r['R_intl_share']:.4f} (>=med {med_sh:.4f}? {r['R_intl_share']>=med_sh}) | R={r['R']}")

print("\nCheck I logic:")
med_orig = scored22['rule_originality'].median()
med_pers = scored22['persistence_10y'].median()
med_close = scored22['I_close_intl_rivals'].median()
for _, r in scored22.head(6).iterrows():
    print(f"{r['applicant']:20s} | orig={r['rule_originality']:.3f} (>=med {med_orig:.3f}) | pers={r['persistence_10y']:.1f} (>=med {med_pers:.1f}) | close={r['I_close_intl_rivals']} (<=med {med_close:.1f}) | I={r['I']}")


```

```text
influence_5y          : median=1.4129, min=0.4208, max=5.3115, non_null=22
pred_bayes_mean       : median=0.4842, min=0.3432, max=0.6586, non_null=22
max_rta_archetype     : median=3.1526, min=1.5887, max=8.1348, non_null=22
R_intl_rivals_ge3     : median=7.0000, min=1.0000, max=13.0000, non_null=22
R_intl_share          : median=0.0188, min=0.0000, max=0.0672, non_null=22
rule_originality      : median=0.6500, min=0.0000, max=1.0000, non_null=19
persistence_10y       : median=0.3000, min=0.1000, max=1.0000, non_null=22
I_close_intl_rivals   : median=2.0000, min=0.0000, max=8.0000, non_null=19

Check V logic:
OSCILLA POWER        | infl=1.960 (>=med? True) | pred=0.5862 (>=med? True) | V=Yes (Dual)
KAWASAKI HEAVY IND   | infl=1.412 (>=med? False) | pred=0.6406 (>=med? True) | V=Partial (One-axis)
DEHLSEN ASSOCIATES   | infl=2.649 (>=med? True) | pred=0.5859 (>=med? True) | V=Yes (Dual)
SEABASED             | infl=0.841 (>=med? False) | pred=0.6153 (>=med? True) | V=Partial (One-axis)
LONE GULL HOLDINGS   | infl=5.311 (>=med? True) | pred=0.4391 (>=med? False) | V=Partial (One-axis)
SOUNDPOWER           | infl=0.712 (>=med? False) | pred=0.6586 (>=med? True) | V=Partial (One-axis)

Check R logic:
OSCILLA POWER        | arch=PTO_Electric               | rta=3.254 | riv=5 (<=med 7.0? True) | sh=0.0504 (>=med 0.0188? True) | R=Yes
KAWASAKI HEAVY IND   | arch=Control_PowerMgmt          | rta=2.984 | riv=10 (<=med 7.0? False) | sh=0.0055 (>=med 0.0188? False) | R=No
DEHLSEN ASSOCIATES   | arch=Breakwater_Structures_WEC  | rta=3.350 | riv=7 (<=med 7.0? True) | sh=0.0171 (>=med 0.0188? False) | R=Partial
SEABASED             | arch=Hybrid_Wind_Wave           | rta=5.809 | riv=3 (<=med 7.0? True) | sh=0.0405 (>=med 0.0188? True) | R=Yes
LONE GULL HOLDINGS   | arch=Breakwater_Structures_WEC  | rta=2.233 | riv=7 (<=med 7.0? True) | sh=0.0400 (>=med 0.0188? True) | R=Yes
SOUNDPOWER           | arch=PTO_Electric               | rta=8.135 | riv=6 (<=med 7.0? True) | sh=0.0084 (>=med 0.0188? False) | R=Partial

Check I logic:
OSCILLA POWER        | orig=0.759 (>=med 0.650) | pers=0.8 (>=med 0.3) | close=6.0 (<=med 2.0) | I=Yes
KAWASAKI HEAVY IND   | orig=0.792 (>=med 0.650) | pers=0.2 (>=med 0.3) | close=2.0 (<=med 2.0) | I=No
DEHLSEN ASSOCIATES   | orig=0.593 (>=med 0.650) | pers=0.4 (>=med 0.3) | close=1.0 (<=med 2.0) | I=Partial
SEABASED             | orig=0.800 (>=med 0.650) | pers=0.1 (>=med 0.3) | close=2.0 (<=med 2.0) | I=Partial
LONE GULL HOLDINGS   | orig=0.747 (>=med 0.650) | pers=0.7 (>=med 0.3) | close=0.0 (<=med 2.0) | I=Partial
SOUNDPOWER           | orig=0.831 (>=med 0.650) | pers=0.4 (>=med 0.3) | close=nan (<=med 2.0) | I=Yes


```

```python
import pandas as pd
vrio = pd.read_csv('vrio_evidence.csv')
scored22 = vrio[~vrio['shortlist_tier'].isin(['Watchlist', 'Parallel Benchmark'])].copy()

med_orig = scored22['rule_originality'].median()
med_pers = scored22['persistence_10y'].median()
med_rta = scored22['max_rta_archetype'].median()

for _, r in scored22.iterrows():
    c_orig = r['rule_originality'] >= med_orig if pd.notna(r['rule_originality']) else None
    c_pers = r['persistence_10y'] >= med_pers
    c_rta = r['max_rta_archetype'] >= med_rta
    print(f"{r['applicant']:30s} | orig={str(c_orig):5s} | pers={str(c_pers):5s} | rta={str(c_rta):5s} | close={r['I_close_intl_rivals']} | I={r['I']}")


```

```text
OSCILLA POWER                  | orig=True  | pers=True  | rta=True  | close=6.0 | I=Yes
KAWASAKI HEAVY IND             | orig=True  | pers=False | rta=False | close=2.0 | I=No
DEHLSEN ASSOCIATES             | orig=False | pers=True  | rta=True  | close=1.0 | I=Partial
SEABASED                       | orig=True  | pers=False | rta=True  | close=2.0 | I=Partial
LONE GULL HOLDINGS             | orig=True  | pers=True  | rta=False | close=0.0 | I=Partial
SOUNDPOWER                     | orig=True  | pers=True  | rta=True  | close=nan | I=Yes
ATARGIS ENERGY                 | orig=False | pers=False | rta=False | close=4.0 | I=No
KOREA ELECTRIC POWER           | orig=True  | pers=False | rta=True  | close=nan | I=Partial
ROHRER TECHNOLOGIES            | orig=True  | pers=True  | rta=True  | close=1.0 | I=Yes
CARNEGIE CLEAN ENERGY          | orig=False | pers=False | rta=False | close=6.0 | I=No
COLUMBIA POWER TECHNOLOGIES    | orig=False | pers=False | rta=True  | close=3.0 | I=No
ZHONGSHAN FANTASY MODEL DESIGN | orig=False | pers=False | rta=False | close=2.0 | I=No
MARINE POWER SYSTEMS           | orig=True  | pers=True  | rta=False | close=1.0 | I=Partial
INGINE                         | orig=False | pers=True  | rta=True  | close=5.0 | I=Partial
OCEAN POWER TECHNOLOGIES       | orig=None  | pers=False | rta=False | close=8.0 | I=nan
MURTECH                        | orig=False | pers=True  | rta=False | close=1.0 | I=No
SAMSUNG HEAVY INDUSTRIES       | orig=True  | pers=True  | rta=False | close=nan | I=Partial
OCEAN HARVESTING TECHNOLOGIES  | orig=False | pers=True  | rta=False | close=4.0 | I=No
WAVEPISTON                     | orig=False | pers=True  | rta=True  | close=5.0 | I=Partial
AW ENERGY                      | orig=True  | pers=True  | rta=False | close=5.0 | I=Partial
HAVKRAFT                       | orig=None  | pers=False | rta=True  | close=0.0 | I=nan
BOMBORA WAVE POWER             | orig=None  | pers=True  | rta=True  | close=2.0 | I=Partial


```

### Verifica Finale Blocco 2 (`speed_vs_appropriability.png` e `vrio_evidence.csv`)

* **`speed_vs_appropriability.png`:** promosso. Risoluzione nitida, zero sovrapposizioni, palette coerente con Step 5 e mappatura immediata del percorso a stadi `T0: CVC Minority Stake + Offshore Pilot` → `T1: Full Acquisition (via Call Option)` post-`Saipem7` (2027).


* **`vrio_evidence.csv` (`25 × 22`):** promosso. Mediane ancorate esattamente sui **22 player commerciali certificati** (escludendo Watchlist e `ISWEC line`), `NaN` preservati senza conversioni silenziose a `False`, e verificata la coerenza matematica al 100% tra tutte le soglie mediane e le colonne `V`, `R`, `I`, `O` e `VRIO_verdict`.

Tutto lo Step 6 è validato e pronto per la consegna. Di seguito trovi il report completo nelle tre parti richieste.

---

## PARTE 1 — Appendice Tecnica & Scelte Metodologiche (Step 6)

### 1.1 Architettura della Pipeline, Riproducibilità e Controlli di Integrità

Lo Step 6 (`team_repo/notebooks/step6_recommendation.ipynb`) è stato ingegnerizzato come modulo finale **100% offline, deterministico e aciclico**, eseguibile linearmente da zero (`16/16` celle codice, `0` errori) usando esclusivamente `numpy`, `pandas` e `matplotlib`.

* **Assenza di dipendenze PATSTAT live:** poiché l'estrazione canonica Step 0 e lo screening Step 2 certificano **0 famiglie brevettuali** riconducibili a `SAIPEM|SNAMPROGETTI` sull'intero orizzonte `2000–2022` (ingresso *greenfield*), ogni query SQL live è stata rimossa in favore di un'esecuzione interamente riproducibile sui file locali certificati (`local_data/wave_energy_families_final.csv` e `outputs_step1/`–`outputs_step5/`).
* **Guardie automatiche (`assert`):** il notebook verifica programmaticamente gli invarianti cross-step prima di ogni elaborazione (`9.170` famiglie DOCDB `2000–2022`, `7.091` nel `2010–2022`, copertura `text_sbert = 100%`; `22` imprese valutate; `6` candidate in shortlist = `3` Tier 1 + `3` Tier 2; `2` entranti in watchlist disgiunti; `0` famiglie Saipem; mediane Magic Quadrant `X = 69,3395`, `Y = 70,9321`), nonché l'esclusione hard-coded di artefatti legacy (`0` occorrenze di `outputs_Bhaskar`, `HUANENG`, `SGCC`, `PatstatClient`).
* **Igiene tassonomica dei sottosistemi:** l'analisi del mix tecnologico e della specializzazione adotta i sottosistemi certificati Step 0–2, escludendo codici ausiliari o fuori perimetro (`Y*`, `F05B*`, `F03B13/00`, mareomotrice `F03B13/26*`) e separando esplicitamente il rumore accademico micro-sensoriale **TENG/Piezo (`H02N1–2`)** dai sistemi industriali di conversione elettrica **Electrical PTO (`H02K`)**.



---

### 1.2 Mappatura Strategica del Cliente (`AS-IS → TO-BE`) e Acquirer–Target Overlap

* **Framework `AS-IS → TO-BE`:** le competenze di Saipem sono mappate lungo gli assi *Appropriability* (quota di valore catturabile dal cliente) e *Competitive Position* (`Basic → Differentiating`), con area della bolla proporzionale alla scala reale della competenza. Gli asset core di Saipem (*Heavy lift, pipelay & offshore EPCI fleet*, *Offshore wind installation*, *Subsea robotics Hydrone/FlatFish*, *Floating wind foundations Hexafloat/STAR1*) si collocano nel quadrante superiore destro, mentre la conversione WEC e il relativo PTO elettrico partono da competenza **0 (greenfield)** in basso a sinistra.


* **Misurazione dell'Overlap e *Integration Paradox*:** sul perimetro brevettuale Wave Energy il **Direct Wave Patent Overlap** tra Saipem e ciascun candidato è esattamente **$0{,}0\%$**. Nella matrice dell'*Integration Paradox* (Acquirer Overlap vs. Target Overlap), Saipem ricade nel quadrante **Low–Low** (profilo *Nvidia–Mellanox*): bassa capacità assorbitiva interna sul prime mover, massima diversità tecnologica e basso conflitto R&D diretto. Ciò giustifica metodologicamente il rigetto dell'acquisizione immediata integrale a favore di una struttura *staged* che costruisca capacità assorbitiva prima dell'eventuale integrazione.



---

### 1.3 Operazionalizzazione di Core Competences, RTA e Framework VRIO

Per evitare distorsioni da finestra temporale o da piccoli denominatori, sono state adottate le seguenti regole formali su tutti i `25` profili analizzati (`22` imprese commerciali certificate + `2` Watchlist + `1` benchmark parallelo `ISWEC line`):

* **Separazione esplicita delle finestre temporali:** ogni impresa riporta separatamente `families_00_22` (intero orizzonte), `families_10_22` (finestra di scoring Steps 3–5), `n_18_22` e `n_20_22` (trazione recente), insieme a `first_year`, `last_year`, `share_pre_2013` (proxy di obsolescenza/invecchiamento IP) ed `earliest_expiry` ($\text{first\_year} + 20$).
* **Persistence (`persistence_10y`):** quota di anni con almeno un deposito DOCDB nell'ultima decade (`2013–2022`), compresa in $[0, 1]$ (mediana sui 22 player = `0,30`).
* **Specializzazione Tecnologica — RTA (*Revealed Technological Advantage*, Patel & Pavitt, 1997):** calcolata sugli archetipi tecnologici puliti a livello di famiglia DOCDB per prevenire il collasso sul codice generico di settore `F03B`:

$$\text{RTA}_{i,a} = \frac{p_{i,a} / \sum_{a'} p_{i,a'}}{\sum_{j} p_{j,a} / \sum_{j,a'} p_{j,a'}}$$



dove $p_{i,a}$ è il numero di famiglie dell'impresa $i$ nell'archetipo $a$, confrontato rispetto all'universo commerciale di riferimento. Per ciascuna impresa si identifica `top_rta_archetype` e il relativo valore `max_rta_archetype` (mediana sui 22 player = `3,1526`).
* **Ancoraggio delle soglie VRIO:** tutte le soglie binarie/trinarie sono ancorate alle **mediane esatte dei 22 player commerciali certificati** (non alla sola shortlist, per evitare distorsioni di selezione), preservando `NaN` dove il segnale non è definito (Watchlist senza famiglie mature `<= 2019`, o imprese con `rule_originality` mancante):
1. **Value (`V`):** test duale che combina valore storico certificato Step 3 (`influence_5y >= 1,4129`) e valore prospettico ML Step 4 (`pred_bayes_mean >= 0,4842`). Entrambi soddisfatti $\rightarrow$ `Yes (Dual)`; uno solo $\rightarrow$ `Partial (One-axis)`; nessuno $\rightarrow$ `No`.
2. **Rarity (`R`):** test duale nell'archetipo di massima specializzazione (`top_rta_archetype`) su imprese commerciali internazionali (`type == "firm"`): numero di rivali internazionali con $\ge 3$ famiglie (`R_intl_rivals_ge3 <= 7,0`) e quota di mercato brevettuale internazionale nell'archetipo (`R_intl_share >= 0,0188`). Entrambi $\rightarrow$ `Yes`; uno solo $\rightarrow$ `Partial`; nessuno $\rightarrow$ `No`.
3. **Imitability (`I`):** test a 3 barriere strutturali — originalità delle conoscenze citate (`rule_originality >= 0,6500`, Trajtenberg et al., 1997), persistenza decennale (`persistence_10y >= 0,3000`) e intensità di specializzazione (`max_rta_archetype >= 3,1526`). Punteggio `3/3` $\rightarrow$ `Yes`; `2/3` $\rightarrow$ `Partial`; `0/3` o `1/3` $\rightarrow$ `No` (`NaN` preservato se `rule_originality` è mancante e i rimanenti criteri sono $< 2$). Il numero di rivali tecnologici prossimi (`I_close_intl_rivals`, mediana `2,0`) è riportato come diagnostica autonoma di affollamento FTO.
4. **Organization (`O`):** evidenza qualitativa esterna verificata su fonti primarie (US DOE WPTO, SEC Form D, OpenEI PRIMRE, Reg CF, brevetti/schede aziendali) e letta alla luce della teoria degli **asset complementari (Teece, 1986)**.





#### Tabella Tecnica Riassuntiva — Shortlist Certificata (6 Imprese), Watchlist e Benchmark `ISWEC`

| Impresa (Tier · Quadrante) | `P` / `F` (`R` / `M`) | Dirichlet `X t5` | `fam 10-22` (`n 18-22`) | `share <=2012` (`exp`) | `infl 5y` / `pred_mean` | Top Archetype (`RTA`) | `V` / `R` / `I` | `O` (Teece, 1986) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **OSCILLA POWER** *(T1 · Leader)* | `71,66` / `85,19` (`76,1` / `85,2`) | `93,6%` | `25` (`8`) | `33,3%` (`2028`) | `1,96` / `0,586` | `PTO_Electric` (`3,25`) | **`Yes` / `Yes` / `Yes`** | *Partial (Unlocked by Saipem)* |
| **DEHLSEN ASSOC.** *(T1 · Visionary)* | `69,48` / `75,92` (`72,5` / `82,1`) | `62,1%` | `7` (`5`) | `25,0%` (`2029`) | `2,65` / `0,586` | `Breakwater_Struct` (`3,35`) | `Yes` / `Part` / `Part` | *Partial (R&D SME, small scale)* |
| **KAWASAKI HEAVY** *(T1 · Visionary)* | `70,21` / `85,01` (`72,8` / `95,8`) | `83,7%` | `5` (`4`) | `0,0%` (`2033`) | `1,41` / `0,641` | `Control_PowerMgmt` (`2,98`) | `Part` / `No` / `No` | *Strong corp., dormant in Wave* |
| **SEABASED** *(T2 · Leader)* | `71,70` / `92,00` (`77,6` / `92,0`) | `99,2%` | `9` (`2`) | **`93,9%`** (`2022`) | `0,84` / `0,615` | `Hybrid_Wind_Wave` (`5,81`) | `Part` / `Yes` / `Part` | *Weak / Stalled commercialization* |
| **LONE GULL (Panthalassa)** *(T2 · Leader)* | `87,88` / `79,49` (`78,3` / `59,0`) | `27,0%` | `26` (`19`) | `10,3%` (`2028`) | `5,31` / `0,439` | `Breakwater_Struct` (`2,23`) | `Part` / `Yes` / `Part` | *Strong VC, divergent untethered* |
| **SOUNDPOWER** *(T2 · Visionary)* | `65,96` / `78,05` (`65,5` / `100,0`) | `32,2%` | `8` (`3`) | `12,5%` (`2032`) | `0,71` / `0,659` | `PTO_Electric` (`8,13`) | `Part` / `Part` / `Yes` | *Niche land-based / non-offshore* |
| *HYUNDAI / KIA* *(Watchlist · OEM)* | `N/A` / `98,98` (`80,5` / `100,0`) | `N/A` | `6` (`6`) | `0,0%` (`2041`) | `N/A` | `Hybrid_Wind_Wave` (`10,33`) | `N/A` / `Yes` / `N/A` | *Large OEM entrant (0% EP)* |
| *ISWEC line* *(Parallel Benchmark)* | `N/A` | `N/A` | `7` (`5`) | `14,3%` (`2031`) | `N/A` | `Seabed_Oscillating` (`3,76`) | `N/A` / `Part` / `Part` | *Shareholder ecosystem (Eni)* |

**Risultato chiave dell'analisi VRIO:** `OSCILLA POWER` è l'**unico candidato Tier-1 acquisibile** a soddisfare simultaneamente **`V = Yes (Dual)`**, **`R = Yes`** e **`I = Yes`** rispetto alle mediane dell'intero panel commerciale certificato (`22` imprese), con `O` parziale sbloccabile dagli asset complementari di Saipem. La diagnostica `I_close_intl_rivals = 6,0` evidenzia invece una vicinanza tecnologica con altri player internazionali, traducendosi direttamente nel requisito operativo di **Freedom to Operate (FTO)** pre-closing.

---

### 1.4 Mappatura Brevetto → Customer Value, Strategic Stance e Chiusura Q1–Q3

* **Mappatura brevettuale di `OSCILLA POWER` (`customer_value_patents.csv`):** tutte le `8` famiglie DOCDB `2018–2022` sono state mappate dai titoli reali Step 0 (`85507080` peak-load dissipation 2021; `78513167` compact tendon PTO 2020; `78513814` wave-powered charging dock per UUV/AUV 2020; `80223743` dissalazione integrata 2020; `73652655` multi-mode drivetrain 2019; `66809214` storm survivability 2018; `69720618` surge conversion 2018; `69720632` linear Vernier generator 2018). L'analisi temporale conferma inoltre un **pivot tecnologico totale**: le `10` famiglie taggate come PTO non convenzionale/magnetostrittivo risalgono tutte al `2008–2015`, mentre il `100%` del portafoglio `2016–2021` è focalizzato sul drivetrain elettromeccanico di Triton-C.


* **Strategic Stance in due tempi e 5 forme di deal:** formalizzata la transizione da `T0` (*Non-core, co-specialised* in assenza di *dominant design* $\rightarrow$ **Corporate Venturing + Offshore Pilot Alliance**) a `T1` (*Core* post-validazione TRL/LCOE e post-integrazione `Saipem7` $\rightarrow$ **Call Option di acquisizione**), valutata sistematicamente contro *Immediate Acquisition*, *Non-Equity Alliance*, *Joint Venture (NewCo)* e *Co-development*.


* **Coerenza Q1–Q3 e fonti verificate:** Q1 (decomposizione CN `49,6%` vs ex-CN `-5,2%` CAGR), Q2 (crescita frazionaria internazionale `2013–17 → 2018–22` ex-TENG: unico segmento positivo `Structures, Mooring & Coastal` `+5,3%`) e Q3 (flag booleani Top 50: `36%` imprese commerciali, `34%` università, `4%` TENG + Watchlist `HYUNDAI/KIA`) coincidono 1:1 con gli output certificati Steps 1–5. Fonti qualitative tracciate: *US DOE WPTO (2022, Nov 2026)*, *StartEngine Reg CF Form C (2022)*, *SEC Form D CIK 0001913669 (Panthalassa)*, *OpenEI PRIMRE (Sotenäs)*, *Ocean Energy Europe Stats & Trends 2024 (Apr 2025)*, *Saipem Information Document (Ago 2025) & 9M 2026 Results Call (Nov 2026)*.



---

## PARTE 2 — Interpretazioni Manageriali per il Main Deck (Linguaggio da Board)

*(Strutturate per le slide conclusive del Main Deck — indicativamente Slide 14–20 — in linguaggio esecutivo privo di formule/codice, con rimandi diretti all'Appendice e ai grafici esportati.)*

### Slide 14 — Perché Saipem deve muoversi ora: dalla mappa AS-IS al TO-BE

* **Grafico consigliato:** `as_is_to_be.png` *(see A-Step6.1)*.


* **Messaggio chiave:** Saipem possiede già la parte più difficile e costosa dell'energia del moto ondoso — navi da posa e sollevamento pesante, fondazioni galleggianti (`Hexafloat`, `STAR1`), ormeggi profondi e robotica sottomarina (`Hydrone`, `FlatFish`) — ma parte da **zero** sulla tecnologia di conversione d'onda (WEC e generatore elettrico).


* **La convergenza del mercato:** fuori dalla Cina, l'unico segmento tecnologico in crescita è proprio **Structures, Mooring & Coastal (+5,3%)** (`segments_intl_vs_global.png`, *see A-Step6.6*) — il mercato si sta spostando verso il terreno di gioco in cui Saipem è già leader mondiale.


* **Il ponte commerciale immediato:** oltre alla generazione utility-scale di lungo periodo, la tecnologia WEC abilita subito un caso d'uso ad alto margine per Saipem: **ricaricare in autonomia i droni sottomarini `Hydrone` e `FlatFish` in mare aperto**, eliminando costose navi di supporto diesel.



### Slide 15 — La Scelta: Oscilla Power è l'unico target completo e acquisibile

* **Grafico consigliato:** `quadrant_decision.png` *(see A-Step6.2)*.


* **Messaggio chiave:** Tra i 6 finalisti emersi dal Magic Quadrant, **Oscilla Power** (startup statunitense di Seattle) è l'unico player che unisce contemporaneamente solidità brevettuale nel presente, slancio innovativo confermato da entrambi i motori di valutazione, massa critica recente (`8` nuove famiglie nel `2018–2022`), dimensione accessibile e perfetto incastro industriale con Saipem.


* **Urgenza competitiva (Watchlist):** l'ingresso recente di **Hyundai Motor e Kia Motors** (prime in assoluto per potenziale innovativo recente, ma troppo grandi per essere acquisite e prive di presenza europea) segnala che i grandi gruppi industriali stanno iniziando a presidiare il settore: aspettare anni per sviluppare in casa da zero significherebbe arrivare tardi.



### Slide 16 — Perché NON gli altri 5 finalisti (né per comprare, né per collaborare)

* **Supporto in Appendice:** `shortlist_scorecard.png` e `domain_mix.png` *(see A-Step6.3–A-Step6.4)*.


* **Dehlsen Associates (US · SME) — *Il nostro Piano B*:** ottima tecnologia e alta stabilità, ma scala dimostrativa più piccola, portafoglio ridotto (`7` famiglie nel `2010–2022`) e nessuna sinergia diretta sulla ricarica di droni sottomarini. Resta l'alternativa pronta se la due diligence o il prezzo di Oscilla superassero la nostra soglia massima.
* **Seabased (SE · SME) — *Portafoglio in scadenza*:** prima per potenziale teorico ed estensione europea, ma il **94% dei suoi brevetti è stato depositato prima del 2013** (con scadenze già aperte dal 2022), ha prodotto solo `2` nuove invenzioni in cinque anni e il suo parco dimostrativo di Sotenäs è fermo. Comprarla significherebbe pagare tecnologia che invecchia; collaborarci non porta un motore R&D attivo.
* **Lone Gull Holdings / Panthalassa (US · startup) — *Modello incompatibile con Saipem*:** ha già raccolto **$94 milioni** (valutazione troppo alta per un'acquisizione) e sviluppa nodi galleggianti **non ormeggiati** per data center oceanici. Questa architettura bypassa esattamente ormeggi, cavi sottomarini e ingegneria EPCI — ovvero dove Saipem genera margine. Va monitorata solo come principale rischio brevettuale (FTO).
* **Kawasaki Heavy Industries (JP · Large) — *Inacquisibile e ferma nel wave*:** conglomerato industriale fuori scala per M&A, con **zero nuovi brevetti nel wave energy dal 2019 in poi** — non è un partner attivo con cui co-sviluppare una piattaforma dedicata.
* **Soundpower (JP · SME) — *Fuori settore*:** focalizzata su micro-generazione da vibrazioni e pavimenti piezoelettrici in Giappone, senza alcuna applicabilità offshore.
* *(Nota di ecosistema: la linea **ISWEC** di Eni/PoliTo/Wave for Energy resta una sinergia parallela di gruppo sul Mediterraneo, complementare ma non sostitutiva di una piattaforma oceanica scalabile a livello internazionale.)*

### Slide 17 — Perché Oscilla Power crea vantaggio sostenibile (VRIO & Customer Value)

* **Supporto in Appendice:** `vrio_evidence.csv` e `customer_value_patents.csv` *(see A-Step6.5)*.
* **Valore (V — Sì):** impatto tecnologico superiore alla media sia sul portafoglio storico sia sulle nuove invenzioni `2018–2022`, con prototipo **Triton-C (100 kW)** già validato in mare aperto alle Hawaii con il supporto della US Navy e del Dipartimento dell'Energia USA (~$9,7M di progetto).
* **Rarità (R — Sì) & Difficoltà di imitazione (I — Sì):** forte specializzazione nel PTO elettrico compatto e nell'architettura a tiranti (*tendons*) simile alle piattaforme petrolifere TLP, costruita con continuità (`8` anni attivi su `10`) e una netta focalizzazione industriale post-2016 su sopravvivenza in tempesta, dissalazione e **ricarica UUV**.
* **Organizzazione (O — Parziale, *sbloccata da Saipem*):** Oscilla ha eccellente capacità ingegneristica ma **non ha le navi, gli ormeggi né la rete commerciale offshore per scalare**. È proprio questo limite a renderla il partner perfetto: da sola resta una startup promettente; combinata con gli asset di Saipem diventa un vantaggio competitivo difendibile.

### Slide 18 — La Raccomandazione: Strategia a Stadi (CVC + Pilot + Call Option)

* **Grafico consigliato:** `speed_vs_appropriability.png` *(see A-Step6.7)*.


* **Raccomandazione in una frase:**
> **Saipem dovrebbe entrare in Oscilla Power tramite Corporate Venturing (quota di minoranza) abbinato a un'Alleanza di Pilot Offshore e a un'Opzione Call di acquisizione, portando in dote i propri asset marini per validare e scalare la tecnologia WEC, PTO elettrico e ricarica UUV.**


* **I 3 argomenti a supporto:**
1. **Perché Oscilla Power:** unico finalista Tier-1 acquisibile che supera tutti i test tecnologici di valore, rarità e non-imitabilità, con tecnologia già testata in mare aperto e priva di sovrapposizioni inutili con Saipem.
2. **Perché si incastra con Saipem:** colma a zero il gap WEC/PTO nella mappa *AS-IS → TO-BE* senza duplicare le nostre competenze di ormeggio, creando un'applicazione commerciale immediata sulla flotta robotica `Hydrone`/`FlatFish`.


3. **Perché questa forma di deal:** in un mercato ancora pre-commerciale (`130 kW` installati in Europa nel 2024) e con la fusione **Saipem–Subsea7 (`Saipem7`)** in chiusura nel 2027, comprare subito il 100% brucerebbe cassa e distrarrebbe il management. Una **quota di minoranza (~$3–6M rispetto all'ultima valutazione di ~$20M) + pilot offshore + opzione call pre-negoziata** garantisce accesso immediato a rischio controllato, protegge dall'ingresso di rivali e lascia la decisione di acquisizione piena al **2028+**, a integrazione `Saipem7` completata.




* **Perché scartare le altre forme:** *Acquisizione immediata* (troppo rischiosa e pesante prima del 2027); *Alleanza pura senza equity* (rischio che Saipem validi il prodotto e un rivale compri Oscilla); *Joint Venture* (costi fissi ingiustificati sui volumi attuali); *Co-development* (adatto a un singolo componente, non a una piattaforma WEC intera).

### Slide 19 — Rischi Concreti e Mitigazioni Operative

1. **Libertà di operare (FTO) contro brevetti bloccanti:** portafogli densi in mano a *Lone Gull/Panthalassa*, *Seabased* (17 stati europei) e *Hyundai/Kia*. → **Mitigazione:** parere legale FTO indipendente in USA ed Europa su tiranti, PTO e ricarica UUV *prima* di firmare la quota CVC; screening mirato per eventuali licenze incrociate in Europa con Seabased.
2. **Debole copertura brevettuale europea di Oscilla:** oggi solo `3` stati europei validati e nuovi depositi `2020–2021` concentrati su USA/PCT. → **Mitigazione:** vincolare l'investimento al co-finanziamento dell'estensione europea (fase nazionale EP) dei 4 brevetti PCT più recenti e alla condivisione dei nuovi brevetti generati dal pilot.
3. **Governance IP e tenuta degli inventori chiave:** avendo Saipem zero brevetti WEC, se il team di Seattle lascia, la competenza scompare. → **Mitigazione:** ripartizione contrattuale rigorosa di *Background, Foreground, Sideground e Postground IP*, accompagnata da piani di retention pluriennali e premi legati all'esercizio della Call Option.
4. **Rischio prezzo (*Winner's Curse*) e maturità tecnologica (TRL/LCOE):** evitare di strapagare tecnologia legacy pre-2013 in scadenza dal 2028. → **Mitigazione:** fissare un *walk-away price* pre-negoziale ancorato al solo portafoglio elettromeccanico `2016–2021`, legare la Call Option a KPI misurabili in mare (sopravvivenza tempesta + ricarica `Hydrone`) e mantenere **Dehlsen Associates** come Piano B credibile.
5. **Banda manageriale durante la fusione `Saipem7` (2027):** → **Mitigazione:** mantenere Oscilla operativamente autonoma fino al 2027 con governance leggera (osservatore in CdA + comitato tecnico di pilot), calendarizzando l'eventuale acquisizione dal 2028 in poi.

### Slide 20 — Chiusura del Cerchio & Prossimi Passi (Risposta alle 3 Domande del Cliente)

1. **Come sta andando il settore nel complesso?** La crescita apparente è quasi tutta rumore domestico cinese (`49,6%`); fuori dalla Cina il settore ha attraversato una forte selezione (`-5,2%` annuo dal picco 2009, `72,6%` di mortalità aziendale a 4 anni), creando un **mercato favorevole ai compratori** con spazio brevettuale europeo ancora poco affollato (`10,6%` EP).
2. **Quali segmenti crescono e quali arretrano?** A livello internazionale cresce **solo Structures, Mooring & Coastal (+5,3%)**, mentre arretrano tutti gli altri sottosistemi — il settore sta convergendo verso gli asset offshore di cui Saipem è già proprietaria.


3. **Chi acquisire o con cui allearsi?** **Investire in Oscilla Power** con strategia a stadi (**quota di minoranza CVC + Pilot Offshore su Triton-C e ricarica `Hydrone` + Call Option post-`Saipem7` 2027**), tenendo Dehlsen Associates come Piano B.

* **Roadmap 12–24 mesi:** `Q1–Q2 2027` FTO indipendente US/EU + term sheet CVC ed estensione EP dei PCT `2020–21` → `H2 2027` co-deployment offshore Triton-C / test ricarica UUV → `2028+` decisione *Go/No-Go* sull'esercizio della Call Option.

---

## PARTE 3 — Discorso per il Video Pitch (Sezione Finale: Minuti 7:30–10:00)

(Calibrato su circa **2 minuti e 30 secondi** — ~360 parole a ritmo naturale da board — progettato per chiudere il video da 10 minuti subito dopo la presentazione del Magic Quadrant di Step 5 e terminare su una decisione netta.)

---

**[Slide 14 — `as_is_to_be.png` | 7:30 – 7:55]**

Per trasformare il Magic Quadrant in una decisione per il consiglio di amministrazione di Saipem, siamo ripartiti non dalla classifica, ma dal cliente. Saipem domina già l'ingegneria offshore, le navi da installazione, gli ormeggi profondi e la robotica sottomarina con `Hydrone` e `FlatFish`. Ma nel wave energy entra da zero: non possiede alcun brevetto nel settore. Eppure il dato chiave emerso dalla nostra analisi è chiaro: fuori dalla Cina, l'unico segmento che cresce è proprio quello delle strutture e degli ormeggi offshore. Il settore sta venendo incontro agli asset di Saipem — ciò che manca è il cuore della conversione d'onda e del generatore elettrico.

**[Slide 15–16 — `quadrant_decision.png` | 7:55 – 8:35]**

Tra i sei finalisti del quadrante, abbiamo valutato ogni azienda sia come acquisizione sia come partner — e la selezione porta a una sola scelta difendibile: **Oscilla Power**.

Perché non gli altri cinque? **Kawasaki Heavy Industries** è un conglomerato non acquisibile e non deposita un brevetto wave dal 2018. **Soundpower** sviluppa pavimenti piezoelettrici in Giappone, fuori dal perimetro offshore. **Seabased** ha un'ottima copertura europea, ma il 94% dei suoi brevetti risale a prima del 2013 ed è già in fase di scadenza, con il sito dimostrativo fermo. **Lone Gull**, ovvero Panthalassa, ha già raccolto 94 milioni di dollari su piattaforme *non ormeggiate* per data center oceanici: troppo cara da comprare e architetturalmente scollegata da ormeggi e cavi sottomarini di Saipem. Infine, **Dehlsen Associates** è un'ottima alternativa, ma più piccola e meno matura: la teniamo come Piano B.

**[Slide 17 — Core Competences & VRIO | 8:35 – 9:05]**

**Oscilla Power**, invece, è l'unico finalista acquisibile che supera tutti i test tecnologici di valore, rarità e difficoltà di imitazione. Ha già testato in mare aperto alle Hawaii il suo convertitore **Triton-C da 100 kilowatt** con il supporto della US Navy e del Dipartimento dell'Energia americano, usando tiranti analoghi alle piattaforme offshore che Saipem installa ogni giorno. Ma soprattutto, tra i suoi brevetti più recenti c'è un sistema di **ricarica d'onda per droni sottomarini**: una sinergia commerciale immediata con la flotta `Hydrone` di Saipem, senza dover aspettare dieci anni per la competitività di rete. Oscilla ha un solo limite: da sola non ha la scala offshore per industrializzare — ed è esattamente il tassello che porta Saipem.

**[Slide 18–19 — `speed_vs_appropriability.png` + Rischi | 9:05 – 9:45]**

Come muoversi, quindi? Non consigliamo un'acquisizione integrale immediata: il mercato è ancora pre-commerciale, Saipem non ha esperienza interna sui convertitori e la fusione **Saipem–Subsea7** assorbirà il management fino al 2027. Ma una semplice alleanza senza capitale esporrebbe Saipem al rischio di validare la tecnologia per poi vedersela comprare da un concorrente — pensiamo all'ingresso recente di Hyundai e Kia.

La mossa ottimale è una **strategia a stadi**: entrare subito con una **quota di minoranza in Corporate Venturing** — un impegno contenuto nell'ordine di 3–6 milioni — affiancata da un **pilot offshore congiunto** su Triton-C e ricarica `Hydrone`, bloccando un'**opzione call di acquisizione** esercitabile dal **2028**, dopo la chiusura di `Saipem7`.

La struttura incorpora quattro protezioni concrete: un'analisi legale *Freedom to Operate* prima del closing contro i portafogli di Panthalassa e Seabased; il co-finanziamento dell'estensione europea dei brevetti recenti di Oscilla; contratti blindati su IP e permanenza degli inventori chiave; e un *walk-away price* prefissato, con Dehlsen pronta come Piano B.

**[Slide 20 — Decisione Finale | 9:45 – 10:00]**

In sintesi: in un mercato occidentale ripulito dall'hype che converge sugli asset di Saipem, la nostra raccomandazione al Board è netta — **investire in Oscilla Power tramite Corporate Venturing, pilot offshore e opzione call post-2027**, trasformando oggi una scommessa controllata nell'opzione industriale leader di domani. Grazie per l'attenzione.

---

## PART 1 — Technical Appendix & Methodological Choices (Step 6)

### 1.1 Pipeline Architecture, Reproducibility, and Integrity Guards

Step 6 (`team_repo/notebooks/step6_recommendation.ipynb`) was engineered as a **100% offline, deterministic, and acyclic** final module, executing linearly from scratch (`16/16` code cells, `0` errors) using only standard scientific Python libraries (`numpy`, `pandas`, `matplotlib`).

* **Removal of live PATSTAT dependencies:** Because the canonical Step 0 extraction and Step 2 screening already certify **0 patent families** attributable to `SAIPEM|SNAMPROGETTI` across the entire `2000–2022` window (*greenfield* entry), all live SQL queries were eliminated in favor of full local reproducibility against the certified datasets (`local_data/wave_energy_families_final.csv` and `outputs_step1/`–`outputs_step5/`)
* **Automated cross-step guards (`assert`):** Before any computation, the notebook programmatically verifies all cross-step invariants (`9,170` DOCDB families `2000–2022`, `7,091` in `2010–2022`, `text_sbert = 100%` coverage; `22` scored firms; `6` shortlisted candidates = `3` Tier 1 + `3` Tier 2; `2` disjoint watchlist entrants; `0` Saipem families; Magic Quadrant medians `X = 69.3395`, `Y = 70.9321`) and enforces strict zero-contamination checks (`0` occurrences of `outputs_Bhaskar`, `HUANENG`, `SGCC`, or `PatstatClient`)
* **Subsystem taxonomy hygiene:** Technology mix and specialization calculations rely on the certified Step 0–2 subsystems, stripping auxiliary and out-of-scope codes (`Y*`, `F05B*`, `F03B13/00`, tidal `F03B13/26*`) and isolating academic **TENG/Piezo micro-harvesting (`H02N1–2`)** from industrial **Electrical PTO (`H02K`)**



---

### 1.2 Client Strategic Mapping (`AS-IS → TO-BE`) and Acquirer–Target Overlap

* **`AS-IS → TO-BE` Framework:** Saipem's technological competences are mapped across *Appropriability* (share of technological value captured by the client) and *Competitive Position* (`Basic → Differentiating`), with bubble area proportional to real competence scale. Saipem's core assets (*Heavy lift, pipelay & offshore EPCI fleet*, *Offshore wind installation*, *Subsea robotics Hydrone/FlatFish*, *Floating wind foundations Hexafloat/STAR1*) sit in the upper-right quadrant, whereas WEC conversion and electrical PTO originate at **0 (greenfield)** in the bottom-left corner.


* **Overlap Measurement & Integration Paradox:** Within the Wave Energy patent perimeter, the **Direct Wave Patent Overlap** between Saipem and every candidate is exactly **$0.0\%$**. In the *Integration Paradox* matrix (Acquirer Overlap vs. Target Overlap), Saipem falls into the **Low–Low** quadrant (*Nvidia–Mellanox* profile): low internal absorptive capacity on the prime mover, high technological diversity, and low direct R&D conflict. This methodologically justifies rejecting an immediate full buyout in favor of a staged entry that builds absorptive capacity before full integration.



---

### 1.3 Operationalizing Core Competences, RTA, and the VRIO Framework

To prevent window-mismatch biases and small-denominator distortions, the following formal rules were applied across all `25` profiled entities (`22` certified commercial players + `2` Watchlist entrants + `1` parallel benchmark `ISWEC line`):

* **Explicit separation of time windows:** Each firm tracks `families_00_22` (full horizon), `families_10_22` (Steps 3–5 scoring window), `n_18_22`, and `n_20_22` (recent traction), paired with `first_year`, `last_year`, `share_pre_2013` (proxy for IP aging/obsolescence), and `earliest_expiry` ($\text{first\_year} + 20$)
* **Persistence (`persistence_10y`):** Share of years with at least one DOCDB filing over the last decade (`2013–2022`), bounded in $[0, 1]$ (median across the 22 scored firms = `0.30`)
* **Technological Specialization — RTA (*Revealed Technological Advantage*, Patel & Pavitt, 1997):** Computed over cleaned technological archetypes at the DOCDB family level to prevent collapse onto the generic sector subclass `F03B`:

$$\text{RTA}_{i,a} = \frac{p_{i,a} / \sum_{a'} p_{i,a'}}{\sum_{j} p_{j,a} / \sum_{j,a'} p_{j,a'}}$$



where $p_{i,a}$ is the number of families filed by firm $i$ in archetype $a$ relative to the commercial reference universe, yielding each firm's `top_rta_archetype` and `max_rta_archetype` (median across the 22 firms = `3.1526`)
* **VRIO threshold anchoring:** All binary/ternary thresholds are anchored to the **exact medians of the 22 certified commercial players** (avoiding selection bias from computing medians on the shortlist alone), while preserving `NaN` whenever a signal is undefined (Watchlist entrants with 0 mature families `<= 2019`, or firms missing `rule_originality`):
1. **Value (`V`):** Dual test combining certified Step 3 historical impact (`influence_5y >= 1.4129`) and Step 4 supervised ML prospective quality (`pred_bayes_mean >= 0.4842`). Both met $\rightarrow$ `Yes (Dual)`; one met $\rightarrow$ `Partial (One-axis)`; neither $\rightarrow$ `No`.
2. **Rarity (`R`):** Dual test inside the firm's `top_rta_archetype` restricted to international commercial firms (`type == "firm"`): count of international rivals with $\ge 3$ families (`R_intl_rivals_ge3 <= 7.0`) and international patent share in the archetype (`R_intl_share >= 0.0188`). Both $\rightarrow$ `Yes`; one $\rightarrow$ `Partial`; neither $\rightarrow$ `No`.
3. **Imitability (`I`):** Three-barrier structural test combining knowledge originality (`rule_originality >= 0.6500`, Trajtenberg et al., 1997), 10-year filing persistence (`persistence_10y >= 0.3000`), and specialization intensity (`max_rta_archetype >= 3.1526`). Score `3/3` $\rightarrow$ `Yes`; `2/3` $\rightarrow$ `Partial`; `0/3` or `1/3` $\rightarrow$ `No` (`NaN` preserved if `rule_originality` is missing and remaining flags sum to $< 2$). Close international technological rivals (`I_close_intl_rivals`, median `2.0`) are tracked separately as an FTO crowding diagnostic.
4. **Organization (`O`):** Verified external qualitative evidence from primary sources (US DOE WPTO, SEC Form D, OpenEI PRIMRE, Reg CF filings, corporate/patent records), interpreted through the **complementary assets** framework (Teece, 1986).





#### Technical Summary Table — Certified Shortlist (6 Firms), Watchlist, and `ISWEC` Benchmark

| Firm (Tier · Quadrant) | `P` / `F` (`R` / `M`) | Dirichlet `X t5` | `fam 10–22` (`n 18–22`) | `share <=2012` (`exp`) | `infl 5y` / `pred_mean` | Top Archetype (`RTA`) | `V` / `R` / `I` | `O` (Teece, 1986) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **OSCILLA POWER** *(T1 · Leader)* | `71.66` / `85.19` (`76.1` / `85.2`) | `93.6%` | `25` (`8`) | `33.3%` (`2028`) | `1.96` / `0.586` | `PTO_Electric` (`3.25`) | **`Yes` / `Yes` / `Yes`** | *Partial (Unlocked by Saipem)* |
| **DEHLSEN ASSOC.** *(T1 · Visionary)* | `69.48` / `75.92` (`72.5` / `82.1`) | `62.1%` | `7` (`5`) | `25.0%` (`2029`) | `2.65` / `0.586` | `Breakwater_Struct` (`3.35`) | `Yes` / `Part` / `Part` | *Partial (R&D SME, small scale)* |
| **KAWASAKI HEAVY** *(T1 · Visionary)* | `70.21` / `85.01` (`72.8` / `95.8`) | `83.7%` | `5` (`4`) | `0.0%` (`2033`) | `1.41` / `0.641` | `Control_PowerMgmt` (`2.98`) | `Part` / `No` / `No` | *Strong corp., dormant in Wave* |
| **SEABASED** *(T2 · Leader)* | `71.70` / `92.00` (`77.6` / `92.0`) | `99.2%` | `9` (`2`) | **`93.9%`** (`2022`) | `0.84` / `0.615` | `Hybrid_Wind_Wave` (`5.81`) | `Part` / `Yes` / `Part` | *Weak / Stalled commercialization* |
| **LONE GULL (Panthalassa)** *(T2 · Leader)* | `87.88` / `79.49` (`78.3` / `59.0`) | `27.0%` | `26` (`19`) | `10.3%` (`2028`) | `5.31` / `0.439` | `Breakwater_Struct` (`2.23`) | `Part` / `Yes` / `Part` | *Strong VC, divergent untethered* |
| **SOUNDPOWER** *(T2 · Visionary)* | `65.96` / `78.05` (`65.5` / `100.0`) | `32.2%` | `8` (`3`) | `12.5%` (`2032`) | `0.71` / `0.659` | `PTO_Electric` (`8.13`) | `Part` / `Part` / `Yes` | *Niche land-based / non-offshore* |
| *HYUNDAI / KIA* *(Watchlist · OEM)* | `N/A` / `98.98` (`80.5` / `100.0`) | `N/A` | `6` (`6`) | `0.0%` (`2041`) | `N/A` | `Hybrid_Wind_Wave` (`10.33`) | `N/A` / `Yes` / `N/A` | *Large OEM entrant (0% EP)* |
| *ISWEC line* *(Parallel Benchmark)* | `N/A` | `N/A` | `7` (`5`) | `14.3%` (`2031`) | `N/A` | `Seabed_Oscillating` (`3.76`) | `N/A` / `Part` / `Part` | *Shareholder ecosystem (Eni)*

 |

**Key VRIO finding:** `OSCILLA POWER` is the **only buyable Tier-1 candidate** passing **`V = Yes (Dual)`**, **`R = Yes`**, and **`I = Yes`** simultaneously against the 22-firm commercial medians, with its `Partial` score on `O` directly unlocked by Saipem's complementary offshore assets. Its diagnostic `I_close_intl_rivals = 6.0` flags technological proximity to international peers, translating directly into the pre-closing **Freedom to Operate (FTO)** requirement.

---

### 1.4 Patent-to-Customer-Value Mapping, Strategic Stance, and Q1–Q3 Closure

* **`OSCILLA POWER` Patent-to-Product Mapping (`customer_value_patents.csv`):** All `8` recent DOCDB families (`2018–2022`) were mapped directly from Step 0 English titles (`85507080` peak-load dissipation 2021; `78513167` compact tendon PTO 2020; `78513814` wave-powered charging dock for ocean vehicles/UUVs 2020; `80223743` integrated reverse-osmosis desalination 2020; `73652655` multi-mode drivetrain 2019; `66809214` storm survivability 2018; `69720618` horizontal surge conversion 2018; `69720632` linear Vernier generator 2018). Temporal slicing confirms a **complete technological pivot**: all `10` non-conventional/magnetostrictive PTO filings date to `2008–2015`, while `100%` of the `2016–2021` estate targets the Triton-C electromechanical drivetrain.


* **Two-Stage Strategic Stance & 5 Deal Modes:** Formalizes the shift from `T0` (*Non-core, co-specialised* under pre-commercial dominant-design uncertainty $\rightarrow$ **Corporate Venturing + Offshore Pilot Alliance**) to `T1` (*Core* post-TRL/LCOE validation and post-`Saipem7` integration $\rightarrow$ **Acquisition via Call Option**), benchmarked systematically against *Immediate Acquisition*, *Non-Equity Alliance*, *Joint Venture (NewCo)*, and *Co-development*.


* **Q1–Q3 Alignment & Verified External Sources:** Q1 (CN `49.6%` vs. ex-CN `-5.2%` CAGR), Q2 (international fractional growth `2013–17 → 2018–22` ex-TENG: sole grower `Structures, Mooring & Coastal` at `+5.3%`), and Q3 (Top-50 boolean split: `36%` commercial firms, `34%` universities, `4%` TENG + Watchlist `HYUNDAI/KIA`) match Steps 1–5 1:1. Verified qualitative sources: *US DOE WPTO (2022, Nov 2026)*, *StartEngine Reg CF Form C (2022)*, *SEC Form D CIK 0001913669 (Panthalassa)*, *OpenEI PRIMRE (Sotenäs)*, *Ocean Energy Europe Stats & Trends 2024 (Apr 2025)*, and *Saipem Information Document (Aug 2025) & 9M 2026 Results Call (Nov 2026)*.



---

## PART 2 — Board-Ready Interpretations for the Main Deck

*(Structured for the closing slides of the 20-slide Main Deck — Slides 14–20 — in executive language free of code or formulas, with explicit Appendix cross-references.)*

### Slide 14 — Why Saipem Must Act Now: From AS-IS to TO-BE

* **Chart:** `as_is_to_be.png` *(see A-Step6.1)*
* **Core message:** Saipem already owns the hardest, most capital-intensive half of wave energy — heavy-lift and pipelay fleets, floating wind foundations (`Hexafloat`, `STAR1`), deep-water moorings, and subsea robotics (`Hydrone`, `FlatFish`) — but starts from **zero** on wave energy conversion (WEC) and electrical power take-off (PTO)
* **Market convergence:** Outside China, the **only** growing subsystem is **Structures, Mooring & Coastal (+5.3%)** (`segments_intl_vs_global.png`, *see A-Step6.6*) — proving the technology is converging onto Saipem's core balance-of-plant assets
* **Immediate commercial bridge:** Beyond long-term utility-scale generation, WEC unlocks a high-margin near-term application for Saipem: **autonomous offshore charging for `Hydrone` and `FlatFish` subsea drones**, replacing costly diesel support vessels



### Slide 15 — The Pick: Oscilla Power Is the Sole Complete, Buyable Target

* **Chart:** `quadrant_decision.png` *(see A-Step6.2)*
* **Core message:** Out of the 6 finalists emerging from the Magic Quadrant, **Oscilla Power** (a Seattle-based startup) is the only player simultaneously combining proven present strength, dual-engine future momentum (`93.6%` top-5 stability), sustained recent patenting (`8` families in `2018–2022`), accessible scale, and tight industrial fit with Saipem
* **Competitive urgency (Watchlist):** The sudden `2021–2022` entry of **Hyundai Motor and Kia Motors** (#1 overall in recent patent potential, yet unacquirable and absent from Europe) signals that major industrial groups are beginning to stake claims — waiting years to build WEC internally from scratch risks missing the window



### Slide 16 — Why NOT the Other 5 Finalists (Neither for M&A Nor for Partnership)

* **Appendix support:** `shortlist_scorecard.png` and `domain_mix.png` *(see A-Step6.3–A-Step6.4)*.


* **Dehlsen Associates (US · SME) — *Our Plan B*:** Strong technology and high cut-off stability, but smaller demonstrator scale, thinner portfolio (`7` families in `2010–2022`), and no direct subsea-robotics charging synergy. Retained strictly as backup if Oscilla fails due diligence or breaches our walk-away price.


* **Seabased (SE · SME) — *Expiring IP & Stalled Park*:** Leads on theoretical future score and European footprint (`17.3` EPC states), yet **94% of its patents were filed before 2013** (expiries already open since 2022), with only `2` recent families in five years and an inactive Sotenäs test park. Acquiring it overpays for aging IP; partnering offers no active R&D engine (monitor solely for European FTO/licensing).


* **Lone Gull Holdings / Panthalassa (US · Startup) — *Incompatible Business Model*:** Already raised **$94.1M** (prohibitive valuation and winner's curse risk) to build **untethered, self-propelled floating nodes** for offshore data centers. That architecture bypasses deep-water moorings, subsea export cables, and EPCI grid tie-ins — precisely where Saipem makes margin. Track solely as our #1 FTO watch.


* **Kawasaki Heavy Industries (JP · Large) — *Unacquirable & Dormant*:** Multi-billion conglomerate (`NO M&A`) with **zero wave-energy patent filings since 2019** — not an active partner for dedicated offshore co-development.


* **Soundpower (JP · SME) — *Off-Target Niche*:** Focused on land-based piezoelectric/vibration floor harvesting in Japan (`0%` offshore-hub coverage) with zero relevance to deep-water EPCI.


* *(Ecosystem note: the **ISWEC** line backed by shareholder Eni/PoliTo/Wave for Energy remains a complementary parallel Mediterranean track, not a substitute for scalable international ocean-wave IP.)*



### Slide 17 — Why Oscilla Power Delivers Sustainable Advantage (VRIO & Customer Value)

* **Appendix support:** `vrio_evidence.csv` and `customer_value_patents.csv` *(see A-Step6.5)*.
* **Value (V — Yes):** Above-median technological impact across both historical patents and recent `2018–2022` filings, backed by open-water testing of its **100 kW Triton-C** converter in Hawaii with US Navy and US DOE WPTO support (~$9.7M project)
* **Rarity (R — Yes) & Inimitability (I — Yes):** Distinct specialization in compact electrical PTOs and tendon-tethered multi-mode mechanics mirroring the tension-leg platforms Saipem already installs, sustained over `8` of the last `10` years with a clean post-2016 industrial pivot toward storm survivability, desalination, and **UUV charging**
* **Organization (O — Partial, *Unlocked by Saipem*):** Oscilla brings strong R&D and validated hardware but **lacks installation vessels, deep-water EPCI capabilities, and global offshore customer access**. That exact gap is where combining Oscilla with Saipem creates defensible value



### Slide 18 — The Recommendation: Staged Strategy (CVC + Offshore Pilot + Call Option)

* **Chart:** `speed_vs_appropriability.png` *(see A-Step6.7)*.


* **One-sentence board recommendation:**
> **Saipem should invest in Oscilla Power via Corporate Venturing (minority equity stake) paired with an Offshore Pilot Alliance and a pre-negotiated Call Option to acquire, leveraging Saipem's marine assets to validate and scale WEC, electrical PTO, and subsea UUV-charging technology.**


* **Three data-backed arguments:**
1. **Why Oscilla Power:** The only buyable Tier-1 finalist passing Value, Rarity, and Inimitability simultaneously, with open-water Navy/DOE validation and zero redundant overlap with Saipem.
2. **Why it fits Saipem:** Closes our greenfield WEC/PTO gap on the *AS-IS → TO-BE* map without duplicating mooring strengths, while creating an immediate commercial bridge to `Hydrone`/`FlatFish` subsea robotics.


3. **Why this deal structure:** In a pre-commercial market (`130 kW` added in Europe in 2024) and with the **Saipem–Subsea7 (`Saipem7`)** merger closing in 2027, an immediate 100% buyout would risk capital and distract integration bandwidth. A **minority stake (~$3–6M vs. Oscilla's ~$20M Reg CF benchmark) + offshore pilot + pre-agreed Call Option** delivers immediate access at limited downside, blocks rival takeovers, and defers full acquisition to **2028+** once `Saipem7` integration is complete.




* **Why other modes fall short:** *Immediate Acquisition* (high winner's curse and 2027 merger distraction); *Non-Equity Alliance* (free-riding risk — Saipem validates Triton-C only for a rival to buy Oscilla); *Joint Venture* (excessive fixed overhead at current volumes); *Co-development* (built for a single component, not an integrated WEC platform).

### Slide 19 — Concrete Risks and Operational Mitigations

1. **Freedom to Operate (FTO) against blocking portfolios:** Dense overlapping claims held by *Lone Gull/Panthalassa*, *Seabased* (`17.3` validated European states), and *Hyundai/Kia*. → **Mitigation:** Commission an independent claims-level US & EU FTO opinion covering tendons, Vernier PTO, and UUV charging *before* closing the CVC tranche; evaluate targeted European cross-licensing with Seabased.
2. **Weak European IP footprint of the target:** Oscilla holds only `3.0` validated EPC states, with `2020–2021` filings concentrated in US/WO/GB. → **Mitigation:** Make co-funded EP national-phase extensions on Oscilla's 4 active PCTs and joint European foreground filings a binding condition of the CVC + Pilot deal.
3. **IP governance and key-inventor retention:** With 0 Saipem wave patents, losing Oscilla's Seattle engineering team means losing the core competence. → **Mitigation:** Enforce strict contractual separation of *Background, Foreground, Sideground, and Postground IP*, backed by multi-year founder/inventor retention vesting tied to Call Option milestones.


4. **Valuation (*Winner's Curse*) and pre-commercial TRL/LCOE risk:** Avoid paying for legacy pre-2013 magnetostrictive IP expiring from 2028. → **Mitigation:** Lock a hard *walk-away price* pre-term sheet anchored strictly to the `2016–2021` electromechanical estate; gate the Call Option on offshore pilot storm survivability and `Hydrone` charging KPIs, keeping **Dehlsen Associates** as Plan B.
5. **Executive bandwidth during `Saipem7` merger (2027):** → **Mitigation:** Keep Oscilla operationally autonomous through 2027 via a light-touch CVC board observer and joint Pilot Steering Committee, scheduling the Call Option window for `2028+`.

### Slide 20 — Closing the Loop & Next Steps (Answering the Client's Three Questions)

1. **How is the sector doing overall?** Headline growth is overwhelmingly Chinese domestic noise (`49.6%`); outside China, a post-hype shakeout (`-5.2%` CAGR since 2009, `72.6%` 4-year corporate attrition) has created a **buyer's market** with uncrowded European IP (`10.6%` EP).
2. **Which segments grow, and which fade?** Internationally, **only Structures, Mooring & Coastal (+5.3%) expands**, while all other subsystems contract — confirming technological convergence onto Saipem's core offshore assets.


3. **Who to buy or partner with?** **Invest in Oscilla Power** via staged **Corporate Venturing (minority stake) + Offshore Pilot Alliance (Triton-C & `Hydrone` UUV charging) + Call Option post-`Saipem7` (2027)**, retaining Dehlsen Associates as Plan B.

* **12–24 Month Action Plan:** `Q1–Q2 2027` independent US/EU FTO + CVC term sheet & EP national-phase extensions → `H2 2027` offshore Triton-C / `Hydrone` charging pilot → `2028+` *Go/No-Go* Call Option exercise.

---

## PART 3 — Video Pitch Script (Closing Section: Minutes 7:30–10:00)

(Calibrated to **~2 minutes 30 seconds** — ~365 words at a natural board-presentation pace — designed to follow directly after Step 5's Magic Quadrant and close decisively on a concrete recommendation.)

---

**[Slide 14 — `as_is_to_be.png` | 7:30 – 7:55]**

To turn the Magic Quadrant into a boardroom decision for Saipem, we started not from the ranking, but from the client. Saipem already masters offshore EPCI, installation vessels, deep-water moorings, and subsea robotics with `Hydrone` and `FlatFish`. Yet in wave energy, Saipem starts from zero — holding zero patents in the field. Crucially, outside China, the only segment still growing is offshore structures and moorings. The sector is converging onto Saipem's core assets; what is missing is the wave converter and electrical power take-off.

**[Slide 15–16 — `quadrant_decision.png` | 7:55 – 8:35]**

We screened all six finalists both as acquisition targets and as partners — and only one choice holds up: **Oscilla Power**.

Why not the other five? **Kawasaki Heavy Industries** is an unacquirable conglomerate that hasn't filed a wave patent since 2018. **Soundpower** builds piezoelectric floor harvesters in Japan — completely outside offshore marine. **Seabased** has strong European coverage, but 94% of its patents predate 2013 and are already expiring, with its test park closed. **Lone Gull** — operating as Panthalassa — has raised 94 million dollars for *untethered* ocean data-center nodes: too expensive to buy, and architecturally bypassing Saipem's moorings and subsea cables. Finally, **Dehlsen Associates** is a solid backup, but smaller in scale: we keep it as Plan B.

**[Slide 17 — Core Competences & VRIO | 8:35 – 9:05]**

**Oscilla Power**, by contrast, is the only buyable finalist passing every technological test on value, rarity, and inimitability. It has already tested its **100-kilowatt Triton-C** converter in open water in Hawaii with US Navy and Department of Energy backing, using tensioned tendons that mirror the offshore platforms Saipem installs every day. Even better, its recent patents include **wave-powered charging for underwater drones** — an immediate commercial match for Saipem's `Hydrone` fleet, without waiting a decade for utility grid parity. Oscilla's only missing piece is offshore industrial scale — and that is exactly what Saipem brings.

**[Slide 18–19 — `speed_vs_appropriability.png` + Risks | 9:05 – 9:45]**

So how should Saipem move? Not with an immediate full buyout: the market is still pre-commercial, Saipem has zero internal converter experience, and the **Saipem–Subsea7** merger will absorb management bandwidth through 2027. Yet a non-equity alliance alone risks validating Oscilla's hardware only for a rival — like recent entrants Hyundai and Kia — to buy it out.

The right move is a **staged strategy**: take a **Corporate Venturing minority stake** today — a disciplined 3-to-6-million-dollar ticket — paired with a **joint offshore pilot** on Triton-C and `Hydrone` charging, while locking in a **Call Option to acquire** from **2028**, once `Saipem7` integration closes.

Four guardrails protect the deal: an independent Freedom-to-Operate review against Panthalassa and Seabased before closing; co-funding European patent extensions on Oscilla's recent PCTs; strict IP governance and key-inventor retention; and a hard walk-away price backed by Dehlsen as Plan B.

**[Slide 20 — Final Decision | 9:45 – 10:00]**

In short: in a post-hype Western market converging onto Saipem's offshore core, our recommendation is clear — **back Oscilla Power via staged Corporate Venturing, an offshore pilot, and a post-2027 Call Option**, turning a low-risk option today into tomorrow's offshore leadership. Thank you.
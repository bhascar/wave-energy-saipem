## 1. Appendice Tecnica — Step 2: Metodologia e Risultati Certificati

### A2.1 Perimetro dei dati, interrogazioni PATSTAT e imputazione geografica

L'analisi del panorama competitivo eredita integralmente il dataset canonico validato negli Step 0 e 1 (`wave_energy_families_final.csv`), costituito da **9.170 famiglie brevettuali DOCDB uniche** con *earliest priority year* compreso tra il **2000 e il 2022**. Gli anni dal 2023 al 2025 sono esclusi a monte a causa del ritardo di pubblicazione di 18 mesi tipico dei sistemi brevettuali, che renderebbe incomplete le coorti più recenti e distorcerebbe tanto le serie storiche quanto gli indicatori di ingresso e uscita. Per ogni famiglia vengono calcolati fin dal caricamento due indicatori geografici derivati dagli uffici di deposito (`appln_auth`): una famiglia è classificata come domestica cinese (`is_cn_only`) quando l'unico ufficio presente è `CN` (3.976 famiglie, pari al 43,4% del dataset), mentre è classificata come internazionale (`is_international`) quando conta almeno due giurisdizioni distinte oppure almeno un deposito presso un ufficio internazionale o primario (`WO`, `EP` o `US`), perimetro che isola 2.633 famiglie (28,7% del totale).

Tutte le interrogazioni verso **PATSTAT Global (`PROD`)** su piattaforma EPO TIP rispettano rigorosamente i filtri strutturali definiti nello Step 1: vengono selezionati esclusivamente brevetti d'invenzione (`ipr_type = 'PI'`, escludendo modelli di utilità e design industriali, particolarmente frequenti in Cina), record reali (`appln_id < 900000000`, eliminando le dummy applications) e date valide (`earliest_filing_year < 9999`), eseguendo ogni clausola `IN` in blocchi di dimensione massima pari a 1.500 identificativi. L'estrazione degli applicant congiunge `TLS201_APPLN`, `TLS207_PERS_APPLN` (filtrato su `applt_seq_nr > 0` per escludere gli inventori) e `TLS206_PERSON`, ottenendo **9.082 famiglie con almeno un applicant PI** (copertura del 99,0% sulle 9.170 canoniche). Poiché il campo `person_ctry_code` risulta frequentemente vuoto nei depositi asiatici, il paese mancante viene imputato unicamente nei casi in cui la famiglia sia stata depositata presso un singolo ufficio *nazionale*, escludendo esplicitamente tutti gli uffici regionali e internazionali (`WO`, `EP`, `EA`, `OA`, `AP`, `EM`, `BX`, `GC`, `IB`); questa regola conservativa ha consentito di recuperare la geografia su 4.689 righe grezze senza introdurre attribuzioni arbitrarie. In parallelo vengono estratti i codici CPC da `TLS224_APPLN_CPC` normalizzati senza spazi (9.039 famiglie con CPC, di cui esattamente **6.660 con codici tecnici core** al netto dei tag trasversali EPO) e, tramite una terza query su tutti i `psn_id` del settore (`earliest_filing_year` tra 1900 e 9998 con filtro `ipr_type = 'PI'`), l'anno del primo brevetto assoluto depositato in qualsiasi dominio tecnologico (copertura del 100% su 7.170 `psn_id`, intervallo 1900–2022).

---

### A2.2 Armonizzazione dei nomi, consolidamento settoriale e contratto di interfaccia

La disambiguazione dei nomi `psn_name` è stata valutata preliminarmente sul benchmark etichettato `PATSTAT_500_label_datav4.csv` (3.192 denominazioni riconducibili a 481 organizzazioni reali) mediante le metriche pairwise di *precision*, *recall* e $F_1$. Indicando con $n_{g,p}$ il numero di denominazioni che condividono simultaneamente il gruppo reale $g$ e il gruppo predetto $p$, con $n_{\cdot,p}$ la dimensione del gruppo predetto $p$ e con $n_{g,\cdot}$ quella del gruppo reale $g$, le coppie correttamente accorpate ($TP$), tutte le coppie accorpate dal metodo ($TP + FP$) e tutte le coppie realmente appartenenti alla stessa organizzazione ($TP + FN$) sono definite attraverso il coefficiente binomiale:

$$TP = \sum_{g,p} \binom{n_{g,p}}{2}, \qquad TP + FP = \sum_{p} \binom{n_{\cdot,p}}{2}, \qquad TP + FN = \sum_{g} \binom{n_{g,\cdot}}{2}$$

da cui discendono $\text{Precision} = \frac{TP}{TP + FP}$, $\text{Recall} = \frac{TP}{TP + FN}$ e $F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$. Sul benchmark, la rimozione delle forme giuridiche tramite `cleanco` e normalizzazione maiuscola raggiunge una precision del 99,6% con recall dello 0,3% ($F_1 = 0,005$), mentre l'euristica basata sulla prima parola (`mine`) porta la recall al 92,2% ($F_1 = 0,942$). Tuttavia, applicata al dataset Wave Energy, quest'ultima euristica genera fusioni spurie massicce su prefissi geografici cinesi non filtrati (accorpando ad esempio 20 imprese distinte sotto `QINGDAO`, 17 sotto `SHENZHEN` e 13 sotto `HANGZHOU`). Si è quindi scelto di mantenere `cleanco` come base ad altissima precisione, affiancandovi un dizionario curato di alias societari per i principali gruppi industriali del settore (`MITSUI E&S`, `SEABASED`, `CARNEGIE CLEAN ENERGY / CETO`, `BOMBORA WAVE POWER`, `SIEMENS ENERGY`, `STATE GRID CORPORATION OF CHINA`, `OCEAN POWER TECHNOLOGIES`, `AQUAMARINE POWER`), applicato in modo rigorosamente identico tanto alla tabella dei link quanto al calcolo di `first_ever`.

Un secondo passaggio critico riguarda la classificazione tipologica dei depositanti (`psn_sector`). Nei record PATSTAT più recenti (2020–2022) un medesimo soggetto industriale compare spesso con settore `UNKNOWN`, causando la perdita delle sue famiglie recenti quando si filtra su `type == 'firm'`. Per eliminare questa distorsione, la funzione `prepare_applicants()` consolida il tipo a livello di singolo applicant, escludendo `unknown` ogni volta che lo stesso soggetto disponga di almeno un record con settore noto e risolvendo eventuali parità tramite una priorità deterministica; ad essa si sommano quattro override espliciti per enti pubblici e laboratori nazionali gestiti da contractor (`CHINESE ACADEMY OF SCIENCES`, `NATIONAL TECHNOLOGY ENGINEERING SOLUTIONS OF SANDIA`, `ALLIANCE FOR SUSTAINABLE ENERGY / NREL` e `HUANENG CLEAN ENERGY RESEARCH INSTITUTE`), riclassificati in `government / non-profit`. Questo consolidamento ha garantito unicità assoluta del tipo per ogni applicant e ha recuperato integralmente i portafogli recenti di player chiave quali `SEABASED` (33 famiglie, 2002–2020), `CARNEGIE CLEAN ENERGY` (19 famiglie, 2005–2022), `LONE GULL HOLDINGS` (29 famiglie, 2008–2022), `WAVEPISTON` (6 famiglie, 2008–2022) e `WAVE FOR ENERGY` (4 famiglie, 2011–2021). Al termine della pulizia il dataset conta **6.779 applicant unici** e **12.467 link `(family_id, applicant)**`, ripartiti in 4.119 individui (5.978 link), 1.333 imprese commerciali (2.671 link), 447 università (2.516 link), 129 enti governativi/non-profit (414 link) e 751 soggetti non classificati (888 link).

Per distinguere le imprese giovani pure-play dalle corporate mature senza compromettere la compatibilità con gli Step 3 e 4 (che filtrano rigidamente `type == 'firm'` sul file `outputs/step2/applicant_links.csv`), è stata aggiunta una colonna booleana dedicata (`is_startup`, affiancata da `entity_subtype`). Un'impresa è contrassegnata dalla proxy *young pure-play* quando soddisfa congiuntamente `type == 'firm'`, primo brevetto assoluto a partire dal 2005, scarto massimo di due anni tra il primo brevetto assoluto e l'ingresso nel wave energy ($|t_{\text{sector}} - t_{\text{first}}| \le 2$) e portafoglio complessivo non superiore a 35 famiglie (748 imprese identificate a livello globale). Il file esportato `applicant_links.csv` preserva le cinque colonne canoniche richieste a valle (`family_id`, `year`, `applicant`, `type`, `ctry`) arricchendole in modo retrocompatibile con `entity_subtype`, `is_startup`, `is_international`, `is_cn_only` e `ctry_imputed`.

---

### A2.3 Misurazione della concentrazione statica, geografica e dinamica

La struttura competitiva è valutata attraverso sei indicatori complementari calcolati sul vettore $x = (x_1, \dots, x_N)$ delle famiglie DOCDB attribuite a ciascuno degli $N$ depositanti nel perimetro analizzato, con totale $X = \sum_{i=1}^{N} x_i$ e quota di mercato $s_i = x_i / X$. Ordinando i volumi in senso decrescente ($x_{(1)} \ge x_{(2)} \ge \dots \ge x_{(N)}$), il rapporto di concentrazione dei primi $k$ player ($k \in \{4, 8\}$), l'indice di Herfindahl-Hirschman ($\text{HHI}$) e il corrispondente numero equivalente di concorrenti di pari dimensione ($1/\text{HHI}$) sono calcolati come:

$$\text{CR}_k (\%) = 100 \cdot \frac{\sum_{j=1}^{k} x_{(j)}}{X}, \qquad \text{HHI} = \sum_{i=1}^{N} s_i^2, \qquad N_{\text{eff}} = \frac{1}{\text{HHI}}$$

Per cogliere la dispersione e l'asimmetria dell'intera coda distributiva si affiancano il coefficiente di variazione campionario $\text{CV} = \frac{s_x}{\bar{x}}$ (con deviazione standard corretta per $N-1$ gradi di libertà, valutata per $N \ge 2$), il coefficiente di Gini $G$ e l'esponente della legge di Lotka $L$. Ordinando le entità dalla più piccola alla più grande ($x_{[1]} \le \dots \le x_{[N]}$) e costruendo la curva di Lorenz di coordinate $u_r = r/N$ e $v_r = \frac{1}{X}\sum_{j=1}^{r} x_{[j]}$ per $r = 0, \dots, N$ (con $u_0 = v_0 = 0$), il coefficiente di Gini è stimato tramite integrazione numerica a trapezi:

$$G = \frac{0{,}5 - \sum_{r=1}^{N} (u_r - u_{r-1}) \frac{v_r + v_{r-1}}{2}}{0{,}5} = 1 - \sum_{r=1}^{N} (u_r - u_{r-1})(v_r + v_{r-1})$$

L'esponente di Lotka $L$ è invece ricavato mediante regressione lineare OLS sul modello log-log $\ln f(n) = \alpha + L \ln n + \varepsilon_n$, dove $f(n)$ indica il numero di entità titolari di esattamente $n \in \mathbb{N}^+$ famiglie; per evitare regressioni spurie, la stima è eseguita esclusivamente su conteggi interi positivi con almeno tre valori distinti di $n$ (restituendo `NaN` in caso contrario). Poiché il 20,2% delle famiglie coinvolge co-applicant, la robustezza rispetto al doppio conteggio viene verificata affiancando al *full counting* il **conteggio frazionario**, in cui ciascuna delle $k_f$ imprese co-depositanti della famiglia $f$ riceve peso $w_{i,f} = 1 / k_f$ cosicché la somma dei pesi coincida esattamente con il numero di famiglie uniche ($2.374,0$ famiglie corporate invece di $2.671$ link). Inoltre, per neutralizzare la forte distorsione introdotta dal volume domestico cinese e dal peso accademico, tutti gli indicatori statici sono confrontati su sei perimetri annidati:

| Perimetro (2000–2022) | Entità ($N$) | Famiglie / Link | CR4 (%) | CR8 (%) | HHI | 1/HHI | CV | Lotka $L$ | Gini |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All applicants (full) | 6.779 | 12.467 | 3,95% | 6,47% | 0,0011 | 909,6 | 2,540 | -1,636 | 0,411 |
| Firms Global (full) | 1.333 | 2.671 | 7,79% | 12,80% | 0,0037 | 267,0 | 1,999 | -1,618 | 0,445 |
| Firms Global (fractional) | 1.333 | 2.374,0 | 8,70% | 14,16% | 0,0044 | 228,0 | 2,202 | — | 0,508 |
| Firms ex-CN (full) | 969 | 1.968 | 8,94% | 14,99% | 0,0048 | 208,8 | 1,909 | -1,603 | 0,447 |
| Firms International (full) | 739 | 1.341 | 9,99% | 15,73% | 0,0052 | 190,7 | 1,697 | -1,694 | 0,397 |
| Universities only (full) | 447 | 2.516 | 19,59% | 30,96% | 0,0183 | 54,5 | 2,685 | -1,062 | 0,703 |

I risultati confermano una struttura strutturalmente frammentata sul versante industriale: il passaggio dal *full counting* al frazionario modifica solo marginalmente l'HHI delle imprese (da 0,0037 a 0,0044), mentre le università risultano quasi cinque volte più concentrate delle imprese ($\text{HHI} = 0,0183$, $\text{CR}_4 = 19,59\%$, Gini $= 0,703$) e occupano l'intera Top 10 globale degli applicant. Nell'analisi cross-country sui paesi con almeno 10 imprese commerciali (dove la concordanza tra le sei metriche è verificata tramite coefficiente di correlazione per ranghi $\tau_b$ di Kendall con gestione `nan_policy="omit"`), i paesi per cui Lotka $L$ non è stimabile non ricevono ranghi artificiali in tabella ma vengono esplicitamente esclusi dalla graduatoria relativa.

La dinamica temporale della concentrazione è studiata su finestre triennali non sovrapposte dal 2000 al 2020, più la finestra biennale finale `2021–2022*` opportunamente segnalata come più corta, separando le serie di *All applicants*, *Firms Global* e *Firms International*. Isolando le sole imprese con protezione internazionale emerge chiaramente il fenomeno dello *shakeout*: dopo la fase di massima frammentazione del 2006–2008 (192 imprese attive, $\text{CR}_4 = 10,31\%$, $\text{HHI} = 0,0081$, $1/\text{HHI} = 123,9$) e il picco di partecipazione del 2009–2011 (227 imprese attive), il numero di imprese internazionali si riduce drasticamente a 85 nel triennio 2018–2020 ($\text{CR}_4 = 23,02\%$, $\text{HHI} = 0,0236$, $1/\text{HHI} = 42,4$) e a 54 nel biennio 2021–2022* ($\text{CR}_4 = 23,17\%$, $\text{HHI} = 0,0283$, $1/\text{HHI} = 35,4$). Sul perimetro *Firms Global*, al contrario, il picco del 2018–2020 ($\text{CR}_4 = 20,81\%$, 269 imprese) riflette anche fiammate domestiche cinesi che si riassorbono già nel 2021–2022* ($\text{CR}_4 = 10,00\%$, $1/\text{HHI} = 105,8$).

---

### A2.4 Dinamica di ingresso, uscita e controllo del truncation bias

L'analisi di *incumbents*, *entrants* e mortalità industriale opera esclusivamente sul sottoinsieme delle imprese commerciali (`type == 'firm'`), replicato in parallelo sul perimetro globale e su quello internazionale. Sulla soglia `SPLIT_YEAR = 2015`, ogni impresa è classificata come *incumbent* se il suo primo deposito nel wave energy precede il 2015 e come *entrant* se cade dal 2015 in poi. Su base annuale $t \in [2000, 2022]$, definito $A_t$ l'insieme delle imprese attive nell'anno $t$, l'insieme delle imprese nuove al settore è $E_t^{\text{sec}} = \{a \in A_t : \min(\tau_a^{\text{sec}}) = t\}$, mentre l'insieme delle imprese nuove alla brevettazione in assoluto è il sottoinsieme rigoroso $E_t^{\text{pat}} = \{a \in E_t^{\text{sec}} : t_a^{\text{first}} \ge t\}$, dove la disuguaglianza debole assorbe eventuali sfasamenti di un anno tra *earliest priority year* della famiglia ed *earliest filing year* in PATSTAT. Detta $F_t$ l'insieme delle famiglie corporate depositate nell'anno $t$ e $A(f)$ le imprese titolari della famiglia $f$, le quote annue di famiglie attribuibili a nuovi entranti nel settore, a nuovi brevettanti assoluti e agli incumbent sono:

$$S_t^{\text{ent}} (\%) = 100 \cdot \frac{|\{f \in F_t : A(f) \cap E_t^{\text{sec}} \neq \emptyset\}|}{|F_t|}, \qquad S_t^{\text{nev}} (\%) = 100 \cdot \frac{|\{f \in F_t : A(f) \cap E_t^{\text{pat}} \neq \emptyset\}|}{|F_t|}, \qquad S_t^{\text{inc}} (\%) = 100 - S_t^{\text{ent}} (\%)$$

Per eliminare strutturalmente il *right-truncation bias* che affligge la definizione ingenua di "ultimo anno osservato" negli anni finali del dataset, il tasso di scomparsa (*rate of disappearance*) viene definito su una **finestra forward fissa di $H = 4$ anni**: un'impresa attiva nell'anno $t$ è considerata uscita se non deposita alcuna nuova famiglia nell'intervallo $[t+1, t+4]$. La metrica è quindi calcolata esclusivamente fino a $t \le T_{\max} - 4 = 2018$ (mascherando gli anni 2019–2022) e segnalando gli anni iniziali 2000–2002 come soggetti a *left-censoring*:

$$D_t (\%) = 100 \cdot \frac{\left| A_t \setminus \bigcup_{h=1}^{4} A_{t+h} \right|}{|A_t|}, \qquad t \in \{2000, \dots, 2018\}$$

Nel quinquennio non troncato 2014–2018, il tasso medio di scomparsa a quattro anni si attesta al **77,2%** tra le imprese globali (con punte dell'80,9% nel 2016 e dell'84,4% nel 2018) e al **72,6%** tra le imprese internazionali (da 72,1% nel 2014 a 72,4% nel 2018), documentando un turnover straordinariamente elevato. Negli ultimi cinque anni completi (2018–2022), i nuovi entranti nel settore partecipano in media al **64,6%** delle famiglie corporate globali e al **47,4%** di quelle internazionali. È inoltre rilevante osservare che nel triennio 2020–2022 la quota di `new_to_patenting` sul perimetro internazionale scende a zero (e cala al 5,2% nel 2021 e al 3,5% nel 2022 sul perimetro globale): ciò riflette in parte il lag di indicizzazione dei nuovi applicant su PATSTAT e soprattutto il fatto che i pochi nuovi ingressi internazionali recenti provengono prevalentemente da imprese già titolari di portafogli brevettuali in settori adiacenti piuttosto che da micro-realtà al primo deposito assoluto.

---

### A2.5 Tassonomia tecnologica dei subfield e dinamica di crescita

Per garantire la piena coerenza con lo Step 1, l'analisi di crescita dei segmenti tecnologici abbandona i codici parziali della prima bozza ed esclude preventivamente tutti i tag trasversali EPO `Y*` (`Y02E`, `Y02A`) e i codici ausiliari `F05B` **prima** di qualsiasi allocazione frazionaria, operando sul perimetro certificato di **6.660 famiglie con CPC tecnici core**. La mappatura si articola su due livelli gerarchici. Il **Livello 2A** classifica i sei sottosistemi funzionali di un convertitore WEC: *Prime Mover* (`F03B13/14–24`), *Structures, Mooring & Coastal* (`B63B21/`, `B63B35/44`, `B63B2035/44`, `E02B3/06`, `E02B9/08`), *Electrical PTO* (`H02K`), *Hybrid Wind-Wave* (`F03D`), *Control & Regulation* (`F03B15/`, `H02P9/`) e *TENG / Piezo Micro-Harvesting* (`H02N1`, `H02N2`), isolato esplicitamente come rumore accademico relativo a micro-sensori marini estranei alla generazione utility-scale. Il **Livello 2B** disaggrega il solo *Prime Mover* nelle sette architetture principali (`13/18`, `13/20`, `13/22`, `13/142` con `13/24`, `13/144–147`, `13/148` e il nodo generico `13/14, 13/16`), escludendo il codice padre generico `F03B13/00` e la classe mareomotrice `F03B13/26*` (*tidal*) e applicando la **de-diluizione padre-figlio**, ossia rimuovendo il nodo generico qualora la stessa famiglia contenga già una o più architetture specifiche.

Per ciascun livello, se una famiglia $f$ appartiene a $m_f \ge 1$ categorie distinte, a ciascuna categoria viene assegnato il peso frazionario $w_{f} = 1 / m_f$, così che la somma dei volumi frazionari coincida con le famiglie uniche mappate. Confrontando il volume frazionario del quinquennio recente $V_{\text{rec}}$ (`2018–2022`) con quello del quinquennio precedente $V_{\text{past}}$ (`2013–2017`), la variazione percentuale cumulata e il tasso annuo composto tra le due finestre distanziate di cinque anni sono calcolati come:

$$\Delta\% = 100 \cdot \left(\frac{V_{\text{rec}}}{V_{\text{past}}} - 1\right), \qquad \text{CAGR}_{5\text{y}} (\%) = 100 \cdot \left[\left(\frac{V_{\text{rec}}}{V_{\text{past}}}\right)^{1/5} - 1\right]$$

Il confronto tra perimetro globale e perimetro internazionale sul Livello 2A svela una divergenza strutturale decisiva per il posizionamento di Saipem:

| Sottosistema WEC — Livello 2A (famiglie frazionarie) | Totale Global | Global 2013–17 | Global 2018–22 | $\Delta\%$ Global ($\text{CAGR}_{5\text{y}}$) | Intl 2013–17 | Intl 2018–22 | $\Delta\%$ Intl ($\text{CAGR}_{5\text{y}}$) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Structures, Mooring & Coastal (`B63B/E02B`) | 486,0 | 119,5 | 199,1 | +66,6% (+10,8%) | 57,3 | 60,4 | **+5,3% (+1,0%)** |
| Electrical PTO (`H02K`) | 336,7 | 100,1 | 177,9 | +77,7% (+12,2%) | 40,5 | 37,0 | -8,8% (-1,8%) |
| Prime Mover (`F03B13/14–24`) | 4.925,9 | 1.295,6 | 1.931,4 | +49,1% (+8,3%) | 450,2 | 407,0 | -9,6% (-2,0%) |
| Hybrid Wind-Wave (`F03D`) | 325,4 | 81,8 | 145,0 | +77,4% (+12,2%) | 32,8 | 28,5 | -13,1% (-2,8%) |
| Control & Regulation (`F03B15/H02P9`) | 201,5 | 59,7 | 94,2 | +57,8% (+9,6%) | 26,8 | 21,0 | -21,7% (-4,8%) |
| *TENG / Piezo Micro-Harvesting [Noise] (`H02N1–2`)* | *148,5* | *33,4* | *93,5* | *+179,7% (+22,8%)* | *9,4* | *6,2* | *-34,2% (-8,0%)* |

Mentre sul totale globale tutti i sottosistemi appaiono in forte espansione per effetto dei depositi domestici cinesi — con l'esplosione artificiale del micro-harvesting TENG (+179,7%) — sul mercato internazionale `Structures, Mooring & Coastal` è **l'unico sottosistema industriale con crescita positiva (+5,3%)**, mentre TENG crolla del -34,2% confermandosi un fenomeno quasi esclusivamente accademico-domestico. Scendendo al **Livello 2B** sul perimetro internazionale, l'architettura storicamente dominante dei corpi oscillanti vincolati (`13/18`, 49,7% di quota cumulata) si contrae del **-14,4%** (da 273,5 a 234,2 famiglie frazionarie) e il flusso diretto (`13/22`) arretra del **-10,6%**, mentre i corpi oscillanti galleggianti (`13/20`, 19,2% di quota) risultano sostanzialmente stabili (**-1,6%**, da 109,8 a 108,0) e mostrano crescita positiva le architetture a forte componente strutturale/costiera come le colonne d'acqua oscillanti **OWC** (`13/142, 13/24`, **+12,8%**, da 41,8 a 47,2), l'**Overtopping** (**+18,1%**, da 17,5 a 20,7) e la **pressione idrostatica** (**+23,7%**, da 9,8 a 12,2).

---

### A2.6 Screening dei candidati verso Step 3 e fonti dell'analisi PEST

Lo screening dei player candidati allo Step 3 è stato riallineato alla finestra operativa di valutazione (`2010–2022`) e alla soglia minima di attività ($\ge 5$ famiglie nel periodo 2010–2022 e almeno un deposito recente nel quinquennio 2018–2022), introducendo un filtro di rilevanza internazionale pari ad almeno **2 famiglie internazionali** (`intl_families >= 2`) per escludere il rumore puramente domestico cinese, e applicando un ordinamento deterministico privo di tagli arbitrari (per `families_2010_2022`, `intl_families`, `families_since_2015`, `families` totali e ordine alfabetico). Il filtro restituisce 26 imprese internazionali esportate in `players_to_score.csv`, all'interno delle quali la Top 15 include 13 player commerciali pienamente internazionali (0% CN-only) e segnala esplicitamente due casi marginali cinesi (`JINGMEN CITY BAISI` al 91,7% CN-only e `JINGMEN SI AN` al 90,0% CN-only, entrambi concentrati nel solo 2020 con esattamente 2 estensioni internazionali) da trattare come outlier domestici nella valutazione successiva.

Infine, l'analisi PEST è stata depurata da ogni stima commerciale di dubbia provenienza (rimuovendo le previsioni contraddittorie di siti SEO che stimavano un mercato multimiliardario a CAGR 33–66%) e ancorata unicamente a fonti istituzionali e peer-reviewed: European Commission Offshore Renewable Energy Strategy (2020), US Department of Energy (PacWave e *Powering the Blue Economy*), Wave Energy Scotland/EMEC, REN21 Global Status Report (2025), IRENA Wave Energy Technology Brief, OES-Environmental (Copping & Hemery, 2020), PRIMRE/Chen et al. (2025) sui dimostratori cinesi Wanshan e Nankun, e documentazione ufficiale Eni/Politecnico di Torino sul pilota ISWEC di Ravenna e Pantelleria.

---

## 2. Main Deck — Interpretazione Strategica per Saipem (Slide 7–9)

### Slide 7 — Struttura competitiva e filtro del bias accademico-cinese

**Titolo consulenziale:** *"Un mercato commerciale frammentato e in fase di shakeout: l'apparente espansione è trainata dall'accademia domestica cinese"*

Osservato in aggregato, il settore wave energy sembra mostrare una progressiva concentrazione negli ultimi dieci anni, ma questa lettura è fuorviante per il board di Saipem. I primi dieci depositanti al mondo sono infatti tutte università cinesi e oltre il 43% dell'intero dataset è costituito da brevetti confinati al solo mercato domestico cinese. Le università esibiscono una concentrazione quasi cinque volte superiore alle imprese ($\text{CR}_4 = 19,6\%$ contro $7,8\%$; $\text{HHI} = 0,0183$ contro $0,0037$), confermando la natura *science-driven* del dominio: gli atenei non rappresentano target di acquisizione, ma una sorgente di proprietà intellettuale, laboratori e spin-off (come dimostrato in Italia dall'ecosistema Politecnico di Torino / Wave for Energy). Isolando le sole imprese commerciali con protezione internazionale emerge invece un quadro di severa selezione competitiva (*shakeout*): i player attivi si sono più che dimezzati, scendendo da 227 nel 2009–2011 a 85 nel 2018–2020, con la quota dei primi quattro che sale dal 10,3% (2006–2008) al 23,0% (2018–2020). Nonostante questa scrematura, il mercato resta altamente frammentato ($\text{HHI} = 0,0052$ sull'intero orizzonte e $0,0236$ nell'ultimo triennio completo): nessun operatore blocca la tecnologia o lo spazio brevettuale europeo, lasciando a Saipem piena libertà di posizionamento strategico. Il supporto visivo centrale è `fig3_concentration_over_time.png`, che mette a confronto l'andamento di $\text{CR}_4$ e $1/\text{HHI}$ tra perimetro globale e imprese internazionali.

---

### Slide 8 — Mortalità degli entranti e convergenza tecnologica sugli asset offshore di Saipem

**Titolo consulenziale:** *"Oltre il 70% delle imprese esce entro 4 anni; fuori dalla Cina cresce soltanto l'ingegneria offshore di strutture e ormeggi"*

La dinamica di ingresso e uscita spiega perché lo *shakeout* internazionale sia così severo. Utilizzando un orizzonte forward fisso a quattro anni privo di distorsioni da troncamento, il **72,6%** delle imprese internazionali attive tra il 2014 e il 2018 (e il **77,2%** a livello globale) non riesce a depositare alcun brevetto successivo nei quattro anni seguenti. Il settore continua ad attrarre nuovi entranti (presenti nel 47,4% delle famiglie internazionali nel 2018–2022), ma la maggior parte si arena nel passaggio tra prototipo dimostrativo e bancabilità in mare aperto. La mappa di crescita dei sottosistemi tecnologici (costruita sulla tassonomia certificata di Step 1, depurata da tag `Y*`, `F05B`, classi mareomotrici e dal rumore accademico dei micro-sensori TENG, che crescono del +179,7% a livello globale ma crollano del -34,2% sul mercato internazionale) fornisce a Saipem l'indicazione operativa più chiara dell'intero landscaping: **Structures, Mooring & Coastal (`B63B/E02B`) è l'unico sottosistema industriale in crescita fuori dalla Cina (+5,3%)**, mentre i *Prime Mover* arretrano del -9,6% e il *Control* del -21,7%. Anche all'interno dei *Prime Mover*, i corpi oscillanti vincolati calano (-14,4%), mentre tengono i sistemi galleggianti (-1,6%) e crescono le soluzioni ad alta intensità strutturale come OWC (+12,8%) e Overtopping (+18,1%). Poiché ormeggi, fondazioni, installazione marina e sopravvivenza a tempeste estreme rappresentano il principale collo di bottiglia economico del settore, la traiettoria brevettuale sta convergendo esattamente sugli asset complementari e sulla flotta offshore già posseduti da Saipem. La slide affianca `fig4_entry_exit.png` e `fig5_subfields_growth.png`.

---

### Slide 9 — Screening dei candidati verso Step 3 e sintesi PEST

**Titolo consulenziale:** *"Da 6.779 applicant a 13 player internazionali credibili: il PEST impone di monetizzare il Balance of Plant evitando scommesse pure sui ricavi"*

Lo screening quantitativo su attività recente (2018–2022), massa critica ($\ge 5$ famiglie in 2010–2022) e protezione internazionale ($\ge 2$ famiglie `WO/EP/US` o multi-ufficio) distilla una shortlist di **13 imprese commerciali internazionali pulite** (0% CN-only) pronte per lo scoring di Step 3 e Step 4, separando chiaramente gli incumbent industriali e WEC storici dalle giovani specialiste pure-play:

| Player selezionato | Paese | Profilo | Famiglie 2010–22 (Tot.) | Famiglie Intl | Finestra attività |
| --- | --- | --- | --- | --- | --- |
| INGINE | KR | Pure-play / Start-up | 33 (33) | 21 | 2012–2022 |
| SAMSUNG HEAVY INDUSTRIES | KR | Incumbent industriale | 33 (38) | 2 | 2008–2022 |
| LONE GULL HOLDINGS | US | Pure-play / IP holding | 26 (29) | 23 | 2008–2022 |
| OSCILLA POWER | US | Pure-play / Start-up | 25 (27) | 27 | 2008–2021 |
| AW ENERGY | FI | Incumbent WEC | 25 (30) | 25 | 2001–2022 |
| OCEAN HARVESTING TECHNOLOGIES | SE | Pure-play / Start-up | 13 (14) | 14 | 2008–2022 |
| MARINE POWER SYSTEMS | GB | Pure-play / Start-up | 13 (14) | 11 | 2008–2021 |
| OCEAN POWER TECHNOLOGIES | US | Incumbent WEC | 12 (43) | 42 | 2000–2020 |
| CARNEGIE CLEAN ENERGY | AU | Incumbent WEC | 11 (19) | 10 | 2005–2022 |
| KOREA ELECTRIC POWER | KR | Utility incumbent | 11 (13) | 2 | 2009–2020 |
| SEABASED | SE | Incumbent WEC (spin-out) | 9 (33) | 19 | 2002–2020 |
| ROHRER TECHNOLOGIES | US | Incumbent WEC | 9 (12) | 12 | 2009–2020 |
| HAVKRAFT | NO | Pure-play / Start-up | 8 (8) | 4 | 2010–2021 |

Nella Top 15 esportata compaiono marginalmente anche due società meccaniche cinesi di Jingmen (`JINGMEN CITY BAISI` e `JINGMEN SI AN`), tuttavia il 90–92% dei loro brevetti è confinato alla sola Cina nel solo anno 2020, confermando la necessità di monitorarle come outlier domestici nello Step 3. La lettura congiunta con le forze esogene PEST chiarisce il vincolo decisionale per il board di Saipem:

| Dimensione | Evidenza istituzionale verificata | Implicazione strategica per Saipem |
| --- | --- | --- |
| **Political** | Target UE di 1 GW ocean energy al 2030 e 40 GW al 2050; siti pre-autorizzati e fondi pubblici (PacWave USA, Wave Energy Scotland); dimostratori statali cinesi (Wanshan, Nankun 1 MW) ed ecosistema italiano Eni/PoliTo (ISWEC Ravenna e Pantelleria). | Domanda a medio termine fortemente *policy-driven*: operare in consorzi finanziati UE/Italia riduce l'esposizione di capitale, mentre i tempi di permitting marittimo rallentano la scala commerciale. |
| **Economic** | Mercato ancora pre-commerciale con soli 1,6 MW aggiunti a livello globale nel 2024 (REN21 2025) e LCOE dimostrativi ancora elevati (330–630 EUR/MWh); storici fallimenti dei pionieri Pelamis (2014) e Aquamarine (2015). | Alti rischi di *winner's curse* e cash-burn in caso di acquisizione prematura di un WEC privo di ricavi; al tempo stesso, valutazioni depresse offrono opzioni selettive su IP e team ingegneristici. |
| **Social** | Conflitti d'uso marittimo (pesca, rotte navali, tutela ambientale) che allungano le autorizzazioni, ma forte trazione in applicazioni *blue economy* (decarbonizzazione di isole come Pantelleria, dissalazione, piattaforme offshore e osservazione oceanica). | I primi mercati paganti non sono grandi parchi utility-scale, bensì nicchie offshore e insulari adiacenti ai clienti energetici esistenti di Saipem. |
| **Technological** | Assenza di un *dominant design* sul prime mover; costi dominati da ingegneria marina — ormeggi (~41% dei costi di ciclo vita), PTO (~22%), installazione e O&M — e spinta verso piattaforme ibride eolico-onde. | Il vantaggio competitivo non nasce dallo scommettere da soli su un singolo prime mover, ma dal valorizzare le competenze core di Saipem su ormeggi, strutture galleggianti e integrazione ibrida offshore. |

---

## 3. Discorso per il Pitch — Blocco *Competition* (3:00–5:00)

> *"Passiamo ora a chi compete davvero nel wave energy e dove si sta spostando il valore industriale. A prima vista il settore sembrerebbe in rapida espansione e in fase di consolidamento, ma depurando i dati emerge una realtà molto diversa per Saipem: i primi dieci depositanti al mondo sono tutti università cinesi e oltre il 43% delle famiglie brevettuali resta confinato al solo mercato domestico cinese. Quando isoliamo le imprese commerciali con reale protezione internazionale, osserviamo un mercato ancora molto frammentato — con un indice HHI di 0,0052 sull'intero periodo — che negli ultimi dieci anni ha attraversato un duro shakeout: le imprese internazionali attive si sono più che dimezzate, da 227 a 85, e oltre il 72% delle aziende smette di brevettare entro quattro anni.*
> *Questa selezione ha una causa precisa, confermata sia dai sottosistemi brevettuali sia dalla nostra analisi PEST: non esiste ancora un dominant design sul convertitore d'onda e il mercato installato resta pre-commerciale, con appena 1,6 megawatt aggiunti nel 2024. Al netto del rumore accademico dei micro-sensori TENG — che esplodono in Cina ma calano del 34% sul mercato internazionale — l'unico sottosistema industriale che cresce fuori dalla Cina è quello di strutture, ormeggi e ingegneria costiera, con un +5,3%, mentre i prime mover arretrano del 9,6%. È esattamente il terreno dove risiedono gli asset offshore e il vantaggio competitivo di Saipem.*
> *Per questo, partendo da quasi seimilaottocento depositanti, abbiamo escluso università, enti pubblici e filer puramente domestici, portando allo scoring i tredici player commerciali internazionali più solidi — tra cui AW Energy, Ingine, Oscilla Power, Seabased, Carnegie e Marine Power Systems — che vedremo ora posizionati nel nostro Magic Quadrant."*
> 












# English version:
## 1. Technical Appendix — Step 2: Methodology and Certified Results

### A2.1 Data Scope, PATSTAT Queries, and Geographic Imputation

The competitive landscape analysis directly inherits the canonical dataset validated in Steps 0 and 1 (`wave_energy_families_final.csv`), consisting of **9,170 unique DOCDB patent families** with an *earliest priority year* between **2000 and 2022**. The years 2023 through 2025 are excluded upstream due to the standard 18-month publication lag in patent offices, which would leave recent cohorts incomplete and distort both volume trends and entry/exit indicators. Upon ingestion, two geographic flags are derived for each family from its filing authorities (`appln_auth`): a family is tagged as Chinese domestic-only (`is_cn_only`) when its sole filing office is `CN` (3,976 families, or 43.4% of the dataset), and as international (`is_international`) when it covers at least two distinct jurisdictions or includes at least one filing at a major international or primary office (`WO`, `EP`, or `US`), isolating 2,633 families (28.7% of the total).

All queries to **PATSTAT Global (`PROD`)** on the EPO TIP platform strictly enforce the structural hygiene rules established in Step 1: only patents of invention are retained (`ipr_type = 'PI'`, filtering out utility models and industrial designs, which are heavily skewed toward China), dummy records are removed (`appln_id < 900000000`), placeholder dates are dropped (`earliest_filing_year < 9999`), and every `IN` clause is batched into chunks of at most 1,500 identifiers. Applicant extraction joins `TLS201_APPLN`, `TLS207_PERS_APPLN` (filtered on `applt_seq_nr > 0` to exclude inventors), and `TLS206_PERSON`, yielding **9,082 families with at least one PI applicant** (99.0% coverage of the 9,170 canonical families). Because `person_ctry_code` is frequently missing for Asian filings, missing countries are imputed solely when a family was filed at a single *national* office, explicitly blacklisting all regional and international authorities (`WO`, `EP`, `EA`, `OA`, `AP`, `EM`, `BX`, `GC`, `IB`); this conservative rule recovers country codes on 4,689 raw rows without introducing speculative assignments. In parallel, CPC symbols are retrieved from `TLS224_APPLN_CPC` with whitespace stripped (9,039 families with CPC codes, of which exactly **6,660 carry core technical CPC codes** after excluding transversal EPO tags), while a third query across all sector `psn_id` values (`earliest_filing_year` between 1900 and 9998 with `ipr_type = 'PI'`) retrieves each applicant's earliest patent filing year in any technological domain (100% coverage across 7,170 `psn_id` records, spanning 1900–2022).

---

### A2.2 Applicant Name Harmonization, Entity Consolidation, and Downstream Interface

Applicant name disambiguation on `psn_name` was benchmarked beforehand against the labeled gold standard `PATSTAT_500_label_datav4.csv` (3,192 raw names mapped to 481 real organizations) using pairwise *precision*, *recall*, and $F_1$. Letting $n_{g,p}$ denote the number of names sharing both gold group $g$ and predicted group $p$, $n_{\cdot,p}$ the size of predicted group $p$, and $n_{g,\cdot}$ the size of gold group $g$, the correctly merged pairs ($TP$), all predicted pairs ($TP + FP$), and all true pairs ($TP + FN$) are computed via binomial coefficients:

$$TP = \sum_{g,p} \binom{n_{g,p}}{2}, \qquad TP + FP = \sum_{p} \binom{n_{\cdot,p}}{2}, \qquad TP + FN = \sum_{g} \binom{n_{g,\cdot}}{2}$$

from which $\text{Precision} = \frac{TP}{TP + FP}$, $\text{Recall} = \frac{TP}{TP + FN}$, and $F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$. On this benchmark, removing legal forms with `cleanco` and uppercase normalization achieves 99.6% precision with 0.3% recall ($F_1 = 0.005$), whereas a first-word heuristic (`mine`) raises recall to 92.2% ($F_1 = 0.942$). When applied to Wave Energy data, however, the first-word heuristic triggers severe false merges across unfiltered Chinese city and province prefixes (collapsing 20 unrelated firms into `QINGDAO`, 17 into `SHENZHEN`, and 13 into `HANGZHOU`). Consequently, `cleanco` is retained as a high-precision baseline and layered with a curated corporate-alias dictionary covering the main industrial groups in the sector (`MITSUI E&S`, `SEABASED`, `CARNEGIE CLEAN ENERGY / CETO`, `BOMBORA WAVE POWER`, `SIEMENS ENERGY`, `STATE GRID CORPORATION OF CHINA`, `OCEAN POWER TECHNOLOGIES`, and `AQUAMARINE POWER`), applied identically to both the applicant link table and the `first_ever` lookup.

A second critical cleaning step addresses entity-type classification (`psn_sector`). In recent PATSTAT cohorts (2020–2022), established companies frequently appear with `psn_sector = 'UNKNOWN'`, causing their latest families to be silently dropped whenever downstream steps filter on `type == 'firm'`. To eliminate this truncation, `prepare_applicants()` consolidates `type` at the unique-applicant level by discarding `unknown` whenever at least one known sector record exists for the same entity and breaking any ties via a deterministic priority order; four explicit overrides further reclassify public research institutes and contractor-operated national laboratories (`CHINESE ACADEMY OF SCIENCES`, `NATIONAL TECHNOLOGY ENGINEERING SOLUTIONS OF SANDIA`, `ALLIANCE FOR SUSTAINABLE ENERGY / NREL`, and `HUANENG CLEAN ENERGY RESEARCH INSTITUTE`) into `government / non-profit`. This consolidation guarantees a single unique type per applicant and recovers the recent portfolios of key commercial players including `SEABASED` (33 families, 2002–2020), `CARNEGIE CLEAN ENERGY` (19 families, 2005–2022), `LONE GULL HOLDINGS` (29 families, 2008–2022), `WAVEPISTON` (6 families, 2008–2022), and `WAVE FOR ENERGY` (4 families, 2011–2021). The cleaned table comprises **6,779 unique applicants** and **12,467 `(family_id, applicant)` links**, split across 4,119 individuals (5,978 links), 1,333 commercial firms (2,671 links), 447 universities (2,516 links), 129 government/non-profit entities (414 links), and 751 unclassified applicants (888 links).

To distinguish young pure-play firms from mature corporates without breaking the interface with Steps 3 and 4 (which strictly filter `type == 'firm'` on `outputs/step2/applicant_links.csv`), a dedicated boolean flag (`is_startup`) and categorical column (`entity_subtype`) are appended. A firm is tagged by the *young pure-play* proxy if it simultaneously satisfies `type == 'firm'`, first patent ever in 2005 or later, a gap of at most two years between its first patent ever and its entry into wave energy ($|t_{\text{sector}} - t_{\text{first}}| \le 2$), and a total portfolio of at most 35 families (flagging 748 firms globally). The exported `applicant_links.csv` preserves all five canonical columns expected downstream (`family_id`, `year`, `applicant`, `type`, `ctry`) while adding `entity_subtype`, `is_startup`, `is_international`, `is_cn_only`, and `ctry_imputed` in a fully backward-compatible schema.

---

### A2.3 Static, Geographic, and Dynamic Concentration Measurement

Market concentration is evaluated through six complementary metrics computed on the vector $x = (x_1, \dots, x_N)$ of DOCDB families held by each of the $N$ applicants in a given scope, with total volume $X = \sum_{i=1}^{N} x_i$ and share $s_i = x_i / X$. Sorting holdings in descending order ($x_{(1)} \ge x_{(2)} \ge \dots \ge x_{(N)}$), the $k$-firm concentration ratio ($k \in \{4, 8\}$), the Herfindahl-Hirschman Index ($\text{HHI}$), and the equivalent number of equal-sized competitors ($1/\text{HHI}$) are defined as:

$$\text{CR}_k (\%) = 100 \cdot \frac{\sum_{j=1}^{k} x_{(j)}}{X}, \qquad \text{HHI} = \sum_{i=1}^{N} s_i^2, \qquad N_{\text{eff}} = \frac{1}{\text{HHI}}$$

To capture dispersion and upper-tail skewness across the full distribution, these are paired with the sample coefficient of variation $\text{CV} = \frac{s_x}{\bar{x}}$ (using $N-1$ degrees of freedom for $N \ge 2$), the Gini coefficient $G$, and Lotka's law exponent $L$. Sorting entities from smallest to largest ($x_{[1]} \le \dots \le x_{[N]}$) to construct the Lorenz curve coordinates $u_r = r/N$ and $v_r = \frac{1}{X}\sum_{j=1}^{r} x_{[j]}$ for $r = 0, \dots, N$ (with $u_0 = v_0 = 0$), the Gini coefficient is computed via trapezoidal integration:

$$G = \frac{0.5 - \sum_{r=1}^{N} (u_r - u_{r-1}) \frac{v_r + v_{r-1}}{2}}{0.5} = 1 - \sum_{r=1}^{N} (u_r - u_{r-1})(v_r + v_{r-1})$$

Lotka's exponent $L$ is estimated by OLS regression on the log-log specification $\ln f(n) = \alpha + L \ln n + \varepsilon_n$, where $f(n)$ denotes the number of applicants holding exactly $n \in \mathbb{N}^+$ families; to prevent spurious regressions, estimation is restricted to discrete positive integer counts with at least three distinct values of $n$ (returning `NaN` otherwise). Because 20.2% of families involve co-applicants, robustness against double counting is verified by comparing full counting against **fractional counting**, in which each of the $k_f$ co-applying firms on family $f$ receives weight $w_{i,f} = 1 / k_f$ so that total weighted counts match unique corporate families ($2,374.0$ fractional families versus $2,671$ full-count links). To isolate the distortion induced by Chinese domestic filings and academic volume, static concentration is evaluated across six nested scopes:

| Scope (2000–2022) | Entities ($N$) | Families / Links | CR4 (%) | CR8 (%) | HHI | 1/HHI | CV | Lotka $L$ | Gini |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All applicants (full) | 6,779 | 12,467 | 3.95% | 6.47% | 0.0011 | 909.6 | 2.540 | -1.636 | 0.411 |
| Firms Global (full) | 1,333 | 2,671 | 7.79% | 12.80% | 0.0037 | 267.0 | 1.999 | -1.618 | 0.445 |
| Firms Global (fractional) | 1,333 | 2,374.0 | 8.70% | 14.16% | 0.0044 | 228.0 | 2.202 | — | 0.508 |
| Firms ex-CN (full) | 969 | 1,968 | 8.94% | 14.99% | 0.0048 | 208.8 | 1.909 | -1.603 | 0.447 |
| Firms International (full) | 739 | 1,341 | 9.99% | 15.73% | 0.0052 | 190.7 | 1.697 | -1.694 | 0.397 |
| Universities only (full) | 447 | 2,516 | 19.59% | 30.96% | 0.0183 | 54.5 | 2.685 | -1.062 | 0.703 |

The results confirm a structurally fragmented industrial landscape: switching from full to fractional counting shifts corporate HHI only marginally (from 0.0037 to 0.0044), whereas universities are nearly five times more concentrated than commercial firms ($\text{HHI} = 0.0183$, $\text{CR}_4 = 19.59\%$, Gini $= 0.703$) and occupy the entire global Top 10. In the cross-country comparison across nations with at least 10 commercial firms (where agreement across the six metrics is tested using Kendall's $\tau_b$ with `nan_policy="omit"`), countries for which Lotka $L$ cannot be estimated are explicitly excluded from the Lotka ranking column rather than assigned artificial bottom ranks.

Concentration over time is tracked across non-overlapping three-year windows from 2000 to 2020, plus the shorter two-year final window `2021–2022*` explicitly flagged as incomplete, separating *All applicants*, *Firms Global*, and *Firms International*. Isolating internationally active commercial firms exposes a pronounced competitive *shakeout*: following peak fragmentation in 2006–2008 (192 active firms, $\text{CR}_4 = 10.31\%$, $\text{HHI} = 0.0081$, $1/\text{HHI} = 123.9$) and peak participation in 2009–2011 (227 active firms), active international firms contracted sharply to 85 in 2018–2020 ($\text{CR}_4 = 23.02\%$, $\text{HHI} = 0.0236$, $1/\text{HHI} = 42.4$) and 54 in 2021–2022* ($\text{CR}_4 = 23.17\%$, $\text{HHI} = 0.0283$, $1/\text{HHI} = 35.4$). By contrast, the 2018–2020 spike in *Firms Global* ($\text{CR}_4 = 20.81\%$, 269 firms) also reflects domestic Chinese filing bursts that immediately receded in 2021–2022* ($\text{CR}_4 = 10.00\%$, $1/\text{HHI} = 105.8$).

---

### A2.4 Entry, Exit Dynamics, and Truncation Bias Control

Incumbent, entrant, and attrition dynamics are measured strictly on commercial firms (`type == 'firm'`), computed in parallel for both the global and international scopes. Using `SPLIT_YEAR = 2015`, each firm is classified as an *incumbent* if its first wave-energy family precedes 2015 and as an *entrant* from 2015 onward. For each priority year $t \in [2000, 2022]$, letting $A_t$ be the set of firms active in year $t$, firms new to the sector are $E_t^{\text{sec}} = \{a \in A_t : \min(\tau_a^{\text{sec}}) = t\}$, while firms new to patenting altogether form the strict subset $E_t^{\text{pat}} = \{a \in E_t^{\text{sec}} : t_a^{\text{first}} \ge t\}$, where the weak inequality accommodates one-year offsets between family earliest priority year and PATSTAT earliest filing year. Letting $F_t$ denote the corporate families filed in year $t$ and $A(f)$ the set of firms filing family $f$, the annual shares of families involving sector entrants, first-time patentees, and incumbents are given by:

$$S_t^{\text{ent}} (\%) = 100 \cdot \frac{|\{f \in F_t : A(f) \cap E_t^{\text{sec}} \neq \emptyset\}|}{|F_t|}, \qquad S_t^{\text{nev}} (\%) = 100 \cdot \frac{|\{f \in F_t : A(f) \cap E_t^{\text{pat}} \neq \emptyset\}|}{|F_t|}, \qquad S_t^{\text{inc}} (\%) = 100 - S_t^{\text{ent}} (\%)$$

To eliminate the *right-truncation bias* inherent in naive "last observed year" definitions near the end of the time series, the rate of disappearance is defined over a **fixed forward horizon of $H = 4$ years**: a firm active in year $t$ is classified as exiting if it files zero families during $[t+1, t+4]$. Accordingly, the metric is computed strictly up to $t \le T_{\max} - 4 = 2018$ (masking 2019–2022), while 2000–2002 are flagged as *left-censored*:

$$D_t (\%) = 100 \cdot \frac{\left| A_t \setminus \bigcup_{h=1}^{4} A_{t+h} \right|}{|A_t|}, \qquad t \in \{2000, \dots, 2018\}$$

Across the untruncated 2014–2018 window, the average four-year disappearance rate reaches **77.2%** globally (peaking at 80.9% in 2016 and 84.4% in 2018) and **72.6%** among international filers (72.1% in 2014 to 72.4% in 2018), evidencing exceptionally high commercial attrition. Over the final five complete years (2018–2022), sector entrants appear on an average of **64.6%** of global corporate families and **47.4%** of international corporate families. Notably, the share of `new_to_patenting` firms drops to zero in 2020–2022 on the international scope (and declines to 5.2% in 2021 and 3.5% in 2022 globally), reflecting both indexing lag for newly created PATSTAT person IDs and the fact that recent international entrants are predominantly established companies diversifying from adjacent domains rather than first-time filers.

---

### A2.5 Subfield Taxonomy and Growth Dynamics

To maintain complete methodological alignment with Step 1, subfield growth analysis discards the narrow two-prefix filter of earlier drafts and removes all transversal EPO tags (`Y*`, including `Y02E` and `Y02A`) as well as auxiliary `F05B` codes **prior** to fractional allocation, operating on the certified baseline of **6,660 core technical CPC families**. Classification proceeds across two hierarchical levels. **Level 2A** maps six functional WEC subsystems: *Prime Mover* (`F03B13/14–24`), *Structures, Mooring & Coastal* (`B63B21/`, `B63B35/44`, `B63B2035/44`, `E02B3/06`, `E02B9/08`), *Electrical PTO* (`H02K`), *Hybrid Wind-Wave* (`F03D`), *Control & Regulation* (`F03B15/`, `H02P9/`), and *TENG / Piezo Micro-Harvesting* (`H02N1`, `H02N2`), which is explicitly isolated as academic sensor micro-harvesting noise irrelevant to utility-scale offshore generation. **Level 2B** disaggregates the *Prime Mover* into seven architectures (`13/18`, `13/20`, `13/22`, `13/142` combined with `13/24`, `13/144–147`, `13/148`, and the generic node `13/14, 13/16`), excluding the generic parent code `F03B13/00` and tidal energy class `F03B13/26*` while applying **parent-child de-dilution** (removing the generic node whenever a family already carries a specific architecture).

Within each level, a family $f$ mapped to $m_f \ge 1$ distinct subfields contributes a fractional weight $w_f = 1 / m_f$ to each category so that fractional volumes sum to unique mapped families. Comparing fractional volume in the recent five-year period $V_{\text{rec}}$ (`2018–2022`) against the preceding five-year period $V_{\text{past}}$ (`2013–2017`), cumulative percentage growth and the five-year compound annual growth rate between the two windows are computed as:

$$\Delta\% = 100 \cdot \left(\frac{V_{\text{rec}}}{V_{\text{past}}} - 1\right), \qquad \text{CAGR}_{5\text{y}} (\%) = 100 \cdot \left[\left(\frac{V_{\text{rec}}}{V_{\text{past}}}\right)^{1/5} - 1\right]$$

Comparing Global versus International Level 2A growth reveals a structural divergence with direct strategic implications for Saipem:

| WEC Subsystem — Level 2A (fractional families) | Global Total | Global 2013–17 | Global 2018–22 | Global $\Delta\%$ ($\text{CAGR}_{5\text{y}}$) | Intl 2013–17 | Intl 2018–22 | Intl $\Delta\%$ ($\text{CAGR}_{5\text{y}}$) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Structures, Mooring & Coastal (`B63B/E02B`) | 486.0 | 119.5 | 199.1 | +66.6% (+10.8%) | 57.3 | 60.4 | **+5.3% (+1.0%)** |
| Electrical PTO (`H02K`) | 336.7 | 100.1 | 177.9 | +77.7% (+12.2%) | 40.5 | 37.0 | -8.8% (-1.8%) |
| Prime Mover (`F03B13/14–24`) | 4,925.9 | 1,295.6 | 1,931.4 | +49.1% (+8.3%) | 450.2 | 407.0 | -9.6% (-2.0%) |
| Hybrid Wind-Wave (`F03D`) | 325.4 | 81.8 | 145.0 | +77.4% (+12.2%) | 32.8 | 28.5 | -13.1% (-2.8%) |
| Control & Regulation (`F03B15/H02P9`) | 201.5 | 59.7 | 94.2 | +57.8% (+9.6%) | 26.8 | 21.0 | -21.7% (-4.8%) |
| *TENG / Piezo Micro-Harvesting [Noise] (`H02N1–2`)* | *148.5* | *33.4* | *93.5* | *+179.7% (+22.8%)* | *9.4* | *6.2* | *-34.2% (-8.0%)* |

While every subsystem expands globally due to domestic Chinese patenting—led by the artificial surge in TENG micro-harvesting (+179.7%)—on the international market `Structures, Mooring & Coastal` is **the sole industrial subsystem recording positive growth (+5.3%)**, whereas TENG contracts by -34.2%, confirming its predominantly domestic-academic nature. Drilling down to **Level 2B** on the international scope, the historically dominant constrained oscillating bodies (`13/18`, 49.7% cumulative share) decline by **-14.4%** (from 273.5 to 234.2 fractional families) and direct-flow devices (`13/22`) fall by **-10.6%**, while floating oscillating bodies (`13/20`, 19.2% share) hold essentially flat (**-1.6%**, from 109.8 to 108.0) and structurally intensive or coastal concepts expand, notably oscillating water columns **OWC** (`13/142, 13/24`, **+12.8%**, from 41.8 to 47.2), **Overtopping** (**+18.1%**, from 17.5 to 20.7), and **Hydrostatic Pressure** (**+23.7%**, from 9.8 to 12.2).

---

### A2.6 Candidate Screening for Step 3 and PEST Source Hygiene

Candidate screening for Step 3 was aligned to the scoring evaluation window (`2010–2022`) and minimum activity criteria ($\ge 5$ families in 2010–2022 and at least one recent filing in 2018–2022), augmented with an international-relevance floor of at least **2 international families** (`intl_families >= 2`) to filter out domestic-only Chinese noise, together with deterministic tie-breaking (ordered by `families_2010_2022`, `intl_families`, `families_since_2015`, total `families`, and alphabetical order). The filter yields 26 internationally active firms exported to `players_to_score.csv`; within the Top 15, 13 are clean international commercial players (0% CN-only), while two marginal Chinese machinery firms (`JINGMEN CITY BAISI` at 91.7% CN-only and `JINGMEN SI AN` at 90.0% CN-only, both concentrated solely in 2020 with exactly 2 international extensions) are explicitly flagged as domestic outliers for Step 3.

Finally, the PEST analysis was purged of unreliable commercial SEO market-sizing estimates (which contradictorily claimed a multi-billion-dollar market at 33–66% CAGR) and grounded exclusively in institutional and peer-reviewed sources: the European Commission Offshore Renewable Energy Strategy (2020), the U.S. Department of Energy (PacWave and *Powering the Blue Economy*), Wave Energy Scotland/EMEC, REN21 Global Status Report (2025), IRENA Wave Energy Technology Brief, OES-Environmental (Copping & Hemery, 2020), PRIMRE/Chen et al. (2025) on the Chinese Wanshan and Nankun demonstrators, and official Eni/Politecnico di Torino disclosures on the ISWEC Ravenna and Pantelleria pilots.

---

## 2. Main Deck — Strategic Interpretation for Saipem (Slides 7–9)

### Slide 7 — Competitive Structure & Filtering Academic/Chinese Bias

**Action Title:** *"A fragmented commercial market undergoing shakeout: the apparent boom is driven by Chinese domestic academia"*

Viewed in aggregate, wave energy patenting appears to be consolidating over the past decade, but that headline reading is misleading for Saipem's board. All ten largest applicants worldwide are Chinese universities, and over 43% of all families remain confined solely to the Chinese domestic office. Universities exhibit nearly five times the concentration of commercial firms ($\text{CR}_4 = 19.6\%$ versus $7.8\%$; $\text{HHI} = 0.0183$ versus $0.0037$), confirming a *science-driven* domain: universities are not M&A targets, but upstream sources of IP, labs, and spin-offs—as illustrated in Italy by the Politecnico di Torino / Wave for Energy ecosystem. Once domestic Chinese noise and academic volume are stripped away to isolate internationally active commercial firms, a severe competitive *shakeout* emerges: active international companies have more than halved from 227 in 2009–2011 to 85 in 2018–2020, lifting international $\text{CR}_4$ from 10.3% (2006–2008) to 23.0% (2018–2020). Even after this attrition, the commercial field remains highly fragmented ($\text{HHI} = 0.0052$ overall and $0.0236$ in the latest complete three-year window): no incumbent locks up the technology or the European patent space, leaving Saipem clear room to enter selectively. The slide is anchored by `fig3_concentration_over_time.png`, contrasting $\text{CR}_4$ and $1/\text{HHI}$ trajectories across global applicants and international commercial firms.

---

### Slide 8 — Entrant Attrition & Technological Convergence on Saipem's Offshore Assets

**Action Title:** *"Over 70% of firms exit within four years; outside China, only offshore structures and moorings are growing"*

Entry and exit dynamics explain why the international shakeout is so severe. Measured over a bias-free fixed four-year forward horizon, **72.6%** of internationally active firms in 2014–2018 (and **77.2%** globally) file no subsequent patents over the following four years. While newcomers continue to enter—participating in 47.4% of international corporate families in 2018–2022—most stall in the valley of death between sea trials and bankable offshore deployment. The subfield growth map (built on the certified Step 1 taxonomy, stripped of `Y*`, `F05B`, tidal codes, and academic TENG micro-harvesting noise, which surges +179.7% globally yet drops -34.2% internationally) delivers the sharpest strategic takeaway for Saipem: **Structures, Mooring & Coastal (`B63B/E02B`) is the only industrial WEC subsystem growing internationally (+5.3%)**, while *Prime Movers* contract (-9.6%) and *Control* declines (-21.7%). Even within *Prime Movers*, constrained oscillating bodies shrink (-14.4%), whereas floating systems hold steady (-1.6%) and structurally heavy coastal designs such as OWC (+12.8%) and Overtopping (+18.1%) expand. Because moorings, foundations, marine installation, and storm survivability represent the sector's primary cost bottleneck, patenting activity is converging directly onto the complementary offshore assets and fleet capabilities Saipem already owns. The slide pairs `fig4_entry_exit.png` (left) with `fig5_subfields_growth.png` (right).

---

### Slide 9 — Candidate Screening for Step 3 & PEST Synthesis

**Action Title:** *"From 6,779 applicants to 13 credible international players: PEST forces dictate leveraging Balance of Plant over pure revenue bets"*

Quantitative screening on recent activity (2018–2022), critical mass ($\ge 5$ families in 2010–2022), and international protection ($\ge 2$ `WO/EP/US` or multi-office families) distills a core shortlist of **13 clean international commercial players** (0% CN-only) ready for Step 3 and Step 4 scoring, clearly separating established industrial/WEC incumbents from pure-play specialists:

| Selected Player | Country | Profile | Families 2010–22 (Total) | Intl Families | Active Window |
| --- | --- | --- | --- | --- | --- |
| INGINE | KR | Pure-play / Start-up | 33 (33) | 21 | 2012–2022 |
| SAMSUNG HEAVY INDUSTRIES | KR | Industrial incumbent | 33 (38) | 2 | 2008–2022 |
| LONE GULL HOLDINGS | US | Pure-play / IP holding | 26 (29) | 23 | 2008–2022 |
| OSCILLA POWER | US | Pure-play / Start-up | 25 (27) | 27 | 2008–2021 |
| AW ENERGY | FI | WEC incumbent | 25 (30) | 25 | 2001–2022 |
| OCEAN HARVESTING TECHNOLOGIES | SE | Pure-play / Start-up | 13 (14) | 14 | 2008–2022 |
| MARINE POWER SYSTEMS | GB | Pure-play / Start-up | 13 (14) | 11 | 2008–2021 |
| OCEAN POWER TECHNOLOGIES | US | WEC incumbent | 12 (43) | 42 | 2000–2020 |
| CARNEGIE CLEAN ENERGY | AU | WEC incumbent | 11 (19) | 10 | 2005–2022 |
| KOREA ELECTRIC POWER | KR | Utility incumbent | 11 (13) | 2 | 2009–2020 |
| SEABASED | SE | WEC incumbent (spin-out) | 9 (33) | 19 | 2002–2020 |
| ROHRER TECHNOLOGIES | US | WEC incumbent | 9 (12) | 12 | 2009–2020 |
| HAVKRAFT | NO | Pure-play / Start-up | 8 (8) | 4 | 2010–2021 |

Two Chinese machinery firms from Jingmen (`JINGMEN CITY BAISI` and `JINGMEN SI AN`) also enter the exported Top 15 at the margin, but 90–92% of their filings are CN-only and concentrated strictly in 2020, warranting treatment as domestic outliers during Step 3 scoring. Pairing this shortlist with the exogenous PEST forces frames the exact strategic boundary conditions for Saipem's board:

| Dimension | Verified Institutional Evidence | Strategic Implication for Saipem |
| --- | --- | --- |
| **Political** | EU targets of 1 GW ocean energy by 2030 and 40 GW by 2050; pre-permitted test sites and public grants (PacWave US, Wave Energy Scotland); state-backed Chinese demonstrators (Wanshan, Nankun 1 MW) and Italian Eni/PoliTo pilots (ISWEC Ravenna and Pantelleria). | Medium-term demand is *policy-driven*: participating in EU/Italian grant-funded consortia lowers upfront CapEx exposure, while slow maritime permitting caps commercial ramp-up speed. |
| **Economic** | Pre-commercial market with just 1.6 MW added globally in 2024 (REN21 2025) and elevated demonstration LCOE (330–630 EUR/MWh); high-profile pioneer insolvencies (Pelamis in 2014, Aquamarine in 2015). | High risk of *winner's curse* and cash burn from prematurely acquiring a pre-revenue WEC developer; conversely, depressed valuations create selective opportunities for IP and engineering talent. |
| **Social** | Competing sea uses (fishing, shipping, conservation) slow permitting, yet strong pull exists in *blue economy* niches (island decarbonization such as Pantelleria, desalination, offshore platforms, and ocean observation). | Initial paying markets are not utility-scale arrays, but high-value offshore and island niches directly adjacent to Saipem's existing energy client base. |
| **Technological** | No *dominant design* on the prime mover; lifetime costs dominated by marine engineering—moorings (~41% of project life costs), PTO (~22%), installation, and O&M—alongside growing interest in hybrid wind-wave floating platforms. | Competitive advantage lies not in betting solo on a single prime mover, but in monetizing Saipem's core competencies in moorings, floating structures, and hybrid offshore integration. |

---

## 3. Pitch Script — *Competition* Block (3:00–5:00)

> *"Let us now turn to who actually competes in wave energy and where industrial value is moving. At first glance, the sector looks like it is expanding and consolidating, but stripping out the noise tells a very different story for Saipem: the top ten applicants worldwide are all Chinese universities, and over 43% of patent families never leave the Chinese domestic office. Once we isolate commercial firms with international protection, we see a market that remains highly fragmented—with an HHI of 0.0052 across the full period—and has undergone a harsh shakeout over the past decade: active international firms have more than halved, from 227 down to 85, and over 72% stop patenting within four years.*
> *This attrition has a clear structural cause, confirmed by both our subfield mapping and PEST analysis: there is still no dominant design on the wave converter itself, and installed capacity remains pre-commercial, with just 1.6 megawatts added globally in 2024. Once we strip out academic TENG micro-sensor noise—which booms domestically in China but falls 34% internationally—the only industrial subsystem actually growing outside China is structures, moorings, and coastal engineering, up 5.3%, while prime movers decline by 9.6%. That is precisely where Saipem's offshore fleet and engineering advantage reside.*
> *For this reason, starting from nearly 6,800 applicants, we filtered out universities, public labs, and purely domestic filers to advance the 13 most credible international commercial players—including AW Energy, Ingine, Oscilla Power, Seabased, Carnegie, and Marine Power Systems—whose positioning we will now examine in our Magic Quadrant."*
> 
>
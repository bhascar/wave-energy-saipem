# Step 6 · Recommendation for Saipem (wave energy): brief v2, 17 December

**Status.** Provisional. Steps 2 and 3 were certified by the team on the final 9,170-family list, and they change the picture of the firms (section 2). Steps 4, 5 and 6 are rebuilt and tested on synthetic data but **not yet run on PATSTAT**: every number marked (re-run) must be replaced from `outputs/step4` to `outputs/step6` before the deck. The pick below is a **decision rule**, not a decision.

## 1. Choose: start from what Saipem has and lacks

**Has (AS-IS).** Offshore installation and engineering: heavy lift and pipelay, subsea robotics (Hydrone, FlatFish), floating wind foundations and mooring (Hexafloat, STAR1), offshore wind installation. In patents (Step 6 run of 8 Dec, independent of the sector list): 453 families since 2005, mostly pipes, cables and subsea (214) and floating structures and mooring (109).

**Lacks.** The wave-energy converter and its power take-off: 0 wave-converter families (F03B13), 0 in other hydraulic machines, 3 in generators, grid and power electronics. Saipem enters the sector from zero; installation and mooring are not the gap.

**Why care** (the lecture's three reasons, two apply). (1) A growing subfield next to its offshore-power business; (2) complementary assets: installation, mooring and subsea power make a wave device more valuable. Sector facts from Step 1, final list: 9,170 families in 2000-2022; 106 a year in 2000, 466 in 2009, 619 in 2022; growth 2000-09 +17.9% a year against +1.8% for all patents, then +2.2% against +6.7%. Outside China filings peaked in 2009 (356) and halved by 2022 (178); China went from 7 families in 2000 to 441 in 2022 (71%). Read: not a crowded Western race but a buyer's market for proven IP, and Chinese volume is mostly domestic.

**Category follows the gap, not the ranking.** Saipem has market, brand and execution but not the technology: the Visionary logic (acquire, or a minority stake first) applies to a *small* target even if it sits among the Leaders; a large group is a partner (Step 5 size rule).

## 2. What the certified Steps 2 and 3 change

- **A bug in our earlier Step 2** labelled some recent applicants `unknown` instead of `firm` (11 of Lone Gull's 29 families), so they dropped out of the scoring. Fixed: Lone Gull has 26 families in 2010-2022, not 15; Oscilla 25.
- **Huaneng and SGCC leave the scored set.** All their families are Chinese-domestic (100% CN-only, 0% international); Huaneng's institute is also reclassified as a government/non-profit body. Patent protection only in China says little about a firm Saipem could work with. The Jingmen firms, Hyundai and Kia (no family old enough to measure) are excluded and listed in `excluded_firms_diagnostic.csv`.
- **22 firms are scored.** Present score (median 70.9): Lone Gull 87.9 (rank 1; influence 5.3 times its cohort, top 5 in 92% of random weightings), Marine Power Systems 81.6, Ocean Power Technologies 79.4, Murtech 79.0 ... **Oscilla 71.7 (rank 11, 0.7 points above the median; globalization 1.3 offices per family, top 5 in only 9% of random weightings).**

Consequence: on the present axis Oscilla is a **borderline** Leader. If Step 5 moves it below the cut-off, or flags it, it is not the pick.

## 3. The pick: a decision rule for the re-run

| Check (all from the re-run) | Oscilla Power | Lone Gull Holdings | Marine Power Systems | Ocean Power Technologies |
|---|---|---|---|---|
| Quadrant, reliable (shortlist) | (re-run) | (re-run) | (re-run) | (re-run) |
| Present score, step 3 (final) | 71.7 | **87.9** | 81.6 | 79.4 |
| Future score, rule / model / combined | (re-run) | (re-run) | (re-run) | (re-run) |
| Value: top-decile share against 10% chance | (re-run) | (re-run) | (re-run) | (re-run) |
| Main stance for Saipem (core / specialised / generic) | (re-run) | (re-run) | (re-run) | (re-run) |
| Acquirer and target overlap, integration cell | (re-run) | (re-run) | (re-run) | (re-run) |
| Key-inventor share, earliest expiry | (re-run) | (re-run) | (re-run) | (re-run) |
| What it is (web, verify) | start-up, Triton-C 100 kW tested in Hawaii | IP holding, no demonstrator found | start-up, now centred on floating **wind** (PelaFlex) | listed small cap, now mostly defence and sensing |

**Rule.** Pick the candidate that (1) is a Leader or Visionary **and** on the Step 5 shortlist; (2) passes the value test; (3) has its families mainly in what the lecture calls *core* competence for Saipem (converter, power take-off); (4) is small enough to buy. Then read the three **fit checks** that patents cannot make: titles of its newest and top-decile families, what it actually builds, and the remaining life of its oldest families.

**What we already know about each, and why the checks matter.**
- *Oscilla*: the power take-off side (earlier run: H10N, H02N, H02K) is exactly the gap, but its present score is borderline and its families sit in few offices (1.3 per family).
- *Lone Gull*: strongest on today's patents, but its specialisation was electrolysis and hydrogen (C25B) in the earlier run: check whether the families are converters, and whether it builds a device.
- *Marine Power Systems*: began with the WaveSub wave device and is now centred on PelaFlex, a floating **wind** platform (Welsh Government invested GBP 8 M in March 2026). Floating foundations are what Saipem already does, so wind-foundation families would not fill the gap: check which of its 13 families are wave.
- *Ocean Power Technologies*: listed, small, with the widest international filing (42 international families across all years) but PowerBuoy is now sold mainly for maritime domain awareness and defence (about USD 6.5 M US Coast Guard programme; FY2026 revenue USD 3.7 M, net loss USD 48.9 M): check that its recent families are power take-off, not defence autonomy.

**Fallback order if Oscilla fails:** Lone Gull, then Marine Power Systems, then the Eni / PoliTo / Wave for Energy alliance track (7 families, none in the top decile: strategic, not patent-based; Eni owns 21.19% of Saipem).

## 4. Explain: core competences (VRIO, from the re-run)

- **Value:** share of the candidate's families in the top decile of 5-year citations, against 10% by chance; share of citations from other applicants.
- **Rarity and imitability:** measured in the candidate's most specialised CPC subclass (not the sector's own domain, which every candidate shares) and on idf-weighted subclass profiles. Quote the new numbers.
- **Scope, size, experience, ambidexterity** (lecture, dynamic capabilities): domains with at least 10% of its families; families and distinct inventor names; first family and years active; present against future score and share of new CPC pairs.
- **Organization (web, verify):** demonstrator, funding, partners.
- **Stance for Saipem** (`STANCE` in Step 6): converter, power take-off, floating structures and subsea are *core* (own it: make or buy); generators and power electronics, hydraulic engineering, pumps and control are *specialised* (ally: alliance, co-development, joint venture); water and hydrogen, hybrid renewables are *generic* (buy from the market). The candidate's `main_stance` sets the move: core, staged acquisition; specialised, co-development; generic, licence.

## 5. Recommend: one company, one move, the risks

**Statement for the deck** (fill after the re-run): *Saipem should acquire (stage: pilot, minority stake, option) / ally with / co-develop with `<pick>`, a `<category>` that brings `<competence>`.*

**Three arguments** (each backed by a chart): why this company (quadrant, VRIO); why it fits Saipem (the AS-IS to TO-BE map and the overlap map); why this form of contact (stance, size of the target, speed against control).

**Move by category** (lecture): Visionary, small: acquire, or a minority stake first (corporate venturing). Leader or Challenger: alliance, licence. Large Visionary: partner (size rule). Niche player: co-development if its niche is Saipem's gap.

**Risks, with the measures in `risks.csv`:**
1. **Freedom to operate and patent life.** Twenty years from filing: families filed before 2013 expire from 2028-29, just when an option would be decided. Patents cannot show whether a third party blocks the device: that needs a claims search (appendix action).
2. **Key people.** `key_inventor_share` is the share of the candidate's families carrying its most prolific inventor; if high, the deal must keep the inventors.
3. **Integration.** The acquirer-target overlap places the pair in one of the lecture's four cells (Nvidia-Mellanox, Lenovo-IBM, Cisco-Linksys, HP-Compaq): overlap helps absorb and also brings conflict. The Saipem-Subsea7 merger (completion expected early 2027) will take management attention.
4. **Price and the winner's curse.** Patents show where a firm invests, not what it is worth, so we give no figure. The walk-away price is fixed before the first meeting by the bank, anchored on what it would cost Saipem to build the capability alone and on comparable deals; a staged deal caps the first cheque.
5. **Technology and cost.** Patents do not show whether the device is cheap enough: wave energy remains far from the cost of wind and solar.

**Time.** 2027 H1: scoping and pilot design, no equity. 2027 H2 to 2028: pilot and minority stake. 2028-29: option decision. In parallel: an alliance track with Eni, Politecnico di Torino and Wave for Energy (also the way to university patents, which the model ranks highest).

## 6. Close the loop: the client's three questions

1. **How is the sector doing?** Section 1 (Step 1 numbers, final list): a niche that grew 10 times faster than patenting overall until 2009 and has since slowed; Western filing halved, Chinese filing surged.
2. **Which segments grow, which fade?** From Step 2 (subfield growth, final list) and Step 6 `segments.csv` (re-run). The earlier run found all ten domains growing and none fading; part of the growth is bulk filing by Chinese firms: say so next to the numbers.
3. **Who to buy or partner with?** The Step 5 shortlist (re-run), the pick and the fallback above. Universities and the Eni line are the way to academic IP.

## Checks still open

- Titles of the pick's newest and top-decile families; what Lone Gull, Marine Power Systems and Ocean Power Technologies actually build.
- Remaining life of the pick's oldest families.
- Every `QUAL` fact in Step 6 comes from web snippets: open each source and keep it. The market capitalisation of Ocean Power Technologies comes from one Yahoo Finance snapshot with no date: re-check.

## Sources (web, to verify and keep in the appendix)

- Saipem shareholders (Eni 21.19%): https://www.saipem.com/en/investors/shareholders
- Eni 10.6% after the merger: https://www.eni.com/en-IT/media/press-release/2025/02/eni-and-cdp-equity-full-support-to-the-proposed-saipem-subsea7.html
- Saipem-Subsea7, completion early 2027: https://www.oedigital.com/amp/news/544461-saipem-subsea7-target-early-2027-merger-completion
- Saipem floating wind, wave energy among emerging technologies: https://www.offshore-mag.com/renewable-energy/article/14206524/saipem-adapting-oil-and-gas-capabilities-to-greener-offshore-energy
- STAR1 and Divento: https://www.power-technology.com/news/saipem-divento-star-1-technology-floating-wind-projects/
- ISWEC at Pantelleria: https://www.polito.it/ateneo/comunicazione-e-ufficio-stampa/comunicati-stampa/completata-al-largo-di-pantelleria-l-installazione-di-iswec
- Oscilla, Triton-C validated in Hawaii: https://www.offshore-energy.biz/?p=784888
- Oscilla funding: https://www.cbinsights.com/company/oscilla-power
- Lone Gull patents: https://goodip.io/iq/assignee/lone-gull-holdings-ltd
- Marine Power Systems, GBP 8 M from the Welsh Government (12 March 2026): https://gov.wales/8-million-investment-unlock-deep-water-offshore-wind-1 and https://www.offshorewind.biz/2026/03/13/welsh-government-backs-marine-power-systems-deep-water-wind-tech-with-gbp-8-million/
- Marine Power Systems, WaveSub, WindSub and DualSub: https://www.plymouth.ac.uk/research/esif-funded-projects/marine-power-systems-a-case-study
- Ocean Power Technologies, FY2026 results and revisions (19 August 2026): https://finviz.com/news/383901/ocean-power-technologies-provides-update-to-previously-announced-preliminary-fiscal-2026-financial-results
- Ocean Power Technologies, US Coast Guard programme: https://finviz.com/news/372114/ocean-power-technologies-announces-fourth-quarter-and-full-year-fiscal-2026-results

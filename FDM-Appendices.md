[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Appendices

_Cross-polymer property comparison tables, the author's bench-measured calibration profiles for a representative prosumer setup, an alphabetical brand index keyed to chapter references, the consolidated source list for data values cited throughout the volume, a regulatory-and-compliance quick reference, a glossary of the volume's abbreviations, and the license terms._

### Appendix A — Master cross-polymer property comparison

Consolidated property tables across the polymer families in this volume. Tables A.1–A.3 are datasheet envelopes: typical FDM-printed-specimen values from manufacturer TDS data, biased toward XY-direction tensile and modulus values where vendors publish them, except where a table note records that a cell draws on independent measurement. Specific filament brands and batches vary within each polymer's range by amounts that depend on the property — a few percent on stiffness, several-fold on impact and layer adhesion (§22.4) — so no single variance percentage is portable. Table A.4 is on a different basis entirely — independently measured printed specimens from the MyTechFun comparative filament test database (Dr. Igor Gáspár), used with permission and subject to every caveat in D.1 — and it is kept as a separate table rather than folded into A.1 and A.2 because a datasheet envelope and a single-rig printed measurement are different claims about different specimens, and one cell cannot carry both without hiding which is which. Cross-reference the per-polymer chapter for engineering decisions.

**A.1 Thermal envelope**

| **Polymer** | **T<sub>g</sub>(°C)** | **T<sub>m</sub>(°C)** | **HDT @ 0.45 MPa (°C)** | **Continuous service (°C)** |
| --- | --- | --- | --- | --- |
| **PLA** | 55–65 | 150–170 | 55–60 | 50 |
| **PLA annealed (HTPLA)** | 55–65 | 150–170 | ~120 (j) | 100 |
| **PETG** | 75–80 | — (a) | 70–75 | 60 (h) |
| **PCTG** | 85–95 | — | 76–99 | 70 |
| **PET-CF / PET-GF** | 70–80 | 250–260 | n/p (f) | above PETG; grade-dependent (f) |
| **ABS** | ~105 | — | 90–98 | 80 |
| **ASA** | ~100 | — | 90–98 | 85 |
| **HIPS** | 90–100 | — | 85 | 70 |
| **PP unfilled** | -10 | 160–170 | 85–100 | 60 |
| **PP-GF** | -10 | 160–170 | 115–140 | ~80–90, grade-dependent (g) |
| **PP-CF** | -10 | 160–170 | 115–160 | ~80–90, grade-dependent (g) |
| **PE / HDPE** | -110 | ~130 | 60–85 (e) | 60 |
| **PA6 (dry)** | ~55 | 215–225 | 150–170 | 80 |
| **PA66 (dry)** | ~70 | 255–265 | 180–200 | 100 |
| **PA12** | ~45 | 175–180 | 140–150 | 90 |
| **PA612** | ~50 | 210–220 | 150–160 | 100 |
| **PA11** | ~45 | 180–190 | 140–150 | 90 |
| **PPA (unfilled, filament)** | ~80 | ~230–260 | 75–85 | 70–90 (c) |
| **PPA-CF (filament)** | ~80 | ~230–260 | 190–230 anneal/grade-dependent; ~120 at 1.80 MPa (c) | 130–150 (c) |
| **PC blend (general)** | 109–145 | — | 105–120 | 100 |
| **PC-CF** | ~113–142+ | — | 114–140 (i) | 100–130 |
| **ESD-PC** | 143 | — | 135–138 | 120 |
| **PEI 9085-CF** | 186 | — | 180 | 170 |
| **PEI 1010-CF** | 217 | — | 210 | ~170 (RTI) |
| **PEEK** | 143 | 343 | 160 / 240 annealed | 250 |
| **PEKK-A (amorphous)** | ~165 | — | 160 | 150 (b) |
| **PPS-CF** | ~90 | ~280 | 200+ | 180 |
| **PMMA** | 100–110 | — | 94 | 70 |
| **POM** | -60 | 165–180 | 155–175 | 90 |
| **PVDF** | -35 | 165–175 | 115–150 (e) | 120 |
| **TPU 95A** | — | ~200 | 50–70 (k) | 70 |
| **TPEE 55D** | — | ~200 | 90–110 | 110 |
| **PEBA 40D** | — | ~160 | ~45–55 | grade-dependent — ~70–90, stiffest grades ~100 short-term (Ch 16); 40D at the low end |
| **PVA / BVOH** | n/p (d) | n/p | n/p | n/a — soluble supports, dissolved in service (Ch 20) |
| **PVB** | n/p (d) | n/p | n/p | cosmetic tier; low layer adhesion limits structural use (Ch 21) |
| **PHA / PLA-PHA** | n/p (d) | n/p | n/p | n/p — grade-dependent; see Ch 21 |
| **PCL** | n/p (d) | ~60 | n/p | <40 for generic grades — softens above 40 °C, dimensional stability lost above 50 °C; engineered orthotic grades (Facilan Ortho: HDT 57 °C) qualify higher per grade and load (Ch 21) |

<sub><em>Table A.1 — Thermal envelope across the polymer families covered in this volume. Continuous service temperature is a screening envelope derived from generic RTI-class data, HDT, and creep behavior per polymer family — there is no reliable T-offset formula — and is not the absolute upper limit, which is closer to T<sub>g</sub> or HDT. Use this column to screen candidates, not to calculate service life: UL thermal aging (RTI) is performed on unloaded specimens and yields property-, grade-, and thickness-specific indices, and HDT is a short-ramp deflection test, not long-term creep life — so an actual service-life or allowable decision requires the specific product's aging and creep data at the real stress, time, orientation, and environment (§22.4, §31.6). Use HDT for short-duration thermal events. **Measured cross-check (Table A.4).** The MyTechFun deformation-temperature column is a constant-load oven onset test, not ISO 75, so it cannot re-base any cell in this column in either direction — but its ranking and the *direction* of its gaps are informative, and read that way it splits this table in two. Each n below is Table A.4's row count for that row rather than a count of distinct products — color repeats of one product are separate rows, so PLA's 44 rows are 37 products and PETG's 32 are 27; not every row carries a deformation reading, and the whole set is one tester on one evolving rig (D.1). For the unfilled amorphous families — and as-printed PLA, which the FDM cooling profile leaves nearly amorphous (§6.1) — the measured onset lands at or just under the low edge of the 0.45 MPa cell: PLA 53 °C (48–70, n = 44) against 55–60; PETG 65 °C (61–74, n = 32) against 70–75; ABS 91 °C (70–145, n = 16) and ASA 91 °C (79–94, n = 11) against 90–98; PC blends 105 °C (91–170, n = 14) against 105–120. That is what a low-load onset test should do for a polymer whose stiffness falls away across a narrow range at T<sub>g</sub>, and it means this column survives as a first service screen for those families. For the semi-crystalline and fiber-filled families it runs above the cell, sometimes far above — PC-CF 164 °C (110–206, n = 6) against 114–140; PP-CF 166 °C against 115–160 and PP-GF 150 °C against 115–140 (both Prusament, n = 1 each, and Table A.4 merges the pair at a 158 °C median that falls back inside the PP-CF cell); PVDF 165 °C (n = 1) against 115–150; PEKK-CF 215 °C (n = 1) against the 160 °C amorphous-PEKK cell, the only PEKK row A.1 carries — because the applied stress is low and a crystalline or reinforced matrix keeps carrying it well past T<sub>g</sub>. Read that as evidence those cells are conservative for short thermal excursions, not as license to raise them: the continuous-service column, which is creep-governed rather than onset-governed, remains the governing screen — with the service-life decision itself resting on product-specific data per this caption's head note. Unfilled PA is the one row that cannot be pointed at any single cell — the dataset does not separate PA6, PA12 and the copolyamides, and its three measured products (165, 168 and 182 °C, one of them a copolyamide) straddle A.1's PA rows: 165 and 168 °C sit inside the 150–170 PA6 band, 182 °C is above it and inside the PA66 row's 180–200, and all three sit above the 140–150 PA12 and PA11 bands. Two further rows are consistent with their cells without saying much: PPA-CF's 221 °C (n = 8) falls inside the 190–230 °C 0.45 MPa band — agreement, but weak agreement, since an onset figure reads high for a filled matrix by construction — and PPS-CF's ≥230 °C is a right-censored reading against an open-ended 200+ cell, a comparison that could not have failed in either direction. The one genuine near-coincidence is PEI, where a single 2025 video read 3DXTech's unfilled 9085 at 182 °C against the 180 °C of the 9085-CF row here and its unfilled 1010 at 215 °C against 210 °C — one product per grade, and unfilled specimens against filled cells, so read it as a coincidence worth noting rather than a validation. (a) PETG is an amorphous copolyester with no true crystalline melting point; it is processed across a melt/processing range of roughly 230–250 °C rather than at a defined T<sub>m</sub>. (b) The PEKK row is the amorphous grade (PEKK-A); semi-crystalline PEKK runs a higher continuous-service envelope of roughly 220–240 °C, as noted in §19.4. (c) The PPA rows give printable filament-grade values: commercial PPA filaments are printability-modified semi-aromatic copolymers with a melting point near 230–260 °C, well below the 290–320 °C of neat high-temperature PA6T/PA9T resins. PPA-CF HDT is strongly load- and anneal-dependent — roughly 120 °C at 1.80 MPa rising to ~190–230 °C at 0.45 MPa for annealed and process-tuned grades (vendor figures up to ~240 °C depending on test method; see Table 14.5) — so the filament datasheet should be read with the test basis in mind. The continuous-service figures reflect RTI-class data adjusted for grade: the low-crystallinity printability-modified unfilled grades are creep-limited near their ~80 °C T<sub>g</sub>, while CF grades retain stiffness well above it; the 180–230 °C figures sometimes quoted for PPA-CF are short-term or annealed HDT values, not continuous service. (d) Support and niche polymers are listed for completeness: figures appear only where Chapters 20–21 document them, and n/p cells are deliberately left unpopulated rather than estimated — these materials are selected for function (solubility, post-formability, smoothability, compostability), not thermal envelope. Their process parameters are in Table A.3 and bed-adhesion guidance in Table 24.1. (e) The HDPE and PVDF cells were re-based against named-grade TDS data in July 2026: typical HDPE injection grades read ~60–85 °C at 0.45 MPa (a representative grade: 77 °C), and Kynar-class PVDF spans ~115–150 °C (Kynar 740 homopolymer: 135 °C at 0.46 MPa vs 105 °C at 1.8 MPa; flexible copolymer grades sit at the low end) — the values previously in these cells sat at or near the 1.80 MPa basis. (f) The reinforced-PET row is deliberately sparse: Chapter 9 reports these grades qualitatively (Table 9.1) because fiber loading, fiber length, and base-resin grade vary enough between vendors that a filament-level number is not portable. T<sub>g</sub>/T<sub>m</sub> are the PET backbone's (§9.1); HDT and continuous service depend on the crystallinity the print develops and sit well above PETG when printed hot with low cooling — use the specific spool's TDS. (g) Chapter 11 deliberately assigns filled PP no single continuous-service figure: fiber loading preserves short-term stiffness at the high HDT test temperatures, but creep governs above 70 °C and structural use above ~90 °C is not recommended (Tables 11.2, 11.4) — treat ~80–90 °C as a grade-dependent envelope, not an allowable. (h) The 60 °C PETG figure is the family's optimistic edge rather than a margin. In the MyTechFun measured set behind Table A.4, unfilled PETG's constant-load deformation onset runs 61–71 °C with a median of 64.5 °C across the 28 of 31 genuine PETG rows carrying a reading, and 26 of those 28 sit below 70 °C; the three lowest — Extrudr PETG, Bambu Lab PETG Basic and 3D-Fuel PETG — begin to deflect at 61 °C. (Table A.4's PETG row reads 65 °C over 61–74 across 32 rows because the dataset files Extrudr's PCTG under PETG, and that product alone sets the 74 °C top of the range.) That test is not ISO 75 and its load is not the reader's service load, so it bounds the margin qualitatively rather than setting an allowable, and color alone moved one product's onset across 63–66 °C in a single session, so read the low tail as a few degrees of scatter rather than a threshold. The cell is left at 60 °C: treat it as an unloaded or lightly loaded figure and derate for sustained load rather than designing to it (§7.5; D.1). (i) The PC-CF cell is a conventional-blend band, not a category envelope. The independent printed-specimen cross-check in Table A.4 — MyTechFun's constant-load deformation-onset test, used with the author's permission — records six CF-filled PC products spanning 110–206 °C with a 164 °C median, and only one of the six lands inside this cell's 114–140 window; the high end is a long-carbon-fiber HT blend (AddNorth PC Blend HT LCF, 206 °C) and the low end a plain PC-CF at 110 °C. Those onset figures are not ISO 75 HDT and read high for fiber-reinforced matrices by construction, so they do not re-base this cell and must not be substituted for it. What they establish is the width the label hides: "PC-CF" spans straight PC+CF, PC/ABS-adjacent compounds and HT long-fiber grades, across six vendors and several test generations. Read 114–140 as the band for a conventional PC+CF blend, and take the working number from the specific blend's TDS. (j) The annealed-PLA HDT cell is corroborated by independent measurement rather than resting on vendor data alone. The MyTechFun printed-specimen set behind Table A.4 groups five heat-modified or annealed PLA rows against 44 standard-PLA rows (28 of them carrying a deformation-temperature measurement), and the step between them — a 125 °C median onset (108–161 °C, n = 5) against 53 °C (48–70 °C) — reproduces the direction and order of magnitude of the ~60–65 °C jump this row shows over the PLA row above it. Read that as corroboration of the step, not of the number: the onset test is not ISO 75 (A.4), and crystallized PLA is semi-crystalline, so a low-load onset test sits above its HDT by construction. The five products also mix true annealed commodity PLA with nucleated HT-PLA formulations and two glass-filled grades, which are different material states, and the glass grades bracket the measured range rather than setting its top — Filaticum Glass PLA is its lowest value at 108 °C, and an unmodified PLA-GF in the same set measures 65 °C, so fiber loading alone does not lift the onset into this band — Table A.4's PLA-CF row shows the modest step fiber does buy, a 61 °C median (50–65 °C, n = 6) against standard PLA's 53 °C. One product per grade throughout. The ~120 °C cell stays as published (§6.6). (k) The TPU 95A HDT cell is a 0.45 MPa figure and should not be read against MyTechFun's oven deformation test, whose applied stress is lower still and is not published: on that dataset's separate flexible-filament sheet — a different rig from the Table A.4 working set, which carries no TPU row — seven nominally 95A TPUs recorded deflection onset at 70–104 °C and its single 90A grade at 58 °C, at n = 1 per product and one profile per row (four printer models, 220–240 °C nozzle). Those figures neither confirm nor contradict the 50–70 °C band; per D.1 they are read for ranking and direction only, never as HDT numbers. The continuous-service column stays the governing screen (per this caption's head note) — and the 34 °C spread at one nominal Shore reading is the more useful lesson: the hardness label on the spool does not fix heat behavior. §16.4 gives the family envelope, within which individual filaments vary; verify per spool.</em></sub>

**A.2 Mechanical envelope (XY-direction, dry as-printed)**

| **Polymer** | **Density (g/cm<sup>3</sup>)** | **Tensile (MPa)** | **Modulus (GPa) (i)** | **Elongation (%)** | **Notched Izod (kJ/m<sup>2</sup>) (h)** |
| --- | --- | --- | --- | --- | --- |
| **PLA** | 1.24 | 50–70 | 3–4 | 3–8 | 2–4 |
| **PETG** | 1.23–1.27 | 40–50 | 1.9–2.1 | 8–25 | 4–8 (g) |
| **PCTG** | 1.18–1.23 | 44–58 | 1.5–1.6 | TDS up to ~220 (b) | ~8–24 (mixed basis — see b) |
| **PET-CF / PET-GF** | ~1.35–1.55 | n/p (c) | n/p (c) | n/p (c) | n/p (c) |
| **ABS** | 1.0–1.1 | 30–45 | ~2 | 10–40 | 15–25 |
| **ASA** | 1.05–1.1 | 30–45 | ~2 | 10–35 | 15–25 |
| **HIPS** | 1.03–1.05 | ~34 | ~1.9 | — (d) | — (d) |
| **PP unfilled** | 0.90–0.91 | 10–25 | 0.25–1.4 | 100–800+ | 5–15 (f) |
| **PP-GF (15–30%)** | 1.05–1.15 | 30–50 | 2.0–3.0 | 3–10 | 7–15 (f) |
| **PP-CF (15–30%)** | 0.91–1.00 | 25–45 | 2.0–4.0 (to ~6.5, FL900PP-CF) | 3–6 | 7–15 (f) |
| **PA6 dry** | 1.13 | 70–85 | 2.0–3.0 | 30 / 5 (Z) | 5–8 |
| **PA12** | 1.01 | 45–55 | 1.1–1.5 | 30–80 | 4–6 |
| **PA6-CF (15–25%)** | 1.15–1.23 (≈1.20 at 20% CF) | 90–130 | 5–9 | 3–6 | 8–12 |
| **PPA-CF (15–20%)** | ~1.20 | 95–170 | 6–10 | 2–5 | 6–10 |
| **PC blend** | ~1.20 | 40–65 | ~2.0–2.5 | 6–80 | 50–80 (e) |
| **PC-CF (10–15%)** | ~1.25 | 64–76 | ~5 | ~3 | 15–30 (j) |
| **PPS-CF (10–20%)** | ~1.30 | 90–110 | 5–12 | ~2 | ~5 (k) |
| **PEEK unfilled** | 1.30 | 90–100 | 3.5–4.0 | 30–50 | 5–7 |
| **PEEK-CF (15–30%)** | 1.35 | 130–170 | 12–15 | ~2 | 5–8 |
| **PMMA** | 1.18–1.20 | 60–75 | 3.0–3.5 | 2–5 | ~2 |
| **POM** | 1.4 | 65–75 | 2.5–3.0 | 10–30 | 6–8 |
| **PVDF** | 1.75–1.80 | 35–50 | 1.5–2.5 | 50–200 | 10–15 |
| **TPU 95A** | 1.20–1.25 | 30–45 | ~0.05 | 400–600 | — |
| **PEBA 40D** | 1.01 | 35–55 | ~0.08 | 400–700 | — |

<sub><em>Table A.2 — Mechanical envelope across the polymer families. The heading states the specimen condition, not the source: cells are XY-direction, dry and unannealed except where a Z figure is given alongside (PA6), and their provenance is the datasheet basis set out at the head of this appendix, with the departures footnoted — the PC-blend impact cell on neat-resin basis (e), the three PP impact cells on ISO 179 Charpy rather than this column's ISO 180 Izod (f), and the PCTG impact range spanning vendor TDS at its low end and independently measured flat-printed specimens at its high end (b). Reinforced grades (CF, GF) carry the highest stiffness numbers but the lowest elongation and notched impact — the brittle/stiff trade is structural. Elastomer modulus values are reported low because the polymer flexes under test load; tensile strength remains useful as a relative metric even though elongation dominates elastomer applications. The notched-Izod and modulus column headers each carry a measured cross-check — notes (h) and (i). (b) PCTG elongation and notched-impact figures vary widely with resin grade, test method (ISO 180 Izod vs ISO 179 Charpy), specimen basis, and print orientation, and the ~8–24 kJ/m<sup>2</sup> cell is a mixed-basis envelope rather than a printed band: it folds vendor TDS values of differing method and notch state together with independently measured flat-printed specimens. Split by basis, the flagship's current TDS reports printed ISO 180/A values of 7.5 kJ/m<sup>2</sup> XY and 4.7 ZX (D.6), and the independent printed-specimen median is 5.5 (Table A.4; four products, two of them fiber-filled) — both well under the cell's top. Carry the method, notch state, and orientation with any figure quoted from this cell, and treat nothing in it as a single allowable. (c) The reinforced-PET cells follow Chapter 9's deliberate practice of reporting these grades qualitatively (Table 9.1, Table A.1 note f): direction-of-effect guidance — much stiffer than PETG, brittle failure mode, but printed-bar pendulum energy at or above unfilled PETG (Table A.4) — is in Table 9.1, and filament-level numbers belong to the specific spool's TDS. (d) Chapter 10 documents HIPS's elongation and notched impact qualitatively (lower than ABS; moderate), and no verified filament-form figures are carried in this volume, so the cells are left unpopulated rather than estimated. (e) The PC-blend notched-Izod range is a neat-resin, ductile-failure figure (§15 intro) retained on resin basis because printed-specimen Izod is not consistently published for this category — layer-bonded parts lose 50–70% of resin notched Izod (§1.4), so treat the cell as an upper bound in the same way as the PCTG row's note (b). A uniform derating nevertheless understates what printed PC does. Across the sixteen unfilled PC and PC-blend rows in the MyTechFun set — A.4's fourteen-row PC bucket plus the two PC/ABS grades that dataset files under ABS, and fourteen distinct products, since three of the rows are colors of one Bambu Lab PC — seven sit above the ~40 kJ/m<sup>2</sup> non-break threshold and are hinged specimens, to be read as "did not break" rather than as numbers (D.1), while the other nine broke at a median of 2.3 kJ/m<sup>2</sup> (1.7–9.6), all four Bambu Lab entries among them at 1.7–3.8, and nothing measured in between. Three products on each side of that gap are nominally straight PC, so the split is not simply blend-versus-neat, though the set does mix straight PC with PC/ABS, PC/PTFE, PC/PETG and PC/PMMA, and print settings and dryness vary row to row. The printed population is therefore bimodal rather than a scaled-down copy of the resin figure; this cell describes the non-breaking half, and which half a given spool falls into is settled at product level — brand variance (Table 15.8) and §15.13's instruction to compare the selected grade's printed notched impact on the same test basis — not by a scaling factor applied here. The dataset's pendulum is in any case comparable in kind but not in notch state to this column (Table A.4). (f) The PP-family impact figures are Charpy-basis values carried over from Table 11.2's notched-impact row; Charpy (ISO 179) and Izod (ISO 180) are not interchangeable — the distinction note (b) draws for PCTG — so read these cells on their Charpy basis rather than as Izod numbers. (g) The measured cross-check does not reach the top of the PETG cell. Across the 46 PETG-family rows in the MyTechFun printed-specimen set the digital-pendulum value runs 2.1–5.8 kJ/m<sup>2</sup> — unfilled median 3.7 (n = 32), PETG-CF 4.0 (n = 11), PETG-GF 3.8 (n = 3), all in Table A.4 — and not one product reaches 6, so the upper half of this band is unreached on a printed part. The shortfall is not a rig offset: the same tester reads PLA *above* its own 2–4 cell (median 6.1, n = 44). Notch state on the tester's specimen is not published and may differ from this column's ISO 180 basis, so the cell is marked rather than moved and the figures here stay TDS-basis; the single-product values behind it also carry the color and test-generation spreads recorded in D.1. Design a printed PETG part to the bottom of this band, and treat even that as optimistic. (h) The notched-Izod column has an independent measured counterpart — the MyTechFun printed-pendulum values in Table A.4 — and the two do not stand in one relation. Both are energy per unit area, but the measured medians run *above* these cells for PLA (6.1 kJ/m<sup>2</sup>, n = 44, against 2–4), for the dataset's PA-CF bucket (20.6, n = 13, against the PA6-CF cell's 8–12 — a coarser grouping that also carries PA11, PA12 and PAHT grades, so read it as directional), and marginally for ABS (26.0, n = 16, against 15–25, a bucket that also absorbs two PC/ABS blends); *within* them for ASA (21.8, n = 11) and for PPA-CF (6.7, range 5.2–10.3, n = 8, against 6–10 — eight products from six vendors, and the closest agreement in this table); and *below* them for PETG (3.7, n = 32, just under 4–8), PCTG (5.5, n = 4), PC-CF (7.7, n = 6) and PVDF (3.5, n = 1, against 10–15), with the PC row (3.9, n = 14) far below a cell that note (e) already marks as a neat-resin upper bound. The PP row is two spools — one CF at 7.4, one GF at 9.6 — and these cells are Charpy-basis per note (f), so that pairing is doubly indirect. A set that exceeds the datasheet band for one family and falls short of it for another is reporting a different specimen and notch state, not proving this column wrong: the measured figures qualify individual cells here, they are never substituted into them. Two reminders travel with any citation from that set — a value above ~40 kJ/m<sup>2</sup> is a specimen that hinged rather than broke and is not a measured energy, and n is usually one product and often one specimen (D.1). (i) Measured modulus. Table A.4's flexural-modulus column is a 30-second secant value that includes creep and reads low against a TDS modulus by construction, so it cannot qualify a cell here. A different column of the same MyTechFun dataset can: 23 rows of the 242-row working set — 22 distinct products — carry the newer full three-point test on ISO 178 geometry — a 10 × 4 mm bar on a 64 mm span, recoverable exactly from the published numbers (D.1) — and report a true flexural modulus. That is a flexural figure and this column is predominantly a tensile one; for these polymers the two run close but are not the same property, so the comparison is directional. On that basis the unfilled points sit inside the published band for PCTG (1.58 GPa, 3D-Fuel Pro PCTG, against 1.5–1.6) and ABS (2.12 and 2.16 GPa, LDO ABS and Spectrum ABS Medical, against ~2), and at or under it everywhere else: PLA 2.40 and 2.42 GPa on two Polymaker PLA Pro specimens from one video against 3–4; ASA 1.60 GPa (LDO) against ~2; the PC blends 2.00 GPa (Inslogic PC, at the floor) and 1.87 GPa (Inslogic PC-ABS, below it) against 2.0–2.5; and PA6-CF 3.46 GPa (one Fillamentum spool) against 5–9. Every point is n = 1 per product except the PLA pair, which is two colors of one product (Polymaker PLA Pro, grey and black) tested in a single video — a same-session comparison in which color is itself a variable (D.1), not a repeat of one specimen. Twenty-three rows across seven polymer bases is not a representative sample of any family — these are indicative of the products tested, not family values, and no cell is changed on their account. The PA6-CF result is as likely a loading question as a printing one: §1.4's own rule reads a printed modulus below 4 GPa as under 15% CF, beneath this row's 15–25% bracket. What the subset does support is the direction §1.4 sets out for strength and impact — published envelopes describe molded or optimally printed specimens, and printed parts sit at or below them — so a designer sizing a printed part on the top of one of these bands is working without margin. (j) The PC-CF cell reads high against measured printed parts. The six PC-CF products in the MyTechFun cross-check (Table A.4, n = 6) run 5.4–18.7 kJ/m<sup>2</sup> with a 7.7 median, so only the best of the six reaches the bottom of this cell and the median sits at roughly half its floor — a departure worth noting because, unlike the PC-blend row, this cell is not on the resin basis note (e) describes. None of the six hinged rather than broke, where part of the unfilled PC population in the same dataset did, which is consistent with fiber-loaded PC not carrying over the base blend's ductile-failure impact energy — though at n = 6 that is a direction, not a demonstrated family behavior. The cell is marked rather than re-based: the measured set spans six vendors and three years of testing, its printed specimens' notch state is not the ISO 180 basis of this column (Table A.4 caption), and fiber loading in those products is mostly undisclosed, so the row's "10–15%" label may not describe all six. Treat the cell as an upper bound in the same way as note (e). (k) The PPS-CF impact cell stays on its TDS basis, but printed specimens read higher. Table A.4's PPS-CF row — the MyTechFun database, 2026-07-16 edition, used by permission (D.1) — reads a 9.2 kJ/m<sup>2</sup> median over a 4.4–10.7 range at n = 3, roughly twice this cell, against the unfilled PPS row's 4.1 median (3.4–4.1 once the hinged specimen at the top of its range is set aside); a 20% GF grade in the same source that Table A.4's rows do not cover measures with the top of that range rather than the bottom. Two of the three CF products therefore sit at about twice the figure here. The cell is marked rather than widened, on the rule the rest of this caption follows: printed Izod is comparable in kind but not in notch state to this column's ISO 180 basis, the three products are one per vendor and all tested in 2025, and their 2.4× spread is wider than the gap being described — so read the measured figures as evidence that this cell is conservative for the reinforced grades, not as a band to design to. The support and niche polymers (PVA, BVOH, PVB, PHA, PCL) are omitted from this table deliberately: vendors do not publish printed-specimen mechanical data for them, and their selection axes are functional rather than mechanical — see Chapters 20–21.</em></sub>

**A.3 Process envelope**

| **Polymer** | **Nozzle (°C)** | **Bed (°C)** | **Chamber** | **Drying** | **Tier** |
| --- | --- | --- | --- | --- | --- |
| **PLA** | 200–220 | 50–60 | none | 45–55 °C, 4–6 h (optional) | 1 |
| **PETG** | 230–250 | 80–90 | optional | 60–70 °C, 4–6 h | 1 |
| **PCTG** | 250–280 | 70–90 | optional | 60–70 °C, 4–8 h | 2 (e) |
| **PET-CF / PET-GF** | 260–300 (brand-dependent; the B.3 worked profile runs 290) | 70–100 | optional; passive helps (B.3 profile: 55–60) | mandatory, per TDS — fiber accelerates uptake (§9.3) | 2 |
| **ABS / ASA** | 240–270 | 90–110 (ASA brand-dependent to 75 — Table 10.3) | enclosed | 60–70 °C, 4–6 h | 2 |
| **HIPS** | 230–250 | 100–110 | enclosed | 60–70 °C, 4–6 h | 1–2 (g) |
| **PP family** | 200–280 | 20–105 | optional | unfilled: not required; GF/CF: follow TDS (some specify none; some 60–80 °C, 4–6 h) | 1 (unfilled) / 2 (GF, CF) |
| **PE / HDPE** | 210–230 (Braskem); 260–290 (Spectrum Low-Warp) | 80–100 (Spectrum) | optional; recommended for larger prints (Spectrum) | not required (Spectrum) | 2 |
| **PA12 / 612 / 11** | 245–275 | 60–90 | open OK; passive beneficial | 70–80 °C, 8–12 h | 2 |
| **PA6** | 260–280 | 90–110 | passive 40–50 | 80–90 °C, 10–16 h | 2 |
| **PA66** | 280–300 | 90–110 | passive 40–50 | 80–90 °C, 10–16 h | 2 |
| **PA-CF / GF** | 265–295 | 90–110 | passive 40–50 | 90–110 °C, 8–10 h | 2 |
| **PPA (unfilled)** | 275–310 | 70–110 | passive 40–60 | 80–140 °C, 4–12 h (d) | 3 |
| **PPA-CF / GF** | 280–320 | 90–120 | active 55–65 | 80–140 °C, 4–12 h (d) | 3 |
| **PC blend** | 260–290 | 100–115 | passive 40–50 | 80–100 °C, 6–8 h | 2 |
| **PC-CF / GF** | 275–330 (Ultrafuse PC GF30: 280–330) | 100–115 | passive 40–50 | 90–110 °C, 8–10 h | 3 |
| **ESD-PC** | 270–300 | 110–120 | passive 45–60 | 80–100 °C, 6–8 h | 2 |
| **FR-PC** | 240–280 | 90–110 | passive 40–50 | 60–80 °C, 4–16 h | 2 |
| **PPS-CF** | 320–350 | 80–120 | product-dependent: none (Polymaker, Flashforge) to 60–90 (Bambu) | per TDS: Bambu 100–140 °C, 8–12 h; Flashforge 120 °C, ≥8 h | 3 |
| **PEI-CF** | 350–390 | 140–155 | active 85+ (65 marginal) | 130–150 °C, 4–6 h | 3–4* |
| **PEEK / PEKK** | 380–440 | 140–155 | active 85+ | 120–130 °C, >=4 h | 4 |
| **PMMA** | product-specific: Push Plastic 230–250; other vendors to ~270 | 100–120 | per vendor — enclosure helps crack-prone geometry; Push Plastic states no chamber requirement (§17.1) | 90 °C, 4–6 h | 2 |
| **POM** | 210–230 | 100–115 | optional + ventilation | 80 °C, 4–6 h | 2 |
| **PVDF** | 235–265 (FluorX 245–265) | 90–110 | optional | 80 °C, 4–6 h | 2 |
| **TPU / TPE** | 220–260 | 40–70 | optional | 50–65 °C, 4–6 h | 1 (f) |
| **TPEE** | 230–250 | 50–70 | optional | 65–75 °C, 6–8 h | 1 |
| **PEBA** | 225–250 | 50–90 | optional | per grade TDS — Arkema spans ~55–80 °C by hardness; 70–80 °C, 6–8 h stiff-grade default (§16.7) | 1 |
| **PVA / BVOH** | per product: legacy PVA 195–220; Bambu PVA 220–250; PolyDissolve S1 215–225; BVOH 200–225 | 50–65 | none | per TDS — prominent products 80 °C, 12 h (Bambu PVA, PolyDissolve S1); legacy grades 45–60 °C, 8–12 h (§20.1) | 1 |
| **PVB** | 215±10 | 70–80 | none | 45 °C, 8 h | 1 |
| **PHA / PLA-PHA** | 200–220 (blends print PLA-like; pure PHA per vendor) | 20 (cold-bed)–60 | none | per vendor TDS | 1 |
| **PCL** | 100–170 by grade (3D-pen grades 80–100; Facilan Ortho 130–170) | 20–30 | none | rarely needed; keep well below T<sub>m</sub> ~60 °C | 1 |

<sub><em>Table A.3 — Process envelope and hardware tier across the polymer families. The tier column maps to the §4 hardware definitions: Tier 1 baseline desktop, Tier 2 engineering desktop, Tier 3 active-chamber engineering, Tier 4 ultra-high-temperature industrial (beyond prosumer scope). Filament selection outside the hardware's tier capability produces unreliable results. *PEI-CF straddles the Tier 3/Tier 4 boundary: it has been run marginally in 65 °C Tier 3 active chambers, but its 140–155 °C bed and 350–390 °C nozzle exceed the Tier 3 envelope defined in §4 (bed <=120 °C) and require Tier 4 thermal hardware. Treat it as boundary hardware, not standard Tier 3. (d) PPA drying guidance varies by brand: the upper end (~140 °C, 8–12 h) suits the higher-melting engineering PPAs such as Bambu PPA-CF, while the printability-modified grades such as Siraya Fibreheart PPA specify a milder 80–100 °C for 4–6 h and treat drying as needed only when moisture symptoms appear. Follow the spool's own datasheet rather than a single family schedule. (e) Mainstream PCTG grades specify 250–270 °C (Spectrum, Fiberlogy); 3D-Fuel's documents span 250–280 °C with 255–270 °C the recommended band (D.6) — above the Tier 1 nozzle ceiling, so Tier 2 hotend capability is required, though no enclosure. (f) The TPU/TPE window spans hardness grades: soft through 95A grades stay within the Tier 1 nozzle ceiling, while the 64D+ hard grades run up to 260 °C (Appendix B.2) and need Tier 2 hotend capability; the TPEE and PEBA windows top out at 250 °C and sit within Tier 1, PEBA's more demanding drying notwithstanding. (g) HIPS spans the tier boundary: Table 4.1 lists it as Tier-1-accessible for smaller parts (bed ≤100 °C), while the enclosed 100–110 °C practice of Table 10.3 is Tier 2 discipline for warp-prone parts — the enclosure, not the nozzle, is the binding constraint.</em></sub>

**A.4 Measured printed-part cross-check**

Tables A.1 and A.2 are datasheet envelopes: molded or optimally printed specimens, published by the party selling the material. This table is the counterweight — the same families measured on printed parts by one independent tester on one evolving rig, with print settings and specimen generation varying row to row (Appendix D.1). Its purpose is not to replace the TDS columns but to show where printed reality departs from them, and by how much. Read it against A.1's HDT column and A.2's notched-Izod column, never as a substitute for either: the deformation-temperature test is not ISO 75, the flexural modulus is a 30-second secant value, and the whole set is one tester's rig. What it is uniquely good for is the **Z:XY** column — a ratio of paired specimens of the same product that cancels the force units and much of the rig out of a between-product comparison, though not specimen geometry or protocol themselves (D.1).

| **Polymer (as the dataset groups it)** | **Rows** | **Z:XY** | **Deformation temperature (°C)** | **Printed Izod (kJ/m<sup>2</sup>)** | **Flexural modulus, 30 s (MPa)** |
| --- | --- | --- | --- | --- | --- |
| **PLA (standard grades)** | 44 | 0.55 (0.12–0.89) | 53 (48–70) | 6.1 (1.7–56.8) ‡ | 2065 (1460–2851) |
| **PLA-CF** | 6 | 0.44 (0.29–0.61) | 61 (50–65) | 5.1 (4.1–13.0) | 2529 (1761–3992) |
| **PLA (heat-modified or annealed)** | 5 | 0.36 (0.30–0.41) | 125 (108–161) | 19.4 (6.1–49.3) ‡ | 2603 (730–2994) |
| **PETG** | 32 | 0.49 (0.18–0.74) | 65 (61–74) | 3.7 (2.1–5.7) | 1516 (1198–2065) |
| **PETG-CF** | 11 | 0.45 (0.27–0.80) | 75 (65–88) | 4.0 (2.2–5.8) | 1996 (1871–3326) |
| **PETG-GF** | 3 | 0.62 (0.50–0.64) | 72 (66–72) | 3.8 (3.5–4.1) | 2395 (2303–2603) |
| **PCTG** | 4 | 0.40 (0.28–0.53) | 94 (65–94) | 5.5 (5.0–6.3) | 2218 (1222–3522) |
| **PET-CF** | 4 | 0.48 (0.42–0.61) | 128 (119–212) | 6.2 (4.7–9.8) | 4010 (3151–4990) |
| **PET-GF** | 7 | 0.35 (0.32–0.69) | 97 (97–103) | 5.3 (4.7–5.8) | 2603 (2395–3326) |
| **ABS** | 16 | 0.45 (0.23–0.72) | 91 (70–145) | 26.0 (9.0–165.4) ‡ | 1443 (1130–1761) |
| **ABS-CF** | 5 | 0.41 (0.37–0.63) | 99 (93–108) | 5.5 (4.1–8.0) | 2603 (1663–3992) |
| **ABS-GF** | 8 | 0.48 (0.41–0.55) | 97 (91–104) | 6.9 (6.1–8.2) | 2349 (1932–3151) |
| **ASA** | 11 | 0.51 (0.24–0.65) | 91 (79–94) | 21.8 (11.8–74.2) ‡ | 1535 (1361–1711) |
| **ASA-CF** | 9 | 0.45 (0.23–0.48) | 110 (91–110) | 5.8 (5.2–7.0) | 2722 (2218–2994) |
| **PP-CF / PP-GF** | 2 | 0.29 (0.24–0.34) | 158 (150–166) | 8.5 (7.4–9.6) | 2606 (2218–2994) |
| **PA (unfilled)** | 4 | 0.78 (0.59–1.05) | 168 (165–182) | 20.9 (7.8–83.2) ‡ | 1050 (425–1222) |
| **PA-CF** | 13 | 0.35 (0.16–0.57) | 200 (150–230) † | 20.6 (3.2–56.4) ‡ | 2936 (1089–4606) |
| **PA-GF** | 2 | 0.34 (0.15–0.52) | 200 | 14.9 (9.6–20.2) | 2141 (2065–2218) |
| **PPA (unfilled)** | 1 | 0.24 | 87 | 3.5 | 2218 |
| **PPA-CF** | 8 | 0.38 (0.22–0.41) | 221 (210–225) | 6.7 (5.2–10.3) | 6320 (4606–7484) |
| **PC / PC blends** | 14 | 0.51 (0.15–0.80) | 105 (91–170) | 3.9 (1.7–145.7) ‡ | 1577 (1089–1996) |
| **PC-CF** | 6 | 0.35 (0.14–0.72) | 164 (110–206) | 7.7 (5.4–18.7) | 3258 (1932–7484) |
| **PPS** | 3 | 0.29 (0.13–0.42) | 210 (180–215) | 4.1 (3.4–57.6) ‡ | 1932 (982–2065) |
| **PPS-CF** | 3 | 0.30 (0.22–0.44) | 230 † | 9.2 (4.4–10.7) | 5988 (3326–6653) |
| **PSU** | 1 | 0.44 | 186 | 3.0 | 1576 |
| **PPSU** | 1 | 0.53 | 215 | 22.2 | 1152 |
| **PEI** | 2 | 0.27 (0.19–0.35) | 198 (182–215) | 5.2 (2.7–7.6) | 1728 (1460–1996) |
| **PEKK-CF** | 1 | 0.35 | 215 | 2.9 | 3522 |
| **PVDF** | 1 | 0.79 | 165 | 3.5 | 1032 |
| **PBT-GF** | 1 | 0.57 | 156 | 4.9 | 1109 |
| **COC-CF / COC-GF** | 2 | 0.49 (0.48–0.50) | 79 (77–81) | 5.4 (5.0–5.8) | 2623 (2395–2851) |

<sub><em>Table A.4 — Independent measured cross-check on printed specimens, from the MyTechFun comparative filament test database (2026-07-16 edition), used with the author's permission and subject to every caveat in D.1. Cells give the median with the observed range in parentheses; a single figure means every row in the group measured alike, or the group is one row. **The count column is dataset rows, not distinct products, and not the n behind any one cell.** The 242-row working set covers 220 distinct brand-and-product names: eight products contribute the 22 extra rows, mostly color studies run in a single session (Polymaker PET-GF15 ×6, ASA-CF08 ×5 and PETG ×5, Bambu Lab PLA Basic ×4). The 31 family rows tabulated here sum to 230 of the 242 — the remaining 12 rows sit in small groups this table does not carry, among them the PPS-GF20 row of §18.1, the PETG-ESD row of §7.6, and at least one PLA-GF row (§6.2 — the other two PLA-GF grades sit inside this table's heat-modified PLA row, per §29.5 and A.1 note j); those are cited inline where used rather than given family rows. Within a row, each cell is computed over however many of those rows carry that particular measurement, which is often fewer than the count shown — the PLA standard-grades row is 44 rows but 41 Z:XY readings and 28 deformation temperatures. Treat the count as the size of the sample the row was drawn from, and read any tight family spread against the color-variation floor in D.1 before calling it a ranking. Groupings follow the dataset's own Base column, which is coarser than Appendix A's and occasionally at odds with the product name: its "NYLON" bucket spans PA6, PA12 and copolyamides without distinguishing them, so the PA rows here cannot be mapped onto A.1's per-subtype rows, and two Extrudr products sold as PCTG are filed under PETG and PETG-CF — the unfilled one alone sets the 74 °C top of the PETG deformation range — so the PCTG row covers only the four products the dataset itself files as PCTG. **Z:XY** is peak layer-adhesion force on a vertically printed specimen divided by peak tensile force on a horizontal one — paired specimens of the same product under the source's minimum-section protocol: dimensionless, the dataset's most transferable figure, and the basis for the anisotropy bands in §1.4 and §3.1, though coupon geometry, actual section, grips, and protocol do not cancel out of it (D.1). **Deformation temperature** is a constant-load oven deflection-onset test, *not* ISO 75 — compare its ranking and the direction of its gaps against A.1's HDT column, never the numbers themselves. **Printed Izod** is the dataset's digital-pendulum value on a printed specimen and is comparable in kind, though not in notch state, to A.2's notched-Izod column; the direction of the gap is family-dependent, which is the point: printed medians run far below A.2's cell for PC-CF (7.7 against 15–30) and for the PC-blend row (3.9 against 50–80, though that row is bimodal — five of its fourteen rows hinged rather than broke, so the median describes its brittle grades only), and below it for PCTG (5.5 against ~8–24, on four products of which two are fiber-filled); but they land at or above the cell for ABS (26.0 against 15–25, or 24.7 across the fourteen straight-ABS rows once the two PC/ABS blends in the dataset's ABS bucket are set aside), ASA (21.8, inside the same cell) and PLA (6.1 against 2–4). PETG's 3.7 sits only just under its 4–8 cell, with ten of its thirty-two rows inside it. A.2's notes (b) and (e) already flag the PCTG and PC-blend cells as resin-basis upper bounds. **Flexural modulus** is a 30-second secant value that includes creep and reads low against a TDS ISO 178 modulus by construction; six of its cells (Spectrum ASA-X CF/GF and ASA Kevlar, LDO ABS/ASA/ASA-CF) repeat three values across paired rows and are drag-fill artifacts of the spreadsheet rather than measurements — since which member of each pair is genuine cannot be determined, both are dropped, which is why the ABS, ASA and ASA-CF flexural cells here are computed over fewer rows than their count column shows. (†) Right-censored — the rig tops out near 230 °C, so those cells mean "≥230 °C". (‡) At least one specimen in the row hinged rather than broke, and the row maximum is one of them; read every value above roughly 40 kJ/m<sup>2</sup> as "did not break" rather than as a number. Several rows carry more than one such specimen: five of the PC row's fourteen, four of ABS's sixteen, three of ASA's eleven and three of standard PLA's forty-four, with one apiece in the heat-modified PLA, unfilled PA, PA-CF and PPS rows. Every one of them ranks above its own row's median, so the medians do not depend on the censored values. Rows drawn from one or two products are indicative of those products, not family values: the unfilled PPA row is a single Siraya spool, and the PVDF, PSU, PPSU, PEKK-CF and PBT-GF rows are one product each. Row counts inflated by color repeats deserve the same caution — the PET-GF row's seven rows are two products, ASA-CF's nine are five, and PETG-GF's three are two. The rig also evolved across the 2022–2026 window the dataset spans (D.1), so a row is not a single-protocol set — same-session comparisons inside a row are firmer than the row's own range. Force-based columns of the source (tensile, layer adhesion, shear, torque) are deliberately absent: they are kgf on an unpublished specimen section and cannot be expressed in stress units (D.1).</em></sub>

### Appendix B — Example calibrated filament profiles

Bench-measured calibration values for specific filaments, captured on a representative prosumer setup as worked examples of the §23 calibration workflow. These values are **measured**, not vendor-supplied; they should be treated as starting points for re-calibration on the reader's actual hardware rather than as universal values. Spool-to-spool drift of 5–10% on EM and PA is normal within the same brand and color. They are worked examples, not an independently reproducible test record: the underlying record — exact printer, extruder, and hotend identity, firmware and slicer versions, acceleration and flow state, per-row dates and spool lots, repeat counts, and raw observations — is not published, some rows predate consistent bed-surface logging, and a three-decimal EM states the arithmetic of one measurement pass rather than a documented precision. Pressure-advance values here are Klipper/`M572`-scale figures captured through the reference machine's firmware (§23.5), not Marlin Linear Advance K-values.

**B.1 Reference hardware setup** All values below were measured on a single enclosed CoreXY prosumer printer with a 0.4 mm hardened-tip nozzle (PCD-tipped for the CF-loaded and abrasive grades, hardened steel for the unfilled engineering polymers), in an active-chamber configuration capable of 45–65 °C ambient. Per-spool drying was performed to the §3.5 protocol before each calibration. The calibrations reported here used the Califlower Mk2 XY-shrinkage methodology and the 12-sample wall measurement EM method described in §23.4. Where a different nozzle size was used (0.6 mm high-flow), it is noted in the per-profile entry.

**B.2 Calibrated profiles (engineering polymers)**

| **Filament** | **Nozzle (°C)** | **Bed (°C)** | **Max vol. (mm<sup>3</sup>/s)** | **EM** | **PA** | **XY shrink (%)** |
| --- | --- | --- | --- | --- | --- | --- |
| **Prusament PC Blend** | 275 | 110 | ~10 | 1.045 | 0.025 | — |
| **Kexcelled K8 PC** | 270 | 105 | ~10 | 1.049 | 0.045 | — |
| **3D-Fuel Pro PCTG** | 265 | 85 | ~10 | 0.937 | 0.053 | 0.20 |
| **Spectrum PCTG Matte Black CF (0.4 mm)** | 245 | 85 | 11 | 0.960 | tuned | 0.20 |
| **Overture Easy Nylon (CoPA)** | 245 | 50 | 11 | 1.000 | 0.030 | 0.25 |
| **Polymaker Fiberon PA6-CF20** | 290 | 95 | ~9 | 0.898 | tuned | 0.20 |
| **iglidur I150-PF (tribological; base polymer undisclosed)** | 245 | 60 | 4 | 1.030 | geometry-dependent (not converged) | — |
| **Siraya Tech TPU 64D** | 260 | 45 | 5 | 0.970 | tuned | — |

<sub><em>Table B.2 — Bench-measured calibration profiles on a 0.4 mm PCD-tipped or hardened-steel nozzle. Bed surface varies by polymer family per §24; the values above assume the bed surface from that chapter's recommendation. Legend: “tuned” marks a value stored in the machine-side filament profile that is machine-specific and therefore not published as a portable number; “geometry-dependent (not converged)” means repeated calibration runs did not settle on a single value. The Spectrum PCTG CF nozzle value (245 °C) sits below the vendor's published 250–270 °C window and the Table A.3 family envelope — it is the author's bench-measured setting on the reference setup, retained as measured rather than adjusted to the datasheet. (Tables in this appendix are numbered by their host section — B.2, B.3 — so table and section numbers stay aligned.)</em></sub>

One profile is deliberately excluded from the table as incomplete: **Prusament ASA** (nozzle 260 °C, bed 105 °C, max volumetric ~9.5 mm<sup>3</sup>/s, EM 1.030) was still in calibration at compilation — pressure advance and XY shrinkage are pending, and the row will join Table B.2 when the values converge.

**B.3 Calibrated profiles (0.6 mm high-flow nozzle)**

| **Filament** | **Nozzle (°C)** | **Bed (°C)** | **Chamber (°C)** | **Max vol. (mm<sup>3</sup>/s)** | **EM** | **PA** |
| --- | --- | --- | --- | --- | --- | --- |
| **Overture ASA (0.6 mm HF)** | 265 | 95 | 45 | 14 | tuned | 0.025 |
| **Polymaker Fiberon PET-GF15 (0.6 mm HF)** | 290 | 80 | 55–60 | 13 | tuned | 0.030 |
| **Polymaker Fiberon PPS-CF10 (0.6 mm Diamondback)** | 350 | 120 | 55–65 | ~10 | tuned | tuned |

<sub><em>Table B.3 — 0.6 mm high-flow profiles where the larger nozzle was used instead of the 0.4 mm default. “Tuned” as in the Table B.2 legend. Overhang fan settings: 40% for PET-GF15 (reduces stringing on the longer-melt high-flow setup); 0% for ASA and PPS-CF (interlayer adhesion sensitive to cooling at this nozzle scale).</em></sub>

**B.4 Notes on workflow** Pressure advance is best stored per-filament rather than as a single machine-wide value, so the correct compensation travels with the material instead of requiring a manual reset between filaments. Most firmware implementations expose a way to do this: a per-filament start-G-code command (for example, `M900 K…` on Marlin, `M572 D0 S…` on RepRapFirmware and Prusa Buddy firmware, or the `SET_PRESSURE_ADVANCE` macro on Klipper), or a per-filament field in the slicer profile on printers that manage the value in firmware. The profiles above were captured with the value in the filament start G-code; the reader should use whichever mechanism their own firmware and slicer provide. Skew correction, where the frame is measured out of square, is applied either in firmware or as a G-code post-processing step and validated against a printed skew calibration model; the residual after correction on the reference setup was below 0.02°. Z-shrinkage compensation was intentionally skipped on most profiles where Z-axis dimensional precision was already within the engineering tolerance for the intended application; it is worth measuring only where tall parts must hold a tight Z dimension.

### Appendix C — Brand index

Alphabetical index of filament brands cited in this volume, with their primary product families and the chapter references where they appear. **Counting rule** (this index is regenerated by script against the full text): an entry lists every chapter from 6 through 32 where the brand or its products are named — including comparative and "notable absence" discussions, which are substantive coverage — plus Appendix B where the brand has a bench-measured calibration profile. Mentions inside Part I's foundational examples, the Appendix D source lists, and the Appendix E cross-reference table are not separately indexed, and non-filament products (build plates, adhesives) do not create entries. Budget-tier names appearing only in passing generic lists (Eryone, Iemai, Yousu — §11.5) do not receive rows.

| **Brand** | **Primary product families** | **Chapters** |
| --- | --- | --- |
| **3D-Fuel** | Pro PCTG (base resin undisclosed — §8.1), ReFuel PCTG, Standard PLA / Pro PLA | 6, 8, 27, Appendix B |
| **3D4Makers** | PCL, unfilled PEI (ULTEM 9085) | 18, 21 |
| **3DXTech** | CarbonX (CF-filled: PEEK+CF, PEKK-A+CF15, PEI 9085+CF, PA6-CF, PC-CF, PPS+CF, HTN+CF, PETG-CF, PP+CF); ThermaX (unfilled: PEEK, PEKK-A, PEI 9085, PSU, PPSU); 3DXLABS PEBA 90A; FluorX PVDF; 3DXSTAT ESD-Safe PC; FibreX PPA+GF15 | 7, 11, 13, 14, 15, 16, 17, 18, 19, 27, 29 |
| **American Filament** | PCTG, PETG (US food-contact focus) | 8 |
| **Atomic Filament** | PCTG PRO (incl. CF variant), PETG PRO | 8 |
| **AzureFilm** | PC-ABS, PETG, PLA, PLA Prime, ABS Prime, ASA Prime (European budget tier) | 6, 10, 15, 26 |
| **Bambu Lab** | PLA family (Basic, Matte, Silk, PLA-CF), PETG HF, PETG-CF, PC, PC FR, PPS-CF, PPA-CF, PAHT-CF, PA6-CF, PA6-GF, ASA, TPU 95A, TPU for AMS, Support W | 6, 7, 10, 13, 14, 15, 16, 18, 20, 26, 27, 30 |
| **BCN3D** | PAHT CF15, BVOH; primarily for BCN3D printer ecosystem | 14 |
| **Braskem** | FL900PP-CF (recycled CF), FL500PP-GF, FL100PP, FL105PP, FL300PE | 11, 12, 27, 29 |
| **colorFabb** | LW-PLA, PLA/PHA, allPHA, nGen copolyester | 6, 7, 16, 21 |
| **Creality** | Generic "Nylon" SKUs (CoPA / PA6 base), PLA and silk PLA, budget engineering filaments | 6, 13 |
| **Envalior (formerly DSM)** | Arnitel ID 2045 (TPEE / TPC) | 16 |
| **eSun** | PLA+, PLA-ST, PETG, ABS+, eASA, ePC, PVA, eTPU-95A, generic Nylon (CoPA) (budget tier) | 6, 7, 10, 13, 15, 16, 20, 27 |
| **Essentium** | PCTG (historically Tritan-associated — §8.1) — legacy: exited filament production in the Nexa3D restructuring; PCTG line taken over by 3D-Fuel | 8 |
| **Fiberlogy** | PCTG, Easy PET-G, ASA, Nylon PA12, PA12-GF, PP, R PP (recycled), BVOH | 7, 8, 10, 11, 13, 20, 27 |
| **Fillamentum** | Extrafill PLA, PP 2320, Porthcurno (with Fishy Filaments), Fishy PA6-CF, NonOilen PLA/PHA, Flexfill PEBA 90A | 6, 11, 13, 16, 17, 21, 24, 27 |
| **Fishy Filaments** | Porthcurno (100% ocean-recovered PA6, sold with Fillamentum), OrCA (adds 10% CF) | 27 |
| **Flashforge** | PPS-CF (LUVOCOM), PPA-CF, ASA, PEEK (limited) | 10, 14, 18, 19, 24 |
| **FormFutura** | AthenaX (PCTG), ApolloX (ASA), TitanX (ABS), HDglass (PETG), Centaur PP, Atlas Support | 7, 8, 10, 11, 20 |
| **Forward AM (Technologies; ex-BASF, acquired by Stratasys 2025)** | Ultrafuse PC/ABS FR, PC GF30, TPU 64D/85A/95A | 15, 16 |
| **Gizmo Dorks** | Acetal (POM) | 17, 28 |
| **Hatchbox** | PLA (US commodity default) | 6 |
| **igus** | iglidur tribological filaments: I150 / I150-PF, I180, i151 (food-compliant), RW370 and J-class | 8, 13, 22, 28, Appendix B |
| **Intamsys** | Unfilled PEI (ULTEM) | 18 |
| **Kexcelled** | K8 PC, K-class PLA and engineering grades | Appendix B |
| **Nanovia** | PC family (PC-CF and PC-ABS variants); French specialty | 15 |
| **NinjaTek** | NinjaFlex 85A, Cheetah 95A, Armadillo 75D | 16, 27 |
| **Nobufil** | PCTG, color-focused European specialty | 8 |
| **Overture** | PLA, PETG, Easy Nylon (CoPA), ASA | 6, 7, 10, 13, Appendix B |
| **Polymaker** | PolyLite / PolyTerra / PolySonic / PolyMax PLA, PolyLite PETG, PolyMax PETG, PolyMax PC, PolyLite PC, PC-ABS, PC-PBT, PolyMide CoPA, Fiberon PA6-CF20 / PA612-CF15 / PA6-GF25 / PET-GF15 / PPS-CF10 / PPS-GF20 / PA12-CF10 / ASA-CF08, PolyFlex TPU, PolySmooth / PolyCast (PVB), PolyDissolve S1, PolySupport | 6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 29, 31, Appendix B |
| **PPprint** | P-filament 721, P-support 279, P-surface 141 (PP system) | 11, 24 |
| **protopasta** | HTPLA (the canonical annealable PLA), metal- and carbon-filled PLA | 6 |
| **Prusament** | PLA, PETG, ASA, PVB, PC Blend, PC Blend CF, PC Space Grade Black, PA11-CF Carbon Fiber, PP CF, PP GF | 6, 7, 10, 11, 12, 13, 15, 21, 27, 29, Appendix B |
| **Push Plastic** | PMMA | 17 |
| **Qidi** | PAHT-CF / PAHT-GF (PPA-based), UltraPA-CF25, ASA | 10, 14 |
| **Raise3D** | Industrial PPA CF, PPA GF, breakaway PPA support, Industrial PPS-CF | 14, 18 |
| **Recreus** | FilaFlex 60A/70A/82A/95A, PP3D, PP-GF | 11, 16 |
| **SainSmart** | TPU 95A, generic flexibles (budget tier) | 16 |
| **Siraya Tech** | Fibreheart PPA, PPA-CF, PPA-CF Core, TPU 64D, Pro Flex 85A, foaming line (Flex TPU Air, Roamr TPU Air HR, PEBA Air), PET-CF | 9, 13, 14, 16, 26, Appendix B |
| **Spectrum** | Premium PCTG, PCTG CF10, PCTG GF, PET-G Premium, HDPE, PC CF, PC/PTFE, PC/ABS FR V0, PPS AM230, ABS, ABS Medical, ABS-Kevlar, ASA, ASA-X CF/GF, ASA Kevlar, PLA | 7, 8, 10, 12, 15, 17, 18, 27, 28, Appendix B |
| **Sunlu** | PLA, PETG, ABS, Easy ABS, ASA, PC-ABS, TPU 95A, PP, generic Nylon (budget tier) | 6, 7, 10, 11, 13, 16, 27 |
| **Tangled Filament** | PCTG (aggressive pricing target) | 8 |
| **Taulman** | t-glase (PETT high-clarity copolyester) | 7 |
| **UltiMaker** | PP (2.85 mm, ecosystem-tuned) | 11 |
| **Verbatim** | BVOH (soluble support), Durabio PC/PMMA | 15, 20 |

### Appendix D — Consolidated references

Source list for the data values, methodologies, and references cited throughout the volume. Per the editorial principle in §1.3, the citation hierarchy is manufacturer filament TDS first, resin manufacturer TDS second, peer-reviewed literature and independent testing third, with vendor marketing relegated to the bottom of the source stack. Where a stable canonical location exists, the URL is given below with the date it was last checked (May 2026). Filament technical datasheets are versioned and their document paths change with vendor website updates; for those, the manufacturer's official domain is given as the stable entry point rather than a deep link that will rot, and the reader should expect the live TDS to supersede any figure quoted here. This list does not claim per-claim version provenance: individual numeric values were drawn from whichever TDS revision was current during preparation, and that revision is not always recoverable. The [Source manifest](Source-Manifest) page makes that state explicit per table — every numbered table is mapped to its source basis and a provenance class (versioned, ledgered, domain-and-window, bench-measured, or synthesis), so the recoverable and unrecoverable value classes are visible and re-verification is trackable table by table. Values that drive material selection should be tied back to the relevant table note or current TDS, including method, specimen type, print orientation, dry/wet conditioning, and anneal state. Treat the volume's figures as starting points to be confirmed against current vendor data, exactly as §1.3 and the Preface state.

**D.1 Independent testing datasets**

**MyTechFun comparative filament test database.** An independently compiled dataset of tensile, layer-adhesion, flexural, impact, creep, and load-deformation-temperature measurements for a large number of filaments, tested by Dr. Igor Gáspár on his own rig with a uniform specimen geometry. It is the volume's principal independent cross-check on manufacturers' TDS-published values, and the only source here that measures *printed parts* at scale rather than molded test bars. The database is the property of its author and is distributed to the MyTechFun project's Patreon supporters; **the 2026-07-16 edition is used in this volume with Dr. Gáspár's written permission.** That permission covers citation as evidence — it is not a redistribution licence, and this volume deliberately does not reproduce the dataset. Readers who want the underlying per-product rows should obtain them directly from the MyTechFun project (mytechfun.com and the associated Patreon), under that project's own terms.

*How this volume uses it.* Measured values are cited as evidence for or against specific claims, always attributed, always with n stated, and always alongside the TDS figure they are being compared with — never as a replacement for it. Table A.4 consolidates the family-level cross-check; §22.4 carries the general datasheet-reading patterns the data supports, with family-specific deltas in §13.7 and §14.11. The dataset's own reference baseline (tensile 85.6 kgf, layer adhesion 39.7 kgf, Z:XY 0.464) is the anchor when a result is described as above or below dataset average.

*What its columns can and cannot support.* This matters more than any single number in it, so it is stated once here and assumed everywhere else.

- **Force columns are not stress.** Tensile, layer adhesion, shear, and torque are peak forces in kgf or N·m on the author's own specimen, whose cross-section is not published and whose geometry changed between test generations. They are never converted to MPa in this volume and never compared against a TDS MPa figure. They support rankings, same-video comparisons, and ratios.
- **The Z:XY ratio is the exception, and the most transferable number in the set.** The public method tests a horizontal tensile specimen and a separate vertically printed layer-adhesion specimen of the same product, each with a minimum 4 × 4 mm section, and the ratio is of their peak forces. Being dimensionless, it removes the force units and much of the rig from a between-product comparison — but it is not geometry-free: coupon geometry, actual section, grip and stress-concentration effects, test-generation and protocol changes all still travel with it, so it transfers as a ratio and a ranking, never as a geometry-independent constant. That limits how far the reported ratios carry; it does not by itself disprove any of them. It is the basis for the revised anisotropy bands in §1.4 and §3.1.
- **Deformation temperature is not HDT.** It is a constant-load oven test measuring the onset of deflection, so it is HDT-*analogous* rather than ISO 75, and the two are compared by direction and ranking only. Because the applied stress is low, amorphous families land near their HDT at 0.45 MPa while semi-crystalline families land far above it. The rig is also right-censored near 230 °C: several PPS and PA-CF grades report exactly 230 and should be read as "≥230 °C".
- **Two different flexural tests share the sheet.** The long-running "flexural modulus" column is a 30-second secant modulus computed from mid-span deflection under a 1.25 kgf load — it *includes* thirty seconds of creep and therefore reads below an instantaneous ISO 178 modulus by construction. A newer full three-point test, present on 23 rows (22 products) from 2025 onward, reports flexural strength and modulus in MPa on ISO 178 specimen geometry; only that one is comparable in kind to a TDS flexural figure. Both are internally consistent: the strength column is exactly 0.600 × peak load across all rows carrying it (a 10 × 4 mm bar on a 64 mm span), and the modulus column reproduces *E* = *FL*³/48*Iδ* on the same section over a 50 mm span for 199 of the 205 rows in the working set that carry it — the six misses being the drag-fill duplicates named in the Table A.4 caption. That geometry is inferred from the dataset's own internal consistency, not from a published protocol.
- **Impact values above roughly 40 kJ/m² are non-breaks.** The specimen hinged rather than fractured; treat the number as "did not break", not as a measurement.
- **n is small and colour is a variable.** Most products are a single specimen. One product tested in five colours in one session (Polymaker PETG) spanned 13% on tensile and 26% on layer adhesion, which sets the floor for what counts as a real difference between two products.
- **The rig evolved.** Results from 2022 and 2026 are not interchangeable — Polymaker PLA Pro, same product name, reads 56.6 kgf / 29.5 kJ/m² / 48 °C in 2024 and 66–70 kgf / 17.3–17.6 kJ/m² / 56 °C in 2026, a gap that mixes reformulation with method change. Same-video, same-batch comparisons are the reliable unit of analysis.

*What it deliberately excludes.* The working set behind Table A.4 is 242 FFF-printed filament rows covering 220 distinct products — color repeats of one product are separate rows, which is why the row counts in Table A.4 run ahead of its product counts. Vat-photopolymer resins, CNC-machined reference stock, and service-bureau parts in the same spreadsheet are held out of every family statistic — but the machined stock is retained as the dataset's own printed-versus-bulk control and is used in §22.4 for exactly that purpose.

**Prosumer-printer community troubleshooting analysis.** The author's statistical analysis of ~910 community-reported troubleshooting threads on a single prosumer printer model, classified into 15 issue categories. Cited in the polymer chapters as the empirical basis for the relative frequency of failure modes (VFA, layer adhesion loss, bed adhesion, warp) across polymer families. Method and classifier are documented in the author's published write-up; see the revision note in D.5 for where errata and supporting material are tracked.

**Califlower Mk2 dimensional calibration methodology.** A multi-feature XY-shrinkage test geometry published on community model repositories alongside the calibration methodology used throughout this volume. Provides both external and internal dimensional checks for shrinkage compensation tuning. The model and accompanying method notes are published on its creator's (Vector3D's) Printables profile (accessed May 2026).

**D.2 Manufacturer technical datasheets** Filament TDS data is cited from the manufacturers' published documents on their official websites and distributor portals. The principal manufacturer reference points used across the volume:

| **Manufacturer** | **Product families with TDS data cited** |
| --- | --- |
| **3D-Fuel** | Pro PCTG, ReFuel PCTG |
| **3DXTech** | CarbonX, ThermaX, FluorX, 3DXSTAT product families |
| **AzureFilm** | PC-ABS |
| **Bambu Lab** | PC, PC FR, PPA-CF, PAHT-CF, PA6-CF, PA6-GF, TPU 95A |
| **Braskem** | FL900PP-CF, FL500PP-GF, FL100PP, FL105PP, FL300PE |
| **Eastman** | Tritan TX1001 resin TDS (foundational reference for “PCTG”-marketed filaments; strictly, Tritan is a TMCD-containing terpolymer, chemically distinct from CHDM-based PCTG — see §8.1) |
| **Fiberlogy** | PCTG, PA12, PP, R PP |
| **Fillamentum** | PP 2320, PLA-PHA NonOilen |
| **Forward AM Technologies (ex-BASF; Stratasys, 2025)** | Ultrafuse PC/ABS FR, PC GF30, TPU |
| **NinjaTek** | NinjaFlex, Cheetah, Armadillo |
| **Polymaker** | PolyMax PC, PC-ABS, PC-PBT, Fiberon PA, PolyDissolve, PolyTerra, PolyMax PETG |
| **PPprint** | P-filament 721, P-support 279 |
| **Prusament** | PC Blend, PC Blend CF, PC Space Grade, ASA, PETG, PVB, PA11-CF, PP CF, PP GF, PLA |
| **Recreus** | FilaFlex product line |
| **Siraya Tech** | Fibreheart PPA/PPA-CF/PPA-CF Core, TPU 64D, foaming product line |
| **Spectrum** | PCTG, PC CF, PC/PTFE, PC/ABS FR V0, HDPE |

<sub><em>Table D.1 — Manufacturer TDS sources by filament family. Each manufacturer publishes current technical datasheets on its official domain (e.g. bambulab.com, prusa3d.com, polymaker.com, 3dxtech.com, fiberlogy.com, spectrumfilaments.com, forward-am.com, eastman.com); those domains are the stable entry point and were the live source checked May 2026 (forward-am.com corrected from a stale domain and re-checked July 2026). Deep links to individual TDS PDFs are deliberately not listed because vendors revise document paths frequently — but, unlike a prior revision of this appendix, the official domains above are given so the source is locatable. Where a datasheet states a version, the volume cites it inline (for example Table 14.6 cites the Bambu Lab PPA-CF TDS V1.0); where it does not, the figure should be treated as the revision current at the time of writing and reconfirmed against the live TDS.</em></sub>

**D.3 Resin manufacturer reference data** Base-polymer TDS data is cited from the resin producers where the filament TDS is silent on a property of interest and the filament is clearly built on a documented resin grade. The principal resin producers referenced, with their official material-data domains (accessed May 2026):

- **Eastman** — Tritan, Amphora, Eastar copolyester grades (eastman.com; product catalog at
productcatalog.eastman.com).

- **Covestro** — Makrolon polycarbonate (covestro.com / solutions.covestro.com).
- **SABIC** — Lexan PC, ULTEM PEI (sabic.com).
- **BASF** — Elastollan TPU, Ultramid PA, Ultrason PSU/PPSU (basf.com; Forward AM at
forward-am.com).

- **Arkema** — Pebax PEBA, Kynar PVDF (arkema.com; hpp.arkema.com for the Kynar fluoropolymer
family).

- **Solvay / Syensqo** — Radel PPSU, Ryton PPS, KetaSpire PEEK, AvaSpire PAEK (syensqo.com,
formerly solvay.com specialty polymers).

- **Celanese (formerly DuPont)** — Zytel and Zytel HTN polyamides, acquired in the 2022 DuPont
Mobility & Materials divestiture (celanese.com). Delrin POM sits with the Delrin successor entity
after the 2023 majority sale to The Jordan Company (delrin.com).

- **Victrex** — PEEK 450G and related grades (victrex.com).
- **Kuraray** — Genestar PA9T (kuraray.com).
Resin TDS and SDS documents on these domains are versioned; cite the version shown on the retrieved document for any audit use.

**D.4 Standards bodies and occupational safety** Test-method standards are cited by their standard number, which is the stable identifier; full texts are obtained from the issuing body's catalog. **Mechanical testing:** ISO 527 (tensile), ISO 178 (flexural), ISO 179 / ISO 180 (Charpy / Izod impact); ASTM D638 (tensile), ASTM D790 (flexural), ASTM D256 (Izod) — ISO standards via iso.org, ASTM standards via astm.org. **Thermal testing:** ISO 75 / ASTM D648 (HDT), ISO 306 / ASTM D1525 (Vicat), ASTM D3418 (DSC), ASTM D955 (mold shrinkage); UL 746B (long-term thermal aging — the relative thermal index, RTI, behind the continuous-service guidance in Appendix A.1), via ulse.org. **Optical and surface:** ASTM D1003 (haze and transmittance), ASTM D785 (Rockwell hardness). **Flammability:** UL94 (flame test, via ulse.org), EN45545 (rail-vehicle fire-safety, via cen.eu / national standards bodies).

**Indoor air and emissions.** ANSI/CAN/UL 2904, "Standard Method for Testing and Assessing Particle and Chemical Emissions from 3D Printers" (second edition, 2023, superseding the 2019 first edition) — UL Standards & Engagement, ulse.org; background and the underlying UL Chemical Safety / Georgia Tech research at chemicalinsights.ul.org. NIOSH, "Approaches to Safe 3D Printing: A Guide for Makerspace Users, Schools, Libraries, and Small Businesses," DHHS (NIOSH) Publication No. 2024-103, at cdc.gov/niosh/docs/2024-103/. NIOSH Health Hazard Evaluation Report 2017-0059-3291, "Evaluation of 3-D Printer Emissions and Personal Exposures at a Manufacturing Workplace," at cdc.gov/niosh/hhe/ (reports/pdfs/2017-0059-3291.pdf). All accessed May 2026.

**Food contact and biocompatibility.** U.S. FDA food-contact regulations under 21 CFR Part 177 (polymer-specific subparts), via ecfr.gov; NSF/ANSI 51 (food-equipment materials) and NSF/ANSI/CAN 61 (drinking-water system components), via nsf.org. FDA, "Technical Considerations for Additive Manufactured Medical Devices — Guidance for Industry and Food and Drug Administration Staff" (finalized 5 December 2017; docket FDA-2016-D-1210), via fda.gov. ISO 10993-1, "Biological evaluation of medical devices — Part 1: Evaluation and testing within a risk management process," via iso.org. All accessed May 2026. As §8.9 and §19.4 stress, food-contact and biocompatibility certifications attach to a resin grade or a cleared device and validated process — not to filament generically.

**D.5 Editorial scope and revision context** This volume was compiled May 2026 and last revised August 2026 (verification dates per table notes and the passes below), with brand surveys current to early 2026 and calibration profiles measured on the author's prosumer hardware in 2025–2026. The polymer-chemistry foundations and process-physics principles will remain accurate; the brand surveys, price ranges, and specific product availability will drift and should be verified against current vendor data for procurement decisions. Errata and updates are tracked on the author's GitHub repository alongside the supporting calibration methodology and the associated slicer calibration-edition fork.

**Revision and verification policy.** The volatile content classes — brand surveys, prices, product availability, and regulatory notes — should be re-verified against live sources on a roughly six-month cadence, with the check date recorded in the affected table note; the chemistry and process-physics content does not drift. Units are metric (SI) throughout: where a source publishes a value in imperial units — NIOSH flash points, US TDS shrinkage labels — it is converted at the point of citation, and `check-source-hygiene.sh` fails the build on the common imperial unit labels — the script carries the exact pattern. Verification history: compiled May 2026; five independent accuracy passes in July 2026 corrected 183 findings (pass 4 was a full-content audit of every content page against primary sources, pass 5 a consolidation-drift follow-up — each itemized finding-by-finding in its pass commit), and a full external review of accuracy, organization, and coverage was implemented in July 2026 (Chapters 29–32 and Appendices E–F date from that pass). The itemized changes are tracked in the repository commit history; regulatory notes last checked July 2026. In a subsequent July 2026 pass, the PCTG chapter was cross-checked against a maker interview and two independent single-lab test videos (ledgered in D.6): §8.6's fiber-grade guidance was re-based as brand-dependent, and the 3D-Fuel process figures were re-verified against the vendor's live pages.

**Measured cross-check pass, July 2026.** Written permission was obtained from Dr. Igor Gáspár to use the MyTechFun comparative filament test database (2026-07-16 edition) in this volume, and D.1's prior no-reproduction policy was replaced with the citation policy stated there. Every family chapter was then read claim by claim against the 242-row printed-specimen working set, and 120 verified findings were applied. The consequential ones: the Z-direction anisotropy bands of §1.4 and §3.1 were re-based from 60–85% / 40–60% to 35–60% unfilled and 30–50% fiber-filled, with §31.3's test criterion moved to match; §22.4's uniform "20–30% reduction" was split, because the measured printed-versus-machined penalty on stiffness is inconsistent while the penalty on impact is severe and consistent; the brand-variance claim in the same section was widened from 10–25% to what the data shows; Table A.4 was added as the measured counterweight to A.1 and A.2; and Table A.2's notched-Izod column gained per-family notes where printed values and datasheet values diverge in opposite directions. Twenty-one further candidate findings were rejected in verification — most for treating a non-breaking impact specimen as a number, a right-censored deformation temperature as a measurement, or a sub-noise difference as real — and are not reflected in the text.

**Accuracy follow-up, July 2026.** A six-finding documentation audit was verified finding by finding against the live sources and applied in corrected form; every one needed correction before it was safe to land. Content: the Tangled Filament row of Table 8.5 re-based on the vendor's live non-member listing, with the membership and bundle basis now stated so the move off the launch price is not read as like-for-like; the §27 cost headline re-based from a $500/kg PEEK-CF endpoint that matches no band in the volume to §19.3's sourced $600–800/kg, taking the range multiple from 30× to more than 40×; the Fiberon product list extended with PPS-GF20 and ASA-CF08 and the PPS availability sentence corrected to note Polymaker's GF grade; §8's claim that PCTG shares PETG's processing envelope replaced with the 250–280 °C nozzle window and the Tier 1 → Tier 2 step it implies; and the Table A.2 caption now states its specimen condition and its datasheet basis explicitly rather than leaving both to the appendix preamble. Tooling: the three validation scripts now derive one shared file list from `git ls-files --cached --others --exclude-standard`, closing a hole in which an untracked report artifact could both fail the checks on references it merely quoted and mask a genuinely dangling reference in real wiki source by defining the heading itself.

**Accuracy-audit application, August 2026.** A full accuracy review of the tracked source (August 12, 2026: 57 findings — 15 High, 39 Medium, 3 Low — plus four assurance limitations) was applied in corrected form. The consequential themes: solvent-vapor guidance (acetone, IPA) rewritten around NIOSH flammability data and purpose-built equipment, post-print filtration holds re-labeled as unvalidated template values, and the microwave-drying shortcut removed from procedural guidance; the MyTechFun Z:XY ratio re-described throughout as a paired-specimen ratio under the public minimum-section protocol rather than a within-specimen, geometry-independent one (D.1); A.1's continuous-service column re-labeled a screening envelope rather than a service-life basis; PCTG base-resin identity treated as undisclosed absent supplier declaration; family-wide schedules and windows (PPS-CF annealing, PVA and PEBA drying, PMMA process, ASA bed floor, Tier-4 chamber threshold, PPA/PPS chamber requirement) re-scoped to named products per current TDSs; compliance wording (ISO 10993-5 cytotoxicity vs biocompatibility, UL94/UL AM recognition, PC steam sterilization, BPA exposure, CC BY-NC-ND excerpting) narrowed to grade-, process-, and license-text-specific claims; the Prusament PP Charpy discussion re-based on the current V1.0 TDSs (notched and unnotched, both directions — ledgered below); and Table A.4's tabulated-row arithmetic reconciled against the 242-row working set. New sources are ledgered in D.6; the audit report itself is an ignored repository artifact per the maintenance policy.

**D.6 Source ledger** Where a specific document version, revision, or docket number is known, it is recorded here so a numeric claim can be audited against the exact source revision. Values without a versioned entry are traceable only to the vendor domain and retrieval window per D.2; extend this ledger when adding or re-verifying values. The table→source direction is mapped on the [Source manifest](Source-Manifest) page, which `check-cross-references.py` keeps synchronized with the volume's table inventory.

| **Source** | **Version / identifier** | **Used in** | **Checked** |
| --- | --- | --- | --- |
| Bambu Lab PPA-CF TDS | V1.0 (dry-conditioned single-material data only) | Table 14.6 (dry values) | May 2026 |
| Bambu Lab PPA-CF product page | vendor page (dry/wet property pairs and the PA6-CF / PAHT-CF comparison) | Table 14.6 (wet values and cross-product comparison) | July 2026 |
| Polymaker PolyMax PC TDS | V5.4 | Table 15.1 (tensile 53.4 MPa) | July 2026 |
| Forward AM Ultrafuse PC/ABS FR TDS | v1.2 | Table 15.4 | July 2026 |
| EPA methylene chloride final rule | 89 FR 39254 (May 2024) | Table 26.1 regulatory note; §5.3 | July 2026 |
| EPA methylene chloride risk-management page | epa.gov/assessing-and-managing-chemicals-under-tsca/risk-management-methylene-chloride | Table 26.1 regulatory note (compliance-date updates) | July 2026 |
| OSHA methylene chloride standard | 29 CFR 1910.1052 (osha.gov standard page; treats MC as a potential occupational carcinogen) | §5.3, Table 26.1 regulatory note | July 2026 |
| IARC dichloromethane classification | Group 2A — Monographs Volume 110 (2017), "Some Chemicals Used as Solvents and in Polymer Manufacture" | §5.3, Table 26.1 regulatory note | July 2026 |
| ISO 18064 | 2022 edition (ed. 3, 2022-04) — the TPS-H/TPS-N restructuring in Table 16.1 verified against the standard's own text (ISO 18064:2022 §6.4, verified July 2026) | §16.1, Table 16.1 | July 2026 |
| NIOSH Approaches to Safe 3D Printing | DHHS (NIOSH) Publication No. 2024-103 | §5.1, D.4 | May 2026 |
| NIOSH Health Hazard Evaluation | Report 2017-0059-3291 | D.4 | July 2026 |
| Eastman Tritan TX1001 TDS | revision current at compilation | Table 8.2 | May 2026 |
| Siraya Tech Fibreheart PPA user manual | vendor page | §3.6, §14.9 annealing protocol | July 2026 |
| 3DXTech FibreX PPA+GF15 product page | vendor page | §14.6 and Table 14.7 hardware note | July 2026 |
| 3DXTech FluorX PVDF product page | vendor page (process window 245–265 °C; 290 °C degradation ceiling) | §17.3; Table A.3 PVDF row | July 2026 |
| Spectrum HDPE product page | vendor page (filled "Low Warp": nozzle 260–290 °C, bed 80–100 °C, enclosure recommended for larger prints, no drying requirement, density 1.1) | §12.1; Table A.3 PE/HDPE row | July 2026 |
| igus iglidur i151 product page | vendor page | Table 28.1 food-contact note | July 2026 |
| Arkema Kynar 740 material data sheet (distributor copy, Professional Plastics) | HDT 135 °C @ 0.46 MPa / 105 °C @ 1.8 MPa; T<sub>m</sub> 168 °C; UL94 V-0 | Table A.1 PVDF HDT re-basis (note e) | July 2026 |
| TH3D Bed Cement product page | vendor page (reapplication every 5–10 prints) | Table 24.2 | July 2026 |
| colorFabb varioShore TPU product page | vendor page (colorfabb.com/varioshore-tpu-natural; foaming activation ~200–250 °C, sold since 2020) | §16.9 foaming-TPU reference product | July 2026 |
| Atomic Filament PCTG PRO product and collection pages | vendor pages (atomicfilament.com, July 2026): 1 kg AMS-compatible spools $34.49, CF variant $53.99, ~20-color program incl. UV-reactive neons and translucents; nozzle 255–272 °C, bed 70–90 °C on individual product pages, while the PCTG sample-collection page inconsistently lists 240–265 °C / 80 ±10 °C (inconsistency recorded August 2026 — follow the exact SKU page); drying 60 °C ≥8 h, ±0.02 mm; made in Kendallville, Indiana; **no TDS published** — the vendor's FAQ offers SDS documents only, and PETG and PCTG share a single SDS | Table 8.5 | August 2026 |
| American Filament PCTG TDS | PDF on the vendor's CDN, revision undated ("AF_PCTG_Technical_Data_Sheet_-_TDS.pdf"): density 1.27 g/cm³, tensile yield 50 MPa, modulus 2175 MPa, flexural 61 / 1822 MPa, notched Izod 5.2 kJ/m² quoted identically at 23 / 0 / −30 °C (method printed as "ISO 178/A", an apparent typo for ISO 180/A), unnotched no-break, T<sub>g</sub> 80–85 °C, Vicat 79 °C, HDT 71 / 61 °C at 0.45 / 1.80 MPa, nozzle 240–270 °C, bed 70–100 °C; "Property Values are provided by the material manufacturer" — i.e. resin-supplier basis | Table 8.5 (American Filament row), Table 8.3 note | July 2026 |
| 3D-Fuel Pro PCTG guidance pages | vendor pages (support profile article: 250–270 °C with 255 °C recommended, ≥245 °C floor, drying 60–70 °C 4–8 h; print-experience blog: hotend 260–270 °C, bed 75–80 °C, PEI+glue or engineering plate, all-metal hotend, matte black requires hardened nozzle) | Table 8.6, §8.6 matte note, Table 24.1 PCTG row, Table A.3 note (e) | July 2026 |
| 3D-Fuel CEO interview (video: "8x Stronger Than PETG — Pro PCTG Deep Dive with the CEO," 2026) | vendor-claim tier: corrected 8–12× test-bar impact multiple, retiring the earlier 20–30× cross-test figure; 20,000-h weathering claim (~2× the maker's Pro PETG); matte black ~4% CF; GF grade carries an added impact modifier; drying 70 °C 6–8 h (65 °C 8–12 h); uptake rate ~⅓ of PETG; Essentium 2017 market debut | §8 intro, Table 8.3 note, Table 8.5, Table 8.6 drying note, §8.6, §8.9, §8.11 | July 2026 |
| MyTechFun comparative filament test database (Dr. Igor Gáspár) | **2026-07-16 edition**, "All results from MyTechFun"; three sheets (rigid filaments, flexible filaments, comparison-video results); 242-row FFF working set after removing vat-photopolymer, CNC and service-bureau rows. Used with the author's written permission — citation only, not redistribution (D.1) | Table A.4; §1.4 and §3.1 anisotropy bands; §22.4; the measured cross-checks in Chapters 6–19; §26.4; §27.1; §29.5; §31.3; §31.7 | July 2026 |
| MyTechFun: "PETG Has Competition – Testing 3D Fuel's Pro PCTG" (video, 2026) | independent single-lab test, cited qualitatively per D.1: PETG↔PCTG weld pairing verified; realized load-deformation heat gap at the low end of the vendor's 5–15 °C band; five-day creep no worse than PETG; layer adhesion in the average-PETG band; modest XY tensile edge | §8.8, §8.9, §8.11, Table 8.3 note | July 2026 |
| MyTechFun: "3D Fuel Pro PCTG-CF & GF Tested" (video, 2026) | independent same-batch three-way test, cited qualitatively per D.1: both 10% fiber grades tougher than unfilled on Izod/Charpy; GF below unfilled on XY tensile; low-load deformation-temperature gain on the order of tens of °C for the fiber grades; fiber creep suppression; GF microwave pre-dry practice (CF never) — reported practice only; §30.1 carries no procedure | §8.6, §30.1 | July 2026 |
| 3D-Fuel Pro PCTG TDS | 9-2-25 revision (CDN PDF): printed ISO 180/A notched Izod 7.5 kJ/m² XY / 4.7 ZX; identifies the material as PCTG/copolyester with no resin maker or grade named | §8 intro, §8.1, Tables 8.3/8.5 resin-identity notes, Table A.2 note (b) | August 2026 |
| Prusament PP Carbon Fiber TDS | V1.0 (2024-11-15): printed-specimen Charpy 19 / 17.2 kJ/m² unnotched, 14.5 / 10.5 notched (horizontal / vertical-xz, ISO 179-1 edgewise); tensile yield 27.3 / 30.7 MPa; HDT 158 / 115 °C; interlayer 13 ± 1 MPa | §11.5, Table 11.2 caption | August 2026 |
| Prusament PP Glass Fiber TDS | V1.0 (2024-11-15): printed-specimen Charpy 17.6 / 26.9 kJ/m² unnotched, 7.9 / 9.9 notched (horizontal / vertical-xz, ISO 179-1 edgewise); tensile yield 40.3 / 48.8 MPa; HDT 138.3 / 112.6 °C; interlayer 18 ± 1 MPa | §11.5, Table 11.2 caption | August 2026 |
| NIOSH Pocket Guide: acetone; isopropyl alcohol | acetone flash point −18 °C, LEL 2.5%; IPA flash point 12 °C, LEL 2.0% (Class IB) — converted to metric from the source's native values | §10.7, §21.3, Table 26.1 | August 2026 |
| NatureWorks crystallizing-and-drying processing guide | wet melt processing hydrolyzes PLA (molecular-weight loss); low pre-drying moisture target | §3.4 PLA storage/drying note | August 2026 |
| Polymaker PolyLite ASA product page | vendor process window: bed 75–95 °C | §10.3, Table 10.3 | August 2026 |
| Prusa PP steel sheet help pages | bed 85–100 °C for PP; clean with cold ~90% IPA; acetone forbidden on the PP sheet | §11.7, §24.3 | August 2026 |
| PPprint P-surface / cleaning-kit pages | surface care via PPprint cleaning products; any detergent fully rinsed | §11.7 | August 2026 |
| 3M 4298UV adhesion promoter page | specified by 3M for Acrylic Foam / Acrylic Plus tape systems, not for CA pairing | §11.8, §26.5 | August 2026 |
| BASF Ultramid C (PA6/66 copolyamide) product data | current grades T<sub>m</sub> ≈ 182–196 °C — below both homopolymers | §13.1, Table 13.1 | August 2026 |
| EU Regulation 2024/3190 + EFSA BPA re-evaluation | BPA banned in EU food-contact materials; EFSA TDI sharply lowered | §15.1 | August 2026 |
| UL plastics-for-additive-manufacturing program (Blue Card) | UL94-class recognitions for AM cover a recognized print process and parameter set | §15.13, Appendix E preamble and Table E.1 caption | August 2026 |
| Arkema Pebax processing guidelines | grade/hardness-dependent drying, ~55–65 °C (soft) to 70–80 °C (stiff), grade-specific times | §16.7, Table 16.4, Table A.3 PEBA row | August 2026 |
| Push Plastic PMMA product page | nozzle 230–250 °C, bed 100–120 °C; no stated chamber requirement | §17.1, Table A.3 PMMA row | August 2026 |
| Celanese Fortron PPS design manual | property retention in 10% HCl at 23 °C; degradation at 80 °C | §18.1 HCl note | August 2026 |
| Polymaker Fiberon PPS-CF10 product page | anneal 125 °C / 16 h; no heated chamber required; bed 80–90 °C | §4.3, §18.1, Table 26.2 | August 2026 |
| Bambu Lab filament guide (PPS-CF) | anneal 180–220 °C / 6–12 h; chamber 60–90 °C | §18.1, Table 26.2 | August 2026 |
| Covestro and SABIC healthcare polycarbonate guides | qualified medical PC grades support defined 121 °C steam cycles; some grades 134 °C | §18.2, Table E.1 PC row | August 2026 |
| Curiteva Inspire 510(k) announcement; 3D Systems PEEK cranioplasty clearance announcement | two distinct milestones: first FDA-cleared 3D-printed PEEK implant (cervical interbody); first cleared AM PEEK cranioplasty | §19.4 | August 2026 |
| Bambu Lab PVA product page | nozzle 220–250 °C; drying 80 °C / 12 h | §20.1, Table 3.1, Table A.3 | August 2026 |
| Polymaker PolyDissolve S1 TDS | nozzle 215–225 °C; drying 80 °C / 12 h | §20.1, Table 3.1, Table A.3 | August 2026 |
| colorFabb PLA/PHA (natural) product page | 1.75 mm out of regular stock; made-to-order at 80-spool minimum; PHA fraction not disclosed | §21.1 | August 2026 |
| 3D4Makers Facilan Ortho product page | orthotic-positioned PCL grade: HDT 57 °C; nozzle 130–170 °C | §21.2, Tables A.1/A.3 PCL rows | August 2026 |
| Creative Commons FAQ (NoDerivatives excerpts) | unaltered excerpts generally not adaptations; copying a chapter given as a permitted example under the license conditions | Appendix G | August 2026 |
| Prusa XL purge/wipe-tower guidance | tool-changer prints enable a prime/wipe tower by default for reliability | §25.1, §25.4 | August 2026 |
| Klipper Pressure_Advance and Marlin Linear Advance documentation | Klipper PA typical 0.05–1.0; Marlin LIN_ADVANCE 1.5 K commonly ~0.1–2.0 — different scales, not interchangeable | §23.5, Appendix B preamble | August 2026 |
| Prusament PEI 1010 TDS | V1.0 (2024-09-18): chamber 90 °C with "heat chamber required"; nozzle 410 ± 10 °C; bed 140–160 °C; drying 150 °C, 6–8 h | Table 4.1 caption | August 2026 |
| 3DXTech blog: reinforcement geometry and part performance | vendor same-brand comparison: PETG 70 °C → PETG-CF 77 °C HDT, a modest grade-specific short-term gain | §7.6 | August 2026 |
| BASF high-temperature TPU announcement (2012); Arkema Pebax 3533 TDS | 150 °C-class specialty TPU demonstrated, non-filament; Pebax 3533 HDT @ 0.45 MPa 46 °C — the two poles bounding §16.2's grade-not-family framing | §16.2 | August 2026 |

### Appendix E — Regulatory and compliance quick reference

The compliance-adjacent facts in this volume are scattered where they arise — food contact in §8.9, BPA in §15.1, UL94 and rail fire safety in §15.6, sterilization in §18.2, medical claims in §19.4, solvent regulation in Table 26.1. This appendix consolidates them into one orientation table for the procurement reader, under four caveats that outrank every cell below. **First**, this is orientation, not compliance advice; the applicable standard and the authority having jurisdiction govern. **Second**, certifications attach to a specific resin grade, filament SKU, or cleared device-plus-process — never to a polymer name (§8.9, §19.4). A cell reading "pathway exists" means members of that polymer family hold such certifications, not that any given spool does. **Third**, an FDM-printed surface is not the certified article: layer lines harbor bacteria and hotend residue; a UL94 rating attaches to a specific compound in a stated specimen form and thickness — classically molded bars, and, under UL's plastics-for-additive-manufacturing program, specimens produced by a recognized print process with stated parameters — and printed parts require their own qualification regardless of resin pedigree. **Fourth**, verify against the current TDS and declaration of conformity for the actual spool and batch.

| **Polymer** | **Food contact (resin level)** | **Biocompatibility precedent** | **UL94 (typical)** | **Sterilization (steam · EtO · gamma)** |
| --- | --- | --- | --- | --- |
| **PLA** | Declarations common on major resins | Resorbable medical PLLA is a distinct grade class, not filament | HB | No steam (T<sub>g</sub> ~60 °C) · EtO per grade · gamma per grade |
| **PETG / PCTG (Tritan-class)** | The volume's resin-level defaults: Tritan carries FDA 21 CFR and NSF/ANSI 51/61 claims (§8.9) | Medical-packaging heritage (PETG is the standard sterile-tray thermoform) | HB | No steam (T<sub>g</sub> 75–95 °C) · EtO routine · gamma-tolerant in packaging practice |
| **ABS / ASA** | Not food-contact oriented | — | HB (FR-ABS grades exist off-volume, §1.2) | No steam · EtO per grade · gamma acceptable |
| **PP** | Ubiquitous at resin level; filament declarations exist (Fillamentum, Centaur — §11.5) | PPprint P-filament 721: DIN EN ISO 10993-5 (§11.5) | HB | Molded PP autoclaves; printed PP at 121 °C sits near its creep limits — validate (§11.10) · EtO fine · gamma embrittles standard grades (stabilized grades exist) |
| **PE / HDPE** | Ubiquitous at resin level; grade-dependent (§12.1) | — | HB | No steam (Vicat ~125 °C) · EtO fine · gamma acceptable |
| **PA (nylons)** | Food-contact PA grades exist; verify per filament | Grade-specific only | HB | Steam poor — hydrolysis plus moisture property loss (§13.2) · EtO fine · gamma acceptable |
| **PC / PC blends** | Displaced by BPA perception (§15.1); copolyester is the volume's alternative | — | HB; V-0 via FR grades (Table 15.4); EN 45545 rail sets on Ultrafuse PC/ABS FR | Steam is grade- and validation-specific, not family-contraindicated: ordinary consumer filament is not a validated autoclave material and hydrolyzes over repeated cycles, but qualified medical PC grades support defined 121 °C cycles and some grades 134 °C — cycle count, geometry, and stress state per the resin maker's healthcare guidance (D.6), with PPSU the repeat-cycle leader (§18.2) · EtO fine · gamma yellows |
| **TPU / TPEE / PEBA** | Grade-specific | Skin-contact wearables routine; medical TPU and PEBA (Pebax) have deep device heritage — grade-specific | HB | No steam · EtO per grade · gamma per grade |
| **POM** | Food-contact grades exist in molded practice | — | HB (POM burns readily; no consumer FR variant) | Steam marginal (copolymer better than homopolymer) · EtO fine · gamma contraindicated — chain scission with formaldehyde release |
| **PVDF** | Potable-water heritage at resin level (NSF/ANSI 61-class listings on Kynar piping grades) | — | V-0 intrinsic (Kynar 740 TDS — D.6) | Steam yes (T<sub>m</sub> 168 °C, chemically inert) · EtO fine · gamma generally serviceable, grade-specific |
| **PPS** | Not food-oriented | — | V-0 intrinsic, no additive package (§18.1) | Steam yes · EtO fine · gamma fine |
| **PSU / PPSU** | Food-equipment and drinking-water pathways exist at resin level | Medical-instrument heritage (§18.2) | PPSU V-0 (grade/thickness-dependent); PSU grade-dependent | The steam champions: PPSU survives repeated autoclave cycles when grade, stress state, and design are appropriate (§18.2); PSU good but below PPSU · EtO fine · gamma fine |
| **PEI (ULTEM-class)** | Food-equipment pathways exist (reusable-ware heritage) | Sterilization-tray heritage | V-0 intrinsic, low smoke (§18.3) | Steam yes · EtO fine · gamma fine |
| **PEEK / PEKK** | Grade-specific | Implant-grade resin precedent exists only inside cleared device-plus-process systems — see the §19.4 caution in full | V-0 intrinsic | Steam yes — repeated autoclave is a core PEEK credential (§19.4) · EtO fine · gamma fine |
| **PCL** | — | Medical orthotic use; resorbable medical grades exist (§21.2) | HB | No heat sterilization of any kind (T<sub>m</sub> ~60 °C) · EtO or gamma only |

<sub><em>Table E.1 — Regulatory and compliance orientation by polymer family. "HB" and "V-0" are UL94 classifications; "intrinsic V-0" means the base chemistry achieves the rating without an additive package, which survives reformulation better than additive-FR ratings do — but every UL94 rating is issued for a specific compound at a stated thickness in a stated specimen form (molded bars classically; in UL's additive-manufacturing program, specimens from a recognized print process and parameter set), so a printed part inherits no rating automatically, and even an AM recognition covers the recognized process and parameters, not yours (§15.6). Sterilization entries are compatibility statements, not validated cycles; single-cycle survival is not a service rating (§18.2). The underlying standards — 21 CFR 177, NSF/ANSI 51 and 61, ISO 10993, UL94, EN 45545 — are indexed with sources in Appendix D.4. Adjacent compliance axes not tabulated here: vacuum-service outgassing (Prusament PC Space Grade, §15.5) and the DCM consumer-sale ban (Table 26.1).</em></sub>

### Appendix F — Glossary and abbreviations

Terms and initialisms used across the volume, with the section where each is treated. Polymer names themselves (PLA, PETG, PCTG, ABS…) are defined in their family chapters — see the Contents page; this list covers the vocabulary the volume otherwise assumes.

- **AMS-style buffer** — multi-spool filament changer/feeder enclosure (after Bambu's Automatic Material System); generically, a buffer system (§11.9, §4.3).
- **CF / GF** — chopped carbon fiber / glass fiber reinforcement (Chapter 29).
- **CHDM** — 1,4-cyclohexanedimethanol; the diol whose fraction defines PETG vs PCTG (§2.1).
- **CNT** — carbon nanotube; conductive additive behind most ESD grades (§15.5).
- **COF** — coefficient of friction (§28.1).
- **CoPA** — co-polyamide; random copolymer of two nylon chemistries, the usual "generic nylon" (§13.1).
- **CRR** — chemical resistance ratio; a vendor comparative metric (3D-Fuel) for chemical exposure performance (§8.4).
- **CTE** — coefficient of linear thermal expansion.
- **DCM** — dichloromethane (methylene chloride); regulated solvent (Table 26.1).
- **DSC** — differential scanning calorimetry; the thermal-analysis method that identifies T<sub>g</sub>, T<sub>m</sub>, and crystallinity (§14.1).
- **EM** — extrusion multiplier (slicer flow ratio) (§23.4).
- **ESCR** — environmental stress cracking resistance (§12.2).
- **ESD** — electrostatic dissipative (§15.5).
- **EtO** — ethylene oxide gas sterilization (§18.2, Appendix E).
- **FDM / FFF** — fused deposition modeling / fused filament fabrication; used interchangeably here (§1).
- **FGF** — fused granulate fabrication; pellet-fed extrusion AM, out of scope (§1.2).
- **FR** — flame retardant; an additive package or a grade carrying one (§15.6).
- **HDT** — heat deflection temperature; meaningless without its load basis, 0.45 or 1.80 MPa (§1.4, §22.4).
- **HF** — hydrogen fluoride (§5.3, §17.3); also "high-flow" in hotend and product names — context disambiguates.
- **HTPLA** — high-temperature (nucleated, annealable) PLA (§6.2, §6.6).
- **IARC** — International Agency for Research on Cancer; its Group 2A classification appears in the DCM notes (§5.3).
- **IDEX** — independent dual extruder architecture (§25.1).
- **LW-PLA** — lightweight (chemically foaming) PLA (§6.2).
- **MEK** — methyl ethyl ketone (butanone); solvent (§8.4).
- **MFR** — melt flow rate, g/10 min under a standard load and temperature (§11.5).
- **MMU** — multi-material unit; single-nozzle filament switcher (§25.1).
- **MVF (max volumetric flow)** — the hotend's melt-rate ceiling in mm<sup>3</sup>/s; the §23.3 calibration output.
- **NFC** — near-field communication; spool tagging for ecosystem printers (§11.5).
- **NIOSH** — the US National Institute for Occupational Safety and Health; source of the emissions guidance in §5.1 and D.4.
- **PA (pressure advance)** — firmware compensation for melt-path elastic lag (§23.5). In material contexts PA is polyamide (Chapter 13); the volume flags the calibration sense where ambiguity is possible.
- **PCD** — polycrystalline diamond; the most wear-resistant nozzle-tip class (§4.1).
- **PCR / PIR** — post-consumer / post-industrial recycled content (§27.3).
- **PEI (build surface)** — polyetherimide as a plate coating (§4.2); the same polymer printed as a filament is the Chapter 18 material — one polymer, two roles.
- **PPE** — personal protective equipment (§5.3).
- **PTFE** — polytetrafluoroethylene; liner tubing (§5.3, §15.7) and a dispersed solid lubricant (§28.2).
- **PV limit** — pressure × velocity ceiling of a sliding pair (§28.1).
- **PVP** — polyvinylpyrrolidone; the chemistry behind most glue-stick and coating release layers (§24.2).
- **QUV** — accelerated-weathering apparatus; shorthand for documented UV exposure hours (§8.11).
- **RH** — relative humidity.
- **ROP** — ring-opening polymerization; the commercial route to PLA (§6.1).
- **RTI** — relative thermal index (UL 746B); the long-term thermal rating behind Appendix A.1's continuous-service column (D.4).
- **SDS** — safety data sheet.
- **SEBS / SBS** — styrenic block copolymers; the usual chemistry behind bare-"TPE" spools (§16.1).
- **Shore A / Shore D** — indentation-hardness scales for elastomers and semi-rigid plastics (§16.3).
- **TDS** — technical data sheet; the volume's Tier 1 source class (§1.3).
- **TMCD** — 2,2,4,4-tetramethyl-1,3-cyclobutanediol; the third monomer that makes Tritan a terpolymer (§2.1, §8.1).
- **TPA** — terephthalic acid, the aromatic diacid of the polyester family (§2.1, §8.1); ISO 18064 separately uses TPA for polyamide-block elastomers (§16.1) — an unavoidable collision the context resolves.
- **TSCA** — the US Toxic Substances Control Act; the statutory basis of the EPA DCM rule (Table 26.1).
- **UFP** — ultrafine particles (§5.1).
- **VFA** — vertical fine artifacts; the fine, regularly spaced vertical surface ripples classed as a motion-system/extrusion artifact in the troubleshooting dataset (D.1).
- **Vicat** — Vicat softening temperature; needle-penetration method, not interchangeable with HDT (§1.4).
- **VOC** — volatile organic compound (§5.1).
- **XY / Z** — in-plane vs across-layer print directions; the anisotropy axes (§1.4, §3.1).

### Appendix G — License and terms of use

This document is released under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International license (CC BY-NC-ND 4.0)**. The full legal text and the plain-language summary are published by Creative Commons at creativecommons.org/licenses/by-nc-nd/4.0/. The summary below states what that license means in practice; where this summary and the official license text differ, the official text governs.

**G.1 What you may do**

- **Download and keep it.** You may download this document, store it, and read it on any device, at no
cost.

- **Share it unchanged.** You may copy and redistribute the document in any medium or format — for
example, sharing the PDF with others, hosting it for free download, or passing a chapter to a colleague — provided what you share is unaltered. Creative Commons' own guidance treats sharing unaltered excerpts as within a NoDerivatives license (an unmodified excerpt is generally not an adaptation, and CC gives copying a chapter as a permitted example when the other license conditions are met); completeness is not a condition this license imposes.

- **Use it freely for your own work.** You may apply the information here to your own printing, calibration,
and material-selection decisions without restriction.

**G.2 Conditions and limits**

- **Attribution.** When you share the document, keep the author identifier ("hyiger") and this license notice
intact, and do not imply the author endorses you or your use of it.

- **NonCommercial.** You may not use the document, in whole or in part, for commercial purposes. It may
not be sold, bundled into a paid product or service, placed behind a paywall, or used primarily for commercial advantage or monetary compensation.

- **NoDerivatives.** If you remix, transform, adapt, or otherwise build upon the document, you may not
distribute the modified material. The line is alteration, not extent: redistributing unaltered portions with attribution and within the NonCommercial limit is sharing (per the Creative Commons FAQ, an unaltered excerpt used to illuminate an idea is generally not an adaptation), while rewording, recombining, or repackaging the content into a new work is an adaptation and may not be distributed. This summary adds no conditions of its own; where it and the official license text differ, the legal code governs. (Brief quotation for review, commentary, teaching, or similar purposes, where permitted by applicable copyright exceptions such as fair use or fair dealing, is unaffected by this license.)

**G.3 No warranty and limitation of liability** This document is provided **as-is and as-available**, for general informational and educational purposes only. To the fullest extent permitted by law, the author offers it with no warranties of any kind concerning the document — express, implied, statutory, or otherwise — including, without limitation, warranties of accuracy, completeness, fitness for a particular purpose, or absence of errors. This as-is/as-available disclaimer is part of the CC BY-NC-ND 4.0 license and is restated here for clarity.

3D printing involves high temperatures, moving machinery, electrical equipment, solvents, and material emissions. The processes, temperatures, chemicals, and settings described in this document carry real risk of personal injury, property damage, and equipment damage. Material data is summarized from manufacturer datasheets and other sources that change over time and may contain errors. **You are responsible for your own safety and for verifying any information before you rely on it.** Follow the safety data sheet and technical datasheet for your specific filament, the documentation for your specific hardware, and the chemical-handling and ventilation guidance appropriate to your workspace.

To the fullest extent permitted by applicable law, the author ("hyiger") accepts no liability for any loss, injury, or damage of any kind arising from the use of, or reliance on, this document or the information in it. Use of this document is entirely at your own risk.

**G.4 Trademarks and third-party material** Brand names, product names, company names, and standards designations in this document are the property of their respective owners and are used for identification and descriptive purposes only. Their use does not imply any affiliation with, sponsorship by, or endorsement from those owners. This license covers the text and original tables of this document; it does not grant any rights in third-party trademarks, datasheets, standards texts, or other referenced material, which remain governed by their own terms.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part XII — Cross-cutting workflows](FDM-Part-XII-Cross-cutting-workflows)

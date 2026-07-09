[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part III — Polyester Family

_The polyester fam­i­ly in FDM: PETG and PCTG, the gly­col-mod­i­fied copolyesters that dom­i­nate func­tion­al print­ing, and PET with its re­in­forced PET-CF and PET-GF grades._

### 7. PETG and the copolyester family

PETG (poly­eth­yl­ene tereph­tha­late gly­col-mod­i­fied) is the work­horse func­tion­al fil­a­ment: eas­i­er to print than ABS, tougher than PLA, chem­i­cal­ly re­sis­tant to a wider range of sol­vents than ei­ther, and avail­able from es­sen­tial­ly every fil­a­ment man­u­fac­tur­er at $15–25/kg. The copolyester fam­i­ly ex­tends be­yond strict PETG into mar­ket­ed-as-CPE, nGen, AthenaX, and t-glase vari­ants · all chemically related, all amorphous glycol-modified copolyesters.

#### 7.1 Chemistry

PETG is poly­eth­yl­ene tereph­tha­late (PET) with a frac­tion of the eth­yl­ene gly­col re­placed by 1,4-cy­clo­hex­anedimethanol (CHDM). When CHDM is less than 50 mol% of the diol frac­tion, the poly­mer is called PETG; the CHDM dis­rupts crys­talline pack­ing enough to keep the poly­mer amor­phous (no melt-driv­en crys­tal­liza­tion, no Schlieren tex­ture, full op­ti­cal trans­paren­cy in clear grades) while leav­ing the PET-class ten­sile en­ve­lope in­tact. East­man (Eas­t­ar, Am­pho­ra) and SK Chem­i­cals (Sky­green) are the major brand­ed base resins, with Sky­green prob­a­bly the largest by fil­a­ment vol­ume; un­brand­ed copolyesters fill the lower price tier.

#### 7.2 Property envelope

| **Property** | **Typical PETG** | **Notes** |
| --- | --- | --- |
| **Density (g/cm<sup>3</sup>)** | 1.23–1.27 | Pigment-dependent |
| **T<sub>g</sub>(°C)** | 75–80 | Service ceiling (amorphous; annealing does not raise it) |
| **T<sub>m</sub>(°C)** | n/a | No true T<sub>m</sub> - amorphous; print 230-250 |
| **HDT @ 0.45 MPa (°C)** | 70–75 | Filament-form value |
| **Tensile strength @ yield (MPa)** | 40–50 | ISO 527, XY |
| **Tensile modulus (GPa)** | 1.9–2.1 |  |
| **Elongation @ break (%)** | 8–25 | Brand-dependent; tough grades higher |
| **Notched Izod (kJ/m<sup>2</sup>)** | 4–8 | About 2× PLA |
| **Saturated moisture absorption (%)** | 0.2–0.4 | Cosmetic effect on prints |
| **Optical clarity** | good | Clear grades 85–90% transmittance |
| **UV stability** | moderate | Months outdoor; pigments help |

<sub><em>Table 7.1 — PETG typ­i­cal prop­er­ty en­ve­lope. Brand-to-brand vari­a­tion is ap­prox­i­mate­ly ±15% on ten­sile and ±50% on elon­ga­tion.</em></sub>
#### 7.3 Process parameters

Noz­zle 230–250 °C (some im­pact-mod­i­fied grades up to 260 °C), bed 80–90 °C, part cool­ing 30–60% (lower than PLA, high­er than ABS), brim rec­om­mend­ed for parts over 60 mm in long­est di­men­sion. Pres­sure ad­vance brack­et typ­i­cal­ly 0.030–0.060. Max vol­u­met­ric flow 10–14 mm<sup>3</sup>/s on stan­dard ho­tends. PETG is sticky in melt and tends to over-ad­here to smooth PEI: glue stick on glass, or PVP coat­ing, or ac­cept re­duced bed tem­per­a­ture on tex­tured PEI to pre­vent sheet dam­age on part re­moval.

#### 7.4 Variants and the broader copolyester family

**Tough PETG / PETG+ / co-PETG**: im­pact-mod­i­fied grades from Poly­mak­er (Poly­Max PETG), Fiber­l­ogy, and oth­ers; elon­ga­tion pushed to 100%+ at mod­est ten­sile sac­ri­fice. PolyMax PETG in particular approaches PCTG behavior without being labeled as such; the high-CHDM characterization is an inference from its property envelope, as Polymaker's current public documentation does not disclose the CHDM content. **nGen, CPE, CPE+ (Amphora-based)**: East­man Am­pho­ra copolyester grades mar­ket­ed under var­i­ous pro­pri­etary names; func­tion­al­ly sim­i­lar to PETG with slight­ly high­er T<sub>g</sub> and toughness. **t-glase, PETT**: Taulman's high-clarity copolyester; sold as “100% re­cy­clable” though local in­fra­struc­ture rarely sup­ports it. **AthenaX** (FormFutura): positioned in the FormFutura X-line as a step above ApolloX (ASA) and TitanX (ABS); FormFutura identifies it as PCTG (AthenaX GF10 is PCTG + 10% glass fiber), and the property envelope matches.

#### 7.5 Application fit

PETG is the right choice for: func­tion­al pro­to­types that need tough­ness PLA lacks, parts that see oc­ca­sion­al bumps but not sus­tained im­pact, trans­par­ent en­clo­sures (in clear grades), in­door me­chan­i­cal parts that see ser­vice up to 60 °C, parts re­quir­ing food-con­tact com­pat­i­bil­i­ty at the resin level (not the print­ed sur­face). It is _not_ the right choice for: parts that see re­peat­ed drops or im­pact load­ing (use PCTG or PC blend), parts above 70 °C ser­vice (T<sub>g</sub> ceil­ing), out­door UV ex­po­sure ex­ceed­ing a few months (use ASA), or pre­ci­sion-fit as­sem­blies where the high­er mois­ture sen­si­tiv­i­ty and shrink­age vari­abil­i­ty mat­ter.

### 8. PCTG — deep dive

PCTG oc­cu­pies a use­ful niche be­tween PETG and PC. The head­line me­chan­i­cal sig­na­ture is a two-to-three-fold im­prove­ment in print­ed notched im­pact strength over PETG — typ­i­cal Izod val­ues of 8-24 kJ/m<sup>2</sup> vs PETG's 4-8 kJ/m<sup>2</sup> while shar­ing the same pro­cess­ing en­ve­lope; the order-of-mag­ni­tude gap (≈93 vs ≈7 kJ/m<sup>2</sup>) is a mold­ed-resin fig­ure that print­ed parts do not re­al­ize. Where PETG loses en­er­gy to crack prop­a­ga­tion, PCTG ab­sorbs it in plas­tic de­for­ma­tion. The cost is a $10–15/kg pre­mi­um over PETG and (more im­por­tant­ly) the fact that not every spool mar­ket­ed as “PCTG” uses the same base resin.

#### 8.1 Polymer chemistry: CHDM, TMCD, and the Tritan caveat

PCTG is built on the same TPA + gly­col-mix back­bone as PETG, but with CHDM above 50 mol% of the diol frac­tion. The dom­i­nant CHDM rais­es T<sub>g</sub> mod­est­ly (85–95 °C vs PETG's 75–80), elim­i­nates crys­tallini­ty com­plete­ly (full trans­paren­cy, no Schlieren scat­ter­ing), and pro­duces the notched-im­pact tough­ness step-up. One di­acid (TPA) and three diols de­fine the com­po­si­tion­al space:

| **Monomer** | **Role in the polymer** | **Effect when dominant** |
| --- | --- | --- |
| **Terephthalic acid (TPA)** | Aromatic diacid backbone | Stiffness, UV absorption, hydrolytic anchor |
| **Ethylene glycol (EG)** | Linear short diol | Promotes crystallinity; PET-like packing |
| **1,4-cyclohexanedimethanol (CHDM)** | Bulky cycloaliphatic diol | Disrupts crystallinity; raises T<sub>g</sub> and toughness |
| **2,2,4,4-tetramethyl-1,3-cyclobutanediol (TMCD)** | Rigid cyclic diol; Tritan-specific | Further raises T<sub>g</sub>; improves hydrolytic stability |

<sub><em>Table 8.1 — The com­po­si­tion­al build­ing blocks of the PETG–PCTG–Tri­tan fam­i­ly.</em></sub>

East­man Tri­tan (the resin be­hind most pre­mi­um “PCTG” fil­a­ments) is tech­ni­cal­ly a ter­poly­mer of TPA + CHDM + TMCD — not strict­ly PCTG. The TMCD ring lifts T<sub>g</sub> and hy­drolyt­ic sta­bil­i­ty be­yond what TPA + CHDM alone pro­duces, which is why East­man mar­kets Tri­tan as a poly­car­bon­ate sub­sti­tute in dish­ware ap­pli­ca­tions. Fil­a­ments built on Tri­tan-class resins (3D-Fuel Pro PCTG, the legacy Essentium PCTG, some Spectrum and Fiberlogy grades) should be ex­pect­ed to out­per­form pure TPA-CHDM PCTG on the tem­per­a­ture and hy­drol­y­sis axes; the con­verse is that not every fil­a­ment sold as “PCTG” is the same poly­mer. The fil­a­ment TDS rarely iden­ti­fies the un­der­ly­ing resin grade.

#### 8.2 Reference property envelope: Eastman Tritan TX1001 (resin)

The val­ues below are from the East­man TX1001 TDS. These are test-bar val­ues, not print­ed-part val­ues; print­ed me­chan­i­cal en­ve­lope runs 10–30% below the ten­sile and mod­u­lus num­bers here, with notched Izod the most sen­si­tive to layer-bond­ing qual­i­ty.

| **Property** | **Method** | **Value** |
| --- | --- | --- |
| **Specific gravity** | ASTM D792 | 1.18 |
| **Tensile stress @ yield (MPa)** | ISO 527 | 43 |
| **Tensile strength @ break (MPa)** | ISO 527 | 58 |
| **Elongation @ break (%)** | ISO 527 | 185 |
| **Tensile modulus (MPa)** | ISO 527 | 1,548 |
| **Flexural modulus (MPa)** | ISO 178 | 1,495 |
| **Flexural strength (MPa)** | ISO 178 | 59 |
| **Izod, notched @ 23 °C (kJ/m<sup>2</sup>)** | ISO 180 | 93 |
| **Izod, notched @ -40 °C (kJ/m<sup>2</sup>)** | ISO 180 | 20 |
| **Rockwell hardness (R scale)** | ASTM D785 | 112 |
| **Total light transmittance (%)** | ASTM D1003 | 90 |
| **Haze (%)** | ASTM D1003 | <1 |
| **HDT @ 0.455 MPa (°C)** | ASTM D648 | 99 |
| **HDT @ 1.82 MPa (°C)** | ASTM D648 | 85 |
| **Mold shrinkage (in/in)** | ASTM D955 | 0.005–0.007 |
| **Drying schedule** | — | 88 °C, 4–6 h |
| **Melt processing range (°C)** | — | 260–282 |

<sub><em>Table 8.2 — East­man Tri­tan TX1001 resin TDS. Note the gap be­tween resin HDT (99 °C) and typ­i­cal fil­a­ment HDT (~76 °C) — primarily a base-resin difference (generic CHDM-rich copolyester ~76 °C vs TMCD-containing Tritan 99 °C), compounded by printability-tuned additive packages; see Table 8.3.</em></sub>

#### 8.3 Filament-form property envelope (representative brands)

| **Property** | **Spectrum Premium** | **Fiberlogy PCTG** | **FormFutura AthenaX** | **Tritan TX1001 (resin)** |
| --- | --- | --- | --- | --- |
| **Density (g/cm<sup>3</sup>)** | 1.23 | ~1.23 | ~1.23 | 1.18 |
| **Tensile @ yield (MPa)** | 44 | — | 44 | 43 |
| **Tensile @ break (MPa)** | 46 | — | 44 | 58 |
| **Elongation @ break (%)** | 220 | — | 220 | 185 |
| **Flexural strength (MPa)** | 60 | — | — | 59 |
| **Flexural modulus (MPa)** | 1,600 | — | — | 1,495 |
| **Notched Izod (kJ/m<sup>2</sup>) *** | 93 | ~90 | — | 93 |
| **HDT @ 0.455 MPa (°C)** | 76 | 76 | — | 99 |
| **HDT @ 1.82 MPa (°C)** | 64 | — | — | 85 |
| **Vicat softening (°C)** | 88 | — | — | — |
| **Rockwell R hardness** | 105 | — | — | 112 |

<sub><em>Table 8.3 — PCTG fil­a­ment prop­er­ty en­ve­lope by brand. Dash­es in­di­cate val­ues not pub­lished. The fil­a­ment-vs-resin HDT gap most plau­si­bly re­flects base-resin choice (gener­ic CHDM-rich PCTG HDT ~76 °C vs TMCD-con­tain­ing Tri­tan 99 °C) plus print­abil­i­ty-tuned ad­di­tive pack­ages; HDT is mod­u­lus-gov­erned and large­ly in­sen­si­tive to layer-bond qual­i­ty. * Notched-Izod fig­ures are resin-basis TDS val­ues; print­ed PCTG spec­i­mens run far lower.</em></sub>
#### 8.4 Chemical and environmental resistance

PCTG is mod­er­ate­ly polar and re­sis­tant to most non-polar sol­vents, di­lute min­er­al acids, salt so­lu­tions, and aliphat­ic oils. It is at­tacked by strong bases, con­cen­trat­ed min­er­al acids, ke­tones (ace­tone, MEK), chlo­ri­nat­ed sol­vents (DCM, chlo­ro­form), and many aro­mat­ic sol­vents (toluene, xy­lene). The CHDM/TMCD-rich back­bone gives PCTG a real step up over PETG against acids, al­co­hols, and de­ter­gents — 3D-Fuel pub­lish­es chem­i­cal-re­sis­tance ratio (CRR) data claim­ing 1.5–2× PCTG ad­van­tage over PETG across most clean­er and oil ex­po­sures.

| **Class** | **Examples** | **PCTG behavior** |
| --- | --- | --- |
| **Mineral acids, dilute** | 10% HCl, 10% H2SO4 | Resistant; no swelling at RT |
| **Mineral acids, conc.** | Conc. HCl, HNO3, H2SO4 | Attacked; ester hydrolysis at elevated T |
| **Strong bases** | NaOH, KOH | Slow saponification; avoid chronic exposure |
| **Aliphatic hydrocarbons** | Hexane, mineral oil, kerosene | Resistant |
| **Alcohols** | IPA, ethanol, methanol | Resistant; cosmetic crazing under load |
| **Ketones** | Acetone, MEK | Attacked; softening, crazing, dissolution |
| **Esters** | Ethyl acetate, butyl acetate | Attacked; not useful for vapor smoothing |
| **Chlorinated solvents** | DCM, chloroform, TCE | Strongly attacked; lab handling only |
| **Aromatic solvents** | Toluene, xylene | Attacked; surface softening |
| **Aqueous detergents** | Dishwasher cycles | Excellent (Tritan target application) |
| **Fuels** | Gasoline, diesel | Marginal; both PETG/PCTG swell over time |
| **UV exposure** | Outdoor sun | Better than PLA/PETG; pigment-dependent |

<sub><em>Table 8.4 — PCTG chem­i­cal com­pat­i­bil­i­ty. Tri­tan-class grades carry hy­drolyt­ic-sta­bil­i­ty mar­ket­ing claims sup­port­ed by East­man's dish­wash­er test data.</em></sub>
#### 8.5 Brand landscape

| **Brand** | **Product** | **$/kg** | **Notable** |
| --- | --- | --- | --- |
| **3D-Fuel** | Pro PCTG | ~30 | Tritan-based; broad colors; ReFuel (regrind) variant |
| **Spectrum** | Premium PCTG | ~25 | Well-documented TDS; full CF and GF variants |
| **Fiberlogy** | PCTG | ~30 | Pure TR (food-contact) clear; CF and GF variants |
| **FormFutura** | AthenaX | ~30 | Positioned in X-line alongside ApolloX (ASA), TitanX (ABS) |
| **Essentium / Vision Miner** | PCTG | ~45 | Legacy listing: Essentium exited filament production in the Nexa3D restructuring; 3D-Fuel took over its PCTG line |
| **American Filament** | PCTG | ~25 | US; food-contact clear and basic colors |
| **Nobufil** | PCTG | ~30 | Austrian; smaller catalog; color-focused |
| **Tangled Filament** | PCTG (preorder) | ~22 | Aggressive price target ($13/kg eventual) |
| **Polymaker** | PolyMax PETG | ~22 | _Marketed as PETG;_ property envelope near PCTG; CHDM content undisclosed |

<sub><em>Table 8.5 — PCTG brand land­scape (early 2026). Prices are typ­i­cal 1 kg / 1.75 mm re­tail, ex­pect ±15% drift. Polymaker PolyMax PETG is included because its property envelope sits adjacent to PCTG; the high-CHDM reading is inference from behavior rather than a Polymaker disclosure, and the product is nominally still PETG.</em></sub>

#### 8.6 Reinforced and specialty grades

**PCTG-CF (typ­i­cal­ly 10% chopped CF).** Ref­er­ence val­ues from Spec­trum PCTG CF10: ten­sile yield 70 MPa (+59% vs the same ven­dor's un­filled PCTG), elon­ga­tion @ break 5% (-98% on that same comparison basis), notched Izod 4 kJ/m<sup>2</sup>, HDT @ 0.455 MPa 78 °C (+3%). Because im­pact data is strongly test-method and specimen-basis dependent, compare the CF and un­filled grades only against the same ven­dor's TDS or an identical printed-coupon test. The CF gives strength and stiff­ness but trades away the head­line im­pact tough­ness; PCTG-CF be­haves more like PETG-CF or short-fiber nylon than un­filled PCTG. Use for stiff, di­men­sion­al­ly sta­ble fix­tures and brack­ets, not im­pact-load­ed parts. Hard­ened noz­zle manda­to­ry.

**PCTG-GF (typ­i­cal­ly 10% GF).** Sim­i­lar trade as CF, slight­ly less stiff, lighter color (white/translu­cent matte). 3D-Fuel, Spec­trum, and Fiber­l­ogy offer 10% GF grades. Pro­cess­ing win­dow match­es CF close­ly. Ag­gres­sive dry­ing be­cause fiber sur­face area in­creas­es mois­ture up­take.

**Tri­tan-based grades.** Where a ven­dor spec­i­fies Tri­tan resin (or the prop­er­ty en­ve­lope strong­ly im­plies it: notched Izod >15 kJ/m<sup>2</sup>, HDT >80 °C, <1% haze), ex­pect bet­ter dish­wash­er/hot-fluid be­hav­ior, marginal­ly bet­ter UV, and a small ($3-7/kg) price pre­mi­um. For re­peat­able food-con­tact or med­i­cal-ad­ja­cent work, Tri­tan-based PCTG is the de­fen­si­ble choice.

**Re­cy­cled / Re­Fu­el.** 3D-Fuel's Re­Fu­el Pro PCTG is built from re­grind. Me­chan­i­cal en­ve­lope is es­sen­tial­ly in­dis­tin­guish­able from vir­gin Pro PCTG on ten­sile and im­pact; color is not selectable — the mixed reclaim feedstock yields a variable tone from gray-white to near-black that shifts batch to batch — and diameter tolerance is the same ±0.02 mm. Use­ful for jigs and pro­to­typ­ing where the re­cy­cled story mat­ters and color flex­i­bil­i­ty doesn't.

#### 8.7 Print process and calibration

| **Parameter** | **Range** | **Notes** |
| --- | --- | --- |
| **Nozzle (°C)** | 250–280 | Vendors split: Spectrum 250–270; 3D-Fuel 260–280; Fiberlogy 250–270 |
| **Bed (°C)** | 70–90 | PEI smooth/textured; glue stick on glass; PVP coating |
| **Chamber** | open or passively warm | No active heating required |
| **Part cooling fan (%)** | 30–60 | Lower than PLA, higher than ABS; 100% acceptable on small features |
| **Print speed (mm/s)** | 40–80 body / 30–50 wall | High melt strength tolerates fast moves; stringing increases |
| **Max volumetric flow (mm<sup>3</sup>/s)** | 8–12 | 20+ on high-flow hotends (CHT, Bambu HF); always calibrate |
| **Retraction (direct drive)** | 0.6–1.2 mm @ 30–45 mm/s |  |
| **Retraction (Bowden)** | 3–6 mm @ 30–45 mm/s |  |
| **Pressure advance** | 0.03–0.06 | 3D-Fuel Pro PCTG calibrated at 0.053 in author's testing (see Appendix B) |
| **XY shrinkage compensation** | 0.2–0.5% | User reports of 2–2.5% scaling are inconsistent with amorphous shrinkage physics; likely calibration error (over-extrusion, hole compensation), not material shrinkage |
| **Drying** | 65–70 °C, 4–6 h | Required for transparent prints; resin TDS spec is 88 °C |

<sub><em>Table 8.6 — PCTG start­ing print pa­ram­e­ters (0.4 mm noz­zle). Per-spool cal­i­bra­tion manda­to­ry; the Spec­trum-vs-3D-Fuel tem­per­a­ture split re­flects real com­po­si­tion dif­fer­ences.</em></sub>
#### 8.8 Slicer-level cautions specific to PCTG

- **Avoid grid in­fill.** Grid lines cross with­in the same layer, drag­ging the noz­zle through ex­trud­ed ma­te­ri­al twice and
de­posit­ing PCTG on the noz­zle until it even­tu­al­ly drops onto the part. 3D-Fuel's pub­lished process pro­files over­ride the typ­i­cal slicer de­fault to cubic or gy­roid for ex­act­ly this rea­son.

- **Dis­able avoid_cross­ing_perime­ters when it produces artifacts.** Some PCTG/PETG users have reported travel-path artifacts in recent slicer builds when this option is enabled; because the behavior is version- and model-specific, treat this as a troubleshooting switch rather than a universal rule.

- **Watch top-sur­face dish­ing.** On low-den­si­ty sparse in­fill (≤15%) thin top surfaces can pull down between infill lines
as PCTG cools — same mechanism as the PP-CF dishing issue in §11.6, just less severe. Use 6–8 top lay­ers, 20–25% cubic in­fill, or both.

- **Multi-ma­te­ri­al with PETG and PLA.** PCTG bonds well to PETG; pair freely in multi-ma­te­ri­al prints. PCTG bonds
poor­ly to PLA — use­ful as a re­lease in­ter­face for PLA sup­ports, de­lib­er­ate­ly. Purge vol­umes be­tween PCTG and PETG can be lower than the typ­i­cal slicer de­fault.

#### 8.9 Application fit

**Choose PCTG when:** im­pact load­ing or drop sur­vival mat­ters (tool hous­ings, drone bod­ies, RC parts, lab equip­ment); duc­tile fail­ure mode is re­quired (liv­ing hinges, snap-fits with more than a few cy­cles, clips, latch­es); op­ti­cal clar­i­ty mat­ters (light pipes, trans­par­ent en­clo­sures, fluid sight glass­es, op­ti­cal mock­ups — trans­mit­tance com­pa­ra­ble to PETG clear, with lower haze (<1%) in Tri­tan-class grades); food and drink­ing-water con­tact at the resin level (Tri­tan car­ries FDA 21 CFR food-con­tact com­pli­ance and NSF/ANSI 51/61 at the resin level, ver­i­fy per-fil­a­ment ad­di­tives); cold-weath­er tough­ness (PCTG re­tains use­ful notched Izod at -40 °C where PETG em­brit­tles).

**Do not choose PCTG when:** heat above ~80 °C is in scope (use PC, PC-CF, ASA, or PPA); long-term out­door UV (use ASA); wear sur­faces under slid­ing load (use POM, PEEK, or iglidur); sol­vent smooth­ing is part of the work­flow (no com­mon work­shop sol­vent works on PCTG); low­est-cost pro­to­typ­ing (PETG saves $10–20/kg with com­pa­ra­ble print­abil­i­ty).

#### 8.10 Post-processing

| **Method** | **PCTG suitability** | **Notes** |
| --- | --- | --- |
| **Sanding (dry/wet)** | Good | Wet sand 320 -> 800 -> 1500 for matte; keep moving, keep wet |
| **Mechanical polishing** | Good | After 2000 grit, plastic polish or buffing for near-transparent on clear grades |
| **Acetone vapor smoothing** | Not effective | Attacks but doesn't flow; produces degraded matte surface |
| **Ethyl acetate vapor smoothing** | Marginal | Better than acetone; PCTG response is inconsistent |
| **MEK or DCM smoothing** | Possible / hazardous | DCM dissolves; both require fume hood |
| **Heat-gun smoothing** | Possible | Brief distant passes melt a thin surface skin; easy to overshoot |
| **2K epoxy coating (XTC-3D)** | Excellent | Reliable smooth surface; adds layer thickness |
| **Painting** | Good | Sand to 320; plastic-bonding primer (SEM, Bulldog); then topcoat |
| **Annealing** | Limited gain | Amorphous; no crystallization; small stress-relief gain |
| **Threading / tapping** | Excellent | Ductility holds threads better than PETG |
| **Gluing** | Good | CA for fast; Loctite Plastic Bonder for structural |

<sub><em>Table 8.7 — Post-pro­cess­ing op­tions for PCTG. The chem­i­cal re­sis­tance that makes PCTG ser­vice-friend­ly also lim­its the sol­vent-smooth­ing work­flow.</em></sub>
#### 8.11 Open questions and honest uncertainty

**Resin iden­ti­ty is rarely dis­closed.** Most fil­a­ment TDSs iden­ti­fy the ma­te­ri­al as “PCTG” with­out nam­ing the resin. Whether any given spool is Tri­tan, gener­ic East­man PCTG (Eas­t­ar se­ries), SK Sky­green or a Chi­nese copolyester ma­te­ri­al­ly af­fects per­for­mance — and is gen­er­al­ly only in­fer­able from price and prop­er­ty en­ve­lope.

**Z-di­rec­tion val­ues are large­ly un­pub­lished.** Ven­dors pub­lish XY ten­sile and Izod; Z val­ues can be 15–40% lower. En­gi­neer­ing de­sign re­quires brack­et test­ing on the ac­tu­al ma­chine.

**UV field-life data is sparse.** “UV re­sis­tant” on a TDS rarely comes with hours of QUV ex­po­sure or color-shift data. Out­door ser­vice life claims should be test­ed, not trust­ed.

**Food-con­tact com­pli­ance does not trans­fer to print­ed parts.** Resin cer­ti­fi­ca­tions (FDA 21 CFR, NSF 51, NSF 61) apply to the resin as mold­ed. FDM layer lines har­bor bac­te­ria and con­tam­i­na­tion from ho­tend residues; for re­peat­ed-use food con­tact, coat or seal. Fil­a­ment-level cer­ti­fi­ca­tions typ­i­cal­ly cover the resin plus ad­di­tives — not the print­ed sur­face.

In­de­pen­dent third-party test cov­er­age of PCTG re­mains thin rel­a­tive to PLA and PETG. Cross-brand im­pact and ten­sile com­par­isons under uni­form print con­di­tions re­main the largest open em­pir­i­cal gap for this ma­te­ri­al.

### 9. PET and reinforced PET grades

Poly­eth­yl­ene tereph­tha­late is the par­ent polyester of the fam­i­ly this Part cov­ers: PETG and PCTG are both gly­col-mod­i­fied de­scen­dants of PET, en­gi­neered specif­i­cal­ly to de­feat the prop­er­ty that makes un­mod­i­fied PET awk­ward to print. That makes PET worth a chap­ter of its own — not be­cause plain PET fil­a­ment is com­mon (it is not), but be­cause un­der­stand­ing why it is un­com­mon ex­plains the en­tire copolyester cat­e­go­ry, and be­cause the two re­in­forced grades that _are_ print­able in prac­tice, PET-CF and PET-GF, be­have un­like any­thing else in Part III.

#### 9.1 Chemistry: the parent polyester

PET is the con­den­sa­tion poly­mer of tereph­thal­ic acid (TPA) and eth­yl­ene gly­col (EG) — a rigid aro­mat­ic diacid joined to a short, reg­u­lar two-car­bon diol. The reg­u­lar­i­ty is the point: an un­branched, sym­met­ric back­bone packs read­i­ly into crys­talline do­mains. PET is there­fore a strong­ly semi-crys­talline poly­mer, with a melt­ing tran­si­tion near 250–260 °C and a glass tran­si­tion near 70–80 °C. In its crys­talline form it is the ma­te­ri­al of drink bot­tles, polyester fiber, and ther­mo­formed pack­ag­ing — strong, stiff, chem­i­cal­ly durable, and in­ex­pen­sive at in­dus­tri­al scale.

That same crys­tallini­ty is what makes PET dif­fi­cult as an FDM feed­stock. A poly­mer that crys­tal­lizes read­i­ly also crys­tal­lizes _un­even­ly_ dur­ing the rapid, di­rec­tion­al cool­ing of fused-fil­a­ment de­po­si­tion: crys­talline and amor­phous re­gions form at dif­fer­ent rates in dif­fer­ent parts of the bead, they have dif­fer­ent den­si­ties, and the re­sult­ing dif­fer­en­tial shrink­age drives warp­ing, poor layer reg­is­tra­tion, and opac­i­ty. PETG and PCTG exist to solve ex­act­ly this. Sub­sti­tut­ing some of the eth­yl­ene gly­col with the bulky, ring-shaped cy­clo­hex­anedimethanol (CHDM) dis­rupts the back­bone reg­u­lar­i­ty enough that the poly­mer can no longer crys­tal­lize on FDM timescales — it stays amor­phous, prints pre­dictably, and fin­ish­es clear. PETG is the gly­col-mod­i­fied grade; PCTG is the high­er-CHDM grade with greater tough­ness. Both trade PET's crys­talline stiff­ness and tem­per­a­ture re­sis­tance for print­abil­i­ty.

One point of vo­cab­u­lary is worth set­tling here, be­cause it caus­es re­cur­ring con­fu­sion. PLA is also a polyester — Part II cov­ers it as its own fam­i­ly — so a read­er is en­ti­tled to ask why it is not sim­ply fold­ed into this Part. The an­swer is that “polyester” names a bond, not a be­hav­ior: any poly­mer whose back­bone is built from ester link­ages qual­i­fies. PET, PETG, and PCTG are _aro­mat­ic_ copolyesters — their stiff­ness and ther­mal re­sis­tance come from the ben­zene ring in the tereph­thal­ic-acid unit. PLA is an _aliphat­ic_ polyester, built from lac­tic-acid units with no aro­mat­ic ring at all. That sin­gle struc­tural dif­fer­ence cas­cades into ev­ery­thing a prac­ti­tion­er cares about: PLA is bio-de­rived, prints cold, bare­ly warps, and soft­ens well below 60 °C, where­as the aro­mat­ic PET fam­i­ly prints hot, is hy­gro­scop­ic, and holds its shape far high­er. Group­ing by print­ing be­hav­ior — PLA in Part II, the aro­mat­ic copolyesters in Part III — is there­fore more use­ful to the read­er than group­ing by the shared ester bond, even though the lat­ter is the stricter chem­i­cal tax­on­o­my.

#### 9.2 Why plain PET is uncommon as a filament

Un­mod­i­fied PET is sold as fil­a­ment only rarely, and it is worth being ex­plic­it about why rather than treat­ing it as a rou­tine op­tion. Three fac­tors com­pound. First, the crys­tal­liza­tion be­hav­ior above: a part can warp, de­lam­i­nate, or fin­ish cloudy de­pend­ing on cool­ing his­to­ry, and the cool­ing his­to­ry is hard to con­trol across a whole print. Sec­ond, PET is ag­gres­sive­ly hy­gro­scop­ic and must be print­ed dry — wet PET hy­drol­y­ses at melt tem­per­a­ture, and chain scis­sion per­ma­nent­ly low­ers the molec­u­lar weight, so a poor­ly dried spool yields brit­tle parts no print set­ting can re­cov­er. Third, PETG al­ready oc­cu­pies the niche plain PET would fill: it is eas­i­er to print, near­ly as strong, clear­er, and costs no more. For an un­re­in­forced polyester, there is lit­tle prac­ti­cal rea­son to choose PET over PETG, and the mar­ket re­flects that. Where PET earns its place is re­in­forced — and there the cal­cu­lus changes com­plete­ly.

#### 9.3 Reinforced grades: PET-CF and PET-GF

Adding chopped car­bon fiber (PET-CF) or short glass fiber (PET-GF) to a PET ma­trix does some­thing more use­ful than sim­ply stiff­en­ing it. The fibers act as nu­cle­ation sites and as a phys­i­cal brake on shrink­age: they give crys­tal­liza­tion a con­trolled, dis­trib­uted set of start­ing points and they me­chan­i­cal­ly re­strain the ma­trix as it cools, so the dif­fer­en­tial-shrink­age warp­ing that plagues un­filled PET is sub­stan­tial­ly sup­pressed. The re­in­force­ment that is added for stiff­ness also hap­pens to fix PET's core print­abil­i­ty prob­lem. The re­sult is a pair of fil­a­ments that are stiffer and more di­men­sion­al­ly sta­ble than PETG, with a use­ful­ly high­er ser­vice tem­per­a­ture, and that print with far less drama than un­filled PET ever would.

**PET-CF** is the stiffer of the two and the lighter rel­a­tive to PET-GF. Chopped car­bon fiber rais­es mod­u­lus sharply; it also rais­es the com­pound's den­si­ty slight­ly over the base resin, since car­bon fiber is denser than PET — but the in­crease is far small­er than the glass-fiber equiv­a­lent, which is why PET-CF parts come out lighter than PET-GF parts of the same ge­om­e­try. Parts are dark grey to black with a matte fin­ish, di­men­sion­al­ly sta­ble, and well suit­ed to jigs, fix­tures, and struc­tural brack­ets where rigid­i­ty mat­ters more than im­pact tough­ness. As with every car­bon-filled fil­a­ment, the trade is abra­sion: a hard­ened or wear-re­sis­tant noz­zle is manda­to­ry, and the head­line im­pact tough­ness drops well below that of un­filled PETG — PET-CF be­haves like a stiff, brit­tle com­pos­ite, not a duc­tile poly­mer. **PET-GF** trades some of that stiff­ness for a tougher, less brit­tle fail­ure mode and a lower price; glass-filled parts are typ­i­cal­ly white or translu­cent-matte. Both grades are hy­gro­scop­ic and fiber-re­in­forced fil­a­ments take up mois­ture faster than their base resin be­cause the fiber–ma­trix in­ter­face of­fers ad­di­tion­al sur­face area — dry­ing is not op­tion­al.

| **Property** | **PETG (reference)** | **PET-CF** | **PET-GF** |
| --- | --- | --- | --- |
| **Reinforcement** | none (amorphous) | chopped carbon fiber | short glass fiber |
| **Stiffness** | baseline | much higher | higher |
| **Impact toughness** | high (ductile) | low (brittle composite) | moderate |
| **Dimensional stability** | good | excellent | excellent |
| **Service temperature** | baseline | higher than PETG | higher than PETG |
| **Nozzle** | brass acceptable | hardened mandatory | hardened mandatory |
| **Typical appearance** | clear / tinted | matte black / grey | white / matte |

<sub><em>Table 9.1 — Re­in­forced PET grades against PETG as the fa­mil­iar ref­er­ence point. The col­umns are qual­i­ta­tive by de­sign: pub­lished datasheet val­ues for PET-CF and PET-GF vary wide­ly be­tween ven­dors be­cause fiber load­ing, fiber length, and base-resin grade are all un­con­trolled vari­ables, and a fil­a­ment-level num­ber is not por­ta­ble be­tween brands. Treat the table as a di­rec­tion-of-ef­fect guide and cal­i­brate against the spe­cif­ic spool in hand.</em></sub>
#### 9.4 Print process

The re­in­forced PET grades print hot­ter than PETG and de­mand the same dis­ci­pline as any fiber-filled en­gi­neer­ing fil­a­ment: dry the spool, fit a hard­ened noz­zle, and cal­i­brate rather than trust the datasheet. The worked fig­ures below are from a cal­i­brat­ed Fiberon PET-GF15 pro­file on a Core One with a 0.4 mm hard­ened (E3D Di­a­mond­back) noz­zle, and are of­fered as a con­crete, re­pro­ducible start­ing point rather than a uni­ver­sal spec­i­fi­ca­tion — a dif­fer­ent PET-GF spool, or a PET-CF grade, will need its own cal­i­bra­tion pass.

| **Parameter** | **Fiberon PET-GF15 (calibrated)** | **Notes** |
| --- | --- | --- |
| **Nozzle temperature** | 290 °C | hotter than PETG; the glass loading raises melt viscosity |
| **Nozzle** | 0.4 mm hardened (E3D Diamondback) | mandatory for any fiber-filled grade |
| **Part cooling** | fans off | cooling promotes uneven crystallization and weakens layer bonds |
| **Extrusion multiplier** | ~0.96 | calibrated by single-wall measurement, not assumed |
| **Pressure advance** | ~0.040 (starting value) | stored in the filament profile; tune per machine |
| **Drying** | mandatory before printing | fiber interface accelerates moisture uptake |

<sub><em>Table 9.2 — A cal­i­brat­ed PET-GF15 process pro­file (Core One, 0.4 mm hard­ened noz­zle). The ex­tru­sion-mul­ti­pli­er and pres­sure-ad­vance val­ues are the re­sult of the stan­dard cal­i­bra­tion work­flow — tem­per­a­ture tower, vol­u­met­ric-flow ceil­ing, ex­tru­sion mul­ti­pli­er by sin­gle-wall mea­sure­ment, then pres­sure ad­vance — not datasheet fig­ures. Fans-off is de­lib­er­ate: like the semi-crys­talline en­gi­neer­ing fil­a­ments, re­in­forced PET bonds lay­ers bet­ter and warps less with­out part cool­ing.</em></sub>

Two process points carry over from the rest of Part III. Bed ad­he­sion is straight­for­ward — the polyester chem­istry grips PEI well, as it does for PETG and PCTG — but the high­er noz­zle tem­per­a­ture and the ab­sence of part cool­ing make a clean first layer and a sta­ble cham­ber more im­por­tant than they are for plain PETG. And the abra­sion cau­tion is not ne­go­tiable: a brass noz­zle will mea­sur­ably wear with­in a sin­gle large PET-CF or PET-GF print, after which ex­tru­sion con­sis­ten­cy de­grades.

#### 9.5 Application fit

**Choose PET-CF when:** the part is a jig, fix­ture, or struc­tural brack­et where stiff­ness and di­men­sion­al sta­bil­i­ty are the pri­or­i­ty and im­pact load­ing is not; weight mat­ters; and a hard­ened noz­zle is avail­able. **Choose PET-GF when:** the same stiff­ness-and-sta­bil­i­ty re­quire­ment ap­plies but the part may see im­pact or han­dling stress, where PET-GF's less brit­tle fail­ure mode is worth the mod­est loss of rigid­i­ty, and where cost is a con­sid­er­a­tion. **Choose plain PETG or PCTG in­stead when:** the part needs duc­til­i­ty, op­ti­cal clar­i­ty, or food-con­tact com­pli­ance, or when a hard­ened noz­zle is not avail­able — the re­in­forced PET grades give up all of those. **Reach past PET en­tire­ly when:** the ser­vice tem­per­a­ture or chem­i­cal de­mands ex­ceed what a re­in­forced polyester de­liv­ers, at which point the polyamide and poly­car­bon­ate fam­i­lies in the Parts that fol­low are the right place to look.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part II — PLA Family](FDM-Part-II-PLA-Family)  ·  [Part IV — Styrenics Family ›](FDM-Part-IV-Styrenics-Family)

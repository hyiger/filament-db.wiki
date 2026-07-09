[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part V — Polyolefins

_Polypropy­lene — the sec­ond-most-pro­duced com­mod­i­ty plas­tic in the world and the hard­est com­mod­i­ty poly­mer to print on con­sumer FDM hard­ware — and the small­er poly­eth­yl­ene niche. The defin­ing chal­lenges are low-sur­face-en­er­gy bed ad­he­sion and high crys­tal­liza­tion shrink­age; the fixes are ded­i­cat­ed PP-coat­ed build sheets and fiber re­in­force­ment._

### 11. Polypropylene (PP) — deep dive

Polypropy­lene is a poly­olefin com­mod­i­ty poly­mer with glob­al pro­duc­tion around 80 mil­lion tonnes an­nu­al­ly (2024) — sec­ond only to poly­eth­yl­ene. The bulk is con­sumed in in­jec­tion mold­ing and ex­tru­sion: pack­ag­ing, au­to­mo­tive in­te­ri­or trim, tex­tiles, con­sumer prod­ucts. The prop­er­ty set that drives its in­dus­tri­al dom­i­nance — low den­si­ty (0.90–0.91 g/cm<sup>3</sup>, lower than every other major ther­mo­plas­tic), high chem­i­cal re­sis­tance, high fa­tigue re­sis­tance, low water ab­sorp­tion, food-con­tact com­pli­ance, and easy re­cy­cla­bil­i­ty — also makes it at­trac­tive for 3D print­ing. The same prop­er­ty set, how­ev­er, makes PP ac­tive­ly hos­tile to layer-by-layer ex­tru­sion.

Three con­straints dom­i­nate PP process de­sign re­gard­less of brand. First, nei­ther PEI nor glass nor pow­der-coat­ed build plates ad­here to PP with­out an in­ter­me­di­ate layer; this layer is ei­ther a ded­i­cat­ed PP-on-PP plate, polypropy­lene pack­ing tape, or a PP-spe­cif­ic ad­he­sive. Sec­ond, fiber-filled grades re­quire a hard­ened or wear-re­sis­tant noz­zle with­out ex­cep­tion. Third, part cool­ing must be min­i­mized for layer ad­he­sion; PP does not tol­er­ate the ag­gres­sive cool­ing pro­files rou­tine for PLA and PETG. The ma­te­ri­als sci­ence lit­er­a­ture has spent the bet­ter part of a decade chip­ping away at these is­sues, pri­mar­i­ly by adding glass or car­bon fiber and by de­vel­op­ing PP-spe­cif­ic bed ad­he­sion chem­istry.

#### 11.1 Homopolymer vs copolymer

Com­mer­cial PP falls into two broad cat­e­gories. **Ho­mopoly­mer PP** is pure propy­lene chains; stiffer, high­er ten­sile strength, more crys­talline, brit­tle at low tem­per­a­tures, warps ag­gres­sive­ly. **Copoly­mer PP** — ei­ther ran­dom copoly­mer with a few per­cent eth­yl­ene dis­trib­uted along the chain, or im­pact copoly­mer (block or het­eropha­sic) with a dis­crete eth­yl­ene-propy­lene rub­ber phase — trades some stiff­ness and crys­tallini­ty for great­ly im­proved im­pact per­for­mance (es­pe­cial­ly below 0 °C) and some­what bet­ter print­abil­i­ty.

Most suc­cess­ful 3D print­ing PP grades are copoly­mers: 3DX­Tech Car­bonX PP+CF, Braskem FL900PP, and the en­gi­neer­ing-grade Fiber­l­ogy and Recreus prod­ucts are all ex­plic­it­ly built on PP copoly­mer ma­tri­ces. Pure ho­mopoly­mer PP is rare in the con­sumer FFF mar­ket be­cause the el­e­vat­ed warp ten­den­cy makes large parts ef­fec­tive­ly un­print­able on most hard­ware.

#### 11.2 Filament variants

| **Variant** | **Typical loading** | **Position** |
| --- | --- | --- |
| **Unfilled PP** | 0% | Highest elongation (>100%); living hinges, watertight containers; hardest to print |
| **PP-GF** | 15–30% glass fiber | Most common engineering grade; warp largely tamed; cost-effective |
| **PP-CF** | 15–30% chopped CF (often recycled) | Highest stiffness and lowest dimensional change; matte black; abrasive |
| **PP-Talc / mineral** | 20–40% talc/CaCO3 | Common in injection-molded grades, rarely compounded into filament; reduces shrinkage less effectively than fiber and adds little stiffness per loading |
| **Recycled PP / R PP** | 100% PCR/PIR | Fiberlogy R PP; Braskem FL900PP-CF (100% recycled CF feedstock); property envelope matches virgin |

<sub><em>Table 11.1 — PP fil­a­ment vari­ants. Fiber re­in­force­ment is the prin­ci­pal lever for print­abil­i­ty; CF and GF each have ap­pli­ca­tion-driv­en trade-offs.</em></sub>
#### 11.3 Property envelope

| **Property** | **Unfilled PP** | **PP-GF (15–30%)** | **PP-CF (15–30%)** |
| --- | --- | --- | --- |
| **Density (g/cm<sup>3</sup>)** | 0.90–0.91 | 1.05–1.15 | 0.91–1.00 |
| **Tensile strength, XY (MPa)** | 15–25 | 30–50 | 25–45 |
| **Tensile modulus, XY (GPa)** | 1.0–1.4 | 2.0–3.0 | 2.0–6.5 |
| **Elongation @ break (%)** | 100–600 | 3–10 | 3–6 |
| **Flexural modulus (GPa)** | 0.8–1.2 | 2.0–3.0 | 1.8–3.5 |
| **Charpy notched (kJ/m<sup>2</sup>)** | 5–15 | 7–12 | 10–15 |
| **HDT @ 0.45 MPa (°C)** | 85–100 | 115–140 | 115–160 |
| **HDT @ 1.80 MPa (°C)** | 55–75 | 90–115 | 95–120 |
| **Shore D** | 65–72 | 67–72 | 60–65 |
| **Moisture absorption (%)** | <0.05 | 0.05–0.15 | <0.05 |
| **Interlayer adhesion (MPa)** | 10–15 | 15–20 | 10–15 |
| **Volumetric shrinkage tendency** | high (warps) | low | very low |
| **Living-hinge capable** | yes | no | no |
| **Hardened nozzle required** | no | yes | yes |

<sub><em>Table 11.2 — PP prop­er­ty en­ve­lope by vari­ant. HDT fig­ures should be read cau­tious­ly: the 158 °C value quot­ed for some PP-CF grades at 0.45 MPa is con­sis­tent with the test method but does not mean the part is func­tion­al under sustained load at that tem­per­a­ture. Un­filled PP is creep-limited near 60–70 °C; fiber-filled PP can retain short-term stiffness at higher HDT test temperatures, but continuous service still depends on load, time, fiber orientation, and the specific compound. The modulus upper bound reflects Braskem FL900PP-CF (~6.4 GPa printed); most 15–30% PP-CF grades sit at 2–4 GPa.</em></sub>

**Chem­i­cal re­sis­tance is where PP gen­uine­ly ex­cels.** Across ven­dor data and the pub­lished lit­er­a­ture, PP demon­strates re­sis­tance to di­lute and con­cen­trat­ed acids (acetic, boric, hy­drochlo­ric, phos­phor­ic, sul­fu­ric), hy­drox­ide bases (am­mo­ni­um, sodi­um, potas­si­um, bar­i­um, mag­ne­sium, cal­ci­um), most alcohols, polar organic solvents (acetone, ethanol, methyl ethyl ketone), salt solutions, and water up to 80 °C. PP is degraded by strong oxidizers (concentrated nitric acid, chromic acid, hot sulfuric acid above 60%), and aromatic and chlorinated hydrocarbons swell PP, increasingly at elevated temperature.

#### 11.4 The printability problem

**Why PP warps.** PP is semi-crys­talline with a melt­ing tran­si­tion near 160 °C and crys­tal­liza­tion onset be­tween 110 and 130 °C on cool­ing. Linear shrinkage from melt to room temperature is on the order of 1.5–2.5%, compared with about 0.4% for amorphous polymers like PETG. Layer-by-layer ac­cu­mu­la­tion in an FFF print con­cen­trates this in-plane shrink­age at part edges. The prob­lem com­pounds with part di­men­sion: a 20 mm cube prints fine; the same ge­om­e­try scaled to 200 mm ex­hibits enough cu­mu­la­tive shrink­age force at the cor­ners to over­come any stan­dard bed ad­he­sion. Glass and car­bon fiber re­duce in-plane shrink­age by one-half to two-thirds, which is the struc­tural rea­son fiber-filled PP prints with­out an en­clo­sure while un­filled PP often can­not.

**Why PP doesn't stick to PEI.** Bed ad­he­sion is in­ter­fa­cial wet­ting plus in­ter­molec­u­lar at­trac­tion. PEI has sur­face en­er­gy ~40 mN/m and de­pends on polar in­ter­ac­tions to grip amor­phous poly­mers; PP is a non-polar poly­olefin with sur­face en­er­gy ~30 mN/m and can­not present polar groups for those in­ter­ac­tions. The interface develops essentially no adhesive bond. Prac­ti­cal ad­he­sion so­lu­tions all use PP-on-PP self-ad­he­sion: a polypropy­lene sur­face on the bed, bed tem­per­a­ture soft enough to fuse the sur­face PP into the print's first layer, then cool­ing for re­lease.

**How reinforcement fixes the shrinkage problem.** Fibers don't crys­tal­lize, so they re­duce vol­u­met­ric shrink­age pro­por­tion­al to load­ing. Fibers align with ex­tru­sion di­rec­tion dur­ing print­ing and phys­i­cal­ly con­strain ma­trix shrink­age an­iso­trop­i­cal­ly — less in the print di­rec­tion, more per­pen­dic­u­lar. A 30% glass-load­ed PP ex­hibits per­haps one-third the lin­ear shrink­age of un­filled PP in the print di­rec­tion. Suf­fi­cient for en­clo­sure-free print­ing of mod­er­ate-size parts. Does not change sur­face en­er­gy: bed ad­he­sion strat­e­gy is iden­ti­cal to un­filled PP.

#### 11.5 Brand landscape

**Prusa­ment PP Car­bon Fiber**

Man­u­fac­tured by Prusa Poly­mers, Czech Re­pub­lic; car­bon fiber re­cy­cled from man­u­fac­tur­ing waste and end-of-life CF com­pos­ites. Den­si­ty 0.91 g/cm<sup>3</sup>, 0.03% 24-hour mois­ture ab­sorp­tion, HDT 158 °C / 115 °C (at 0.45 and 1.80 MPa). Tensile yield 27.3 ± 0.7 MPa horizontal (XY), 30.7 ± 0.3 MPa "vertical" (XZ specimen orientation, not Z interlayer loading — true Z interlayer adhesion is 13 ± 1 MPa per the same TDS); modulus 2.1 / 2.5 GPa; Charpy un­notched 19 kJ/m<sup>2</sup>. 650 g spools. Print at 270 ± 10 °C noz­zle, 85 ± 10 °C bed, <=40 mm/s, fan off, ex­tru­sion mul­ti­pli­er 1.09. Prusa PP sheet rec­om­mend­ed; PEI smooth + PP pack­ing tape is the doc­u­ment­ed al­ter­na­tive. No en­clo­sure re­quired.

**Prusa­ment PP Glass Fiber**

Glass-fiber sib­ling of PP-CF. Den­si­ty 1.12 g/cm<sup>3</sup>, MFR 14.7 g/10 min, HDT 138.3 / 112.6 °C, ten­sile yield 40.3 / 48.8 MPa hor­i­zon­tal/ver­ti­cal, mod­u­lus 2.1 / 2.5 GPa, Charpy un­notched 17.6 / 26.9 kJ/m<sup>2</sup>. 850 g spools, nat­u­ral color only. Print at 245 ± 10 °C, 95 ± 10 °C bed, <=50 mm/s, ex­tru­sion mul­ti­pli­er 1.03, in­fill/perime­ter over­lap 15% (no­tably lower than the 40% used for PP-CF). PP sheet, hard­ened noz­zle. PP-GF is the stiffer, high­er-HDT, lower-cost choice with­in the Prusa­ment PP fam­i­ly.

**Braskem FL900PP fam­i­ly**

Braskem is the largest poly­olefins pro­duc­er in the Amer­i­c­as and the pri­ma­ry sup­pli­er of base PP resin to mul­ti­ple fil­a­ment com­pounders. The FL900PP-CF flag­ship is 100% re­cy­cled car­bon fiber. Tensile modulus approximately 6× unfilled PP (~6.4 GPa printed); printed tensile strength ~41 MPa (roughly 2× unfilled). 700 g spools. Prod­uct line also in­cludes FL100PP (un­filled pro­to­typ­ing), FL105PP (high fa­tigue), FL500PP-GF (glass fiber); pel­let prod­ucts GR100PP and GR105PP for FGF. Braskem's pub­lished case study on a drone arm doc­u­ments 37% mass re­duc­tion vs the fac­to­ry part with 63% stress re­duc­tion at im­pact and ~4% im­proved flight time — one of the few pub­licly avail­able per­for­mance bench­marks for any PP-CF prod­uct.

**3DX­Tech Car­bonX PP+CF**

Man­u­fac­tured in Grand Rapids, Michi­gan. Spe­cial­ty PP copoly­mer ma­trix re­in­forced with high-mod­u­lus chopped CF. 3DX­Tech holds a patent-pend­ing for­mu­la­tion claim around im­proved ther­mal prop­er­ties and low shrink­age vs com­peti­tor PP-CF. 750 g spools (vol­ume of a 1 kg ABS/ASA spool due to den­si­ty). Rec­om­mend­ed layer height 60% of noz­zle di­am­e­ter, hard floor 0.25 mm; below this, fiber-load­ed melt back-pres­sure caus­es jams and fil­a­ment-drive grind­ing.

**Fil­la­men­tum PP 2320**

In­dus­tri­al-grade un­filled PP. Den­si­ty 0.96 g/cm<sup>3</sup> (above typ­i­cal un­filled PP, sug­gest­ing min­er­al con­tent), MFR 7.4 g/10 min. Ten­sile strength 23 MPa, elon­ga­tion 20%, mod­u­lus 1400 MPa, Charpy un­notched 184 kJ/m<sup>2</sup> (con­sis­tent with im­pact-mod­i­fied copoly­mer). Print at 225–245 °C, 90–105 °C bed, 20–40 mm/s, brim re­quired, Magi­goo PP rec­om­mend­ed. 600 g spools, nat­u­ral/black/white. Doc­u­men­ta­tion is ex­plic­it: _“print­ing with polypropy­lene is ex­treme­ly de­mand­ing and re­quires pre­cise prepa­ra­tion.”_ Food-con­tact dec­la­ra­tions on re­quest. Ser­vice range -40 to 100 °C; mar­ket­ed for or­tho­pe­dic braces among other ap­pli­ca­tions.

**Fiber­l­ogy PP and R PP**

Vir­gin Fiber­l­ogy PP and 100% re­cy­cled R PP using PCR/PIR feed­stock. Den­si­ty 1.05 g/cm<sup>3</sup> (filler con­tent be­yond base copoly­mer), ten­sile 14 MPa, mod­u­lus 700 MPa, elon­ga­tion >100%. Di­am­e­ter tol­er­ance ±0.02 mm. Print 220–250 °C noz­zle, bed not strict­ly re­quired when using pack­ing tape (most users 80–100 °C). 0.75 kg and 2.5 kg spools.

**Form­Fu­tu­ra Cen­taur PP**

Nat­u­ral vari­ant is food-con­tact com­pli­ant, dish­wash­er safe, mi­crowave­able. Den­si­ty 0.9 g/cm<sup>3</sup>, elon­ga­tion >600% (one of the high­est pub­lished for any PP fil­a­ment). Wa­ter­tight sin­gle-wall print­ing ex­plic­it­ly sup­port­ed. 500 g spools, 1.75 and 2.85 mm. Rec­om­mend­ed 200–240 °C noz­zle. The un­usu­al elon­ga­tion makes Cen­taur a strong choice for liv­ing hinges and vase-mode con­tain­ers where wall flex­i­bil­i­ty is a de­sign fea­ture.

**PP­print P-fil­a­ment 721**

Ger­many; polypropy­lene spe­cial­ist. P-fil­a­ment 721 ex­trudes at only 200–220 °C — the low­est tem­per­a­ture win­dow of any com­mer­cial PP fil­a­ment. The in­tend­ed work­flow uses PP­print sub­strates: P-sur­face 141 (PP ad­he­sion film), P-ad­he­sive 220 (at­tach­ment), P-roller 621 (in­stall). Prints re­lease by heat­ing the bed to 110 °C. Bed runs cold (20 °C steady-state, 50–70 °C first layer) dur­ing print­ing, de­fer­ring heat to part re­moval — this avoids the long-soak warp prob­lem Braskem doc­u­ments at high­er bed tem­per­a­tures. P-fil­a­ment 721 is bio­com­pat­i­ble per DIN EN ISO 10993-5; the print­abil­i­ty-op­ti­mized for­mu­la­tion is not FDA food-con­tact com­pli­ant. PP­print also pro­duces P-sup­port 279, a ded­i­cat­ed PP-com­pat­i­ble break­away sup­port — im­por­tant since most gen­er­al-pur­pose sup­ports don't ad­here to PP at all.

**Ul­ti­Mak­er PP, Recreus PP3D / PP-GF, gener­ic / Sunlu / Yousu**

**Ul­ti­Mak­er PP**: 500 g spools, 2.85 mm only, nat­u­ral color, de­signed pri­mar­i­ly for the Ul­ti­Mak­er print­er ecosys­tem. Print 220–240 °C / 80–100 °C, fan 50%. NFC ver­i­fi­ca­tion and pre-built slicer pro­files are the ecosys­tem value; price-per-kg un­fa­vor­able out­side that ecosys­tem. **Recreus PP3D and PP-GF** (Spain): PP-GF de­vel­oped with Rep­sol; stan­dard PP-GF en­ve­lope. 0.4–0.6 mm noz­zles, hard­ened steel min­i­mum, 0.2 mm layer height op­ti­mal. His­tor­i­cal Recreus PP shipped with a ded­i­cat­ed PP ad­he­sive for PEI bed use as low as 40 °C — the cold-bed ap­proach later re­fined by PP­print. **Gener­ic / Sunlu / Yousu / Ery­one / Iemai**: Chi­nese un­filled PP at rough­ly half the named-brand price points. Sunlu PP com­mu­ni­ty-re­port­ed cal­i­bra­tion: noz­zle 220 °C, bed 60 °C, EM 1.04, PP sheet manda­to­ry, fan off, brim, avoid_cross­ing_perime­ters dis­abled. Ad­e­quate for pro­to­typ­ing; not for doc­u­ment­ed me­chan­i­cal per­for­mance or batch con­sis­ten­cy.

#### 11.6 Print parameters (consolidated)

| **Parameter** | **Unfilled PP** | **PP-GF** | **PP-CF** |
| --- | --- | --- | --- |
| **Nozzle (°C)** | 200–245 | 230–260 | 240–280 (Braskem 240–260; Prusament 260–280) |
| **Bed (°C)** | 20–100* | 85–105 | 75–95 |
| **Print speed (mm/s)** | 20–50 | 30–60 | 30–50 |
| **First-layer speed (mm/s)** | 10–20 | 15–25 | 15–25 |
| **Part cooling fan (%)** | 0–50 (UltiMaker: 50) | 0 | brand-split: Prusament 0 (bridges 100); Braskem 50–100 |
| **Layer height (mm)** | 0.15–0.30 | 0.20–0.32 | 0.25–0.32 |
| **Wall count** | 3–5 | 3–4 | 3–4 |
| **Extrusion multiplier** | 1.00–1.05 | 1.00–1.05 | 1.05–1.10 |
| **Retraction (DD, mm)** | 1–2 | 1–2 | 0.8–1.5 |
| **Retraction (Bowden, mm)** | 4–6 | 3–5 | 3–5 |
| **Brim** | required | recommended | recommended |
| **Enclosure** | beneficial | optional | not required |
| **Chamber temp (°C)** | 25–50 | 25–50 | ambient |
| **Nozzle hardness** | brass OK | hardened | hardened |
| **Drying** | no | per TDS | per TDS |

<sub><em>Table 11.3 — PP start­ing print pa­ram­e­ters. *Un­filled-PP bed tem­per­a­ture is dic­tat­ed by the ad­he­sion strat­e­gy: PP pack­ing tape works at 80–100 °C; the cold-bed ap­proach uses a 20 °C steady-state bed; the his­tor­i­cal Recreus work­flow used 40 °C on PEI with PP glue. Drying guidance is formulation-specific for PP-GF and PP-CF: some brands specify 60–80 °C for 4–6 h, while others explicitly do not require drying.</em></sub>

Fan strategy is brand-split rather than universal: Prusament PP-CF specifies fan off — PP's narrow window between crystallization onset and the temperature at which subsequent layers fuse means aggressive cooling produces visible layer separation — while Braskem FL900PP-CF specifies 50–100% fan and UltiMaker PP runs 50%; follow the spool TDS. Walls 3–5 perime­ters to com­pen­sate for mod­est in­ter­lay­er strength (Prusa­ment PP-CF TDS: in­ter­lay­er ad­he­sion 13 ± 1 MPa vs bulk fil­a­ment ten­sile of 21 MPa). Top-sur­face dish­ing on sparse in­fill is a known fail­ure mode — switch from gy­roid to cubic at 20–25% den­si­ty and in­crease top lay­ers to 6–8.

#### 11.7 Bed adhesion strategies (PP-specific)

Bed ad­he­sion is the sin­gle most im­por­tant vari­able in suc­cess­ful PP print­ing. Every suc­cess­ful ap­proach presents a polypropy­lene-com­pat­i­ble sur­face for the print to grip — PEI, glass, and pow­der-coat­ed steel will not hold PP by them­selves.

**PP-coat­ed print sheets.** Pow­der-coat­ed PP build sheets are the clean­est and most re­pro­ducible ap­proach. The Prusa­ment-brand­ed PP sheet (de­signed for the stan­dard spring-steel mag­net­ic bed for­mat) and PP­print's P-sur­face 141 are the most wide­ly-dis­trib­uted op­tions. De­grease with IPA, place on the mag­net­ic bed, print. Bed 85–95 °C. Re­moval on cool-down; no residue. The sheet is a con­sum­able that tol­er­ates many prints be­fore re­place­ment. PP­print's sys­tem spec­i­fies cold-bed op­er­a­tion: PP film with self-ad­he­sive back­ing or P-ad­he­sive 220, in­stalled with P-roller 621, bed at 20 °C steady-state and heat­ed to 110 °C at end of print for re­lease. Third-party PP stick­ers in stan­dard build-plate sizes are wide­ly avail­able from on­line ven­dors.

**PP pack­ing tape.** The orig­i­nal com­mu­ni­ty so­lu­tion and still the most cost-ef­fec­tive. Stan­dard PP-based pack­ing tape (Tesa, 3M, Scotch) ap­plied to clean glass or PEI presents a PP sur­face; the acrylic ad­he­sive holds it to the bed. Bed 80–100 °C, re­moval easy on cool-down. Draw­backs: ap­pli­ca­tion time on a 250 mm bed, and tape ad­he­sive trans­fers to the bed (ace­tone re­moves it; ace­tone grad­u­al­ly at­tacks PEI if re­peat­ed). For users who switch be­tween PP and other ma­te­ri­als, pack­ing tape on a ded­i­cat­ed glass bed is clean­er than tape on PEI.

**Magi­goo PP and Magi­goo PP-GF.** Liq­uid ad­he­sive specif­i­cal­ly for­mu­lat­ed for PP, ap­plied to clean glass, PEI, Build­Tak, pow­der-coat­ed, or Kap­ton. Spread even­ly with the bot­tle's spring-load­ed nib, cover the print area, brief dry. Bed 85–100 °C. Cleanup with water (water-sol­u­ble). Magi­goo PP-GF is the stronger for­mu­la­tion for glass-filled PP and warp-prone un­filled-PP ge­ome­tries with sharp cor­ners or long flat sec­tions. Com­mu­ni­ty con­sen­sus across major FDM fo­rums: the Magi­goo PP fam­i­ly is the most re­li­able ad­he­sive op­tion for dif­fi­cult PP prints, es­pe­cial­ly com­bined with a PP sheet for re­dun­dan­cy.

**What does not work.** Di­rect print­ing of PP on bare PEI, glass, mir­ror, Build­Tak, FR-4/G10, or pow­der-coat­ed steel does not ad­here. Gener­ic PVA glue stick is too thin and too polar. Hair­spray and acrylic-based ad­he­sives are sim­i­lar­ly in­ad­e­quate. IPA clean­ing, es­sen­tial for other ma­te­ri­als, does not help PP ad­he­sion — the con­trol­ling fac­tor is sur­face chem­istry, not con­tam­i­na­tion. PP-sheet man­u­fac­tur­ers gen­er­al­ly rec­om­mend soap and warm water over IPA for clean­ing the PP sheet it­self, be­cause soap residue does not in­ter­fere with PP-on-PP ad­he­sion.

#### 11.8 Post-processing and chemical compatibility

PP can­not be vapor-smoothed: acetone, MEK, ethyl acetate, IPA, ethanol, and methanol leave PP unaffected at room temperature, while aromatic (toluene) and chlorinated (DCM) solvents merely swell it without dissolving it (§11.3). The chem­i­cal re­sis­tance that drives PP's ap­pli­ca­tions fore­clos­es most post-pro­cess­ing. Prac­ti­cal op­tions are me­chan­i­cal: wet sand­ing (220, 400, 600, 1000 grit) for matte fin­ish; razor and ro­tary tools for sup­port re­moval. Wet over dry to min­i­mize air­borne par­ti­cles (res­pirable glass and CF frag­ments are doc­u­ment­ed haz­ards). PP softens and smears readily under friction heat — it melts near 160 °C and conducts heat poorly, so the sanding interface heats fast; keep power-tool speeds low, use light pressure, and prefer wet sanding, the same gumming failure mode as PLA and PETG.

Paint­ing and glu­ing are the prin­ci­pal lim­i­ta­tions. Stan­dard ad­he­sives (CA, epoxy, polyurethane) bond poor­ly be­cause they can­not wet the low-en­er­gy sur­face. So­lu­tions: flame treat­ment (propane torch pass­es ox­i­dize the sur­face and raise en­er­gy from 30 to 50–55 mN/m); coro­na treat­ment for pro­duc­tion vol­umes; PP-spe­cif­ic primers (3M 4298UV, Loc­tite 770) fol­lowed by cyanoacry­late. 2K epoxy and XTC-3D coat­ings ad­here mod­est­ly bet­ter than un­treat­ed di­rect ad­he­sives but still ben­e­fit from sur­face ac­ti­va­tion. Me­chan­i­cal in­ter­lock­ing (snap fits, dove­tails, thread­ed in­serts) is usu­al­ly more re­li­able than chem­i­cal bond­ing for PP as­sem­blies.

#### 11.9 Multi-material and dual-hotend considerations

Multi-ma­te­ri­al print­ers that share a sin­gle noz­zle (sin­gle-ex­trud­er MMU sys­tems) or that op­er­ate two ho­tends in a sin­gle en­clo­sure (dual-ho­tend, IDEX) face the same con­straint: the cham­ber tem­per­a­ture and bed tem­per­a­ture must be com­pat­i­ble with every fil­a­ment load­ed in the print. Sev­er­al print­er man­u­fac­tur­ers pub­lish ex­plic­it com­pat­i­bil­i­ty cat­e­gories at slice time; the un­der­ly­ing physics is the same re­gard­less of which print­er en­forces it. **PP, PP-CF, and PP-GF are medi­um-tem­per­a­ture** ma­te­ri­als in these schemes, along­side HIPS, PE, PE-CF, EVA, and PHA. High-tem­per­a­ture fil­a­ments (ABS, ASA, PC, PA, PA-CF, PA-GF, PA6-CF, PET-CF, PPS, PPS-CF, PPA-CF, PPA-GF, ABS-GF) are generally poor PP partners unless the specific materials and chamber profile are validated, because the chamber and bed temperatures required for the engineering material can degrade or warp the PP. Low-tem­per­a­ture fil­a­ments (PLA, PETG, PETG-CF, TPU, PVA, BVOH, PCTG) can be mixed with PP with care­ful cham­ber tem­per­a­ture man­age­ment to avoid soft­en­ing the low-temp ma­te­ri­al. (Note that the classic HIPS-supports-ABS workflow of Chapter 10 is, under these slicer-enforced schemes, a cautioned high/medium pairing: it works because HIPS tolerates ABS's chamber and bed temperatures, not because the two share a temperature class.)

**Sup­port in­ter­faces.** PP's poor ad­he­sion to other ma­te­ri­als makes it an ex­cel­lent break­away sup­port in­ter­face in some pair­ings; in the re­verse di­rec­tion, PCTG and HIPS can serve as break­away in­ter­faces for PP. PP­print's P-sup­port 279 is a ded­i­cat­ed PP-com­pat­i­ble break­away sup­port that pairs with P-fil­a­ment 721. **Multi-ma­te­ri­al buf­fer sys­tems**: long multi-curve fil­a­ment paths in fil­a­ment buf­fers (AMS-style en­clo­sures, MMU buf­fers, side-mount­ed spool hold­ers with PTFE rout­ing) in­crease re­trac­tion-in­duced string­ing and fil­a­ment drag, both of which PP tol­er­ates poor­ly. Fiber-filled PP can wear in­ter­nal buf­fer com­po­nents on sys­tems not de­signed for abra­sive ma­te­ri­als; check that the buf­fer sys­tem doc­u­men­ta­tion lists fiber-filled ma­te­ri­al sup­port be­fore run­ning PP-CF or PP-GF through it.

#### 11.10 Application selection guide

| **Application** | **Recommended grade** | **Rationale** |
| --- | --- | --- |
| **Living hinges, snap-fit lids** | Unfilled PP copolymer | Only unfilled PP retains >100% elongation for repeated flex |
| **Chemical containers, lab equipment** | PP-GF or PP-CF | Chemical resistance from base; fiber for dimensional stability |
| **Drone airframes, RC aircraft** | PP-CF | Lowest density of any structural FFF filament; impact-resistant |
| **Watertight bottles, single-wall** | Unfilled PP (Centaur, UltiMaker, Fillamentum) | Translucency and food contact possible; single-wall vase mode reliably watertight |
| **Automotive trim, under-hood (non-engine)** | PP-GF or PP-CF | Thermal stability adequate; chemical resistance to oils, fuels, cleaners |
| **Orthotics, prosthetics** | PPprint 721, Fillamentum 2320 | Biocompatible (PPprint), food-contact (Fillamentum); flexibility for wearable |
| **Tooling, fixtures, jigs** | PP-CF or PP-GF | Cost-effective alternative to PA-CF or PC; lighter than ABS/PETG fixtures |
| **Electrical insulation** | Unfilled PP | High dielectric strength; low water absorption; low cost |
| **High-temperature structural (>90 °C)** | Not recommended | PP HDT misleading; creep above 70 °C; switch polymer family |

<sub><em>Table 11.4 — PP ap­pli­ca­tion se­lec­tion. The right PP vari­ant de­pends pri­mar­i­ly on whether flex­i­bil­i­ty (forces un­filled) or di­men­sion­al sta­bil­i­ty (forces fiber-filled) is the bind­ing con­straint.</em></sub>
### 12. Polyethylene (PE) and other polyolefins

Poly­eth­yl­ene as an FDM fil­a­ment is a much small­er mar­ket than polypropy­lene. The fun­da­men­tal is­sues are sim­i­lar — low sur­face en­er­gy, high crys­tal­liza­tion shrink­age — and the so­lu­tions are sim­i­lar (PE-on-PE build sur­faces, fiber re­in­force­ment) but the com­mer­cial fil­a­ment op­tions are sparse. HDPE in par­tic­u­lar has been his­tor­i­cal­ly dif­fi­cult in FFF due to warp­ing and void­ing; pub­lished work demon­strates pa­ram­e­ter strate­gies to im­prove me­chan­i­cal per­for­mance and sur­face qual­i­ty, but the prac­ti­cal re­al­i­ty is that PE is rarely the right an­swer when PP is also avail­able.

#### 12.1 HDPE (high-density polyethylene)

Spec­trum Fil­a­ments of­fers HDPE specif­i­cal­ly as a fil­a­ment; Braskem FL300PE is an­oth­er doc­u­ment­ed op­tion. Den­si­ty ~0.95 g/cm<sup>3</sup>, T<sub>m</sub> ~130 °C, Vicat ~125 °C. Print at 210–230 °C ex­tru­sion tem­per­a­ture. Bed ad­he­sion fol­lows PP-class strate­gies: PE-coat­ed sheet, pack­ing tape, or spe­cial­ty ad­he­sive. Chem­i­cal re­sis­tance is ex­cel­lent (sim­i­lar en­ve­lope to PP); UV re­sis­tance is poor with­out car­bon-black load­ing; food con­tact com­pli­ance de­pends on the spe­cif­ic grade.

#### 12.2 PE filament applications

Wa­ter­tight con­tain­ers, chem­i­cal bot­tles, fuel-re­sis­tant com­po­nents (PE swells less than PP in aliphat­ic hy­dro­car­bons), pipe fit­tings as func­tion­al pro­to­types. PE is the ob­vi­ous choice where PP-grade chem­istry is want­ed but the ap­pli­ca­tion ben­e­fits from PE's spe­cif­ic re­sis­tance pro­file — typically food and water containers in cold-chain applications, parts needing low-temperature toughness, or specific media where PE's environmental-stress-cracking resistance is the better fit. For most ap­pli­ca­tions where the user is con­sid­er­ing PE, PP is the prac­ti­cal de­fault; PE is a small-niche ma­te­ri­al.

#### 12.3 Other polyolefins: EVA, COC, COP

**EVA** (eth­yl­ene-vinyl ac­etate) ap­pears in some flex­i­ble-foam fil­a­ment nich­es; it bridges into TPU territory; Chapter 16 mentions it only in passing, and no mainstream FDM EVA filament exists. **Cyclic olefin copoly­mer (COC)** and **cyclic olefin poly­mer (COP)** are clear, low-mois­ture-ab­sorp­tion poly­mers used in med­i­cal and op­ti­cal ap­pli­ca­tions; avail­able as fil­a­ment from a few spe­cial­ty ven­dors but es­sen­tial­ly ab­sent from the con­sumer mar­ket. Both are amor­phous, print at 240–280 °C, and re­quire PEI or poly­olefin-com­pat­i­ble bed strate­gies de­pend­ing on the spe­cif­ic grade.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part IV — Styrenics Family](FDM-Part-IV-Styrenics-Family)  ·  [Part VI — Polyamides ›](FDM-Part-VI-Polyamides)

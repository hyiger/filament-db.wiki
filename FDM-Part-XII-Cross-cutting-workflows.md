[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part XII — Cross-cutting workflows

_Ma­te­ri­al se­lec­tion, cal­i­bra­tion, bed ad­he­sion, multi-ma­te­ri­al print­ing, post-pro­cess­ing, cost/pro­cure­ment, and tri­bo­log­i­cal fil­a­ments — seven syn­the­sis chap­ters that con­sol­i­date the per-poly­mer guid­ance scat­tered through Parts II–XI into sin­gle-pur­pose ref­er­ences. Read these once after the poly­mer chap­ters; re­turn to them as work­flow ques­tions arise._

### 22. Material selection decision framework

Poly­mer se­lec­tion is the en­gi­neer­ing de­ci­sion that con­strains every down­stream choice on a print — process pa­ram­e­ters, hard­ware, post-pro­cess­ing, cost, and ul­ti­mate­ly ser­vice per­for­mance. The frame­work below is constraint-first: identify the hard requirements, intersect the candidate polymer sets, then refine by cost, printability, and available hardware. When two poly­mers tie on the bind­ing con­straint, pick the cheap­er or more print­able one — the vol­ume's chap­ters cover when the sec­ond-tier choice is the right one to spend on.

#### 22.1 The four decision axes

**Ser­vice tem­per­a­ture** is the first fil­ter. The poly­mer's glass tran­si­tion (for amor­phous poly­mers) or melt­ing/crys­tal­liza­tion en­ve­lope (for semi-crys­talline) sets a hard ceil­ing on con­tin­u­ous-load ser­vice: amorphous parts loaded above T<sub>g</sub> creep; for semi-crystalline polymers the ceiling is set by HDT and creep, typically far below T<sub>m</sub> — use the continuous-service column in Appendix A.1. **Me­chan­i­cal char­ac­ter** is the sec­ond fil­ter: stiff­ness vs tough­ness vs flex­i­bil­i­ty. Most FDM poly­mers are stiff (PLA, PETG, PC, ny­lons, PPA-CF); a mi­nor­i­ty are tough (PCTG, PC blend, PA12, PEBA); a few are flex­i­ble (TPU, TPEE, PEBA). **En­vi­ron­ment** is the third fil­ter: UV ex­po­sure, chem­i­cal con­tact, mois­ture, fuels, food con­tact, bio­com­pat­i­bil­i­ty. **Cost and print­abil­i­ty** are the fourth fil­ter — usu­al­ly a tie-break­er rather than a pri­ma­ry con­straint, but de­ci­sive when the ap­pli­ca­tion has no spe­cial re­quire­ment on the other three axes.

#### 22.2 Decision walkthrough

The se­quence below an­swers "which poly­mer" by elim­i­na­tion. Evaluate all constraints that apply, mark every yes answer, then intersect the candidate sets. If only one hard constraint applies, the listed set is the starting answer; if none apply, use the default-tier choices at the end.

| **Step** | **Question** | **If yes** -> | **If no** -> |
| --- | --- | --- | --- |
| **1** | Does the part need to be flexible (Shore D < 70)? | TPU, TPEE, PEBA, foaming elastomer (Ch 16) | Continue to step 2 |
| **2** | Does the part see continuous service above 150 °C? | PPS-CF up to ~180 °C; above that, PAEK or outsource (Ch 18–19) | Continue to step 3 |
| **3** | Does the part see continuous service above 100 °C? | PPA-CF, PC blend (high-PC), PPS-CF (Ch 14, 15, 18) | Continue to step 4 |
| **4** | Outdoor UV exposure over months or years? | ASA, PMMA, PVDF (Ch 10, 17) | Continue to step 5 |
| **5** | Aggressive chemical exposure (acids, bases, hydrocarbons, fuels)? | PP, PVDF, PPS, POM by chemistry (Ch 11, 17, 18) | Continue to step 6 |
| **6** | Food or water contact? | copolyester (PCTG, or Tritan-based filament — chemically a distinct TMCD terpolymer, see §8.1; preferred — subject to the §8.9 caveat), PP, PETG (Ch 8, 11) | Continue to step 7 |
| **7** | Repeated impact loading or living-hinge cycling? | PCTG, PA6/PA12, PP unfilled, PEBA (Ch 8, 13, 11, 16) | Continue to step 8 |
| **8** | High stiffness-to-weight for structural parts? | PA-CF, PPA-CF, PC-CF, PPS-CF (Ch 13, 14, 15, 18) | Continue to step 9 |
| **9** | Wear, friction, or sliding-contact applications? | POM, PC/PTFE, iglidur tribopolymers (Ch 17, 15, 28) | Continue to step 10 |
| **10** | ESD-dissipative surface required? | ESD-PC (Ch 15) | Continue to step 11 |
| **11** | Flame retardance (UL94 V-0) required? | FR-PC, PPS, PEI (Ch 15, 18) | Continue to step 12 |
| **12** | Optical clarity required? | PCTG (Ch 8), PETG clear, PMMA, PC clear (Ch 7, 17, 15) | Continue to step 13 |
| **13** | None of the above special requirements apply? | PETG (cost), PLA (printability), PCTG (toughness step-up) | — |

<sub><em>Table 22.1 — Ma­te­ri­al se­lec­tion de­ci­sion walk­through. The order of the steps reflects constraint dominance — the hardest-to-satisfy requirements come first — but real parts often answer yes to more than one row. Mark every applicable row, intersect the candidate sets, and then choose by cost, printability, and available hardware. Step 13 applies only when no special requirement dominates; it handles the bulk of hobbyist work.</em></sub>

#### 22.3 Quick-reference: by application

| **Application class** | **Default polymer** | **Step-up if budget allows** |
| --- | --- | --- |
| **Display models, cosmetic prints** | PLA | PCTG for toughness, PETG for cost |
| **Functional prototyping (room-temp)** | PETG | PCTG for impact, PC blend for heat |
| **Outdoor parts (UV, weather)** | ASA | PMMA for clarity, PVDF for chemistry |
| **Electronics enclosures (passive)** | ASA or PETG | PC blend for heat tolerance |
| **Engine-bay / under-hood** | PC blend | PPA-CF for stiffness + heat |
| **Drone or RC airframe** | PCTG or PP-CF | PA6-CF or PPA-CF for performance |
| **Lab equipment, chemical contact** | PP | PVDF for aggressive chemistry |
| **Living hinges, snap-fits (high cycle)** | PP unfilled, PA12 | PEBA for dynamic flex |
| **Gaskets, vibration dampers** | TPU 95A | TPEE for heat, PEBA for dynamic flex |
| **Wear surfaces, low-friction bushings** | POM | PC/PTFE for chemistry, PEEK for heat |
| **Structural brackets, fixtures** | PETG or PC blend | PA6-CF or PPA-CF for stiffness |
| **Food contact (resin-level compliance)** | Copolyester (PCTG, or Tritan-based filament) | Verify per-filament certification |
| **Athletic footwear, cushioning** | PEBA or foaming TPU | — |
| **Aerospace, FR-rated electronics** | FR-PC | PEI if hardware tier supports it |

<sub><em>Table 22.2 — Ap­pli­ca­tion-to-poly­mer quick ref­er­ence. Use as a start­ing point for pro­cure­ment de­ci­sions; the per-poly­mer chap­ters in Parts II–XI carry the en­gi­neer­ing de­tail need­ed to con­firm fit and the brand sur­veys need­ed for pur­chas­ing.</em></sub>
### 23. Calibration workflow (unified)

Every new fil­a­ment — even a re-order of a pre­vi­ous­ly cal­i­brat­ed brand and color — re­quires per-spool cal­i­bra­tion on the ac­tu­al ma­chine be­fore en­gi­neer­ing-grade work. Resin batch­es drift, ad­di­tive pack­ages change be­tween re­vi­sions, and print­er state shifts with noz­zle wear, ex­trud­er gear wear, and am­bi­ent con­di­tions. The work­flow below is the con­sol­i­dat­ed se­quence the rest of this vol­ume ref­er­ences; the se­quence is order-sen­si­tive — each step's out­put is the input to the next.

**A word on scope be­fore the work­flow.** Full cal­i­bra­tion is worth the time when the print is func­tion­al — a part that bears load, mates with other parts to a tol­er­ance, seals, runs hot, or will be test­ed or cer­ti­fied. For those prints the di­men­sion­al ac­cu­ra­cy, me­chan­i­cal strength, and re­peata­bil­i­ty the work­flow buys are the whole point. For pure­ly dec­o­ra­tive or cos­met­ic prints — dis­play mod­els, fig­urines, vis­ual pro­to­types — most of this se­quence is overkill. A model that only has to look right does not need a mea­sured ex­tru­sion mul­ti­pli­er or a tuned pres­sure-ad­vance value; the ven­dor's gener­ic pro­file, per­haps with a quick tem­per­a­ture check for sur­face fin­ish, is suf­fi­cient, and the hours spent on flow and shrink­age cal­i­bra­tion re­turn noth­ing vis­i­ble. The judg­ment is sim­ply whether the print has a job to do be­yond being looked at. The rest of this chap­ter as­sumes the an­swer is yes; if it is not, dry­ing (Step 1) and a tem­per­a­ture check (Step 2) are the only steps that mean­ing­ful­ly af­fect a cos­met­ic re­sult, and the re­main­der can be skipped with­out con­se­quence.

#### 23.1 Step 1 — Dry the filament

Dry­ing is the first step be­cause mois­ture con­founds every mea­sure­ment that fol­lows. A wet fil­a­ment shows ar­ti­fi­cial­ly low max vol­u­met­ric flow (steam dis­rupts melt co­he­sion), ar­ti­fi­cial­ly low ef­fec­tive ex­tru­sion mul­ti­pli­er (voids in the bead re­duce mass per unit length), and wild­ly in­con­sis­tent pres­sure ad­vance val­ues. The Part I §3.5 dry­ing-pro­to­col table is the ref­er­ence; dry to the upper end of the rec­om­mend­ed range and time, with 30 min­utes mar­gin be­yond the spec to be safe on first cal­i­bra­tion.

#### 23.2 Step 2 — Temperature tower

A tem­per­a­ture tower prints a sin­gle tall ge­om­e­try with the noz­zle tem­per­a­ture stepped down by 5 °C per 30 mm band, span­ning the ven­dor's rec­om­mend­ed range plus 5 °C above and below. Score each band on three axes: sur­face fin­ish (smooth and con­sis­tent), bridg­ing (no sag), and string­ing (no fine fil­a­ments be­tween fea­tures). For cosmetic parts, the optimal temperature is the lowest band that scores well on all three; for functional parts, use the highest band that still bridges without stringing — interlayer adhesion rises with melt temperature, and the tower does not test it. Stock tem­per­a­ture-tower model files exist on com­mu­ni­ty model repos­i­to­ries; the spe­cif­ic tower ge­om­e­try is less im­por­tant than scor­ing the bands con­sis­tent­ly.

#### 23.3 Step 3 — Max volumetric flow

Max vol­u­met­ric flow (mm<sup>3</sup>/s) is the rate at which the ho­tend can melt and ex­trude fil­a­ment with­out under-ex­tru­sion. The test prints a sin­gle-wall ge­om­e­try with the flow rate stepped up­ward — typical bands span 5 mm<sup>3</sup>/s to 20 mm<sup>3</sup>/s in 1 mm<sup>3</sup>/s steps. The fail­ure point is vis­i­ble as a sud­den tran­si­tion from solid wall to thin, gappy, or vis­i­bly under-ex­trud­ed bead. The measured maximum (MVF<sub>max</sub>) is the highest band before that failure. Slice at no more than 0.8 × MVF<sub>max</sub> for general work; engineering-grade work uses 0.6–0.7 × MVF<sub>max</sub> — both fractions of the measured maximum, not of an already-derated value — to build process margin against drift.

#### 23.4 Step 4 — Extrusion multiplier (12-sample wall measurement)

Ex­tru­sion mul­ti­pli­er (EM, also called flow or flow ratio de­pend­ing on the slicer) is the scal­ing fac­tor ap­plied to the slicer's cal­cu­lat­ed ex­tru­sion vol­ume. The de­fault value of 1.0 as­sumes per­fect fil­a­ment di­am­e­ter, per­fect ex­tru­sion step­per cal­i­bra­tion, and zero melt-shrink­age dur­ing cool­ing — rarely all true si­mul­ta­ne­ous­ly. The 12-sam­ple wall mea­sure­ment method: print a sin­gle-wall hol­low cube at a known wall-width slicer set­ting (typ­i­cal 0.45 mm for a 0.4 mm noz­zle). After cool­ing, mea­sure the ac­tu­al wall thick­ness with calipers at 12 points dis­trib­uted around the cube. Com­pute the av­er­age; di­vide the slicer's tar­get wall width by the mea­sured av­er­age to get the EM cor­rec­tion. Apply, re-print, re-mea­sure to ver­i­fy with­in ±0.5%. Typ­i­cal con­verged EM val­ues: 0.93 for high-fiber-load­ed grades, 0.97–1.00 for un­filled en­gi­neer­ing poly­mers (some unfilled copolyesters converge lower, near 0.94), 1.03–1.05 for soft­er elas­tomers and PC blends.

**The YOLO method — a faster al­ter­na­tive for many users.** The wall-mea­sure­ment method has one real weak­ness: a caliper read­ing on a sin­gle ~0.45 mm wall is at the edge of what hand calipers re­solve re­li­ably, and the vase-mode print it­self can vary in width with cool­ing and seam place­ment. The YOLO flow-rate test, built into Or­caSlicer (and avail­able as com­mu­ni­ty test mod­els for other slicers), side­steps the caliper en­tire­ly. It prints a sin­gle plate of small blocks, each sliced at a slight­ly dif­fer­ent flow mod­i­fi­er — typ­i­cal­ly a range of -0.05 to +0.05 in steps of 0.01 — and the user picks the block with the clean­est top sur­face: the smoothest fill, no gaps be­tween the sur­face-pat­tern arcs, and no raised or sunken seam be­tween the inner and outer re­gions. The cho­sen mod­i­fi­er is ap­plied as `new = old ± modifier` in a sin­gle pass. Be­cause sur­face qual­i­ty is judged rather than mea­sured, YOLO is often the bet­ter choice for un­filled poly­mers on a well-be­haved ma­chine: it is faster, needs no calipers, and judg­ing "is this sur­face smooth" is a more for­giv­ing task than re­solv­ing hun­dredths of a mil­lime­tre on a thin wall. The wall-mea­sure­ment method still earns its place where an _ab­so­lute, trace­able_ num­ber is want­ed — qual­i­fy­ing a new ma­te­ri­al, doc­u­ment­ing a pro­file for pub­li­ca­tion, or cal­i­brat­ing fiber-filled and elas­tomer­ic grades whose top sur­faces are tex­tured enough that the vis­ual judg­ment be­comes am­bigu­ous. A rea­son­able de­fault: YOLO for rou­tine per-spool tun­ing, the 12-sam­ple mea­sure­ment when the value has to be de­fen­si­ble.

#### 23.5 Step 5 — Pressure advance

Pres­sure ad­vance (PA, some­times Lin­ear Ad­vance) com­pen­sates for the elas­tic lag be­tween ex­trud­er gear mo­tion and noz­zle bead de­po­si­tion. With­out PA, the bead width drifts at the start and end of every line — thin en­tries, thick exits. The test prints a sin­gle-layer pat­tern with the PA value stepped up­ward across the bed; the op­ti­mal value is the band where line ends and be­gin­nings ap­pear vis­ual­ly con­sis­tent with the rest of the line. Typ­i­cal con­verged PA val­ues: 0.020–0.040 for PLA, 0.030–0.060 for PETG/PCTG, 0.025–0.050 for PC blends, 0.04–0.08 for fiber-re­in­forced poly­mers.

#### 23.6 Step 6 — XY shrinkage compensation

Amor­phous poly­mers shrink 0.3–0.5% in the print plane on cool­ing; semi-crys­talline poly­mers can shrink 1.5–3% de­pend­ing on crys­tal­liza­tion be­hav­ior. The XY com­pen­sa­tion fac­tor in the slicer scales the model out­ward to com­pen­sate, pro­duc­ing di­men­sion­al­ly ac­cu­rate parts on cool-down. The Cal­iflow­er Mk2 model — a multi-fea­ture shrink­age test with both ex­ter­nal and in­ter­nal di­men­sion­al checks — is the prac­ti­cal com­mu­ni­ty-stan­dard ref­er­ence. Print, mea­sure key di­men­sions, com­pute the av­er­age shrink­age as a per­cent­age, set the slicer com­pen­sa­tion. Typical converged values: 0.20% for PCTG, 0.25% for nylons (CoPA and CF-filled grades), 0.35% for ABS, 0.45% for ASA, 0.5% for filled PP; unfilled PA6 and unfilled PP can run ~1–2%, consistent with the semi-crystalline range above.

#### 23.7 Step 7 — Z shrinkage

Z-di­rec­tion shrink­age is typ­i­cal­ly small­er than XY be­cause the layer-by-layer de­po­si­tion al­lows par­tial re­lax­ation be­tween lay­ers. The stan­dard test is a 100 mm tall hol­low cylin­der; mea­sure the ac­tu­al height with calipers, com­pute the shrink­age per­cent­age, set the slicer com­pen­sa­tion. Many users skip this step on first cal­i­bra­tion — the mag­ni­tude is usu­al­ly under 0.3% for amor­phous poly­mers, where en­gi­neer­ing tol­er­ance per­mits it. Skip with in­ten­tion rather than by ac­ci­dent.

#### 23.8 Storing the calibrated profile

Cal­i­brat­ed val­ues be­long in the fil­a­ment pro­file, not in the print­er's per­sis­tent stor­age. Most slicers sup­port per-fil­a­ment stor­age of noz­zle tem­per­a­ture, bed tem­per­a­ture, max vol­u­met­ric flow, EM, PA, XY shrink­age, and cham­ber tem­per­a­ture. The pres­sure ad­vance value can also be em­bed­ded in the fil­a­ment-spe­cif­ic start G-code if the firmware sup­ports it (the com­mand dif­fers by firmware: `M900 K[value]` on Mar­lin, `M572 D0 S[value]` on RepRap­Firmware and Prusa Buddy firmware, and `SET_PRESSURE_ADVANCE ADVANCE=[value]` on Klip­per). Store the pro­file, label it with the cal­i­bra­tion date and the spool batch code, and re-ver­i­fy EM and PA on first use of a new spool from the same brand — batch-to-batch drift of 5–10% is nor­mal.

### 24. Bed adhesion strategy by polymer family

Bed ad­he­sion is the in­ter­fa­cial chem­istry prob­lem framed in §3.3: wet­ting and in­ter­molec­u­lar at­trac­tion be­tween the molten first-layer poly­mer and the build sur­face. Polar poly­mers grip polar sur­faces (PEI, glass, pow­der-coat­ed steel); non-polar poly­mers (PP, PE) re­quire non-polar com­pat­i­ble sur­faces. The per-fam­i­ly chap­ters in Parts II–XI cover the specifics; this chap­ter con­sol­i­dates the choic­es into one table.

#### 24.1 Consolidated bed-adhesion reference

| **Polymer family** | **Best surface** | **Adhesive/release** | **Bed (°C)** | **Removal notes** |
| --- | --- | --- | --- | --- |
| **PLA** | smooth PEI | none | 50–60 | Cool fully; pops free |
| **PETG** | textured PEI | glue stick if over-gripping | 80–90 | Over-grips on smooth PEI; release layer essential |
| **PCTG** | smooth PEI | glue stick or PVP | 70–90 | Similar to PETG; release layer reduces sheet damage |
| **ABS / ASA** | smooth PEI | glue stick on first prints | 95–110 | Brim required for parts >100 mm; enclosure mandatory |
| **HIPS** | smooth PEI | glue stick | 100–110 | Limonene-soluble; brim for large parts |
| **PP (unfilled, CF, GF)** | PP-coated sheet or PP packing tape | Magigoo PP for difficult parts | 85–105 (PP sheet) / 80–100 (tape) / 20 (cold-bed) | PP-on-PP self-adhesion; cool fully for release |
| **PE / HDPE** | PE-coated sheet or PP packing tape | Magigoo PP | 80–100 | Same principle as PP; sparse commercial PE-sheet availability |
| **PA6 / PA66** | G10 garolite | PEI + PVP as alternative | 90–110 | The garolite plate grips strongly; cool fully; CryoGrip Glacier also documented |
| **CoPA (PA6/66 copolymer)** | smooth PEI or CryoGrip Glacier | glue stick if over-gripping | 50–70 | Low-warp copolymer; the Appendix B bench profile runs the bed at 50 °C; garolite unnecessary |
| **PA12 / PA612 / PA11** | smooth PEI | glue stick on demanding parts | 70–90 | Lower-shrinkage than PA6; PEI grips reliably |
| **PA-CF / PA-GF** | G10 garolite | Magigoo PA on PEI as alternative | 90–110 | High warp tendency tames best on garolite |
| **PPA / PPA-CF / PPA-GF** | smooth PEI + glue stick / PVP | Magigoo PC also works | 90–120 | G10 garolite acceptable; chamber temperature drives success more than surface |
| **PC / PC blend** | G10 garolite (long-term) | glue stick / PVP on PEI | 100–115 | Over-grips PEI catastrophically; release layer non-negotiable |
| **PC-CF / PC-GF / ESD-PC** | G10 garolite | Magigoo PC | 100–120 | Hardened nozzle mandatory; bed temperature near upper bound |
| **PC/PTFE** | smooth PEI | Magigoo PC | 90–120 | All-metal hotend required; chamber recommended |
| **TPU / TPE** | textured PEI or CryoGrip Glacier (40–50 °C) | glue stick as release if smooth PEI used | 40–70 (64D+ hard grades at the top end) | Over-grips smooth PEI; release layer if smooth surface needed |
| **TPEE** | textured PEI or CryoGrip Glacier | glue stick as release if smooth PEI used | 50–70 | Similar to TPU; higher bed than soft TPU |
| **PEBA** | smooth PEI | none | 50–60 | Releases cleanly without adhesive; easier than TPU |
| **PMMA** | smooth PEI | glue stick | 100–110 | Brittle; thermal stress dominates; cool fully |
| **POM** | glass + glue stick or PA-class sheet | Magigoo PA | 100–115 | Low surface energy; brim mandatory; ventilation required |
| **PVDF** | smooth PEI | none for small parts; high-temp adhesive/release for large or warp-prone parts | 90–110 | All-metal hotend; chamber recommended for warp control |
| **PPS-CF** | G10 garolite | Magigoo PA | 80–120 | Chamber product-dependent: Polymaker and Flashforge print without a heated chamber, Bambu specifies 60–90 °C; hardened nozzle mandatory |
| **PEI / PEEK / PEKK** | industrial adhesive | beyond prosumer scope | 140–155 | Industrial chamber required; outside this volume's scope |
| **PVA / BVOH** | smooth PEI | none | 50–65 | Print directly from a dryer; ambient air degrades quickly |
| **PVB** | smooth PEI | glue stick | 70–80 | Hygroscopic; dry before printing; IPA-smoothable after |
| **PHA / PLA-PHA** | smooth PEI | glue stick if cold-bed | 0–60 | PHA prints cooler than PLA; some products require unheated bed |
| **PCL** | glass + glue stick | tape | 20–30 | Very low T<sub>m</sub>; minimal bed heating needed |

<sub><em>Table 24.1 — Bed ad­he­sion strat­e­gy by poly­mer fam­i­ly (con­sol­i­dat­ed ref­er­ence). G10 garo­lite is the en­gi­neer­ing de­fault for any high-warp en­gi­neer­ing poly­mer where the print would dam­age a PEI spring-steel sheet on re­moval; Magi­goo's fam­i­ly of poly­mer-spe­cif­ic ad­he­sives han­dles most re­main­ing edge cases. Cold-bed ap­proach­es (PP, PCL, some PHA grades) use room-tem­per­a­ture bed dur­ing print­ing and el­e­vat­ed tem­per­a­ture only at end-of-print for re­lease.</em></sub>

**Three prin­ci­ples cut across the table.** First, smooth PEI is the de­fault sur­face for most polar poly­mers; tex­tured PEI re­duces grip and is pre­ferred when over-grip dam­ages the sheet on re­moval. Sec­ond, G10 garo­lite is the right an­swer for high-warp en­gi­neer­ing poly­mers (PA6, PC, PPA, PPS) be­cause it grips re­li­ably dur­ing print­ing, re­leas­es clean­ly on cool-down, and tol­er­ates re­peat­ed ther­mal cy­cling with­out sur­face degra­da­tion. Third, poly­mer-spe­cif­ic ad­he­sives (Magi­goo PP, PA, PC) sub­stan­tial­ly out­per­form gener­ic glue stick on the hard­est fil­a­ments and are the en­gi­neer­ing choice when print suc­cess rate is the met­ric.

#### 24.2 Build-plate adhesives: the product landscape

Where Table 24.1 names an ad­he­sive or re­lease layer, the choice is rarely be­tween brands that be­have iden­ti­cal­ly. Build-plate ad­he­sives fall into four me­chan­i­cal class­es, and the class mat­ters more than the label. **Glue sticks** are water-soluble solid adhesives (typically PVP-based, some PVA): cheap, available anywhere, and adequate for PLA and basic PETG, but they wear after a handful of prints and apply unevenly. **Sprays** coat a large bed quick­ly and uni­form­ly — use­ful for big first lay­ers — at the cost of over­spray onto the ma­chine and a need for ven­ti­la­tion. **Liq­uid pen and brush ad­he­sives** are the pur­pose-built tier: for­mu­lat­ed to grip while the bed is hot and re­lease as it cools, last­ing many prints per ap­pli­ca­tion. **Tem­per­a­ture-ac­ti­vat­ed ad­he­sives** are a liq­uid sub-type whose grip rises with bed tem­per­a­ture, giv­ing strong hold on hot beds and easy re­lease once cool. Table 24.2 sur­veys the prod­ucts a pro­sumer user is like­ly to en­counter.

| **Product** | **Type** | **Material range** | **Notes** |
| --- | --- | --- | --- |
| **Magigoo Original** | Liquid pen | PLA, ABS, PETG, HIPS, ASA, TPU | The default all-in-one. Pen applicator, holds hot and releases on cool-down, ~100+ applications per pen, cleans with water. The safest general-purpose choice for common filaments. |
| **Magigoo PP / PA / PC** | Liquid pen | Polymer-specific: PP, the nylon family, the PC family | Chemistry tuned per family. Magigoo PP is one of the few practical options for polypropylene; Magigoo PA and PC target the high-warp engineering polymers where generic glue stick fails. |
| **Vision Miner Nano Polymer** | Liquid brush | High-temp: PEEK, PEI, PPSU, PC, nylon; also PLA, PETG, ABS, HIPS, PVDF | The engineering-tier choice. 120 mL brush bottle, formulated for high-temperature materials, works on glass, PEI, and carbon surfaces; a single coat lasts many prints on lower-temp filaments. |
| **Layerneer Bed Weld Original** | Liquid | PLA, PETG, ABS, ASA, PVA, CPE — not nylon or PP | An aggressive adhesive aimed at stubborn corner-lift on large flat parts. The vendor explicitly does not recommend it for nylon or polypropylene. |
| **Bambu Lab Liquid Glue** | Liquid | PETG, TPU, and other common filaments | A clean liquid alternative to the glue stick; beginner-friendly, lower residue. Often used as a release layer on over-gripping plates. |
| **TH3D Bed Cement** | Liquid | Broad; works on PEI, flex plates, glass, garolite | 100 mL bottle with an applicator tip, priced near half the leading brands. Grip is good for roughly three to four prints before reapplication. |
| **Dimafix** | Temp-activated pen | ABS, ASA, PC, PP, nylon and other high-warp materials | Grip increases with bed temperature and falls away as the bed cools. Pen format; favored for warp-prone engineering filaments. |
| **3DLAC (and similar sprays)** | Spray | PLA, PETG, ABS, ASA; nylon-specific variant available | Fast, uniform coverage on large beds. Overspray and ventilation are the trade-off; on very grippy stock plates it functions more as a release layer than an adhesive. |
| **PVA glue stick (generic)** | Solid stick | PLA, basic PETG; release layer for many materials | The budget baseline — washable, universally available, reapplied every few prints. A purple-tint stick shows coverage. Adequate for undemanding work and as a sacrificial release layer on PEI. |

<sub><em>Table 24.2 — Build-plate ad­he­sives ac­ces­si­ble to pro­sumer users. Ma­te­ri­al ranges are as stat­ed by each man­u­fac­tur­er; treat them as start­ing guid­ance, since ad­he­sion also de­pends on bed sur­face, tem­per­a­ture, and first-layer set­tings. Sealed-ecosys­tem and in­dus­tri­al-only prod­ucts are out of scope. Prices and for­mu­la­tions drift — Ap­pen­dix D frames the brand land­scape as point-in-time.</em></sub>

Two se­lec­tion rules cover most cases. For **com­mon fil­a­ments** — PLA, PETG, ABS, ASA, TPU — an all-in-one liq­uid pen such as Magi­goo Orig­i­nal is the low­est-fric­tion choice, and a PVA glue stick is the bud­get fall­back; both grip ad­e­quate­ly and re­lease on cool-down. For **en­gi­neer­ing fil­a­ments** — the nylon, PC, PPA, and PPS fam­i­lies, and any­thing in a heat­ed cham­ber — a poly­mer-spe­cif­ic or high-tem­per­a­ture ad­he­sive earns its cost: Magi­goo's fam­i­ly-spe­cif­ic pens, Di­mafix for warp-prone ma­te­ri­als, or Vi­sion Miner Nano Poly­mer for the high­est heat tiers. A point worth keep­ing in mind from Table 24.1: with the high­est-warp en­gi­neer­ing poly­mers, the ad­he­sive is not a sub­sti­tute for the right build sur­face and cham­ber tem­per­a­ture — it is the last few per­cent of re­li­a­bil­i­ty on top of a cor­rect sur­face choice, not a res­cue for a wrong one. Fi­nal­ly, every prod­uct here is also a re­lease agent: on a build sur­face that grips a given poly­mer too hard (PC or PETG on smooth PEI is the clas­sic case), a thin ad­he­sive layer pro­tects the sheet by giv­ing the part some­thing sac­ri­fi­cial to bond to.

#### 24.3 Build-plate types and the spring-steel ecosystem

Table 24.1 names a sur­face for each poly­mer; this sec­tion is the sur­face it­self. Mod­ern pro­sumer ma­chines have large­ly con­verged on the flex­i­ble spring-steel sys­tem: a thin steel sheet, coat­ed on one or both sides, held to the heat­ed bed by an em­bed­ded mag­net. The sheet flex­es off the mag­net after a print so parts pop free, and a ma­chine's plate is re­al­ly de­fined by its _coat­ing_, not the steel. The coat­ings di­vide into six func­tion­al class­es:

- **Smooth sur­faces** — smooth PEI (a poly­mer film) and smooth-PEI-like coat­ings — give glassy-flat,
glossy first lay­ers and the strong­est grip on polar poly­mers. That grip is the catch: PC, PETG, and PCTG over-ad­here to hot smooth PEI and can tear the coat­ing or pull frag­ments on re­moval, which is why Table 24.1 pairs them with a re­lease layer.

- **Tex­tured sur­faces** — tex­tured PEI, most com­mon­ly a pow­der-coat­ed PEI steel sheet — trade gloss for
a matte, light­ly stip­pled first-layer fin­ish and no­tice­ably re­duced grip, mak­ing them the safer de­fault for over-grip­ping ma­te­ri­als and for cos­met­ic parts where a matte un­der­side is want­ed.

- **Satin sur­faces** sit be­tween the two: a fine, even micro-tex­ture that yields a soft semi-matte fin­ish with
grip clos­er to smooth than to coarse tex­tured — a mid­dle op­tion for users who find smooth too grip­py and tex­tured too coarse.

- **Pat­terned plates** carry a dec­o­ra­tive re­lief (wood­grain, geo­met­ric, mar­ble-like) that trans­fers to the
part's bot­tom face; they are a fin­ish choice, with ad­he­sion be­hav­ior track­ing what­ev­er base coat­ing car­ries the pat­tern.

- **En­gi­neer­ing plates** are the high-tem­per­a­ture, high-warp tier: rigid G10/garo­lite and equiv­a­lent
pur­pose-made sheets, used bare for PA, PC, PPA, and PPS be­cause they grip those poly­mers hot and re­lease clean­ly on cool-down with­out a con­sum­able ad­he­sive.

- **Cold plates** are the in­verse case — sur­faces (and a work­flow) for ma­te­ri­als print­ed on an un­heat­ed or
bare­ly heat­ed bed, such as polypropy­lene on a PP-faced sheet or PCL: ad­he­sion is man­aged by sur­face chem­istry and tape rather than bed heat, with the bed some­times warmed only at end-of-print to aid re­lease.

| **Surface class** | **Typical finish** | **Grip** | **Best-fit materials** |
| --- | --- | --- | --- |
| **Smooth PEI** | Glossy, glass-flat | High on polar polymers | PLA, PVB, PEBA; PETG/PCTG/PC only with a release layer |
| **Textured PEI (powder-coated)** | Matte, lightly stippled | Moderate | PETG, PCTG, TPU, ABS/ASA; over-grip-prone materials generally |
| **Satin** | Soft semi-matte | Moderate-high | PLA, PETG, ABS — a middle option between smooth and textured |
| **Patterned / decorative** | Relief pattern in part underside | Tracks base coating | Cosmetic prints; adhesion follows whatever coating carries the pattern |
| **Engineering (G10 / garolite)** | Fine matte | High on engineering polymers; clean cool-down release | PA, PA-CF/GF, PC family, PPA, PPS-CF |
| **Cold plate (PP-faced, tape, glass)** | Varies by facing | Chemistry- and tape-driven, not heat-driven | PP and PP-CF/GF, PCL, some PHA grades |

<sub><em>Table 24.3 — Build-plate sur­face class­es. The class de­scribes the coat­ing's be­hav­ior; spe­cif­ic brand­ed plates (below) are im­ple­men­ta­tions of one or more of these class­es. Grip is also a func­tion of bed tem­per­a­ture and first-layer set­tings, so treat the col­umn as a rel­a­tive rank­ing rather than an ab­so­lute.</em></sub>

With­in these class­es, a few prod­uct fam­i­lies are com­mon enough on pro­sumer hard­ware to name specif­i­cal­ly. **G10 / garo­lite sheets** are a glass-epoxy lam­i­nate sold as flat rigid plates (Hold­en En­ter­pris­es and oth­ers) rather than flex­i­ble steel; they are the en­gi­neer­ing-plate work­horse for the warp-prone poly­mers and tol­er­ate re­peat­ed ther­mal cy­cling with­out coat­ing wear. **BIQU Cryo­Grip** plates are flex­i­ble spring-steel sheets en­gi­neered around a cool-re­lease ef­fect — grip is strong while print­ing and falls away sharply as the plate cools, with the Glacier vari­ant doc­u­ment­ed for TPU and for nylon at mod­er­ate bed tem­per­a­tures; in slicer terms a Cryo­Grip sheet is treat­ed as a high-tem­per­a­ture smooth-PEI-class plate and is kept with­in its rated tem­per­a­ture ceil­ing. **Prusa** ships three spring-steel sheets that map di­rect­ly onto the class­es above: a smooth PEI sheet, a tex­tured pow­der-coat­ed PEI sheet, and a satin sheet, plus a sep­a­rate polypropy­lene-faced sheet for the cold-plate PP work­flow. **Bambu Lab** plates fol­low the same pat­tern under dif­fer­ent names — a tex­tured PEI plate as the gen­er­al-pur­pose de­fault, a smooth/high-tem­per­a­ture plate for glossy first lay­ers and high­er-tem­per­a­ture en­gi­neer­ing work, a cool-plate op­tion for low-tem­per­a­ture ma­te­ri­als, and an en­gi­neer­ing plate in­tend­ed for the warp-prone fam­i­lies. The nam­ing dif­fers by ven­dor, but the un­der­ly­ing sur­face class­es in Table 24.3 are what ac­tu­al­ly de­ter­mine be­hav­ior; match­ing the class to the poly­mer in Table 24.1 mat­ters more than the brand on the box.

**Three prac­ti­cal points.** First, the coat­ing is the con­sum­able, not the steel: smooth PEI and pow­der-coat­ed tex­tured PEI both wear, and a re­lease layer on over-grip­ping pairs (PC or PETG on hot smooth PEI) pro­tects that coat­ing di­rect­ly — the §15.10 cost case for garo­lite on PC is ex­act­ly this. Sec­ond, sur­face class and bed tem­per­a­ture are cou­pled, not in­de­pen­dent: the same plate grips hard­er hot, so a too-grip­py re­sult is some­times a bed-tem­per­a­ture prob­lem rather than a wrong-plate prob­lem. Third, match the plate to the dom­i­nant ma­te­ri­al — a tex­tured PEI sheet cov­ers most com­mon fil­a­ments, a bare en­gi­neer­ing sheet earns its place the mo­ment PA, PC, PPA, or PPS is in reg­u­lar ro­ta­tion, and a cold-plate or PP-faced sheet is ef­fec­tive­ly manda­to­ry for polypropy­lene rather than op­tion­al.

### 25. Multi-material and dual-hotend printing

Multi-ma­te­ri­al print­ing ex­tends FDM be­yond sin­gle-color, sin­gle-poly­mer parts to func­tion­al com­bi­na­tions: rigid bod­ies with flex­i­ble seals, struc­tural bod­ies with sol­u­ble sup­ports, color-coded me­chan­i­cal as­sem­blies, and cos­met­ic mod­els with mixed trans­paren­cy. The hard­ware ecosys­tems im­ple­ment­ing multi-ma­te­ri­al ca­pa­bil­i­ty split into four architectures, each with dis­tinct con­straints on what can be com­bined.

#### 25.1 Four hardware architectures

**Sin­gle-ex­trud­er multi-ma­te­ri­al (MMU) sys­tems** share one noz­zle across mul­ti­ple fil­a­ment feeds via an up­stream switch­ing mech­a­nism. Fil­a­ments swap by re­tract­ing the ac­tive fil­a­ment, ad­vanc­ing the new fil­a­ment through the cut­ter or splicer, and purg­ing the melt zone be­fore re­sum­ing the print. The ar­chi­tec­ture is me­chan­i­cal­ly sim­ple and cost-ef­fec­tive but in­tro­duces a sub­stan­tial purge tax: typ­i­cal purge vol­umes per swap are 50–200 mm<sup>3</sup>, ac­cu­mu­lat­ing quick­ly across a multi-color print to vol­umes that may ex­ceed the model it­self. Cham­ber com­pat­i­bil­i­ty be­tween fil­a­ments is also a hard con­straint — every load­ed fil­a­ment must tol­er­ate the cham­ber tem­per­a­ture dic­tat­ed by the high­est-tem­per­a­ture ma­te­ri­al in the print.

**Dual-ho­tend sys­tems** mount two in­de­pen­dent ho­tends on a shared tool­head. One ho­tend lifts out of the way while the other prints. Fil­a­ment swaps re­quire only switch­ing which ho­tend is ac­tive — no purge, no melt-zone con­tam­i­na­tion. The cost is me­chan­i­cal com­plex­i­ty and ad­di­tion­al cal­i­bra­tion: ho­tend off­set (XY and Z) must be char­ac­ter­ized for each ma­chine. Dual-ho­tend sys­tems sup­port com­bi­na­tions that MMU can­not, be­cause the two fil­a­ments never share a melt zone — dif­fer­ent tem­per­a­ture win­dows, dif­fer­ent filler sys­tems, even in­com­pat­i­ble ma­te­ri­als can be com­bined.

**IDEX (In­de­pen­dent Dual EX­trud­er) sys­tems** mount two com­plete tool­heads on in­de­pen­dent gantries, en­abling true par­al­lel print­ing — two parts at once, or one part with si­mul­ta­ne­ous de­po­si­tion of two ma­te­ri­als. The cost-of-own­er­ship and foot­print are high­est in this tier; the through­put ad­van­tage is mean­ing­ful for batch pro­duc­tion.

**Tool-changer systems** mount several complete, independently docked toolheads that a single motion system picks up and parks as needed (Prusa XL-class machines). Like dual-hotend systems they are purge-free — each filament keeps its own dedicated melt zone — and they scale to four or more materials; the cost is per-tool XY and Z offset calibration and the price of each additional complete toolhead.

#### 25.2 Material compatibility groupings

Fil­a­ments in any multi-ma­te­ri­al print must share a com­pat­i­ble cham­ber tem­per­a­ture en­ve­lope. Three prac­ti­cal tiers:

| **Tier** | **Chamber temp** | **Compatible filaments** |
| --- | --- | --- |
| **Low** | ambient – 35 °C | PLA, PVA, BVOH, PVB, PHA, PCL — and TPU/PEBA with care |
| **Mid** | 35 – 50 °C | PETG, PCTG, ABS, ASA, HIPS, PA12, PA612, PP, PE — and PLA at the lower end |
| **High** | 50 – 65 °C (active) | PC, PC-CF, PA6, PA6-CF, PPA-CF, PPS-CF (PEI-CF only marginally; vendor spec is 85 °C+) — and ABS/ASA at the lower end |

<sub><em>Table 25.1 — Ma­te­ri­al com­pat­i­bil­i­ty group­ings by cham­ber tem­per­a­ture. Mix­ing across tiers risks de­form­ing the lower-tem­per­a­ture ma­te­ri­al (TPU soft­ens above 50 °C; PLA soft­ens above 55 °C). Fil­a­ments at tier bound­aries may be mixed down­ward (run high-tier ma­te­ri­al at low-tier cham­ber if the ge­om­e­try per­mits) but not up­ward.</em></sub>

#### 25.3 Support filament strategies

Sup­port ma­te­ri­al is the most com­mon multi-ma­te­ri­al ap­pli­ca­tion. Three strate­gies dom­i­nate:

**Sol­u­ble sup­ports** (Chap­ter 20) — PVA paired with PLA, BVOH paired with PLA/PETG/ABS — dis­solve away in a water bath after print­ing. High­est geo­met­ric ca­pa­bil­i­ty (in­ter­nal cav­i­ties, un­der­cuts, trapped sup­ports) at the high­est cost (purge tax, dis­so­lu­tion time, fil­a­ment cost).

**Same-ma­te­ri­al sup­ports** use the same fil­a­ment for both model and sup­port, dis­tin­guish­ing them via ge­om­e­try (sparse in­fill, thin walls, spaced from the model sur­face). No fil­a­ment cost pre­mi­um; re­moval re­quires me­chan­i­cal sep­a­ra­tion. The de­fault ap­proach for sin­gle-ex­trud­er FDM with­out multi-ma­te­ri­al ca­pa­bil­i­ty.

**Break­away in­ter­face sup­ports** — ven­dor-spe­cif­ic prod­ucts like Poly­mak­er Poly­Sup­port or spe­cial­ty PPA-com­pat­i­ble break­away fil­a­ments — print as the sup­port body but with a de­lib­er­ate­ly weak bond to the model ma­te­ri­al. Snap apart on cool-down. The mid­dle ground: lower cost than sol­u­ble sup­ports, bet­ter sur­face fin­ish than same-ma­te­ri­al sup­ports.

**Hy­brid strate­gies** are com­mon in pro­duc­tion work. A PC-blend model with HIPS body supports and HIPS interface layers — HIPS-on-PC is a verified weak pair, so the interface releases cleanly from the PC body without limonene dissolution, and the support volume cost is cheap HIPS. (A PCTG interface does not work here: PC and copolyesters bond strongly, so the interface welds rather than releases. For low-temperature work, the PETG/PLA pairing — either as model or as interface — is the analogous verified weak pair.)

#### 25.4 Purge cost economics

Sin­gle-ex­trud­er multi-ma­te­ri­al print­ing on a four-color part with 100 fil­a­ment swaps and a 100 mm<sup>3</sup> purge per swap con­sumes 10,000 mm<sup>3</sup> of purged ma­te­ri­al — rough­ly 12 g for a 1.24 g/cm<sup>3</sup> poly­mer. For a small model the purge weight may ex­ceed the model weight. Mit­i­ga­tions: re­duce purge vol­ume per swap (cal­i­brate against ac­tu­al cross-con­tam­i­na­tion; many sys­tems use high­er de­fault purge than nec­es­sary); de­sign the model to min­i­mize swaps (color block­ing rather than fine de­tail); use dual-ho­tend hard­ware which elim­i­nates purge en­tire­ly for fil­a­ment tran­si­tions; or ac­cept the purge cost as the price of color ca­pa­bil­i­ty.

### 26. Post-processing strategies

Post-pro­cess­ing con­verts a raw FDM print into a fin­ished part. The tech­niques clus­ter into five cat­e­gories — me­chan­i­cal, chem­i­cal smooth­ing, coat­ing, heat treat­ment, and as­sem­bly — each with poly­mer-spe­cif­ic com­pat­i­bil­i­ty con­straints. The sin­gle most im­por­tant re­al­i­ty from the per-poly­mer chap­ters: the same chem­istry that drives a poly­mer's en­gi­neer­ing value typ­i­cal­ly fore­clos­es sol­vent-based fin­ish­ing on that poly­mer.

#### 26.1 Mechanical finishing

Sand­ing, pol­ish­ing, and ma­chin­ing work on every FDM poly­mer with the right abra­sive and the right tech­nique. Three prin­ci­ples: **wet over dry** min­i­mizes air­borne par­ti­cles (es­sen­tial for CF/GF-re­in­forced grades where fiber frag­ments are doc­u­ment­ed res­pi­ra­to­ry haz­ards); **pro­gres­sive grit** from coarse (220) through medi­um (400, 600) to fine (1000, 2000) pro­duces the smoothest fin­ish with­out skip­ping steps; **poly­mer-spe­cif­ic tem­per­a­ture aware­ness** mat­ters — PLA, PETG, and PCTG smear under fric­tion heat from power tools while POM, PC, and PPS tol­er­ate ag­gres­sive sand­ing with­out de­for­ma­tion. For op­ti­cal clar­i­ty on PCTG and PMMA: sand wet through 2000 grit, then pol­ish with plas­tic-pol­ish com­pound. For matte fin­ish: stop at 800–1000 grit.

#### 26.2 Solvent smoothing

Vapor smooth­ing and bath smooth­ing in com­pat­i­ble sol­vents pro­duce glass-smooth sur­faces by sur­face-only re-melt­ing the print­ed bead struc­ture. The com­pat­i­bil­i­ty ma­trix is nar­row:

| **Polymer** | **Compatible solvent** | **Method** | **Hazard tier** |
| --- | --- | --- | --- |
| **ABS, ASA** | Acetone | Vapor smoothing in closed container with brief warm-vapor exposure | Flammable; ventilation required |
| **HIPS** | Limonene; acetone with caution | Limonene bath dissolution/finishing; acetone can surface-finish but over-etches easily | Skin sensitizer (limonene); flammable (acetone) |
| **PVB** | Isopropyl alcohol | Vapor or bath; vendor-recommended workflow | Low; household-tier solvent |
| **PLA** | No safe household-tier solvent; DCM and ethyl acetate work | Heat-gun gloss possible; mechanical only for matte | DCM: see regulatory note below; flammable (ethyl acetate) |
| **PETG, PCTG** | No safe household-tier solvent; DCM works (same hazard tier as the PC row) | Mechanical preferred; XTC-3D / 2K epoxy for gloss | DCM: see regulatory note below; fume hood mandatory |
| **PC, PC blend** | Dichloromethane (DCM) | Bath or vapor; produces strong solvent-weld bond | DCM: see regulatory note below; fume hood mandatory |
| **Nylons (PA, PPA)** | No common workshop solvent works | Mechanical only; surface coatings for gloss | — |
| **PP, PE** | No workshop solvent at room temp | Mechanical only; flame treatment for paint adhesion | — |
| **TPU, TPE, PEBA** | No effective vapor solvent | Mechanical only; coatings limited by flexibility | — |

<sub><em>Table 26.1 — Solvent-smoothing compatibility by polymer family. Most engineering polymers in this volume have no practical workshop-solvent smoothing route — the chemical resistance that drives their engineering value forecloses chemical finishing. Regulatory note (DCM): EPA's TSCA final rule on methylene chloride (89 FR 39254, May 2024) bans all consumer uses — consumer supply ended in mid-2025 and most commercial uses phase out by mid-2026 — so DCM is no longer lawfully purchasable by US prosumer users. OSHA regulates it as a potential occupational carcinogen (29 CFR 1910.1052); IARC classifies it 2A.</em></sub>

_Me­chan­i­cal fin­ish­ing and coat­ings (2K epoxy, XTC-3D) are the prac­ti­cal routes for PETG, PCTG, ny­lons, polypropy­lene, and the high-per­for­mance spe­cial­ty poly­mers._

#### 26.3 Coatings and paint

Sur­face coat­ings cover three ap­pli­ca­tion class­es: **gloss and fill** (XTC-3D, 2K epoxy clearcoats, plas­tic-bond­ing primers fill layer lines and pro­duce smooth paint­ed sur­faces); **color and aes­thet­ics** (au­to­mo­tive primers and top­coats over poly­mer-com­pat­i­ble bond­ing primers); **func­tion** (con­duc­tive coat­ings for ESD, vapor bar­ri­ers, anti-stat­ic treat­ments, UV pro­tec­tive clears for out­door parts). Low-sur­face-en­er­gy poly­mers (PP, PE, POM) re­quire flame treat­ment or poly­mer-spe­cif­ic primers (3M 4298UV, Loc­tite 770) be­fore any coat­ing will ad­here re­li­ably; stan­dard au­to­mo­tive primers fail to wet these sur­faces. High­er-sur­face-en­er­gy poly­mers (PLA, PETG, PCTG, ABS, ASA, PC) ac­cept stan­dard primer-top­coat work­flows di­rect­ly.

#### 26.4 Heat treatment (annealing)

An­neal­ing serves dif­fer­ent pur­pos­es for amor­phous and semi-crys­talline poly­mers. For amor­phous poly­mers (PETG, PCTG, ABS, ASA, PC), an­neal­ing re­lieves resid­u­al stress from rapid layer cool­ing — mod­est im­prove­ment to di­men­sion­al sta­bil­i­ty and creep re­sis­tance, no change to HDT. Temperature must stay below T<sub>g</sub> by 10–15 °C to avoid distortion; typical schedules run 60–80 °C for the copolyesters and styrenics and 85–100 °C for PC blends (vendor PC schedules sit well below the theoretical T<sub>g</sub>−10–15 ceiling of ~130 °C — see §15.11), for 2–4 hours. For semi-crys­talline poly­mers (PLA, PA, PP, PPA, PEEK), an­neal­ing de­vel­ops crys­tallini­ty — sub­stan­tial gains in HDT and stiff­ness, di­men­sion­al change of 1–3% as the poly­mer chains pack into or­dered re­gions. Sched­ule must stay above T<sub>g</sub> but below T<sub>m</sub>. Per-poly­mer de­tail in §3.6 and the poly­mer chap­ters; unfilled PPA anneals per its vendor protocol (§14.9), but without fiber reinforcement the warp risk during the heat soak is higher — support the part and follow the vendor schedule.

#### 26.5 Assembly: gluing, fastening, inserts

**Sol­vent weld­ing** dis­solves both mat­ing sur­faces in a com­pat­i­ble sol­vent, then evap­o­rates to leave a poly­mer-con­tin­u­ous bond. Works for ABS (acetone), PC (DCM), and PMMA (DCM or specialty acrylic solvents) — noting that EPA's 2024 TSCA rule has ended lawful US consumer sale of DCM (see the Table 26.1 regulatory note). **Ad­he­sive bond­ing** cov­ers ev­ery­thing else: cyanoacry­late (CA) for fast as­sem­bly of most polar poly­mers; epoxy (2K) for high-strength struc­tural bonds; polyurethane for elas­tomer-to-rigid bonds; spe­cial­ty poly­olefin ad­he­sives (Loc­tite Plas­tic Bon­der, 3M 4298UV-primer + CA) for PP and PE bond­ing. **Me­chan­i­cal fas­ten­ing** avoids the ad­he­sive prob­lem en­tire­ly: heat-set thread­ed in­serts (brass in­serts with a knurled ex­te­ri­or that en­gages the print­ed plas­tic) work on PLA, PETG, PCTG, ABS, ASA, PC, ny­lons — any poly­mer with a rea­son­able melt win­dow. Self-tap­ping screws work on fiber-re­in­forced fil­a­ments where the ma­trix grips threads re­li­ably. **Press-fit and snap-fit** as­sem­blies lever­age poly­mer-spe­cif­ic elas­tic­i­ty: PETG, PCTG, PP, and ny­lons hold snap-fits through many cy­cles; PLA fractures, and printed PC snap-fits fail at layer lines and sharp internal corners despite the resin's ductility — radius the hinge root and orient the flexure in-plane.

### 27. Cost and procurement landscape

Fil­a­ment cost spans a roughly 30× range across the poly­mers in this vol­ume — from $15/kg com­mod­i­ty PLA to $500/kg PEEK-CF. The cost tier drives pro­cure­ment strat­e­gy as much as the tech­ni­cal spec­i­fi­ca­tions do.

#### 27.1 Price tiers (early 2026, 1 kg / 1.75 mm retail)

| **Tier** | **Range ($/kg)** | **Representative products** |
| --- | --- | --- |
| **Commodity** | 15–25 | PLA, PETG, generic ABS, generic ASA, HIPS, generic CoPA, eSun/Sunlu budget brands |
| **Mid-engineering** | 25–50 | PCTG (Spectrum, 3D-Fuel, Fiberlogy), PolyMax PETG, PolyMax PC, Bambu PC, Prusament PETG, ASA premium brands, unfilled PA12 |
| **Engineering** | 50–100 | Prusament PC Blend, PA-CF (Polymaker, Bambu), TPU 95A premium (NinjaTek, Polymaker), PVDF entry-tier |
| **Specialty** | 100–250 | PA-CF premium, PPA-CF (Bambu, 3DXTech), PPS-CF, ESD-PC, FR-PC, PEBA (3DXTech 3DXLABS, Fillamentum), PVDF specialty grades |
| **Ultra** | 250–500+ | PEEK, PEKK, PEI 1010-CF, Prusament PC Space Grade Black, ThermaX PSU/PPSU, specialty industrial-grade products |

<sub><em>Table 27.1 — Fil­a­ment price tiers (early 2026 re­tail; ±20% drift typ­i­cal across re­gions and bulk quan­ti­ties). The cost step from com­mod­i­ty to mid-en­gi­neer­ing is rough­ly 2×; from mid-en­gi­neer­ing to en­gi­neer­ing is an­oth­er 2×; from en­gi­neer­ing to spe­cial­ty is roughly 2–2.5×; from spe­cial­ty to ultra is an­oth­er 2–4×. Pro­cure­ment de­ci­sions should map the cost tier to the ap­pli­ca­tion's bind­ing con­straint.</em></sub>
#### 27.2 Quality signals and vendor selection

Three ob­serv­able sig­nals dis­tin­guish qual­i­ty man­u­fac­tur­ers from bud­get-tier pro­duc­ers, often more re­li­ably than price alone:

**Di­am­e­ter tol­er­ance.** ±0.02 mm is the en­gi­neer­ing-grade tar­get for 1.75 mm fil­a­ment. ±0.03 to ±0.05 mm is ac­cept­able for com­mod­i­ty use; loos­er than ±0.05 mm pro­duces vis­i­ble ex­tru­sion-rate vari­a­tion in the print­ed bead. **Batch con­sis­ten­cy.** Ven­dors that pub­lish lot codes and pro­vide con­sis­tent color and me­chan­i­cal prop­er­ties across batch­es are the en­gi­neer­ing-grade choice; bud­get brands often show batch-to-batch color drift and me­chan­i­cal vari­ance. **TDS depth.** Pub­lished TDS data — par­tic­u­lar­ly print­ed-spec­i­men ten­sile val­ues, not just resin-grade val­ues — dis­tin­guish­es en­gi­neer­ing-ori­ent­ed ven­dors from mar­ket­ing-ori­ent­ed ones. The depth and speci­fici­ty of the TDS cor­re­lates strong­ly with the un­der­ly­ing prod­uct con­sis­ten­cy.

#### 27.3 Recycled-content programs

A grow­ing set of ven­dors offer re­cy­cled-con­tent prod­ucts that the mak­ers po­si­tion as close to vir­gin ma­te­ri­al on the head­line en­gi­neer­ing met­rics, though in­de­pen­dent com­par­i­son is lim­it­ed and re­pro­cess­ing his­to­ry af­fects any given batch. **3D-Fuel Re­Fu­el** re­pro­cess­es post-in­dus­tri­al PCTG, with the ven­dor re­port­ing re­ten­tion of the ISO 527 ten­sile en­ve­lope of vir­gin Pro PCTG. **Fiber­l­ogy R PP** is 100% post-con­sumer/post-in­dus­tri­al polypropy­lene with ven­dor-doc­u­ment­ed me­chan­i­cal prop­er­ties match­ing vir­gin Fiber­l­ogy PP. **Braskem FL900PP-CF** uses 100% re­cy­cled car­bon fiber feed­stock in the PP ma­trix. **Fishy Filaments Porthcurno** (sold in partnership with Fillamentum) is 100% ocean-recovered PA6 from end-of-life fishing nets (Ch. 13). An adjacent sustainability program — not a recycled-content product — is **Polymaker PolyTerra PLA**: virgin bio-based PLA with carbon offsetting, shipped on a cardboard rather than plastic spool. These prod­ucts are real progress over straight vir­gin fil­a­ment; treat them as mar­gin­al im­prove­ments to main­stream pro­cure­ment rather than as li­cense to print waste­ful­ly.

#### 27.4 Procurement strategy by use case

**Hob­by­ist or ca­su­al user:** stick to com­mod­i­ty and mid-en­gi­neer­ing tiers (PLA, PETG, PCTG, basic PC blend, TPU 95A) and one or two bud­get-tier brands plus one en­gi­neer­ing-tier brand for ref­er­ence. Buy in 1 kg spools; bulk pro­cure­ment doesn't pay back un­less the print vol­ume sup­ports it. **Maker space or pro­to­typ­ing shop:** stan­dard­ize on en­gi­neer­ing-tier brands (Prusa­ment, Bambu, Poly­mak­er, Spec­trum) for pre­dictable re­sults; bud­get tier as a sec­ondary op­tion for cos­met­ic work. Bulk 2.5 kg spools and 5 kg re­fills are cost-ef­fec­tive. **En­gi­neer­ing qual­i­fi­ca­tion or pro­duc­tion work:** spe­cial­ty-tier and en­gi­neer­ing-tier brands with pub­lished TDS data are manda­to­ry; bulk pro­cure­ment of spe­cif­ic batch codes pre­serves re­peata­bil­i­ty. The cost step up the tier lad­der is usu­al­ly worth it for parts that will be test­ed or cer­ti­fied.

### 28. Tribological filaments

Tri­bo­log­i­cal fil­a­ments are en­gi­neered for parts whose bind­ing con­straint is wear at a mov­ing in­ter­face — gears, bush­ings, cams, slides, bear­ing sur­faces, guides. The rel­e­vant fail­ure mode is not frac­ture under load or creep at tem­per­a­ture but the grad­u­al loss of ma­te­ri­al and di­men­sion­al ac­cu­ra­cy as two sur­faces rub. The poly­mers cov­ered in this chap­ter ap­pear else­where in the vol­ume under their chem­istry fam­i­lies — iglidur tribo-grades are commonly inferred to be PA-based, though igus does not disclose the base polymer (Chapter 13), PC/PTFE is a poly­car­bon­ate com­pos­ite (Chap­ter 15), POM is its own fam­i­ly (Chap­ter 17) — but the tri­bo­log­i­cal use case cuts across all of them, which is why it earns a cross-cut­ting chap­ter rather than liv­ing in­side any sin­gle poly­mer fam­i­ly. This chap­ter con­sol­i­dates the wear-grade op­tions and gives the vo­cab­u­lary need­ed to choose be­tween them.

#### 28.1 A short tribology primer

Four pa­ram­e­ters gov­ern whether a print­ed part sur­vives in a wear ap­pli­ca­tion. Spec­i­fy­ing a tribo fil­a­ment with­out un­der­stand­ing them is guess­work.

**Co­ef­fi­cient of fric­tion (COF).** The ratio of fric­tion force to nor­mal force at a slid­ing in­ter­face, re­port­ed as a dy­nam­ic value (slid­ing) and a stat­ic value (break­away). Low COF means less re­sis­tance, less fric­tion­al heat­ing, and less en­er­gy lost in the mech­a­nism. En­gi­neer­ing tri­bopoly­mers reach dy­nam­ic COF val­ues of 0.10–0.25 against steel dry; un­filled en­gi­neer­ing poly­mers like PA6 or PETG run 0.30–0.45. COF is not a fixed ma­te­ri­al con­stant — it de­pends on the coun­ter­face ma­te­ri­al, sur­face fin­ish, load, slid­ing speed, and tem­per­a­ture — so ven­dor COF val­ues are com­par­a­tive in­di­ca­tors, not de­sign al­low­ables.

**Wear rate (spe­cif­ic wear rate, k).** The vol­ume of ma­te­ri­al lost per unit of slid­ing dis­tance per unit of normal load, with SI units of mm<sup>3</sup>/(N·m). It is the sin­gle most di­rect mea­sure of how long a wear part will last. Tri­bo­log­i­cal­ly op­ti­mized poly­mers re­port k val­ues one to two or­ders of mag­ni­tude below their un­filled base resin. A part that loses 0.05 mm of wall over a ser­vice life is func­tion­al; the same part in a high-k ma­te­ri­al loses 0.5 mm and fails on clear­ance or back­lash.

**PV limit.** The prod­uct of con­tact pres­sure (P) and slid­ing ve­loc­i­ty (V) de­fines the ther­mal-me­chan­i­cal en­ve­lope of a slid­ing part. Every tri­bopoly­mer has a PV limit above which fric­tion­al heat gen­er­a­tion out­runs heat dis­si­pa­tion, the con­tact sur­face soft­ens, and wear ac­cel­er­ates cat­a­stroph­i­cally. The PV limit is the rea­son a bush­ing that runs cool at low speed fails at high speed under the same load. De­sign wear parts to op­er­ate well below the pub­lished PV limit; FDM-print­ed parts should be de­r­at­ed fur­ther be­cause layer-line poros­i­ty re­duces ther­mal con­duc­tiv­i­ty and the ef­fec­tive con­tact area is lower than a mold­ed equiv­a­lent.

**Coun­ter­face and lu­bri­ca­tion regime.** Tri­bo­log­i­cal per­for­mance is a prop­er­ty of the pair, not the poly­mer alone. A poly­mer slid­ing against hard­ened steel be­haves dif­fer­ent­ly than the same poly­mer against alu­minum, against an­oth­er poly­mer, or against it­self. Dry-run­ning (self-lu­bri­cat­ing) tri­bopoly­mers are for­mu­lat­ed with solid lu­bri­cants — PTFE, sil­i­cone, graphite, or molyb­de­num disul­fide dis­persed in the ma­trix — so they need no ap­plied grease or oil; this is the dom­i­nant use case for print­ed wear parts, be­cause ap­plied lu­bri­cant at­tracts grit and many print­ed mech­a­nisms can­not be re­lu­bri­cat­ed in ser­vice. Lu­bri­cat­ed ser­vice (with grease or oil) low­ers wear fur­ther but is rarely the de­sign in­tent for FDM parts. Poly­mer-on-poly­mer pairs should mix chemistries — POM against PA, for ex­am­ple — be­cause iden­ti­cal poly­mers in slid­ing con­tact tend to gall and ad­he­sive­ly trans­fer ma­te­ri­al.

**An an­isot­ropy caveat spe­cif­ic to FDM.** A print­ed wear sur­face is not iso­trop­ic. Layer lines cre­ate a di­rec­tion­al tex­ture; slid­ing across the layer lines wears dif­fer­ent­ly than slid­ing along them, and a sur­face formed by the top or bot­tom layer dif­fers from one formed by the perime­ter walls. Wher­ev­er pos­si­ble, ori­ent the part so the wear sur­face is formed by smooth perime­ter ex­tru­sion rather than stepped layer band­ing, and ex­pect a break-in pe­ri­od dur­ing which high as­per­i­ties are worn flat be­fore the steady-state wear rate is reached.

#### 28.2 Wear-grade filament survey

The hob­by­ist-ac­ces­si­ble tri­bo­log­i­cal fil­a­ment mar­ket clus­ters into four groups: ded­i­cat­ed tri­bopoly­mer com­pounds (the igus iglidur fil­a­ment fam­i­ly), PTFE-mod­i­fied com­pos­ites of oth­er­wise-con­ven­tion­al poly­mers, neat POM, and the car­bon-fiber-re­in­forced en­gi­neer­ing grades that de­liv­er wear re­sis­tance as a side ef­fect of stiff­ness.

| **Filament** | **Base / type** | **Tribological character** | **Best use** |
| --- | --- | --- | --- |
| **igus iglidur I150** | Tribopolymer with solid lubricant (base polymer undisclosed; commonly inferred PA-class) | Dry-running; low wear against steel and against itself; 65 °C continuous limit; not the food-contact grade — igus positions i151 as the FDA / EU 10/2011-compliant, optically detectable grade | Gears, bushings, sliding parts in general service; specify i151 for food-adjacent work |
| **igus iglidur I180** | Tribopolymer, higher-temperature grade | Dry-running; wear-rated similarly to I150; 100 °C continuous service vs I150's 65 °C; enclosure recommended for printing | Wear parts at service temperatures beyond I150's 65 °C limit |
| **igus iglidur RW370 / J-class** | High-temperature and specialty tribopolymer grades | Dry-running; extended PV envelope or temperature range per grade. RW370 is industrial-tier — ~350–360 °C nozzle, bed >180 °C, chamber ≥160 °C — far beyond the prosumer envelope, like the PEI/PEEK rows | Wear parts at elevated temperature or higher PV than I150 tolerates; RW370 only via industrial hardware or outsourcing |
| **PC/PTFE (e.g. Spectrum)** | Polycarbonate matrix + dispersed PTFE | Low COF from the PTFE phase; PC matrix carries structural load and heat | Load-bearing wear parts that also need PC-class stiffness and HDT |
| **POM (acetal — Gizmo Dorks)** | Neat polyoxymethylene | Low COF, excellent fatigue resistance, low and stable wear; no solid-lubricant additive needed | Gears, cams, low-friction mechanisms; the default printed-gear material |
| **PETG-PTFE** | PETG matrix + dispersed PTFE | Lower COF than neat PETG; modest wear improvement; easy to print | Light-duty sliding parts where PETG printability is wanted and loads are low |
| **PA-CF wear grades** | Carbon-fiber-reinforced nylon (PA6-CF, PA12-CF) | Wear resistance as a by-product of fiber stiffness; abrasive to the counterface | Stiff structural parts with incidental wear; not a first choice for pure bushings |
| **PA + solid-lubricant blends** | Nylon compounded with PTFE, MoS<sub>2</sub>, or graphite | Dry-running; between neat PA and dedicated tribopolymers on wear | General wear parts where a dedicated tribopolymer is unavailable |

<sub><em>Table 28.1 — Hob­by­ist-ac­ces­si­ble tri­bo­log­i­cal fil­a­ments. The igus iglidur fil­a­ment fam­i­ly is the only group en­gi­neered specif­i­cal­ly and sole­ly for wear; the oth­ers de­liv­er tri­bo­log­i­cal per­for­mance as ei­ther a PTFE-ad­di­tive mod­i­fi­ca­tion (PC/PTFE, PETG-PTFE) or an in­her­ent prop­er­ty of the base poly­mer (POM) or the re­in­force­ment (PA-CF). Pick­ing a CF-re­in­forced grade for a pure bush­ing ap­pli­ca­tion is a com­mon error — the fiber that pro­vides stiff­ness also abrades the metal shaft run­ning in­side it.</em></sub>

**The iglidur fil­a­ment fam­i­ly** is igus's adap­ta­tion of its mold­ed tri­bopoly­mer bush­ing ma­te­ri­als to FDM fil­a­ment form. The grades carry the same nam­ing as the mold­ed-part and bar-stock lines: I150 is the general-purpose dry-running grade and the most widely stocked (the igus i151 page explicitly says to choose I150 only if FDA food conformity is not necessary — i151 is the food-compliant, optically detectable blue grade); I180 extends continuous service temperature to 100 °C versus I150's 65 °C at the cost of more demanding processing (enclosure recommended); specialty grades extend the temperature or PV envelope further. All are for­mu­lat­ed to run dry — the solid lu­bri­cant is dis­persed through the poly­mer, so a fresh­ly print­ed part is self-lu­bri­cat­ing with no break-in grease re­quired. iglidur fil­a­ment is the en­gi­neer­ing de­fault when wear is the pri­ma­ry de­sign con­straint and the part does not also need to carry a heavy struc­tural load.

**PTFE-mod­i­fied com­pos­ites** — PC/PTFE and PETG-PTFE — take a con­ven­tion­al ma­trix poly­mer and dis­perse PTFE through it to lower the co­ef­fi­cient of fric­tion. They are not equiv­a­lent. PC/PTFE keeps poly­car­bon­ate's stiff­ness, im­pact tough­ness, and ~110–140 °C ser­vice en­ve­lope, so it suits wear parts that also carry load or see heat; it de­mands an all-metal ho­tend and the PC-class process dis­ci­pline of §15.7. PETG-PTFE is a light-duty ma­te­ri­al — it prints as eas­i­ly as PETG and low­ers fric­tion use­ful­ly, but the wear im­prove­ment over neat PETG is mod­est and the PETG ma­trix lim­its it to low loads and near-room-tem­per­a­ture ser­vice. Treat PETG-PTFE as a fric­tion-re­duc­tion con­ve­nience, not a true bear­ing ma­te­ri­al.

**POM** de­serves its stand­ing as the de­fault print­ed-gear ma­te­ri­al. It de­liv­ers a low and sta­ble co­ef­fi­cient of fric­tion, ex­cel­lent fa­tigue re­sis­tance under cyclic tooth load­ing, and a low wear rate with­out any solid-lu­bri­cant ad­di­tive — the tri­bo­log­i­cal be­hav­ior is in­trin­sic to the ac­etal chem­istry. The trade-offs are cov­ered in §17.2: dif­fi­cult bed ad­he­sion and a gen­uine formalde­hyde-emis­sion haz­ard that man­dates ven­ti­la­tion. Where those can be man­aged, POM out­per­forms every PTFE-mod­i­fied com­pos­ite on gear and cam duty. POM against PA — ac­etal gear on a nylon gear, or ac­etal on an iglidur bush­ing — is a par­tic­u­lar­ly good poly­mer-on-poly­mer pair­ing be­cause the dis­sim­i­lar chemistries re­sist galling.

#### 28.3 Selecting and designing a wear part

Match the ma­te­ri­al to the dom­i­nant duty. **For gears and cams** — cyclic tooth con­tact, mod­er­ate load, the fail­ure mode is tooth wear and ris­ing back­lash — POM is the first choice, with iglidur I150 the al­ter­na­tive when POM's bed ad­he­sion or ven­ti­la­tion re­quire­ments can­not be met. **For plain bush­ings and slid­ing bear­ings** — con­tin­u­ous rub­bing against a shaft, the fail­ure mode is bore wear and grow­ing clear­ance — a ded­i­cat­ed iglidur grade is the en­gi­neer­ing an­swer; the dry-run­ning for­mu­la­tion is ex­act­ly the de­sign in­tent. **For load-bear­ing wear parts** — a slide or wear pad that also car­ries struc­tural load or sees heat — PC/PTFE is the choice be­cause the poly­car­bon­ate ma­trix sup­plies stiff­ness and ther­mal head­room that nei­ther POM nor iglidur match­es. **For light-duty low-fric­tion parts** — a draw­er slide, a low-load guide, a part where smooth mo­tion mat­ters more than ser­vice life — PETG-PTFE is ad­e­quate and the eas­i­est of the group to print. **Avoid CF-re­in­forced grades for pure bush­ings**: the ex­posed car­bon fiber abrades a metal coun­ter­face, and the ap­pli­ca­tion is bet­ter served by a ded­i­cat­ed tri­bopoly­mer.

Three de­sign prac­tices ma­te­ri­al­ly ex­tend print­ed wear-part life. **Print the wear sur­face from perime­ter walls, not layer band­ing** — ori­ent the part so the slid­ing face is formed by smooth perime­ter ex­tru­sion, which gives a more uni­form sur­face and a lower steady-state wear rate. **Use high wall and in­fill den­si­ty at the con­tact zone** — in­ter­nal poros­i­ty be­neath a wear sur­face re­duces both load ca­pac­i­ty and ther­mal con­duc­tion, push­ing the part to­ward its PV limit soon­er; solid or near-solid in­fill under bear­ing sur­faces is worth the ma­te­ri­al. **Allow for break-in** — print­ed wear sur­faces shed high as­per­i­ties dur­ing the first hours of ser­vice be­fore reach­ing steady-state wear, so size clear­ances ex­pect­ing a small ini­tial di­men­sion­al change, and where the ap­pli­ca­tion is crit­i­cal, run a de­lib­er­ate low-load break-in be­fore putting the part into full ser­vice.

Cross-ref­er­ences: iglidur cal­i­bra­tion val­ues ap­pear in Ap­pen­dix B and the PA-fam­i­ly process guid­ance in §13.5; PC/PTFE process and the manda­to­ry all-metal-ho­tend re­quire­ment are in §15.7; POM bed ad­he­sion, the formalde­hyde-emis­sion haz­ard, and ven­ti­la­tion re­quire­ments are in §17.2 and §5.3.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part XI — Support and niche polymers](FDM-Part-XI-Support-and-Niche)  ·  [Appendices ›](FDM-Appendices)

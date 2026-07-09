[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part VI — Polyamides

_The polyamide fam­i­ly in FDM splits clean­ly into two tiers: aliphat­ic ny­lons (PA6, PA66, PA12, PA612, PA11) — the clas­sic en­gi­neer­ing fil­a­ments where the dom­i­nant vari­able is mois­ture; and the semi-aro­mat­ic PPA fam­i­ly — where higher T<sub>g</sub>, higher HDT, and an order-of-mag­ni­tude re­duc­tion in mois­ture sen­si­tiv­i­ty come at the cost of nar­row­er pro­cess­ing win­dows and ac­tive cham­ber re­quire­ments._

### 13. Aliphatic nylons (PA6, PA66, PA12, PA612, PA11)

Aliphat­ic ny­lons are the orig­i­nal en­gi­neer­ing ther­mo­plas­tics — re­peat­ing amide (–CO–NH–) link­ages along an oth­er­wise aliphat­ic back­bone, semi-crys­talline, with me­chan­i­cal en­velopes that span from PA6's stiff-and-strong-when-dry through PA12's sta­ble-but-mod­est to the tough­ness of PA11. In FDM the dom­i­nant vari­able is mois­ture: the same hy­dro­gen-bond­ing net­work that gives ny­lons their stiff­ness and crys­tallini­ty makes them hy­gro­scop­ic to a de­gree that ma­te­ri­al­ly changes every process and prop­er­ty num­ber in this chap­ter. Dry­ing is manda­to­ry, not op­tion­al.

#### 13.1 Chemistry and the dominant subtypes

Ny­lons are named by the car­bon count of the monomers. **PA6** is the ho­mopoly­mer of capro­lac­tam — a sin­gle six-car­bon re­peat­ing unit. **PA66** poly­mer­izes hex­am­ethylene­di­amine with adipic acid — a six-car­bon di­amine and a six-car­bon diacid. **PA12** is the ho­mopoly­mer of lau­ro­lac­tam, a twelve-car­bon ring. **PA612** con­dens­es hex­am­ethylene­di­amine with twelve-car­bon do­de­cane­dioic acid. **PA11** is the ho­mopoly­mer of 11-aminounde­canoic acid, de­rived from cas­tor oil. The car­bon count drives the head­line prop­er­ty dif­fer­ences: more car­bons be­tween amide groups means lower amide den­si­ty, which means lower mois­ture up­take, lower melt­ing point, and lower bulk stiff­ness — but bet­ter di­men­sion­al sta­bil­i­ty in humid ser­vice.

Co-polyamides (CoPA) — ran­dom copoly­mers blend­ing two or more nylon chemistries, most com­mon­ly PA6/PA66 — sit be­tween their par­ent grades on every axis. CoPA fil­a­ments are the most com­mon entry-level nylon SKU in the con­sumer mar­ket and are often what is meant by an un­brand­ed "Nylon" list­ing.

| **Polymer** | **Repeat unit** | **T<sub>m</sub>(°C)** | **Sat. moisture (%)** | **Position in FDM** |
| --- | --- | --- | --- | --- |
| **PA6** | caprolactam (C6 amide) | 215–225 | ~8–10 | Strong, stiff, dry; high moisture sensitivity |
| **PA66** | HMDA + adipic acid (C6+C6) | 255–265 | ~6–8 | Higher T<sub>m</sub> than PA6; rare in filament because T<sub>m</sub> pushes the process window |
| **PA12** | laurolactam (C12 amide) | 175–180 | ~1.5 | Dimensional-stability default; lower mechanical envelope than PA6 |
| **PA612** | HMDA + DDDA (C6+C12) | 210–220 | ~3 | Balance: PA12-like moisture; stiffness intermediate, closer to PA12 than PA66 |
| **PA11** | 11-aminoundecanoic acid (C11) | 180–190 | ~1.9 | Toughness-leading; bio-sourced; rare in unfilled filament |
| **CoPA** | PA6/PA66 random copolymer | 195–215 | ~5–8 | Entry-level; most generic "Nylon" filaments; cosmetic and prototyping |

<sub><em>Table 13.1 — Aliphat­ic nylon sub­types in com­mer­cial FDM fil­a­ment. The mois­ture col­umn re­ports sat­u­ra­tion up­take (full im­mer­sion / 100% RH equi­lib­ri­um) per resin TDS data, not print­ed-part data and not the much lower 50% RH equi­lib­ri­um value — for PA6 the two dif­fer by rough­ly 3–4× (sat­u­ra­tion ~8–10% vs ~2.5–3% at 50% RH). Print­ed spec­i­mens pick up mois­ture faster (more sur­face area, layer-line poros­i­ty) but reach sim­i­lar sat­u­ra­tion lev­els. Skip this table at your peril: match­ing the wrong sub­type to a humid ser­vice en­vi­ron­ment is the most com­mon fail­ure mode in nylon FDM, well ahead of any print-pa­ram­e­ter mis­take.</em></sub>
#### 13.2 The moisture problem

The polyamide hy­dro­gen bond is what makes ny­lons strong and what makes them ab­sorb water. Water mol­e­cules in­sert be­tween amide groups, plas­ti­cize the poly­mer (low­er­ing T<sub>g</sub>), re­duce stiff­ness, and in­crease elon­ga­tion. The ef­fect is large: PA6 equi­li­brat­ed at or­di­nary room hu­mid­i­ty loses rough­ly 60% of its bend­ing mod­u­lus rel­a­tive to its dry state, and its T<sub>g</sub> can shift from ~55 °C dry to below room tem­per­a­ture wet. PA12 and PA612, with lower amide den­si­ty, show much small­er swings (15–35% mod­u­lus loss at the same hu­mid­i­ty-con­di­tioned state). This is the most im­por­tant prop­er­ty axis in se­lect­ing an aliphat­ic nylon and is the prin­ci­pal rea­son the PPA fam­i­ly (Chap­ter 14) ex­ists at all.

Three prac­ti­cal con­se­quences. **First**, every nylon TDS quotes "dry as-mold­ed" val­ues un­less ex­plic­it­ly la­beled as con­di­tioned; planned ser­vice should de­r­ate those by the ap­pro­pri­ate hu­mid­i­ty-con­di­tioned fac­tor — using the equi­lib­ri­um value for the ex­pect­ed ser­vice hu­mid­i­ty, or the sat­u­ra­tion value where the part will be im­mersed or run con­tin­u­ous­ly wet — un­less it will op­er­ate in low hu­mid­i­ty. **Sec­ond**, fil­a­ment that has equi­li­brat­ed with room air will print poor­ly — the water flash­es to steam in the melt zone, pro­duc­ing sur­face rough­ness, string­ing, micro-bub­bles in the bead, and se­vere layer-ad­he­sion loss. Ac­tive dry­ing be­fore print­ing is manda­to­ry; see §3.5 for the dry­ing-pro­to­col table. **Third**, post-print con­di­tion­ing can be ex­ploit­ed de­lib­er­ate­ly: a PA6 part con­di­tioned to equi­lib­ri­um in a con­trolled humid en­vi­ron­ment trades stiff­ness for im­pact tough­ness and is more di­men­sion­al­ly sta­ble there­after than the as-print­ed dry part. Con­di­tion­ing is a de­lib­er­ate en­gi­neer­ing step in some in­dus­tri­al nylon work­flows; the re­sult­ing di­men­sions and me­chan­i­cal en­ve­lope must be char­ac­ter­ized em­pir­i­cal­ly.

#### 13.3 Property envelope

The table below col­lects typ­i­cal FDM-print­ed val­ues across the dom­i­nant aliphat­ic ny­lons. Where ven­dor TDS quote dry-as-print­ed and wet-con­di­tioned val­ues both, both are shown — the gap is the sin­gle most use­ful num­ber on the page.

| **Polymer** | **T<sub>g</sub> dry (°C)** | **HDT @ 0.45 MPa (°C)** | **Tensile (MPa)** | **Modulus (GPa)** | **Modulus loss dry**->**wet** |
| --- | --- | --- | --- | --- | --- |
| **PA6** | ~55 | ~155 | 70–85 dry / 40–55 wet | 2.0–3.0 / 0.8–1.5 | ~60% |
| **PA66** | ~70 | ~190 | 75–90 dry / 50–60 wet | 2.5–3.5 / 1.5–2.0 | ~40% |
| **PA12** | ~45 | ~145 | 45–55 dry / 40–50 wet | 1.1–1.5 / 1.0–1.3 | ~15% |
| **PA612** | ~50 | ~150 | 50–60 dry / 45–55 wet | 1.4–1.8 / 1.05–1.35 | ~25% |
| **PA11** | ~45 | ~150 | 50–65 dry / 45–55 wet | 1.0–1.4 / 0.8–1.1 | ~20% |
| **CoPA (PA6/66)** | ~55 | ~150 | 55–70 dry / 35–50 wet | 1.6–2.4 / 0.8–1.4 | ~45% |

<sub><em>Table 13.2 — Aliphat­ic nylon FDM prop­er­ty en­ve­lope. Dry val­ues are as-print­ed in a <=15% RH en­vi­ron­ment; wet val­ues are con­di­tioned to equi­lib­ri­um at ~23 °C, 50% RH (not full sat­u­ra­tion, which would be more se­vere). The dry-to-wet gap is the en­gi­neer­ing sig­nal: PA12 and PA11 are the right choic­es for parts that will see un­con­trolled hu­mid­i­ty in ser­vice. Con­fus­ing dry-only TDS val­ues with field per­for­mance is the most com­mon over-promis­ing error in nylon part de­sign.</em></sub>
#### 13.4 Reinforced grades (PA-CF, PA-GF)

Car­bon and glass re­in­force­ment dom­i­nate the com­mer­cial nylon fil­a­ment shelf. Chopped fiber at 10–25 wt% does three things at once: it rais­es stiff­ness by 2–4×, sup­press­es crys­tal­liza­tion shrink­age (be­cause fibers do not crys­tal­lize and phys­i­cal­ly re­strain the ma­trix; see §3.2), and re­duces mois­ture-driv­en mod­u­lus loss in ab­so­lute terms be­cause the fiber stiff­ness is un­changed by water. The cost is brittleness — elongation at break collapses to a few percent and unnotched impact drops sharply, even though notched Izod values may hold or improve — and abrasive wear on every con­tact sur­face from the ex­trud­er gear through the noz­zle bore. Hard­ened noz­zles are manda­to­ry; PCD or ruby tips ex­tend use­ful life from hun­dreds to thou­sands of print hours under heavy fiber load­ing (see §4.1).

CF and GF are not in­ter­change­able. Car­bon fiber gives the high­est spe­cif­ic stiff­ness, the low­est den­si­ty (PA6-CF20 prints at ~1.20 g/cm<sup>3</sup> vs un­filled PA6's 1.13), and a char­ac­ter­is­tic matte black sur­face. Glass fiber is rough­ly half the stiff­ness gain at lower cost, in any color, with sub­stan­tial­ly bet­ter im­pact re­ten­tion. For parts where stiff­ness-to-weight is the bind­ing con­straint (drone frames, end-ef­fec­tor tool­ing), CF wins. For im­pact-load­ed brack­ets, snap-fit hous­ings, or col­ored parts, GF is the bet­ter trade. Both re­duce the mois­ture gap rel­a­tive to the un­filled ma­trix but do not elim­i­nate it: a PA6-CF part still loses sub­stan­tial wet-state mod­u­lus, just from a high­er dry start­ing point. This is the em­pir­i­cal ob­ser­va­tion that drove the de­vel­op­ment of PPA-CF — cov­ered in Chap­ter 14.

#### 13.5 Print process and calibration

Aliphat­ic ny­lons share a process en­ve­lope at the upper end of Tier 2 hard­ware (see §4): noz­zles 240–290 °C, beds 60–110 °C, pas­sive en­clo­sure ben­e­fi­cial, ac­tive cham­ber not strict­ly re­quired for the di­men­sion­al­ly sta­ble grades (PA12, PA612, PA11) but rec­om­mend­ed for PA6 and PA66 on parts over ~80 mm. Bed ad­he­sion strat­e­gy is the sec­ond-most-im­por­tant vari­able after dry­ing.

| **Parameter** | **PA6 / PA66** | **PA12 / PA612** | **PA11** | **PA-CF / PA-GF** |
| --- | --- | --- | --- | --- |
| **Nozzle (°C)** | 260–280 | 245–275 | 245–270 | 265–295 |
| **Bed (°C)** | 90–110 | 70–90 | 60–85 | 90–110 |
| **Chamber** | passive 40–50 °C | open OK | open OK | passive 40–50 °C; active 55 °C for large parts |
| **Part cooling (%)** | 0–10 | 0–20 | 0–20 | 0–10 |
| **Max volumetric (mm<sup>3</sup>/s)** | 8–12 | 8–14 | 8–12 | 6–10 |
| **Pressure advance** | 0.030–0.06 | 0.025–0.05 | 0.025–0.05 | 0.04–0.08 |
| **Nozzle hardness** | brass OK | brass OK | brass OK | hardened mandatory; PCD/ruby preferred |
| **Drying** | 80–90 °C, 10–16 h | 70–80 °C, 8–12 h | 70–80 °C, 8–12 h | 90–110 °C, 8–10 h |
| **Bed surface** | G10 garolite, or PEI + PVP / glue | smooth PEI; G10 acceptable | smooth PEI; G10 acceptable | G10 garolite; PEI + Magigoo PA or PVP |

<sub><em>Table 13.3 — Aliphat­ic nylon process pa­ram­e­ters (0.4 mm noz­zle start­ing points). Per-spool cal­i­bra­tion on the ac­tu­al ma­chine is manda­to­ry; the val­ues above are the start­ing points the poly­mer chem­istry dic­tates. Skip­ping the dry­ing row is where most first-time nylon prints fail be­fore any other pa­ram­e­ter has a chance to be wrong.</em></sub>

Bed ad­he­sion de­serves a para­graph. G10 garo­lite is the en­gi­neer­ing de­fault for PA6, PA66, and any high-warp CF-re­in­forced nylon: it grips strong­ly dur­ing the print and re­leas­es clean­ly on full cool-down, with ef­fec­tive­ly no wear on the garo­lite sheet. Smooth PEI works for PA12, PA612, and PA11 (lower shrink­age, lower grip need­ed) and for short prints of PA6 over a glue-stick re­lease layer. Tex­tured PEI is ac­cept­able for PA12-fam­i­ly ma­te­ri­als but tends to over-grip PA6 and dam­age the sheet on re­moval. Magi­goo PA is the ded­i­cat­ed ad­he­sive in the Magi­goo fam­i­ly for the nylon class. Cryo­Grip Glacier — a frost-ef­fect en­gi­neered sheet — has been doc­u­ment­ed as a sta­ble cold-re­lease sur­face for CoPA at mod­er­ate bed tem­per­a­tures and worth know­ing about for prints where stan­dard garo­lite-on-mag­net stacks aren't avail­able.

#### 13.6 Brand landscape

The aliphat­ic nylon mar­ket has con­sol­i­dat­ed around a hand­ful of ven­dors with well-doc­u­ment­ed en­gi­neer­ing-grade SKUs.

| **Brand / line** | **Notable SKUs** | **Distinguishing notes** |
| --- | --- | --- |
| **Polymaker Fiberon** | PA6-CF20, PA612-CF15, PA6-GF25, PolyMide CoPA | Engineering line built on documented resin grades; 20% CF in PA6-CF20 gives ~8.6 GPa Young's modulus; PA612-CF15 is the practical choice when wet-state retention matters more than maximum stiffness. CoPA targets entry-level nylon use. |
| **Bambu Lab** | PA6-CF, PA6-GF, PAHT-CF, Support for PA/PET | PAHT-CF is PA12-based (not PPA — see §2.3 and Ch 14); PA6-CF and PA6-GF compete directly with Fiberon. Spool-deformation risk in dryers at the upper drying-temperature range. |
| **3DXTech CarbonX** | PA6 + CF, PA12 + CF | US industrial line; ISO 9001 manufacturing; rigorous published TDS data; price 1.5–2× consumer-tier equivalents. |
| **Prusament** | PA11-CF Carbon Fiber | PA11-CF is rare in the consumer market; bio-sourced PA11 matrix gives the impact-toughness leader among reinforced nylons. |
| **Overture** | Easy Nylon (CoPA) | CoPA matrix at consumer prices; entry-level toughness; CryoGrip Glacier validated as a compatible build surface. |
| **Fiberlogy** | Nylon PA12, PA12 + GF | European mainstream; PA12 unfilled in multiple colors; modest mechanical envelope but reliable printing. |
| **eSun, Creality, Sunlu** | Generic "Nylon" SKUs (CoPA or PA6 base) | Budget tier; specifications often incomplete; suitable for prototyping where mechanical performance is not on the spec sheet. |

<sub><em>Table 13.4 — Aliphat­ic nylon brand land­scape (early 2026). The Poly­mak­er Fiberon line and the Bambu PA-CF / PA-GF / PAHT-CF line are the two most thor­ough­ly doc­u­ment­ed con­sumer-ac­ces­si­ble prod­uct fam­i­lies; 3DX­Tech Car­bonX is the de­fault where in­dus­tri­al qual­i­fi­ca­tion is in scope. Cross-brand sub­sti­tu­tion with­in a poly­mer sub­type (PA6-CF from Brand A vs Brand B) is not free — fiber load­ing, ma­trix grade, and siz­ing chem­istry all shift the print­ed en­ve­lope by 10–25%.</em></sub>
#### 13.7 Reading datasheet figures critically

The TDS val­ues col­lect­ed in Table 13.2 are the right start­ing point for ma­te­ri­al se­lec­tion, but they are not what a print­ed part will de­liv­er. In­de­pen­dent test­ing of aliphat­ic-nylon fil­a­ments on con­trolled, uni­form equip­ment con­sis­tent­ly lands below the man­u­fac­tur­ers' pub­lished num­bers, and for this poly­mer fam­i­ly the short­fall is large enough to change de­sign de­ci­sions. This sec­tion ex­plains why the gap ex­ists and how to de­sign around it; it de­lib­er­ate­ly quotes no third-party mea­sured fig­ures, be­cause the re­li­able in­de­pen­dent datasets in this space are pub­lished under their own­ers' terms (see Ap­pen­dix D.1).

One point of method mat­ters first. Ven­dors pub­lish two stiff­ness num­bers: a Young's (ten­sile) mod­u­lus and a bend­ing (flex­u­ral) mod­u­lus, and the head­line mar­ket­ing fig­ure is usu­al­ly the ten­sile one - Poly­mak­er's wide­ly quot­ed "8.6 GPa" for PA6-CF20 is Young's mod­u­lus, not flex­u­ral. A bend­ing test mea­sures the flex­u­ral mod­u­lus, so any hon­est com­par­i­son against a bend­ing re­sult must use each datasheet's flex­u­ral-mod­u­lus fig­ure (ISO 178), XY ori­en­ta­tion, dry state — not the larg­er ten­sile head­line. Mix­ing the two is a com­mon way to man­u­fac­ture an ap­par­ent agree­ment, or an ap­par­ent scan­dal, that is re­al­ly just a units mis­match.

**Pub­lished bend­ing mod­u­lus over­states print­ed stiff­ness, and for aliphat­ic ny­lons the gap can ap­proach a fac­tor of two.** Two ef­fects com­pound. The first is gen­er­al to all filled fil­a­ments and is the same one §14.11 iden­ti­fies for polyph­tha­la­mides: datasheet mod­u­lus is de­rived from op­ti­mal­ly print­ed, fully dense spec­i­mens, while a real part car­ries layer-line poros­i­ty and im­per­fect fiber align­ment. The sec­ond is spe­cif­ic to ny­lons - they are hy­gro­scop­ic, and un­less a spec­i­men is print­ed bone-dry and test­ed im­me­di­ate­ly, ab­sorbed mois­ture plas­ti­cizes the ma­trix and drops the mod­u­lus fur­ther. A datasheet spec­i­men is a best case on both counts; a part print­ed and han­dled nor­mal­ly is not. The en­gi­neer­ing con­se­quence: for aliphat­ic ny­lons, do not treat pub­lished bend­ing mod­u­lus as a 20-30% over-es­ti­mate the way one might for a less mois­ture-sen­si­tive poly­mer - treat it clos­er to a ceil­ing, and de­sign from a con­ser­va­tive­ly de­r­at­ed value con­firmed on your own ma­chine.

**Heat fig­ures di­verge by method, and un­like mod­u­lus they do not err con­sis­tent­ly in one di­rec­tion.** Datasheet HDT (ISO 75, a de­fined-de­flec­tion test under a fixed load) and the de­for­ma­tion-tem­per­a­ture tests used by in­de­pen­dent re­view­ers are dif­fer­ent pro­ce­dures, so the two are not ex­pect­ed to match, and ob­served dif­fer­ences are method vari­ance rather than ev­i­dence that a ven­dor is over­stat­ing. The prac­ti­cal les­son is sim­ply that a lone heat num­ber on a datasheet means lit­tle with­out know­ing the test be­hind it. For ser­vice-tem­per­a­ture de­ci­sions, the con­tin­u­ous-ser­vice guid­ance in Ap­pen­dix A and the ap­pli­ca­tion-fit dis­cus­sion in §13.8 - built from T<sub>g</sub> and HDT to­geth­er - is a sounder basis than any sin­gle pub­lished fig­ure.

**Brand still moves the re­sult.** Two fil­a­ments sold under the same nom­i­nal class - say, PA6-CF from two dif­fer­ent mak­ers - can rank one way on their datasheets and the op­po­site way once print­ed and mea­sured. This is the cross-brand vari­ance §13.6 flags: fiber load­ing, ma­trix grade, and siz­ing chem­istry shift the print­ed en­ve­lope enough that datasheet stiff­ness is not a re­li­able way to rank two prod­ucts from dif­fer­ent man­u­fac­tur­ers. Where a ven­dor re­ports flex­u­ral mod­u­lus hon­est­ly as an ori­en­ta­tion-de­pen­dent range rather than a sin­gle num­ber - Prusa­ment does this for PA11-CF - that range is it­self the most ac­cu­rate thing the datasheet says about print­ed stiff­ness, and no sin­gle head­line fig­ure should be ex­pect­ed to re­place it.

#### 13.8 Application fit

Aliphat­ic ny­lons are the right choice when the part will see me­chan­i­cal load­ing at mod­est tem­per­a­ture (under ~80 °C con­tin­u­ous), the ser­vice en­vi­ron­ment is dry or con­trolled hu­mid­i­ty, and the fail­ure mode of in­ter­est is fa­tigue or wear rather than im­pact spike. Iglidur-class tribological grades (commonly inferred to be PA-based, though igus does not disclose the base polymer) are the canonical wear-bearing application. Drone com­po­nents and end-ef­fec­tor tool­ing are the canon­i­cal CF-re­in­forced ap­pli­ca­tions. Cable-man­age­ment hous­ings and er­gonom­ic grips are the canon­i­cal CoPA/PA12 ap­pli­ca­tions.

Aliphat­ic ny­lons are the wrong choice when the ser­vice en­vi­ron­ment is un­con­trolled hu­mid­i­ty and the de­sign de­pends on stiff­ness — the mod­u­lus loss is cat­a­stroph­ic for PA6 and sub­stan­tial for PA612 and PA11. PPA (Chap­ter 14) is the en­gi­neer­ing an­swer to that con­straint, at a cost pre­mi­um and a process-dis­ci­pline pre­mi­um. Aliphat­ic ny­lons are also the wrong choice when con­tin­u­ous ser­vice ex­ceeds 100 °C: PA11 and PA12 creep above their T<sub>g</sub>; PA6 holds shape bet­ter but loses too much mod­u­lus from the mois­ture in­ter­ac­tion. Above 100 °C con­tin­u­ous, the ap­pro­pri­ate op­tions are PPA, PC blends with high-PC con­tent (Chap­ter 15), or - at the high-per­for­mance tier - PPS or PEI (Chap­ter 18).

### 14. PPA / semi-aromatic polyamides — deep dive

Polyph­tha­la­mide (PPA) is a semi-crys­talline, semi-aro­mat­ic polyamide: the same amide back­bone as the aliphat­ic ny­lons of Chap­ter 13, but with one of the monomers — typ­i­cal­ly the diacid — re­placed by an aro­mat­ic ring (tereph­thal­ic or isoph­thal­ic acid). In its neat in­dus­tri­al resin form the aro­mat­ic ring stiff­ens the chain sub­stan­tial­ly, rais­ing the glass tran­si­tion and melt­ing point well above PA6 — the PA6T, PA9T, and PA10T chemistries of Table 14.1 melt be­tween 290 and 325 °C — and re­duc­ing sat­u­rat­ed mois­ture ab­sorp­tion to rough­ly one-fifth of PA6's value. The print­able PPA fil­a­ments this chap­ter sur­veys, how­ev­er, are not those neat high-tem­per­a­ture resins: to be ex­trud­able on pro­sumer hard­ware they are print­abil­i­ty-mod­i­fied to vary­ing de­grees, span­ning a range from heav­i­ly mod­i­fied copoly­mers with a marked­ly lower melt­ing point (com­mon­ly 230–260 °C) and a glass tran­si­tion near 80 °C (e.g. Bambu PPA-CF) to near-resin-class grades (e.g. 3DXTech HTN+CF with T<sub>g</sub> 125 °C and FibreX PPA+GF with T<sub>m</sub> 305 °C — industrial-tier materials that print far above the prosumer envelope; see §14.6), while keeping most of the moisture-resistance advantage. The read­er should hold both facts at once — PPA the resin class is a high-tem­per­a­ture fam­i­ly, but PPA the fil­a­ment is a mod­er­ate-tem­per­a­ture, low-mois­ture en­gi­neer­ing ma­te­ri­al. The trade for the fil­a­ment is still a nar­row­er pro­cess­ing win­dow than the aliphat­ic ny­lons, ac­tive-cham­ber re­quire­ments, hard­ened-noz­zle re­quire­ments for the re­in­forced grades (which is es­sen­tial­ly all com­mer­cial PPA fil­a­ment), and a price pre­mi­um of 2–4× over equiv­a­lent aliphat­ic PA-CF.

#### 14.1 Chemistry: the PPA subtype family

"PPA" is an um­brel­la for sev­er­al spe­cif­ic semi-aro­mat­ic polyamide chemistries, dis­tin­guished by the aliphat­ic di­amine paired with the aro­mat­ic diacid. The sub­type de­ter­mines the melt­ing point, mois­ture up­take, and bio-con­tent; fil­a­ment man­u­fac­tur­ers rarely dis­close which is in the spool.

| **Subtype** | **Monomers** | **T<sub>m</sub>(°C)** | **Saturated moisture (%)** | **Commercial position** |
| --- | --- | --- | --- | --- |
| **PA6T/X** | hexamethylenediamine + TPA, copolymerized (e.g. PA6T/66, PA6T/6I, PA6T/DT) | ~290–320 | ~2–3 | Dominant industrial PPA chemistry; underlies DuPont Zytel HTN and many compounded filaments. Pure PA6T melts above its decomposition temperature so it always ships as a copolymer. |
| **PA9T** | nonanediamine + TPA | ~306 | ~2.5–3.2 (24-h uptake 0.17) | Kuraray Genestar® flagship, marketed on its very low 24-hour water uptake; rare in third-party filament. |
| **PA10T** | decanediamine + TPA | ~316 | ~1.2–1.8 (24-h uptake 0.4) | Partly bio-sourced (decanediamine from castor oil); the lowest saturated uptake in the family. |
| **PA4T** | butanediamine + TPA | ~325 | n/p (C4 diamine raises amide density) | Newer chemistry, industrialized by DSM; high T<sub>m</sub> pushes processing to the very top of Tier 3 hardware. |

<sub><em>Table 14.1 — PPA subtype family. The moisture column reports saturation uptake (immersion equilibrium) on the same basis as Table 13.1; the far lower 24-hour figures that vendors headline are noted in parentheses. Filament TDSs almost never identify which sub­type is in the spool; sub­type-level iden­ti­fi­ca­tion is gen­er­al­ly only pos­si­ble through DSC anal­y­sis or via in­fer­ence from the re­port­ed T<sub>m</sub>. Treat the "PPA" label as a chem­istry fam­i­ly rather than a sin­gle ma­te­ri­al when com­par­ing spools across ven­dors.</em></sub>
#### 14.2 PPA vs aliphatic nylons: the four axes that matter

Com­pared head-to-head with the aliphat­ic ny­lons of Chap­ter 13, PPA wins on heat re­sis­tance, mois­ture sta­bil­i­ty, di­men­sion­al sta­bil­i­ty under load, and wet-state me­chan­i­cal re­ten­tion; aliphat­ic ny­lons win on print­abil­i­ty, cost, and un­filled tough­ness. The wet-state-re­ten­tion gap is the head­line.

| **Property** | **PA6** | **PA12** | **PA612** | **PPA filament (a)** |
| --- | --- | --- | --- | --- |
| **T<sub>g</sub>(°C)** | ~55 | ~45 | ~50 | ~80 |
| **HDT @ 0.45 MPa (°C)** | 150–170 | 140–150 | 150–160 | 80–230 |
| **Saturated moisture (%)** | ~8–10 | ~1.5 | ~3 | ~1–2.6 |
| **Stiffness loss dry**->**wet** | 60% | 15% | 25% | ~2–3% |
| **Print temp (°C)** | 260–280 | 245–275 | 245–275 | 280–320 |
| **Active chamber** | optional | optional | optional | recommended (55–65 °C) |
| **Relative filament cost** | $ | $$ | $$ | $$$ |

<sub><em>Table 14.2 — PPA vs aliphat­ic ny­lons. (a) The PPA col­umn gives FDM fil­a­ment-grade val­ues: the print­able PPA fil­a­ments sur­veyed in this chap­ter are print­abil­i­ty-mod­i­fied semi-aro­mat­ic copoly­mers with a glass tran­si­tion near 80 °C, not the neat high-tem­per­a­ture PA6T/PA9T resins of Table 14.1, whose T<sub>m</sub> sits at 290–325 °C. The HDT range spans unfilled PPA (~80 °C at 0.45 MPa) through the highest-HDT PPA-CF grades (~210–230 °C at 0.45 MPa; annealed consumer CF grades sit near 190–200 °C, and one GF grade reports 260 °C); see Table 14.5 and Appendix A. The sin­gle most con­se­quen­tial row is the fourth: PPA-CF re­tains the large ma­jor­i­ty of its dry-state stiff­ness in humid ser­vice, where PA6-CF loses about three-fifths of its bend­ing mod­u­lus. The exact wet-re­ten­tion fig­ure is grade-spe­cif­ic — the near-total re­ten­tion seen in the Table 14.6 mea­sure­ments is a Bambu PPA-CF re­sult, not a fam­i­ly con­stant — but the di­rec­tion holds across PPA grades. For au­to­mo­tive under-hood parts, out­door en­clo­sures, and any struc­tural ap­pli­ca­tion with un­con­trolled hu­mid­i­ty, this gap be­comes the en­gi­neer­ing case for pay­ing the PPA cost pre­mi­um.</em></sub>
#### 14.3 The PAHT / HTN / PPA labeling problem

Part I §2.3 in­tro­duced the mar­ket­ing mess: "PAHT" (Polyamide High-Tem­per­a­ture) orig­i­nal­ly re­ferred to PPA-based fil­a­ments around 2020–2022 but has been ap­plied across at least four dis­tinct base poly­mers. "HTN" (High-Tem­per­a­ture Nylon), used by 3DX­Tech for the Car­bonX HTN+CF prod­uct line, is func­tion­al­ly syn­ony­mous with PPA at the chem­istry level — both refer to semi-aro­mat­ic polyamides. The DuPont Zytel HTN trade fam­i­ly is sim­i­lar­ly a PPA prod­uct line (specif­i­cal­ly PA6T copoly­mers). This chap­ter con­sol­i­dates what's known about what each PAHT label ac­tu­al­ly con­tains.

| **Filament product** | **Actual base resin** | **Source / evidence** |
| --- | --- | --- |
| **Siraya Tech Fibreheart PAHT-CF (pre-2024)** | PPA | Rebranded to Fibreheart PPA-CF in late 2024 by the manufacturer; chemistry never changed. |
| **Bambu Lab PAHT-CF** | Modified PA12 | Distinct from Bambu Lab PPA-CF, which is true polyphthalamide. Both products are sold concurrently. |
| **BCN3D PAHT CF15** | Modified high-temperature PA (proprietary) | BCN3D does not publish the base polymer; mechanical envelope places it between PA6-CF and PPA-CF. |
| **Qidi PAHT-CF / PAHT-GF** | PPA | Packaging explicitly carries "(PPA-CF)" or "(PPA-GF)" parenthetically. |
| **Generic Asian-market PAHT-CF** | Modified PA6 or PA6/66 copolymers | Inferred from mechanical envelope and price; varies spool-to-spool. |

<sub><em>Table 14.3 — What "PAHT" ac­tu­al­ly means by ven­dor (as of early 2026). The fil­a­ment tech­ni­cal datasheet, not the SKU name, is the only re­li­able iden­ti­fi­er of un­der­ly­ing chem­istry. The in­dus­try trend since the mid-2024 Bambu PPA-CF launch has been to­ward ex­plic­it "PPA" nam­ing; the lega­cy PAHT spools con­tin­ue to cir­cu­late in dis­tri­bu­tion and on re­tail shelves.</em></sub>
#### 14.4 Reinforcement variants: unfilled, CF, CF-Core, GF

PPA reach­es com­mer­cial FDM fil­a­ment in four re­in­force­ment con­fig­u­ra­tions. Car­bon-fiber vari­ants dom­i­nate shelf space be­cause PPA's strong warp ten­den­cy (driv­en by its high crys­tallini­ty, sim­i­lar to PA6) is large­ly tamed by fiber re­in­force­ment, where the un­filled grade re­quires sub­stan­tial­ly more process dis­ci­pline. Un­filled PPA is rarer and is cur­rent­ly most ac­ces­si­bly sup­plied by Sir­aya Tech Fi­bre­heart PPA.

| **Form** | **Typical loading** | **Best for** | **Avoid for** |
| --- | --- | --- | --- |
| **Unfilled PPA** | 0% | Wear surfaces, gears, parts requiring impact toughness in addition to heat resistance; tappable threads | Large flat parts (warp without fiber restraint); high-tolerance dimensional work |
| **PPA-CF** | 10–25 wt% chopped CF | Structural brackets, drone frames, end-effector tooling, automotive under-hood, jigs and fixtures | Cyclic flexural loading (CF creates fatigue-failure planes); tight-tolerance parts unless annealed and conditioned |
| **PPA-CF Core** | 25% CF (concentrated in filament core), pure-PPA shell | PPA-CF applications where Z-axis layer adhesion is the binding constraint | Multi-material printers requiring uniform filament cross-section; cost-sensitive prints |
| **PPA-GF** | 10–20 wt% chopped GF | Structural parts where color matters, snap-fit and hinge geometry where CF brittleness causes failures, electronics housings | Maximum stiffness applications (CF wins on modulus); lowest cost (CF and GF are price-comparable) |

<sub><em>Table 14.4 — PPA re­in­force­ment vari­ants. CF-Core is a co-ex­trud­ed skin-core ar­chi­tec­ture: a pure-PPA outer shell that pro­motes Z-axis bond­ing with it­self from layer to layer, around a CF-rich core that car­ries the in-plane me­chan­i­cal load. Mix­ing vari­ants in a sin­gle multi-ma­te­ri­al print risks cham­ber-com­pat­i­bil­i­ty is­sues (see §14.10).</em></sub>
#### 14.5 Brand-by-brand property envelope

The table below con­sol­i­dates pub­lished TDS val­ues across the major brands for di­rect com­par­i­son. Val­ues are XY-di­rec­tion ten­sile and flex­u­ral data from each man­u­fac­tur­er's pub­lished datasheet — these are not from a uni­fied in­de­pen­dent test. Use them as rel­a­tive in­di­ca­tors; §14.11 ex­plains why these pub­lished fig­ures should be read as a ceil­ing rather than an ex­pec­ta­tion.

| **Brand · product** | **Tensile (MPa)** | **Flex mod. (GPa)** | **HDT (°C)** | **Reinforcement** |
| --- | --- | --- | --- | --- |
| **Siraya · Fibreheart PPA (unfilled)** | 72 | 3.4 | 81 (0.45 MPa) | 0% |
| **Siraya · Fibreheart PPA-CF** | 98 | 7.4 | 192 (0.45 MPa, anneal) | 15% CF |
| **Siraya · Fibreheart PPA-CF Core** | 121 | 9.5 | 199 (0.45 MPa, anneal) | 25% CF (core) |
| **Bambu Lab · PPA-CF** | 168 | ~10 | 227 | ~15–20% CF |
| **Bambu Lab · PAHT-CF (PA12-based)** | 90 | ~4 | 194 | ~15% CF |
| **3DXTech · CarbonX HTN+CF** | 106 | ~7.5–8 | ~195–240 | 15–20% CF |
| **3DXTech · FibreX PPA+GF15** | 115 | ~7 | 260 | 15% GF |
| **Raise3D · Industrial PPA CF** | 120 | ~7 | ~210 | 15% CF |
| **Qidi · PAHT-CF** | 110 | 6.9 | ~200 | 15% CF |
| **Qidi · PAHT-GF** | 85 | ~5 | ~180 | 15% GF |
| **Flashforge · PPA-CF (LUVOCOM)** | — | ~6 | 220 | 10% CF |

<sub><em>Table 14.5 — PPA fil­a­ment prop­er­ty en­ve­lope (2024–2026 TDS val­ues). HDT is load- and an­neal-state de­pen­dent and not re­port­ed on a sin­gle basis by every ven­dor; where a ven­dor pub­lish­es mul­ti­ple fig­ures the table gives the 0.45 MPa value with the an­neal state noted, and a brand's own datasheet should be con­sult­ed for the 1.80 MPa fig­ure. The Bambu Lab PPA-CF flex-mod­u­lus fig­ure of ~10 GPa is rough­ly twice the con­sumer-tier av­er­age, re­flect­ing both high­er fiber load­ing and process-tuned com­pound­ing; the price ratio of ~4× over equiv­a­lent-chem­istry Sir­aya Fi­bre­heart PPA-CF is real and ma­te­ri­al to pro­cure­ment. Wet-state val­ues vary sub­stan­tial­ly and are doc­u­ment­ed sep­a­rate­ly in §14.6 for prod­ucts where ven­dors pub­lish them.</em></sub>

#### 14.6 Brand survey

**Sir­aya Tech (Fi­bre­heart).** Sir­aya of­fers the broad­est PPA range ac­ces­si­ble to con­sumers. The line con­sists of Fi­bre­heart PPA (un­filled — orig­i­nal­ly sold as Fi­bre­heart PAHT), Fi­bre­heart PPA-CF (15% chopped CF, also orig­i­nal­ly PAHT-CF), and Fi­bre­heart PPA-CF Core (25% CF in a co-ex­trud­ed core with a pure-PPA shell, launched late 2024). The CF Core prod­uct specif­i­cal­ly tar­gets the high­er-priced tier with what Sir­aya ar­gues is su­pe­ri­or Z-axis layer ad­he­sion through its skin-core ar­chi­tec­ture. Pric­ing sits at rough­ly one-quar­ter the per-kilo­gram cost of the high­est-priced PPA-CF on the mar­ket for nom­i­nal­ly equiv­a­lent chem­istry. Fi­bre­heart PPA is the most ac­ces­si­ble un­filled true-PPA fil­a­ment in the con­sumer mar­ket.

**Bambu Lab.** Bambu launched its PPA-CF in mid-2024 at a price pre­mi­um po­si­tioned for in­dus­tri­al qual­i­fi­ca­tion work. The prod­uct TDS pub­lish­es the dry/wet prop­er­ty com­par­i­son that quan­ti­fies PPA's head­line value propo­si­tion — Table 14.6 below — and is one of the few PPA TDS to do so ex­plic­it­ly. A com­pan­ion PPA-GF was added in late 2025 / early 2026. Note that Bambu sells two dis­tinct prod­ucts with sim­i­lar names: Bambu PAHT-CF (PA12-based) and Bambu PPA-CF (true polyph­tha­la­mide); they are not the same fil­a­ment. PAHT-CF re­mains in the line­up as a bud­get op­tion rough­ly half the cost of true PPA-CF.

| **Property (XY direction)** | **Normal PA6-CF** | **Bambu PA6-CF** | **Bambu PAHT-CF** | **Bambu PPA-CF** |
| --- | --- | --- | --- | --- |
| **Bending modulus, dry (MPa)** | 4,870 | 5,460 | 4,230 | 9,860 |
| **Bending modulus, wet* (MPa)** | 1,890 | 3,560 | 3,640 | 9,620 |
| **Stiffness decline dry**->**wet** | 61.2% | 34.8% | 13.9% | 2.4% |
| **Bending strength, dry (MPa)** | 141 | 151 | 125 | 208 |
| **Bending strength, wet* (MPa)** | 67 | 95 | 115 | 202 |
| **Strength decline dry**->**wet** | 52.5% | 37.1% | 8.0% | 2.9% |
| **HDT @ 0.45 MPa (°C)** | — | — | 194 | 227 |

<sub><em>Table 14.6 — Bambu Lab PPA-CF Tech­ni­cal Data Sheet V1.0, XY ten­sile/flex­u­ral bars, 100% con­cen­tric in­fill. *Wet = sam­ple con­di­tioned to equi­lib­ri­um at ~25 °C, 55% RH (an in-ser­vice hu­mid­i­ty state, not full im­mer­sion sat­u­ra­tion). The 2.4% stiff­ness de­cline and 2.9% strength de­cline for Bambu PPA-CF wet-vs-dry are the em­pir­i­cal case for PPA over PA6-CF in any hu­mid­i­ty-ex­posed ap­pli­ca­tion; the 60%+ de­cline for un­filled-ma­trix PA6-CF is the prin­ci­pal fail­ure mode this chap­ter ex­ists to doc­u­ment. The heat row is HDT on the cited test basis, not a continuous max-use temperature; use RTI, creep/load state, humidity, and anneal state for continuous-service design.</em></sub>

**3DX­Tech (Car­bonX, Fi­breX).** The Grand Rapids, Michi­gan in­dus­tri­al line with the long­est con­tin­u­ous his­to­ry of PPA fil­a­ment pro­duc­tion. ISO 9001:2015 man­u­fac­tur­ing; HTN ter­mi­nol­o­gy rather than PPA in prod­uct names but the chem­istry is the same fam­i­ly. Car­bonX HTN+CF re­ports T<sub>g</sub> 125 °C and heat-resistance/HDT figures up to ~240 °C depending on test method; compare it against PEI only on the same load and method basis. FibreX PPA+GF15 reports HDT 260 °C and T<sub>m</sub> 305 °C — and prints accordingly: 3DXTech specifies a 365–390 °C nozzle, 140–160 °C bed, and chamber up to 140 °C, Tier-4 industrial hardware well outside the Table 14.7 window. Prices run 1.5–2× con­sumer equiv­a­lents; this is the de­fault choice when parts will see qual­i­fi­ca­tion test­ing.

**Poly­mak­er (Fiberon line — no­table ab­sence).** Poly­mak­er's Fiberon en­gi­neer­ing line is one of the most re­fined high-tem­per­a­ture fil­a­ment prod­uct fam­i­lies on the mar­ket, but as of early 2026 it does not in­clude a true PPA fil­a­ment. Poly­mak­er has tar­get­ed the PPA ap­pli­ca­tion space with PA6-CF20 (metal-re­place­ment po­si­tion­ing at mod­er­ate cost — see Ch 13 §13.6) and PPS-CF10 (ultra-high-tem­per­a­ture, flame-re­tar­dant — Ch 18). The ab­sence of a true PPA-CF leaves a gap that com­peti­tors have ac­tive­ly filled. Poly­mak­er typ­i­cal­ly back­fills en­gi­neer­ing-resin gaps on a 12–24 month ca­dence.

**Raise3D, Qidi, Flash­forge, BCN3D.** Raise3D's In­dus­tri­al PPA CF (15% CF) and PPA GF (15% GF) are sold pri­mar­i­ly for their in­dus­tri­al print­er line, with a PPA break­away sup­port fil­a­ment as a com­pan­ion prod­uct — a use­ful niche, since most ven­dors leave PPA users to fig­ure out sup­ports in­de­pen­dent­ly. Qidi sells PAHT-CF and PAHT-GF (both PPA-based, with PPA la­bel­ing par­en­thet­i­cal­ly on the pack­ag­ing) at bud­get pric­ing; Flash­forge uses LU­VO­COM® PPA-CF (Lehvoss com­pound) with 10% CF, re­port­ing HDT 220 °C and un­usu­al non-heat­ed-cham­ber com­pat­i­bil­i­ty for a PPA. BCN3D's PAHT CF15 is shipped pri­mar­i­ly for their in­dus­tri­al print­er fam­i­ly; the base poly­mer is undis­closed but the me­chan­i­cal en­ve­lope places it be­tween PA6-CF and PPA-CF.

#### 14.7 Print process and calibration

PPA's nar­row pro­cess­ing win­dow — driv­en by the small gap be­tween melt tem­per­a­ture and degra­da­tion onset, and by fast crys­tal­liza­tion on cool­ing — pro­duces less brand-to-brand vari­a­tion in rec­om­mend­ed pa­ram­e­ters than most poly­mer fam­i­lies. Start­ing points for 0.4 mm hard­ened-noz­zle hard­ware:

| **Parameter** | **Unfilled PPA** | **PPA-CF** | **PPA-GF** |
| --- | --- | --- | --- |
| **Nozzle (°C)** | 275–310 | 280–320 | 285–320 |
| **Bed (°C)** | 70–110 (Siraya: 70–80) | 90–120 | 90–120 |
| **Chamber** | 40–60 °C preferred | 55–65 °C active recommended | 55–65 °C active recommended |
| **Part cooling fan (%)** | brand-dependent (Siraya: 20–60) | 0; 5–15% overhangs only | 0; 5–15% overhangs only |
| **Print speed (mm/s)** | 30–60 | 30–80 | 30–80 |
| **Max volumetric (mm<sup>3</sup>/s)** | 7–9 | 8–12 | 8–12 |
| **Nozzle hardness** | hardened or brass OK | hardened steel mandatory | hardened steel mandatory |
| **Nozzle diameter (mm)** | 0.4+ | 0.4+ (0.6 preferred) | 0.4+ (0.6 preferred) |
| **Bed surface** | smooth PEI + glue stick / PVP / Magigoo PC | smooth PEI + glue stick / PVP / Magigoo PC; G10 garolite acceptable | smooth PEI + glue stick / PVP |

<sub><em>Table 14.7 — PPA start­ing print pa­ram­e­ters. The cham­ber row is the line be­tween mar­gin­al and con­sis­tent: pas­sive en­clo­sures will print small PPA-CF parts but in­ter­lay­er bond­ing falls off above ~80 mm Z-height as the upper-layer tem­per­a­ture drops below the crys­tal­liza­tion-onset win­dow. Active chamber is the engineering fix; see §4.3. The table covers the printability-modified prosumer PPA grades only; near-resin industrial grades (e.g. FibreX PPA+GF15: nozzle 365–390 °C, bed 140–160 °C, chamber to 140 °C) print far above this window and are exempt.</em></sub>
#### 14.8 Drying protocol

PPA fil­a­ment mois­ture up­take is grade-de­pen­dent: al­ways far below PA6, and rang­ing from PA12-class to some­what high­er de­pend­ing on for­mu­la­tion and re­in­force­ment — the car­bon-fiber grades sit at the low end, un­filled PPA some­what above. Mois­ture symp­toms in PPA prints are char­ac­ter­is­tic: fine string­ing de­spite well-tuned re­trac­tion, sur­face rough­ness, ooz­ing dur­ing trav­el moves, and — the struc­tural fail­ure mode — micro-bub­bles in the wall bead that de­stroy Z-axis layer ad­he­sion at in­ter­nal in­ter­faces in­vis­i­ble from the sur­face.

Dry­ing guid­ance for PPA varies more by brand than for most fil­a­ment fam­i­lies, and the chap­ter's Part I cross-ref­er­ence should be read as the con­ser­va­tive end of a range rather than a uni­ver­sal re­quire­ment. The Part I dry­ing-pro­to­col table (§3.5, Table 3.1) spec­i­fies PPA at the high end — up to 100–140 °C for 8–12 hours — which match­es Bambu's guid­ance for its high­er-melt­ing PPA-CF and suits the en­gi­neer­ing PPA grades; at that upper end a con­vec­tion oven gen­uine­ly out­per­forms a fil­a­ment dryer, since fil­a­ment dry­ers top out around 80–90 °C in prac­tice. Other cur­rent fil­a­ments spec­i­fy a marked­ly milder pro­to­col: Sir­aya Fi­bre­heart PPA calls for 80–100 °C for 4–6 hours, and Sir­aya PPA-CF for 100 °C for 4–6 hours, with both treat­ing dry­ing as need­ed only when mois­ture symp­toms ap­pear or the vac­u­um pack­ag­ing has been com­pro­mised. The prac­ti­cal rule is to fol­low the spool's own datasheet: an 80–90 °C fil­a­ment dryer is ad­e­quate for the Sir­aya-class grades and for re-dry­ing any opened spool, while the 100–140 °C oven sched­ule is re­served for the brands that spec­i­fy it. The upper limit on dry­ing tem­per­a­ture is a spool-sub­strate limit, not a poly­mer limit — dry­ing above ~80–100 °C ex­ceeds what most plas­tic spools tol­er­ate with­out de­form­ing, so ven­dors spec­i­fy­ing 100–140 °C pro­to­cols ship on heat-rated card­board spools (Bambu's are rated to 145 °C) or ex­pect re-spool­ing. Card­board spools tol­er­ate these tem­per­a­tures but in­tro­duce their own de­bris-shed­ding prob­lems.

Dur­ing the print it­self: dry-box stor­age with ac­tive des­ic­cant or ac­tive heat (low-end fil­a­ment dryer run­ning at 50–70 °C) is the prac­ti­cal stan­dard. Re-dry any spool that has sat open for more than 24 hours be­fore a se­ri­ous print.

#### 14.9 Annealing

PPA is semi-crystalline and responds well to annealing: the treatment increases crystallinity, im­proves HDT and Z-axis strength, and re­duces resid­u­al stress. Ven­dor sched­ules vary, with the more ag­gres­sive sched­ule be­long­ing to Bambu PPA-CF (120–140 °C, 6–12 h). Most con­sumer PPA-CF re­sponds well to 100–120 °C for 4–6 h with the part sup­port­ed in packed sand or salt dur­ing the heat soak to pre­vent sag of fine fea­tures.

**Unfilled PPA anneals too.** Siraya Tech markets Fibreheart PPA (unfilled) explicitly as an annealable filament and publishes a protocol — 80–100 °C for 4–8 hours with a natural cool-down in the oven — citing HDT, mechanical, and dimensional-stability gains (see Part I §3.6). Without fiber reinforcement the warp risk during the heat soak is higher than for the CF and GF variants, so support the part in packed sand or salt and favor robust geometries; but the vendor guidance is to anneal, not to avoid it.

#### 14.10 Multi-extruder and abrasive-handling considerations

Two PPA-spe­cif­ic fail­ure modes emerge on multi-ex­trud­er hard­ware that do not ap­pear on sin­gle-ex­trud­er Tier 3 set­ups.

**Fil­a­ment brit­tle­ness in­side the fil­a­ment path.** PPA-CF — es­pe­cial­ly at the high­er fiber load­ings — is brit­tle enough on the spool that bent fil­a­ment paths can snap it in­side PTFE tubes. PA6-CF tol­er­ates this; PPA-CF does not. On hard­ware with a mov­ing tool­head that flex­es the fil­a­ment tube as it re­turns to its home po­si­tion, the tube bend­ing angle near the tool­head is the fail­ure point. Prac­ti­cal mit­i­ga­tions: route the fil­a­ment through which­ever tool­head ex­pe­ri­ences less tube-bend­ing stress (typ­i­cal­ly the fixed-po­si­tion rather than the lift­ing ho­tend on dual-ho­tend sys­tems); re-route the PTFE tube into the largest prac­ti­cal bend ra­dius, re­liev­ing any twist set, be­fore print­ing PPA-CF; or feed the fil­a­ment from a dry box mount­ed close to the tool­head to min­i­mize the tube path length en­tire­ly. Ven­dor doc­u­men­ta­tion on this point is con­cen­trat­ed in the print­er-spe­cif­ic guides rather than the fil­a­ment TDS.

**Abra­sive-noz­zle com­pat­i­bil­i­ty with off­set cal­i­bra­tion.** Hard­ened steel, ruby, tung­sten car­bide, and PCD-tipped (E3D Di­a­mond­back) noz­zles are all en­gi­neered for the fiber-load­ed PPA ap­pli­ca­tion. PCD tips are electrically non-conductive, so printers that locate the nozzle by electrical contact with the bed cannot detect the tip — the metal nozzle body and the cobalt binder in the PCD compact still register on inductive or eddy-current sensors — requiring load-cell, mechanical, or camera-based offset calibration instead; this is men­tioned in §4.1 and be­comes op­er­a­tional­ly rel­e­vant when switch­ing from an aliphat­ic-nylon noz­zle to a PPA-grade noz­zle mid-spool.

**Multi-ma­te­ri­al cham­ber com­pat­i­bil­i­ty.** PPA-CF qual­i­fies as a high-tem­per­a­ture fil­a­ment in every ven­dor's com­pat­i­bil­i­ty scheme. It can­not be com­bined with low-tem­per­a­ture fil­a­ments (PLA, PETG, soft TPU) in the same print: the cham­ber and bed tem­per­a­tures re­quired for PPA-CF will soft­en and warp those ma­te­ri­als. Com­pat­i­ble-tier fil­a­ments in­clude other en­gi­neer­ing-grade ny­lons (PA6-CF, PAHT-CF, PA-GF), ABS, ASA, PC blends, PET-CF, PPS-CF, and ABS-GF. Com­pat­i­ble sup­port fil­a­ments are lim­it­ed; PPA-spe­cif­ic break­away sup­ports (no­tably the Raise3D In­dus­tri­al PPA break­away line) and same-ma­te­ri­al sol­u­ble strate­gies are the prac­ti­cal op­tions.

#### 14.11 Reading datasheet figures critically

Every value in Table 14.5 comes from a man­u­fac­tur­er's datasheet. In­de­pen­dent test­ing of PPA-class fil­a­ments on con­trolled, uni­form equip­ment shows those datasheet fig­ures should be read with the same cau­tion §13.7 ap­plies to the aliphat­ic ny­lons. This sec­tion de­scribes the pat­terns that recur across the PPA fam­i­ly with­out re­pro­duc­ing any third-party mea­sured num­bers; the re­li­able in­de­pen­dent datasets in this space are pub­lished under their own­ers' terms (see Ap­pen­dix D.1).

**Flex­u­ral mod­u­lus is con­sis­tent­ly over­stat­ed.** Across PPA-class prod­ucts, print­ed-part stiff­ness mea­sures below the datasheet fig­ure, and the gap tends to be widest on the high­est claims. This is not spe­cif­ic to one brand: TDS mod­u­lus is typ­i­cal­ly de­rived from in­jec­tion-mold­ed or op­ti­mal­ly-ori­ent­ed spec­i­mens, while a print­ed part car­ries layer-line poros­i­ty and im­per­fect fiber align­ment. Treat pub­lished mod­u­lus as a ceil­ing rather than an ex­pec­ta­tion, and de­r­ate it by rough­ly 20-30% for de­sign - then con­firm against a spec­i­men print­ed and con­di­tioned the way the real part will be.

**Heat fig­ures di­verge by method, not al­ways by di­rec­tion.** Datasheet HDT and the de­for­ma­tion-tem­per­a­ture tests used by in­de­pen­dent re­view­ers load the spec­i­men dif­fer­ent­ly, so the two are not ex­pect­ed to match - a prod­uct can mea­sure above its TDS heat fig­ure on one test and below it on an­oth­er with­out ei­ther num­ber being wrong. The take­away is that a sin­gle heat num­ber on a datasheet means lit­tle with­out know­ing the test be­hind it. For ser­vice-tem­per­a­ture de­ci­sions, the con­tin­u­ous-ser­vice guid­ance in Ap­pen­dix A and the ap­pli­ca­tion-fit dis­cus­sion in §14.12 - built from T<sub>g</sub> and HDT to­geth­er - is a sounder basis than any sin­gle pub­lished fig­ure.

**Di­min­ish­ing re­turns above ~20% fiber load­ing.** A pat­tern worth car­ry­ing into prod­uct se­lec­tion, and con­sis­tent with the §14.6 dis­cus­sion: once car­bon-fiber load­ing rises past rough­ly 20%, mea­sured stiff­ness tends to plateau while brit­tle­ness keeps in­creas­ing. A 25%-load­ed grade does not re­li­ably out-stiff­en a well-made 20% grade in a print­ed part, so a high­er head­line load­ing on the datasheet is not by it­self a rea­son to choose one PPA-CF prod­uct over an­oth­er. As with the ny­lons, fiber load­ing, ma­trix grade, and siz­ing chem­istry mean datasheet stiff­ness is not a de­pend­able way to rank prod­ucts from dif­fer­ent mak­ers; where in­de­pen­dent data ex­ists it is most use­ful as a cross-check on the rel­a­tive rank­ing, not as a sub­sti­tute for test­ing on your own ma­chine.

#### 14.12 Application fit

**Choose PPA when:** con­tin­u­ous ser­vice ex­ceeds 100 °C and a re­in­forced grade is used (en­gine-bay brack­ets, man­i­folds, oven-ad­ja­cent fix­tures — PPA-CF and PPA-GF carry the heat, while un­filled PPA fil­a­ment tops out near its ~75–85 °C HDT and is not the grade for sus­tained high-tem­per­a­ture load); ex­po­sure to fuels, oils, gly­cols, or ag­gres­sive clean­ers is ex­pect­ed (PPA outperforms PA6 in sustained hot-glycol, hot-oil, and salt exposure, though PA6 itself tolerates fuels and oils well at moderate temperatures); out­door parts need to re­tain stiff­ness through win­ter hu­mid­i­ty (PA6-CF loses >60% mod­u­lus wet, while in Bambu's pub­lished dry-ver­sus-wet test its PPA-CF lost only ~2%); me­chan­i­cal parts under load see wear, fa­tigue, or di­men­sion­al-sta­bil­i­ty re­quire­ments; strength-to-weight is the bind­ing con­straint (drone frames, end-ef­fec­tor tool­ing); under-hood au­to­mo­tive re­place­ment parts are in scope.

**Avoid PPA when:** the part is aes­thet­ic or cos­met­ic (PPA-CF is black-only with matte sur­face fin­ish, and the cost is un­jus­ti­fied); ser­vice stays at room tem­per­a­ture (PETG, PCTG, or PA612 will print more re­li­ably for the same me­chan­i­cal en­ve­lope at one-third the cost); cyclic flex is re­quired (CF re­in­force­ment cre­ates fa­tigue-fail­ure planes; an un­filled en­gi­neer­ing nylon - PA12, PA11 - or PCTG is more for­giv­ing); the de­sign is still it­er­at­ing (the print­abil­i­ty tax is real; a $200/kg ma­te­ri­al is a lot to spend on parts that may be re­vised 5-10 times be­fore freeze).

**Ad­ja­cent al­ter­na­tives worth con­sid­er­ing.** PA612-CF15 cap­tures most of the wet-state-re­ten­tion ben­e­fit at lower cost and eas­i­er print­ing - a strong mid­dle ground if PPA's full heat tier is not re­quired. PA6-CF and PAHT-CF are ap­pro­pri­ate when ser­vice tem­per­a­ture stays below 80 °C and cost mat­ters. PPS-CF (Chap­ter 18) is the next tier up for parts see­ing >200 °C con­tin­u­ous and is flame-re­tar­dant - a dif­fer­ent poly­mer fam­i­ly, more de­mand­ing to print, but reach­ing tem­per­a­tures PPA can­not. PEEK and PEKK (Chap­ter 19) are the tier above that, re­quir­ing Tier 4 hard­ware out­side this vol­ume's scope.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part V — Polyolefins](FDM-Part-V-Polyolefins)  ·  [Part VII — Polycarbonates ›](FDM-Part-VII-Polycarbonates)

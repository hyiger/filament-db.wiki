[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part XI — Support and niche polymers

_Support filaments — the soluble PVA/BVOH pair and their proprietary alternatives — and the niche biodegradables PHA, PCL, and PVB: polymers chosen for what they enable (dissolvable interfaces, warm-water post-forming, IPA smoothing, industrial compostability) rather than for their mechanical envelope._

### 20. Soluble support polymers (PVA, BVOH, proprietary)

Sol­u­ble sup­port fil­a­ments en­able in­ter­nal ge­ome­tries and over­hangs that break­away sup­ports can­not reach: en­closed cav­i­ties, un­der­cut fea­tures, trapped over­hangs, and parts where sur­face fin­ish in the sup­port-con­tact area must be smooth. The sup­ports are print­ed along­side the model in dual-ex­trud­er or sin­gle-ex­trud­er multi-ma­te­ri­al con­fig­u­ra­tions, then dis­solved away in a water bath after print­ing. Two prin­ci­pal chemistries dom­i­nate the con­sumer mar­ket — PVA (polyvinyl al­co­hol) and BVOH (butene­di­ol vinyl al­co­hol copoly­mer) — with sev­er­al pro­pri­etary al­ter­na­tives for spe­cif­ic ap­pli­ca­tions.

#### 20.1 PVA (polyvinyl alcohol)

PVA is the orig­i­nal FDM sol­u­ble-sup­port ma­te­ri­al. Water-sol­u­ble at room tem­per­a­ture, hy­drophilic by de­sign. The poly­mer dis­solves slow­ly in cold water (hours for small parts, overnight for larg­er), faster in warm water (40–60 °C), and very fast with me­chan­i­cal ag­i­ta­tion. Print at 195–220 °C noz­zle, 50–65 °C bed, very low part-cool­ing fan, brass noz­zle ac­cept­able. Com­pat­i­ble with PLA pri­mar­i­ly (matched tem­per­a­ture win­dow) and with PETG in some con­fig­u­ra­tions.

**Hy­gro­scop­ic by de­sign and ag­gres­sive about it.** PVA ab­sorbs mois­ture rapid­ly from am­bi­ent air — a spool stored at 50% rel­a­tive hu­mid­i­ty for a few days can pick up enough mois­ture to clog the noz­zle on first use. The poly­mer's water-sol­u­bil­i­ty trans­lates di­rect­ly to its mois­ture-up­take be­hav­ior. Ac­tive fil­a­ment dry­ing (45–60 °C for 8–12 h) be­fore every print is manda­to­ry; print­ing di­rect­ly from a heat­ed dry box is the stan­dard pro­duc­tion work­flow. PVA stored in am­bi­ent air for weeks prints poorly until thoroughly dried — drying recovers much of the printability, but repeated wet/dry cycles progressively embrittle the filament; treat long-exposed spools as suspect.

#### 20.2 BVOH (butenediol vinyl alcohol copolymer)

BVOH is a more re­cent sol­u­ble sup­port chem­istry — a copoly­mer of butene­di­ol and vinyl al­co­hol. The butene­di­ol units im­prove ther­mal sta­bil­i­ty over pure PVA, raise the prac­ti­cal print tem­per­a­ture win­dow to 200–225 °C, and (most im­por­tant­ly) im­prove com­pat­i­bil­i­ty with PETG and ABS where pure PVA fails be­cause of tem­per­a­ture mis­match. BVOH dis­solves faster in water than PVA and pro­duces less swelling dur­ing dis­so­lu­tion, which is mean­ing­ful for del­i­cate in­ter­nal ge­ome­tries that PVA's vol­u­met­ric ex­pan­sion would dam­age.

**BVOH is the en­gi­neer­ing up­grade.** Where PVA paired only with PLA re­li­ably, BVOH pairs with PLA, PETG, ABS, and (with care­ful cham­ber tem­per­a­ture man­age­ment) some ny­lons. Price runs 2–3× pure PVA. For ded­i­cat­ed multi-ma­te­ri­al work, BVOH is the prac­ti­cal de­fault; PVA re­mains the cost-con­scious choice for PLA-only sol­u­ble-sup­port ap­pli­ca­tions.

#### 20.3 Brand landscape

| **Brand** | **Product** | **Class** | **Notes** |
| --- | --- | --- | --- |
| **Polymaker** | PolyDissolve S1 | PVA-based | High-performance soluble support; compatible with PLA, TPU, PVB, and nylon; mainstream consumer pricing |
| **eSun** | eSun PVA | PVA | Budget tier; PLA pairing; significant brand-to-brand variance in moisture sensitivity |
| **Verbatim** | BVOH | BVOH | European mainstream; well-documented TDS data; PLA and PETG compatible |
| **FormFutura** | Atlas Support | PVA-class | European specialty; multi-material PLA workflow focus |
| **Specialty break-away** | PolySupport (Polymaker), Bambu Support W | Mechanical breakaway | Not soluble; mechanical removal; suitable when soluble supports are not available or compatibility is the issue |

<sub><em>Table 20.1 — Sol­u­ble and break­away sup­port fil­a­ment land­scape. The Poly­mak­er Poly­Dis­solve S1 prod­uct is a PVA-based support for PLA, TPU, PVB, and nylon workflows; Verbatim BVOH (or Fiberlogy BVOH) is the con­sumer-tier de­fault for BVOH-class sol­u­ble sup­ports; the eSun PVA is the con­sumer-tier de­fault for bud­get PLA-only work­flows. Cross-brand sol­u­ble-sup­port sub­sti­tu­tion is not free — the dis­so­lu­tion ki­net­ics, the swelling be­hav­ior, and the mois­ture sen­si­tiv­i­ty vary sub­stan­tial­ly even with­in the same nom­i­nal chem­istry.</em></sub>
#### 20.4 Multi-material workflow considerations

Sol­u­ble sup­ports re­quire dual-ex­trud­er, IDEX, or sin­gle-noz­zle multi-ma­te­ri­al hard­ware. Sin­gle-noz­zle sys­tems that share the melt zone be­tween model and sup­port fil­a­ments in­tro­duce a purge re­quire­ment at every fil­a­ment tran­si­tion — typ­i­cal­ly 50–200 mm<sup>3</sup> of purge per swap. Sol­u­ble sup­port work­flows can gen­er­ate purge-tower vol­umes that ex­ceed the model vol­ume on small parts, which is the prin­ci­pal cost-of-print­ing ar­gu­ment against sol­u­ble sup­ports for ca­su­al users. Dual-ho­tend and IDEX sys­tems do not have this purge tax but in­tro­duce me­chan­i­cal com­plex­i­ty in the tool­head.

**Dis­so­lu­tion work­flow.** Sub­merge the print­ed part in warm tap water (40–60 °C) with gen­tle ag­i­ta­tion. Small parts dis­solve in 1–4 hours; large parts overnight. Me­chan­i­cal re­moval of bulk sup­port ma­te­ri­al be­fore dis­so­lu­tion ac­cel­er­ates the process sig­nif­i­cant­ly — peel away ac­ces­si­ble sup­port, then sub­merge for the trapped in­te­ri­or. Small hobby quantities of PVA/BVOH dissolution water may often be drain-disposed, but local or institutional wastewater rules control the decision; check before disposing of large volumes, concentrated solutions, pigments/additives, or industrial print waste. Pro­longed dis­so­lu­tion will load the water with poly­mer to the point that re­fresh is need­ed.

### 21. Niche biodegradables (PHA, PCL, PVB)

Three poly­mers that share a po­si­tion­ing — biodegrad­able or sol­vent-fin­ish­able spe­cial­ty fil­a­ments out­side the com­mod­i­ty main­stream — with­out shar­ing chem­istry, ap­pli­ca­tions, or process win­dows. PHA (poly­hy­drox­yalka­noate) is a bac­te­ri­al­ly fer­ment­ed polyester used as a PLA tough­ness mod­i­fi­er and as a stand­alone biodegrad­able fil­a­ment. PCL (poly­capro­lac­tone) is a low-melt­ing poly­mer used in med­i­cal and or­thot­ic ap­pli­ca­tions be­cause it can be post-formed in warm water. PVB (polyvinyl bu­tyral) is an iso­propyl al­co­hol-smooth­able fil­a­ment for cos­met­ic prints. None are main­stream; each has a spe­cif­ic ap­pli­ca­tion niche where it is the right an­swer.

#### 21.1 PHA and PLA/PHA blends

Poly­hy­drox­yalka­noate is a fam­i­ly of polyesters pro­duced by bac­te­ri­al fer­men­ta­tion of plant-de­rived sug­ars — among the more genuinely biodegradable commodity thermoplastics available. PHA can biodegrade in industrial composting and in some marine environments, but the rate is strongly grade-, geometry-, and environment-dependent; it is not litter-safe and should not be treated as a license for uncontrolled disposal. Pure PHA is brit­tle and chal­leng­ing to print as a stand­alone fil­a­ment; PLA/PHA blends com­bine PLA's print­abil­i­ty with PHA's biodegra­da­tion ad­van­tage and im­proved layer ad­he­sion.

**Brand land­scape.** col­or­Fabb PLA/PHA was the orig­i­nal com­mer­cial PLA/PHA blend and re­mains the con­sumer-tier bench­mark — typ­i­cal for­mu­la­tion 10–20% PHA in PLA ma­trix, ten­sile strength 60+ MPa, elon­ga­tion a few per­cent. col­or­Fabb all­PHA is the pure-PHA fil­a­ment — pub­lished me­chan­i­cal en­ve­lope, biodegra­da­tion time­line, and un­usu­al print­ing be­hav­ior ('cold bed' con­fig­u­ra­tion rec­om­mend­ed, high fan cool­ing for layer ad­he­sion). Fil­la­men­tum's NonOilen line is po­si­tioned sim­i­lar­ly. Print process for PLA/PHA match­es stan­dard PLA close­ly; pure PHA re­quires per-ven­dor process tun­ing. **Ap­pli­ca­tion fit:** PLA/PHA is the right choice when the biodegrad­abil­i­ty story mat­ters and PLA print­abil­i­ty is the bind­ing con­straint; pure PHA is the right choice for gen­uine­ly com­postable sin­gle-use parts where cost is not the dom­i­nant fac­tor.

#### 21.2 PCL (polycaprolactone)

Poly­capro­lac­tone is an aliphat­ic polyester with an un­usu­al­ly low melt­ing point — T<sub>m</sub> ~60 °C, low enough that print­ed parts can be re­formed in warm tap water with­out spe­cial­ized equip­ment. This sin­gle prop­er­ty drives every PCL ap­pli­ca­tion: med­i­cal or­thotics that need post-print­ing fit ad­just­ment to the pa­tient, den­tal ther­mo­forms, cus­tom braces, ex­oskele­tal sup­ports. The poly­mer prints at very low tem­per­a­tures (85–95 °C noz­zle), bed un­heat­ed or bare­ly warm, on stan­dard hard­ware with min­i­mal process tun­ing.

**The ap­pli­ca­tion is con­strained.** PCL parts can­not be used in any ser­vice en­vi­ron­ment that ap­proach­es body tem­per­a­ture (the poly­mer soft­ens no­tice­ably above 40 °C and loses di­men­sion­al sta­bil­i­ty above 50 °C). The med­i­cal-or­thot­ic ap­pli­ca­tion is es­sen­tial­ly the en­tire con­sumer mar­ket for PCL fil­a­ment. **Brand land­scape:** 3D4Mak­ers PCL is the most-doc­u­ment­ed con­sumer prod­uct; spe­cial­ty med­i­cal-grade PCL fil­a­ments exist at sub­stan­tial­ly high­er pric­ing for qual­i­fied med­i­cal-de­vice ap­pli­ca­tions. **Ap­pli­ca­tion fit:** PCL is the right an­swer for room-tem­per­a­ture parts that must be post-formed in warm water; for noth­ing else.

#### 21.3 PVB (polyvinyl butyral)

Polyvinyl bu­tyral is best known in­dus­tri­al­ly as the in­ter­lay­er in lam­i­nat­ed safe­ty glass. In FDM fil­a­ment form it oc­cu­pies the cos­met­ic-print­ing niche via a sin­gle dis­tinc­tive prop­er­ty: PVB is the only com­mer­cial FDM fil­a­ment that smooths with iso­propyl al­co­hol. The IPA-smooth­ing work­flow pro­duces near-glossy sur­face fin­ish­es with­out the chem­i­cal-han­dling com­plex­i­ty of ABS ace­tone smooth­ing — IPA is a house­hold-tier sol­vent rather than a reg­u­lat­ed in­dus­tri­al chem­i­cal.

**Two struc­tural lim­i­ta­tions.** First, PVB has low layer-to-layer ad­he­sion com­pared to PLA or PETG — the same prop­er­ty that en­ables IPA smooth­ing (PVB swelling in IPA) also pro­duces weak­er in­ter­lay­er bonds in the un­smoothed print. Sec­ond, PVB is high­ly hy­gro­scop­ic — dry­ing sched­ules around 45 °C for 8 h are ven­dor-spec­i­fied, and print­ed-from-am­bi­ent-air spools often print poor­ly. Print at 215 °C noz­zle, 75 °C bed, stan­dard pro­sumer hard­ware.

**Brand land­scape.** Prusa­ment PVB is among the most wide­ly used con­sumer prod­ucts, with a de­vel­oped sup­port chan­nel and broad color avail­abil­i­ty. A hand­ful of re­gion­al Eu­ro­pean ven­dors carry PVB SKUs. **Ap­pli­ca­tion fit:** PVB is the right choice for cos­met­ic prints where the IPA-smooth­able fin­ish is the de­sign goal — dis­play mod­els, dec­o­ra­tive parts, parts in­tend­ed for vapor-smooth­ing aes­thet­ics — and where layer strength is not the bind­ing con­straint. Avoid PVB for func­tion­al parts (low layer ad­he­sion lim­its me­chan­i­cal per­for­mance) or for stor­age-sen­si­tive ap­pli­ca­tions (hu­mid­i­ty will de­grade un­pro­tect­ed spools fast).

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part X — High-temperature polymers](FDM-Part-X-High-Temperature-Polymers)  ·  [Part XII — Cross-cutting workflows ›](FDM-Part-XII-Cross-cutting-workflows)

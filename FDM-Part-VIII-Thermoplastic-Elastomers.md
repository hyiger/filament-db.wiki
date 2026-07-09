[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part VIII — Thermoplastic elastomers

_The thermoplastic-elastomer family — every flexible filament in commercial FDM. ISO 18064 defines TPE as the umbrella term for the whole category; §16.1 uses that taxonomy to sort out what vendors actually ship under the TPU, TPE, TPEE, and PEBA labels before the chapter turns to the process physics all of them share._

### 16. TPU, TPEE, PEBA, and foaming elastomers

Ther­mo­plas­tic elas­tomers are the flex­i­ble-fil­a­ment cat­e­go­ry in com­mer­cial FDM — poly­mers that com­bine rub­ber-like elas­tic­i­ty (200–700% elon­ga­tion at break) with the melta­bil­i­ty and re­cy­cla­bil­i­ty of ther­mo­plas­tics. **TPU** (ther­mo­plas­tic polyurethane) dom­i­nates the con­sumer mar­ket on vol­ume. **TPE** (thermoplastic elastomer) is — per ISO 18064 — the umbrella term for this entire category, TPU included, though spool labels routinely use it as if it named a separate soft material; §16.1 untangles that. **TPEE** (ther­mo­plas­tic polyester elas­tomer, some­times COPE) is a polyester-based elas­tomer with high­er heat and chem­i­cal re­sis­tance than TPU. **PEBA** (polyether block amide, mar­ket­ed under the Arke­ma Pebax trade name) is a polyamide-based elas­tomer with the low­est den­si­ty and best dy­nam­ic-flex per­for­mance in the fam­i­ly. **Foam­ing elas­tomers** (chem­i­cal-blow­ing-agent flex­i­ble fil­a­ments) are a separate functional category that reduces printed-part density by 30–50% and is covered in §16.9.

#### 16.1 “TPE” is the umbrella, not a material: ISO 18064 nomenclature

ISO 18064:2022 (_Thermoplastic elastomers — Nomenclature and abbreviated terms_) settles the vocabulary this market refuses to: **TPE is the umbrella term for every thermoplastic elastomer**, subdivided by hard-segment chemistry into six named classes plus a catch-all. Filament vendors invert this. On spool labels, “TPE” is used as if it named a specific material distinct from TPU — most often a styrenic-block compound (ISO class TPS, typically SEBS-based) or a thermoplastic polyolefin elastomer (ISO class TPO) that the vendor did not identify further. Under the standard, every TPU spool is a TPE by definition; a spool labeled only “TPE” tells you nothing beyond “flexible.” This is the same failure mode as the PAHT story of §2.3, with the same remedy: the technical datasheet, not the label, identifies the chemistry.

| **ISO 18064 class** | **Hard-segment chemistry** | **Market / trade names** | **Presence in FDM filament** |
| --- | --- | --- | --- |
| **TPA** | Polyamide block (ether/ester soft segments) | PEBA; Arkema Pebax, Evonik Vestamid E | Niche premium — the PEBA sections of this chapter |
| **TPC** | Copolyester | TPEE, COPE; Envalior Arnitel, Celanese Hytrel (ex-DuPont) | Sparse (Arnitel ID 2045; 3DXTech's discontinued 3DXFLEX TPC) |
| **TPO** | Olefinic blend (PP + EPR/EPDM, not cross-linked) | “TPO” — frequently sold as just “TPE” | Rare as filament; behind some budget “TPE” SKUs |
| **TPS** | Styrenic block copolymer (SBS, SEBS, SEPS) | “Soft TPE” compounds | The usual chemistry behind budget “TPE” filament |
| **TPU** | Polyurethane | TPU 85A/95A/64D; NinjaFlex, FilaFlex, PolyFlex | Dominant — the consumer flexible default |
| **TPV** | Dynamically vulcanized rubber in a thermoplastic matrix (PP + EPDM) | Santoprene-class | Essentially absent from FDM |
| **TPZ** | Unclassified / other | — | Catch-all for chemistries outside the named classes |

<sub><em>Table 16.1 — ISO 18064 TPE classes mapped to FDM market terms. The standard also defines subclass codes that occasionally surface on datasheets — e.g. TPA-ET (polyether-soft-segment polyamide TPE, the Pebax chemistry), TPC-ET (the Arnitel/Hytrel chemistry), TPU-ARET (aromatic hard segment, polyether soft segment). The styrenic subclasses were restructured in the 2022 edition into TPS-H (hydrogenated soft segment) and TPS-N (non-hydrogenated); the older 2003/2014 codes such as TPS-SEBS persist on datasheets. Filament TDSs rarely go past the class level. Note the naming collision: “TPC” is both the ISO class code and a former product name (3DXFLEX TPC), where the two happen to agree. Where this volume's consolidated tables (Table 3.1, Table 24.1, Appendix A.3) say “TPU/TPE”, read: TPU plus the generic soft blends — typically TPS or TPO — sold under the bare “TPE” label.</em></sub>

#### 16.2 Chemistry: hard segments and soft segments

Every com­mer­cial flex­i­ble fil­a­ment is a block copoly­mer of al­ter­nat­ing hard and soft seg­ments. The hard seg­ments pro­vide me­chan­i­cal strength, di­men­sion­al sta­bil­i­ty, and the upper ser­vice tem­per­a­ture; the soft seg­ments pro­vide elas­tic­i­ty. The chem­istry of the hard seg­ment is what dis­tin­guish­es the four poly­mer fam­i­lies cov­ered here.

**TPU** (ISO class TPU) uses aromatic diisocyanate (typically MDI) chain-extended with short diols to form ure­thane hard seg­ments, and polyester or polyether poly­ols as soft seg­ments. Polyester-based TPU has bet­ter me­chan­i­cal en­ve­lope, abra­sion re­sis­tance, and oil re­sis­tance; polyether-based TPU has bet­ter hy­drolyt­ic sta­bil­i­ty and low-tem­per­a­ture flex­i­bil­i­ty. Fil­a­ment TDSs rarely dis­close which soft-seg­ment chem­istry is in the prod­uct.

**TPEE** (also called COPE — copolyester elastomer; ISO class TPC) uses semi-crystalline polyester hard segments and amor­phous polyether soft seg­ments. The crys­talline hard seg­ments pro­duce high­er heat re­sis­tance (con­tin­u­ous ser­vice to ~120 °C vs TPU's ~80 °C) and bet­ter creep re­sis­tance under sus­tained load, at the cost of nar­row­er pro­cess­ing win­dows and more ag­gres­sive crys­tal­liza­tion shrink­age. TPEE is the elas­tomer for parts that load me­chan­i­cal­ly while flex­ing at el­e­vat­ed tem­per­a­ture; TPU is the elas­tomer for ev­ery­thing else in that en­ve­lope.

**PEBA** (ISO class TPA) combines polyamide hard segments (typ­i­cal­ly PA12, some­times PA11 in the bio-sourced Pebax Rnew grades) with polyether soft seg­ments (typ­i­cal­ly PTMG or PEG). The polyamide hard seg­ments give PEBA ex­cep­tion­al dy­nam­ic-flex per­for­mance — among the low­est hys­tere­sis loss per cycle of any com­mer­cial elas­tomer, which is why su­per­crit­i­cal-foamed PEBA (Nike's ZoomX, in­tro­duced 2017) has dom­i­nat­ed top-tier car­bon-plate rac­ing mid­soles. It is not the uni­ver­sal mid­sole ma­te­ri­al, how­ev­er: ex­pand­ed TPU (Adi­das Boost) re­mains in wide use, and re­cent pre­mi­um foams also draw on su­per­crit­i­cal EVA and aliphatic TPU. PEBA's bulk den­si­ty runs around 1.01–1.04 g/cm<sup>3</sup> (near water den­si­ty — the lowest of the elastomer chemistries in commercial FDM filament form), giv­ing it the high­est stiff­ness-to-weight and tough­ness-to-weight en­velopes in the elas­tomer fam­i­ly. The polyamide hard seg­ments also ex­tend the use­ful tem­per­a­ture range: PEBA stays flex­i­ble down to -40 °C and re­tains use­ful stiff­ness through 100–120 °C con­tin­u­ous ser­vice in the stiffer grades. The trade is cost — PEBA fil­a­ment typ­i­cal­ly prices at 3–5× equiv­a­lent TPU.

#### 16.3 Shore hardness: the headline specification

Shore hard­ness on the A and D scales is the sin­gle most im­por­tant spec­i­fi­ca­tion on a flex­i­ble fil­a­ment. The A scale mea­sures soft elas­tomers (0–100); the D scale mea­sures hard elas­tomers and rigid plas­tics (0–100). The scales over­lap: Shore 90A is ap­prox­i­mate­ly equiv­a­lent to Shore 40D. Con­ven­tion­al­ly, TPU is quot­ed on the A scale until ~95A, then switch­es to the D scale at the rigid end; TPEE is quot­ed across the A and D scales de­pend­ing on grade; PEBA is quot­ed al­most ex­clu­sive­ly on the D scale (Pebax grades run from 25D for the soft­est com­mer­cial prod­uct through 72D for the rigid end). Most fil­a­ment hard­ness val­ues clus­ter in well-known bands:

| **Shore** | **Typical feel** | **Print difficulty** | **Common applications** |
| --- | --- | --- | --- |
| **60A** | Soft rubber band; deforms easily under finger pressure | Very difficult; direct drive mandatory; very slow print speeds | Cosmetic grips, soft seals, anatomical models |
| **70A** | Soft tire tread; flexes substantially in hand | Difficult; direct drive strongly preferred | Vibration dampers, soft-touch overmolds, soft phone cases |
| **80A–85A / 25D–35D** | Medium rubber; comparable to a soft eraser | Moderate; direct drive preferred; Bowden marginal (§16.5) | Flexible hinges, gaskets, watch bands, casters; soft PEBA running-shoe applications |
| **90A–95A / 40D–45D** | Firm rubber; harder than a typical eraser | Easier; Bowden workable at the 95A end (§16.5) | Drone tires, mechanical bumpers, durable phone cases — the consumer default |
| **60D–72D** | Hard plastic with slight flex; comparable to flexible PP | Easy; prints like a slightly rubbery rigid material | Living hinges, snap-fits with high cycle count, industrial bushings, rigid PEBA medical tubing |

<sub><em>Table 16.2 — Shore hardness landscape for FDM elas­tomer fil­a­ments. The print-dif­fi­cul­ty axis tracks hard­ness in­verse­ly: each 10-point drop on the A scale rough­ly dou­bles the print­abil­i­ty chal­lenge. Most con­sumer first-time flex­i­ble-fil­a­ment users should start at 95A — soft­er ma­te­ri­als de­mand hard­ware and skill that this hard­ness range does not re­quire.</em></sub>
#### 16.4 Property envelope

Elas­tomer me­chan­i­cal prop­er­ties are dom­i­nat­ed by Shore hard­ness and base poly­mer chem­istry. The val­ues below are rep­re­sen­ta­tive ranges; in­di­vid­u­al fil­a­ments vary with­in each band.

| **Property** | **TPU 95A** | **TPU 64D** | **TPEE (~55D)** | **PEBA 40D / 55D** |
| --- | --- | --- | --- | --- |
| **Density (g/cm<sup>3</sup>)** | 1.20–1.25 | 1.15–1.20 | 1.10–1.20 | 1.01–1.04 |
| **Tensile strength (MPa)** | 30–45 | 40–55 | 25–40 | 35–55 |
| **Elongation @ break (%)** | 400–600 | 200–400 | 300–500 | 400–700 |
| **Tear strength (kN/m)** | 80–120 | 100–150 | 80–130 | 100–180 |
| **Continuous service (°C)** | 70–80 | 70–85 | 100–120 | 90–120 |
| **Useful low-temp flex (°C)** | -20 | -20 | -30 | -40 |
| **Compression set (%)** | 25–40 | 20–35 | 15–30 | 15–25 |
| **Hydrolytic stability** | fair (polyester) / good (polyether) | fair (polyester) / good (polyether) | good | excellent |

<sub><em>Table 16.3 — Elastomer property envelope by fam­i­ly. The PEBA col­umn is the high-per­for­mance ref­er­ence point: low den­si­ty, broad tem­per­a­ture range, ex­cep­tion­al dy­nam­ic flex, ex­cel­lent hy­drolyt­ic sta­bil­i­ty. For ap­pli­ca­tions where weight, dy­nam­ic-flex per­for­mance, or wet-ser­vice dura­bil­i­ty mat­ter, PEBA out­per­forms TPU enough to jus­ti­fy the cost pre­mi­um; for ev­ery­thing else, TPU is the prac­ti­cal de­fault.</em></sub>

#### 16.5 Print process: the filament-buckling problem

Flex­i­ble fil­a­ments push the lim­its of FDM hard­ware in a way that rigid ma­te­ri­als do not. The ex­trud­er gear ad­vances fil­a­ment into the ho­tend; the fil­a­ment must re­sist the back-pres­sure cre­at­ed by melt flow through the noz­zle. Rigid fil­a­ment does this eas­i­ly — the fil­a­ment col­umn is stiffer than the back-pres­sure. Flex­i­ble fil­a­ment does not: above some crit­i­cal back-pres­sure (which de­pends on the Shore hard­ness, the fil­a­ment path ge­om­e­try, the noz­zle re­stric­tion, and the print speed), the fil­a­ment buck­les in­side the fil­a­ment path be­tween the ex­trud­er gear and the ho­tend entry, pro­duc­ing under-ex­tru­sion or a jammed ex­trud­er.

The en­gi­neer­ing re­sponse is to con­strain the fil­a­ment path. Di­rect-drive ex­trud­ers mount­ed on the tool­head — where the fil­a­ment tra­vers­es ~30–50 mm from gear to noz­zle melt zone — print reliably down to ~85A. Bow­den-tube ex­trud­ers with ~500–800 mm of PTFE tub­ing be­tween gear and ho­tend strug­gle with any­thing soft­er than 95A. Con­strained-path ex­trud­ers — di­rect-drive de­signs that phys­i­cal­ly con­strain the fil­a­ment be­tween rollers or in a rigid chan­nel all the way to the noz­zle entry — extend that down to ~60–70A. Sin­gle-ma­te­ri­al multi-ex­trud­er hard­ware that shares one noz­zle across sev­er­al fil­a­ment feeds typ­i­cal­ly uses Bow­den-style rout­ing be­tween buf­fer and tool­head, which re­stricts those sys­tems to 95A and hard­er TPU un­less the ven­dor spec­i­fies oth­er­wise.

**PEBA prints more for­giv­ing­ly than TPU at equiv­a­lent Shore hard­ness.** The polyamide hard seg­ments give PEBA fil­a­ment a stiffer un-melt­ed col­umn than TPU at the same Shore read­ing, which re­duces buck­ling under back-pres­sure. A PEBA 40D fil­a­ment (~90A equiv­a­lent) prints re­li­ably on Bow­den hard­ware where a TPU 90A fil­a­ment would buck­le. This is op­er­a­tional­ly sig­nif­i­cant for multi-ex­trud­er sys­tems with longer fil­a­ment paths.

Print speed com­pounds the back-pres­sure con­straint. A flex­i­ble fil­a­ment that prints re­li­ably at 20 mm/s may buck­le at 40 mm/s under oth­er­wise-iden­ti­cal con­di­tions be­cause the high­er vol­u­met­ric flow de­mands a high­er melt back-pres­sure. The first cal­i­bra­tion step on any new flex­i­ble fil­a­ment is max vol­u­met­ric flow at the target nozzle temperature — typ­i­cal­ly 4–6 mm<sup>3</sup>/s for soft­er grades, 6–10 mm<sup>3</sup>/s for 95A, up to 12 mm<sup>3</sup>/s for the hard­er 60D–72D grades. Start lower and walk up.

#### 16.6 Bed adhesion: the over-grip problem

TPU, TPEE, and PEBA all ad­here strong­ly to smooth PEI sur­faces — strong­ly enough to dam­age the spring-steel sheet on re­moval of large or ge­o­met­ri­cal­ly com­plex prints. The same over-grip prob­lem doc­u­ment­ed for PC and PETG, am­pli­fied be­cause elas­tomer sur­faces de­form dur­ing re­moval and cre­ate ad­di­tion­al stress on the sheet. The stan­dard mit­i­ga­tions apply: glue-stick re­lease layer, PVP coat­ing, ded­i­cat­ed build sheets en­gi­neered for elas­tomers, or sub­stan­tial­ly lower bed tem­per­a­tures to re­duce grip. Tex­tured PEI grips less ag­gres­sive­ly and is the prac­ti­cal de­fault for rou­tine TPU work; smooth PEI with a glue-stick re­lease is ap­pro­pri­ate for parts that need a glossy first-layer sur­face. Cryo­Grip Glacier is also doc­u­ment­ed as a suc­cess­ful cold-re­lease sur­face for TPU; bed tem­per­a­ture 40–50 °C with no ad­he­sive is the typ­i­cal work­flow. PEBA ad­heres less ag­gres­sive­ly than TPU to PEI and typ­i­cal­ly re­leas­es clean­ly with­out ad­he­sive aids at 50–60 °C bed tem­per­a­ture — one of sev­er­al ease-of-use ad­van­tages PEBA car­ries over TPU in pro­duc­tion work.

#### 16.7 Drying

TPU is mod­er­ate­ly hy­gro­scop­ic — typ­i­cal sat­u­ra­tion 0.3–0.8%, less than polyamides but more than polyesters. Mois­ture symp­toms are char­ac­ter­is­tic and im­me­di­ate­ly rec­og­niz­able: vis­i­ble steam bub­bles emerg­ing from the noz­zle tip dur­ing ex­tru­sion, au­di­ble pop­ping in the melt zone, se­vere sur­face rough­ness on the print­ed bead, and sub­stan­tial strength loss in the print­ed part. The Part I §3.5 dry­ing table spec­i­fies TPU/TPE at 50–65 °C for 4–6 h, with the strong caveat that the upper tem­per­a­ture must stay below the Vicat soft­en­ing point of the spe­cif­ic fil­a­ment — soft­er grades (60A, 70A) de­form ir­re­versibly above 55 °C and spool lay­ers can fuse to­geth­er in­side a hot dryer. Bed-style fil­a­ment dry­ers run­ning at 50 °C are safe for all grades; con­vec­tion ovens re­quire care­ful tem­per­a­ture mon­i­tor­ing on the soft-grade fil­a­ments.

TPEE has lower mois­ture sen­si­tiv­i­ty than TPU but the same sur­face-qual­i­ty symp­toms when wet. Dry­ing at 65–75 °C for 6–8 h is stan­dard. **PEBA is the most hy­gro­scop­ic elas­tomer in this chap­ter** by virtue of its polyamide hard seg­ments — which carry the same amide-group mois­ture be­hav­ior as the aliphat­ic ny­lons of Chap­ter 13. Sat­u­ra­tion ab­sorp­tion runs 1–2% de­pend­ing on the grade. Dry­ing at 70–80 °C for 6–8 h is the stan­dard be­fore se­ri­ous prints; dry-box stor­age dur­ing print­ing is es­sen­tial­ly manda­to­ry for opened spools. The high­er safe dry­ing tem­per­a­ture rel­a­tive to TPU re­flects PEBA's high­er ser­vice tem­per­a­ture.

#### 16.8 Process parameters (consolidated)

The table below consolidates the elastomer process windows from §16.5–16.7, Appendix A.3, and the Appendix B bench profiles into a single starting-point reference.

| **Parameter** | **TPU 60A–85A** | **TPU 90A–95A** | **TPU/TPE 64D+** | **TPEE (TPC)** | **PEBA (TPA)** |
| --- | --- | --- | --- | --- | --- |
| **Nozzle (°C)** | 220–240 | 220–250 | 230–260 | 230–250 | 225–250 |
| **Bed (°C)** | 40–50 | 40–60 | 40–70 | 50–70 | 50–60 |
| **Bed surface** | textured PEI; CryoGrip Glacier at 40–50 °C | textured PEI; smooth PEI + glue-stick release | textured or smooth PEI | textured PEI or CryoGrip Glacier | smooth PEI — releases clean without adhesive |
| **Chamber** | open | open | open | open | open |
| **Extruder** | constrained-path direct drive (60–70A); direct drive mandatory ≤85A | direct drive preferred; Bowden workable at 95A | any | direct drive preferred | Bowden workable at 40D (stiffer un-melted column, §16.5) |
| **Max volumetric flow (mm<sup>3</sup>/s)** | 4–6 | 6–10 | 5–12, grade-dependent (B.2 bench spool: 5) | 6–12, hardness-dependent | 6–10 (40D ≈ 90A equivalent) |
| **Drying** | 50–55 °C, 4–6 h (below Vicat) | 50–65 °C, 4–6 h | 50–65 °C, 4–6 h | 65–75 °C, 6–8 h | 70–80 °C, 6–8 h |

<sub><em>Table 16.4 — Elastomer starting print parameters (0.4 mm nozzle), consolidating §16.5–16.7 with Appendix A.3 and the Appendix B.2 bench profile (Siraya TPU 64D: 260 °C nozzle, 45 °C bed, 5 mm<sup>3</sup>/s — inside these windows). Flow ceilings follow the §16.5 buckling constraint and drop fast with softness; soft-grade drying is spool-deformation-limited (Vicat), not chemistry-limited. Retraction and part-cooling values are deliberately omitted — they are hardware- and geometry-specific enough that no family-wide starting value is honest; tune per-spool alongside the §23 calibration workflow. Per-spool calibration remains mandatory.</em></sub>

#### 16.9 Foaming elastomers

Foam­ing fil­a­ments use chem­i­cal blow­ing agents — ad­di­tives that re­lease gas (typ­i­cal­ly CO<sub>2</sub> or N<sub>2</sub>) at el­e­vat­ed noz­zle tem­per­a­tures — to pro­duce ex­trud­ed beads with in­ter­nal mi­crovoid struc­ture. The result is a printed part with a 30–50% density reduction in the elastomer grades (the rigid foaming-PLA end of the category reaches up to 65% — Chapter 6), softer feel even at equiv­a­lent base-poly­mer hard­ness, im­proved acous­tic ab­sorp­tion, and re­duced ther­mal con­duc­tiv­i­ty. The foam­ing PLA cat­e­go­ry (col­or­Fabb LW-PLA and equiv­a­lents) is the vol­ume lead­er and is cov­ered in Chap­ter 6. The foam­ing-elas­tomer cat­e­go­ry is small­er but func­tion­al­ly dis­tinct: com­bin­ing elas­tomer elas­tic­i­ty with foam com­press­ibil­i­ty pro­duces a cush­ion­ing ma­te­ri­al with prop­er­ties no rigid foam­ing fil­a­ment can match.

**The foam­ing mech­a­nism is noz­zle-tem­per­a­ture-driv­en.** Below an ac­ti­va­tion thresh­old (typ­i­cal­ly 225–240 °C, ven­dor-spe­cif­ic), the blow­ing agent is dor­mant and the fil­a­ment ex­trudes at its nom­i­nal den­si­ty. Above the thresh­old, the agent de­com­pos­es and the foam­ing be­gins; foam ex­pan­sion ratio in­creas­es with noz­zle tem­per­a­ture up to a sat­u­ra­tion point. The op­er­a­tional con­se­quence: **print pa­ram­e­ters must be cal­i­brat­ed against the foam­ing re­sponse, not just for sur­face qual­i­ty**. A fil­a­ment that ex­trudes at 1.0 ef­fec­tive flow rate at 220 °C may ex­trude at 0.5 ef­fec­tive flow rate at 250 °C be­cause the same vol­ume of solid fil­a­ment has ex­pand­ed into twice as much bead vol­ume. Ven­dor-pub­lished process win­dows spec­i­fy the tar­get foam­ing tem­per­a­ture; the slicer flow rate (typ­i­cal­ly en­cod­ed as ex­tru­sion mul­ti­pli­er in the 0.5–0.7 range, vs the 1.0 base­line) com­pen­sates for the ex­pan­sion.

**Foam­ing-elas­tomer brand land­scape.** Sir­aya Tech is among the most vis­i­ble sup­pli­ers in the con­sumer-ac­ces­si­ble foam­ing-elas­tomer niche, with foam­ing TPU prod­ucts en­gi­neered for footwear mid­soles, cus­tom-fit cush­ion­ing in­serts, vi­bra­tion-damp­ing mounts, and or­thot­ic ap­pli­ca­tions. The Siraya Tech foaming line is elastomer-based — Flex TPU Air, Roamr TPU Air HR, and PEBA Air — which are exactly the products relevant to this chapter. Pric­ing runs 1.5–2× equiv­a­lent un­filled TPU. Spe­cial­ty Eu­ro­pean and Asian ven­dors carry foam­ing-TPU SKUs at in­dus­tri­al-tier pric­ing for footwear-pro­to­type ap­pli­ca­tions. **Ap­pli­ca­tion fit:** foam­ing elas­tomers are the right choice when the part will see cyclic com­pres­sion load­ing (run­ning-shoe mid­soles are the canon­i­cal ap­pli­ca­tion), when re­duced weight at re­tained soft­ness mat­ters, or when acous­tic damp­ing is a de­sign goal. Avoid foam­ing elas­tomers when di­men­sion­al pre­ci­sion mat­ters (the ex­pan­sion ratio drifts per-spool and per-batch enough that mat­ing-sur­face tol­er­ances are chal­leng­ing) or when sus­tained stat­ic com­pres­sion is the load mode (foamed elas­tomers take a com­pres­sion set faster than the equiv­a­lent un­foamed base ma­te­ri­al).

#### 16.10 Brand landscape

The flex­i­ble-fil­a­ment mar­ket seg­ments by Shore hard­ness, by base poly­mer chem­istry, and by the price/per­for­mance tier. Most major fil­a­ment man­u­fac­tur­ers offer at least one TPU prod­uct; spe­cial­ty elas­tomer brands (Nin­jaTek, Recreus) com­pete on the soft end where gen­er­al-pur­pose ven­dors strug­gle. PEBA fil­a­ment is avail­able from a small­er set of spe­cial­ty ven­dors. Foam­ing elas­tomers are es­sen­tial­ly a sin­gle-sup­pli­er con­sumer mar­ket.

| **Brand** | **Notable products** | **Distinguishing notes** |
| --- | --- | --- |
| **NinjaTek** | NinjaFlex 85A; Cheetah 95A; Armadillo 75D | US elastomer specialist; the 85A and softer grades are the consumer-tier benchmark; Armadillo bridges into rigid territory |
| **Recreus** | FilaFlex 60A; FilaFlex 70A; FilaFlex 82A; FilaFlex 95A | Spanish specialist; the only commercial 60A elastomer with a developed retail channel; constrained-path extruders mandatory at the soft end |
| **Polymaker** | PolyFlex TPU95; PolyMax TPU95; PolyFlex TPU90 | Mainstream consumer pricing; PolyMax adds impact-modified envelope; broad color availability |
| **Bambu Lab** | TPU 95A; TPU for AMS | TPU for AMS is engineered specifically for constrained-path buffer-fed printing; standard 95A TPU is direct-drive only |
| **Siraya Tech** | TPU 64D; Pro Flex 85A; Flex TPU Air, Roamr TPU Air HR, PEBA Air (foaming) | TPU 64D is the impact-modified rigid-elastomer offering for living hinges and snap-fits; the foaming-TPU products are the consumer-tier reference for midsole and cushioning applications |
| **3DXTech** | 3DXLABS PEBA 90A; specialty TPU grades | US industrial line; the PEBA is an experimental R&D-line (3DXLABS) product, not a CarbonX SKU |
| **Fillamentum** | Flexfill PEBA 90A | Arguably the most accessible consumer PEBA; published TDS; European mainstream distribution |
| **Forward AM (BASF)** | Ultrafuse TPU 64D; Ultrafuse TPU 85A; Ultrafuse TPU 95A | BASF Elastollan TPU resin base; documented mechanical envelope; industrial-tier pricing; no PEBA SKU in the Ultrafuse flexibles line |
| **eSun, Sunlu, SainSmart** | eTPU-95A; TPU 95A; various TPU 95A products | Budget tier; cosmetic and prototyping use; mechanical envelope variable |
| **Specialty TPEE** | Envalior (formerly DSM) Arnitel ID 2045; 3DXTech 3DXFLEX TPC (discontinued) | TPEE products at the consumer tier are sparse; Arnitel ID 2045 is the most accessible current product |

<sub><em>Table 16.5 — Elastomer brand landscape (early 2026). The Recreus Fi­laFlex 60A prod­uct is es­sen­tial­ly the only con­sumer ac­cess to print­able Shore 60A elas­tomer in the FDM mar­ket — print­ing it suc­cess­ful­ly re­quires a con­strained-path ex­trud­er and sub­stan­tial hard­ware in­vest­ment be­yond gen­er­al-pur­pose print­ers. Nin­jaTek and Poly­mak­er dom­i­nate the 85A–95A con­sumer main­stream. Fillamentum Flexfill PEBA 90A and 3DXTech's experimental 3DXLABS PEBA 90A are the consumer-tier entry points for polyamide-block elastomer; Sir­aya Tech's foam­ing-TPU prod­ucts are the con­sumer-tier ref­er­ence for foam­ing elas­tomer ap­pli­ca­tions.</em></sub>
#### 16.11 Application fit

**Choose TPU when:** the part re­quires flex­i­bil­i­ty, vi­bra­tion damp­ing, or rub­ber-like com­pres­sion be­hav­ior at room tem­per­a­ture; abra­sion re­sis­tance mat­ters (TPU out­per­forms most other elas­tomers); the ap­pli­ca­tion sees brief ex­po­sure to oils or aliphat­ic sol­vents (polyester-based TPU re­sists these well, polyether-based less so); cost is con­strained and the ap­pli­ca­tion tol­er­ates the 80 °C con­tin­u­ous-ser­vice ceil­ing.

**Choose TPEE when:** the elas­tomer will see con­tin­u­ous ser­vice above 80 °C (en­gine-bay grom­mets, high-tem­per­a­ture gas­kets, oven-ad­ja­cent dampers); creep re­sis­tance under sus­tained load mat­ters more than max­i­mum elon­ga­tion; oil and fuel ex­po­sure is in scope (TPEE out­per­forms TPU on both).

**Choose PEBA when:** dy­nam­ic flex per­for­mance is the bind­ing con­straint (ath­let­ic footwear mid­soles, sport­ing equip­ment, re­peat­ed-cycle me­chan­i­cal springs); the part will see un­con­trolled hu­mid­i­ty in ser­vice (PEBA's hy­drolyt­ic sta­bil­i­ty sub­stan­tial­ly ex­ceeds TPU's); low den­si­ty mat­ters (PEBA has the lowest density of the elastomer chemistries in commercial FDM filament form); the tem­per­a­ture range ex­tends from below freez­ing through 100 °C con­tin­u­ous; cost is jus­ti­fied by per­for­mance.

**Choose a foam­ing elas­tomer when:** the de­sign goal is cush­ion­ing under cyclic com­pres­sion (footwear mid­soles are the canon­i­cal case); re­duced weight at re­tained soft­ness mat­ters; acous­tic damp­ing is part of the ap­pli­ca­tion; di­men­sion­al pre­ci­sion is not the bind­ing con­straint (per-spool foam­ing ex­pan­sion drift makes tight-tol­er­ance mat­ing sur­faces chal­leng­ing).

**Avoid elas­tomer fil­a­ments when:** the part needs pre­cise di­men­sion­al tol­er­ance (elas­tomers print with loos­er di­men­sion­al con­trol than rigid poly­mers); multi-ma­te­ri­al print­ing with rigid fil­a­ments is re­quired and the rigid ma­te­ri­al's process tem­per­a­ture ex­ceeds the elas­tomer's Vicat point; the de­sign loads the elas­tomer in com­pres­sion with no re­lief ge­om­e­try (elastomer compression set is 15–40% for solid grades (Table 16.3; foamed grades run higher) and de­grades the ap­pli­ca­tion over time).

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part VII — Polycarbonates](FDM-Part-VII-Polycarbonates)  ·  [Part IX — Specialty engineering thermoplastics ›](FDM-Part-IX-Specialty-Engineering)

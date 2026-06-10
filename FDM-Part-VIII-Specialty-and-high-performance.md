[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part VIII — Specialty and high-performance

_Elas­tomers, niche en­gi­neer­ing ther­mo­plas­tics, sul­fones and imides, the PAEK fam­i­ly, sup­port_

_fil­a­ments, and biodegrad­able spe­cial­ty resins. The poly­mers in this Part span the widest hard­ware_

_en­ve­lope in the vol­ume — from Tier 1 TPU on any heat­ed bed to Tier 4 PEEK that ex­ceeds the 350 °C_

_/ 120 °C / 65 °C pro­sumer en­ve­lope this ref­er­ence cov­ers. Where a poly­mer is fun­da­men­tal­ly out of_

_reach for con­sumer hard­ware, the chap­ter says so ex­plic­it­ly rather than pre­tend­ing oth­er­wise._

### 16. TPU, TPEE, PEBA, and foaming elastomers

Ther­mo­plas­tic elas­tomers are the flex­i­ble-fil­a­ment cat­e­go­ry in com­mer­cial FDM — poly­mers that com­bine rub­ber-like elas­tic­i­ty (200–700% elon­ga­tion at break) with the melta­bil­i­ty and re­cy­cla­bil­i­ty of ther­mo­plas­tics. **TPU** (ther­mo­plas­tic polyurethane) dom­i­nates the con­sumer mar­ket on vol­ume. **TPE** (ther­mo­plas­tic elas­tomer) is an um­brel­la term cov­er­ing TPU and sev­er­al other block-copoly­mer elas­tomer chemistries. **TPEE** (ther­mo­plas­tic polyester elas­tomer, some­times COPE) is a polyester-based elas­tomer with high­er heat and chem­i­cal re­sis­tance than TPU. **PEBA** (polyether block amide, mar­ket­ed under the Arke­ma Pebax trade name) is a polyamide-based elas­tomer with the low­est den­si­ty and best dy­nam­ic-flex per­for­mance in the fam­i­ly. **Foam­ing elas­tomers** (chem­i­cal-blow­ing-agent flex­i­ble fil­a­ments) are a sep­a­rate func­tion­al cat­e­go­ry that re­duces print­ed-part den­si­ty by 30–50% and is cov­ered in §16.7.

#### 16.1 Chemistry: hard segments and soft segments

Every com­mer­cial flex­i­ble fil­a­ment is a block copoly­mer of al­ter­nat­ing hard and soft seg­ments. The hard seg­ments pro­vide me­chan­i­cal strength, di­men­sion­al sta­bil­i­ty, and the upper ser­vice tem­per­a­ture; the soft seg­ments pro­vide elas­tic­i­ty. The chem­istry of the hard seg­ment is what dis­tin­guish­es the four poly­mer fam­i­lies cov­ered here.

**TPU** uses aro­mat­ic di­iso­cyanate (typically MDI) chain-extended with short diols to form ure­thane hard seg­ments, and polyester or polyether poly­ols as soft seg­ments. Polyester-based TPU has bet­ter me­chan­i­cal en­ve­lope, abra­sion re­sis­tance, and oil re­sis­tance; polyether-based TPU has bet­ter hy­drolyt­ic sta­bil­i­ty and low-tem­per­a­ture flex­i­bil­i­ty. Fil­a­ment TDSs rarely dis­close which soft-seg­ment chem­istry is in the prod­uct.

**TPEE** (also called COPE — copolyester elas­tomer) uses semi-crys­talline polyester hard seg­ments and amor­phous polyether soft seg­ments. The crys­talline hard seg­ments pro­duce high­er heat re­sis­tance (con­tin­u­ous ser­vice to ~120 °C vs TPU's ~80 °C) and bet­ter creep re­sis­tance under sus­tained load, at the cost of nar­row­er pro­cess­ing win­dows and more ag­gres­sive crys­tal­liza­tion shrink­age. TPEE is the elas­tomer for parts that load me­chan­i­cal­ly while flex­ing at el­e­vat­ed tem­per­a­ture; TPU is the elas­tomer for ev­ery­thing else in that en­ve­lope.

**PEBA** com­bines polyamide hard seg­ments (typ­i­cal­ly PA12, some­times PA11 in the bio-sourced Pebax Rnew grades) with polyether soft seg­ments (typ­i­cal­ly PTMG or PEG). The polyamide hard seg­ments give PEBA ex­cep­tion­al dy­nam­ic-flex per­for­mance — among the low­est hys­tere­sis loss per cycle of any com­mer­cial elas­tomer, which is why su­per­crit­i­cal-foamed PEBA (Nike's ZoomX, in­tro­duced 2017) has dom­i­nat­ed top-tier car­bon-plate rac­ing mid­soles. It is not the uni­ver­sal mid­sole ma­te­ri­al, how­ev­er: ex­pand­ed TPU (Adi­das Boost) re­mains in wide use, and re­cent pre­mi­um foams also draw on su­per­crit­i­cal EVA and aliphatic TPU. PEBA's bulk den­si­ty runs around 1.01–1.04 g/cm<sup>3</sup> (near water den­si­ty — the lowest of the elastomer chemistries in commercial FDM filament form), giv­ing it the high­est stiff­ness-to-weight and tough­ness-to-weight en­velopes in the elas­tomer fam­i­ly. The polyamide hard seg­ments also ex­tend the use­ful tem­per­a­ture range: PEBA stays flex­i­ble down to -40 °C and re­tains use­ful stiff­ness through 100–120 °C con­tin­u­ous ser­vice in the stiffer grades. The trade is cost — PEBA fil­a­ment typ­i­cal­ly prices at 3–5× equiv­a­lent TPU.

#### 16.2 Shore hardness: the headline specification

Shore hard­ness on the A and D scales is the sin­gle most im­por­tant spec­i­fi­ca­tion on a flex­i­ble fil­a­ment. The A scale mea­sures soft elas­tomers (0–100); the D scale mea­sures hard elas­tomers and rigid plas­tics (0–100). The scales over­lap: Shore 90A is ap­prox­i­mate­ly equiv­a­lent to Shore 40D. Con­ven­tion­al­ly, TPU is quot­ed on the A scale until ~95A, then switch­es to the D scale at the rigid end; TPEE is quot­ed across the A and D scales de­pend­ing on grade; PEBA is quot­ed al­most ex­clu­sive­ly on the D scale (Pebax grades run from 25D for the soft­est com­mer­cial prod­uct through 72D for the rigid end). Most fil­a­ment hard­ness val­ues clus­ter in well-known bands:

| **Shore** | **Typical feel** | **Print difficulty** | **Common applications** |
| --- | --- | --- | --- |
| **60A** | Soft rubber band; deforms easily under finger pressure | Very difficult; direct drive mandatory; very slow print speeds | Cosmetic grips, soft seals, anatomical models |
| **70A** | Soft tire tread; flexes substantially in hand | Difficult; direct drive strongly preferred | Vibration dampers, soft-touch overmolds, soft phone cases |
| **80A–85A / 25D–35D** | Medium rubber; comparable to a soft eraser | Moderate; direct drive preferred but Bowden possible | Flexible hinges, gaskets, watch bands, casters; soft PEBA running-shoe applications |
| **90A–95A / 40D–45D** | Firm rubber; harder than a typical eraser | Easier; Bowden setups print this range successfully | Drone tires, mechanical bumpers, durable phone cases — the consumer default |
| **60D–72D** | Hard plastic with slight flex; comparable to flexible PP | Easy; prints like a slightly rubbery rigid material | Living hinges, snap-fits with high cycle count, industrial bushings, rigid PEBA medical tubing |

_Table 16.1 — Shore hard­ness land­scape for FDM elas­tomer fil­a­ments. The print-dif­fi­cul­ty axis tracks hard­ness in­verse­ly: each 10-point drop on the A scale rough­ly dou­bles the print­abil­i­ty chal­lenge. Most con­sumer first-time flex­i­ble-fil­a­ment users should start at 95A — soft­er ma­te­ri­als de­mand hard­ware and skill that this hard­ness range does not re­quire._

#### 16.3 Property envelope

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

| **Property** | **TPU 95A** | **TPU 64D** | **TPEE (~55D)** | **PEBA 40D / 55D** |
| --- | --- | --- | --- | --- |
| **Hydrolytic stability** | fair (polyester) / good (polyether) | fair (polyester) / good (polyether) | good | excellent |

_Table 16.2 — Elas­tomer prop­er­ty en­ve­lope by fam­i­ly. The PEBA col­umn is the high-per­for­mance ref­er­ence point: low den­si­ty, broad tem­per­a­ture range, ex­cep­tion­al dy­nam­ic flex, ex­cel­lent hy­drolyt­ic sta­bil­i­ty. For ap­pli­ca­tions where weight, dy­nam­ic-flex per­for­mance, or wet-ser­vice dura­bil­i­ty mat­ter, PEBA out­per­forms TPU enough to jus­ti­fy the cost pre­mi­um; for ev­ery­thing else, TPU is the prac­ti­cal de­fault._

#### 16.4 Print process: the filament-buckling problem

Flex­i­ble fil­a­ments push the lim­its of FDM hard­ware in a way that rigid ma­te­ri­als do not. The ex­trud­er gear ad­vances fil­a­ment into the ho­tend; the fil­a­ment must re­sist the back-pres­sure cre­at­ed by melt flow through the noz­zle. Rigid fil­a­ment does this eas­i­ly — the fil­a­ment col­umn is stiffer than the back-pres­sure. Flex­i­ble fil­a­ment does not: above some crit­i­cal back-pres­sure (which de­pends on the Shore hard­ness, the fil­a­ment path ge­om­e­try, the noz­zle re­stric­tion, and the print speed), the fil­a­ment buck­les in­side the fil­a­ment path be­tween the ex­trud­er gear and the ho­tend entry, pro­duc­ing under-ex­tru­sion or a jammed ex­trud­er.

The en­gi­neer­ing re­sponse is to con­strain the fil­a­ment path. Di­rect-drive ex­trud­ers mount­ed on the tool­head — where the fil­a­ment tra­vers­es ~30–50 mm from gear to noz­zle melt zone — print reliably down to ~85A. Bow­den-tube ex­trud­ers with ~500–800 mm of PTFE tub­ing be­tween gear and ho­tend strug­gle with any­thing soft­er than 95A. Con­strained-path ex­trud­ers — di­rect-drive de­signs that phys­i­cal­ly con­strain the fil­a­ment be­tween rollers or in a rigid chan­nel all the way to the noz­zle entry — extend that down to ~60–70A. Sin­gle-ma­te­ri­al multi-ex­trud­er hard­ware that shares one noz­zle across sev­er­al fil­a­ment feeds typ­i­cal­ly uses Bow­den-style rout­ing be­tween buf­fer and tool­head, which re­stricts those sys­tems to 95A and hard­er TPU un­less the ven­dor spec­i­fies oth­er­wise.

**PEBA prints more for­giv­ing­ly than TPU at equiv­a­lent Shore hard­ness.** The polyamide hard seg­ments give PEBA fil­a­ment a stiffer un-melt­ed col­umn than TPU at the same Shore read­ing, which re­duces buck­ling under back-pres­sure. A PEBA 40D fil­a­ment (~90A equiv­a­lent) prints re­li­ably on Bow­den hard­ware where a TPU 90A fil­a­ment would buck­le. This is op­er­a­tional­ly sig­nif­i­cant for multi-ex­trud­er sys­tems with longer fil­a­ment paths.

Print speed com­pounds the back-pres­sure con­straint. A flex­i­ble fil­a­ment that prints re­li­ably at 20 mm/s may buck­le at 40 mm/s under oth­er­wise-iden­ti­cal con­di­tions be­cause the high­er vol­u­met­ric flow de­mands a high­er melt back-pres­sure. The first cal­i­bra­tion step on any new flex­i­ble fil­a­ment is max vol­u­met­ric flow at the target nozzle temperature — typ­i­cal­ly 4–6 mm<sup>3</sup>/s for soft­er grades, 6–10 mm<sup>3</sup>/s for 95A, up to 12 mm<sup>3</sup>/s for the hard­er 60D–72D grades. Start lower and walk up.

#### 16.5 Bed adhesion: the over-grip problem

TPU, TPEE, and PEBA all ad­here strong­ly to smooth PEI sur­faces — strong­ly enough to dam­age the spring-steel sheet on re­moval of large or ge­o­met­ri­cal­ly com­plex prints. The same over-grip prob­lem doc­u­ment­ed for PC and PETG, am­pli­fied be­cause elas­tomer sur­faces de­form dur­ing re­moval and cre­ate ad­di­tion­al stress on the sheet. The stan­dard mit­i­ga­tions apply: glue-stick re­lease layer, PVP coat­ing, ded­i­cat­ed build sheets en­gi­neered for elas­tomers, or sub­stan­tial­ly lower bed tem­per­a­tures to re­duce grip. Tex­tured PEI grips less ag­gres­sive­ly and is the prac­ti­cal de­fault for rou­tine TPU work; smooth PEI with a glue-stick re­lease is ap­pro­pri­ate for parts that need a glossy first-layer sur­face. Cryo­Grip Glacier is also doc­u­ment­ed as a suc­cess­ful cold-re­lease sur­face for TPU; bed tem­per­a­ture 40–50 °C with no ad­he­sive is the typ­i­cal work­flow. PEBA ad­heres less ag­gres­sive­ly than TPU to PEI and typ­i­cal­ly re­leas­es clean­ly with­out ad­he­sive aids at 50–60 °C bed tem­per­a­ture — one of sev­er­al ease-of-use ad­van­tages PEBA car­ries over TPU in pro­duc­tion work.

#### 16.6 Drying

TPU is mod­er­ate­ly hy­gro­scop­ic — typ­i­cal sat­u­ra­tion 0.3–0.8%, less than polyamides but more than polyesters. Mois­ture symp­toms are char­ac­ter­is­tic and im­me­di­ate­ly rec­og­niz­able: vis­i­ble steam bub­bles emerg­ing from the noz­zle tip dur­ing ex­tru­sion, au­di­ble pop­ping in the melt zone, se­vere sur­face rough­ness on the print­ed bead, and sub­stan­tial strength loss in the print­ed part. The Part I §3.5 dry­ing table spec­i­fies TPU/TPE at 50–65 °C for 4–6 h, with the strong caveat that the upper tem­per­a­ture must stay below the Vicat soft­en­ing point of the spe­cif­ic fil­a­ment — soft­er grades (60A, 70A) de­form ir­re­versibly above 55 °C and spool lay­ers can fuse to­geth­er in­side a hot dryer. Bed-style fil­a­ment dry­ers run­ning at 50 °C are safe for all grades; con­vec­tion ovens re­quire care­ful tem­per­a­ture mon­i­tor­ing on the soft-grade fil­a­ments.

TPEE has lower mois­ture sen­si­tiv­i­ty than TPU but the same sur­face-qual­i­ty symp­toms when wet. Dry­ing at 65–75 °C for 6–8 h is stan­dard. **PEBA is the most hy­gro­scop­ic elas­tomer in this chap­ter** by virtue of its polyamide hard seg­ments — which carry the same amide-group mois­ture be­hav­ior as the aliphat­ic ny­lons of Chap­ter 13. Sat­u­ra­tion ab­sorp­tion runs 1–2% de­pend­ing on the grade. Dry­ing at 70–80 °C for 6–8 h is the stan­dard be­fore se­ri­ous prints; dry-box stor­age dur­ing print­ing is es­sen­tial­ly manda­to­ry for opened spools. The high­er safe dry­ing tem­per­a­ture rel­a­tive to TPU re­flects PEBA's high­er ser­vice tem­per­a­ture.

#### 16.7 Foaming elastomers

Foam­ing fil­a­ments use chem­i­cal blow­ing agents — ad­di­tives that re­lease gas (typ­i­cal­ly CO<sub>2</sub> or N<sub>2</sub>) at el­e­vat­ed noz­zle tem­per­a­tures — to pro­duce ex­trud­ed beads with in­ter­nal mi­crovoid struc­ture. The re­sult is a print­ed part with 30–50% den­si­ty re­duc­tion, soft­er feel even at equiv­a­lent base-poly­mer hard­ness, im­proved acous­tic ab­sorp­tion, and re­duced ther­mal con­duc­tiv­i­ty. The foam­ing PLA cat­e­go­ry (col­or­Fabb LW-PLA and equiv­a­lents) is the vol­ume lead­er and is cov­ered in Chap­ter 6. The foam­ing-elas­tomer cat­e­go­ry is small­er but func­tion­al­ly dis­tinct: com­bin­ing elas­tomer elas­tic­i­ty with foam com­press­ibil­i­ty pro­duces a cush­ion­ing ma­te­ri­al with prop­er­ties no rigid foam­ing fil­a­ment can match.

**The foam­ing mech­a­nism is noz­zle-tem­per­a­ture-driv­en.** Below an ac­ti­va­tion thresh­old (typ­i­cal­ly 225–240 °C, ven­dor-spe­cif­ic), the blow­ing agent is dor­mant and the fil­a­ment ex­trudes at its nom­i­nal den­si­ty. Above the thresh­old, the agent de­com­pos­es and the foam­ing be­gins; foam ex­pan­sion ratio in­creas­es with noz­zle tem­per­a­ture up to a sat­u­ra­tion point. The op­er­a­tional con­se­quence: **print pa­ram­e­ters must be cal­i­brat­ed against the foam­ing re­sponse, not just for sur­face qual­i­ty**. A fil­a­ment that ex­trudes at 1.0 ef­fec­tive flow rate at 220 °C may ex­trude at 0.5 ef­fec­tive flow rate at 250 °C be­cause the same vol­ume of solid fil­a­ment has ex­pand­ed into twice as much bead vol­ume. Ven­dor-pub­lished process win­dows spec­i­fy the tar­get foam­ing tem­per­a­ture; the slicer flow rate (typ­i­cal­ly en­cod­ed as ex­tru­sion mul­ti­pli­er in the 0.5–0.7 range, vs the 1.0 base­line) com­pen­sates for the ex­pan­sion.

**Foam­ing-elas­tomer brand land­scape.** Sir­aya Tech is among the most vis­i­ble sup­pli­ers in the con­sumer-ac­ces­si­ble foam­ing-elas­tomer niche, with foam­ing TPU prod­ucts en­gi­neered for footwear mid­soles, cus­tom-fit cush­ion­ing in­serts, vi­bra­tion-damp­ing mounts, and or­thot­ic ap­pli­ca­tions. The Sir­aya Tech foam­ing line spans both rigid (foam­ing PLA, mar­ket­ed under names like Mush­room for the PLA base) and elas­tomer (foam­ing TPU) base poly­mers; the elas­tomer prod­ucts are the rel­e­vant ones for this chap­ter. Pric­ing runs 1.5–2× equiv­a­lent un­filled TPU. Spe­cial­ty Eu­ro­pean and Asian ven­dors carry foam­ing-TPU SKUs at in­dus­tri­al-tier pric­ing for footwear-pro­to­type ap­pli­ca­tions. **Ap­pli­ca­tion fit:** foam­ing elas­tomers are the right choice when the part will see cyclic com­pres­sion load­ing (run­ning-shoe mid­soles are the canon­i­cal ap­pli­ca­tion), when re­duced weight at re­tained soft­ness mat­ters, or when acous­tic damp­ing is a de­sign goal. Avoid foam­ing elas­tomers when di­men­sion­al pre­ci­sion mat­ters (the ex­pan­sion ratio drifts per-spool and per-batch enough that mat­ing-sur­face tol­er­ances are chal­leng­ing) or when sus­tained stat­ic com­pres­sion is the load mode (foamed elas­tomers take a com­pres­sion set faster than the equiv­a­lent un­foamed base ma­te­ri­al).

#### 16.8 Brand landscape

The flex­i­ble-fil­a­ment mar­ket seg­ments by Shore hard­ness, by base poly­mer chem­istry, and by the price/per­for­mance tier. Most major fil­a­ment man­u­fac­tur­ers offer at least one TPU prod­uct; spe­cial­ty elas­tomer brands (Nin­jaTek, Recreus) com­pete on the soft end where gen­er­al-pur­pose ven­dors strug­gle. PEBA fil­a­ment is avail­able from a small­er set of spe­cial­ty ven­dors. Foam­ing elas­tomers are es­sen­tial­ly a sin­gle-sup­pli­er con­sumer mar­ket.

| **Brand** | **Notable products** | **Distinguishing notes** |
| --- | --- | --- |
| **NinjaTek** | NinjaFlex 85A; Cheetah 95A; Armadillo 75D | US elastomer specialist; the 85A and softer grades are the consumer-tier benchmark; Armadillo bridges into rigid territory |
| **Recreus** | FilaFlex 60A; FilaFlex 70A; FilaFlex 82A; FilaFlex 95A | Spanish specialist; the only commercial 60A elastomer with a developed retail channel; constrained-path extruders mandatory at the soft end |
| **Polymaker** | PolyFlex TPU95; PolyMax TPU95; PolyFlex TPU90 | Mainstream consumer pricing; PolyMax adds impact-modified envelope; broad color availability |
| **Bambu Lab** | TPU 95A; TPU for AMS | TPU for AMS is engineered specifically for constrained-path buffer-fed printing; standard 95A TPU is direct-drive only |
| **Siraya Tech** | TPU 64D; Pro Flex 85A; foaming TPU line; Mushroom (foaming PLA) | TPU 64D is the impact-modified rigid-elastomer offering for living hinges and snap-fits; the foaming-TPU products are the consumer-tier reference for midsole and cushioning applications |
| **3DXTech** | CarbonX PEBA; specialty TPU grades | US industrial line; the most accessible consumer PEBA filament with published TDS data; hardened nozzle not required but recommended for high-volume use |
| **Forward AM (BASF)** | Ultrafuse TPU 64D; Ultrafuse TPU 85A; Ultrafuse TPU 95A; Ultrafuse PEBA | BASF Elastollan TPU resin base; documented mechanical envelope; PEBA SKU is the European-mainstream consumer entry point; industrial-tier pricing |
| **eSun, Sunlu, SainSmart** | eTPU-95A; TPU 95A; various TPU 95A products | Budget tier; cosmetic and prototyping use; mechanical envelope variable |
| **Specialty TPEE** | 3DXTech CarbonX TPC; DSM Arnitel ID 2045 | TPEE products at the consumer tier are sparse; the named products are the most accessible |

_Table 16.3 — Elas­tomer brand land­scape (early 2026). The Recreus Fi­laFlex 60A prod­uct is es­sen­tial­ly the only con­sumer ac­cess to print­able Shore 60A elas­tomer in the FDM mar­ket — print­ing it suc­cess­ful­ly re­quires a con­strained-path ex­trud­er and sub­stan­tial hard­ware in­vest­ment be­yond gen­er­al-pur­pose print­ers. Nin­jaTek and Poly­mak­er dom­i­nate the 85A–95A con­sumer main­stream. 3DX­Tech Car­bonX PEBA and For­ward AM Ul­tra­fuse PEBA are the con­sumer-tier entry points for polyamide-block elas­tomer; Sir­aya Tech's foam­ing-TPU prod­ucts are the con­sumer-tier ref­er­ence for foam­ing elas­tomer ap­pli­ca­tions._

#### 16.9 Application fit

**Choose TPU when:** the part re­quires flex­i­bil­i­ty, vi­bra­tion damp­ing, or rub­ber-like com­pres­sion be­hav­ior at room tem­per­a­ture; abra­sion re­sis­tance mat­ters (TPU out­per­forms most other elas­tomers); the ap­pli­ca­tion sees brief ex­po­sure to oils or aliphat­ic sol­vents (polyester-based TPU re­sists these well, polyether-based less so); cost is con­strained and the ap­pli­ca­tion tol­er­ates the 80 °C con­tin­u­ous-ser­vice ceil­ing.

**Choose TPEE when:** the elas­tomer will see con­tin­u­ous ser­vice above 80 °C (en­gine-bay grom­mets, high-tem­per­a­ture gas­kets, oven-ad­ja­cent dampers); creep re­sis­tance under sus­tained load mat­ters more than max­i­mum elon­ga­tion; oil and fuel ex­po­sure is in scope (TPEE out­per­forms TPU on both).

**Choose PEBA when:** dy­nam­ic flex per­for­mance is the bind­ing con­straint (ath­let­ic footwear mid­soles, sport­ing equip­ment, re­peat­ed-cycle me­chan­i­cal springs); the part will see un­con­trolled hu­mid­i­ty in ser­vice (PEBA's hy­drolyt­ic sta­bil­i­ty sub­stan­tial­ly ex­ceeds TPU's); low den­si­ty mat­ters (PEBA has the lowest density of the elastomer chemistries in commercial FDM filament form); the tem­per­a­ture range ex­tends from below freez­ing through 100 °C con­tin­u­ous; cost is jus­ti­fied by per­for­mance.

**Choose a foam­ing elas­tomer when:** the de­sign goal is cush­ion­ing under cyclic com­pres­sion (footwear mid­soles are the canon­i­cal case); re­duced weight at re­tained soft­ness mat­ters; acous­tic damp­ing is part of the ap­pli­ca­tion; di­men­sion­al pre­ci­sion is not the bind­ing con­straint (per-spool foam­ing ex­pan­sion drift makes tight-tol­er­ance mat­ing sur­faces chal­leng­ing).

**Avoid elas­tomer fil­a­ments when:** the part needs pre­cise di­men­sion­al tol­er­ance (elas­tomers print with loos­er di­men­sion­al con­trol than rigid poly­mers); multi-ma­te­ri­al print­ing with rigid fil­a­ments is re­quired and the rigid ma­te­ri­al's process tem­per­a­ture ex­ceeds the elas­tomer's Vicat point; the de­sign loads the elas­tomer in com­pres­sion with no re­lief ge­om­e­try (elas­tomer com­pres­sion set is 15–50% and de­grades the ap­pli­ca­tion over time).

### 17. PMMA, POM, PVDF

Three en­gi­neer­ing ther­mo­plas­tics that share a hard­ware tier (Tier 2 to low Tier 3) but ad­dress dis­tinct ap­pli­ca­tion axes. PMMA is the op­ti­cal-clar­i­ty poly­mer with lim­it­ed heat re­sis­tance and brit­tle be­hav­ior. POM (ac­etal, also mar­ket­ed as Del­rin-class) is the low-fric­tion wear en­gi­neer­ing poly­mer with se­ri­ous pro­cess­ing haz­ards. PVDF (Kynar-class) is the flu­o­ropoly­mer for chem­i­cal-re­sis­tance ap­pli­ca­tions, with hy­dro­gen flu­o­ride re­lease as a haz­ard above 300 °C. All three have small com­mer­cial fil­a­ment mar­kets rel­a­tive to the com­mod­i­ty poly­mers, and pro­cure­ment is con­cen­trat­ed among a hand­ful of spe­cial­ty ven­dors.

#### 17.1 PMMA (acrylic)

Poly­methyl methacry­late — acrylic — is the op­ti­cal-clar­i­ty en­gi­neer­ing poly­mer. Amor­phous, T<sub>g</sub> ~80–110 °C, ten­sile strength 60–75 MPa, mod­u­lus 3.0–3.5 GPa, trans­par­ent in clear grades with light trans­mit­tance com­pa­ra­ble to glass (~90%). The poly­mer that win­dows and aquar­i­ums are made of when not made of glass. UV-sta­ble for years of out­door ser­vice with­out degra­da­tion — PMMA's open-air dura­bil­i­ty is sub­stan­tial­ly bet­ter than PC, PETG, or PCTG.

**Print­abil­i­ty is the bind­ing con­straint.** PMMA is brit­tle, ther­mal­ly sen­si­tive (the part shrinks and stress­es de­vel­op dur­ing the rapid cool­ing of FDM lay­ers), and cracks read­i­ly dur­ing cool­ing on parts with sharp in­ter­nal an­gles or thick-to-thin sec­tion tran­si­tions. Ven­dor process win­dows typ­i­cal­ly spec­i­fy noz­zle 240–270 °C, bed 100–110 °C, an en­closed cham­ber (40–55 °C am­bi­ent min­i­mum), and ex­plic­it­ly slow first-layer print­ing to min­i­mize resid­u­al stress. Part cool­ing is set to zero or near-zero — fan cool­ing ex­ac­er­bates ther­mal stress on PMMA and is the most com­mon fail­ure mode for first-time print­ing of the ma­te­ri­al.

**Brand land­scape.** PMMA fil­a­ments are sparse. Fil­la­men­tum PMMA (Czech Eu­ro­pean-mar­ket spe­cial­ist) is one of the most ac­ces­si­ble prod­ucts with a pub­lished TDS re­port­ing ten­sile 70 MPa, mod­u­lus 3.3 GPa, T<sub>g</sub> 80 °C, HDT 94 °C. Spec­trum of­fers a PMMA prod­uct on a sim­i­lar TDS en­ve­lope. Push Plastic and a hand­ful of re­gion­al Eu­ro­pean ven­dors carry PMMA SKUs. The poly­mer is rare enough in com­mer­cial FDM that it does not have a com­mu­ni­ty-con­verged cal­i­bra­tion base­line; per-spool test­ing on the ac­tu­al ma­chine is the norm.

**Ap­pli­ca­tion fit.** Choose PMMA when op­ti­cal clar­i­ty mat­ters, the part will see out­door UV ex­po­sure, and im­pact load­ing is not in scope (acrylic is brit­tle and shat­ters rather than de­form­ing). Avoid PMMA when im­pact tough­ness mat­ters (PETG, PCTG, or PC blend are bet­ter choic­es), when ser­vice ex­ceeds 70 °C con­tin­u­ous (T<sub>g</sub> ceiling), or when the print ge­om­e­try has sharp in­ter­nal an­gles where ther­mal stress will con­cen­trate.

#### 17.2 POM (acetal / Delrin-class)

Poly­oxymethy­lene — ac­etal, some­times mar­ket­ed as Del­rin-class after DuPont's Del­rin trade name — is the en­gi­neer­ing ther­mo­plas­tic for low-fric­tion wear ap­pli­ca­tions. Semi-crys­talline, T<sub>m</sub> ~165–180 °C, T<sub>g</sub> ~-60 °C (well below room tem­per­a­ture, which is why POM is stiff at room temp but tough across the op­er­at­ing range), ten­sile strength 65–75 MPa, mod­u­lus 2.5–3.0 GPa, low co­ef­fi­cient of fric­tion against it­self and against most met­als, ex­cel­lent fa­tigue re­sis­tance under cyclic load. The en­gi­neer­ing choice for print­ed gears, cams, slid­ing mech­a­nisms, low-fric­tion bush­ings, valves, and any mov­ing me­chan­i­cal part where wear is the fail­ure mode.

**Two se­ri­ous print­ing prob­lems.** The first is bed ad­he­sion. POM behaves much like polypropy­lene in practice on build surfaces — its high crystallinity and chemical inertness mean it does not stick to PEI, glass, or pow­der-coat­ed steel by chem­i­cal means. The com­mu­ni­ty-test­ed ap­proach­es are ded­i­cat­ed POM-coat­ed build sheets (lim­it­ed com­mer­cial avail­abil­i­ty), glue-stick on glass with el­e­vat­ed bed tem­per­a­ture, or Magi­goo PA (which works mod­er­ate­ly for POM de­spite being for­mu­lat­ed for polyamide). Warp­ing is se­vere on parts over ~60 mm; brim is manda­to­ry.

The sec­ond prob­lem is a real safe­ty haz­ard. **POM can re­lease formalde­hyde at el­e­vat­ed pro­cess­ing tem­per­a­tures.** Mul­ti­ple SDSs warn of heavy formalde­hyde fum­ing above 230 °C, with the rate in­creas­ing dra­mat­i­cal­ly near the poly­mer's de­com­po­si­tion point. Print POM with ac­tive ven­ti­la­tion with­out ex­cep­tion — vent­ed en­clo­sures con­nect­ed to out­door ex­haust are the en­gi­neer­ing stan­dard. The vent­ed-en­clo­sure rec­om­men­da­tion also re­duces the ul­tra­fine-par­ti­cle ex­po­sure doc­u­ment­ed for POM, which is high­er than most other en­gi­neer­ing ther­mo­plas­tics on a per-unit-print-time basis. POM is the poly­mer in this vol­ume where the print­ing-emis­sion sec­tion of Chap­ter 5 is most op­er­a­tional­ly rel­e­vant; re­view §5.3 be­fore run­ning POM in oc­cu­pied space.

**Brand land­scape.** Gizmo Dorks Ac­etal and a few re­gion­al spe­cial­ty ven­dors offer POM fil­a­ment. Poly­mak­er has test­ed POM but does not cur­rent­ly ship a pro­duc­tion prod­uct. The me­chan­i­cal en­ve­lope is con­sis­tent across brands; the print­abil­i­ty is con­sis­tent across brands too (chal­leng­ing on every plat­form test­ed).

**Ap­pli­ca­tion fit.** Choose POM when wear, low fric­tion, fa­tigue re­sis­tance, or di­men­sion­al sta­bil­i­ty under cyclic load are the bind­ing con­straints; the print­ed sur­face acts as a mov­ing in­ter­face; or the part loads at tem­per­a­tures where polyamides would ab­sorb mois­ture and lose stiff­ness. Avoid POM when bond­ing to other parts is re­quired (POM does not ad­he­sive-bond re­li­ably; me­chan­i­cal fas­ten­ing is the only con­sis­tent ap­proach); when ac­tive ven­ti­la­tion is not avail­able; when the part is small and cos­met­ic and cheap­er ma­te­ri­als would serve.

#### 17.3 PVDF (Kynar-class)

Polyvinyli­dene flu­o­ride — PVDF, mar­ket­ed under the Arke­ma Kynar trade name as the most-rec­og­nized com­mer­cial grade — is a flu­o­ropoly­mer with chem­i­cal re­sis­tance ap­proach­ing PTFE and sub­stan­tial­ly bet­ter me­chan­i­cal prop­er­ties than PTFE in FDM-print­able form. Semi-crys­talline, T<sub>m</sub> 165–175 °C, T<sub>g</sub> ~-35 °C, ten­sile strength 35–50 MPa, mod­u­lus 1.5–2.5 GPa, den­si­ty 1.75–1.80 g/cm<sup>3</sup> (the high­est den­si­ty of any fil­a­ment in this vol­ume). UV-sta­ble, weather­able, re­sis­tant to most acids and acid mix­tures, halo­gens, halo­genat­ed sol­vents, hy­dro­car­bons, and ox­i­dants — but only to weak bases: PVDF is gen­er­al­ly ser­vice­able up to rough­ly pH 12 (ho­mopoly­mer) or pH 13.5 (Kynar Flex copoly­mer), and strong caus­tic above that at­tacks it. Used in chem­i­cal-process equip­ment, pump com­po­nents, elec­tron­ics hous­ings in cor­ro­sive en­vi­ron­ments, and high-pu­ri­ty ap­pli­ca­tions.

**Hy­dro­gen flu­o­ride evo­lu­tion is the prin­ci­pal ther­mal haz­ard.** PVDF be­gins to re­lease HF as it de­grades — Arke­ma's Kynar data places the onset around 315 °C, with gen­er­a­tion ris­ing sharply by rough­ly 370 °C rather than switch­ing on at a sin­gle point. PVDF pro­cess­es at 230–250 °C in nor­mal print­ing, leav­ing a work­ing mar­gin below that onset, but over­heat­ed noz­zles, run­away ther­mal events, and stuck ther­mis­tors can drive tem­per­a­tures into the degra­da­tion range. The op­er­a­tional prac­tice is to use a ho­tend with re­li­able ther­mal mon­i­tor­ing and run­away pro­tec­tion, an all-metal ho­tend with­out PTFE lin­ers (PTFE it­self de­grades in a com­pa­ra­ble range), and ac­tive ven­ti­la­tion. PTFE tub­ing in the cold-end fil­a­ment path is ac­cept­able; PTFE-lined ho­tends are not. Treat the poly­mer's own SDS as the au­thor­i­ty on its spe­cif­ic degra­da­tion onset and rec­om­mend­ed pro­cess­ing ceil­ing.

**Print process.** Noz­zle 230–250 °C, bed 90–110 °C, brass noz­zle ac­cept­able for un­filled PVDF (no fiber load­ing), en­closed cham­ber rec­om­mend­ed pri­mar­i­ly for warp con­trol rather than cham­ber tem­per­a­ture. Small unfilled PVDF parts can print on smooth PEI without adhesive and release cleanly on cool-down; larger, flat, or warp-prone parts should use a high-temperature adhesive/release layer such as Nano Polymer to control edge lift. Dry­ing is gen­er­al­ly not re­quired for rou­tine ap­pli­ca­tions — mois­ture ab­sorp­tion is low (<0.05%) — but en­gi­neer­ing-tier ap­pli­ca­tions dry at 80 °C for 4–6 h be­fore se­ri­ous prints as a base­line dis­ci­pline.

**Brand land­scape.** 3DX­Tech Flu­o­rX PVDF is one of the most wide­ly avail­able con­sumer-tier prod­ucts, with a pub­lished TDS and a de­vel­oped sup­port chan­nel. Spe­cial­ty Eu­ro­pean ven­dors carry PVDF SKUs at

in­dus­tri­al-tier pric­ing. PVDF fil­a­ment costs run $100–200/kg — the price re­flects both the poly­mer cost and the small mar­ket size. **Ap­pli­ca­tion fit:** Choose PVDF when chem­i­cal re­sis­tance to acids, bases (only up to PVDF's pH ceiling), or hy­dro­car­bons is the bind­ing con­straint — most acids, halo­genat­ed sol­vents, and hy­dro­car­bons, plus weak bases with­in PVDF's pH ceil­ing — and ABS or PETG are not ad­e­quate; UV sta­bil­i­ty over years of out­door ser­vice is re­quired; the ap­pli­ca­tion is elec­tron­ics in a cor­ro­sive en­vi­ron­ment. Avoid PVDF for gen­er­al-pur­pose en­gi­neer­ing work where PC blend, PA6-CF, or PETG would serve at one-fifth the cost.

### 18. PPS, PSU, PPSU, PEI

Four high-tem­per­a­ture en­gi­neer­ing poly­mers that share a hard­ware tier — Tier 3/Tier 4 bound­ary hard­ware (noz­zle 300–350 °C, bed 110–150 °C, ac­tive cham­ber 55 °C minimum, >=65 °C for the sulfones and PEI) is manda­to­ry for any of them. The bed and noz­zle de­mands here reach past the §4 Tier 3 en­ve­lope (bed <=120 °C), so a fully Tier 3 ma­chine is the prac­ti­cal min­i­mum only for the lower-tem­per­a­ture grades; full Tier 4 (noz­zle 380–420 °C, cham­ber >=85 °C) is re­quired for un­filled PEI and the high-end PSU/PPSU grades. The poly­mers them­selves have near­ly noth­ing else in com­mon: PPS is semi-crys­talline with chem­i­cal re­sis­tance that ap­proach­es PEEK at sub­stan­tial­ly lower pro­cess­ing tem­per­a­tures; PSU and PPSU are amor­phous sul­fone poly­mers with hy­drolyt­ic sta­bil­i­ty and steam-ster­il­iza­tion com­pat­i­bil­i­ty; PEI is amor­phous with one of the high­est glass tran­si­tions of any amor­phous poly­mer reach­ing com­mer­cial fil­a­ment form (217 °C — above PSU, though just under PPSU) and in­trin­sic flame re­tar­dance.

**Con­sumer ac­ces­si­bil­i­ty note.** Open-spool fil­a­ment for this poly­mer fam­i­ly is con­cen­trat­ed in CF-re­in­forced PPS and PEI prod­ucts. Un­filled PSU and PPSU are es­sen­tial­ly ab­sent from the con­sumer mar­ket — the resin is avail­able in­dus­tri­al­ly but no major fil­a­ment man­u­fac­tur­er ships a con­sumer SKU as of early 2026. Un­filled PEI (ULTEM 9085, ULTEM 1010) is avail­able pri­mar­i­ly through sealed-car­tridge in­dus­tri­al ecosys­tems (out of scope per Part I §1.2). The con­sumer-ac­ces­si­ble prod­ucts in this chap­ter are PPS-CF (mul­ti­ple brands), CF-re­in­forced PEI (lim­it­ed), and lim­it­ed ex­per­i­men­tal PSU/PPSU of­fer­ings.

#### 18.1 PPS (polyphenylene sulfide)

PPS is an aro­mat­ic en­gi­neer­ing poly­mer with a resin RTI of 200–220 °C (printed PPS-CF parts realistically 180–200 °C continuous), chem­i­cal re­sis­tance to vir­tu­al­ly every com­mon sol­vent and acid below 200 °C, in­trin­sic flame re­tar­dance to UL94 V-0 with­out ad­di­tives, and low mois­ture ab­sorp­tion. Semi-crys­talline, T<sub>m</sub> ~280 °C, T<sub>g</sub> ~90 °C, ten­sile strength 90–110 MPa (filled grades), mod­u­lus rough­ly 5–12 GPa for print­ed CF-filled grades (the 10%-CF con­sumer fil­a­ments sit near the bot­tom of that band — Poly­mak­er Fiberon PPS-CF10 re­ports about 5 GPa from print­ed spec­i­mens — while high­er-CF com­pounds reach into the low teens), HDT @ 1.8 MPa above 130 °C. The poly­mer for parts that load me­chan­i­cal­ly at 150–200 °C con­tin­u­ous, see fuels or oils, or re­quire flame re­tar­dance with­out halo­genat­ed ad­di­tives.

**The CF-filled grades are es­sen­tial­ly the en­tire con­sumer mar­ket.** Un­filled PPS is chal­leng­ing to print be­cause the rapid cool­ing be­tween de­posit­ed lay­ers below the poly­mer's crys­tal­liza­tion-onset tem­per­a­ture (~120 °C, re­quir­ing cham­ber tem­per­a­tures at the very top of Tier 3) pro­duces in­con­sis­tent crys­tallini­ty that com­pro­mis­es me­chan­i­cal per­for­mance. Car­bon-fiber re­in­force­ment at 10–20 wt% sup­press­es the crys­tal­liza­tion shrink­age, gives the matte black sur­face char­ac­ter­is­tic of CF-filled poly­mers, and pro­duces a print­able en­gi­neer­ing fil­a­ment. Hard­ened noz­zles are manda­to­ry; the abra­sion com­bines CF wear with PPS-spe­cif­ic tool­ing wear from the aro­mat­ic back­bone.

**Print process.** Noz­zle 320–350 °C, bed 110–120 °C, ac­tive cham­ber 55–65 °C, hard­ened steel noz­zle (PCD pre­ferred for pro­duc­tion), dry­ing 80–110 °C for 6–8 h. Bed ad­he­sion: G10 garo­lite is the en­gi­neer­ing de­fault; Magi­goo PA also works. PPS-CF prints re­li­ably on Tier 3 hard­ware at the upper end of the cham­ber-tem­per­a­ture range; below 50 °C cham­ber, in­ter­lay­er ad­he­sion falls off above ~80 mm Z-height. An­neal­ing at 200 °C for 2–4 h with packed-sand sup­port is rec­om­mend­ed for parts that will load at high tem­per­a­tures; the an­nealed crys­tallini­ty holds the heat en­ve­lope.

**Brand land­scape.** Bambu Lab PPS-CF (mid-2024 launch), Poly­mak­er Fiberon PPS-CF10 (10% CF load­ing doc­u­ment­ed), Flash­forge PPS-CF (LU­VO­COM com­pound), 3DX­Tech Car­bonX PPS+CF, and Raise3D In­dus­tri­al PPS-CF are among the more wide­ly avail­able con­sumer-ac­ces­si­ble prod­ucts. Pric­ing runs $150–280/kg. Poly­mak­er and 3DX­Tech pub­lish the most de­tailed TDS data; the Bambu prod­uct is the most

vis­i­ble by com­mu­ni­ty adop­tion. PPS-CF is the right an­swer when the ap­pli­ca­tion loads above 150 °C con­tin­u­ous and PPA-CF (Chap­ter 14) is not enough.

#### 18.2 PSU (polysulfone) and PPSU (polyphenylsulfone)

Poly­sul­fone (PSU) and polyphenyl­sul­fone (PPSU) are amor­phous en­gi­neer­ing poly­mers in the sul­fone fam­i­ly — char­ac­ter­ized by the sul­fone link­age (–SO<sub>2</sub>–) in the poly­mer back­bone. Both have very high T<sub>g</sub> (PSU ~185 °C, PPSU ~220 °C), ex­cep­tion­al hy­drolyt­ic sta­bil­i­ty (PPSU can survive many repeated steam-autoclave cycles when grade, stress state, and part design are appropriate), and trans­par­ent or amber-tint­ed op­ti­cal ap­pear­ance. The poly­mers be­hind med­i­cal in­stru­ments, air­craft cabin parts, and high-tem­per­a­ture plumb­ing fit­tings in in­dus­tri­al-scale man­u­fac­tur­ing.

**Process re­quire­ments push above the pro­sumer en­ve­lope.** PSU prints at 350–400 °C noz­zle, 140–155 °C bed, 65 °C cham­ber min­i­mum. PPSU prints at 370–410 °C noz­zle, 140–155 °C bed, 65 °C cham­ber. Both num­bers cross the upper edge of the Tier 3 en­ve­lope this vol­ume de­fines (350 °C noz­zle, 120 °C bed, 65 °C cham­ber). Con­sumer hard­ware that nom­i­nal­ly reach­es those tem­per­a­tures often does so un­sta­bly; re­li­able PSU/PPSU print­ing de­mands hard­ware that is also out of scope here. The poly­mer is in this chap­ter be­cause it ex­ists in the com­mer­cial fil­a­ment mar­ket and con­sumers ask about it, not be­cause it's a prac­ti­cal choice for pro­sumer FDM.

**Brand land­scape.** 3DX­Tech Ther­maX PSU and Ther­maX PPSU are the con­sumer-ac­ces­si­ble prod­ucts; pric­ing $250–500/kg. The re­al­is­tic pro­cure­ment path for PSU/PPSU parts is in­dus­tri­al out­sourc­ing or sealed-car­tridge in­dus­tri­al print­ers — both out­side this vol­ume's scope. For con­sumer users en­coun­ter­ing an ap­pli­ca­tion that calls for PSU or PPSU, the prac­ti­cal al­ter­na­tive is PPS-CF (for the heat en­ve­lope); for repeated autoclave service there is no prosumer-printable substitute — PC hydrolyzes under steam sterilization — so outsource the part or redesign around EtO or gamma sterilization.

#### 18.3 PEI (polyetherimide / ULTEM-class)

Polyether­im­ide is an amor­phous high-tem­per­a­ture poly­mer best known under the SABIC ULTEM trade name — ULTEM 9085 and ULTEM 1010 are the two dom­i­nant grades in in­dus­tri­al FDM. Ten­sile strength 85–105 MPa, mod­u­lus 3.0–3.5 GPa, T<sub>g</sub> 217 °C for 1010-class neat PEI (186 °C for the 9085 PEI/PC-copolymer blend), HDT @ 1.8 MPa 170–200 °C, in­trin­sic flame re­tar­dance to UL94 V-0, very low smoke emis­sion dur­ing com­bus­tion (the char­ac­ter­is­tic that drives PEI's aero­space and rail-ve­hi­cle adop­tion). Amor­phous, so no crys­tal­liza­tion-re­lat­ed di­men­sion­al be­hav­ior to man­age — print­ed parts are di­men­sion­al­ly con­sis­tent.

**Process re­quire­ments are firm­ly Tier 4.** PEI prints at 370–420 °C noz­zle, 140–155 °C bed, 85 °C min­i­mum cham­ber. Dry­ing at 130–150 °C for 4–6 h is manda­to­ry — mois­ture at print tem­per­a­tures of 400 °C pro­duces cat­a­stroph­ic flash­ing in­side the melt zone. Hard­ware ca­pa­ble of these tem­per­a­tures sta­bly ex­ists but is not con­sumer-tier.

**Con­sumer ac­ces­si­bil­i­ty.** Open-spool PEI fil­a­ment ac­ces­si­ble to hob­by­ist users is lim­it­ed to CF-re­in­forced grades from 3DX­Tech (Ther­maX PEI 9085 CF, Ther­maX PEI 1010 CF) and a few spe­cial­ty ven­dors. Un­filled PEI 9085 and PEI 1010 are dom­i­nat­ed by sealed-car­tridge in­dus­tri­al ecosys­tems (out of scope). For ap­pli­ca­tions that re­quire true PEI per­for­mance (UL94 V-0 with high heat en­ve­lope, aero­space cer­ti­fi­ca­tions, low-smoke com­bus­tion), the prac­ti­cal pro­cure­ment path for con­sumer users is in­dus­tri­al out­sourc­ing rather than in-house print­ing. PEI is in this vol­ume pri­mar­i­ly for con­text and to set the bound­ary of what pro­sumer FDM can and can­not reach.

#### 18.4 Consolidated comparison

| **Polymer** | **Crystallinity** | **T<sub>g</sub>(°C)** | **Continuous service (°C)** | **Nozzle (°C)** | **Consumer access** |
| --- | --- | --- | --- | --- | --- |
| **PPS-CF** | Semi-crystalline | 90 | 180–200 | 320–350 | Mainstream consumer; multiple brands |
| **PSU** | Amorphous | 185 | 150–170 | 350–400 | Specialty only (3DXTech); above prosumer envelope |
| **PPSU** | Amorphous | 220 | 180–200 | 370–410 | Specialty only (3DXTech); above prosumer envelope |
| **PEI 9085-CF** | Amorphous | 186 | 170 | 350–390 | Specialty (3DXTech); straddles the Tier 3 / Tier 4 boundary |
| **PEI 1010-CF** | Amorphous | 217 | 200 | 370–420 | Specialty (3DXTech); Tier 4 hardware required |
| **PEI unfilled** | Amorphous | 217 | 200 | 370–420 | Sealed-cartridge industrial only — out of scope |

_Table 18.1 — High-tem­per­a­ture en­gi­neer­ing poly­mer fam­i­ly at a glance. PPS-CF is the only poly­mer in this group that prints re­li­ably on Tier 3 pro­sumer hard­ware; ev­ery­thing else ei­ther re­quires Tier 4 hard­ware or is locked to in­dus­tri­al-car­tridge ecosys­tems. For con­sumer users with ap­pli­ca­tions in this ther­mal en­ve­lope, PPS-CF is the prac­ti­cal en­gi­neer­ing an­swer; PEI and the sul­fones are as­pi­ra­tional un­less in­dus­tri­al hard­ware or out­sourc­ing is on the pro­cure­ment path._

### 19. PAEK family (PEEK, PEKK)

The pol­yarylether­ke­tone (PAEK) fam­i­ly is the apex of FDM ther­mo­plas­tics: con­tin­u­ous-ser­vice tem­per­a­tures around 250 °C, high strength-to-weight at much lower density than metals, chem­i­cal re­sis­tance ap­proach­ing PTFE, and — in im­plant-grade resin for­mu­la­tions — a bio­com­pat­i­bil­i­ty record be­hind decades of cleared med­i­cal de­vices. PAEK parts can replace aluminum where heat, chemistry, weight, and specific strength matter more than absolute stiffness; they do not match aluminum's elastic modulus, and FDM parts remain anisotropic and crystallinity-dependent. PEEK (polyetherether­ke­tone) is the vol­ume lead­er; PEKK (polyether­ke­toneke­tone) ex­ists in amor­phous and semi-crys­talline vari­ants with somewhat lower or grade-dependent T<sub>m</sub>. The polymer family is used for engineering metal-replacement in aero­space, au­to­mo­tive, oil-and-gas, and med­i­cal ap­pli­ca­tions when those trade-offs are acceptable.

**This chap­ter ex­ists to bound the vol­ume's scope rather than en­able con­sumer PAEK print­ing.** PAEK pro­cess­ing re­quires noz­zle 380–440 °C, bed 140–155 °C, ac­tive cham­ber >=85 °C, dry­ing at 120–130 °C, and post-print an­neal­ing for crys­tallini­ty. Every line item ex­ceeds the Tier 3 pro­sumer en­ve­lope this vol­ume cov­ers. Con­sumer-tier FDM hard­ware la­beled as PEEK-ca­pa­ble typ­i­cal­ly reach­es the noz­zle tem­per­a­ture briefly and un­sta­bly, lacks the ac­tive cham­ber that PEEK crys­tallini­ty de­mands, and pro­duces parts whose me­chan­i­cal per­for­mance is a frac­tion of the in­dus­tri­al stan­dard. Con­sumer PAEK print­ing is pos­si­ble on small parts with sub­stan­tial caveats; re­li­able PAEK print­ing is not. Hob­by­ists who need PEEK parts al­most uni­ver­sal­ly find in­dus­tri­al out­sourc­ing the prac­ti­cal pro­cure­ment path.

#### 19.1 PEEK (polyetheretherketone)

Semi-crys­talline. T<sub>g</sub> 143 °C, T<sub>m</sub> 343 °C, ten­sile strength 90–100 MPa (un­filled), 130–170 MPa (CF-filled), mod­u­lus 3.5–4.0 GPa un­filled and up to 12–15 GPa for CF-filled grades, con­tin­u­ous ser­vice tem­per­a­ture 240–250 °C. The poly­mer chem­istry has been industrially established since the early 1980s (synthesized 1978, commercialized 1981); the FDM-spe­cif­ic com­pound­ing (fil­a­ment-grade resin pro­cess­ing, di­am­e­ter tol­er­ance, mois­ture pro­tec­tion) is a more re­cent de­vel­op­ment.

**Crys­tallini­ty is the dom­i­nant print­ed-part vari­able.** Rapid cool­ing dur­ing FDM de­po­si­tion pro­duces par­tial­ly amor­phous PEEK with me­chan­i­cal per­for­mance well below the resin spec. Ac­tive cham­ber tem­per­a­tures of 150–200 °C dur­ing print­ing — in­dus­tri­al-tier ter­ri­to­ry — pro­duce semi-crys­talline parts with the full PEEK en­ve­lope. Cham­ber tem­per­a­tures of 85–110 °C (the con­sumer Tier 3 upper bound) pro­duce in­ter­me­di­ate re­sults that still re­quire post-print an­neal­ing (140–200 °C for 2–4 hours) to de­vel­op full crys­tallini­ty. The an­neal­ing step shrinks the part 1–3% and can warp thin walls.

#### 19.2 PEKK (polyetherketoneketone)

PEKK is a PAEK fam­i­ly mem­ber dif­fer­en­ti­at­ed by molec­u­lar struc­ture — a dif­fer­ent ratio of ether link­ages to ke­tone link­ages along the back­bone. Com­mer­cial PEKK ex­ists in two prin­ci­pal vari­ants: PEKK-A (amor­phous, T<sub>g</sub> ~165 °C, no T<sub>m</sub>, pro­cess­es amor­phous­ly and stays amor­phous) and semi-crys­talline PEKK (T<sub>g</sub> ~165 °C, T<sub>m</sub> ~310–340 °C de­pend­ing on grade, de­vel­ops crys­tallini­ty on cool­ing and dur­ing an­neal­ing). Amor­phous PEKK pro­cess­es more eas­i­ly than PEEK be­cause it does not re­quire ac­tive cham­ber crys­tal­liza­tion; semi-crys­talline PEKK be­haves sim­i­lar­ly to PEEK in print­ing. PEKK is the prac­ti­cal PAEK-fam­i­ly choice for print­ers that can­not reach PEEK's process tem­per­a­tures sta­bly.

#### 19.3 Consumer accessibility and brand landscape

Open-spool PAEK fil­a­ment ac­ces­si­ble to hob­by­ist users clus­ters around a small set of spe­cial­ty ven­dors:

| **Brand** | **Products** | **Notes** |
| --- | --- | --- |
| **3DXTech** | ThermaX PEEK; ThermaX PEEK-CF; ThermaX PEKK-A; ThermaX PEKK-CF | The US specialty leader for consumer-accessible PAEK; ISO 9001; comprehensive published TDS; pricing $300–500/kg |
| **Polymaker** | PolyMide PA12-CF Pro (positioned as PEEK alternative) | Polymaker does not currently ship a true PAEK product; targets the application space with reinforced polyamide |
| **Flashforge / specialty Asian** | PEEK / PEEK-CF (limited) | Available but TDS documentation thin; pricing competitive but mechanical envelope variable |
| **Generic Chinese specialty** | PEEK / PEEK-CF | Budget tier with substantial quality variance; mechanical envelope below specialty leaders; appropriate for prototyping only |

_Table 19.1 — Con­sumer-ac­ces­si­ble PAEK fil­a­ments. The re­al­is­tic pro­cure­ment path for hob­by­ist PAEK ap­pli­ca­tions is 3DX­Tech Ther­maX PEEK-CF or PEKK-CF on hard­ware that meets the Tier 4 en­ve­lope. Sealed-car­tridge in­dus­tri­al PAEK ecosys­tems (Strata­sys F900 with PEKK, in­dus­tri­al Roboze with PEEK) are out of scope. Treat con­sumer PAEK as a niche spe­cial­ty fil­a­ment ac­ces­si­ble only to users who have in­vest­ed in the sup­port­ing hard­ware tier._

#### 19.4 Application fit

**Choose PEEK when:** the ap­pli­ca­tion re­quires con­tin­u­ous ser­vice above 200 °C with full me­chan­i­cal per­for­mance; the part will be made from an im­plant- or med­i­cal-grade PEEK resin through a qual­i­fied, val­i­dat­ed process where bio­com­pat­i­bil­i­ty is a re­quire­ment; chem­i­cal re­sis­tance and ther­mal en­durance to­geth­er ex­ceed what PPS-CF can de­liv­er; and the sup­port­ing hard­ware tier is avail­able. **Choose PEKK when:** the ap­pli­ca­tion tol­er­ates PEKK's slight­ly lower ther­mal en­ve­lope (typ­i­cal 220–240 °C con­tin­u­ous vs PEEK's 250 °C); amor­phous PEKK-A is ac­cept­able be­cause post-print crys­tal­liza­tion is op­er­a­tional­ly dif­fi­cult — the case for PEKK is process simplicity (amorphous-grade handling, relaxed crystallization discipline) rather than cost; PEKK filament typically prices above PEEK.

**A cau­tion on med­i­cal and im­plant claims.** PEEK's bio­com­pat­i­bil­i­ty record be­longs to spe­cif­ic im­plant-grade resin grades used in cleared, val­i­dat­ed de­vice work­flows — not to PEEK fil­a­ment gener­i­cal­ly. The first FDA-cleared 3D-print­ed PEEK im­plant was cleared as a com­plete sys­tem: a named im­plant-grade resin, a spec­i­fied print­er, de­fined mod­el­ing soft­ware, and a pre-val­i­dat­ed pro­duc­tion process, with full lot trace­abil­i­ty and post-build test­ing. Reg­u­la­to­ry clear­ance at­tach­es to that de­vice and process, and is grant­ed de­vice-by-de­vice. A part print­ed from or­di­nary PEEK fil­a­ment on pro­sumer hard­ware is not an im­plant and car­ries no bio­com­pat­i­bil­i­ty sta­tus; treat any med­i­cal-con­tact use as re­quir­ing its own qual­i­fi­ca­tion against the rel­e­vant stan­dards (e.g. ISO 10993) and reg­u­la­to­ry path­way.

**For most con­sumer users:** PPS-CF (Chap­ter 18), PPA-CF (Chap­ter 14), or PA6-CF (Chap­ter 13) al­most cer­tain­ly meets the ap­pli­ca­tion re­quire­ment at a frac­tion of the cost and process dis­ci­pline. The PAEK fam­i­ly is the right an­swer when the ap­pli­ca­tion re­quire­ment is gen­uine­ly above what those poly­mers can de­liv­er, and that bound­ary is high: con­tin­u­ous ser­vice above 200 °C, au­to­clave com­pat­i­bil­i­ty, cer­tain bio­com­pat­i­bil­i­ty cer­ti­fi­ca­tions. Below that bound­ary, choos­ing PAEK is over-en­gi­neer­ing.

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
| **Verbatim** | PVA; BVOH | Both | European mainstream; well-documented TDS data; PLA and PETG compatible |
| **FormFutura** | Atlas Support | PVA-class | European specialty; multi-material PLA workflow focus |
| **Specialty break-away** | PolySupport (Polymaker), Bambu Support W | Mechanical breakaway | Not soluble; mechanical removal; suitable when soluble supports are not available or compatibility is the issue |

_Table 20.1 — Sol­u­ble and break­away sup­port fil­a­ment land­scape. The Poly­mak­er Poly­Dis­solve S1 prod­uct is a PVA-based support for PLA, TPU, PVB, and nylon workflows; Verbatim BVOH (or Fiberlogy BVOH) is the con­sumer-tier de­fault for BVOH-class sol­u­ble sup­ports; the eSun PVA is the con­sumer-tier de­fault for bud­get PLA-only work­flows. Cross-brand sol­u­ble-sup­port sub­sti­tu­tion is not free — the dis­so­lu­tion ki­net­ics, the swelling be­hav­ior, and the mois­ture sen­si­tiv­i­ty vary sub­stan­tial­ly even with­in the same nom­i­nal chem­istry._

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

**Two struc­tural lim­i­ta­tions.** First, PVB has low layer-to-layer ad­he­sion com­pared to PLA or PETG — the same prop­er­ty that en­ables IPA smooth­ing (PVB swelling in IPA) also pro­duces weak­er in­ter­lay­er bonds in

the un­smoothed print. Sec­ond, PVB is high­ly hy­gro­scop­ic — dry­ing sched­ules around 45 °C for 8 h are ven­dor-spec­i­fied, and print­ed-from-am­bi­ent-air spools often print poor­ly. Print at 215 °C noz­zle, 75 °C bed, stan­dard pro­sumer hard­ware.

**Brand land­scape.** Prusa­ment PVB is among the most wide­ly used con­sumer prod­ucts, with a de­vel­oped sup­port chan­nel and broad color avail­abil­i­ty. A hand­ful of re­gion­al Eu­ro­pean ven­dors carry PVB SKUs. **Ap­pli­ca­tion fit:** PVB is the right choice for cos­met­ic prints where the IPA-smooth­able fin­ish is the de­sign goal — dis­play mod­els, dec­o­ra­tive parts, parts in­tend­ed for vapor-smooth­ing aes­thet­ics — and where layer strength is not the bind­ing con­straint. Avoid PVB for func­tion­al parts (low layer ad­he­sion lim­its me­chan­i­cal per­for­mance) or for stor­age-sen­si­tive ap­pli­ca­tions (hu­mid­i­ty will de­grade un­pro­tect­ed spools fast).

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part VII — Polycarbonates](FDM-Part-VII-Polycarbonates)  ·  [Part IX — Cross-cutting workflows ›](FDM-Part-IX-Cross-cutting-workflows)

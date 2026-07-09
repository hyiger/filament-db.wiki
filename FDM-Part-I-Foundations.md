[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part I — Foundations

_Scope and method­ol­o­gy, poly­mer tax­on­o­my, process physics that ap­plies to every FDM poly­mer, hard­ware re­quire­ment tiers, and safe­ty/emis­sions con­text — writ­ten once, ref­er­enced through­out._

### 1. Scope, methodology, and data caveats

Fused fil­a­ment fab­ri­ca­tion — re­ferred to in­ter­change­ably as FFF or FDM — is over­whelm­ing­ly a ther­mo­plas­tic process: a poly­mer is melt­ed, ex­trud­ed through a noz­zle, and reso­lid­i­fies as a weld­ed bead bond­ed to the pre­vi­ous layer. Al­most any ther­mo­plas­tic that can be drawn into sta­ble fil­a­ment and re-melt­ed with­in a print­er's ther­mal en­ve­lope can be used; in prac­tice, the com­mer­cial fil­a­ment mar­ket clus­ters into nine poly­mer fam­i­lies cov­ered in this vol­ume.

#### 1.1 Polymer families in scope

- **PLA:** the de­fault com­mod­i­ty ma­te­ri­al; an aliphat­ic polyester (see Chapter 6 for why it is a family of its own).
- **Polyesters and copolyesters:** PETG, PET, PCTG, CPE, nGen, t-glase, AthenaX.
- **Styren­ics:** ABS, ASA, HIPS.
- **Poly­olefins:** PP and PE (un­filled, GF-re­in­forced, CF-re­in­forced).
- **Polyamides:** aliphat­ic ny­lons (PA6, PA66, PA12, PA612, PA11) and the PPA fam­i­ly.
- **Poly­car­bon­ate and PC blends:** PC/ABS, PC/PBT, PC-CF, PC-GF, PC-PTFE, ESD-PC, FR-PC.
- **Elastomers (TPE — the ISO 18064 umbrella term):** TPU, TPEE (ISO class TPC), PEBA (TPA), and the soft styrenic/olefinic blends (TPS, TPO) sold generically as “TPE”; see §16.1.
- **High-per­for­mance spe­cial­ty:** PMMA, POM, PVDF, PPS, PSU, PPSU, PEI, PAEK (PEEK, PEKK).
- **Sup­port and niche:** PVA, BVOH, PVB, PHA, PCL.
#### 1.2 What is intentionally out of scope

Resin-based pro­cess­es (SLA, DLP, LCD, MSLA), pow­der-bed pro­cess­es (SLS, MJF, MJ), metal AM, and pel­let-fed in­dus­tri­al FGF are not cov­ered. The tech­ni­cal con­tent here ap­plies to the desk­top and pro­sumer FFF/FDM hard­ware tier (typ­i­cal max­i­mum noz­zle 350 °C, bed 120 °C, op­tion­al heat­ed cham­ber to 65 °C). The ultra-high-tem­per­a­ture PAEK and PEI sec­tions in Chap­ters 18–19 reach be­yond this en­ve­lope and iden­ti­fy the hard­ware re­quired.

#### 1.3 Data hierarchy and citation discipline

Prop­er­ty data in this vol­ume fol­low a strict source hi­er­ar­chy. **Tier 1** is man­u­fac­tur­er tech­ni­cal datasheets (TDS) for fil­a­ments specif­i­cal­ly (not pel­let/resin), with print­ed-spec­i­men val­ues where the TDS ex­plic­it­ly iden­ti­fies them. **Tier 2** is the resin man­u­fac­tur­er's TDS for the un­der­ly­ing base poly­mer (East­man, BASF, Cove­stro, DuPont, Solvay), used when the fil­a­ment TDS is silent on a prop­er­ty of in­ter­est and the fil­a­ment is clear­ly built on that resin. Tier 3 is peer-re­viewed lit­er­a­ture and in­de­pen­dent third-party test­ing of print­ed spec­i­mens. Where ven­dor mar­ket­ing lan­guage con­flicts with TDS val­ues, the TDS wins; where TDS val­ues con­flict with in­de­pen­dent test­ing, both are re­port­ed and the dis­crep­an­cy noted.

#### 1.4 Key caveats the reader should internalize

**An­isot­ropy is struc­tural.** FFF parts are me­chan­i­cal­ly an­iso­trop­ic. Re­port­ed ten­sile and im­pact strengths refer to XY-di­rec­tion load­ing (the strong­est di­rec­tion) un­less ex­plic­it­ly stat­ed as Z-di­rec­tion. Z-di­rec­tion val­ues are com­mon­ly 60–85% of XY for un­filled poly­mers, and 40–60% of XY for fiber-re­in­forced grades. En­gi­neer­ing de­sign that loads the print in Z with­out brack­et test­ing on the ac­tu­al ma­chine is de­sign by hope.

**Resin TDS val­ues over­state print­ed per­for­mance.** A poly­mer's in­jec­tion-mold­ed ten­sile strength is typ­i­cal­ly 10–30% above the same poly­mer's FDM-print­ed ten­sile strength under good con­di­tions, and a larg­er mar­gin under typ­i­cal con­di­tions. The notched im­pact gap is wider: layer-bond­ed FDM parts can lose 50–70% of resin-grade notched Izod val­ues. When a fil­a­ment TDS quotes the resin value rather than a print­ed-coupon value, this is usu­al­ly ob­vi­ous from the cited test method (ISO 527 on “test bars” rather than print­ed spec­i­mens) and is flagged in the poly­mer chap­ters.

**HDT, T<sub>g</sub>, Vicat, and con­tin­u­ous-use tem­per­a­ture are not in­ter­change­able.** Heat de­flec­tion tem­per­a­ture (HDT) varies with load: HDT@0.45 MPa is a gen­er­ous mar­ket­ing-friend­ly num­ber, HDT@1.8 MPa is clos­er to en­gi­neer­ing re­al­i­ty. Vicat soft­en­ing tem­per­a­ture re­ports a dif­fer­ent phe­nom­e­non en­tire­ly (nee­dle pen­e­tra­tion). Glass tran­si­tion (T<sub>g</sub>) and melt­ing point (T<sub>m</sub>) are the poly­mer-physics an­chors. For amor­phous poly­mers (PETG, PCTG, ABS, ASA, PC), ser­vice tem­per­a­ture is bound­ed by T<sub>g</sub> - parts will creep under sus­tained load above it. For semi-crys­talline poly­mers (PA, PP, PE, PPS, PEEK), crys­tallini­ty gov­erns the ac­tu­al heat per­for­mance, and a print­ed part with low crys­tallini­ty will de­form far below the resin's HDT.

**Mois­ture is a first-order vari­able.** Polyamides, sol­u­ble sup­ports, PCTG-CF, some fiber-filled PP formulations (per spool TDS — see §3.4), and most high-per­for­mance poly­mers all lose print qual­i­ty and me­chan­i­cal per­for­mance when wet. Ac­tive dry­ing is hard­ware, not op­tion­al con­ve­nience. The poly­mer chap­ters iden­ti­fy which ma­te­ri­als are for­giv­ing (PLA, PP, PCTG un­filled) and which are not (PA6, PVA, PEI, PEEK).

**Brand-to-brand vari­ance with­in a sin­gle poly­mer class.** “PETG” from one ven­dor and “PETG” from an­oth­er are not the same ma­te­ri­al in any rig­or­ous sense — they share a back­bone fam­i­ly, but ad­di­tive pack­ages, im­pact mod­i­fiers, col­orants, and base resin grade vary enough to shift ten­sile strength by 20%, elon­ga­tion by 100%, and print­abil­i­ty sig­nif­i­cant­ly. The brand sur­veys in each chap­ter doc­u­ment these vari­a­tions where ven­dor TDS data sup­ports it.

### 2. FDM polymer taxonomy and the labeling problem

Fil­a­ment mar­ket­ing names are not chem­istry. Three per­sis­tent con­fu­sions dom­i­nate the FDM ma­te­ri­als land­scape and cre­ate the most re­li­able source of bad pur­chas­ing de­ci­sions.

#### 2.1 The PETG / PCTG / PCT continuum

All three are tereph­tha­late copolyesters built from tereph­thal­ic acid (TPA) plus a gly­col mix. The dom­i­nant gly­col de­ter­mines the name. With 1,4-cy­clo­hex­anedimethanol (CHDM) less than 50 mol% of the diol frac­tion the poly­mer is PETG; with CHDM above 50 mol% it is PCTG; pure TPA + CHDM with no eth­yl­ene gly­col gives PCT, a semi-crys­talline polyester with a 285 °C melt­ing point that is im­prac­ti­cal for desk­top FDM. East­man Tri­tan, mar­ket­ed as a poly­car­bon­ate sub­sti­tute, is tech­ni­cal­ly a ter­poly­mer of TPA + CHDM + tetram­ethyl-cy­clobu­tane­di­ol (TMCD); fil­a­ment mar­ket­ed as “PCTG” built on Tri­tan resin is chem­i­cal­ly dis­tinct from gener­ic CHDM-rich copolyester “PCTG” even though both wear the same three let­ters.

#### 2.2 PP, PPA, PPS — three unrelated families sharing initials

**PP** (polypropy­lene) is a poly­olefin com­mod­i­ty plas­tic, T<sub>g</sub> below room tem­per­a­ture, T<sub>m</sub> near 160 °C, Shore D around 70, hy­dropho­bic, low sur­face en­er­gy. **PPA** (polyph­tha­la­mide) is a semi-aro­mat­ic polyamide — a nylon with ph­thal­ic acid in the back­bone. Neat in­dus­tri­al PPA resins com­mon­ly sit around T<sub>g</sub> 120–140 °C and T<sub>m</sub> 290–320 °C, while many print­able PPA fil­a­ments are print­abil­i­ty-mod­i­fied copoly­mers with lower T<sub>g</sub>/T<sub>m</sub> values; use the fil­a­ment TDS, not the resin-family shorthand, for process and service calculations. **PPS** (polypheny­lene sul­fide) is an aro­mat­ic en­gi­neer­ing poly­mer with near-uni­ver­sal chem­i­cal re­sis­tance and con­tin­u­ous-use tem­per­a­tures above 200 °C. The poly­mers, pro­cess­ing win­dows, hard­ware re­quire­ments, me­chan­i­cal prop­er­ties, and ap­pli­ca­tions have es­sen­tial­ly noth­ing in com­mon; only the lead­ing let­ters co­in­cide.

#### 2.3 The PAHT / HTN / PPA mess

“PAHT” (Polyamide High-Tem­per­a­ture) is a mar­ket­ing cat­e­go­ry, not a chem­istry. It orig­i­nal­ly re­ferred to PPA-based fil­a­ments around 2020–2022 but has been ap­plied to mod­i­fied PA6, mod­i­fied PA12, and PA6/66 copoly­mers. Sir­aya Tech Fi­bre­heart PAHT (pre-2024) was true PPA chem­istry and was re­brand­ed to Fi­bre­heart PPA in late 2024; Bambu Lab PAHT-CF is PA12-based, not PPA; BCN3D PAHT CF15 is an un­spec­i­fied high-tem­per­a­ture PA blend; Qidi la­bels theirs “PAHT (PPA)” on the pack­ag­ing it­self, ac­knowl­edg­ing the chem­istry. “HTN” (High-Tem­per­a­ture Nylon), used by 3DX­Tech for the Car­bonX HTN+CF prod­uct line, is func­tion­al­ly syn­ony­mous with PPA at the chem­istry level. The re­sult is that fil­a­ments la­beled PAHT, HTN, PA-HT, and PPA span four dif­fer­ent base poly­mers; the tech­ni­cal datasheet, not the prod­uct name, is the only re­li­able iden­ti­fi­er.

#### 2.4 “PC” is almost always an alloy or composite

Pure un­mod­i­fied poly­car­bon­ate is rare in com­mer­cial fil­a­ment. The PC mar­ket in FDM di­vides into **poly­mer al­loys** (PC blend­ed with an­oth­er poly­mer to re­duce warp­ing or shift me­chan­i­cal bal­ance — most com­mon­ly PC/ABS or PC/PBT) and **PC com­pos­ites** (PC com­pound­ed with car­bon fiber, glass fiber, PTFE, con­duc­tive ad­di­tives, or flame-re­tar­dant pack­ages). When a fil­a­ment is sold as “PC,” the TDS will typ­i­cal­ly re­veal it as one of these — and the prop­er­ty en­ve­lope, pro­cess­ing win­dow, and print­abil­i­ty all de­pend on which al­loy­ing or com­pound­ing strat­e­gy was used. Prusament PC Blend, Bambu PC, and PolyMax PC are the most well-documented “general-purpose PC” products; Prusament discloses that PC Blend is an alloy (with an undisclosed partner polymer), while Bambu and Polymaker do not document whether their formulations are alloys or modified PC.

#### 2.5 Filler designations and content disclosure

Car­bon-fiber and glass-fiber re­in­force­ment lev­els are usu­al­ly quot­ed as weight per­cent but are rarely con­firmed: a “PC-CF” spool may con­tain any­where from 10% to 25% chopped car­bon fiber, and the me­chan­i­cal en­ve­lope shifts sub­stan­tial­ly across that range. Spec­trum, Prusa­ment, Fiber­l­ogy, 3DX­Tech, and Poly­mak­er typ­i­cal­ly dis­close the fiber load­ing (e.g., Spec­trum PCTG-CF10 means 10% CF; Poly­mak­er PA6-CF20 means 20% CF). Bambu and sev­er­al Asian-mar­ket brands do not dis­close. When the load­ing is undis­closed, the prac­ti­cal rule is that print­ed-spec­i­men mod­u­lus val­ues in the range of 5–7 GPa in­di­cate rough­ly 15–20% CF; mod­u­lus above 9 GPa in­di­cates 20% or high­er CF; mod­u­lus below 4 GPa in­di­cates less than 15% CF (or sig­nif­i­cant fiber break­age dur­ing com­pound­ing).

### 3. Process physics common to all FDM polymers

Every FDM print en­coun­ters the same hand­ful of un­der­ly­ing physics prob­lems re­gard­less of poly­mer fam­i­ly. Un­der­stand­ing them once makes the poly­mer-spe­cif­ic chap­ters read­able as vari­a­tions on shared themes rather than five dis­con­nect­ed sets of rules.

#### 3.1 Interlayer welding and anisotropy

Layer-to-layer bond­ing in FDM is driv­en by poly­mer chain inter-dif­fu­sion across the bound­ary be­tween an ex­trud­ed bead and the pre­vi­ous­ly-de­posit­ed bead be­neath it. The dif­fu­sion process re­quires tem­per­a­tures above the poly­mer's glass tran­si­tion (for amor­phous poly­mers) or near/above the melt­ing point (for semi-crys­talline poly­mers), suf­fi­cient time be­fore the in­ter­face cools below those thresh­olds, and ad­e­quate pres­sure (con­trolled by ex­tru­sion mul­ti­pli­er and line width).

The re­sult: parts are me­chan­i­cal­ly an­iso­trop­ic. XY ten­sile strength (load ap­plied par­al­lel to the build plate) is the strong­est di­rec­tion. Z ten­sile strength (load ap­plied per­pen­dic­u­lar to the lay­ers) is dom­i­nat­ed by the in­ter­lay­er weld qual­i­ty and is con­sis­tent­ly lower. For un­filled low-crys­tallini­ty prints like PLA and PETG with good print con­di­tions, Z is 60–85% of XY. For fiber-filled poly­mers, the gap widens be­cause the fibers align in the print di­rec­tion and con­trib­ute noth­ing to Z strength: Z val­ues can be 40–60% of XY for PA6-CF or PPA-CF. For high-tem­per­a­ture semi-crys­talline poly­mers like PEEK print­ed below the cham­ber tem­per­a­ture re­quired for full crys­tal­liza­tion, Z strength can drop below 30% of XY.

Prac­ti­cal im­pli­ca­tions: de­sign load-bear­ing parts so the prin­ci­pal stress aligns with XY; in­crease wall count (3–5 perime­ters rather than the typ­i­cal 2) to com­pen­sate for in­ter­lay­er weak­ness in walls; raise print tem­per­a­ture to­ward the upper end of the poly­mer's rec­om­mend­ed range for parts that load Z; re­duce or elim­i­nate part cool­ing for poly­mers where layer ad­he­sion is mar­gin­al (PP, PC, PEEK, PPS); when in doubt, brack­et-test the ac­tu­al load­ing ge­om­e­try.

#### 3.2 Warp: crystallization shrinkage vs thermal contraction

Warp­ing has two dis­tinct mech­a­nisms that get con­flat­ed. **Ther­mal con­trac­tion** hap­pens to every poly­mer as it cools from melt to room tem­per­a­ture; the di­men­sion­al change is small (0.4–1% for amor­phous poly­mers) and re­versible if the part is heat­ed again. **Crys­tal­liza­tion shrink­age** hap­pens only in semi-crys­talline poly­mers (PP, PE, PA, PPS, PEEK) as or­dered crys­talline re­gions form dur­ing cool­ing; it is ir­re­versible (the poly­mer chains lock in place) and the lin­ear shrink­age is large — 1.5–2.5% for polypropy­lene, 2–3% for some ny­lons. When this shrink­age is ac­cu­mu­lat­ed layer-by-layer in an FFF print, the in-plane com­po­nent pulls in­ward on every layer and con­cen­trates stress at the part edges.

This ex­plains why amor­phous poly­mers (ABS, PC, ASA) warp from ther­mal con­trac­tion alone — their ab­so­lute shrink­age is mod­est but the stress con­cen­trates over large flat areas — while semi-crys­talline poly­mers (PP, PA) warp far more ag­gres­sive­ly for any given part size. It also ex­plains why fiber re­in­force­ment re­duces warp so ef­fec­tive­ly: glass and car­bon fibers do not crys­tal­lize, do not shrink ther­mal­ly to the same de­gree, and phys­i­cal­ly con­strain ma­trix shrink­age. A 30% glass-load­ed PP ex­hibits rough­ly one-third the lin­ear shrink­age of un­filled PP in the print di­rec­tion; the warp ten­den­cy is cor­re­spond­ing­ly re­duced from “ef­fec­tive­ly un­print­able on parts larg­er than a few cen­time­ters” to “rou­tine­ly print­able on a 250 mm bed.”

#### 3.3 Bed adhesion as an interfacial chemistry problem

Bed ad­he­sion is, fun­da­men­tal­ly, wet­ting and in­ter­molec­u­lar at­trac­tion be­tween the molten first-layer poly­mer and the build sur­face. Polar poly­mers (PLA, PETG, PCTG, ABS, PC, PA) present hy­dro­gen-bond ac­cep­tors and dipoles that can form in­ter­ac­tions with polar build sur­faces — PEI (polyether­im­ide, sur­face en­er­gy ~40 mN/m) is the dom­i­nant build sur­face be­cause it grips this en­tire fam­i­ly. Glass and pow­der-coat­ed steel work via sim­i­lar polar mech­a­nisms with some­what lower en­er­gy.

Non-polar poly­mers — polypropy­lene above all oth­ers, with sur­face en­er­gy around 30 mN/m — can­not present polar groups for those in­ter­ac­tions. PEI, glass, mir­ror, and pow­der-coat­ed steel all fail to grip PP re­gard­less of bed tem­per­a­ture. The prac­ti­cal so­lu­tions re­duce to the same prin­ci­ple: place a polypropy­lene-com­pat­i­ble sur­face on the bed and let PP-on-PP self-ad­he­sion carry the print. This is why print­er man­u­fac­tur­ers and the broad­er PP com­mu­ni­ty con­verged on ded­i­cat­ed PP-coat­ed print sheets, PP pack­ing tape, and PP-spe­cif­ic ad­he­sives (Magi­goo PP). See Chap­ter 24 for the con­sol­i­dat­ed by-fam­i­ly ad­he­sion guide.

#### 3.4 Moisture: which polymers care and why

Poly­mer mois­ture sen­si­tiv­i­ty in FDM has two dis­tinct con­se­quences: print-qual­i­ty degra­da­tion (string­ing, ooz­ing, sur­face rough­ness, bub­bling, micro-voids in the bead) and me­chan­i­cal prop­er­ty degra­da­tion (loss of stiff­ness as water plas­ti­cizes amide bonds in polyamides; hy­drolyt­ic chain scis­sion in some polyesters at el­e­vat­ed tem­per­a­ture).

**High­ly hy­gro­scop­ic** (ac­tive dry­ing manda­to­ry): PA6 (sat­u­rat­ed ab­sorp­tion 8–10%), PVA and BVOH (sol­u­ble sup­ports — both are hy­drophilic by de­sign), PEI (1.25% nom­i­nal, but the parts of in­ter­est are print­ed near 400 °C and any mois­ture flash­es cat­a­stroph­i­cally), PEEK and PEKK (low ab­so­lute up­take but ex­treme print tem­per­a­tures am­pli­fy any mois­ture).

**Mod­er­ate­ly hy­gro­scop­ic** (dry­ing strong­ly rec­om­mend­ed be­fore se­ri­ous prints): PA12 (sat­u­rat­ed ~1.5%), PA612 (~3%), PPA (~2.5%; less than PA6 but still prob­lem­at­ic), PCTG and PETG (0.1–0.4%; cosmetic effect on optical-clarity prints, modest mechanical effect — the forgiving end of this bucket; dry mainly for transparent or optical work per Table 3.1), PC and PC blends (0.3–0.5%), most TPU for­mu­la­tions.

**Not hy­gro­scop­ic or low-uptake** (dry­ing gen­er­al­ly un­nec­es­sary unless the spool TDS says oth­er­wise): un­filled polypropy­lene (sat­u­rat­ed <0.05%), poly­eth­yl­ene, PVDF, PPS, PLA in nor­mal stor­age con­di­tions (PLA can pick up enough mois­ture over months in humid stor­age to cause cos­met­ic is­sues, but me­chan­i­cal per­for­mance is large­ly un­af­fect­ed). Fiber-filled PP should be treated as a for­mu­la­tion-specific case: the PP ma­trix is hy­dropho­bic, but fillers and add­i­tives can make some brands specify a dry­ing step for process con­sis­ten­cy.

#### 3.5 Drying protocols

| **Polymer family** | **Temp (°C)** | **Time (h)** | **Notes** |
| --- | --- | --- | --- |
| **PLA** | 45–55 | 4–6 | Rarely required; only after months in humid storage |
| **PETG, PCTG** | 60–70 | 4–6 | Required for transparent or optical-clarity prints |
| **ABS, ASA, HIPS** | 60–70 | 4–6 | Rarely critical but improves first-layer quality |
| **TPU, TPE** | 50–65 | 4–6 | Softer grades (60A–80A) use the lower end; do not exceed Vicat |
| **PA12, PA612** | 70–80 | 8–12 | Mandatory before every serious print |
| **PA6, PA66** | 80–90 | 10–16 | Mandatory; spool can deform above 90 °C |
| **PPA, PPA-CF, PPA-GF** | 80–140 (brand-dependent) | 4–12 | Follow the spool TDS: printability-modified grades (Siraya) 80–100 °C, 4–6 h; high-melting engineering grades (Bambu PPA-CF) 100–140 °C, 8–12 h in a convection oven; do not exceed 160 °C |
| **PC, PC blends** | 80–100 | 6–8 | Stringing is the most common moisture symptom |
| **PC-CF, PC-GF** | 90–110 | 8–10 | Fiber loading increases moisture pickup rate and capacity |
| **PVA, BVOH** | 45–60 | 8–12 | Hygroscopic by design; print directly from a dryer |
| **PEI (ULTEM-class)** | 130–150 | 4–6 | Industrial-grade dryer required at these temperatures |
| **PEEK, PEKK** | 120–130 | >=4 | Convection oven required; in-chamber drying generally inadequate |
| **PP, PE (unfilled)** | (not required) | — | Saturated absorption <0.05%; drying normally offers no benefit |
| **PP-GF, PP-CF** | per spool TDS | per spool TDS | Base PP is low-uptake; some filled formulations specify 60–80 °C for 4–6 h, while others explicitly do not require drying |

<sub><em>Table 3.1 — Dry­ing pro­to­cols by poly­mer fam­i­ly. Source: man­u­fac­tur­er TDS val­ues; PEEK/PEKK row re­flects gen­er­al guid­ance for high-tem­per­a­ture poly­mer print­ing. Con­ser­va­tive pro­to­col for en­gi­neer­ing work: dry be­fore every print; for pro­to­typ­ing and ca­su­al use, fol­low the “rarely re­quired” ex­cep­tions only when fil­a­ment has been in low-hu­mid­i­ty stor­age.</em></sub>
#### 3.6 Crystallinity and annealing

For amor­phous poly­mers, an­neal­ing re­lieves resid­u­al stress but does not change crys­tallini­ty (there is none). Prac­ti­cal gains are mod­est: a small re­duc­tion in long-term creep, slight im­prove­ment in di­men­sion­al sta­bil­i­ty, no mean­ing­ful HDT shift. An­neal­ing tem­per­a­ture must stay below T<sub>g</sub> to avoid dis­tor­tion; for PCTG the safe range is 60–70 °C for 2–4 hours.

For semi-crys­talline poly­mers, an­neal­ing is a fun­da­men­tal­ly dif­fer­ent op­er­a­tion. The FDM process cools rapid­ly enough that crys­tallini­ty is in­com­plete; post-print heat treat­ment above T<sub>g</sub> but below T<sub>m</sub> al­lows fur­ther crys­tal­liza­tion, which dra­mat­i­cal­ly im­proves HDT and stiff­ness. PLA is the canon­i­cal ex­am­ple: an­neal­ing PLA at 90–110 °C for 1–2 hours can shift HDT from ~55 °C to about 120 °C by rais­ing crys­tallini­ty from below 5% to above 30%. The cost is di­men­sion­al change (shrink­age dur­ing crys­tal­liza­tion, typ­i­cal­ly 1–3%) and warp risk for thin walls. PA, PP, and PEEK re­spond sim­i­lar­ly; PPA's spe­cif­ic an­neal­ing sched­ules are de­tailed in Chap­ter 14. **Unfilled PPA is no exception**: Siraya markets its unfilled Fibreheart PPA as an annealable filament and publishes a protocol (80–100 °C for 4–8 hours with a natural cool-down), citing HDT, mechanical, and dimensional-stability gains; the CF and GF variants anneal as well.

### 4. Hardware requirement tiers

FDM print­er ca­pa­bil­i­ty de­fines which poly­mer fam­i­lies are ac­ces­si­ble. Four prac­ti­cal hard­ware tiers, mapped to the poly­mer fam­i­lies this vol­ume cov­ers:

| **Tier** | **Capability envelope** | **Accessible polymers** | **Distinguishing features** |
| --- | --- | --- | --- |
| **1 — Baseline desktop** | Nozzle <=250 °C, bed <=100 °C, open or passive enclosure | PLA, PETG, HIPS, soft TPU, PVA, BVOH, PVB, PHA, basic PP (PCTG sits just above this tier: mainstream grades specify 250–270 °C) | Brass nozzle, single-extruder, no chamber heat; entry-level price tier |
| **2 — Engineering desktop** | Nozzle 260–300 °C, bed 100–120 °C, enclosed, no active chamber | Plus PCTG, ABS, ASA, PA12, PA612, PA6, PA66, PA-CF/GF (passive enclosure; active chamber helps large parts), PC blends, PP-GF, PP-CF, ESD-PC, PVDF | Enclosed CoreXY or bedslinger with hardened-nozzle support and 250+ °C hotend |
| **3 — Engineering with active chamber** | Nozzle to 350 °C, bed to 120 °C, active chamber to 65 °C, hardened/abrasive nozzles standard | Plus large-format PA6 / PA66 / PA-CF, PPA, PPA-CF, PPA-GF, PC-CF, PC-GF, PPS-CF | Thermostat-controlled chamber, sealed enclosure, integrated filament drying; upper bound of the prosumer envelope |
| **4 — Ultra-high-temperature industrial** | Nozzle 380–450 °C, bed 140–155 °C, chamber >=85 °C, controlled atmosphere | Plus PEEK, PEEK-CF, PEKK, PEKK-CF, PEI/ULTEM, PSU, PPSU, PPS unfilled | Industrial-class: high-temp hotend, actively-controlled enclosure, vendor-supplied profiles |

<sub><em>Table 4.1 — Hard­ware ca­pa­bil­i­ty tiers and poly­mer ac­ces­si­bil­i­ty. Tier cross­ings are not dis­crete: Tier 2 hard­ware will run Tier 3 ma­te­ri­als with de­grad­ed re­li­a­bil­i­ty for small parts; Tier 3 hard­ware will run Tier 4 ma­te­ri­als only on small parts with care­ful cham­ber man­age­ment.</em></sub>
#### 4.1 Nozzle materials by polymer

- **Brass:** the de­fault - fine for un­filled PLA, PETG, PCTG, ABS, ASA, HIPS, PC blends, un­filled ny­lons, and TPU;
wears too fast for any fiber-filled ma­te­ri­al.

- **Hard­ened steel:** the prac­ti­cal min­i­mum for any CF- or GF-re­in­forced fil­a­ment; lasts hun­dreds of hours on typ­i­cal
CF load­ings.

- **Ruby and tung­sten car­bide:** ex­tend life on heavy fiber load­ings (PA-CF, PPA-CF, PPS-CF, PEEK-CF) and on
metal-filled or ESD-con­duc­tive fil­a­ments.

- **Poly­crys­talline di­a­mond (PCD):** the E3D Di­a­mond­back fam­i­ly, the most wear-re­sis­tant op­tion avail­able and the
con­sen­sus choice for fiber-filled pro­duc­tion work. PCD tips are elec­tri­cal­ly non-con­duc­tive, so print­ers that lo­cate the noz­zle by elec­tri­cal con­tact with the bed can­not de­tect the tip - use load-cell, me­chan­i­cal, or cam­era-based off­set cal­i­bra­tion.

- **Obx­i­d­i­an:** hard­ened steel with an em­bed­ded nano-coat­ing; sits be­tween hard­ened steel and PCD on the
wear/cost curve.

#### 4.2 Build surface ecosystems

- **Smooth PEI:** the spring-steel plate ubiq­ui­tous on pro­sumer hard­ware; grips PLA, PETG, PCTG, ABS, ASA, PC,
PA12, PA612, and most TPUs with­out ad­he­sives.

- **Tex­tured PEI:** the pow­der-coat­ed vari­ant; grips the same ma­te­ri­als with slight­ly lower force, eases part re­moval,
and is pre­ferred for pro­duc­tion work.

- **Glass:** the uni­ver­sal low-fric­tion sur­face; works for ma­te­ri­als that bond via an ad­he­sive layer (pack­ing tape,
Magi­goo, glue stick) rather than chem­i­cal affin­i­ty.

- **G10 garo­lite:** pre­ferred for high-warp ny­lons and long PC Blend prints, where PEI grip can dam­age the plate or
the part.

- **Ded­i­cat­ed PP sheets:** the most re­pro­ducible op­tion for polypropy­lene and best for large PP prints; small­er PP
parts also ad­here with PP pack­ing tape or Magi­goo PP.

#### 4.3 Enclosure and chamber strategy

A pas­sive en­clo­sure (just walls and a top) rais­es am­bi­ent air tem­per­a­ture around the print to rough­ly 40–50 °C and re­duces con­vec­tive heat loss; suf­fi­cient for ABS, ASA, PC blends, un­filled ny­lons, and most ev­ery­thing in Tier 2. An ac­tive heat­ed cham­ber (ther­mo­stat­i­cal­ly con­trolled heat­ing el­e­ment) is re­quired for PPA, PPS, PEEK, and PEKK be­cause their print-process tem­per­a­ture win­dows are nar­row enough that even pas­sive con­vec­tion drops the upper-layer tem­per­a­ture below crys­tal­liza­tion onset, ru­in­ing layer ad­he­sion. Amor­phous PEI also re­quires an ac­tive cham­ber, but for a dif­fer­ent rea­son: ad­e­quate weld dif­fu­sion near its ~217 °C T<sub>g</sub> and con­trol of ther­mal-stress warp­ing.

Ac­tive cham­ber tem­per­a­ture is it­self a con­straint on fil­a­ment stor­age in multi-ma­te­ri­al buf­fer sys­tems: mois­ture-sen­si­tive fil­a­ments in a cham­ber above 45 °C will dry pas­sive­ly but other fil­a­ments in the same en­clo­sure may soft­en (TPU, PLA), and spool de­for­ma­tion can occur in ex­treme cases. Newer ther­mal­ly-iso­lat­ed buf­fer sys­tems sep­a­rate the stor­age com­part­ment from the print­er en­clo­sure to mit­i­gate this.

### 5. Safety, emissions, and sustainability

FDM print­ing emits ul­tra­fine par­ti­cles (UFPs) and volatile or­gan­ic com­pounds (VOCs). The mag­ni­tudes and chem­i­cal iden­ti­ties vary by poly­mer, ad­di­tive pack­age, and noz­zle tem­per­a­ture. This chap­ter is the con­sol­i­dat­ed safe­ty dis­cus­sion; the poly­mer-spe­cif­ic chap­ters ref­er­ence back here rather than re­peat­ing the frame­work.

#### 5.1 What the literature actually shows

Mul­ti­ple peer-re­viewed stud­ies and gov­ern­ment guid­ance doc­u­ments (NIOSH 2024-103, ANSI/CAN/UL 2904, EPA stud­ies) con­verge on a few ro­bust find­ings. **UFP emis­sion rates rise sharply with noz­zle tem­per­a­ture**; PEEK and PEI print­ing at 400+ °C pro­duces or­ders of mag­ni­tude more par­ti­cles than PLA at 210 °C. **ABS emits styrene** as a prom­i­nent VOC; this is the most con­sis­tent VOC as­so­ci­a­tion in the lit­er­a­ture. **Filled and ad­di­tive-heavy fil­a­ments shift the emis­sion pro­file**: CNT-filled ESD grades, flame-re­tar­dant com­pounds, and metal-filled aes­thet­ic fil­a­ments pro­duce dif­fer­ent par­ti­cle chemistries than the base poly­mer. **Source con­trol beats di­lu­tion**: a ven­ti­lat­ed en­clo­sure with local ex­haust re­duces room par­ti­cle con­cen­tra­tions by 99% in NIOSH mea­sure­ments; rais­ing the room HVAC rate pro­duces much small­er re­duc­tions.

#### 5.2 Practical engineering controls

**En­clo­sure with ac­tive ex­haust** is the most ef­fec­tive con­trol for Tier 3 and Tier 4 poly­mer print­ing. Many mod­ern en­closed print­ers in­clude HEPA plus ac­ti­vat­ed-car­bon fil­tra­tion as part of the cham­ber cycle; this is nec­es­sary but not suf­fi­cient for the high­est-emis­sion ma­te­ri­als. Vent the en­clo­sure ex­haust to out­doors for PEEK, PEI, PEKK, and PPS work.

**Ma­te­ri­al-spe­cif­ic tim­ing**: high-emis­sion ma­te­ri­als should be print­ed dur­ing off-hours in oc­cu­pied spa­ces; the post-print fil­tra­tion cycle (a fea­ture of most en­closed print­ers) is most valu­able in the 5–15 min­utes after ex­tru­sion stops, when cham­ber con­cen­tra­tions are high­est. A ma­te­ri­al-con­di­tion­al Start/End G-code tem­plate can hold the fil­tra­tion cycle for longer du­ra­tions on the high­er-emis­sion ma­te­ri­als (typ­i­cal val­ues: 180 s for ABS/ASA/PA/PPA-CF, 300 s for PC, none for PLA/PETG/PCTG/standard TPU).

#### 5.3 Material-specific hazards

**POM/ac­etal** can re­lease formalde­hyde when over­heat­ed; mul­ti­ple SDS doc­u­ments specif­i­cal­ly warn of heavy formalde­hyde fum­ing above 230 °C, and POM should be print­ed only with ac­tive ven­ti­la­tion. **Polypropy­lene com­bus­tion** in failed prints pro­duces stan­dard hy­dro­car­bon com­bus­tion prod­ucts (CO, CO<sub>2</sub>, water); not unique­ly haz­ardous but a nor­mal fire risk in an en­closed print­er. **PC py­rol­y­sis** can pro­duce phe­nol-like com­pounds with char­ac­ter­is­tic odor; if you smell phe­nol while print­ing PC, the noz­zle is over­heat­ed. **Flu­o­ropoly­mers** (PVDF, PTFE-filled PC) can re­lease hy­dro­gen flu­o­ride at ex­treme tem­per­a­tures (>=315 °C for PVDF; PTFE it­self de­com­pos­es above 350 °C); keep PTFE tubing out of hotend hot zones for any filament processed above ~250 °C — PTFE's rated continuous service limit is ~260 °C, and liners soften and outgas well before acute decomposition (see the PTFE-liner note in §15.7).

**Sol­vent post-pro­cess­ing** in­tro­duces a sep­a­rate haz­ard class. Ace­tone (the normal ABS/ASA smoothing solvent, and an aggressive HIPS surface-finishing solvent when used with care) is high­ly flammable with a low flash point; limonene (HIPS dis­so­lu­tion and finishing) is a skin sen­si­tiz­er; dichloromethane (PCTG and PC dissolution) is toxic, regulated by OSHA as a potential occupational carcinogen (29 CFR 1910.1052), classified IARC 2A, and — under EPA's 2024 TSCA final rule — banned from US consumer sale (see Table 26.1). Treat sol­vent post-pro­cess­ing as a chem­i­cal han­dling op­er­a­tion: PPE, ven­ti­la­tion, ig­ni­tion source con­trol, sec­ondary con­tain­ment.

#### 5.4 End-of-life and recyclability

“Re­cy­clable ther­mo­plas­tic” in chem­istry does not mean “re­cy­cled in prac­tice.” PLA car­ries a cred­i­ble com­post­ing story under in­dus­tri­al con­di­tions; PETG and PCTG are polyesters — under the ASTM D7611 resin identification codes they typically fall under code 7 (“Other”), though some PETG products are marked code 1 — and are theoretically recyclable but curb­side in­fra­struc­ture rarely ac­cepts them. ABS and PC are tech­ni­cal­ly re­cy­clable but prac­ti­cal­ly down­cy­cled. Filled grades (CF, GF, FR, ESD) are es­sen­tial­ly non-re­cy­clable be­cause the ad­di­tives pre­vent clean melt re­pro­cess­ing.

Ven­dors with ac­tive re­cy­cled-con­tent pro­grams: 3D-Fuel Re­Fu­el (re­grind PCTG, me­chan­i­cal en­ve­lope in­dis­tin­guish­able from vir­gin), Fiber­l­ogy R PP (100% post-con­sumer/post-in­dus­tri­al PP), Braskem FL900PP-CF (100% re­cy­cled CF feed­stock), Fishy Fil­a­ments Porthcurno (100% re­cy­cled PA6 from end-of-life fish­ing nets; OrCA adds 10% CF). These are real progress; treat them as mar­gin­al im­prove­ments over vir­gin ma­te­ri­al rather than as li­cense to print reck­less­ly.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [Part II — PLA Family ›](FDM-Part-II-PLA-Family)

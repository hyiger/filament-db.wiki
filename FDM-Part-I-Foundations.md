[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part I — Foundations

_Scope and methodology, polymer taxonomy, process physics that applies to every FDM polymer, hardware requirement tiers, and safety/emissions context — written once, referenced throughout._

_Chapters: [1 Scope and methodology](#1-scope-methodology-and-data-caveats) · [2 Taxonomy and labeling](#2-fdm-polymer-taxonomy-and-the-labeling-problem) · [3 Process physics](#3-process-physics-common-to-all-fdm-polymers) · [4 Hardware tiers](#4-hardware-requirement-tiers) · [5 Safety and emissions](#5-safety-emissions-and-sustainability)_

### 1. Scope, methodology, and data caveats

Fused filament fabrication — referred to interchangeably as FFF or FDM — is overwhelmingly a thermoplastic process: a polymer is melted, extruded through a nozzle, and resolidifies as a welded bead bonded to the previous layer. Almost any thermoplastic that can be drawn into stable filament and re-melted within a printer's thermal envelope can be used; in practice, the commercial filament market clusters into nine polymer families covered in this volume.

#### 1.1 Polymer families in scope

- **PLA:** the default commodity material; an aliphatic polyester (see Chapter 6 for why it is a family of its own).
- **Polyesters and copolyesters:** PETG, PET, PCTG, CPE, nGen, t-glase, AthenaX.
- **Styrenics:** ABS, ASA, HIPS.
- **Polyolefins:** PP and PE (unfilled, GF-reinforced, CF-reinforced).
- **Polyamides:** aliphatic nylons (PA6, PA66, PA12, PA612, PA11) and the PPA family.
- **Polycarbonate and PC blends:** PC/ABS, PC/PBT, PC-CF, PC-GF, PC-PTFE, ESD-PC, FR-PC.
- **Elastomers (TPE — the ISO 18064 umbrella term):** TPU, TPEE (ISO class TPC), PEBA (TPA), and the soft styrenic/olefinic blends (TPS, TPO) sold generically as “TPE”; see §16.1.
- **High-performance specialty:** PMMA, POM, PVDF, PPS, PSU, PPSU, PEI, PAEK (PEEK, PEKK).
- **Support and niche:** PVA, BVOH, PVB, PHA, PCL.

#### 1.2 What is intentionally out of scope

Resin-based processes (SLA, DLP, LCD, MSLA), powder-bed processes (SLS, MJF), material jetting (MJ), metal AM, and pellet-fed industrial FGF are not covered. The technical content here applies to the desktop and prosumer FFF/FDM hardware tier (typical maximum nozzle 350 °C, bed 120 °C, optional heated chamber to 65 °C). The ultra-high-temperature PAEK and PEI sections in Chapters 18–19 reach beyond this envelope and identify the hardware required.

Two scope boundaries within FDM itself deserve explicit statement. **Continuous-fiber reinforcement systems** (Markforged-class hardware that embeds continuous carbon, glass, or aramid strand inside an FFF shell) are a different process with different mechanics and are not covered; every fiber-reinforced filament in this volume is a chopped-short-fiber compound, whose physics Chapter 29 consolidates. **Additive-defined functional categories** are covered where they intersect the family chapters — ESD and flame-retardant grades in the polycarbonate family (Chapter 15), foaming grades in the PLA and elastomer families (Chapters 6 and 16), tribological compounds (Chapter 28), and aesthetic composites (wood-, metal-, and glow-filled PLA, §6.2) — but the volume does not attempt exhaustive coverage of every base polymer's functional variants: ESD-PETG, ESD-ABS, FR-ABS, and FR-PA grades exist on the market and follow the same additive logic described in §15.5–15.6, applied to their own base chemistry and its process window.

#### 1.3 Data hierarchy and citation discipline

Property data in this volume follow a strict source hierarchy. **Tier 1** is manufacturer technical datasheets (TDS) for filaments specifically (not pellet/resin), with printed-specimen values where the TDS explicitly identifies them. **Tier 2** is the resin manufacturer's TDS for the underlying base polymer (Eastman, BASF, Covestro, Celanese (ex-DuPont), Syensqo (ex-Solvay)), used when the filament TDS is silent on a property of interest and the filament is clearly built on that resin. Tier 3 is peer-reviewed literature and independent third-party testing of printed specimens. Where vendor marketing language conflicts with TDS values, the TDS wins; where TDS values conflict with independent testing, both are reported and the discrepancy noted.

#### 1.4 Key caveats the reader should internalize

**Anisotropy is structural.** FFF parts are mechanically anisotropic. Reported tensile and impact strengths refer to XY-direction loading (the strongest direction) unless explicitly stated as Z-direction. Z-direction tensile strength is commonly 35–60% of XY for unfilled polymers and 30–50% for fiber-reinforced grades — medians 0.48 and 0.41 across the MyTechFun printed-specimen database (n = 134 unfilled rows and 103 filled rows carrying the ratio, with one further unfilled row set aside as a probable data error at 0.02; Table A.4, Appendix D.1). Higher ratios are attainable and worth designing toward, but they are the top of the market rather than a planning assumption: only 22% of unfilled rows reach 0.60 and 8% reach 0.70, and that high tail is chemically mixed — PLA, ABS, PETG, PC, unfilled polyamide and PVDF grades all appear in it. The two families whose medians sit near 0.8, unfilled PA and PVDF, rest on n = 4 and n = 1 and are not family values (§3.1). The underlying figure is peak layer-adhesion force on a vertically printed specimen divided by peak tensile force on a horizontally printed one, paired specimens of the same product on one tester's rig: transferable as a ratio and a ranking, never as MPa, and color alone moves it by up to 0.13 within a single unfilled product — 0.16 across one filled five-color set (§10.6) — so read any single published value as a bracket (§31.7). Engineering design that loads the print in Z without bracket testing on the actual machine is design by hope; Chapter 31 turns that bracket-test advice into a procedure.

**Resin TDS values overstate printed performance.** A polymer's injection-molded tensile strength is typically 10–30% above the same polymer's FDM-printed tensile strength under good conditions, and a larger margin under typical conditions. The notched impact gap is wider: layer-bonded FDM parts can lose 50–70% of resin-grade notched Izod values, and that band is a working expectation rather than a bound. The one printed-versus-machined control inside the independent printed-part dataset this volume cross-checks against (MyTechFun, D.6; §22.4 for the general case) puts two families inside the band and one well past it: on matched specimens ordered from a single bureau, the printed part retained 31% of the machined pendulum-impact value in ABS and 39% in nylon — 61–69% loss — but 8% in PC, and the PC number is a floor on the loss rather than a measurement of it, because the machined bar absorbed 62.8 kJ/m<sup>2</sup> by hinging instead of breaking. One specimen per cell, machined bulk stock rather than a molded bar, and a notch state that does not match the TDS convention, so only the retention ratio carries across. The nylon cell is the weakest of the three, and for a reason particular to it: its printed specimen measures Z:XY 0.99 — essentially isotropic, against 0.51 and 0.46 for the ABS and PC printed bars in the same set — so the bureau's process for that row is not established as FFF (D.1 excludes these rows from the family statistics for exactly that reason), and its 39% may not be a layer-line penalty at all. Read the band as the expectation and the PC result as the tail: a family whose resin-grade toughness comes from ductile bulk behavior can give up almost all of it once the load path crosses layer lines. When a filament TDS quotes the resin value rather than a printed-coupon value, this is usually obvious from the cited test method (ISO 527 on “test bars” rather than printed specimens) and is flagged in the polymer chapters.

**HDT, T<sub>g</sub>, Vicat, and continuous-use temperature are not interchangeable.** Heat deflection temperature (HDT) varies with load: HDT@0.45 MPa is a generous marketing-friendly number, HDT@1.8 MPa is closer to engineering reality. Vicat softening temperature reports a different phenomenon entirely (needle penetration). Glass transition (T<sub>g</sub>) and melting point (T<sub>m</sub>) are the polymer-physics anchors. For amorphous polymers (PETG, PCTG, ABS, ASA, PC), service temperature is bounded by T<sub>g</sub> - parts will creep under sustained load above it. For semi-crystalline polymers (PA, PP, PE, PPS, PEEK), crystallinity governs the actual heat performance, and a printed part with low crystallinity will deform far below the resin's HDT.

**Moisture is a first-order variable.** Polyamides, soluble supports, PCTG-CF, some fiber-filled PP formulations (per spool TDS — see §3.4), and most high-performance polymers all lose print quality and mechanical performance when wet. Active drying is hardware, not optional convenience. The polymer chapters identify which materials are forgiving (PLA, PP, PCTG unfilled) and which are not (PA6, PVA, PEI, PEEK).

**Brand-to-brand variance within a single polymer class.** “PETG” from one vendor and “PETG” from another are not the same material in any rigorous sense — they share a backbone family, but additive packages, impact modifiers, colorants, and base resin grade vary enough to shift tensile strength by 20%, elongation by 100%, and printability significantly. The brand surveys in each chapter document these variations where vendor TDS data supports it.

### 2. FDM polymer taxonomy and the labeling problem

Filament marketing names are not chemistry. Four persistent confusions dominate the FDM materials landscape and create the most reliable source of bad purchasing decisions.

#### 2.1 The PETG / PCTG / PCT continuum

All three are terephthalate copolyesters built from terephthalic acid plus a glycol mix. The dominant glycol determines the name. With 1,4-cyclohexanedimethanol (CHDM) less than 50 mol% of the diol fraction the polymer is PETG; with CHDM above 50 mol% it is PCTG; pure terephthalic acid + CHDM with no ethylene glycol gives PCT, a semi-crystalline polyester with a 285 °C melting point that is impractical for desktop FDM. Eastman Tritan, marketed as a polycarbonate substitute, is technically a terpolymer of terephthalic acid + CHDM + tetramethyl-cyclobutanediol (TMCD); filament marketed as “PCTG” built on Tritan resin is chemically distinct from generic CHDM-rich copolyester “PCTG” even though both wear the same three letters.

#### 2.2 PP, PPA, PPS — three unrelated families sharing initials

**PP** (polypropylene) is a polyolefin commodity plastic, T<sub>g</sub> below room temperature, T<sub>m</sub> near 160 °C, Shore D around 70, hydrophobic, low surface energy. **PPA** (polyphthalamide) is a semi-aromatic polyamide — a nylon with terephthalic and/or isophthalic acid (phthalic-acid isomers) in the backbone. Neat industrial PPA resins commonly sit around T<sub>g</sub> 120–140 °C and T<sub>m</sub> 290–320 °C, while many printable PPA filaments are printability-modified copolymers with lower T<sub>g</sub>/T<sub>m</sub> values; use the filament TDS, not the resin-family shorthand, for process and service calculations. **PPS** (polyphenylene sulfide) is an aromatic engineering polymer with near-universal chemical resistance and continuous-use temperatures above 200 °C. The polymers, processing windows, hardware requirements, mechanical properties, and applications have essentially nothing in common; only the leading letters coincide.

#### 2.3 The PAHT / HTN / PPA mess

“PAHT” (Polyamide High-Temperature) is a marketing category, not a chemistry. It originally referred to PPA-based filaments around 2020–2022 but has been applied to modified PA6, modified PA12, and PA6/66 copolymers. Siraya Tech Fibreheart PAHT (pre-2024) was true PPA chemistry and was rebranded to Fibreheart PPA in late 2024; Bambu Lab PAHT-CF is PA12-based, not PPA; BCN3D PAHT CF15 is an unspecified high-temperature PA blend; Qidi labels theirs “PAHT (PPA)” on the packaging itself, acknowledging the chemistry. “HTN” (High-Temperature Nylon), used by 3DXTech for the CarbonX HTN+CF product line, is functionally synonymous with PPA at the chemistry level. The result is that filaments labeled PAHT, HTN, PA-HT, and PPA span four different base polymers; the technical datasheet, not the product name, is the only reliable identifier.

#### 2.4 “PC” is almost always an alloy or composite

Pure unmodified polycarbonate is rare in commercial filament. The PC market in FDM divides into **polymer alloys** (PC blended with another polymer to reduce warping or shift mechanical balance — most commonly PC/ABS or PC/PBT) and **PC composites** (PC compounded with carbon fiber, glass fiber, PTFE, conductive additives, or flame-retardant packages). When a filament is sold as “PC,” the TDS will typically reveal it as one of these — and the property envelope, processing window, and printability all depend on which alloying or compounding strategy was used. Prusament PC Blend, Bambu PC, and PolyMax PC are the most well-documented “general-purpose PC” products; Prusament discloses that PC Blend is an alloy (with an undisclosed partner polymer), while Bambu and Polymaker do not document whether their formulations are alloys or modified PC.

#### 2.5 Filler designations and content disclosure

Carbon-fiber and glass-fiber reinforcement levels are usually quoted as weight percent but are rarely confirmed: a “PC-CF” spool may contain anywhere from 10% to 25% chopped carbon fiber, and the mechanical envelope shifts substantially across that range. Spectrum, Prusament, Fiberlogy, 3DXTech, and Polymaker typically disclose the fiber loading (e.g., Spectrum PCTG-CF10 means 10% CF; Polymaker PA6-CF20 means 20% CF). Bambu and several Asian-market brands do not disclose it in their product data — but a safety data sheet's composition section often carries a declared band, and it is the first place to look when the TDS is silent: Bambu Lab's PPA-CF SDS declares 12–18 wt% carbon fiber (D.6). **Printed modulus cannot be read backwards to a loading.** Two Polymaker Fiberon datasheets — one vendor, both reporting printed ISO 527 specimens annealed to their own TDS schedule — break the mapping in both directions: PPS-CF10, a declared 10% CF grade, reports 5.45 GPa XY Young's modulus, while PA6-CF20 at twice the declared loading reports 8.64 GPa XY as annealed and 2.51 GPa on the same preparation after 48 h immersed at 60 °C to 5.30% moisture (D.6) — one declared 20% grade reading a factor of 3.4 apart on conditioning alone. Modulus is set jointly by the matrix, the fiber length distribution surviving compounding and the nozzle, bead orientation, sizing chemistry, void content, moisture and anneal state, specimen geometry, and test method: that same PPS-CF10 sheet reports 5.45 GPa tensile (ISO 527) against 4.65 GPa flexural (ISO 178) on one material in one anneal state, measured on two different specimen geometries. Treat a loading as known only where the supplier declares it or a compositional method measures it on the material in hand — loss-on-ignition burn-off serves for glass, but carbon fiber oxidizes along with the matrix in air, so carbon loadings need thermogravimetric analysis under inert gas or matrix digestion — and carry test method, orientation, and conditioning with every modulus quoted. Chapter 29 consolidates the physics that makes the inference unsafe: critical fiber length and orientation (§29.1), sizing chemistry (§29.4), and the loading plateau past which measured stiffness tends to stop tracking loading (§29.5).

#### 2.6 "TPE" vs "TPU" — the umbrella sold as a sibling

Vendor catalogs present "TPE" and "TPU" as sibling materials — two flexible filaments to choose between. ISO 18064:2022 (_Thermoplastic elastomers — Nomenclature and abbreviated terms_) defines the vocabulary the other way around: **TPE is the umbrella term for every thermoplastic elastomer**, subdivided by hard-segment chemistry into named classes — TPU (polyurethane) is one class alongside TPS (styrenic block copolymers), TPC (copolyester — the TPEE chemistry), TPA (polyamide block — the PEBA chemistry), TPO (olefinic), and TPV (vulcanizates) — so every TPU spool is a TPE by definition, and "TPE vs TPU" is a category error, not a chemistry comparison. What a spool labeled bare "TPE" actually contains is usually a styrenic (TPS, typically SEBS-based) or olefinic (TPO) soft compound the vendor did not identify further — chemistries whose drying behavior, chemical resistance, and bed-adhesion character differ from TPU's. The bare label communicates only "flexible"; as with the PAHT story of §2.3, the technical datasheet, not the marketing name, identifies the class. Chapter 16 (§16.1, Table 16.1) maps the full ISO class system onto the FDM market.

### 3. Process physics common to all FDM polymers

Every FDM print encounters the same handful of underlying physics problems regardless of polymer family. Understanding them once makes the polymer-specific chapters readable as variations on shared themes rather than ten disconnected sets of rules.

#### 3.1 Interlayer welding and anisotropy

Layer-to-layer bonding in FDM is driven by polymer chain inter-diffusion across the boundary between an extruded bead and the previously-deposited bead beneath it. The diffusion process requires temperatures above the polymer's glass transition (for amorphous polymers) or near/above the melting point (for semi-crystalline polymers), sufficient time before the interface cools below those thresholds, and adequate pressure (controlled by extrusion multiplier and line width).

The result: parts are mechanically anisotropic. XY tensile strength (load applied parallel to the build plate) is the strongest direction. Z tensile strength (load applied perpendicular to the layers) is dominated by the interlayer weld quality and is consistently lower. For unfilled prints, Z typically lands between 35% and 60% of XY. In the MyTechFun comparative database (Appendix D.1, Table A.4) the unfilled median across 134 measured rows is 0.48, and the commodity families cluster around it — PLA 0.55 (44 standard-grade rows, 41 of them carrying the ratio), ASA 0.51 (n=11), PC 0.51 (n=14), PETG 0.49 (n=32), ABS 0.45 (n=16). Those counts are dataset rows rather than distinct products: five of the 32 PETG rows are one Polymaker product tested in five colors in a single session, and that run is also the source of the 0.13 color-to-color spread — wider on its own than the whole 0.45-to-0.55 span of the family medians, so read those medians as one cluster and not as a ranking. Ratios of 0.70–0.90 are real and reachable — Polymaker PolyMax PLA 0.74, PolyLite PETG 0.74, 3DO PC 0.80 — but only about 8% of the unfilled rows tested clear 0.70, so that band belongs in a design brief as a target to be verified on the machine, not as an assumption to design against. For fiber-filled polymers the gap widens, because the fibers align in the print direction and contribute nothing to Z strength: the filled median is 0.41 across 103 filled rows, and the two grades this volume cites most often sit below it — PA-CF 0.35 (n=13, interquartile 0.29–0.48) and PPA-CF 0.38 (n=8, range 0.22–0.41). Plan fiber-filled Z at 30–50% of XY. Unfilled polyamide is the standing exception in the other direction, at 0.78 across four products (Table A.4) — high enough to be worth confirming rather than assuming. Throughout, the ratio is peak layer-adhesion force on a vertically printed specimen divided by peak tensile force on a horizontal one — paired specimens of the same product under the source's minimum-section protocol (D.1): dimensionless, which is what lets it travel between products better than either force alone, though coupon geometry, actual section, grips, and protocol do not cancel out of it, and it is never convertible to a stress in MPa. For high-temperature semi-crystalline polymers like PEEK printed below the chamber temperature required for full crystallization, Z strength can drop below 30% of XY.

The measured family ranking is not the one intuition suggests, and it does not track printability. Among the unfilled families in the MyTechFun printed-specimen set (Table A.4), the aliphatic polyamides weld best of any family with more than one product tested — median Z:XY 0.78 across four products, range 0.59–1.05, against 0.49 across the 32 unfilled PETG rows. YXPolyer's unfilled nylon returned 1.05, layer-adhesion force above in-plane force on the same product, and Polymaker CoPA returned 0.85. Amide hydrogen bonding across a still-hot interface, together with the enclosed, near-zero part-cooling profiles these polymers are printed with (§13.5, Table 13.3), welds better than the commodity families manage. At the other end, PEI measured 0.27 (n=2) and unfilled PPS 0.29 (n=3) — the same magnitude as the PEEK case above, though PEI reaches it as an amorphous polymer whose weld diffusion is starved near a T<sub>g</sub> of 186–217 °C depending on grade rather than through incomplete crystallization — and the two spools behind that PEI median ran different nozzle temperatures at n = 1 each, which is how §18.3 reads the gap between them. A single unfilled PVDF product reached 0.79. At n=1–4 per family these are indicative of the specific products tested rather than family values, and a ratio at or above 1.0 should be read as "the weld is not the weak link," not as "the part is isotropic." The design consequence survives the small n: an unfilled nylon part tolerates Z loading better than a PETG one, which is not the ranking either material's reputation predicts.

Practical implications: design load-bearing parts so the principal stress aligns with XY; increase wall count (3–5 perimeters rather than the typical 2) to compensate for interlayer weakness in walls; raise print temperature toward the upper end of the polymer's recommended range for parts that load Z; reduce or eliminate part cooling for polymers where layer adhesion is marginal (PP, PC, PEEK, PPS); when in doubt, bracket-test the actual loading geometry.

#### 3.2 Warp: crystallization shrinkage vs thermal contraction

Warping has two distinct mechanisms that get conflated. **Thermal contraction** happens to every polymer as it cools from melt to room temperature; the dimensional change is small (0.4–1% for amorphous polymers) and reversible if the part is heated again. **Crystallization shrinkage** happens only in semi-crystalline polymers (PP, PE, PA, PPS, PEEK) as ordered crystalline regions form during cooling; it is irreversible (the polymer chains lock in place) and the linear shrinkage is large — 1.5–2.5% for polypropylene, 2–3% for some nylons. When this shrinkage is accumulated layer-by-layer in an FFF print, the in-plane component pulls inward on every layer and concentrates stress at the part edges.

This explains why amorphous polymers (ABS, PC, ASA) warp from thermal contraction alone — their absolute shrinkage is modest but the stress concentrates over large flat areas — while semi-crystalline polymers (PP, PA) warp far more aggressively for any given part size. It also explains why fiber reinforcement reduces warp so effectively: glass and carbon fibers do not crystallize, do not shrink thermally to the same degree, and physically constrain matrix shrinkage. A 30% glass-loaded PP exhibits roughly one-third the linear shrinkage of unfilled PP in the print direction; the warp tendency is correspondingly reduced from “effectively unprintable on parts larger than a few centimeters” to “routinely printable on a 250 mm bed.” Chapter 29 treats the reinforcement mechanics systematically.

#### 3.3 Bed adhesion as an interfacial chemistry problem

Bed adhesion is, fundamentally, wetting and intermolecular attraction between the molten first-layer polymer and the build surface. Polar polymers (PLA, PETG, PCTG, ABS, PC, PA) present hydrogen-bond acceptors and dipoles that can form interactions with polar build surfaces — PEI (polyetherimide, surface energy ~40 mN/m) is the dominant build surface because it grips this entire family. Glass and powder-coated steel work via similar polar mechanisms with somewhat lower energy.

Non-polar polymers — polypropylene above all others, with surface energy around 30 mN/m — cannot present polar groups for those interactions. PEI, glass, mirror, and powder-coated steel all fail to grip PP regardless of bed temperature. The practical solutions reduce to the same principle: place a polypropylene-compatible surface on the bed and let PP-on-PP self-adhesion carry the print. This is why printer manufacturers and the broader PP community converged on dedicated PP-coated print sheets, PP packing tape, and PP-specific adhesives (Magigoo PP). See Chapter 24 for the consolidated by-family adhesion guide.

#### 3.4 Moisture: which polymers care and why

Polymer moisture sensitivity in FDM has two distinct consequences: print-quality degradation (stringing, oozing, surface roughness, bubbling, micro-voids in the bead) and mechanical property degradation (loss of stiffness as water plasticizes amide bonds in polyamides; hydrolytic chain scission in some polyesters at elevated temperature).

**Highly hygroscopic** (active drying mandatory): PA6 (saturated absorption 8–10%), PVA and BVOH (soluble supports — both are hydrophilic by design), PEI (1.25% nominal, but the parts of interest are printed near 400 °C and any moisture flashes catastrophically), PEEK and PEKK (low absolute uptake but extreme print temperatures amplify any moisture).

**Moderately hygroscopic** (drying strongly recommended before serious prints): PA12 (saturated ~1.5%), PA612 (~3%), PPA (~2.5%; less than PA6 but still problematic), PCTG and PETG (0.1–0.4%; cosmetic effect on optical-clarity prints, modest mechanical effect — the forgiving end of this bucket; dry mainly for transparent or optical work per Table 3.1), PC and PC blends (0.3–0.5%), most TPU formulations.

**Not hygroscopic or low-uptake** (drying generally unnecessary unless the spool TDS says otherwise): unfilled polypropylene (saturated <0.05%), polyethylene, PVDF, PPS, PLA in typical storage (equilibrium uptake is low; months in humid storage can cause cosmetic print defects — but the melt is moisture-sensitive: wet processing hydrolyzes PLA and permanently lowers molecular weight, which is why the resin maker's guidance sets a low pre-drying moisture target, so dry a long-exposed spool before printing rather than assuming stored performance carries through the nozzle). Fiber-filled PP should be treated as a formulation-specific case: the PP matrix is hydrophobic, but fillers and additives can make some brands specify a drying step for process consistency.

#### 3.5 Drying protocols

| **Polymer family** | **Temp (°C)** | **Time (h)** | **Notes** |
| --- | --- | --- | --- |
| **PLA** | 45–55 | 4–6 | Rarely required; only after months in humid storage |
| **PETG, PCTG** | 60–70 | 4–8 | Required for transparent or optical-clarity prints |
| **ABS, ASA, HIPS** | 60–70 | 4–6 | Rarely critical but improves first-layer quality |
| **TPU, TPE** | per spool TDS (50–65 fallback) | per spool TDS (4–6 fallback) | The 50–65 °C / 4–6 h band applies only where the spool publishes no schedule; softer grades (60A–80A) sit at its lower end and the spool's Vicat is the ceiling. Where the vendor publishes a cycle it governs: Bambu TPU 95A HF and TPU for AMS (68D) specify 70 °C, 8 h forced-air, or 80–90 °C, 12 h on an X1-series heatbed (§16.7, Table 16.4) |
| **PA12, PA612** | 70–80 | 8–12 | Mandatory before every serious print |
| **PA6, PA66** | 80–90 | 10–16 | Mandatory; spool can deform above 90 °C |
| **PPA, PPA-CF, PPA-GF** | 80–140 (brand-dependent) | 4–12 | Follow the spool TDS: printability-modified grades (Siraya) 80–100 °C, 4–6 h; high-melting engineering grades (Bambu PPA-CF) 100–140 °C, 8–12 h in a convection oven on its 145 °C-rated spool; never above the spool's own stated rating — that, not a polymer figure, is the binding limit (§14.8, §30.4) |
| **PC, PC blends** | 80–100 | 6–8 | Stringing is the most common moisture symptom |
| **PC-CF, PC-GF** | 90–110 | 8–10 | Filled grades commonly specify hotter, longer drying than the base polymer — follow the spool TDS (§3.4) |
| **PVA, BVOH** | 45–80 (per spool TDS — Bambu PVA and PolyDissolve S1 specify 80) | 8–12 | Hygroscopic by design; print directly from a dryer |
| **PEI (ULTEM-class)** | 130–150 | 4–8 | Industrial-grade dryer required at these temperatures; follow the spool TDS — Prusament PEI 1010 specifies 150 °C, 6–8 h (D.6) |
| **PEEK, PEKK** | 120–130 | >=4 | Convection oven required; in-chamber drying generally inadequate |
| **PP, PE (unfilled)** | (not required) | — | Saturated absorption <0.05%; drying normally offers no benefit |
| **PP-GF, PP-CF** | per spool TDS | per spool TDS | Base PP is low-uptake; some filled formulations specify 60–80 °C for 4–6 h, while others explicitly do not require drying |

<sub><em>Table 3.1 — Drying protocols by polymer family. Source: manufacturer TDS values; PEEK/PEKK row reflects general guidance for high-temperature polymer printing. Conservative protocol for engineering work: dry before every print; for prototyping and casual use, follow the “rarely required” exceptions only when filament has been in low-humidity storage.</em></sub>

The protocols above assume the hardware to execute them. Chapter 30 covers that hardware as a workflow of its own: filament-dryer classes and their real-world temperature ceilings, convection ovens for the 100 °C+ schedules, dry boxes and desiccants, hygrometer verification, and print-from-dryer setups.

#### 3.6 Crystallinity and annealing

For amorphous polymers, annealing relieves residual stress but does not change crystallinity (there is none). Practical gains are modest: a small reduction in long-term creep, slight improvement in dimensional stability, no meaningful HDT shift. Annealing temperature must stay below T<sub>g</sub> to avoid distortion; for PCTG the safe range is 60–70 °C for 2–4 hours.

For semi-crystalline polymers, annealing is a fundamentally different operation. The FDM process cools rapidly enough that crystallinity is incomplete; post-print heat treatment above T<sub>g</sub> but below T<sub>m</sub> allows further crystallization, which dramatically improves HDT and stiffness. PLA is the canonical example: annealing PLA at 90–110 °C (HTPLA/nucleated grades; 80–100 °C is the safer band for standard PLA) for 0.5–2 hours raises crystallinity from below 5% to above 30%, and the HDT gain depends on grade — nucleated/HTPLA-class grades shift from ~55 °C to ~110–120 °C, commodity PLA typically reaches ~85–110 °C, and high-D-content grades (which barely crystallize) respond little. Independent bench testing confirms the direction on a much lower-stress test: MyTechFun's database (D.6, used by permission) measured AzureFilm PLA Prime at 70 °C as-printed and 161 °C after 1 h at 120 °C — the same product in the same video — against a 53 °C median for the 28 standard-grade unfilled PLA rows carrying that measurement (Table A.4). Read the direction, not the numbers: that column is a constant-load oven deformation-onset test rather than ISO 75, the two are not expected to agree (§22.4), and each product is a single specimen. Two further observations from the same database. One nucleated grade reached that band with no anneal recorded at all (Polymaker HT-PLA, 125 °C as printed, n=1), which is worth knowing before assuming every high-temperature PLA needs the oven step. And the anneal is not free where it is needed: across the AzureFilm as-printed/annealed pair, the Z:XY layer-adhesion ratio fell from 0.53 to 0.36 (n=1 each), so on that product annealing bought thermal envelope at the cost of the weld — and on that same pair it bought no impact energy either (§6.6, §6.7). The cost is also dimensional change (shrinkage during crystallization, typically 1–3%) and warp risk for thin walls. PA, PP, and PEEK respond similarly; PPA's specific annealing schedules are detailed in Chapter 14. **Unfilled PPA is no exception**: Siraya markets its unfilled Fibreheart PPA as an annealable filament and publishes a protocol (80–100 °C for 4–8 hours with a natural cool-down), citing HDT, mechanical, and dimensional-stability gains; the CF and GF variants anneal as well.

### 4. Hardware requirement tiers

FDM printer capability defines which polymer families are accessible. Four practical hardware tiers, mapped to the polymer families this volume covers:

| **Tier** | **Capability envelope** | **Accessible polymers** | **Distinguishing features** |
| --- | --- | --- | --- |
| **1 — Baseline desktop** | Nozzle <=250 °C, bed <=100 °C, open or passive enclosure | PLA, PETG, HIPS, soft TPU, PVA, BVOH, PVB, PHA, basic PP (PCTG sits just above this tier: mainstream grades specify 250–270 °C) | Brass nozzle, single-extruder, no chamber heat; entry-level price tier |
| **2 — Engineering desktop** | Nozzle 260–300 °C, bed 100–120 °C, enclosed, no active chamber | Plus PCTG, ABS, ASA, PA12, PA612, PA6, PA66, PA-CF/GF (passive enclosure; active chamber helps large parts), PC blends, PP-GF, PP-CF, ESD-PC, PVDF | Enclosed CoreXY or bedslinger with hardened-nozzle support and 250+ °C hotend |
| **3 — Engineering with active chamber** | Nozzle to 350 °C, bed to 120 °C, active chamber to 65 °C, hardened/abrasive nozzles standard | Plus large-format PA6 / PA66 / PA-CF, PPA, PPA-CF, PPA-GF, PC-CF, PC-GF, PPS-CF | Thermostat-controlled chamber, sealed enclosure, integrated filament drying; upper bound of the prosumer envelope |
| **4 — Ultra-high-temperature industrial** | Nozzle 380–450 °C, bed 140–155 °C, chamber >=85 °C entry (grade-specific vendor minima run higher) | Plus PEEK, PEEK-CF, PEKK, PEKK-CF, PEI/ULTEM, PSU, PPSU, PPS unfilled | Industrial-class: high-temp hotend, actively-controlled enclosure, vendor-supplied profiles |

<sub><em>Table 4.1 — Hardware capability tiers and polymer accessibility. Tier crossings are not discrete: Tier 2 hardware will run Tier 3 materials with degraded reliability for small parts; Tier 3 hardware will run Tier 4 materials only on small parts with careful chamber management. The Tier 4 chamber figure is an entry threshold, not a value the tier's grades share — vendor minima are grade-specific, from the 90 °C chamber Prusament's PEI 1010 TDS specifies (D.6) to the 150–200 °C process chambers full-crystallinity PEEK demands (§19.1) — and printing a small coupon at the entry threshold is not the same as qualifying representative geometry.</em></sub>

#### 4.1 Nozzle materials by polymer

- **Brass:** the default - fine for unfilled PLA, PETG, PCTG, ABS, ASA, HIPS, PC blends, unfilled nylons, and TPU;
wears too fast for any fiber-filled material.

- **Hardened steel:** the practical minimum for any CF- or GF-reinforced filament; lasts hundreds of hours on typical
CF loadings.

- **Ruby and tungsten carbide:** extend life on heavy fiber loadings (PA-CF, PPA-CF, PPS-CF, PEEK-CF) and on
metal-filled or ESD-conductive filaments.

- **Polycrystalline diamond (PCD):** the DiamondBack family (US Synthetic), the most wear-resistant option available and the
consensus choice for fiber-filled production work. Contact-probe compatibility is not vendor-guaranteed for PCD tips (the sintered compact is cobalt-bound and bulk-conductive, but vendors do not document electrical-contact probing behavior) - confirm with the vendor, or use load-cell, mechanical, or camera-based offset calibration.

- **Obxidian:** hardened steel with an embedded nano-coating; sits between hardened steel and PCD on the
wear/cost curve.

#### 4.2 Build surface ecosystems

- **Smooth PEI:** the spring-steel plate ubiquitous on prosumer hardware; grips PLA, ABS, ASA, PA12, PA612, and
most TPUs without adhesives. PETG, PCTG, and PC over-grip it — prefer textured PEI or G10, or use a
glue-stick/PVP release layer on smooth plates (Table 24.1).

- **Textured PEI:** the powder-coated variant; grips the same materials with slightly lower force, eases part removal,
and is preferred for production work.

- **Glass:** the universal low-friction surface; works for materials that bond via an adhesive layer (packing tape,
Magigoo, glue stick) rather than chemical affinity.

- **G10 garolite:** preferred for high-warp nylons and long PC Blend prints, where PEI grip can damage the plate or
the part.

- **Dedicated PP sheets:** the most reproducible option for polypropylene and best for large PP prints; smaller PP
parts also adhere with PP packing tape or Magigoo PP.

#### 4.3 Enclosure and chamber strategy

A passive enclosure (just walls and a top) raises ambient air temperature around the print to roughly 40–50 °C and reduces convective heat loss; sufficient for ABS, ASA, PC blends, unfilled nylons, and most everything in Tier 2. An active heated chamber (thermostatically controlled heating element) is required for PEEK and semi-crystalline PEKK (amorphous PEKK-A escapes the crystallization requirement, §19.2, though not the tier's other thermal demands), and for PPA and PPS grades and geometries that approach resin-class performance, because their print-process temperature windows are narrow enough that even passive convection drops the upper-layer temperature below crystallization onset, ruining layer adhesion. The requirement is grade-scoped rather than family-wide: several current PPA-CF and PPS-CF products officially print without a heated chamber (Flashforge's LUVOCOM PPA-CF, §14.6; Polymaker Fiberon PPS-CF10 and Flashforge PPS-CF, §18.1), though an active chamber still improves tall and large parts in every one of these families. Amorphous PEI also requires an active chamber, but for a different reason: adequate weld diffusion near its ~217 °C T<sub>g</sub> and control of thermal-stress warping.

Active chamber temperature is itself a constraint on filament storage in multi-material buffer systems: a warm chamber lowers stored spools' equilibrium moisture (a directionally real drying effect whose magnitude is undocumented — not a substitute for active drying), while other filaments in the same enclosure may soften (TPU, PLA), and spool deformation can occur in extreme cases. Newer thermally-isolated buffer systems separate the storage compartment from the printer enclosure to mitigate this; filament storage and drying hardware is treated in its own right in Chapter 30.

### 5. Safety, emissions, and sustainability

FDM printing emits ultrafine particles (UFPs) and volatile organic compounds (VOCs). The magnitudes and chemical identities vary by polymer, additive package, and nozzle temperature. This chapter is the consolidated safety discussion; the polymer-specific chapters reference back here rather than repeating the framework.

#### 5.1 What the literature actually shows

Multiple peer-reviewed studies, government guidance documents, and consensus standards (NIOSH 2024-103, ANSI/CAN/UL 2904, EPA studies) converge on a few robust findings. **UFP emission rates rise sharply with nozzle temperature**; PEEK and PEI printing at 400+ °C produces orders of magnitude more particles than PLA at 210 °C. **ABS emits styrene** as a prominent VOC; this is the most consistent VOC association in the literature. **Filled and additive-heavy filaments shift the emission profile**: CNT-filled ESD grades, flame-retardant compounds, and metal-filled aesthetic filaments produce different particle chemistries than the base polymer. **Source control beats dilution**: a ventilated enclosure with local exhaust reduces room particle concentrations by 99% in NIOSH measurements; raising the room HVAC rate produces much smaller reductions.

#### 5.2 Practical engineering controls

**Enclosure with active exhaust** is the most effective control for Tier 3 and Tier 4 polymer printing. Many modern enclosed printers include HEPA plus activated-carbon filtration as part of the chamber cycle; this is necessary but not sufficient for the highest-emission materials. Vent the enclosure exhaust to outdoors for PEEK, PEI, PEKK, and PPS work.

**Material-specific timing**: high-emission materials should be printed during off-hours in occupied spaces; the post-print filtration cycle (a feature of most enclosed printers) is most valuable in the minutes after extrusion stops, when chamber concentrations are highest. A material-conditional Start/End G-code template can hold the filtration cycle longer on the higher-emission materials (the illustrative template values used in this volume: 180 s for ABS/ASA/HIPS/PA/PPA-CF, 300 s for PC, none for PLA/PETG/PCTG/standard TPU). Those durations are G-code holds, not measured clearance times: how long a specific enclosure takes to clear depends on its volume, leakage, airflow, filter performance, printer, filament, color, and temperature, and "none" assigns a low-emitter tier rather than asserting zero emissions. For scale, the clearance example NIOSH gives for its evaluated enclosure approach runs on the order of 20 minutes, not single-digit minutes (NIOSH 2024-103, D.4) — validate a safe-to-open time for the actual equipment and process rather than adopting any fixed timer, including this template's.

#### 5.3 Material-specific hazards

**POM/acetal** can release formaldehyde when overheated; multiple SDS documents specifically warn of heavy formaldehyde fuming above 230 °C, and POM should be printed only with active ventilation. **Polypropylene combustion** in failed prints produces standard hydrocarbon combustion products (CO, CO<sub>2</sub>, water); not uniquely hazardous but a normal fire risk in an enclosed printer. **PC pyrolysis** can produce phenol-like compounds with characteristic odor; if you smell phenol while printing PC, the nozzle is overheated. **Fluoropolymers** (PVDF, PTFE-filled PC) can release hydrogen fluoride at extreme temperatures (>=315 °C for PVDF; PTFE itself decomposes above 350 °C); keep PTFE tubing out of hotend hot zones for any filament processed above ~250 °C — PTFE's rated continuous service limit is ~260 °C, and liners soften and outgas well before acute decomposition (see the PTFE-liner note in §15.7).

| **Polymer family** | **UFP tier (§5.1)** | **Principal reported VOC / thermal hazard** | **Engineering control** | **Post-print filtration (§5.2)** |
| --- | --- | --- | --- | --- |
| **PLA, PETG, PCTG** | low | lactide (PLA); low VOC emitters overall | general room ventilation | none |
| **TPU (standard grades)** | low–moderate | low VOC emitter | general room ventilation | none |
| **ABS, ASA** | moderate–high | styrene — the most consistent VOC association in the literature | enclosure; HEPA + activated-carbon filtration | 180 s |
| **HIPS** | moderate | styrene (polystyrene backbone) | enclosure; filtration | 180 s |
| **PA / PA-CF (nylons)** | moderate | caprolactam (PA6-class grades) | enclosure; filtration | 180 s |
| **PPA-CF** | moderate–high | amide-class volatiles; UFP rises with the 280–320 °C nozzle | enclosure; filtration | 180 s |
| **PC and PC blends** | moderate–high | phenol-like compounds signal an overheated nozzle (below) | enclosure; filtration | 300 s |
| **POM** | high (per-print-time UFP above most engineering polymers, §17.2) | formaldehyde above ~230 °C (below) | active ventilation to outdoors, without exception | continuous vent, not a timed cycle |
| **PVDF** | low at process temperature | HF only on overheat or decomposition (≥ ~315 °C, below) | reliable thermal-runaway protection; ventilation | — |
| **PPS-CF** | high (320–350 °C nozzle) | sulfur-bearing decomposition species (§18.1) | vented enclosure; outdoor exhaust preferred | vent to outdoors |
| **PEEK, PEKK, PEI** | very high (400 °C-class printing, §5.1) | temperature-driven UFP dominates | vented enclosure exhausted outdoors | vent to outdoors |

<sub><em>Table 5.1 — Per-polymer emissions quick reference, consolidating §5.1–5.3. The UFP tier tracks nozzle temperature per §5.1 and is a relative ranking, not a measured emission rate; VOC identities are the associations reported in the UL 2904 / NIOSH literature cited in §5.1 and Appendix D.4 (styrene for the styrenics, caprolactam for PA6-class nylons, lactide for PLA), and additive packages — CNT, FR, metal fills — shift the profile per §5.1. Filtration-cycle durations are the §5.2 material-conditional G-code template holds — illustrative values, not measured or validated clearance times; per §5.2, safe-to-open timing must be validated for the specific enclosure and process, and "none" marks the low-emitter tier rather than zero emissions.</em></sub>

**Solvent post-processing** introduces a separate hazard class. Acetone (the normal ABS/ASA smoothing solvent, and an aggressive HIPS surface-finishing solvent when used with care) is highly flammable with a low flash point; limonene (HIPS support loosening and finishing) is a Category 3 flammable liquid with a 45–48 °C flash point as well as a skin sensitizer (H317) and an aspiration hazard (H304), and its spent bath is H410 aquatic waste that must not go to drain (§10.4, D.6); dichloromethane (PCTG and PC dissolution) is toxic, regulated by OSHA as a potential occupational carcinogen (29 CFR 1910.1052), classified IARC 2A, and — under EPA's 2024 TSCA final rule — banned from US consumer sale (see Table 26.1). Treat solvent post-processing as a chemical handling operation: PPE, ventilation, ignition source control, secondary containment.

#### 5.4 End-of-life and recyclability

“Recyclable thermoplastic” in chemistry does not mean “recycled in practice.” PLA carries a credible composting story under industrial conditions; PETG and PCTG are polyesters — under the ASTM D7611 resin identification codes they typically fall under code 7 (“Other”), though some PETG products are marked code 1 — and are theoretically recyclable but curbside infrastructure rarely accepts them. ABS and PC are technically recyclable but practically downcycled. Filled grades (CF, GF, FR, ESD) are the hardest case, but not for the reason usually given: the additives do not stop the melt. Short-fiber thermoplastics remelt and re-extrude — a 2024 study compounded, extruded and printed waste polypropylene with waste carbon fiber across a 0–25 wt% loading series (D.6), and reclaimed fiber already reaches the market as filament feedstock (§27.3) — and what does not survive the loop is the property set: every pass shortens the fiber population further, moving more of it below the critical length that made it load-bearing (§29.1), and takes molecular weight out of the matrix, so reprocessed stock returns as a lower-stiffness, lower-strength compound rather than as itself. FR and ESD grades are limited at a different point. The additive package travels with the recyclate, so identity and regulatory status govern where the material may go rather than its melt behavior, and a conductive filler is a contaminant in any insulating stream it enters. Ahead of all of them sits collection and sorting: no consumer stream separates a fiber-filled spool from an unfilled one, and a compound whose loading the vendor never declared (§2.5) cannot be sorted by identity at all. Read filled grades as technically reprocessable, practically unrecycled, and never property-neutral on the way back.

A handful of vendors run genuine recycled-content programs — regrind PCTG, post-consumer polypropylene, recycled carbon-fiber feedstock, ocean-recovered PA6 — surveyed in procurement terms in §27.3. These are real progress; treat them as marginal improvements over virgin material rather than as license to print recklessly.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [Part II — PLA Family ›](FDM-Part-II-PLA-Family)

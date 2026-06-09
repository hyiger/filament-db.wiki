[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

## Part VIII — Specialty and high-performance

_Elastomers, niche engineering thermoplastics, sulfones and imides, the PAEK family, support_

_filaments, and biodegradable specialty resins. The polymers in this Part span the widest hardware_

_envelope in the volume — from Tier 1 TPU on any heated bed to Tier 4 PEEK that exceeds the 350 °C_

_/ 120 °C / 65 °C prosumer envelope this reference covers. Where a polymer is fundamentally out of_

_reach for consumer hardware, the chapter says so explicitly rather than pretending otherwise._

### 16. TPU, TPEE, PEBA, and foaming elastomers

Thermoplastic elastomers are the flexible-filament category in commercial FDM — polymers that combine rubber-like elasticity (200–700% elongation at break) with the meltability and recyclability of thermoplastics. **TPU** (thermoplastic polyurethane) dominates the consumer market on volume. **TPE** (thermoplastic elastomer) is an umbrella term covering TPU and several other block-copolymer elastomer chemistries. **TPEE** (thermoplastic polyester elastomer, sometimes COPE) is a polyester-based elastomer with higher heat and chemical resistance than TPU. **PEBA** (polyether block amide, marketed under the Arkema Pebax trade name) is a polyamide-based elastomer with the lowest density and best dynamic-flex performance in the family. **Foaming elastomers** (chemical-blowing-agent flexible filaments) are a separate functional category that reduces printed-part density by 30–50% and is covered in §16.7.

#### 16.1 Chemistry: hard segments and soft segments

Every commercial flexible filament is a block copolymer of alternating hard and soft segments. The hard segments provide mechanical strength, dimensional stability, and the upper service temperature; the soft segments provide elasticity. The chemistry of the hard segment is what distinguishes the four polymer families covered here.

**TPU** uses aromatic diisocyanate-extended urea or urethane linkages as hard segments, and polyester or polyether polyols as soft segments. Polyester-based TPU has better mechanical envelope, abrasion resistance, and oil resistance; polyether-based TPU has better hydrolytic stability and low-temperature flexibility. Filament TDSs rarely disclose which soft-segment chemistry is in the product.

**TPEE** (also called COPE — copolyester elastomer) uses semi-crystalline polyester hard segments and amorphous polyether soft segments. The crystalline hard segments produce higher heat resistance (continuous service to ~120 °C vs TPU's ~80 °C) and better creep resistance under sustained load, at the cost of narrower processing windows and more aggressive crystallization shrinkage. TPEE is the elastomer for parts that load mechanically while flexing at elevated temperature; TPU is the elastomer for everything else in that envelope.

**PEBA** combines polyamide hard segments (typically PA12, sometimes PA11 in the bio-sourced Pebax Rnew grades) with polyether soft segments (typically PTMG or PEG). The polyamide hard segments give PEBA exceptional dynamic-flex performance — among the lowest hysteresis loss per cycle of any commercial elastomer, which is why supercritical-foamed PEBA (Nike's ZoomX, introduced 2017) has dominated top-tier carbon-plate racing midsoles. It is not the universal midsole material, however: expanded TPU (Adidas Boost) remains in wide use, and recent premium foams also draw on supercritical EVA and 3 aliphatic TPU. PEBA's bulk density runs around 1.01–1.04 g/cm (near water density — the lowest of any commercial elastomer), giving it the highest stiffness-to-weight and toughness-to-weight envelopes in the elastomer family. The polyamide hard segments also extend the useful temperature range: PEBA stays flexible down to -40 °C and retains useful stiffness through 100–120 °C continuous service in the stiffer grades. The trade is cost — PEBA filament typically prices at 3–5× equivalent TPU.

#### 16.2 Shore hardness: the headline specification

Shore hardness on the A and D scales is the single most important specification on a flexible filament. The A scale measures soft elastomers (0–100); the D scale measures hard elastomers and rigid plastics (0–100). The scales overlap: Shore 90A is approximately equivalent to Shore 40D. Conventionally, TPU is quoted on the A scale until ~95A, then switches to the D scale at the rigid end; TPEE is quoted across the A and D scales depending on grade; PEBA is quoted almost exclusively on the D scale (Pebax grades run from 25D for the softest commercial product through 72D for the rigid end). Most filament hardness values cluster in well-known bands:

| **Shore** | **Typical feel** | **Print difficulty** | **Common applications** |
| --- | --- | --- | --- |
| **60A** | Soft rubber band; deforms easily under finger pressure | Very difficult; direct drive mandatory; very slow print speeds | Cosmetic grips, soft seals, anatomical models |
| **70A** | Soft tire tread; flexes substantially in hand | Difficult; direct drive strongly preferred | Vibration dampers, soft-touch overmolds, soft phone cases |
| **80A–85A / 25D–35D** | Medium rubber; comparable to a soft eraser | Moderate; direct drive preferred but Bowden possible | Flexible hinges, gaskets, watch bands, casters; soft PEBA running-shoe applications |
| **90A–95A / 40D–45D** | Firm rubber; harder than a typical eraser | Easier; Bowden setups print this range successfully | Drone tires, mechanical bumpers, durable phone cases — the consumer default |
| **60D–72D** | Hard plastic with slight flex; comparable to flexible PP | Easy; prints like a slightly rubbery rigid material | Living hinges, snap-fits with high cycle count, industrial bushings, rigid PEBA medical tubing |

_Table 16.1 — Shore hardness landscape for FDM elastomer filaments. The print-difficulty axis tracks hardness inversely: each 10-point drop on the A scale roughly doubles the printability challenge. Most consumer first-time flexible-filament users should start at 95A — softer materials demand hardware and skill that this hardness range does not require._

#### 16.3 Property envelope

Elastomer mechanical properties are dominated by Shore hardness and base polymer chemistry. The values below are representative ranges; individual filaments vary within each band.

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

_Table 16.2 — Elastomer property envelope by family. The PEBA column is the high-performance reference point: low density, broad temperature range, exceptional dynamic flex, excellent hydrolytic stability. For applications where weight, dynamic-flex performance, or wet-service durability matter, PEBA outperforms TPU enough to justify the cost premium; for everything else, TPU is the practical default._

#### 16.4 Print process: the filament-buckling problem

Flexible filaments push the limits of FDM hardware in a way that rigid materials do not. The extruder gear advances filament into the hotend; the filament must resist the back-pressure created by melt flow through the nozzle. Rigid filament does this easily — the filament column is stiffer than the back-pressure. Flexible filament does not: above some critical back-pressure (which depends on the Shore hardness, the filament path geometry, the nozzle restriction, and the print speed), the filament buckles inside the filament path between the extruder gear and the hotend entry, producing under-extrusion or a jammed extruder.

The engineering response is to constrain the filament path. Direct-drive extruders mounted on the toolhead — where the filament traverses ~30–50 mm from gear to nozzle melt zone — print 85A and softer reliably. Bowden-tube extruders with ~500–800 mm of PTFE tubing between gear and hotend struggle with anything softer than 95A. Constrained-path extruders — direct-drive designs that physically constrain the filament between rollers or in a rigid channel all the way to the nozzle entry — print 70A and softer. Single-material multi-extruder hardware that shares one nozzle across several filament feeds typically uses Bowden-style routing between buffer and toolhead, which restricts those systems to 95A and harder TPU unless the vendor specifies otherwise.

**PEBA prints more forgivingly than TPU at equivalent Shore hardness.** The polyamide hard segments give PEBA filament a stiffer un-melted column than TPU at the same Shore reading, which reduces buckling under back-pressure. A PEBA 40D filament (~90A equivalent) prints reliably on Bowden hardware where a TPU 90A filament would buckle. This is operationally significant for multi-extruder systems with longer filament paths.

Print speed compounds the back-pressure constraint. A flexible filament that prints reliably at 20 mm/s may buckle at 40 mm/s under otherwise-identical conditions because the higher volumetric flow demands a higher melt back-pressure. The first calibration step on any new flexible filament is max volumetric flow at 3 3 3 the target nozzle temperature — typically 4–6 mm /s for softer grades, 6–10 mm /s for 95A, up to 12 mm /s for the harder 60D–72D grades. Start lower and walk up.

#### 16.5 Bed adhesion: the over-grip problem

TPU, TPEE, and PEBA all adhere strongly to smooth PEI surfaces — strongly enough to damage the spring-steel sheet on removal of large or geometrically complex prints. The same over-grip problem documented for PC and PETG, amplified because elastomer surfaces deform during removal and create additional stress on the sheet. The standard mitigations apply: glue-stick release layer, PVP coating, dedicated build sheets engineered for elastomers, or substantially lower bed temperatures to reduce grip. Textured PEI grips less aggressively and is the practical default for routine TPU work; smooth PEI with a glue-stick release is appropriate for parts that need a glossy first-layer surface. CryoGrip Glacier is also documented as a successful cold-release surface for TPU; bed temperature 40–50 °C with no adhesive is the typical workflow. PEBA adheres less aggressively than TPU to PEI and typically releases cleanly without adhesive aids at 50–60 °C bed temperature — one of several ease-of-use advantages PEBA carries over TPU in production work.

#### 16.6 Drying

TPU is moderately hygroscopic — typical saturation 0.3–0.8%, less than polyamides but more than polyesters. Moisture symptoms are characteristic and immediately recognizable: visible steam bubbles emerging from the nozzle tip during extrusion, audible popping in the melt zone, severe surface roughness on the printed bead, and substantial strength loss in the printed part. The Part I §3.5 drying table specifies TPU/TPE at 50–65 °C for 4–6 h, with the strong caveat that the upper temperature must stay below the Vicat softening point of the specific filament — softer grades (60A, 70A) deform irreversibly above 55 °C and spool layers can fuse together inside a hot dryer. Bed-style filament dryers running at 50 °C are safe for all grades; convection ovens require careful temperature monitoring on the soft-grade filaments.

TPEE has lower moisture sensitivity than TPU but the same surface-quality symptoms when wet. Drying at 65–75 °C for 6–8 h is standard. **PEBA is the most hygroscopic elastomer in this chapter** by virtue of its polyamide hard segments — which carry the same amide-group moisture behavior as the aliphatic nylons of Chapter 13. Saturation absorption runs 1–2% depending on the grade. Drying at 70–80 °C for 6–8 h is the standard before serious prints; dry-box storage during printing is essentially mandatory for opened spools. The higher safe drying temperature relative to TPU reflects PEBA's higher service temperature.

#### 16.7 Foaming elastomers

Foaming filaments use chemical blowing agents — additives that release gas (typically CO or N ) at 2 2 elevated nozzle temperatures — to produce extruded beads with internal microvoid structure. The result is a printed part with 30–50% density reduction, softer feel even at equivalent base-polymer hardness, improved acoustic absorption, and reduced thermal conductivity. The foaming PLA category (colorFabb LW-PLA and equivalents) is the volume leader and is covered in Chapter 6. The foaming-elastomer category is smaller but functionally distinct: combining elastomer elasticity with foam compressibility produces a cushioning material with properties no rigid foaming filament can match.

**The foaming mechanism is nozzle-temperature-driven.** Below an activation threshold (typically 225–240 °C, vendor-specific), the blowing agent is dormant and the filament extrudes at its nominal density. Above the threshold, the agent decomposes and the foaming begins; foam expansion ratio increases with nozzle temperature up to a saturation point. The operational consequence: **print parameters must be calibrated against the foaming response, not just for surface quality**. A filament that extrudes at 1.0 effective flow rate at 220 °C may extrude at 0.5 effective flow rate at 250 °C because the same volume of solid filament has expanded into twice as much bead volume. Vendor-published process windows specify the target foaming temperature; the slicer flow rate (typically encoded as extrusion multiplier in the 0.5–0.7 range, vs the 1.0 baseline) compensates for the expansion.

**Foaming-elastomer brand landscape.** Siraya Tech is among the most visible suppliers in the consumer-accessible foaming-elastomer niche, with foaming TPU products engineered for footwear midsoles, custom-fit cushioning inserts, vibration-damping mounts, and orthotic applications. The Siraya Tech foaming line spans both rigid (foaming PLA, marketed under names like Mushroom for the PLA base) and elastomer (foaming TPU) base polymers; the elastomer products are the relevant ones for this chapter. Pricing runs 1.5–2× equivalent unfilled TPU. Specialty European and Asian vendors carry foaming-TPU SKUs at industrial-tier pricing for footwear-prototype applications. **Application fit:** foaming elastomers are the right choice when the part will see cyclic compression loading (running-shoe midsoles are the canonical application), when reduced weight at retained softness matters, or when acoustic damping is a design goal. Avoid foaming elastomers when dimensional precision matters (the expansion ratio drifts per-spool and per-batch enough that mating-surface tolerances are challenging) or when sustained static compression is the load mode (foamed elastomers take a compression set faster than the equivalent unfoamed base material).

#### 16.8 Brand landscape

The flexible-filament market segments by Shore hardness, by base polymer chemistry, and by the price/performance tier. Most major filament manufacturers offer at least one TPU product; specialty elastomer brands (NinjaTek, Recreus) compete on the soft end where general-purpose vendors struggle. PEBA filament is available from a smaller set of specialty vendors. Foaming elastomers are essentially a single-supplier consumer market.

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
| **Specialty TPEE** | 3DXTech CarbonX TPC; Polymaker PolyFlex TPU95-HF | TPEE products at the consumer tier are sparse; the named products are the most accessible |

_Table 16.3 — Elastomer brand landscape (early 2026). The Recreus FilaFlex 60A product is essentially the only consumer access to printable Shore 60A elastomer in the FDM market — printing it successfully requires a constrained-path extruder and substantial hardware investment beyond general-purpose printers. NinjaTek and Polymaker dominate the 85A–95A consumer mainstream. 3DXTech CarbonX PEBA and Forward AM Ultrafuse PEBA are the consumer-tier entry points for polyamide-block elastomer; Siraya Tech's foaming-TPU products are the consumer-tier reference for foaming elastomer applications._

#### 16.9 Application fit

**Choose TPU when:** the part requires flexibility, vibration damping, or rubber-like compression behavior at room temperature; abrasion resistance matters (TPU outperforms most other elastomers); the application sees brief exposure to oils or aliphatic solvents (polyester-based TPU resists these well, polyether-based less so); cost is constrained and the application tolerates the 80 °C continuous-service ceiling.

**Choose TPEE when:** the elastomer will see continuous service above 80 °C (engine-bay grommets, high-temperature gaskets, oven-adjacent dampers); creep resistance under sustained load matters more than maximum elongation; oil and fuel exposure is in scope (TPEE outperforms TPU on both).

**Choose PEBA when:** dynamic flex performance is the binding constraint (athletic footwear midsoles, sporting equipment, repeated-cycle mechanical springs); the part will see uncontrolled humidity in service (PEBA's hydrolytic stability substantially exceeds TPU's); low density matters (PEBA has the lowest density of any commercial elastomer); the temperature range extends from below freezing through 100 °C continuous; cost is justified by performance.

**Choose a foaming elastomer when:** the design goal is cushioning under cyclic compression (footwear midsoles are the canonical case); reduced weight at retained softness matters; acoustic damping is part of the application; dimensional precision is not the binding constraint (per-spool foaming expansion drift makes tight-tolerance mating surfaces challenging).

**Avoid elastomer filaments when:** the part needs precise dimensional tolerance (elastomers print with looser dimensional control than rigid polymers); multi-material printing with rigid filaments is required and the rigid material's process temperature exceeds the elastomer's Vicat point; the design loads the elastomer in compression with no relief geometry (elastomer compression set is 15–50% and degrades the application over time).

### 17. PMMA, POM, PVDF

Three engineering thermoplastics that share a hardware tier (Tier 2 to low Tier 3) but address distinct application axes. PMMA is the optical-clarity polymer with limited heat resistance and brittle behavior. POM (acetal, also marketed as Delrin-class) is the low-friction wear engineering polymer with serious processing hazards. PVDF (Kynar-class) is the fluoropolymer for chemical-resistance applications, with hydrogen fluoride release as a hazard above 300 °C. All three have small commercial filament markets relative to the commodity polymers, and procurement is concentrated among a handful of specialty vendors.

#### 17.1 PMMA (acrylic)

Polymethyl methacrylate — acrylic — is the optical-clarity engineering polymer. Amorphous, T ~80–110 °C, g tensile strength 60–75 MPa, modulus 3.0–3.5 GPa, transparent in clear grades with light transmittance comparable to glass (~90%). The polymer that windows and aquariums are made of when not made of glass. UV-stable for years of outdoor service without degradation — PMMA's open-air durability is substantially better than PC, PETG, or PCTG.

**Printability is the binding constraint.** PMMA is brittle, thermally sensitive (the part shrinks and stresses develop during the rapid cooling of FDM layers), and cracks readily during cooling on parts with sharp internal angles or thick-to-thin section transitions. Vendor process windows typically specify nozzle 240–270 °C, bed 100–110 °C, an enclosed chamber (40–55 °C ambient minimum), and explicitly slow first-layer printing to minimize residual stress. Part cooling is set to zero or near-zero — fan cooling exacerbates thermal stress on PMMA and is the most common failure mode for first-time printing of the material.

**Brand landscape.** PMMA filaments are sparse. Fillamentum PMMA (Czech European-market specialist) is one of the most accessible products with a published TDS reporting tensile 70 MPa, modulus 3.3 GPa, T<sub>g</sub> 80 °C, HDT 94 °C. Spectrum offers a PMMA product on a similar TDS envelope. 3D-Fuel and a handful of regional European vendors carry PMMA SKUs. The polymer is rare enough in commercial FDM that it does not have a community-converged calibration baseline; per-spool testing on the actual machine is the norm.

**Application fit.** Choose PMMA when optical clarity matters, the part will see outdoor UV exposure, and impact loading is not in scope (acrylic is brittle and shatters rather than deforming). Avoid PMMA when impact toughness matters (PETG, PCTG, or PC blend are better choices), when service exceeds 70 °C continuous (T ceiling), or when the print geometry has sharp internal angles where thermal stress will g concentrate.

#### 17.2 POM (acetal / Delrin-class)

Polyoxymethylene — acetal, sometimes marketed as Delrin-class after DuPont's Delrin trade name — is the engineering thermoplastic for low-friction wear applications. Semi-crystalline, T ~165–180 °C, T ~-60 °C m g (well below room temperature, which is why POM is stiff at room temp but tough across the operating range), tensile strength 65–75 MPa, modulus 2.5–3.0 GPa, low coefficient of friction against itself and against most metals, excellent fatigue resistance under cyclic load. The engineering choice for printed gears, cams, sliding mechanisms, low-friction bushings, valves, and any moving mechanical part where wear is the failure mode.

**Two serious printing problems.** The first is bed adhesion. POM has low surface energy — similar to polypropylene — and does not stick to PEI, glass, or powder-coated steel by chemical means. The community-tested approaches are dedicated POM-coated build sheets (limited commercial availability), glue-stick on glass with elevated bed temperature, or Magigoo PA (which works moderately for POM despite being formulated for polyamide). Warping is severe on parts over ~60 mm; brim is mandatory.

The second problem is a real safety hazard. **POM can release formaldehyde at elevated processing temperatures.** Multiple SDSs warn of heavy formaldehyde fuming above 230 °C, with the rate increasing dramatically near the polymer's decomposition point. Print POM with active ventilation without exception — vented enclosures connected to outdoor exhaust are the engineering standard. The vented-enclosure recommendation also reduces the ultrafine-particle exposure documented for POM, which is higher than most other engineering thermoplastics on a per-unit-print-time basis. POM is the polymer in this volume where the printing-emission section of Chapter 5 is most operationally relevant; review §5.3 before running POM in occupied space.

**Brand landscape.** Gizmo Dorks Acetal, 3D-Fuel POM, and a few regional specialty vendors offer POM filament. Polymaker has tested POM but does not currently ship a production product. The mechanical envelope is consistent across brands; the printability is consistent across brands too (challenging on every platform tested).

**Application fit.** Choose POM when wear, low friction, fatigue resistance, or dimensional stability under cyclic load are the binding constraints; the printed surface acts as a moving interface; or the part loads at temperatures where polyamides would absorb moisture and lose stiffness. Avoid POM when bonding to other parts is required (POM does not adhesive-bond reliably; mechanical fastening is the only consistent approach); when active ventilation is not available; when the part is small and cosmetic and cheaper materials would serve.

#### 17.3 PVDF (Kynar-class)

Polyvinylidene fluoride — PVDF, marketed under the Arkema Kynar trade name as the most-recognized commercial grade — is a fluoropolymer with chemical resistance approaching PTFE and substantially better mechanical properties than PTFE in FDM-printable form. Semi-crystalline, T 165–175 °C, T ~-35 °C, 3m g tensile strength 35–50 MPa, modulus 1.5–2.5 GPa, density 1.75–1.80 g/cm (the highest density of any filament in this volume). UV-stable, weatherable, resistant to most acids and acid mixtures, halogens, halogenated solvents, hydrocarbons, and oxidants — but only to weak bases: PVDF is generally serviceable up to roughly pH 12 (homopolymer) or pH 13.5 (Kynar Flex copolymer), and strong caustic above that attacks it. Used in chemical-process equipment, pump components, electronics housings in corrosive environments, and high-purity applications.

**Hydrogen fluoride evolution is the principal thermal hazard.** PVDF begins to release HF as it degrades — Arkema's Kynar data places the onset around 315 °C, with generation rising sharply by roughly 370 °C rather than switching on at a single point. PVDF processes at 230–250 °C in normal printing, leaving a working margin below that onset, but overheated nozzles, runaway thermal events, and stuck thermistors can drive temperatures into the degradation range. The operational practice is to use a hotend with reliable thermal monitoring and runaway protection, an all-metal hotend without PTFE liners (PTFE itself degrades in a comparable range), and active ventilation. PTFE tubing in the cold-end filament path is acceptable; PTFE-lined hotends are not. Treat the polymer's own SDS as the authority on its specific degradation onset and recommended processing ceiling.

**Print process.** Nozzle 230–250 °C, bed 90–110 °C, brass nozzle acceptable for unfilled PVDF (no fiber loading), enclosed chamber recommended primarily for warp control rather than chamber temperature. PVDF has good bed adhesion to smooth PEI (no over-grip problem; releases cleanly on cool-down). Drying is generally not required for routine applications — moisture absorption is low (<0.05%) — but engineering-tier applications dry at 80 °C for 4–6 h before serious prints as a baseline discipline.

**Brand landscape.** 3DXTech FluorX PVDF is one of the most widely available consumer-tier products, with a published TDS and a developed support channel. Specialty European vendors carry PVDF SKUs at

industrial-tier pricing. PVDF filament costs run $100–200/kg — the price reflects both the polymer cost and the small market size. **Application fit:** Choose PVDF when chemical resistance to acids, bases, or hydrocarbons is the binding constraint — most acids, halogenated solvents, and hydrocarbons, plus weak bases within PVDF's pH ceiling — and ABS or PETG are not adequate; UV stability over years of outdoor service is required; the application is electronics in a corrosive environment. Avoid PVDF for general-purpose engineering work where PC blend, PA6-CF, or PETG would serve at one-fifth the cost.

### 18. PPS, PSU, PPSU, PEI

Four high-temperature engineering polymers that share a hardware tier — Tier 3/Tier 4 boundary hardware (nozzle 300–350 °C, bed 110–150 °C, active chamber ‡65 °C) is mandatory for any of them. The bed and nozzle demands here reach past the §4 Tier 3 envelope (bed £120 °C), so a fully Tier 3 machine is the practical minimum only for the lower-temperature grades; full Tier 4 (nozzle 380–420 °C, chamber ‡85 °C) is required for unfilled PEI and the high-end PSU/PPSU grades. The polymers themselves have nearly nothing else in common: PPS is semi-crystalline with chemical resistance that approaches PEEK at substantially lower processing temperatures; PSU and PPSU are amorphous sulfone polymers with hydrolytic stability and steam-sterilization compatibility; PEI is amorphous with one of the highest glass transitions of any amorphous polymer reaching commercial filament form (217 °C — above PSU, though just under PPSU) and intrinsic flame retardance.

**Consumer accessibility note.** Open-spool filament for this polymer family is concentrated in CF-reinforced PPS and PEI products. Unfilled PSU and PPSU are essentially absent from the consumer market — the resin is available industrially but no major filament manufacturer ships a consumer SKU as of early 2026. Unfilled PEI (ULTEM 9085, ULTEM 1010) is available primarily through sealed-cartridge industrial ecosystems (out of scope per Part I §1.2). The consumer-accessible products in this chapter are PPS-CF (multiple brands), CF-reinforced PEI (limited), and limited experimental PSU/PPSU offerings.

#### 18.1 PPS (polyphenylene sulfide)

PPS is an aromatic engineering polymer with continuous-service temperature above 200 °C, chemical resistance to virtually every common solvent and acid below 200 °C, intrinsic flame retardance to UL94 V-0 without additives, and low moisture absorption. Semi-crystalline, T ~280 °C, T ~90 °C, tensile strength m g 90–110 MPa (filled grades), modulus roughly 5–12 GPa for printed CF-filled grades (the 10%-CF consumer filaments sit near the bottom of that band — Polymaker Fiberon PPS-CF10 reports about 5 GPa from printed specimens — while higher-CF compounds reach into the low teens), HDT @ 1.8 MPa above 130 °C. The polymer for parts that load mechanically at 150–200 °C continuous, see fuels or oils, or require flame retardance without halogenated additives.

**The CF-filled grades are essentially the entire consumer market.** Unfilled PPS is challenging to print because the rapid cooling between deposited layers below the polymer's crystallization-onset temperature (~120 °C, requiring chamber temperatures at the very top of Tier 3) produces inconsistent crystallinity that compromises mechanical performance. Carbon-fiber reinforcement at 10–20 wt% suppresses the crystallization shrinkage, gives the matte black surface characteristic of CF-filled polymers, and produces a printable engineering filament. Hardened nozzles are mandatory; the abrasion combines CF wear with PPS-specific tooling wear from the aromatic backbone.

**Print process.** Nozzle 320–350 °C, bed 110–120 °C, active chamber 55–65 °C, hardened steel nozzle (PCD preferred for production), drying 80–110 °C for 6–8 h. Bed adhesion: G10 garolite is the engineering default; Magigoo PA also works. PPS-CF prints reliably on Tier 3 hardware at the upper end of the chamber-temperature range; below 50 °C chamber, interlayer adhesion falls off above ~80 mm Z-height. Annealing at 200 °C for 2–4 h with packed-sand support is recommended for parts that will load at high temperatures; the annealed crystallinity holds the heat envelope.

**Brand landscape.** Bambu Lab PPS-CF (mid-2024 launch), Polymaker Fiberon PPS-CF10 (10% CF loading documented), Flashforge PPS-CF (LUVOCOM compound), 3DXTech CarbonX PPS+CF, and Raise3D Industrial PPS-CF are among the more widely available consumer-accessible products. Pricing runs $150–280/kg. Polymaker and 3DXTech publish the most detailed TDS data; the Bambu product is the most

visible by community adoption. PPS-CF is the right answer when the application loads above 150 °C continuous and PPA-CF (Chapter 14) is not enough.

#### 18.2 PSU (polysulfone) and PPSU (polyphenylsulfone)

Polysulfone (PSU) and polyphenylsulfone (PPSU) are amorphous engineering polymers in the sulfone family — characterized by the sulfone linkage (–SO –) in the polymer backbone. Both have very high T 2 g (PSU ~185 °C, PPSU ~220 °C), exceptional hydrolytic stability (PPSU can survive repeated steam-autoclave cycles indefinitely), and transparent or amber-tinted optical appearance. The polymers behind medical instruments, aircraft cabin parts, and high-temperature plumbing fittings in industrial-scale manufacturing.

**Process requirements push above the prosumer envelope.** PSU prints at 350–400 °C nozzle, 140–155 °C bed, 65 °C chamber minimum. PPSU prints at 370–410 °C nozzle, 140–155 °C bed, 65 °C chamber. Both numbers cross the upper edge of the Tier 3 envelope this volume defines (350 °C nozzle, 120 °C bed, 65 °C chamber). Consumer hardware that nominally reaches those temperatures often does so unstably; reliable PSU/PPSU printing demands hardware that is also out of scope here. The polymer is in this chapter because it exists in the commercial filament market and consumers ask about it, not because it's a practical choice for prosumer FDM.

**Brand landscape.** 3DXTech ThermaX PSU and ThermaX PPSU are the consumer-accessible products; pricing $250–500/kg. The realistic procurement path for PSU/PPSU parts is industrial outsourcing or sealed-cartridge industrial printers — both outside this volume's scope. For consumer users encountering an application that calls for PSU or PPSU, the practical alternatives are PPS-CF (for the heat envelope) or PC blend with FR additives (for the autoclave-resistance niche without the heat ceiling).

#### 18.3 PEI (polyetherimide / ULTEM-class)

Polyetherimide is an amorphous high-temperature polymer best known under the SABIC ULTEM trade name — ULTEM 9085 and ULTEM 1010 are the two dominant grades in industrial FDM. Tensile strength 85–105 MPa, modulus 3.0–3.5 GPa, T 215–220 °C, HDT @ 1.8 MPa 170–200 °C, intrinsic flame g retardance to UL94 V-0, very low smoke emission during combustion (the characteristic that drives PEI's aerospace and rail-vehicle adoption). Amorphous, so no crystallization-related dimensional behavior to manage — printed parts are dimensionally consistent.

**Process requirements are firmly Tier 4.** PEI prints at 370–420 °C nozzle, 140–155 °C bed, 85 °C minimum chamber. Drying at 130–150 °C for 4–6 h is mandatory — moisture at print temperatures of 400 °C produces catastrophic flashing inside the melt zone. Hardware capable of these temperatures stably exists but is not consumer-tier.

**Consumer accessibility.** Open-spool PEI filament accessible to hobbyist users is limited to CF-reinforced grades from 3DXTech (ThermaX PEI 9085 CF, ThermaX PEI 1010 CF) and a few specialty vendors. Unfilled PEI 9085 and PEI 1010 are dominated by sealed-cartridge industrial ecosystems (out of scope). For applications that require true PEI performance (UL94 V-0 with high heat envelope, aerospace certifications, low-smoke combustion), the practical procurement path for consumer users is industrial outsourcing rather than in-house printing. PEI is in this volume primarily for context and to set the boundary of what prosumer FDM can and cannot reach.

#### 18.4 Consolidated comparison

| **Polymer** | **Crystallinity** | **T<sub>g</sub>(°C)** | **Continuous service (°C)** | **Nozzle (°C)** | **Consumer access** |
| --- | --- | --- | --- | --- | --- |
| **PPS-CF** | Semi-crystalline | 90 | 180–200 | 320–350 | Mainstream consumer; multiple brands |
| **PSU** | Amorphous | 185 | 150–170 | 350–400 | Specialty only (3DXTech); above prosumer envelope |
| **PPSU** | Amorphous | 220 | 180–200 | 370–410 | Specialty only (3DXTech); above prosumer envelope |
| **PEI 9085-CF** | Amorphous | 186 | 170 | 350–390 | Specialty (3DXTech); top of Tier 3 |
| **PEI 1010-CF** | Amorphous | 217 | 200 | 370–420 | Specialty (3DXTech); Tier 4 hardware required |
| **PEI unfilled** | Amorphous | 217 | 200 | 370–420 | Sealed-cartridge industrial only — out of scope |

_Table 18.1 — High-temperature engineering polymer family at a glance. PPS-CF is the only polymer in this group that prints reliably on Tier 3 prosumer hardware; everything else either requires Tier 4 hardware or is locked to industrial-cartridge ecosystems. For consumer users with applications in this thermal envelope, PPS-CF is the practical engineering answer; PEI and the sulfones are aspirational unless industrial hardware or outsourcing is on the procurement path._

### 19. PAEK family (PEEK, PEKK)

The polyaryletherketone (PAEK) family is the apex of FDM thermoplastics: continuous-service temperatures of 250 °C, mechanical properties that rival cast aluminum at about half the density, chemical resistance approaching PTFE, and — in implant-grade resin formulations — a biocompatibility record behind decades of cleared medical devices. PEEK (polyetheretherketone) is the volume leader; PEKK (polyetherketoneketone) exists in amorphous and semi-crystalline variants with somewhat lower T . The m polymer family is engineering metal-replacement in aerospace, automotive, oil-and-gas, and medical applications.

**This chapter exists to bound the volume's scope rather than enable consumer PAEK printing.** PAEK processing requires nozzle 380–440 °C, bed 140–155 °C, active chamber ‡85 °C, drying at 120–130 °C, and post-print annealing for crystallinity. Every line item exceeds the Tier 3 prosumer envelope this volume covers. Consumer-tier FDM hardware labeled as PEEK-capable typically reaches the nozzle temperature briefly and unstably, lacks the active chamber that PEEK crystallinity demands, and produces parts whose mechanical performance is a fraction of the industrial standard. Consumer PAEK printing is possible on small parts with substantial caveats; reliable PAEK printing is not. Hobbyists who need PEEK parts almost universally find industrial outsourcing the practical procurement path.

#### 19.1 PEEK (polyetheretherketone)

Semi-crystalline. T 143 °C, T 343 °C, tensile strength 90–100 MPa (unfilled), 130–170 MPa (CF-filled), g m modulus 3.5–4.0 GPa unfilled and up to 12–15 GPa for CF-filled grades, continuous service temperature 240–250 °C. The polymer chemistry has been industrially mature since the 1970s; the FDM-specific compounding (filament-grade resin processing, diameter tolerance, moisture protection) is a more recent development.

**Crystallinity is the dominant printed-part variable.** Rapid cooling during FDM deposition produces partially amorphous PEEK with mechanical performance well below the resin spec. Active chamber temperatures of 150–200 °C during printing — industrial-tier territory — produce semi-crystalline parts with the full PEEK envelope. Chamber temperatures of 85–110 °C (the consumer Tier 3 upper bound) produce intermediate results that still require post-print annealing (140–200 °C for 2–4 hours) to develop full crystallinity. The annealing step shrinks the part 1–3% and can warp thin walls.

#### 19.2 PEKK (polyetherketoneketone)

PEKK is a PAEK family member differentiated by molecular structure — a different ratio of ether linkages to ketone linkages along the backbone. Commercial PEKK exists in two principal variants: PEKK-A (amorphous, T ~165 °C, no T , processes amorphously and stays amorphous) and semi-crystalline PEKK g m (T ~165 °C, T ~310–340 °C depending on grade, develops crystallinity on cooling and during annealing). g m Amorphous PEKK processes more easily than PEEK because it does not require active chamber crystallization; semi-crystalline PEKK behaves similarly to PEEK in printing. PEKK is the practical PAEK-family choice for printers that cannot reach PEEK's process temperatures stably.

#### 19.3 Consumer accessibility and brand landscape

Open-spool PAEK filament accessible to hobbyist users clusters around a small set of specialty vendors:

| **Brand** | **Products** | **Notes** |
| --- | --- | --- |
| **3DXTech** | ThermaX PEEK; ThermaX PEEK-CF; ThermaX PEKK-A; ThermaX PEKK-CF | The US specialty leader for consumer-accessible PAEK; ISO 9001; comprehensive published TDS; pricing $300–500/kg |
| **Polymaker** | PolyMide PA12-CF Pro (positioned as PEEK alternative) | Polymaker does not currently ship a true PAEK product; targets the application space with reinforced polyamide |
| **Flashforge / specialty Asian** | PEEK / PEEK-CF (limited) | Available but TDS documentation thin; pricing competitive but mechanical envelope variable |
| **Generic Chinese specialty** | PEEK / PEEK-CF | Budget tier with substantial quality variance; mechanical envelope below specialty leaders; appropriate for prototyping only |

_Table 19.1 — Consumer-accessible PAEK filaments. The realistic procurement path for hobbyist PAEK applications is 3DXTech ThermaX PEEK-CF or PEKK-CF on hardware that meets the Tier 4 envelope. Sealed-cartridge industrial PAEK ecosystems (Stratasys F900 with PEKK, industrial Roboze with PEEK) are out of scope. Treat consumer PAEK as a niche specialty filament accessible only to users who have invested in the supporting hardware tier._

#### 19.4 Application fit

**Choose PEEK when:** the application requires continuous service above 200 °C with full mechanical performance; the part will be made from an implant- or medical-grade PEEK resin through a qualified, validated process where biocompatibility is a requirement; chemical resistance and thermal endurance together exceed what PPS-CF can deliver; and the supporting hardware tier is available. **Choose PEKK when:** the application tolerates PEKK's slightly lower thermal envelope (typical 220–240 °C continuous vs PEEK's 250 °C); amorphous PEKK-A is acceptable because post-print crystallization is operationally difficult; cost reduction over PEEK is meaningful.

**A caution on medical and implant claims.** PEEK's biocompatibility record belongs to specific implant-grade resin grades used in cleared, validated device workflows — not to PEEK filament generically. The first FDA-cleared 3D-printed PEEK implant was cleared as a complete system: a named implant-grade resin, a specified printer, defined modeling software, and a pre-validated production process, with full lot traceability and post-build testing. Regulatory clearance attaches to that device and process, and is granted device-by-device. A part printed from ordinary PEEK filament on prosumer hardware is not an implant and carries no biocompatibility status; treat any medical-contact use as requiring its own qualification against the relevant standards (e.g. ISO 10993) and regulatory pathway.

**For most consumer users:** PPS-CF (Chapter 18), PPA-CF (Chapter 14), or PA6-CF (Chapter 13) almost certainly meets the application requirement at a fraction of the cost and process discipline. The PAEK family is the right answer when the application requirement is genuinely above what those polymers can deliver, and that boundary is high: continuous service above 200 °C, autoclave compatibility, certain biocompatibility certifications. Below that boundary, choosing PAEK is over-engineering.

### 20. Soluble support polymers (PVA, BVOH, proprietary)

Soluble support filaments enable internal geometries and overhangs that breakaway supports cannot reach: enclosed cavities, undercut features, trapped overhangs, and parts where surface finish in the support-contact area must be smooth. The supports are printed alongside the model in dual-extruder or single-extruder multi-material configurations, then dissolved away in a water bath after printing. Two principal chemistries dominate the consumer market — PVA (polyvinyl alcohol) and BVOH (butenediol vinyl alcohol copolymer) — with several proprietary alternatives for specific applications.

#### 20.1 PVA (polyvinyl alcohol)

PVA is the original FDM soluble-support material. Water-soluble at room temperature, hydrophilic by design. The polymer dissolves slowly in cold water (hours for small parts, overnight for larger), faster in warm water (40–60 °C), and very fast with mechanical agitation. Print at 195–220 °C nozzle, 50–65 °C bed, very low part-cooling fan, brass nozzle acceptable. Compatible with PLA primarily (matched temperature window) and with PETG in some configurations.

**Hygroscopic by design and aggressive about it.** PVA absorbs moisture rapidly from ambient air — a spool stored at 50% relative humidity for a few days can pick up enough moisture to clog the nozzle on first use. The polymer's water-solubility translates directly to its moisture-uptake behavior. Active filament drying (45–60 °C for 8–12 h) before every print is mandatory; printing directly from a heated dry box is the standard production workflow. PVA stored in ambient air for weeks is functionally ruined for printing — the moisture content does not fully reverse with normal drying.

#### 20.2 BVOH (butenediol vinyl alcohol copolymer)

BVOH is a more recent soluble support chemistry — a copolymer of butenediol and vinyl alcohol. The butenediol units improve thermal stability over pure PVA, raise the practical print temperature window to 200–225 °C, and (most importantly) improve compatibility with PETG and ABS where pure PVA fails because of temperature mismatch. BVOH dissolves faster in water than PVA and produces less swelling during dissolution, which is meaningful for delicate internal geometries that PVA's volumetric expansion would damage.

**BVOH is the engineering upgrade.** Where PVA paired only with PLA reliably, BVOH pairs with PLA, PETG, ABS, and (with careful chamber temperature management) some nylons. Price runs 2–3× pure PVA. For dedicated multi-material work, BVOH is the practical default; PVA remains the cost-conscious choice for PLA-only soluble-support applications.

#### 20.3 Brand landscape

| **Brand** | **Product** | **Class** | **Notes** |
| --- | --- | --- | --- |
| **Polymaker** | PolyDissolve S1 | BVOH-class | High-performance soluble support; compatible with PLA, PETG, ABS, ASA, TPU; mainstream consumer pricing |
| **eSun** | eSun PVA | PVA | Budget tier; PLA pairing; significant brand-to-brand variance in moisture sensitivity |
| **Verbatim** | Primalloy PVA, BVOH | Both | European mainstream; well-documented TDS data; PLA and PETG compatible |
| **FormFutura** | Atlas Support | PVA-class | European specialty; multi-material PLA workflow focus |
| **Specialty break-away** | PolySupport (Polymaker), Bambu Support W | Mechanical breakaway | Not soluble; mechanical removal; suitable when soluble supports are not available or compatibility is the issue |

_Table 20.1 — Soluble and breakaway support filament landscape. The Polymaker PolyDissolve S1 product is the consumer-tier default for BVOH-class soluble supports; the eSun PVA is the consumer-tier default for budget PLA-only workflows. Cross-brand soluble-support substitution is not free — the dissolution kinetics, the swelling behavior, and the moisture sensitivity vary substantially even within the same nominal chemistry._

#### 20.4 Multi-material workflow considerations

Soluble supports require dual-extruder, IDEX, or single-nozzle multi-material hardware. Single-nozzle systems that share the melt zone between model and support filaments introduce a purge requirement at 3 every filament transition — typically 50–200 mm of purge per swap. Soluble support workflows can generate purge-tower volumes that exceed the model volume on small parts, which is the principal cost-of-printing argument against soluble supports for casual users. Dual-hotend and IDEX systems do not have this purge tax but introduce mechanical complexity in the toolhead.

**Dissolution workflow.** Submerge the printed part in warm tap water (40–60 °C) with gentle agitation. Small parts dissolve in 1–4 hours; large parts overnight. Mechanical removal of bulk support material before dissolution accelerates the process significantly — peel away accessible support, then submerge for the trapped interior. Used dissolution water can be disposed of via household drains (PVA and BVOH are not regulated wastes), though prolonged dissolution will load the water with polymer to the point that refresh is needed.

### 21. Niche biodegradables (PHA, PCL, PVB)

Three polymers that share a positioning — biodegradable or solvent-finishable specialty filaments outside the commodity mainstream — without sharing chemistry, applications, or process windows. PHA (polyhydroxyalkanoate) is a bacterially fermented polyester used as a PLA toughness modifier and as a standalone biodegradable filament. PCL (polycaprolactone) is a low-melting polymer used in medical and orthotic applications because it can be post-formed in warm water. PVB (polyvinyl butyral) is an isopropyl alcohol-smoothable filament for cosmetic prints. None are mainstream; each has a specific application niche where it is the right answer.

#### 21.1 PHA and PLA/PHA blends

Polyhydroxyalkanoate is a family of polyesters produced by bacterial fermentation of plant-derived sugars — the most genuinely biodegradable commodity thermoplastic available. PHA composts in both industrial and marine environments at reasonable rates, where PLA requires industrial composting facilities to break down meaningfully. Pure PHA is brittle and challenging to print as a standalone filament; PLA/PHA blends combine PLA's printability with PHA's biodegradation advantage and improved layer adhesion.

**Brand landscape.** colorFabb PLA/PHA was the original commercial PLA/PHA blend and remains the consumer-tier benchmark — typical formulation 10–20% PHA in PLA matrix, tensile strength 60+ MPa, elongation a few percent. colorFabb allPHA is the pure-PHA filament — published mechanical envelope, biodegradation timeline, and unusual printing behavior ('cold bed' configuration recommended, high fan cooling for layer adhesion). Fillamentum's NonOilen line is positioned similarly. Print process for PLA/PHA matches standard PLA closely; pure PHA requires per-vendor process tuning. **Application fit:** PLA/PHA is the right choice when the biodegradability story matters and PLA printability is the binding constraint; pure PHA is the right choice for genuinely compostable single-use parts where cost is not the dominant factor.

#### 21.2 PCL (polycaprolactone)

Polycaprolactone is an aliphatic polyester with an unusually low melting point — T ~60 °C, low enough that m printed parts can be reformed in warm tap water without specialized equipment. This single property drives every PCL application: medical orthotics that need post-printing fit adjustment to the patient, dental thermoforms, custom braces, exoskeletal supports. The polymer prints at very low temperatures (85–95 °C nozzle), bed unheated or barely warm, on standard hardware with minimal process tuning.

**The application is constrained.** PCL parts cannot be used in any service environment that approaches body temperature (the polymer softens noticeably above 40 °C and loses dimensional stability above 50 °C). The medical-orthotic application is essentially the entire consumer market for PCL filament. **Brand landscape:** 3D4Makers PCL is the most-documented consumer product; specialty medical-grade PCL filaments exist at substantially higher pricing for qualified medical-device applications. **Application fit:** PCL is the right answer for room-temperature parts that must be post-formed in warm water; for nothing else.

#### 21.3 PVB (polyvinyl butyral)

Polyvinyl butyral is best known industrially as the interlayer in laminated safety glass. In FDM filament form it occupies the cosmetic-printing niche via a single distinctive property: PVB is the only commercial FDM filament that smooths with isopropyl alcohol. The IPA-smoothing workflow produces near-glossy surface finishes without the chemical-handling complexity of ABS acetone smoothing — IPA is a household-tier solvent rather than a regulated industrial chemical.

**Two structural limitations.** First, PVB has low layer-to-layer adhesion compared to PLA or PETG — the same property that enables IPA smoothing (PVB swelling in IPA) also produces weaker interlayer bonds in

the unsmoothed print. Second, PVB is highly hygroscopic — drying schedules around 45 °C for 8 h are vendor-specified, and printed-from-ambient-air spools often print poorly. Print at 215 °C nozzle, 75 °C bed, standard prosumer hardware.

**Brand landscape.** Prusament PVB is among the most widely used consumer products, with a developed support channel and broad color availability. A handful of regional European vendors carry PVB SKUs. **Application fit:** PVB is the right choice for cosmetic prints where the IPA-smoothable finish is the design goal — display models, decorative parts, parts intended for vapor-smoothing aesthetics — and where layer strength is not the binding constraint. Avoid PVB for functional parts (low layer adhesion limits mechanical performance) or for storage-sensitive applications (humidity will degrade unprotected spools fast).

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part VII — Polycarbonates](FDM-Part-VII-Polycarbonates)  ·  [Part IX — Cross-cutting workflows ›](FDM-Part-IX-Cross-cutting-workflows)

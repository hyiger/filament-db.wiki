[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part IX — Specialty engineering thermoplastics

_Three specialty engineering thermoplastics — PMMA, POM, PVDF — that share a hardware tier (Tier 2 to low Tier 3) while addressing three unrelated application axes: optical clarity and outdoor UV endurance, low-friction wear, and broad chemical resistance. Small markets, specialty vendors, and — for POM — a genuine processing hazard._

### 17. PMMA, POM, PVDF

Three engineering thermoplastics that share a hardware tier (Tier 2 to low Tier 3) but address distinct application axes. PMMA is the optical-clarity polymer with limited heat resistance and brittle behavior. POM (acetal, also marketed as Delrin-class) is the low-friction wear engineering polymer with serious processing hazards. PVDF (Kynar-class) is the fluoropolymer for chemical-resistance applications, with hydrogen fluoride release as a hazard above 300 °C. All three have small commercial filament markets relative to the commodity polymers, and procurement is concentrated among a handful of specialty vendors.

#### 17.1 PMMA (acrylic)

Polymethyl methacrylate — acrylic — is the optical-clarity engineering polymer. Amorphous, T<sub>g</sub> ~100–110 °C, tensile strength 60–75 MPa, modulus 3.0–3.5 GPa, transparent in clear grades with light transmittance comparable to glass (~90%). The polymer that windows and aquariums are made of when not made of glass. UV-stable for years of outdoor service without degradation — PMMA's open-air durability is substantially better than PC, PETG, or PCTG.

**Printability is the binding constraint.** PMMA is brittle, thermally sensitive (the part shrinks and stresses develop during the rapid cooling of FDM layers), and cracks readily during cooling on parts with sharp internal angles or thick-to-thin section transitions. Vendor process windows typically specify nozzle 240–270 °C, bed 100–110 °C, an enclosed chamber (40–55 °C ambient minimum), and explicitly slow first-layer printing to minimize residual stress. Part cooling is set to zero or near-zero — fan cooling exacerbates thermal stress on PMMA and is the most common failure mode for first-time printing of the material.

**Brand landscape.** PMMA filaments are sparse. Push Plastic is the most accessible product with a developed retail channel; a handful of regional European vendors carry PMMA SKUs. (Fillamentum and Spectrum, sometimes cited as PMMA suppliers, do not currently list a PMMA filament, and property figures attributed to them cannot be sourced.) The polymer is rare enough in commercial FDM that it does not have a community-converged calibration baseline; per-spool testing on the actual machine is the norm.

**Application fit.** Choose PMMA when optical clarity matters, the part will see outdoor UV exposure, and impact loading is not in scope (acrylic is brittle and shatters rather than deforming). Avoid PMMA when impact toughness matters (PETG, PCTG, or PC blend are better choices), when service exceeds 70 °C continuous (T<sub>g</sub> ceiling), or when the print geometry has sharp internal angles where thermal stress will concentrate.

#### 17.2 POM (acetal / Delrin-class)

Polyoxymethylene — acetal, sometimes marketed as Delrin-class after DuPont's Delrin trade name — is the engineering thermoplastic for low-friction wear applications. Semi-crystalline, T<sub>m</sub> ~165–180 °C, T<sub>g</sub> ~-60 °C (well below room temperature, which keeps POM tough across the operating range; its room-temperature stiffness comes from its very high crystallinity, ~70–80%), tensile strength 65–75 MPa, modulus 2.5–3.0 GPa, low coefficient of friction against itself and against most metals, excellent fatigue resistance under cyclic load. The engineering choice for printed gears, cams, sliding mechanisms, low-friction bushings, valves, and any moving mechanical part where wear is the failure mode.

**Two serious printing problems.** The first is bed adhesion. POM behaves much like polypropylene in practice on build surfaces — its high crystallinity and chemical inertness mean it does not stick to PEI, glass, or powder-coated steel by chemical means. The community-tested approaches are dedicated POM-coated build sheets (limited commercial availability), glue-stick on glass with elevated bed temperature, or Magigoo PA (which works moderately for POM despite being formulated for polyamide). Warping is severe on parts over ~60 mm; brim is mandatory.

The second problem is a real safety hazard. **POM can release formaldehyde at elevated processing temperatures.** Multiple SDSs warn of heavy formaldehyde fuming above 230 °C, with the rate increasing dramatically near the polymer's decomposition point. Print POM with active ventilation without exception — vented enclosures connected to outdoor exhaust are the engineering standard. The vented-enclosure recommendation also reduces the ultrafine-particle exposure documented for POM, which is higher than most other engineering thermoplastics on a per-unit-print-time basis. POM is the polymer in this volume where the printing-emission section of Chapter 5 is most operationally relevant; review §5.3 before running POM in occupied space.

**Brand landscape.** Gizmo Dorks Acetal and a few regional specialty vendors offer POM filament. Polymaker has tested POM but does not currently ship a production product. The mechanical envelope is consistent across brands; the printability is consistent across brands too (challenging on every platform tested).

**Application fit.** Choose POM when wear, low friction, fatigue resistance, or dimensional stability under cyclic load are the binding constraints; the printed surface acts as a moving interface; or the part loads at temperatures where polyamides would absorb moisture and lose stiffness. Avoid POM when bonding to other parts is required (POM does not adhesive-bond reliably; mechanical fastening is the only consistent approach); when active ventilation is not available; when the part is small and cosmetic and cheaper materials would serve.

#### 17.3 PVDF (Kynar-class)

Polyvinylidene fluoride — PVDF, marketed under the Arkema Kynar trade name as the most-recognized commercial grade — is a fluoropolymer with chemical resistance approaching PTFE and substantially better mechanical properties than PTFE in FDM-printable form. Semi-crystalline, T<sub>m</sub> 165–175 °C, T<sub>g</sub> ~-35 °C, tensile strength 35–50 MPa, modulus 1.5–2.5 GPa, density 1.75–1.80 g/cm<sup>3</sup> (the highest density of any filament in this volume). UV-stable, weatherable, resistant to most acids and acid mixtures, halogens, halogenated solvents, hydrocarbons, and oxidants — but only to weak bases: PVDF is generally serviceable up to roughly pH 12 (homopolymer) or pH 13.5 (Kynar Flex copolymer), and strong caustic above that attacks it. Used in chemical-process equipment, pump components, electronics housings in corrosive environments, and high-purity applications.

**Hydrogen fluoride evolution is the principal thermal hazard.** PVDF begins to release HF as it degrades — Arkema quotes Kynar thermal stability to 316 °C (600 °F), its SDS places decomposition and HF generation around 350 °C, and generation is rapid by roughly 400 °C — a graded process rather than a single threshold. PVDF processes at 230–250 °C in normal printing, leaving a working margin below even the conservative stability ceiling, but overheated nozzles, runaway thermal events, and stuck thermistors can drive temperatures into the degradation range. The operational practice is to use a hotend with reliable thermal monitoring and runaway protection, an all-metal hotend without PTFE liners (PTFE itself degrades in a comparable range), and active ventilation. PTFE tubing in the cold-end filament path is acceptable; PTFE-lined hotends are not. Treat the polymer's own SDS as the authority on its specific degradation onset and recommended processing ceiling.

**Print process.** Nozzle 230–250 °C, bed 90–110 °C, brass nozzle acceptable for unfilled PVDF (no fiber loading), enclosed chamber recommended primarily for warp control rather than chamber temperature. Small unfilled PVDF parts can print on smooth PEI without adhesive and release cleanly on cool-down; larger, flat, or warp-prone parts should use a high-temperature adhesive/release layer such as Nano Polymer to control edge lift. Drying is generally not required for routine applications — moisture absorption is low (<0.05%) — but engineering-tier applications dry at 80 °C for 4–6 h before serious prints as a baseline discipline.

**Brand landscape.** 3DXTech FluorX PVDF is one of the most widely available consumer-tier products, with a published TDS and a developed support channel. Specialty European vendors carry PVDF SKUs at industrial-tier pricing. PVDF filament costs run $100–200/kg — the price reflects both the polymer cost and the small market size. **Application fit:** Choose PVDF when chemical resistance to acids, bases (only up to PVDF's pH ceiling), or hydrocarbons is the binding constraint — most acids, halogenated solvents, and hydrocarbons, plus weak bases within PVDF's pH ceiling — and ABS or PETG are not adequate; UV stability over years of outdoor service is required; the application is electronics in a corrosive environment. Avoid PVDF for general-purpose engineering work where PC blend, PA6-CF, or PETG would serve at one-fifth the cost.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part VIII — Thermoplastic elastomers](FDM-Part-VIII-Thermoplastic-Elastomers)  ·  [Part X — High-temperature polymers ›](FDM-Part-X-High-Temperature-Polymers)

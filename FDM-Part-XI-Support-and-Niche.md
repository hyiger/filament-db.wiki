[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part XI — Support and niche polymers

_Support filaments — the soluble PVA/BVOH pair and their proprietary alternatives — and the niche polymers PHA, PCL, and PVB — two biodegradables and the IPA-smoothable PVB: polymers chosen for what they enable (dissolvable interfaces, warm-water post-forming, IPA smoothing, industrial compostability) rather than for their mechanical envelope._

_Chapters: [20 Soluble support polymers](#20-soluble-support-polymers-pva-bvoh-proprietary) · [21 Niche polymers](#21-niche-polymers-pha-pcl-pvb)_

### 20. Soluble support polymers (PVA, BVOH, proprietary)

Soluble support filaments enable internal geometries and overhangs that breakaway supports cannot reach: enclosed cavities, undercut features, trapped overhangs, and parts where surface finish in the support-contact area must be smooth. The supports are printed alongside the model in dual-extruder or single-extruder multi-material configurations, then dissolved away in a water bath after printing. Two principal chemistries dominate the consumer market — PVA (polyvinyl alcohol) and BVOH (butenediol vinyl alcohol copolymer) — with several proprietary alternatives for specific applications.

#### 20.1 PVA (polyvinyl alcohol)

PVA is the original FDM soluble-support material. Water-soluble at room temperature, hydrophilic by design. The polymer dissolves slowly in cold water (hours for small parts, overnight for larger), faster in warm water (40–60 °C — mind the model polymer's T<sub>g</sub>; see §20.4), and very fast with mechanical agitation. Print at 195–220 °C nozzle, 50–65 °C bed, very low part-cooling fan, brass nozzle acceptable. Compatible with PLA primarily (matched temperature window) and with PETG in some configurations.

**Hygroscopic by design and aggressive about it.** PVA absorbs moisture rapidly from ambient air — a spool stored at 50% relative humidity for a few days can pick up enough moisture to clog the nozzle on first use. The polymer's water-solubility translates directly to its moisture-uptake behavior. Active filament drying (45–60 °C for 8–12 h) before every print is mandatory; printing directly from a heated dry box is the standard production workflow. PVA stored in ambient air for weeks prints poorly until thoroughly dried — drying recovers much of the printability, but repeated wet/dry cycles progressively embrittle the filament; treat long-exposed spools as suspect.

#### 20.2 BVOH (butenediol vinyl alcohol copolymer)

BVOH is a more recent soluble support chemistry — a copolymer of butenediol and vinyl alcohol. The butenediol units improve thermal stability over pure PVA, raise the practical print temperature window to 200–225 °C, and (most importantly) improve compatibility with PETG and ABS where pure PVA fails because of temperature mismatch. BVOH dissolves faster in water than PVA and produces less swelling during dissolution, which is meaningful for delicate internal geometries that PVA's volumetric expansion would damage.

**BVOH is the engineering upgrade.** Where PVA paired only with PLA reliably, BVOH pairs with PLA, PETG, ABS, and (with careful chamber temperature management) some nylons. Price runs 2–3× pure PVA. For dedicated multi-material work, BVOH is the practical default; PVA remains the cost-conscious choice for PLA-only soluble-support applications.

#### 20.3 Brand landscape

| **Brand** | **Product** | **Class** | **Notes** |
| --- | --- | --- | --- |
| **Polymaker** | PolyDissolve S1 | PVA-based | High-performance soluble support; compatible with PLA, TPU, PVB, and nylon; mainstream consumer pricing |
| **eSun** | eSun PVA | PVA | Budget tier; PLA pairing; significant brand-to-brand variance in moisture sensitivity |
| **Verbatim** | BVOH | BVOH | European mainstream; well-documented TDS data; PLA and PETG compatible |
| **FormFutura** | Atlas Support | PVA-class | European specialty; multi-material PLA workflow focus |
| **Specialty break-away** | PolySupport (Polymaker), Bambu Support W | Mechanical breakaway | Not soluble; mechanical removal; suitable when soluble supports are not available or compatibility is the issue |

<sub><em>Table 20.1 — Soluble and breakaway support filament landscape. The Polymaker PolyDissolve S1 product is a PVA-based support for PLA, TPU, PVB, and nylon workflows; Verbatim BVOH (or Fiberlogy BVOH) is the consumer-tier default for BVOH-class soluble supports; the eSun PVA is the consumer-tier default for budget PLA-only workflows. Cross-brand soluble-support substitution is not free — the dissolution kinetics, the swelling behavior, and the moisture sensitivity vary substantially even within the same nominal chemistry.</em></sub>

#### 20.4 Multi-material workflow considerations

Soluble supports require dual-extruder, IDEX, or single-nozzle multi-material hardware. Single-nozzle systems that share the melt zone between model and support filaments introduce a purge requirement at every filament transition — typically 50–200 mm<sup>3</sup> of purge per swap. Soluble support workflows can generate purge-tower volumes that exceed the model volume on small parts, which is the principal cost-of-printing argument against soluble supports for casual users. Dual-hotend and IDEX systems do not have this purge tax but introduce mechanical complexity in the toolhead.

**Dissolution workflow.** Submerge the printed part in water with gentle agitation — about 25–35 °C for PLA models, since hours-long soaks above ~40 °C relax residual stress and can warp PLA (T<sub>g</sub> 55–65 °C); the 40–60 °C bath that speeds dissolution is appropriate only for higher-T<sub>g</sub> models (PETG or ABS on BVOH supports). Small parts dissolve in 1–4 hours at the warm end, longer in PLA-safe cooler baths; large parts overnight either way. Mechanical removal of bulk support material before dissolution accelerates the process significantly — peel away accessible support, then submerge for the trapped interior. Small hobby quantities of PVA/BVOH dissolution water may often be drain-disposed, but local or institutional wastewater rules control the decision; check before disposing of large volumes, concentrated solutions, pigments/additives, or industrial print waste. Prolonged dissolution will load the water with polymer to the point that refresh is needed.

### 21. Niche polymers (PHA, PCL, PVB)

Three polymers that share a positioning — biodegradable or solvent-finishable specialty filaments outside the commodity mainstream — without sharing chemistry, applications, or process windows. PHA (polyhydroxyalkanoate) is a bacterially fermented polyester used as a PLA toughness modifier and as a standalone biodegradable filament. PCL (polycaprolactone) is a low-melting polymer used in medical and orthotic applications because it can be post-formed in warm water. PVB (polyvinyl butyral) is an isopropyl alcohol-smoothable filament for cosmetic prints. None are mainstream; each has a specific application niche where it is the right answer.

#### 21.1 PHA and PLA/PHA blends

Polyhydroxyalkanoate is a family of polyesters produced by bacterial fermentation of plant-derived sugars — among the more genuinely biodegradable commodity thermoplastics available. PHA can biodegrade in industrial composting and in some marine environments, but the rate is strongly grade-, geometry-, and environment-dependent; it is not litter-safe and should not be treated as a license for uncontrolled disposal. Pure PHA is brittle and challenging to print as a standalone filament; PLA/PHA blends combine PLA's printability with PHA's biodegradation advantage and improved layer adhesion.

**Brand landscape.** colorFabb PLA/PHA was the original commercial PLA/PHA blend and remains the consumer-tier benchmark — typical formulation 10–20% PHA in PLA matrix, tensile strength 60+ MPa, elongation a few percent. colorFabb allPHA is the pure-PHA filament — published mechanical envelope, biodegradation timeline, and unusual printing behavior ('cold bed' configuration recommended, high fan cooling to quench each layer). Fillamentum's NonOilen line is positioned similarly. Print process for PLA/PHA matches standard PLA closely; pure PHA requires per-vendor process tuning. **Application fit:** PLA/PHA is the right choice when the biodegradability story matters and PLA printability is the binding constraint; pure PHA is the right choice for genuinely compostable single-use parts where cost is not the dominant factor.

#### 21.2 PCL (polycaprolactone)

Polycaprolactone is an aliphatic polyester with an unusually low melting point — T<sub>m</sub> ~60 °C, low enough that printed parts can be reformed in warm tap water without specialized equipment. This single property drives every PCL application: medical orthotics that need post-printing fit adjustment to the patient, dental thermoforms, custom braces, exoskeletal supports. The polymer prints at very low temperatures (~100–140 °C nozzle depending on grade — Facilan PCL 100 at ~120 °C, 3D-pen grades at 80–100 °C), bed unheated or barely warm, on standard hardware with minimal process tuning.

**The application is constrained.** PCL parts cannot be used in any service environment that approaches body temperature (the polymer softens noticeably above 40 °C and loses dimensional stability above 50 °C). The medical-orthotic application is essentially the entire consumer market for PCL filament. **Brand landscape:** 3D4Makers PCL is the most-documented consumer product; specialty medical-grade PCL filaments exist at substantially higher pricing for qualified medical-device applications. **Application fit:** PCL is the right answer for room-temperature parts that must be post-formed in warm water; for nothing else.

#### 21.3 PVB (polyvinyl butyral)

Polyvinyl butyral is best known industrially as the interlayer in laminated safety glass. In FDM filament form it occupies the cosmetic-printing niche via a single distinctive property: PVB is the only commercial FDM filament that smooths with isopropyl alcohol. The IPA-smoothing workflow produces near-glossy surface finishes without the chemical-handling complexity of ABS acetone smoothing — IPA is milder to work with than acetone, with a more forgiving flammability profile.

**Two structural limitations.** First, PVB has low layer-to-layer adhesion compared to PLA or PETG in the unsmoothed print. Second, PVB is highly hygroscopic — drying schedules around 45 °C for 8 h are vendor-specified, and printed-from-ambient-air spools often print poorly. Print at 215 °C nozzle, 75 °C bed, standard prosumer hardware.

**Brand landscape.** Polymaker's PolySmooth (and its investment-casting sibling PolyCast) is the original PVB smoothing ecosystem — globally distributed and built around the companion Polysher IPA-vapor polishing device. Prusament PVB is among the most widely used consumer products, with a developed support channel and broad color availability. Beyond these, a handful of regional European vendors carry PVB SKUs. **Application fit:** PVB is the right choice for cosmetic prints where the IPA-smoothable finish is the design goal — display models, decorative parts, parts intended for vapor-smoothing aesthetics — and where layer strength is not the binding constraint. Avoid PVB for functional parts (low layer adhesion limits mechanical performance) or for storage-sensitive applications (humidity will degrade unprotected spools fast).

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part X — High-temperature polymers](FDM-Part-X-High-Temperature-Polymers)  ·  [Part XII — Cross-cutting workflows ›](FDM-Part-XII-Cross-cutting-workflows)

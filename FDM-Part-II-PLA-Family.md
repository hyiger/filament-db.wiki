[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part II — PLA Family

_The PLA family - the most-printed material in FDM and the natural starting point. Easy to print, biodegradable in principle, and the reference against which every other polymer's printability is judged._

### 6. PLA family

PLA (polylactic acid) is the most-produced biopolymer and the most-consumed FDM filament by volume. Sourced from corn-derived lactic acid, it processes at the lowest temperature and pressure of the mainstream structural filaments (only niche materials like PCL print cooler; PVB prints in a PLA-like 190–225 °C window), prints reliably without an enclosure, and generally sits among the lowest-emitting mainstream FDM materials under typical desktop printing conditions. The conventional “not strong” criticism of PLA misreads the material: PLA exceeds PETG on tensile strength and modulus and matches ABS on most non-impact metrics. The actual weaknesses are thermal (T<sub>g</sub> 55–65 °C) and notch sensitivity, not bulk tensile.

#### 6.1 Polymer chemistry

PLA is an aliphatic polyester of lactic acid. The commercial route runs from fermented plant starch or sugar to lactic acid, then to the cyclic lactide dimer, then through ring-opening polymerization to high-molecular-weight polymer — direct condensation of lactic acid stalls at molecular weights too low for filament, which is why the lactide intermediate step exists. Most filament is extruded from a small number of industrial resin sources, NatureWorks Ingeo and TotalEnergies Corbion Luminy chief among them; the brand-to-brand differences of §6.4 come mostly from additive packages, pigments, and extrusion quality rather than the base polymer.

The chemistry detail with the largest practical consequence is stereochemistry. Lactic acid is chiral, and commercial PLA is predominantly the L-isomer (PLLA) with a few percent D-isomer copolymerized in. The D-content controls crystallization: the more D, the slower the polymer crystallizes and the lower its melting point, and above roughly 8–10% D it will not crystallize at all. Typical filament grades carry roughly 1–4% D — semi-crystalline on paper, but so slow to crystallize that an FDM-cooled part solidifies nearly amorphous (crystallinity under ~10%). That single fact explains most of PLA's print behavior: it shrinks like an amorphous polymer as printed (§3.2, hence the near-zero warp), it creeps above its ~55–65 °C glass transition like an amorphous polymer (hence the low service ceiling), and it responds dramatically to annealing because the crystallinity the printer never developed is still available (§3.6, §6.6). Nucleated HTPLA grades attack exactly this kinetic limit. The ester backbone is also the degradation pathway: hydrolysis at compost-pile temperature and humidity is what makes PLA industrially compostable, and the same mechanism slowly embrittles parts stored hot and damp.

#### 6.2 PLA variants in the commercial market

**Standard PLA** is the base polymer; tensile strength 50–70 MPa, elongation 3–8%, brittle in notch loading. **PLA+ / Tough PLA / PolyMax PLA** blends impact modifiers (typically a flexible polymer phase or rubber) to raise notched impact at the cost of 10–20% tensile strength. **HTPLA (high-temperature PLA)** includes nucleating agents to accelerate crystallization; as printed the part is mechanically ordinary PLA — the deficit is thermal, since the low as-printed crystallinity leaves HDT at standard-PLA levels — and annealing raises crystallinity from <5% to 30%+, shifting HDT from ~55 °C to about 120 °C (workflow in §6.6). **LW-PLA (lightweight PLA)** contains chemical foaming agents that activate at elevated nozzle temperatures, producing a part with 30–65% density reduction (colorFabb documents up to 65% weight reduction, ~0.43 g/cm<sup>3</sup>, at full foaming — the regime RC-aircraft work relies on); standard in RC aircraft. **PLA/PHA blends** (colorFabb, Fillamentum) combine PLA with polyhydroxyalkanoate for biodegradability and improved layer adhesion. **Filled PLAs** (wood, metal, glow, carbon, glass) are PLA matrix with cosmetic or modest functional additives; PLA-CF stiffens and matte-finishes the part but does not raise the thermal ceiling, so it is a cosmetic-stiffness grade rather than an engineering composite. Three cosmetic-and-process variants round out the shelf. **Silk PLA** adds gloss-promoting copolyester additives for a lustrous surface at a real cost in layer adhesion — display parts only. **Matte PLA** uses matte additive packages that hide layer lines exceptionally well, usually with a modest mechanical penalty against the same vendor's standard grade. **High-speed PLA** (rheology-tuned grades marketed for modern high-flow CoreXY hardware) trades a slightly narrower temperature window for volumetric-flow ceilings well above standard PLA's; calibrate per §23 rather than trusting the headline flow claim.

#### 6.3 Property envelope

| **Property** | **Standard PLA** | **PLA+ / Tough** | **HTPLA (annealed)** | **LW-PLA (foamed)** |
| --- | --- | --- | --- | --- |
| **Density (g/cm<sup>3</sup>)** | 1.24 | 1.20–1.24 | 1.24 | 0.43–0.9 (foaming-dependent) |
| **T<sub>m</sub>(°C)** | 150–170 | 150–170 | 150–170 | 150–170 |
| **T<sub>g</sub>(°C)** | 55–65 | 55–65 | 55–65 (post-anneal effective HDT ~120 °C) | 55–65 |
| **Tensile strength (MPa)** | 50–70 | 40–60 | 60–70 | 20–35 |
| **Tensile modulus (GPa)** | 3–4 | 2–3 | 3–4 | 1–2 |
| **Elongation @ break (%)** | 3–8 | 10–25 | 3–6 | 5–10 |
| **Notched Izod (kJ/m<sup>2</sup>)** | 2–4 | 6–12 | 2–4 | low |
| **Nozzle (°C)** | 200–220 | 210–230 | 210–230 | 220–260* |
| **Bed (°C)** | 50–60 | 50–60 | 50–60 | 50–60 |

<sub><em>Table 6.1 — PLA family property envelope. *LW-PLA nozzle temperature is the foaming-control variable: 220 °C gives near-solid extrusion; 250 °C+ activates full foaming. Per-spool calibration of foaming temperature is mandatory.</em></sub>

#### 6.4 Brand landscape

The PLA brand field is the largest in FDM — essentially every filament manufacturer sells one — so the useful survey is by selection axis rather than by exhaustive roster. The quality floor is high: even budget spools print acceptably, and the differences that matter show up in diameter tolerance, moisture packaging, batch-to-batch color consistency, and how much of the property envelope is actually documented.

| **Brand** | **Representative products** | **$/kg** | **Notable** |
| --- | --- | --- | --- |
| **Prusament** | PLA, PLA Blend, Galaxy/effect colors | ~25–30 | ±0.02 mm tolerance; published TDS with printed-specimen data; in-house extrusion |
| **Polymaker** | PolyTerra (matte), PolyLite, PolySonic (high-speed), PolyMax PLA (impact-modified) | ~17–30 | Widest tiered line; PolyTerra ships on a cardboard spool with carbon offsetting (§27.3) |
| **Bambu Lab** | PLA Basic, Matte, Silk, PLA-CF | ~17–25 | Ecosystem-tuned profiles and AMS integration; broad effect range |
| **protopasta** | HTPLA, metal- and carbon-filled PLA | ~40–60 | The canonical annealable HTPLA (§6.6); US small-batch specialty |
| **colorFabb** | PLA/PHA, LW-PLA | ~35–80 | PHA-blend toughness (§21.1); LW-PLA is the original foaming PLA (§6.2) |
| **3D-Fuel** | Standard PLA, Pro PLA | ~25–35 | Pro PLA is a toughened, heat-treatable grade; US/Ireland manufacturing |
| **eSUN** | PLA+ | ~15–18 | The budget impact-modified benchmark |
| **Fillamentum** | Extrafill PLA | ~30 | European premium tier; deep color catalog |
| **Overture, Hatchbox, Sunlu** | Standard PLA lines | ~13–18 | The commodity default; adequate consistency for prototyping and cosmetic work |

<sub><em>Table 6.2 — PLA brand landscape (early 2026). Prices are typical 1 kg / 1.75 mm retail; expect ±15% drift and frequent promotional pricing in this segment. The selection axes: documented consistency (Prusament, Polymaker), effects and ecosystem integration (Bambu), annealing performance (protopasta HTPLA, 3D-Fuel Pro PLA), sustainability packaging (PolyTerra), and commodity price (Overture/Hatchbox/Sunlu/eSUN). For engineering use the documented-TDS brands are worth the premium for the same reason as in every other family: the number on the datasheet is only useful if it was measured on something.</em></sub>

#### 6.5 Process and calibration

PLA prints on essentially any FDM hardware with minimal tuning. Nozzle 200–220 °C, bed 50–60 °C, fan 100% after layer 2 or 3, brass nozzle adequate for unfilled grades. Glue stick or hairspray on glass for adhesion; smooth PEI grips without adhesives. Metal-filled and glow-in-the-dark PLA require hardened nozzles (the fills are abrasive); wood-filled PLA is not abrasive — brass is fine — but wants a larger bore (≥0.5 mm) to resist clogging; LW-PLA is unfilled and no more abrasive than standard PLA, so brass nozzles are fine.

Calibration order matches the generic FDM workflow: temperature tower 190–220 °C in 5 °C steps, max volumetric flow (typically 12–18 mm<sup>3</sup>/s on standard hotends, up to 30 mm<sup>3</sup>/s on high-flow setups like CHT or Bambu HF), extrusion multiplier via single-wall cube, pressure advance bracket (0.020–0.040 typical), XY shrinkage compensation (0.3% standard). PLA is the calibration baseline for most printers.

#### 6.6 Annealing workflow

Annealing is the highest-value post-process in the PLA family, because the crystallinity the FDM cooling profile never develops (§6.1) is still available afterwards: raising crystallinity from below 5% to above 30% shifts HDT from ~55 °C to about 120 °C (§3.6). The grades respond differently. **HTPLA** is nucleated precisely for this and crystallizes quickly and fairly uniformly — protopasta, the canonical supplier, publishes the reference protocol. **Standard PLA** anneals too, but its slower crystallization kinetics demand longer soaks and produce more distortion. **Impact-modified PLA+** grades respond less predictably, because the modifier phase does not crystallize.

The oven workflow: preheat to 90–110 °C for HTPLA (80–100 °C is the safer band for standard PLA), place the part on a flat, non-radiating support — a glass or ceramic plate, not a wire rack — soak 30–60 minutes for thin-walled parts and 1–2 hours for thick sections, then cool slowly in the switched-off oven. Geometry-critical or thin-walled parts should be supported in packed salt or sand during the soak, the same practice §14.9 and §18.1 use for PPA and PPS. A water-bath variant (sous-vide-style, 80–95 °C) is a documented community practice that avoids oven hot spots entirely and works because PLA's useful crystallization window sits below water's boiling point.

The cost is dimensional: expect 1–3% shrinkage (§3.6), and expect it to be anisotropic — parts commonly shrink in XY and can grow slightly in Z as layer stresses relax while the polymer crystallizes. The magnitude depends on geometry, infill, and print orientation, so for anneal-critical parts print a test piece, anneal it, measure the change, and scale the production model accordingly (the Chapter 31 bracket-test logic applied to a heat treatment). High infill and generous wall counts anneal more predictably than sparse prints. What annealing does not fix: notch sensitivity and impact behavior (unchanged, sometimes slightly worse), UV degradation, and moisture aging.

#### 6.7 Application fit

PLA earns its dominant market share by being the right choice for prototyping, display models, RC aircraft (LW-PLA), educational and consumer 3D printing, and cosmetic parts that do not see service above 50 °C. It is _not_ the right choice for parts that see summer car interiors (above 70 °C inside; PLA creeps), repeated impact loading (brittle), long-term unprotected outdoor service (UV and humidity both degrade unannealed PLA), or parts under sustained mechanical load. Annealed HTPLA broadens the temperature window (§6.6) but does not fix the impact problem.

#### 6.8 Post-processing

| **Method** | **PLA suitability** | **Notes** |
| --- | --- | --- |
| **Sanding (dry/wet)** | Good, but heat-limited | PLA smears under friction heat sooner than any other mainstream filament (T<sub>g</sub> 55–65 °C); wet sand, low speed, light pressure (§26.1) |
| **Mechanical polishing** | Good | After 2000 grit; plastic polish brings semi-gloss |
| **Acetone vapor smoothing** | Not effective | Standard PLA barely responds; not an ABS substitute. Some blends soften slightly — not a workflow |
| **DCM / ethyl acetate smoothing** | Possible / hazardous | Both attack PLA; DCM is no longer consumer-lawful in the US (Table 26.1), ethyl acetate is flammable — niche routes only |
| **Heat-gun smoothing** | Marginal | Brief distant passes gloss the surface; the low T<sub>g</sub> makes overshoot very easy |
| **2K epoxy coating (XTC-3D)** | Excellent | The standard cosmetic-smoothing route for PLA |
| **Painting** | Excellent | Sand to 320, then standard automotive primer and topcoat — PLA's surface energy is high enough that plastic-bonding primers are unnecessary |
| **Annealing** | Excellent — see §6.6 | The one post-process that changes PLA's engineering envelope |
| **Threading / tapping** | Acceptable | Threads hold in static duty; sustained bolt preload relaxes by creep — use inserts for repeated assembly |
| **Heat-set inserts** | Excellent | The low T<sub>g</sub> makes insertion fast and clean; PLA is the canonical insert-practice material (§26.5) |
| **Gluing** | Excellent | CA bonds PLA as reliably as any FDM polymer; 2K epoxy for structural joints |

<sub><em>Table 6.3 — Post-processing options for PLA. The pattern inverts the engineering families: PLA's low glass transition forecloses aggressive mechanical finishing but makes it the easiest mainstream filament to glue, insert, paint — and, uniquely, to anneal into a different thermal class.</em></sub>

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part I — Foundations](FDM-Part-I-Foundations)  ·  [Part III — Polyester Family ›](FDM-Part-III-Polyester-Family)

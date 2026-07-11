[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part IV — Styrenics Family

_The styrenics: ABS, ASA, and HIPS - the original engineering-adjacent commodity filaments, defined by styrene content, enclosure needs, and solvent-smoothing behavior._

### 10. Styrenics: ABS, ASA, HIPS

The styrenic family is built on polystyrene chemistry with various copolymer additions for toughness, weatherability, or solubility. Its three FDM-relevant members — ABS, ASA, and HIPS — share a characteristic warping behavior that defines how they are printed, but their solvent workflows differ: ABS and ASA are normally smoothed with acetone, while HIPS is primarily dissolved or finished with limonene and is easily over-etched by acetone. The family has been partially displaced from desktop FDM by PCTG and the polycarbonate blends for general engineering use, but it remains the most cost-effective enclosed-print material, the canonical choice for outdoor service in the case of ASA, and the only widely practical soluble-bath support for the family in the case of HIPS. This chapter treats the shared chemistry first, then each material in turn, then the process, post-processing, and selection questions common to all three.

#### 10.1 Styrenic chemistry: the shared backbone

All three materials are amorphous polymers built on a polystyrene backbone. Polystyrene itself is rigid, glossy, easy to process, and brittle; the styrenic engineering filaments are all strategies for keeping the processability and gloss while defeating the brittleness. Because the backbone is amorphous, none of the three has a true melting point — they soften progressively above a glass transition near 100 °C rather than melting sharply — and all three can be solvent-finished, but not with the same solvent: ABS and ASA are acetone-vapor materials, while HIPS is a limonene-soluble polystyrene-family support and finishing material.

**ABS** (acrylonitrile-butadiene-styrene) is a terpolymer: acrylonitrile contributes rigidity and chemical resistance, butadiene contributes impact toughness as a discrete dispersed rubber phase, and styrene contributes processability and surface gloss. **ASA** (acrylic-styrene-acrylonitrile) replaces ABS's butadiene with an acrylate elastomer. That single substitution is the whole point of ASA: butadiene's carbon–carbon double bonds are the site of UV photo-oxidation, so an ABS part chalks, yellows, and embrittles within months of outdoor exposure, whereas the saturated acrylate rubber in ASA has no such double bonds and survives years of UV. **HIPS** (high-impact polystyrene) is the simplest of the three: polystyrene impact-modified with a discrete polybutadiene phase, with no acrylonitrile. It is less rigid and less chemically resistant than ABS, but its polystyrene base makes it soluble in limonene — the property that gives HIPS its main role as a soluble support material.

The shared amorphous backbone also explains the family's defining print difficulty. An amorphous polymer with a glass transition near 100 °C contracts substantially as it cools from melt to room temperature, and because the contraction is continuous rather than released at a sharp crystallization point, a styrenic part builds internal stress layer by layer as it prints. That stress expresses itself as warping and as interlayer cracking — the larger the part and the cooler its surroundings, the worse both become. The entire styrenic print process is organized around managing that stress.

#### 10.2 ABS

ABS is the original engineering filament and remains the reference against which the family is judged. Its glass transition near 105 °C, tensile strength of roughly 30–45 MPa, modulus near 2 GPa, and elongation of 10–40 % describe a stiff, moderately tough material with usable heat resistance well above PLA or PETG. Its headline notched-Izod impact of roughly 15–25 kJ/m<sup>2</sup> reflects the butadiene rubber phase doing its job.

The cost of that property set is printability. ABS shrinks roughly 0.4–0.8 % linearly on cooling — modest, but accumulated layer by layer — and on parts larger than about 100 mm in any dimension the resulting warp is severe without an enclosure. The practical consequence is that ABS is an enclosed-printer material: a passive enclosure holding the chamber at 40–50 °C is the realistic minimum, and prints will still lift at the corners without good first-layer adhesion and a brim. ABS also emits styrene and fine particulate during printing; ventilation or filtration is a meaningful consideration rather than an optional one, and is treated in the emissions material of Chapter 5. Where ABS earns its place is the combination of low cost, acetone vapor smoothing, and moderate heat resistance — no other filament family delivers all three at ABS's price.

#### 10.3 ASA

ASA has a glass transition near 100 °C and tensile and stiffness figures close to ABS; mechanically the two are near-equivalent. The difference that matters is environmental. ASA's saturated acrylate rubber phase gives it a large UV-stability advantage — outdoor service life measured in years rather than the months an ABS part lasts before it chalks and embrittles — which makes ASA the canonical engineering filament for parts that live outdoors. ASA prints in a window that overlaps ABS's and extends slightly hotter, typically 240–270 °C at the nozzle with a 75–110 °C bed and an enclosed chamber, and it responds to acetone smoothing in the same way ABS does.

The figures below are the author's own calibration values for Prusament ASA on a Core One with a 0.4 mm PCD (DiamondBack, US Synthetic) nozzle. The calibration was in progress at the time of compilation: the nozzle-temperature, volumetric-flow, and extrusion-multiplier values are settled, Z-shrinkage compensation was intentionally skipped, and pressure-advance and XY-shrinkage calibration were still pending. They are offered as a concrete, reproducible starting point for one specific filament-and-machine combination, not a universal ASA specification — Appendix B carries the full worked example.

| **Parameter** | **Prusament ASA (calibrated)** | **Notes** |
| --- | --- | --- |
| **Nozzle temperature** | 260 °C | settled; within the 240–270 °C ASA range |
| **Max volumetric flow** | 9.5 mm<sup>3</sup>/s | ceiling from the volumetric-flow calibration step |
| **Extrusion multiplier** | 1.03 | calibrated by single-wall measurement |
| **Z-shrinkage compensation** | intentionally skipped | not pursued for this profile |
| **Pressure advance** | calibration pending | to be tuned and stored in the filament profile |
| **XY-shrinkage compensation** | calibration pending | to be measured on the standard test artifact |

<sub><em>Table 10.1 — In-progress calibration profile for Prusament ASA (Core One, 0.4 mm PCD nozzle). The settled values follow the standard calibration workflow; the pending rows are noted honestly rather than filled with datasheet figures. Treat this as a worked example of the calibration method applied to one ASA spool, not a portable specification.</em></sub>

#### 10.4 HIPS

HIPS has a glass transition near 90–100 °C, tensile strength around 34 MPa, and modulus near 1.9 GPa — softer and less rigid than ABS, and without ABS's acrylonitrile-derived chemical resistance. As a build material it is used for lighter-weight cosmetic parts, but this is a minor role and HIPS as a standalone model material is uncommon. Its more important use is as a soluble support: HIPS dissolves in limonene while ABS and ASA do not, so a HIPS support structure can be removed from an ABS or ASA print by a limonene bath that leaves the model untouched. HIPS prints at roughly 230–250 °C nozzle and 100–110 °C bed, with the same enclosure and warp considerations as the rest of the family.

Two cautions apply specifically to HIPS. Limonene is a skin-sensitizer and the bath process needs appropriate handling and ventilation. And HIPS is more aggressively attacked by acetone than ABS is — limonene smoothing works as a finishing technique for HIPS, but acetone, which smooths ABS cleanly, will over-etch a HIPS surface.

#### 10.5 Property envelope

The three materials are close enough mechanically that a side-by-side comparison is the clearest way to see where they differ. The figures are representative filament-form ranges; as with every polymer in this volume, brand-to-brand variation is real and a specific spool should be calibrated rather than assumed from the table.

| **Property** | **ABS** | **ASA** | **HIPS** |
| --- | --- | --- | --- |
| **Glass transition (T<sub>g</sub>)** | ~105 °C | ~100 °C | ~90–100 °C |
| **Tensile strength** | 30–45 MPa | similar to ABS | ~34 MPa |
| **Modulus** | ~2 GPa | similar to ABS | ~1.9 GPa |
| **Elongation at break** | 10–40 % | similar to ABS | lower than ABS |
| **Notched Izod impact** | 15–25 kJ/m<sup>2</sup> | similar to ABS | moderate |
| **UV stability** | poor (months outdoors) | excellent (years outdoors) | poor |
| **Chemical resistance** | moderate | moderate | lower (no acrylonitrile) |
| **Solvent smoothing** | acetone | acetone | limonene; acetone only with caution because it over-etches |
| **Primary role** | cost-driven engineering parts | outdoor service parts | soluble support |

<sub><em>Table 10.2 — Styrenic property envelope. ABS and ASA are mechanically near-equivalent; the columns that actually separate the family are UV stability and the choice of smoothing solvent. HIPS trades rigidity and chemical resistance for limonene solubility, which is what makes it useful as a support.</em></sub>

#### 10.6 Print process and calibration

The styrenic print process is, in essence, stress management. The consolidated parameters below are starting points; the reasoning behind them is consistent across the family. Bed temperature is kept high to hold the first layers above the point where they would begin to contract and lift. The chamber is enclosed so that the whole part cools slowly and evenly, which limits the layer-to-layer stress that drives both warping and interlayer cracking. Part cooling is used sparingly or not at all — aggressive fan cooling freezes each layer before it has bonded fully to the one below, weakening the part and worsening warp. A brim or raft is routine on anything large. PEI grips all three materials strongly, so adhesion is rarely the failure mode; warp-driven corner lift is.

| **Parameter** | **ABS** | **ASA** | **HIPS** |
| --- | --- | --- | --- |
| **Nozzle temperature** | 240–260 °C | 240–270 °C | 230–250 °C |
| **Bed temperature** | 95–110 °C | 75–110 °C | 100–110 °C |
| **Chamber** | enclosed, passive 40–50 °C | enclosed | enclosed |
| **Part cooling** | minimal to none | minimal to none | minimal to none |
| **Bed surface** | PEI; brim for large parts | PEI; brim for large parts | PEI |
| **Shrinkage** | ~0.4–0.8 % (linear, bulk-material basis; converged in-print XY compensation runs lower, ~0.35–0.5 % — see §23.6) | similar to ABS | similar to ABS |

<sub><em>Table 10.3 — Consolidated styrenic print parameters. The ranges overlap heavily because the three materials share a backbone and a failure mode; an enclosure and restrained part cooling matter more than the exact temperature within these bands. Calibrate the specific spool — the worked ASA example in Table 10.1 shows the method.</em></sub>

#### 10.7 Post-processing: solvent vapor smoothing

Solvent vapor smoothing is the styrenic family's signature post-process and a genuine advantage over most other filament families. Suspending a part in the solvent vapor briefly liquefies the outermost surface layer; surface tension then pulls that layer flat, erasing layer lines and producing a glossy, near-injection-moulded finish. The process also closes surface porosity, which improves the part's resistance to water ingress.

ABS and ASA are smoothed with acetone, applied as a controlled vapor rather than by immersion. The technique is forgiving on these two materials: a short exposure produces a light satin finish, a longer one a high gloss, and the surface recovers its hardness once the residual solvent has fully evaporated, which takes time and should not be rushed. HIPS is smoothed with limonene instead — acetone attacks HIPS more aggressively than it attacks ABS and tends to over-etch the surface. The trade-offs to weigh are that vapor smoothing slightly softens fine detail and edges, that it modestly changes dimensions as the surface reflows, and that both solvents demand ventilation and appropriate handling — acetone for its flammability, limonene for its skin-sensitization potential.

#### 10.8 Multi-material: HIPS as breakaway support

On dual-hotend or IDEX hardware, HIPS pairs well with the polycarbonate blends as a breakaway support interface. The PC-to-HIPS adhesion is intermediate by nature — strong enough to hold the support in place during the print, weak enough to release cleanly on cool-down without any dissolution step. A practical workflow for PC Blend with HIPS breakaway support is a PEI or garolite plate prepared with Magigoo PC, with HIPS used as both support body and interface at a tight but non-welded Z-gap tuned on the machine. Avoid PCTG as the PC interface: PC and copolyesters bond strongly enough that the interface can weld rather than release.

#### 10.9 Brand landscape

ABS is a commodity filament available from essentially every manufacturer, and the practical split is between basic ABS and the impact-modified or low-warp engineering grades that several vendors market under their own names — the latter are easier to print and worth the premium for larger parts. ASA has a smaller but well-established field: FormFutura ApolloX, Prusament ASA, Fiberlogy ASA, Polymaker PolyLite ASA, and Overture ASA are representative of the brand-leading products, and ASA is the grade where buying a known filament rather than the cheapest available spool most clearly pays off, because outdoor performance depends on the UV-stabilizer package. HIPS is widely available and inexpensive; since its dominant use is as a support material, spool-to-spool consistency and clean limonene solubility matter more than mechanical figures when selecting it.

#### 10.10 Application fit and current market position

**Choose ABS when:** the part is a cost-driven engineering component that needs moderate heat resistance or acetone vapor smoothing — under-hood automotive prototyping, electronics enclosures, and similar — and an enclosed printer is available. **Choose ASA when:** the part will see outdoor service — sprinkler housings, marker stakes, outdoor electronics enclosures, garden equipment — where PCTG would weather and a polycarbonate blend would be overkill; ASA is the right answer for UV exposure. **Choose HIPS when:** a soluble or breakaway support is needed for an ABS or ASA print, or, less often, for a light cosmetic part. **Choose something else when:** the part needs ductility, clarity, or food-contact compliance, or when no enclosure is available — PCTG is the easier engineering filament, and the polycarbonate blends cover the higher-temperature and higher-toughness cases. The styrenic family has been partially displaced from desktop FDM for general engineering use, but ABS on cost, ASA on outdoor durability, and HIPS as a support each retain a niche that the displacing materials do not fully cover.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part III — Polyester Family](FDM-Part-III-Polyester-Family)  ·  [Part V — Polyolefins ›](FDM-Part-V-Polyolefins)

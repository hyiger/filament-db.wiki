[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) › Part III — Polyester family

## Part III — Polyester family

_The polyester family in FDM: PETG and PCTG, the glycol-modified copolyesters that dominate functional printing, and PET with its reinforced PET-CF and PET-GF grades._

_Chapters: [7 PETG and the copolyesters](#7-petg-and-the-copolyester-family) · [8 PCTG deep dive](#8-pctg--deep-dive) · [9 PET and reinforced PET](#9-pet-and-reinforced-pet-grades)_

### 7. PETG and the copolyester family

PETG (polyethylene terephthalate glycol-modified) is the workhorse functional filament: easier to print than ABS, tougher than PLA, chemically resistant to a wider range of solvents than either, and available from essentially every filament manufacturer at $15–25/kg. The copolyester family extends beyond strict PETG into marketed-as-CPE, nGen, AthenaX, and t-glase variants · all chemically related, all amorphous glycol-modified copolyesters.

#### 7.1 Chemistry

PETG is polyethylene terephthalate (PET) with a fraction of the ethylene glycol replaced by 1,4-cyclohexanedimethanol (CHDM). When CHDM is less than 50 mol% of the diol fraction, the polymer is called PETG; the CHDM disrupts crystalline packing enough to keep the polymer amorphous (no melt-driven crystallization, no spherulitic haze, full optical transparency in clear grades) while leaving the PET-class tensile envelope intact. Eastman (Eastar, Amphora) and SK Chemicals (Skygreen) are the major branded base resins, with Skygreen probably the largest by filament volume; unbranded copolyesters fill the lower price tier.

#### 7.2 Property envelope

##### Table 7.1 — PETG typical property envelope

| **Property** | **Typical PETG** | **Notes** |
| --- | --- | --- |
| **Density (g/cm<sup>3</sup>)** | 1.23–1.27 | Pigment-dependent |
| **T<sub>g</sub>(°C)** | 75–80 | Service ceiling (amorphous; annealing does not raise it) |
| **T<sub>m</sub>(°C)** | — | No true T<sub>m</sub> — amorphous; print 230–260 (Prusament PETG 250 ± 10, Spectrum PET-G Premium 230–255 — both standard grades) |
| **HDT @ 0.45 MPa (°C)** | 68–75 | Filament-form value, ISO 75. Prusament PETG publishes 68 °C at both 0.45 and 1.80 MPa; Spectrum PET-G Premium publishes 70 °C on ASTM D648 with no load stated — screen against the load and method the candidate's own sheet reports |
| **Tensile strength @ yield (MPa)** | 40–50 | ISO 527, XY |
| **Tensile modulus (GPa)** | 1.5–2.1 | Split by what each sheet states: printed specimens sit at the bottom (Prusament PETG 1.5 GPa horizontal and 1.6 GPa vertical-xz, ISO 527-1 — both orientations loaded along the layers; the sheet publishes no cross-layer modulus), while sheets that state no specimen basis sit at ~1.9–2.1 (Spectrum PET-G Premium 1,950 MPa, ASTM D638). Take the top of the band only from a sheet that states its specimen basis |
| **Elongation @ break (%)** | 8–25 | Brand-dependent; tough grades higher |
| **Notched Izod (kJ/m<sup>2</sup>)** | 4–8 | Resin basis, ISO 180; ~2× PLA on that basis only — printed parts reverse the ordering, see below. Method before number: Spectrum PET-G Premium publishes 126 J/m by ASTM D256, about 12 kJ/m<sup>2</sup> once put on this row's specimen basis, so a D256 sheet reading well above this band is not out of family |
| **Saturated moisture absorption (%)** | 0.2–0.4 | Cosmetic effect on prints |
| **Optical clarity** | good | Clear grades 85–90% transmittance |
| **UV stability** | moderate | Months outdoor; pigments help |

The typical datasheet property envelope for standard PETG, with per-row notes flagging where specimen basis moves a number. Brand-to-brand variation is approximately ±15% on tensile and ±50% on elongation.

The Izod row carries a caveat the datasheets do not. Read 4–8 kJ/m<sup>2</sup> as a resin-basis figure, on the same basis as Table [A.2](FDM-Appendices#table-a2--mechanical-envelope-across-the-polymer-families)'s PLA row (2–4) — that is where "about 2× PLA" comes from, and [§1.4](FDM-Part-I-Foundations#14-key-caveats-the-reader-should-internalize)'s 50–70% layer-bonding loss on notched impact puts the printed expectation nearer 1–4 kJ/m<sup>2</sup>. Printed specimens bear that out and go one step further: they reverse the ordering. In the MyTechFun measured set (Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens); [D.1](FDM-Appendices#d1-independent-testing-datasets)) the 36 unfilled PETG rows span 2.1–5.7 kJ/m<sup>2</sup> with a median of 3.6, against a median of 6.1 for the 44 standard-PLA rows — both ◊-flagged in [A.4](FDM-Appendices#a4-measured-printed-part-cross-check), and on the 2025–26 cohort alone the gap widens to 10.7 against 2.4. Because family medians mix test generations, the cleaner evidence is the same-video pairs, where one maker's PLA and PETG were printed and tested in the same session: PLA measured the tougher of the two in all eight unfilled pairs and both fiber-filled pairs — several by margins too small to mean anything alone, so what those ten comparisons carry is the direction rather than the size of any one gap. The sweep is not repeated outside them: three same-maker PLA/PETG comparisons — Kingroon, Prusament and Eryone — run the other way, all three sitting in the dataset's undated, unlinked block where same-session pairing cannot be established. Three caveats travel with the result. These are printed-specimen pendulum values on one rig, rank-comparable to each other but not to an ISO 180 TDS number; the rig's own within-product scatter is wider than most of the individual pair gaps, one Bambu Lab PLA Basic measuring 4.6, 5.7 and 14.9 kJ/m<sup>2</sup> across three colors in a single 2025 session; and the PLA median is lifted by the impact-modified "tough PLA" grades — strip those and the standard-PLA median falls to about 4.6, still above PETG but by a much narrower margin than the headline gap suggests. The direction is what survives: PETG's real advantage over PLA is ductile yielding, service temperature and chemical resistance, not printed impact energy.

#### 7.3 Process parameters

Nozzle 230–260 °C — the top of that band is ordinary standard-grade practice rather than an impact-modified-grade allowance, since Prusament PETG specifies 250 ± 10 °C and Spectrum PET-G Premium 230–255 °C — bed 60–90 °C (Prusament 80 ± 10, Spectrum 60–80), part cooling 30–60% (lower than PLA, higher than ABS), brim recommended on large or flat-footprint parts: footprint, unbroken flat area and corner radius move lift risk alongside overall size, so bracket-test the actual part rather than working to a dimension ([§31.4](FDM-Part-XII-Cross-cutting-workflows#314-bracket-testing-the-real-part)). Pressure advance bracket typically 0.030–0.060. Max volumetric flow 10–14 mm<sup>3</sup>/s on standard hotends. PETG is sticky in melt and tends to over-adhere to smooth PEI: glue stick on glass, or PVP coating, or accept reduced bed temperature on textured PEI to prevent sheet damage on part removal.

#### 7.4 Variants and the broader copolyester family

**Tough PETG / PETG+ / co-PETG**: impact-modified grades from Polymaker (PolyMax PETG), Fiberlogy, and others; notched impact roughly doubled over standard PETG at modest tensile sacrifice (PolyMax's printed-specimen TDS: Charpy 11.6 kJ/m<sup>2</sup> XY). PolyMax PETG in particular approaches PCTG behavior without being labeled as such; the high-CHDM characterization is an inference from its property envelope, as Polymaker's current public documentation does not disclose the CHDM content. **nGen, CPE, CPE+ (Amphora-based)**: Eastman Amphora copolyester grades marketed under various proprietary names; functionally similar to PETG with slightly higher T<sub>g</sub> and toughness. **t-glase, PETT**: Taulman's high-clarity copolyester; sold as “100% recyclable” though local infrastructure rarely supports it. **AthenaX** (FormFutura): positioned in the FormFutura X-line alongside ApolloX (ASA) and TitanX (ABS); FormFutura identifies it as PCTG (AthenaX GF10 is PCTG + 10% glass fiber), and the property envelope matches.

#### 7.5 Application fit

PETG is the right choice for: functional prototypes that need toughness PLA lacks, parts that see occasional bumps but not sustained impact, transparent enclosures (in clear grades), indoor mechanical parts that see service up to 60 °C, parts requiring food-contact compatibility at the resin level (not the printed surface). It is _not_ the right choice for: parts that see repeated drops or impact loading (use PCTG or PC blend), parts above 70 °C service (T<sub>g</sub> ceiling), outdoor UV exposure exceeding a few months (use ASA), or precision-fit assemblies where the higher moisture sensitivity and shrinkage variability matter.

#### 7.6 Reinforced PETG (PETG-CF, PETG-GF)

Reinforced PETG is among the most-sold consumer engineering filaments, and it earns that position by a different route than the reinforced PET of Chapter [9](FDM-Part-III-Polyester-Family#9-pet-and-reinforced-pet-grades). Chopped carbon fiber at the typical 10–20 wt% raises PETG's modulus, but by less than the datasheet class implies. Measured on printed parts by one tester on one rig (MyTechFun, 2026-09-20 edition, [D.1](FDM-Appendices#d1-independent-testing-datasets)), the 11 PETG-CF products in that set median 1,996 MPa against 1,535 MPa for the 30 unfilled PETG rows carrying the same column — a gain of about a third, not a doubling; the PETG-GF rows median 2,395 MPa, +56%, on three rows from only two distinct products. That column is a 30-second secant value and reads low against a TDS ISO 178 modulus by construction (Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens)), so what transfers is the ratio rather than the absolute number: scaled by the ~1.3 offset implied by the dataset's own three-point rows, a typical PETG-CF lands nearer 2.5 GPa than 4, and only the stiffest product tested reaches the bottom of the 4–6 GPa band. Read 4–6 GPa as the ceiling a well-loaded compound can reach, not as what an arbitrary PETG-CF spool delivers — loading is undisclosed for most of these SKUs ([§2.5](FDM-Part-I-Foundations#25-filler-designations-and-content-disclosure)). What the fiber does deliver consistently is elsewhere: suppressed shrinkage, the matte surface that hides layer lines, noticeably more dimensionally stable large flat parts, and — on the five fiber-filled rows with five-day creep data against nine unfilled — materially less creep growth under sustained load, quantified in the paragraph below. What it does _not_ do is move the service-temperature ceiling into a different class: fiber does not create a new matrix T<sub>g</sub> — the one named same-vendor comparison measures a modest short-term HDT gain, 70 to 77 °C (3DXTech, grade-specific) — so the part still creeps above PETG's ~75–80 °C glass transition no matter how stiff the fibers make it below that ceiling, and a few degrees of short-ramp HDT is not a long-term service or creep allowance. This is the operative difference from PET-CF ([§9.3](FDM-Part-III-Polyester-Family#93-reinforced-grades-pet-cf-and-pet-gf)), whose semi-crystalline matrix — printed hot, cooled slow, or annealed — carries load meaningfully higher. Choose PETG-CF for stiff, stable, easy-printing fixtures at room-to-warm temperatures; step up to PET-CF when the temperature axis matters.

Fiber buys something on the creep axis as well, and it is the less-advertised half of that fixture case: the amorphous matrix creeps under sustained load well below the glass transition, and the fibers slow that down. In an independent five-day constant-load deflection test, nine unfilled PETG specimens across five products gained 8–14% additional deflection over the five days, while four conventional fiber-filled grades gained 3–5% — roughly a threefold reduction in time-dependent deformation under the same load, on top of the lower deflection the fiber grades start from ([D.6](FDM-Appendices#d6-source-ledger)). One carbon-loaded grade sits outside that split: a PETG-ESD compound gained 10%, a reminder that filler specified for surface resistivity is not reinforcement and should not be costed as one. Read the figures as within-test deflection ratios on a single specimen per product rather than creep-compliance values, but for a jig or fixture that stays loaded the direction is unambiguous, and it is worth as much as the stiffness gain above.

The rest is the standard chopped-fiber contract (Chapter [29](FDM-Part-XII-Cross-cutting-workflows#29-fiber-reinforcement-fundamentals)): elongation collapses from PETG's 8–25% to a few percent, unnotched toughness drops ([§29.5](FDM-Part-XII-Cross-cutting-workflows#295-fiber-loading-ranking-and-the-brittleness-trade)), a hardened nozzle is mandatory, and drying discipline matters at least as much as for unfilled PETG — filled grades commonly specify hotter, longer drying on their TDSs, and net uptake behavior is formulation-specific ([§9.3](FDM-Part-III-Polyester-Family#93-reinforced-grades-pet-cf-and-pet-gf)).

The impact clause of that contract barely bites on this rig's pendulum, because printed PETG has little toughness left to surrender: 11 PETG-CF products measured a median 4.0 kJ/m<sup>2</sup> against 3.6 for 36 unfilled PETG rows, on ranges that almost entirely overlap (2.2–5.8 against 2.1–5.7), while the same rig recorded ABS dropping from a median 24.7 to 5.1 with carbon (n = 6 rows) and 6.9 with glass (n = 9 rows), and ASA from 21.8 to 5.9 (CF, n = 10 rows) and 8.1 (GF, n = 2 rows), once fiber was added ([D.6](FDM-Appendices#d6-source-ledger)). Across these amorphous commodity families [§29.5](FDM-Part-XII-Cross-cutting-workflows#295-fiber-loading-ranking-and-the-brittleness-trade)'s sharp impact penalty tracks how much toughness the unfilled matrix had to give, and PETG starts near the floor.

Read that as "no measurable drop", not as a gain, and not as a license to treat PETG-CF as a toughness material: 0.3 kJ/m<sup>2</sup> is well inside that dataset's product-to-product scatter, the cross-family figures pool separate products and test generations rather than a same-batch comparison, and the rig measures no elongation at all — the elongation collapse above rests on vendor datasheets, and [§29.5](FDM-Part-XII-Cross-cutting-workflows#295-fiber-loading-ranking-and-the-brittleness-trade)'s rule against fiber-filled flexures, hinges, and snap-fits is untouched by any of it.

Print 10–20 °C hotter than the same vendor's unfilled PETG, with reduced or zero part cooling for strength-critical parts. Bambu PETG-CF and 3DXTech CarbonX PETG+CF are representative of the documented tier, and much of the budget market now carries a PETG-CF SKU.

Glass-fiber PETG-GF grades exist but are much rarer, and the tougher-but-less-stiff position relative to CF that [§13.4](FDM-Part-VI-Polyamides#134-reinforced-grades-pa-cf-pa-gf) describes for the nylons should not be assumed to carry over: in that same printed-specimen database the only PETG-GF products tested — two, both from brands that also sell a PETG-CF, one of them in two colors — measured at least as stiff as their own maker's PETG-CF and no tougher on printed impact, with every GF result falling inside the spread of the eleven PETG-CF rows ([D.6](FDM-Appendices#d6-source-ledger)). At two products that unsettles the assumed ordering without establishing a reverse one, and undisclosed loading is the likelier explanation either way. As with every fiber-filled category, loading disclosure varies by vendor ([§2.5](FDM-Part-I-Foundations#25-filler-designations-and-content-disclosure)), and cross-brand "PETG-CF" is not one material.

#### 7.7 Brand landscape

PETG is a commodity: essentially every manufacturer sells one at $15–25/kg, and the [§7.2](FDM-Part-III-Polyester-Family#72-property-envelope) envelope with its ±15% tensile and ±50% elongation spread is the honest summary of what that market delivers. That spread is not symmetric across axes — the brand moves the Z direction far harder than XY. Across the 36 unfilled PETG rows behind Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens)'s PETG row, the MyTechFun printed-specimen dataset's Z:XY ratio — layer-adhesion force divided by tensile force on paired specimens of the same product, and as a dimensionless ratio the most transferable number it carries ([D.1](FDM-Appendices#d1-independent-testing-datasets)) — runs 0.18 to 0.75 against a family median of 0.47, a fourfold spread in how much of a product's XY force survives into Z, and it places PETG products in both tails of that 256-row working set. The same dataset keeps a separate comparison-video sheet, outside the working set behind Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens) and with its own specimen and no protocol recorded in [D.1](FDM-Appendices#d1-independent-testing-datasets); on it, ten PETG products measured on one shared block spread 3:1 on layer-adhesion force. Read that as a second, independent sighting of the same brand spread rather than as a figure this volume can source, and never mix it into the main sheet's layer-adhesion column. Every row is a single specimen, the two main-sheet extremes are fifteen months and two different rigs apart, and color alone is worth 26% on layer adhesion ([D.1](FDM-Appendices#d1-independent-testing-datasets)) — but a 3–4× spread is none of those things, and for a part loaded in Z the brand is a first-order variable, settled for a given spool only by the bracket test of Chapter [31](FDM-Part-XII-Cross-cutting-workflows#31-testing-and-qualification-workflow). The survey below is by selection axis rather than exhaustive roster.

##### Table 7.2 — PETG brand landscape (early 2026)

| **Brand** | **Product** | **$/kg** | **Notable** |
| --- | --- | --- | --- |
| **Prusament** | PETG | ~30 | Published printed-specimen TDS; ±0.02 mm; the documentation benchmark for the category |
| **Polymaker** | PolyLite PETG; PolyMax PETG | ~20 / ~22 | PolyMax is the impact-modified outlier whose envelope sits near PCTG ([§7.4](FDM-Part-III-Polyester-Family#74-variants-and-the-broader-copolyester-family), Table [8.5](FDM-Part-III-Polyester-Family#table-85--pctg-brand-landscape-early-2026)) |
| **Bambu Lab** | PETG HF; PETG-CF | ~20 / ~30 | HF grade is rheology-tuned for high-flow ecosystem printing — when parts must be qualified, treat it as its own material rather than base PETG with a speed bonus; CF grade per [§7.6](FDM-Part-III-Polyester-Family#76-reinforced-petg-petg-cf-petg-gf) |
| **Spectrum** | PET-G Premium | ~20–25 | Large color catalog; consistent European mid-tier with published TDS |
| **Fiberlogy** | Easy PET-G | ~25 | ±0.02 mm tolerance; sibling to its PCTG line |
| **FormFutura** | HDglass | ~30 | High-clarity PETG positioning; a separate family from FormFutura's X-line |
| **Overture, eSUN, Sunlu** | PETG | ~13–18 | The budget default; adequate for prototyping, variable on elongation and moisture packaging |

Prices are typical 1 kg / 1.75 mm retail; expect regional and time drift (heuristic, not measured — [§27.1](FDM-Part-XII-Cross-cutting-workflows#271-price-tiers-early-2026-1-kg--175-mm-retail)). The named-resin copolyester variants (nGen, CPE, t-glase, AthenaX) are covered in [§7.4](FDM-Part-III-Polyester-Family#74-variants-and-the-broader-copolyester-family) rather than here.

Notes:
- **(a)** Selection guidance: for parts with a job to do, a documented-TDS brand costs $5–10 more per spool and removes the largest source of variance in the category; for cosmetic and prototype work the budget tier is fine.
- **(b)** The brand-variance warning of [§1.4](FDM-Part-I-Foundations#14-key-caveats-the-reader-should-internalize) applies with full force — "PETG" spans a wider real property range than any other commodity label.

#### 7.8 Post-processing

PETG's post-processing profile is defined by what its chemical resistance forecloses: there is no household-tier solvent-smoothing route. Acetone does not smooth PETG (it attacks without flowing, leaving a degraded matte surface); ethyl acetate is marginal and inconsistent; dichloromethane dissolves PETG but is for fume-hood use only, with its US legal status recorded in the regulatory note beneath Table [26.1](FDM-Part-XII-Cross-cutting-workflows#table-261--solvent-smoothing-compatibility-by-polymer-family). The practical finishing routes are mechanical and coating-based: wet sanding through progressive grits (PETG smears under friction heat like PLA — keep it wet and slow, [§26.1](FDM-Part-XII-Cross-cutting-workflows#261-mechanical-finishing)), 2K epoxy or XTC-3D for gloss, and standard painting after a 320-grit key and a plastic-bonding primer. Brief heat-gun passes gloss small areas but overshoot easily into distortion.

Assembly is a strength. PETG glues well with CA and structural epoxies, holds heat-set inserts cleanly ([§26.5](FDM-Part-XII-Cross-cutting-workflows#265-assembly-gluing-fastening-inserts)), taps and threads acceptably (PCTG holds threads better — Table [8.7](FDM-Part-III-Polyester-Family#table-87--post-processing-options-for-pctg)), and snap-fits survive many cycles thanks to the 8–25% elongation. Annealing is a stress-relief operation only — amorphous, no crystallinity to develop — worth 60–70 °C for 2–4 hours on parts with thick sections or machining ahead of them, with no HDT gain ([§26.4](FDM-Part-XII-Cross-cutting-workflows#264-heat-treatment-annealing)). For transparent parts, wet-sand to 2000 grit and polish, or coat; clear PETG rewards the effort with near-window results on flat faces.

### 8. PCTG — deep dive

PCTG occupies a useful niche between PETG and PC. The headline mechanical signature is a step up in notched impact strength over PETG, but this volume carries no comparable family band for it. The ~8–24 kJ/m<sup>2</sup> envelope once set against PETG's 4–8 folded vendor TDS figures of differing method, notch state, and orientation together with independent flat-printed specimens, and neither end of it is bracketed by the evidence now on file (Table [A.2](FDM-Appendices#table-a2--mechanical-envelope-across-the-polymer-families) note a), so it is withdrawn as a selection band rather than carried with a caveat. Quote the grades individually, each with its method, notch state, specimen basis, and orientation. The flagship's own current TDS, the 9-2-25 revision, carries no orientation split at all: a single notched-Izod figure, 93 kJ/m<sup>2</sup> by ISO 180 and 860 J/m by ASTM D256, under a footnote saying the sheet's values come from injection-molded *and* 3D-printed parts without saying which row is which ([D.6](FDM-Appendices#d6-source-ledger)). American Filament's PCTG sheet publishes 5.2 kJ/m<sup>2</sup> and states no specimen basis ([§8.3](FDM-Part-III-Polyester-Family#83-filament-form-property-envelope-representative-brands)). The independent printed-specimen median is 5.9 kJ/m<sup>2</sup> on one rig, across five products of which two are fiber-filled (Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens)) — printed-pendulum values that rank against each other and not against either datasheet figure above.

**Workflow.** The workflow is otherwise PETG's — open printer, overlapping bed and drying windows — but runs 250–280 °C at the nozzle against PETG's 230–260 °C ([§7.3](FDM-Part-III-Polyester-Family#73-process-parameters)). Only the top of PETG's band, on named standard grades, crosses the 250 °C Tier 1 nozzle ceiling (Table [4.1](FDM-Part-I-Foundations#table-41--hardware-capability-tiers-and-polymer-accessibility)), whereas PCTG's whole window sits at or above it — Tier 2 hotend capability rather than Tier 1 (Table [8.6](FDM-Part-III-Polyester-Family#table-86--pctg-starting-print-parameters-04-mm-nozzle); Table [A.3](FDM-Appendices#table-a3--process-envelope-and-hardware-tier-across-the-polymer-families) notes b and e).

**Provenance of the 93.** That 93 is a resin-basis figure carried onto a filament sheet rather than a measurement of this filament — the flagship's ISO page repeats Spectrum's unfilled PCTG sheet on every shared row (44 / 46 MPa tensile, 4.4 / 220% elongation, 60 / 1,600 MPa flexural, 93 kJ/m<sup>2</sup>, 76 / 64 °C), and the same 93 sits on Eastman's TX1001 resin TDS (Table [8.2](FDM-Part-III-Polyester-Family#table-82--eastman-tritan-tx1001-resin-tds)) — so read it as shared datasheet provenance and never as resin identification ([§8.1](FDM-Part-III-Polyester-Family#81-polymer-chemistry-chdm-tmcd-and-the-tritan-caveat)). A printed part does not realize it, so the realized printed multiple is smaller than either band suggests.

**The maker's own claims.** The maker's own claims have not converged either. On 2026-08-17 both the charcoal-gray and transparent-red Pro PCTG listings carried at least four official impact figures at once that cannot all be true:

- "up to 30x tougher than PETG" in the product description;
- a "Pro PCTG is 20-50% More Impact Resistant Than PETG" heading below it;
- two more in the page's own copy — "5-10x tougher than PETG" in an embedded collection block and "8-12x tougher than PETG" in the short description and benefits list;
- and the charcoal-gray listing carries a fifth, "up to 20x tougher than PETG", in the page metadata that feeds search results and link previews ([D.6](FDM-Appendices#d6-source-ledger)).

The maker's 2026 interview gives 8–12× on a same-method test-bar basis and describes the older 20–30× as a comparison across two different ISO impact tests; read that as one later interpretation among the live claims rather than as a retraction, because the catalog copy is still live.

**Independent printed-specimen testing.** No single vendor multiple can be quoted for this product, and independent printed-specimen testing puts the realized multiple *below* even the two-to-threefold ratio the withdrawn ~8–24 against 4–8 comparison implied. On the MyTechFun database's digital-pendulum column, the flagship 3D-Fuel grade measured 5.0 kJ/m<sup>2</sup> against 2.7 for the same maker's PETG printed in the same session — 1.8× — and the dataset's three unfilled PCTG products median 5.0, 1.4× the 3.6 median of its 36 unfilled PETG rows. Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens)'s headline 5.9 for PCTG is a five-product figure of which two products are fiber-filled and whose range top, 17.5 kJ/m<sup>2</sup>, comes from one unfilled grade new to the 2026-09-20 edition, so it is not the matched comparison (Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens); [D.6](FDM-Appendices#d6-source-ledger)). Those are one rig's printed-specimen numbers, not ISO 180 on a molded bar: the ratio transfers, the level does not, so read them against each other rather than against the datasheet figures above.

**Mechanism and cost.** Where PETG loses energy to crack propagation, PCTG absorbs it in plastic deformation. The cost is a $10–20/kg premium over PETG and (more importantly) the fact that not every spool marketed as “PCTG” uses the same base resin.

#### 8.1 Polymer chemistry: CHDM, TMCD, and the Tritan caveat

PCTG is built on the same TPA + glycol-mix backbone as PETG, but with CHDM above 50 mol% of the diol fraction. The dominant CHDM raises T<sub>g</sub> modestly (85–95 °C vs PETG's 75–80) and produces the notched-impact toughness step-up, while the diol mixture keeps the polymer amorphous (full transparency, no spherulitic haze): both homopolymers are semi-crystalline — PET on the all-EG side, PCT (T<sub>m</sub> ~285 °C) on the all-CHDM side — and it is the mixed-diol mid-range that cannot crystallize. One diacid (TPA) and three diols define the compositional space:

##### Table 8.1 — The compositional building blocks of the PETG–PCTG–Tritan family

| **Monomer** | **Role in the polymer** | **Effect when dominant** |
| --- | --- | --- |
| **Terephthalic acid (TPA)** | Aromatic diacid backbone | Stiffness, UV absorption, hydrolytic anchor |
| **Ethylene glycol (EG)** | Linear short diol | Promotes crystallinity; PET-like packing |
| **1,4-cyclohexanedimethanol (CHDM)** | Bulky cycloaliphatic diol | Disrupts crystallinity in mixed-diol compositions (pure-CHDM PCT is semi-crystalline); raises T<sub>g</sub> and toughness |
| **2,2,4,4-tetramethyl-1,3-cyclobutanediol (TMCD)** | Rigid cyclic diol; Tritan-specific | Further raises T<sub>g</sub>; improves hydrolytic stability |

Monomer roles and dominant-fraction effects for the four building blocks of the family; TMCD appears only in Eastman's Tritan terpolymer.

Eastman Tritan — the trademark resin most often invoked in the premium “PCTG” segment — is technically a terpolymer of TPA + CHDM + TMCD, not strictly PCTG. The TMCD ring lifts T<sub>g</sub> and hydrolytic stability beyond what TPA + CHDM alone produces, which is why Eastman markets Tritan as a polycarbonate substitute in dishware applications. A filament genuinely built on a Tritan-class resin should be expected to outperform pure TPA-CHDM PCTG on the temperature and hydrolysis axes — but which filaments those are is a supplier-declaration question, not a property-inference one. 3D-Fuel Pro PCTG, the flagship this chapter tests against, took over the legacy Essentium PCTG line that was historically associated with Tritan, yet the current 3D-Fuel product page and TDS identify the material only as PCTG/copolyester without naming Eastman, Tritan, or any resin grade — so this volume treats its base resin as undisclosed absent supplier confirmation, and the same rule applies to every spool sold as “PCTG”: the filament TDS rarely identifies the underlying resin grade, and Izod, HDT, haze, or price cannot stand in for that identification.

#### 8.2 Reference property envelope: Eastman Tritan TX1001 (resin)

The values below are from the Eastman TX1001 TDS. These are test-bar values, not printed-part values, and the shortfall a printed part shows against them is not a fixed percentage: [§22.4](FDM-Part-XII-Cross-cutting-workflows#224-reading-datasheet-figures-critically-the-general-case) publishes no portable derating, because how far a printed figure falls short depends on the matrix, the conditioning state, and which property is being asked about. [§1.4](FDM-Part-I-Foundations#14-key-caveats-the-reader-should-internalize) carries the volume's general resin-versus-printed expectations, and those are tensile and notched-impact expectations rather than a stiffness rule; neither is a matched-grade, matched-method measurement of this resin printed. Read the resin figures below and any printed figure as separate, separately sourced quantities, with notched Izod the property most sensitive to layer-bonding quality. Three-point bending is the exception worth knowing about. On what is recoverably the ISO 178 specimen and span, an independent test of a printed 3D-Fuel Pro PCTG bar measured 69.5 MPa flexural strength and 1,578 MPa flexural modulus — at or above this table's 59 MPa and 1,495 MPa, and level with the 1,600 MPa another brand publishes for its filament in Table [8.3](FDM-Part-III-Polyester-Family#table-83--pctg-filament-property-envelope-by-brand) (n = 1 product, one machine, 2025 test session; [D.6](FDM-Appendices#d6-source-ledger)). Part of that is grade rather than process, since filament-form PCTG already publishes above the TX1001 resin on both figures. The rest is load case, and it does not transfer: a three-point bend on a flat-printed bar loads the outermost deposited strands in tension along their own axis, the most favorable geometry an FDM part offers. The knock-down remains real in tension, and worse again in Z ([§8.11](FDM-Part-III-Polyester-Family#811-open-questions-and-honest-uncertainty)).

##### Table 8.2 — Eastman Tritan TX1001 resin TDS

| **Property** | **Method** | **Value** |
| --- | --- | --- |
| **Specific gravity** | ASTM D792 | 1.18 |
| **Tensile stress @ yield (MPa)** | ISO 527 | 43 |
| **Tensile strength @ break (MPa)** | ISO 527 | 58 |
| **Elongation @ break (%)** | ISO 527 | 185 |
| **Tensile modulus (MPa)** | ISO 527 | 1,548 |
| **Flexural modulus (MPa)** | ISO 178 | 1,495 |
| **Flexural strength (MPa)** | ISO 178 | 59 |
| **Izod, notched @ 23 °C (kJ/m<sup>2</sup>)** | ISO 180 | 93 |
| **Izod, notched @ -40 °C (kJ/m<sup>2</sup>)** | ISO 180 | 20 |
| **Rockwell hardness (R scale)** | ASTM D785 | 112 |
| **Total light transmittance (%)** | ASTM D1003 | 90 |
| **Haze (%)** | ASTM D1003 | <1 |
| **HDT @ 0.455 MPa (°C)** | ASTM D648 | 99 |
| **HDT @ 1.82 MPa (°C)** | ASTM D648 | 85 |
| **Mold shrinkage (mm/mm)** | ASTM D955 | 0.005–0.007 |
| **Drying schedule** | — | 88 °C, 4–6 h |
| **Melt processing range (°C)** | — | 260–282 |

Note the gap between resin HDT (99 °C) and typical filament HDT (~76 °C) — primarily a base-resin difference (generic CHDM-rich copolyester ~76 °C vs TMCD-containing Tritan 99 °C), compounded by printability-tuned additive packages; see Table [8.3](FDM-Part-III-Polyester-Family#table-83--pctg-filament-property-envelope-by-brand).

#### 8.3 Filament-form property envelope (representative brands)

##### Table 8.3 — PCTG filament property envelope by brand

| **Property** | **Spectrum Premium** | **Fiberlogy PCTG** | **FormFutura AthenaX** | **Tritan TX1001 (resin)** |
| --- | --- | --- | --- | --- |
| **Density (g/cm<sup>3</sup>)** | 1.23 | 1.23 | ~1.23 | 1.18 |
| **Tensile @ yield (MPa)** | 44 | 43 | 44 | 43 |
| **Tensile @ break (MPa)** | 46 | 45 | 44 | 58 |
| **Elongation @ break (%)** | 220 | 220 | 220 | 185 |
| **Flexural strength (MPa)** | 60 | 60 | n/p | 59 |
| **Flexural modulus (MPa)** | 1,600 | 1,600 | n/p | 1,495 |
| **Notched Izod (kJ/m<sup>2</sup>) *** | 93 | 92 | n/p | 93 |
| **HDT @ 0.455 MPa (°C)** | 76 | 76 | n/p | 99 |
| **HDT @ 1.82 MPa (°C)** | 64 | 64 | n/p | 85 |
| **Vicat softening (°C)** | 88 | n/p | n/p | n/p |
| **Rockwell R hardness** | 105 | n/p | n/p | 112 |

Vendor TDS values for three representative PCTG filaments, set against the Eastman Tritan TX1001 resin sheet as the reference column. n/p marks a value the cited sheet does not publish (Appendix [F](FDM-Appendices#appendix-f--glossary-and-abbreviations)).

Notes:
- **(a)** The filament-vs-resin HDT gap most plausibly reflects base-resin choice (generic CHDM-rich PCTG HDT ~76 °C vs TMCD-containing Tritan 99 °C) plus printability-tuned additive packages; HDT is modulus-governed and largely insensitive to layer-bond quality.
- **\*** Notched-Izod figures are resin-basis TDS values; printed PCTG specimens run far lower.

**A fourth documented vendor point (American Filament).** It sits apart from the cluster above: American Filament's PCTG TDS (undated revision, [D.6](FDM-Appendices#d6-source-ledger)) publishes density 1.27 g/cm<sup>3</sup>, T<sub>g</sub> 80–85 °C, HDT 71 / 61 °C at 0.45 / 1.80 MPa, and notched Izod 5.2 kJ/m<sup>2</sup> quoted flat from 23 to −30 °C — values nearer this volume's PETG envelope (Table [7.1](FDM-Part-III-Polyester-Family#table-71--petg-typical-property-envelope)) than the Spectrum–Fiberlogy–Tritan cluster, and a working example of [§2.1](FDM-Part-I-Foundations#21-the-petg--pctg--pct-continuum)'s labeling problem: "PCTG" on the spool does not pin the base resin. Its 5.2 happens to land near the floor of the range printed PCTG specimens actually measure (5.0–17.5 kJ/m<sup>2</sup>, median 5.9, across five products on one rig, two of them fiber-filled — Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens)), but the sheet gives no specimen basis, so read that as coincidence, not a printed-part claim.

**Realized heat margins.** The T<sub>g</sub>/HDT margins over PETG shown here are ceilings, not typical realized gaps — the flagship's maker frames its temperature advantage as 5–15 °C depending on the PETG grade compared against, and an independent constant-load deformation test measured that flagship at 65 °C against 61 °C for the same maker's own PETG in the same test session — a realized gap of 4 °C, short of the claimed band, at n = 1 per product and on a test whose color-to-color spread within a single product runs about 3 °C in the same database; that 65 °C now sits a degree under the median of the database's 33 unfilled-PETG readings (61–74 °C, median 66 °C). Deformation-onset figures, not HDT: read them against each other and never against this table's HDT rows (method variance per [§22.4](FDM-Part-XII-Cross-cutting-workflows#224-reading-datasheet-figures-critically-the-general-case); MyTechFun 2026 video and 2026-09-20 database, [D.6](FDM-Appendices#d6-source-ledger)).

#### 8.4 Chemical and environmental resistance

PCTG is moderately polar and resistant to most non-polar solvents, dilute mineral acids, salt solutions, and aliphatic oils. It is attacked by strong bases, concentrated mineral acids, ketones (acetone, MEK), chlorinated solvents (DCM, chloroform), and many aromatic solvents (toluene, xylene). Those class-level directions follow from the backbone and are the durable part of this section. The step up over PETG is the part that does not generalize, because its two supports are of different kinds and neither is a family declaration. The TMCD ring that lifts hydrolytic stability is Tritan's, not a plain TPA-CHDM PCTG's ([§8.1](FDM-Part-III-Polyester-Family#81-polymer-chemistry-chdm-tmcd-and-the-tritan-caveat)), so a spool of undisclosed base resin inherits none of it by name. And the only quantitative filament-level claim is 3D-Fuel's product-page chemical-resistance ratio (CRR) table, which scores its Pro PCTG at 1.2–2.0 against an unqualified "PETG" by exposure class — 2.0 hydrocarbons, 1.8 alcohols, 1.6 oils and lubricants, 1.5 cleaning agents, 1.4 acids, 1.33 bases, 1.2 ketones — while defining neither CRR itself nor the standard, concentration, temperature, duration or stress state behind any of it, and naming neither a comparison product nor a base resin ([D.6](FDM-Appendices#d6-source-ledger)). Read it as a vendor-tier ordering of exposure classes rather than as a measured multiple, and note that its "better resistance to strong alkalis" row runs against the saponification caution in the table below.

##### Table 8.4 — PCTG chemical compatibility by solvent class

| **Class** | **Examples** | **PCTG behavior** |
| --- | --- | --- |
| **Mineral acids, dilute** | 10% HCl, 10% H2SO4 | Resistant; no swelling at RT |
| **Mineral acids, conc.** | Conc. HCl, HNO3, H2SO4 | Attacked; ester hydrolysis at elevated T |
| **Strong bases** | NaOH, KOH | Slow saponification; avoid chronic exposure |
| **Aliphatic hydrocarbons** | Hexane, mineral oil, kerosene | Resistant |
| **Alcohols** | IPA, ethanol, methanol | Resistant; cosmetic crazing under load |
| **Ketones** | Acetone, MEK | Attacked; softening, crazing, dissolution |
| **Esters** | Ethyl acetate, butyl acetate | Attacked; vapor-smoothing response marginal and inconsistent (Table [8.7](FDM-Part-III-Polyester-Family#table-87--post-processing-options-for-pctg)) |
| **Chlorinated solvents** | DCM, chloroform, TCE | Strongly attacked; lab handling only |
| **Aromatic solvents** | Toluene, xylene | Attacked; surface softening |
| **Aqueous detergents** | Dishwasher cycles | Grade-specific, not family-wide: Eastman's own copolyester selector marks its TMCD-containing Tritan grades dishwasher-safe and its non-TMCD copolyesters not ([§8.1](FDM-Part-III-Polyester-Family#81-polymer-chemistry-chdm-tmcd-and-the-tritan-caveat)) — unknown for a spool whose base resin is undisclosed |
| **Fuels** | Gasoline, diesel | Marginal; both PETG/PCTG swell over time |
| **UV exposure** | Outdoor sun | Not established family-wide; the only named-grade claim is 3D-Fuel's roughly 2× its own Pro PETG, resting on an unpublished 20,000-hour dataset ([§8.11](FDM-Part-III-Polyester-Family#811-open-questions-and-honest-uncertainty)). Pigment-dependent; ASA remains the outdoor default ([§10.3](FDM-Part-IV-Styrenics-Family#103-asa)) |

Compatibility is given at the level of solvent class rather than of grade: the class rows are a copolyester-family expectation read off the backbone — aromatic diacid, mixed diols, ester linkages — and not a measured declaration for any named filament. No row here is backed by a method-identified test on a spool a reader can buy.

Notes:
- **(a)** Where a spool's base resin is undisclosed — the normal case, [§8.11](FDM-Part-III-Polyester-Family#811-open-questions-and-honest-uncertainty) — treat the aqueous-detergent/dishwasher row and the UV row as unverified for that spool rather than as family behavior, and settle them with an immersion coupon of the actual filament at the actual concentration, temperature, duration and stress state before designing to them.

**Provenance of the vendor documents.** The vendor documents this section draws on are of different kinds and do not stand in for one another — Eastman's Tritan TX1001 resin TDS, a TMCD-containing terpolymer that is not generic PCTG ([§8.1](FDM-Part-III-Polyester-Family#81-polymer-chemistry-chdm-tmcd-and-the-tritan-caveat), Table [8.2](FDM-Part-III-Polyester-Family#table-82--eastman-tritan-tx1001-resin-tds)), whose only detergent statement is a prose claim of dishwasher durability for molded Tritan rather than a property row; Eastman's housewares copolyester material selector guide SP-MBS-3212, whose per-grade dishwasher-safe column — Yes for the TMCD-containing Tritan grades, No for the non-TMCD copolyesters — is the sole evidence behind the aqueous-detergent row ([D.6](FDM-Appendices#d6-source-ledger)); and 3D-Fuel's product-page chemical-resistance ratio table, which names neither its base resin nor its standard, concentration, temperature, duration or applied stress ([D.6](FDM-Appendices#d6-source-ledger)).

#### 8.5 Brand landscape

##### Table 8.5 — PCTG brand landscape (early 2026)

| **Brand** | **Product** | **$/kg** | **Notable** |
| --- | --- | --- | --- |
| **3D-Fuel** | Pro PCTG | ~30 | Base resin undisclosed on the current page and TDS (historically Tritan-associated via the Essentium line — [§8.1](FDM-Part-III-Polyester-Family#81-polymer-chemistry-chdm-tmcd-and-the-tritan-caveat)); ~50–60-color program incl. transparents and tool-brand-matched "toolbox" shades; CF10 and GF10 variants (~55–58); ReFuel (regrind) variant |
| **Spectrum** | Premium PCTG | ~25 | Well-documented TDS; full CF and GF variants |
| **Fiberlogy** | PCTG | ~30 | Pure TR (food-contact) clear; CF and GF variants |
| **FormFutura** | AthenaX | ~30 | Positioned in X-line alongside ApolloX (ASA), TitanX (ABS) |
| **Essentium / Vision Miner** | PCTG | ~45 | Legacy listing: reportedly the first PCTG filament to market (2017); Essentium exited filament production in the Nexa3D restructuring; 3D-Fuel took over its PCTG line |
| **American Filament** | PCTG | ~25 | US; food-contact clear and basic colors; one of the few makers here with a full public TDS ([D.6](FDM-Appendices#d6-source-ledger)) — whose numbers sit apart from the Table [8.3](FDM-Part-III-Polyester-Family#table-83--pctg-filament-property-envelope-by-brand) cluster; see that table's notes |
| **Atomic Filament** | PCTG PRO | ~34 | US (Kendallville, Indiana); ~20-color program incl. UV-reactive neons and translucents on AMS-compatible spools; CF variant (~54); vendor positions it as a drop-in for its own PETG PRO settings, but its own live pages disagree on the window — the PCTG sample-collection page says 240–265 °C nozzle / 80 ±10 °C bed while individual product pages say 255–272 °C / 70–90 °C, so follow the exact SKU page ([D.6](FDM-Appendices#d6-source-ledger)); publishes an SDS but no TDS — and the SDS is a single shared PETG/PCTG document ([D.6](FDM-Appendices#d6-source-ledger)) |
| **Nobufil** | PCTG | ~30 | Austrian; smaller catalog; color-focused |
| **Tangled Filament** | Pro PCTG ("TUFF") | ~25 | US; black only, sold as a 3 × 1 kg bundle at the non-member price; in stock since spring 2026 after a launch preorder at ~23 (members, on a single 3 kg spool); the stated $13/kg eventual target remains aspirational |
| **Polymaker** | PolyMax PETG | ~22 | _Marketed as PETG;_ property envelope near PCTG; CHDM content undisclosed |

Prices are typical 1 kg / 1.75 mm retail; expect regional and time drift (heuristic, not measured — [§27.1](FDM-Part-XII-Cross-cutting-workflows#271-price-tiers-early-2026-1-kg--175-mm-retail)).

Notes:
- **(a)** The Tangled Filament row was re-verified, and the Atomic Filament row added, against the vendors' live listings in July 2026, and the American Filament row annotated from that maker's TDS ([D.6](FDM-Appendices#d6-source-ledger)); the remaining rows retain the early-2026 survey.
- **(b)** Polymaker PolyMax PETG is included because its property envelope sits adjacent to PCTG; the high-CHDM reading is inference from behavior rather than a Polymaker disclosure, and the product is nominally still PETG.

#### 8.6 Reinforced and specialty grades

**PCTG-CF (typically 10% chopped CF).** Reference values from Spectrum PCTG CF10, quoted only where the vendor's two sheets share a method: tensile yield 70 MPa (+59% vs the same vendor's unfilled PCTG) and elongation @ break 5% (-98% on that same basis), both ISO 527. Even that is a shared designation rather than a demonstrated common basis — neither sheet states specimen form or build orientation — so read the two deltas as direction rather than as measured ratios.

**PCTG-CF — why the impact and heat rows do not cross-compare.** The impact and heat rows do not cross-compare, because the CF sheet is internally inconsistent and is not on the unfilled sheet's basis. Its impact block is headed "Izod Impact Strength" but cites ISO 179-1eU — a Charpy, unnotched-specimen designation — for both of its rows, the 4 kJ/m<sup>2</sup> labelled notched and the 45 kJ/m<sup>2</sup> labelled unnotched, while the unfilled sheet's 93 kJ/m<sup>2</sup> is ISO 180; the CF sheet also leaves its 78 / 68 °C HDT and 77 °C Vicat rows without a stated method where the unfilled sheet cites ISO 75 and DSC ([D.6](FDM-Appendices#d6-source-ledger)).

**PCTG-CF — what not to compute.** Do not compute a CF-versus-unfilled impact ratio from those numbers, do not read the drop from 93 to 4 as a measured fiber penalty, and do not read the 2 °C between the two sheets' 0.455 MPa HDT rows as a measured heat gain — until Spectrum states method, notch state, specimen and orientation, the only defensible impact or heat comparison for this compound is a printed coupon run against the unfilled grade on one machine and one test.

**PCTG-CF — what the shared-method rows show.** What the shared-method rows do show — tensile strength up, elongation collapsed from 220% to 5% — is the strength-and-brittleness half of the default chopped-fiber contract (Chapter [29](FDM-Part-XII-Cross-cutting-workflows#29-fiber-reinforcement-fundamentals)); the CF sheet publishes no modulus at all — the unfilled sheet's 1,600 MPa flexural modulus (ISO 178, Table [8.3](FDM-Part-III-Polyester-Family#table-83--pctg-filament-property-envelope-by-brand)) has nothing on the CF side to be set against — so the stiffness half of that contract rests on the CF sheet's prose claim of "extremely high stiffness" rather than on a measured row.

**PCTG-CF — independent evidence on impact and heat.** The impact half is in any case brand-dependent at these low loadings: an independent same-batch comparison of 3D-Fuel's 10% grades measured *both* the CF and GF versions noticeably tougher than the same maker's unfilled PCTG on machine Izod and Charpy tests, with layer adhesion rated at least as good (partly a process effect — the fiber profiles run near-zero part cooling where the unfilled profile does not), and a low-load deformation-temperature gain on the order of tens of degrees — [§22.4](FDM-Part-XII-Cross-cutting-workflows#224-reading-datasheet-figures-critically-the-general-case)'s method-variance lesson pointing the other way, since a lightly loaded oven test rewards fiber stiffness far more than a 0.455 MPa HDT test does ([D.6](FDM-Appendices#d6-source-ledger)). No datasheet pair answers that heat result: the only CF-versus-unfilled HDT rows this chapter carries are Spectrum's 78 against 76 °C at 0.455 MPa, a different brand from the tested grades and, for the reasons above, not a comparison those two sheets license.

**PCTG-CF — recommendation.** Read "stiff fixture material, not impact parts" as the datasheet default — the elongation collapse alone is reason enough — and qualify the specific compound before designing to it. Hardened nozzle mandatory either way; on-spool brittleness is mild — bent CF filament kinks without the tube-snapping behavior of PPA-CF ([§14.10](FDM-Part-VI-Polyamides#1410-multi-extruder-and-abrasive-handling-considerations)).

**PCTG-GF (typically 10% GF).** Not simply "CF minus": glass runs less stiff than carbon in bending, and the compounding differs — 3D-Fuel discloses an added impact modifier in its GF grade, and in the same independent comparison the GF version beat unfilled PCTG on impact while measuring *below* it on XY tensile ([D.6](FDM-Appendices#d6-source-ledger)). Color is a genuine GF advantage: the transparent fibers take pigment, so GF grades ship in real colors where CF stays black-to-dark. 3D-Fuel, Spectrum, and Fiberlogy offer 10% GF grades. Processing window matches CF closely. Dry per the spool TDS — filled grades commonly specify more aggressive drying, though the net uptake rate is formulation-specific rather than a property of the fiber ([§9.3](FDM-Part-III-Polyester-Family#93-reinforced-grades-pet-cf-and-pet-gf)). A related labeling caution: "matte" PCTG is often a low-loading fiber compound in disguise — 3D-Fuel states its matte black carries ~4% CF, and its product guidance requires a hardened nozzle for that SKU — so check the nozzle guidance before assuming matte equals unfilled.

**Tritan-based grades.** Where a vendor explicitly declares Tritan (or another named resin grade), expect better dishwasher/hot-fluid behavior, marginally better UV, and a small ($3-7/kg) price premium. The declaration is the whole of the test: a Tritan-class property envelope (notched Izod >15 kJ/m<sup>2</sup>, HDT >80 °C, <1% haze) is consistent with Tritan but does not establish it, and trademark resin identity must not be inferred from properties or price ([§8.1](FDM-Part-III-Polyester-Family#81-polymer-chemistry-chdm-tmcd-and-the-tritan-caveat)). For repeatable food-contact or medical-adjacent work, the defensible path is a supplier declaration naming the resin and covering the exact filament and color, followed by qualification of the printed article for its actual use ([§8.9](FDM-Part-III-Polyester-Family#89-application-fit)) — not selection on an inferred resin class.

**Recycled / ReFuel.** 3D-Fuel's ReFuel Pro PCTG is built from the company's own post-industrial regrind — Pro PCTG scrap, out-of-spec spools, and transition and cut-off material. Read the equivalence as a vendor claim and nothing more: 3D-Fuel states it is the same filament material as regular Pro PCTG and lists the same process window (260–280 °C nozzle, 70–80 °C bed), but that is a material-identity claim rather than a test report — no ReFuel-specific tensile or impact figures are published on the product page, and no independent comparison against virgin Pro PCTG is recorded here ([§27.3](FDM-Part-XII-Cross-cutting-workflows#273-recycled-content-programs)). The ±0.02 mm diameter tolerance is the Pro PCTG line specification; the ReFuel page states no separate figure. Color is not selectable — the vendor describes mostly dark earth tones ranging from grayish-white to nearly black, consistent within a production lot rather than across lots. That makes it a sound choice for jigs, fixtures, and prototyping where the recycled story matters and color flexibility doesn't; where a part is specified on a published Pro PCTG number, qualify the ReFuel lot on the property that governs rather than carrying the virgin figure across.

#### 8.7 Print process and calibration

##### Table 8.6 — PCTG starting print parameters (0.4 mm nozzle)

| **Parameter** | **Range** | **Notes** |
| --- | --- | --- |
| **Nozzle (°C)** | 250–280 | Spectrum and Fiberlogy 250–270; 3D-Fuel's own documents disagree and the 250–280 span here is their union rather than a maker's recommendation — the support profile article gives 250–270 with 255 recommended and warns against dropping below 245, where layer-to-layer bonding degrades; the print-experience blog gives 260–270; and the product page recommends 260–280 ([D.6](FDM-Appendices#d6-source-ledger)). Print to whichever document your profile came from and sweep within it rather than to a synthesized midpoint; high-flow CHT-class nozzles run the low end |
| **Bed (°C)** | 70–90 | Textured PEI bare (80 °C covers most work); smooth PEI only with a glue/PVP release layer; bare G10/engineering plate for a gloss underside without adhesive |
| **Chamber** | open or passively warm | No active heating required |
| **Part cooling fan (%)** | 30–60 | Lower than PLA, higher than ABS; 100% acceptable on small features |
| **Print speed (mm/s)** | flow-limited: 40–80 on classic bedslingers; vendor CoreXY profiles to 250 | Size linear speed from the volumetric ceiling below ([§23.3](FDM-Part-XII-Cross-cutting-workflows#233-step-3--max-volumetric-flow)), not a fixed number; stringing increases with speed |
| **Max volumetric flow (mm<sup>3</sup>/s)** | 8–12 | 20+ on high-flow hotends (CHT, Bambu HF); always calibrate |
| **Retraction (direct drive)** | 0.6–1.2 mm @ 30–45 mm/s |  |
| **Retraction (Bowden)** | 3–6 mm @ 30–45 mm/s |  |
| **Pressure advance** | 0.03–0.06 | 3D-Fuel Pro PCTG calibrated at 0.053 in author's testing (see Appendix [B](FDM-Appendices#appendix-b--example-calibrated-filament-profiles)) |
| **XY shrinkage compensation** | 0.2–0.5% | User reports of 2–2.5% scaling are inconsistent with amorphous shrinkage physics; likely calibration error (over-extrusion, hole compensation), not material shrinkage |
| **Drying** | 60–70 °C, 4–8 h | Required for transparent prints and any spool whose vacuum bag arrived compromised; 3D-Fuel: 70 °C 6–8 h, or 65 °C 8–12 h at the common dryer ceiling; uptake rate ~⅓ of PETG per the maker; resin TDS spec is 88 °C |

Per-spool calibration mandatory; vendor-window differences reflect real composition differences.

#### 8.8 Slicer-level cautions specific to PCTG

- **Avoid grid infill.** Grid lines cross within the same layer, dragging the nozzle through extruded material twice and
depositing PCTG on the nozzle until it eventually drops onto the part. 3D-Fuel's published process profiles override the typical slicer default to cubic or gyroid for exactly this reason.

- **Disable avoid_crossing_perimeters when it produces artifacts.** Some PCTG/PETG users have reported travel-path artifacts in recent slicer builds when this option is enabled; because the behavior is version- and model-specific, treat this as a troubleshooting switch rather than a universal rule.

- **Watch top-surface dishing.** On low-density sparse infill (≤15%) thin top surfaces can pull down between infill lines
as PCTG cools — same mechanism as the PP-CF dishing issue in [§11.6](FDM-Part-V-Polyolefins#116-print-parameters-consolidated), just less severe. Use 6–8 top layers, 20–25% cubic infill, or both.

- **Rely on minimum layer time, not the fan.** PCTG welds and finishes best when layers get time rather than airflow: heavy fan
cooling weakens the interlayer bond, and fan-frozen layers shrink differently from time-cooled ones — the banded-hull artifact familiar from speed benchmarks. Set a minimum layer time, keep the fan in the lower half of the 30–60% band, and reserve high fan for small overhung features.

- **Multi-material with PETG and PLA.** PCTG bonds well to PETG; pair freely in multi-material prints. PCTG bonds
poorly to PLA — useful as a release interface for PLA supports, deliberately. Purge volumes between PCTG and PETG can be lower than the typical slicer default.

#### 8.9 Application fit

**Choose PCTG when:** impact loading or drop survival matters (tool housings, drone bodies, RC parts, lab equipment); ductile failure mode is required (living hinges, snap-fits with more than a few cycles, clips, latches); compressive loading must fail ductile if it fails at all (crush bosses, clamped gaskets on bolted joints — the maker reports oil-and-gas flange-gasket use, though Table [8.4](FDM-Part-III-Polyester-Family#table-84--pctg-chemical-compatibility-by-solvent-class)'s fuel-swelling caveat applies to fuel-wetted service, and an independent five-day constant-load test found PCTG creeping no more — slightly less, in fact — than the same maker's PETG ([D.6](FDM-Appendices#d6-source-ledger))); optical clarity matters (light pipes, transparent enclosures, fluid sight glasses, optical mockups — transmittance comparable to PETG clear, with lower haze (<1%) in Tritan-class grades); food and drinking-water contact at the resin level (Tritan carries FDA 21 CFR food-contact compliance and NSF/ANSI 51/61 listings at the exact-grade resin level — which helps only where the filament maker declares that resin for the exact filament and color; verify the declaration and the additive package rather than inferring from the PCTG label, and qualify the printed article separately per [§8.11](FDM-Part-III-Polyester-Family#811-open-questions-and-honest-uncertainty)); cold-weather toughness only on a declared resin with its own low-temperature data (Eastman's Tritan TX1001 resin TDS gives 20 kJ/m<sup>2</sup> notched Izod at −40 °C by ISO 180, Table [8.2](FDM-Part-III-Polyester-Family#table-82--eastman-tritan-tx1001-resin-tds) — a molded test-bar value, not a printed-part one, [§8.2](FDM-Part-III-Polyester-Family#82-reference-property-envelope-eastman-tritan-tx1001-resin); American Filament's PCTG TDS, the one sheet from a PCTG filament maker here with sub-ambient data, quotes 5.2 kJ/m<sup>2</sup> flat from 23 to −30 °C with no specimen basis stated, [§8.3](FDM-Part-III-Polyester-Family#83-filament-form-property-envelope-representative-brands); and the one PETG sheet here with a sub-ambient figure — Spectrum PET-G Premium, 57 J/m notched Izod at −40 °C against 126 J/m at 23 °C (ASTM D256, no specimen basis stated, [D.6](FDM-Appendices#d6-source-ledger)) — is on a different method from the Tritan figure, so no like-for-like PETG comparison exists; screen on the grade's own low-temperature impact data per Table [A.1](FDM-Appendices#table-a1--thermal-envelope-across-the-polymer-families)'s lower-service-bound paragraph and qualify the printed part per Chapter [31](FDM-Part-XII-Cross-cutting-workflows#31-testing-and-qualification-workflow)).

**Do not choose PCTG when:** heat above ~80 °C is in scope (use PC, PC-CF, ASA, or PPA); long-term outdoor UV (use ASA); wear surfaces under sliding load (use POM, PEEK, or iglidur); solvent smoothing is part of the workflow (no common workshop solvent works on PCTG); lowest-cost prototyping (PETG saves $10–20/kg with comparable printability); the printer lacks pressure-advance support *and* the part has corner-quality demands at speed (the viscous melt blobs corners and starves post-corner lines without compensation; PA is a print-quality aid for PCTG, not a prerequisite for extruding it — where it is unavailable, drop speed and acceleration instead of ruling the material out).

#### 8.10 Post-processing

##### Table 8.7 — Post-processing options for PCTG

| **Method** | **PCTG suitability** | **Notes** |
| --- | --- | --- |
| **Sanding (dry/wet)** | Good | Wet sand 320 -> 800 -> 1500 for matte; keep moving, keep wet |
| **Mechanical polishing** | Good | After 2000 grit, plastic polish or buffing for near-transparent on clear grades |
| **Acetone vapor smoothing** | Not effective | Attacks but doesn't flow; produces degraded matte surface |
| **Ethyl acetate vapor smoothing** | Marginal | Better than acetone; PCTG response is inconsistent |
| **MEK or DCM smoothing** | Possible / hazardous | DCM dissolves; both require fume hood |
| **Heat-gun smoothing** | Possible | Brief distant passes melt a thin surface skin; easy to overshoot |
| **2K epoxy coating (XTC-3D)** | Excellent | Reliable smooth surface; adds layer thickness |
| **Painting** | Good | Sand to 320; plastic-bonding primer (SEM, Bulldog); then topcoat |
| **Annealing** | Limited gain | Amorphous; no crystallization; small stress-relief gain |
| **Threading / tapping** | Excellent | Ductility holds threads better than PETG |
| **Gluing** | Good | CA for fast; Loctite Plastic Bonder for structural |

The chemical resistance that makes PCTG service-friendly also limits the solvent-smoothing workflow.

#### 8.11 Open questions and honest uncertainty

**Resin identity is rarely disclosed.** Most filament TDSs identify the material as “PCTG” without naming the resin. Whether any given spool is Tritan, generic Eastman PCTG (Eastar series), SK Skygreen or a Chinese copolyester materially affects performance — and it cannot be reliably inferred from price or property envelope. Absent a supplier declaration, treat the base resin as undisclosed and select accordingly ([§8.1](FDM-Part-III-Polyester-Family#81-polymer-chemistry-chdm-tmcd-and-the-tritan-caveat), [§8.6](FDM-Part-III-Polyester-Family#86-reinforced-and-specialty-grades)).

**Z-direction values are unpublished.** Vendors publish tensile and Izod with no orientation label attached: no PCTG filament TDS this volume has located carries an orientation split at all — the flagship's 9-2-25 sheet gives one unoriented notched-Izod figure and no XY or Z rows ([§8](FDM-Part-III-Polyester-Family#8-pctg--deep-dive) intro; [D.6](FDM-Appendices#d6-source-ledger)) — so the Z picture for this material rests entirely on independent measurement, and the measured Z:XY ratios below sit at 0.28–0.56, within and below the [§1.4](FDM-Part-I-Foundations#14-key-caveats-the-reader-should-internalize) planning band of 35–60% of XY. Independent rating-scale testing places good PCTG layer adhesion in the average-PETG band — acceptable rather than exceptional — but the same tester's tabulated rows put that band at the optimistic end of a wide spread rather than at a floor. On his layer-adhesion-to-tensile ratio — taken on paired specimens of the same product, and as a dimensionless ratio the most transferable column he publishes — the three products his database classes as unfilled PCTG straddle the median of the 36 unfilled PETG rows beside them: Fiberlogy's grade sits at 0.45 and the flagship 3D-Fuel grade at 0.28, both under the PETG cohort's 0.47 median — and the 0.28 is a figure only five of those 36 fall below — while CC3D's grade measures 0.56, above it. Read the low one with its confound: it comes from a session in which the same maker's own PETG measured lower still, at 0.21, so part of the deficit may belong to that print profile rather than to the material. Each figure is a single spool from a single session, and the three were run on different machines and in different test generations — the Fiberlogy row is undated in the source and was printed on a Prusa MK3S, the 3D-Fuel row in May 2025 on a Bambu P1P, and the CC3D row in September 2026 on a Bambu P2S (MyTechFun comparative database, 2026-09-20 edition; n = 1 per product). These are the same layer-adhesion-to-tensile ratios the [§1.4](FDM-Part-I-Foundations#14-key-caveats-the-reader-should-internalize) and [§3.1](FDM-Part-I-Foundations#31-interlayer-welding-and-anisotropy) anisotropy bands are built from, but at n = 1 they are single points read against those bands rather than band values — and the 0.28 falls below the 35–60% unfilled band entirely. Either way the material's toughness advantage is an XY and impact story, not a Z-weld story ([D.6](FDM-Appendices#d6-source-ledger)). Engineering design requires bracket testing on the actual machine — Chapter [31](FDM-Part-XII-Cross-cutting-workflows#31-testing-and-qualification-workflow) gives the procedure.

**UV field-life data is sparse.** “UV resistant” on a TDS rarely comes with hours of QUV exposure or color-shift data. The partial exception proves the rule: 3D-Fuel reports a 20,000-hour accelerated-weathering comparison behind its claim of roughly double the UV endurance of its own Pro PETG, but the metric and dataset are unpublished, so the claim stays vendor-tier ([D.6](FDM-Appendices#d6-source-ledger)). Outdoor service life claims should be tested, not trusted; ASA ([§10.3](FDM-Part-IV-Styrenics-Family#103-asa)) remains the outdoor default.

**Food-contact compliance does not transfer to printed parts.** Resin certifications (FDA 21 CFR, NSF 51, NSF 61) apply to the resin as molded, and filament-level certifications typically cover the resin plus its additive package — not the printed article. A repeated-use article has to satisfy a finished-article standard instead, and the FDA Food Code — FDA's model code for US retail and foodservice, adopted by state and local jurisdictions rather than binding of itself — is the clearest published statement of what multiuse food-contact equipment must do, and a usable yardstick even for work outside its jurisdiction:

- **Clause 4-101.11** requires that construction materials not allow the migration of deleterious substances or impart colors, odors or tastes to food, and that they be safe, durable, corrosion-resistant and nonabsorbent, sufficient in weight and thickness to withstand repeated warewashing, finished to a smooth, easily cleanable surface, and resistant to pitting, chipping, crazing, scratching, scoring, distortion and decomposition.
- **Clause 4-202.11** requires the surface itself to be smooth, free of breaks, open seams, cracks, chips, inclusions and pits, free of sharp internal angles, corners and crevices, and accessible for cleaning and inspection.

A resin certificate speaks to none of that. It says nothing about the process either, and for a printed article the process is part of the article: the nozzle is where the melt is formed.

Standard nozzle brass is a free-machining leaded alloy — UNS C36000 permits 2.5–3.7 wt% Pb, EN 12164's CuZn39Pb3 (CW614N) 2.5–3.5 wt%, the lead added deliberately as a machining chip-breaker — and nozzle vendors position stainless steel for food-grade work on precisely that ground. No measurement of lead transfer from a nozzle bore into extruded polymer is cited in this volume and none is claimed here; what this volume's own standard requires is that the nozzle alloy be named in the qualification record beside the resin, and the established practice for a food-contact part is to specify a stainless nozzle ([§4.1](FDM-Part-I-Foundations#41-nozzle-materials-by-polymer), [D.6](FDM-Appendices#d6-source-ledger)).

Treat layer lines, voids and hotend residue as cleanability risks to be tested rather than as an established bacterial mechanism: the one controlled printed-surface study this volume has located — disks of unmodified PLA and of two antimicrobial PLA composites, one copper-nanocomposite and one silver-ion, printed at 0.2 and 0.3 mm layer height and challenged with MRSA, S. aureus, E. coli and K. pneumoniae — found no significant effect of layer height on recovered counts, and found that 70% ethanol cut the load but that populations recovered within hours, which pointed its authors toward continuous disinfection or single use rather than toward a surface treatment ([D.6](FDM-Appendices#d6-source-ledger)).

Coating or sealing is not a compliance step on its own: the coating is itself a food-contact material, needing its own authorization (21 CFR 175 covers adhesives and components of coatings) and its own validation for migration, cure, adhesion, wear, cleaning chemistry and temperature.

Qualify the finished article for the actual food, temperature, duration, cleaning regime and reuse cycle — or design the part for single use.

Independent third-party test coverage of PCTG is improving — one lab has published same-machine comparisons of a single maker's PETG, PCTG, and fiber-filled PCTG grades ([D.6](FDM-Appendices#d6-source-ledger)) — but cross-brand comparisons under uniform print conditions remain the largest open empirical gap for this material.

### 9. PET and reinforced PET grades

Polyethylene terephthalate is the parent polyester of the family this Part covers: PETG and PCTG are both glycol-modified descendants of PET, engineered specifically to defeat the property that makes unmodified PET awkward to print. That makes PET worth a chapter of its own — not because plain PET filament is common (it is not), but because understanding why it is uncommon explains the entire copolyester category, and because the two reinforced grades that _are_ printable in practice, PET-CF and PET-GF, behave unlike anything else in Part III.

#### 9.1 Chemistry: the parent polyester

PET is the condensation polymer of terephthalic acid (TPA) and ethylene glycol (EG) — a rigid aromatic diacid joined to a short, regular two-carbon diol. The regularity is the point: an unbranched, symmetric backbone packs readily into crystalline domains. PET is therefore a strongly semi-crystalline polymer, with a melting transition near 250–260 °C and a glass transition near 70–80 °C. In its crystalline form it is the material of drink bottles, polyester fiber, and CPET oven trays — strong, stiff, chemically durable, and inexpensive at industrial scale. Those are the parent polymer's transitions, and a filament sold as PET need not share them: Polymaker's Fiberon PET-GF15 — the one reinforced PET this volume calibrates (Table [9.2](FDM-Part-III-Polyester-Family#table-92--a-calibrated-pet-gf15-process-profile)) — publishes a glass transition of 59.5 °C and a melting temperature of 231.6 °C (DSC, 10 °C/min; TDS V1.0), each well below its parent-polymer counterpart ([D.6](FDM-Appendices#d6-source-ledger)). The sheet names no base resin; transitions that low are consistent with a modified PET rather than the homopolymer, so take a PET filament's transitions from its own sheet, not from this paragraph.

That same crystallinity is what makes PET difficult as an FDM feedstock. A polymer that crystallizes readily also crystallizes _unevenly_ during the rapid, directional cooling of fused-filament deposition: crystalline and amorphous regions form at different rates in different parts of the bead, they have different densities, and the resulting differential shrinkage drives warping, poor layer registration, and opacity. PETG and PCTG exist to solve exactly this. Substituting some of the ethylene glycol with the bulky, ring-shaped cyclohexanedimethanol (CHDM) disrupts the backbone regularity enough that the polymer can no longer crystallize on FDM timescales — it stays amorphous, prints predictably, and finishes clear. PETG is the glycol-modified grade; PCTG is the higher-CHDM grade with greater toughness. Both trade PET's crystalline stiffness and temperature resistance for printability.

One point of vocabulary is worth settling here, because it causes recurring confusion. PLA is also a polyester — Part II covers it as its own family — so a reader is entitled to ask why it is not simply folded into this Part. The answer is that “polyester” names a bond, not a behavior: any polymer whose backbone is built from ester linkages qualifies. PET, PETG, and PCTG are _aromatic_ copolyesters — their stiffness and thermal resistance come from the benzene ring in the terephthalic-acid unit. PLA is an _aliphatic_ polyester, built from lactic-acid units with no aromatic ring at all. That single structural difference cascades into everything a practitioner cares about: PLA is bio-derived, prints cold, barely warps, and softens well below 60 °C, whereas the aromatic PET family prints hot, is hygroscopic, and holds its shape far higher. Grouping by printing behavior — PLA in Part II, the aromatic copolyesters in Part III — is therefore more useful to the reader than grouping by the shared ester bond, even though the latter is the stricter chemical taxonomy.

#### 9.2 Why plain PET is uncommon as a filament

Unmodified PET is sold as filament only rarely, and it is worth being explicit about why rather than treating it as a routine option. Three factors compound. First, the crystallization behavior above: a part can warp, delaminate, or finish cloudy depending on cooling history, and the cooling history is hard to control across a whole print. Second, PET is aggressively hygroscopic and must be printed dry — wet PET hydrolyses at melt temperature, and chain scission permanently lowers the molecular weight, so a poorly dried spool yields brittle parts no print setting can recover. Third, PETG already occupies the niche plain PET would fill: it is easier to print, nearly as strong, clearer, and costs no more. For an unreinforced polyester, there is little practical reason to choose PET over PETG, and the market reflects that. Where PET earns its place is reinforced — and there the calculus changes completely.

#### 9.3 Reinforced grades: PET-CF and PET-GF

Adding chopped carbon fiber (PET-CF) or short glass fiber (PET-GF) to a PET matrix does something more useful than simply stiffening it. The fibers act as nucleation sites and as a physical brake on shrinkage: they give crystallization a controlled, distributed set of starting points and they mechanically restrain the matrix as it cools, so the differential-shrinkage warping that plagues unfilled PET is substantially suppressed. The reinforcement that is added for stiffness also happens to fix PET's core printability problem. The result is a pair of filaments that are stiffer and more dimensionally stable than PETG, with a usefully higher service temperature, and that print with far less drama than unfilled PET ever would.

**PET-CF** is the stiffer of the two and the lighter relative to PET-GF. Chopped carbon fiber raises modulus sharply; it also raises the compound's density slightly over the base resin, since carbon fiber is denser than PET — but the increase is far smaller than the glass-fiber equivalent, which is why PET-CF parts come out lighter than PET-GF parts of the same geometry. Parts are dark grey to black with a matte finish, dimensionally stable, and well suited to jigs, fixtures, and structural brackets where rigidity matters more than impact toughness.

As with every carbon-filled filament, the trade is abrasion: a hardened or wear-resistant nozzle is mandatory, and elongation collapses to a few percent — PET-CF fails as a stiff composite, not as a ductile polymer.

What does _not_ follow, though the intuition is widespread enough to be worth naming, is that a printed PET-CF bar absorbs less impact energy than a printed PETG one. On the printed-specimen pendulum data behind Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens), four PET-CF products measure 4.7–9.8 kJ/m<sup>2</sup> (median 6.2) and seven PET-GF rows 4.7–5.8 (median 5.3), against 2.1–5.7 (median 3.6) across 36 unfilled PETG rows: two of the four CF grades sit above every PETG row in the set, a third above all but one, and the entire PET-GF range sits above the PETG median.

The cleanest comparison is same-brand and same-generation — Polymaker's PET-GF15 measured 4.7–5.8 kJ/m<sup>2</sup> Izod and 3.6–3.8 kJ/m<sup>2</sup> Charpy in December 2025 against 2.1–2.3 and 1.4–1.6 for the same maker's unfilled PETG two weeks earlier. Part of the margin is process rather than chemistry: the reinforced grades were run at 270–300 °C against 230–270 °C for the PETG rows, and a hotter, better-fused bar absorbs more energy. Read reinforced-PET brittleness where the data actually places it — in strain to failure, not in the impact energy of a printed bar ([D.6](FDM-Appendices#d6-source-ledger)).

**PET-GF** trades some of that stiffness for a tougher, less brittle failure mode and a lower price; glass-filled parts are typically white or translucent-matte.

Both grades are hygroscopic, and vendors commonly specify more aggressive drying for the filled grades than for the base resin. The mechanism is not a universal fiber effect: interfaces, sizing chemistry, and processing voids can add uptake pathways in a given formulation, while the non-absorbing fiber also displaces absorbing matrix — the net rate and capacity are formulation-specific, which is why the spool TDS, not the fiber badge, sets the drying schedule. Drying is not optional either way.

##### Table 9.1 — Reinforced PET grades against PETG as the familiar reference point

| **Property** | **PETG (reference)** | **PET-CF** | **PET-GF** |
| --- | --- | --- | --- |
| **Reinforcement** | none (amorphous) | chopped carbon fiber | short glass fiber |
| **Stiffness** | baseline | much higher | higher |
| **Impact toughness** | baseline; ductile yielding | equal or higher on a printed bar, but brittle failure mode | equal or higher on a printed bar; the less brittle of the two |
| **Dimensional stability** | good | excellent | excellent |
| **Service temperature** | baseline | higher than PETG | higher than PETG |
| **Nozzle** | brass acceptable | hardened mandatory | hardened mandatory |
| **Typical appearance** | clear / tinted | matte black / grey | white / matte |

The columns are qualitative by design: published datasheet values for PET-CF and PET-GF vary widely between vendors because fiber loading, fiber length, and base-resin grade are all uncontrolled variables, and a filament-level number is not portable between brands. Treat the table as a direction-of-effect guide and calibrate against the specific spool in hand. Read the service-temperature row as a deflection-under-load direction, not a glass-transition one. The calibrated grade of Table [9.2](FDM-Part-III-Polyester-Family#table-92--a-calibrated-pet-gf15-process-profile), Fiberon PET-GF15, has a lower glass transition than PETG ([§9.1](FDM-Part-III-Polyester-Family#91-chemistry-the-parent-polyester)) but a higher ISO 75 HDT at 0.45 MPa than Table [7.1](FDM-Part-III-Polyester-Family#table-71--petg-typical-property-envelope)'s PETG band: 81.6 °C as printed on the sheet's stated specimen settings (300 °C, fan off) and 133.7 °C after the sheet's 16 h anneal at 120 °C (71.8 and 87.3 °C respectively at 1.8 MPa). Its maker recommends using it unannealed wherever temperature resistance above 80 °C is not required (TDS V1.0; [D.6](FDM-Appendices#d6-source-ledger)).

**Measured backing for the impact row (Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens)).** The impact row is the one line here with measured backing: Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens)'s printed-bar pendulum values put both reinforced grades at or above unfilled PETG (PET-CF n = 4 products, PET-GF n = 7 rows but only 2 products — six are one Polymaker PET-GF15 in six colors, PETG n = 36 rows). That test is a printed specimen of unpublished notch state, not ISO 180, and the rows are drawn from different videos and test generations, so it speaks to absorbed energy on a printed bar and not to notch sensitivity or to a TDS Izod figure ([D.6](FDM-Appendices#d6-source-ledger)).

Two of those directions can now be given rough magnitudes. The volume's independent printed-specimen cross-check measured all three materials on one tester's rig (Table [A.4](FDM-Appendices#table-a4--independent-measured-cross-check-on-printed-specimens); [D.6](FDM-Appendices#d6-source-ledger)).

**Stiffness.** Four PET-CF products median 4,010 MPa and seven PET-GF rows median 2,603 MPa, against 1,535 MPa across the 30 unfilled PETG rows — roughly 2.6× and 1.7×, in the order Table [9.1](FDM-Part-III-Polyester-Family#table-91--reinforced-pet-grades-against-petg-as-the-familiar-reference-point) asserts. Those are 30-second secant moduli that include creep and read low against a TDS ISO 178 figure by construction, so only the ratios between materials measured the same way transfer.

**Heat is the larger result.** A constant-load deformation-onset test — not ISO 75 — put three of the four PET-CF products at 119–137 °C and both PET-GF products at 97–103 °C, against a 66 °C median (61–74 °C observed) for unfilled PETG. The gap is large and one-directional — every reinforced-PET reading in the set sits above every unfilled-PETG reading, with no overlap — but it is a deflection-onset gap, not an HDT gap: this test reads amorphous families near their 0.45 MPa HDT and semi-crystalline or fiber-filled ones far above it ([D.1](FDM-Appendices#d1-independent-testing-datasets)), so what transfers is the ranking and the direction, not a number of degrees of service margin. Read that way it is still the single strongest reason to choose these grades over a copolyester, with the working figure taken from the specific spool's TDS.

The fourth CF product, Siraya Tech's PET-CF, returned 212 °C — near that rig's 230 °C ceiling and unexplained by anything in its published description; treat it as an open question rather than a family figure.

**The weld is where the reinforced grades do not flatter themselves**, though on thinner evidence than the stiffness and heat results: the six-color Polymaker PET-GF15 set measured Z:XY at 0.32–0.39 against a 0.47 median for unfilled PETG, which would put the stiffness and heat gains alongside a relatively weaker Z direction — but the only other GF product tested measured 0.69, and PET-CF's 0.48 sits level with PETG, so read it as one product's result rather than a family property. Either way the fans-off discipline of Table [9.2](FDM-Part-III-Polyester-Family#table-92--a-calibrated-pet-gf15-process-profile) is cheap insurance for parts loaded across layers.

At the other end of the same dataset, the one unfilled PET product measured 71 °C onset and 1,871 MPa — above the PETG medians on both counts but inside the PETG spread on both, which is [§9.2](FDM-Part-III-Polyester-Family#92-why-plain-pet-is-uncommon-as-a-filament)'s argument compressed into a single row.

**Two limits travel with all of it.** The PET-GF figure is two products (six of the seven rows are one product in six colors) and the unfilled PET figure is one, so both are indicative of the products tested rather than family values; and the comparison is cross-video — the PET grades 2024–2025, the unfilled-PETG cohort 2022–2025 plus nine undated rows — on a rig that changed across that window ([D.1](FDM-Appendices#d1-independent-testing-datasets)).

#### 9.4 Print process

The reinforced PET grades print hotter than PETG and demand the same discipline as any fiber-filled engineering filament: dry the spool, fit a hardened nozzle, and calibrate rather than trust the datasheet. The worked figures below are from a calibrated Fiberon PET-GF15 profile on a Core One with a 0.4 mm wear-resistant PCD-tip (DiamondBack, US Synthetic) nozzle, and are offered as a concrete, reproducible starting point rather than a universal specification — a different PET-GF spool, or a PET-CF grade, will need its own calibration pass.

##### Table 9.2 — A calibrated PET-GF15 process profile

| **Parameter** | **Fiberon PET-GF15 (calibrated)** | **Notes** |
| --- | --- | --- |
| **Nozzle temperature** | 290 °C | hotter than PETG; the glass loading raises melt viscosity |
| **Nozzle** | 0.4 mm PCD-tip (DiamondBack, US Synthetic) | mandatory for any fiber-filled grade |
| **Part cooling** | fans off | cooling promotes uneven crystallization and weakens layer bonds |
| **Extrusion multiplier** | ~0.96 | calibrated by single-wall measurement, not assumed |
| **Pressure advance** | ~0.040 (starting value) | stored in the filament profile; tune per machine |
| **Drying** | mandatory before printing | per the spool TDS — filled grades commonly specify more aggressive drying; net uptake is formulation-specific ([§9.3](FDM-Part-III-Polyester-Family#93-reinforced-grades-pet-cf-and-pet-gf)) |

A worked profile for a Core One with a 0.4 mm hardened nozzle. The extrusion-multiplier and pressure-advance values are the result of the standard calibration workflow — temperature tower, volumetric-flow ceiling, extrusion multiplier by single-wall measurement, then pressure advance — not datasheet figures. Fans-off is deliberate: like the semi-crystalline engineering filaments, reinforced PET bonds layers better and warps less without part cooling.

Two process points carry over from the rest of Part III. Bed adhesion is straightforward — the polyester chemistry grips PEI well, as it does for PETG and PCTG — but the higher nozzle temperature and the absence of part cooling make a clean first layer and a stable chamber more important than they are for plain PETG. And the abrasion caution is not negotiable: a brass nozzle will measurably wear within a single large PET-CF or PET-GF print, after which extrusion consistency degrades.

#### 9.5 Application fit

**Choose PET-CF when:** the part is a jig, fixture, or structural bracket where stiffness and dimensional stability are the priority and impact loading is not; weight matters; and a hardened nozzle is available. **Choose PET-GF when:** the same stiffness-and-stability requirement applies but the part may see impact or handling stress, where PET-GF's less brittle failure mode is worth the modest loss of rigidity, and where cost is a consideration. **Choose plain PETG or PCTG instead when:** the part needs ductility, optical clarity, or food-contact compliance, or when a hardened nozzle is not available — the reinforced PET grades give up all of those. **Reach past PET entirely when:** the service temperature or chemical demands exceed what a reinforced polyester delivers, at which point the polyamide and polycarbonate families in the Parts that follow are the right place to look.

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part II — PLA family](FDM-Part-II-PLA-Family)  ·  [Part IV — Styrenics family ›](FDM-Part-IV-Styrenics-Family)

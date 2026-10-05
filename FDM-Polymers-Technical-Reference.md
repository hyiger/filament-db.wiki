## FDM Polymers

_A Technical Reference_

Polymer chemistry, mechanical and thermal envelopes, calibration guidance, post-processing limits, and brand surveys for the polymer families that dominate engineering-grade FFF/FDM additive manufacturing.

- **Author:** hyiger
- **Compiled:** May 2026
- **Last revised:** October 2026 — verification dates per table notes; policy in Appendix [D.5](FDM-Appendices#d5-editorial-scope-and-revision-context), pass chronology on the [Revision history](Revision-History) page
- **Hardware envelope:** Prosumer FFF: nozzle to ~350 °C, bed to ~120 °C, chamber to ~65 °C, hardened nozzle (abrasive-rated)
- **Scope:** Polyesters, polyolefins, polyamides, polycarbonate blends, styrenics, elastomers, high-performance specialty polymers
- **Reading level:** Engineering practitioner; assumes FDM basics
- **License:** [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) — share unaltered copies with attribution, non-commercial, no derivatives (© hyiger; full terms in Appendix [G](FDM-Appendices#appendix-g--license-and-terms-of-use), [legal code](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.en)). Suggested attribution: "FDM Polymers: A Technical Reference, © hyiger, CC BY-NC-ND 4.0". The repository's validation code is not covered by this license — no separate license is granted and all rights are reserved; see the repository's LICENSE file and [G.4](FDM-Appendices#g4-trademarks-and-third-party-material)

## Contents

- **[Part I — Foundations](FDM-Part-I-Foundations)**
  - [1. Scope, methodology, and data caveats](FDM-Part-I-Foundations#1-scope-methodology-and-data-caveats)
  - [2. FDM polymer taxonomy and the labeling problem](FDM-Part-I-Foundations#2-fdm-polymer-taxonomy-and-the-labeling-problem)
  - [3. Process physics common to all FDM polymers](FDM-Part-I-Foundations#3-process-physics-common-to-all-fdm-polymers)
  - [4. Hardware requirement tiers](FDM-Part-I-Foundations#4-hardware-requirement-tiers)
  - [5. Safety, emissions, and sustainability](FDM-Part-I-Foundations#5-safety-emissions-and-sustainability)
- **[Part II — PLA family](FDM-Part-II-PLA-Family)**
  - [6. PLA family](FDM-Part-II-PLA-Family#6-pla-family)
- **[Part III — Polyester family](FDM-Part-III-Polyester-Family)**
  - [7. PETG and the copolyester family](FDM-Part-III-Polyester-Family#7-petg-and-the-copolyester-family)
  - [8. PCTG — deep dive](FDM-Part-III-Polyester-Family#8-pctg--deep-dive)
  - [9. PET and reinforced PET grades](FDM-Part-III-Polyester-Family#9-pet-and-reinforced-pet-grades)
- **[Part IV — Styrenics family](FDM-Part-IV-Styrenics-Family)**
  - [10. Styrenics: ABS, ASA, HIPS](FDM-Part-IV-Styrenics-Family#10-styrenics-abs-asa-hips)
- **[Part V — Polyolefins](FDM-Part-V-Polyolefins)**
  - [11. Polypropylene (PP) — deep dive](FDM-Part-V-Polyolefins#11-polypropylene-pp--deep-dive)
  - [12. Polyethylene (PE) and other polyolefins](FDM-Part-V-Polyolefins#12-polyethylene-pe-and-other-polyolefins)
- **[Part VI — Polyamides](FDM-Part-VI-Polyamides)**
  - [13. Aliphatic nylons (PA6, PA66, PA12, PA612, PA11)](FDM-Part-VI-Polyamides#13-aliphatic-nylons-pa6-pa66-pa12-pa612-pa11)
  - [14. PPA / semi-aromatic polyamides — deep dive](FDM-Part-VI-Polyamides#14-ppa--semi-aromatic-polyamides--deep-dive)
- **[Part VII — Polycarbonates](FDM-Part-VII-Polycarbonates)**
  - [15. PC and PC blends — deep dive](FDM-Part-VII-Polycarbonates#15-pc-and-pc-blends--deep-dive)
- **[Part VIII — Thermoplastic elastomers](FDM-Part-VIII-Thermoplastic-Elastomers)**
  - [16. TPU, TPEE, PEBA, and foaming elastomers](FDM-Part-VIII-Thermoplastic-Elastomers#16-tpu-tpee-peba-and-foaming-elastomers)
- **[Part IX — Specialty engineering thermoplastics](FDM-Part-IX-Specialty-Engineering)**
  - [17. PMMA, POM, PVDF](FDM-Part-IX-Specialty-Engineering#17-pmma-pom-pvdf)
- **[Part X — High-temperature polymers](FDM-Part-X-High-Temperature-Polymers)**
  - [18. PPS, PSU, PPSU, PEI](FDM-Part-X-High-Temperature-Polymers#18-pps-psu-ppsu-pei)
  - [19. PAEK family (PEEK, PEKK)](FDM-Part-X-High-Temperature-Polymers#19-paek-family-peek-pekk)
- **[Part XI — Support and niche polymers](FDM-Part-XI-Support-and-Niche)**
  - [20. Soluble support polymers (PVA, BVOH, proprietary)](FDM-Part-XI-Support-and-Niche#20-soluble-support-polymers-pva-bvoh-proprietary)
  - [21. Niche polymers (PHA, PCL, PVB)](FDM-Part-XI-Support-and-Niche#21-niche-polymers-pha-pcl-pvb)
- **[Part XII — Cross-cutting workflows](FDM-Part-XII-Cross-cutting-workflows)**
  - [22. Material selection decision framework](FDM-Part-XII-Cross-cutting-workflows#22-material-selection-decision-framework)
  - [23. Calibration workflow (unified)](FDM-Part-XII-Cross-cutting-workflows#23-calibration-workflow-unified)
  - [24. Bed adhesion strategy by polymer family](FDM-Part-XII-Cross-cutting-workflows#24-bed-adhesion-strategy-by-polymer-family)
  - [25. Multi-material and dual-hotend printing](FDM-Part-XII-Cross-cutting-workflows#25-multi-material-and-dual-hotend-printing)
  - [26. Post-processing strategies](FDM-Part-XII-Cross-cutting-workflows#26-post-processing-strategies)
  - [27. Cost and procurement landscape](FDM-Part-XII-Cross-cutting-workflows#27-cost-and-procurement-landscape)
  - [28. Tribological filaments](FDM-Part-XII-Cross-cutting-workflows#28-tribological-filaments)
  - [29. Fiber reinforcement fundamentals](FDM-Part-XII-Cross-cutting-workflows#29-fiber-reinforcement-fundamentals)
  - [30. Moisture management and drying hardware](FDM-Part-XII-Cross-cutting-workflows#30-moisture-management-and-drying-hardware)
  - [31. Testing and qualification workflow](FDM-Part-XII-Cross-cutting-workflows#31-testing-and-qualification-workflow)
  - [32. Design for FDM by material](FDM-Part-XII-Cross-cutting-workflows#32-design-for-fdm-by-material)
- **[Appendices](FDM-Appendices)**
  - [A. Master cross-polymer property comparison](FDM-Appendices#appendix-a--master-cross-polymer-property-comparison)
  - [B. Example calibrated filament profiles](FDM-Appendices#appendix-b--example-calibrated-filament-profiles)
  - [C. Brand index](FDM-Appendices#appendix-c--brand-index)
  - [D. Consolidated references](FDM-Appendices#appendix-d--consolidated-references)
  - [E. Regulatory and compliance quick reference](FDM-Appendices#appendix-e--regulatory-and-compliance-quick-reference)
  - [F. Glossary and abbreviations](FDM-Appendices#appendix-f--glossary-and-abbreviations)
  - [G. License and terms of use](FDM-Appendices#appendix-g--license-and-terms-of-use)
- **[Source manifest](Source-Manifest)**

---

### Preface

This volume is a single technical reference on the polymers used in engineering-grade FFF/FDM 3D printing, covering the commodity, engineering, and high-performance families a practitioner is likely to encounter. It uses one numbering scheme, one terminology set, and one bibliography throughout. Material common across polymer families - process physics, hardware tiers, and emissions safety - is consolidated into Part I (Foundations) and Part XII (Cross-cutting workflows) so it is stated once rather than repeated. The polymer-family-specific content is organized into Parts II-XI, with each chapter following the same outline (chemistry → property envelope → brand landscape → print process → application fit → post-processing) where the underlying material supports it.

The polymer-family ordering follows the rough commodity-to-specialty axis that practitioners actually traverse: commodity polymers (PLA, PETG, PCTG) and styrenics (ABS, ASA, HIPS) first, then engineering polyolefins (PP), polyamides (aliphatic nylons and PPA), and polycarbonate blends, then the elastomer family, the specialty engineering trio (PMMA, POM, PVDF), and the high-temperature tier (PPS, PSU/PPSU/PEI, PAEK), and finally the support and niche polymers. This is not a ranking by performance — it is a ranking by how a typical engineering build progresses from prototyping to functional service.

Three editorial principles apply throughout. First, data values are from manufacturer technical datasheets unless explicitly labeled otherwise; printed-specimen values are preferred to resin-pellet values where vendors disclose both, and resin-grade data points are flagged when used. **Second,** vendor marketing claims (especially around heat-resistance ceilings, food-contact compliance, and emissions) are reported as such and qualified where the empirical case is weak. **Third,** the author's own bench-measured calibration values for specific filament + nozzle combinations are included in Appendix [B](FDM-Appendices#appendix-b--example-calibrated-filament-profiles) as worked examples on a representative prosumer setup — these are marked as measured rather than vendor-supplied and should be treated as starting points rather than universal values.

What this document is _not_: it is not a tutorial for FFF/FDM beginners, not a comprehensive print-failure troubleshooting guide, not a recommendation engine for specific projects, and not a substitute for per-spool calibration on the actual machine. Calibration values cited are starting points. Brand surveys reflect public TDS availability as of early 2026 and will go stale; the polymer-chemistry foundations and process-physics principles will not.

Two polymer families that are technically in scope receive less coverage than they merit. PPS (polyphenylene sulfide), available in CF-filled grades from Bambu, Polymaker Fiberon, and Flashforge — and, from Polymaker alone among the three, in a GF-filled grade (Fiberon PPS-GF20, [§18.1](FDM-Part-X-High-Temperature-Polymers#181-pps-polyphenylene-sulfide)) — is summarized at the family level in Chapter [18](FDM-Part-X-High-Temperature-Polymers#18-pps-psu-ppsu-pei) but does not have a dedicated brand survey. The PAEK family (PEEK, PEKK, PEKK-CF) is summarized in Chapter [19](FDM-Part-X-High-Temperature-Polymers#19-paek-family-peek-pekk), with a brief accessibility-focused brand table (Table [19.1](FDM-Part-X-High-Temperature-Polymers#table-191--consumer-accessible-paek-filaments)); PPS receives family-level coverage without a dedicated brand survey.

Finally, three datasets and tools that inform this volume are referenced but not reproduced: a substantial body of independent third-party filament testing covering tensile, layer-adhesion, and thermal measurements; the author's published statistical analysis of community troubleshooting threads (~910 threads, 15-category classifier); and the Califlower Mk2 dimensional calibration methodology published on its creator's (Vector3D's) Printables profile. These appear in Appendix [D](FDM-Appendices#appendix-d--consolidated-references) references where individual data points are drawn from them.

---

[Part I — Foundations ›](FDM-Part-I-Foundations)

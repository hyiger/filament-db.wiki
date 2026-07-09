# FDM Polymers

_A Technical Reference_

Polymer chemistry, mechanical and thermal envelopes, calibration guidance, post-processing limits, and brand surveys for the polymer families that dominate engineering-grade FFF/FDM additive manufacturing.

- **Author:** hyiger
- **Compiled:** May 2026
- **Hardware envelope:** Prosumer FFF: nozzle to ~350 °C, bed to ~120 °C, chamber to ~65 °C, hardened nozzle (abrasive-rated)
- **Scope:** Polyesters, polyolefins, polyamides, polycarbonate blends, styrenics, elastomers, high-performance specialty polymers
- **Reading level:** Engineering practitioner; assumes FDM basics
- **License:** CC BY-NC-ND 4.0 - free, non-commercial use; see Appendix E

## Contents

- **[Part I — Foundations](FDM-Part-I-Foundations)**
  - [1. Scope, methodology, and data caveats](FDM-Part-I-Foundations#1-scope-methodology-and-data-caveats)
  - [2. FDM polymer taxonomy and the labeling problem](FDM-Part-I-Foundations#2-fdm-polymer-taxonomy-and-the-labeling-problem)
  - [3. Process physics common to all FDM polymers](FDM-Part-I-Foundations#3-process-physics-common-to-all-fdm-polymers)
  - [4. Hardware requirement tiers](FDM-Part-I-Foundations#4-hardware-requirement-tiers)
  - [5. Safety, emissions, and sustainability](FDM-Part-I-Foundations#5-safety-emissions-and-sustainability)
- **[Part II — PLA Family](FDM-Part-II-PLA-Family)**
  - [6. PLA family](FDM-Part-II-PLA-Family#6-pla-family)
- **[Part III — Polyester Family](FDM-Part-III-Polyester-Family)**
  - [7. PETG and the copolyester family](FDM-Part-III-Polyester-Family#7-petg-and-the-copolyester-family)
  - [8. PCTG — deep dive](FDM-Part-III-Polyester-Family#8-pctg--deep-dive)
  - [9. PET and reinforced PET grades](FDM-Part-III-Polyester-Family#9-pet-and-reinforced-pet-grades)
- **[Part IV — Styrenics Family](FDM-Part-IV-Styrenics-Family)**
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
  - [21. Niche biodegradables (PHA, PCL, PVB)](FDM-Part-XI-Support-and-Niche#21-niche-biodegradables-pha-pcl-pvb)
- **[Part XII — Cross-cutting workflows](FDM-Part-XII-Cross-cutting-workflows)**
  - [22. Material selection decision framework](FDM-Part-XII-Cross-cutting-workflows#22-material-selection-decision-framework)
  - [23. Calibration workflow (unified)](FDM-Part-XII-Cross-cutting-workflows#23-calibration-workflow-unified)
  - [24. Bed adhesion strategy by polymer family](FDM-Part-XII-Cross-cutting-workflows#24-bed-adhesion-strategy-by-polymer-family)
  - [25. Multi-material and dual-hotend printing](FDM-Part-XII-Cross-cutting-workflows#25-multi-material-and-dual-hotend-printing)
  - [26. Post-processing strategies](FDM-Part-XII-Cross-cutting-workflows#26-post-processing-strategies)
  - [27. Cost and procurement landscape](FDM-Part-XII-Cross-cutting-workflows#27-cost-and-procurement-landscape)
  - [28. Tribological filaments](FDM-Part-XII-Cross-cutting-workflows#28-tribological-filaments)
- **[Appendices](FDM-Appendices)**

---

<div align="justify">

### Preface

This vol­ume is a sin­gle tech­ni­cal ref­er­ence on the poly­mers used in en­gi­neer­ing-grade FFF/FDM 3D print­ing, cov­er­ing the com­mod­i­ty, en­gi­neer­ing, and high-per­for­mance fam­i­lies a prac­ti­tion­er is like­ly to en­counter. It uses one num­ber­ing scheme, one ter­mi­nol­o­gy set, and one bib­li­og­ra­phy through­out. Ma­te­ri­al com­mon across poly­mer fam­i­lies - process physics, hard­ware tiers, and emis­sions safe­ty - is consolidated into Part I (Foundations) and Part XII (Cross-cutting workflows) so it is stat­ed once rather than re­peat­ed. The polymer-family-specific content is organized into Parts II-XI, with each chap­ter fol­low­ing the same out­line (chem­istry → prop­er­ty en­ve­lope → brand land­scape → print process → ap­pli­ca­tion fit → post-pro­cess­ing) where the un­der­ly­ing ma­te­ri­al sup­ports it.

The poly­mer-fam­i­ly or­der­ing fol­lows the rough com­mod­i­ty-to-spe­cial­ty axis that prac­ti­tion­ers ac­tu­al­ly tra­verse: com­mod­i­ty poly­mers (PLA, PETG, PCTG) and styren­ics (ABS, ASA, HIPS) first, then en­gi­neer­ing poly­olefins (PP), polyamides (aliphat­ic ny­lons and PPA), and poly­car­bon­ate blends, then the elastomer family, the specialty engineering trio (PMMA, POM, PVDF), and the high-temperature tier (PPS, PSU/PPSU/PEI, PAEK), and finally the support and biodegradable niches. This is not a rank­ing by per­for­mance — it is a rank­ing by how a typ­i­cal en­gi­neer­ing build pro­gress­es from pro­to­typ­ing to func­tion­al ser­vice.

Three ed­i­to­ri­al prin­ci­ples apply through­out. First, data val­ues are from man­u­fac­tur­er tech­ni­cal datasheets un­less ex­plic­it­ly la­beled oth­er­wise; print­ed-spec­i­men val­ues are pre­ferred to resin-pel­let val­ues where ven­dors dis­close both, and resin-grade data points are flagged when used. **Sec­ond,** ven­dor mar­ket­ing claims (es­pe­cial­ly around heat-re­sis­tance ceil­ings, food-con­tact com­pli­ance, and emis­sions) are re­port­ed as such and qual­i­fied where the em­pir­i­cal case is weak. **Third,** the au­thor's own bench-mea­sured cal­i­bra­tion val­ues for spe­cif­ic fil­a­ment + noz­zle com­bi­na­tions are in­clud­ed in Ap­pen­dix B as worked ex­am­ples on a rep­re­sen­ta­tive pro­sumer setup — these are marked as mea­sured rather than ven­dor-sup­plied and should be treat­ed as start­ing points rather than uni­ver­sal val­ues.

What this doc­u­ment is _not_: it is not a tu­to­ri­al for FFF/FDM be­gin­ners, not a com­pre­hen­sive print-fail­ure trou­bleshoot­ing guide, not a rec­om­men­da­tion en­gine for spe­cif­ic projects, and not a sub­sti­tute for per-spool cal­i­bra­tion on the ac­tu­al ma­chine. Cal­i­bra­tion val­ues cited are start­ing points. Brand sur­veys re­flect pub­lic TDS avail­abil­i­ty as of early 2026 and will go stale; the poly­mer-chem­istry foun­da­tions and process-physics prin­ci­ples will not.

Two poly­mer fam­i­lies that are tech­ni­cal­ly in scope re­ceive less cov­er­age than they merit. PPS (polypheny­lene sul­fide), avail­able in CF-filled grades from Bambu, Poly­mak­er Fiberon, and Flash­forge, is sum­ma­rized at the fam­i­ly level in Chap­ter 18 but does not have a ded­i­cat­ed brand sur­vey. The PAEK fam­i­ly (PEEK, PEKK, PEKK-CF) is sim­i­lar­ly sum­ma­rized in Chap­ter 19. Both re­ceive fam­i­ly-level cov­er­age here rather than a ded­i­cat­ed brand sur­vey.

Fi­nal­ly, three datasets and tools that in­form this vol­ume are ref­er­enced but not re­pro­duced: a sub­stan­tial body of in­de­pen­dent third-party fil­a­ment test­ing cov­er­ing ten­sile, layer-ad­he­sion, and ther­mal mea­sure­ments; the au­thor's pub­lished sta­tis­ti­cal anal­y­sis of com­mu­ni­ty trou­bleshoot­ing threads (~910 threads, 15-cat­e­go­ry clas­si­fi­er); and the au­thor's cal­i­bra­tion method­ol­o­gy pub­lished on Print­a­bles. These ap­pear in Ap­pen­dix D ref­er­ences where in­di­vid­u­al data points are drawn from them.

</div>

---

[Part I — Foundations ›](FDM-Part-I-Foundations)

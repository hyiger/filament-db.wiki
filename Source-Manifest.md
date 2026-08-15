[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

## Source manifest

Per-table source map for every numbered table in the volume. Appendix D.6 is the ledger in the source→claim direction (a versioned source and the claims that depend on it); this page is the map in the table→source direction (a table and the basis, provenance state, and volatility of what it asserts). Together they answer the audit question the volume's own D.2 caveat raises: which values can be tied to an exact source revision, and which are traceable only to a vendor domain and retrieval window. `check-cross-references.py` fails if any table caption lacks a manifest row or any row lacks a table.

**Provenance vocabulary.** `versioned` — a specific document version or identifier is recorded in D.6. `ledgered` — the source is a D.6 row, but no version exists or was recorded (product pages, catalog listings). `domain+window` — manufacturer or resin TDS data per the D.2/D.3 domains, retrieved in the stated window; the original document revision was not recorded and is generally not recoverable. `bench` — author-measured on the B.1 reference setup. `independent` — measured by a named third party on their own rig, cited by permission and carrying that source's own method caveats (D.1). `synthesis` — consolidates other in-volume sections or tables and inherits their provenance. `standards` — sources identified by stable standard numbers (D.4).

**Volatility.** `stable` — chemistry and physics; does not drift. `process` — vendor process windows and property envelopes; drifts slowly with reformulation. `market` — brands, SKUs, prices, availability; drifts fast. `regulatory` — tracks rule-making; re-check on the D.5 cadence.

**Maintenance duty.** When a volatile table is re-verified: update its Checked cell here, and add or refresh the corresponding D.6 row (URL or document identifier, version if shown, check date) — the repository commit history is the record of each pass. A `domain+window` row upgraded with a recorded version becomes `versioned`.

| **Table** | **Location** | **Content** | **Source basis** | **Provenance** | **Volatility** | **Checked** |
| --- | --- | --- | --- | --- | --- | --- |
| **3.1** | Part I §3.5 | Drying protocols by family | Manufacturer TDS values across the D.2 makers | domain+window | process | August 2026 |
| **4.1** | Part I §4 | Hardware tiers and polymer accessibility | Volume's own tier taxonomy over chapter content | synthesis | stable | August 2026 |
| **5.1** | Part I §5.3 | Per-polymer emissions quick reference | Synthesis of §5.1–5.3; UL 2904 / NIOSH literature (D.4, D.6) | synthesis + standards | regulatory | August 2026 |
| **6.1** | Ch 6 §6.3 | PLA family property envelope | Resin and filament TDS ranges (D.2/D.3) | domain+window | process | May 2026 |
| **6.2** | Ch 6 §6.4 | PLA brand landscape | Vendor catalogs and TDS depth; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | market | August 2026 |
| **6.3** | Ch 6 §6.8 | PLA post-processing options | Synthesis of §26 methods applied to PLA | synthesis | stable | July 2026 |
| **7.1** | Ch 7 §7.2 | PETG property envelope | Filament TDS ranges (D.2); measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | process | July 2026 |
| **7.2** | Ch 7 §7.7 | PETG brand landscape | Vendor catalogs | domain+window | market | August 2026 |
| **8.1** | Ch 8 §8.1 | PETG–PCTG–Tritan monomers | Polymer chemistry literature; Eastman documentation | synthesis | stable | July 2026 |
| **8.2** | Ch 8 §8.2 | Eastman Tritan TX1001 resin data | Eastman TX1001 TDS (D.6 — revision not recorded); shrinkage row relabeled mm/mm (dimensionless ratio, values unchanged) under the metric-only convention (D.5) | ledgered | process | August 2026 |
| **8.3** | Ch 8 §8.3 | PCTG filament envelope by brand | Spectrum / Fiberlogy / FormFutura TDS + TX1001; heat-gap caveat per D.6 video sources; measured cross-check against the MyTechFun independent dataset (D.6); American Filament PCTG TDS ledgered as an off-cluster vendor point (D.6) | domain+window + ledgered + independent | process | July 2026 |
| **8.4** | Ch 8 §8.4 | PCTG chemical compatibility | Polyester chemistry + Eastman dishwasher/CRR data | synthesis | stable | August 2026 |
| **8.5** | Ch 8 §8.5 | PCTG brand landscape | Vendor catalogs; Essentium exit per 3D-Fuel announcement; 3D-Fuel color program and Essentium 2017 debut per CEO interview (D.6); Tangled Filament row re-verified against the vendor's live listing, July 2026; Atomic Filament row from vendor live listing, American Filament TDS ledgered (both D.6, July 2026); Atomic page inconsistency and the 3D-Fuel resin-identity note recorded August 2026 (D.6) | domain+window + ledgered | market | August 2026 |
| **8.6** | Ch 8 §8.7 | PCTG print parameters | Vendor TDS windows (3D-Fuel guidance pages ledgered, D.6) + bench PA value (Appendix B) | domain+window + ledgered + bench | process | August 2026 |
| **8.7** | Ch 8 §8.10 | PCTG post-processing options | Synthesis of §26 methods applied to PCTG | synthesis | stable | May 2026 |
| **9.1** | Ch 9 §9.3 | Reinforced PET vs PETG (qualitative by design) | Direction-of-effect synthesis; deliberately no filament numbers; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | stable | July 2026 |
| **9.2** | Ch 9 §9.4 | PET-GF15 calibrated profile | Bench-measured (B.1 setup) | bench | stable | 2025–2026 |
| **10.1** | Ch 10 §10.3 | Prusament ASA in-progress calibration | Bench-measured (B.1 setup) | bench | stable | 2025–2026 |
| **10.2** | Ch 10 §10.5 | Styrenic property envelope | Representative filament TDS ranges; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | process | July 2026 |
| **10.3** | Ch 10 §10.6 | Styrenic print parameters | Vendor TDS windows (PolyLite ASA bed window ledgered, D.6) + §23.6 convergence note; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + ledgered + independent | process | August 2026 |
| **11.1** | Ch 11 §11.2 | PP filament variants | Editorial taxonomy over vendor catalogs; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | market | August 2026 |
| **11.2** | Ch 11 §11.3 | PP property envelope | Prusament / Braskem / Fillamentum / Fiberlogy TDS — Prusament PP-CF and PP-GF TDSs V1.0 versioned (D.6); measured cross-check against the MyTechFun independent dataset (D.6) | domain+window, partly versioned + independent | process | August 2026 |
| **11.3** | Ch 11 §11.6 | PP print parameters | Vendor TDS windows (brand splits noted in text); measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | process | July 2026 |
| **11.4** | Ch 11 §11.10 | PP application selection | Editorial synthesis; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | stable (caption price cross-check: market) | August 2026 |
| **13.1** | Ch 13 §13.1 | Nylon subtypes, T<sub>m</sub>, moisture | Resin TDS data (D.3) + polymer literature | domain+window | stable | August 2026 |
| **13.2** | Ch 13 §13.3 | Nylon printed property envelope | Filament/resin TDS, dry and conditioned | domain+window | process | May 2026 |
| **13.3** | Ch 13 §13.5 | Nylon print parameters | Vendor TDS windows; PA66 split verified against T<sub>m</sub> data | domain+window | process | July 2026 |
| **13.4** | Ch 13 §13.6 | Nylon brand landscape | Vendor catalogs; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | market | July 2026 |
| **14.1** | Ch 14 §14.1 | PPA subtype family | Resin producers (Kuraray, Celanese, DSM (now Envalior) — D.3) | domain+window | stable | August 2026 |
| **14.2** | Ch 14 §14.2 | PPA vs aliphatic nylons | Synthesis of Tables 13.x/14.x + Bambu dry/wet data | synthesis | process | August 2026 |
| **14.3** | Ch 14 §14.3 | What "PAHT" means by vendor | Vendor packaging and product announcements | domain+window | market | May 2026 |
| **14.4** | Ch 14 §14.4 | PPA reinforcement variants | Editorial taxonomy over vendor catalogs; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | market | July 2026 |
| **14.5** | Ch 14 §14.5 | PPA brand property envelope | Vendor TDS 2024–2026 (D.2 domains) | domain+window | process | July 2026 |
| **14.6** | Ch 14 §14.6 | Bambu PPA-CF dry/wet data | Bambu Lab PPA-CF TDS V1.0 (dry values) + Bambu product page (wet/comparison columns) — both D.6 | versioned + ledgered | process | August 2026 |
| **14.7** | Ch 14 §14.7 | PPA print parameters | Vendor TDS windows; FibreX exemption page ledgered (D.6) | domain+window + ledgered | process | July 2026 |
| **15.1** | Ch 15 §15.3 | General-purpose PC blends | Vendor TDS; PolyMax PC V5.4 versioned (D.6); measured cross-check against the MyTechFun independent dataset (D.6) | domain+window, partly versioned + independent | process | July 2026 |
| **15.2** | Ch 15 §15.4 | PC-CF / PC-GF composites | Vendor TDS (Prusament, Spectrum, Ultrafuse, 3DXTech); measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | process | July 2026 |
| **15.3** | Ch 15 §15.5 | ESD-PC filaments | Vendor TDS (3DXTech, Prusament) | domain+window | process | May 2026 |
| **15.4** | Ch 15 §15.6 | FR-PC filaments | Ultrafuse PC/ABS FR TDS v1.2 (D.6); Bambu PC FR TDS | versioned + domain+window | process | August 2026 |
| **15.5** | Ch 15 §15.8 | PC family consolidated envelope | Synthesis of Tables 15.1–15.4 + §15.5/§15.7 vendor TDS values (domain+window) | synthesis + domain+window | process | August 2026 |
| **15.6** | Ch 15 §15.9 | PC print parameters | Vendor TDS windows; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | process | August 2026 |
| **15.7** | Ch 15 §15.10 | PC bed-adhesion strategies | Vendor guidance + community practice | synthesis | stable | May 2026 |
| **15.8** | Ch 15 §15.12 | PC brand landscape | Vendor catalogs; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | market | July 2026 |
| **16.1** | Ch 16 §16.1 | ISO 18064 TPE classes | ISO 18064:2022 (D.6 — clause-verified, incl. the ISO 18064:2022 §6.4 TPS subclass restructuring) | versioned | stable | July 2026 |
| **16.2** | Ch 16 §16.3 | Shore hardness landscape | Editorial synthesis; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | stable | July 2026 |
| **16.3** | Ch 16 §16.4 | Elastomer property envelope | Representative vendor/resin TDS ranges; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | process | August 2026 |
| **16.4** | Ch 16 §16.8 | Elastomer print parameters | Synthesis of §16.5–16.7 + B.2 bench profile | synthesis + bench | process | August 2026 |
| **16.5** | Ch 16 §16.10 | Elastomer brand landscape | Vendor catalogs (varioShore TPU ledgered, D.6); measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + ledgered + independent | market | August 2026 |
| **18.1** | Ch 18 §18.4 | High-temp polymer comparison | Vendor/resin TDS (3DXTech, SABIC, Syensqo — D.2/D.3); measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | process | August 2026 |
| **19.1** | Ch 19 §19.3 | PAEK brand landscape | Vendor catalogs | domain+window | market | July 2026 |
| **20.1** | Ch 20 §20.3 | Support filament landscape | Vendor catalogs | domain+window | market | August 2026 |
| **22.1** | Ch 22 §22.2 | Material selection walkthrough | Editorial synthesis over chapter content | synthesis | stable | August 2026 |
| **22.2** | Ch 22 §22.3 | Application quick reference | Editorial synthesis; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | stable | July 2026 |
| **24.1** | Ch 24 §24.1 | Bed adhesion by family | Synthesis of family chapters + vendor TDS | synthesis | stable | August 2026 |
| **24.2** | Ch 24 §24.2 | Build-plate adhesive products | Vendor product pages; TH3D ledgered (D.6) | domain+window + ledgered | market | July 2026 |
| **24.3** | Ch 24 §24.3 | Build-plate surface classes | Editorial taxonomy + vendor plate catalogs | synthesis | market | August 2026 |
| **25.1** | Ch 25 §25.2 | Chamber-temperature groupings | Editorial synthesis (vendor-scheme note in §11.9) | synthesis | stable | July 2026 |
| **26.1** | Ch 26 §26.2 | Solvent-smoothing compatibility | Polymer chemistry + EPA/OSHA/IARC regulatory notes (D.6) | synthesis + versioned (regulatory) | regulatory | August 2026 |
| **26.2** | Ch 26 §26.4 | Consolidated annealing schedules | Synthesis of §3.6/§6.6/§14.9/§15.11/§18.1/§19.1 + vendor protocols (Siraya ledgered, D.6); measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + ledgered + independent | process | August 2026 |
| **27.1** | Ch 27 §27.1 | Filament price tiers | Retail observation, early 2026; measured cross-check against the MyTechFun independent dataset (D.6) | domain+window + independent | market | August 2026 |
| **28.1** | Ch 28 §28.2 | Tribological filament survey | igus product pages (D.6) + vendor TDS | ledgered + domain+window | market | July 2026 |
| **29.1** | Ch 29 §29.3 | CF vs GF selection axes | Short-fiber composites engineering principles | synthesis | stable | July 2026 |
| **30.1** | Ch 30 §30.1 | Drying hardware classes | Editorial synthesis + community practice | synthesis | stable | July 2026 |
| **32.1** | Ch 32 §32.1 | Fit design by shrinkage class | Synthesis of §3.2 and §23.6 calibration outputs | synthesis | stable | July 2026 |
| **A.1** | Appendix A | Thermal envelope, all families | Synthesis of family chapters; PVDF cell versioned via Kynar 740 (D.6, note e) — the HDPE cell rests on representative-grade TDS data with no version recorded and remains domain-and-window; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis, partly versioned + independent | process | August 2026 |
| **A.2** | Appendix A | Mechanical envelope, all families | Synthesis of family chapters (resin-basis cells footnoted); measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | process | August 2026 |
| **A.3** | Appendix A | Process envelope and tiers | Synthesis of family chapters and Table 4.1; measured cross-check against the MyTechFun independent dataset (D.6) | synthesis + independent | process | August 2026 |
| **A.4** | Appendix A | Measured printed-part cross-check | MyTechFun comparative filament test database, 2026-07-16 edition (D.6), used by permission; medians computed over the 242-row FFF working set (the 31 tabulated family rows cover 230 of those rows; the 12 untabulated rows are cited inline — Table A.4 caption) | independent + versioned | process | August 2026 |
| **B.2** | Appendix B | Calibrated profiles, 0.4 mm | Bench-measured (B.1 setup, §23 method) | bench | stable | 2025–2026 |
| **B.3** | Appendix B | Calibrated profiles, 0.6 mm HF | Bench-measured (B.1 setup, §23 method) | bench | stable | 2025–2026 |
| **D.1** | Appendix D | Manufacturer TDS source map | The D.2 source list itself | synthesis | market | July 2026 |
| **E.1** | Appendix E | Regulatory orientation by family | Synthesis of §8.9/§15.x/§18.2/§19.4 + D.4 standards + ledgered items (Kynar UL94, EPA DCM) | synthesis + standards | regulatory | August 2026 |

<sub><em>The manifest states provenance; it does not upgrade it. Rows marked domain+window inherit the D.2 caveat in full — the original TDS revision was not recorded during compilation and is generally unrecoverable — and the re-verification path is forward-looking: check the live source, record it in D.6, update the row. Rows marked synthesis are only as current as the sections they consolidate. Checked dates: "May 2026" is the compilation window; "July 2026" means the table was created, corrected, or source-verified during the July 2026 review passes (itemized in the repository commit history); "August 2026" means the table was corrected or source-verified during the August 2026 review passes (accuracy-audit application and follow-ups — D.5); bench rows carry the measurement window.</em></sub>

---

[← Contents](FDM-Polymers-Technical-Reference)

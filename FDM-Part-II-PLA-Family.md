[FDM Polymers — A Technical Reference](FDM-Polymers-Technical-Reference) ›

<div align="justify">

## Part II — PLA Family

_The PLA family - the most-printed material in FDM and the natural starting point. Easy to print, biodegradable in principle, and the reference against which every other polymer's printability is judged._

### 6. PLA family

PLA (polylactic acid) is the most-produced biopolymer and the most-consumed FDM filament by volume. Sourced from corn-derived lactic acid, it processes at the lowest temperature and pressure of the mainstream structural filaments (only niche materials like PCL print cooler; PVB prints in a PLA-like 190–225 °C window), prints reliably without an enclosure, and generally sits among the lowest-emitting mainstream FDM materials under typical desktop printing conditions. The conventional “not strong” criticism of PLA misreads the material: PLA exceeds PETG on tensile strength and modulus and matches ABS on most non-impact metrics. The actual weaknesses are thermal (T<sub>g</sub> 55–65 °C) and notch sensitivity, not bulk tensile.

#### 6.1 PLA variants in the commercial market

**Standard PLA** is the base polymer; tensile strength 50–70 MPa, elongation 3–8%, brittle in notch loading. **PLA+ / Tough PLA / PolyMax PLA** blends impact modifiers (typically a flexible polymer phase or rubber) to raise notched impact at the cost of 10–20% tensile strength. **HTPLA (high-temperature PLA)** includes nucleating agents to accelerate crystallization; the as-printed part is weak but annealing raises crystallinity from <5% to 30%+, shifting HDT from ~55 °C to ~120 °C. **LW-PLA (lightweight PLA)** contains chemical foaming agents that activate at elevated nozzle temperatures, producing a part with 30–65% density reduction (colorFabb documents up to 65% weight reduction, ~0.43 g/cm<sup>3</sup>, at full foaming — the regime RC-aircraft work relies on); standard in RC aircraft. **PLA/PHA blends** (colorFabb, Fillamentum) combine PLA with polyhydroxyalkanoate for biodegradability and improved layer adhesion. **Filled PLAs** (wood, metal, glow, carbon, glass) are PLA matrix with cosmetic or modest functional additives.

#### 6.2 Property envelope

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

#### 6.3 Process and calibration

PLA prints on essentially any FDM hardware with minimal tuning. Nozzle 200–220 °C, bed 50–60 °C, fan 100% after layer 2 or 3, brass nozzle adequate for unfilled grades. Glue stick or hairspray on glass for adhesion; smooth PEI grips without adhesives. Metal-filled and glow-in-the-dark PLA require hardened nozzles (the fills are abrasive); wood-filled PLA is not abrasive — brass is fine — but wants a larger bore (≥0.5 mm) to resist clogging; LW-PLA is unfilled and no more abrasive than standard PLA, so brass nozzles are fine.

Calibration order matches the generic FDM workflow: temperature tower 190–220 °C in 5 °C steps, max volumetric flow (typically 12–18 mm<sup>3</sup>/s on standard hotends, up to 30 mm<sup>3</sup>/s on high-flow setups like CHT or Bambu HF), extrusion multiplier via single-wall cube, pressure advance bracket (0.020–0.040 typical), XY shrinkage compensation (0.3% standard). PLA is the calibration baseline for most printers.

#### 6.4 Application fit

PLA earns its dominant market share by being the right choice for prototyping, display models, RC aircraft (LW-PLA), educational and consumer 3D printing, and cosmetic parts that do not see service above 50 °C. It is _not_ the right choice for parts that see summer car interiors (above 70 °C inside; PLA creeps), repeated impact loading (brittle), long-term unprotected outdoor service (UV and humidity both degrade unannealed PLA), or parts under sustained mechanical load. Annealed HTPLA broadens the temperature window but does not fix the impact problem.

</div>

---

[← Contents](FDM-Polymers-Technical-Reference)  ·  [‹ Part I — Foundations](FDM-Part-I-Foundations)  ·  [Part III — Polyester Family ›](FDM-Part-III-Polyester-Family)

#!/usr/bin/env python3
"""Scan wiki Part files for filament-brand mentions, mapped to chapter numbers.
Counts chapters 1-32 plus Appendix B (calibration profiles). Appendix C (the
index itself), D (source lists), and E (cross-reference table) are excluded
by convention; A is reported separately for review."""
import re, os, collections

ROOT = "."
FILES = [f for f in os.listdir(ROOT) if f.startswith("FDM-") and f.endswith(".md")]

# brand -> regex (product lines count as brand mentions)
BRANDS = {
    "3D-Fuel": r"3D-Fuel|ReFuel",
    "3DXTech": r"3DXTech|3DXTECH|CarbonX|ThermaX|FluorX|3DXSTAT|FibreX|3DXLABS|3DXFLEX",
    "3D4Makers": r"3D4Makers",
    "American Filament": r"American Filament",
    "AzureFilm": r"AzureFilm",
    "Bambu Lab": r"Bambu",
    "BCN3D": r"BCN3D",
    "Braskem": r"Braskem|FL900PP|FL500PP|FL100PP|FL105PP|FL300PE|GR100PP|GR105PP",
    "colorFabb": r"colorFabb|allPHA|nGen|LW-PLA",
    "Creality": r"Creality",
    "Envalior": r"Envalior|Arnitel",
    "Eryone": r"Eryone",
    "eSun": r"eSun|eSUN|eTPU|ePLA",
    "Essentium": r"Essentium",
    "Fiberlogy": r"Fiberlogy",
    "Fillamentum": r"Fillamentum|Extrafill|Flexfill|NonOilen",
    "Fishy Filaments": r"Fishy Filaments|Porthcurno|OrCA",
    "Flashforge": r"Flashforge",
    "FormFutura": r"FormFutura|AthenaX|ApolloX|TitanX|Centaur|HDglass|Atlas Support",
    "Forward AM (BASF)": r"Forward AM|Ultrafuse",
    "Gizmo Dorks": r"Gizmo Dorks",
    "Hatchbox": r"Hatchbox",
    "Iemai": r"Iemai",
    "igus": r"\bigus\b|iglidur",
    "Intamsys": r"Intamsys",
    "Kexcelled": r"Kexcelled",
    "Nanovia": r"Nanovia",
    "NinjaTek": r"NinjaTek|NinjaFlex|Cheetah|Armadillo",
    "Nobufil": r"Nobufil",
    "Overture": r"Overture",
    "Polymaker": r"Polymaker|PolyMax|PolyLite|PolyTerra|PolySonic|PolyMide|PolyFlex|PolyDissolve|PolySupport|Fiberon",
    "PPprint": r"PPprint|P-filament|P-support|P-surface|P-adhesive|P-roller",
    "protopasta": r"protopasta|Protopasta",
    "Prusament": r"Prusament",
    "Push Plastic": r"Push Plastic",
    "Qidi": r"Qidi",
    "Raise3D": r"Raise3D",
    "Recreus": r"Recreus|FilaFlex|PP3D",
    "SainSmart": r"SainSmart",
    "Siraya Tech": r"Siraya|Fibreheart|Roamr|PEBA Air|Flex TPU Air",
    "Spectrum": r"Spectrum",
    "Sunlu": r"Sunlu",
    "Tangled Filament": r"Tangled Filament",
    "Taulman": r"Taulman|t-glase|PETT",
    "UltiMaker": r"UltiMaker",
    "Verbatim": r"Verbatim",
    "Yousu": r"Yousu",
}

chap_re = re.compile(r"^### (\d+)\. ")
appx_re = re.compile(r"^### Appendix ([A-G]) ")

hits = collections.defaultdict(lambda: collections.defaultdict(list))

for fn in sorted(FILES):
    cur = None
    with open(os.path.join(ROOT, fn), encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            m = chap_re.match(line)
            if m:
                cur = m.group(1)
            m = appx_re.match(line)
            if m:
                cur = "Appendix " + m.group(1)
            if cur is None:
                continue
            for brand, pat in BRANDS.items():
                if re.search(pat, line):
                    hits[brand][cur].append(lineno)

def chap_key(c):
    return (0, int(c)) if not c.startswith("Appendix") else (1, ord(c[-1]))

for brand in sorted(hits, key=str.lower):
    locs = hits[brand]
    parts = []
    for c in sorted(locs, key=chap_key):
        parts.append(f"{c}({len(locs[c])})")
    print(f"{brand}: {', '.join(parts)}")

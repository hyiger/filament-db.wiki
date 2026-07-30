#!/usr/bin/env python3
"""Brand-index generator/verifier for Appendix C. Run from the repo root.

Implements the counting rule stated in the Appendix C intro, as code:
- an entry counts every chapter 6-32 where the brand or its products are
  named (comparative and "notable absence" mentions included), plus
  Appendix B where the brand has a bench-measured calibration profile;
- Part I (chapters 1-5), Appendix A table notes, Appendix C itself,
  the Appendix D source lists, the Appendix E cross-reference table, and
  the Appendix F glossary do NOT create index entries;
- non-filament products do not count (per-brand carve-outs below);
- budget-tier names appearing only in passing generic lists get no row.

Modes:
  (no args)   print the computed brand -> chapter lists (generator output)
  --verify    compare computed lists against the checked-in Appendix C
              table; exit 1 on any drift
  --raw       exhaustive context listing (all chapters/appendices), for
              curation and debugging
"""
import re, os, sys, collections, subprocess

ROOT = "."

def wiki_pages():
    """Shared listing with check-cross-references.py and check-source-hygiene.sh:
    tracked or newly written, minus anything .gitignore lists."""
    out = subprocess.run(["git", "ls-files", "--cached", "--others",
                          "--exclude-standard", "*.md"],
                         capture_output=True, text=True, check=True).stdout.split()
    return sorted({f for f in out if os.path.exists(f)})

# The FDM- prefix filter is retained deliberately: chapter and appendix bodies
# live only on volume pages, and the prefix was until now the only thing keeping
# non-FDM report artifacts out of the brand counts.
FILES = [f for f in wiki_pages() if f.startswith("FDM-")]

INCLUDE_CHAPTERS = {str(n) for n in range(6, 33)}
INCLUDE_APPENDICES = {"B"}

# brand -> regex (product lines count as brand mentions)
BRANDS = {
    "3D-Fuel": r"3D-Fuel|ReFuel",
    "3D4Makers": r"3D4Makers",
    "3DXTech": r"3DXTech|3DXTECH|CarbonX|ThermaX|FluorX|3DXSTAT|FibreX|3DXLABS|3DXFLEX",
    "American Filament": r"American Filament",
    "Atomic Filament": r"Atomic Filament",  # full phrase: avoids color names like 3D-Fuel's "Atomic Purple"
    "AzureFilm": r"AzureFilm",
    "Bambu Lab": r"Bambu",
    "BCN3D": r"BCN3D",
    "Braskem": r"Braskem|FL900PP|FL500PP|FL100PP|FL105PP|FL300PE|GR100PP|GR105PP",
    "colorFabb": r"colorFabb|allPHA|nGen|LW-PLA",
    "Creality": r"Creality",
    "Envalior": r"Envalior|Arnitel",
    "eSun": r"eSun|eSUN|eTPU|ePLA",
    "Essentium": r"Essentium",
    "Fiberlogy": r"Fiberlogy",
    "Fillamentum": r"Fillamentum|Extrafill|Flexfill|NonOilen",
    "Fishy Filaments": r"Fishy Filaments|Porthcurno|OrCA",
    "Flashforge": r"Flashforge",
    "FormFutura": r"FormFutura|AthenaX|ApolloX|TitanX|Centaur|HDglass|Atlas Support",
    "Forward AM": r"Forward AM|Ultrafuse",
    "Gizmo Dorks": r"Gizmo Dorks",
    "Hatchbox": r"Hatchbox",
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
    # tracked for --raw visibility but excluded from index rows (see NO_ROW)
    "Eryone": r"Eryone",
    "Iemai": r"Iemai",
    "Yousu": r"Yousu",
}

# Policy: budget-tier names appearing only in passing generic lists (§11.5)
NO_ROW = {"Eryone", "Iemai", "Yousu"}

# Policy: non-filament products do not create index entries. Each carve-out
# names the chapter whose hits are hardware/adhesive rather than filament.
CONTEXT_EXCLUDE = {
    "Bambu Lab": {
        "8",   # "Bambu HF" high-flow hotend (Table 8.6) — hardware, not filament
        "24",  # build plates (§24.3) and Liquid Glue (Table 24.2) — not filament
    },
}

chap_re = re.compile(r"^### (\d+)\. ")
appx_re = re.compile(r"^### Appendix ([A-G]) ")

def scan():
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
    return hits

def chap_key(c):
    return (0, int(c)) if not c.startswith("Appendix") else (1, ord(c[-1]))

def policy_lists(hits):
    """Apply the counting rule: chapters 6-32 + Appendix B, minus carve-outs."""
    out = {}
    for brand, locs in hits.items():
        if brand in NO_ROW:
            continue
        keep = set()
        for c in locs:
            if c in CONTEXT_EXCLUDE.get(brand, set()):
                continue
            if c in INCLUDE_CHAPTERS:
                keep.add(c)
            elif c.startswith("Appendix") and c[-1] in INCLUDE_APPENDICES:
                keep.add(c)
        if keep:
            out[brand] = sorted(keep, key=chap_key)
    return out

def norm_name(s):
    """Strip bold markers and trailing parentheticals for matching:
    'Forward AM (BASF)' == 'Forward AM'; 'Envalior (formerly DSM)' == 'Envalior'."""
    s = s.strip().strip("*").strip()
    return re.sub(r"\s*\([^)]*\)\s*$", "", s)

def parse_appendix_c():
    """Extract brand -> chapter list from the checked-in Appendix C table."""
    rows = {}
    in_c = False
    with open(os.path.join(ROOT, "FDM-Appendices.md"), encoding="utf-8") as f:
        for line in f:
            if line.startswith("### Appendix C"):
                in_c = True
                continue
            if in_c and line.startswith("### Appendix"):
                break
            if in_c:
                m = re.match(r"^\| \*\*(.+?)\*\* \| .+ \| (.+?) \|\s*$", line)
                if m and m.group(1) != "Brand":
                    rows[norm_name(m.group(1))] = [c.strip() for c in m.group(2).split(",")]
    return rows

hits = scan()

if "--raw" in sys.argv:
    for brand in sorted(hits, key=str.lower):
        locs = hits[brand]
        parts = [f"{c}({len(locs[c])})" for c in sorted(locs, key=chap_key)]
        print(f"{brand}: {', '.join(parts)}")
    sys.exit(0)

computed = policy_lists(hits)

if "--verify" in sys.argv:
    published = parse_appendix_c()
    problems = []
    comp_by_norm = {norm_name(k): v for k, v in computed.items()}
    for name, chapters in published.items():
        if name in {norm_name(b) for b in NO_ROW}:
            problems.append(f"{name}: has a row but is on the NO_ROW list")
            continue
        if name not in comp_by_norm:
            problems.append(f"{name}: row in Appendix C but scanner computes no qualifying mentions")
            continue
        want = comp_by_norm[name]
        got = [c.strip() for c in chapters]
        if want != got:
            problems.append(f"{name}: Appendix C says [{', '.join(got)}], scanner computes [{', '.join(want)}]")
    for name in comp_by_norm:
        if name not in published:
            problems.append(f"{name}: qualifying mentions found but no Appendix C row")
    if problems:
        print(f"{len(problems)} BRAND-INDEX PROBLEMS:")
        for p in problems:
            print(" ", p)
        sys.exit(1)
    print(f"brand index verified: {len(published)} rows match the counting policy")
    sys.exit(0)

for brand in sorted(computed, key=str.lower):
    print(f"{brand}: {', '.join(computed[brand])}")

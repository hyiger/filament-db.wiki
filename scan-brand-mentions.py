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

The verifier is closed-world: it checks the curated Appendix C registry (the
BRANDS dict below and the checked-in table) against itself and the counting
rule — a brand absent from both is invisible to it. Two guards narrow that
gap: every brand named in Appendix C's own prose must have a registry row
(NO_ROW exemptions aside), and any case/spelling variant of a registry name
in countable text that the curated pattern misses is reported. Duplicate
registry rows are an error, not a silent overwrite.

Modes:
  (no args)   print the computed brand -> chapter lists (generator output)
  --verify    compare computed lists against the checked-in Appendix C
              table (closed-world registry verification, plus the guards
              above); exit 1 on any drift
  --raw       exhaustive context listing (all chapters/appendices), for
              curation and debugging
"""
import re, os, sys, collections
LINK_TARGET = re.compile(r"\]\([^)]*\)")   # link targets: anchor slugs are not brand mentions

from wiki_pages import pages

ROOT = "."

# Shared NUL-safe listing with the other validators (M-18): tracked pages
# only, so a filename with spaces cannot split into phantom paths.
# The FDM- prefix filter is retained deliberately: chapter and appendix bodies
# live only on volume pages, and the prefix was until now the only thing keeping
# non-FDM report artifacts out of the brand counts. The os.path.exists test
# drops tracked-but-deleted paths git still reports.
FILES = [f for f in pages() if f.startswith("FDM-") and os.path.exists(f)]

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
    "Bedrock 3D": r"Bedrock 3D",
    "Braskem": r"Braskem|FL900PP|FL500PP|FL100PP|FL105PP|FL300PE|GR100PP|GR105PP",
    "colorFabb": r"colorFabb|allPHA|nGen|LW-PLA",
    "Creality": r"Creality",
    "Envalior": r"Envalior|Arnitel",
    "eSun": r"eSun|eSUN|eTPU|ePLA",
    "Essentium": r"Essentium",
    "Extrudr": r"Extrudr|DuraPro",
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
    "Prima Creator": r"Prima Creator|PrimaCreator|PrimaSelect|PrimaValue",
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
    "Winkle": r"Winkle",
    "Yasin": r"Yasin",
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
                line = LINK_TARGET.sub("]", line)  # drop link targets: anchor slugs are not mentions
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
    """Extract brand -> chapter list from the checked-in Appendix C table.

    Returns (rows, dups, prose): a duplicate normalized brand name is an
    error, not a silent overwrite (M-23) — the first row wins and both rows
    are reported in dups; prose lists every BRANDS match on the section's
    non-table lines, each of which must resolve to a registry row."""
    rows, seen, dups, prose = {}, {}, [], []
    in_c = False
    with open(os.path.join(ROOT, "FDM-Appendices.md"), encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = LINK_TARGET.sub("]", line)
            if line.startswith("### Appendix C"):
                in_c = True
                continue
            if in_c and line.startswith("### Appendix"):
                break
            if not in_c:
                continue
            m = re.match(r"^\| \*\*(.+?)\*\* \| .+ \| (.+?) \|\s*$", line)
            if m and m.group(1) != "Brand":
                name = norm_name(m.group(1))
                if name in seen:
                    dups.append(f"{name}: duplicate registry row\n"
                                f"    FDM-Appendices.md:{seen[name][0]}: {seen[name][1]}\n"
                                f"    FDM-Appendices.md:{lineno}: {line.strip()}")
                    continue
                seen[name] = (lineno, line.strip())
                # chapter numbers may be wiki links after link-references.py: "[6](Page#anchor)"
                cell = re.sub(r"\[([^\]]+)\](?:\([^)]*\))?", r"\1", m.group(2))  # targets already dropped on read
                rows[name] = [c.strip() for c in cell.split(",")]
            elif not line.startswith("|"):
                for brand, pat in BRANDS.items():
                    if re.search(pat, line):
                        prose.append((lineno, line.strip(), brand))
    return rows, dups, prose

def variant_mentions(published):
    """Guard on the closed-world verify: a case/spelling variant of a registry
    name that the curated BRANDS pattern misses would silently undercount.
    Flags any countable-scope line where a registry name matches
    case-insensitively but the brand's own pattern does not."""
    pat_by_norm = {norm_name(b): p for b, p in BRANDS.items()}
    excl_by_norm = {norm_name(b): c for b, c in CONTEXT_EXCLUDE.items()}
    ci = {name: re.compile(r"\b" + re.escape(name) + r"\b", re.IGNORECASE)
          for name in published}
    out = []
    for fn in FILES:
        cur = None
        with open(os.path.join(ROOT, fn), encoding="utf-8") as f:
            for lineno, line in enumerate(f, 1):
                line = LINK_TARGET.sub("]", line)  # drop link targets: anchor slugs are not mentions
                m = chap_re.match(line)
                if m:
                    cur = m.group(1)
                m = appx_re.match(line)
                if m:
                    cur = "Appendix " + m.group(1)
                if cur is None or not (cur in INCLUDE_CHAPTERS or
                        (cur.startswith("Appendix") and cur[-1] in INCLUDE_APPENDICES)):
                    continue
                for name, rx in ci.items():
                    if cur in excl_by_norm.get(name, set()):
                        continue
                    pat = pat_by_norm.get(name)
                    if rx.search(line) and not (pat and re.search(pat, line)):
                        out.append(f"{name}: uncounted case/spelling variant\n"
                                   f"    {fn}:{lineno}: {line.strip()}")
    return out

hits = scan()

if "--raw" in sys.argv:
    for brand in sorted(hits, key=str.lower):
        locs = hits[brand]
        parts = [f"{c}({len(locs[c])})" for c in sorted(locs, key=chap_key)]
        print(f"{brand}: {', '.join(parts)}")
    sys.exit(0)

computed = policy_lists(hits)

if "--verify" in sys.argv:
    published, dups, prose = parse_appendix_c()
    problems = list(dups)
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
    for lineno, text, brand in prose:
        if brand in NO_ROW or norm_name(brand) in published:
            continue
        problems.append(f"{brand}: named in Appendix C prose but has no registry row\n"
                        f"    FDM-Appendices.md:{lineno}: {text}")
    problems += variant_mentions(published)
    if problems:
        print(f"{len(problems)} BRAND-INDEX PROBLEMS:")
        for p in problems:
            print(" ", p)
        sys.exit(1)
    print(f"brand index verified: {len(published)} registry rows match the counting policy")
    sys.exit(0)

for brand in sorted(computed, key=str.lower):
    print(f"{brand}: {', '.join(computed[brand])}")

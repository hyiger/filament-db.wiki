#!/usr/bin/env python3
"""Cross-reference verifier for the filament-db wiki. Run from the repo root.

Checks:
- section refs (§N.M / §N) against chapter/subsection headings
- Table/Chapter/Appendix references tokenized as full lists and ranges:
  every list element and both range endpoints must resolve, and malformed
  identifiers fail instead of being skipped
- duplicate definitions: a chapter, subsection, appendix, bold appendix
  label, or table heading defined twice fails with both locations
- markdown links, inline AND reference-style: cross-page (Page / Page.md /
  Page#anchor) and same-page (#anchor), URL-decoded, normalized per GitHub
  anchor rules, with duplicate-slug suffixing (-1, -2, …) modeled exactly
- Source-Manifest rows: seven columns each; non-empty id/location/content/
  source; provenance classes from the manifest's own legend vocabulary;
  volatility stable/process/market/regulatory; Checked as "Month YYYY"
  (bench rows may carry a YYYY–YYYY measurement window); one chapter row
  for exactly the chapters that define no numbered table; and every table
  heading has a manifest row and every manifest row a real table
"""
import re, os, sys, collections, urllib.parse

REQUIRE_LINKS = "--require-links" in sys.argv      # enforced once link-references.py is in use
LINK_EXEMPT = {"README.md", "_Sidebar.md", "_Footer.md"}

from wiki_pages import pages, slugify

ROOT = "."
MANIFEST_PAGE = "Source-Manifest"

mdfiles = pages()

# ---- collect definitions (id -> [file:line, …]; more than one is a defect) ----
sections = {}        # "13" chapters, "13.7" subsections
tables = {}          # "13.3", "A.1", "B.2" (##### Table … headings)
appendices = {}      # "A".."G"
appx_labels = {}     # "D.5", "B.2", "G.1" (bold labels at line start)
appx_mentions = set()# bold X.n anywhere: valid ref targets, not definitions
page_anchors = {}    # page -> set of anchors (with GitHub dup suffixes)
refdefs = {}         # file -> {label: (target, line)} reference-style link defs

chap_re = re.compile(r"^### (\d+)\. ")
sub_re = re.compile(r"^#### (\d+)\.(\d+) ")
appx_re = re.compile(r"^### Appendix ([A-G]) ")
bold_sub_re = re.compile(r"^(?:\*\*|#{3,6} )([A-G])\.(\d+) ")   # appendix subdivisions: headings (H-09) or legacy bold labels
tbl_cap_re = re.compile(r"<em>Table ((\d+|[A-G])\.(\d+)) ")
tbl_head_re = re.compile(r"^##### Table ((\d+|[A-G])\.(\d+)) — ")  # the table heading defines the table
head_re = re.compile(r"^(#{1,6}) (.*)")          # H1 anchors are valid targets too
refdef_re = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*(\S+)")

for fn in mdfiles:
    counts = collections.Counter()
    anchors = set()
    defs = {}
    with open(os.path.join(ROOT, fn), encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            where = f"{fn}:{lineno}"
            m = chap_re.match(line)
            if m: sections.setdefault(m.group(1), []).append(where)
            m = sub_re.match(line)
            if m: sections.setdefault(f"{m.group(1)}.{m.group(2)}", []).append(where)
            m = appx_re.match(line)
            if m: appendices.setdefault(m.group(1), []).append(where)
            m = bold_sub_re.match(line)
            if m: appx_labels.setdefault(f"{m.group(1)}.{m.group(2)}", []).append(where)
            m = tbl_head_re.match(line)
            if m: tables.setdefault(m.group(1), []).append(where)
            for m in tbl_cap_re.finditer(line):
                tables.setdefault(m.group(1), []).append(where)
            m = head_re.match(line)
            if m:
                base = slugify(m.group(2))
                # GitHub suffixes duplicate heading slugs: first bare, then -1, -2, …
                anchors.add(base if counts[base] == 0 else f"{base}-{counts[base]}")
                counts[base] += 1
            for m in re.finditer(r"\*\*([A-G])\.(\d+)\b", line):
                appx_mentions.add(f"{m.group(1)}.{m.group(2)}")
            m = refdef_re.match(line)
            if m: defs[m.group(1).lower()] = (m.group(2), lineno)
    page_anchors[fn[:-3]] = anchors
    refdefs[fn] = defs

problems = []

# ---- duplicate definitions: exactly one home per identifier ----
for kind, defined in (("chapter/section", sections), ("Table heading", tables),
                      ("Appendix", appendices), ("appendix label", appx_labels)):
    for ident, locs in defined.items():
        if len(locs) > 1:
            problems.append(f"{locs[0]}: duplicate {kind} definition {ident}"
                            f" (also at {'; '.join(locs[1:])})")

section_ids = set(sections)
table_ids = set(tables)
appendix_ids = set(appendices)
appx_sub_ids = set(appx_labels) | appx_mentions

# ---- Table/Chapter/Appendix reference lists: "Tables 15.1–15.4, A.1 and E.1" ----
DASHES = "–-"                                    # en dash and hyphen both form ranges
kw_re = re.compile(r"\b(Tables?|Chapters?|Ch|Appendices|Appendix)\b ")
id_res = {"Table": re.compile(r"(?:\d+|[A-G])\.(?:\d+|x)\b"),
          "Chapter": re.compile(r"\d+\b"),
          "Appendix": re.compile(r"[A-Z]\b(?:\.\d+)?")}
sep_re = re.compile(r",\s+(?:and\s+|or\s+)?|\s+(?:and|or)\s+|/")
junk_re = re.compile(r"[\w.]+")

def ref_items(kind, line, pos):
    """Tokenize the identifier list at pos: elements split by ',', 'and', 'or'
    or '/', ranges by en dash or hyphen. Yields ('id', ident, lead) for every
    list element and both range endpoints, ('bad', text, lead) for malformed
    identifiers; a plain word — or a prose number after a comma, "Table A.4,
    13 of its 14 rows" — ends the list."""
    id_re = id_res[kind]
    lead = True
    while True:
        m = id_re.match(line, pos)
        if not m:
            j = junk_re.match(line, pos)
            if j and j.group(0)[0].isdigit() and (lead or re.search(r"\.[\dx]", j.group(0))):
                yield ("bad", j.group(0), lead)  # number-shaped but not a valid id
            return
        pos = m.end()
        if kind == "Chapter" and re.match(r"\.\d", line[pos:pos + 2]):
            yield ("bad", m.group(0) + junk_re.match(line, pos).group(0), lead)
            return
        yield ("id", m.group(0), lead)
        if pos < len(line) and line[pos] in DASHES:   # range: check BOTH endpoints
            m2 = id_re.match(line, pos + 1)
            if not m2:
                j = junk_re.match(line, pos + 1)
                if j and j.group(0)[0].isdigit():
                    yield ("bad", m.group(0) + line[pos] + j.group(0), lead)
                return
            if m.group(0)[0].isdigit() != m2.group(0)[0].isdigit():
                # a range must stay in one domain: "Tables 6.1–A.1" is
                # malformed even when both endpoints resolve
                yield ("bad", m.group(0) + line[pos] + m2.group(0), lead)
            else:
                yield ("id", m2.group(0), lead)
            pos = m2.end()
        m = sep_re.match(line, pos)
        if not m: return
        pos = m.end()
        lead = False

def check_ref(kind, ident, where, lead=True):
    if kind == "Table":
        if ident.endswith(".x"):                 # series ref like "Tables 13.x"
            if not any(t.startswith(ident[:-1]) for t in table_ids):
                problems.append(f"{where}: Table series {ident} matches no heading")
        elif ident in table_ids:
            pass
        elif not lead and ident[0].isalpha() and ident in appx_sub_ids:
            pass                                 # citation list: "Table A.4, D.6"
        else:
            problems.append(f"{where}: Table {ident} heading not found")
    elif kind == "Chapter":
        if ident not in section_ids:
            problems.append(f"{where}: Chapter {ident} not found")
    else:
        if ident[0] not in appendix_ids:
            problems.append(f"{where}: Appendix {ident[0]} not found")
        if "." in ident and ident not in appx_sub_ids:
            problems.append(f"{where}: Appendix {ident} label not found")

# ---- markdown links: inline and reference-style, decoded and normalized ----
link_re = re.compile(r"!?\[[^\]]*\]\((<[^>]*>|[^)\s]*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)")
refuse_re = re.compile(r"\[([^\]]+)\]\[([^\]]*)\]")
label_re = re.compile(r"!?\[([^\]]*)\]\((?:<[^>]*>|[^)\s]*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)")

def render_links(line):
    """The reference scans must see what a READER sees: after link-references.py
    every identifier is inside a link, so "Table [6.1](…)" is a reference to
    Table 6.1. Scanning the raw line skips every linked identifier — the
    bracket stops the list parser dead (F11, 2026-09-19 audit) — and scanning
    the link-STRIPPED line the unlinked-reference check uses would skip them
    too. Link targets are a different question and are checked on the raw line
    by check_target: the label says which identifier is meant, the target says
    where it points, and both have to be right."""
    return refuse_re.sub(lambda m: m.group(1), label_re.sub(lambda m: m.group(1), line))
scheme_re = re.compile(r"[A-Za-z][A-Za-z0-9+.\-]*:")

def check_target(where, page, raw):
    t = raw.strip()
    if t.startswith("<") and t.endswith(">"):
        t = t[1:-1].strip()
    if not t:
        problems.append(f"{where}: empty link target")
        return
    if scheme_re.match(t) or t.startswith("//"):
        return                                   # external URL / mailto
    t = urllib.parse.unquote(t)
    target, hash_, frag = t.partition("#")
    name = target[:-3] if target.endswith(".md") else target  # both forms valid
    if target and name not in page_anchors:
        problems.append(f"{where}: wiki page '{target}' missing")
        return
    if hash_:
        dest = name if target else page
        # Exact match against the generated anchor inventory. Generating an
        # anchor from a heading and resolving a link to one are different
        # operations: re-slugifying the fragment made the check accept any
        # spelling that happens to normalize the same way — "#61-polymer-
        # chemistry!" for "#61-polymer-chemistry" — which GitHub does not
        # resolve (F12, 2026-09-19 audit).
        if frag not in page_anchors[dest]:
            problems.append(f"{where}: anchor '#{frag}' not in {dest}")

# ---- scan references ----
for fn in mdfiles:
    page = fn[:-3]
    with open(os.path.join(ROOT, fn), encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            where = f"{fn}:{lineno}"
            shown = render_links(line)          # identifiers as the reader reads them
            # §N.M and §N
            for m in re.finditer(r"§(\d+)(?:\.(\d+))?", shown):
                ref = m.group(1) + ("." + m.group(2) if m.group(2) else "")
                if ref not in section_ids:
                    problems.append(f"{where}: §{ref} not found")
            # §N.M ranges like §15.5–15.6
            for m in re.finditer(r"§\d+\.\d+–(\d+\.\d+)", shown):
                if m.group(1) not in section_ids:
                    problems.append(f"{where}: §range end {m.group(1)} not found")
            # Table/Chapter/Appendix refs, incl. lists and ranges
            for m in kw_re.finditer(shown):
                kind = ("Table" if m.group(1).startswith("Table")
                        else "Appendix" if m.group(1).startswith("Append") else "Chapter")
                for tok, val, lead in ref_items(kind, shown, m.end()):
                    if tok == "bad":
                        problems.append(f"{where}: malformed {kind} reference '{val}'")
                    else:
                        check_ref(kind, val, where, lead)
            # bare appendix-section refs like "the D.6 ledger", "B.3", "A.1" (not versions)
            for m in re.finditer(r"(?<![\w.$])([A-G])\.(\d+)\b(?!\.\d)", shown):
                ref = f"{m.group(1)}.{m.group(2)}"
                if re.search(rf"Table {re.escape(ref)}", shown):
                    continue
                if ref not in appx_sub_ids and ref not in table_ids:
                    problems.append(f"{where}: bare ref {ref} matches no appendix label or table")
            # H-09: after link-references.py has run, a plain-text reference is a
            # regression — every §, Table, Chapter, Appendix and X.N token must
            # sit inside a link (headings excepted: they are the definitions).
            if REQUIRE_LINKS and fn not in LINK_EXEMPT and not line.startswith("#"):
                bare = re.sub(r"`[^`]*`|\[[^\]]*\]\([^)]*\)|\[[^\]]*\]\[[^\]]*\]", " ", line)
                for m in re.finditer(r"§\d+(?:\.\d+)?|\bTables? (?:\d+|[A-G])\.\d+(?!x)"
                                     r"|\bChapters? \d+|\bCh \d+|\bAppendi(?:x|ces) [A-G]\b"
                                     r"|(?<![\w.$])[A-G]\.\d+\b(?!\.\d)", bare):
                    problems.append(f"{where}: unlinked reference '{m.group(0)}' — run link-references.py")
            # wiki links: inline …](Page), …](Page#anchor), …](#anchor)
            for m in link_re.finditer(line):
                check_target(where, page, m.group(1))
            # wiki links: reference-style […][label] and collapsed […][]
            for m in refuse_re.finditer(line):
                label = (m.group(2) or m.group(1)).lower()
                if label in refdefs[fn]:
                    check_target(where, page, refdefs[fn][label][0])
                else:
                    problems.append(f"{where}: reference link '[{m.group(2) or m.group(1)}]'"
                                    " has no definition")
    for label, (target, dlineno) in refdefs[fn].items():
        check_target(f"{fn}:{dlineno}", page, target)

# ---- Source-Manifest rows: seven columns on the documented vocabulary ----
MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")
month_re = re.compile(r"(?:%s) \d{4}$" % "|".join(MONTHS))
window_re = re.compile(r"\d{4}[–-]\d{4}$")       # bench measurement window
tbl_row_re = re.compile(r"^\*\*((?:\d+|[A-G])\.\d+)\*\*$")
ch_row_re = re.compile(r"^\*\*Ch (\d+)\*\*$")
COLS = ("row id", "location", "content", "source basis",
        "provenance", "volatility", "Checked")

manifest_path = os.path.join(ROOT, MANIFEST_PAGE + ".md")
if not os.path.exists(manifest_path):
    problems.append(f"{MANIFEST_PAGE}.md missing — every table heading must have a manifest row")
else:
    with open(manifest_path, encoding="utf-8") as f:
        mlines = f.readlines()
    prov_vocab = set()
    for line in mlines:
        if line.startswith("**Provenance vocabulary.**"):
            prov_vocab = set(re.findall(r"`([^`]+)`", line))
    if not prov_vocab:
        problems.append(f"{MANIFEST_PAGE}.md: '**Provenance vocabulary.**' legend not found")
    prov_comp_re = re.compile(r"(?:%s)(?:, partly versioned)?(?: \(.+\))?$"
                              % "|".join(sorted(map(re.escape, prov_vocab),
                                                key=len, reverse=True)))
    vol_re = re.compile(r"(?:stable|process|market|regulatory)(?: \(.+\))?$")
    manifest_rows = {}   # table id -> [lineno, …]
    chapter_rows = {}    # chapter -> [lineno, …]
    for lineno, line in enumerate(mlines, 1):
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c).strip() for c in s.strip("|").split("|")]  # ids may be links
        if cells[0] in ("**Table**", "**Chapter**") or set(cells[0]) <= set("- "):
            continue                             # header / separator rows
        where = f"{MANIFEST_PAGE}.md:{lineno}"
        mt = tbl_row_re.match(cells[0])
        mc = ch_row_re.match(cells[0])
        if not mt and not mc:
            problems.append(f"{where}: unrecognized manifest row id {cells[0]!r}")
            continue
        if mt: manifest_rows.setdefault(mt.group(1), []).append(lineno)
        else: chapter_rows.setdefault(mc.group(1), []).append(lineno)
        if len(cells) != 7:
            problems.append(f"{where}: expected 7 columns, found {len(cells)}")
            continue
        for i in (1, 2, 3):
            if not cells[i]:
                problems.append(f"{where}: empty {COLS[i]} column")
        if prov_vocab:
            for part in cells[4].split(" + "):
                if not prov_comp_re.match(part):
                    problems.append(f"{where}: provenance {part!r} not in the"
                                    " manifest's documented vocabulary")
        if not vol_re.match(cells[5]):
            problems.append(f"{where}: volatility {cells[5]!r} not stable/process/market/regulatory")
        bench = re.search(r"\bbench\b", cells[4])
        if not (month_re.match(cells[6]) or (bench and window_re.match(cells[6]))):
            problems.append(f"{where}: Checked {cells[6]!r} is not 'Month YYYY'"
                            + (" or a bench YYYY–YYYY window" if bench else ""))
    for t, lns in sorted(manifest_rows.items()):
        if len(lns) > 1:
            problems.append(f"{MANIFEST_PAGE}.md:{lns[1]}: duplicate manifest row {t}"
                            f" (first at line {lns[0]})")
    for c, lns in sorted(chapter_rows.items()):
        if len(lns) > 1:
            problems.append(f"{MANIFEST_PAGE}.md:{lns[1]}: duplicate chapter row Ch {c}"
                            f" (first at line {lns[0]})")
    for t in sorted(table_ids - set(manifest_rows)):
        problems.append(f"{MANIFEST_PAGE}.md: no manifest row for Table {t}")
    for t in sorted(set(manifest_rows) - table_ids):
        problems.append(f"{MANIFEST_PAGE}.md: manifest row {t} has no matching table heading")
    # chapters that define no numbered table need exactly one chapter row
    chapters = {c for c in section_ids if "." not in c}
    tableless = {c for c in chapters if not any(t.startswith(c + ".") for t in table_ids)}
    for c in sorted(tableless - set(chapter_rows), key=int):
        problems.append(f"{MANIFEST_PAGE}.md: no chapter row for Ch {c},"
                        " which defines no numbered table")
    for c in sorted(set(chapter_rows) - tableless, key=int):
        where = f"{MANIFEST_PAGE}.md:{chapter_rows[c][0]}"
        if c in chapters:
            problems.append(f"{where}: chapter row Ch {c}, but chapter {c} defines numbered tables")
        else:
            problems.append(f"{where}: chapter row Ch {c} matches no chapter heading")

print(f"chapters+sections defined: {len(sections)}; tables: {len(tables)}; appendices: {sorted(appendices)}")
if problems:
    print(f"\n{len(problems)} PROBLEMS:")
    for p in problems:
        print(" ", p)
    sys.exit(1)
print("all cross-references resolve; manifest covers all tables")

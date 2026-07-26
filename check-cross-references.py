#!/usr/bin/env python3
"""Cross-reference verifier for the filament-db wiki. Run from the repo root.

Checks:
- section refs (§N.M / §N) against chapter/subsection headings
- Table refs (N.M, X.N) against <em>Table …</em> captions
- Chapter and Appendix references, including bold appendix-section labels
- wiki links: cross-page (Page / Page#anchor) AND same-page (#anchor),
  with GitHub duplicate-slug suffixing (-1, -2, …) modeled exactly
- Source-Manifest coverage: every table caption has a manifest row and
  every manifest row corresponds to a real table
"""
import re, os, sys, collections, subprocess

ROOT = "."
MANIFEST_PAGE = "Source-Manifest"

def wiki_pages():
    """Wiki source pages: tracked or newly written, minus anything .gitignore
    lists — that is where report artifacts are registered. Shared listing with
    check-source-hygiene.sh and scan-brand-mentions.py. The os.path.exists
    filter drops tracked-but-deleted paths, which git still reports."""
    out = subprocess.run(["git", "ls-files", "--cached", "--others",
                          "--exclude-standard", "*.md"],
                         capture_output=True, text=True, check=True).stdout.split()
    return sorted({f for f in out if os.path.exists(f)})

mdfiles = wiki_pages()

def slugify(h):
    s = h.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)   # GitHub: drop punctuation, keep word chars/space/hyphen
    return s.replace(" ", "-")

# ---- collect definitions ----
sections = set()        # "13" chapters, "13.7" subsections
tables = set()          # "13.3", "A.1", "B.2"
appendices = set()      # "A".."G"
appx_subsections = set()# "D.5", "B.2", "G.1" (bold labels)
page_anchors = {}       # page -> set of anchors (with GitHub dup suffixes)

chap_re = re.compile(r"^### (\d+)\. ")
sub_re = re.compile(r"^#### (\d+)\.(\d+) ")
appx_re = re.compile(r"^### Appendix ([A-G]) ")
bold_sub_re = re.compile(r"^\*\*([A-G])\.(\d+) ")
tbl_cap_re = re.compile(r"<em>Table ((\d+|[A-G])\.(\d+)) ")
head_re = re.compile(r"^(#{2,6}) (.*)")

for fn in mdfiles:
    counts = collections.Counter()
    anchors = set()
    with open(os.path.join(ROOT, fn), encoding="utf-8") as f:
        for line in f:
            m = chap_re.match(line)
            if m: sections.add(m.group(1))
            m = sub_re.match(line)
            if m: sections.add(f"{m.group(1)}.{m.group(2)}")
            m = appx_re.match(line)
            if m: appendices.add(m.group(1))
            m = bold_sub_re.match(line)
            if m: appx_subsections.add(f"{m.group(1)}.{m.group(2)}")
            for m in tbl_cap_re.finditer(line):
                tables.add(m.group(1))
            m = head_re.match(line)
            if m:
                base = slugify(m.group(2))
                # GitHub suffixes duplicate heading slugs: first bare, then -1, -2, …
                anchors.add(base if counts[base] == 0 else f"{base}-{counts[base]}")
                counts[base] += 1
            for m in re.finditer(r"\*\*([A-G])\.(\d+)\b", line):
                appx_subsections.add(f"{m.group(1)}.{m.group(2)}")
    page_anchors[fn[:-3]] = anchors

problems = []

# ---- scan references ----
for fn in mdfiles:
    page = fn[:-3]
    with open(os.path.join(ROOT, fn), encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            # §N.M and §N
            for m in re.finditer(r"§(\d+)(?:\.(\d+))?", line):
                ref = m.group(1) + ("." + m.group(2) if m.group(2) else "")
                if ref not in sections:
                    problems.append(f"{fn}:{lineno}: §{ref} not found")
            # §N.M ranges like §15.5–15.6
            for m in re.finditer(r"§\d+\.\d+–(\d+\.\d+)", line):
                if m.group(1) not in sections:
                    problems.append(f"{fn}:{lineno}: §range end {m.group(1)} not found")
            # Table refs
            for m in re.finditer(r"Table ((\d+|[A-G])\.(\d+))", line):
                if m.group(1) not in tables:
                    problems.append(f"{fn}:{lineno}: Table {m.group(1)} caption not found")
            # Chapter refs
            for m in re.finditer(r"Chapters? (\d+)(?:–(\d+))?", line):
                for g in (m.group(1), m.group(2)):
                    if g and g not in sections:
                        problems.append(f"{fn}:{lineno}: Chapter {g} not found")
            for m in re.finditer(r"\bCh (\d+)", line):
                if m.group(1) not in sections:
                    problems.append(f"{fn}:{lineno}: Ch {m.group(1)} not found")
            # Appendix refs
            for m in re.finditer(r"Appendix ([A-G])\b(?:\.(\d+))?", line):
                if m.group(1) not in appendices:
                    problems.append(f"{fn}:{lineno}: Appendix {m.group(1)} not found")
                if m.group(2) and f"{m.group(1)}.{m.group(2)}" not in appx_subsections:
                    problems.append(f"{fn}:{lineno}: Appendix {m.group(1)}.{m.group(2)} label not found")
            # bare appendix-section refs like "the D.6 ledger", "B.3", "A.1" (not versions)
            for m in re.finditer(r"(?<![\w.$])([A-G])\.(\d+)\b(?!\.\d)", line):
                ref = f"{m.group(1)}.{m.group(2)}"
                if re.search(rf"Table {re.escape(ref)}", line):
                    continue
                if ref not in appx_subsections and ref not in tables:
                    problems.append(f"{fn}:{lineno}: bare ref {ref} matches no appendix label or table")
            # wiki links: cross-page (Page or Page#anchor)
            for m in re.finditer(r"\]\(([A-Za-z0-9_][A-Za-z0-9_-]*)(#[A-Za-z0-9\-]+)?\)", line):
                target, anchor = m.group(1), m.group(2)
                if target.startswith("http"):
                    continue
                if target not in page_anchors:
                    problems.append(f"{fn}:{lineno}: wiki page '{target}' missing")
                elif anchor and anchor[1:] not in page_anchors[target]:
                    problems.append(f"{fn}:{lineno}: anchor '{anchor}' not in {target}")
            # wiki links: same-page (#anchor)
            for m in re.finditer(r"\]\((#[A-Za-z0-9\-]+)\)", line):
                anchor = m.group(1)[1:]
                if anchor not in page_anchors.get(page, set()):
                    problems.append(f"{fn}:{lineno}: same-page anchor '#{anchor}' not in {page}")

# ---- Source-Manifest coverage ----
manifest_path = os.path.join(ROOT, MANIFEST_PAGE + ".md")
if not os.path.exists(manifest_path):
    problems.append(f"{MANIFEST_PAGE}.md missing — every table caption must have a manifest row")
else:
    manifest_rows = set()
    row_re = re.compile(r"^\| \*\*((\d+|[A-G])\.\d+)\*\* \|")
    with open(manifest_path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            m = row_re.match(line)
            if m:
                if m.group(1) in manifest_rows:
                    problems.append(f"{MANIFEST_PAGE}.md:{lineno}: duplicate manifest row {m.group(1)}")
                manifest_rows.add(m.group(1))
    for t in sorted(tables - manifest_rows):
        problems.append(f"{MANIFEST_PAGE}.md: no manifest row for Table {t}")
    for t in sorted(manifest_rows - tables):
        problems.append(f"{MANIFEST_PAGE}.md: manifest row {t} has no matching table caption")

print(f"chapters+sections defined: {len(sections)}; tables: {len(tables)}; appendices: {sorted(appendices)}")
if problems:
    print(f"\n{len(problems)} PROBLEMS:")
    for p in problems:
        print(" ", p)
    sys.exit(1)
print("all cross-references resolve; manifest covers all tables")

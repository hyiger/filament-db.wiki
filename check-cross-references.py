#!/usr/bin/env python3
"""Cross-reference verifier for the filament-db wiki.
Checks: section refs (§N.M / §N), Table refs (N.M, X.N), Chapter refs,
Appendix refs and bold subsection labels, and wiki links with anchors."""
import re, os, sys, collections

ROOT = "."
mdfiles = [f for f in os.listdir(ROOT) if f.endswith(".md")]

def slugify(h):
    s = h.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)   # GitHub: drop punctuation, keep word chars/space/hyphen
    return s.replace(" ", "-")

# ---- collect definitions ----
sections = set()        # "13" chapters, "13.7" subsections
tables = set()          # "13.3", "A.1", "B.2"
appendices = set()      # "A".."G"
appx_subsections = set()# "D.5", "B.2", "E.1" (bold labels or #### within appendix)
page_slugs = collections.defaultdict(set)

chap_re = re.compile(r"^### (\d+)\. ")
sub_re = re.compile(r"^#### (\d+)\.(\d+) ")
appx_re = re.compile(r"^### Appendix ([A-G]) ")
bold_sub_re = re.compile(r"^\*\*([A-G])\.(\d+) ")
tbl_cap_re = re.compile(r"<em>Table ((\d+|[A-G])\.(\d+)) ")
head_re = re.compile(r"^(#{2,4}) (.*)")

for fn in mdfiles:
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
                page_slugs[fn[:-3]].add(slugify(m.group(2)))
            # bold appendix-section headers like "**A.1 Thermal envelope**" inline
            for m in re.finditer(r"\*\*([A-G])\.(\d+)\b", line):
                appx_subsections.add(f"{m.group(1)}.{m.group(2)}")

problems = []

# ---- scan references ----
for fn in mdfiles:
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
                # skip if part of "Table X.N" (already checked) or E.g/V1.0-like
                if re.search(rf"Table {re.escape(ref)}", line):
                    continue
                if ref not in appx_subsections and ref not in tables:
                    problems.append(f"{fn}:{lineno}: bare ref {ref} matches no appendix label or table")
            # wiki links
            for m in re.finditer(r"\]\(([A-Za-z0-9_][A-Za-z0-9_-]*)(#[A-Za-z0-9\-]+)?\)", line):
                page, anchor = m.group(1), m.group(2)
                if page.startswith("http"):
                    continue
                if page not in page_slugs:
                    problems.append(f"{fn}:{lineno}: wiki page '{page}' missing")
                elif anchor and anchor[1:] not in page_slugs[page]:
                    problems.append(f"{fn}:{lineno}: anchor '{anchor}' not in {page}")

print(f"chapters+sections defined: {len(sections)}; tables: {len(tables)}; appendices: {sorted(appendices)}")
if problems:
    print(f"\n{len(problems)} PROBLEMS:")
    for p in problems:
        print(" ", p)
    sys.exit(1)
print("all cross-references resolve")

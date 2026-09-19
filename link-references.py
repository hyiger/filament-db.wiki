#!/usr/bin/env python3
"""Generate navigation links for section/table/chapter/appendix references (H-09).

The corpus carries ~1,800 textual references (§N.M, Table N.N, Chapter N,
Appendix X, X.N). This script rewrites each one into a wiki link against the
definitions actually present in the corpus, idempotently: already-linked
references, code spans, and heading lines are never touched (linking inside a
heading would change its own anchor).

Convention: the identifier token is the link, the keyword stays plain —
"Table [13.3](Page#anchor)", "§13.4" becomes "[§13.4](Page#anchor)",
"Tables [15.1](…)–[15.4](…)". Anchors come from wiki_pages.slugify, the same
implementation check-cross-references.py validates with.

Run with no arguments to rewrite the reader-facing pages in place; --dry-run
prints per-page link counts without writing. check-cross-references.py then
enforces both that every link target resolves and that no plain-text
reference remains unlinked.
"""
import argparse
import collections
import os
import re
import sys

from wiki_pages import pages, slugify

ROOT = os.path.dirname(os.path.abspath(__file__))
SKIP = {'_Sidebar.md', '_Footer.md', 'README.md'}

chap_re = re.compile(r"^### (\d+)\. ")
sub_re = re.compile(r"^#### (\d+)\.(\d+) ")
appx_re = re.compile(r"^### Appendix ([A-G]) ")
appx_sub_head_re = re.compile(r"^#{3,6} ([A-G])\.(\d+) ")
tbl_head_re = re.compile(r"^##### Table ((\d+|[A-G])\.(\d+)) — ")
head_re = re.compile(r"^(#{1,6}) (.*)")


def build_map():
    """id -> 'Page#anchor' for every section, table, chapter, appendix."""
    targets = {}  # namespaced: ('sec','13.4') / ('tbl','A.1') / ('chap','6') / ('appx','D') / ('asub','D.6')
    for fn in pages():
        if fn in SKIP:
            continue
        page = fn[:-3]
        counts = collections.Counter()
        with open(os.path.join(ROOT, fn), encoding='utf-8') as f:
            for line in f:
                m = head_re.match(line)
                if not m:
                    continue
                base = slugify(m.group(2))
                anchor = base if counts[base] == 0 else f"{base}-{counts[base]}"
                counts[base] += 1
                dest = f"{page}#{anchor}"
                if chap_re.match(line):
                    targets[('chap', chap_re.match(line).group(1))] = dest
                    targets[('sec', chap_re.match(line).group(1))] = dest
                elif sub_re.match(line):
                    g = sub_re.match(line)
                    targets[('sec', f"{g.group(1)}.{g.group(2)}")] = dest
                elif appx_re.match(line):
                    targets[('appx', appx_re.match(line).group(1))] = dest
                elif appx_sub_head_re.match(line):
                    g = appx_sub_head_re.match(line)
                    targets[('asub', f"{g.group(1)}.{g.group(2)}")] = dest
                if tbl_head_re.match(line):
                    targets[('tbl', tbl_head_re.match(line).group(1))] = dest
    return targets


MASK = '\x00'


def mask_spans(line):
    """Replace existing links and code spans with placeholders."""
    saved = []

    def keep(m):
        saved.append(m.group(0))
        return f"{MASK}{len(saved) - 1}{MASK}"

    line = re.sub(r"`[^`]*`", keep, line)
    line = re.sub(r"\[[^\]]*\]\([^)]*\)", keep, line)
    line = re.sub(r"\[[^\]]*\]\[[^\]]*\]", keep, line)   # reference-style links are links too
    return line, saved


def unmask(line, saved):
    # A code span inside link text is masked first and then swallowed by the
    # link mask, so restoring is repeated until no placeholder remains.
    while MASK in line:
        line = re.sub(rf"{MASK}(\d+){MASK}", lambda m: saved[int(m.group(1))], line)
    return line


def link_line(line, targets, stats):
    line, saved = mask_spans(line)

    def sec(m):
        ident = m.group(1)
        key = ('sec', ident)
        if key in targets:
            stats['sec'] += 1
            return f"[§{ident}]({targets[key]})"
        return m.group(0)

    # §N.M (ranges: each endpoint carries its own § in the corpus or follows a dash)
    line = re.sub(r"§(\d+(?:\.\d+)?)", sec, line)
    # range/list tails after a linked §: "–15.6" endpoints
    line = re.sub(rf"({MASK}\d+{MASK}|\))([–-])(\d+\.\d+)\b(?!\.)",
                  lambda m: (m.group(1) + m.group(2) +
                             (f"[{m.group(3)}]({targets[('sec', m.group(3))]})"
                              if ('sec', m.group(3)) in targets else m.group(3))),
                  line)

    def ident_link(kind, ident):
        key = (kind, ident)
        if key in targets:
            stats[kind] += 1
            return f"[{ident}]({targets[key]})"
        return None

    def tbl(m):
        return ident_link('tbl', m.group(1)) or m.group(1)

    # id tokens after Table/Tables keywords, covering lists and ranges
    def tbl_zone(m):
        zone = re.sub(r"\b((\d+|[A-G])\.\d+)\b", tbl, m.group(2))
        return m.group(1) + zone

    line = re.sub(r"(Tables? )((?:(?:\d+|[A-G])\.\d+(?:[–-]|,? and |,? or |, |/))*(?:\d+|[A-G])\.\d+)",
                  tbl_zone, line)

    def chap_zone(m):
        zone = re.sub(r"\b(\d+)\b",
                      lambda x: ident_link('chap', x.group(1)) or x.group(1), m.group(2))
        return m.group(1) + zone

    line = re.sub(r"(Chapters? |\bCh )((?:\d+(?:[–-]|,? and |,? or |, ))*\d+)\b(?!\.\d)",
                  chap_zone, line)

    def appx_zone(m):
        zone = re.sub(r"\b([A-G])\b",
                      lambda x: ident_link('appx', x.group(1)) or x.group(1), m.group(2))
        return m.group(1) + zone

    line = re.sub(r"(Appendix |Appendices )((?:[A-G](?:[–-]|,? and |,? or |, ))*[A-G])\b(?!\.\d)",
                  appx_zone, line)

    # bare appendix-section refs: "the D.6 ledger", "**A.4**" (manifest ids), "A.1 note (j)"
    def asub(m):
        ident = f"{m.group(1)}.{m.group(2)}"
        return (ident_link('asub', ident) or ident_link('tbl', ident) or ident)

    line = re.sub(r"(?<![\w.$\[])([A-G])\.(\d+)\b(?!\.\d)", asub, line)

    return unmask(line, saved), stats


def link_brand_row(line, targets, stats):
    """Appendix C registry rows end in a bare chapter list ("6, 24"): link each."""
    m = re.match(r"^(\| \*\*(?!Brand\*\*).+?\*\* \| .+ \| )([\d, ]+?)( \|\s*)$", line)
    if not m:
        return line
    def chap(x):
        key = ('chap', x.group(1))
        if key in targets and not re.search(r"\[", m.group(2)):
            stats['chap'] += 1
            return f"[{x.group(1)}]({targets[key]})"
        return x.group(1)
    return m.group(1) + re.sub(r"\b(\d+)\b", chap, m.group(2)) + m.group(3)


def link_manifest_id(line, targets, stats):
    """Source-Manifest rows open with the table id ("| **6.1** |", "| **A.4** |")
    or a no-table chapter ("| **Ch 12** |"): link them to the table / chapter
    anchor so the manifest works as an index (H-09)."""
    m = re.match(r"^\| \*\*((?:\d+|[A-G])\.\d+)\*\* \|", line)
    if m and ('tbl', m.group(1)) in targets:
        stats['tbl'] += 1
        return line.replace(f"| **{m.group(1)}** |", f"| **[{m.group(1)}]({targets[('tbl', m.group(1))]})** |", 1)
    m = re.match(r"^\| \*\*Ch (\d+)\*\* \|", line)
    if m and ('chap', m.group(1)) in targets:
        stats['chap'] += 1
        return line.replace(f"| **Ch {m.group(1)}** |", f"| **Ch [{m.group(1)}]({targets[('chap', m.group(1))]})** |", 1)
    return line


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    targets = build_map()
    total = collections.Counter()
    for fn in pages():
        if fn in SKIP:
            continue
        path = os.path.join(ROOT, fn)
        out, stats = [], collections.Counter()
        fence = in_c = False
        for line in open(path, encoding='utf-8'):
            line = line.rstrip('\n')
            if line.startswith('```'):
                fence = not fence
            if line.startswith('### '):
                in_c = line.startswith('### Appendix C')
            if fence or head_re.match(line):
                out.append(line)
                continue
            if fn == 'Source-Manifest.md':
                line = link_manifest_id(line, targets, stats)
            new, stats = link_line(line, targets, stats)
            if in_c:
                new = link_brand_row(new, targets, stats)
            out.append(new)
        if sum(stats.values()):
            print(f"{fn}: " + ", ".join(f"{k} {v}" for k, v in sorted(stats.items())))
            total.update(stats)
        if not args.dry_run:
            with open(path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(out) + '\n')
    print("TOTAL: " + ", ".join(f"{k} {v}" for k, v in sorted(total.items())) or "nothing to link")


if __name__ == '__main__':
    main()

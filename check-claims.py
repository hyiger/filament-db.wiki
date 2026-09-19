#!/usr/bin/env python3
"""Reconcile intentionally duplicated claims across pages (H-07).

This volume states the same numeric claims in chapters, workflows, Appendix A/E
cells, and the source manifest. Every earlier audit found the same failure
mode: a correction lands where it was argued and survives where it was
summarized. Structural checks cannot see that; this one can, for every claim
registered in claims.json:

  {
    "id": "pom-nozzle-window",
    "claim": "POM community-practice nozzle window 210–230 °C",
    "must":     [{"page": "FDM-Appendices.md", "regex": "POM[^|\\n]{0,160}210–230"}],
    "must_not": [{"page": "*", "regex": "formaldehyde fuming above 230"}],
    "source": "D.6: Celanese Hostaform POM product manual", "checked": "August 2026",
    "volatility": "process"
  }

`must` entries: the regex must match at least once on the named page (every
listed page is a place the claim is intentionally repeated). `must_not`
entries: a retired or contradicting form that must appear nowhere ("*") or
not on a named page — the regression guard for claims a past pass corrected.
Matching runs on link-stripped text so wiki links never hide a value.
Failures print file:line (for must_not hits) or the page and regex (for a
missing must). Exit status nonzero on any failure.
"""
import json, os, re, sys
from wiki_pages import pages

ROOT = os.path.dirname(os.path.abspath(__file__))
CLAIMS = os.path.join(ROOT, 'claims.json')
SKIP = {'README.md', '_Sidebar.md', 'Revision-History.md'}


def strip_links(text):
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)


def main():
    claims = json.load(open(CLAIMS, encoding='utf-8'))
    texts = {}
    for fn in pages():
        if fn in SKIP:
            continue
        texts[fn] = strip_links(open(os.path.join(ROOT, fn), encoding='utf-8').read())
    problems = []
    for c in claims:
        for rule in c.get('must', []):
            page = rule['page']
            if page not in texts:
                problems.append(f"claim {c['id']}: page {page} not found")
                continue
            if not re.search(rule['regex'], texts[page]):
                problems.append(f"claim {c['id']}: {page} no longer states it "
                                f"(regex /{rule['regex']}/ has no match)")
        for rule in c.get('must_not', []):
            page = rule['page']
            if page != '*' and page not in texts:
                # a renamed or mistyped page silently disabled the guard
                problems.append(f"claim {c['id']}: page {page} not found")
                continue
            targets = texts if page == '*' else {page: texts[page]}
            for page, text in targets.items():
                for m in re.finditer(rule['regex'], text):
                    line = text[:m.start()].count('\n') + 1
                    problems.append(f"{page}:{line}: claim {c['id']}: retired form present — "
                                    f"'{m.group(0)[:70]}'")
    if problems:
        print('\n'.join(problems))
        sys.exit(f"{len(problems)} claim reconciliation problem(s)")
    n_must = sum(len(c.get('must', [])) for c in claims)
    n_not = sum(len(c.get('must_not', [])) for c in claims)
    print(f"claims reconciled: {len(claims)} claims, {n_must} required statements, "
          f"{n_not} retired forms absent")


if __name__ == '__main__':
    main()

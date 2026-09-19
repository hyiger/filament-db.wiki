#!/bin/sh
# Mutation-test harness for the three validators (2026-08-20 review):
# every false negative the review proved by mutation is re-injected into a
# disposable clone, where "make -s check" must now FAIL. A mutation that
# survives is a validator regression. The clone's committed validators are
# replaced with the source WORKING-TREE copies (committed or not) and that
# state is committed as the restore baseline — the harness tests the code
# under development, not HEAD.
set -eu
src=$(git rev-parse --show-toplevel)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git clone -q "$src" "$tmp/clone"
cd "$tmp/clone"
for f in check-source-hygiene.sh check-cross-references.py \
         scan-brand-mentions.py check-claims.py claims.json \
         link-references.py wiki_pages.py Makefile; do
  cp "$src/$f" "$f"
done
# The pages under test are the working tree's too: the validators and the
# content they validate evolve together (e.g. link enforcement needs linked pages).
for f in "$src"/*.md; do cp "$f" .; done
cp "$src/.gitignore" .gitignore   # the working tree's ignore list too, or its report artifacts become pages
git -c user.email=t@t -c user.name=t add -A
git -c user.email=t@t -c user.name=t commit -q --allow-empty -m "harness baseline"
page=FDM-Part-II-PLA-Family.md
status=0

make -s check >/dev/null 2>&1 || { echo "FIXTURE BROKEN: clean clone should pass make check"; exit 2; }

# assert a legitimate construct still PASSES, then restore the baseline
expect_pass() {
  if make -s check >/dev/null 2>&1; then
    echo "ok:   $1"
  else
    echo "FAIL: $1 — valid construct rejected"; status=1
  fi
  git reset -q --hard && git clean -qfd
}

# assert the injected mutation FAILS "make -s check", then restore the baseline
expect_fail() {
  if make -s check >/dev/null 2>&1; then
    echo "FAIL: $1 — mutation survived make check"; status=1
  else
    echo "ok:   $1"
  fi
  git reset -q --hard && git clean -qfd
}

# M-18: a tracked filename with whitespace must be enumerated (NUL-safe),
# not word-split into phantom paths and silently dropped from validation
m18_page_with_space() {
  printf 'Rated to 100 PSI. See §99.9 for details.\n' > 'Page With Space.md'
  git add 'Page With Space.md'
  expect_fail "M-18  tracked 'Page With Space.md' with PSI and dangling §99.9"
}

# L-06: prohibited imperial units in any letter case, bare or parenthesized
l06_imperial_units() {
  printf '\nRated to 100 PSI.\n' >> "$page"
  expect_fail "L-06a '100 PSI'"
  printf '\nShrinkage of 0.012 in/in was measured.\n' >> "$page"
  expect_fail "L-06b bare 'in/in'"
  printf '\nAutoignition near 451 °F.\n' >> "$page"
  expect_fail "L-06c '451 °F'"
  printf '\nRated to 100psi burst.\n' >> "$page"
  expect_fail "L-06d digit-adjacent '100psi'"
  printf '\nSpool weighs 5lb net.\n' >> "$page"
  expect_fail "L-06e digit-adjacent '5lb'"
}

# M-19: Source-Manifest rows validated cell by cell, not as a bare ID set
m19_manifest_rows() {
  # blank the source-basis cell of the first numbered-table row
  awk 'BEGIN{FS=OFS="|"} !done && $2 ~ /^ \*\*\[?[0-9]+\.[0-9]+/ { $5=" "; done=1 } { print }' \
    Source-Manifest.md > "$tmp/mut" && mv "$tmp/mut" Source-Manifest.md
  expect_fail "M-19a blank source-basis cell"
  # out-of-vocabulary volatility class
  awk 'BEGIN{FS=OFS="|"} !done && $2 ~ /^ \*\*\[?[0-9]+\.[0-9]+/ { $7=" volatile "; done=1 } { print }' \
    Source-Manifest.md > "$tmp/mut" && mv "$tmp/mut" Source-Manifest.md
  expect_fail "M-19b volatility 'volatile' not in the vocabulary"
  # drop one chapter row: its no-table chapter falls out of the manifest
  awk '!del && /^\| \*\*Ch \[?[0-9]+/ { del=1; next } { print }' \
    Source-Manifest.md > "$tmp/mut" && mv "$tmp/mut" Source-Manifest.md
  expect_fail "M-19c deleted no-table chapter row"
}

# M-20: links resolved structurally — underscore anchors, .md-suffixed
# targets, and reference-style links all validate against real pages
m20_links() {
  printf '\nSee [details](#foo_bar).\n' >> "$page"
  expect_fail "M-20a link to nonexistent underscore anchor '#foo_bar'"
  printf '\nSee [notes](No-Such-Page.md).\n' >> "$page"
  expect_fail "M-20b '.md'-suffixed link to a missing page"
  printf '\nSee [the notes][deadref].\n\n[deadref]: No-Such-Page\n' >> "$page"
  expect_fail "M-20c reference-style link to a missing target"
}

# M-21: every list element and BOTH range endpoints must resolve
m21_ref_lists() {
  printf '\nCompare Tables 15.1–15.99 for the full set.\n' >> "$page"
  expect_fail "M-21a range endpoint 'Tables 15.1–15.99'"
  printf '\nAppendix H lists the vendors.\n' >> "$page"
  expect_fail "M-21b 'Appendix H'"
  printf '\nSee Tables 6.1–A.1 for the pairing.\n' >> "$page"
  expect_fail "M-21c cross-domain range 'Tables 6.1–A.1'"
}

# H-09: a plain-text reference is a regression once links are generated
h09_unlinked_reference() {
  printf '\nCompare §6.1 and Table 6.1 before choosing.\n' >> "$page"
  expect_fail "H-09  unlinked §/Table reference"
}

# F11: a LINKED table identifier must be validated — the reference scans read
# the rendered label, or every published (linked) identifier goes unchecked
f11_linked_table_ref() {
  printf '\nCompare Table [99.99](FDM-Part-II-PLA-Family#61-polymer-chemistry) first.\n' >> "$page"
  expect_fail "F11  linked Table [99.99] with a valid target"
}

# F12: a link fragment must equal a generated anchor exactly, not merely
# re-slugify to one — GitHub resolves the anchor, not an approximation
f12_fragment_not_exact() {
  printf '\nSee [chemistry](FDM-Part-II-PLA-Family#61-polymer-chemistry!) for the backbone.\n' >> "$page"
  expect_fail "F12  link fragment '#61-polymer-chemistry!' that only normalizes"
}

# F13: a must_not rule naming a missing page silently disabled the guard
f13_mustnot_missing_page() {
  python3 - <<'  PY'
import json
j = json.load(open('claims.json', encoding='utf-8'))
j.append({"id": "harness-typo-guard", "claim": "harness fixture",
          "must": [], "must_not": [{"page": "FDM-Part-II-typo.md", "regex": "PLA"}],
          "source": "fixture", "checked": "September 2026", "volatility": "stable"})
json.dump(j, open('claims.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
  PY
  expect_fail "F13  must_not rule on a nonexistent page"
}

# F14 (the other direction): a VALID reference-style link is a link, and must
# not be reported as an unlinked reference
f14_reference_style_link_ok() {
  printf '\nCompare [§6.1][harness-ref] before choosing.\n\n[harness-ref]: FDM-Part-II-PLA-Family#61-polymer-chemistry\n' >> "$page"
  expect_pass "F14  valid reference-style link accepted under --require-links"
}

# H-07: a duplicated claim that drifts in one place must fail reconciliation
h07_claim_drift() {
  sed -i '' 's/| 210–230 as community practice/| 200–230 as community practice/' FDM-Appendices.md
  expect_fail "H-07  drifted duplicated claim (POM window)"
}

# M-22: a table number defined by two captions is a defect, not a set no-op
m22_duplicate_caption() {
  cap=$(awk '/^##### Table /{print; exit}' "$page")   # heading-style captions (H-08)
  printf '\n%s\n' "$cap" >> "$page"
  expect_fail "M-22  duplicated table caption"
}

# M-23: a duplicated Appendix C registry row must fail, not silently overwrite
m23_duplicate_registry_row() {
  awk '{ print } !done && /^\| \*\*Hatchbox\*\* /{ print; done=1 }' \
    FDM-Appendices.md > "$tmp/mut" && mv "$tmp/mut" FDM-Appendices.md
  expect_fail "M-23  duplicated Appendix C registry row"
}

m18_page_with_space
l06_imperial_units
m19_manifest_rows
m20_links
m21_ref_lists
m22_duplicate_caption
m23_duplicate_registry_row
h09_unlinked_reference
h07_claim_drift
f11_linked_table_ref
f12_fragment_not_exact
f13_mustnot_missing_page
f14_reference_style_link_ok

if [ $status -eq 0 ]; then
  echo "PASS: all 22 mutations (14 reviewed false negatives + 8 hardening fixtures) now fail make check, and 1 acceptance fixture still passes"
fi
exit $status

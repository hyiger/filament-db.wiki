#!/bin/bash
# Source-hygiene check for the wiki: fails if U+00AD soft hyphens reappear,
# if imperial units appear (metric-only policy: no °F/℉, in/in strain labels
# parenthesized or bare, psi, inch/inches, lb/lbs, oz — any letter case,
# spaced or digit-adjacent), or a heading directly follows a non-blank line.
# Run from the repo root. bash (not sh) for NUL-delimited read (M-18).
status=0
# Prohibited-unit pattern (L-06): ERE, matched case-insensitively; \b word
# boundaries keep unit tokens from tripping on identifiers ("EPSILON", "PSIG")
# and work in both BSD grep and ugrep ([[:<:]]/[[:>:]] silently fail in ugrep).
# The digit-adjacent alternates catch "100psi"/"5lb", which \b alone cannot
# (digit and unit are both word characters, so no boundary sits between them).
imperial='°F|℉|\bin/in\b|\bpsi\b|\binch(es)?\b|\blbs?\b|\boz\b|[0-9](psi|lbs?|oz|inch(es)?)\b'
# Wiki source pages: tracked or newly written, minus anything .gitignore lists
# — that is where report artifacts are registered. Same listing as the Python
# checks; the -f test drops tracked-but-deleted paths git still reports.
# NUL-delimited iteration (M-18): a filename with spaces cannot word-split
# into phantom paths and silently drop a page from validation.
while IFS= read -r -d '' f; do
  [ -f "$f" ] || continue
  if grep -q "$(printf '\302\255')" "$f"; then
    echo "FAIL: U+00AD soft hyphen(s) in $f"; status=1
  fi
  if grep -qiE "$imperial" "$f"; then
    echo "FAIL: imperial unit(s) in $f — metric only:"
    grep -nHiE "$imperial" "$f" | head -3
    status=1
  fi
  awk 'prev != "" && /^#{1,6} / { printf "FAIL: heading without preceding blank line at %s:%d\n", FILENAME, NR; bad=1 }
       { prev = $0 } END { exit bad }' "$f" || status=1
done < <(git ls-files -z --cached --others --exclude-standard -- '*.md')

# Advisory prose-length report (M-15): paragraphs over 300 words are flagged
# for the editor's attention but never fail the build — length is a judgment,
# not a defect. Table rows, headings, list items and captions are skipped.
long=$(while IFS= read -r -d '' f; do
  [ -f "$f" ] || continue
  if [ "$f" = README.md ] || [ "$f" = _Sidebar.md ] || [ "$f" = Revision-History.md ]; then continue; fi
  awk -v F="$f" '!/^[|#>-]/ && !/^\*\*[A-Z]\.[0-9]/ && NF > 300 { printf "  %s:%d: %d words\n", F, NR, NF }' "$f"
done < <(git ls-files -z --cached --others --exclude-standard -- '*.md'))
if [ -n "$long" ]; then
  n=$(printf '%s\n' "$long" | wc -l | tr -d ' ')
  echo "advisory: $n paragraph(s) over 300 words (not a failure):"
  printf '%s\n' "$long" | sort -t: -k3 -rn | head -5
fi
[ $status -eq 0 ] && echo "source hygiene OK"
exit $status

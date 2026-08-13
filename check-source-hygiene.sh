#!/bin/sh
# Source-hygiene check for the wiki: fails if U+00AD soft hyphens reappear,
# if imperial units appear (metric-only policy: no °F/℉, in/in labels, psi,
# inch/inches, lb/lbs, oz), or a heading directly follows a non-blank line.
# Run from the repo root.
status=0
# Wiki source pages: tracked or newly written, minus anything .gitignore lists
# — that is where report artifacts are registered. Same listing as the Python
# checks; the -f test drops tracked-but-deleted paths git still reports.
for f in $(git ls-files --cached --others --exclude-standard '*.md'); do
  [ -f "$f" ] || continue
  if grep -q "$(printf '\302\255')" "$f"; then
    echo "FAIL: U+00AD soft hyphen(s) in $f"; status=1
  fi
  imperial='°F\|℉\|(in/in)\|\bpsi\b\|\binch\b\|\binches\b\|\blb\b\|\blbs\b\|\boz\b'
  if grep -q "$imperial" "$f"; then
    echo "FAIL: imperial unit(s) in $f — metric only:"
    grep -n "$imperial" "$f" | head -3
    status=1
  fi
  awk 'prev != "" && /^#{1,6} / { printf "FAIL: heading without preceding blank line at %s:%d\n", FILENAME, NR; bad=1 }
       { prev = $0 } END { exit bad }' "$f" || status=1
done
[ $status -eq 0 ] && echo "source hygiene OK"
exit $status

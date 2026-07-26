#!/bin/sh
# Source-hygiene check for the wiki: fails if U+00AD soft hyphens reappear
# or a heading directly follows a non-blank line. Run from the repo root.
status=0
# Wiki source pages: tracked or newly written, minus anything .gitignore lists
# — that is where report artifacts are registered. Same listing as the Python
# checks; the -f test drops tracked-but-deleted paths git still reports.
for f in $(git ls-files --cached --others --exclude-standard '*.md'); do
  [ -f "$f" ] || continue
  if grep -q "$(printf '\302\255')" "$f"; then
    echo "FAIL: U+00AD soft hyphen(s) in $f"; status=1
  fi
  awk 'prev != "" && /^#{1,6} / { printf "FAIL: heading without preceding blank line at %s:%d\n", FILENAME, NR; bad=1 }
       { prev = $0 } END { exit bad }' "$f" || status=1
done
[ $status -eq 0 ] && echo "source hygiene OK"
exit $status

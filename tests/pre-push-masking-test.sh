#!/bin/sh
# Regression fixture for the H-06 masking case (2026-08-20 review):
# a broken COMMIT must fail the pre-push hook even when the WORKING TREE
# has been quietly repaired. The old hook validated the working tree and
# passed; the fixed hook validates the outbound SHA in a detached worktree.
set -eu
src=$(git rev-parse --show-toplevel)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git clone -q "$src" "$tmp/clone"
cd "$tmp/clone"
# test the hook as it exists in the source working tree (committed or not)
cp "$src/hooks/pre-push" hooks/pre-push
# 1. break a page IN A COMMIT: dangling section reference the xref check must catch
printf '\nSee §99.99 for details.\n' >> FDM-Part-II-PLA-Family.md
git -c user.email=t@t -c user.name=t commit -qam "fixture: broken commit"
# 2. quietly repair only the working tree (bad commit stays at HEAD)
git show HEAD~1:FDM-Part-II-PLA-Family.md > FDM-Part-II-PLA-Family.md
# sanity: working tree passes, commit is broken
make -s check >/dev/null 2>&1 || { echo "FIXTURE BROKEN: working tree should pass"; exit 2; }
# 3. the hook must FAIL for the outbound SHA despite the clean working tree
if printf 'refs/heads/master %s refs/heads/master %s\n' \
     "$(git rev-parse HEAD)" "$(git rev-parse HEAD~1)" \
   | sh hooks/pre-push >/dev/null 2>&1; then
    echo "FAIL: hook passed a broken outbound commit (masking case)"; exit 1
fi
# 4. and must PASS for the good parent SHA even with a broken working tree
printf '\nSee §99.99 again.\n' >> FDM-Part-II-PLA-Family.md
if ! printf 'refs/heads/master %s refs/heads/master %s\n' \
     "$(git rev-parse HEAD~1)" "$(git rev-parse HEAD~2 2>/dev/null || echo 0000000000000000000000000000000000000000)" \
   | sh hooks/pre-push >/dev/null 2>&1; then
    echo "FAIL: hook blocked a valid outbound commit because of unrelated working-tree breakage"; exit 1
fi
echo "PASS: pre-push validates the pushed ref's tip, not the working tree"

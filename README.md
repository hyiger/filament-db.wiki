## README — repository maintenance

This is the source repository for the **FDM Polymers** wiki. Readers should start at [Home](Home); this page documents how the wiki is edited and validated.

### Editing workflow

1. Clone the wiki repository and edit locally. **Web-UI edits bypass every check below** — GitHub wikis cannot run Actions on wiki pushes, so validation is local-only. Prefer the clone.
2. After any edit, run the full validation suite:

```
make check
```

3. When a source is re-verified or a value is corrected against a live source, update the Appendix D.6 ledger and the affected row of the [Source manifest](Source-Manifest). The repository commit history is the record of each pass — write commit messages accordingly.
4. The re-verification cadence for volatile content is a rolling six months — defined in Appendix D.5. The volatile classes are the [Source manifest](Source-Manifest)'s `market` (brand surveys, prices, product availability), `process` (vendor process windows and property envelopes), and `regulatory` (rule-making); `stable` content is chemistry and process physics and carries no cadence. Where a table's cells rest on more than one class, the fastest-drifting class governs both its label and its re-check, and `market` additionally re-checks before any procurement decision.

### The checks

| Command | Enforces |
| --- | --- |
| `./check-source-hygiene.sh` | No U+00AD soft hyphens; no imperial-unit labels (metric-only policy, Appendix D.5); every heading preceded by a blank line |
| `python3 check-cross-references.py` | Every §N.M, Table, Chapter, and Appendix reference resolves; every wiki link and anchor (cross-page and same-page, with GitHub duplicate-slug suffixing) resolves; the [Source manifest](Source-Manifest) covers exactly the volume's table inventory |
| `python3 scan-brand-mentions.py --verify` | The Appendix C brand index matches the counting policy stated in its intro, as computed from the full text (policy carve-outs are encoded and commented in the script) |

`make check` runs all three. `python3 scan-brand-mentions.py` (no flag) prints the computed brand→chapter lists for regenerating Appendix C; `--raw` prints the exhaustive context listing for curation.

### Optional pre-push hook

```
make install-hooks
```

installs `hooks/pre-push` into `.git/hooks/`, so `git push` refuses to publish a state that fails `make check`.

### Layout notes

- Every `.md` file is a wiki page except `_Sidebar.md` (navigation) and the untracked report artifacts noted below — keep non-page tooling in non-Markdown files.
- Review/audit report artifacts are not wiki source and are deliberately left untracked. `.gitignore` is the single registry: add each new session report there by name, and it drops out of all three checks at once. Every check derives its file list from `git ls-files --cached --others --exclude-standard '*.md'`, so a page is validated if it is tracked *or* newly written and unstaged — one mechanism rather than three name lists that drift apart. Registering an artifact matters in both directions: an unregistered report can fail the checks on references it merely quotes, and can equally mask a genuinely dangling §N.M in real wiki source by defining the heading itself.
- Scripts assume the repo root as the working directory.

## README — repository maintenance

This is the source repository for the **FDM Polymers** wiki. Readers should start at [Home](Home); this page documents how the wiki is edited and validated.

### Editing workflow

1. Clone the wiki repository and edit locally. **Web-UI edits bypass every check below** — the wiki repository itself cannot run Actions, so pre-publication validation is local-only. Prefer the clone. (The associated main repository *can* watch wiki edits: a workflow on its default branch triggered by the `gollum` event can clone the wiki and run `make check` as post-publication detection — that catches web-UI edits after the fact, it does not gate them.)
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
| `python3 check-cross-references.py` | Every §N.M, Table, Chapter, and Appendix reference resolves — including every element of a list and both endpoints of a range; every wiki link and anchor resolves (inline and reference-style, URL-decoded, `.md`-suffixed, with GitHub duplicate-slug suffixing); every identifier is defined exactly once; the [Source manifest](Source-Manifest) covers exactly the volume's table inventory and each row satisfies the seven-column schema (provenance and volatility vocabulary, checked-date format, one row per no-table chapter) |
| `python3 scan-brand-mentions.py --verify` | The Appendix C brand index matches the counting policy stated in its intro, as computed from the full text (policy carve-outs are encoded and commented in the script); duplicate registry rows fail. This verifies the curated registry — it is closed-world, not a claim that no unregistered brand exists |

`make check` runs all three; the shared page enumeration lives in `wiki_pages.py` (the shell validator mirrors the identical `git ls-files -z` enumeration inline). `make test-validators` runs the mutation-test harness (`tests/validator-mutations.sh`), which injects each historically missed defect class into a disposable clone and asserts `make check` now fails — run it after any validator change. `make check-a4 XLSX=<workbook>` regenerates Table A.4 from the (private) MyTechFun workbook via `build-table-a4.py` and verifies the published block matches; it is not part of `make check` because the workbook is not in the repository. `python3 scan-brand-mentions.py` (no flag) prints the computed brand→chapter lists for regenerating Appendix C; `--raw` prints the exhaustive context listing for curation.

### Optional pre-push hook

```
make install-hooks
```

installs `hooks/pre-push` into the repository's effective hooks path (respecting `core.hooksPath`; it refuses to overwrite a differing existing hook). The hook validates **each commit being pushed** in a detached temporary worktree — not the working tree — so an uncommitted repair cannot mask a broken outbound commit, and unrelated uncommitted breakage cannot block a valid one. `make test-hooks` runs the regression fixture for exactly that masking case.

### Layout notes

- Every `.md` file is a wiki page except `_Sidebar.md` (navigation) and the untracked report artifacts noted below — keep non-page tooling in non-Markdown files.
- Review/audit report artifacts are not wiki source and are deliberately left untracked. `.gitignore` is the single registry: add each new session report there by name, and it drops out of all three checks at once. Every check derives its file list from `git ls-files --cached --others --exclude-standard '*.md'`, so a page is validated if it is tracked *or* newly written and unstaged — one mechanism rather than three name lists that drift apart. Registering an artifact matters in both directions: an unregistered report can fail the checks on references it merely quotes, and can equally mask a genuinely dangling §N.M in real wiki source by defining the heading itself.
- Scripts assume the repo root as the working directory.

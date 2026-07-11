## README — repository maintenance

This is the source repository for the **FDM Polymers** wiki. Readers should start at [Home](Home); this page documents how the wiki is edited and validated.

### Editing workflow

1. Clone the wiki repository and edit locally. **Web-UI edits bypass every check below** — GitHub wikis cannot run Actions on wiki pushes, so validation is local-only. Prefer the clone.
2. After any edit, run the full validation suite:

```
make check
```

3. When a source is re-verified or a value is corrected against a live source, update the Appendix D.6 ledger and the affected row of the [Source manifest](Source-Manifest). The repository commit history is the record of each pass — write commit messages accordingly.
4. The re-verification cadence for volatile content (brand surveys, prices, availability, regulatory notes) is a rolling six months — defined in Appendix D.5.

### The checks

| Command | Enforces |
| --- | --- |
| `./check-source-hygiene.sh` | No U+00AD soft hyphens; every heading preceded by a blank line |
| `python3 check-cross-references.py` | Every §N.M, Table, Chapter, and Appendix reference resolves; every wiki link and anchor (cross-page and same-page, with GitHub duplicate-slug suffixing) resolves; the [Source manifest](Source-Manifest) covers exactly the volume's table inventory |
| `python3 scan-brand-mentions.py --verify` | The Appendix C brand index matches the counting policy stated in its intro, as computed from the full text (policy carve-outs are encoded and commented in the script) |

`make check` runs all three. `python3 scan-brand-mentions.py` (no flag) prints the computed brand→chapter lists for regenerating Appendix C; `--raw` prints the exhaustive context listing for curation.

### Optional pre-push hook

```
make install-hooks
```

installs `hooks/pre-push` into `.git/hooks/`, so `git push` refuses to publish a state that fails `make check`.

### Layout notes

- Every `.md` file is a wiki page except `_Sidebar.md` (navigation) — keep non-page tooling in non-Markdown files.
- Review/audit report artifacts (`FDM-Wiki-Review-Report.md`, `Accuracy-Audit-*.md`, `Documentation-Accuracy-Fix-Report.md`) are not wiki source: the hygiene check skips them by name, the reference checks read only wiki source pages, and the files are deliberately left untracked.
- Scripts assume the repo root as the working directory.

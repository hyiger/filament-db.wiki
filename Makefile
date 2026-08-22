.PHONY: check hygiene xref brands claims install-hooks test-hooks test-validators check-a4

check: hygiene xref brands claims

hygiene:
	./check-source-hygiene.sh

xref:
	python3 check-cross-references.py --require-links

brands:
	python3 scan-brand-mentions.py --verify

claims:
	python3 check-claims.py

install-hooks:
	@hookpath=$$(git rev-parse --git-path hooks/pre-push); \
	mkdir -p "$$(dirname "$$hookpath")"; \
	if [ -e "$$hookpath" ] && ! cmp -s hooks/pre-push "$$hookpath"; then \
		echo "refusing to overwrite existing differing hook at $$hookpath" >&2; \
		echo "inspect it, then remove or merge it manually and re-run" >&2; \
		exit 1; \
	fi; \
	cp hooks/pre-push "$$hookpath"; \
	chmod +x "$$hookpath"; \
	echo "pre-push hook installed at $$hookpath"

test-hooks:
	sh tests/pre-push-masking-test.sh

test-validators:
	sh tests/validator-mutations.sh

# Regenerate-and-verify Table A.4 against the MyTechFun workbook (private,
# used by permission — D.1). Not part of `check`: the workbook is not in the repo.
# Usage: make check-a4 XLSX=path/to/all-results-mytechfun.xlsx
check-a4:
	python3 build-table-a4.py --xlsx "$(XLSX)" --check FDM-Appendices.md

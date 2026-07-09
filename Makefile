.PHONY: check hygiene xref brands install-hooks

check: hygiene xref brands

hygiene:
	./check-source-hygiene.sh

xref:
	python3 check-cross-references.py

brands:
	python3 scan-brand-mentions.py --verify

install-hooks:
	mkdir -p .git/hooks
	cp hooks/pre-push .git/hooks/pre-push
	chmod +x .git/hooks/pre-push
	@echo "pre-push hook installed"

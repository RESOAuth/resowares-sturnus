PYTHON ?= python3
PROJECT = design/RESOWares-Sturnus.kicad_pro

.PHONY: all open check previews exports
all: check previews exports

open:
	@if [ "$$(uname)" = Darwin ]; then open "$(PROJECT)"; else kicad "$(PROJECT)"; fi

check previews exports:
	$(PYTHON) scripts/sturnus.py $@

.PHONY: drawings
drawings:
	$(PYTHON) scripts/drawings.py

.PHONY: verify-exports
verify-exports:
	$(PYTHON) scripts/exports_check.py

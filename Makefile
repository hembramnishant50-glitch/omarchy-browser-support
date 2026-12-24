# omarchy-browser-support — development tasks.
#
#   make check    static analysis + every test suite
#   make test     the suites only
#   make lint     bash -n + shellcheck
#   make icon     rebuild the Helium menu font (needs fonttools)
#   make clean    remove test scratch directories

SHELL := /bin/bash
.DEFAULT_GOAL := check

SCRIPTS := bin/omarchy-browsers install.sh uninstall.sh $(wildcard lib/*.sh) $(wildcard tests/*.sh) tests/helpers/env.sh
SUITES  := $(sort $(wildcard tests/test_*.sh))

# Use the local shellcheck if present, otherwise skip with a note rather than
# failing a developer who has not installed it. CI always has it.
SHELLCHECK := $(shell command -v shellcheck 2>/dev/null)

.PHONY: check lint test syntax shellcheck icon clean help

help:
	@sed -n '2,9p' Makefile | sed -E 's/^# ?//'

check: lint test

lint: syntax shellcheck

syntax:
	@echo "==> bash -n"
	@failed=0; for f in $(SCRIPTS); do \
	  bash -n "$$f" || { echo "  syntax error: $$f"; failed=1; }; \
	done; \
	[ $$failed -eq 0 ] && echo "  all scripts parse"

shellcheck:
	@if [ -n "$(SHELLCHECK)" ]; then \
	  echo "==> shellcheck $(shell $(SHELLCHECK) --version 2>/dev/null | sed -n '2p')"; \
	  $(SHELLCHECK) --shell=bash --severity=warning $(SCRIPTS); \
	  echo "  clean"; \
	else \
	  echo "==> shellcheck not installed — skipping (pacman -S shellcheck)"; \
	fi

test:
	@echo "==> tests/run.sh"
	@tests/run.sh

icon:
	@echo "==> rebuilding bundled menu icon fonts"
	@if python3 -c "import fontTools" 2>/dev/null; then \
	  python3 assets/build-helium-icon-font.py && python3 assets/build-vivaldi-icon-font.py; \
	elif command -v uv >/dev/null 2>&1; then \
	  uv run --with fonttools python3 assets/build-helium-icon-font.py && uv run --with fonttools python3 assets/build-vivaldi-icon-font.py; \
	else \
	  echo "  install fonttools (or uv) to rebuild the icon fonts"; exit 1; \
	fi
	@git status --short assets/OmarchyHeliumIcon.ttf assets/OmarchyVivaldiIcon.ttf || true

clean:
	@rm -rf "$${TMPDIR:-/tmp}"/obs-test.*
	@echo "==> test scratch directories removed"

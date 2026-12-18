PYTHON ?= python3

.PHONY: build test run-solo independence

build:
	@/usr/local/python/current/bin/python3 -m compileall -q src pile-reseau unites-metier tests

test:
	@$(PYTHON) -m unittest discover -s tests -p 'test_*.py'
	@$(PYTHON) scripts/independence_audit.py

run-solo:
	@$(PYTHON) scripts/run_solo.py

independence:
	@$(PYTHON) scripts/independence_audit.py

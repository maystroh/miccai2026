PYTHON ?= python3
DISCOVERY_LIBS ?= .cache/scientific_discovery_libs

.PHONY: setup test brain brain-serve discovery-setup discovery-fetch discovery-ingest discovery-report

setup:
	$(PYTHON) -m pip install -e .

test:
	$(PYTHON) -m unittest discover -s tests -v

# MICCAI brain: build the search database from a local corpus, then serve it over MCP.
brain:
	$(PYTHON) -m src.miccai_brain build

brain-serve:
	$(PYTHON) -m src.miccai_brain serve

# Optional modality-first discovery analysis; skill downloads are text-only.
discovery-setup:
	$(PYTHON) -m pip install --disable-pip-version-check --no-input --target $(DISCOVERY_LIBS) -r requirements-discovery.txt

discovery-fetch:
	$(PYTHON) -m src.scientific_skill_audit --fetch

discovery-ingest:
	$(PYTHON) -m src.scientific_discovery

discovery-report: discovery-ingest
	$(PYTHON) -m src.scientific_skill_audit
	$(PYTHON) -c "import runpy,sys; sys.path.insert(0, '$(DISCOVERY_LIBS)'); runpy.run_module('src.scientific_discovery_explore', run_name='__main__')"
	$(PYTHON) -m src.scientific_discovery_report

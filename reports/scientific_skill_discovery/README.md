# Modality-first scientific discovery

Start with [the research brief](research_brief.md), [the offline finder](index.html),
[the six experimental proposals](RESEARCH_QUESTIONS.md) or
[the 18 modality cards](MODALITY_CARDS.md).

This exploratory analysis covers 1,161 indexed main-conference full texts. It
reconstructs original overlapping modality memberships, catalogs all 177 skills
in a pinned K-Dense repository, applies five reasoning guides and separates
automated retrieval from checked source passages. It does not train imaging
models, establish clinical utility or certify a novel research contribution.

> **In this public repo** only the scripts, curated inputs, write-ups, counts and figures are
> included. Files that quote paper full text (`corpus_map.json`, `paper_signals.csv`,
> `retrieval_evidence.csv`, `checked_evidence.*`, `checked_rebuttals.csv`,
> `cross_modality_reading_links.csv`, `lexical_topic_assignments.csv`) are regenerated on your machine
> by the commands below once you have a local corpus ([DATA.md](../../docs/DATA.md)). The offline
> finder (`index.html`) holds titles, abstracts, tags, links and our own short claims, and is published
> on the [project website](https://maystroh.github.io/miccai2026/#discovery).
> Repository-access status comes from an optional local input; without it the column reads `unknown`.

## Reproduction

From the project root, with Python 3.12 or later:

```text
make discovery-setup PYTHON=python
make discovery-fetch PYTHON=python
make discovery-report PYTHON=python
make test PYTHON=python
```

`discovery-setup` installs optional plotting and text-analysis dependencies in
the ignored `.cache/scientific_discovery_libs/` directory. `discovery-fetch`
downloads only pinned public `SKILL.md` files to an ignored cache. No downloaded
code is executed. The report then regenerates offline, provided that this cache
is present. Existing raw papers and review files are read only.

Without Make, use PowerShell:

```powershell
python -m pip install --disable-pip-version-check --no-input --target .cache/scientific_discovery_libs -r requirements-discovery.txt
python -m src.scientific_skill_audit --fetch
python -m src.scientific_discovery
$env:PYTHONPATH = (Resolve-Path '.cache/scientific_discovery_libs').Path
python -m src.scientific_discovery_explore
python -m src.scientific_discovery_report
python -m unittest discover -s tests -v
```

`python -m src.scientific_discovery` alone uses only the standard library.
All commands are non-interactive and report failures with nonzero status.

## Artifact boundaries

- `inputs/` holds the scope, regex vocabulary, pinned skill-file inventory,
  checked-claim register, modality questions, research proposals and external
  search boundary. Curated records were produced and source-checked by one AI
  analyst; independent human review is pending.
- `corpus_map.json`, `paper_signals.csv`, `modality_signals.csv` and
  `retrieval_evidence.csv` are automatically extracted. A term match is not an
  adjudicated experimental fact. Bibliographies are excluded, but related-work
  and future-work mentions remain possible.
- `checked_evidence.csv` provides page, original Markdown line and source hash
  for the smaller set of contextual claims. `checked_rebuttals.csv` records the
  corresponding review CSV and field; its record number is a CSV record index,
  not a physical text-file line when fields contain embedded newlines.
- `lexical_topics.json`, `lexical_topic_assignments.csv` and
  `cross_modality_reading_links.csv` are exploratory NMF/TF-IDF outputs. Disjoint
  tags do not prove different acquisition modalities.
- PNG/SVG figures show exact counts from the extraction tables. No inferential
  comparison, meta-analysis, evidence-quality score or novelty score is made.
- `index.html` embeds its data, uses no network for filtering and escapes source
  strings before rendering. Official paper links open on request. The generated
  app never reads credentials or sends corpus text to external services.

Repository-access status is reused from the existing 1 October 2026 audit and
does not establish current implementation, dataset or checkpoint availability.
Raw copyrighted papers are not duplicated into the report. Local research
preferences are not included in any generated artifact.

## Attribution

Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026).
*Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents.*
[arXiv:2609.00065](https://doi.org/10.48550/arXiv.2609.00065).
The [skill audit](SKILLS_AUDIT.md) records the pinned repository and actual uses.

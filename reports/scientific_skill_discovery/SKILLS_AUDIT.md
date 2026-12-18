# Scientific Agent Skills applicability audit

Pinned repository: [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/593377bb048752abb0152deab9fbb1083a6087df), commit `593377bb048752abb0152deab9fbb1083a6087df`.

The inventory covers all **177 immediate skill entry files** and the pinned tree's script/reference/asset paths. The catalog extracts descriptions, versions, section headings and resource paths. Five reasoning guides were read in depth and applied. This is not a line-by-line review of every helper implementation or a security certification.

| Disposition | Skills | What happened |
|---|---:|---|
| Applied reasoning guidance | 5 | Literature review, critical thinking, brainstorming, hypothesis generation, experimental design |
| Optional corpus or communication support | 40 | Catalogued; no claim that their bundled CLIs ran |
| Requires imaging, model or other research data | 29 | Mapped to possible follow-up; Markdown alone is insufficient |
| Other scientific domains or external systems | 103 | Catalogued; not applied to this paper corpus |

## Applied workflow and actual outputs

| Guide | Procedure used | Concrete output |
|---|---|---|
| literature-review | Fix corpus boundary, deduplicate identities, retain traceable source locations, check neighboring literature | Corpus manifest, original modality map, checked evidence and search boundary |
| scientific-critical-thinking | Separate claims, measurements, assumptions and applicability; check rebuttals before criticizing | ECE versus task-risk distinctions, calibration-reuse audit, source limitations |
| scientific-brainstorming | Generate alternatives and explicit counterarguments, avoid automatic hypothesis scores | Six candidate projects with rivals and feasibility conditions |
| hypothesis-generation | Freeze observations; state predictions, disconfirmation and novelty boundaries | Evidence-linked candidate hypotheses and falsifiers |
| experimental-design | Define independent units, matched comparators, blocking and holdout roles | Patient/site/video-aware experiment plans |

No bundled K-Dense executable was run and no global skill installation was made. Local analysis code performs the text extraction, NMF/TF-IDF retrieval, deterministic tables and plots. The full-text corpus was not uploaded to a third-party research or embedding service. No repository implementation was analysed.

## Why the other features were not all run

Database clients need a defined question and sometimes authorised access. DICOM, histology, microscopy and imaging workflows need raw images and acquisition metadata. Omics, molecular simulation and laboratory automation need corresponding measurements or experiments. A report cannot convert a paper description into those inputs. Writing, grant, presentation and diagram tools are downstream options once a project is selected. A zero count in this conference corpus does not justify a novelty claim.

## Every skill

See [skill_catalog.csv](skill_catalog.csv) for full descriptions, versions, hashes, all documented sections and script paths. The following compact inventory retains the disposition of every skill.

| Skill | Disposition | Version | Script / reference / asset files |
|---|---|---|---|
| [13c-metabolic-flux](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/13c-metabolic-flux/SKILL.md) | other_domain_or_external_system | 1.2 | 3 / 2 / 10 |
| [adaptyv](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/adaptyv/SKILL.md) | other_domain_or_external_system | 1.5 | 0 / 1 / 0 |
| [aeon](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/aeon/SKILL.md) | requires_imaging_or_model_data | 1.3 | 0 / 11 / 0 |
| [alphagenome](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/alphagenome/SKILL.md) | other_domain_or_external_system | 1.2 | 4 / 3 / 0 |
| [analytical-method-validation](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/analytical-method-validation/SKILL.md) | other_domain_or_external_system | 2.0 | 8 / 6 / 2 |
| [anndata](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/anndata/SKILL.md) | other_domain_or_external_system | 1.4 | 0 / 5 / 0 |
| [arbor](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/arbor/SKILL.md) | other_domain_or_external_system | 1.6 | 1 / 4 / 0 |
| [arboreto](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/arboreto/SKILL.md) | other_domain_or_external_system | 1.3 | 1 / 3 / 0 |
| [astropy](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/astropy/SKILL.md) | other_domain_or_external_system | 1.5 | 0 / 8 / 0 |
| [autoskill](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/autoskill/SKILL.md) | other_domain_or_external_system | 1.6 | 10 / 3 / 0 |
| [benchling-integration](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/benchling-integration/SKILL.md) | other_domain_or_external_system | 1.7 | 0 / 5 / 0 |
| [bgpt-paper-search](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/bgpt-paper-search/SKILL.md) | corpus_or_communication | 1.3 | 0 / 0 / 0 |
| [bids](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/bids/SKILL.md) | requires_imaging_or_model_data | 1.3 | 1 / 6 / 0 |
| [biopython](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/biopython/SKILL.md) | other_domain_or_external_system | 1.5 | 0 / 8 / 0 |
| [bioservices](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/bioservices/SKILL.md) | other_domain_or_external_system | 1.7 | 4 / 3 / 0 |
| [bulk-rnaseq](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/bulk-rnaseq/SKILL.md) | other_domain_or_external_system | 2.0 | 3 / 4 / 0 |
| [cantera](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/cantera/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 1 / 1 |
| [cellprofiler](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/cellprofiler/SKILL.md) | requires_imaging_or_model_data | 1.1 | 1 / 1 / 1 |
| [cellxgene-census](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/cellxgene-census/SKILL.md) | other_domain_or_external_system | 1.5 | 0 / 4 / 0 |
| [cirq](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/cirq/SKILL.md) | other_domain_or_external_system | 1.3 | 0 / 7 / 0 |
| [citation-management](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/citation-management/SKILL.md) | corpus_or_communication | 2.3 | 8 / 11 / 2 |
| [clinical-decision-support](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/clinical-decision-support/SKILL.md) | other_domain_or_external_system | 2.4 | 8 / 12 / 7 |
| [clinical-reports](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/clinical-reports/SKILL.md) | other_domain_or_external_system | 2.3 | 9 / 11 / 15 |
| [cobrapy](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/cobrapy/SKILL.md) | other_domain_or_external_system | 1.5 | 0 / 2 / 0 |
| [consciousness-council](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/consciousness-council/SKILL.md) | other_domain_or_external_system | 1.2 | 0 / 1 / 0 |
| [dask](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/dask/SKILL.md) | corpus_or_communication | 1.4 | 0 / 7 / 0 |
| [database-lookup](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/database-lookup/SKILL.md) | corpus_or_communication | 1.8 | 0 / 82 / 0 |
| [datalad](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/datalad/SKILL.md) | requires_imaging_or_model_data | 1.2 | 0 / 3 / 0 |
| [datamol](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/datamol/SKILL.md) | other_domain_or_external_system | 1.4 | 0 / 9 / 0 |
| [deepchem](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/deepchem/SKILL.md) | other_domain_or_external_system | 2.0 | 4 / 5 / 0 |
| [deepspot-m](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/deepspot-m/SKILL.md) | requires_imaging_or_model_data | 1.2 | 0 / 2 / 0 |
| [deeptools](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/deeptools/SKILL.md) | other_domain_or_external_system | 2.0 | 2 / 6 / 1 |
| [depmap](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/depmap/SKILL.md) | other_domain_or_external_system | 1.2 | 1 / 1 / 0 |
| [dhdna-profiler](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/dhdna-profiler/SKILL.md) | other_domain_or_external_system | 2.0 | 0 / 1 / 0 |
| [diffdock](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/diffdock/SKILL.md) | other_domain_or_external_system | 1.6 | 3 / 3 / 2 |
| [dnanexus-integration](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/dnanexus-integration/SKILL.md) | other_domain_or_external_system | 2.3 | 2 / 9 / 0 |
| [esm](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/esm/SKILL.md) | other_domain_or_external_system | 2.0 | 1 / 6 / 0 |
| [etetoolkit](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/etetoolkit/SKILL.md) | other_domain_or_external_system | 3.0 | 2 / 6 / 0 |
| [exa-search](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/exa-search/SKILL.md) | corpus_or_communication | 1.4 | 2 / 2 / 0 |
| [experimental-design](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/experimental-design/SKILL.md) | applied_guidance | 1.5 | 2 / 4 / 0 |
| [exploratory-data-analysis](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/exploratory-data-analysis/SKILL.md) | corpus_or_communication | 1.4 | 13 / 6 / 1 |
| [fictiv](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/fictiv/SKILL.md) | other_domain_or_external_system | 1.3 | 3 / 6 / 0 |
| [flowio](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/flowio/SKILL.md) | other_domain_or_external_system | 2.3 | 1 / 5 / 0 |
| [flowkit](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/flowkit/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 2 / 0 |
| [fluidsim](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/fluidsim/SKILL.md) | other_domain_or_external_system | 1.4 | 10 / 6 / 0 |
| [folklore-variant-evidence](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/folklore-variant-evidence/SKILL.md) | other_domain_or_external_system | 1.2 | 0 / 1 / 0 |
| [generate-image](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/generate-image/SKILL.md) | corpus_or_communication | 3.3 | 1 / 1 / 0 |
| [geniml](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/geniml/SKILL.md) | other_domain_or_external_system | 1.4 | 8 / 5 / 0 |
| [genomic-coordinates](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/genomic-coordinates/SKILL.md) | other_domain_or_external_system | 1.3 | 5 / 4 / 0 |
| [genomic-intelligence](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/genomic-intelligence/SKILL.md) | other_domain_or_external_system | 1.4 | 0 / 5 / 0 |
| [geomaster](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/geomaster/SKILL.md) | other_domain_or_external_system | 1.5 | 1 / 15 / 0 |
| [geopandas](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/geopandas/SKILL.md) | other_domain_or_external_system | 1.4 | 7 / 6 / 0 |
| [get-available-resources](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/get-available-resources/SKILL.md) | corpus_or_communication | 1.5 | 5 / 3 / 0 |
| [gget](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/gget/SKILL.md) | other_domain_or_external_system | 1.7 | 3 / 5 / 0 |
| [ginkgo-cloud-lab](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/ginkgo-cloud-lab/SKILL.md) | other_domain_or_external_system | 2.3 | 0 / 18 / 0 |
| [glycoengineering](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/glycoengineering/SKILL.md) | other_domain_or_external_system | 1.4 | 2 / 2 / 0 |
| [gtars](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/gtars/SKILL.md) | other_domain_or_external_system | 1.5 | 8 / 6 / 0 |
| [histolab](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/histolab/SKILL.md) | requires_imaging_or_model_data | 1.5 | 0 / 7 / 0 |
| [hugging-science](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/hugging-science/SKILL.md) | other_domain_or_external_system | 1.5 | 1 / 6 / 0 |
| [hypogenic](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/hypogenic/SKILL.md) | corpus_or_communication | 1.4 | 7 / 6 / 4 |
| [hypothesis-generation](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/hypothesis-generation/SKILL.md) | applied_guidance | 2.4 | 8 / 10 / 8 |
| [imaging-data-commons](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/imaging-data-commons/SKILL.md) | requires_imaging_or_model_data | 1.8 | 1 / 13 / 0 |
| [infographics](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/infographics/SKILL.md) | corpus_or_communication | 1.10 | 2 / 5 / 0 |
| [iso-standards-readiness](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/iso-standards-readiness/SKILL.md) | other_domain_or_external_system | 1.3 | 10 / 9 / 12 |
| [lab-hardware-cad](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/lab-hardware-cad/SKILL.md) | other_domain_or_external_system | 1.5 | 4 / 7 / 1 |
| [labarchive-integration](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/labarchive-integration/SKILL.md) | other_domain_or_external_system | 1.4 | 3 / 4 / 0 |
| [lamindb](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/lamindb/SKILL.md) | other_domain_or_external_system | 2.0 | 0 / 7 / 0 |
| [latchbio-integration](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/latchbio-integration/SKILL.md) | other_domain_or_external_system | 2.3 | 1 / 9 / 0 |
| [latex-posters](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/latex-posters/SKILL.md) | corpus_or_communication | 1.10 | 3 / 9 / 4 |
| [liteparse](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/liteparse/SKILL.md) | corpus_or_communication | 1.6 | 1 / 5 / 0 |
| [literature-review](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/literature-review/SKILL.md) | applied_guidance | 1.11 | 5 / 5 / 1 |
| [mageck](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/mageck/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 2 / 0 |
| [marine-carbonate-chemistry](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/marine-carbonate-chemistry/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 2 / 0 |
| [markdown-mermaid-writing](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/markdown-mermaid-writing/SKILL.md) | corpus_or_communication | 1.3 | 0 / 27 / 1 |
| [market-research-reports](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/market-research-reports/SKILL.md) | other_domain_or_external_system | 1.5 | 8 / 7 / 10 |
| [markitdown](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/markitdown/SKILL.md) | corpus_or_communication | 2.5 | 3 / 7 / 0 |
| [matchms](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/matchms/SKILL.md) | other_domain_or_external_system | 2.3 | 1 / 6 / 0 |
| [matlab](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/matlab/SKILL.md) | other_domain_or_external_system | 1.4 | 8 / 8 / 3 |
| [matplotlib](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/matplotlib/SKILL.md) | corpus_or_communication | 1.4 | 2 / 4 / 0 |
| [medchem](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/medchem/SKILL.md) | other_domain_or_external_system | 1.4 | 1 / 2 / 0 |
| [modal](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/modal/SKILL.md) | requires_imaging_or_model_data | 1.5 | 0 / 12 / 0 |
| [molecular-dynamics](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/molecular-dynamics/SKILL.md) | other_domain_or_external_system | 1.3 | 0 / 2 / 0 |
| [molfeat](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/molfeat/SKILL.md) | other_domain_or_external_system | 2.0 | 0 / 4 / 0 |
| [ncats-arax](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/ncats-arax/SKILL.md) | other_domain_or_external_system | 1.2 | 1 / 2 / 0 |
| [networkx](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/networkx/SKILL.md) | corpus_or_communication | 1.4 | 0 / 6 / 0 |
| [neurokit2](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/neurokit2/SKILL.md) | requires_imaging_or_model_data | 1.4 | 7 / 12 / 0 |
| [neuropixels-analysis](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/neuropixels-analysis/SKILL.md) | requires_imaging_or_model_data | 2.6 | 7 / 10 / 1 |
| [nextflow](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/nextflow/SKILL.md) | other_domain_or_external_system | 1.4 | 0 / 7 / 0 |
| [nmrglue](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/nmrglue/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 1 / 1 |
| [nwb-conversion](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/nwb-conversion/SKILL.md) | requires_imaging_or_model_data | 1.1 | 1 / 2 / 1 |
| [omero-integration](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/omero-integration/SKILL.md) | requires_imaging_or_model_data | 1.6 | 5 / 9 / 0 |
| [onekgpd](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/onekgpd/SKILL.md) | other_domain_or_external_system | 1.4 | 2 / 2 / 1 |
| [ontology-term-resolution](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/ontology-term-resolution/SKILL.md) | corpus_or_communication | 1.4 | 7 / 4 / 0 |
| [open-notebook](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/open-notebook/SKILL.md) | corpus_or_communication | 1.5 | 4 / 4 / 0 |
| [openpiv](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/openpiv/SKILL.md) | other_domain_or_external_system | 1.3 | 4 / 1 / 0 |
| [opentrons-integration](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/opentrons-integration/SKILL.md) | other_domain_or_external_system | 2.3 | 6 / 7 / 0 |
| [optimize-for-gpu](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/optimize-for-gpu/SKILL.md) | requires_imaging_or_model_data | 1.6 | 0 / 15 / 0 |
| [pacsomatic](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pacsomatic/SKILL.md) | requires_imaging_or_model_data | 1.4 | 1 / 3 / 0 |
| [paper-lookup](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/paper-lookup/SKILL.md) | corpus_or_communication | 2.4 | 5 / 18 / 0 |
| [paperclip](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/paperclip/SKILL.md) | corpus_or_communication | 1.5 | 0 / 6 / 0 |
| [paperzilla](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/paperzilla/SKILL.md) | corpus_or_communication | 1.2 | 0 / 1 / 0 |
| [parallel-web](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/parallel-web/SKILL.md) | corpus_or_communication | 1.5 | 0 / 7 / 0 |
| [pathml](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pathml/SKILL.md) | requires_imaging_or_model_data | 1.4 | 6 / 6 / 0 |
| [pathogen-variant-surveillance](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pathogen-variant-surveillance/SKILL.md) | other_domain_or_external_system | 1.3 | 5 / 3 / 0 |
| [pathway-enrichment](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pathway-enrichment/SKILL.md) | other_domain_or_external_system | 1.3 | 1 / 4 / 0 |
| [peer-review](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/peer-review/SKILL.md) | corpus_or_communication | 2.4 | 8 / 6 / 9 |
| [pennylane](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pennylane/SKILL.md) | other_domain_or_external_system | 2.0 | 0 / 7 / 0 |
| [phylogenetics](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/phylogenetics/SKILL.md) | other_domain_or_external_system | 1.5 | 1 / 1 / 0 |
| [pi-agent](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pi-agent/SKILL.md) | other_domain_or_external_system | 1.6 | 0 / 35 / 0 |
| [pkpd-modeling](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pkpd-modeling/SKILL.md) | other_domain_or_external_system | 2.0 | 11 / 14 / 2 |
| [polars](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/polars/SKILL.md) | corpus_or_communication | 1.4 | 0 / 7 / 0 |
| [polars-bio](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/polars-bio/SKILL.md) | other_domain_or_external_system | 1.3 | 0 / 6 / 0 |
| [pptx-posters](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pptx-posters/SKILL.md) | corpus_or_communication | 2.4 | 10 / 7 / 3 |
| [primekg](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/primekg/SKILL.md) | other_domain_or_external_system | 1.4 | 1 / 1 / 0 |
| [primer-design](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/primer-design/SKILL.md) | other_domain_or_external_system | 1.1 | 5 / 5 / 4 |
| [protocolsio-integration](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/protocolsio-integration/SKILL.md) | other_domain_or_external_system | 1.4 | 7 / 6 / 1 |
| [pufferlib](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pufferlib/SKILL.md) | other_domain_or_external_system | 1.4 | 9 / 6 / 0 |
| [pybamm](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pybamm/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 1 / 1 |
| [pycalphad](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pycalphad/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 1 / 2 |
| [pydeseq2](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pydeseq2/SKILL.md) | other_domain_or_external_system | 1.7 | 1 / 4 / 0 |
| [pydicom](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pydicom/SKILL.md) | requires_imaging_or_model_data | 1.4 | 10 / 2 / 0 |
| [pyhealth](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pyhealth/SKILL.md) | requires_imaging_or_model_data | 1.3 | 0 / 6 / 1 |
| [pylabrobot](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pylabrobot/SKILL.md) | other_domain_or_external_system | 1.5 | 7 / 7 / 1 |
| [pymatgen](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pymatgen/SKILL.md) | other_domain_or_external_system | 1.5 | 9 / 5 / 0 |
| [pymc](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pymc/SKILL.md) | requires_imaging_or_model_data | 2.0 | 2 / 5 / 2 |
| [pymoo](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pymoo/SKILL.md) | other_domain_or_external_system | 1.6 | 5 / 8 / 0 |
| [pyopenms](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pyopenms/SKILL.md) | other_domain_or_external_system | 3.0 | 17 / 6 / 0 |
| [pysam](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pysam/SKILL.md) | other_domain_or_external_system | 2.3 | 4 / 9 / 0 |
| [pytdc](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pytdc/SKILL.md) | other_domain_or_external_system | 1.4 | 6 / 4 / 0 |
| [pytorch-lightning](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pytorch-lightning/SKILL.md) | requires_imaging_or_model_data | 1.4 | 3 / 7 / 0 |
| [pyzotero](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/pyzotero/SKILL.md) | corpus_or_communication | 1.4 | 0 / 14 / 0 |
| [qiime2-amplicon](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/qiime2-amplicon/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 1 / 0 |
| [qiskit](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/qiskit/SKILL.md) | other_domain_or_external_system | 2.3 | 3 / 11 / 0 |
| [qutip](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/qutip/SKILL.md) | other_domain_or_external_system | 1.4 | 7 / 5 / 0 |
| [rdkit](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/rdkit/SKILL.md) | other_domain_or_external_system | 1.5 | 4 / 6 / 0 |
| [relion](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/relion/SKILL.md) | requires_imaging_or_model_data | 1.1 | 1 / 2 / 0 |
| [relsa-severity-assessment](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/relsa-severity-assessment/SKILL.md) | other_domain_or_external_system | 1.3 | 4 / 3 / 1 |
| [research-grants](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/research-grants/SKILL.md) | corpus_or_communication | 1.5 | 0 / 12 / 3 |
| [research-lookup](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/research-lookup/SKILL.md) | corpus_or_communication | 1.7 | 2 / 1 / 0 |
| [rowan](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/rowan/SKILL.md) | other_domain_or_external_system | 1.7 | 0 / 5 / 0 |
| [scanpy](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scanpy/SKILL.md) | other_domain_or_external_system | 1.8 | 15 / 6 / 4 |
| [scholar-evaluation](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scholar-evaluation/SKILL.md) | corpus_or_communication | 2.4 | 8 / 5 / 5 |
| [scientific-brainstorming](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scientific-brainstorming/SKILL.md) | applied_guidance | 1.4 | 4 / 5 / 0 |
| [scientific-critical-thinking](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scientific-critical-thinking/SKILL.md) | applied_guidance | 1.5 | 0 / 8 / 0 |
| [scientific-schematics](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scientific-schematics/SKILL.md) | corpus_or_communication | 1.10 | 3 / 2 / 0 |
| [scientific-slides](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scientific-slides/SKILL.md) | corpus_or_communication | 1.12 | 7 / 11 / 5 |
| [scientific-visualization](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scientific-visualization/SKILL.md) | corpus_or_communication | 1.4 | 7 / 5 / 5 |
| [scientific-writing](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scientific-writing/SKILL.md) | corpus_or_communication | 2.3 | 9 / 12 / 9 |
| [scikit-bio](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scikit-bio/SKILL.md) | other_domain_or_external_system | 1.4 | 0 / 2 / 0 |
| [scikit-learn](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scikit-learn/SKILL.md) | corpus_or_communication | 1.5 | 2 / 8 / 0 |
| [scikit-survival](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scikit-survival/SKILL.md) | requires_imaging_or_model_data | 1.4 | 6 / 6 / 0 |
| [scvelo](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scvelo/SKILL.md) | other_domain_or_external_system | 2.0 | 1 / 1 / 0 |
| [scvi-tools](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/scvi-tools/SKILL.md) | other_domain_or_external_system | 1.4 | 0 / 8 / 0 |
| [seaborn](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/seaborn/SKILL.md) | corpus_or_communication | 1.5 | 0 / 7 / 0 |
| [shap](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/shap/SKILL.md) | requires_imaging_or_model_data | 2.3 | 1 / 8 / 0 |
| [simpy](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/simpy/SKILL.md) | other_domain_or_external_system | 1.6 | 7 / 8 / 0 |
| [stable-baselines3](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/stable-baselines3/SKILL.md) | other_domain_or_external_system | 2.0 | 3 / 4 / 0 |
| [statistical-analysis](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/statistical-analysis/SKILL.md) | corpus_or_communication | 2.0 | 1 / 5 / 0 |
| [statistical-power](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/statistical-power/SKILL.md) | corpus_or_communication | 1.3 | 2 / 3 / 0 |
| [statsmodels](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/statsmodels/SKILL.md) | requires_imaging_or_model_data | 1.5 | 0 / 9 / 0 |
| [sympy](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/sympy/SKILL.md) | requires_imaging_or_model_data | 1.5 | 0 / 7 / 0 |
| [tamarind](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/tamarind/SKILL.md) | other_domain_or_external_system | 1.3 | 0 / 4 / 0 |
| [tellurium](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/tellurium/SKILL.md) | other_domain_or_external_system | 1.1 | 1 / 1 / 2 |
| [tiledbvcf](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/tiledbvcf/SKILL.md) | other_domain_or_external_system | 1.3 | 0 / 1 / 0 |
| [timesfm-forecasting](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/timesfm-forecasting/SKILL.md) | other_domain_or_external_system | 3.0 | 2 / 8 / 0 |
| [torch-geometric](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/torch-geometric/SKILL.md) | requires_imaging_or_model_data | 1.4 | 0 / 7 / 0 |
| [torchdrug](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/torchdrug/SKILL.md) | other_domain_or_external_system | 1.4 | 0 / 9 / 0 |
| [transformers](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/transformers/SKILL.md) | requires_imaging_or_model_data | 1.5 | 0 / 6 / 0 |
| [treatment-plans](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/treatment-plans/SKILL.md) | other_domain_or_external_system | 2.4 | 8 / 8 / 6 |
| [umap-learn](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/umap-learn/SKILL.md) | requires_imaging_or_model_data | 1.5 | 0 / 1 / 0 |
| [uncertainty-and-units](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/uncertainty-and-units/SKILL.md) | requires_imaging_or_model_data | 1.3 | 7 / 7 / 0 |
| [usfiscaldata](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/usfiscaldata/SKILL.md) | other_domain_or_external_system | 1.5 | 0 / 8 / 0 |
| [vaex](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/vaex/SKILL.md) | corpus_or_communication | 1.3 | 0 / 7 / 0 |
| [venue-templates](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/venue-templates/SKILL.md) | corpus_or_communication | 1.6 | 3 / 12 / 16 |
| [waypoint-bio](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/waypoint-bio/SKILL.md) | other_domain_or_external_system | 1.3 | 2 / 5 / 0 |
| [what-if-oracle](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/what-if-oracle/SKILL.md) | corpus_or_communication | 1.3 | 0 / 1 / 0 |
| [zarr-python](https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/593377bb048752abb0152deab9fbb1083a6087df/skills/zarr-python/SKILL.md) | requires_imaging_or_model_data | 1.5 | 0 / 7 / 0 |

## Attribution

Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026). *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents.* [arXiv:2609.00065](https://doi.org/10.48550/arXiv.2609.00065). Authors and current record checked 24 October 2026. The paper's September version describes 163 skills; the pinned repository audited here has 177. Skill guidance is MIT-licensed. The attribution acknowledges procedural influence, not validation of this analysis.
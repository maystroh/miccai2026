# MICCAI 2026: evidence-backed research directions

Prepared 24 October 2026. **The most actionable initial project is an audit of whether medical uncertainty guarantees survive model selection, patient/video dependence and deployment changes.** A deeper biological project asks when synthetic images add information beyond a simpler direct predictor or an additional biomarker.

These recommendations are qualitative judgments about testability and available protocol detail, not automatic scientific rankings. Public-data access, complete releases, compute and novelty remain to be verified. The main-conference papers already contain many of the broad ideas; the opportunities below are narrower tests that could change their interpretation.

## What was actually done

Scanned all **1,161 unique indexed Markdown full texts**, approximately **4,216,009 body words** after bibliography exclusion. Recovered **1,566 original modality memberships across 18 tags**. All texts have page markers. Built a 23-feature vocabulary retrieval map, 14 exploratory NMF themes and 2,092 lexical reading links between papers with disjoint original tags. These links do not establish different physical modalities or shared mechanisms.

An AI analyst checked **27 source-linked claims from 16 selected papers**, and the relevant rebuttals for three papers. Other modality cards are explicitly marked as abstract-level or title/abstract orientation. This is not an assertion that an analyst semantically appraised all 1,161 papers. No raw imaging experiment or author-code reproduction was run. The review is exploratory and single-analyst, with no independent human screening.

Catalogued all 177 K-Dense skills and applied five relevant reasoning workflows; [the complete applicability audit](SKILLS_AUDIT.md) explains what was used and what needs different inputs. The [K-Dense methods paper](https://doi.org/10.48550/arXiv.2609.00065) is credited for that workflow.

## Five useful answers from the synthesis

### 1. The uncertainty quantity matters more than the word trustworthy

MMA-LTS reports confidence calibration with foreground-voxel ECE; CLS controls a new exchangeable case's voxel-FNR event; WaCT-US calibrates a contour-set score; ConVOLT calibrates volume intervals; endoscopic CFM marks reconstruction failures. An improvement in one does not automatically answer the others. Even local contour-scale visualization is not an independently guaranteed radius at every landmark. This prevents false comparisons and gives a clear experimental target before a new module is built.

Sources: [E02: 0659-Paper1236, p. 6, L181](https://papers.miccai.org/miccai-2026/0659-Paper1236.html); [E04: 0194-Paper2825, p. 5, L177](https://papers.miccai.org/miccai-2026/0194-Paper2825.html); [E09: 1146-Paper6356, p. 4, L75](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E20: 1093-Paper3256, p. 9, L222](https://papers.miccai.org/miccai-2026/1093-Paper3256.html); [E24: 0339-Paper2641, p. 1, L11](https://papers.miccai.org/miccai-2026/0339-Paper2641.html).

### 2. There is a concrete protocol question to test before adding a model

WaCT-US states that checkpoint selection and conformal calibration use the same validation set. Its patient/video-separated splitting is already a strength, and its reported coverage is not disproved by this observation. However, ordinary split-conformal exchangeability cannot simply be presumed after label-dependent selection; a selection-aware argument or empirical audit is needed. A matched-budget comparison with separate selection/calibration roles, grouped by independent patient, is a focused project. [Conformalized early stopping already exists](https://arxiv.org/abs/2301.11556), so the contribution must concern the medical structured-output setting and its actual implementation.

Sources: [E07: 1146-Paper6356, p. 5, L104](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E08: 1146-Paper6356, p. 6, L111](https://papers.miccai.org/miccai-2026/1146-Paper6356.html).

### 3. Sometimes the missing component is biological information

The controlled ADNI study tests MRI-to-amyloid PET ambiguity with two synthesis architectures and subject-level splitting. It reports balanced accuracy of 64.5% for MRI-only versus 85.3% for MRI plus plasma on the same 199-pair plasma test subset. This comparison does not establish MRI's incremental value over plasma alone, nor does it prove that a synthetic spatial image is needed for global amyloid classification. The rebuttal explicitly defers a plasma-only baseline and acknowledges this distinction. A matched-patient MRI-only/plasma-only/fusion comparison, followed by a regional-information test, could alter the practical conclusion.

Sources: [E10: 1155-Paper5073, p. 4, L61](https://papers.miccai.org/miccai-2026/1155-Paper5073.html); [E11: 1155-Paper5073, p. 4, L65](https://papers.miccai.org/miccai-2026/1155-Paper5073.html); [E12: 1155-Paper5073, p. 7, L154](https://papers.miccai.org/miccai-2026/1155-Paper5073.html); [checked rebuttal provenance](checked_rebuttals.csv). The finding concerns the studied ADNI task, not every MRI synthesis problem.

### 4. External testing exists; the remaining question is what it validates

It would be wrong to declare that this literature lacks external evaluation. The contrast-free DCE study includes 27 external patients; SAFE-Diff reserves 242 I-SPY2 patients for cross-institution evaluation; FedAgree holds out a Camelyon17 hospital; and the harmonization study includes traveling subjects and a pathological cohort. The narrower opportunity is to connect external testing to a declared task-risk endpoint, an appropriate independent unit and a response policy. The harmonization traveling cohort has nine people despite 97 scans: more scans do not create more independent participants.

Sources: [E13: 0692-Paper1983, p. 4, L76](https://papers.miccai.org/miccai-2026/0692-Paper1983.html); [E14: 0913-Paper3480, p. 6, L143](https://papers.miccai.org/miccai-2026/0913-Paper3480.html); [E15: 0052-Paper3157, p. 5, L97](https://papers.miccai.org/miccai-2026/0052-Paper3157.html); [E21: 0379-Paper5130, p. 7, L159](https://papers.miccai.org/miccai-2026/0379-Paper5130.html).

### 5. More experts or more synthetic detail is not automatically more useful evidence

CURA reports that fixed multi-expert panels can worsen accuracy and calibration while consuming more tokens in its measured QA setting. The calibration-target study shows that changing the label aggregation can itself change what probability is being evaluated. These observations suggest two useful controls for new work: compare against the strongest single source of information at equal cost, and write down the probability target before comparing calibration metrics. They are task-specific findings rather than universal claims about agents or expert panels.

Sources: [E23: 0725-Paper4416, p. 9, L264](https://papers.miccai.org/miccai-2026/0725-Paper4416.html); [E25: 0233-Paper2024, p. 5, L118](https://papers.miccai.org/miccai-2026/0233-Paper2024.html).

## Start by modality

![Modality coverage](modality_coverage.png)

| Original modality tag | Papers |
|---|---:|
| CT-XRay | 374 |
| MRI | 302 |
| ultrasounds | 135 |
| Histology | 114 |
| Photo_video | 112 |
| Others | 93 |
| Endoscopy | 90 |
| Microscopy | 61 |
| Physio-signals | 52 |
| Func_MRI | 48 |
| Computational_imagings | 31 |
| PET_SPECT | 31 |
| EHR | 28 |
| Diffusion-MRI | 25 |
| Multimodals | 24 |
| Robotics | 23 |
| Sensors | 19 |
| Spectroscopy | 4 |

Counts overlap and sum to 1,566 memberships, not 1,566 independent papers. The retained MRI directory contains 186 texts, while 302 unique papers carry an original MRI tag. Using only folders would have understated its coverage. Equivalent reconstruction is used for every modality.

The source taxonomy also mixes acquisition and algorithm vocabulary. The Spectroscopy tag includes a fundus paper about Fourier spectral processing, while other tagged papers use hyperspectral acquisitions; Sensors and Others are similarly mixed. A four-paper tag is therefore not evidence of an empty scientific field. Two MPI reconstruction papers even appear as disjoint-tag lexical neighbors. Add a reviewed acquisition/task taxonomy before drawing field-level scarcity conclusions.

[See a concrete question and anchor reading for every modality](MODALITY_CARDS.md).

![Vocabulary signals](modality_signal_map.png)

The map reports selected title/abstract regex matches only. 'Calibration' can mean scanner/system-matrix or feature calibration rather than probabilistic reliability; diffusion can mean acquisition physics rather than a generative method; many valid synonyms are absent from the dictionary. Related-work mentions remain possible in full-body matches. A match is a reading lead, and no match is not evidence that a study or field lacks the method. In particular, no conformal match in the Histology-tagged corpus cannot establish novelty: [medical performance estimation with histopathology was published earlier](https://arxiv.org/abs/2207.05796).

## Six projects with decisive tests

| Project | What would make it worth doing | First test |
|---|---|---|
| [H01: When do medical conformal guarantees survive the actual model-selection pipeline?](RESEARCH_QUESTIONS.md#h01--when-do-medical-conformal-guarantees-survive-the-actual-model-selection-pipeline) | After matching data budgets, model-selection reuse and dependence at patient/video level can explain part of the gap between nominal and achieved uncertainty coverage; a selection-aware, correctly grouped protocol may improve reliability without changing the imaging backbone. | Reproduce one coverage table with four truly separate roles: fitting, checkpoint selection, calibration and final testing. Do not add a new architecture before checking the protocol. |
| [H02: Reliability under the interaction of missing sequences and scanner shift](RESEARCH_QUESTIONS.md#h02--reliability-under-the-interaction-of-missing-sequences-and-scanner-shift) | The loss of task reliability under joint scanner/protocol change and clinically structured missingness exceeds what single-factor benchmarks suggest, especially for underrepresented lesion subgroups. | Build the site-by-sequence availability table and confirm that there are enough independent patients in each planned evaluation cell. |
| [H03: When should image synthesis abstain because the input lacks the necessary biology?](RESEARCH_QUESTIONS.md#h03--when-should-image-synthesis-abstain-because-the-input-lacks-the-necessary-biology) | A useful synthesis policy should be conditioned on whether available inputs contain task-relevant biological signal; where they do not, requesting another measurement or abstaining can outperform a more visually convincing synthetic image at the same review budget. | Run the matched-patient plasma-only baseline before investing in another synthesis architecture. |
| [H04: Does uncertainty-guided video fallback prevent actual task failures?](RESEARCH_QUESTIONS.md#h04--does-uncertainty-guided-video-fallback-prevent-actual-task-failures) | A temporally stable policy that switches to raw input or requests review during harmful degradations will reduce event-level misses more efficiently than independent per-frame rejection at the same review budget. | Specify one failure event and measure whether a simple raw-input fallback already solves it. |
| [H05: Can a label-free performance monitor detect when its own estimate fails?](RESEARCH_QUESTIONS.md#h05--can-a-label-free-performance-monitor-detect-when-its-own-estimate-fails) | Prevalence changes and shared checkpoint errors can produce confidently wrong label-free performance estimates; a small, targeted audit-label budget can make an explicit monitor-abstention policy more reliable than checkpoint agreement alone. | Test whether all checkpoints can agree while being wrong after a controlled prevalence or acquisition change. |
| [H06: Do calibration improvements transport across annotators as well as hospitals?](RESEARCH_QUESTIONS.md#h06--do-calibration-improvements-transport-across-annotators-as-well-as-hospitals) | Some apparent loss or gain in cross-site calibration is explained by reference-standard transport rather than image-model transport; explicitly separating these sources can reverse method rankings or reveal when recalibration is meaningful. | Write the intended probability target before choosing ECE or collecting additional labels. |

For a first prototype, H01 has the clearest documented protocol and named public benchmarks. H02 is compelling if real scanner/sequence metadata are accessible. H03 is the most direct test of whether an additional biological measurement is more useful than another synthesis architecture, but depends on controlled data access. H04–H06 need a defined event, audit-label budget or multi-rater reference before implementation. These are human-review starting points, not a selection of a winning hypothesis.

Each [full proposal](RESEARCH_QUESTIONS.md) includes located evidence, rival explanations, a primary endpoint, independent sampling unit, a falsifier, feasibility constraints and prior-art limitations. No sample-size or power result is invented: choose it after a pilot supplies plausible variance, prevalence and clustering assumptions.

## Cross-modality connections worth reading

- **Scar:** [CalcSeg](https://papers.miccai.org/miccai-2026/0140-Paper5989.html) segments LGE-CMR scar, while [Echo-SCAR](https://papers.miccai.org/miccai-2026/0333-Paper4373.html) predicts segment-level scar from echo paired with CMR within one year. This motivates a reference-timing and information-content study, not a pooled comparison of their metrics.
- **Input quality to action:** ultrasound-native quality metrics, quality-aware polyp memory and endoscopic conformal failure masks suggest a pipeline from degraded-input measurement to a controlled fallback. Those components already exist; what needs testing is full-sequence task benefit at equal review burden.
- **Probability target to segmentation:** rater-aware calibration can challenge how confidence methods are assessed when labels move from individual experts to consensus or between hospitals. A common ECE name does not make the targets equivalent.

The [2,092 machine-suggested reading links](cross_modality_reading_links.csv) are based on TF-IDF similarity over titles and abstracts, excluding pairs sharing original tags. The [14 lexical topics](lexical_topics.json) are exploratory NMF components. Neither output asserts a causal mechanism, scientific novelty or cross-study metric comparability.

## Prior-art and evidence boundary

A supplementary primary-source search deliberately challenged the proposals. It located existing conformalized early stopping, cross-hospital missingness calibration, conformal performance monitoring, hallucination benchmarks and a relevant MICCAI workshop project. These findings narrowed the proposals. The [query log and limits](inputs/search_boundary.json) preserve that boundary; this was not an exhaustive multi-database review. In particular, main-conference text coverage does not cover all workshops or the wider literature.

Counts of automatically mined reviewer themes are not treated as confirmed final-paper defects or used to rank hypotheses. Selected rebuttals and the final text were checked directly. Source paper code URLs and repository-access labels remain from the existing 1 October audit; they are not fresh claims that code, data or weights are currently complete.

## Files and reproduction

- [Offline searchable finder](index.html): filter all papers by original modality, vocabulary, anatomy, task or free text; open checked passages and official source links.
- [Complete K-Dense skill catalog](skill_catalog.csv) and [applicability audit](SKILLS_AUDIT.md).
- [Paper signals](paper_signals.csv), [modality signals](modality_signals.csv), [retrieval evidence](retrieval_evidence.csv), [checked evidence](checked_evidence.csv) and [rebuttal checks](checked_rebuttals.csv).
- [Six experimental plans](RESEARCH_QUESTIONS.md), [18 modality cards](MODALITY_CARDS.md), [scope](inputs/scope.json), [vocabulary](inputs/vocabulary.json), [runtime versions](analysis_environment.json) and [run manifest](run_manifest.json).

Run `make discovery-fetch` once for pinned skill descriptions, then `make discovery-report` for the complete derived output. Use `make discovery-ingest` for the standard-library corpus extraction alone. `make test` includes provenance and denominator checks. Exact Python commands and local-cache instructions are in [README.md](README.md).
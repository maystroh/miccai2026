# Modality-first research cards

Original modality memberships are reconstructed from the deduplication map. Papers can appear in several cards. The 18 tags include physical modalities and broad categories; they are not a clean acquisition taxonomy. Adjacent-field anchors are labelled in the status text. Questions are proposals, and most cards are abstract-level orientation rather than full evidence appraisal.

## CT-XRay — 374 original-tag papers

**Question.** When do marginal voxel-FNR controls fail to protect small-lesion subgroups after scanner or reference-label changes?

**Experiment.** Compare fixed-threshold, CLS and target-aligned calibration at fixed false-positive burden, with held-out scanner and lesion-size strata.

**Anchor reading.** [0194-Paper2825: Conformal 3D Lesion Segmentation with Balanced Risk Control](https://papers.miccai.org/miccai-2026/0194-Paper2825.html); [0725-Paper4416: On the Behavior of Calibration Error Under Rater Disagreement](https://papers.miccai.org/miccai-2026/0725-Paper4416.html).

**Evidence status.** Contextual source passages checked; candidate question, not established novelty.

## Computational_imagings — 31 original-tag papers

**Question.** How much physical measurement guidance is needed before a generative reconstruction preserves nanoparticle signal under a new acquisition system?

**Experiment.** Hold physical measurement budget constant, change simulator mismatch and system matrix sparsity, and measure quantitative reconstruction error. System-matrix calibration is not probability calibration.

**Anchor reading.** [0752-Paper1881: P2R-Net: Physics-to-Reality SM Calibration Network with Sparse Measurement Guidance for High-Precision MPI Reconstruction](https://papers.miccai.org/miccai-2026/0752-Paper1881.html); [0112-Paper1442: BiSA-DiT: A Bidirectional Spatially-Aware Diffusion Transformer for Sparse Tomographic Magnetic Particle Imaging](https://papers.miccai.org/miccai-2026/0112-Paper1442.html).

**Evidence status.** Abstract-based direction; acquisition labels need checking because the MPI anchors span different corpus folders.

## Diffusion-MRI — 25 original-tag papers

**Question.** Can anomaly uncertainty separate actual pathology from changed diffusion protocol or distortion?

**Experiment.** Cross healthy/pathological cases with acquisition or distortion changes, holding patients out and preserving disease-sensitive endpoints.

**Anchor reading.** [0242-Paper6538: DDecomp: Structured Uncertainty Decomposition Using Masked Autoencoders for Anomaly Detection in Diffusion MRI](https://papers.miccai.org/miccai-2026/0242-Paper6538.html); [0133-Paper3982: Bridging Single Distortion Artifacts and Multifactorial Clinical Quality: Few-Shot Biparametric MRI Quality Assessment via Distortion-Trained Prototypical Networks](https://papers.miccai.org/miccai-2026/0133-Paper3982.html).

**Evidence status.** Abstract-based direction; dataset-level feasibility and novelty search pending.

## EHR — 28 original-tag papers

**Question.** Does a multimodal survival model learn disease information or the hospital's testing and care pathway?

**Experiment.** Freeze the prediction time, preserve temporal splits, compare image-only, history-only and missingness-only baselines at a held-out hospital.

**Anchor reading.** [0164-Paper3722: ChronoSurv: A Clinical Pathway-Guided Graph Framework for Multimodal Survival Analysis](https://papers.miccai.org/miccai-2026/0164-Paper3722.html); [1060-Paper4415: Time-Grounded Clinical Prediction from Longitudinal Multimodal Patient Histories](https://papers.miccai.org/miccai-2026/1060-Paper4415.html).

**Evidence status.** Abstract-based direction; temporal and care-process confounding are hypotheses to test.

## Endoscopy — 90 original-tag papers

**Question.** Does marking an unreliable reconstruction actually reduce missed events across a whole procedure?

**Experiment.** Compare quality-aware memory and uncertainty-based raw-video fallback at fixed review burden, with complete procedures held out.

**Anchor reading.** [0903-Paper2213: Robust Colonoscopy Video Polyp Segmentation via Quality-Aware Memory and Prototype Alignment](https://papers.miccai.org/miccai-2026/0903-Paper2213.html); [1093-Paper3256: Trustworthy Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/1093-Paper3256.html).

**Evidence status.** Methods, evaluation passages and selected rebuttal checked; narrower action-utility question.

## Func_MRI — 48 original-tag papers

**Question.** Do reconstruction and representation gains survive when task dynamics, motion and age distributions change together?

**Experiment.** Measure activation retrieval or a prespecified connectivity endpoint alongside image fidelity, using held-out subjects and protocols.

**Anchor reading.** [0243-Paper2792: DD-INR: Dynamics-Driven Implicit Neural Representation for Accelerated Whole-Brain Functional MRI Reconstruction](https://papers.miccai.org/miccai-2026/0243-Paper2792.html); [0549-Paper1376: Latent Pathology–Age Decoupling in Functional Connectivity Graphs for Multi-task Schizophrenia Assessment](https://papers.miccai.org/miccai-2026/0549-Paper1376.html).

**Evidence status.** Abstract-based direction; activation preservation and age decoupling are already explicit source contributions.

## Histology — 114 original-tag papers

**Question.** When does a label-free monitor become confidently wrong because hospitals share the same shortcut or label convention?

**Experiment.** Cross hospital/stain shift with prevalence and shared-error changes; compare checkpoint agreement with a fixed small audit-label budget.

**Anchor reading.** [0379-Paper5130: FedAgree: Label-Free Performance Estimation Under Distribution Shift for Federated Medical Imaging Analysis](https://papers.miccai.org/miccai-2026/0379-Paper5130.html); [0725-Paper4416: On the Behavior of Calibration Error Under Rater Disagreement](https://papers.miccai.org/miccai-2026/0725-Paper4416.html).

**Evidence status.** FedAgree source passages checked; second anchor supplies an adjacent-field reference-target principle.

## MRI — 302 original-tag papers

**Question.** Which reliability failures come from missing sequences, acquisition shift, and genuinely absent biological information?

**Experiment.** Separate a scanner-by-missingness stress test from a matched MRI-only/plasma-only/fusion information audit; do not treat them as one pooled experiment.

**Anchor reading.** [0659-Paper1236: Missing Modality-Aware Calibration for Trustworthy Brain Tumor Segmentation](https://papers.miccai.org/miccai-2026/0659-Paper1236.html); [0052-Paper3157: Anatomy- and Site-Guided 3D Patch Diffusion for Robust MRI Harmonization](https://papers.miccai.org/miccai-2026/0052-Paper3157.html); [1155-Paper5073: When Brains Disagree: Biological Ambiguity Underlies the Challenge of Amyloid PET Synthesis from Structural MRI](https://papers.miccai.org/miccai-2026/1155-Paper5073.html).

**Evidence status.** Contextual source passages and selected rebuttals checked; broad components already have prior work.

## Microscopy — 61 original-tag papers

**Question.** Does few-shot foundation-model transfer preserve cell-level measurements under changed microscopes and staining or preparation?

**Experiment.** Hold specimens/patients out, vary acquisition separately from biology, and measure counts/morphology as well as segmentation overlap.

**Anchor reading.** [0014-Paper4243: A Multimodal 3D Foundation Model for Light Sheet Fluorescence Microscopy Enables Few-Shot Segmentation, Classification, and Deblurring](https://papers.miccai.org/miccai-2026/0014-Paper4243.html); [0833-Paper0275: Prototype-Driven Robust Domain Generalization in Corneal Endothelial Cell Segmentation](https://papers.miccai.org/miccai-2026/0833-Paper0275.html).

**Evidence status.** Title/abstract-based direction; no raw microscopy images analysed.

## Multimodals — 24 original-tag papers

**Question.** Can a system distinguish useful complementary evidence from a missingness shortcut or redundant extra expert?

**Experiment.** Compare strongest single-modality predictor, direct fusion and retrieval/imputation at equal patients, evidence access and compute; include a missingness-only baseline.

**Anchor reading.** [0854-Paper5091: RAM-Missing: Retrieval-Augmented Missing-Aware Fusion for Robust Lung Cancer Subtyping](https://papers.miccai.org/miccai-2026/0854-Paper5091.html); [0233-Paper2024: CURA: Calibrated Uncertainty with Retrieval and Agents for Trustworthy Multimodal Medical Decision Support](https://papers.miccai.org/miccai-2026/0233-Paper2024.html).

**Evidence status.** RAM-Missing abstract and CURA source passages checked; missing-aware routing and adaptive councils already exist.

## Others — 93 original-tag papers

**Question.** Which papers should be regrouped by actual acquisition, task and failure mechanism before research gaps are counted?

**Experiment.** Retain original tags but add a reviewed acquisition/task taxonomy; avoid treating this mixed catch-all as a coherent imaging modality.

**Anchor reading.** [0112-Paper1442: BiSA-DiT: A Bidirectional Spatially-Aware Diffusion Transformer for Sparse Tomographic Magnetic Particle Imaging](https://papers.miccai.org/miccai-2026/0112-Paper1442.html); [0173-Paper2960: ClinLoop: Human-AI Collaborative Agents for Multimodal Breast Cancer Diagnosis Under Incomplete Clinical Data](https://papers.miccai.org/miccai-2026/0173-Paper2960.html).

**Evidence status.** Corpus-quality finding; not a biological research niche inferred from category size.

## PET_SPECT — 31 original-tag papers

**Question.** Do dose-conditioned or adapted images preserve tracer-specific biology rather than merely looking cleaner?

**Experiment.** Hold out tracer/scanner settings where lawful paired data exist; measure quantitative uptake and task accuracy separately from global fidelity.

**Anchor reading.** [0611-Paper2041: MAP-Diff: Multi-anchor Guided Diffusion for Progressive 3D Whole-Body Low-Dose PET Denoising](https://papers.miccai.org/miccai-2026/0611-Paper2041.html); [0768-Paper1581: PET-Adapter: Test-Time Domain Adaptation for Full and Limited-Angle PET Image Reconstruction](https://papers.miccai.org/miccai-2026/0768-Paper1581.html); [1155-Paper5073: When Brains Disagree: Biological Ambiguity Underlies the Challenge of Amyloid PET Synthesis from Structural MRI](https://papers.miccai.org/miccai-2026/1155-Paper5073.html).

**Evidence status.** Abstract-based dose/adaptation direction plus contextual biological-ambiguity evidence; no PET/SPECT-wide conclusion.

## Photo_video — 112 original-tag papers

**Question.** Can an adaptation or performance monitor recognize when apparently stable predictions are consistently wrong?

**Experiment.** Compare frozen, adapted and abstaining systems under continuous domain order, with independent patient-level audit labels and matched compute.

**Anchor reading.** [0325-Paper0402: ECFR: Entropy-Consistency Flow Rectification in Test-Time Adaptation for Medical Foundation Models](https://papers.miccai.org/miccai-2026/0325-Paper0402.html); [0379-Paper5130: FedAgree: Label-Free Performance Estimation Under Distribution Shift for Federated Medical Imaging Analysis](https://papers.miccai.org/miccai-2026/0379-Paper5130.html).

**Evidence status.** Abstract-based adaptation direction; monitor limitations checked in FedAgree.

## Physio-signals — 52 original-tag papers

**Question.** Does quality-gated adaptation reject rare pathological signals as noise?

**Experiment.** Cross true physiological class with signal artifact severity and device shift; report rare-class false rejection and retained-set performance.

**Anchor reading.** [1040-Paper2304: Test-Time Adaptation for ECG Classification via SQI-Gated Self-training and Beat-Rhythm Consistency](https://papers.miccai.org/miccai-2026/1040-Paper2304.html); [0143-Paper1908: CalibSleep: Cross-Modal Calibration and Rule-Aware Learning for Automatic Sleep Stage Classification](https://papers.miccai.org/miccai-2026/0143-Paper1908.html).

**Evidence status.** Abstract-based direction; quality-gated ECG adaptation already exists.

## Robotics — 23 original-tag papers

**Question.** How should reference-registration uncertainty propagate into tracking acceptance or image-enhancement fallback?

**Experiment.** Propagate uncertainty in transform chains and compare task failure detection at fixed latency using independent reference measurements.

**Anchor reading.** [0134-Paper0829: Bridging the Markerless Tracking Validation Gap: Intraoperative X-Ray Workflow Integration](https://papers.miccai.org/miccai-2026/0134-Paper0829.html); [1093-Paper3256: Trustworthy Endoscopic Super-Resolution](https://papers.miccai.org/miccai-2026/1093-Paper3256.html).

**Evidence status.** Abstract/design passages checked; coordinate-frame and registration-reference uncertainty require task-specific treatment.

## Sensors — 19 original-tag papers

**Question.** Does patient- or device-aware reconstruction transport to a new person and sensor placement?

**Experiment.** Hold patients and device or placement conditions out separately, and measure physiological reconstruction error at equal calibration cost.

**Anchor reading.** [0280-Paper5574: Digital Twin of the Lung from Wearable Biosignals for Real-Time Respiratory Monitoring](https://papers.miccai.org/miccai-2026/0280-Paper5574.html); [0652-Paper1866: MetaFormer: Efficient Metadata-Guided Transformer for Patient-Aware 12-Lead Electrocardiogram Reconstruction](https://papers.miccai.org/miccai-2026/0652-Paper1866.html).

**Evidence status.** Title/abstract-based direction; the source tag also contains ordinary imaging papers and is not a clean device taxonomy.

## Spectroscopy — 4 original-tag papers

**Question.** Can wavelength-dependent acquisition drift be separated from tissue biology in actual hyperspectral data?

**Experiment.** Use patient/specimen-separated hyperspectral evaluation with physical wavelength metadata. Exclude ordinary fundus Fourier processing from any claim about spectroscopy acquisition.

**Anchor reading.** [1151-Paper5158: Wavelet-Guided Spectral–Spatial Learning for Medical Hyperspectral Image Segmentation](https://papers.miccai.org/miccai-2026/1151-Paper5158.html); [0718-Paper6038: Non-Stationary Spectral State-Space Networks with Region-Wise Frequency Routing for Robust Fundus Vessel Segmentation](https://papers.miccai.org/miccai-2026/0718-Paper6038.html).

**Evidence status.** Taxonomy audit plus abstract-based question; four tagged papers do not establish a sparse scientific field.

## ultrasounds — 135 original-tag papers

**Question.** Do quality and contour-confidence measures remain useful after patient, scanner and reference-standard changes?

**Experiment.** Audit model-selection/calibration separation, patient/video grouping and task-specific outcomes; assess pairing interval for CMR-derived scar labels.

**Anchor reading.** [1146-Paper6356: WaCT-US: Cyclic-Alignment Scaled Contour Tubes for Efficient, Calibrated Uncertainty in Echocardiography](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [0253-Paper2414: Defining Robust Ultrasound Quality Metrics via an Ultrasound Foundation Model](https://papers.miccai.org/miccai-2026/0253-Paper2414.html); [0333-Paper4373: Echo-SCAR: Temporal Feature Learning for Myocardial Scar Detection from Routine Echocardiography](https://papers.miccai.org/miccai-2026/0333-Paper4373.html).

**Evidence status.** Contextual source passages checked; learned quality scores and conformal contour sets already exist.

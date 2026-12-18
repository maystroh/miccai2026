# Six candidate research projects

Prepared 24 October 2026. These are AI-assisted proposals, not validated hypotheses or certified novelty. Source checks are by one AI analyst. No imaging model was trained or reproduced.

## H01 — When do medical conformal guarantees survive the actual model-selection pipeline?

**Modalities:** ultrasounds, Endoscopy, CT-XRay, MRI.

**Located evidence.** The inspected methods calibrate different objects: voxel-FNR thresholds, contour sets, reconstruction-failure masks and scalar volumes. WaCT-US explicitly reuses validation data for checkpoint selection and calibration, whereas other methods describe separate calibration sets. Coverage reported per frame does not mean every frame in a video is covered.

Sources: [E04: 0194-Paper2825, p. 5, L177](https://papers.miccai.org/miccai-2026/0194-Paper2825.html); [E07: 1146-Paper6356, p. 5, L104](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E08: 1146-Paper6356, p. 6, L111](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E09: 1146-Paper6356, p. 4, L75](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E19: 1093-Paper3256, p. 6, L102](https://papers.miccai.org/miccai-2026/1093-Paper3256.html); [E24: 0339-Paper2641, p. 1, L11](https://papers.miccai.org/miccai-2026/0339-Paper2641.html).

**Candidate hypothesis.** After matching data budgets, model-selection reuse and dependence at patient/video level can explain part of the gap between nominal and achieved uncertainty coverage; a selection-aware, correctly grouped protocol may improve reliability without changing the imaging backbone.

**Rival explanations.** Checkpoint choice is stable enough that reuse has negligible practical effect. Scanner or patient mix, rather than selection reuse, explains the coverage gap. Wider sets merely trade useful precision for nominal coverage.

**Decisive experiment.** Begin with CAMUS and EchoNet under their access terms. Compare shared selection/calibration, disjoint selection/calibration, and a justified selection-aware approach using the same training and total holdout budgets. Freeze checkpoint search, include the original backbone and uncertainty baselines, and repeat patient/video-grouped partitions. Distinguish per-frame from per-patient or simultaneous video coverage. Treat structured-output adaptation of conformalized early stopping as a method-development question, not an automatic theorem transfer.

**Primary outcome.** Patient-level coverage shortfall at a prespecified nominal target, accompanied by set efficiency at matched achieved coverage. Record the exact contour or risk event before choosing the method.

**Analysis unit and controls.** Pair methods on the same held-out patients, bootstrap independent patients/videos, and preserve repeated phases/frames/seeds within those units. Fit checkpoint selection and score design before final calibration. Keep shifted-site testing separate from exchangeable testing.

**What would weaken this direction.** No material coverage difference after matched-budget, patient-grouped evaluation, or a disjoint split reduces coverage shortfall only by producing impractically large sets.

**Prior-art boundary.** Related statistical methods already exist, including conformalized early stopping. Candidate contribution: a medical structured-output implementation audit and a tested protocol or adaptation, not the idea that reuse can matter.

**Feasibility.** Strong candidate for an initial project because public benchmark names and explicit protocols are available. Dataset access, releases, runtime and implementation fidelity still require verification.

**First action.** Reproduce one coverage table with four truly separate roles: fitting, checkpoint selection, calibration and final testing. Do not add a new architecture before checking the protocol.

**Status:** source-passages-checked; external prior-art-located; experiments-not-run.

Located external sources: [primary source 1](https://arxiv.org/abs/2301.11556).

## H02 — Reliability under the interaction of missing sequences and scanner shift

**Modalities:** MRI, CT-XRay, Multimodals.

**Located evidence.** Missing Modality-Aware Local Temperature Scaling already addresses combination-specific confidence errors and preserves Dice. CLS already controls a voxel-FNR event under exchangeability. These endpoints and assumptions differ; neither observation alone establishes reliable missing-sequence deployment at a new hospital.

Sources: [E01: 0659-Paper1236, p. 5, L126](https://papers.miccai.org/miccai-2026/0659-Paper1236.html); [E02: 0659-Paper1236, p. 6, L181](https://papers.miccai.org/miccai-2026/0659-Paper1236.html); [E03: 0659-Paper1236, p. 6, L185](https://papers.miccai.org/miccai-2026/0659-Paper1236.html); [E04: 0194-Paper2825, p. 5, L177](https://papers.miccai.org/miccai-2026/0194-Paper2825.html); [E06: 0194-Paper2825, p. 9, L385](https://papers.miccai.org/miccai-2026/0194-Paper2825.html); [E23: 0725-Paper4416, p. 9, L264](https://papers.miccai.org/miccai-2026/0725-Paper4416.html).

**Candidate hypothesis.** The loss of task reliability under joint scanner/protocol change and clinically structured missingness exceeds what single-factor benchmarks suggest, especially for underrepresented lesion subgroups.

**Rival explanations.** Missingness alone accounts for the effect; scanner shift adds little. Label-style or disease-prevalence differences explain the apparent scanner effect. Simple site-specific recalibration performs as well as a complex joint method.

**Decisive experiment.** Use a dataset with verified site/scanner provenance and patient-disjoint splits; do not assume that a preprocessed challenge dataset retains enough protocol information. Prespecify two clinically relevant availability patterns and source-versus-held-out-site evaluation, with quality strata as an exploratory extension. Compare fixed threshold, global temperature scaling, MMA-LTS, CLS and simple mask/site recalibration with equal labelled calibration budgets. Include real missingness where observable, not only independent random modality dropout.

**Primary outcome.** Worst prespecified site-by-availability cell's excess missed-lesion rate at a fixed false-positive-volume budget; report cell sample sizes and uncertainty. This endpoint requires lesion annotations and cannot be obtained from ECE alone.

**Analysis unit and controls.** Report site-level and pooled results, patient-level intervals, lesion-size stratification and the missingness-by-site interaction. Treat site effects as transport associations unless matched acquisitions or an identification design justify stronger claims. Keep label aggregation and ECE definition fixed.

**What would weaken this direction.** No reproducible interaction beyond single-factor effects, or a simple calibration baseline matches the proposed joint method across held-out sites.

**Prior-art boundary.** Missing-modality calibration and cross-hospital missingness-aware conformal prediction already exist. The candidate contribution is the specified 3D lesion-risk stress test and any demonstrable joint benefit at equal calibration cost.

**Feasibility.** Moderate: requires reliable acquisition metadata and site-separated lesion labels. Establish access before committing to this direction.

**First action.** Build the site-by-sequence availability table and confirm that there are enough independent patients in each planned evaluation cell.

**Status:** source-passages-checked; direct-adjacent-prior-art-located; novelty-unresolved.

Located external sources: [primary source 1](https://arxiv.org/abs/2609.30781).

## H03 — When should image synthesis abstain because the input lacks the necessary biology?

**Modalities:** MRI, PET_SPECT, CT-XRay, ultrasounds.

**Located evidence.** The ADNI ambiguity study reports that molecular biomarkers improve amyloid-target prediction on the same test subset, while its rebuttal defers plasma-only testing. DCE synthesis papers already include external evaluation, and endoscopic SR already has conformal failure masks. These are distinct tasks, so their results cannot be numerically pooled.

Sources: [E10: 1155-Paper5073, p. 4, L61](https://papers.miccai.org/miccai-2026/1155-Paper5073.html); [E11: 1155-Paper5073, p. 4, L65](https://papers.miccai.org/miccai-2026/1155-Paper5073.html); [E12: 1155-Paper5073, p. 7, L154](https://papers.miccai.org/miccai-2026/1155-Paper5073.html); [E13: 0692-Paper1983, p. 4, L76](https://papers.miccai.org/miccai-2026/0692-Paper1983.html); [E14: 0913-Paper3480, p. 6, L143](https://papers.miccai.org/miccai-2026/0913-Paper3480.html); [E16: 0253-Paper2414, p. 1, L15](https://papers.miccai.org/miccai-2026/0253-Paper2414.html); [E20: 1093-Paper3256, p. 9, L222](https://papers.miccai.org/miccai-2026/1093-Paper3256.html).

**Candidate hypothesis.** A useful synthesis policy should be conditioned on whether available inputs contain task-relevant biological signal; where they do not, requesting another measurement or abstaining can outperform a more visually convincing synthetic image at the same review budget.

**Rival explanations.** A strong direct predictor without synthesis provides all the benefit. Plasma alone explains the apparent benefit of MRI plus plasma for global amyloid status. Registration, timing or cohort selection, rather than biological ambiguity, causes failure. The result applies to amyloid PET but does not transfer to contrast-enhancement tasks.

**Decisive experiment.** Start with the exact ADNI plasma-available subset and preserve subject-level assignments. Train MRI-only, plasma-only and MRI-plus-plasma predictors on the same patients; compare direct biomarker/status prediction with synthesis followed by prediction. Add shuffled-plasma and information-ablation controls. Separate global amyloid status from regional PET distribution. Only then test an analogous input-sufficiency/abstention idea on paired contrast-free DCE data with measured enhancement and patient/site holdouts.

**Primary outcome.** Incremental regional target accuracy and task sensitivity from MRI plus plasma over plasma-only, on untouched subjects, at a fixed abstention fraction. Define a separate, task-appropriate endpoint for any later DCE study.

**Analysis unit and controls.** Use paired patient-level uncertainty estimates, fixed training sample scopes and predeclared biological strata. Count repeated MRI/PET pairs within subject, audit imaging-to-biomarker timing, and report abstention burden as well as retained-case performance.

**What would weaken this direction.** MRI adds no reproducible regional information over plasma alone; abstention brings no benefit beyond a simple direct predictor; or biological-stratum effects disappear after timing and cohort controls.

**Prior-art boundary.** Biological ambiguity, synthesis hallucinations, task-aware quality metrics and failure masking already have prior work. Candidate contribution: establish the incremental information and action utility of synthesis for a narrowly chosen task, then test an input-sufficiency policy.

**Feasibility.** Depends on credentialed paired imaging and biomarker access; not guaranteed to be a quick public-data project. Contrast synthesis is a later test, not evidence that the amyloid conclusion automatically transfers.

**First action.** Run the matched-patient plasma-only baseline before investing in another synthesis architecture.

**Status:** paper-and-rebuttal-checked; mechanistic-generalization-unproven; experiments-not-run.

Located external sources: [primary source 1](https://openaccess.thecvf.com/content/CVPR2026/papers/Kim_HalluGen_Synthesizing_Realistic_and_Controllable_Hallucinations_for_Evaluating_Image_Restoration_CVPR_2026_paper.pdf).

## H04 — Does uncertainty-guided video fallback prevent actual task failures?

**Modalities:** Endoscopy, ultrasounds, Photo_video, Robotics.

**Located evidence.** Quality-aware polyp memory already improves performance on difficult unseen SUN-SEG cases; CFM already marks unreliable SR pixels; ultrasound-native metrics already track task damage. A good per-frame error score does not establish that an operator-facing fallback prevents missed findings across a sequence.

Sources: [E07: 1146-Paper6356, p. 5, L104](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E09: 1146-Paper6356, p. 4, L75](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E16: 0253-Paper2414, p. 1, L15](https://papers.miccai.org/miccai-2026/0253-Paper2414.html); [E17: 0903-Paper2213, p. 7, L163](https://papers.miccai.org/miccai-2026/0903-Paper2213.html); [E18: 0903-Paper2213, p. 8, L188](https://papers.miccai.org/miccai-2026/0903-Paper2213.html); [E19: 1093-Paper3256, p. 6, L102](https://papers.miccai.org/miccai-2026/1093-Paper3256.html); [E20: 1093-Paper3256, p. 9, L222](https://papers.miccai.org/miccai-2026/1093-Paper3256.html).

**Candidate hypothesis.** A temporally stable policy that switches to raw input or requests review during harmful degradations will reduce event-level misses more efficiently than independent per-frame rejection at the same review budget.

**Rival explanations.** Quality gating alone is enough; conformal calibration adds no utility. Temporal smoothing delays alerts or suppresses short genuine findings. Apparent benefit is a consequence of easier retained frames rather than safer whole-video behavior.

**Decisive experiment.** Freeze a video task and compare no fallback, quality-only gating, existing CFM, uncertainty ranking, and a temporally constrained fallback policy. Hold out complete procedures or patients, then a camera/operator domain if available. Evaluate contiguous naturally degraded segments as well as predeclared synthetic corruptions. Keep the same SR/segmentation backbone, compute allowance and review fraction.

**Primary outcome.** Event-level missed-polyp or missed-instrument-failure rate at a prespecified review-time budget; report longest undetected failure run and delay as secondary endpoints. A reader study is a separate later step.

**Analysis unit and controls.** Bootstrap procedures/patients, preserve within-video dependence, and measure risk on the complete stream as well as accepted frames. Keep frame-level calibration distinct from simultaneous video guarantees, which need their own assumptions and method.

**What would weaken this direction.** No event-level reduction beyond quality-only gating, increased delay on short findings, or gains vanish when rejected-frame workload is counted.

**Prior-art boundary.** Quality-aware video memory and conformal endoscopic failure masks are existing contributions. Candidate contribution: a tested action policy and event-level utility benchmark, not another uncertainty heatmap.

**Feasibility.** Moderate: public video benchmark names are available; event labels, complete video access and external device data require verification.

**First action.** Specify one failure event and measure whether a simple raw-input fallback already solves it.

**Status:** source-and-rebuttal-passages-checked; external-search-incomplete; experiments-not-run.

## H05 — Can a label-free performance monitor detect when its own estimate fails?

**Modalities:** Histology, Photo_video, Microscopy.

**Located evidence.** FedAgree already estimates OOD performance from federated checkpoint agreement and evaluates a held-out hospital. It reports weaker linear fits in the realistic non-IID setting and recommends labelling representative images when the estimate is unreliable.

Sources: [E21: 0379-Paper5130, p. 7, L159](https://papers.miccai.org/miccai-2026/0379-Paper5130.html); [E22: 0379-Paper5130, p. 8, L186](https://papers.miccai.org/miccai-2026/0379-Paper5130.html).

**Candidate hypothesis.** Prevalence changes and shared checkpoint errors can produce confidently wrong label-free performance estimates; a small, targeted audit-label budget can make an explicit monitor-abstention policy more reliable than checkpoint agreement alone.

**Rival explanations.** Simple disagreement or confidence monitoring is sufficient. Errors stem mainly from a fixed federation strategy and disappear under better checkpoint diversity. Audit-label selection overfits a particular hospital's shift.

**Decisive experiment.** Use hospital-separated Camelyon17 under its licence, retain slide/patient grouping, and compare agreement, confidence, existing conformal test-performance estimation and fixed-budget audit-label baselines. Cross hospital/scanner or stain shift with controlled prevalence reweighting; keep constructed prevalence tests distinct from real shifts. Vary federation strategy in a prespecified sensitivity analysis.

**Primary outcome.** Rate of falsely reassuring performance estimates when true patient/slide-level performance falls below a declared threshold, at equal audit-label and compute budgets.

**Analysis unit and controls.** Do not count tiles as independent patients. Reserve final hospital labels for evaluation, preserve checkpoint dependence, and report monitor abstention, estimation error and uncertainty. Low R-squared is a warning signal rather than a proven confidence bound.

**What would weaken this direction.** A simple small random-label audit matches targeted monitoring, or agreement-based estimates remain reliable across the prespecified correlated-error and prevalence stress tests.

**Prior-art boundary.** Label-free OOD estimation and conformal medical-device performance estimation predate this analysis. Candidate contribution: detectable failure conditions and a quantitatively evaluated audit-trigger policy.

**Feasibility.** Moderate: requires checkpoint collections and patient/slide metadata, but a hospital-labelled benchmark is named in the source paper.

**First action.** Test whether all checkpoints can agree while being wrong after a controlled prevalence or acquisition change.

**Status:** source-passages-checked; earlier-direct-prior-art-located; experiments-not-run.

Located external sources: [primary source 1](https://arxiv.org/abs/2207.05796).

## H06 — Do calibration improvements transport across annotators as well as hospitals?

**Modalities:** CT-XRay, MRI, ultrasounds, Histology.

**Located evidence.** The calibration-target paper shows that majority-vote aggregation can change the probabilistic target. MRI confidence calibration and contour uncertainty are often evaluated against a chosen reference label; a new site can change both images and the annotator population.

Sources: [E02: 0659-Paper1236, p. 6, L181](https://papers.miccai.org/miccai-2026/0659-Paper1236.html); [E07: 1146-Paper6356, p. 5, L104](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E09: 1146-Paper6356, p. 4, L75](https://papers.miccai.org/miccai-2026/1146-Paper6356.html); [E23: 0725-Paper4416, p. 9, L264](https://papers.miccai.org/miccai-2026/0725-Paper4416.html).

**Candidate hypothesis.** Some apparent loss or gain in cross-site calibration is explained by reference-standard transport rather than image-model transport; explicitly separating these sources can reverse method rankings or reveal when recalibration is meaningful.

**Rival explanations.** Acquisition differences dominate and annotator changes add little. Differences vanish when calibration targets and label aggregation are aligned. The rater model's assumptions do not fit the clinical task.

**Decisive experiment.** On a small prespecified multi-rater subset, have the same blinded panel label images from each site and have each site's panel label shared cases. Define whether predicted probabilities target a randomly sampled expert, a consensus decision or a clinically adjudicated endpoint. Compare aligned multi-rater calibration, consensus calibration and existing confidence methods under the crossed image-site and rater-panel design.

**Primary outcome.** Change in paired calibration-method ranking and target-aligned calibration error under rater-panel transport at fixed image cases; lesion or volume errors remain separate task endpoints.

**Analysis unit and controls.** Treat cases as the sampling units, with raters and sites as crossed dependence factors. Rater labels are repeated measurements, not extra independent patients. Prespecify aggregation and perform sensitivity to rater heterogeneity instead of assuming independent identical experts.

**What would weaken this direction.** No ranking or error change after target alignment, or a shared reference panel eliminates the entire effect without requiring a new method.

**Prior-art boundary.** Target mismatch under rater disagreement is already established by the inspected paper. Candidate contribution: disentangling image-domain transport from reference-standard transport in one defined medical task.

**Feasibility.** Requires access to multi-rater labels or a new annotation exercise; suitable when an expert collaboration is available. Broader prior-art search is still needed.

**First action.** Write the intended probability target before choosing ECE or collecting additional labels.

**Status:** source-passages-checked; external-search-incomplete; experiments-not-run.

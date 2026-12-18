"""Render a traceable research brief, modality cards and an offline corpus finder."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from src.scientific_discovery import body_lines, read_csv, write_csv


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_claims(root: Path, papers: dict, claims: list[dict]) -> list[dict]:
    output = []
    for claim in claims:
        paper = papers[claim["paper_id"]]
        text = (root / paper["source_path"]).read_text(encoding="utf-8-sig")
        matches = [(num, pg, line) for num, pg, line in body_lines(text) if claim["anchor"] in line]
        if not matches:
            raise ValueError(f"Claim anchor not found before bibliography: {claim['id']}")
        num, page, _ = matches[0]
        output.append({**claim, "source_path": paper["source_path"], "line": num,
                       "page": page, "paper_url": paper["paper_url"],
                       "source_sha256": paper["source_sha256"],
                       "review_status": "AI analyst checked source passage; independent human review pending"})
    return output


def paper_link(paper: dict) -> str:
    return f"[{paper['paper_id']}: {paper['title']}]({paper['paper_url']})"


def claim_link(claim: dict) -> str:
    return f"[{claim['id']}: {claim['paper_id']}, p. {claim['page']}, L{claim['line']}]({claim['paper_url']})"


def review_checks(root: Path) -> list[dict]:
    checks = {
        "1155-Paper5073": ("plasma-only prediction model", "The rebuttal agrees that plasma-only testing is informative and defers it to future work; it frames plasma addition as an ambiguity test rather than proof that synthesis is clinically necessary."),
        "1146-Paper6356": ("We did not include a direct Scale significance test", "The rebuttal narrows the claim to observed set-efficiency/compute behavior, acknowledges modest EchoNet differences and makes no arbitrary-domain-shift guarantee."),
        "1093-Paper3256": ("Clinical validation", "The rebuttal describes masks as safety overlays for raw-image inspection and identifies clinical validation as future work."),
    }
    output = []
    for index in sorted((root / "Published_reviews").glob("*/reviews.csv")):
        for number, row in enumerate(read_csv(index), 2):
            pid = Path(row["paper_url"]).stem
            if pid not in checks:
                continue
            anchor, interpretation = checks[pid]
            if anchor not in row["author_feedback"]:
                raise ValueError(f"Rebuttal anchor not found: {pid}")
            output.append({"paper_id": pid, "source_path": index.relative_to(root).as_posix(),
                           "csv_record_number": number, "field": "author_feedback", "anchor": anchor,
                           "interpretation": interpretation, "status": "AI source check; not an independent adjudication"})
    if len(output) != len(checks):
        raise ValueError("Missing checked rebuttal")
    return output


def render_html(out: Path, papers: list[dict], claims: list[dict], questions: list[dict], skill_count: int) -> None:
    payload = []
    by_paper = {}
    for claim in claims:
        by_paper.setdefault(claim["paper_id"], []).append(claim)
    for paper in papers:
        payload.append({
            "id": paper["paper_id"], "title": paper["title"], "url": paper["paper_url"],
            "mod": paper["modalities"], "anatomy": paper["anatomy"], "task": paper["task"],
            "abstract": paper["abstract"], "features": [k for k, v in paper["abstract_features"].items() if v],
            "datasets": paper["datasets"], "metrics": paper["metrics"], "source": paper["source_path"],
            "repository_status": paper["repository_status_2026_10_01"],
            "claims": [{k: c[k] for k in ["id", "claim", "page", "line", "kind", "check"]} for c in by_paper.get(paper["paper_id"], [])],
        })
    data = json.dumps({"papers": payload, "questions": questions}, ensure_ascii=False).replace("<", "\\u003c")
    page = r'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MICCAI Research Finder</title><link rel="icon" href="data:,">
<style>
:root{color-scheme:light;--ink:#18343f;--muted:#536b73;--line:#d5e0e0;--accent:#126e76}
*{box-sizing:border-box}body{margin:0;background:#f3f6f4;color:var(--ink);font:16px/1.55 system-ui,sans-serif}
header{background:#183b45;color:white;padding:34px max(28px,calc((100vw - 1300px)/2));}header p{max-width:880px;color:#d2e2e2;margin:8px 0}h1{font-size:34px;margin:0}h2{font-size:22px}h3{font-size:18px;margin:0 0 8px}
main{max-width:1360px;margin:auto;padding:28px}.stats{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0}.stat{background:white;border:1px solid var(--line);padding:14px 20px;border-radius:10px}.stat strong{font-size:26px;display:block}
.tools{position:sticky;top:0;background:#f3f6f4;z-index:2;padding:12px 0;display:grid;grid-template-columns:2fr 1fr 1fr;gap:12px}label{font-size:13px;font-weight:650;display:block}input,select{width:100%;padding:12px;border:1px solid #acc0c2;border-radius:6px;background:white;color:var(--ink);font:inherit}
.layout{display:grid;grid-template-columns:minmax(0,2fr) minmax(280px,1fr);gap:24px}article,.note{background:white;border:1px solid var(--line);border-radius:10px;padding:19px;margin:0 0 12px}.paper{width:100%;text-align:left;background:none;border:0;padding:0;font:inherit;color:var(--ink);cursor:pointer;font-weight:650}.paper:hover{text-decoration:underline}.meta{color:var(--muted);font-size:13px;margin:8px 0}.tag{display:inline-block;padding:2px 8px;border-radius:4px;background:#e5f0ed;margin:3px 4px 3px 0;font-size:12px}.checked{background:#ecdfb8}.quiet{font-size:13px;color:var(--muted)}a{color:var(--accent)}button.nav{padding:10px 18px;background:var(--accent);color:white;border:0;border-radius:5px;cursor:pointer}button:disabled{opacity:.4}#pager{display:flex;gap:12px;align-items:center;padding:14px 0}
dialog{border:1px solid var(--line);border-radius:12px;max-width:920px;width:94vw;max-height:90vh;padding:28px;color:var(--ink)}dialog::backdrop{background:#102d39a8}.close{float:right;cursor:pointer;padding:8px 15px}img{max-width:100%;height:auto}.note h3{color:var(--accent)}details summary{cursor:pointer;font-weight:650}details p{font-size:14px}footer{padding:30px 0;color:var(--muted);font-size:13px}@media(max-width:850px){.layout{grid-template-columns:1fr}.tools{position:static;grid-template-columns:1fr}aside{order:-1}header{padding:25px}h1{font-size:28px}}
</style>
<header><div class="quiet" style="color:#add4d4">CORPUS EXPLORATION · 24 OCTOBER 2026</div><h1>MICCAI Research Finder</h1><p>Explore 1,161 papers by their original modality tags. Open a paper for its abstract, source link, retrieval terms and any checked evidence. Research questions are proposals with explicit tests and counterarguments.</p></header>
<main><div class="stats"><div class="stat"><strong>1,161</strong>unique full texts</div><div class="stat"><strong>18</strong>overlapping modality tags</div><div class="stat"><strong>177</strong>skills catalogued</div><div class="stat"><strong>6</strong>testable research proposals</div></div>
<p class="quiet">Vocabulary matches help find papers; they do not establish an experiment or a research gap. Source tags mix physical modalities and broad categories. No novelty or paper-quality score is assigned.</p>
<div class="tools"><label>Search title, abstract, anatomy or task<input id="q" placeholder="e.g. missing modalities, scar, calibration"></label><label>Original modality<select id="mod"><option value="">All modalities</option></select></label><label>Title / abstract signal<select id="feature"><option value="">All signals</option></select></label></div>
<div class="layout"><section><p id="count" aria-live="polite"></p><div id="results"></div><div id="pager"><button class="nav" id="prev">Previous</button><span id="pages"></span><button class="nav" id="next">Next</button></div></section>
<aside><div class="note"><h3>Start with the evidence brief</h3><p><a href="research_brief.md">Research brief and suggested starting project</a><br><a href="RESEARCH_QUESTIONS.md">Six full experiment proposals</a><br><a href="MODALITY_CARDS.md">Questions for all 18 modality tags</a><br><a href="SKILLS_AUDIT.md">K-Dense capability audit</a></p></div><div id="ideas"></div><details class="note"><summary>See the modality map</summary><img src="modality_signal_map.png" alt="Counts of title and abstract vocabulary matches by modality"></details></aside></div>
<footer>Offline artifact. Paper and repository links open only when selected. Source excerpts were checked by one AI analyst; broader scientific validation and human review remain necessary. Repository availability reflects the existing 1 October audit, not a fresh release check.</footer></main>
<dialog id="dialog"><button class="close" id="close">Close</button><div id="detail"></div></dialog>
<script id="payload" type="application/json">__DATA__</script>
<script>
const data=JSON.parse(document.getElementById('payload').textContent),$=id=>document.getElementById(id);let current=0,filtered=[];const size=40;
const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text)n.textContent=text;if(cls)n.className=cls;return n};
for(const name of [...new Set(data.papers.flatMap(p=>p.mod))].sort()){const o=el('option',name);o.value=name;$('mod').append(o)}
for(const name of [...new Set(data.papers.flatMap(p=>p.features))].sort()){const o=el('option',name.replaceAll('_',' '));o.value=name;$('feature').append(o)}
for(const h of data.questions){const box=el('details',null,'note');box.append(el('summary',h.id+' · '+h.title),el('p',h.hypothesis),el('p','First test: '+h.first_action),el('p','Prior art: '+h.novelty,'quiet'));$('ideas').append(box)}
function openPaper(p){const box=$('detail');box.replaceChildren(el('h2',p.title),el('p',p.id+' · '+p.mod.join(' / '),'meta'),el('p',p.abstract));const a=el('a','Open official paper and reviews');a.href=p.url;a.target='_blank';a.rel='noopener';box.append(a,el('p','Source: '+p.source,'quiet'),el('p','Anatomy: '+p.anatomy+' · Task: '+p.task,'meta'),el('p','Dataset mentions: '+(p.datasets.join(', ')||'No dictionary matches')+' · Metric mentions: '+(p.metrics.join(', ')||'No dictionary matches'),'quiet'),el('p','Repository-page status on 1 October: '+p.repository_status,'quiet'));
if(p.claims.length){box.append(el('h3','Source passages checked'));for(const c of p.claims){const n=el('article');n.append(el('p',c.id+' · p. '+c.page+', line '+c.line+' · '+c.kind,'meta'),el('p',c.claim),el('p',c.check,'quiet'));box.append(n)}}else box.append(el('p','This paper is searchable from automated extraction; no contextual finding for it was checked in this report.','quiet'));$('dialog').showModal()}
function render(){const q=$('q').value.toLowerCase().trim(),m=$('mod').value,f=$('feature').value;filtered=data.papers.filter(p=>(!m||p.mod.includes(m))&&(!f||p.features.includes(f))&&(!q||(p.title+' '+p.abstract+' '+p.anatomy+' '+p.task+' '+p.id).toLowerCase().includes(q)));const pages=Math.max(1,Math.ceil(filtered.length/size));current=Math.min(current,pages-1);$('count').textContent=filtered.length+' unique papers match · '+(m||'all original modality tags');$('results').replaceChildren();for(const p of filtered.slice(current*size,(current+1)*size)){const box=el('article'),b=el('button',p.title,'paper');b.onclick=()=>openPaper(p);box.append(b,el('p',p.id+' · '+p.anatomy,'meta'));for(const mod of p.mod)box.append(el('span',mod,'tag'));if(p.claims.length)box.append(el('span','checked source passages','tag checked'));box.append(el('p',p.abstract.slice(0,260)+(p.abstract.length>260?'…':''),'quiet'));$('results').append(box)}$('pages').textContent='Page '+(current+1)+' / '+pages;$('prev').disabled=current===0;$('next').disabled=current===pages-1}
for(const id of ['q','mod','feature'])$(id).addEventListener('input',()=>{current=0;render()});$('prev').onclick=()=>{current--;render()};$('next').onclick=()=>{current++;render()};$('close').onclick=()=>$('dialog').close();render();
</script></html>'''
    page = page.replace("1,161", f"{len(papers):,}")
    page = page.replace("<strong>18</strong>", f"<strong>{len({m for p in papers for m in p['modalities']})}</strong>")
    page = page.replace("<strong>177</strong>", f"<strong>{skill_count}</strong>")
    page = page.replace("<strong>6</strong>", f"<strong>{len(questions)}</strong>")
    page = page.replace("filtered.length+' unique papers match · '", "filtered.length+(filtered.length===1?' unique paper matches · ':' unique papers match · ')")
    (out / "index.html").write_text(page.replace("__DATA__", data), encoding="utf-8")


def generate(root: Path) -> None:
    out = root / "reports/scientific_skill_discovery"
    paper_rows = load_json(out / "corpus_map.json")
    papers = {p["paper_id"]: p for p in paper_rows}
    claims = validate_claims(root, papers, load_json(out / "inputs/checked_claims.json"))
    by_claim = {c["id"]: c for c in claims}
    questions = load_json(out / "inputs/research_questions.json")
    cards = load_json(out / "inputs/modality_questions.json")
    for question in questions:
        for evidence in question["evidence"]:
            if evidence not in by_claim:
                raise ValueError("Unknown evidence identifier")
    for card in cards:
        for pid in card["anchor_papers"]:
            if pid not in papers:
                raise ValueError(f"Unknown anchor paper: {pid}")
    reviews = review_checks(root)
    write_csv(out / "checked_evidence.csv", claims)
    write_csv(out / "checked_rebuttals.csv", reviews)
    (out / "checked_evidence.json").write_text(json.dumps(claims, indent=2, ensure_ascii=False), encoding="utf-8")
    summaries = {r["modality"]: r for r in read_csv(out / "modality_signals.csv")}
    manifest = load_json(out / "run_manifest.json")
    skills = read_csv(out / "skill_catalog.csv")

    qdoc = ["# Six candidate research projects", "", "Prepared 24 October 2026. These are AI-assisted proposals, not validated hypotheses or certified novelty. Source checks are by one AI analyst. No imaging model was trained or reproduced.", ""]
    for q in questions:
        qdoc += [f"## {q['id']} — {q['title']}", "", f"**Modalities:** {', '.join(q['modalities'])}.", "", f"**Located evidence.** {q['observation']}", "", "Sources: " + "; ".join(claim_link(by_claim[k]) for k in q["evidence"]) + ".", "", f"**Candidate hypothesis.** {q['hypothesis']}", "", "**Rival explanations.** " + " ".join(q["rivals"]), "", f"**Decisive experiment.** {q['design']}", "", f"**Primary outcome.** {q['primary_endpoint']}", "", f"**Analysis unit and controls.** {q['analysis']}", "", f"**What would weaken this direction.** {q['falsifier']}", "", f"**Prior-art boundary.** {q['novelty']}", "", f"**Feasibility.** {q['feasibility']}", "", f"**First action.** {q['first_action']}", "", f"**Status:** {q['evidence_status']}.", ""]
        if q["external_sources"]:
            qdoc += ["Located external sources: " + "; ".join(f"[primary source {i+1}]({url})" for i, url in enumerate(q["external_sources"])) + ".", ""]
    (out / "RESEARCH_QUESTIONS.md").write_text("\n".join(qdoc), encoding="utf-8")

    mdoc = ["# Modality-first research cards", "", "Original modality memberships are reconstructed from the deduplication map. Papers can appear in several cards. The 18 tags include physical modalities and broad categories; they are not a clean acquisition taxonomy. Adjacent-field anchors are labelled in the status text. Questions are proposals, and most cards are abstract-level orientation rather than full evidence appraisal.", ""]
    for card in cards:
        modality = card["modality"]
        r = summaries[modality]
        mdoc += [f"## {modality} — {r['papers']} original-tag papers", "", f"**Question.** {card['question']}", "", f"**Experiment.** {card['test']}", "", "**Anchor reading.** " + "; ".join(paper_link(papers[pid]) for pid in card["anchor_papers"]) + ".", "", f"**Evidence status.** {card['status']}", ""]
    (out / "MODALITY_CARDS.md").write_text("\n".join(mdoc), encoding="utf-8")

    counts = Counter(r["disposition"] for r in skills)
    audit = ["# Scientific Agent Skills applicability audit", "", "Pinned repository: [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/593377bb048752abb0152deab9fbb1083a6087df), commit `593377bb048752abb0152deab9fbb1083a6087df`.", "", f"The inventory covers all **{len(skills)} immediate skill entry files** and the pinned tree's script/reference/asset paths. The catalog extracts descriptions, versions, section headings and resource paths. Five reasoning guides were read in depth and applied. This is not a line-by-line review of every helper implementation or a security certification.", "", "| Disposition | Skills | What happened |", "|---|---:|---|", f"| Applied reasoning guidance | {counts['applied_guidance']} | Literature review, critical thinking, brainstorming, hypothesis generation, experimental design |", f"| Optional corpus or communication support | {counts['corpus_or_communication']} | Catalogued; no claim that their bundled CLIs ran |", f"| Requires imaging, model or other research data | {counts['requires_imaging_or_model_data']} | Mapped to possible follow-up; Markdown alone is insufficient |", f"| Other scientific domains or external systems | {counts['other_domain_or_external_system']} | Catalogued; not applied to this paper corpus |", "", "## Applied workflow and actual outputs", "", "| Guide | Procedure used | Concrete output |", "|---|---|---|", "| literature-review | Fix corpus boundary, deduplicate identities, retain traceable source locations, check neighboring literature | Corpus manifest, original modality map, checked evidence and search boundary |", "| scientific-critical-thinking | Separate claims, measurements, assumptions and applicability; check rebuttals before criticizing | ECE versus task-risk distinctions, calibration-reuse audit, source limitations |", "| scientific-brainstorming | Generate alternatives and explicit counterarguments, avoid automatic hypothesis scores | Six candidate projects with rivals and feasibility conditions |", "| hypothesis-generation | Freeze observations; state predictions, disconfirmation and novelty boundaries | Evidence-linked candidate hypotheses and falsifiers |", "| experimental-design | Define independent units, matched comparators, blocking and holdout roles | Patient/site/video-aware experiment plans |", "", "No bundled K-Dense executable was run and no global skill installation was made. Local analysis code performs the text extraction, NMF/TF-IDF retrieval, deterministic tables and plots. The full-text corpus was not uploaded to a third-party research or embedding service. No repository implementation was analysed.", "", "## Why the other features were not all run", "", "Database clients need a defined question and sometimes authorised access. DICOM, histology, microscopy and imaging workflows need raw images and acquisition metadata. Omics, molecular simulation and laboratory automation need corresponding measurements or experiments. A report cannot convert a paper description into those inputs. Writing, grant, presentation and diagram tools are downstream options once a project is selected. A zero count in this conference corpus does not justify a novelty claim.", "", "## Every skill", "", "See [skill_catalog.csv](skill_catalog.csv) for full descriptions, versions, hashes, all documented sections and script paths. The following compact inventory retains the disposition of every skill.", "", "| Skill | Disposition | Version | Script / reference / asset files |", "|---|---|---|---|"]
    for r in skills:
        audit.append(f"| [{r['skill']}]({r['source_url']}) | {r['disposition']} | {r['version']} | {r['script_files']} / {r['reference_files']} / {r['asset_files']} |")
    audit += ["", "## Attribution", "", "Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026). *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents.* [arXiv:2609.00065](https://doi.org/10.48550/arXiv.2609.00065). Authors and current record checked 24 October 2026. The paper's September version describes 163 skills; the pinned repository audited here has 177. Skill guidance is MIT-licensed. The attribution acknowledges procedural influence, not validation of this analysis."]
    (out / "SKILLS_AUDIT.md").write_text("\n".join(audit), encoding="utf-8")

    table = ["| Original modality tag | Papers |", "|---|---:|"]
    for mod, r in sorted(summaries.items(), key=lambda item: -int(item[1]["papers"])):
        if mod != "ALL_UNIQUE":
            table.append(f"| {mod} | {r['papers']} |")
    brief = ["# MICCAI 2026: evidence-backed research directions", "", "Prepared 24 October 2026. **The most actionable initial project is an audit of whether medical uncertainty guarantees survive model selection, patient/video dependence and deployment changes.** A deeper biological project asks when synthetic images add information beyond a simpler direct predictor or an additional biomarker.", "", "These recommendations are qualitative judgments about testability and available protocol detail, not automatic scientific rankings. Public-data access, complete releases, compute and novelty remain to be verified. The main-conference papers already contain many of the broad ideas; the opportunities below are narrower tests that could change their interpretation.", "", "## What was actually done", "", f"Scanned all **{manifest['papers']:,} unique indexed Markdown full texts**, approximately **{manifest['body_words']:,} body words** after bibliography exclusion. Recovered **{manifest['modality_memberships']:,} original modality memberships across {manifest['modalities']} tags**. All texts have page markers. Built a 23-feature vocabulary retrieval map, 14 exploratory NMF themes and 2,092 lexical reading links between papers with disjoint original tags. These links do not establish different physical modalities or shared mechanisms.", "", f"An AI analyst checked **{len(claims)} source-linked claims from {len(set(c['paper_id'] for c in claims))} selected papers**, and the relevant rebuttals for three papers. Other modality cards are explicitly marked as abstract-level or title/abstract orientation. This is not an assertion that an analyst semantically appraised all 1,161 papers. No raw imaging experiment or author-code reproduction was run. The review is exploratory and single-analyst, with no independent human screening.", "", "Catalogued all 177 K-Dense skills and applied five relevant reasoning workflows; [the complete applicability audit](SKILLS_AUDIT.md) explains what was used and what needs different inputs. The [K-Dense methods paper](https://doi.org/10.48550/arXiv.2609.00065) is credited for that workflow.", "", "## Five useful answers from the synthesis", "", "### 1. The uncertainty quantity matters more than the word trustworthy", "", "MMA-LTS reports confidence calibration with foreground-voxel ECE; CLS controls a new exchangeable case's voxel-FNR event; WaCT-US calibrates a contour-set score; ConVOLT calibrates volume intervals; endoscopic CFM marks reconstruction failures. An improvement in one does not automatically answer the others. Even local contour-scale visualization is not an independently guaranteed radius at every landmark. This prevents false comparisons and gives a clear experimental target before a new module is built.", "", "Sources: " + "; ".join(claim_link(by_claim[k]) for k in ["E02", "E04", "E09", "E20", "E24"]) + ".", "", "### 2. There is a concrete protocol question to test before adding a model", "", "WaCT-US states that checkpoint selection and conformal calibration use the same validation set. Its patient/video-separated splitting is already a strength, and its reported coverage is not disproved by this observation. However, ordinary split-conformal exchangeability cannot simply be presumed after label-dependent selection; a selection-aware argument or empirical audit is needed. A matched-budget comparison with separate selection/calibration roles, grouped by independent patient, is a focused project. [Conformalized early stopping already exists](https://arxiv.org/abs/2301.11556), so the contribution must concern the medical structured-output setting and its actual implementation.", "", "Sources: " + "; ".join(claim_link(by_claim[k]) for k in ["E07", "E08"]) + ".", "", "### 3. Sometimes the missing component is biological information", "", "The controlled ADNI study tests MRI-to-amyloid PET ambiguity with two synthesis architectures and subject-level splitting. It reports balanced accuracy of 64.5% for MRI-only versus 85.3% for MRI plus plasma on the same 199-pair plasma test subset. This comparison does not establish MRI's incremental value over plasma alone, nor does it prove that a synthetic spatial image is needed for global amyloid classification. The rebuttal explicitly defers a plasma-only baseline and acknowledges this distinction. A matched-patient MRI-only/plasma-only/fusion comparison, followed by a regional-information test, could alter the practical conclusion.", "", "Sources: " + "; ".join(claim_link(by_claim[k]) for k in ["E10", "E11", "E12"]) + "; [checked rebuttal provenance](checked_rebuttals.csv). The finding concerns the studied ADNI task, not every MRI synthesis problem.", "", "### 4. External testing exists; the remaining question is what it validates", "", "It would be wrong to declare that this literature lacks external evaluation. The contrast-free DCE study includes 27 external patients; SAFE-Diff reserves 242 I-SPY2 patients for cross-institution evaluation; FedAgree holds out a Camelyon17 hospital; and the harmonization study includes traveling subjects and a pathological cohort. The narrower opportunity is to connect external testing to a declared task-risk endpoint, an appropriate independent unit and a response policy. The harmonization traveling cohort has nine people despite 97 scans: more scans do not create more independent participants.", "", "Sources: " + "; ".join(claim_link(by_claim[k]) for k in ["E13", "E14", "E15", "E21"]) + ".", "", "### 5. More experts or more synthetic detail is not automatically more useful evidence", "", "CURA reports that fixed multi-expert panels can worsen accuracy and calibration while consuming more tokens in its measured QA setting. The calibration-target study shows that changing the label aggregation can itself change what probability is being evaluated. These observations suggest two useful controls for new work: compare against the strongest single source of information at equal cost, and write down the probability target before comparing calibration metrics. They are task-specific findings rather than universal claims about agents or expert panels.", "", "Sources: " + "; ".join(claim_link(by_claim[k]) for k in ["E23", "E25"]) + ".", "", "## Start by modality", "", "![Modality coverage](modality_coverage.png)", "", *table, "", "Counts overlap and sum to 1,566 memberships, not 1,566 independent papers. The retained MRI directory contains 186 texts, while 302 unique papers carry an original MRI tag. Using only folders would have understated its coverage. Equivalent reconstruction is used for every modality.", "", "The source taxonomy also mixes acquisition and algorithm vocabulary. The Spectroscopy tag includes a fundus paper about Fourier spectral processing, while other tagged papers use hyperspectral acquisitions; Sensors and Others are similarly mixed. A four-paper tag is therefore not evidence of an empty scientific field. Two MPI reconstruction papers even appear as disjoint-tag lexical neighbors. Add a reviewed acquisition/task taxonomy before drawing field-level scarcity conclusions.", "", "[See a concrete question and anchor reading for every modality](MODALITY_CARDS.md).", "", "![Vocabulary signals](modality_signal_map.png)", "", "The map reports selected title/abstract regex matches only. 'Calibration' can mean scanner/system-matrix or feature calibration rather than probabilistic reliability; diffusion can mean acquisition physics rather than a generative method; many valid synonyms are absent from the dictionary. Related-work mentions remain possible in full-body matches. A match is a reading lead, and no match is not evidence that a study or field lacks the method. In particular, no conformal match in the Histology-tagged corpus cannot establish novelty: [medical performance estimation with histopathology was published earlier](https://arxiv.org/abs/2207.05796).", "", "## Six projects with decisive tests", "", "| Project | What would make it worth doing | First test |", "|---|---|---|"]
    for q in questions:
        brief.append(f"| [{q['id']}: {q['title']}](RESEARCH_QUESTIONS.md#{q['id'].lower()}--{re.sub(r'[^a-z0-9 -]', '', q['title'].lower()).replace(' ', '-')}) | {q['hypothesis']} | {q['first_action']} |")
    brief += ["", "For a first prototype, H01 has the clearest documented protocol and named public benchmarks. H02 is compelling if real scanner/sequence metadata are accessible. H03 is the most direct test of whether an additional biological measurement is more useful than another synthesis architecture, but depends on controlled data access. H04–H06 need a defined event, audit-label budget or multi-rater reference before implementation. These are human-review starting points, not a selection of a winning hypothesis.", "", "Each [full proposal](RESEARCH_QUESTIONS.md) includes located evidence, rival explanations, a primary endpoint, independent sampling unit, a falsifier, feasibility constraints and prior-art limitations. No sample-size or power result is invented: choose it after a pilot supplies plausible variance, prevalence and clustering assumptions.", "", "## Cross-modality connections worth reading", "", "- **Scar:** [CalcSeg](https://papers.miccai.org/miccai-2026/0140-Paper5989.html) segments LGE-CMR scar, while [Echo-SCAR](https://papers.miccai.org/miccai-2026/0333-Paper4373.html) predicts segment-level scar from echo paired with CMR within one year. This motivates a reference-timing and information-content study, not a pooled comparison of their metrics.", "- **Input quality to action:** ultrasound-native quality metrics, quality-aware polyp memory and endoscopic conformal failure masks suggest a pipeline from degraded-input measurement to a controlled fallback. Those components already exist; what needs testing is full-sequence task benefit at equal review burden.", "- **Probability target to segmentation:** rater-aware calibration can challenge how confidence methods are assessed when labels move from individual experts to consensus or between hospitals. A common ECE name does not make the targets equivalent.", "", "The [2,092 machine-suggested reading links](cross_modality_reading_links.csv) are based on TF-IDF similarity over titles and abstracts, excluding pairs sharing original tags. The [14 lexical topics](lexical_topics.json) are exploratory NMF components. Neither output asserts a causal mechanism, scientific novelty or cross-study metric comparability.", "", "## Prior-art and evidence boundary", "", "A supplementary primary-source search deliberately challenged the proposals. It located existing conformalized early stopping, cross-hospital missingness calibration, conformal performance monitoring, hallucination benchmarks and a relevant MICCAI workshop project. These findings narrowed the proposals. The [query log and limits](inputs/search_boundary.json) preserve that boundary; this was not an exhaustive multi-database review. In particular, main-conference text coverage does not cover all workshops or the wider literature.", "", "Counts of automatically mined reviewer themes are not treated as confirmed final-paper defects or used to rank hypotheses. Selected rebuttals and the final text were checked directly. Source paper code URLs and repository-access labels remain from the existing 1 October audit; they are not fresh claims that code, data or weights are currently complete.", "", "## Files and reproduction", "", "- [Offline searchable finder](index.html): filter all papers by original modality, vocabulary, anatomy, task or free text; open checked passages and official source links.", "- [Complete K-Dense skill catalog](skill_catalog.csv) and [applicability audit](SKILLS_AUDIT.md).", "- [Paper signals](paper_signals.csv), [modality signals](modality_signals.csv), [retrieval evidence](retrieval_evidence.csv), [checked evidence](checked_evidence.csv) and [rebuttal checks](checked_rebuttals.csv).", "- [Six experimental plans](RESEARCH_QUESTIONS.md), [18 modality cards](MODALITY_CARDS.md), [scope](inputs/scope.json), [vocabulary](inputs/vocabulary.json), [runtime versions](analysis_environment.json) and [run manifest](run_manifest.json).", "", "Run `make discovery-fetch` once for pinned skill descriptions, then `make discovery-report` for the complete derived output. Use `make discovery-ingest` for the standard-library corpus extraction alone. `make test` includes provenance and denominator checks. Exact Python commands and local-cache instructions are in [README.md](README.md)."]
    (out / "research_brief.md").write_text("\n".join(brief), encoding="utf-8")
    render_html(out, paper_rows, claims, questions, len(skills))
    print(json.dumps({"checked_claims": len(claims), "checked_papers": len(set(c['paper_id'] for c in claims)), "rebuttals": len(reviews), "research_proposals": len(questions), "modality_cards": len(cards)}))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    generate(args.root)


if __name__ == "__main__":
    main()

"""Reproducible modality-first retrieval map of the local MICCAI full texts.

Regex matches describe vocabulary presence, never adjudicated study practices.
References are removed, and every retained match has a page and line locator.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit


FEATURES = {
    "foundation_model": r"\bfoundation models?\b|\bSAM[23]?\b|\bMedSAM\b|\blarge (?:vision|language|multimodal) models?\b",
    "diffusion_generative": r"\bdiffusion (?:models?|process|prior|framework|based)\b|\bdenoising diffusion\b|\bscore.based generati",
    "self_supervised": r"\bself[ -]supervis|\bcontrastive (?:learning|pretraining|pre-training)\b|\bmasked (?:autoencod|image model)",
    "label_efficiency": r"\bfew[ -]shot\b|\bsemi[ -]supervis|\bweakly[ -]supervis|\bactive learning\b|\blabel efficien",
    "domain_shift": r"\bdomain (?:shift|generaliz|adapt)|\bout.of.distribution\b|\bcross[ -](?:site|domain|scanner|center|centre)\b",
    "external_evaluation": r"\bexternal (?:validat|test|evaluat|cohort|dataset)|\bindependent (?:test|external|validation|cohort)|\bleave.one.(?:site|center|centre|scanner).out\b|\bheld.out (?:site|center|centre|hospital|scanner)\b",
    "uncertainty_calibration": r"\buncertaint|\bcalibrat|\bselective (?:prediction|classification)\b|\babstention\b|\brisk.coverage\b",
    "conformal": r"\bconformal (?:prediction|risk|inference|calibrat\w*|set|coverage|quantile|validity|guarantee|volumetry|lesion|3D)\b",
    "missing_modalities": r"\bmissingness\b|\bmissing (?:modalit|sequence|contrast)|\bincomplete (?:modalit|multi.modal)|\bmodality (?:dropout|missing)|\babsent modalit",
    "acquisition_shift": r"\bacquisition (?:protocol|variab|shift|parameter)|\bscanner (?:shift|variab|vendor)|\bprotocol (?:shift|variab)|\bfield strength\b|\breconstruction kernel",
    "quality_artifacts": r"\bimage quality\b|\bmotion artifacts?\b|\bimage degrad|\blow.quality\b|\bartifact.corrupt",
    "shortcut_confounding": r"\bshortcut|\bspurious (?:correlat|feature)|\bconfound|\bdata leakage\b",
    "fairness_subgroups": r"\bfairness\b|\bdemographic\b|\bsubgroup (?:analysis|performance|evaluat)|\bsex.specific\b|\brace.specific\b",
    "longitudinal": r"\blongitudinal\b|\btreatment response\b|\bdisease progression\b|\bfollow.up\b",
    "physics_informed": r"\bphysics[ -](?:informed|guided|based)|\bdata consistency\b|\bphysical (?:constraint|model|prior)",
    "topology_anatomy": r"\btopolog|\banatomical (?:constraint|consistency|plausib|prior)|\banatomy.preserv",
    "efficiency": r"\bcomputational (?:cost|efficien)|\binference (?:time|speed|latency)|\breal.time\b|\bparameter.efficient\b",
    "interpretability": r"\binterpretabil|\bexplainabil|\bsaliency\b|\battention maps?\b",
    "federated": r"\bfederated\b|\bdecentralized learning\b",
    "synthetic_data": r"\bsynthetic (?:data|image|train|sample)|\bdata (?:synthesis|generation)\b",
    "hallucination": r"\bhallucinat|\bfabricat(?:ed|ion) (?:lesion|anatom)",
    "test_time_adaptation": r"\btest.time (?:adapt|train)",
    "temporal_consistency": r"\btemporal consisten|\btemporal coheren|\binter.frame\b",
}
DATASETS = {
    "BraTS": r"\bBraTS\b", "fastMRI": r"\bfastMRI\b", "IXI": r"\bIXI\b",
    "ADNI": r"\bADNI\b", "UK_Biobank": r"\bUK Biobank\b", "TCGA": r"\bTCGA\b",
    "CAMELYON": r"\bCAMELYON\w*\b", "PANDA": r"\bPANDA\b", "BUSI": r"\bBUSI\b",
    "BUS_BRA": r"\bBUS.BRA\b", "CheXpert": r"\bCheXpert\b", "MIMIC_CXR": r"\bMIMIC.CXR\b",
    "LIDC_IDRI": r"\bLIDC.IDRI\b", "LUNA16": r"\bLUNA16\b", "DeepLesion": r"\bDeepLesion\b",
    "AMOS": r"\bAMOS\b", "BTCV": r"\bBTCV\b", "AbdomenAtlas": r"\bAbdomenAtlas\b",
    "Kvasir": r"\bKvasir\w*\b", "Cholec80": r"\bCholec80\b", "ACDC": r"\bACDC\b",
    "ABIDE": r"\bABIDE\b", "HCP": r"\bHCP\b",
    "ISIC": r"\bISIC\b", "REFUGE": r"\bREFUGE\b", "OCT2017": r"\bOCT2017\b",
    "CAMUS": r"\bCAMUS\b", "EchoNet_Dynamic": r"\bEchoNet.Dynamic\b", "SUN_SEG": r"\bSUN.SEG\b",
    "ISPY": r"\bI.SPY[12]?\b", "BMMR2": r"\bBMMR2\b", "FeTS": r"\bFeTS\b",
}
METRICS = {
    "Dice": r"\bDice\b|\bDSC\b", "AUROC": r"\bAUROC\b|\bROC.AUC\b",
    "AUPRC": r"\bAUPRC\b|\bPR.AUC\b", "HD95": r"\bHD95\b|\bHausdorff\b",
    "PSNR": r"\bPSNR\b", "SSIM": r"\bSSIM\b", "ECE": r"\bECE\b|\bexpected calibration error\b",
    "Brier": r"\bBrier\b", "sensitivity": r"\bsensitivity\b", "specificity": r"\bspecificity\b",
    "accuracy": r"\baccuracy\b", "F1": r"\bF1\b|\bF.1 score\b",
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict], fields: list[str] | None = None) -> None:
    if not rows and fields is None:
        raise ValueError(f"No schema for empty table: {path.name}")
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def body_lines(text: str) -> list[tuple[int, int | None, str]]:
    """Preserve original line numbers, exclude terminal bibliography and supplements."""
    page = None
    output = []
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.search(r"<!--\s*page\s+(\d+)\s*-->", line, re.I)
        if marker:
            page = int(marker.group(1))
        if re.match(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?(?:\d+\.?\s+)?References(?:\*\*)?\s*$", line, re.I):
            break
        output.append((number, page, line))
    return output


def evidence_matches(lines: list[tuple], patterns: dict[str, str]) -> dict[str, list[dict]]:
    result = {}
    for label, pattern in patterns.items():
        regex = re.compile(pattern, re.I)
        hits = []
        for number, page, line in lines:
            match = regex.search(line)
            if match:
                start, end = max(0, match.start() - 95), min(len(line), match.end() + 150)
                hits.append({"line": number, "page": page, "match": match.group(),
                             "context": line[start:end]})
        result[label] = hits
    return result


def load_papers(root: Path) -> list[dict]:
    source = root / "Published_papers"
    memberships = defaultdict(set)
    for row in read_csv(source / "deduplication_map.csv"):
        memberships[row["paper_url"]].add(row["source_modality"])
    inventory = root / "reports/repository_availability/paper_repository_inventory.csv"  # optional local input
    availability = {r["paper_url"]: r for r in read_csv(inventory)} if inventory.exists() else {}
    reviews = {}
    for index in sorted((root / "Published_reviews").glob("*/reviews.csv")):
        for row in read_csv(index):
            if row["paper_url"] in reviews:
                raise ValueError("Duplicate review identity")
            reviews[row["paper_url"]] = row
    rows, seen = [], set()
    for index in sorted(source.glob("*/papers_links.csv")):
        for row in read_csv(index):
            url = row["paper_url"].strip()
            if not url or url in seen:
                raise ValueError("Missing or duplicate paper identity")
            seen.add(url)
            if not memberships[url]:
                raise ValueError("Missing original modality provenance")
            paper_id = Path(urlsplit(url).path).stem
            text_path = index.parent / paper_id / "paper.md"
            if not text_path.exists():
                raise ValueError(f"Missing full text: {paper_id}")
            content = text_path.read_text(encoding="utf-8-sig")
            lines = body_lines(content)
            feature_hits = evidence_matches(lines, FEATURES)
            abstract = row.get("title", "") + "\n" + row.get("abstract", "")
            abstract_hits = {k: bool(re.search(p, abstract, re.I)) for k, p in FEATURES.items()}
            review = reviews.get(url, {})
            weaknesses = "\n".join(review.get(f"reviewer_{i}_weaknesses", "") for i in (1, 2, 3))
            review_hits = evidence_matches([(1, None, weaknesses)], FEATURES)
            rows.append({
                "paper_id": paper_id, "paper_url": url, "title": row["title"],
                "modalities": sorted(memberships[url]), "retained_folder": index.parent.name,
                "anatomy": row.get("Body", ""), "task": row.get("Applications", ""),
                "ml_tags": row.get("Machine Learning", ""), "abstract": row.get("abstract", ""),
                "source_path": text_path.relative_to(root).as_posix(),
                "source_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
                "body_lines": len(lines), "body_words": len(" ".join(x[2] for x in lines).split()),
                "page_markers": len(re.findall(r"<!--\s*page\s+\d+\s*-->", content, re.I)),
                "features": {k: bool(v) for k, v in feature_hits.items()},
                "abstract_features": abstract_hits, "evidence": {k: v[:3] for k, v in feature_hits.items() if v},
                "datasets": [k for k, v in evidence_matches(lines, DATASETS).items() if v],
                "metrics": [k for k, v in evidence_matches(lines, METRICS).items() if v],
                "review_features": {k: bool(v) for k, v in review_hits.items()},
                "code_url": row.get("code_url", ""),
                "repository_status_2026_10_01": availability.get(url, {}).get("public_access_status", "unknown"),
                "repository_checked_at": availability.get(url, {}).get("checked_at_utc", ""),
            })
    if set(memberships) != seen:
        raise ValueError("Paper index and modality audit differ")
    return sorted(rows, key=lambda r: r["paper_id"])


def modality_summary(papers: list[dict]) -> list[dict]:
    groups = defaultdict(list)
    groups["ALL_UNIQUE"] = papers
    for row in papers:
        for modality in row["modalities"]:
            groups[modality].append(row)
    output = []
    for modality, members in sorted(groups.items()):
        record = {"modality": modality, "papers": len(members),
                  "body_words": sum(p["body_words"] for p in members)}
        for name in FEATURES:
            record[f"body_{name}"] = sum(p["features"][name] for p in members)
            record[f"abstract_{name}"] = sum(p["abstract_features"][name] for p in members)
            record[f"review_{name}"] = sum(p["review_features"][name] for p in members)
        output.append(record)
    return output


def generate(root: Path) -> dict:
    out = root / "reports/scientific_skill_discovery"
    out.mkdir(parents=True, exist_ok=True)
    papers = load_papers(root)
    summaries = modality_summary(papers)
    (out / "corpus_map.json").write_text(json.dumps(papers, ensure_ascii=False, indent=2), encoding="utf-8")
    write_csv(out / "modality_signals.csv", summaries)
    flattened = []
    evidence = []
    for p in papers:
        flattened.append({
            **{k: p[k] for k in ["paper_id", "paper_url", "title", "retained_folder", "anatomy", "task", "source_path", "source_sha256", "body_words", "page_markers", "code_url", "repository_status_2026_10_01"]},
            "original_modalities": " | ".join(p["modalities"]),
            "dataset_mentions": " | ".join(p["datasets"]), "metric_mentions": " | ".join(p["metrics"]),
            **{f"body_{k}": int(v) for k, v in p["features"].items()},
            **{f"abstract_{k}": int(v) for k, v in p["abstract_features"].items()},
        })
        for name, hits in p["evidence"].items():
            for hit in hits:
                evidence.append({"paper_id": p["paper_id"], "feature": name, "source_path": p["source_path"], **hit})
    write_csv(out / "paper_signals.csv", flattened)
    write_csv(out / "retrieval_evidence.csv", evidence)
    (out / "inputs/vocabulary.json").write_text(json.dumps({"features": FEATURES, "datasets": DATASETS, "metrics": METRICS}, indent=2), encoding="utf-8")
    manifest = {
        "papers": len(papers), "modality_memberships": sum(len(p["modalities"]) for p in papers),
        "modalities": len(summaries) - 1, "body_words": sum(p["body_words"] for p in papers),
        "papers_without_page_markers": sum(not p["page_markers"] for p in papers),
        "feature_count": len(FEATURES), "interpretation": "Vocabulary retrieval only; no automatic evidence-quality or novelty score.",
    }
    (out / "run_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    print(json.dumps(generate(args.root), indent=2))


if __name__ == "__main__":
    main()

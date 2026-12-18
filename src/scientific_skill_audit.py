"""Inventory the pinned public skills repository; never execute downloaded code."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen


APPLIED = {
    "literature-review", "scientific-critical-thinking", "scientific-brainstorming",
    "hypothesis-generation", "experimental-design",
}
CORPUS_TOOLS = {
    "citation-management", "exploratory-data-analysis", "networkx", "scikit-learn",
    "scientific-visualization", "statistical-analysis", "statistical-power",
    "scholar-evaluation", "peer-review", "paper-lookup", "paperclip", "paperzilla",
    "research-lookup", "bgpt-paper-search", "exa-search", "parallel-web", "database-lookup",
    "matplotlib", "seaborn", "polars", "dask", "vaex", "markitdown", "liteparse",
    "scientific-writing", "markdown-mermaid-writing", "ontology-term-resolution",
    "research-grants", "venue-templates", "scientific-slides", "latex-posters", "pptx-posters",
    "infographics", "scientific-schematics", "generate-image", "pyzotero",
    "get-available-resources", "open-notebook", "hypogenic", "what-if-oracle",
}
IMAGING_TOOLS = {
    "pydicom", "pathml", "histolab", "imaging-data-commons", "bids", "omero-integration",
    "cellprofiler", "pacsomatic", "datalad", "pyhealth", "scikit-survival", "shap",
    "pytorch-lightning", "transformers", "torch-geometric", "umap-learn", "aeon",
    "neurokit2", "nwb-conversion", "neuropixels-analysis", "deepspot-m", "relion",
    "statsmodels", "pymc", "sympy", "uncertainty-and-units", "zarr-python",
    "optimize-for-gpu", "modal",
}


def inventory(root: Path, fetch: bool = False) -> list[dict]:
    out = root / "reports/scientific_skill_discovery"
    tree = json.loads((out / "inputs/skills_repository_tree.json").read_text(encoding="utf-8"))
    sha = tree["sha"]
    cache = root / ".cache/scientific_agent_skills" / sha
    cache.mkdir(parents=True, exist_ok=True)
    directories = {p.rsplit("/", 1)[0] for p in tree["paths"] if "/" in p}

    def read_skill(remote: str) -> dict:
        name = remote.split("/")[1]
        target = cache / f"{name}.md"
        url = f"https://raw.githubusercontent.com/K-Dense-AI/scientific-agent-skills/{sha}/{remote}"
        if fetch and not target.exists():
            with urlopen(Request(url, headers={"User-Agent": "MICCAI-corpus-skill-audit"}), timeout=45) as response:
                content = response.read(300000)
            target.write_bytes(content)
        text = target.read_text(encoding="utf-8")
        front = text.split("---", 2)[1]
        match = re.search(r"(?m)^description:\s*(.+)", front)
        description = match.group(1).strip().strip('"\'') if match else ""
        if description in {">", ">-", "|", "|-", ">+", "|+"}:
            block = re.search(r"(?m)^description:[^\n]*\n((?:[ \t]+[^\n]*\n?)+)", front)
            if not block:
                raise ValueError(f"Missing description block: {name}")
            description = " ".join(line.strip() for line in block.group(1).splitlines())
        version = re.search(r'(?m)^  version:\s*[\"\']?([^\"\'\n]+)', front)
        related = [p for p in tree["paths"] if p.startswith(f"skills/{name}/") and p not in directories]
        if name in APPLIED:
            group, reason = "applied_guidance", "Applied reasoning workflow; no bundled code executed."
        elif name in CORPUS_TOOLS:
            group, reason = "corpus_or_communication", "Optional corpus, retrieval, statistics or communication support; not invoked."
        elif name in IMAGING_TOOLS:
            group, reason = "requires_imaging_or_model_data", "Potential follow-up; paper text alone cannot run or validate this workflow."
        else:
            group, reason = "other_domain_or_external_system", "Different scientific domain, laboratory input, credentialed service, or infrastructure; not applied to paper text."
        return {
            "skill": name, "description": description, "version": version.group(1).strip() if version else "",
            "disposition": group, "reason": reason, "source_url": url,
            "source_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
            "script_files": sum("/scripts/" in p for p in related),
            "reference_files": sum("/references/" in p for p in related),
            "asset_files": sum("/assets/" in p for p in related),
            "documented_sections": " | ".join(re.findall(r"(?m)^## (.+)", text)),
            "script_paths": " | ".join(p for p in related if "/scripts/" in p),
        }

    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(read_skill, tree["skills"]))
    rows.sort(key=lambda r: r["skill"])
    with (out / "skill_catalog.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="Fetch pinned SKILL.md files into ignored cache.")
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    rows = inventory(args.root, args.fetch)
    from collections import Counter
    print(json.dumps({"skills": len(rows), "dispositions": Counter(r["disposition"] for r in rows)}, indent=2))


if __name__ == "__main__":
    main()

"""Build exploratory text clusters, cross-modality retrieval links and figures."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.scientific_discovery import read_csv, write_csv


def generate(root: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import sklearn
    from sklearn.decomposition import NMF
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    out = root / "reports/scientific_skill_discovery"
    papers = json.loads((out / "corpus_map.json").read_text(encoding="utf-8"))
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=4,
                               max_df=0.65, max_features=18000, sublinear_tf=True)
    matrix = vectorizer.fit_transform(p["title"] + " " + p["abstract"] for p in papers)
    names = vectorizer.get_feature_names_out()
    model = NMF(n_components=14, init="nndsvda", random_state=20261024, max_iter=500)
    weights = model.fit_transform(matrix)
    topics, assignments = [], []
    for topic, component in enumerate(model.components_):
        top = np.argsort(component)[::-1][:12]
        members = np.argsort(weights[:, topic])[::-1][:8]
        topics.append({"topic": topic, "terms": [str(names[i]) for i in top],
                       "retrieval_anchors": [papers[i]["paper_id"] for i in members],
                       "largest_weight_papers": int(sum(np.argmax(weights, axis=1) == topic))})
    for i, paper in enumerate(papers):
        top = int(np.argmax(weights[i]))
        assignments.append({"paper_id": paper["paper_id"], "topic": top,
                            "weight": round(float(weights[i, top]), 6),
                            "warning": "Exploratory lexical cluster; not an adjudicated scientific category."})
    (out / "lexical_topics.json").write_text(json.dumps(topics, indent=2), encoding="utf-8")
    write_csv(out / "lexical_topic_assignments.csv", assignments)
    similarity = cosine_similarity(matrix)
    links = []
    included = set()
    for i, paper in enumerate(papers):
        accepted = 0
        for j in np.argsort(similarity[i])[::-1]:
            j = int(j)
            if i == j or set(paper["modalities"]) & set(papers[j]["modalities"]):
                continue
            if similarity[i, j] < 0.12 or accepted >= 3:
                break
            accepted += 1
            key = tuple(sorted((i, j)))
            if key in included:
                continue
            included.add(key)
            shared = matrix[i].multiply(matrix[j])
            top = sorted(zip(shared.data, shared.indices), reverse=True)[:6]
            links.append({"paper_a": paper["paper_id"], "title_a": paper["title"],
                          "modalities_a": " | ".join(paper["modalities"]),
                          "paper_b": papers[j]["paper_id"], "title_b": papers[j]["title"],
                          "modalities_b": " | ".join(papers[j]["modalities"]),
                          "cosine_similarity": round(float(similarity[i, j]), 4),
                          "shared_terms": " | ".join(str(names[k]) for _, k in top),
                          "interpretation": "Reading suggestion only; no shared mechanism or metric comparability inferred."})
    links.sort(key=lambda x: -x["cosine_similarity"])
    write_csv(out / "cross_modality_reading_links.csv", links)

    rows = sorted([r for r in read_csv(out / "modality_signals.csv") if r["modality"] != "ALL_UNIQUE"],
                  key=lambda r: -int(r["papers"]))
    plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False,
                         "axes.spines.right": False, "font.size": 10})
    fig, ax = plt.subplots(figsize=(10.5, 7.5), layout="constrained")
    vals = [int(r["papers"]) for r in rows]
    ax.barh([r["modality"] for r in rows], vals, color="#247c86")
    ax.invert_yaxis()
    for i, value in enumerate(vals):
        ax.text(value + 3, i, str(value), va="center", fontsize=9)
    ax.set_xlim(0, max(vals) * 1.13)
    ax.set_xlabel("Papers with this original modality tag (memberships overlap)")
    ax.set_title(f"MICCAI 2026: {len(papers):,} unique full-text papers, {len(rows)} modality tags", loc="left", pad=16)
    fig.savefig(out / "modality_coverage.png", dpi=180)
    fig.savefig(out / "modality_coverage.svg")
    plt.close(fig)

    features = ["foundation_model", "domain_shift", "uncertainty_calibration", "missing_modalities",
                "quality_artifacts", "physics_informed", "longitudinal", "label_efficiency"]
    labels = ["Foundation\nmodels", "Domain\nshift", "Uncertainty /\ncalibration", "Missing\nmodalities",
              "Image\nquality", "Physics /\nconsistency", "Longitudinal", "Label\nefficiency"]
    data = np.array([[int(r[f"abstract_{f}"]) / int(r["papers"]) * 100 for f in features] for r in rows])
    fig, ax = plt.subplots(figsize=(12, 8), layout="constrained")
    heat = ax.imshow(data, cmap="YlGnBu", vmin=0, vmax=50, aspect="auto")
    ax.set_xticks(range(len(features)), labels)
    ax.set_yticks(range(len(rows)), [f"{r['modality']} (n={r['papers']})" for r in rows])
    for i, r in enumerate(rows):
        for j, f in enumerate(features):
            ax.text(j, i, f"{r[f'abstract_{f}']}/{r['papers']}", ha="center", va="center",
                    fontsize=8, color="white" if data[i, j] > 32 else "#13303c")
    ax.set_title("Title / abstract vocabulary signals by original modality\nCounts guide retrieval; they do not establish methods or evidence quality.", loc="left", pad=18)
    fig.colorbar(heat, ax=ax, shrink=0.5, label="Papers matching vocabulary (%)")
    fig.savefig(out / "modality_signal_map.png", dpi=180)
    fig.savefig(out / "modality_signal_map.svg")
    plt.close(fig)
    (out / "analysis_environment.json").write_text(json.dumps({
        "numpy": np.__version__, "matplotlib": matplotlib.__version__, "scikit_learn": sklearn.__version__,
        "random_seed": 20261024, "nmf_topics": 14, "tfidf_ngram_range": [1, 2],
        "tfidf_min_df": 4, "tfidf_max_df": 0.65, "tfidf_max_features": 18000,
        "cross_modality_edges": len(links), "novelty_scoring": False,
    }, indent=2), encoding="utf-8")
    print(json.dumps({"papers": len(papers), "topics": len(topics), "cross_modality_links": len(links)}))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    generate(args.root)


if __name__ == "__main__":
    main()

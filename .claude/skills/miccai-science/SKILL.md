---
name: miccai-science
description: Bridge between Claude Science skills and the MICCAI tools. Open first for any MICCAI 2026, medical-imaging or MRI research question, literature or gap question, idea hunt, or PDF batch in this project, before sci-core-lit-review, sci-core-read-many, sci-core-pdf-explore or analysis. It says which MICCAI skill or tool to use and how to pass results between them.
---

# MICCAI for Claude Science: which tool, and how to hand over

This skill is only a routing layer. It changes nothing in miccai-brain, miccai-ideas,
miccai-advisor or parsepdf. Read this, pick the route, then load the skill it names and follow it.

## Route

| The ask | Use first | Claude Science skill: when it still applies |
|---|---|---|
| What MICCAI 2026 papers did, methods or datasets by topic, reviewer criticism, MRI coverage | miccai-brain (MCP tools, or the CLI) | sci-core-lit-review only for work outside MICCAI 2026 (PubMed, arXiv, journals) |
| Research ideas, gaps, project plans | miccai-ideas | sci-core-lit-review inside a run, only to check outside prior work |
| Critique of a drafted idea or plan | miccai-advisor agent | none |
| PDFs to keep as Markdown, or many PDFs | parsepdf (cost_effective; ask before agentic) | sci-core-pdf-explore for questions about one attached PDF |
| Judge 40+ texts one by one (reviews, abstracts) | brain tools to filter first | sci-core-read-many for per-item judgements the brain does not already store |
| Counts, statistics, figures from brain output or the JSON exports | brain tools or the JSON files for the data | analysis to compute; sci-core-figure-style for figures |

## Hand-overs

- **Brain to analysis:** save the brain's JSON answer (or a filtered slice of
  `review_gaps/`, `paper_cards/` exports) to a file in the work folder, then load it in the analysis
  kernel. Never retype numbers by hand.
- **Brain to sci-core-lit-review:** pass the topic and the closest MICCAI paper titles as seeds; cite
  MICCAI papers by brain `paper_id` beside the outside references.
- **parsepdf to sci-core-read-many:** give read-many the folder of Markdown files parsepdf wrote, one
  file per item.
- **Anything to miccai-ideas:** record outside findings in the run's `evidence-map.md` with their
  source, so the run's trail stays whole.

## Rules kept from the project

- Never run agentic-tier parsing without asking the user first.
- Follow the token budget in the miccai-brain skill (summary tools first, few `get_paper` calls).
- If the miccai-brain MCP tools are not connected, use the CLI from the repo root, as miccai-brain says.

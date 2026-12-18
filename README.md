# miccai2026

Tools and agent skills for exploring the MICCAI 2026 main conference: 1,161 accepted papers and their
public reviews. Search them by meaning, map which methods, tasks and datasets meet where, find what
reviewers keep asking for, and turn those gaps into research ideas that an adversarial reviewer
checks before you commit.

Everything runs on your machine. This repo holds the code, the skills and our own analyses. It does
**not** include the papers or the reviews, which are not ours to redistribute: you build a local copy
from the open-access versions ([how](docs/DATA.md)).

**Explore in your browser:** [maystroh.github.io/miccai2026](https://maystroh.github.io/miccai2026/), with the brain graph,
the discovery finder and the acceptance and code-availability charts. Nothing to install.

## Quickstart

```bash
git clone https://github.com/maystroh/miccai2026 && cd miccai2026
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[local-embed]"                        # numpy + mcp, plus a local embedder
python -m unittest discover -s tests                   # check the install
```

Then:

1. Build a local corpus under `Published_papers/` and `Published_reviews/` ([docs/DATA.md](docs/DATA.md)).
2. Build the brain: `python -m src.miccai_brain build` ([brain guide](reports/miccai_brain/README.md#run)).
3. Connect your agent: open Claude Code in this folder (it reads `.mcp.json` and `.claude/`), or set up
   Codex ([docs/AGENT_SETUP.md](docs/AGENT_SETUP.md)).
4. Ask `/brain-help`, or "start an idea hunt on uncovered tasks in ultrasound".

The three paper-reasoning skills need no build at all: point them at any paper URL or PDF
([docs/RESEARCH_SKILLS.md](docs/RESEARCH_SKILLS.md)).

## Guides

| Topic | Read | What you learn |
| --- | --- | --- |
| The MICCAI brain | [reports/miccai_brain/README.md](reports/miccai_brain/README.md) | How papers become chunks, embeddings, concepts and a graph; how search ranks; CLI, MCP tools and embedder options |
| Skills and the flow of ideas | [docs/MICCAI_SKILLS.md](docs/MICCAI_SKILLS.md) | `miccai-brain`, `miccai-ideas`, the `miccai-advisor` agent, and how an idea goes from gap to reviewed plan |
| Agent setup | [docs/AGENT_SETUP.md](docs/AGENT_SETUP.md) | Installing the skills and MCP server in Claude Code, Codex or another agent |
| Paper-reasoning skills | [docs/RESEARCH_SKILLS.md](docs/RESEARCH_SKILLS.md) | Understand a paper in one minute, audit which contribution is supported, design the experiment that would change the conclusion |
| Skill ideas | [docs/RESEARCH_SKILL_IDEAS.md](docs/RESEARCH_SKILL_IDEAS.md) | Candidate skills for a paper-reasoning commons, and how to add one |
| Scientific skill discovery | [reports/scientific_skill_discovery/README.md](reports/scientific_skill_discovery/README.md) | A modality-first scan of the corpus against 177 scientific agent skills, with six research proposals and 18 modality cards |
| Idea-hunt runs | [runs/README.md](runs/README.md) | What a run folder holds and how the idea ledger carries across runs |
| PDF parsing | [.claude/skills/parsepdf/README.md](.claude/skills/parsepdf/README.md) | Turning PDFs into Markdown with LlamaParse, with key rotation |
| Data and rights | [docs/DATA.md](docs/DATA.md) | The corpus layout the code expects, how to build it, and what may be shared |

## Repository layout

```
src/miccai_brain/            brain: build, search, explore, graph, CLI, MCP server
src/scientific_*.py          scientific skill discovery scripts
tests/                       unit tests (python -m unittest discover -s tests)
reports/miccai_brain/        brain guide and its curated inputs (aliases, stoplist, datasets)
reports/scientific_skill_discovery/   discovery write-ups, inputs, counts and figures
.claude/                     Claude Code skills, agent and commands
.agents/skills/              the same skills packaged for Codex, plus the paper-reasoning skills
.mcp.json                    registers the miccai-brain MCP server
docs/                        guides
runs/                        idea-hunt runs and the idea ledger
```

## License

Code, skills and our own analyses are under the [MIT License](LICENSE). MICCAI 2026 papers are
published by Springer Nature (LNCS 16878 to 16896) and their reviews by the MICCAI Society; neither is
covered by this license. Cite the original papers when you use what the tools find.

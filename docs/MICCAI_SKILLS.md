# MICCAI brain skills and the flow of ideas

These skills turn the MICCAI 2026 corpus (accepted papers, their reviews, and the concept and
dataset graph built from them) into answers, research ideas and reviewed project plans. They live in
[`.claude/`](../.claude) and are written for Claude Code, but the files are plain Markdown and any agent
that reads skills can use them.

## What is here

| Piece | Path | What it does |
| --- | --- | --- |
| `miccai-brain` skill | [`.claude/skills/miccai-brain/`](../.claude/skills/miccai-brain/SKILL.md) | Answers factual questions from the brain: what papers did on a topic, which methods and datasets appear where, what reviewers criticised, where the gaps are. Sets the token budget every other skill follows. |
| `miccai-ideas` skill | [`.claude/skills/miccai-ideas/`](../.claude/skills/miccai-ideas/SKILL.md) | Runs a step-by-step idea hunt with the user and saves every step in a run folder under `runs/`. |
| `miccai-advisor` agent | [`.claude/agents/miccai-advisor.md`](../.claude/agents/miccai-advisor.md) | An adversarial MICCAI area chair that tries to break a drafted idea, using real reviewer weaknesses and papers. |
| `parsepdf` skill | [`.claude/skills/parsepdf/`](../.claude/skills/parsepdf/SKILL.md) | Converts PDFs to Markdown with LlamaParse (cost_effective tier by default; ask before agentic). Copy of [maystroh/agents_skills/parsepdf](https://github.com/maystroh/agents_skills/tree/main/parsepdf), which stays the source of truth. |
| `miccai-science` skill | [`.claude/skills/miccai-science/`](../.claude/skills/miccai-science/SKILL.md) | An adapter for Claude Science: tells it to use the skills above before its own literature, reading and analysis skills, and how to pass results between them. |
| `/brain-help` command | [`.claude/commands/brain-help.md`](../.claude/commands/brain-help.md) | Lists every brain tool with an example question. |
| `/advisor` command | [`.claude/commands/advisor.md`](../.claude/commands/advisor.md) | Sends an idea file to the `miccai-advisor` agent. |
| MCP server | [`.mcp.json`](../.mcp.json) | Registers the `miccai-brain` tools (`python -m src.miccai_brain serve`). |

The core skills are agent-neutral on purpose. Wiring for a particular agent (such as Claude Science) goes
in a thin adapter skill like `miccai-science`, so the core skills never change to suit one agent.

## Sources the skills read

| # | Source | Where it lives |
| --- | --- | --- |
| S1 | Papers (Markdown from PDFs) | `Published_papers/<modality>/` on your machine, parsed with `parsepdf` (not in this repo; see [DATA.md](DATA.md)) |
| S2 | Concept and dataset graph, search index | `reports/miccai_brain/brain.sqlite` (built by `python -m src.miccai_brain build`; not in this repo) |
| S3, S4 | Author limitations, reviewer themes | inside the brain, from the papers and `Published_reviews/` |
| S5 | Open reviewer requests ("wanted but did not get") | optional local exports in `reports/review_gaps/<modality>/` (not in this repo; the skill skips this source when it is missing) |
| S6 | Paper cards and gap matrices (MRI) | optional local exports in `reports/paper_cards/` (not in this repo; skipped when missing) |
| S7 | Past runs and the idea ledger | `runs/*/`, `runs/IDEAS.md` |
| S8 | The team's datasets and compute | `runs/RESOURCES.md` |

The paper Markdown, the brain database and the exports are not in this repo, because the papers and reviews are not ours to redistribute (see [DATA.md](DATA.md)).
`runs/IDEAS.md`, `runs/RESOURCES.md` and run folders stay local unless the team chooses to share them.
The skill creates `IDEAS.md` and `RESOURCES.md` from its templates on the first run.

## The flow of ideas

```mermaid
flowchart TD
    PDF["MICCAI PDFs"] -->|parsepdf| MD["Paper Markdown"]
    MD --> BUILD["brain build"]
    REV["Reviews"] --> BUILD
    BUILD --> BRAIN[("brain.sqlite: search + graph")]
    BRAIN --> Q["miccai-brain: answer a question"]
    BRAIN --> HUNT
    EXP["Review-gap and paper-card exports"] --> HUNT
    PAST["runs/IDEAS.md + RESOURCES.md"] --> HUNT

    subgraph HUNT["miccai-ideas run (runs/date-slug/)"]
        S0["0 Recall past ideas and resources"] --> S1["1 Frame: area, contribution, deal-breakers"]
        S1 --> S2["2 Map the area: crowded, thin, unanswered asks"]
        S2 --> S3["3 Collect ingredients: gaps, asks, donor methods, data"]
        S3 --> S4["4 Combine into candidates: gap + ask + data + method"]
        S4 --> S5["5 Check inside MICCAI: drop what already exists"]
        S5 --> S6["6 Score: feasibility, reviewer demand, room"]
        S6 --> S7["7 Write chosen ideas"]
        S7 --> S8["8 miccai-advisor review"]
        S8 --> S9["9 Shortlist and decision brief"]
    end

    S9 -->|every idea, kept or dropped| PAST
```

In words:

1. **Build the sources.** PDFs become Markdown (`parsepdf`). Papers and reviews are built into the brain:
   a search index plus a graph of tasks, methods, anatomies and datasets.
2. **Ask or hunt.** A quick factual question goes to `miccai-brain`. Looking for research directions
   starts a `miccai-ideas` run, which works one step at a time and waits for the user after each step.
3. **Recombine, don't just retrieve.** An idea is not one gap from one source. Each candidate fills four
   slots (an untried combination, a reviewer request or limitation it answers, data that can test it, and
   a method, often borrowed from another modality) and must draw on at least two sources.
4. **Filter and score.** Candidates that already exist in MICCAI or match a killed idea are dropped, with
   the reason logged. Survivors are scored 1 to 3 on feasibility with the team's data and GPUs, how often
   reviewers ask for it, and how uncrowded it is.
5. **Attack it.** Each written idea goes to the `miccai-advisor` agent, which reviews it the way a
   demanding MICCAI reviewer would. The user decides which changes to accept.
6. **Remember.** Every idea of the run, including dead ends, is appended to `runs/IDEAS.md`, so the next
   run starts from what was already tried. Each run's `log.md` keeps the whole trail of questions, tool
   calls and decisions.

## Getting started

1. Build the brain once (see [`reports/miccai_brain/README.md`](../reports/miccai_brain/README.md)).
2. Open Claude Code in the repo root. Approve the `miccai-brain` MCP server from `.mcp.json`. If `python`
   is not the project's environment, register it yourself:
   `claude mcp add miccai-brain -s local -- .venv\Scripts\python.exe -m src.miccai_brain serve` (Windows).
3. Type `/brain-help` to see the tools, ask a question, or say "start an idea hunt on <area>".

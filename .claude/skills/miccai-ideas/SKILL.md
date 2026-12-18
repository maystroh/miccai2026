---
name: miccai-ideas
description: Run a step-by-step research-idea hunt over the MICCAI 2026 brain with the user, combining every source we hold (papers, concept graph, reviewer requests, paper cards, past runs) into new ideas, saving every step in a run folder. Use when the user wants to find research directions, explore gaps, or turn the brain's findings into project plans. For a quick factual question use miccai-brain instead.
---

# MICCAI ideas: recombine what we know, with a saved trail

The goal is twice: good project ideas, and a written record of how they were reached (which questions
were asked, which tools answered them, what was dropped and why), so the user can see and refine their
own research process.

The core move is **recombination**: an idea is not one gap pulled from one source, it is several pieces
of what we already know put together in a way nobody has tried. Every idea fills four slots (step 4)
and draws on at least two different sources.

Work **one step at a time**. At the end of each step, write the step's file, show the user a short
summary and the decision they need to make, and wait. Do not run ahead to later steps.

## Sources (what "all our knowledge" means)

| # | Source | How to reach it | What it gives |
|---|---|---|---|
| S1 | Papers | `search_papers`, `get_paper`, `find_papers_about` | what was done, closest work |
| S2 | Concept graph | `find_gaps`, `coverage_matrix`, `neighbors`, `bridge_papers` | untried pairs, what goes with what |
| S3 | Author limitations | `limitation_themes`, `paper_claims` | problems authors left open |
| S4 | Reviewer themes | `reviewer_weaknesses`, `paper_reviews` | what reviewers criticise, with quotes |
| S5 | Open reviewer requests | `reports/review_gaps/<modality>/<modality>_complaints.json` | concrete "wanted but did not get" requests, each `answered` / `deferred` / `unanswered` (MRI: 433 / 149 / 1,075), with task and anatomy |
| S6 | Paper cards (MRI only) | `reports/paper_cards/MRI/MRI_overlay.json`, `MRI_matrices.json` | reviewer-only blind spots (`blind`, `blind_open`), method x sequence, sequence x task, dataset x task grids |
| S7 | Past runs | `runs/IDEAS.md`, `runs/*/ideas/`, `runs/*/log.md` | earlier ideas, verdicts, dead ends |
| S8 | Resources | `runs/RESOURCES.md` | the user's datasets and compute |

S5 and S6 are large JSON files: never read them whole. Count and filter them with a short Python
one-liner (for example, open requests per `themes` x `task`, or the top `blind_open` themes) and quote
only a few rows.

S5 and S6 are local exports, not in Git (see `docs/MICCAI_SKILLS.md`). Rebuild them with the
review-gap and paper-card scripts, or copy them from a teammate. If they are missing, say so once, mark
every S5 or S6 count as `unavailable` in `log.md` and `candidates.md`, and carry on: take asks from
`reviewer_weaknesses`, `paper_reviews` and `limitation_themes` (S3, S4), score **reviewer demand** from
`reviewer_weaknesses` shares alone, and skip the S6 grid gaps.

## The run folder

`runs/<YYYY-MM-DD>-<slug>/`, created at step 1 from `references/templates.md`:

| File | Holds |
|---|---|
| `plan.md` | question, scope, constraints, focus, stopping rule |
| `log.md` | every step: the question asked, the tool call or query, what came back, the decision taken and why |
| `evidence-map.md` | each claim the run relies on: claim, source (paper_id + section, query, or file + row) |
| `candidates.md` | the combination table from step 4 and the scores from step 6 |
| `ideas/<nn>-<slug>.md` | one file per surviving idea, from the idea template |
| `ideas/<nn>-<slug>.review.md` | the advisor's review |
| `decision-brief.md` | the shortlist the user agreed on, and what is still open |

Two files live outside run folders and persist across runs:

- `runs/RESOURCES.md`: the user's datasets (with sequences, size, labels) and compute. Filled once.
- `runs/IDEAS.md`: the ledger of every idea ever proposed, with its verdict and why.

`log.md` is the most important file in a run: write it as you go, not at the end.

## Steps

Follow the token budget in the `miccai-brain` skill: summary tools first, at most 3 `get_paper` calls
per step, reviews through `paper_reviews`.

0. **Recall.** Read `runs/IDEAS.md` and `runs/RESOURCES.md` (create both from the templates if
   missing). Skim the decision briefs of earlier runs. Tell the user in a few lines: ideas already
   shortlisted, ideas killed and why, and earlier survivors that could be combined again. If
   `RESOURCES.md` has no dataset list yet, ask the user for it once and save it there.
1. **Frame.** Ask the user, in one message: the area (topic, task, anatomy, or open), what kind of
   contribution they want (method, benchmark, clinical study, dataset), and what would make an idea not
   worth it. Data and compute come from `RESOURCES.md`; ask only what changed. Write `plan.md`.
   Stopping rule: at most 3 rounds of candidate generation unless the user says otherwise.
2. **Map the area.** Filter by subject with `about=` (see `find_papers_about`). `topic_overview`,
   `vocabulary` (tasks, methods, datasets), `limitation_themes`, `reviewer_weaknesses` for the area.
   Add S5 (open requests by theme and task for the area) and, for MRI, S6 (top `blind_open` themes and
   the sequence x task grid). Report what is crowded, what is thin, and what reviewers ask for that
   nobody answers. Ask the user what surprised them.
3. **Collect ingredients.** Build four short lists (5 to 10 items each), each item with its count and
   source:
   - **Gaps** (S2): `find_gaps` for task x task, task x dataset, method x task and method x anatomy in
     the area, plus zero cells in the S6 grids. Prefer high `semantic_closeness` and high `expected`.
   - **Asks** (S3, S4, S5): open reviewer requests and author limitations that recur across papers.
   - **Donor methods** (S2 across modalities): for the area's main tasks, `neighbors(<task>,
     other_kind="method")` without the modality filter, minus the methods already used in the area.
     A method strong for the same task elsewhere and absent here is a transfer candidate.
   - **Data** (S8, S2): the user's datasets first, then public datasets from
     `neighbors(..., other_kind="dataset")`.
   Also bring back earlier survivors from S7 that fit the area.
4. **Combine.** Cross the lists into candidates. Each candidate fills four slots:
   **gap** (the untried combination) + **ask** (the reviewer request or limitation it answers) +
   **data** (a dataset that can test it) + **method** (the approach, often a donor). Write them in
   `candidates.md` as one table, one row per candidate, with the source of each slot. Drop a candidate
   that cites fewer than two different sources, or that matches a killed idea in `IDEAS.md` (say which).
   Aim for 8 to 15 candidates. The user picks which to examine.
5. **Check inside MICCAI.** For each picked candidate: `search_papers` in plain words (also with
   `include_reviews=true`) and `bridge_papers` on its gap. Drop it if a paper already does it or if it
   is a naming artefact. Record each drop and the reason in `log.md`.
6. **Score.** For each survivor, score three criteria from 1 to 3, each with its evidence:
   - **Feasibility:** can the user's data and compute (`RESOURCES.md`, weeks-scale runs) test it?
     3 = their own data has the needed sequences and labels; 1 = needs data they do not have.
   - **Reviewer demand:** how often reviewers ask for what the idea answers. Use the count of open S5
     requests and the share from `reviewer_weaknesses`. 3 = a top-5 theme in the area.
   - **Room:** how uncrowded the gap is. Use `together`, `expected` and the papers in the cell.
     3 = zero papers combine it while both sides are busy.
   Add the scores to `candidates.md`, sort by total, and let the user choose which to write up.
7. **Write each chosen idea** as `ideas/<nn>-<slug>.md` with the idea template, including the four
   slots, the scores and **how it could fail** (below). Every literature statement cites a paper_id.
8. **Advisor review.** Run `/advisor runs/<run>/ideas/<nn>-<slug>.md` for each idea (the
   `miccai-advisor` agent, Opus at high effort). Show the verdicts. The user decides which changes to
   accept; update the idea file and note the decision in `log.md`.
9. **Shortlist and remember.** The user picks the ideas to pursue. Write `decision-brief.md`. Append
   **every** idea of the run to `runs/IDEAS.md`: shortlisted, dropped at step 4, 5 or 8, with the
   reason in one line. Dead ends are as valuable as survivors.

## How it could fail (in every idea file)

Before any experiment, write down three things in plain words:

- **The boring explanation:** the simplest reason the expected gain could appear without the idea being
  right (a stronger baseline, data leakage, an easier test set, more parameters).
- **The kill result:** the result that would make the team stop, fixed in advance. Example: "if
  zero-filling the missing sequences is within 1 AUC point of our method on the held-out cohort, drop it."
- **The untouched test:** which cohort or split stays unseen until the final evaluation.

## Outside-MICCAI novelty

Not checked during the hunt: the team cannot yet reach the literature APIs reliably. Every idea file
and the decision brief carry the line `Outside-MICCAI novelty: not checked (do before committing)`.
When the user agrees on a shortlist, remind them that this check is the first task for each idea.

## Rules

- Cite paper_ids for every statement about the literature; counts come from tools or files, never memory.
- Keep `docs/LOCAL_RESEARCH_INTERESTS.md` private: use it to suggest a focus, never copy it into a
  committed file. Run folders, `IDEAS.md` and `RESOURCES.md` stay uncommitted unless the user says so.
- Never run `build` or `extract` (long or paid) during a hunt.

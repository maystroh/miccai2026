# Run folder templates

## runs/RESOURCES.md (persists across runs, filled once)

```markdown
# Our resources

- Updated: <date>

## Datasets we hold
| Name | Modality / sequences | Cases | Labels | Licence / access | Notes |
|---|---|---|---|---|---|

## Compute
- GPUs: 1x RTX 5090, 1x RTX 4090
- Run length we accept: weeks
```

## runs/IDEAS.md (persists across runs, append only)

```markdown
# Idea ledger

| Date | Run | Idea (one line) | Slots: gap / ask / data / method | Verdict | Why |
|---|---|---|---|---|---|
```

Verdict is one of: shortlisted, dropped-combine (step 4), dropped-exists (step 5), dropped-advisor
(step 8), parked.

## plan.md

```markdown
# <run title>

- Started: <date>
- Question: <the research question in one sentence>
- Area: <topic / task / anatomy, or open>
- Resources: see runs/RESOURCES.md (<anything that changed for this run>)
- Contribution wanted: <method | benchmark | clinical study | dataset>
- Not worth it if: <the user's own deal-breakers>
- Recalled from earlier runs: <ideas reused or avoided, from IDEAS.md>
- Stopping rule: at most 3 rounds of candidate generation
```

## log.md

```markdown
# Log

## Step <n>: <name> (<date>)
- Question: <what we wanted to know>
- Tool / query: `<tool or CLI call, or file + filter>`
- Result: <what came back, with counts and paper_ids>
- Decision: <kept / dropped / next> because <reason>
```

## evidence-map.md

```markdown
| Claim | Source (paper_id + section, query, or file + row) | Relation | Notes |
|---|---|---|---|
```

## candidates.md

```markdown
# Candidates

| # | Gap (S2) | Ask it answers (S3/S4/S5) | Data (S8/S2) | Method (donor?) | Sources used | Feasibility | Demand | Room | Total | Status |
|---|---|---|---|---|---|---|---|---|---|---|
```

## ideas/<nn>-<slug>.md

```markdown
# <idea in one sentence>

- Status: candidate | reviewed | shortlisted | dropped
- Outside-MICCAI novelty: not checked (do before committing)

## The combination
| Slot | What | Source and evidence |
|---|---|---|
| Gap | | <find_gaps counts: A in n, B in m, together k, expected e> |
| Ask | | <open requests count, quotes with paper_ids> |
| Data | | <RESOURCES.md or public dataset, what it has> |
| Method | | <where it works already, paper_ids> |

## Scores
| Feasibility | Demand | Room | Total |
|---|---|---|---|
| <1-3, why> | <1-3, why> | <1-3, why> | |

## Closest MICCAI 2026 work
| paper_id | title | what it already does | what it lacks |

## Plan
- Data: <datasets, splits>
- Baselines: <what the closest papers report or use>
- Method sketch:
- Evaluation: <metrics this field uses here; external test>
- First two weeks:

## How it could fail
- Boring explanation:
- Kill result:
- Untouched test:
```

## decision-brief.md

```markdown
# Decision brief

| Idea | Feasibility | Demand | Room | Verdict | Why | Next task |
|---|---|---|---|---|---|---|

Outside-MICCAI novelty: not checked for any idea; first task for each shortlisted idea.
Written to runs/IDEAS.md: <n> ideas (<k> shortlisted, <d> dropped).
Open questions:
```

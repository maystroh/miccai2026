# Research runs

One folder per idea hunt, made by the `miccai-ideas` skill (`.claude/skills/miccai-ideas/`):
`plan.md`, `log.md`, `evidence-map.md`, `candidates.md`, `ideas/`, `decision-brief.md`. The log records
every question, tool call and decision, so a later reader or agent can follow and extend the reasoning.

Two files persist across runs:

- `RESOURCES.md`: the team's datasets and compute, read at the start of every run.
- `IDEAS.md`: the ledger of every idea proposed, kept or dropped, and why. Each run reads it first and
  appends to it last, so dead ends are not re-proposed and earlier survivors can be recombined.

Runs that reflect private research interests stay local; commit only the runs meant to be shared.

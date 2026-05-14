# Runbook — <NAME>

## Running a campaign solo

1. Open Claude Code in `tenants/<name>/`. The conductor loads automatically.
2. `/strategy-loop` — co-author or evolve the brief. Lock when ready.
3. `/pipeline` — run the agent chain. Review the 5-row sample.
4. On approval, dispatch.

## Reading the run folder

Every run lives in `runs/<YYYY-MM-DD-slug>/`. The numbered CSVs are the audit trail:
- `01-sourced.csv` — raw list
- `02-enriched.csv` — enrichment added
- `03-scored.csv` — scored against ICP
- `04-personalized.csv` — copy generated (Tier A & B only)
- `meta.json` — run metadata

## Updating the brief

You don't edit a locked brief. You create a new one with `inherits_from: tenants/<name>/briefs/<old-brief>.yaml`. The old brief stays as the strategic snapshot of what you believed at that moment.

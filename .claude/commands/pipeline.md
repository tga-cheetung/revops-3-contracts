---
name: pipeline
description: Run the numbered-CSV agent chain end-to-end against the active brief.
---

# /pipeline

Runs the 4-stage agent chain. Each agent writes a numbered CSV. The conductor orchestrates.

## Steps

1. **Resolve the brief.** Args may include a brief slug. Else, use the most recently `locked` brief.
2. **Refuse if status != locked.** If the brief is `exploring`, return "Brief not locked. Run /strategy-loop and lock before running pipeline."
3. **Create the run folder.** `tenants/<active>/runs/<YYYY-MM-DD-slug>/`. Write `meta.json` with `brief_slug`, `brief_content_hash`, `started_at`, `operator`.
4. **Invoke sub-agents in order:**
   - `list-builder` → `01-sourced.csv`
   - `enricher` → `02-enriched.csv`
   - `scorer` → `03-scored.csv`
   - `copy-writer` → `04-personalized.csv`
5. **Pause for operator review.** After `04-personalized.csv` exists, surface a 5-row sample and ask: "review and approve to dispatch, or iterate?"
6. **On approval**, route through the sequencer handler via dispatch.py.

Pipeline always runs with `DRY_RUN=1` until the operator explicitly approves dispatch.
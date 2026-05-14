---
name: strategy-loop
description: Co-author a brief with the conductor. Iterate until ready to lock.
---

# /strategy-loop

The operator-facing entry point for writing a new brief or evolving an existing one.

## Steps

1. **Find or create the brief.** If a brief slug is given in args, open `tenants/<active>/briefs/<slug>.yaml`. Else, copy `tenants/_templates/briefs/_blank.yaml` to a new file with a slug suggested from the working idea.
2. **Read inherited context.** `os/ICP.md`, `os/TOV.md`, any files listed in `inherits_from`. The brief inherits until it's locked, then snapshots.
3. **Iterate.** Walk through the hypothesis, ICP, angle, and proof points with the operator. Update in-place. `status: draft → exploring` as soon as the hypothesis takes shape.
4. **Pre-lock checklist** (the conductor MUST confirm with the operator before locking):
   - hypothesis is specific (WHO + ANGLE + REASON + METRIC + TIMEFRAME)
   - ICP firmographics + personas are filled
   - at least 2 proof_points
   - input.mode is set and points at a real seed_csv or signal_trigger
   - sequence config is filled
5. **Lock.** On explicit operator confirmation, write `lock.locked_at` + `lock.locked_by` + `lock.content_hash`. Set `status: locked`.

After lock: do not edit. A correction becomes a NEW brief that `inherits_from` this one.
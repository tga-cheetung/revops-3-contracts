---
name: dispatch
description: Wrapper around engine/dispatch.py. Routes external actions through the one-contract dispatcher.
---

# /dispatch

Sends JSON to a handler. Honors DRY_RUN=1.

Example: `/dispatch slack send` with stdin `{"channel":"#revops","text":"campaign launched"}`

## What this is NOT

- NOT for campaign pushes that go through the sequencer (those route through `/pipeline`)
- NOT for scheduled jobs (use your scheduler to call `python engine/dispatch.py` directly)

## Refuse if

- The action would push leads to a sequencer (those route through `/pipeline`, not `/dispatch`)
- `DRY_RUN` is not set and the brief is not locked
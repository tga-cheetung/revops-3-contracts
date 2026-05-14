# REPO-RULES

The five rules that make this repo organized. Adding a sixth requires a written argument.

## Rule 1 — Five-folder cap

Top-level folders are exactly: `os/`, `engine/`, `tenants/`, `docs/`, `_archive/` (+ `.claude/`).

Anything outside this set requires a written argument committed to `docs/plans/`.

## Rule 2 — Agent read list

The conductor reads `os/`, `tenants/<active>/`, `docs/`. REFUSES `_archive/`, sibling tenants, `node_modules/`, `tmp/`.

## Rule 3 — No parallel systems

There is ONE engine binary. ONE dispatcher. ONE conductor. If a second one is added, the first one must be archived in the same commit. This is the rule that prevents accretion. Adding a fourth parallel system must be HARDER than retiring the first three.

## Rule 4 — Plans have status

Every file in `docs/plans/` has a status header: `draft | active | shipped | abandoned`. Plans without a status get archived monthly.

## Rule 5 — Quarterly inventory

Once a quarter, walk `_archive/` and delete anything older than 12 months that hasn't been referenced. The graveyard is read-once.

## The three-path rule (a corollary of Rule 3)

External actions split exactly three ways:
1. Pipeline-bound side effects → engine binary owns them
2. Out-of-pipeline side effects → dispatcher owns them
3. Scheduled side effects → external scheduler owns them (it calls #1 or #2; it doesn't reinvent either)

Two paths to the same external system means QA gates get bypassed. When in doubt, route through the engine binary.

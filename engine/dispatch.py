#!/usr/bin/env python3
"""
The one-contract dispatcher.

Contract: stdin JSON + CLI <service> <action> -> merge -> call handler.
Honors DRY_RUN=1 in every handler.

Usage:
    echo '{"channel":"#revops","text":"hello"}' | python engine/dispatch.py slack send
    DRY_RUN=1 echo '{...}' | python engine/dispatch.py notion archive

Adding a handler:
    1. Create engine/handlers/<service>.py with a `handle(action, payload, dry_run=False)` function
    2. Done. dispatch.py picks it up.
"""
import sys
import json
import os
import importlib
from pathlib import Path


def main():
    if len(sys.argv) < 3:
        print("Usage: dispatch.py <service> <action>", file=sys.stderr)
        sys.exit(2)

    service, action = sys.argv[1], sys.argv[2]

    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}
    payload["action"] = action

    handlers_dir = Path(__file__).parent / "handlers"
    sys.path.insert(0, str(handlers_dir.parent))

    try:
        module = importlib.import_module(f"handlers.{service}")
    except ImportError:
        print(
            f"No handler for service '{service}'. Create engine/handlers/{service}.py",
            file=sys.stderr,
        )
        sys.exit(3)

    if not hasattr(module, "handle"):
        print(
            f"Handler engine/handlers/{service}.py must export a `handle(action, payload, dry_run=False)` function.",
            file=sys.stderr,
        )
        sys.exit(3)

    dry_run = os.environ.get("DRY_RUN") == "1"
    result = module.handle(action, payload, dry_run=dry_run)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

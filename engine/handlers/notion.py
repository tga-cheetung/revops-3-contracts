"""Notion handler. Stub. Fill in with your Notion client of choice."""


def handle(action, payload, dry_run=False):
    if dry_run:
        return {"dry_run": True, "action": action, "payload": payload}
    raise NotImplementedError("Fill in engine/handlers/notion.py with your Notion client")

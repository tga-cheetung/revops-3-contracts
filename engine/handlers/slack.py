"""Slack handler. Replace with your own auth model."""
import os
import urllib.request
import json


def handle(action, payload, dry_run=False):
    if action != "send":
        return {"error": f"unknown action: {action}"}

    webhook = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook:
        return {"error": "SLACK_WEBHOOK_URL not set"}

    body = {"text": payload.get("text", ""), "channel": payload.get("channel", "")}

    if dry_run:
        return {"dry_run": True, "would_send": body}

    req = urllib.request.Request(
        webhook,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        return {"status": resp.status, "body": resp.read().decode()}

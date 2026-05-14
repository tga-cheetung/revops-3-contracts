"""Generic HTTP handler. Use for any service with a webhook (n8n, Zapier, custom)."""
import urllib.request
import json


def handle(action, payload, dry_run=False):
    url = payload.get("url")
    method = payload.get("method", "POST")
    body = payload.get("body", {})
    headers = payload.get("headers", {"Content-Type": "application/json"})

    if not url:
        return {"error": "payload.url is required"}

    if dry_run:
        return {"dry_run": True, "url": url, "method": method, "body": body}

    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode() if method != "GET" else None,
        headers=headers,
        method=method,
    )
    with urllib.request.urlopen(req) as resp:
        return {"status": resp.status, "body": resp.read().decode()}

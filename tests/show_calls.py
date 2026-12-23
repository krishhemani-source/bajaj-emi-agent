#!/usr/bin/env python3
"""Print recent chats and calls with transcript and tool calls. Usage: show_calls.py [count]"""
import json, pathlib, sys, urllib.request
root = pathlib.Path(__file__).parent.parent
env = dict(l.split("=", 1) for l in (root / ".env").read_text().splitlines() if "=" in l)


def get(path):
    r = urllib.request.Request("https://api.bolna.ai" + path, headers={
        "Authorization": "Bearer " + env["BOLNA_API_KEY"].strip(), "User-Agent": "test-log/1.0"})
    return json.load(urllib.request.urlopen(r, timeout=30))


agent = (root / "agent" / (sys.argv[2] if len(sys.argv) > 2 else "agent_id.txt")).read_text().strip()
for x in get(f"/v2/agent/{agent}/executions?page_size={sys.argv[1] if len(sys.argv) > 1 else 10}")["data"]:
    print(f"\n=== {x['id']}  {x['created_at'][11:19]} UTC  {x['status']}  {x['provider']}")
    d = get(f"/executions/{x['id']}/debug")
    for t in (d.get("progression") or {}).get("transcript", []):
        if t["kind"] == "message":
            print(f"{t['role']}: {t['text']}")
    for l in d.get("logs") or []:
        if l["component"] == "function_call":
            print(f"  [tool {l['type']}] {str(l['data'])[:300]}")

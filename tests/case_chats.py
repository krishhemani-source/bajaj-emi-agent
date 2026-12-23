#!/usr/bin/env python3
"""Print chats since a UTC time (HH:MM): turns and tool calls with results."""
import json, pathlib, re, sys, urllib.request
root = pathlib.Path(__file__).parent.parent
env = {k.strip(): v.strip() for k, v in (l.split("=", 1) for l in (root/".env").read_text().splitlines() if "=" in l)}
def get(p):
    return json.load(urllib.request.urlopen(urllib.request.Request("https://api.bolna.ai"+p, headers={"Authorization": "Bearer "+env["BOLNA_API_KEY"], "User-Agent": "test-log/1.0"}), timeout=30))
rows = []
for f in (sys.argv[2:] or ["agent_id.txt", "agent_id_test16.txt"]):
    for x in get(f"/v2/agent/{(root/'agent'/f).read_text().strip()}/executions?page_size=50")["data"]:
        if x.get("provider") == "websocket" and x["created_at"][11:16] >= sys.argv[1]:
            rows.append((x["created_at"][11:19], x["id"], "wrongkey" if "16" in f else ""))
for at, i, tag in sorted(rows):
    d = get(f"/executions/{i}/debug")
    msgs = (d.get("progression") or {}).get("transcript", [])
    if not any(m.get("role") == "user" for m in msgs): continue
    print(f"\n=== {at} {i} {tag}")
    for l in d.get("logs") or []:
        c, t, s = l["component"], l["type"], str(l["data"])
        if c == "chat_message": print("U:", s)
        elif c == "llm" and t == "response" and s and not s.startswith("{"): print("A:", s[:170])
        elif c == "function_call": print("   ", t, re.sub(r"mesa-[\w-]+|\+?\d{11,13}", "***", s)[:110])

#!/usr/bin/env python3
"""Yes audit: list every write call in all chats and calls, with what was said just before it.
Also prints voice-call length, cost and reply latency."""
import json, pathlib, re, statistics, urllib.request
root = pathlib.Path(__file__).parent.parent
env = {k.strip(): v.strip() for k, v in (l.split("=", 1) for l in (root/".env").read_text().splitlines() if "=" in l)}
def get(p):
    r = urllib.request.Request("https://api.bolna.ai"+p, headers={"Authorization": "Bearer "+env["BOLNA_API_KEY"], "User-Agent": "test-log/1.0"})
    return json.load(urllib.request.urlopen(r, timeout=30))
writes, voice = [], []
for f in ["agent_id.txt", "agent_id_staging.txt"]:
    agent, page, seen = (root/"agent"/f).read_text().strip(), 1, set()
    while True:
        d = get(f"/v2/agent/{agent}/executions?page_size=50&page_number={page}")
        new = [x for x in d["data"] if x["id"] not in seen]
        if not new: break
        for x in new:
            seen.add(x["id"])
            try: dbg = get(f"/executions/{x['id']}/debug")
            except Exception as e: print("no log", x["id"], e); continue
            is_voice = x.get("provider") != "websocket"
            if is_voice:
                turns = (dbg.get("progression") or {}).get("turns") or []
                lat = [t["asr_end_to_user_end_ms"]+t.get("llm_start_to_asr_end_ms", 0)+t.get("tts_start_to_llm_start_ms", 0)+t.get("agent_speech_to_tts_start_ms", 0)
                       for t in turns if "asr_end_to_user_end_ms" in t and "agent_speech_to_tts_start_ms" in t]
                voice.append((x["created_at"][11:19], x["id"], x.get("conversation_duration") or 0, x.get("total_cost") or 0, [round(v) for v in lat]))
            history = []
            for l in dbg.get("logs") or []:
                c, t, data = l["component"], l["type"], str(l["data"])
                if c in ("transcriber", "chat_message") and data: history.append(("USER", data))
                elif c == "llm" and t == "response" and data and not data.startswith("{"): history.append(("AGENT", data))
                elif c == "function_call" and t == "request":
                    if "amount" in data:
                        writes.append({"id": x["id"], "at": x["created_at"][11:19], "kind": "voice" if is_voice else "chat", "staging": "staging" in f,
                                       "args": data[:120], "before": history[-4:]})
        if len(d["data"]) < 50: break
        page += 1
print("WRITES", len(writes))
for i, w in enumerate(sorted(writes, key=lambda w: w["at"]), 1):
    print(f"\n{i}. {w['at']} {w['kind']}{' staging' if w['staging'] else ''} {w['id']}\n   {w['args']}")
    for who, s in w["before"]: print(f"   {who}: {s[:130]}")
print("\nVOICE")
for v in sorted(voice): print(v)
(root/"logs/audit.json").write_text(json.dumps({"writes": writes, "voice": voice}, ensure_ascii=False))

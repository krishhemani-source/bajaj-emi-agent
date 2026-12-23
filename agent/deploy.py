#!/usr/bin/env python3
"""Create or update the Bolna agent from config.json, prompt.md and tools/.
--test16 makes a separate copy whose tools use a wrong class key."""
import json, pathlib, sys, urllib.error, urllib.request

HERE = pathlib.Path(__file__).parent
env = dict(l.split("=", 1) for l in (HERE.parent / ".env").read_text().splitlines() if "=" in l and not l.startswith("#"))
env = {k.strip(): v.strip().strip('"') for k, v in env.items()}
test16 = "--test16" in sys.argv
staging = "--staging" in sys.argv
if test16:
    env["BAJAJ_API_KEY"] = "wrong-key-for-test-16"
if not env.get("BOLNA_API_KEY"):
    sys.exit("BOLNA_API_KEY is empty in .env")


def api(method, path, body=None):
    req = urllib.request.Request("https://api.bolna.ai" + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + env["BOLNA_API_KEY"],
                                          "Content-Type": "application/json", "User-Agent": "agent-deploy/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        sys.exit(f"{method} {path} -> {e.code}: {e.read().decode()[:1500]}")


def fill(text):
    for k, v in env.items():
        text = text.replace("${%s}" % k, v)
    return text


cfg = json.loads((HERE / "config.json").read_text())
tools, params = [], {}
for f in sorted((HERE / "tools").glob("*.json")):
    if f.stem == "transfer_call" and not env.get("TRANSFER_NUMBER"):
        print("REMINDER: TRANSFER_NUMBER is empty, so the Transfer Call tool is NOT attached.")
        continue
    t = json.loads(fill(f.read_text()))
    params[t["name"]] = t.pop("value")
    tools.append(t)

if any(x["name"] == "transfer_call" for x in tools):
    handoff = ("Call channel: {channel}. If the channel is web: never call transfer_call; say \"I can't transfer a web call, so a colleague will need to help you. Goodbye.\" (in Hindi if they speak Hindi) and call end_call.\n"
               "On any other channel: call the transfer tool at once. Do not say you are connecting them: the tool speaks that line itself. No arguing, no pressure, no payment question.\n"
               "If the tool fails: say \"I could not connect you from this call. A colleague will need to help you. Goodbye.\" Never say a transfer happened. Do not promise a callback.")
else:
    handoff = ("YOU CANNOT CONNECT OR TRANSFER THIS CALL. This overrides every other line about offering a human: never offer to connect, never ask if they want a colleague, never say you are connecting, never ask them to hold.\n"
               "Say one kind sentence, then that a colleague needs to handle this and you cannot connect them from this call, and end. No arguing, no payment question, no callback promise.")
body = {
    "agent_config": {
        "agent_name": cfg["agent_name"] + (" (test 16, wrong key)" if test16 else " (staging)" if staging else ""),
        "agent_welcome_message": cfg["welcome"],
        "tasks": [{
            "task_type": "conversation",
            "toolchain": {"execution": "parallel", "pipelines": [["transcriber", "llm", "synthesizer"]]},
            "tools_config": {
                "llm_agent": cfg["llm_agent"], "transcriber": cfg["transcriber"], "synthesizer": cfg["synthesizer"],
                "input": {"provider": "plivo", "format": "wav"}, "output": {"provider": "plivo", "format": "wav"},
                "api_tools": {"tools": tools, "tools_params": params},
                "multilingual_config": {"enabled": True, "active_language": "en",
                                        "languages": {"en": {"synthesizer": cfg["synthesizer"]}, "hi": cfg["hindi"]}},
            },
            "task_config": cfg["task_config"],
        }],
    },
    "agent_prompts": {"task_1": {"system_prompt": (HERE / "prompt.md").read_text().replace("[[HANDOFF]]", handoff.replace("{channel}", "web") if "--web-test" in sys.argv else handoff)}},
}

idfile = HERE / ("agent_id_test16.txt" if test16 else "agent_id_staging.txt" if staging else "agent_id.txt")
if idfile.exists():
    agent_id = idfile.read_text().strip()
    api("PUT", f"/v2/agent/{agent_id}", body)
    print("updated", agent_id)
else:
    agent_id = api("POST", "/v2/agent", body)["agent_id"]
    idfile.write_text(agent_id + "\n")
    print("created", agent_id)

ex, marker = cfg["extractions"], HERE / "extractions_done.json"
if not test16 and not staging and not marker.exists():
    cat = api("POST", f"/agent/{agent_id}/extraction-categories", {"name": ex["category"], "model": ex["model"]})
    for name, question in ex["fields"].items():
        api("POST", "/dispositions/", {"agent_id": agent_id, "category_id": cat["id"], "name": name,
                                       "question": question, "is_subjective": True, "is_objective": False})
    marker.write_text(json.dumps({"category_id": cat["id"], "fields": list(ex["fields"])}))
    print("extractions added:", ", ".join(ex["fields"]))

got = api("GET", f"/v2/agent/{agent_id}")
task = got.get("tasks", got.get("agent_config", {}).get("tasks"))[0]
saved = task["tools_config"].get("api_tools") or {}
print("tools saved:", [t.get("name") for t in saved.get("tools", [])])
print("params saved:", list((saved.get("tools_params") or {}).keys()))

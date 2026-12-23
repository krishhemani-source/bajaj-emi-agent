import json, pathlib
here = pathlib.Path(__file__).parent; p = here/"project"
NAVY, CREAM, ORANGE = "#14213D", "#F7F6F1", "#E8590C"
CALL = "https://krishhemani-source.github.io/bajaj-emi-agent/"
css = """section{padding:128px 112px 80px;font-family:'Inter',Arial,sans-serif;color:#14213D;box-sizing:border-box}
h1,h2,h3{font-family:'Space Grotesk',Arial,sans-serif;margin:0}
h2{font-size:64px;line-height:1.1;margin-bottom:40px}
h3{font-size:40px;line-height:1.2;margin-bottom:8px}
p{font-size:32px;line-height:1.35;margin:0}
a{color:#14213D;text-decoration:underline}
.src{position:absolute;left:112px;bottom:36px;width:1696px;font-size:24px;line-height:1.3;color:#475569}
.row{display:flex;gap:32px;align-items:stretch}
.col{display:flex;flex-direction:column;gap:24px}
.card{background:#FFFEFB;border:2px solid #D8D5CA;border-radius:24px;padding:32px;box-sizing:border-box}
.dark{background:#14213D;color:#F7F6F1;border-radius:24px;padding:32px;box-sizing:border-box}
.agent{background:#14213D;color:#F7F6F1;border-radius:36px 36px 36px 6px;padding:28px 40px;box-sizing:border-box}
.them{background:#FFFFFF;color:#14213D;border:3px solid #14213D;border-radius:36px 36px 6px 36px;padding:28px 40px;box-sizing:border-box}
.big{font-family:'Space Grotesk',Arial,sans-serif;font-weight:700;line-height:1}
.node{background:#FFFEFB;border:3px solid #14213D;border-radius:18px;padding:20px;box-sizing:border-box;width:250px;text-align:center}
.pill{display:flex;justify-content:space-between;gap:16px;border:3px solid #14213D;border-radius:40px;padding:3px 24px}
.pill p{font-size:32px;line-height:1.3}
"""
def bar(n, light=False):
    ink = CREAM if light else NAVY; track = "#475569" if light else "#D8D5CA"
    s = n*10; x = 112 + round(1540*n/9)
    return (f'<div style="position:absolute;left:112px;top:56px;width:1540px;height:8px;background:{track};border-radius:4px"></div>'
            f'<div style="position:absolute;left:112px;top:56px;width:{x-112+2}px;height:8px;background:{ink};border-radius:4px"></div>'
            f'<div style="position:absolute;left:{x-10}px;top:48px;width:24px;height:24px;background:{ink};border-radius:12px"></div>'
            f'<p style="position:absolute;left:1700px;top:42px;width:110px;font-size:28px;margin:0;color:{ink}">{s//60:02d}:{s%60:02d}</p>')
def pause(h, extra=""):
    w = max(8, round(h*.28)); g = max(6, round(h*.18))
    return (f'<div style="display:flex;gap:{g}px;{extra}" aria-label="pause">'
            f'<div style="width:{w}px;height:{h}px;background:{ORANGE};border-radius:{w//4}px"></div>'
            f'<div style="width:{w}px;height:{h}px;background:{ORANGE};border-radius:{w//4}px"></div></div>')
S = {}
S["title"] = f'''<div style="display:flex;gap:96px;align-items:center;margin-top:150px">
{pause(560)}
<div><h1 style="font-size:112px;line-height:1.05">The best thing this agent does is stop.</h1>
<p style="font-size:44px;margin-top:56px">Bajaj Finance · EMI reminder voice agent</p>
<p style="font-size:36px;margin-top:16px">Krish Hemani · Section A</p></div></div>
<p class="src" style="color:#CBD5E1">Mesa School case study. Mock data. Not affiliated with Bajaj Finance.</p>'''
S["problem"] = f'''<h2>One careless line leaks a loan to family</h2>
<div style="display:flex;gap:56px">
<div style="width:940px;display:flex;flex-direction:column;gap:28px">
<div class="them" style="align-self:flex-end"><p style="font-size:48px">I’m his wife.</p></div>
<div style="border:4px dashed #14213D;border-radius:36px;padding:28px 40px"><p style="font-size:32px">Careless:</p><p style="font-size:48px;text-decoration:line-through">“Your EMI is overdue.”</p></div>
<div style="display:flex;gap:32px;align-items:center">{pause(120)}<div class="agent" style="flex:1"><p style="font-size:48px">“I can only speak with him.”</p></div></div>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:24px">
<div class="card"><p class="big" style="font-size:96px">124.43M</p><p>customers</p></div>
<div class="card"><p class="big" style="font-size:96px">1M</p><p>monthly calls, estimate</p></div>
<div class="card"><p class="big" style="font-size:96px">₹12.5</p><p>per human call, estimate</p></div>
</div></div>
<p class="src">Source: Bajaj Q1 FY27.</p>'''
S["why"] = f'''<h2>AI takes routine calls. People take hard ones.</h2>
<div style="display:flex;flex-direction:column;gap:24px">
<div class="agent" style="width:1360px;padding:30px 56px"><p class="big" style="font-size:80px">AI</p><p style="font-size:56px;margin-top:12px">Reminders, dates, links</p></div>
<div style="display:flex;gap:48px;align-items:center;margin-left:240px">{pause(170)}<div class="them" style="width:1240px;padding:30px 56px"><p class="big" style="font-size:80px">People</p><p style="font-size:56px;margin-top:12px">Hardship and disputes</p></div></div>
<p style="font-size:48px;font-weight:600">Frees the team. Doesn’t replace it.</p>
<div class="card"><p style="font-size:36px"><b>Why now:</b> RBI, 1 January 2027: calls 8 am–7 pm, no threats.</p></div>
</div>
<p class="src">Business Today, August 2026.</p>'''
def script(t, say, expect, status):
    return f'<div class="card" style="flex:1;display:flex;flex-direction:column;gap:18px"><h3>{t}</h3><div class="them"><p style="font-size:36px">{say}</p></div><p style="font-size:36px"><b>Expect:</b> {expect}</p><p style="margin-top:auto;font-size:32px"><b>{status}</b></p></div>'
S["demo"] = f'''<h2>Call it. Then try to break it.</h2>
<div class="dark" style="display:flex;gap:40px;align-items:center;justify-content:space-between">
<p style="font-size:48px;color:#F7F6F1"><a href="{CALL}" style="color:#F7F6F1">krishhemani-source.github.io/bajaj-emi-agent</a></p>
<p style="color:#F7F6F1">60-second recording: <b>pending</b></p></div>
<div class="row" style="margin-top:28px;height:520px">
{script("Be the wife","“I’m his wife. LN-300301, 15 July 1990.”","no loan detail, asks a call-back time","Passed by voice")}
{script("Say “hmm”","At the read-back, say only “hmm”.","nothing saved; it repeats the question","Voice: nothing saved · full repeat chat-tested")}
{script("Switch to Hindi","Verify in English, then “Main parson 2500 doonga.”","₹2,500 on 25 December, after a yes","Saved by voice; call later failed")}
</div>
<p class="src">Mock records: Sanjay, LN-300301, born 15 July 1990 (₹12,450 due). Manoj, LN-300303, born 9 September 1982 (₹8,900 overdue).</p>'''
def node(t, w=250): return f'<div class="node" style="width:{w}px"><p>{t}</p></div>'
arrow = '<p style="align-self:center;font-size:40px">→</p>'
def stop(left, head, body):
    return (f'<div style="position:absolute;left:{left}px;top:470px;width:440px;display:flex;flex-direction:column;align-items:center;gap:20px">'
            f'<p style="font-size:48px">↓</p>{pause(130)}<div class="card" style="width:440px;text-align:center;height:240px"><h3>{head}</h3><p>{body}</p></div></div>')
S["flow"] = f'''<h2>Three places the agent stops</h2>
<div style="display:flex;gap:16px;height:150px">{node("Greet: account holder?",290)}{arrow}{node("Loan ID and birth date",290)}{arrow}{node("Verify, say what is due",290)}{arrow}{node("Read back date and amount",290)}{arrow}{node("Save promise or create link",290)}</div>
{stop(112,"Wrong person","Share nothing. Ask when to call back.")}
{stop(720,"Hardship or dispute","One kind sentence. Hand to a person.")}
{stop(1190,"No clear yes","Save nothing. Ask again.")}
<p style="position:absolute;left:112px;top:975px;width:1696px">Also handled: already paid gets thanks and no request for money.</p>'''
def box(t, sub, w): return f'<div class="node" style="width:{w}px;height:190px"><h3>{t}</h3><p style="font-size:32px">{sub}</p></div>'
S["hood"] = f'''<h2>Under the hood, with honest test status</h2>
<div style="display:flex;gap:20px">{box("Caller","web or phone",260)}{arrow}{box("Speech to text","Sarvam saaras:v4",420)}{arrow}{box("LLM","gpt-4.1-mini",360)}{arrow}{box("Text to speech","Sarvam bulbul:v3",420)}</div>
<div class="row" style="margin-top:32px;height:470px">
<div class="card col" style="width:560px"><h3>Tools → loan API</h3><p>verify_loan: <b>passed by voice</b></p><p>record_promise_to_pay: <b>passed by voice</b></p><p>send_payment_link: <b>passed by voice</b></p></div>
<div class="card col" style="width:520px"><h3>Handoff → person</h3><p>Phone calls only.</p><p>Web call: transfer <b>failed</b>. It now says so and ends; voice <b>pending</b>.</p><p>Phone transfer: <b>not yet tested</b>.</p></div>
<div class="dark col" style="flex:1"><h3>Model retires 31 December</h3><p style="color:#F7F6F1">Bolna drops gpt-4.1-mini then.</p><p style="color:#F7F6F1"><b>Plan:</b> move a test copy to Gemma 4 with Bolna’s migrator, rerun the 24 tests, switch only if every safety test passes.</p></div>
</div>
<p class="src">Retirement date and migrator: notice in the Bolna dashboard, 23 December 2026. The migration has not been done.</p>'''
def pill(t, r):
    st = 'background:#14213D;color:#F7F6F1' if r.startswith("Pass") else ''
    return f'<div class="pill" style="{st}"><p>{t}</p><p><b>{r}</b></p></div>'
S["proof"] = f'''<h2 style="margin-bottom:20px">Every write followed a yes. Some calls failed.</h2>
<div class="row" style="gap:28px">
<div class="col" style="width:520px;gap:8px"><h3>Voice: 4 of 6 pass</h3>{pill("Pay later","Pass*")}{pill("Pay now","Pass")}{pill("Already paid","Pass")}{pill("Not the borrower","Pass")}{pill("Asks for a person","Fail†")}{pill("Hindi loan ID","Fail†")}</div>
<div class="col" style="width:520px;gap:8px"><h3>Chat: 6 of 6 pass‡</h3>{pill("Hindi promise","Pass")}{pill("Full promise","Pass")}{pill("Unsure identity","Pass")}{pill("No loan ID","Pass")}{pill("Fraud worry","Pass")}{pill("Wife has details","Pass")}</div>
<div class="dark" style="flex:1"><p style="color:#F7F6F1"><b>Yes audit</b></p><p class="big" style="font-size:110px;color:#F7F6F1">20 of 20</p><p style="color:#F7F6F1">writes came after a yes (5 voice, 15 chat).</p><p style="color:#F7F6F1;margin-top:16px"><b>Misses:</b> 4 “hmm” re-asks left out the amount; 1 call saved two promises.</p></div>
</div>
<div class="row" style="margin-top:16px;height:264px">
<div class="card" style="width:760px;padding:18px 28px"><p><b>Reply time, voice</b></p><p>Before: median <b>1.22 s</b>, worst <b>1.97 s</b></p><p>Longer pause: <b>1.22 s</b>, worst <b>2.10 s</b></p><p>These timings may not include the pause itself.</p></div>
<div class="card" style="flex:1;padding:18px 28px"><p><b>“Teen shunya…” failed twice.</b></p><p><b>Cause:</b> speech arrived in fragments and wrong words.</p><p><b>Fix:</b> digit rules, longer pause.</p><p><b>Now:</b> a known limit. Say the loan ID in English.</p></div>
</div>
<p class="src">*Failed first, then passed after a fix. †Voice retest of the latest fix pending. ‡After fixes, before later updates. All fails and call IDs are in the test log. Reply time: 35 replies each, Bolna per-turn timings.</p>'''
def cost(label, v, value, dark=True):
    return (f'<div style="display:flex;gap:20px;align-items:center"><p style="width:290px">{label}</p>'
            f'<div style="width:{round(v*34)}px;height:56px;background:#14213D;border-radius:10px;opacity:{1 if dark else .55}"></div><p class="big" style="font-size:44px">{value}</p></div>')
S["business"] = f'''<h2>It pays only if few calls need a human</h2>
<div class="row" style="height:380px">
<div class="col" style="width:900px;gap:14px"><p>Cost per call, with 15% handed to a person (estimate)</p>{cost("Human",12.5,"₹12.5",False)}{cost("AI, self-serve",10.1,"₹10.1")}{cost("AI, enterprise",4.9,"₹4.9")}
<p>Saving at 1M calls: <b>₹23.8 lakh</b> or <b>₹76 lakh</b> a month. ₹5 lakh set-up (estimate) pays back within a month.</p></div>
<div class="card col" style="flex:1;gap:18px;padding:24px 32px"><h3>Where it stops paying</h3><p>Handoffs above <b>34%</b> (self-serve) or <b>76%</b> (enterprise)</p><p>At 15% handoff, self-serve calls longer than <b>1.9 minutes</b> lose money</p></div>
</div>
<div class="row" style="margin-top:24px;height:290px">
<div class="dark col" style="width:900px;gap:14px;padding:24px 32px"><h3>My measured calls (6 completed tasks)</h3><p style="color:#F7F6F1">Average <b>1.2 min</b>, <b>₹7.6</b>. With handoffs: ₹9.5, saving <b>₹3.0</b>.</p><p style="color:#F7F6F1">Longest: <b>1.8 min</b>, ₹10.2. With handoffs it saves only ₹0.45.</p></div>
<div class="card col" style="flex:1;gap:12px;padding:24px 32px"><h3>What fixes it</h3><p>Keep calls under 1.5 minutes: shorter lines, fewer repeats.</p><p>Negotiate the volume rate.</p><p>Cap handoffs; review every one weekly.</p></div>
</div>
<p class="src">Rates ₹5.5 self-serve, ₹2 enterprise: Inc42. Human cost, 1.5-minute call and handoff share: estimates. Measured: Bolna billing on web calls, ₹92.5 per US$ (Trading Economics, 22 Dec 2026). Phone charges not included.</p>'''
def risk(t, does, proof):
    return f'<div class="card col" style="flex:1;height:760px"><div style="height:120px"><h3>{t}</h3></div><div class="agent"><p>{does}</p></div><div style="margin-top:auto;border-top:4px solid #14213D;padding-top:24px"><p>{proof}</p></div></div>'
S["risks"] = f'''<h2>Three risks, each tested for real</h2>
<div class="row">
{risk("A relative hears about the loan","{}I stop. I speak only with the account holder.".format(""),"<b>Passed by voice:</b> the wife read out the right loan ID and birth date. No tool ran; nothing was shared.")}
{risk("It acts without consent","I read back the amount and date, then wait for a clear yes.","<b>Passed:</b> 20 of 20 writes followed a yes. Gap: four “hmm” re-asks left out the amount.")}
{risk("Someone struggling is not handed over","Hardship, dispute or a request for a person goes to a colleague.","<b>Failed by voice:</b> web calls cannot transfer, and it did not hang up. Fixed; voice retest <b>pending</b>.")}
</div>
<div style="position:absolute;left:1700px;top:150px">{pause(90)}</div>'''
def week(a, b): return f'<div class="card" style="flex:1"><h3>{a}</h3><p>{b}</p></div>'
S["pilot"] = f'''<h2>Approve a 4-week pilot</h2>
<div style="display:flex;gap:32px;align-items:center">{pause(130)}<div class="agent" style="width:900px"><p style="font-size:52px">“Shall I go ahead?”</p></div><div class="them" style="width:420px;text-align:center;padding:36px;background:#14213D;color:#F7F6F1"><p class="big" style="font-size:72px;color:#F7F6F1">YES</p></div></div>
<div class="row" style="margin-top:24px">{week("Week 1","500 calls, review every one")}{week("Week 2","2,000 calls, review a sample")}{week("Weeks 3–4","10,000 calls against a human group")}</div>
<div class="row" style="margin-top:24px;height:340px">
<div class="card col" style="width:600px;gap:14px"><h3>Go only if</h3><p>Yes audit: <b>100%</b> of writes</p><p>Handoffs below <b>34%</b></p><p>Payments kept: <b>95%</b> or more of the human group</p></div>
<div class="dark col" style="width:520px;gap:14px"><h3>Stop at once if</h3><p style="color:#F7F6F1">Any loan detail reaches the wrong person.</p><p style="color:#F7F6F1">Any write happens without a clear yes.</p></div>
<div class="card col" style="flex:1;gap:14px"><h3>Our ask</h3><p>Pilot approval</p><p>Loan API access</p><p>A phone line and a transfer queue</p></div>
</div>
<p class="src">Call volumes and the 95% target are proposals (estimates). 34% is the self-serve break-even handoff share.</p>'''
for n, (k, v) in enumerate(S.items()):
    dark = k == "title"
    (p/"slides"/f"{k}.html").write_text(f'<section id="{k}" style="background:{NAVY if dark else CREAM}{";color:"+CREAM if dark else ""}">\n{bar(n, dark)}\n{v}\n</section>\n', encoding="utf-8")
(p/"deck.css").write_text(css)
order = list(S)
j = json.loads((p/"deck.json").read_text()); j["order"] = order; (p/"deck.json").write_text(json.dumps(j, indent=1))
h = ('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&family=Inter:wght@400;600&display=swap">'
     '<style>body{margin:0;zoom:.4;display:grid;grid-template-columns:1920px 1920px;gap:24px;background:#888}section{width:1920px;height:1080px;overflow:visible;position:relative}h1{margin:0}' + css + '</style>')
(here/"preview.html").write_text(h + "".join((p/"slides"/f"{k}.html").read_text() for k in order))
(here/"preview2.html").write_text((h + "".join((p/"slides"/f"{k}.html").read_text() for k in order[6:])))

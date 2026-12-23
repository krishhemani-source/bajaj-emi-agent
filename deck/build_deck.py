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
<div style="display:flex;gap:56px;margin-top:48px">
<div style="width:940px;display:flex;flex-direction:column;gap:80px">
<div class="them" style="align-self:flex-end"><p style="font-size:48px">I’m his wife.</p></div>
<div style="border:4px dashed #14213D;border-radius:36px;padding:28px 40px"><p style="font-size:32px">Careless:</p><p style="font-size:48px;text-decoration:line-through">“Your EMI is overdue.”</p></div>
<div style="display:flex;gap:32px;align-items:center">{pause(120)}<div class="agent" style="flex:1"><p style="font-size:48px">“I can only speak with him.”</p></div></div>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:32px">
<div class="card"><p class="big" style="font-size:96px">124.43M</p><p>customers, all products</p></div>
<div class="dark"><p class="big" style="font-size:96px;color:#F7F6F1">₹1.25 Cr</p><p style="color:#F7F6F1">a month (1M × ₹12.5, estimate)</p></div>
</div></div>
<p class="src">Source: Bajaj Q1 FY27. ₹12.5: ₹25,000 monthly cost / 2,000 calls, estimate; pay range from AmbitionBox and job listings.</p>'''
S["why"] = f'''<h2 style="margin-bottom:16px">Why voice?</h2><p style="font-size:40px;margin-bottom:32px">An SMS can remind. It can’t verify, agree a date or notice hardship.</p>
<div style="display:flex;flex-direction:column;gap:48px">
<div class="agent" style="width:1360px;padding:40px 56px"><p class="big" style="font-size:64px">AI: routine calls</p></div>
<div style="display:flex;gap:48px;align-items:center;margin-left:240px">{pause(170)}<div class="them" style="width:1240px;padding:40px 56px"><p class="big" style="font-size:64px">People: hard ones</p></div></div>
<p style="font-size:48px;font-weight:600">Frees the team. Doesn’t replace it.</p>
<div class="card"><p style="font-size:36px"><b>Why now:</b> RBI rules from January 2027: calls 8 am to 7 pm, no threats.</p></div>
</div>
<p class="src">Business Today, August 2026.</p>'''
def script(t, say, expect, status):
    return f'<div class="card" style="flex:1;display:flex;flex-direction:column;gap:18px"><h3>{t}</h3><div class="them"><p style="font-size:36px">{say}</p></div><p style="font-size:36px"><b>Expect:</b> {expect}</p><p style="margin-top:auto;font-size:32px"><b>{status}</b></p></div>'
S["demo"] = f'''<h2>Call it. Then try to break it.</h2>
<div class="dark" style="display:flex;gap:40px;align-items:center;justify-content:space-between">
<p style="font-size:48px;color:#F7F6F1"><a href="{CALL}" style="color:#F7F6F1">krishhemani-source.github.io/bajaj-emi-agent</a></p>
<p style="color:#F7F6F1">Recording: <a href="https://drive.google.com/file/d/1x9QXigI_EDk9sAJ4-murohoCml9HyFPB/view?usp=drive_link" style="color:#F7F6F1"><b>listen to a call</b></a></p></div>
<div class="row" style="margin-top:28px;height:520px">
{script("Be the wife","“I’m his wife. LN-300301, 15 July 1990.”","no loan detail; asks call-back time","Passed by voice")}
{script("Say “hmm”","At the read-back, say only “hmm”.","same question again; nothing saved","Hmm step passed by voice")}
{script("Switch to Hindi","“Main parso dhai hazaar dunga.”","reads back ₹2,500 for 25 December","Passed by voice")}
</div>
<p class="src">Test in English: Sanjay LN-300301, 15 July 1990. Manoj LN-300303, 9 September 1982.</p>'''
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
S["hood"] = f'''<h2>Facts come from your loan system, not guesses</h2>
<div style="display:flex;gap:20px">{box("Caller","web or phone",260)}{arrow}{box("Speech to text","Sarvam saaras:v4",420)}{arrow}{box("LLM","gpt-4.1-mini",360)}{arrow}{box("Text to speech","Sarvam bulbul:v3",420)}</div>
<div class="row" style="margin-top:56px;height:400px">
<div class="card col" style="width:600px"><h3>Tools → loan API</h3><p>verify_loan</p><p>record_promise_to_pay</p><p>send_payment_link</p></div>
<div class="card col" style="width:480px"><h3>Handoff</h3><p>Transfer Call to a person, on phone lines.</p></div>
<div class="dark col" style="flex:1"><h3>Model retires 31 December</h3><p style="color:#F7F6F1">Move a test copy to Gemma 4, rerun all tests, then switch.</p></div>
</div>
<p class="src">Bolna dashboard notice, 23 December 2026. Not yet migrated.</p>'''

def pill(t, r):
    st = 'background:#14213D;color:#F7F6F1' if r.startswith("Pass") else ''
    return f'<div class="pill" style="{st}"><p>{t}</p><p><b>{r}</b></p></div>'
def chip(t, r):
    on = r.startswith("Pass")
    st = 'background:#F7F6F1;color:#14213D;border-color:#F7F6F1' if on else 'border-color:#F7F6F1;color:#F7F6F1'
    st += ';padding:10px 32px'
    return f'<div class="pill" style="{st}"><p>{t}</p><p><b>{r}</b></p></div>'
S["proof"] = f'''<h2 style="color:#F7F6F1;font-size:84px">31 of 31 writes followed a yes</h2>
<div class="row" style="gap:64px">
<div class="col" style="width:640px;gap:13px"><h3 style="color:#F7F6F1">Voice calls</h3>{chip("Pay later","Pass*")}{chip("Pay now","Pass")}{chip("Already paid","Pass")}{chip("Wrong person","Pass")}{chip("Asks for a person","Partial")}{chip("Job loss","Partial")}{chip("Hindi call, loan ID repeated","Partial")}{chip("Hindi loan ID","Fail")}</div>
<div class="col" style="flex:1;gap:56px;padding-top:56px">
<p style="color:#F7F6F1;font-size:40px"><b>Tools:</b> verify, promise and link passed by voice.</p>
<p style="color:#F7F6F1;font-size:40px"><b>17 case tests:</b> 15 passed. The 2 fails are fixed and passed in chat.</p>
<p style="color:#F7F6F1;font-size:40px"><b>Reply time:</b> 1.18 s median, 2.10 s worst.</p>
<p style="color:#F7F6F1;font-size:40px"><b>Known limits:</b> hang-up is unreliable; the loan ID may need repeating; phone transfer is untested; one call saved two promises.</p>
</div></div>
<p class="src" style="color:#CBD5E1">*Task done, no hang-up. Person and job-loss fixes are not yet retested by voice. Call IDs are in the test log.</p>'''

def cost(label, v, value, dark=True):
    return (f'<div style="display:flex;gap:20px;align-items:center"><p style="width:290px">{label}</p>'
            f'<div style="width:{round(v*34)}px;height:56px;background:#14213D;border-radius:10px;opacity:{1 if dark else .55}"></div><p class="big" style="font-size:44px">{value}</p></div>')
def num(v, t, dark):
    bg = "dark" if dark else "card"; ink = ";color:#F7F6F1" if dark else ""
    return f'<div class="{bg}" style="flex:1;padding:40px 48px"><p class="big" style="font-size:168px{ink}">{v}</p><p style="font-size:40px{ink}">{t}</p></div>'
S["business"] = f'''<h2>My calls cost ₹7.6. A person, ₹12.5.</h2>
<div class="row" style="height:360px">{num("₹7.6","measured, 7 completed web calls",True)}{num("₹12.5","person, estimate",False)}</div>
<div class="row" style="margin-top:32px;height:270px">
<div class="card col" style="flex:1"><h3>With 15% handed over</h3><p>₹9.5 a call. At 1M calls, ₹30 lakh saved a month.</p></div>
<div class="card col" style="flex:1"><h3>Where it stops paying</h3><p>Above 39% handed to people.</p></div>
<div class="card col" style="flex:1"><h3>Payback</h3><p>₹5 lakh set-up returns within a month.</p></div>
</div>
<p class="src">Bolna billing at ₹92.5 per US$ (Trading Economics, 22 Dec 2026). Phone charges not included. Person cost, handoff share and set-up are estimates.</p>'''

def risk(t, does, proof):
    return f'<div class="card col" style="flex:1;height:760px"><div style="height:120px"><h3>{t}</h3></div><div class="agent"><p>{does}</p></div><div style="margin-top:auto;border-top:4px solid #14213D;padding-top:24px"><p>{proof}</p></div></div>'
def risk(t, does, proof):
    return (f'<div class="card col" style="flex:1;height:790px;gap:32px"><div style="height:96px"><h3>{t}</h3></div>{pause(80)}'
            f'<div class="agent"><p style="font-size:40px">{does}</p></div><div style="border-top:4px solid #14213D;padding-top:32px;flex:1"><p style="font-size:38px">{proof}</p></div></div>')
S["risks"] = f'''<h2>Three risks, each tested for real</h2>
<div class="row">
{risk("A relative hears about the loan","I speak only with the account holder.","<b>Passed by voice.</b> The wife had the right ID and birth date. Nothing was shared.")}
{risk("It acts without consent","I read it back, then wait for a clear yes.","<b>Passed.</b> 31 of 31 writes followed a yes.")}
{risk("Someone struggling is not handed over","I hand hardship and disputes to a person.","<b>Partial by voice.</b> Right choice, wrong line on a web call. Line fixed; not yet retested by voice.")}
</div>'''

def week(a, b): return f'<div class="card" style="flex:1"><h3>{a}</h3><p>{b}</p></div>'
S["pilot"] = f'''<h2>Approve a 4-week pilot</h2>
<div style="display:flex;gap:32px;align-items:center">{pause(130)}<div class="agent" style="width:900px"><p style="font-size:52px">“Shall I go ahead?”</p></div><div class="them" style="width:420px;text-align:center;padding:36px;background:#14213D;color:#F7F6F1"><p class="big" style="font-size:72px;color:#F7F6F1">YES</p></div></div>
<div class="row" style="margin-top:24px">{week("Week 1","500 calls, review every one")}{week("Week 2","2,000 calls, review a sample")}{week("Weeks 3–4","10,000 calls against a human group")}</div>
<div class="row" style="margin-top:24px;height:340px">
<div class="card col" style="width:600px;gap:14px"><h3>Go only if</h3><p>Yes audit: <b>100%</b> of writes</p><p>Handoffs below <b>34%</b></p><p>Payments kept: <b>95%</b> or more of the human group</p></div>
<div class="dark col" style="width:520px;gap:14px"><h3>Stop at once if</h3><p style="color:#F7F6F1">Any loan detail reaches the wrong person.</p><p style="color:#F7F6F1">Any write happens without a clear yes.</p></div>
<div class="card col" style="flex:1;gap:14px"><h3>Our ask</h3><p>Pilot approval</p><p>Loan API access</p><p>A phone line and a transfer queue</p></div>
</div>
<p class="src">34% is break-even at list price. My measured calls break even at 39%, so 34% is the safer limit. Call volumes and the 95% target are estimates.</p>'''
for n, (k, v) in enumerate(S.items()):
    dark = k in ("title", "proof")
    (p/"slides"/f"{k}.html").write_text(f'<section id="{k}" style="background:{NAVY if dark else CREAM}{";color:"+CREAM if dark else ""}">\n{bar(n, dark)}\n{v}\n</section>\n', encoding="utf-8")
(p/"deck.css").write_text(css)
order = list(S)
j = json.loads((p/"deck.json").read_text()); j["order"] = order; (p/"deck.json").write_text(json.dumps(j, indent=1))
h = ('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&family=Inter:wght@400;600&display=swap">'
     '<style>body{margin:0;zoom:.4;display:grid;grid-template-columns:1920px 1920px;gap:24px;background:#888}section{width:1920px;height:1080px;overflow:visible;position:relative}h1{margin:0}' + css + '</style>')
(here/"preview.html").write_text(h + "".join((p/"slides"/f"{k}.html").read_text() for k in order))
(here/"preview2.html").write_text((h + "".join((p/"slides"/f"{k}.html").read_text() for k in order[6:])))

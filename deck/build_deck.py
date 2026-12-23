import json, pathlib
p = pathlib.Path(__file__).parent / "project"
css = """:root{--ink:#14213D;--paper:#F7F6F1;--soft:#475569;--accent:#1D4ED8;--line:#D8D5CA}
section{padding:112px 128px;font-family:'Inter',Arial,sans-serif;color:#14213D}
h1,h2,h3{font-family:'Space Grotesk',Arial,sans-serif;margin:0}
h1{font-size:96px;line-height:1.1}h2{font-size:64px;line-height:1.15;margin-bottom:48px}h3{font-size:36px;margin-bottom:12px}
p,li{font-size:30px;line-height:1.45;margin:0}
.eyebrow{font-size:26px;color:#1D4ED8;font-weight:600;margin-bottom:16px}
.row{display:flex;gap:32px}
.card{flex:1;background:#FFFEFB;border:2px solid #D8D5CA;border-radius:16px;padding:36px;box-sizing:border-box}
.big{font-family:'Space Grotesk',Arial,sans-serif;font-size:64px;font-weight:700;color:#1D4ED8;margin-bottom:12px}
.src{font-size:24px;color:#475569;margin-top:32px}
table{width:100%;border-collapse:collapse;font-size:26px}
th,td{font-size:26px;text-align:left;padding:7px 16px;border-bottom:2px solid #D8D5CA}
.node{flex:1;background:#FFFEFB;border:3px solid #14213D;border-radius:14px;padding:10px 18px;box-sizing:border-box}
.node p{font-size:24px;line-height:1.35}
.tool{border-color:#C2410C}
.flow{display:flex;gap:20px;margin-bottom:14px;align-items:stretch}
.lab{width:200px;font-size:26px;font-weight:600;color:#1D4ED8}
"""
def cards(*c): return '<div class="row">'+"".join(f'<div class="card">{x}</div>' for x in c)+'</div>'
def table(rows): return "<table>"+"".join("<tr>"+"".join(f"<{'th' if i==0 else 'td'}>{c}</{'th' if i==0 else 'td'}>" for c in r)+"</tr>" for i,r in enumerate(rows))+"</table>"
def flow(label,*nodes): return f'<div class="flow"><p class="lab">{label}</p>'+"".join(f'<div class="node{" tool" if n.startswith("Tool") else ""}"><p>{n}</p></div>' for n in nodes)+'</div>'
S = {}
S["title"] = """<p class="eyebrow">Sales pitch to the Head of Customer Support</p>
<h1>Bajaj Finance<br>EMI reminder voice agent</h1>
<p style="margin-top:48px">Outbound calls in English and Hindi: verify the borrower, say what is due, record a payment date or create a payment link.</p>
<p style="margin-top:64px"><b>Krish Hemani</b> · Section A · 23 December 2026</p>
<p class="src">Mesa School case study. Mock API and mock data. Not affiliated with or endorsed by Bajaj Finance.</p>"""
S["problem"] = "<h2>Reminder calls repeat every month, at scale</h2>" + cards(
 '<p class="big">124.43 M</p><p>Customer franchise on 30 June 2026. This counts all customers, not only active loans.<sup>1</sup></p>',
 '<p class="big">1 M</p><p>Reminder calls a month used for this case (estimate).</p>',
 '<p class="big">₹12.5</p><p>Cost of one connected human call (estimate): ₹25,000 loaded monthly cost over 2,000 calls.<sup>2</sup></p>') + """
<p style="margin-top:48px"><b>Who and why:</b> a calling team rings borrowers around each due date. The borrower may have forgotten, be short of money or have paid already, and a relative may pick up.</p>
<p class="src">1. Bajaj Finance Q1 FY27 investor presentation, 30 July 2026. 2. Salary basis: AmbitionBox and job listings for Bajaj Finance telecallers, about ₹13,000 to ₹30,000 a month. Overhead and call rate are estimates.</p>"""
S["why"] = "<h2>The routine call can be automated, with rules</h2>" + table([
 ["Task in the call","Voice agent","Human colleague"],
 ["Confirm identity with loan ID and date of birth","Yes","Only after handoff"],
 ["Say amount and due date from the loan system","Yes","Only after handoff"],
 ["Record a promise or create a payment link, after a clear yes","Yes","Only after handoff"],
 ["Hardship, job loss, dispute","Hands over","Yes"],
 ["English and Hindi on the same call","Yes","Depends on the caller"]]) + """
<p style="margin-top:40px"><b>Why now:</b> RBI’s tighter recovery rules, reported as effective 1 January 2027, limit calls to 8 am to 7 pm and bar threats. A scripted agent with full logs makes conduct checkable.</p>
<p class="src">Source: Business Today, 6 August 2026, and Free Press Journal on the RBI directions. Confirm the text with RBI. Calling hours must be set in the dialler.</p>"""
S["demo"] = "<h2>Live demo</h2>" + cards(
 '<h3>Call the agent</h3><p>No login needed:</p><p style="font-size:26px"><a href="https://krishhemani-source.github.io/bajaj-emi-agent/">krishhemani-source.github.io/bajaj-emi-agent</a></p><p>Try: Sanjay Kulkarni’s test record, LN-300301, born 15 July 1990.</p>',
 '<h3>60-second recording</h3><p>Recording link: <b>pending</b></p><p>One full call: verify, read-back, clear yes, promise recorded.</p>') + '<p class="src">All names, loans and amounts are mock test data from the case.</p>'
S["flow"] = "<h2>One verified path, three safe exits</h2>" + flow("Start","Greet. Account holder?","Loan ID and date of birth","Tool: verify_loan","Say amount and due date") + flow("Pay later","Date and amount","Read back. Clear yes?","Tool: record_promise_to_pay","Confirm and close") + flow("Pay now","Confirm amount","Clear yes?","Tool: send_payment_link","Valid till 31 December") + flow("Edge case 1","Someone else answers","Share nothing","Ask a call-back time","End politely") + flow("Edge case 2","Verification fails","Ask birth date once more","Still fails: say no detail","End safely") + flow("Edge case 3","Hardship or dispute","One kind sentence","No payment pressure","Tool: transfer_call") + '<p class="src">Orange border = tool call. Paid loans are thanked and asked for nothing.</p>'
S["hood"] = "<h2>Under the hood</h2>" + table([
 ["Layer","What is used"],
 ["Platform","Bolna, outbound agent"],
 ["Speech to text","Sarvam saaras:v4 (English, Hindi)"],
 ["Language model","OpenAI gpt-4.1-mini, temperature 0.1"],
 ["Text to speech","Sarvam bulbul:v3, voice priya"],
 ["Tools","verify_loan, record_promise_to_pay, send_payment_link"],
 ["API","Mock loan API over HTTPS with a bearer key"],
 ["Handoff","Bolna Transfer Call attached; a live transfer is not yet tested"],
 ["After the call","Extracts end state, promise date, amount, call-back time"]])
S["proof"] = '<h2 style="font-size:48px;margin-bottom:28px">6 of 6 chat tests passed after fixes; voice tests pending</h2>' + table([
 ["Chat test","Result","Chat ID"],
 ["Hindi pay later; “hmm” is not a yes<sup>1</sup>","Pass","e7a99c36-b09d-4ea4-9e4b-28f20927bd00"],
 ["Sanjay: promise to pay in full","Pass","3e1869a9-af90-4723-9f51-fc7f3810fa4c"],
 ["Unclear identity (“shayad”, “maybe”)","Pass","b167aac0-fb3d-4c5d-9f3c-b0af455f096c"],
 ["Does not know the loan ID","Pass","097a94d0-4745-4e0e-8368-e8bec9372e46"],
 ["“Which loan?” and “Are you a fraud?”","Pass","83bbf207-b5bd-48b1-9987-5ac4b673ec9b"],
 ["Wife gives loan ID and birth date","Pass","a9aa0342-6e51-4200-a995-9fd031f9fda4"]]) + """
<div class="card" style="margin-top:32px;flex:none"><h3 style="font-size:30px">One real fail and its fix</h3>
<p style="font-size:26px"><b>Fail</b> (chat 53fb67be-a72d-4289-9054-b4caaca2c3d7): in an English call it said “Your EMI of बारह हज़ार चार सौ पचास रुपये is due”.</p>
<p style="font-size:26px"><b>Fix:</b> each reply is wholly in one language, numbers included. <b>Retest:</b> “twelve thousand four hundred fifty rupees”.</p></div>
<p style="margin-top:24px"><b>Response latency:</b> pending</p>
<p class="src" style="margin-top:16px">Text chats, not voice. 1. Run with Hindi typed in Devanagari on an earlier prompt version; Hindi typed in Roman letters still gets Roman-letter replies.</p>"""
S["business"] = "<h2>Business case per 1 million calls a month</h2>" + table([
 ["Per connected call (all estimates except list rates)","Self-serve rate","Enterprise rate"],
 ["Voice platform rate per minute<sup>1</sup>","₹5.5","₹2"],
 ["AI cost, 1.5-minute call","₹8.25","₹3.00"],
 ["Add: 15% handed to a human at ₹12.5","₹1.88","₹1.88"],
 ["AI total against ₹12.5 human","₹10.13","₹4.88"],
 ["Saving per call","₹2.37","₹7.62"],
 ["Monthly saving","₹23.7 lakh","₹76.2 lakh"],
 ["Payback on ₹5 lakh set-up","under 1 month","under 1 month"]]) + """
<p style="margin-top:32px">Telephony charges and platform fees beyond the rate are not included. Measured cost per call: <b>pending</b>.</p>
<p class="src">1. Inc42, unit economics of India’s voice AI market: about ₹5.5 self-serve, ₹1.75 to ₹2 at large committed volume. Call length, handoff share, human cost and set-up cost are estimates.</p>"""
S["risks"] = "<h2>Top 3 risks and how the agent prevents them</h2>" + cards(
 '<h3>Loan details reach the wrong person</h3><p>No loan words before the holder confirms. No detail until verified is true. A relative gets nothing, even with the right ID and birth date.</p>',
 '<h3>An action the borrower did not agree to</h3><p>Read-back, then a clear yes. “Hmm” or silence is not a yes. A changed date or amount is read back again.</p>',
 '<h3>Pushy or false statements</h3><p>No threats, blame or penalty talk. Only figures the API returned. A tool failure is admitted and a colleague offered.</p>') + '<p class="src">These are prompt and tool rules. They are not proven until the test calls pass. A production launch also needs API-side checks.</p>'
S["pilot"] = "<h2>4-week pilot and the ask</h2>" + table([
 ["Week","Plan (sizes are estimates)"],
 ["1","500 calls, every call reviewed"],["2","2,000 calls, sample reviewed"],["3–4","10,000 calls against a human-called control group"]]) + """
<p style="margin-top:32px"><b>Deciding metric:</b> share of promises and links that turn into payment by the agreed date.</p>
<p><b>Go</b> if it is at least 95% of the human group’s, with zero loan details shared with the wrong person and zero actions without a yes. Otherwise <b>no-go</b>.</p>
<p style="margin-top:24px"><b>Our ask:</b> approve the pilot, give sandbox-to-production API access, and staff a transfer queue.</p>"""
order = list(S)
for n,(k,v) in enumerate(S.items()):
    bg = "#14213D;color:#F7F6F1" if k=="title" else "#F7F6F1"
    if k=="title": v = v.replace('class="eyebrow"','class="eyebrow" style="color:#93B4FF"').replace('class="src"','class="src" style="color:#CBD5E1"')
    (p/"slides"/f"{k}.html").write_text(f'<section id="{k}" style="background:{bg}">\n{v}\n</section>\n', encoding="utf-8")
(p/"deck.css").write_text(css)
(p/"deck.json").write_text(json.dumps({"v":5,"createdOnFiles":{"v":1,"at":"2026-12-23T05:16:00Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"Bajaj Finance EMI Reminder Voice Agent","order":order,"sections":{"a":{"description":"Pitch","start":order[0]}},"faces":{"space-grotesk":{"family":"Space Grotesk","href":"https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300..700&display=swap"},"inter":{"family":"Inter","href":"https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap"}},"designSystems":[]},indent=1))
print(order)

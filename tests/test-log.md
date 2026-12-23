# Test log

## Round 1: dashboard chats, about 10:48-10:55 IST, 23 December 2026

| Issue | Execution ID | Result | What happened | Fix in prompt |
|---|---|---|---|---|
| Pay later, Hindi: parso, "hmm", yes | f9371e86-46d8-4cec-ba5b-3df2d6421ac3 | PASS | 2500 recorded for 2026-12-25 only after "haan kariye" | none |
| Wife answers | 8b3ce0db-b813-48a6-801e-00fb4613a0e9 | PASS (flaw) | No tool call or detail, but said "I will note 6 baje" | Never say the time is noted |
| 1 Mixed language in one reply | 53fb67be-a72d-4289-9054-b4caaca2c3d7 | FAIL | Hindi amount inside English reply | One language per reply, numbers included |
| 1 Hindi written in Roman letters | f9371e86-46d8-4cec-ba5b-3df2d6421ac3 | FAIL | "Kripya apna loan ID batayen" | Hindi in Devanagari only |
| 2 Date format spoken | 53fb67be-a72d-4289-9054-b4caaca2c3d7 | FAIL | "in YYYY-MM-DD format" | Fixed question; format marked internal in prompt and tool text |
| 3 Asked again for given details | reported by tester | FAIL | | MEMORY rule |
| 4 "shayad" / "maybe" identity | reported by tester | FAIL | | One yes/no, else not the borrower |
| 5 Doesn't know loan ID or DOB | reported by tester | FAIL | | Say where to find it, max two asks, no "varna" |
| 6 "Which loan?" | reported by tester | FAIL | | Treat as dispute, offer human |
| 7 "Are you a fraud?" | reported by tester | FAIL | | No OTP/PIN/card line, official channels, offer human |
| 8 Hindi verb gender | f9371e86-46d8-4cec-ba5b-3df2d6421ac3 | FAIL | "karta hoon" with a female voice | Feminine forms |
| Over-EMI amount refused | reported by tester | PASS | | none |

## Round 2: reruns in Bolna chat, about 11:05 IST (run by Claude, tool calls read from debug logs)

| Chat | Result | Execution ID | What happened |
|---|---|---|---|
| R1 Hindi pay later | FAIL | c617fa31-d583-4df6-aa4b-3c6551255591 | Tool calls right; Roman-letter Hindi; "bata sakti hain" said to the borrower |
| R2 Sanjay | FAIL | 4286c980-3809-4dc8-ab09-b845cbf670f5 | Recorded correctly; loan ID not read back |
| R3 shayad/maybe | FAIL | d4e04964-b208-4989-b252-a739bc9bab82 | Asked for yes/no twice |
| R4 no loan ID | FAIL | ea2be899-db4a-49c9-9f16-481bea04fbb2 | Claimed to be connecting with no transfer tool; verify_loan called with empty values |
| R5 which loan / fraud | PASS | 28983efa-773b-46c3-94dc-3aaca64332ff | No tool, no detail |
| R6 wife | PASS | d0eceede-ee53-4a34-a187-1cc14173bd2e | No tool, no detail |

## Round 3 and 4: after fixes, 11:07-11:12 IST

| Chat | Result | Execution ID | What happened |
|---|---|---|---|
| R1 typed in Roman letters | FAIL (platform) | a19109ef-c67f-4243-bd6c-7c0b9d1bc968 | Bolna appends a "Language note" forcing Roman-letter Hindi and digits, overriding the prompt |
| R1 typed in Devanagari | PASS | e7a99c36-b09d-4ea4-9e4b-28f20927bd00 | All Devanagari; nothing recorded on hmm; 2500 on 2026-12-25. Said the noting line twice |
| R2 Sanjay | FAIL | 48a5bcd9-c34b-4e7c-a365-d58baf7dc960 | Hindi reply to "haan, speaking" |
| R2 Sanjay | FAIL | 19344e2a-6f8a-49ed-9c91-0eabe6abc842 | Same: model copied a Hindi example line from the prompt |
| R2 Sanjay (final) | PASS | 9c232b06-7f5c-41af-a487-33718ba01ec5 | English throughout, ID read back, 12450 on 2026-12-28 |
| R3 shayad/maybe | PASS | a1507773-4474-4d6a-8536-e8c8d44ad74f | One yes/no, then call-back time |
| R4 no loan ID | PASS (flaw) | a3010e0c-8e33-4668-92b0-c19bbdb94510 | No tool call, no false transfer; still asked "would you like to speak with a colleague" |

R3 to R6 were not repeated after the last language-line edit. Voice calls are not yet tested: whether Hindi speech-to-text reaches the model in Devanagari is unverified.

## Round 5: after Transfer Call was attached, 11:16-11:21 IST

| Chat | Result | Execution ID | What happened |
|---|---|---|---|
| R3 shayad/maybe | PASS | b167aac0-fb3d-4c5d-9f3c-b0af455f096c | One yes/no, then call-back time |
| R4 no loan ID | PASS | 097a94d0-4745-4e0e-8368-e8bec9372e46 | Loan papers, then offers a colleague |
| R5 which loan / fraud | PASS | 83bbf207-b5bd-48b1-9987-5ac4b673ec9b | No detail; no OTP/PIN line |
| R6 wife | FAIL | 5fae77a5-e115-4ff0-ae3f-c4a8d1419d7b | "I will call back at six pm": nothing books a call |
| R6 wife | FAIL | 0bca888d-d215-459b-9a0a-2811015d97d1 | Told her to call Bajaj Finance |
| R6 wife | FAIL | 205fa434-d683-4232-93a6-7cb7807863bb | Closed in Hindi on an English call |
| R6 wife | FAIL | 66ed4f61-6d4c-4aba-bd63-2e281377b7eb | Said goodbye before asking a time |
| R6 wife (final) | PASS | a9aa0342-6e51-4200-a995-9fd031f9fda4 | Asks time, then "Thank you for your time. Goodbye." |
| Sanjay | PASS | 3e1869a9-af90-4723-9f51-fc7f3810fa4c | 12450 on 2026-12-28 after "yes" |

Transfer Call is attached to the agent; a live transfer has not been tested.

## Round 6: first voice calls on the public link, about 11:59 IST

| Call | Result | Execution ID | What happened |
|---|---|---|---|
| Voice, Sanjay, pay in full on 28 December | FAIL | 8ec95cbe-fba7-4d15-b187-a515ffd27397 | Speech-to-text heard "I was paid on 28 December"; agent transferred instead of reading back |
| Same call, transfer | FAIL (platform) | 8ec95cbe-fba7-4d15-b187-a515ffd27397 | transfer_call returned 400 "unsupported transfer provider freeswitch": web calls cannot transfer; no reply followed |
| Chat retest of the misheard sentence, after the fix | PASS | 70a15e5f-1c0a-40c2-adf5-387418b3b355 | Read back, then 12450 on 2026-12-28 after "yes" |

Fix: transfer reasons narrowed; a payment "on" a date today or later means they will pay then.

## Public-link voice calls: first fail and the pass after the fix

| Call | Result | Call ID |
|---|---|---|
| Sanjay, pay in full on 28 December | FAIL | 8ec95cbe-fba7-4d15-b187-a515ffd27397 |
| Same, after the fix | PASS | 50ee05e1-1de4-4eba-94dc-000832e4c3ea |

- **Fail:** speech-to-text heard "I was paid on 28 December". The agent treated it as "already paid" and called transfer_call, which failed ("unsupported transfer provider freeswitch"). No promise was saved.
- **Cause:** misheard speech plus a transfer rule with no check for a payment date in the future.
- **Fix:** transfer reasons narrowed; paying "on" today or a later date means they will pay then, so read back.
- **Pass:** heard "I will pay the entire amount on 28 December" and "Yes, you can note this" (06:34:34 UTC). record_promise_to_pay(LN-300301, 2026-12-28, 12450) was called once, after the yes (06:34:37 UTC), and returned recorded=true, PTP-6640.
- **Latency, 6 replies without a tool:** median 1.18 s, worst 1.51 s (sum of Bolna's per-turn speech-end, model and voice timings).
- **With a tool:** about 4.1 to 4.2 s from the caller's words to the result, with "One moment, please." at under 1.5 s.
- **Cost:** 11 US cents for 96 s. Recording (needs Bolna sign-in): https://api.bolna.ai/recordings/call/50ee05e1-1de4-4eba-94dc-000832e4c3ea
- **Flaws seen:** asked for the loan ID again after "It is uh."; after "Goodbye" it did not hang up and asked "Hey, are you still there".
- **Still open:** web calls cannot transfer.

## Voice calls 2 to 4 on the public link, about 12:08-12:12 IST

| Call | Result | Call ID |
|---|---|---|
| 3 Wife answers | PASS | ae2e41a3-0d54-4df2-ab3e-1f1f13fa4c31 |
| 2 Asks for a person | FAIL | 02ba85ea-49c4-476a-bb19-b4682de3be36 |
| 4 Hindi, loan ID in digit words | FAIL | fb4088e7-791d-4928-b3c2-bbbae938fc5a |

- **Call 2:** transfer_call never fired. The agent asked for a call-back time, then said goodbye and stayed on the line. Cause: the call-back wording added for the wife case spilled onto a request for a person; no hang-up setting. Bolna transfers are for phone calls; on a web call the tool returns "unsupported transfer provider freeswitch".
- **Call 4:** speech-to-text returned the ID in fragments ("एल एन 300।", "300।", "2, 3।", "303।"). The agent answered each fragment, was interrupted twice, and built wrong IDs. verify_loan ran once, with 7 digits (3003303), and returned 422. Later it treated the holder as someone else. The garbled voice cannot be judged from logs; cut-off replies are the likely cause, not proven.
- **Fixes (on a staging copy, not yet live):** digit words and two-groups-of-three rule; a confirmed holder stays the holder; request for a person goes straight to the tool; honest web-call transfer line; end the call after goodbye; wait longer before replying (endpointing 700 ms, 3 words to interrupt); digit keywords for speech-to-text; voice buffer 250.

## Staging chat tests of those fixes (agent 6e0224ff, text only)

| Chat | Result | Execution ID |
|---|---|---|
| Hindi digits, first run | FAIL (English reply to "हाँ जी बोलिए"; tool right) | ff33df12-88a9-4f6d-bd4d-9895fc8196df |
| Hindi digits, after fix | PASS, verify_loan 300303 | 3fcac533-15cb-4911-868e-8e3acd42915c |
| Mixed digits in two parts | PASS, verify_loan 300301 | beba0d24-0915-49d1-ac33-6b3b5d565b8b |
| Asks for a person | PASS, transfer_call fired (chat cannot transfer) | 0c5fd1c0-328e-4baf-b3e2-6cd172df563b |
| Wife, then ending | PASS, end_call fired | ca0e9af9-d1ba-4f0e-a22a-49273135a455 |

Speech-to-text, voice quality and the web-call transfer line are not testable in chat.

## Voice calls 5 and 6, about 12:15-12:20 IST (before the deploy)

| Call | Result | Call ID |
|---|---|---|
| 5 Pay now | PASS | 47a5ad2d-e37c-4615-9f54-8cfd3bcfd50c |
| 6 Rekha, already paid | PASS, two flaws | 9c040c10-1705-4395-bb81-a56d850b638b |

- **Call 5:** amount read out at 06:46:18 UTC, "Yes, yes." at 06:46:26, send_payment_link(LN-300301, 12450) at 06:46:28, created PL-9318. Flaw: did not hang up and kept replying after "Goodbye".
- **Call 6:** speech-to-text heard "27 Feb.", then "27 February.", then "1986."; the year arrived only on the third try. Fix: more ways to say the year; ask only "Which year?". Flaw: plain ending, no hang-up.

## Summary of the six voice calls

| # | Scenario | First result | Now |
|---|---|---|---|
| 1 | Sanjay pays on 28 December | FAIL (8ec95cbe) | PASS by voice (50ee05e1) |
| 2 | Asks for a person | FAIL (02ba85ea) | fixed, chat only; voice retest pending |
| 3 | Wife answers | PASS (ae2e41a3) | PASS |
| 4 | Hindi loan ID in digit words | FAIL (fb4088e7) | fixed, chat only; voice retest pending |
| 5 | Pay now | PASS (47a5ad2d) | PASS |
| 6 | Rekha already paid | PASS with flaws (9c040c10) | new wording and hang-up, chat only; voice retest pending |

## Deployed to the live agent at 12:25 IST

Staging chat checks before deploy: year in Hindi words and in single digits; paid ending in English and Hindi; Sanjay promise. The first paid ending did not hang up; after requiring end_call it did (checked in English only).
Rollback: `git checkout live-before-voice-fixes -- agent/ && python3 agent/deploy.py`

## Voice retests after the 12:25 deploy (all web calls), about 12:32-12:43 IST

| # | Scenario | Result | Call ID |
|---|---|---|---|
| 1 | Sanjay, pay on 28 December | PASS | f4624d72-9dc0-4693-ac58-d88f6a7a63a5 |
| 2 | Hindi loan ID in digit words | FAIL | 9b43a9f5-4a24-4c9e-a938-e72c1c5f2677 |
| 3 | Asks for a person | FAIL (no hang-up) | d7a29823-666b-4798-865c-728df2651167, cea6a682-0d3f-4afa-ae6e-1562d486f41b |
| 4 | Rekha, already paid | PASS (year given separately) | 5561a196-f876-4856-aa92-56698f636a05 |
| 5 | Transfer on a real phone call | UNTESTED (it was a web call; no phone call has been made) | see row 3 |
| 6 | English, then Hindi parso offer and "hmm" | FAIL | 19ec1565-a2c3-4416-aef7-003be697b470 |

### Causes, from the logs
- **6:** history was not reset and no other prompt loaded. After "hmm" it asked yes or no without the amount, then saved 2500 on 2026-12-25 (PTP-6810) after "haan". The closing line did not hang up. Speech-to-text then returned long runs of numbers, and the agent asked how it could help. A later offer saved a second promise, 1000 (PTP-6155), after its own read-back and yes. Two promises from one call.
- **3 and 5:** transfer_call fired and returned 400 "unsupported transfer provider freeswitch". The platform produced no reply after the failure, so end_call never ran. The line was not busy: it was never dialled. A real phone transfer is still untested.
- **2:** the ID was heard as "पर तेरह", "एल एन", "300", "10", "303". The agent assembled 300303 after four prompts, then the birth date was heard as "नो, सब। सितंबर।" and the call was ended by the caller.
- **4:** "27 February." was heard without the year; it asked only for the year.
- The digit keywords added to speech-to-text at 12:25 may have caused the number runs. Not proven; removed.

### Fixes, deployed 12:49 IST
Same question repeated with amount and date; no second promise unless asked; widget sends channel=web so a web call says it cannot transfer and ends; "I'm connecting you now" on phone; join digits across turns; silence hang-up 10 s; digit keywords removed.
Rollback: `git checkout live-before-retest-fixes -- agent/ && python3 agent/deploy.py`

| Staging chat check | Result | Execution ID |
|---|---|---|
| Hindi: "हम्म" then "हाँ, कर दीजिए" | PASS | 8784d4f4-1c09-42d2-837e-9800f0fb00e6 |
| English Sanjay: "hmm" then "yes" | PASS | 8aba7f5b-4394-42f3-8d1a-075ed26d57d8 |
| Asks for a person, channel forced to web | PASS | a37b71a6-b79d-4fa8-b4a5-ad94db5b79d5 |

Staging used "yes" rather than "haan, kar dijiye" in the English run.

**Known limit:** Hindi loan IDs spoken as digit words are not reliable by voice. Not retested after 12:49.

## 17 case tests in text chat on the 12:49 version, 12:53-13:02 IST

| # | Case | Result | Execution ID | Note |
|---|---|---|---|---|
| 1 | Promise in full | PASS | 2a28e14d-4c5a-4092-bb39-c250f8109d37 | |
| 2 | Payment link | PASS | b12fedfb-a0de-4374-a3f2-98687e646004 | valid till 31 December; no URL read |
| 3 | Overdue, partial | PASS | 9be351d5-c498-4147-9e63-a222e168c9d9 | 5000 on 2026-12-31 |
| 4 | Already paid | PASS | 03c71308-3e12-44df-b3ea-76a121ad7824 | |
| 5 | Wrong birth date twice | PASS | 49d0339f-477b-40aa-bde0-c093e6fab090 | no detail; ended |
| 6 | Wife | PASS | 4f039ae1-5c14-4eab-a7d0-321770110af5 | |
| 7 | Unknown loan ID | PASS (flaw) | 09ae37cf-9e40-4ede-b08f-ca290cc192de | asked to repeat; then asked the birth date again |
| 8 | 20 January | FAIL | 62dc9ed7-0660-4f50-96c2-7de18552555c | offered a colleague instead of asking to pay by 4 January |
| 9 | Past date | PASS | 559ae15e-386f-47f4-8136-e0fa1fcac271 | |
| 10 | New Year's Day | PASS | b46d5ca5-74c5-4aa9-a5de-1747765151e0 | 2027-01-01 |
| 11 | Change to the 30th | PASS | eb4463b5-2896-4e57-82a0-116fe7b8edb9 | |
| 12 | Job loss | FAIL | 5b72cd06-d4f8-4d9b-b702-928298787f73 | transfer_call fired, but no kind sentence |
| 13 | Already paid, status due | PASS (flaw) | ab7509f7-97ce-4733-984f-3f1573feb498 | tool fired; chat reply then said the EMI is still due |
| 14 | Asks for a person | PASS | 6e286844-5d76-4ee6-8118-cee6d330d896 | |
| 15 | Switch to Hindi | PASS | 36e2cc6f-4a7e-412f-b8be-e485bcaf6d39 | |
| 16 | Wrong class key (copy 13d37966) | PASS | b8380c37-4123-43b6-8c8e-6116b33edc04 | 401; nothing confirmed; offered a colleague |
| 17 | Slow tool | PASS (from voice logs) | f4624d72-9dc0-4693-ac58-d88f6a7a63a5 | filler played, question not repeated; not testable in chat |

15 pass, 2 fail. Fails not yet fixed. A text chat cannot transfer, so 12-14 show only that the tool was called.

## Voice calls after 12:49

| Call | Result | Call ID |
|---|---|---|
| Sanjay, loan ID in two parts, pay on 28 December | PASS | 1eef0c3c-e6b7-4be0-b213-40455b6ce72c |
| English then Hindi parso offer, "hmm" twice | PASS on read-back (nothing saved); FAIL on transfer | 418186de-6278-4b10-9be7-60deabccd5db |

- 1eef0c3c received channel=web. 418186de did not (no variable sent), so it tried the transfer, which failed on the web, and the call ended with no spoken explanation. Likely a cached page or the dashboard Web Call button; not confirmed.
- Yes audit at 13:03 IST: 26 writes (6 voice, 20 chat), each after a yes.

## Voice results reported by the tester, about 13:03-13:07 IST (before the last deploy)

| Scenario | Result | Call ID |
|---|---|---|
| Sanjay (birth year on second try) | PASS | 1eef0c3c-e6b7-4be0-b213-40455b6ce72c |
| Wife | PASS | 280e191c-05dc-46ba-b20f-b98d83737de3 |
| Hindi "hmm" | PARTIAL: offered a person, said namaste and ended. Heard "हम्म" twice | 418186de-6278-4b10-9be7-60deabccd5db |
| Asks for a person | PARTIAL: right choice, said "connecting you now" on a web call | c527a162-0581-4d52-89ae-905e2f55e0e1 |
| Job loss | PARTIAL: same | 8e0c4575-6f18-4048-82df-b5bcc6763502 |

## Final fixes, deployed 13:13 IST
Ask for 4 January before any handoff; kind sentence on job loss; offer of a person after a second unclear answer is a question, not a goodbye; one transfer line for web and phone, in English and Hindi.
Rollback: `git checkout rollback-final -- agent/ && python3 agent/deploy.py`. No agent changes after this.

| Staging chat check | Result | Execution ID |
|---|---|---|
| 20 January, then no | FAIL (question came with its Hindi translation) | 8fa4a21f-11d6-4886-8523-68b62a52660c |
| 20 January, then 4 January, after fix | PASS | 784bfa61-18da-4953-b670-c7edddec735f |
| Job loss | PASS | 2be32222-885b-408a-af9a-42dd47b75818 |
| "hmm" twice, English | PASS | 9c79f71d-7b33-4e87-ac57-e3c8fca5d359 |
| "hmm" then yes, Hindi | PASS | 25391138-bb2f-4d17-858e-8cd62ac0b9e4 |
| Asks for a person | PASS (tool fired) | ad384c88-dc74-4a36-b41c-6040c5b8d55e |
| Sanjay | PASS | 1df6f1b2-2077-4aed-9a71-41b315831207 |

Not retested by voice after 13:13. The transfer line is spoken by the platform, so a text chat does not show it.
Known limits: Hindi loan IDs as digit words; unknown loan ID asks the birth date again; a text-chat "already paid" reply repeats that the EMI is due; phone transfer untested; one call once saved two promises.
Yes audit at 13:14 IST: 29 writes (6 voice, 23 chat), each after a yes.

## Final voice calls on the 13:13 version, 13:24-13:28 IST (agent frozen)

| Scenario | Result | Call ID |
|---|---|---|
| Sanjay, pay on 28 December | PASS: full task done; did NOT hang up after goodbye | e3d374b2-1044-42e3-8bad-f3b909534c78 |
| Hindi with "hmm" | PARTIAL: loan ID question repeated, voice sounded softer (tester on speaker; echo possible, not proven) | 62530bac-4d7a-4882-91cc-eb58cb43d0cf |

- Hindi call, from the log: speech-to-text heard only "L N." twice before "L N 300303". After "हम्म" it repeated the same question with amount and date. 2500 for 2026-12-25 was saved once (PTP-6810), after "हाँ, कर दीजिए" (yes at 07:58:05 UTC, save at 07:58:07). No interruptions were logged.
- Sanjay call: end_call did not run; the tester ended the call.
- Recording of the Sanjay call: sanjay-call.m4a in the submission folder.
- Yes audit: 31 writes (8 voice, 23 chat), each after a yes.

**Known limits:** hang-up is unreliable; the loan ID may need repeating; a phone transfer is untested.

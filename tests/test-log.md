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

## Round 2: reruns after the fix

| Chat | Result | Execution ID |
|---|---|---|
| R1-R6 | pending | |

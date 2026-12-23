# Bajaj Finance EMI reminder voice agent

Mesa School case study with a mock API and mock data. Not affiliated with or endorsed by Bajaj Finance.

**Call it (no login):** https://krishhemani-source.github.io/bajaj-emi-agent/  
Test record: loan ID LN-300301, born 15 July 1990. Agent ID `f3255b37-98d6-4675-a198-b84a8b453aed`.

An outbound agent in English and Hindi. It verifies the borrower, says what is due, records a promise to pay or creates a payment link after a clear yes, and hands over to a human.

## Architecture

```
Borrower <-> Bolna (Sarvam speech-to-text -> gpt-4.1-mini -> Sarvam voice)
                    |-- verify_loan            GET  /bank/loans
                    |-- record_promise_to_pay  POST /bank/promise-to-pay
                    |-- send_payment_link      POST /bank/payment-links
                    |-- transfer_call          human colleague
             after the call: end state, promise date, amount, call-back time
```

## Files

| Path | What it is |
|---|---|
| `agent/prompt.md`, `agent/tools/`, `agent/config.json` | Prompt, tool JSON, settings (keys are placeholders) |
| `agent/deploy.py` | Creates or updates the agent from those files and `.env` |
| `evals/` | 24 test cases |
| `tests/test-log.md` | Real results with chat IDs, including fails |
| `DECISIONS.md` | Choice, reason, trade-off |
| `deck/` | Pitch deck source |

## Run it

Copy `.env.example` to `.env`, fill it in, then `python3 agent/deploy.py`.

## Known limits

- Voice calls and a live transfer are not yet in the test log.
- Hindi typed in Roman letters gets Roman-letter replies (a platform instruction overrides the prompt).
- The call-back time is captured after the call; nothing books it.

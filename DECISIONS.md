# Decisions (choice · reason · trade-off)
- LLM gpt-4.1-mini at 0.1 · fast, and allows low temperature · weaker reasoning than larger models.
- Sarvam speech in and out · built for Hindi and Indian English · single provider, no backup yet.
- Neutral line on failed verification, not the API message · the API text mentions "this loan" · differs from "say the message".
- Transfer tool attached only when a number is set · a placeholder could ring a stranger · no live handoff until then.
- Filler is "One moment, please." · must work for Hindi callers too · differs from the PDF's JSON.
- Class key only in .env, placeholders in git · repo will be public · deploy script needed.
- Keep Bolna multilingual switching · needed for Hindi speech · in chat, Roman-letter Hindi gets Roman replies.
- No transfer number: agent says it cannot connect · never claim a handoff that cannot happen · hardship calls end without a human.

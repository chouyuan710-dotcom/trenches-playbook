# Claude · Daily Flow reports

Each combined Solana and BSC report has three parts and nothing else. The user asked for this on 2026-12-27, because the reports were too long.

1. **The narrative.** What the wallets trade now, then two or three narratives that could become big: the date or the sign to wait for, and the coin. Mark an unconfirmed event as a proposal or a hypothesis.
2. **My top five**, each with its CA, days, what it does, how the wallets did, why, risk and plan. Then **上期判断复盘｜这次学到了什么** in Chinese: one line per pick of the last list, filled in from the log, and three or four short sentences.
   - Link the [previous report](reports/README.md) and answer the check it left.
   - Give dated facts for the same chain and full contract address. Include wrong calls and missed moves.
   - Say what changes in the next picks, and why.
   - Leave one specific check for the next report.
3. **The other coins.** For each one its market cap, days and CA, then one paragraph on what it is doing or what people talk about, and one line on how the wallets did. No opinion, no list of gates, no separate section for the fomo wallets.

Rules for the top five:

- Run `picks.py grade`, look at the score, and choose. Then run `picks.py set` before writing the report ([how picks are graded](../diary/picks/README.md)).
- Never change the start price or the exit line of a recorded pick, and never imply a trade that is not recorded.
- Say so when no coin passes every check, and why the five are still the best of this run.
- Count an overlapping event once. Flag missing data and small samples.

Keep it short: about 20,000 characters for the whole report, two or three sentences for each "why" and "risk", one or two for what is new with a coin. Use simple words. Don't make a phone PDF: since 2026-12-26 the user reads the GitHub page.

Leave the schedule, the wallet lists, the gates, the thresholds and past reports as they are.

# Daily flow

Every 12 hours this scans all the wallets I follow, 1,235 on Solana ([list](../smart-money/solana.csv)) and 1,041 on BSC ([list](../smart-money/evm.csv)), for everything they traded since the previous run. Then it writes **one short report for both chains** (`reports/YYYY-MM-DD-HHMM.md`, Beijing time the window ends).

**[→ Reports](reports/README.md)** · **[→ How my top fives are doing](../diary/picks/README.md)**

## What each report has

Since 2026-12-27 there are three parts:

1. **The narrative.** What the wallets trade now, with the share of the biggest topics, and what could become big next: the date or the sign to wait for, and the coin.
2. **My top five.** For each pick the CA, days, what it does, how the wallets did, why I chose it, the risk and the plan: sell half at +30%, out when a 4-hour candle closes under the exit line. Then a [review in Chinese](CLAUDE.md) of the last five and what I change. All picks are [graded the same way](../diary/picks/README.md).
3. **The other coins.** The 20 coins the wallets traded most, with market cap, days, CA, what the coin is doing or what people talk about, and one line on the wallets: who bought or sold, and what each of them made or lost.

Reports up to 2026-12-26 17:14 are longer, and those up to 2026-12-26 05:13 also have a phone PDF in [`reports/pdf/`](reports/pdf). Everything the short report leaves out is in [`data/`](data), one file per run.

## How the numbers are made

- **A wallet's result.** What it bought and sold in the window. For coins it sold, GMGN's average cost of those coins, also when it bought them earlier. For coins it still has from this window, the last price. "Still in" comes from asking for the wallet's balance.
- **SM wallets** passed [my test](../smart-money/README.md#sm-super-smart-wallets). They come first in every line and count double when the coins are chosen. "SM over 7 days" adds up their last week. One wallet that buys and sells in fixed half-hour slices (SM 浣熊出货30) counts little.
- **fomo wallets** are followed wallets like the others since 2026-12-27. Before, they had their own section.
- **Topics.** Each coin gets one topic by hand in [`data/about.json`](data/about.json), where its description is kept too. Small coins without one are guessed from the ticker.
- **My checks for a pick**, not printed for every coin: something still ahead, best with a date; a chart that is not fading; followed wallets net buying; and a clean structure (the developer has sold out, the top 10 hold under 30%, liquidity is at least 10% of the market cap, bots under 60%, bundlers under 30%).

## Running it

```bash
cd daily-flow
GMGN_API_KEY=... ./run.sh               # both chains, about 2.5 hours on GMGN's free plan; re-run to resume
python3 recheck.py work/STAMP           # fresh prices for the coins of the report and my open picks
python3 about.py work/STAMP --fetch     # coins that have no description or topic yet, with what is known about them
python3 ../diary/picks/picks.py grade   # how my open picks are doing
python3 ../diary/picks/picks.py set five.json   # record the new top five
./run.sh report                         # write the report again after work/STAMP/notes.md is done
```

`work/STAMP/notes.md` holds the parts written by hand: `## Now`, `## Next`, `## Five` (one line above the picks), `## Review` (in Chinese) and `## Coins`, with one `### <contract address>` block for each coin that has news. The rest is filled in by [`report.py`](report.py).

The window starts where the previous run ended (or covers the last 12 hours if there was no run in the last 36). It needs `gmgn-cli` (installed automatically) and a read-only GMGN API key. Raw trade rows stay in `work/`, which is not committed.

Before 2026-12-17 there was one report per chain per day (`DATE.md` for Solana, `DATE-bsc.md` for BSC); those stay in `reports/`.

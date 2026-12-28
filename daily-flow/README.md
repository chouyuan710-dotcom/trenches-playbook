# Daily flow

Every 12 hours this scans all the wallets I follow, 1,235 on Solana ([list](../smart-money/solana.csv)) and 1,041 on BSC ([list](../smart-money/evm.csv)), for everything they traded in the last 24 hours. Then it writes **one report for both chains** (`reports/YYYY-MM-DD-HHMM.md`, Beijing time the window ends).

**[→ Reports](reports/README.md)** · **[→ How my top fives are doing](../diary/picks/README.md)**

## What each report has

The report skips meme coins below **$10,000 USD in market cap** across all three parts, including picks and reviews. Exactly $10,000 qualifies. The cutoff uses the latest available cap or the last trade price times supply. Unknown caps and non-meme tokens retain their previous treatment. The scan totals and raw data still cover the full window.

Since 2026-12-29 it also skips tiny trades: a wallet that bought plus sold less than **$10** of a coin in the 24 hours is not listed, and a coin where no wallet reached $10 is left out.

Since 2026-12-27 there are three parts:

1. **The narrative.** What the wallets trade now, with the share of the biggest topics, and what could become big next: the date or the sign to wait for, and the coin.
2. **My top five.** For each pick the CA, days, what it does, how the wallets did, why I chose it, the risk and the plan: sell half at +30%, out when a 4-hour candle closes under the exit line. Then a [review in Chinese](CLAUDE.md) of the last five and what I change. All picks are [graded the same way](../diary/picks/README.md).
3. **Every eligible coin of the last 24 hours**, numbered 1, 2, 3 and so on since 2026-12-29. The first lines say how many there are to read, and which numbers can be skipped. The bigger ones ($1,000 or more traded, or $200 or more by SM wallets) have market cap, days, CA, a paragraph on what the coin is doing or what people talk about, and a line on the wallets: who bought or sold, and what each of them made or lost. The others have the same in one line. At the end stand the tokens that are not memes, and the coins that a swap only went through on the way to another coin.

The report of 2026-12-27 05:14 still covers 12 hours and only 20 coins. Reports up to 2026-12-26 17:14 have an older, different form, and those up to 2026-12-26 05:13 also have a phone PDF in [`reports/pdf/`](reports/pdf). The numbers behind each report are in [`data/`](data), one file per run.

## How the numbers are made

- **A wallet's result.** What it bought and sold in the window. For coins it sold, GMGN's average cost of those coins, also when it bought them earlier. For coins it still has from this window, the last price. "Still in" comes from asking for the wallet's balance.
- **SM wallets** passed [my test](../smart-money/README.md#sm-super-smart-wallets). They come first in every line and count double when the coins are sorted. "SM over 7 days" adds up their last week. One wallet that buys and sells in fixed half-hour slices (SM 浣熊出货30) counts little.
- **fomo wallets** are followed wallets like the others since 2026-12-27. Before, they had their own section.
- **Descriptions** are written by hand from a coin's name, its links and the X post it was made from, and are kept in [`data/about.json`](data/about.json). When only the name is known, the text says so, or the line shows just the coin's own X link and site. Nobody has checked those sites.
- **Topics.** Each coin gets one topic by hand in the same file. Small coins without one are guessed from the ticker.
- **Prices and ages** of all coins come from DEX Screener just before the report is written, or from GMGN for the coins it doesn't know. The age counts from the day GMGN says the coin was made, or from the opening of its launch pool while it still trades there.
- **My checks for a pick**, not printed for every coin: something still ahead, best with a date; a chart that is not fading; followed wallets net buying; and a clean structure (the developer has sold out, the top 10 hold under 30%, liquidity is at least 10% of the market cap, bots under 60%, bundlers under 30%).

## Running it

```bash
cd daily-flow
GMGN_API_KEY=... ./run.sh               # both chains, always the last 24 hours, about 90 minutes on GMGN's free plan; re-run to resume
python3 recheck.py work/STAMP           # fresh prices and checks for my open picks and the 25 coins that matter most
python3 about.py work/STAMP --fetch --lines   # coins that have no description or topic yet, with the links GMGN knows
python3 xtext.py work/STAMP             # the X posts those coins were made from, to write the descriptions
python3 prices.py work/STAMP            # fresh prices for every coin, just before the report is written (run.sh does it once too)
python3 ../diary/picks/picks.py grade   # how my open picks are doing
python3 ../diary/picks/picks.py set five.json   # record the new top five
./run.sh report                         # write the report again after work/STAMP/notes.md is done
```

`work/STAMP/notes.md` holds the parts written by hand: `## Now`, `## Next`, `## Five` (one line above the picks), `## Review` (in Chinese) and `## Coins`, with one `### <contract address>` block for each coin that has news. The rest is filled in by [`report.py`](report.py).

The window is always the last 24 hours, so two reports in a row overlap by 12 hours. The run needs `gmgn-cli` (installed automatically) and a read-only GMGN API key. Raw trade rows stay in `work/`, which is not committed.

Before 2026-12-17 there was one report per chain per day (`DATE.md` for Solana, `DATE-bsc.md` for BSC); those stay in `reports/`.

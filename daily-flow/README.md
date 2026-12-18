# Daily flow

Every 12 hours this scans the 1,161 Solana wallets in [`smart-money/solana.csv`](../smart-money/solana.csv) and the 966 BSC wallets in [`smart-money/evm.csv`](../smart-money/evm.csv) for everything they traded since the previous run, then writes **one report for both chains** (`reports/YYYY-MM-DD-HHMM.md`, Beijing time the window ends). Each report has what the [SM wallets](../smart-money/README.md#sm-super-smart-wallets) are holding and buying, the top memecoins all wallets bought and sold on each chain, and a sub-$500k screen against the book's gates. Every coin has its full contract address.

**[→ Reports](reports/README.md)**. Every report also has a PDF copy in [`reports/pdf/`](reports/pdf), which is easier to read on a phone.

## What each report has

1. **Analyst notes.** Whether anything is worth acting on today, how the previous picks did, and a watchlist with triggers. After the opening call, include a [short review of what changed and what to test next](CLAUDE.md) in every report, including no-pick runs.
2. **SM positions, last 7 days.** SM wallets hold for days, so their 7-day trades are scanned too. Coins that at least 2 SM wallets net bought (or 1 put in $5k+) are listed with how many still hold today (asked live, per wallet), their average entry market cap against today's, and the chart and structure gates. SM flow passes when at least 2 SM wallets still hold and more hold than net sold.
3. **SM net buying and net selling in the window,** with the SM wallets by name.
4. **Sub-$500k screen.** Coins the wallets are net buying, checked live. Coins SM wallets net bought are checked first, and an SM column shows how many SM wallets net bought and net sold each one:
   - **Chart:** not fading, and either near its ATH or making a higher 12h high.
   - **Flow:** the wallets are net buying at least $300 in the last 6h, with more net buyers than net sellers.
   - **Structure:** the dev has sold out, the top 10 hold under 30%, liquidity is at least 10% of market cap, bots under 60%, bundlers under 30%.
   - Gate 1, catalyst still ahead, is judged by hand in the notes.
5. **Top 30 bought and top 30 sold per chain,** with the main wallets by name, how many SM wallets were on each side, and the CA.

Raw machine-readable output for each day is in [`data/`](data).

## Running it

```bash
cd daily-flow
GMGN_API_KEY=... ./run.sh      # both chains, about 2.5 hours on GMGN's free plan; re-run to resume
./run.sh report                # re-render the latest report after writing work/STAMP/notes.md
```

The window starts where the previous run ended (or covers the last 12 hours if there was no run in the last 36). It needs `gmgn-cli` (installed automatically) and a read-only GMGN API key. Raw trade rows stay in `work/`, which is not committed.

Before 2026-12-17 there was one report per chain per day (`DATE.md` for Solana, `DATE-bsc.md` for BSC); those stay in `reports/`.

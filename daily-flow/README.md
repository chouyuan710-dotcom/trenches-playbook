# Daily flow

Every day this scans the 1,161 Solana wallets in [`smart-money/solana.csv`](../smart-money/solana.csv) and the 966 BSC wallets in [`smart-money/evm.csv`](../smart-money/evm.csv) for the last 20 hours by default (`HOURS=24 ./run.sh` for 24), then writes one report per chain (`DATE.md` for Solana, `DATE-bsc.md` for BSC): what the [SM wallets](../smart-money/README.md#sm-super-smart-wallets) are holding and buying, the top 50 memecoins all wallets bought, the top 50 they sold, and a sub-$500k screen against the book's gates. Every coin has its full contract address.

**[→ Daily reports](reports/README.md)**

## What each report has

1. **Analyst notes.** Whether anything is worth acting on today, how the previous picks did, and a watchlist with triggers.
2. **SM positions, last 7 days.** SM wallets hold for days, so their 7-day trades are scanned too. Coins that at least 2 SM wallets net bought (or 1 put in $5k+) are listed with how many still hold today (asked live, per wallet), their average entry market cap against today's, and the chart and structure gates. SM flow passes when at least 2 SM wallets still hold and more hold than net sold.
3. **SM net buying and net selling in the window,** with the SM wallets by name.
4. **Sub-$500k screen.** Coins the wallets are net buying, checked live. Coins SM wallets net bought are checked first, and an SM column shows how many SM wallets net bought and net sold each one:
   - **Chart:** not fading, and either near its ATH or making a higher 12h high.
   - **Flow:** the wallets are net buying at least $300 in the last 6h, with more net buyers than net sellers.
   - **Structure:** the dev has sold out, the top 10 hold under 30%, liquidity is at least 10% of market cap, bots under 60%, bundlers under 30%.
   - Gate 1, catalyst still ahead, is judged by hand in the notes.
5. **Top 50 bought and top 50 sold,** with the main wallets by name, how many SM wallets were on each side, and the CA.

Raw machine-readable output for each day is in [`data/`](data).

## Running it

```bash
cd daily-flow
GMGN_API_KEY=... ./run.sh      # about 1 hour 15 minutes per chain on GMGN's free plan
./run.sh report                # re-render today's report after editing work/DATE/notes.md
CHAIN=bsc ./run.sh             # the BSC wallets; CHAIN=bsc ./run.sh report re-renders work/DATE-bsc/notes.md
```

It needs `gmgn-cli` (installed automatically) and a read-only GMGN API key. Raw trade rows stay in `work/`, which is not committed.

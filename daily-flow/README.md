# Daily flow

Every 12 hours this scans all the wallets I follow, 1,235 on Solana ([list](../smart-money/solana.csv)) and 1,041 on BSC ([list](../smart-money/evm.csv)), for everything they traded in the last 24 hours. Then it writes **one report for both chains** (`reports/YYYY-MM-DD-HHMM.md`, Beijing time the window ends).

**[→ Reports](reports/README.md)** · **[→ Wallet picks](../diary/picks/README.md#wallet-report-since-december-27)**

## What each report has

The report skips meme coins below **$10,000 USD in market cap** across all three parts, including picks and reviews. Exactly $10,000 qualifies. The cutoff uses the latest available cap or the last trade price times supply. Unknown caps and non-meme tokens retain their previous treatment. The scan totals and raw data still cover the full window.

Since 2026-12-29 it also skips tiny trades: a wallet that bought plus sold less than **$10** of a coin in the 24 hours is not listed, and a coin where no wallet reached $10 is left out.

Since 2026-12-27 there are three parts:

1. **The narrative.** What the wallets trade now, with the share of the biggest topics, and what could become big next: the date or the sign to wait for, and the coin.
2. **My top five.** For each pick the CA, its picture, days, what it does, how the wallets did, why I chose it, the risk and the plan: sell half at +30%, out when a 4-hour candle closes under the exit line. Then a [review in Chinese](CLAUDE.md) of the last five and what I change. All picks are [graded the same way](../diary/picks/README.md).
3. **The coins worth reading**, numbered 1, 2, 3 and so on. Together with my top five there are never more than 100. Each one has its market cap, days, CA and picture, two or three sentences on what the coin is doing or what people talk about, and a line on the wallets: who bought or sold, how many still hold it, and what each of them made or lost.

Since 2027-01-03 one line under the header says whether money has left Adam Back's Bitcoin address, where the fees of the ADAM coin go. [`adam_fees.py`](../diary/adam_fees.py) reads it from the Bitcoin chain.

All other coins the wallets traded stand on a second page, `reports/YYYY-MM-DD-HHMM-all.md`, one line each. Nobody needs to read it. It is there to search for a CA.

### Which coins are on the list

My wallets trade 300 to 500 meme coins of this size a day, too many to read. Since 2026-12-29 four rules pick the list ([`coins.choose()`](coins.py)):

1. **Size:** market cap from $10,000 to $1M.
2. **New coins, under 7 days old:** one of my wallets bought it.
3. **Older coins:** an SM wallet, or two or more wallets, bought it and still hold it. To hold means: bought $50 or more in these 24 hours, and still has at least half of those tokens.
4. **Never more than 100**, my top five included. The coins that most wallets still hold come first, SM counted double.

I tested them on the seven evening reports of December 20 to 26, 2026, with the later 4-hour candles of 629 coins, a random sample of the coins in those reports. Start is the price at 20:00, when I read the report. "Doubled" means that the price reached twice the start within 48 hours.

| | Coins per report | Doubled |
| --- | ---: | ---: |
| On the list | about 100 | 25% |
| Not on the list | about 310 | 9% |
| The 100 coins with the most money traded, for comparison | 100 | 18% |
| An SM wallet and another wallet both hold it | 19 | 35% |
| New, one normal wallet holds it | 34 | 27% |
| Older, only one SM wallet holds it | 10 | 9% |
| Older, one normal wallet or nobody holds it | 126 | 12% |
| My wallets only sold it | 77 | 6% |
| Market cap above $1M | 73 | 1% |

The list keeps about half of all coins that doubled. The other half is spread thinly over the 300 coins that are left out, and no rule I tried kept clearly more with 100 coins. It is a list to read, not to buy: the typical coin on it stood 35% lower after 48 hours. This is one week in a weak market, so the numbers can change.

The report of 2026-12-27 05:14 still covers 12 hours and only 20 coins. Reports up to 2026-12-26 17:14 have an older, different form, and those up to 2026-12-26 05:13 also have a phone PDF in [`reports/pdf/`](reports/pdf). The numbers behind each report are in [`data/`](data), one file per run.

## How the numbers are made

- **A wallet's result.** What it bought and sold in the window. For coins it sold, GMGN's average cost of those coins, also when it bought them earlier. For coins it still has from this window, the last price. "Still in" comes from asking for the wallet's balance.
- **SM wallets** passed [my test](../smart-money/README.md#sm-super-smart-wallets). They come first in every line, and one SM wallet that holds a coin counts like two others. "SM over 7 days" adds up their last week. One wallet that buys and sells in fixed half-hour slices (SM 浣熊出货30) does not count as a holder.
- **fomo wallets** are followed wallets like the others since 2026-12-27. Before, they had their own section.
- **Descriptions** are written by hand from a coin's name, its links and the X post it was made from, and are kept in [`data/about.json`](data/about.json). When only the name is known, the text says so. On the second page a coin without a text shows just its own X link and site. Nobody has checked those sites.
- **Pictures** stand right after the CA since the report of 2026-12-30 05:13. They come from DexScreener, or from the icons of the X report, matched by chain and full contract address, and are kept as small copies in [`pics/`](pics). I look at every new one first. Pictures with sex, blood, hate symbols, slurs, private persons or children, and chat or wallet codes stay out, and the report says so ([list](data/nopic.json)). About a quarter of the coins has no picture yet.
- **Topics.** Each coin gets one topic by hand in the same file. Small coins without one are guessed from the ticker.
- **Only passed through.** A swap often goes through other coins on the way. A coin that came in and went out again in the same transaction was not chosen by the wallet, so it only stands at the end of the second page.
  - **Correction, 2027-01-02.** The eleven reports from 2026-12-28 17:14 to 2027-01-02 17:13 miss 30% to 58% of the BNB Chain trades. Coins that are paired with a tokenized stock or fund landed under "only passed through" by mistake, 105 to 408 coins per report. They are on the second pages, but not in the lists and not in the totals. Solana is almost not affected. My script was wrong, whoever wrote the report. It is fixed from the report of 2027-01-03 05:13 on.
- **Prices and ages** of all coins come from DEX Screener just before the report is written, or from GMGN for the coins it doesn't know. The age counts from the day GMGN says the coin was made, or from the opening of its launch pool while it still trades there.
- **My checks for a pick**, not printed for every coin: something still ahead, best with a date; a chart that is not fading; followed wallets net buying; and a clean structure (the developer has sold out, the top 10 hold under 30%, liquidity is at least 10% of the market cap, bots under 60%, bundlers under 30%).

## Running it

```bash
cd daily-flow
GMGN_API_KEY=... ./run.sh               # both chains, always the last 24 hours, about 90 minutes on GMGN's free plan; re-run to resume
python3 ../diary/picks/picks.py grade wallet   # how the open picks of this report are doing; the X picks are Codex's
python3 recheck.py work/STAMP           # fresh prices and checks for my open picks and the first 25 coins of the list
python3 ../diary/picks/picks.py set five.json   # record the new top five, then write work/STAMP/notes.md
./run.sh report                         # a first version, to see which coins are on the list
python3 about.py work/STAMP --fetch     # coins to read that have no description or topic yet, with the links GMGN knows
python3 xtext.py work/STAMP             # the X posts those coins were made from, to write the descriptions into data/about.json
python3 prices.py work/STAMP            # fresh prices for every coin (run.sh does it once too); a coin that is new on the list needs a text as well
python3 pics.py work/STAMP              # the pictures that are not in pics/ yet, on numbered sheets: look at every sheet
python3 pics.py work/STAMP ok 7="it shows a slur"   # then take them in, without the numbers named here
./run.sh report                         # the final page: it ends with "complete" and must not say "not written yet"
```

Then add the new row at the top of the [Wallet Scan table](../diary/README.md#wallet-scan) in the diary and push both pages, `reports/README.md`, `data/`, `pics/`, `diary/picks/` and `diary/data/adam-fees.json` to `main`. One GMGN job at a time: two at once get the key blocked for a while.

`work/STAMP/notes.md` holds the parts written by hand: `## Now`, `## Next`, `## Five` (one line above the picks), `## Review` (in Chinese) and `## Coins`, with one `### <contract address>` block for each coin that has news. The rest is filled in by [`report.py`](report.py).

The window is always the last 24 hours, so two reports in a row overlap by 12 hours. The run needs `gmgn-cli` (installed automatically) and a read-only GMGN API key. Raw trade rows stay in `work/`, which is not committed.

Before 2026-12-17 there was one report per chain per day (`DATE.md` for Solana, `DATE-bsc.md` for BSC); those stay in `reports/`.

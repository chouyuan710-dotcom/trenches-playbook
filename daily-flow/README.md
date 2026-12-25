# Daily flow

Every 12 hours this scans 1,161 Solana wallets from [`smart-money/solana.csv`](../smart-money/solana.csv) and 966 BSC wallets from [`smart-money/evm.csv`](../smart-money/evm.csv) (all of both lists except the 146 new [fomo wallets](../smart-money/README.md#fomo-wallets-of-the-shows-guests), which are not tested yet) for everything they traded since the previous run, then writes **one report for both chains** (`reports/YYYY-MM-DD-HHMM.md`, Beijing time the window ends). Each report has what the [SM wallets](../smart-money/README.md#sm-super-smart-wallets) are holding and buying, the top memecoins all wallets bought and sold on each chain, and a sub-$500k screen against the book's gates. Every coin has its full contract address.

**[→ Reports](reports/README.md)**. Every report also has a PDF copy in [`reports/pdf/`](reports/pdf), which is easier to read on a phone.

## What each report has

1. **Market Meta & Narrative Rotation**, first thing in the report (from 2026-12-20): two or three sentences on the market's mood and which narratives the money is rotating into or out of, written from the theme and pair data below.
2. **Summary table** for both chains: wallets that traded, bought, sold and net, for all followed wallets and for the SM wallets.
3. **What they are trading · themes.** Everything the wallets traded in the window, bought plus sold, summed by topic (AI and tech, animals and characters, Bitcoin runes, Zcash and privacy coins, the BSC goat wave, CZ and Binance, internet culture, famous people, stocks, Christmas ...), with each theme's share, net, SM net, share in the last report and biggest coins. Coins with an entry are tagged by hand in [`data/about.json`](data/about.json); small coins without one are guessed from the ticker, and the Guessed column shows how much. Then **What they pay with**: each chain's meme volume by what the pool pairs the meme with (SOL or BNB, stablecoins, tokenized stocks and pre-IPO shares, BTC, gold, other coins), the stocks used most as pairs, and the memes traded most against stocks.
4. **Analyst notes.** The opening call (is anything worth acting on), then a [short review of the previous call](CLAUDE.md) in Chinese, then an overview of the window, then **What they are trading**: a short paragraph naming the main topic and pair of the window.
5. **fomo guests · trades and thesis** (from 2026-12-25). What the guests of *in the trenches* did in the window: the [97 fomo accounts](../smart-money/fomo-guests.md) on my list, and 71 guests with a [public wallet](../smart-money/fomo-wallets.csv). For each guest who traded: the coins bought and sold, at what market cap, what was made or lost, and the reason in their own words, with a link to the post. Then what other guests wrote about coins or the market, and a table with everyone's last 7 and 30 days, with how many of them made money. A coin that a guest traded also gets a **fomo wallets** line in its own entry, under the SM line. These wallets have the label [fomo](../smart-money/README.md#fomo-wallets-of-the-shows-guests), which says who they are, not that they trade well: they are not tested yet, so they are never a reason for a pick and change no gate, no total and no SM number. Trades come from the chain through GMGN; coins bought in the fomo app on Base, BSC and other EVM chains count as buys, although GMGN lists them as transfers. Reasons come from public X posts and GMGN call-outs. The fomo app itself is not read, because its terms do not allow automated tools.
6. **Coins, one by one.** Every coin gets its own numbered entry with all of its signals in one place, so nothing about a coin is spread across sections. A short table at the top lists them all; tap a name to jump to it. Each entry has:
   - **Created:** when the coin was created (Beijing time), how long it has been alive, and whether it is a **new** (under 3 days), **young** (3 to 15 days) or **old** coin (over 15 days). The table at the top shows the age too.
   - **About:** two or three sentences on what the coin is, what it wants to say, and why it caught on. Written by hand once per coin and kept in [`data/about.json`](data/about.json). Sources: the coin's name, X link and website (from GMGN), the Social News Diary's researched narrative when it covers the coin, and general knowledge. When only the name and links were available, the text says so.
   - **CA** and market data: market cap, ATH, 24h high, age, liquidity, holders, the last 4h closes, and the change since the last report.
   - **All followed wallets in the window:** bought, sold, net, net buyers and sellers, the last 6h, and the biggest buyers and sellers by name.
   - **SM wallets in the window:** the same for SM wallets only.
   - **SM wallets over 7 days:** how many still hold (asked live, per wallet), their average entry against today's market cap, and who sold.
   - **Gates:**
     - **Chart:** not fading, and either near its ATH or making a higher 12h high.
     - **Flow:** the wallets net bought at least $300 in the last 6h, with more net buyers than net sellers.
     - **Structure:** the dev has sold out, the top 10 hold under 30%, liquidity is at least 10% of market cap, bots under 60%, bundlers under 30%.
     - Gate 1, catalyst still ahead, is judged by hand.
   - **My read:** the call and its trigger or exit, for the coins I have a view on.

   Order: the coins I have a call on first; then coins under $500k with an SM signal; then the rest of the sub-$500k screen and the most bought and sold coins (at least $1k traded); coins above $500k last.

Raw machine-readable output for each day is in [`data/`](data).

## Running it

```bash
cd daily-flow
GMGN_API_KEY=... ./run.sh      # both chains, about 2.5 hours on GMGN's free plan; re-run to resume
python3 recheck.py work/STAMP --prev   # re-check last report's called coins live (saved to work/STAMP/live.json)
python3 about.py work/STAMP --fetch     # coins with no "About" text or theme yet, with their name, links and diary narrative
python3 fomo.py work/STAMP --show       # what the fomo guests traded and wrote (run.sh collects it first, in about 6 to 9 minutes)
./run.sh report                # re-render the latest report after writing work/STAMP/notes.md
```

`work/STAMP/notes.md` starts with an optional `## Meta` paragraph (shown first as Market Meta & Narrative Rotation), then holds the opening call, the review and the overview, then a `## Coins` section with one block per coin I have a call on:

```markdown
## Meta
Two or three sentences on market meta and narrative rotation.

**Opening call.** ...

## Coins

### 97FCbGhuZRr8tkAH1YK5A5rLKJXzniRA6oQWizRrETCH | Watch #1
My read of the coin, the trigger and the exit.
```

`work/STAMP/fomo-notes.md` is optional and works the same way for the fomo guests: a short summary first, then one `### <fomo handle>` block (or the guest's name when there is no fomo account) per guest with the thesis in one or two plain sentences and a link to the post. Only a reason the guest gave counts: when there is none, write no block and never guess. Text or screenshots I send from the fomo app may be used too, and the block says so. Without the file, the section quotes the posts directly.

The window starts where the previous run ended (or covers the last 12 hours if there was no run in the last 36). It needs `gmgn-cli` (installed automatically) and a read-only GMGN API key. Raw trade rows stay in `work/`, which is not committed.

Before 2026-12-17 there was one report per chain per day (`DATE.md` for Solana, `DATE-bsc.md` for BSC); those stay in `reports/`.

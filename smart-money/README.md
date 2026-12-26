# Smart money follow list

2,276 wallets I follow for alerts: 1,041 on EVM chains (BSC) and 1,235 on Solana. 149 of them are new since 2026-12-24: [wallets of the fomo show's guests](#fomo-wallets-of-the-shows-guests), not tested yet. Names and groups are my own labels. The BSC and Solana lists are the same people with different addresses, so a name can appear in both. What both lists bought and sold each day is in [daily flow](../daily-flow/README.md).

| File | Chain | Wallets | Use it for |
| --- | --- | --- | --- |
| [evm.csv](evm.csv) | EVM (BSC) | 1,041 | Browse and search on GitHub; the BSC daily flow scans this list |
| [solana.csv](solana.csv) | Solana | 1,235 | Browse and search on GitHub |
| [evm-watchlist.json](evm-watchlist.json) | EVM | 1,041 | Re-import into a wallet tracker (original export format) |
| [solana-watchlist.json](solana-watchlist.json) | Solana | 1,235 | Re-import into a wallet tracker (original export format) |
| [fomo-import-solana.json](fomo-import-solana.json) | Solana | 98 | Only the fomo wallets, to paste into GMGN's import box (批量导入) on the Solana page |
| [fomo-import-evm.json](fomo-import-evm.json) | EVM | 88 | The same for the EVM chains, such as BSC, Base, Ethereum and Robinhood Chain |
| [sm-screen.csv](sm-screen.csv) | Both | 733 | The numbers behind the SM label, one row per wallet that passed the profit rule |
| [fomo-guests.md](fomo-guests.md) | fomo app | 114 people | The fomo accounts and wallets of the *in the trenches* guests, with links ([table file](fomo-guests.csv)) |
| [fomo-wallets.csv](fomo-wallets.csv) | Both | 189 | The public wallets of 75 of those guests, and where each address comes from; the daily flow's fomo section reads it |
| [fomo-screen.csv](fomo-screen.csv) | Both | 189 | How those wallets did so far, by the SM rules, one row per wallet |

## Groups

| Group | Meaning | Wallets |
| --- | --- | --- |
| 车头 | Lead wallets: buyers who move first and drive the price | 1,572 |
| 默认 | Default list | 923 |
| SM | Super smart: big profit, few coins a day, holds for days, or a strong December (see below) | 213 |
| fomo | Wallets of the fomo show's guests, not tested yet (see below) | 186 |
| Kol | Known KOL wallets | 3 |
| (none) | Not grouped | 490 |

A wallet can be in more than one group, so the counts add up to more than 2,276.

## SM: super smart wallets

SM wallets have "SM " in front of their name and the group `SM`. Nothing else about them changed. On 2026-12-16 I screened the list with GMGN wallet data, and 210 wallets passed all three rules below. Three more were added on 2026-12-22 for their [December profit](#added-2026-12-22-december-profit).

1. **Profit above $100K.** All-time realized profit and total profit (realized plus open) both above $100,000.
2. **Fewer than 10 coins a day.** Coins traded in the last 30 days, divided by 30, is under 10.
3. **Holds longer than 3 days.** Average holding time over the last 30 days is more than 3 days.

| | Solana | BSC | Total |
| --- | --- | --- | --- |
| Wallets on the list | 1,161 | 966 | 2,127 |
| Profit above $100K | 403 | 330 | 733 |
| No buys in the last 30 days, so rules 2 and 3 can't be measured | 206 | 229 | 435 |
| Measured | 197 | 101 | 298 |
| Failed rule 2 or 3 | 54 | 34 | 88 |
| **SM** | **143** | **67** | **210** |

Things to know:

- Wallets that haven't bought anything in 30 days are not labeled SM, even if they are very profitable. They are marked "not measured" in [sm-screen.csv](sm-screen.csv). Re-screen later and they may qualify.
- Holding time is GMGN's number. It counts coins still held up to today, so a wallet that keeps old bags shows a longer average.
- Rule 2 is what removes most wallets: fast traders pass the profit rule but touch dozens of coins a day.
- The label is a snapshot. A wallet can stop qualifying; the label stays until the next screen.
- Names in sm-screen.csv are the names before "SM " was added.

### Added 2026-12-22: December profit

I also checked which wallets on the list made **$30,000 or more in December** (Dec 1 to Dec 22, 17:13 Beijing) without being high-frequency traders or bots. I picked three of the new names:

| Wallet | Chain | Address | December profit | Coins a day | Main winners |
| --- | --- | --- | --- | --- | --- |
| SM paid名人币庄4 | Solana | `DyXg3Xp6BoMq5K6Nmdb7hEzPMpkRWH2aXHHZhUgN1gd6` | $35k | 3.0 | AgenC, BEAT, LEAN |
| SM mask10 | Solana | `Bv7PgZGvCuCuEeETmkd9qDK2PPZQShtiGjhjnBnJUqs4` | $34k | 3.0 (one trading day) | MASK only |
| SM Doyr4 | BSC | `0xc70352ccd1c3bbb87ef9794b6e29b3098527e81f` | $56k | 3.0 | FIGHT, mostly |

- Profit is sale value minus buy cost on real sells. Coins moved to another wallet and sales with an unknown buy price are not counted.
- High frequency means 10 or more different coins a day, on the days the wallet trades. Those were left out.
- These three did not have to pass the 2026-12-16 rules. Most of their profit came from one coin each, so watch whether they repeat it.
- With them, SM is 145 Solana and 68 BSC wallets, 213 in total. No label was removed.

## fomo: wallets of the show's guests

fomo wallets belong to guests of the show [*in the trenches by fomo*](fomo-guests.md). They have "fomo " in front of their name and the group `fomo`, the same way as SM. Nothing else about them changed.

**The label says who they are, not that they trade well.** SM wallets are tested. fomo wallets are not tested yet, so they never count as SM.

| Added on 2026-12-24 and 25 | Solana | EVM | Total |
| --- | --- | --- | --- |
| Public wallets found, of 75 guests | 100 | 89 | 189 |
| Already SM: left exactly as they were | 2 | 1 | 3 |
| Already on my list: label added | 24 | 13 | 37 |
| New on my list | 74 | 75 | 149 |
| **fomo** | **98** | **88** | **186** |

- **In the reports:** the [daily flow](../daily-flow/README.md) still scans the same 2,127 wallets as before, so its gates, totals and SM numbers do not move. The 149 new wallets are read only for the fomo lines. Give one of them another group, such as SM, and the next run scans it with the rest.
- **Alerts:** new wallets have alerts on, like most of my list. Eleven very fast ones (more than 15 trades a day) are muted in the import file.
- **To import them into GMGN:** make a group named `fomo` there first. Then paste [fomo-import-solana.json](fomo-import-solana.json) on the Solana page and [fomo-import-evm.json](fomo-import-evm.json) on the page of an EVM chain.
- **Where the addresses come from:** GMGN shows most of them under the guest's own X account. Others are in public lists of fomo traders ([1](https://github.com/mohmxd-boop/fomo-wallet-alerts), [2](https://github.com/ShaikhNabeelShabbir/genie-fomo-api), [3](https://github.com/cvxv666/fomo-robinhood-radar), [4](https://github.com/anglee0323/fomo-top100-traders), [5](https://github.com/garrett0524/solana-wallet-tracker), [6](https://github.com/papatora/WalletIntel), [7](https://github.com/aomi-labs/sol-dottie), [8](https://github.com/nogie-dev/fomo-top-trader-research), [9](https://github.com/rogzyy-eng/grok-desk), [10](https://github.com/shahabibii/solana-meme-desk), [11](https://github.com/xxneoenxx/Agents), [12](https://github.com/GakkiYuiMIO/FOMOTrade)). Three belong to the guests' Farcaster accounts, which name the same X account ([a](https://github.com/stephancill/farcaster-x-migrate), [b](https://github.com/mugrebot/m00n-cabal)). Four were found by their trades: evening's made the trade the show describes ($700 into $50k on HANTA), and Magic Mo's, Early Burry's and Halibut's made the trades these guests posted on X, at the same time or for the same amount. The rest had the guest's name, or something close to it, on my list already. [fomo-wallets.csv](fomo-wallets.csv) says which, for every address. Its last column shows the 40 wallets I followed before the label.

### First look at how they do

On 2026-12-24 and 25 I put the fomo wallets through the three SM rules, with GMGN numbers. This is a first look, not a test they passed: nobody got the SM label from it.

| | Solana | EVM | Total |
| --- | --- | --- | --- |
| fomo wallets | 98 | 88 | 186 |
| Never traded, as far as GMGN knows | 32 | 22 | 54 |
| Profit above $100K | 14 | 11 | 25 |
| No buys in the last 30 days, so rules 2 and 3 can't be measured | 11 | 4 | 15 |
| Failed rule 2 or 3 | 3 | 0 | 3 |
| **Passes all three** | **0** | **7** | **7** |

What it shows:

- **Only two of the seven are active now:** `fomo llonchain 1` (Leo, +$248k all-time, $61k bought in the last 30 days, 2.2 coins a day) and `fomo xbrazilzz 2` (BrazilZZ, +$149k all-time, $317k bought in the last 30 days, 8.4 coins a day). The other five bought less than $1,000 in that time, so their profit is old.
- **Being on the show does not mean winning.** 130 fomo wallets have traded. On closed trades 62 are in profit and 66 in loss; with the coins they still hold, 58 and 71. 25 made more than $100K, 23 lost more than $100K.
- **Most of the biggest winners are quiet.** requisiem, aoulss and logjam have not bought anything with their winning wallets in the last 30 days. Insentos (+$5.35M) still buys, but 14 coins a day, so it fails rule 2. logjam now trades with another wallet ([SOL 4 on the guest page](fomo-guests.md)): $63k bought in the last 30 days, 13.5 coins a day; +$39k on closed trades, but −$11k with the coins it still holds.
- **Two wallets are "not clear":** `fomo orangie大金额小赚` and `fomo Thokani 2`. GMGN's profit number for them can't be right.

How it was counted: profit is GMGN's all-time number for closed trades, unless I say something else. EVM wallets are added up over all EVM chains, because these guests trade more on Robinhood Chain, Elysium and Base than on BSC (SM was measured on BSC only). GMGN lists coins bought in the fomo app on EVM chains as transfers; I count them as buys. Coins that just arrive as a gift or reward are not counted.

The numbers for every wallet are in [fomo-screen.csv](fomo-screen.csv).

## How to read the names

Names are shorthand from my notes, usually `<token or trader><role><number>`. Common roles:

- 庄: dealer or deployer-side wallet for that token
- 阴谋: insider wallet linked to a pre-planned launch
- 疑似: suspected (not confirmed) link to the named trader
- 车头: lead buyer

These are my own working labels from on-chain observation, not verified facts about any person.

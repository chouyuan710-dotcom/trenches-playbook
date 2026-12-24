# Smart money follow list

2,127 wallets I follow for alerts: 966 on EVM chains (BSC) and 1,161 on Solana. Names and groups are my own labels. The BSC and Solana lists are the same people with different addresses, so a name can appear in both. What both lists bought and sold each day is in [daily flow](../daily-flow/README.md).

| File | Chain | Wallets | Use it for |
| --- | --- | --- | --- |
| [evm.csv](evm.csv) | EVM (BSC) | 966 | Browse and search on GitHub; the BSC daily flow scans this list |
| [solana.csv](solana.csv) | Solana | 1,161 | Browse and search on GitHub |
| [evm-watchlist.json](evm-watchlist.json) | EVM | 966 | Re-import into a wallet tracker (original export format) |
| [solana-watchlist.json](solana-watchlist.json) | Solana | 1,161 | Re-import into a wallet tracker (original export format) |
| [sm-screen.csv](sm-screen.csv) | Both | 733 | The numbers behind the SM label, one row per wallet that passed the profit rule |
| [fomo-guests.md](fomo-guests.md) | fomo app | 114 people | The fomo accounts of the *in the trenches* guests, with links ([table file](fomo-guests.csv)) |
| [fomo-wallets.csv](fomo-wallets.csv) | Both | 104 | The public wallets of 45 of those guests, and where each address comes from; the daily flow's fomo section reads it |

## Groups

| Group | Meaning | Wallets |
| --- | --- | --- |
| 车头 | Lead wallets: buyers who move first and drive the price | 1,572 |
| 默认 | Default list | 923 |
| SM | Super smart: big profit, few coins a day, holds for days, or a strong December (see below) | 213 |
| Kol | Known KOL wallets | 3 |
| (none) | Not grouped | 506 |

A wallet can be in more than one group, so the counts add up to more than 2,127.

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

## How to read the names

Names are shorthand from my notes, usually `<token or trader><role><number>`. Common roles:

- 庄: dealer or deployer-side wallet for that token
- 阴谋: insider wallet linked to a pre-planned launch
- 疑似: suspected (not confirmed) link to the named trader
- 车头: lead buyer

These are my own working labels from on-chain observation, not verified facts about any person.

# Smart money follow list

2,127 wallets I follow for alerts: 966 on EVM chains (BSC) and 1,161 on Solana. Names and groups are my own labels. The BSC and Solana lists are the same people with different addresses, so a name can appear in both. What both lists bought and sold each day is in [daily flow](../daily-flow/README.md).

| File | Chain | Wallets | Use it for |
| --- | --- | --- | --- |
| [evm.csv](evm.csv) | EVM (BSC) | 966 | Browse and search on GitHub; the BSC daily flow scans this list |
| [solana.csv](solana.csv) | Solana | 1,161 | Browse and search on GitHub |
| [evm-watchlist.json](evm-watchlist.json) | EVM | 966 | Re-import into a wallet tracker (original export format) |
| [solana-watchlist.json](solana-watchlist.json) | Solana | 1,161 | Re-import into a wallet tracker (original export format) |
| [sm-screen.csv](sm-screen.csv) | Both | 733 | The numbers behind the SM label, one row per wallet that passed the profit rule |

## Groups

| Group | Meaning | Wallets |
| --- | --- | --- |
| 车头 | Lead wallets: buyers who move first and drive the price | 1,572 |
| 默认 | Default list | 923 |
| SM | Super smart: big profit, few coins a day, holds for days (see below) | 210 |
| Kol | Known KOL wallets | 3 |
| (none) | Not grouped | 507 |

A wallet can be in more than one group, so the counts add up to more than 2,127.

## SM: super smart wallets

SM wallets have "SM " in front of their name and the group `SM`. Nothing else about them changed. Screened on 2026-12-16 with GMGN wallet data. A wallet is SM only if it passes all three rules:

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

## How to read the names

Names are shorthand from my notes, usually `<token or trader><role><number>`. Common roles:

- 庄: dealer or deployer-side wallet for that token
- 阴谋: insider wallet linked to a pre-planned launch
- 疑似: suspected (not confirmed) link to the named trader
- 车头: lead buyer

These are my own working labels from on-chain observation, not verified facts about any person.

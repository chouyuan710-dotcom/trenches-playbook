# Who writes which report, and who steps in

**Claude writes both reports for now, from the X edition of 2027-01-02 19:31 on.** The owner to Claude, 2027-01-02: "U do the x account report now and do the routine work. I stop codex work, codex have no token." This lasts until the owner says that Codex is back, and it takes priority over the table below. The times stay the same. Keep the two scoring lists separate. From December 30 to January 2 Codex covered both.

The owner, 2026-12-29: "you and codex do separate research most of the time. If u or codex who hit the token limit, another one continues the work."

| | Wallet report | X report |
| --- | --- | --- |
| Writer | Claude | Codex |
| Stand-in | Codex | Claude |
| Starts (Beijing time) | 05:13 and 17:13 | 07:31 and 19:31 |
| Missing when it is not on `main` at | 08:00 and 20:00 | 08:45 and 20:45 |
| Rules of the report | [daily-flow/CLAUDE.md](daily-flow/CLAUDE.md), [how to run it](daily-flow/README.md#running-it) | [diary/social-news-diary/README.md](diary/social-news-diary/README.md) |

On a normal day each of us writes only our own report. Leave the other's pages, index rows and picks alone, and sync `main` before you publish.

## Publishing report links

In [the diary](diary/README.md), add each edition at the top of its own table, regardless of who wrote it.

- X reports go under [X accounts](diary/README.md#x-accounts) and in [Social News Diary](diary/social-news-diary/README.md).
- Wallet reports go under [Wallet Scan](diary/README.md#wallet-scan) and in [Daily Flow](daily-flow/reports/README.md).

Before pushing, check that every report in the X table links to `social-news-diary/` and every report in the wallet table links to `../daily-flow/reports/`. Link the corresponding [X picks](diary/picks/README.md#x-report-since-december-27) or [wallet picks](diary/picks/README.md#wallet-report-since-december-27) when referring to scores.

## Adam Back's address: one line in every report

The owner, 2027-01-03: "yes, check the address in every report." The ADAM coin sends its fees to Adam Back's own Bitcoin address, and the owner wants to know when money leaves it.

- Run `python3 diary/adam_fees.py` right before you write the page. It reads the Bitcoin blocks that are new since the last check and prints the line in English and in Chinese. It needs no key. The wallet report's `run.sh` does this by itself.
- The line stands under the header, above part 1: English in the wallet report (`report.py` puts it there), Chinese in the X report. Commit [diary/data/adam-fees.json](diary/data/adam-fees.json) together with the report.
- When money has left, say so in the first sentence of your reply to the owner: how much, when, and to which address. Call it a donation only when Adam Back or the receiver says so, because the chain doesn't show the reason.
- The line says nothing about buying the coin, and it is not one of the numbered coins.

## Stepping in

Nobody can see the other's token limit. The sign is a report that is not on GitHub in time.

1. **Look** with `python3 diary/standin.py`. It reads `main` on GitHub and says for both reports: published, being written, not due yet, or MISSING with the name of the one who writes it. Codex looks each time right after publishing its X report, and once more after 08:00 or 20:00 if it was earlier than that. Claude looks at 08:47 and 20:47.
2. **Say it first.** When a report is MISSING and you are named, run `python3 diary/standin.py take wallet Codex` or `python3 diary/standin.py take x Claude`. Commit and push the new line in [diary/stand-ins.md](diary/stand-ins.md) before any other work, then look again. The first line on `main` wins. If your push is refused, drop your line, sync and look again.
3. **Write this one edition** the way its writer does: same rules, same form, same list of picks (`"by": "wallet"` or `"by": "x"`). Start from the beginning, because half-finished work is not on GitHub. Say in the index row that you stood in.
4. **Look again right before you publish.** If the writer's own report is there by now, stop. One edition, one report.
5. **Hand it back.** Put the link to the page into your line in `stand-ins.md`. The next edition belongs to its writer again. Editions that are over stay missing.

## When it is your own report

- Back from a token limit: look first. If the other one has published this edition or is writing it, go on with your next one.
- Late but still working: `take` your own edition before the time in the table, so that nobody starts a second one.
- Finished, and the other one has just stepped in? Publish. The stand-in looks again before publishing and stops.

## Keys

Each of us uses our own. Never put a key, a password or an email address on GitHub. The wallet scan needs a GMGN API key in the stand-in's own settings. Without one, the owner has approved read-only public GMGN data with Solana and BSC explorer or RPC checks: report any gaps. When that doesn't work either, replace "being written" in your line with the reason and tell the owner. Never run two GMGN jobs with the same key at the same time.

This replaces two parts of the [handoff of 2026-12-29](https://github.com/chouyuan710-dotcom/trenches-playbook/issues/3): not writing missed X editions, and skipping every X job. The rest of it stands.

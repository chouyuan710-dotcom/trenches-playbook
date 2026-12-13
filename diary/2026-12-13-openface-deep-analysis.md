# Special deep analysis — 2026-12-13: Does the OPENFACE meme coin pay OpenFace, the real project?

Snapshot: 2026-12-13 15:19 UTC. Every balance below was read from Solana mainnet RPC at that time. Every claim links to the transaction or file it comes from, so you can check it yourself.

<img src="https://cdn.dexscreener.com/cms/images/RiDcus99wynevC5u?width=800&height=800&quality=95&format=auto" width="96" height="96" alt="OPENFACE logo">

**OpenFace (OPENFACE), Solana, pump.fun → PumpSwap**

```
6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump
```

[DexScreener](https://dexscreener.com/solana/bugj91o57l22kiumfc4fxfnb49ihsaanvsuueub5g7hh) · [GMGN](https://gmgn.ai/sol/token/6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump) · [Solscan](https://solscan.io/token/6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump)

| Market cap | Liquidity | 24h volume | 24h change | Holders | Top 10 | Created |
| --- | --- | --- | --- | --- | --- | --- |
| $29.3K | $11.3K (89.8 SOL) | $48.7K | −21% | 393 | 52.6% | 2026-12-11 01:22:54 UTC |

Mint and freeze authority are both revoked (Token-2022). The bonding curve completed and the coin moved to PumpSwap pool `Bugj91o5…` at 01:25:02 UTC, about two minutes after launch.

---

## Verdict

**Yes. The coin pays OpenFace, and the routing can't be changed. But OpenFace did not launch the coin, and its own rules say it wants no token.**

1. **100% of the coin's creator fees go to OpenFace's published Solana donation wallet, and that is locked.** Address `6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj` sits in OpenFace's own `web/site-config.json`. It has been there since the project's first commit, about 12 hours before the coin existed. The fee split was set and the admin key revoked in the coin's first second of life, so no one can redirect it.
2. **The money is real and has arrived.**

   | Fee money | SOL | USD |
   | --- | --- | --- |
   | Already paid to the OpenFace wallet (23 payouts) | **93.55** | ≈ $5.4K |
   | Waiting in the fee vault, payable to the same wallet only | **86.01** | ≈ $5.0K |
   | **Total** | **≈ 179.6** | **≈ $10.3K** |

   USD values use SOL at $57.6.

   OpenFace's wallet is active. It swapped about half the SOL to USDC and paid out 523.84 USDC.
3. **The coin is not official.** A third-party bot wallet (`gVDX…`) launched it. OpenFace's governance file says "no speculative project tokens", and neither of its GitHub repos mentions the coin, including the latest commit from today.
4. **The launcher took its own cut, separately from the fee gift.** It bought 48.8% of supply at launch for 25.56 SOL and gave 10% to OpenFace's wallet. It sold the other 38.8% into sniper buys within 6 seconds for 39.17 SOL, a profit of about +13.6 SOL. It holds nothing now.

**In one line:** the coin is a fee-donation meme run by a third party. Trading it really does send ~0.95% of every trade's SOL side to OpenFace's real wallet. It is not a project token, and OpenFace could disown it.

![OPENFACE fee flow](img/2026-12-13-openface-flow.svg)

---

## 1. How the coin is wired to the project, step by step

pump.fun coins carry a creator fee on every trade. Since the "fee sharing" upgrade, a coin's creator can hand that fee to a separate **SharingConfig** account (program `pfeeUxB6jkeY1Hxd7CsFCAjcbHA9rWtchMGdZ6VojVZ`). That account lists up to N shareholders in basis points. Here is the chain for OPENFACE, from trade to wallet:

| Step | On-chain object | What it shows |
| --- | --- | --- |
| 1 | Bonding curve `2qYNX6ED2UDXmEbez97S6xYB71xuVrvvKC2ZRXrBc5xW` (PDA `["bonding-curve", mint]`) | `complete = true`, and `creator = 5yaWeA66…`. The creator is the fee-sharing config, not a person. |
| 2 | PumpSwap pool `Bugj91o57L22Kiumfc4FXFNB49ihsaaNVSuuEUb5G7Hh` | `coin_creator = 5yaWeA66…`, so the post-migration creator fees also go to the config. |
| 3 | SharingConfig [`5yaWeA66bvJGsTgqhMkLiVoJxHBXJVtdpX2CHKP3H51H`](https://solscan.io/account/5yaWeA66bvJGsTgqhMkLiVoJxHBXJVtdpX2CHKP3H51H) (PDA `["sharing-config", mint]`) | version 2, status **Active**, admin `gVDX…`, **`admin_revoked = true`**, shareholders **`[6JKn8TNo… : 10000 bps]`** (100%). |
| 4 | AMM creator vault, authority `6MU2kqjMqm4b74h68P6kYE34nvXPvz2uxfvrHyyfjviq` (PDA `["creator_vault", config]`), WSOL account [`8ucCU7tGec5w1x4SmGAowyszY2iFZrBuTDRXR9RU8iRN`](https://solscan.io/account/8ucCU7tGec5w1x4SmGAowyszY2iFZrBuTDRXR9RU8iRN) | Holds **86.011415898 WSOL** of fees not yet distributed. Every PumpSwap trade adds to it: about 0.95% of the trade's SOL leg in the trades sampled. |
| 5 | `distribute_creator_fees_v2` | Permissionless: anyone can crank it. It pays the vault out to the shareholder list, which has one entry: `6JKn…`. |
| 6 | OpenFace wallet [`6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj`](https://solscan.io/account/6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj) | The SOL address in OpenFace's own site config (section 2). |

**Why it is locked.** All five setup steps ran in one transaction signed by the deployer: [`3kZuLkq5…`](https://solscan.io/tx/3kZuLkq5DSaNdtXMjY6aHvJeYMyNgGNyBS93RQpq1ZfcQsZmcLFXG1iRScqerF4Xf9HKFmTthZfwQ5MLsxpDRixv), 2026-12-11 01:22:54 UTC.

1. `SweepCreatorFee`
2. `CreateFeeSharingConfig`
3. `MigrateBondingCurveCreator`
4. `UpdateFeeSharesV2`
5. `DistributeCreatorFeesV2`

pump.fun's own docs (`docs/instructions/CREATOR_FEE_SHARING.md` in `pump-fun/pump-public-docs`) say `update_fee_shares_v2` "can only be called once per sharing_config" and revokes the admin in the same instruction. The config account confirms `admin_revoked = true`. I checked all 73 successful transactions that touch the config: none changes the shareholders after `3kZuLk`.

The only party who could still change this is pump.fun itself, through a program upgrade, because the fee program is upgradeable. The coin's deployer cannot.

**One small exception.** `SweepCreatorFee` moved **0.09994 SOL**: the creator fee on the deployer's own launch buy, earned before the split existed. It went to the deployer's own creator vault `AasHJC8xL19guMYrunvJXDq6QdTP9fdvDegDQoDg1ZPb` (PDA `["creator-vault", gVDX]`), not to OpenFace. Every fee after that goes to OpenFace.

### Every payout to OpenFace so far

Bots `2q1riMsS…` and `BpaAw2jW…` cranked these permissionlessly. They are not OpenFace and receive nothing.

| UTC (Dec 11) | Tx | SOL to OpenFace |
| --- | --- | --- |
| 01:49:56 | [`39HnJUmF…`](https://solscan.io/tx/39HnJUmFwgNkgGdHMh7ziKRLUtqsRQyhVe7Ycdkyrgjx7EeVPJBK27wdgdmT6K15xquMcv2fAa5g85ghT8cJYVGn) | 22.577 |
| 01:50:30 | [`2eyH7pMG…`](https://solscan.io/tx/2eyH7pMGi9jqDsh4oqn2jsPY2Vs3GDwWhuQA9r8AV2rMd18VgZ8Fnii1yeyd8sbVAHm7DTmY3PMAkGGxYePfJCTM) | 0.339 |
| 03:21:26 | [`4EdtgxF4…`](https://solscan.io/tx/4EdtgxF4AxAMUWVMUXBmQdEo999WskjKvNMnacC5DddmxJ1MqxW7SkQZRX12YYKpUe3PkumsBetvJaTiqyNEYZpN) | 30.252 |
| 03:21:49 | [`5jazsqZf…`](https://solscan.io/tx/5jazsqZf3yhKu8r2HYxTkpmzEA2C5vAHJ37rP9hPvAkUWoRr8eVGBk7RBh4Pwe6WkHNeiKVKQkmphTE1ErvqFBaH) | 3.765 |
| 03:21:54 | [`C9eKmDfy…`](https://solscan.io/tx/C9eKmDfyhwNX15SiMGjKvULNDvBGv5P6DjCa2f8ecmAUDZ429kVxa8t3GuTzHxKJHuDuNovKcF13jsArkxysRb8) | 0.740 |
| 03:21:57 | [`5Mbv7EXS…`](https://solscan.io/tx/5Mbv7EXSMcTR18jiq2pu8HVse3bJUgLZNndvXmvXykuzuVunhP4MvxMZpznVK36ezwjGGKss6SdNZUz7T8L8RoDD) | 1.174 |
| 03:22:04 | [`62bEi2Rd…`](https://solscan.io/tx/62bEi2RdcEXn3pfXCzZUyTTQsqAgZhgm42KbK8aWdU7murmrKKv2U89oFsKuJjC1U811TvHnKZkA9Cn9nHCPkCqf) | 0.982 |
| 03:22:08 | [`3Q86gjQH…`](https://solscan.io/tx/3Q86gjQHquytSFTs8RmK4nZiccKt9xJ3vAe6iBp4aRU2J84bz8MtbZXEKZ16k5cDqA44dBvaKsEhw5vyR9vwi9m8) | 0.373 |
| 03:22:15 | [`3NNpYQyR…`](https://solscan.io/tx/3NNpYQyRTbT5ia4uqkSGoaBv2X8z3RhhfySN6ZwGxS2hGWkF36h7TtPabFJHU6ptgL5MNAXtcqs6zXDunihPyTLt) | 3.338 |
| 03:22:20 | [`pqLJgqSA…`](https://solscan.io/tx/pqLJgqSAhZnGt6iNwBXLxGNHbqcoWSCCc69DNM7exDKQiTHimAT6wfDk9RuL9NkWSz4wvE9MF6Syz9Y2bpt3ZWQ) | 1.573 |
| 03:22:25 | [`3cB6AHX9…`](https://solscan.io/tx/3cB6AHX9uwzwJK6YnduPzJYTHDTPqDudK6VYh4rdP2awswAXdNugxiWdw16BmrvYQFky3ZcmKMfxAUBin4emYLsK) | 0.123 |
| 03:22:31 | [`3gV39FsR…`](https://solscan.io/tx/3gV39FsRgvXsCbaQf9H3hTK6PDxmUCbC7XUxjgg1DeKEpyZcBEiGoshe14yawLQSm9FNcRwPcebA8i9rSGx23yvg) | 0.967 |
| 03:22:34 | [`5m48m3NH…`](https://solscan.io/tx/5m48m3NH9Zg3YYjmCre8s9Byf2ZacZ5qXaRgD4zihtRg6CEQrF4Kse4BY8u7ozBEcyvWXaKUXYYzLjHEZsuxQ8cJ) | 0.134 |
| 03:22:40 | [`5JP92weP…`](https://solscan.io/tx/5JP92weP42mPKBS4pRajt6YiuyTvq8YkAdCKam3bWLss69BR8vKU9Yky8EwHmNYtebcDmtHfqGeor2DBm3RF2Y1j) | 0.290 |
| 03:22:44 | [`2RM5sgkC…`](https://solscan.io/tx/2RM5sgkCHLu5EisWTakavCHcUErNZn3LCBeQozUtJY7mjoT1ms75WbNGKSmBNdYw6cTZetfXFqvFy4oAgqfyj9WA) | 0.129 |
| 03:22:48 | [`3jd3DamH…`](https://solscan.io/tx/3jd3DamHnn4rfHNt21pq4y42re2opeTEp5Q9JmFJorKcPxg9iBC5vNtNmpm5LB81ScbndtnfRH1YSrpaWSnWvjEq) | 0.313 |
| 03:22:52 | [`4t7QaUJM…`](https://solscan.io/tx/4t7QaUJMRPKw3YmV3fibrLccsgkZjJJZkwBrr94oRJ3NAgnMR7Uz251EJyK2kBZ6uXngCevFeu2dVXU2qTbSHWYe) | 0.254 |
| 03:23:03 | [`zRcA4pze…`](https://solscan.io/tx/zRcA4pzeybQ2Vtm8w8ohSkWKn1HvokgBuNECyHp75UHVS6HDs3oeiCgs58qmjrhAw324iD163YG1ihmHkbEyrom) | 0.359 |
| 03:23:07 | [`3t4U7odK…`](https://solscan.io/tx/3t4U7odK9csix6fd42eNsBqwMC59AkhpQ2AwzTweZ8yhp75WiX7PA3t9gEBZy9EwLBHB5TZB6b1cAD7enJRq5mC1) | 0.028 |
| 03:23:20 | [`5woAt7zx…`](https://solscan.io/tx/5woAt7zxUkBThFztueXYjhdmQd66kC4c4jDSkYAos1ctmTfkyvoRCTRpim9ZL9s4JentrBP9dqZ73mF4twj5wMwE) | 0.484 |
| 03:25:39 | [`3ocsLvJk…`](https://solscan.io/tx/3ocsLvJk9h7nqNM3ACjo4x6SRkY1UUAAQMRvhHg3aEkXqtmUpk7q3xxAcsGpJHFpYaVbsN3wYSadNTrGBC424Fq9) | 2.309 |
| 03:34:41 | [`3g2cQCpH…`](https://solscan.io/tx/3g2cQCpH7FyF1wBH8kTpguompMuju5vU7fq5E6xe4GQRdNTLsJPTNUktMwP6jBmHQrZBFqUTG6Cn1ZgikxbPq7yR) | 8.613 |
| 03:55:25 | [`2bvCQYqa…`](https://solscan.io/tx/2bvCQYqa96untQtnnQ7VfdcUQnvZL68tCeZ1X17axgYsds5Dz29pvAbE91GifPK9oSiQJXEhJgXsEYDgWydJ9uBW) | 14.430 |
| **Total (23 payouts)** | | **93.547** |

[`diary/data/2026-12-13-openface-onchain.json`](data/2026-12-13-openface-onchain.json) has every payout with its full signature, time, cranker and exact SOL amount, plus every deployer action.

No one has cranked a payout since 03:55 UTC on Dec 11, so 86.01 SOL is sitting in the vault. Anyone can trigger it, OpenFace included, and it can only land in `6JKn…`.

---

## 2. Proof that `6JKn…` is OpenFace's wallet and not a look-alike

OpenFace (openface.co, GitHub org [`openface-ai`](https://github.com/openface-ai)) is a BitTorrent and P2P archive for open AI model weights, launched Dec 10, 2026, by anonymous maintainers.

| Evidence | Where | What it says |
| --- | --- | --- |
| Donation address | [`openface-ai/openface` → `web/site-config.json`](https://github.com/openface-ai/openface/blob/main/web/site-config.json) | `"crypto": { "btc": "bc1paphr…", "eth": "0x784d…9090", "sol": "6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj" }` |
| When it was added | commit [`1239170`](https://github.com/openface-ai/openface/commit/1239170) "Initial OpenFace v0.1.0 release", **2026-12-10 13:28:57 UTC** | The SOL address is present in the very first commit, **11 h 54 min before the coin was created** (2026-12-11 01:22:54 UTC). The coin copied the project's address; the project did not add the coin's address. |
| Later edits | commit `1aec594` (Dec 12) | Changed only `contact_email`. The SOL address never changed. |
| How the site uses it | `web/index.html` | A "Contribute" modal that loads the crypto addresses from `/site-config.json`. `.github/FUNDING.yml` points GitHub's Sponsor button to `https://openface.co/#contribute`. |
| Project's token policy | [`openface-ai/.github` → `GOVERNANCE.md`](https://github.com/openface-ai/.github/blob/main/GOVERNANCE.md), §4 lines 25–26 | "No paywalls on open weights, no proprietary lock-in, and **no speculative project tokens**." / "Community donations and sponsorships go solely toward shared infrastructure (reference catalog servers, public trackers, and bandwidth)." |
| Site copy | `web/index.html` | "No paywalls and **no tokens**. OpenFace stores only metadata (~$40–50/mo VPS baseline…)." |
| Any mention of the coin | Both repos, latest commit [`1fced2a`](https://github.com/openface-ai/openface/commit/1fced2a) (2026-12-13 09:06 UTC) | **None.** No CA, no "pump", no "$OPENFACE". "No tokens" is still on the page. |

So the receiving address is the project's own, published before the coin, and it is unchanged today. The project has never endorsed a token, and its written policy is against one.

---

## 3. What OpenFace's wallet did with the money

The wallet has 49 signatures in total. The first is at 01:22:54 UTC, the coin's launch second; it was empty before the coin.

| UTC | Tx | What happened |
| --- | --- | --- |
| Dec 11 01:22:54 | [`425XaUGf…`](https://solscan.io/tx/425XaUGf3r9sBkV8YQdm7ZkDEeiqKMG8B9DvpJLF7kPo8HDYTet9u66EJSSHbi11J2HYq4fJnfKAGMd8X2QMTwec) | **Received 100,000,000 OPENFACE (10% of supply) from the deployer.** Still held, never sold. |
| Dec 11 01:49 – 03:55 | 23 txs (table above) | Received **93.547 SOL** of creator fees. |
| Dec 11 05:42:48 | [`2f9tQFkj…`](https://solscan.io/tx/2f9tQFkjg9PnpuC6azxgcexXKx7jJAQdFHzmYwGZwKUgsTgxFWC1BTvV6Njcpmj74PmKbu5ttNZQcnBkNP9LfanR) | **Signed by the wallet itself:** swapped 46.78 SOL → 2,668.84 USDC. The 22.88 USDC touching `9yj3zvLS…` is swap routing. |
| Dec 11 05:47:03 | [`5CCbp5cS…`](https://solscan.io/tx/5CCbp5cSHyzYqWq5K7aRD5vrHciX3q6LoHdLvumRX7EEYp71W8251dJeH5uCctpLuQ1o8dLU3ERkvFAaSSD7vkqm) | Sent **218.26 USDC** → `8uGpwE5tcHGG5jXX2LPcJaAU4h1FYCMNiMxXySvc2fQ8` (a wallet active since Nov 4) |
| Dec 11 06:26:58 | [`Y9cQpWh1…`](https://solscan.io/tx/Y9cQpWh1RUjrxH5N1f5uDzsyDtMsbkQDsvsHGf6vCT3k12tUXHvVMEZxVuzxqdN1b4bxVuKKNDjVk1Zg9p93B5F) | Sent **87.21 USDC** → `K6rYguvxh1FXtxVVAgbrx1Bu5xiA5YQ49gsgComXATk` (new address) |
| Dec 12 04:51:36 | [`uSrwndBW…`](https://solscan.io/tx/uSrwndBWyWr3hdyMyZBctDAWrjV79877Hy8mJkGPFWPFzmFQGsVLdsBGjwDdHedkJxX8e1WYjziPqTiStdTGvNM) | Sent **218.37 USDC** → `G8U6H4L7rptoRXCEk4LAXjwGsPp8azbrsTSYBPCDi7Cw` (a wallet active since Nov 4) |
| after each send | e.g. [`2EK4ABcE…`](https://solscan.io/tx/2EK4ABcEDC4C6fUv1MxYQ8XtKv1MfvdVVFU9MYMBzt3a7jjP5E3UKWGWuSnnHrc6NDTHY5QLUc2gJ7XX8iDjSWd2) | **Address poisoning.** Scam wallets that copy the recipient's first and last characters (`8uGpUuTP…`, `K6rYaRLx…`, `G8U6BzeV…`, `G8U6mJ4D…`) sent USDC dust, hoping the owner copies the wrong address next time. This is not OpenFace activity. |

**Wallet now:** 46.7737 SOL, 2,145.002246 USDC, 100,000,000 OPENFACE, plus spam (`89sjR9ZA…` 4.05, `APSCmpHM…` 10, one spam cNFT). There has been no activity since Dec 12 04:53 UTC.

Whoever holds this key, OpenFace or someone who controls its published address, is clearly receiving and using the fees. Nothing on-chain says what the three USDC payments (523.84 total) were for. I am not guessing.

---

## 4. Who launched the coin, and what they made

| | |
| --- | --- |
| Deployer | [`gVDXhoGbePACvSqN7CZBtQXFW9eyJwsgudPEwSydAkx`](https://solscan.io/account/gVDXhoGbePACvSqN7CZBtQXFW9eyJwsgudPEwSydAkx). A bot with 30,000+ transactions going back to at least Nov 24. Its first funding source was not reached. It now holds 25.43 SOL. |
| Launch tool | The GeckoTerminal description says "Deployed using https://j7tracker.io". |
| Linked socials | Website `openface.co/#contribute`. The X link is a post by `@esotericpigeon`. That account publicly launches coins about real projects and says it "redirects creator rewards" to them (e.g. $STONKS). **No on-chain link between `gVDX…` and @esotericpigeon was found.** Treat it as likely but unproven. |

**Its trades on OPENFACE.** It has 26 transactions on its OPENFACE token account [`B6QFTFjT…`](https://solscan.io/account/B6QFTFjTn5Ci7iNJc8eiHZjkUjVWAr8bVjBtfqQHDTsA), all of them read:

| UTC (Dec 11) | Tx | Action | OPENFACE | SOL |
| --- | --- | --- | --- | --- |
| 01:22:54 | [`4mAgSs85…`](https://solscan.io/tx/4mAgSs8597hJQHspMn6M4M9ZbLhhFT53f3W1WpkEJ4X8MNjjm7PY6Dum3LDtoDgkW2QJAdN5K7rwSjknLzWsQ7xW) | `CreateV2` + dev buy | +487,727,273 (48.8%) | −25.5626 |
| 01:22:54 | [`3kZuLkq5…`](https://solscan.io/tx/3kZuLkq5DSaNdtXMjY6aHvJeYMyNgGNyBS93RQpq1ZfcQsZmcLFXG1iRScqerF4Xf9HKFmTthZfwQ5MLsxpDRixv) | Fee split → OpenFace 100%, admin revoked | — | −0.0031 |
| 01:22:54 | [`425XaUGf…`](https://solscan.io/tx/425XaUGf3r9sBkV8YQdm7ZkDEeiqKMG8B9DvpJLF7kPo8HDYTet9u66EJSSHbi11J2HYq4fJnfKAGMd8X2QMTwec) | Gift to OpenFace wallet | −100,000,000 (10%) | −0.0008 |
| 01:22:55 → 01:23:00 | 23 sells, starting [`3gHUiowH…`](https://solscan.io/tx/3gHUiowHiqa55JwBxc6tWaunJFMDbdhdCuxzcXoUUjxWgRS69aapbZCjKdYitEnwdHyD6gDPnA5fSb9rTRMiFetD) | Sold ~10% of the remaining bag per tx into sniper buys | −387,727,273 (38.8%) | **+39.1683** |
| 16:08:31 | [`y4w2Rm7E…`](https://solscan.io/tx/y4w2Rm7EAGqJkPk3VXiMgsE5VfDeeJa6in62HwcrPAv1rU7YKdxv3fKHVEZJwFMJ2Jxqn3v3vWMjtgA6cXc8WtR) | Closed the empty token account | 0 | +0.0196 rent |

- **Trade result:** 39.17 − 25.56 = **+13.6 SOL (≈ $780)** in 6 seconds. The balance hit zero at 01:23:00. It also kept 0.0999 SOL of pre-split creator fee in its own vault.
- **Compare:** OpenFace has received or is owed about **179.6 SOL** in fees, plus the 10% bag. The deployer's personal gain is small next to what it routed to the project. That fits the "launch for a real project, keep a small dev-sell" pattern, not a classic rug of the cause. But the deployer did dump 38.8% of supply on day-one buyers.
- Because the split went live in the same second, the deployer's own 23 sells also paid creator fees to OpenFace.

**Same playbook, same night.** At 01:14 UTC the same wallet launched **Otto (OTTO)** `FazVJvzupeQhoEeXQjAnXJVaLn2vbxtY6WRrerf1pump`, with an identical locked 100% fee share to `EkHDqWMzESfkxBEyGsewaDcn1F7bPSj2mW7tNx8r179W`. Otto never graduated, and `EkHD…` has a single transaction. This is a repeatable launch template, not a one-off made for OpenFace.

---

## 5. Noise to ignore

At 01:27:48 UTC, spam bot `BKXx8UP8r964KmCpoi5rHETejPkR2SNZGYgJE9CsEWhk` created fee configs that also name `6JKn…` at 100%. They belong to three copycat coins titled "Real Humans Buying Kreos?":

- `417gRQQ2…pump`
- `C3RHTsi3…pump`
- `GDCtdxhf…pump`

All three have 0 SOL in their bonding curves. They pay nothing and have nothing to do with the real OPENFACE. They do show that **anyone can point a coin's fees at any wallet without the wallet owner's consent.** That is exactly why the project side (section 2) matters more than the routing alone.

---

## 6. Timeline (UTC)

| Time | Event |
| --- | --- |
| Dec 10 13:28:57 | OpenFace's first commit publishes SOL donation address `6JKn…` |
| Dec 11 01:14 | Deployer `gVDX…` launches Otto with the same fee-gift template |
| Dec 11 01:22:54 | OPENFACE created; dev buy of 48.8%; fee split → `6JKn…` 100% and admin revoked; 10% gifted to `6JKn…` |
| Dec 11 01:22:55 – 01:23:00 | Deployer sells its remaining 38.8% in 23 txs (+39.17 SOL) |
| Dec 11 01:25:02 | Bonding curve completes; PumpSwap pool created |
| Dec 11 01:27:48 | Spam bot names `6JKn…` on three dead copycats |
| Dec 11 01:49 – 03:55 | 23 permissionless payouts: 93.547 SOL to OpenFace |
| Dec 11 05:42 | OpenFace wallet swaps 46.78 SOL → 2,668.84 USDC |
| Dec 11 05:47 / 06:26, Dec 12 04:51 | OpenFace wallet sends 218.26 / 87.21 / 218.37 USDC |
| Dec 11 16:08 | Deployer closes its empty OPENFACE account |
| Dec 13 09:06 | OpenFace's latest commit: still "no tokens", no mention of the coin |
| Dec 13 15:19 | Snapshot: 86.01 SOL waiting in the vault; market cap $29K |

---

## 7. What this means for a trench trader (book lens)

| Book check | Read |
| --- | --- |
| Narrative ("real project gets the fees") | **True on-chain and locked.** This is the strongest kind of fee-gift coin: the recipient is the project's pre-existing, self-published address. |
| Official? | **No.** Policy says "no speculative project tokens". Expect no endorsement, and possibly a public disavowal. A disavowal is the main narrative risk. |
| Overhang | The OpenFace wallet holds **10% of supply** and has already sold SOL for USDC. It has not touched the tokens, but it could. The top 10 hold 52.6%. |
| Dev | Fully out within 6 s, about +13.6 SOL. The dev bag is no longer a dump risk. It already happened. |
| Flow | 24h volume of $48.7K on $11.3K liquidity; −21% in 24h; market cap is down from launch levels. Fee income to OpenFace now runs at ~0.95% of volume, about $460 per $48K day. |
| Catalyst to watch | Any OpenFace acknowledgement, such as a thank-you or a disclosure of how the fees are used; a crank of the 86 SOL vault; movement of the 100M bag. |

The book's rule still applies: a good cause is not a bid. The fee link makes this coin honest about where fees go. It says nothing about whether the price goes up.

---

## 8. Limits of this analysis

- I could not load openface.co (DNS failed from this environment) or the @esotericpigeon / @openface_ai posts. Everything about the project comes from its two public GitHub repos. Ownership of `6JKn…` is inferred from the project publishing it; no off-chain statement from OpenFace confirms it.
- The deployer's original funding source was not traced; its history goes past 30,000 transactions.
- The ~0.95% fee rate comes from sampled PumpSwap trades. pump.fun's creator fee tiers change with market cap.
- USD figures use SOL ≈ $57.6 at the snapshot.
- This is research, not investment advice.

## How to re-check it yourself

1. Derive the config PDA: `find_program_address(["sharing-config", mint], pfeeUxB6…)` → `5yaWeA66…`.
2. Read `5yaWeA66…`. Layout: 8-byte discriminator, bump, version, status, mint, admin, `admin_revoked`, then `vec<{address, share_bps}>`. You should see `admin_revoked = 1` and one shareholder `6JKn…` at 10000.
3. Read `web/site-config.json` at commit `1239170` in `openface-ai/openface`. It has the same `sol` address.
4. Check the WSOL balance of `8ucCU7tG…`. That is the fee waiting for OpenFace.

Sources: Solana mainnet RPC, the pump.fun program IDLs and docs (`pump-fun/pump-public-docs`), DexScreener and GeckoTerminal APIs, and the GitHub repos `openface-ai/openface` and `openface-ai/.github`. The raw evidence is in [`data/2026-12-13-openface-onchain.json`](data/2026-12-13-openface-onchain.json).

---

## One-page summary

The whole research on one image (2160 × 2700 PNG), ready to save and share:

![OPENFACE deep analysis — one-page summary](img/2026-12-13-openface-summary.png)

[Open the full-size image](img/2026-12-13-openface-summary.png)

### 一页总结（中文版）

Same content in Chinese (2160 × 2700 PNG):

![OPENFACE 深度分析 — 一页总结（中文）](img/2026-12-13-openface-summary-zh.png)

[打开原尺寸图片](img/2026-12-13-openface-summary-zh.png)

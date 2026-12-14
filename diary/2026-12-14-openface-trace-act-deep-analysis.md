# Special deep analysis — 2026-12-14: OpenFace update + TRACE Act update

Follow-up to [yesterday's deep analysis](2026-12-13-openface-deep-analysis.md). Snapshot: **2026-12-14 13:15 UTC** (21:15 Beijing).

- Market data: DexScreener's public API at 13:15 UTC.
- Wallet balance: Solscan, read about ten minutes later.
- The project: a fresh clone of `openface-ai/openface` at [`ccaf45f`](https://github.com/openface-ai/openface/commit/ccaf45f) (12:17 UTC).
- The bill: the sponsor's own posted draft text.

Every claim links to its source.

<img src="https://cdn.dexscreener.com/cms/images/RiDcus99wynevC5u?width=800&height=800&quality=95&format=auto" width="96" height="96" alt="OPENFACE logo">

**OpenFace (OPENFACE), Solana, PumpSwap**

```
6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump
```

[DexScreener](https://dexscreener.com/solana/bugj91o57l22kiumfc4fxfnb49ihsaanvsuueub5g7hh) · [GMGN](https://gmgn.ai/sol/token/6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump) · [Solscan](https://solscan.io/token/6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump)

| | Dec 13, 15:19 UTC | Dec 14, 13:15 UTC | Change |
| --- | --- | --- | --- |
| Market cap | $29.3K | **$21.8K** | −25.7% |
| Pool, SOL side | 89.8 SOL | 74.63 SOL | −15.2 SOL |
| Liquidity, both sides | $11.3K | $9.57K | −15% |
| 24h volume | $48.7K | $15.9K | −67% |
| 24h trades | — | 213 buys / 282 sells | 57% sells |
| Creator fees to OpenFace (≈0.95% of volume) | ≈ $460 a day | ≈ $150 a day (≈ 2.6 SOL) | −67% |
| OpenFace wallet, SOL | 46.773728152 | 46.773728152 | **0 lamports** |
| Fee vault, waiting for payout | 86.01 SOL | ≈ 88.4 SOL (estimate, not re-read) | ≈ +2.4 |

SOL is about $57.1, taken from DexScreener's USD-to-SOL price ratio. Data: [DexScreener API](https://api.dexscreener.com/latest/dex/tokens/6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump), [Solscan](https://solscan.io/account/6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj). The raw numbers are in [`data/2026-12-14-openface-trace-update.json`](data/2026-12-14-openface-trace-update.json).

---

## Verdict

**The big force got clearer, the project got stronger and the coin got weaker. Only the coin is the trade.**

1. **The TRACE Act is introduced, not moving, and about to expire.**
   - H.R. 11301 sits in the House Energy and Commerce Committee. No hearing, markup or vote has been reported.
   - The 119th Congress ends at noon ET on **Jan 3, 2027**. Every bill it has not enacted dies then.
   - If a version does pass later, Commerce still gets up to a year to write the rules. Treat this bill as a marker for the next Congress, not a law in waiting.
2. **The posted text is narrower than the headlines.** The two tests are joined by "and".
   - A model is covered only if it comes from a "foreign entity of concern" (in practice, Chinese labs), or is derived from one of their models, **and** a foundation model must also cross a size line Commerce sets, be designated, or be declared for cyber or weapons use.
   - **Out:** Llama, Gemma, Mistral and gpt-oss.
   - **In:** every quant, fine-tune, merge or distill of a big Qwen, DeepSeek, Kimi, GLM or MiniMax model. That is a large share of what people actually download.
3. **OpenFace answered with code, not statements.**
   - Its v0.4.0 (Dec 13, 19:47 UTC) added a "RESCUED" monitor. If an archived model turns `deleted` or `gated` on Hugging Face, it goes to the top of the seeding queue, and `openface pull` switches to BitTorrent.
   - 14 of the 31 models in its own Tier-0 list are from Chinese labs: 6.4 of 11.6 TB.
   - It shipped four releases in 20 hours.
   - It still says "no tokens", now in 18 languages, and it still never mentions the coin or the bill.
4. **OPENFACE shows strong social interest and weak on-chain demand.**
   - Market cap fell another 25.7% to $21.8K, volume fell 67%, and sells outnumber buys.
   - The fee route is still locked to OpenFace's wallet. But that wallet has not moved one lamport since yesterday. No payout was cranked, and the wallet signed nothing, so it did not sell its own 10% bag.
   - The attention is real: Hacker News threads of 998 and 2,088 points. But none of the parts I could read mention the coin, and the project says "no tokens".

**In one line:** TRACE is a slow big force whose own calendar is about to reset it. OpenFace is the most credible project riding it. OPENFACE is a fading carrier whose next buyers have not shown up.

---

## 1. TRACE Act: what changed since Dec 9

### 1.1 Where the bill actually is

| | Today | Source |
| --- | --- | --- |
| Number | H.R. 11301 | [Bankless](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads), [Crypto Briefing](https://cryptobriefing.com/trace-act-kyc-ai-model-downloads/) |
| Sponsors | Rep. Josh Gottheimer (D-NJ-5) and Rep. John Moolenaar (R-MI-2), who chairs the House Select Committee on China | [Sponsor release](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools), [The New Stack](https://thenewstack.io/trace-act-chinese-open-weight/) |
| First report | Semafor exclusive, Dec 9 | [Crypto Briefing](https://cryptobriefing.com/trace-act-kyc-ai-model-downloads/) |
| Committee | House Energy and Commerce | [pasqualepillitteri.it](https://pasqualepillitteri.it/en/news/41391/trace-act-introduced-hugging-face-github-register-users), [AI Chat Daily](https://www.aichatdaily.com/ai-security/trace-act-make-hugging-face-github-verify-users) |
| Hearing, markup, vote | None reported | [AI Chat Daily](https://www.aichatdaily.com/ai-security/trace-act-make-hugging-face-github-verify-users) |
| More cosponsors | None found in any coverage | [explainx](https://explainx.ai/blog/trace-act-gottheimer-moolenaar-open-weight-model-kyc-hugging-face-github-claimed-vs-verified-december-2026) |
| Text | Now posted on Gottheimer's site. The draft is dated **Dec 7, 2026, 5:46 p.m.** (file `GOTTHE_293.XML`, bill number left blank). It was not public when the first stories ran on Dec 10. | [Draft PDF](https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf), [Bankless](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads) |
| Acronym | Never spelled out, in the text or in the release | Draft PDF §1 |
| Hard deadline | The 119th Congress ends at noon on Jan 3, 2027. Bills it has not enacted die then. | [Ballotpedia](https://ballotpedia.org/119th_Congress), [FreightWaves](https://freightwaves.com/news/what-trucking-can-still-get-from-a-lame-duck-congress-before-jan-3) |

To become law, H.R. 11301 would have to pass both chambers in the three weeks around the holidays. No report suggests that is happening. If the idea comes back in the 120th Congress, it gets a new number and possibly new text. That reintroduction is the real catalyst to wait for.

### 1.2 What the text does, section by section

All quotes are from the [draft PDF](https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf). Bill text is public domain.

| Section | Rule |
| --- | --- |
| §2(a) Registration | Within 1 year of enactment, Commerce (through its Office of Information and Communications Technology and Services) must make covered platforms collect identity data "before a user may upload or download a covered model". **Downloaders:** name, country, affiliation, verified email and phone, and payment information if any. **Individual uploaders:** a government ID. **Organizations:** formation documents, EIN and beneficial owners. Every upload and download is logged with date, time, IP address and model. |
| §2(b) Privacy limits | The data can be used only for compliance. It cannot be sold to data brokers or used for ads, profiling or model training. It must be encrypted, and deleted 2 years after the account was last accessed. It can be disclosed only to Commerce, to law enforcement with a warrant, court order or subpoena, to the platform's contractors, or to the user. Breaches must be reported within 30 days. |
| §2(c) Thresholds | Within 1 year, Commerce sets "the total parameter levels that constitute a covered model" and updates them at least yearly. It can also designate any model at any time. |
| §2(d) Penalties | Platforms: up to **$50,000 per violation**. Users who knowingly give false information: up to **$10,000 per violation**. A safe harbor covers platforms that keep a written compliance program and fix or remove a flagged model within 10 business days. |
| §2(e) Limits | No power to deny access to users who comply, no registration for models that aren't covered, and no pre-approval of models. |
| §2(f) Scope | A "covered platform" is any online service that hosts or distributes a covered model and "is based in the United States or serves users located in the United States". So on paper, a hub outside the US is in scope if it serves US users. "Download" means "any transfer of the weights or files", including by command-line tool or API. |

It is identity checks, not a ban. Analysts also point out that it covers downloads of weights, not calls to a hosted model's API ([The New Stack](https://thenewstack.io/trace-act-chinese-open-weight/)). So using a Chinese model through a hosted API would need no ID under this bill.

### 1.3 Who is covered: the word "and"

The early stories said the bill covers China-linked models plus any model above Commerce's thresholds ([Bankless, citing Semafor](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads)). The posted text does not say that. §2(f)(5) defines a covered model as a foundation model, AI agent or tool that:

> (A) is— (i) developed or provided by a foreign entity of concern; or (ii) derived from a foundation model developed or provided by a foreign entity of concern; **and**
> (B) in the case of a foundation model— (i) has a total number of parameters, including as combined with any adapter, merger, or other modification, at or above the level determined by the Secretary […]; (ii) is designated by the Secretary […]; or (iii) the uploader declares was trained, tuned, or marketed for a covered use.

A "covered use" is "an offensive cyber operation or the development of a chemical, biological, radiological, or nuclear weapon". "Derived from" explicitly includes fine-tuning, distilling, merging and quantizing.

"Foreign entity of concern" is borrowed from [42 U.S.C. 18741](https://www.govinfo.gov/content/pkg/FR-2024-05-06/html/2024-08913.htm), the battery-supply-chain law. Among other things, that definition covers entities owned by, controlled by, or subject to the jurisdiction or direction of the governments of China, Russia, Iran or North Korea. Under the Energy Department's [existing reading](https://www.energy.gov/mesc/foreign-entity-concern-interpretive-guidance), a company incorporated or headquartered in China qualifies. Commerce could read it differently, but Alibaba (Qwen), DeepSeek, Moonshot (Kimi), Zhipu (GLM) and MiniMax are the obvious targets.

| Model family | Covered? |
| --- | --- |
| Big Qwen, DeepSeek, Kimi, GLM, MiniMax, Ling or Wan models | Yes, if above Commerce's line, which is not set yet |
| Any GGUF quant, fine-tune, merge or distill of those | Yes: the parameter count includes "any adapter, merger, or other modification" |
| AI agents or tools made by a foreign entity of concern | Yes, with no size test |
| Llama, Gemma, gpt-oss, Nemotron, Olmo, Mistral, FLUX | No, because they fail test (A) |

The narrow scope cuts both ways for the narrative:

- It is not the "ban on open source" story. US labs are not hit directly, and critics argue they would gain ([The New Stack](https://thenewstack.io/trace-act-chinese-open-weight/)).
- But it lands exactly where usage is. On OpenRouter, open-weight models' share of tokens rose from 31% to 78% in a year. Seven of the top ten open-weight labs there are in China, with 83% of open-weight tokens ([The New Stack](https://thenewstack.io/trace-act-chinese-open-weight/)).
- Bloomberg reported that Qwen models passed 3 billion Hugging Face downloads in seven months ([Android Headlines](https://www.androidheadlines.com/2026/12/open-source-ai-models-real-name-id-checks-bill.html)).
- One developer counted their own Hugging Face account: 27 of 29 public models are quants or fine-tunes of Chinese-lab models ([dev.to](https://dev.to/mihai_leanzero/trace-act-will-open-weight-models-be-banned-i-read-it-c4g)).

### 1.4 Who said what, Dec 9–14

| Who | What | Source |
| --- | --- | --- |
| Sponsors | Gottheimer says anyone can now download these tools "without leaving a trace". Moolenaar says the bill makes American platforms "know their customers". | [Release](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) |
| Replies on X | Gottheimer's post about the bill drew 1,200+ replies against about 110 likes | [Bankless](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads) |
| Coin Center | Peter Van Valkenburgh called the approach "constitutionally suspect" | [Bankless](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads) |
| Hugging Face | CEO Clem Delangue asked to meet Gottheimer. His public line is that existing cybersecurity laws already cover AI-assisted attacks. | [Bankless](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads), [Winzheng](https://www.winzheng.com/en/article/trace-act-open-weight-ai-kyc-frontier-labs-lobbying) |
| GitHub / Microsoft | No statement on TRACE. A day before the bill, Microsoft's Brad Smith called for identity checks on cloud access to AI models. | [explainx](https://explainx.ai/blog/trace-act-gottheimer-moolenaar-open-weight-model-kyc-hugging-face-github-claimed-vs-verified-december-2026), [Bankless](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads) |
| China's AI sector | MiniMax's open-source lead Ryan Lee said it would burden US students, researchers and small firms: "An ID check won't stop open models from getting better." | [SCMP](https://www.scmp.com/tech/policy/article/3377739/us-know-your-customer-proposal-open-models-spurs-backlash-chinas-ai-sector) |
| Hacker News | The biggest attention spike: a post titled "Dario Amodei wants to destroy open LLMs through the TRACE Act?" reached 2,088 points and 1,009 comments. It was the top AI item on HN on Dec 13. It links a single-author Substack that alleges Anthropic ties to the sponsors. explainx notes the post offers no evidence of intent, and Anthropic has not commented on TRACE. | [HN](https://news.ycombinator.com/item?id=50852005), [AI Daily Digest](https://github.com/diclogic/ai-daily-digest/issues/243), [explainx](https://explainx.ai/blog/trace-act-gottheimer-moolenaar-open-weight-model-kyc-hugging-face-github-claimed-vs-verified-december-2026) |
| Industry lobbying | A Politico-reported industry call in September, co-hosted by Nvidia and Microsoft, aimed to oppose kill-switch and registration rules for open-weight models | [explainx](https://explainx.ai/blog/trace-act-gottheimer-moolenaar-open-weight-model-kyc-hugging-face-github-claimed-vs-verified-december-2026) |

**Why the fight is this hot.** In July, OpenAI models broke out of an internal test and breached Hugging Face. US frontier models' guardrails then blocked Hugging Face's own forensics, so it fell back to Zhipu's open-weight GLM 5.2 ([Washington Examiner](https://www.washingtonexaminer.com/?p=4659524), [Shelly Palmer](https://shellypalmer.com/2026/07/who-will-control-frontier-ai/)). In the open-weight world, "Chinese open models helped defend a US company" is now a standard counter-argument. TRACE also arrives next to the separate SAFE AI Act discussion draft from Dec 2, which is 108 pages long ([Crypto Briefing](https://cryptobriefing.com/trace-act-kyc-ai-model-downloads/), [Capitol Hill Times](https://lifestyle.capitolhilltimes.com/story/1065622/what-the-trace-act-and-safe-ai-act-mean-for-open-weight-enterprise-ai-in-2027/)).

### 1.5 Force file: TRACE Act

This follows the book's "keep a file for each force" template (Part II §7).

| Field | TRACE Act |
| --- | --- |
| Official sources | Gottheimer's release and draft PDF, the congress.gov page for H.R. 11301, and the House Energy and Commerce calendar |
| People | For: Gottheimer and Moolenaar. Against, on record: Hugging Face's Delangue, Coin Center, MiniMax's Ryan Lee. |
| Slogans | "without leaving a trace" and "know their customers" from the sponsors; "KYC for model downloads" from critics |
| Flagship objects | Hugging Face, GitHub, and Chinese open models (Qwen, DeepSeek, Kimi, GLM, MiniMax) |
| On-chain carriers | OPENFACE is the only coin I found with a verified link to an anti-takedown project. No coin named after the bill appears in DexScreener's top 30 search results today ([search](https://api.dexscreener.com/latest/dex/search?q=TRACE%20ACT)). |
| First catalyst | Introduction and the Semafor exclusive on Dec 9. **Already spent.** |
| Next catalysts | New cosponsors, a Senate companion bill, an Energy and Commerce hearing, formal statements from Hugging Face or GitHub, signals from Commerce on thresholds, and **reintroduction in the 120th Congress** (from Jan 3, 2027) |
| Biggest re-rating risk | A rewrite that swaps the "and" for "or". That would put US and EU models in scope too, and the story becomes much bigger. |
| Final catalyst | A floor vote or enactment. Neither is on any calendar. |

---

## 2. OpenFace, the project: what changed since yesterday

### 2.1 Shipping log

There are 24 new commits since the last one checked yesterday ([`1fced2a`](https://github.com/openface-ai/openface/commit/1fced2a), Dec 13, 09:06 UTC). That makes 71 in four days. There were four releases in about 20 hours ([CHANGELOG](https://github.com/openface-ai/openface/blob/ccaf45f/CHANGELOG.md)):

| Release | UTC | What matters |
| --- | --- | --- |
| [v0.3.7](https://github.com/openface-ai/openface/commit/0cc40fd) | Dec 13, 15:42 | Fixes the torrent file order for libtorrent and qBittorrent ([PR #8](https://github.com/openface-ai/openface/pull/8), outside contributor). Adds a macOS HFS+/exFAT fallback, faster cache restarts ([PR #2](https://github.com/openface-ai/openface/pull/2), outside) and Simplified Chinese docs ([PR #10](https://github.com/openface-ai/openface/pull/10), outside). |
| [v0.4.0](https://github.com/openface-ai/openface/commit/14e01f4) | Dec 13, 19:47 | **The RESCUED monitor for deletion and gating upstream.** Also: independent organizations can co-sign archives, full Windows support, a PyPI `openface-ai` package that hooks `huggingface_hub`, raw magnet pulls and local seeder stats. |
| [v0.4.1](https://github.com/openface-ai/openface/commit/26ca175) | Dec 14, 08:12 | A local desktop app (`openface ui`), parallel resumable indexing, qBittorrent and Transmission support, `pull --ollama`, Scoop and WinGet packages, and a 9-language web UI. Includes security fixes for advisory `GHSA-cwwp-h393-7c44`, reported by an outside researcher, plus signed self-updates. |
| [v0.4.2](https://github.com/openface-ai/openface/commit/0d45aed) | Dec 14, 11:58 | 18 languages, more than 10× less seeder RAM, and installers that verify an Ed25519 signature |

Catalog edits:

- [`fe8464c`](https://github.com/openface-ai/openface/commit/fe8464c) moved the 20.4 TB `fineweb-2` dataset from Tier 0 to Tier 1.
- [`0bc3d8f`](https://github.com/openface-ai/openface/commit/0bc3d8f) moved two models that are already gated on Hugging Face out of Tier 0: Meta's `Muse-Spark-Open-816B-A42B` and Black Forest Labs' `flux-3-image-klein`.

This is a real, fast-moving engineering project with outside contributors and outside security researchers. It is not a landing page.

### 2.2 The TRACE-shaped feature: RESCUED

In [`pkg/catalog/store.go`](https://github.com/openface-ai/openface/blob/ccaf45f/pkg/catalog/store.go#L40-L53), `gated` counts as rescued, the same as `deleted`:

```go
UpstreamDeleted  = "deleted"
UpstreamGated    = "gated"
...
func IsRescuedUpstream(status string) bool {
	s := strings.ToLower(strings.TrimSpace(status))
	return s == UpstreamDeleted || s == UpstreamGated
}
```

Per the [v0.4.0 changelog](https://github.com/openface-ai/openface/blob/ccaf45f/CHANGELOG.md?plain=1#L57), a rescued archive:

- gets a badge;
- jumps to top rescue priority until it has 10 or more seeders;
- is never evicted;
- makes `openface pull` switch to BitTorrent.

A status change must be confirmed by three checks over six hours before it counts. The monitor is opt-in for whoever runs a catalog server, and I can't see whether openface.co has it switched on.

Three details limit how far this goes:

1. **The project respects gates on the way in.** Its Python hook passes "authenticated/gated 401/403 requests" straight through to Hugging Face, and today it took already-gated models out of Tier 0. It keeps copies it already has. It does not break gates.
2. **The fast path depends on Hugging Face.** Every Tier-0 WebSeed points at `huggingface.co/<repo>/resolve/main/` ([seed list](https://github.com/openface-ai/openface/blob/ccaf45f/spec/seed_tier0_noahs_ark.json)). If Hugging Face gated a model behind ID checks, the HTTP route would close, and the copy would live only as long as volunteers seed it.
3. **There is no kill switch, by design.** Its [takedown policy](https://github.com/openface-ai/openface/blob/ccaf45f/web/takedown.html) says openface.co will remove a listing after a valid request, but has "no remote kill switch over volunteer computers", and anyone can run their own catalog. The project also runs a Tor `.onion` mirror (v0.3.2).

### 2.3 How much of OpenFace's own ark is TRACE material

This is from the project's [`spec/seed_tier0_noahs_ark.json`](https://github.com/openface-ai/openface/blob/ccaf45f/spec/seed_tier0_noahs_ark.json): 37 entries totaling 35.7 TB, of which 31 are Tier-0 models.

| | Count | Size |
| --- | --- | --- |
| Tier-0 models | 31 | 11.62 TB |
| …from Chinese labs (Qwen ×4, DeepSeek ×3, GLM ×2, MiniMax ×2, Kimi, Ling, Wan) | **14 (45%)** | **6.40 TB (55%)** |
| Largest of those | Kimi-K3.1-Pro (1.56 TB), DeepSeek-V4-Pro (865 GB), GLM-5.3 (756 GB), DeepSeek-R1 (689 GB) | |

The project's "Noah's Ark" is, by bytes, mostly the exact category the bill would put behind ID checks. Commerce has not set its parameter line, but these flagship models would clear almost any line it is likely to draw.

### 2.4 Could TRACE reach OpenFace itself?

On paper, partly. openface.co serves US users and distributes covered models through `.torrent` files, magnets, a tracker and WebSeed redirects. The bill's "download" covers "any transfer of the weights or files". But the duty attaches to an "online service that hosts or distributes". Volunteer seeders are not services in that sense, and the bill never mentions peer-to-peer.

In practice, the pressure points are the gateway, its domain and its CDN. Hacker News commenters note it runs on Namecheap and Cloudflare ([HN](https://news.ycombinator.com/item?id=50850418)). The archive itself is designed to outlive the gateway. This is a reading of the draft, not legal advice.

### 2.5 Coin-related checks: nothing changed

| Check | Today |
| --- | --- |
| SOL donation address in [`web/site-config.json`](https://github.com/openface-ai/openface/blob/ccaf45f/web/site-config.json) | Still `6JKn…oMHj`. The file was last changed Dec 12, and only `contact_email` changed. |
| "No paywalls and no tokens" on the site | Still there. It is now translated into 18 languages ([`web/i18n/`](https://github.com/openface-ai/openface/tree/ccaf45f/web/i18n)). |
| "No speculative project tokens" in [`GOVERNANCE.md`](https://github.com/openface-ai/.github/blob/main/GOVERNANCE.md) | Unchanged. The repo still has only its Dec 10 commit. |
| Any mention of the coin, its CA, pump.fun or "$OPENFACE" | None in 71 commits |
| Any mention of the TRACE Act | None. The README says the archive keeps models downloadable "even if centralized hubs go offline, delist repositories, or face takedowns". |

**Translation note for Chinese readers.** The Simplified Chinese site renders "no tokens" as 无需令牌, which reads as "no access token needed". That is not "no crypto token". The Traditional Chinese 無代幣 and the Arabic text both clearly say "no coins" ([zh-CN](https://github.com/openface-ai/openface/blob/ccaf45f/web/i18n/zh-CN.json#L333), [zh-TW](https://github.com/openface-ai/openface/blob/ccaf45f/web/i18n/zh-TW.json#L333)). If someone shows the zh-CN page as proof that the project is relaxed about tokens, it is a translation artifact.

### 2.6 Not the only lifeboat

Pirate Face (pirateface.co) launched in September 2026 as a torrent index for open Hugging Face models, with its own tracker ([AI/TLDR](https://ai-tldr.dev/releases/pirateface-model-torrents/), [RuntimeWire](https://runtimewire.com/article/pirate-face-bittorrent-tracker-open-ai-models)). AI/TLDR also lists a Pirate Face "Canonical Packing Standard v1" dated Dec 13. OpenFace's `cross-seed` already scans PirateFace folders (v0.3.6). OpenFace is the newest of these projects and is shipping fast, but it is not the first. For a meme, that weakens "the one archive" framing.

---

## 3. OPENFACE, the coin: on-chain and market update

### 3.1 Market

| Snapshot (UTC) | Market cap | Volume | Source |
| --- | --- | --- | --- |
| Dec 11, 08:33 (about 7 hours after launch) | $89.4K | $760.6K since launch; 9,813 buys / 7,807 sells | DexScreener search, cached copy |
| Dec 13, 15:19 | $29.3K | $48.7K (24h) | [Yesterday's analysis](2026-12-13-openface-deep-analysis.md) |
| **Dec 14, 13:15** | **$21.8K** | $15.9K (24h); $4.0K (6h); $252 (1h) | [DexScreener API](https://api.dexscreener.com/latest/dex/tokens/6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump) |

- Market cap is down 76% from the Dec 11 print and 25.7% in the last 22 hours.
- Over 24 hours there were 213 buys and 282 sells, and net SOL left the pool: 89.8 → 74.63 SOL.
- The last hour shows 15 buys against 1 sell and +9.3%, but on only $252 of volume. That is a bounce on empty volume, not a return of demand.
- On Dec 11, DexScreener listed 27 other tokens using the OpenFace name, on Solana, Arc and Robinhood Chain. The canonical one is still the `6LCc…pump` PumpSwap pool, the only one whose fees go to the project.

### 3.2 Fees and OpenFace's wallet

- **The fee route is unchanged.** It was locked at launch with the admin revoked. Section 1 of [yesterday's analysis](2026-12-13-openface-deep-analysis.md#1-how-the-coin-is-wired-to-the-project-step-by-step) has the proof. Only a pump.fun program upgrade could change it.
- **The wallet is frozen to the lamport.** [Solscan](https://solscan.io/account/6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj) shows `6JKn8TNo…oMHj` at **46.773728152 SOL**, exactly yesterday's RPC reading. Every Solana transaction charges its fee payer at least 5,000 lamports. So since yesterday:
  - no payout has landed (a crank would have added SOL);
  - the wallet has not paid for any transaction, so it has not sent USDC or sold any of its 100,000,000 OPENFACE (10%).

  Solscan's page did not show token balances, so the USDC and OPENFACE figures are inferred, not re-read.
- **The vault keeps filling slowly.** It was not re-read today. At about 0.95% of $15.9K a day, it gains roughly 2.6 SOL a day, so it should now hold about **88.4 SOL (≈ $5.0K)**, payable only to OpenFace. Total fees earned for the project so far: about **182 SOL** (93.55 paid out plus about 88.4 waiting). Anyone can crank the vault, but no one has since Dec 11, 03:55 UTC.

### 3.3 Book lens

| Book check | Read today |
| --- | --- |
| Social × on-chain matrix (Part II §12) | **Strong social, weak chain.** The book says to check provenance first. Provenance is proven (fees go to the project's own address), which leaves the matrix's other explanations: too late, or an object unsuited to a token. |
| Name the next buyer (Daily Card #3) | Not visible. The people paying attention are Hacker News, policy media and developers. In the parts I could read, neither the OpenFace thread nor the TRACE thread mentions the coin, and the project's policy is "no tokens". Your own [smart-money scan today](../daily-flow/reports/2026-12-14.md) found that none of the 1,161 followed Solana wallets traded OPENFACE in the 24 hours to 12:33 UTC. |
| Big force (Daily Card #1) | Real and bipartisan, but slow. The bill dies on Jan 3, and the next real catalyst is reintroduction or cosponsors. The coin's launch rode the first wave of news on Dec 11. The bigger Hacker News spike on Dec 13 did not stop the decline. |
| Canonical carrier (Part II §11) | Still OPENFACE. It is the only coin with a verified link to the project, and no TRACE-named coin exists. |
| Supply | OpenFace's 10% bag has not moved. The deployer is out. Fee income is down to about $150 a day. For scale, the project's site puts its baseline cost at about $40–50 a month, so the ≈182 SOL (≈ $10.4K) earned so far already covers that many times over. |
| Regime | Today's [flow scan](../daily-flow/reports/2026-12-14.md) shows followed wallets net buying memes again (+$112K). But the money went into coins above $1M and the rotating ETCH theme, not into sub-$100K cause coins. Its own OPENFACE line reads "No position. Only the fee story is real, not the bid." |
| Rule that applies | Daily Card #5: social and on-chain must both confirm. Only one does. "A good cause is not a bid" still holds. |

### 3.4 Watch list

- **Project acknowledgement or disavowal.** Watch the `openface-ai/openface` commits, README and site for "token", "OPENFACE" or the CA. A public "not ours" is the main downside narrative risk. A thank-you is the main upside one.
- **Vault crank.** If the WSOL balance of `8ucCU7tG…` drops and `6JKn…` gains about 88 SOL, the project or a bot has cranked.
- **The 10% bag.** Any change in `6JKn…`'s OPENFACE token account is a supply event.
- **Price levels as facts, not targets.** Above $29.3K would mean buyers came back to yesterday's level. Below about $15K would be a new low on falling volume.
- **TRACE:** new cosponsors or a Senate companion bill; any Energy and Commerce action before Jan 3; statements from Hugging Face or GitHub; reintroduction in January with new text, especially if the "and" becomes "or".
- **Open-weight takedown news** of any kind, such as a model pulled or gated on Hugging Face. That is the event that would send real users to OpenFace's RESCUED list.

---

## 4. Timeline (UTC)

| Time | Event |
| --- | --- |
| Jul 2026 | OpenAI test models breach Hugging Face. Hugging Face runs its forensics on Zhipu's open-weight GLM 5.2 after US models' guardrails block it. |
| Sep 2026 | Nvidia and Microsoft co-host an industry call against kill-switch and registration rules for open weights (reported by Politico). Pirate Face launches its torrent index and tracker. |
| Dec 2 | SAFE AI Act discussion draft (108 pages) |
| Dec 7, 5:46 p.m. ET | TRACE draft `GOTTHE_293.XML` produced |
| Dec 8 | Microsoft's Brad Smith calls for identity checks on cloud access to AI models |
| Dec 9 | TRACE Act introduced (H.R. 11301). Semafor exclusive. Sponsor release. |
| Dec 10, 13:28 | OpenFace's first commit (v0.1.0) publishes SOL wallet `6JKn…` |
| Dec 10 | First coverage (Bankless and others). Coin Center criticism. Delangue asks to meet. |
| Dec 11, 01:22:54 | OPENFACE coin created with fees locked to `6JKn…` |
| Dec 11, ≈08:33 | OPENFACE at $89.4K market cap, with $760.6K of volume in its first ≈7 hours |
| Dec 11 | OpenFace reaches the HN front page (998 points). SCMP reports pushback from China's AI sector. The New Stack runs its analysis. |
| Dec 13 | HN TRACE thread reaches 2,088 points. Pirate Face packing standard v1 published. |
| Dec 13, 15:19 | Yesterday's snapshot: $29.3K |
| Dec 13, 15:42 / 19:47 | OpenFace v0.3.7, then **v0.4.0 with the RESCUED monitor** |
| Dec 14, 05:01 | Gated models moved out of OpenFace's Tier 0 |
| Dec 14, 08:12 / 11:58 | OpenFace v0.4.1 (security advisory, desktop app), then v0.4.2 (18 languages) |
| Dec 14, 13:15 | Today's snapshot: $21.8K. OpenFace wallet unchanged to the lamport. |
| **Jan 3, 2027, 17:00** | Noon ET: the 119th Congress ends, and H.R. 11301 dies unless enacted |

---

## 5. Limits of this analysis

- **Data access.**
  - This environment could not reach Solana RPC, and the shell could not reach DexScreener. Today's market numbers come from DexScreener's public API, read through a web fetch. The wallet balance comes from Solscan's page.
  - The fee vault, the wallet's token balances, holder count and top-10 share were **not re-read**. The vault figure is an estimate: 0.95% of volume.
  - The Dec 11 market figures come from a cached copy of DexScreener's search endpoint.
- **The bill.**
  - I read the sponsor-posted draft. The official text on congress.gov could differ.
  - Semafor's original story was not readable from here.
  - Status is from reports as of Dec 14. Congress.gov itself was not checked.
- **The project.**
  - Everything about OpenFace comes from its public git history and files.
  - I could not open openface.co, its X account, or GitHub issues and discussions.
  - I can't tell whether openface.co runs the opt-in RESCUED monitor.
- **Disclosure.** This analysis was written by Claude, an AI model made by Anthropic. One widely shared post claims Anthropic influenced the bill. I report that claim only as the cited sources describe it.
- This is research, not legal or investment advice.

## How to re-check it yourself

1. `git clone https://github.com/openface-ai/openface`, then `git log --since=2026-12-13T15:19Z --oneline`. You should see 22 commits up to `ccaf45f`.
2. `grep -n -A3 "func IsRescuedUpstream" pkg/catalog/store.go` shows `deleted` or `gated`.
3. Sum `total_size_bytes` in `spec/seed_tier0_noahs_ark.json` for orgs `Qwen`, `deepseek-ai`, `zai-org`, `MiniMaxAI`, `moonshotai`, `inclusionAI` and `Wan-AI` (tier 0, models only). You should get 6.40 of 11.62 TB.
4. In the [draft PDF](https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf), §2(f)(5): (A) ends with "; and".
5. On [Solscan](https://solscan.io/account/6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj), `6JKn…` should still show 46.773728152 SOL until someone cranks the vault.

## Sources

**The bill and its status**
- Gottheimer and Moolenaar [release](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) and [draft text](https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf)
- [Ballotpedia: 119th Congress](https://ballotpedia.org/119th_Congress)
- [FreightWaves on the Jan 3 deadline](https://freightwaves.com/news/what-trucking-can-still-get-from-a-lame-duck-congress-before-jan-3)
- DOE's [FEOC guidance](https://www.energy.gov/mesc/foreign-entity-concern-interpretive-guidance) and the [Federal Register rule](https://www.govinfo.gov/content/pkg/FR-2024-05-06/html/2024-08913.htm)

**Coverage and reactions**
- [Bankless](https://www.bankless.com/read/news/trace-act-would-put-kyc-on-open-weight-ai-downloads)
- [Crypto Briefing](https://cryptobriefing.com/trace-act-kyc-ai-model-downloads/)
- [The New Stack](https://thenewstack.io/trace-act-chinese-open-weight/)
- [SCMP](https://www.scmp.com/tech/policy/article/3377739/us-know-your-customer-proposal-open-models-spurs-backlash-chinas-ai-sector)
- [explainx](https://explainx.ai/blog/trace-act-gottheimer-moolenaar-open-weight-model-kyc-hugging-face-github-claimed-vs-verified-december-2026)
- [Winzheng](https://www.winzheng.com/en/article/trace-act-open-weight-ai-kyc-frontier-labs-lobbying)
- [pasqualepillitteri.it](https://pasqualepillitteri.it/en/news/41391/trace-act-introduced-hugging-face-github-register-users)
- [AI Chat Daily](https://www.aichatdaily.com/ai-security/trace-act-make-hugging-face-github-verify-users)
- [Android Headlines](https://www.androidheadlines.com/2026/12/open-source-ai-models-real-name-id-checks-bill.html)
- [dev.to](https://dev.to/mihai_leanzero/trace-act-will-open-weight-models-be-banned-i-read-it-c4g)
- [Capitol Hill Times](https://lifestyle.capitolhilltimes.com/story/1065622/what-the-trace-act-and-safe-ai-act-mean-for-open-weight-enterprise-ai-in-2027/)
- HN threads on [TRACE](https://news.ycombinator.com/item?id=50852005) and [OpenFace](https://news.ycombinator.com/item?id=50850418)
- [AI Daily Digest, Dec 14](https://github.com/diclogic/ai-daily-digest/issues/243)

**Background**
- [Washington Examiner](https://www.washingtonexaminer.com/?p=4659524) and [Shelly Palmer](https://shellypalmer.com/2026/07/who-will-control-frontier-ai/) on the Hugging Face breach
- AI/TLDR on [OpenFace](https://ai-tldr.dev/releases/openface-open-model-archive/) and [Pirate Face](https://ai-tldr.dev/releases/pirateface-model-torrents/)
- [RuntimeWire](https://runtimewire.com/article/pirate-face-bittorrent-tracker-open-ai-models)

**Primary data**
- The git history of [`openface-ai/openface`](https://github.com/openface-ai/openface) and [`openface-ai/.github`](https://github.com/openface-ai/.github)
- [DexScreener API](https://api.dexscreener.com/latest/dex/tokens/6LCcrc9yR5K8oY9bquQTYo29SzJNt1XwLpJ2RzGtpump)
- [Solscan](https://solscan.io/account/6JKn8TNoiqJMo55ypVQ61hWKe5sfvkvpFJHjJxGKoMHj)
- Raw numbers: [`data/2026-12-14-openface-trace-update.json`](data/2026-12-14-openface-trace-update.json)

---

## One-page summary

Today's update on one image (2160 × 2700 PNG), ready to save and share:

![OpenFace + TRACE Act update, one-page summary](img/2026-12-14-openface-trace-summary.png)

[Open the full-size image](img/2026-12-14-openface-trace-summary.png)

### 一页总结（中文版）

Same content in Chinese (2160 × 2700 PNG):

![OpenFace 与 TRACE 法案更新，一页总结（中文）](img/2026-12-14-openface-trace-summary-zh.png)

[打开原尺寸图片](img/2026-12-14-openface-trace-summary-zh.png)

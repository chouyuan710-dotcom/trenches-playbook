# Social Daily Report · 2026-12-16

[日报索引](../README.md) · [逐币证据](#assets) · [账号审计](#audit) · [离线阅读版](report.pdf) · [Excel 工作簿](report.xlsx)

2026-12-15 13:18:42 至 2026-12-16 13:18:42 UTC<br>北京时间 2026-12-15 21:18:42 至 2026-12-16 21:18:42。以下证据时间均为 UTC。

<strong>165 条资产与待核线索</strong> · 108 个完整 CA · 48 个 CA 待核实 · 9 个原生币

79 条有名单账号本人参与 · 2 条仅有转发线索 · 84 条仅作背景或截图线索。按资产和版本分别记录，不能将待消歧线索视为独立币种。

<strong>60 个账号逐一检索</strong> · 59 个可读公开时间线 · 36 个有窗口内本人发帖 · 366 条本人发帖 · 46 条转发线索

共 412 个不同帖子 ID，按来源账号与原帖 ID 去重后有 412 条记录。本人发帖包括 92 条原创、235 条回复、39 条引用。兼具回复和引用的记录按回复计，证据保留被引用帖。

行情主批次 2026-12-16 13:27 UTC · 114 条有流通市值 · 108 条有币龄

**CSV 数据**　[逐币汇总](tokens.csv) · [逐条提及](evidence.csv) · [账号覆盖](accounts.csv) · [原帖索引](index.csv) · [15 天内且低于 100 万美元](under1m.csv) · [上期回看](recheck.csv) · [首帖后价格](after.csv)

下载 [HTML 阅读版](report.html) 后在浏览器打开，可以按账号、代币及合约搜索。

## 本轮动态与风险

### 两只 BROK 同时走出相反行情

对比 12 月 16 日 12:45 至 13:15 UTC，即北京时间 20:45 至 21:15。采用同一段六根已结束的 GMGN 五分钟价格线。下表的市值和流动性是稍后读取的快照。账号和帖数仅计本人参与。

| 资产 | 账号 / 帖 | 流通市值 | 报价资产 | GMGN 流动性 | 同期涨跌 |
| --- | --- | --- | --- | --- | --- |
| [BROK（Pump／AgenC 池）](#coin-3) | 3 / 3 | $1,077,846 | AgenC | $168,692 | +333.1% |
| [BROK（Etchy）](#coin-2) | 4 / 4 | $473,741 | WBTC | $71,299 | -47.0% |
| [AgenC](#coin-6) | 2 / 5 | $7,143,968 | SOL | $315,216 | +32.2% |
| [DMR／DeadManRolln](#coin-1) | 5 / 6 | $360,663 | SOL | $45,225 | -26.4% |
| [Achi](#coin-7) | 2 / 4 | $272,286 | SOL | $38,084 | -13.6% |

[12:40 &#64;mewudi669 的回复](https://x.com/mewudi669/status/2133180589562065214)末尾包含 Pump 版地址，正文主推的是 ALB3RT。[13:11 &#64;cfm_sol](https://x.com/cfm_sol/status/2133188345983599001)专门写 Pump 版时，涨势已在进行。[13:13 &#64;dbarobin](https://x.com/dbarobin/status/2133188888818782217)明确提到两个版本。按两条美元价格线的期末与期初比值相除，Pump 版相对 AgenC 仍约涨 228%，仅靠底池资产走强解释不完。未追踪到足以确认资金由一池转入另一池的钱包链路。

Etchy 版和 Pump 版都约 4.2 天。[开发者更新](https://x.com/tetsuoai/status/2132794473746928122)说社区资助近 4.4 万美元，大部分来自 Etchy 版社区，展示的是小模型测试。[Etchy 登记](https://api.etchy.fun/api/coins/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH)显示 Rune 979806:1523，创作者费指向一个 BTC 地址。后续验证点是十亿参数模型能否完整上链并由第三方复现。[帖子里所称买入 90 SOL](https://x.com/cfm_sol/status/2133188345983599001)的主体没有核清。[Brokv2／Brok v2](#coin-21) 又是独立合约。

### 哪些讨论还有新信息

<strong>[DMR／DeadManRolln](#coin-1)</strong> 有 5 个账号、6 条本人帖，是本轮参与账号数最多的币。[本人回复](https://x.com/DeadManRolln/status/2132917028491030758)指向 63hc 开头的版本。[转发的见面合影话题](https://x.com/mayemusk/status/2132964683879739528)没有直接推广代币。最后一次名单本人讨论在 07:48 UTC。脑机接口故事有真实人物支撑，但未见 Neuralink 给代币背书。

<strong>[Achi](#coin-7)</strong> 的 4 条本人帖全部在近六小时，其中三条来自 &#64;dbarobin，含一对中英文复盘。[原文](https://x.com/dbarobin/status/2133111305997262947)提到的 BabyAchi、两只 Chuchu 和借用 WIF 名字的版本都能在[交易对数据](https://api.dexscreener.com/token-pairs/v1/solana/7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump)对上。以它作为底池确实发生了，尚不能说明衍生盘能提供持续买盘。首帖后区间一度涨 61.4%，到 13:15 已低于起算价 60.3%。

<strong>[Pikku](#coin-39)</strong> 的水豚[开源项目](https://github.com/haydenbleasel/pikku)可查，名单里仅 [&#64;cfm_sol](https://x.com/cfm_sol/status/2133075759946400111) 一人提到。若原作者推出可分享的新玩法，需再看站外传播能否转化为持币需求。[COLONY／colony](#coin-44) 也只有一个账号，四次回复均指向同一地址。报价为 ANT，持币人的兑付权尚未验证。

### 早报 53 个小盘再查

北京 10:08 与本次 GMGN 市值快照比较。19 个上涨，30 个下跌，4 个按两位小数持平，变化中位数 −2.51%。最高、最低按 02:10 UTC 起的五分钟价格线相对首根开盘计算，不能当成可实现收益。工作簿保留全部 53 个。

| 资产 | 早报市值 | 本次市值 | 变化 | 期间最高 | 期间最低 |
| --- | --- | --- | --- | --- | --- |
| [LAST](https://gmgn.ai/sol/token/5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump) | $379,482 | $203,086 | -46.5% | +24.4% | -46.6% |
| [ULTIMA](https://gmgn.ai/sol/token/F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7) | $294,882 | $175,972 | -40.3% | +2.0% | -54.0% |
| [KESTREL（抗量子项目）](https://gmgn.ai/sol/token/KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw) | $53,991 | $50,055 | -7.3% | +134.3% | -22.7% |
| [PUNCH（纪念版）](https://gmgn.ai/sol/token/DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump) | $291,546 | $209,593 | -28.1% | +7.6% | -38.0% |
| [bun](https://gmgn.ai/sol/token/HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump) | $200,881 | $352,035 | +75.2% | +120.8% | +0.0% |
| [JokeBear](https://gmgn.ai/sol/token/93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump) | $33,154 | $46,002 | +38.8% | +96.1% | -0.9% |
| [WIFMAS](https://gmgn.ai/sol/token/8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump) | $135,435 | $218,823 | +61.6% | +77.8% | -21.9% |

[LAST 第三轮](https://lastcountry.pages.dev/api/lcs/state)淘汰印度，总票数从第二轮的 657,555 降到 231,370，减少 64.8%。投票无需持币。[ULTIMA](https://ultimapad.com/v1/markets) 市场记录由 64 增至 70，毕业仍为 7 个，滚动 24 小时成交约 163.6 万美元，平台币占 61.9%，成交额不能当作收入。KESTREL 曾经翻倍后回吐。后续优先核对参与度能否延续、外部需求是否增长、上涨后还剩多少深度。

### 老 ELON 单独补查

不计入名单提及。[B2GES 主池](https://dexscreener.com/solana/CnHqem7jPbjA5p2xHBGPHQG7E9NkZWcQr9q6R9YWb7zf)依然配 MUSK4。GMGN 显示约 3,845 个持币地址，主池流动性约 7,127 美元。[Raydium 双地址查询](https://api-v3.raydium.io/pools/info/mint?mint1=MUSKtxveEkz1AmVhtrzbjXvHyHhKd8S3pNenCmwsd9a&mint2=B2GESkSErPjuCq6n4LcaJP5v2z1kJnw3xHVZnop2sZx&poolType=all&poolSortField=liquidity&sortType=desc&pageSize=100&page=1)返回 0 个直连新 MUSK 的池。本次在可读的 DiversiFi 和 Stonk 动态中未找到迁池承诺。[公开名单](https://claims.diversifi.trade/published)包含老 ELON 的完整地址。[官方说明](https://x.com/useDiversiFi/status/2131151246555799817)列的是个人资格审核、可能涉及销毁及按比例支付的 USDC 索赔，未承诺换池或全额支付。仅凭资产在名单中无法判断个人资格。

### 读表说明

上次截点为 12 月 16 日 01:49:18 UTC。本次新见 214 个帖子 ID，其中 203 条在截点后发布，另 11 条是较早的被转发原文。198 个 ID 与早报重叠，均已重新抓取。单帖标注「早报后发布」「补检」「早报已收」。早报出现过的资产仍可能出现新的提及。

对有本人讨论和 GMGN 行情的 68 个资产，从本窗口首条本人帖后的下一个完整五分钟开盘价算到 13:15 UTC，66 个有连续数据，另 2 个缺少完整区间。每个币起算时间不同，不能直接横比，未计交易成本和滑点。早报 53 个候选复查的起点与此不同。15 天、100 万美元条件只用于附表与目录筛选，含反对意见和风险警告。项目方、交易所和市场数据仅用于验证，不增加监测账号数。

## 范围和计数

本轮按更新后的 60 个指定账号名独立采集，并补查公开媒体附件、对话链及公开搜索。排除 BTC、ETH、SOL、BNB、HYPE、PUMP 的独立条目，以及核实市值达到 10 亿美元的主流原版，如 PEPE、SUI、ZEC、XMR、VVV、JST、NEAR 及大市值稳定币。这些资产如果与小币的池子、叙事或交易有关，仍在该小币条目中保留。收录市场份额较小的应用币和老币，保留单次提及、缺 CA 和必要附图补到的币。不同链及能消歧的同名合约分别列出。待核实条目也包含能定位原帖但尚无法确认为已发行代币的项目或截图线索。

市值和币龄有来源才列。创建时间及最早可见池龄分别显示。行情在报告窗口截止后分批查询，首页标示行情主批次时间，小池市值及可退出金额可能差异很大。DEX 最大可见池与 GMGN 提供的流动性可能来自不同池子，发射台内盘、虚拟储备及股票报价资产还会造成明显差异，不应相加。报价资产补充来自行情接口，不另算发帖。CA 按原帖、合约登记、交易池或发行方材料交叉核实，普通钱包地址与交易对地址按类型过滤，未确认对应代币的股票讨论不单列。长文及社群复盘只代表讨论过，不能据此推断买入或净收益。截图、间接比对与原帖直接写明地址的证据强度不同。X 的代币标签可能由接口展开为链与地址，「抓取正文含完整 CA」指所读文本含地址，不能证明作者曾手工输入。本轮逐一核对了 71 个 Solana mint 账户和 37 个 EVM 合约。链上核对只能确认部署与登记，不保证团队身份、安全性或可卖出。

每个币的账号数按名单账号去重，发帖数按账号与帖子 ID 去重。只有实质参与的回复、引用计作本人提及。截图附带、旧内容回顾和纯上下文有自己的一列。转发使用被转发原帖时间。转发动作时间缺失，只列原帖落在窗口内的线索。带币名的互动和反对意见也列为讨论。转发附图和背景记录的转发来源见逐帖证据。旧原帖转发记录另在审计列数，不计入本轮发帖。排序优先看本人参与的不同账号数、最近六小时的本人帖数和最新时间。对话能指明对象的实质性回复计入，有些回复没有复述币名。仅见于父帖的无关内容、截图旁栏和历史举例单列。名字、链、地址首尾等信息不足以消歧的同名币标为待核实。

额外读取 52 页公开分页，校对 412 条单帖副本，读到 226 条记录的父帖文本。按正文优先方式核查。正文币名或 CA 足够时不再遍读行情截图和视频。图中独有的列表与合约做了定向核实，如年度图和 QRT，视频仅参考必要的封面，未覆盖全部画面、音频或第三方回复。展开了 21 篇 X 长文，其中 &#64;dbarobin 20 篇。双语文章分帖保留，作者只算一次。有 10 条带父帖 ID 的记录未取得父帖文字，有些可能为纯媒体。另有 1 条引用未能还原被引帖文字（&#64;xbtDLN 讨论 BROK 的被引原文），不推断其内容。CoinGecko、GeckoTerminal 和 Jupiter 部分请求受限，改用 GMGN、DEX Screener、项目页与链上查询交叉验证。确认仅由公开搜索索引定位的正文记录 0 条。以下为访问状态。X 主页 HTTP 403 × 60，X 回复 HTTP 403 × 60，X 实时搜索 HTTP 403 × 60，X 嵌入时间线 HTTP 200 × 30 / HTTP 429 × 30，Teapawt 搜索 HTTP 403 × 60，Nitter 搜索 HTTP 403 × 60，Bing HTTP 200 × 60，Google HTTP 200 × 60，Startpage HTTP 200 × 60，DuckDuckGo HTTP 202 × 29 / HTTP 429 × 31。公开时间线主渠道为 Teapawt、Nitter.gq 和 Nitter.cf，单帖对照使用 FxTwitter 及 VxTwitter。另查 TwStalker 和 Instalker，分别有 11 和 43 个账号返回可解析的记录。网页能打开不保证包含完整时间线。

<a id="assets"></a>

## 逐项核验与原帖

## 名单账号本人参与的讨论

<a id="coin-1"></a>

### 1. DMR／DeadManRolln

Solana · 5 个账号本人参与 / 6 条帖 · 近 6 小时 1 条 · 本轮新见 3 条本人帖 · 3 条上下文或截图线索

**CA** `63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump`

流通市值 [$360.66K](https://gmgn.ai/sol/token/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump)（GMGN） · 创建 [0.8 天](https://gmgn.ai/sol/token/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump)（2026-12-15 18:29 UTC，GMGN） · DEX 最大可见池 SOL $46.23K · [GMGN 报价资产 SOL，流动性 $45.22K](https://gmgn.ai/sol/token/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump)<br>15 天内、低于 100 万美元 · 创建约 19.0 小时 · 近 1 小时成交 $260.44K · 买入额减卖出额 −$26.26K · 持有人 6657 · 前十地址占比 15.54%<br>首帖后价格 · 12-15 22:30 至 12-16 13:15 UTC · 期末 -75.6% · 区间最高 +1.8% · 最低 -77.7%

渐冻症患者借脑机接口参与加密活动的故事，有同名旧版，警惕把品牌相关性误读为公司背书。

2026-12-15 22:29:06 至 2026-12-16 07:48:29 UTC · &#64;cfm_sol 对话上下文 1、原创 1 ／ &#64;badattrading_ 原创 1 ／ &#64;dbarobin 原创 2、历史比较 2 ／ &#64;btc2ai 原创 1 ／ &#64;chadpatrick 引用 1

- &#64;cfm_sol · 转发线索 · 2026-12-15 22:23:03（被转发原帖时间） · 补检 · 对话上下文 · [X 原帖](https://x.com/mayemusk/status/2132964683879739528) · [被引用帖](https://x.com/i/status/2110151637952082183)
- &#64;badattrading_ · 原创 · 2026-12-15 22:29:06 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132966205057028396) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:01:56 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132974466397581654) · [长文正文](https://x.com/i/article/2132974279084150784) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:02:01 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132974487620759996) · [长文正文](https://x.com/i/article/2132974375154634752) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 00:11:53 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132992070092828997) · [长文正文](https://x.com/i/article/2132991907118841856)
- &#64;dbarobin · 原创 · 2026-12-16 00:11:57 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132992089919279597) · [长文正文](https://x.com/i/article/2132991992187768832)
- &#64;cfm_sol · 原创 · 2026-12-16 05:34:44 · 早报后发布 · 正文 · [X 原帖](https://x.com/cfm_sol/status/2133073317154455890) · 抓取正文含完整 CA
- &#64;btc2ai · 原创 · 2026-12-16 06:31:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/btc2ai/status/2133087652102672634)
- &#64;chadpatrick · 引用 · 2026-12-16 07:48:29 · 早报后发布 · 正文 · [X 原帖](https://x.com/chadpatrick/status/2133106976318177727) · [被引用帖](https://x.com/i/status/2132914593085456518) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump) · [GMGN](https://gmgn.ai/sol/token/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump) · [补充原帖](https://x.com/DeadManRolln/status/2132917028491030758) · [DEX 交易对](https://dexscreener.com/solana/84ur2zfnvubs6cw8wzrgffiuqlioyw7c81nur7ctfsh7) · [DEX 交易对](https://dexscreener.com/solana/3vud2bpqoyixybrm4bwh48dvkkqqgjohdye73xfspnkf) · [补充原帖](https://x.com/DeadManRolln/status/2132914593085456518) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/63hc4n3M1wjJCie9Ri1t78971Ky51uH3MBkr1dYBpump)

<a id="coin-2"></a>

### 2. BROK（Etchy）

Solana · 4 个账号本人参与 / 4 条帖 · 近 6 小时 1 条 · 本轮新见 4 条本人帖 · 8 条上下文或截图线索

**CA** `2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH`

流通市值 [$473.74K](https://gmgn.ai/sol/token/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH)（GMGN） · 创建 [4.2 天](https://gmgn.ai/sol/token/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH)（2026-12-12 08:08 UTC，GMGN） · DEX 最大可见池 WBTC $72.10K · [GMGN 报价资产 WBTC，流动性 $71.30K](https://gmgn.ai/sol/token/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH)<br>15 天内、低于 100 万美元 · 创建约 101.3 小时 · 近 1 小时成交 $1.97M · 买入额减卖出额 −$158.69K · 持有人 7171 · 前十地址占比 17.03%<br>首帖后价格 · 12-16 03:10 至 12-16 13:15 UTC · 期末 -75.5% · 区间最高 +77.2% · 最低 -79.9%

Etchy 登记 Rune 979806:1523。创作者费用路由到 BTC 地址，开发者展示了较小测试模型，未证实完整新模型已上链。

2026-12-16 03:05:34 至 2026-12-16 13:13:58 UTC · &#64;xbtDLN 对话上下文 7、引用 1 ／ &#64;btc2ai 原创 1 ／ &#64;cfm_sol 引用 1、生态背景 1 ／ &#64;dbarobin 原创 1

- &#64;xbtDLN · 原创 · 2026-12-15 16:39:16 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/xbtDLN/status/2132878164602876244)
- &#64;xbtDLN · 转发线索 · 2026-12-15 20:21:46（被转发原帖时间） · 早报已收 · 对话上下文 · [X 原帖](https://x.com/BitcoinArchive/status/2132934161661042715)
- &#64;xbtDLN · 回复 · 2026-12-15 21:15:48 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/xbtDLN/status/2132947757199720562) · [父帖](https://x.com/i/status/2132902314977407219)
- &#64;xbtDLN · 引用 · 2026-12-16 03:05:34 · 早报后发布 · 正文 · [X 原帖](https://x.com/xbtDLN/status/2133035779861422254) · [被引用帖](https://x.com/i/status/2133016165928812846)
- &#64;xbtDLN · 回复 · 2026-12-16 04:29:10 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xbtDLN/status/2133056818981249510) · [父帖](https://x.com/i/status/2133049259075461610) · [上一级对话](https://x.com/i/status/2133035779861422254)
- &#64;xbtDLN · 原创 · 2026-12-16 05:18:21 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xbtDLN/status/2133069195558740206)
- &#64;xbtDLN · 回复 · 2026-12-16 05:29:50 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xbtDLN/status/2133072085429715412) · [父帖](https://x.com/i/status/2133069195558740206)
- &#64;xbtDLN · 回复 · 2026-12-16 05:55:01 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xbtDLN/status/2133078424696885432) · [父帖](https://x.com/i/status/2133070828010954838) · [父帖所引](https://x.com/i/status/2130003897372868657)
- &#64;btc2ai · 原创 · 2026-12-16 06:31:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/btc2ai/status/2133087652102672634) · 抓取正文含完整 CA
- &#64;cfm_sol · 引用 · 2026-12-16 06:33:38 · 早报后发布 · 正文 · [X 原帖](https://x.com/cfm_sol/status/2133088141406015769) · [被引用帖](https://x.com/i/status/2132344193859428552) · 抓取正文含完整 CA
- &#64;cfm_sol · 引用 · 2026-12-16 10:49:41 · 早报后发布 · 生态背景 · [X 原帖](https://x.com/cfm_sol/status/2133152576803946850) · [被引用帖](https://x.com/i/status/2132355684209512664)
- &#64;dbarobin · 原创 · 2026-12-16 13:13:58 · 早报后发布 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133188888818782217)

[Solscan](https://solscan.io/token/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH) · [GMGN](https://gmgn.ai/sol/token/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH) · [DEX 交易对](https://dexscreener.com/solana/2hazasb63kgthf2bvhomxosugwk8mvkdwudvxgnllkq4) · [DEX 交易对](https://dexscreener.com/solana/aparbqkbrwwgkiihlvjeepgwddvae9zfjct1dexwpzse) · [Etchy 接口](https://api.etchy.fun/api/coins/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH) · [补充原帖](https://x.com/tetsuoai/status/2132794473746928122) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/2eqFvLZTCUNxNPSKVdcpjFPuudvP44fHSQVJHyVgETCH)

<a id="coin-3"></a>

### 3. BROK（Pump／AgenC 池）

Solana · 3 个账号本人参与 / 3 条帖 · 近 6 小时 3 条 · 本轮新见 3 条本人帖

**CA** `AhEQuwVHmBufqe9kNpsPah7qUEdAx4kETLD4R4R9pump`

流通市值 [$1.08M](https://gmgn.ai/sol/token/AhEQuwVHmBufqe9kNpsPah7qUEdAx4kETLD4R4R9pump)（GMGN） · 创建 [4.2 天](https://gmgn.ai/sol/token/AhEQuwVHmBufqe9kNpsPah7qUEdAx4kETLD4R4R9pump)（2026-12-12 07:55 UTC，GMGN） · DEX 最大可见池 AgenC $175.58K · [GMGN 报价资产 AgenC，流动性 $168.69K](https://gmgn.ai/sol/token/AhEQuwVHmBufqe9kNpsPah7qUEdAx4kETLD4R4R9pump)<br>首帖后价格 · 12-16 12:45 至 12-16 13:15 UTC · 期末 +333.1% · 区间最高 +428.9% · 最低 -34.8%

同名的 AgenC 报价盘，计价资产自身波动会放大美元涨跌，不能套用 Etchy 的 Rune 和分费信息。

2026-12-16 12:40:59 至 2026-12-16 13:13:58 UTC · &#64;mewudi669 回复 1 ／ &#64;cfm_sol 原创 1 ／ &#64;dbarobin 原创 1

- &#64;mewudi669 · 回复 · 2026-12-16 12:40:59 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133180589562065214) · [父帖](https://x.com/i/status/2133176128903021033) · [父帖所引](https://x.com/i/status/2071775562520264806) · 抓取正文含完整 CA
- &#64;cfm_sol · 原创 · 2026-12-16 13:11:49 · 早报后发布 · 正文 · [X 原帖](https://x.com/cfm_sol/status/2133188345983599001) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 13:13:58 · 早报后发布 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133188888818782217)

[Solscan](https://solscan.io/token/AhEQuwVHmBufqe9kNpsPah7qUEdAx4kETLD4R4R9pump) · [GMGN](https://gmgn.ai/sol/token/AhEQuwVHmBufqe9kNpsPah7qUEdAx4kETLD4R4R9pump) · [DEX 交易对](https://dexscreener.com/solana/gzd1bgpx6h94aevu1o9tnizikxbxntjeax3vayxckqep) · [DEX 交易对](https://dexscreener.com/solana/82esrcgjs9qfbpvmpuvnreqcvgzrsk9fxijksz2bif4a) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/AhEQuwVHmBufqe9kNpsPah7qUEdAx4kETLD4R4R9pump)

<a id="coin-4"></a>

### 4. TWO／TwoStrangers

Solana · 3 个账号本人参与 / 5 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖 · 5 条上下文或截图线索

**CA** `7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump`

流通市值 [$2.74M](https://www.geckoterminal.com/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)（GeckoTerminal） · 创建 [7.1 天](https://gmgn.ai/sol/token/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)（2026-12-09 11:59 UTC，GMGN） · DEX 最大可见池 SOL $151.61K · [GMGN 报价资产 SOL，流动性 $186.08K](https://gmgn.ai/sol/token/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)<br>首帖后价格 · 12-15 14:30 至 12-16 13:15 UTC · 期末 -41.9% · 区间最高 +10.0% · 最低 -43.0%

匿名双人聊天产品催生多语言模仿者，已宣布好友功能，开发者争议和真实用户留存仍需跟踪。

2026-12-15 14:27:14 至 2026-12-16 06:31:41 UTC · &#64;kkashi_yt 原创 2、回复 1、对话上下文 3 ／ &#64;badattrading_ 引用 1 ／ &#64;feibo03 对话上下文 2 ／ &#64;btc2ai 原创 1

- &#64;kkashi_yt · 原创 · 2026-12-15 14:27:14 · 早报已收 · 正文 · [X 原帖](https://x.com/kkashi_yt/status/2132844941181125037)
- &#64;badattrading_ · 引用 · 2026-12-15 16:16:51 · 早报已收 · 引用原文 · [X 原帖](https://x.com/badattrading_/status/2132872525298520392) · [被引用帖](https://x.com/i/status/2132816897187983433)
- &#64;kkashi_yt · 原创 · 2026-12-15 17:29:11 · 早报已收 · 正文 · [X 原帖](https://x.com/kkashi_yt/status/2132890730129678574)
- &#64;kkashi_yt · 回复 · 2026-12-15 17:32:53 · 早报已收 · 父帖 · [X 原帖](https://x.com/kkashi_yt/status/2132891661487509742) · [父帖](https://x.com/i/status/2132890730129678574)
- &#64;kkashi_yt · 回复 · 2026-12-15 18:09:58 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/kkashi_yt/status/2132900992341725459) · [父帖](https://x.com/i/status/2132897009824878982) · [上一级对话](https://x.com/i/status/2132890730129678574)
- &#64;kkashi_yt · 回复 · 2026-12-15 18:10:22 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/kkashi_yt/status/2132901091771928769) · [父帖](https://x.com/i/status/2132900055686520846) · [上一级对话](https://x.com/i/status/2132890730129678574)
- &#64;kkashi_yt · 回复 · 2026-12-15 20:24:00 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/kkashi_yt/status/2132934721483280704) · [父帖](https://x.com/i/status/2132933665545920777) · [上一级对话](https://x.com/i/status/2132890730129678574)
- &#64;feibo03 · 回复 · 2026-12-16 06:15:02 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/feibo03/status/2133083459921060089) · [父帖](https://x.com/i/status/2132750853811708148)
- &#64;btc2ai · 原创 · 2026-12-16 06:31:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/btc2ai/status/2133087652102672634) · 抓取正文含完整 CA
- &#64;feibo03 · 回复 · 2026-12-16 07:17:21 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/feibo03/status/2133099141605786025) · [父帖](https://x.com/i/status/2133089778367344698) · [上一级对话](https://x.com/i/status/2133083459921060089)

[Solscan](https://solscan.io/token/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump) · [GMGN](https://gmgn.ai/sol/token/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump) · [DEX 交易对](https://dexscreener.com/solana/hdngvftyvlfetcmv5nd3g3uph4ynr5r6nlyfujtyd5mo) · [DEX 交易对](https://dexscreener.com/solana/cc5kyklwpd1nmcwvb8ygtzjqnuyabe58b8heuziaujv) · [项目资料](https://twostrangers.social) · [补充原帖](https://x.com/TwoStrangersX/status/2132894740810973552) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)

<a id="coin-5"></a>

### 5. KESTREL（抗量子项目）

Solana · 3 个账号本人参与 / 4 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw`

流通市值 [$50.06K](https://gmgn.ai/sol/token/KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw)（GMGN） · 创建 [1.5 天](https://gmgn.ai/sol/token/KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw)（2026-12-15 01:55 UTC，GMGN） · DEX 最大可见池 SOL $12.80K · [GMGN 报价资产 SOL，流动性 $12.79K](https://gmgn.ai/sol/token/KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw)<br>15 天内、低于 100 万美元 · 创建约 35.5 小时 · 近 1 小时成交 $3.68K · 买入额减卖出额 −$1.10K · 持有人 655 · 前十地址占比 20.88%<br>首帖后价格 · 12-15 13:25 至 12-16 13:15 UTC · 期末 -58.5% · 区间最高 +187.3% · 最低 -70.5%

抗量子签名 Solana 分叉项目，帖子称锁仓约 30%，另有人称团队持有 75%，两者口径及地址归属待核。

2026-12-15 13:24:12 至 2026-12-15 22:47:26 UTC · &#64;dbarobin 原创 2、历史比较 1 ／ &#64;chadpatrick 引用 1 ／ &#64;badattrading_ 原创 1

- &#64;dbarobin · 原创 · 2026-12-15 13:24:12 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132829074586218634) · [长文正文](https://x.com/i/article/2132828914884243457) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 13:24:16 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132829093108617395) · [长文正文](https://x.com/i/article/2132828988553003009) · 抓取正文含完整 CA
- &#64;chadpatrick · 引用 · 2026-12-15 13:52:10 · 早报已收 · 正文 · [X 原帖](https://x.com/chadpatrick/status/2132836113316561071) · [被引用帖](https://x.com/i/status/2132655296288063983) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)
- &#64;badattrading_ · 原创 · 2026-12-15 22:47:26 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132970818686599287) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw) · [GMGN](https://gmgn.ai/sol/token/KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw) · [DEX 交易对](https://dexscreener.com/solana/6jxbmsd4uvmxige5vrgvjdmjtf5lhvh2ssmnpc8eh7pk) · [DEX 交易对](https://dexscreener.com/solana/4roqypqqbajehjbn6xe15cwhu8eq2lgjefgxv4qexcxg) · [项目资料](https://kestrelchain.fun) · [补充原帖](https://x.com/kestrel_chain/status/2133003547814109428) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/KesKdSJwLbjAymSy1u6gdGkSimbjktdjFjJ7B3bPBVw)

<a id="coin-6"></a>

### 6. AgenC

Solana · 2 个账号本人参与 / 5 条帖 · 近 6 小时 5 条 · 本轮新见 5 条本人帖 · 1 条转发线索

**CA** `5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump`

流通市值 [$7.14M](https://www.geckoterminal.com/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)（GeckoTerminal） · 创建 [294.6 天](https://gmgn.ai/sol/token/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)（2026-02-24 23:49 UTC，GMGN） · DEX 最大可见池 SOL $317.23K · [GMGN 报价资产 SOL，流动性 $315.22K](https://gmgn.ai/sol/token/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump)<br>首帖后价格 · 12-16 10:50 至 12-16 13:15 UTC · 期末 +101.5% · 区间最高 +124.9% · 最低 -9.5%

Tetsuo 的 AI 代理生态，BROK 带来关注，须区分模型进展、钱包买入说法及代币实际用途。

2026-12-16 10:49:41 至 2026-12-16 12:52:04 UTC · &#64;badattrading_ 转发线索 1 ／ &#64;cfm_sol 引用 1 ／ &#64;mewudi669 回复 2、引用 2

- &#64;badattrading_ · 转发线索 · 2026-12-16 10:12:14（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/PumpfunEco/status/2133143156141027632)
- &#64;cfm_sol · 引用 · 2026-12-16 10:49:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/cfm_sol/status/2133152576803946850) · [被引用帖](https://x.com/i/status/2132355684209512664) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 12:19:33 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133175192579145889) · [父帖](https://x.com/i/status/2132844880921858535) · 抓取正文含完整 CA
- &#64;mewudi669 · 引用 · 2026-12-16 12:23:16 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133176128903021033) · [被引用帖](https://x.com/i/status/2071775562520264806) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 12:40:59 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133180589562065214) · [父帖](https://x.com/i/status/2133176128903021033) · [父帖所引](https://x.com/i/status/2071775562520264806) · 抓取正文含完整 CA
- &#64;mewudi669 · 引用 · 2026-12-16 12:52:04 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133183377675046980) · [被引用帖](https://x.com/i/status/2133119012816977945) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump) · [GMGN](https://gmgn.ai/sol/token/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump) · [补充原帖](https://x.com/tetsuoai/status/2133157760242213012) · [DEX 交易对](https://dexscreener.com/solana/5kr7klkvy7vaxyrrbtukamxwdnqdxcmdjtgzmurzkoe1) · [DEX 交易对](https://dexscreener.com/solana/3hxy3yzhzoeujdopu7bj6toyf1m13drxunoayobhywst) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/5yC9BM8KUsJTPbWPLfA2N8qH1s9V8DQ3Vcw1G6Jdpump) · [DEX 交易对](https://dexscreener.com/solana/bumh6yebpbvah4by4otgjuvzq9cvh6dqpgrzvxfdmwc1)

<a id="coin-7"></a>

### 7. Achi

Solana · 2 个账号本人参与 / 4 条帖 · 近 6 小时 4 条 · 本轮新见 4 条本人帖

**CA** `7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump`

流通市值 [$272.29K](https://gmgn.ai/sol/token/7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump)（GMGN） · 创建 [0.4 天](https://gmgn.ai/sol/token/7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump)（2026-12-16 03:28 UTC，GMGN） · DEX 最大可见池 SOL $39.27K · [GMGN 报价资产 SOL，流动性 $38.08K](https://gmgn.ai/sol/token/7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump)<br>15 天内、低于 100 万美元 · 创建约 10.0 小时 · 近 1 小时成交 $208.86K · 买入额减卖出额 −$11.76K · 持有人 4535 · 前十地址占比 16.01%<br>首帖后价格 · 12-16 08:10 至 12-16 13:15 UTC · 期末 -60.3% · 区间最高 +61.4% · 最低 -61.9%

WIF 原型柴犬再发行，出现以 Achi 报价的衍生盘。复盘称开盘存在关联抢筹，该归属未独立确认。

2026-12-16 08:05:41 至 2026-12-16 09:30:34 UTC · &#64;dbarobin 原创 3 ／ &#64;goldiewhyte 原创 1

- &#64;dbarobin · 原创 · 2026-12-16 08:05:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133111305997262947) · [长文正文](https://x.com/i/article/2133110805852004352) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 08:05:46 · 早报后发布 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133111328885920223) · [长文正文](https://x.com/i/article/2133111102246678528) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 08:20:25 · 早报后发布 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133115016270520748)
- &#64;goldiewhyte · 原创 · 2026-12-16 09:30:34 · 早报后发布 · 正文 · [X 原帖](https://x.com/goldiewhyte/status/2133132667180736905) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump) · [GMGN](https://gmgn.ai/sol/token/7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump) · [补充原帖](https://x.com/achionpf/status/2133071137731158348) · [DEX 交易对](https://dexscreener.com/solana/fxkt46s6or8y9ugfoebchnfrzzh5rqgzfcwmgcmewthw) · [DEX 交易对](https://dexscreener.com/solana/gtw2f6ps3w8yh4qy54obymkms96m9xczdlwdmmrmihhg) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/7vyEg5W8vQhk9fnu6TzXvTfmSncfdiWKjVWFxB4Fpump)

<a id="coin-8"></a>

### 8. QBT／Qbit 原生

Qbit · 2 个账号本人参与 / 2 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖 · 2 条上下文或截图线索

**CA** `本链原生币，无发行合约`

流通市值 待核实 · 创建 待核实

原生挖矿项目，关注封装资产和上交易所预期，目前未见所称上市已确认。

2026-12-15 22:23:07 至 2026-12-16 09:11:40 UTC · &#64;ruleronchain 回复 1 ／ &#64;xanonxbt 引用 1、对话上下文 2

- &#64;ruleronchain · 回复 · 2026-12-15 22:23:07 · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/ruleronchain/status/2132964697527787615) · [父帖](https://x.com/i/status/2132963993505468856)
- &#64;xanonxbt · 引用 · 2026-12-16 09:11:40 · 早报后发布 · 正文 · [X 原帖](https://x.com/xanonxbt/status/2133127913734373401) · [被引用帖](https://x.com/i/status/2132751960931725737)
- &#64;xanonxbt · 回复 · 2026-12-16 09:46:35 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133136697215066440) · [父帖](https://x.com/i/status/2133133100670685369) · [上一级对话](https://x.com/i/status/2133127913734373401)
- &#64;xanonxbt · 回复 · 2026-12-16 09:46:46 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133136746774958510) · [父帖](https://x.com/i/status/2133134325977649218) · [上一级对话](https://x.com/i/status/2133127913734373401)

[CoinGecko](https://www.coingecko.com/en/coins/qbit)

<a id="coin-9"></a>

### 9. ALGO／Algorand

Algorand · 2 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖

**CA** `本链原生币，无发行合约`

流通市值 [$839.61M](https://www.coingecko.com/en/coins/algorand)（CoinGecko） · 创建 待核实

因抗量子密码议题被提及，机构研究不能理解为对价格的承诺。

2026-12-16 00:49:26 至 2026-12-16 03:27:43 UTC · &#64;CoinSlato 原创 1 ／ &#64;KoreanCryptoKOR 回复 1

- &#64;CoinSlato · 原创 · 2026-12-16 00:49:26 · 早报已收 · 正文 · [X 原帖](https://x.com/CoinSlato/status/2133001520530571477)
- &#64;KoreanCryptoKOR · 回复 · 2026-12-16 03:27:43 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133041354293030985) · [父帖](https://x.com/i/status/2132908494579736840)

<a id="coin-10"></a>

### 10. PNUT／Peanut the Squirrel

Solana · 2 个账号本人参与 / 3 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖 · 2 条转发线索 · 4 条上下文或截图线索

**CA** `2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump`

流通市值 [$9.55M](https://www.geckoterminal.com/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump)（GeckoTerminal） · 创建 [776.0 天](https://gmgn.ai/sol/token/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump)（2024-10-31 14:21 UTC，GMGN） · DEX 最大可见池 SOL $1.08M · [GMGN 报价资产 SOL，流动性 $1.08M](https://gmgn.ai/sol/token/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump)<br>首帖后价格 · 12-15 21:40 至 12-16 13:15 UTC · 期末 -32.2% · 区间最高 +12.8% · 最低 -41.5%

币安公告显示现货已到停止交易时点，讨论集中于下架和亏损复盘。

2026-12-15 21:36:15 至 2026-12-16 03:27:33 UTC · &#64;badattrading_ 转发线索 2、回复 2 ／ &#64;xanonxbt 对话上下文 1 ／ &#64;KoreanCryptoKOR 回复 1 ／ &#64;feibo03 历史比较 1 ／ &#64;jadedev888 对话上下文 1 ／ &#64;btc2ai 历史比较 1

- &#64;badattrading_ · 转发线索 · 2026-12-15 18:28:20（被转发原帖时间） · 早报已收 · 引用原文 · [X 原帖](https://x.com/iblastandpray/status/2132905614279864484) · [被引用帖](https://x.com/i/status/2132893184577695968)
- &#64;badattrading_ · 转发线索 · 2026-12-15 21:11:41（被转发原帖时间） · 早报已收 · 正文 · [X 原帖](https://x.com/dethective/status/2132946722850500846)
- &#64;badattrading_ · 回复 · 2026-12-15 21:36:15 · 早报已收 · 父帖 · [X 原帖](https://x.com/badattrading_/status/2132952902700519439) · [父帖](https://x.com/i/status/2132919283034489230) · [上一级对话](https://x.com/i/status/2132893184577695968)
- &#64;badattrading_ · 回复 · 2026-12-15 22:31:14 · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/badattrading_/status/2132966743081631873) · [父帖](https://x.com/i/status/2132905614279864484) · [父帖所引](https://x.com/i/status/2132893184577695968)
- &#64;xanonxbt · 回复 · 2026-12-16 02:38:21 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133028932429689285) · [父帖](https://x.com/i/status/2132946722850500846)
- &#64;KoreanCryptoKOR · 回复 · 2026-12-16 03:27:33 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133041313159524738) · [父帖](https://x.com/i/status/2133026829044781151)
- &#64;feibo03 · 回复 · 2026-12-16 06:15:21 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/feibo03/status/2133083539289854254) · [父帖](https://x.com/i/status/2133033741098553441)
- &#64;jadedev888 · 引用 · 2026-12-16 08:19:43 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/jadedev888/status/2133114837169541370) · [被引用帖](https://x.com/i/status/2133096838572179509)
- &#64;btc2ai · 回复 · 2026-12-16 09:49:50 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133137517494812839) · [父帖](https://x.com/i/status/2133134009370910807)

[Solscan](https://solscan.io/token/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump) · [GMGN](https://gmgn.ai/sol/token/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump) · [CoinGecko](https://www.coingecko.com/en/coins/peanut-the-squirrel) · [DEX 交易对](https://dexscreener.com/solana/4azrpnefcj7iw28rju5auyeqhycvdcnm8cswyl51ay9i) · [DEX 交易对](https://dexscreener.com/solana/7qdm4nvoq4lajqmkxlzabf5ceqs3iy4eyzzajxyhwiqb) · [币安公告](https://www.binance.com/en/support/announcement/22be6a6edc4a482987fb477e2d33b6da) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/2qEHjDLDLbuBgRYvsxhc5D6uDWAivNFZGan56P1tpump)

<a id="coin-11"></a>

### 11. ULTIMA

Solana · 2 个账号本人参与 / 3 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7`

流通市值 [$175.97K](https://gmgn.ai/sol/token/F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7)（GMGN） · 创建 [0.7 天](https://gmgn.ai/sol/token/F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7)（2026-12-15 19:37 UTC，GMGN） · [GMGN 报价资产 SOL，流动性 $26.47K](https://gmgn.ai/sol/token/F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7)<br>15 天内、低于 100 万美元 · 创建约 17.8 小时 · 近 1 小时成交 $12.07K · 买入额减卖出额 −$522.19 · 持有人 877 · 前十地址占比 21.18%<br>首帖后价格 · 12-15 22:55 至 12-16 13:15 UTC · 期末 -0.7% · 区间最高 +168.7% · 最低 -30.7%

发行平台的手续费分配设计，需验证真实成交与净分配记录。

2026-12-15 22:54:05 至 2026-12-16 01:47:39 UTC · &#64;badattrading_ 原创 1 ／ &#64;dbarobin 原创 2

- &#64;badattrading_ · 原创 · 2026-12-15 22:54:05 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132972493543518610) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 01:47:34 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133016151915717090) · [长文正文](https://x.com/i/article/2133015951826391040) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 01:47:39 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133016172744581514) · [长文正文](https://x.com/i/article/2133016026631839744) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7) · [GMGN](https://gmgn.ai/sol/token/F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7) · [DEX 交易对](https://dexscreener.com/solana/ginyghnpx3ydfedsv64dttqubf2mjxygrm8eizrpxdae) · [DEX 交易对](https://dexscreener.com/solana/9gtiyssykahzkn2wohw5wbxqa8wxkjp27gnjx4wtraku) · [项目资料](https://ultimapad.com/v1/markets) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/F4gebe8e9JAwkMNS9PKkVg5htRfrTvC7JHDuCgh6FDp7)

<a id="coin-12"></a>

### 12. ODALL

Solana · 2 个账号本人参与 / 3 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `BEQpYhrErmd7DkJ6mpQM3bqiqFk6bAinVDQvwZqVYBqR`

流通市值 [$578.61K](https://gmgn.ai/sol/token/BEQpYhrErmd7DkJ6mpQM3bqiqFk6bAinVDQvwZqVYBqR)（GMGN） · 创建 [0.7 天](https://gmgn.ai/sol/token/BEQpYhrErmd7DkJ6mpQM3bqiqFk6bAinVDQvwZqVYBqR)（2026-12-15 21:05 UTC，GMGN） · DEX 最大可见池 SOL $51.03K · [GMGN 报价资产 SOL，流动性 $50.26K](https://gmgn.ai/sol/token/BEQpYhrErmd7DkJ6mpQM3bqiqFk6bAinVDQvwZqVYBqR)<br>15 天内、低于 100 万美元 · 创建约 16.4 小时 · 近 1 小时成交 $34.14K · 买入额减卖出额 −$5.97K · 持有人 656 · 前十地址占比 61.62%<br>首帖后价格 · 12-15 23:05 至 12-16 13:15 UTC · 期末 +3.3% · 区间最高 +32.6% · 最低 -35.8%

GPU 推理拍卖叙事，作者称团队持有约 43.9%，无法凭地址集中度确认同一控制人。

2026-12-15 23:02:04 至 2026-12-15 23:10:12 UTC · &#64;badattrading_ 原创 1 ／ &#64;dbarobin 原创 2、历史比较 2

- &#64;badattrading_ · 原创 · 2026-12-15 23:02:04 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132974501948264663) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:10:07 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132976528644546582) · [长文正文](https://x.com/i/article/2132976359072993280) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:10:12 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132976546730369285) · [长文正文](https://x.com/i/article/2132976428270682112) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 00:11:53 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132992070092828997) · [长文正文](https://x.com/i/article/2132991907118841856)
- &#64;dbarobin · 原创 · 2026-12-16 00:11:57 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132992089919279597) · [长文正文](https://x.com/i/article/2132991992187768832)

[Solscan](https://solscan.io/token/BEQpYhrErmd7DkJ6mpQM3bqiqFk6bAinVDQvwZqVYBqR) · [GMGN](https://gmgn.ai/sol/token/BEQpYhrErmd7DkJ6mpQM3bqiqFk6bAinVDQvwZqVYBqR) · [DEX 交易对](https://dexscreener.com/solana/8mdkzjhmrtpwa5u1wfskkpfquw7gvozw4cwyecdzqenb) · [DEX 交易对](https://dexscreener.com/solana/b9ivetdf26fxa2qevehn4f7vlosz6ibjz3apmuw4ad1e) · [项目资料](https://useodall.com) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/BEQpYhrErmd7DkJ6mpQM3bqiqFk6bAinVDQvwZqVYBqR)

<a id="coin-13"></a>

### 13. WEENIEX

Solana · 2 个账号本人参与 / 3 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `HD7PQTsx8WpoAtLrrbALnXZ8bZZ7pvpMTuueeKoNHAmF`

流通市值 [$4.14K](https://gmgn.ai/sol/token/HD7PQTsx8WpoAtLrrbALnXZ8bZZ7pvpMTuueeKoNHAmF)（GMGN） · 创建 [0.8 天](https://gmgn.ai/sol/token/HD7PQTsx8WpoAtLrrbALnXZ8bZZ7pvpMTuueeKoNHAmF)（2026-12-15 18:02 UTC，GMGN） · DEX 最大可见池 SPCX $4.09K · [GMGN 报价资产 SPCX，流动性 $2.13K](https://gmgn.ai/sol/token/HD7PQTsx8WpoAtLrrbALnXZ8bZZ7pvpMTuueeKoNHAmF) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 19.4 小时 · 近 1 小时成交 $74.66 · 买入额减卖出额 −$74.66 · 持有人 150 · 前十地址占比 19.64%<br>首帖后价格 · 12-15 18:10 至 12-16 13:15 UTC · 期末 -89.2% · 区间最高 +101.0% · 最低 -90.7%

南方公园恶搞航天品牌，后续取决于片段能否继续传播。

2026-12-15 18:09:09 至 2026-12-15 18:35:18 UTC · &#64;uncleibbra 原创 1 ／ &#64;_notyeti 原创 1、回复 1

- &#64;uncleibbra · 原创 · 2026-12-15 18:09:09 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132900785771933964) · 抓取正文含完整 CA
- &#64;_notyeti · 原创 · 2026-12-15 18:25:14 · 早报已收 · 正文 · [X 原帖](https://x.com/_notyeti/status/2132904835343073786)
- &#64;_notyeti · 回复 · 2026-12-15 18:35:18 · 早报已收 · 正文 · [X 原帖](https://x.com/_notyeti/status/2132907365338865969) · [父帖](https://x.com/i/status/2132905422772154685)

[Solscan](https://solscan.io/token/HD7PQTsx8WpoAtLrrbALnXZ8bZZ7pvpMTuueeKoNHAmF) · [GMGN](https://gmgn.ai/sol/token/HD7PQTsx8WpoAtLrrbALnXZ8bZZ7pvpMTuueeKoNHAmF) · [DEX 交易对](https://dexscreener.com/solana/egaxuprz4c28fdw4kur6ozrka9h1prlypqcbmqqyn2br) · [DEX 交易对](https://dexscreener.com/solana/43hjks3plusboe8tybrczgigsdacfdd2fbtcjbndbezf) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/HD7PQTsx8WpoAtLrrbALnXZ8bZZ7pvpMTuueeKoNHAmF)

<a id="coin-14"></a>

### 14. ALB3RT／Soyalb3rT

Solana · 1 个账号本人参与 / 3 条帖 · 近 6 小时 3 条 · 本轮新见 3 条本人帖

**CA** `GYPcyLvvNdKSXv6JZN1QkQBKgdHd51wbEnAJFFcBBagc`

流通市值 [$7.58K](https://gmgn.ai/sol/token/GYPcyLvvNdKSXv6JZN1QkQBKgdHd51wbEnAJFFcBBagc)（GMGN） · 创建 [169.9 天](https://gmgn.ai/sol/token/GYPcyLvvNdKSXv6JZN1QkQBKgdHd51wbEnAJFFcBBagc)（2026-06-29 15:53 UTC，GMGN） · DEX 最大可见池 SOL $5.51K · [GMGN 报价资产 SOL，流动性 $5.51K](https://gmgn.ai/sol/token/GYPcyLvvNdKSXv6JZN1QkQBKgdHd51wbEnAJFFcBBagc)<br>首帖后价格 · 12-16 12:20 至 12-16 13:15 UTC · 期末 +72.9% · 区间最高 +84.2% · 最低 -17.7%

AgenC 代理题材，称有核心人物买入和分仓，钱包归属与锁仓待验证。

2026-12-16 12:19:33 至 2026-12-16 12:40:59 UTC · &#64;mewudi669 回复 2、引用 1

- &#64;mewudi669 · 回复 · 2026-12-16 12:19:33 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133175192579145889) · [父帖](https://x.com/i/status/2132844880921858535) · 抓取正文含完整 CA
- &#64;mewudi669 · 引用 · 2026-12-16 12:23:16 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133176128903021033) · [被引用帖](https://x.com/i/status/2071775562520264806) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 12:40:59 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133180589562065214) · [父帖](https://x.com/i/status/2133176128903021033) · [父帖所引](https://x.com/i/status/2071775562520264806) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/GYPcyLvvNdKSXv6JZN1QkQBKgdHd51wbEnAJFFcBBagc) · [GMGN](https://gmgn.ai/sol/token/GYPcyLvvNdKSXv6JZN1QkQBKgdHd51wbEnAJFFcBBagc) · [DEX 交易对](https://dexscreener.com/solana/fvjr29cdvcixczs4ngqczzj5uju6myepkx2fnh5fmczc) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/GYPcyLvvNdKSXv6JZN1QkQBKgdHd51wbEnAJFFcBBagc)

<a id="coin-15"></a>

### 15. nobody／nobody inc.

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 2 条 · 本轮新见 2 条本人帖

**CA** `8Yj3i4QXjTjXk4981722rMurZb3B5DiddgKWp9FYpump`

流通市值 [$25.52K](https://gmgn.ai/sol/token/8Yj3i4QXjTjXk4981722rMurZb3B5DiddgKWp9FYpump)（GMGN） · 创建 [0.3 天](https://gmgn.ai/sol/token/8Yj3i4QXjTjXk4981722rMurZb3B5DiddgKWp9FYpump)（2026-12-16 07:22 UTC，GMGN） · DEX 最大可见池 SOL $9.64K · [GMGN 报价资产 SOL，流动性 $8.73K](https://gmgn.ai/sol/token/8Yj3i4QXjTjXk4981722rMurZb3B5DiddgKWp9FYpump)<br>15 天内、低于 100 万美元 · 创建约 6.1 小时 · 近 1 小时成交 $16.66K · 买入额减卖出额 +$2.33K · 持有人 477 · 前十地址占比 23.39%<br>首帖后价格 · 12-16 12:55 至 12-16 13:15 UTC · 期末 +40.0% · 区间最高 +52.0% · 最低 -21.5%

发行代币让 AI 创始人赚取手续费，代理领薪并不等于有外部营收。

2026-12-16 12:52:04 至 2026-12-16 12:52:54 UTC · &#64;mewudi669 引用 1、回复 1

- &#64;mewudi669 · 引用 · 2026-12-16 12:52:04 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133183377675046980) · [被引用帖](https://x.com/i/status/2133119012816977945) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 12:52:54 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133183585586995317) · [父帖](https://x.com/i/status/2133169770442973662) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/8Yj3i4QXjTjXk4981722rMurZb3B5DiddgKWp9FYpump) · [GMGN](https://gmgn.ai/sol/token/8Yj3i4QXjTjXk4981722rMurZb3B5DiddgKWp9FYpump) · [DEX 交易对](https://dexscreener.com/solana/hfdvstcd8iyjyquriale2kgb9yecxdv1uelaa2zyzbk4) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/8Yj3i4QXjTjXk4981722rMurZb3B5DiddgKWp9FYpump)

<a id="coin-16"></a>

### 16. DCTY／DacityCoin

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 2 条 · 本轮新见 2 条本人帖

**CA** `9hjBLBrc7WZW2H8UQvBAvG5WiTZotXUv2Bdcn4f4pump`

流通市值 [$288.12K](https://www.geckoterminal.com/solana/tokens/9hjBLBrc7WZW2H8UQvBAvG5WiTZotXUv2Bdcn4f4pump)（GeckoTerminal） · 创建 [59.3 天](https://gmgn.ai/sol/token/9hjBLBrc7WZW2H8UQvBAvG5WiTZotXUv2Bdcn4f4pump)（2026-10-18 05:14 UTC，GMGN） · DEX 最大可见池 TTWO $83.53K · [GMGN 报价资产 TTWO，流动性 $81.17K](https://gmgn.ai/sol/token/9hjBLBrc7WZW2H8UQvBAvG5WiTZotXUv2Bdcn4f4pump)<br>首帖后价格 · 12-16 09:40 至 12-16 13:15 UTC · 期末 -3.6% · 区间最高 +0.5% · 最低 -6.3%

回顾一笔高位退出案例，视频缩略图显示 Solana 版本和 DacityCoin，收益未审计。

2026-12-16 09:36:50 至 2026-12-16 12:26:35 UTC · &#64;kkashi_yt 原创 1、回复 1

- &#64;kkashi_yt · 原创 · 2026-12-16 09:36:50 · 早报后发布 · 正文 · [X 原帖](https://x.com/kkashi_yt/status/2133134245950263413)
- &#64;kkashi_yt · 回复 · 2026-12-16 12:26:35 · 早报后发布 · 上一级对话 · [X 原帖](https://x.com/kkashi_yt/status/2133176965771489392) · [父帖](https://x.com/i/status/2133176532512252382) · [上一级对话](https://x.com/i/status/2133134245950263413)

[Solscan](https://solscan.io/token/9hjBLBrc7WZW2H8UQvBAvG5WiTZotXUv2Bdcn4f4pump) · [GMGN](https://gmgn.ai/sol/token/9hjBLBrc7WZW2H8UQvBAvG5WiTZotXUv2Bdcn4f4pump) · [DEX 交易对](https://dexscreener.com/solana/dchxq4qfppnpedfzlniwvphrvuufgfqedlaazbizhuwf) · [DEX 交易对](https://dexscreener.com/solana/2umnhf2uazxfw7nd3wytiwwgz9f4ypub1vcprn783ggd) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/9hjBLBrc7WZW2H8UQvBAvG5WiTZotXUv2Bdcn4f4pump)

<a id="coin-17"></a>

### 17. Baboon

未定 · 1 个账号本人参与 / 3 条帖 · 近 6 小时 2 条 · 本轮新见 2 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

账号明确说存在两个 Baboon，无地址的讨论不强行归到其中一只。

2026-12-15 18:18:37 至 2026-12-16 11:16:50 UTC · &#64;badattrading_ 回复 2、引用 1、对话上下文 1

- &#64;badattrading_ · 回复 · 2026-12-15 18:18:37 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132903168988057604) · [父帖](https://x.com/i/status/2132844849741406241) · [上一级对话](https://x.com/i/status/2132822850935705716)
- &#64;badattrading_ · 引用 · 2026-12-16 10:10:06 · 早报后发布 · 正文 · [X 原帖](https://x.com/badattrading_/status/2133142619286904945) · [被引用帖](https://x.com/i/status/2133102315754389764)
- &#64;badattrading_ · 回复 · 2026-12-16 11:16:50 · 早报后发布 · 正文 · [X 原帖](https://x.com/badattrading_/status/2133159413133283717) · [父帖](https://x.com/i/status/2133149747468730373)
- &#64;badattrading_ · 回复 · 2026-12-16 11:32:09 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/badattrading_/status/2133163263848517641) · [父帖](https://x.com/i/status/2133162229080211852) · [上一级对话](https://x.com/i/status/2133161711465382260)

<a id="coin-18"></a>

### 18. Aggie

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `6gtSRkYpJoQrLdrpUULzbkQf7v8k4ZngHWqbtZMyibdM`

流通市值 [$8.46K](https://gmgn.ai/sol/token/6gtSRkYpJoQrLdrpUULzbkQf7v8k4ZngHWqbtZMyibdM)（GMGN） · 创建 [78.3 天](https://gmgn.ai/sol/token/6gtSRkYpJoQrLdrpUULzbkQf7v8k4ZngHWqbtZMyibdM)（2026-09-29 06:32 UTC，GMGN） · [GMGN 报价资产 SOL，流动性 $7.85K](https://gmgn.ai/sol/token/6gtSRkYpJoQrLdrpUULzbkQf7v8k4ZngHWqbtZMyibdM)<br>首帖后区间过短或行情不连续，变化待核实。

以开发者关注和转发为传播点，缺少产品或现金流证据。

2026-12-16 13:05:48 UTC · &#64;mewudi669 回复 1

- &#64;mewudi669 · 回复 · 2026-12-16 13:05:48 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133186833941172635) · [父帖](https://x.com/i/status/2131711373608665194) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/6gtSRkYpJoQrLdrpUULzbkQf7v8k4ZngHWqbtZMyibdM) · [GMGN](https://gmgn.ai/sol/token/6gtSRkYpJoQrLdrpUULzbkQf7v8k4ZngHWqbtZMyibdM) · [DEX 交易对](https://dexscreener.com/solana/d6qugkwh6eb3rr9icdwazoclhjhda5qo6jv6kauwyels) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/6gtSRkYpJoQrLdrpUULzbkQf7v8k4ZngHWqbtZMyibdM)

<a id="coin-19"></a>

### 19. Steps

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `rK6RhpKbuttaWRJvYvQ2HA8ncfcyHqL23SqCzv4cyai`

流通市值 [$7.96K](https://gmgn.ai/sol/token/rK6RhpKbuttaWRJvYvQ2HA8ncfcyHqL23SqCzv4cyai)（GMGN） · 创建 [0.0 天](https://gmgn.ai/sol/token/rK6RhpKbuttaWRJvYvQ2HA8ncfcyHqL23SqCzv4cyai)（2026-12-16 12:54 UTC，GMGN） · [GMGN 报价资产 SOL，流动性 $16.96](https://gmgn.ai/sol/token/rK6RhpKbuttaWRJvYvQ2HA8ncfcyHqL23SqCzv4cyai) · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 0.6 小时 · 近 1 小时成交 $10.07K · 买入额减卖出额 +$611.77 · 持有人 4 · 前十地址占比 0.05%<br>首帖后价格 · 12-16 13:00 至 12-16 13:15 UTC · 期末 -22.6% · 区间最高 +0.0% · 最低 -22.6%

高点为下一轮低点提供资金的机制，不能保证可持续买盘。

2026-12-16 12:58:15 UTC · &#64;mewudi669 回复 1

- &#64;mewudi669 · 回复 · 2026-12-16 12:58:15 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133184931954319854) · [父帖](https://x.com/i/status/2132875134503415878) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/rK6RhpKbuttaWRJvYvQ2HA8ncfcyHqL23SqCzv4cyai) · [GMGN](https://gmgn.ai/sol/token/rK6RhpKbuttaWRJvYvQ2HA8ncfcyHqL23SqCzv4cyai) · [DEX 交易对](https://dexscreener.com/solana/3pjzktkynpodasxufrzuiqnst3utakvrh75nkdtur5l5) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/rK6RhpKbuttaWRJvYvQ2HA8ncfcyHqL23SqCzv4cyai)

<a id="coin-20"></a>

### 20. Albert（Base）

Base · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `0x43DAb1fbA6371CBaE224060dB3F647CC3D6F1801`

流通市值 [$4.97K](https://gmgn.ai/base/token/0x43dab1fba6371cbae224060db3f647cc3d6f1801)（GMGN） · 创建 [0.0 天](https://gmgn.ai/base/token/0x43dab1fba6371cbae224060db3f647cc3d6f1801)（2026-12-16 12:54 UTC，GMGN） · DEX 最大可见池 ETH $4.87K · [GMGN 报价资产 ETH，流动性 $891.11](https://gmgn.ai/base/token/0x43dab1fba6371cbae224060db3f647cc3d6f1801) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 0.6 小时 · 近 1 小时成交 $13.84K · 买入额减卖出额 +$446.02 · 持有人 17 · 前十地址占比 9.99%<br>首帖后价格 · 12-16 13:00 至 12-16 13:15 UTC · 期末 -21.8% · 区间最高 +13.1% · 最低 -22.1%

借 Coinbase 预测市场的帖子讨论，未证实官方发行。

2026-12-16 12:55:23 UTC · &#64;feibo03 回复 1

- &#64;feibo03 · 回复 · 2026-12-16 12:55:23 · 早报后发布 · 正文 · [X 原帖](https://x.com/feibo03/status/2133184212606030241) · [父帖](https://x.com/i/status/2133182282835906797) · 抓取正文含完整 CA

[BaseScan](https://basescan.org/token/0x43dab1fba6371cbae224060db3f647cc3d6f1801) · [GMGN](https://gmgn.ai/base/token/0x43dab1fba6371cbae224060db3f647cc3d6f1801) · [DEX 交易对](https://dexscreener.com/base/0xf6b3d149a9e0f7e0a9b4eec8cb873d4e4c45f290fc769f73cb232ce1d5fab688)

<a id="coin-21"></a>

### 21. Brokv2／Brok v2

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `EeFcV18PqXi6YZ4tKy9M5FRj9ByczRy3dS38gq6dpump`

流通市值 [$7.25K](https://gmgn.ai/sol/token/EeFcV18PqXi6YZ4tKy9M5FRj9ByczRy3dS38gq6dpump)（GMGN） · 创建 [1.1 天](https://gmgn.ai/sol/token/EeFcV18PqXi6YZ4tKy9M5FRj9ByczRy3dS38gq6dpump)（2026-12-15 11:31 UTC，GMGN） · DEX 最大可见池 SOL $4.73K · [GMGN 报价资产 SOL，流动性 $3.59K](https://gmgn.ai/sol/token/EeFcV18PqXi6YZ4tKy9M5FRj9ByczRy3dS38gq6dpump)<br>15 天内、低于 100 万美元 · 创建约 25.9 小时 · 近 1 小时成交 $28.99K · 买入额减卖出额 +$1.16K · 持有人 163 · 前十地址占比 27.02%<br>首帖后价格 · 12-16 12:45 至 12-16 13:15 UTC · 期末 -10.2% · 区间最高 +40.9% · 最低 -34.6%

借模型 v2 更新命名，发行者和开发团队的关系未核，不能当作前两个 BROK 的升级。

2026-12-16 12:42:34 UTC · &#64;mewudi669 回复 1

- &#64;mewudi669 · 回复 · 2026-12-16 12:42:34 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133180986640982099) · [父帖](https://x.com/i/status/2132794473746928122) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/EeFcV18PqXi6YZ4tKy9M5FRj9ByczRy3dS38gq6dpump) · [GMGN](https://gmgn.ai/sol/token/EeFcV18PqXi6YZ4tKy9M5FRj9ByczRy3dS38gq6dpump) · [DEX 交易对](https://dexscreener.com/solana/14khmevbuculokeuynjui8mfokcr7xpreny9kdqprwkq) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/EeFcV18PqXi6YZ4tKy9M5FRj9ByczRy3dS38gq6dpump)

<a id="coin-22"></a>

### 22. WOULD

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 1 条 · 本轮新见 2 条本人帖

**CA** `J1Wpmugrooj1yMyQKrdZ2vwRXG5rhfx3vTnYE39gpump`

流通市值 [$6.09M](https://www.geckoterminal.com/solana/tokens/J1Wpmugrooj1yMyQKrdZ2vwRXG5rhfx3vTnYE39gpump)（GeckoTerminal） · 创建 [875.7 天](https://gmgn.ai/sol/token/J1Wpmugrooj1yMyQKrdZ2vwRXG5rhfx3vTnYE39gpump)（2024-07-23 19:54 UTC，GMGN） · DEX 最大可见池 SOL $303.86K · [GMGN 报价资产 SOL，流动性 $303.21K](https://gmgn.ai/sol/token/J1Wpmugrooj1yMyQKrdZ2vwRXG5rhfx3vTnYE39gpump)<br>首帖后价格 · 12-16 03:25 至 12-16 13:15 UTC · 期末 -8.1% · 区间最高 +7.4% · 最低 -8.2%

上架宣传和反弹解读来自同一账号，上架渠道并非主流交易所确认。

2026-12-16 03:21:18 至 2026-12-16 12:33:40 UTC · &#64;KoreanCryptoKOR 原创 1、引用 1

- &#64;KoreanCryptoKOR · 原创 · 2026-12-16 03:21:18 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133039737531429048) · 抓取正文含完整 CA
- &#64;KoreanCryptoKOR · 引用 · 2026-12-16 12:33:40 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133178746517540959) · [被引用帖](https://x.com/i/status/2133039737531429048) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/J1Wpmugrooj1yMyQKrdZ2vwRXG5rhfx3vTnYE39gpump) · [GMGN](https://gmgn.ai/sol/token/J1Wpmugrooj1yMyQKrdZ2vwRXG5rhfx3vTnYE39gpump) · [DEX 交易对](https://dexscreener.com/solana/hga48qxtpcglstsfysdirpjzq8aobpjvepugmxhfgdro) · [DEX 交易对](https://dexscreener.com/solana/hp7bfepzmtdzbbby4hvaedmpftek8mzzgsrby2ckxdvi) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/J1Wpmugrooj1yMyQKrdZ2vwRXG5rhfx3vTnYE39gpump)

<a id="coin-23"></a>

### 23. TOSHI／Toshi

Base · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `0xAC1Bd2486aAf3B5C0fc3Fd868558b082a531B2B4`

流通市值 [$26.08M](https://www.coingecko.com/en/coins/toshi)（CoinGecko） · 创建 [1163.9 天](https://gmgn.ai/base/token/0xac1bd2486aaf3b5c0fc3fd868558b082a531b2b4)（2023-10-09 15:02 UTC，GMGN） · DEX 最大可见池 WETH $604.50K · [GMGN 报价资产 WETH，流动性 $509.01K](https://gmgn.ai/base/token/0xac1bd2486aaf3b5c0fc3fd868558b082a531b2b4)<br>首帖后价格 · 12-16 11:55 至 12-16 13:15 UTC · 期末 -0.6% · 区间最高 +0.8% · 最低 -0.6%

回复项目官号坚持运营，未给出新事件或资金流证据。

2026-12-16 11:52:23 UTC · &#64;atzebase 回复 1

- &#64;atzebase · 回复 · 2026-12-16 11:52:23 · 早报后发布 · 正文 · [X 原帖](https://x.com/atzebase/status/2133168358497611779) · [父帖](https://x.com/i/status/2133164216949583995)

[BaseScan](https://basescan.org/token/0xac1bd2486aaf3b5c0fc3fd868558b082a531b2b4) · [GMGN](https://gmgn.ai/base/token/0xac1bd2486aaf3b5c0fc3fd868558b082a531b2b4) · [CoinGecko](https://www.coingecko.com/en/coins/toshi) · [DEX 交易对](https://dexscreener.com/base/0x4b0aaf3ebb163dd45f663b38b6d93f6093ebc2d3)

<a id="coin-24"></a>

### 24. bun

Solana · 1 个账号本人参与 / 3 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖 · 5 条转发线索 · 1 条上下文或截图线索

**CA** `HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump`

流通市值 [$352.03K](https://gmgn.ai/sol/token/HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump)（GMGN） · 创建 [6.6 天](https://gmgn.ai/sol/token/HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump)（2026-12-09 23:22 UTC，GMGN） · DEX 最大可见池 SOL $40.12K · [GMGN 报价资产 SOL，流动性 $38.92K](https://gmgn.ai/sol/token/HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump)<br>15 天内、低于 100 万美元 · 创建约 158.1 小时 · 近 1 小时成交 $13.26K · 买入额减卖出额 −$142.27 · 持有人 633 · 前十地址占比 27.99%<br>首帖后价格 · 12-15 19:25 至 12-16 13:15 UTC · 期末 +37.9% · 区间最高 +73.4% · 最低 -24.8%

兔子头像与水果分支形成社群二创，关注外部创作者是否持续加入。

2026-12-15 19:22:06 至 2026-12-16 11:39:25 UTC · &#64;uncleibbra 转发线索 5、引用 2、对话上下文 1、原创 1

- &#64;uncleibbra · 转发线索 · 2026-12-15 19:19:22（被转发原帖时间） · 早报已收 · 正文 · [X 原帖](https://x.com/bunthebunnymeme/status/2132918457788215362)
- &#64;uncleibbra · 引用 · 2026-12-15 19:22:06 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132919144429314211) · [被引用帖](https://x.com/i/status/2132918457788215362) · 抓取正文含完整 CA
- &#64;uncleibbra · 转发线索 · 2026-12-15 21:36:38（被转发原帖时间） · 早报已收 · 正文 · [X 原帖](https://x.com/Mxngoo__/status/2132953001845465214)
- &#64;uncleibbra · 转发线索 · 2026-12-15 21:37:39（被转发原帖时间） · 补检 · 同一讨论线程 · [X 原帖](https://x.com/bunthebunnymeme/status/2132953255638642830)
- &#64;uncleibbra · 引用 · 2026-12-15 21:39:22 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132953689015161074) · [被引用帖](https://x.com/i/status/2132953001845465214) · 抓取正文含完整 CA
- &#64;uncleibbra · 转发线索 · 2026-12-16 04:24:10（被转发原帖时间） · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/bunthebunnymeme/status/2133055560996016382)
- &#64;uncleibbra · 转发线索 · 2026-12-16 06:27:15（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/0xtearss/status/2133086536564662601)
- &#64;uncleibbra · 转发线索 · 2026-12-16 09:19:00（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/bunthebunnymeme/status/2133129756467958231)
- &#64;uncleibbra · 原创 · 2026-12-16 11:39:25 · 早报后发布 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2133165096327122977) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump) · [GMGN](https://gmgn.ai/sol/token/HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump) · [DEX 交易对](https://dexscreener.com/solana/9sa4aib1xg9gzzctptcmduvgg3gue53pbyjqsz6oyt2v) · [DEX 交易对](https://dexscreener.com/solana/auq5tcrycbggbvzmfpxznty4sykw25dzkpqhkojyqbrn) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/HkLmW2gMNcdRXTJUraMveE6JN7HepnsyAbMfJcz3pump)

<a id="coin-25"></a>

### 25. NOVAAI／NovaAI

Robinhood Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `0x51250B135174Ca09450EC01c4afF73CF69DBb590`

流通市值 [$272.19M](https://gmgn.ai/robinhood/token/0x51250b135174ca09450ec01c4aff73cf69dbb590)（GMGN） · 创建 [119.5 天](https://gmgn.ai/robinhood/token/0x51250b135174ca09450ec01c4aff73cf69dbb590)（2026-08-19 00:44 UTC，GMGN） · DEX 最大可见池 ETH $1.13M · [GMGN 报价资产 ETH，流动性 $1.13M](https://gmgn.ai/robinhood/token/0x51250b135174ca09450ec01c4aff73cf69dbb590)<br>首帖后价格 · 12-16 11:35 至 12-16 13:15 UTC · 期末 -3.6% · 区间最高 +2.1% · 最低 -3.7%

AI 虚拟偶像与 Meme 结合，作者比较此前反弹，留意撤出深度。

2026-12-16 11:31:59 UTC · &#64;KoreanCryptoKOR 引用 1

- &#64;KoreanCryptoKOR · 引用 · 2026-12-16 11:31:59 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133163225135120417) · [被引用帖](https://x.com/i/status/2131278429358313819) · 抓取正文含完整 CA

[Blockscout](https://robinhoodchain.blockscout.com/token/0x51250b135174ca09450ec01c4aff73cf69dbb590) · [GMGN](https://gmgn.ai/robinhood/token/0x51250b135174ca09450ec01c4aff73cf69dbb590) · [DEX 交易对](https://dexscreener.com/robinhood/0xa85f02f8e836e92912c8e0588f60b8868eedc154e558c10a1966269e5122b77c)

<a id="coin-26"></a>

### 26. ALBERT（Solana）

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `A8owUsDYZjrwJaaqwNGUyar4n7d1AEoSksmh5wfuSoMW`

流通市值 [$45.10K](https://gmgn.ai/sol/token/A8owUsDYZjrwJaaqwNGUyar4n7d1AEoSksmh5wfuSoMW)（GMGN） · 创建 [0.6 天](https://gmgn.ai/sol/token/A8owUsDYZjrwJaaqwNGUyar4n7d1AEoSksmh5wfuSoMW)（2026-12-15 22:00 UTC，GMGN） · [GMGN 报价资产 OPENAI，流动性 $16.16K](https://gmgn.ai/sol/token/A8owUsDYZjrwJaaqwNGUyar4n7d1AEoSksmh5wfuSoMW)<br>15 天内、低于 100 万美元 · 创建约 15.5 小时 · 近 1 小时成交 $9.39K · 买入额减卖出额 +$570.26 · 持有人 359 · 前十地址占比 24.31%<br>首帖后价格 · 12-16 09:30 至 12-16 13:15 UTC · 期末 +16.1% · 区间最高 +148.2% · 最低 -7.1%

回复中直接附地址喊涨，和 Base 同名盘没有可确认的关联。

2026-12-16 09:28:15 UTC · &#64;kingofgoldendog 回复 1

- &#64;kingofgoldendog · 回复 · 2026-12-16 09:28:15 · 早报后发布 · 正文 · [X 原帖](https://x.com/kingofgoldendog/status/2133132086295109936) · [父帖](https://x.com/i/status/2133131483611373794) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/A8owUsDYZjrwJaaqwNGUyar4n7d1AEoSksmh5wfuSoMW) · [GMGN](https://gmgn.ai/sol/token/A8owUsDYZjrwJaaqwNGUyar4n7d1AEoSksmh5wfuSoMW) · [DEX 交易对](https://dexscreener.com/solana/8t3qjstyqqd1ybbfpbeuzgzr3enayljsvfugun5fwjpy) · [DEX 交易对](https://dexscreener.com/solana/cex9wnczffcmgmugvcpkonkuzcfcm65wrxmwmruof9vp) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/A8owUsDYZjrwJaaqwNGUyar4n7d1AEoSksmh5wfuSoMW)

<a id="coin-27"></a>

### 27. QRL／Quantum Resistant Ledger

QRL · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `本链原生币，无发行合约`

流通市值 [$133.12M](https://www.coingecko.com/en/coins/quantum-resistant-ledger)（CoinGecko） · 创建 待核实

QRL 2.0 候选版本预期，仍需核实主网发布与使用情况。

2026-12-16 09:19:21 UTC · &#64;KoreanCryptoKOR 回复 1

- &#64;KoreanCryptoKOR · 回复 · 2026-12-16 09:19:21 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133129845320396974) · [父帖](https://x.com/i/status/2133110905055383947)

[CoinGecko](https://www.coingecko.com/en/coins/quantum-resistant-ledger)

<a id="coin-28"></a>

### 28. PYTH／Pyth Network

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3`

流通市值 [$312.95M](https://www.coingecko.com/en/coins/pyth-network)（CoinGecko） · 来源读数有差异 · 创建 [1216.8 天](https://gmgn.ai/sol/token/HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3)（2023-08-17 17:27 UTC，GMGN） · DEX 最大可见池 SOL $242.41K · [GMGN 报价资产 SOL，流动性 $62.13K](https://gmgn.ai/sol/token/HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3) · 两处深度口径或池子不同，退出能力待核 · GMGN $397.03M / GeckoTerminal $313.04M<br>首帖后价格 · 12-16 09:20 至 12-16 13:15 UTC · 期末 +0.1% · 区间最高 +1.7% · 最低 -0.7%

亚洲企业行动数据扩展，产品使用量与代币需求未必同步。

2026-12-16 09:18:48 UTC · &#64;KoreanCryptoKOR 回复 1

- &#64;KoreanCryptoKOR · 回复 · 2026-12-16 09:18:48 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133129705872380388) · [父帖](https://x.com/i/status/2133112234045805011) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3) · [GMGN](https://gmgn.ai/sol/token/HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3) · [CoinGecko](https://www.coingecko.com/en/coins/pyth-network) · [DEX 交易对](https://dexscreener.com/solana/9n3dslrerzqp95dhxywft7xv8d8xngflauhtehqvaxac) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3)

<a id="coin-29"></a>

### 29. 烤了熊／KoalaBear

BNB Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖

**CA** `0x4c8382a3B1CaBA4e072b2ae9aaA533BE521B7777`

流通市值 [$3.47K](https://gmgn.ai/bsc/token/0x4c8382a3b1caba4e072b2ae9aaa533be521b7777)（GMGN） · 创建 [0.2 天](https://gmgn.ai/bsc/token/0x4c8382a3b1caba4e072b2ae9aaa533be521b7777)（2026-12-16 09:16 UTC，GMGN） · DEX 最大可见池 WBNB $6.34K · [GMGN 报价资产 BNB，流动性 $1.09K](https://gmgn.ai/bsc/token/0x4c8382a3b1caba4e072b2ae9aaa533be521b7777) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 4.2 小时 · 近 1 小时成交 $417.04 · 买入额减卖出额 −$281.64 · 持有人 33 · 前十地址占比 17.91%<br>首帖后价格 · 12-16 09:20 至 12-16 13:15 UTC · 期末 -71.5% · 区间最高 +63.5% · 最低 -73.9%

借新链动物梗宣传，地址实际落在 BNB Chain，留意跨链同图盘。

2026-12-16 09:18:16 UTC · &#64;feibo03 回复 1

- &#64;feibo03 · 回复 · 2026-12-16 09:18:16 · 早报后发布 · 正文 · [X 原帖](https://x.com/feibo03/status/2133129573605036370) · [父帖](https://x.com/i/status/2133127221879656845) · 抓取正文含完整 CA

[BscScan](https://bscscan.com/token/0x4c8382a3b1caba4e072b2ae9aaa533be521b7777) · [GMGN](https://gmgn.ai/bsc/token/0x4c8382a3b1caba4e072b2ae9aaa533be521b7777) · [DEX 交易对](https://dexscreener.com/bsc/0xb65e8bbb81d3fc5cb8ad33285f080a933b8e8561) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x4c8382a3b1caba4e072b2ae9aaa533be521b7777)

<a id="coin-30"></a>

### 30. wQBT／Wrapped QBT

Ethereum · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖 · 2 条上下文或截图线索

**CA** `0x732a8F6c63e10EE99aD2C0c229d6607D0ac7e693`

流通市值 [$1.24M](https://gmgn.ai/eth/token/0x732a8f6c63e10ee99ad2c0c229d6607d0ac7e693)（GMGN） · 创建 [4.9 天](https://gmgn.ai/eth/token/0x732a8f6c63e10ee99ad2c0c229d6607d0ac7e693)（2026-12-11 15:03 UTC，GMGN） · DEX 最大可见池 USDC $307.06K · [GMGN 报价资产 USDC，流动性 $307.42K](https://gmgn.ai/eth/token/0x732a8f6c63e10ee99ad2c0c229d6607d0ac7e693)<br>首帖后价格 · 12-16 09:15 至 12-16 13:15 UTC · 期末 +2.3% · 区间最高 +13.9% · 最低 -13.5%

Qbit 的以太坊封装资产，交易所上市只是期待，须独立核验兑付机制。

2026-12-16 09:11:40 UTC · &#64;xanonxbt 引用 1、对话上下文 2

- &#64;xanonxbt · 引用 · 2026-12-16 09:11:40 · 早报后发布 · 正文 · [X 原帖](https://x.com/xanonxbt/status/2133127913734373401) · [被引用帖](https://x.com/i/status/2132751960931725737)
- &#64;xanonxbt · 回复 · 2026-12-16 09:46:35 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133136697215066440) · [父帖](https://x.com/i/status/2133133100670685369) · [上一级对话](https://x.com/i/status/2133127913734373401)
- &#64;xanonxbt · 回复 · 2026-12-16 09:46:46 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133136746774958510) · [父帖](https://x.com/i/status/2133134325977649218) · [上一级对话](https://x.com/i/status/2133127913734373401)

[Etherscan](https://etherscan.io/token/0x732a8f6c63e10ee99ad2c0c229d6607d0ac7e693) · [GMGN](https://gmgn.ai/eth/token/0x732a8f6c63e10ee99ad2c0c229d6607d0ac7e693) · [DEX 交易对](https://dexscreener.com/ethereum/0x5becf0dbfde730443998018d82d45595b6fc77e881d18a0d37871934fce579e0) · [DEX 交易对](https://dexscreener.com/ethereum/0x1050ca2dd0aa53b49451c1bee380162101df61c6e4594ef59ce05447ada3d11a)

<a id="coin-31"></a>

### 31. ZMR／Zecnero

Zecnero · 1 个账号本人参与 / 1 条帖 · 近 6 小时 1 条 · 本轮新见 1 条本人帖 · 2 条上下文或截图线索

**CA** `本链原生币，无发行合约`

流通市值 待核实 · 创建 待核实

CPU 挖矿与隐私题材，作者谈到场外意向，目标价不等于可成交价。

2026-12-16 09:11:40 UTC · &#64;xanonxbt 引用 1、对话上下文 2

- &#64;xanonxbt · 引用 · 2026-12-16 09:11:40 · 早报后发布 · 正文 · [X 原帖](https://x.com/xanonxbt/status/2133127913734373401) · [被引用帖](https://x.com/i/status/2132751960931725737)
- &#64;xanonxbt · 回复 · 2026-12-16 09:46:35 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133136697215066440) · [父帖](https://x.com/i/status/2133133100670685369) · [上一级对话](https://x.com/i/status/2133127913734373401)
- &#64;xanonxbt · 回复 · 2026-12-16 09:46:46 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133136746774958510) · [父帖](https://x.com/i/status/2133134325977649218) · [上一级对话](https://x.com/i/status/2133127913734373401)

<a id="coin-32"></a>

### 32. 宫百万

BNB Chain · 1 个账号本人参与 / 2 条帖 · 近 6 小时 1 条 · 本轮新见 2 条本人帖 · 1 条上下文或截图线索

**CA** `0x9D74EC030bD14e1de82e1564C8732328989d7777`

流通市值 [$81.69K](https://gmgn.ai/bsc/token/0x9d74ec030bd14e1de82e1564c8732328989d7777)（GMGN） · 创建 [0.3 天](https://gmgn.ai/bsc/token/0x9d74ec030bd14e1de82e1564c8732328989d7777)（2026-12-16 06:38 UTC，GMGN） · DEX 最大可见池 FXIon $25.52K · [GMGN 报价资产 FXIon，流动性 $25.46K](https://gmgn.ai/bsc/token/0x9d74ec030bd14e1de82e1564c8732328989d7777)<br>15 天内、低于 100 万美元 · 创建约 6.8 小时 · 近 1 小时成交 $11.83K · 买入额减卖出额 −$1.72K · 持有人 428 · 前十地址占比 21.58%<br>首帖后价格 · 12-16 07:10 至 12-16 13:15 UTC · 期末 +18.3% · 区间最高 +127.0% · 最低 -60.3%

把 PNUT 下架套进接棒故事，只有单账号在推，底池资产还要承受股市波动。

2026-12-16 07:08:11 至 2026-12-16 08:19:43 UTC · &#64;jadedev888 原创 1、引用 1、对话上下文 1

- &#64;jadedev888 · 原创 · 2026-12-16 07:08:11 · 早报后发布 · 正文 · [X 原帖](https://x.com/jadedev888/status/2133096838572179509) · 抓取正文含完整 CA
- &#64;jadedev888 · 引用 · 2026-12-16 08:19:43 · 早报后发布 · 正文 · [X 原帖](https://x.com/jadedev888/status/2133114837169541370) · [被引用帖](https://x.com/i/status/2133096838572179509)
- &#64;jadedev888 · 回复 · 2026-12-16 08:21:36 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/jadedev888/status/2133115311885001172) · [父帖](https://x.com/i/status/2133115166405616092) · [上一级对话](https://x.com/i/status/2133096838572179509)

[BscScan](https://bscscan.com/token/0x9d74ec030bd14e1de82e1564c8732328989d7777) · [GMGN](https://gmgn.ai/bsc/token/0x9d74ec030bd14e1de82e1564c8732328989d7777) · [DEX 交易对](https://dexscreener.com/bsc/0xc142e227e8bbecd6bc347fa4f42d24bce0fea611) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x9d74ec030bd14e1de82e1564c8732328989d7777)

<a id="coin-33"></a>

### 33. 奶蛙

BNB Chain · 1 个账号本人参与 / 2 条帖 · 近 6 小时 1 条 · 本轮新见 2 条本人帖 · 2 条上下文或截图线索

**CA** `0xa184D5AD47c9e756117c6590371beE0d0D477777`

流通市值 [$1.73M](https://www.geckoterminal.com/bsc/tokens/0xa184d5ad47c9e756117c6590371bee0d0d477777)（GeckoTerminal） · 创建 [131.2 天](https://gmgn.ai/bsc/token/0xa184d5ad47c9e756117c6590371bee0d0d477777)（2026-08-07 09:48 UTC，GMGN） · DEX 最大可见池 QQQB $152.94K · [GMGN 报价资产 QQQB，流动性 $152.95K](https://gmgn.ai/bsc/token/0xa184d5ad47c9e756117c6590371bee0d0d477777)<br>首帖后价格 · 12-16 06:00 至 12-16 13:15 UTC · 期末 +4.1% · 区间最高 +21.3% · 最低 -12.3%

奶龙相关争议引发二创反抗梗，需区分真实法律进展与社区戏仿。

2026-12-16 05:55:37 至 2026-12-16 07:55:30 UTC · &#64;run1ooooo1 回复 2、对话上下文 2

- &#64;run1ooooo1 · 回复 · 2026-12-16 05:55:37 · 早报后发布 · 正文 · [X 原帖](https://x.com/run1ooooo1/status/2133078572663459961) · [父帖](https://x.com/i/status/2133078151471534362) · [上一级对话](https://x.com/i/status/2133054036215742564)
- &#64;run1ooooo1 · 回复 · 2026-12-16 05:57:51 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2133079134448554469) · [父帖](https://x.com/i/status/2133078151471534362) · [上一级对话](https://x.com/i/status/2133054036215742564)
- &#64;run1ooooo1 · 回复 · 2026-12-16 06:03:26 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2133080542778454354) · [父帖](https://x.com/i/status/2133080311529713769) · [上一级对话](https://x.com/i/status/2133078572663459961)
- &#64;run1ooooo1 · 回复 · 2026-12-16 07:55:30 · 早报后发布 · 正文 · [X 原帖](https://x.com/run1ooooo1/status/2133108743256875327) · [父帖](https://x.com/i/status/2133107230677573904) · 抓取正文含完整 CA

[BscScan](https://bscscan.com/token/0xa184d5ad47c9e756117c6590371bee0d0d477777) · [GMGN](https://gmgn.ai/bsc/token/0xa184d5ad47c9e756117c6590371bee0d0d477777) · [DEX 交易对](https://dexscreener.com/bsc/0xd9ca33d1da25d950d702eb94cf1e7c48ad14a2a2) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0xa184d5ad47c9e756117c6590371bee0d0d477777)

<a id="coin-34"></a>

### 34. ETCHY

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖 · 1 条上下文或截图线索

**CA** `GM8EysYT8NRSsoULdeYShbRsUdhoUoiB9EN4eW3YETCH`

流通市值 [$4.42M](https://www.geckoterminal.com/solana/tokens/GM8EysYT8NRSsoULdeYShbRsUdhoUoiB9EN4eW3YETCH)（GeckoTerminal） · 创建 [63.9 天](https://gmgn.ai/sol/token/GM8EysYT8NRSsoULdeYShbRsUdhoUoiB9EN4eW3YETCH)（2026-10-13 16:46 UTC，GMGN） · DEX 最大可见池 WBTC $181.61K · [GMGN 报价资产 WBTC，流动性 $182.75K](https://gmgn.ai/sol/token/GM8EysYT8NRSsoULdeYShbRsUdhoUoiB9EN4eW3YETCH)<br>首帖后价格 · 12-16 06:35 至 12-16 13:15 UTC · 期末 -30.4% · 区间最高 +7.9% · 最低 -33.1%

跨链符文发射与交易平台，另一账号确认所谈为 Etchy 生态，交易额与可留存收入要分开。

2026-12-16 06:31:41 UTC · &#64;xbtDLN 对话上下文 1 ／ &#64;btc2ai 原创 1

- &#64;xbtDLN · 回复 · 2026-12-16 05:55:01 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xbtDLN/status/2133078424696885432) · [父帖](https://x.com/i/status/2133070828010954838) · [父帖所引](https://x.com/i/status/2130003897372868657)
- &#64;btc2ai · 原创 · 2026-12-16 06:31:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/btc2ai/status/2133087652102672634) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/GM8EysYT8NRSsoULdeYShbRsUdhoUoiB9EN4eW3YETCH) · [GMGN](https://gmgn.ai/sol/token/GM8EysYT8NRSsoULdeYShbRsUdhoUoiB9EN4eW3YETCH) · [DEX 交易对](https://dexscreener.com/solana/a17ssu23iadcwlx5ykz7qxpgdlptpcsegfl9dbzjphx2) · [DEX 交易对](https://dexscreener.com/solana/3avwfgz2urzh62b7lh7nsgjgymrmdb8n9lelvj6vdmon) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/GM8EysYT8NRSsoULdeYShbRsUdhoUoiB9EN4eW3YETCH)

<a id="coin-35"></a>

### 35. OPCAT／OP_CAT

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖

**CA** `BJL6UgRceGFc5JVtX7EPrVQdCbertqNtyVdAFWyHETCH`

流通市值 [$736.28K](https://www.geckoterminal.com/solana/tokens/BJL6UgRceGFc5JVtX7EPrVQdCbertqNtyVdAFWyHETCH)（GeckoTerminal） · 创建 [12.7 天](https://gmgn.ai/sol/token/BJL6UgRceGFc5JVtX7EPrVQdCbertqNtyVdAFWyHETCH)（2026-12-03 21:45 UTC，GMGN） · DEX 最大可见池 WBTC $84.19K · [GMGN 报价资产 WBTC，流动性 $83.33K](https://gmgn.ai/sol/token/BJL6UgRceGFc5JVtX7EPrVQdCbertqNtyVdAFWyHETCH)<br>15 天内、低于 100 万美元 · 创建约 303.7 小时 · 近 1 小时成交 $56.64K · 买入额减卖出额 −$7.59K · 持有人 2972 · 前十地址占比 27.72%<br>首帖后价格 · 12-16 06:35 至 12-16 13:15 UTC · 期末 +2.3% · 区间最高 +47.5% · 最低 -6.5%

BTC 脚本扩展提案相关叙事，买入代币没有协议投票权。

2026-12-16 06:31:41 UTC · &#64;btc2ai 原创 1

- &#64;btc2ai · 原创 · 2026-12-16 06:31:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/btc2ai/status/2133087652102672634) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/BJL6UgRceGFc5JVtX7EPrVQdCbertqNtyVdAFWyHETCH) · [GMGN](https://gmgn.ai/sol/token/BJL6UgRceGFc5JVtX7EPrVQdCbertqNtyVdAFWyHETCH) · [DEX 交易对](https://dexscreener.com/solana/gjtpwasqphwqgcacqg5v4whfuwxxswld47gij5qqvehr) · [DEX 交易对](https://dexscreener.com/solana/2k5t9gbuxrjqqats7s4m6qwyqstrbvmzzsxv1unqlpph) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/BJL6UgRceGFc5JVtX7EPrVQdCbertqNtyVdAFWyHETCH)

<a id="coin-36"></a>

### 36. CLAWDE

Robinhood Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖

**CA** `0x9FaE5C14252275BEA63CB5bCaAc9793cd87C1E18`

流通市值 [$2.62M](https://gmgn.ai/robinhood/token/0x9fae5c14252275bea63cb5bcaac9793cd87c1e18)（GMGN） · 创建 [7.6 天](https://gmgn.ai/robinhood/token/0x9fae5c14252275bea63cb5bcaac9793cd87c1e18)（2026-12-09 00:13 UTC，GMGN） · DEX 最大可见池 ANT $509.06K · [GMGN 报价资产 ANT，流动性 $472.37K](https://gmgn.ai/robinhood/token/0x9fae5c14252275bea63cb5bcaac9793cd87c1e18)<br>首帖后价格 · 12-16 06:35 至 12-16 13:15 UTC · 期末 -3.2% · 区间最高 +3.3% · 最低 -9.0%

以 Anthropic 代币化股票为报价资产的猫梗，股价和池中币价双重波动。

2026-12-16 06:31:41 UTC · &#64;btc2ai 原创 1

- &#64;btc2ai · 原创 · 2026-12-16 06:31:41 · 早报后发布 · 正文 · [X 原帖](https://x.com/btc2ai/status/2133087652102672634) · 抓取正文含完整 CA

[Blockscout](https://robinhoodchain.blockscout.com/token/0x9fae5c14252275bea63cb5bcaac9793cd87c1e18) · [GMGN](https://gmgn.ai/robinhood/token/0x9fae5c14252275bea63cb5bcaac9793cd87c1e18) · [DEX 交易对](https://dexscreener.com/robinhood/0x2843b33f042108d22423760e183522b9832a06ac0ffa6a27e60626e4c00a4bc8) · [DEX 交易对](https://dexscreener.com/robinhood/0x49b920781c52eebf9c614a5f2f31eaa16db0765d)

<a id="coin-37"></a>

### 37. ∅／Orb

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 2 条本人帖

**CA** `GWMNRrVvApffoz4uao3sykWKaaTiugvYX9aGinFSpump`

流通市值 [$65.44K](https://gmgn.ai/sol/token/GWMNRrVvApffoz4uao3sykWKaaTiugvYX9aGinFSpump)（GMGN） · 创建 [0.7 天](https://gmgn.ai/sol/token/GWMNRrVvApffoz4uao3sykWKaaTiugvYX9aGinFSpump)（2026-12-15 21:06 UTC，GMGN） · DEX 最大可见池 SOL $17.69K · [GMGN 报价资产 SOL，流动性 $16.72K](https://gmgn.ai/sol/token/GWMNRrVvApffoz4uao3sykWKaaTiugvYX9aGinFSpump)<br>15 天内、低于 100 万美元 · 创建约 16.4 小时 · 近 1 小时成交 $23.89K · 买入额减卖出额 −$2.56K · 持有人 845 · 前十地址占比 23.54%<br>首帖后价格 · 12-16 06:25 至 12-16 13:15 UTC · 期末 -51.3% · 区间最高 +5.5% · 最低 -53.9%

给智能代理的货币实验，模型能否执行、代币权利与项目方关系仍需分别核验。

2026-12-16 06:20:59 至 2026-12-16 06:21:06 UTC · &#64;dbarobin 原创 2

- &#64;dbarobin · 原创 · 2026-12-16 06:20:59 · 早报后发布 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133084956561981613) · [长文正文](https://x.com/i/article/2133084675891728384) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 06:21:06 · 早报后发布 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133084988014772293) · [长文正文](https://x.com/i/article/2133084755986132992) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/GWMNRrVvApffoz4uao3sykWKaaTiugvYX9aGinFSpump) · [GMGN](https://gmgn.ai/sol/token/GWMNRrVvApffoz4uao3sykWKaaTiugvYX9aGinFSpump) · [项目资料](https://orbeconomy.com) · [DEX 交易对](https://dexscreener.com/solana/rvjn5ajeewxuvdyusnsljcoxxsqvjbmt8v3syxnjzx7) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/GWMNRrVvApffoz4uao3sykWKaaTiugvYX9aGinFSpump)

<a id="coin-38"></a>

### 38. Orb（版本未定）

未定 · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 2 条本人帖

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

账号回应是否清仓以及质疑项目真实性的追问，父帖只写 orb，未将其归入同名的 Solana 版。

2026-12-16 04:02:16 至 2026-12-16 05:49:27 UTC · &#64;LacosteTN26 回复 2

- &#64;LacosteTN26 · 回复 · 2026-12-16 04:02:16 · 早报后发布 · 父帖 · [X 原帖](https://x.com/LacosteTN26/status/2133050047428214911) · [父帖](https://x.com/i/status/2133046494702006521) · [上一级对话](https://x.com/i/status/2133035194328535257)
- &#64;LacosteTN26 · 回复 · 2026-12-16 05:49:27 · 早报后发布 · 父帖 · [X 原帖](https://x.com/LacosteTN26/status/2133077023677383059) · [父帖](https://x.com/i/status/2133072988345913634) · [上一级对话](https://x.com/i/status/2133035194328535257)

<a id="coin-39"></a>

### 39. Pikku

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖

**CA** `7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump`

流通市值 [$473.09K](https://gmgn.ai/sol/token/7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump)（GMGN） · 创建 [8.8 天](https://gmgn.ai/sol/token/7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump)（2026-12-07 18:02 UTC，GMGN） · DEX 最大可见池 SOL $53.93K · [GMGN 报价资产 SOL，流动性 $53.16K](https://gmgn.ai/sol/token/7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump)<br>15 天内、低于 100 万美元 · 创建约 211.4 小时 · 近 1 小时成交 $16.55K · 买入额减卖出额 +$1.26K · 持有人 1251 · 前十地址占比 23.88%<br>首帖后价格 · 12-16 05:45 至 12-16 13:15 UTC · 期末 -15.4% · 区间最高 +13.8% · 最低 -25.9%

一只在岛上自主活动的 AI 水豚，开源仓库可查，未看到作者认领该币。

2026-12-16 05:44:26 UTC · &#64;cfm_sol 原创 1

- &#64;cfm_sol · 原创 · 2026-12-16 05:44:26 · 早报后发布 · 正文 · [X 原帖](https://x.com/cfm_sol/status/2133075759946400111) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump) · [GMGN](https://gmgn.ai/sol/token/7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump) · [项目资料](https://github.com/haydenbleasel/pikku) · [DEX 交易对](https://dexscreener.com/solana/7hwip9eb6urn4t7lxu9kfbkb6kwmm9gxtgarubjtd5sg) · [DEX 交易对](https://dexscreener.com/solana/3vtxbyvff6vknjgcafk4tmrzzcvdtfz4d5eevtzfiin3) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump)

<a id="coin-40"></a>

### 40. SPLINE／Spline

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖 · 2 条转发线索

**CA** `6DKNtmWiX4K75zjAM2ApkKeNXiDcPE4QGVpNdJExhRSk`

流通市值 [$1.49K](https://gmgn.ai/sol/token/6DKNtmWiX4K75zjAM2ApkKeNXiDcPE4QGVpNdJExhRSk)（GMGN） · 创建 [0.4 天](https://gmgn.ai/sol/token/6DKNtmWiX4K75zjAM2ApkKeNXiDcPE4QGVpNdJExhRSk)（2026-12-16 04:52 UTC，GMGN） · [GMGN 报价资产 SOL，流动性 $2.69K](https://gmgn.ai/sol/token/6DKNtmWiX4K75zjAM2ApkKeNXiDcPE4QGVpNdJExhRSk)<br>15 天内、低于 100 万美元 · 创建约 8.6 小时 · 近 1 小时成交 $532.87 · 买入额减卖出额 −$329.63 · 持有人 40 · 前十地址占比 25.85%<br>首帖后价格 · 12-16 05:05 至 12-16 13:15 UTC · 期末 -86.6% · 区间最高 +96.4% · 最低 -88.1%

发行曲线和毕业后再分配机制，所谓托底是帖子推断，不构成保底。

2026-12-16 05:04:34 UTC · &#64;mewudi669 转发线索 2、引用 1

- &#64;mewudi669 · 转发线索 · 2026-12-16 04:54:16（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/splinepad/status/2133063134017372504) · 抓取正文含完整 CA
- &#64;mewudi669 · 引用 · 2026-12-16 05:04:34 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133065728857440381) · [被引用帖](https://x.com/i/status/2133055124771578180) · 抓取正文含完整 CA
- &#64;mewudi669 · 转发线索 · 2026-12-16 05:46:20（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/splinepad/status/2133076239992717686) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/6DKNtmWiX4K75zjAM2ApkKeNXiDcPE4QGVpNdJExhRSk) · [GMGN](https://gmgn.ai/sol/token/6DKNtmWiX4K75zjAM2ApkKeNXiDcPE4QGVpNdJExhRSk) · [DEX 交易对](https://dexscreener.com/solana/6laiyuq7hji6vq3bggesanrtq7s4quystp6hbmhs9hf1) · [DEX 交易对](https://dexscreener.com/solana/2svsnnkxzvtfhx322acxcux8phxpwe9ixocwqjtmx3cx) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/6DKNtmWiX4K75zjAM2ApkKeNXiDcPE4QGVpNdJExhRSk)

<a id="coin-41"></a>

### 41. GALAXYCOIN／银河币

BNB Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖

**CA** `0xAa70b7F220229518fc0F6674B47F0140bb4DFFfF`

流通市值 [$69.47K](https://gmgn.ai/bsc/token/0xaa70b7f220229518fc0f6674b47f0140bb4dffff)（GMGN） · 创建 [0.6 天](https://gmgn.ai/bsc/token/0xaa70b7f220229518fc0f6674b47f0140bb4dffff)（2026-12-15 23:58 UTC，GMGN） · [GMGN 报价资产 SPCXB，流动性 $21.97K](https://gmgn.ai/bsc/token/0xaa70b7f220229518fc0f6674b47f0140bb4dffff)<br>15 天内、低于 100 万美元 · 创建约 13.5 小时 · 近 1 小时成交 $9.01K · 买入额减卖出额 −$1.72K · 持有人 584 · 前十地址占比 27.18%<br>首帖后价格 · 12-16 04:20 至 12-16 13:15 UTC · 期末 -41.0% · 区间最高 +28.8% · 最低 -62.9%

讨论 four 上的癌症捐赠叙事，尚未见受益方收款凭证。

2026-12-16 04:16:40 UTC · &#64;feibo03 引用 1

- &#64;feibo03 · 引用 · 2026-12-16 04:16:40 · 早报后发布 · 正文 · [X 原帖](https://x.com/feibo03/status/2133053674842992795) · [被引用帖](https://x.com/i/status/2132983347614036426) · 抓取正文含完整 CA

[BscScan](https://bscscan.com/token/0xaa70b7f220229518fc0f6674b47f0140bb4dffff) · [GMGN](https://gmgn.ai/bsc/token/0xaa70b7f220229518fc0f6674b47f0140bb4dffff) · [DEX 交易对](https://dexscreener.com/bsc/0xaa70b7f220229518fc0f6674b47f0140bb4dffff:4meme) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0xaa70b7f220229518fc0f6674b47f0140bb4dffff)

<a id="coin-42"></a>

### 42. PEARL／Pearl

Pearl · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖

**CA** `本链原生币，无发行合约`

流通市值 [$665.76M](https://www.coingecko.com/en/coins/pearl-2)（CoinGecko） · 创建 待核实

与 Venice 进行下一年表现比较，作者主观预测。

2026-12-16 04:13:42 UTC · &#64;xanonxbt 回复 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:13:42 · 早报后发布 · 正文 · [X 原帖](https://x.com/xanonxbt/status/2133052925614460969) · [父帖](https://x.com/i/status/2132868033819676801)

[CoinGecko](https://www.coingecko.com/en/coins/pearl-2)

<a id="coin-43"></a>

### 43. PBTC／Purple Bitcoin

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖 · 1 条转发线索

**CA** `HfMbPyDdZH6QMaDDUokjYCkHxzjoGBMpgaUvpLWGbF5p`

流通市值 [$1.71M](https://gmgn.ai/sol/token/HfMbPyDdZH6QMaDDUokjYCkHxzjoGBMpgaUvpLWGbF5p)（GMGN） · 创建 [741.8 天](https://gmgn.ai/sol/token/HfMbPyDdZH6QMaDDUokjYCkHxzjoGBMpgaUvpLWGbF5p)（2024-12-04 19:00 UTC，GMGN） · DEX 最大可见池 SOL $135.50K · [GMGN 报价资产 SOL，流动性 $135.35K](https://gmgn.ai/sol/token/HfMbPyDdZH6QMaDDUokjYCkHxzjoGBMpgaUvpLWGbF5p)<br>首帖后价格 · 12-16 03:30 至 12-16 13:15 UTC · 期末 -6.8% · 区间最高 +0.9% · 最低 -10.3%

转发与回复同一上架消息，不能按两次独立上币事件计算。

2026-12-16 03:26:38 UTC · &#64;KoreanCryptoKOR 转发线索 1、回复 1

- &#64;KoreanCryptoKOR · 转发线索 · 2026-12-16 02:57:07（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/CoinRadarNews/status/2133033651801649262) · 抓取正文含完整 CA
- &#64;KoreanCryptoKOR · 回复 · 2026-12-16 03:26:38 · 早报后发布 · 正文 · [X 原帖](https://x.com/KoreanCryptoKOR/status/2133041082191749344) · [父帖](https://x.com/i/status/2133033651801649262) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/HfMbPyDdZH6QMaDDUokjYCkHxzjoGBMpgaUvpLWGbF5p) · [GMGN](https://gmgn.ai/sol/token/HfMbPyDdZH6QMaDDUokjYCkHxzjoGBMpgaUvpLWGbF5p) · [DEX 交易对](https://dexscreener.com/solana/ath32pblrupjq8ynuhqwajbgbbgprbrw2gzw5jdzxirr) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/HfMbPyDdZH6QMaDDUokjYCkHxzjoGBMpgaUvpLWGbF5p)

<a id="coin-44"></a>

### 44. COLONY／colony

Robinhood Chain · 1 个账号本人参与 / 4 条帖 · 近 6 小时 0 条 · 本轮新见 4 条本人帖

**CA** `0x84E6A3d0B3426b5ac17Eeb72ED6fA80c50B61086`

流通市值 [$13.13K](https://gmgn.ai/robinhood/token/0x84e6a3d0b3426b5ac17eeb72ed6fa80c50b61086)（GMGN） · 创建 [0.6 天](https://gmgn.ai/robinhood/token/0x84e6a3d0b3426b5ac17eeb72ed6fa80c50b61086)（2026-12-15 23:26 UTC，GMGN） · DEX 最大可见池 ANT $6.55K · [GMGN 报价资产 ANT，流动性 $6.55K](https://gmgn.ai/robinhood/token/0x84e6a3d0b3426b5ac17eeb72ed6fa80c50b61086)<br>15 天内、低于 100 万美元 · 创建约 14.0 小时 · 近 1 小时成交 $1.45K · 买入额减卖出额 −$524.74 · 持有人 143 · 前十地址占比 31.77%<br>首帖后价格 · 12-16 02:35 至 12-16 13:15 UTC · 期末 +28.0% · 区间最高 +373.8% · 最低 -64.3%

Glaze 上声称积累 Anthropic 股票代币的基金，四条都来自同一人，持有基金币能否赎回未核。

2026-12-16 02:34:45 至 2026-12-16 02:45:02 UTC · &#64;mewudi669 回复 4

- &#64;mewudi669 · 回复 · 2026-12-16 02:34:45 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133028024513859675) · [父帖](https://x.com/i/status/2133007838318657988) · [父帖所引](https://x.com/i/status/2133000961392070854) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 02:36:14 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133028397064585724) · [父帖](https://x.com/i/status/2133007838318657988) · [父帖所引](https://x.com/i/status/2133000961392070854) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 02:37:57 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133028828264144941) · [父帖](https://x.com/i/status/2133028330677158104) · [上一级对话](https://x.com/i/status/2133028024513859675) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 02:45:02 · 早报后发布 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133030611141238798) · [父帖](https://x.com/i/status/2133007838318657988) · [父帖所引](https://x.com/i/status/2133000961392070854) · 抓取正文含完整 CA

[Blockscout](https://robinhoodchain.blockscout.com/token/0x84e6a3d0b3426b5ac17eeb72ed6fa80c50b61086) · [GMGN](https://gmgn.ai/robinhood/token/0x84e6a3d0b3426b5ac17eeb72ed6fa80c50b61086) · [DEX 交易对](https://dexscreener.com/robinhood/0x468ae4b31429b823eef974a5ac22974fb8402fa948b8a6049420877e6f7326ff) · [DEX 交易对](https://dexscreener.com/robinhood/0xce68db9af36edbbb4d7f3642947ff913b05f1846a658615d5263545fafebe075)

<a id="coin-45"></a>

### 45. ETHOS

未定 · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 1 条本人帖

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

作者对照小市值讨论，多个重名版本无法凭简称确认。

2026-12-16 02:38:21 UTC · &#64;xanonxbt 回复 1

- &#64;xanonxbt · 回复 · 2026-12-16 02:38:21 · 早报后发布 · 正文 · [X 原帖](https://x.com/xanonxbt/status/2133028932429689285) · [父帖](https://x.com/i/status/2132946722850500846)

<a id="coin-46"></a>

### 46. TENOR

Robinhood Chain · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `0x319a14f8aB4b4a10Ce5504f16bC28b9c2892D3F5`

流通市值 [$3.40K](https://gmgn.ai/robinhood/token/0x319a14f8ab4b4a10ce5504f16bc28b9c2892d3f5)（GMGN） · 创建 [1.7 天](https://gmgn.ai/robinhood/token/0x319a14f8ab4b4a10ce5504f16bc28b9c2892d3f5)（2026-12-14 21:45 UTC，GMGN） · DEX 最大可见池 ETH $3.99K · [GMGN 报价资产 ETH，流动性 $4.00K](https://gmgn.ai/robinhood/token/0x319a14f8ab4b4a10ce5504f16bc28b9c2892d3f5)<br>15 天内、低于 100 万美元 · 创建约 39.7 小时 · 近 1 小时成交 $16.44 · 买入额减卖出额 −$16.44 · 持有人 135 · 前十地址占比 22.3%<br>首帖后价格 · 12-16 01:30 至 12-16 13:15 UTC · 期末 -52.4% · 区间最高 +13.8% · 最低 -52.4%

项目关系及亏损截图引发争议，未独立证明团队归属。

2026-12-16 01:26:28 至 2026-12-16 01:27:12 UTC · &#64;mewudi669 回复 2

- &#64;mewudi669 · 回复 · 2026-12-16 01:26:28 · 早报已收 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133010840613949941) · [父帖](https://x.com/i/status/2132810523750113374) · 抓取正文含完整 CA
- &#64;mewudi669 · 回复 · 2026-12-16 01:27:12 · 早报已收 · 正文 · [X 原帖](https://x.com/mewudi669/status/2133011023506637218) · [父帖](https://x.com/i/status/2132810523750113374) · 抓取正文含完整 CA

[Blockscout](https://robinhoodchain.blockscout.com/token/0x319a14f8ab4b4a10ce5504f16bc28b9c2892d3f5) · [GMGN](https://gmgn.ai/robinhood/token/0x319a14f8ab4b4a10ce5504f16bc28b9c2892d3f5) · [DEX 交易对](https://dexscreener.com/robinhood/0xc84a5cb814104a4825f18828e36630af53d40327916e650413e1ad0b24fa36ce) · [DEX 交易对](https://dexscreener.com/robinhood/0x364f6dbbf9a59fa911f76ddd48b076cb525367c8fa5ec5f458fe0a43d9fad734)

<a id="coin-47"></a>

### 47. OMNI／Omnibus

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `3VHH1zAvjLKDpZ9andwPx8Dq7xXbe8TfrfEu7ZeBpump`

流通市值 [$5.06K](https://gmgn.ai/sol/token/3VHH1zAvjLKDpZ9andwPx8Dq7xXbe8TfrfEu7ZeBpump)（GMGN） · 创建 [0.5 天](https://gmgn.ai/sol/token/3VHH1zAvjLKDpZ9andwPx8Dq7xXbe8TfrfEu7ZeBpump)（2026-12-16 00:42 UTC，GMGN） · DEX 最大可见池 SOL $3.67K · [GMGN 报价资产 SOL，流动性 $2.72K](https://gmgn.ai/sol/token/3VHH1zAvjLKDpZ9andwPx8Dq7xXbe8TfrfEu7ZeBpump)<br>15 天内、低于 100 万美元 · 创建约 12.8 小时 · 近 1 小时成交 $259.06 · 买入额减卖出额 +$42.13 · 持有人 184 · 前十地址占比 26.51%<br>首帖后价格 · 12-16 01:25 至 12-16 13:15 UTC · 期末 -86.7% · 区间最高 +15.3% · 最低 -88.8%

主打托管式稳定币服务，关注资产保管、赎回和代币权益。

2026-12-16 01:24:19 至 2026-12-16 01:24:27 UTC · &#64;dbarobin 原创 2

- &#64;dbarobin · 原创 · 2026-12-16 01:24:19 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133010297975882058) · [长文正文](https://x.com/i/article/2133010128505012224) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 01:24:27 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2133010334218924147) · [长文正文](https://x.com/i/article/2133010204048650240) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/3VHH1zAvjLKDpZ9andwPx8Dq7xXbe8TfrfEu7ZeBpump) · [GMGN](https://gmgn.ai/sol/token/3VHH1zAvjLKDpZ9andwPx8Dq7xXbe8TfrfEu7ZeBpump) · [DEX 交易对](https://dexscreener.com/solana/6uipjuguprnljekyvhtwc6ofvaa18ghrmlano2avzjp1) · [项目资料](https://omnibus.cash/token.json) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/3VHH1zAvjLKDpZ9andwPx8Dq7xXbe8TfrfEu7ZeBpump)

<a id="coin-48"></a>

### 48. KAS／Kaspa

Kaspa · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `本链原生币，无发行合约`

流通市值 [$591.02M](https://www.coingecko.com/en/coins/kaspa)（CoinGecko） · 创建 待核实

讨论 Kaspa 在量子安全方向的改进计划，升级进度需要跟踪开发方公告。

2026-12-16 00:48:36 UTC · &#64;CoinSlato 原创 1

- &#64;CoinSlato · 原创 · 2026-12-16 00:48:36 · 早报已收 · 正文 · [X 原帖](https://x.com/CoinSlato/status/2133001310223901180)

<a id="coin-49"></a>

### 49. VIEWS

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `7MvjjJRL5GyLMJorYhEvyjXxbXcRzEXtpn9QL7gspump`

流通市值 [$35.55K](https://gmgn.ai/sol/token/7MvjjJRL5GyLMJorYhEvyjXxbXcRzEXtpn9QL7gspump)（GMGN） · 创建 [1.6 天](https://gmgn.ai/sol/token/7MvjjJRL5GyLMJorYhEvyjXxbXcRzEXtpn9QL7gspump)（2026-12-14 22:25 UTC，GMGN） · DEX 最大可见池 SOL $11.54K · [GMGN 报价资产 SOL，流动性 $10.53K](https://gmgn.ai/sol/token/7MvjjJRL5GyLMJorYhEvyjXxbXcRzEXtpn9QL7gspump)<br>15 天内、低于 100 万美元 · 创建约 39.0 小时 · 近 1 小时成交 $3.41K · 买入额减卖出额 +$246.41 · 持有人 391 · 前十地址占比 26.97%<br>首帖后价格 · 12-16 00:15 至 12-16 13:15 UTC · 期末 -39.8% · 区间最高 +11.7% · 最低 -60.9%

交易终端订单与回购叙事，路由量、收入和实际回购是不同指标。

2026-12-16 00:11:53 至 2026-12-16 00:11:57 UTC · &#64;dbarobin 原创 2

- &#64;dbarobin · 原创 · 2026-12-16 00:11:53 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132992070092828997) · [长文正文](https://x.com/i/article/2132991907118841856) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-16 00:11:57 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132992089919279597) · [长文正文](https://x.com/i/article/2132991992187768832) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/7MvjjJRL5GyLMJorYhEvyjXxbXcRzEXtpn9QL7gspump) · [GMGN](https://gmgn.ai/sol/token/7MvjjJRL5GyLMJorYhEvyjXxbXcRzEXtpn9QL7gspump) · [DEX 交易对](https://dexscreener.com/solana/9nf7b8vgf3fxctqaugalapdri5xu8puhhffkkan1ydyh) · [DEX 交易对](https://dexscreener.com/solana/6hthf4uot5vzygcudzsgwy2vdauniwer5ms9kxkcgkbo) · [项目资料](https://theviews.fun) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/7MvjjJRL5GyLMJorYhEvyjXxbXcRzEXtpn9QL7gspump)

<a id="coin-50"></a>

### 50. LAST

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump`

流通市值 [$201.02K](https://www.geckoterminal.com/solana/tokens/5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump)（GeckoTerminal） · 创建 [1.7 天](https://gmgn.ai/sol/token/5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump)（2026-12-14 19:41 UTC，GMGN） · DEX 最大可见池 SOL $30.21K · [GMGN 报价资产 SOL，流动性 $29.34K](https://gmgn.ai/sol/token/5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump)<br>15 天内、低于 100 万美元 · 创建约 41.8 小时 · 近 1 小时成交 $19.68K · 买入额减卖出额 −$1.89K · 持有人 1465 · 前十地址占比 17.78%<br>首帖后价格 · 12-15 23:50 至 12-16 13:15 UTC · 期末 -47.7% · 区间最高 +5.9% · 最低 -57.9%

每天投票淘汰一个国家，官网明列此 CA，投票并不要求买币。查币帖称有早期狙击钱包，比例待核。

2026-12-15 23:49:51 至 2026-12-15 23:49:55 UTC · &#64;dbarobin 历史比较 1、原创 2

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:49:51 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132986524589502891) · [长文正文](https://x.com/i/article/2132986356364439552) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:49:55 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132986542734086312) · [长文正文](https://x.com/i/article/2132986423305531392) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump) · [GMGN](https://gmgn.ai/sol/token/5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump) · [项目资料](https://lastcountry.pages.dev/api/lcs/state) · [DEX 交易对](https://dexscreener.com/solana/4kqqxxewxqvjecxrz9ma56pnjymeawsvixzh6jv3duvv) · [DEX 交易对](https://dexscreener.com/solana/hxdy2zvyazyzvsztgchjuxjifn7sajjts1xg3cparru5) · [项目资料](https://lastcountry.pages.dev) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/5o84YapLYeiFujURZe6ACbhp4KtiCSNUPNdK1sNKpump)

<a id="coin-51"></a>

### 51. HACKED

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `FK7bc3fR8UL8uogN2u8J9yEpEbQJKR7yKsp3G8rvpump`

流通市值 [$124.54K](https://www.geckoterminal.com/solana/tokens/FK7bc3fR8UL8uogN2u8J9yEpEbQJKR7yKsp3G8rvpump)（GeckoTerminal） · 创建 [21.0 天](https://gmgn.ai/sol/token/FK7bc3fR8UL8uogN2u8J9yEpEbQJKR7yKsp3G8rvpump)（2026-11-25 13:12 UTC，GMGN） · DEX 最大可见池 SOL $26.02K · [GMGN 报价资产 SOL，流动性 $25.18K](https://gmgn.ai/sol/token/FK7bc3fR8UL8uogN2u8J9yEpEbQJKR7yKsp3G8rvpump)<br>首帖后价格 · 12-15 23:50 至 12-16 13:15 UTC · 期末 -24.6% · 区间最高 +8.8% · 最低 -25.9%

把 Redsys 和 Allstate 的网络安全消息套入同一个梗，新闻主体与币无已证实关联。

2026-12-15 23:47:35 UTC · &#64;badattrading_ 引用 1

- &#64;badattrading_ · 引用 · 2026-12-15 23:47:35 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132985955921354850) · [被引用帖](https://x.com/i/status/2132982788400046376)

[Solscan](https://solscan.io/token/FK7bc3fR8UL8uogN2u8J9yEpEbQJKR7yKsp3G8rvpump) · [GMGN](https://gmgn.ai/sol/token/FK7bc3fR8UL8uogN2u8J9yEpEbQJKR7yKsp3G8rvpump) · [DEX 交易对](https://dexscreener.com/solana/bznokmzvg8n6ra3ja22zbhytau6sjavc6tbvqkhq4gs8) · [DEX 交易对](https://dexscreener.com/solana/awgts8uslmvducxiguthfv6mau8nspksctpzwbphjdfn) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/FK7bc3fR8UL8uogN2u8J9yEpEbQJKR7yKsp3G8rvpump)

<a id="coin-52"></a>

### 52. PARTY／Afterparty

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `5T9YnDW64hib7tHBagDSZzW1EALswEX2qpG2d9GHpump`

流通市值 [$23.89K](https://gmgn.ai/sol/token/5T9YnDW64hib7tHBagDSZzW1EALswEX2qpG2d9GHpump)（GMGN） · 创建 [0.7 天](https://gmgn.ai/sol/token/5T9YnDW64hib7tHBagDSZzW1EALswEX2qpG2d9GHpump)（2026-12-15 20:50 UTC，GMGN） · DEX 最大可见池 SOL $9.50K · [GMGN 报价资产 SOL，流动性 $8.47K](https://gmgn.ai/sol/token/5T9YnDW64hib7tHBagDSZzW1EALswEX2qpG2d9GHpump)<br>15 天内、低于 100 万美元 · 创建约 16.6 小时 · 近 1 小时成交 $1.46K · 买入额减卖出额 −$145.39 · 持有人 475 · 前十地址占比 25.68%<br>首帖后价格 · 12-15 23:35 至 12-16 13:15 UTC · 期末 -79.5% · 区间最高 +65.6% · 最低 -91.1%

AI 多人游戏体验，需检验自然用户的次日留存。

2026-12-15 23:32:01 至 2026-12-15 23:32:10 UTC · &#64;dbarobin 原创 2

- &#64;dbarobin · 原创 · 2026-12-15 23:32:01 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132982037535731816) · [长文正文](https://x.com/i/article/2132981598765379586) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:32:10 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132982074479083592) · [长文正文](https://x.com/i/article/2132981671947653120) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/5T9YnDW64hib7tHBagDSZzW1EALswEX2qpG2d9GHpump) · [GMGN](https://gmgn.ai/sol/token/5T9YnDW64hib7tHBagDSZzW1EALswEX2qpG2d9GHpump) · [DEX 交易对](https://dexscreener.com/solana/fmzamdcvjzbtpukfao2q9jf7fhldhwuwhpczsvvnsy2i) · [DEX 交易对](https://dexscreener.com/solana/9ftrzdqs9djgerkgp8ybuqsuvyhwaeelgysbpuc3acyg) · [项目资料](https://afterparty.world) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/5T9YnDW64hib7tHBagDSZzW1EALswEX2qpG2d9GHpump)

<a id="coin-53"></a>

### 53. WIFMAS

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump`

流通市值 [$218.82K](https://gmgn.ai/sol/token/8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump)（GMGN） · 创建 [0.6 天](https://gmgn.ai/sol/token/8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump)（2026-12-15 22:11 UTC，GMGN） · DEX 最大可见池 SOL $28.87K · [GMGN 报价资产 SOL，流动性 $28.00K](https://gmgn.ai/sol/token/8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump)<br>15 天内、低于 100 万美元 · 创建约 15.3 小时 · 近 1 小时成交 $29.85K · 买入额减卖出额 +$2.97K · 持有人 796 · 前十地址占比 21.21%<br>首帖后价格 · 12-15 23:10 至 12-16 13:15 UTC · 期末 +21.9% · 区间最高 +302.7% · 最低 -21.6%

圣诞季节性梗，帖子称接近一半筹码捆绑，尚待验证。

2026-12-15 23:08:32 UTC · &#64;badattrading_ 原创 1

- &#64;badattrading_ · 原创 · 2026-12-15 23:08:32 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132976128562282850) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump) · [GMGN](https://gmgn.ai/sol/token/8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump) · [DEX 交易对](https://dexscreener.com/solana/3jbduph8wq8un8d7aqdqi8xpnwnzze8eu4qzuj66qtrg) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/8FL7YmzAjy25AbsF4Nw9S3dqpBF8F8hVmVC5H15cpump)

<a id="coin-54"></a>

### 54. VADER

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `GBZLDDZdLuHyaUoZkKfHgmtZ48WLbCMd2zPYQei8pump`

流通市值 [$1.38K](https://gmgn.ai/sol/token/GBZLDDZdLuHyaUoZkKfHgmtZ48WLbCMd2zPYQei8pump)（GMGN） · 创建 [0.7 天](https://gmgn.ai/sol/token/GBZLDDZdLuHyaUoZkKfHgmtZ48WLbCMd2zPYQei8pump)（2026-12-15 21:20 UTC，GMGN） · DEX 最大可见池 SOL $1.76K · [GMGN 报价资产 SOL，流动性 $764.18](https://gmgn.ai/sol/token/GBZLDDZdLuHyaUoZkKfHgmtZ48WLbCMd2zPYQei8pump) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 16.1 小时 · 近 1 小时成交 $37.88 · 买入额减卖出额 −$37.88 · 持有人 51 · 前十地址占比 0.25%<br>首帖后价格 · 12-15 23:10 至 12-16 13:15 UTC · 期末 -98.9% · 区间最高 +281.3% · 最低 -98.9%

小币钱包排查，警惕早期地址卖压。 发帖者明确警告疑似捆绑并劝避，指控未经独立证实。

2026-12-15 23:06:56 UTC · &#64;badattrading_ 原创 1

- &#64;badattrading_ · 原创 · 2026-12-15 23:06:56 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132975727058604221) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/GBZLDDZdLuHyaUoZkKfHgmtZ48WLbCMd2zPYQei8pump) · [GMGN](https://gmgn.ai/sol/token/GBZLDDZdLuHyaUoZkKfHgmtZ48WLbCMd2zPYQei8pump) · [DEX 交易对](https://dexscreener.com/solana/gteman8bnzagjoydswqp6fytgecj7zdyrq2hagbluyq4) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/GBZLDDZdLuHyaUoZkKfHgmtZ48WLbCMd2zPYQei8pump)

<a id="coin-55"></a>

### 55. BAGWORK

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `GSRafbd98Pjtd8eJuQo5i4ntt5RSJjg8X5Duizeapump`

流通市值 [$1.29K](https://gmgn.ai/sol/token/GSRafbd98Pjtd8eJuQo5i4ntt5RSJjg8X5Duizeapump)（GMGN） · 创建 [0.6 天](https://gmgn.ai/sol/token/GSRafbd98Pjtd8eJuQo5i4ntt5RSJjg8X5Duizeapump)（2026-12-15 22:51 UTC，GMGN） · DEX 最大可见池 SOL $1.38K · [GMGN 报价资产 SOL，流动性 $426.97](https://gmgn.ai/sol/token/GSRafbd98Pjtd8eJuQo5i4ntt5RSJjg8X5Duizeapump) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 14.6 小时 · 近 1 小时成交 $1.90 · 买入额减卖出额 −$1.90 · 持有人 154 · 前十地址占比 6.93%<br>首帖后价格 · 12-15 23:05 至 12-16 13:15 UTC · 期末 -93.7% · 区间最高 +208.3% · 最低 -93.7%

社区文化和持有梗，警惕过去行情被用来暗示重演。

2026-12-15 23:00:13 UTC · &#64;_notyeti 原创 1

- &#64;_notyeti · 原创 · 2026-12-15 23:00:13 · 早报已收 · 正文 · [X 原帖](https://x.com/_notyeti/status/2132974036204327013) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/GSRafbd98Pjtd8eJuQo5i4ntt5RSJjg8X5Duizeapump) · [GMGN](https://gmgn.ai/sol/token/GSRafbd98Pjtd8eJuQo5i4ntt5RSJjg8X5Duizeapump) · [DEX 交易对](https://dexscreener.com/solana/fu3hwdqy6qqr1bxg3afjuy6guzzb69ym1fvppcg271wn) · [DEX 交易对](https://dexscreener.com/solana/7ghpaxjamx5zrghgoqzeecqjncdhzcrqn4tnjxgneryd) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/GSRafbd98Pjtd8eJuQo5i4ntt5RSJjg8X5Duizeapump)

<a id="coin-56"></a>

### 56. DOOM／The Doom Stare

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 11 条上下文或截图线索

**CA** `nLN1ajRRJbxK2bViJENkaVeAuLigPEWycc1fXHLpump`

流通市值 [$17.88K](https://gmgn.ai/sol/token/nLN1ajRRJbxK2bViJENkaVeAuLigPEWycc1fXHLpump)（GMGN） · 创建 [4.7 天](https://gmgn.ai/sol/token/nLN1ajRRJbxK2bViJENkaVeAuLigPEWycc1fXHLpump)（2026-12-11 20:59 UTC，GMGN） · DEX 最大可见池 SOL $7.71K · [GMGN 报价资产 SOL，流动性 $6.78K](https://gmgn.ai/sol/token/nLN1ajRRJbxK2bViJENkaVeAuLigPEWycc1fXHLpump)<br>15 天内、低于 100 万美元 · 创建约 112.5 小时 · 近 1 小时成交 $1.46K · 买入额减卖出额 −$310.11 · 持有人 207 · 前十地址占比 32.72%<br>首帖后价格 · 12-15 17:00 至 12-16 13:15 UTC · 期末 +0.5% · 区间最高 +63.6% · 最低 -38.8%

社区接管与凝视表情梗，多条回复可能是同一个圈子自传播。

2026-12-15 16:56:27 至 2026-12-15 22:47:22 UTC · &#64;degentymo 引用 1、对话上下文 11、回复 1

- &#64;degentymo · 引用 · 2026-12-15 16:56:27 · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/degentymo/status/2132882491534934513) · [被引用帖](https://x.com/i/status/2132858448048193888)
- &#64;degentymo · 回复 · 2026-12-15 17:28:56 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2132890663775609199) · [父帖](https://x.com/i/status/2132883392182325606)
- &#64;degentymo · 回复 · 2026-12-15 18:11:48 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2132901454230778032) · [父帖](https://x.com/i/status/2132901139225965009) · [父帖所引](https://x.com/i/status/2131326121828405714)
- &#64;degentymo · 回复 · 2026-12-15 19:48:27 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2132925774579532194) · [父帖](https://x.com/i/status/2132925323549499894) · [父帖所引](https://x.com/i/status/2132122981690179980)
- &#64;degentymo · 回复 · 2026-12-15 20:55:42 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2132942700303540410) · [父帖](https://x.com/i/status/2132942470501585075) · [父帖所引](https://x.com/i/status/2132667559556399501)
- &#64;degentymo · 回复 · 2026-12-15 22:47:22 · 早报已收 · 正文 · [X 原帖](https://x.com/degentymo/status/2132970802156868090) · [父帖](https://x.com/i/status/2132969187379126763) · [上一级对话](https://x.com/i/status/2132614795274977485)
- &#64;degentymo · 回复 · 2026-12-15 22:50:07 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2132971492346593548) · [父帖](https://x.com/i/status/2132966595790245943) · [上一级对话](https://x.com/i/status/2132776144126816565)
- &#64;degentymo · 回复 · 2026-12-15 23:52:12 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2132987116095180907) · [父帖](https://x.com/i/status/2132986943285993477) · [上一级对话](https://x.com/i/status/2132982223725096992)
- &#64;degentymo · 回复 · 2026-12-16 00:12:12 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2132992151726276941) · [父帖](https://x.com/i/status/2132991666185461812) · [上一级对话](https://x.com/i/status/2132986239540133964)
- &#64;degentymo · 回复 · 2026-12-16 09:42:58 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2133135788246241536) · [父帖](https://x.com/i/status/2133135592766456124) · [上一级对话](https://x.com/i/status/2133019880547082364)
- &#64;degentymo · 回复 · 2026-12-16 10:18:52 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2133144824085701059) · [父帖](https://x.com/i/status/2133144577943179461) · [上一级对话](https://x.com/i/status/2132966153425211831)
- &#64;degentymo · 回复 · 2026-12-16 11:22:29 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2133160831517094129) · [父帖](https://x.com/i/status/2133160609550090369) · [父帖所引](https://x.com/i/status/2129335680203366483)
- &#64;degentymo · 回复 · 2026-12-16 11:29:48 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/degentymo/status/2133162672636182602) · [父帖](https://x.com/i/status/2133162477286281600) · [上一级对话](https://x.com/i/status/2133155181122740672)

[Solscan](https://solscan.io/token/nLN1ajRRJbxK2bViJENkaVeAuLigPEWycc1fXHLpump) · [GMGN](https://gmgn.ai/sol/token/nLN1ajRRJbxK2bViJENkaVeAuLigPEWycc1fXHLpump) · [DEX 交易对](https://dexscreener.com/solana/bqfgdbqapaelk9sbcyjw7kstcpi9npgzlrdte1vej9ft) · [项目资料](https://doomstare.meme/) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/nLN1ajRRJbxK2bViJENkaVeAuLigPEWycc1fXHLpump)

<a id="coin-57"></a>

### 57. BitBalls

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `9yABYQpocMmrJq3HNvLUKeN3MdHsxeaj1XUY5x6Ppump`

流通市值 [$1.45K](https://gmgn.ai/sol/token/9yABYQpocMmrJq3HNvLUKeN3MdHsxeaj1XUY5x6Ppump)（GMGN） · 创建 [0.6 天](https://gmgn.ai/sol/token/9yABYQpocMmrJq3HNvLUKeN3MdHsxeaj1XUY5x6Ppump)（2026-12-15 22:14 UTC，GMGN） · DEX 最大可见池 SOL $1.62K · [GMGN 报价资产 SOL，流动性 $658.13](https://gmgn.ai/sol/token/9yABYQpocMmrJq3HNvLUKeN3MdHsxeaj1XUY5x6Ppump) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 15.2 小时 · 近 1 小时成交 $0.22 · 买入额减卖出额 −$0.22 · 持有人 60 · 前十地址占比 10.76%<br>首帖后价格 · 12-15 22:45 至 12-16 13:15 UTC · 期末 -99.0% · 区间最高 +1918.8% · 最低 -99.2%

比特币谐音梗，有早期筹码调查。 发帖者明确警告疑似捆绑并劝避，指控未经独立证实。

2026-12-15 22:41:46 UTC · &#64;badattrading_ 原创 1

- &#64;badattrading_ · 原创 · 2026-12-15 22:41:46 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132969394108006725) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/9yABYQpocMmrJq3HNvLUKeN3MdHsxeaj1XUY5x6Ppump) · [GMGN](https://gmgn.ai/sol/token/9yABYQpocMmrJq3HNvLUKeN3MdHsxeaj1XUY5x6Ppump) · [DEX 交易对](https://dexscreener.com/solana/8qkm39v2nwb5rxuahkyyfczfcvxxkcyxk5sxtjdummdv) · [DEX 交易对](https://dexscreener.com/solana/daxtjsq5tnr9dumvcd1xbdkhxxduosxj8e7xmr8jracq) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/9yABYQpocMmrJq3HNvLUKeN3MdHsxeaj1XUY5x6Ppump)

<a id="coin-58"></a>

### 58. MM／Marcat Maker

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `5VEM89VrzM4w9hsv6ZNszbp99tZCDx7JzxQ5StQMpump`

流通市值 [$1.06K](https://gmgn.ai/sol/token/5VEM89VrzM4w9hsv6ZNszbp99tZCDx7JzxQ5StQMpump)（GMGN） · 创建 [0.7 天](https://gmgn.ai/sol/token/5VEM89VrzM4w9hsv6ZNszbp99tZCDx7JzxQ5StQMpump)（2026-12-15 21:19 UTC，GMGN） · DEX 最大可见池 SOL $1.13K · [GMGN 报价资产 SOL，流动性 $162.59](https://gmgn.ai/sol/token/5VEM89VrzM4w9hsv6ZNszbp99tZCDx7JzxQ5StQMpump) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 16.1 小时 · 近 1 小时成交 待核实 · 买入额减卖出额 +待核实 · 持有人 28 · 前十地址占比 1.02%<br>首帖后价格 · 12-15 22:45 至 12-16 13:15 UTC · 期末 -99.2% · 区间最高 +28.9% · 最低 -99.2%

做市商谐音猫，分布检查提示早期钱包风险。 发帖者明确警告疑似捆绑并劝避，指控未经独立证实。

2026-12-15 22:40:43 UTC · &#64;badattrading_ 原创 1

- &#64;badattrading_ · 原创 · 2026-12-15 22:40:43 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132969129397350465) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/5VEM89VrzM4w9hsv6ZNszbp99tZCDx7JzxQ5StQMpump) · [GMGN](https://gmgn.ai/sol/token/5VEM89VrzM4w9hsv6ZNszbp99tZCDx7JzxQ5StQMpump) · [DEX 交易对](https://dexscreener.com/solana/cvu5x4nmxnlrfyapntxyb58qd98u3ayjfx7nuy6cqzbt) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/5VEM89VrzM4w9hsv6ZNszbp99tZCDx7JzxQ5StQMpump)

<a id="coin-59"></a>

### 59. Anthropig

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `EosYjDWQHJzA2C51gxPCasWikezu1MEcZBiPexfYpump`

流通市值 [$1.10K](https://gmgn.ai/sol/token/EosYjDWQHJzA2C51gxPCasWikezu1MEcZBiPexfYpump)（GMGN） · 创建 [0.7 天](https://gmgn.ai/sol/token/EosYjDWQHJzA2C51gxPCasWikezu1MEcZBiPexfYpump)（2026-12-15 21:38 UTC，GMGN） · DEX 最大可见池 SOL $1.20K · [GMGN 报价资产 SOL，流动性 $222.50](https://gmgn.ai/sol/token/EosYjDWQHJzA2C51gxPCasWikezu1MEcZBiPexfYpump) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 15.8 小时 · 近 1 小时成交 待核实 · 买入额减卖出额 +待核实 · 持有人 52 · 前十地址占比 0.59%<br>首帖后价格 · 12-15 22:40 至 12-16 13:15 UTC · 期末 -99.7% · 区间最高 +95.2% · 最低 -99.8%

AI 企业名称的猪梗，筹码预警不代表公司参与。 发帖者明确警告疑似捆绑并劝避，指控未经独立证实。

2026-12-15 22:36:26 UTC · &#64;badattrading_ 原创 1

- &#64;badattrading_ · 原创 · 2026-12-15 22:36:26 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132968048349024437) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/EosYjDWQHJzA2C51gxPCasWikezu1MEcZBiPexfYpump) · [GMGN](https://gmgn.ai/sol/token/EosYjDWQHJzA2C51gxPCasWikezu1MEcZBiPexfYpump) · [DEX 交易对](https://dexscreener.com/solana/2s651aabtywolv4ugdnhayjjgnxnwb42wn8uzryvtuz7) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/EosYjDWQHJzA2C51gxPCasWikezu1MEcZBiPexfYpump)

<a id="coin-60"></a>

### 60. KOJI

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump`

流通市值 [$15.08K](https://gmgn.ai/sol/token/24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump)（GMGN） · 创建 [5.2 天](https://gmgn.ai/sol/token/24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump)（2026-12-11 09:38 UTC，GMGN） · DEX 最大可见池 SOL $7.70K · [GMGN 报价资产 SOL，流动性 $6.74K](https://gmgn.ai/sol/token/24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump)<br>15 天内、低于 100 万美元 · 创建约 123.8 小时 · 近 1 小时成交 $3.14K · 买入额减卖出额 −$659.60 · 持有人 472 · 前十地址占比 23.4%<br>首帖后价格 · 12-15 22:10 至 12-16 13:15 UTC · 期末 -40.9% · 区间最高 +11.3% · 最低 -43.0%

在相关项目帖下互动，不能把回复等同持仓。

2026-12-15 22:07:00 UTC · &#64;badattrading_ 回复 1

- &#64;badattrading_ · 回复 · 2026-12-15 22:07:00 · 早报已收 · 父帖 · [X 原帖](https://x.com/badattrading_/status/2132960644135555295) · [父帖](https://x.com/i/status/2132955862042042377) · [父帖所引](https://x.com/i/status/2132950382779548153)

[Solscan](https://solscan.io/token/24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump) · [GMGN](https://gmgn.ai/sol/token/24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump) · [DEX 交易对](https://dexscreener.com/solana/7mhs2vr9pib1jhawhuzuesntrvxmkwvrwyed9yvppd1k) · [DEX 交易对](https://dexscreener.com/solana/fkv58znr5ucytpjobewhnubihmnfn5xkvgkxwz9mdyrp) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump)

<a id="coin-61"></a>

### 61. HAMX

Solana · 1 个账号本人参与 / 3 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `Qs37PWxDELar6hguZk5yo7Tp1rmaPUrxbZ9b2U6pump`

流通市值 [$45.00K](https://www.geckoterminal.com/solana/tokens/Qs37PWxDELar6hguZk5yo7Tp1rmaPUrxbZ9b2U6pump)（GeckoTerminal） · 创建 [1.6 天](https://gmgn.ai/sol/token/Qs37PWxDELar6hguZk5yo7Tp1rmaPUrxbZ9b2U6pump)（2026-12-14 21:53 UTC，GMGN） · DEX 最大可见池 SOL $16.54K · [GMGN 报价资产 SOL，流动性 $15.46K](https://gmgn.ai/sol/token/Qs37PWxDELar6hguZk5yo7Tp1rmaPUrxbZ9b2U6pump)<br>15 天内、低于 100 万美元 · 创建约 39.6 小时 · 近 1 小时成交 $11.32K · 买入额减卖出额 −$359.75 · 持有人 1703 · 前十地址占比 20.28%<br>首帖后价格 · 12-15 18:25 至 12-16 13:15 UTC · 期末 -65.7% · 区间最高 +22.8% · 最低 -71.1%

动物高空气球直播叠加 Cupsey 交易事故，包含反对动物实验及质疑作假，风险高。

2026-12-15 18:20:55 至 2026-12-15 21:44:16 UTC · &#64;dbarobin 历史比较 1 ／ &#64;badattrading_ 回复 3

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)
- &#64;badattrading_ · 回复 · 2026-12-15 18:20:55 · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/badattrading_/status/2132903746481049974) · [父帖](https://x.com/i/status/2132903621625045031) · [上一级对话](https://x.com/i/status/2132668069080400027)
- &#64;badattrading_ · 回复 · 2026-12-15 21:42:22 · 早报已收 · 父帖 · [X 原帖](https://x.com/badattrading_/status/2132954442324721902) · [父帖](https://x.com/i/status/2132883659854090664)
- &#64;badattrading_ · 回复 · 2026-12-15 21:44:16 · 早报已收 · 上一级对话 · [X 原帖](https://x.com/badattrading_/status/2132954920458277072) · [父帖](https://x.com/i/status/2132954442324721902) · [上一级对话](https://x.com/i/status/2132883659854090664)

[Solscan](https://solscan.io/token/Qs37PWxDELar6hguZk5yo7Tp1rmaPUrxbZ9b2U6pump) · [GMGN](https://gmgn.ai/sol/token/Qs37PWxDELar6hguZk5yo7Tp1rmaPUrxbZ9b2U6pump) · [DEX 交易对](https://dexscreener.com/solana/h9kmtgwj8h9dj4sxwfvhybhmwc9szmunrvurglukaphs) · [DEX 交易对](https://dexscreener.com/solana/xehttppwhr9nhgnua5odvnj1ejf4e26h7ctptfzxgah) · [补充原帖](https://x.com/HamXspace/status/2132988126897357164) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/Qs37PWxDELar6hguZk5yo7Tp1rmaPUrxbZ9b2U6pump)

<a id="coin-62"></a>

### 62. Looksmaxing

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `2d4fEzEMtyiTHvGt54aMEAgeUJ7pkt2Bq1wVtmm7pump`

流通市值 [$1.18K](https://gmgn.ai/sol/token/2d4fEzEMtyiTHvGt54aMEAgeUJ7pkt2Bq1wVtmm7pump)（GMGN） · 创建 [0.9 天](https://gmgn.ai/sol/token/2d4fEzEMtyiTHvGt54aMEAgeUJ7pkt2Bq1wVtmm7pump)（2026-12-15 16:54 UTC，GMGN） · DEX 最大可见池 SOL $1.36K · [GMGN 报价资产 SOL，流动性 $398.02](https://gmgn.ai/sol/token/2d4fEzEMtyiTHvGt54aMEAgeUJ7pkt2Bq1wVtmm7pump) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 20.6 小时 · 近 1 小时成交 $0.48 · 买入额减卖出额 −$0.48 · 持有人 110 · 前十地址占比 1.42%<br>首帖后价格 · 12-15 21:45 至 12-16 13:15 UTC · 期末 -98.7% · 区间最高 +42.7% · 最低 -98.7%

发帖者指称筹码高度捆绑，比例未独立验证。

2026-12-15 21:40:53 UTC · &#64;badattrading_ 原创 1

- &#64;badattrading_ · 原创 · 2026-12-15 21:40:53 · 早报已收 · 正文 · [X 原帖](https://x.com/badattrading_/status/2132954071430746369) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/2d4fEzEMtyiTHvGt54aMEAgeUJ7pkt2Bq1wVtmm7pump) · [GMGN](https://gmgn.ai/sol/token/2d4fEzEMtyiTHvGt54aMEAgeUJ7pkt2Bq1wVtmm7pump) · [DEX 交易对](https://dexscreener.com/solana/cwfy5yoi4yvxgxjrcuhbhrbwxjvrbxpi7xuh4ak8gqkm) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/2d4fEzEMtyiTHvGt54aMEAgeUJ7pkt2Bq1wVtmm7pump)

<a id="coin-63"></a>

### 63. PUNCH（纪念版）

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump`

流通市值 [$209.59K](https://gmgn.ai/sol/token/DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump)（GMGN） · 创建 [5.2 天](https://gmgn.ai/sol/token/DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump)（2026-12-11 09:29 UTC，GMGN） · DEX 最大可见池 SOL $35.15K · [GMGN 报价资产 SOL，流动性 $34.31K](https://gmgn.ai/sol/token/DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump)<br>15 天内、低于 100 万美元 · 创建约 124.0 小时 · 近 1 小时成交 $12.81K · 买入额减卖出额 −$2.13K · 持有人 1369 · 前十地址占比 22.77%<br>首帖后价格 · 12-15 20:10 至 12-16 13:15 UTC · 期末 -46.8% · 区间最高 +21.4% · 最低 -55.1%

日本动物园猴子纪念叙事，作者提示止盈。年度图中同名资产单列，避免混用市值。

2026-12-15 20:08:22 UTC · &#64;treyerl 回复 1

- &#64;treyerl · 回复 · 2026-12-15 20:08:22 · 早报已收 · 正文 · [X 原帖](https://x.com/treyerl/status/2132930788903862600) · [父帖](https://x.com/i/status/2132628155911537043)

[Solscan](https://solscan.io/token/DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump) · [GMGN](https://gmgn.ai/sol/token/DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump) · [DEX 交易对](https://dexscreener.com/solana/fnmrwjwa9n4j4gjdxhvt2dhus6xc4acpfubrwbmshmvt) · [DEX 交易对](https://dexscreener.com/solana/59qcpcrapxpghg6fsxth6furru18ynavannf2mngw4d2) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/DYxN4rtm6pdVpW523M2Pn9Ero3Rm6Wu3ciN49BcRpump)

<a id="coin-64"></a>

### 64. Decepticon

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `C6m1AzxBCeaAiM2gsygiRH9rtAGbz3D3CMVNqiWJpump`

流通市值 [$6.51K](https://gmgn.ai/sol/token/C6m1AzxBCeaAiM2gsygiRH9rtAGbz3D3CMVNqiWJpump)（GMGN） · 创建 [244.4 天](https://gmgn.ai/sol/token/C6m1AzxBCeaAiM2gsygiRH9rtAGbz3D3CMVNqiWJpump)（2026-04-16 05:01 UTC，GMGN） · DEX 最大可见池 SOL $5.12K · [GMGN 报价资产 SOL，流动性 $5.27K](https://gmgn.ai/sol/token/C6m1AzxBCeaAiM2gsygiRH9rtAGbz3D3CMVNqiWJpump)<br>首帖后价格 · 12-15 19:35 至 12-16 13:15 UTC · 期末 -80.1% · 区间最高 +46.6% · 最低 -81.7%

AI 安全工具的热度叙事，代码关注量不证明币有收入分成。

2026-12-15 19:30:39 UTC · &#64;uncleibbra 引用 1

- &#64;uncleibbra · 引用 · 2026-12-15 19:30:39 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132921296602177952) · [被引用帖](https://x.com/i/status/2132570069095899578) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/C6m1AzxBCeaAiM2gsygiRH9rtAGbz3D3CMVNqiWJpump) · [GMGN](https://gmgn.ai/sol/token/C6m1AzxBCeaAiM2gsygiRH9rtAGbz3D3CMVNqiWJpump) · [DEX 交易对](https://dexscreener.com/solana/dazpwrorxcfdfyq5toynjgztpyyzwmjvhojfwivnaqxv) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/C6m1AzxBCeaAiM2gsygiRH9rtAGbz3D3CMVNqiWJpump)

<a id="coin-65"></a>

### 65. BUDDY

Robinhood Chain · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `0xa759C397b6C8470024E08ba6680Ce3bc68291e18`

流通市值 [$37.47K](https://gmgn.ai/robinhood/token/0xa759c397b6c8470024e08ba6680ce3bc68291e18)（GMGN） · 创建 [3.6 天](https://gmgn.ai/robinhood/token/0xa759c397b6c8470024e08ba6680ce3bc68291e18)（2026-12-12 23:17 UTC，GMGN） · DEX 最大可见池 ANT $36.09K · [GMGN 报价资产 ANT，流动性 $13.66K](https://gmgn.ai/robinhood/token/0xa759c397b6c8470024e08ba6680ce3bc68291e18) · 两处深度口径或池子不同，退出能力待核<br>15 天内、低于 100 万美元 · 创建约 86.2 小时 · 近 1 小时成交 待核实 · 买入额减卖出额 +待核实 · 持有人 93 · 前十地址占比 16.99%<br>首帖后价格 · 12-15 18:45 至 12-16 13:15 UTC · 期末 -28.4% · 区间最高 +0.0% · 最低 -28.4%

Claude Code 伙伴概念，注意产品关联和实际用户。

2026-12-15 18:43:30 至 2026-12-15 18:43:58 UTC · &#64;treyerl 原创 1、回复 1

- &#64;treyerl · 原创 · 2026-12-15 18:43:30 · 早报已收 · 正文 · [X 原帖](https://x.com/treyerl/status/2132909428957671671) · 抓取正文含完整 CA
- &#64;treyerl · 回复 · 2026-12-15 18:43:58 · 早报已收 · 正文 · [X 原帖](https://x.com/treyerl/status/2132909546272325671) · [父帖](https://x.com/i/status/2132909428957671671) · 抓取正文含完整 CA

[Blockscout](https://robinhoodchain.blockscout.com/token/0xa759c397b6c8470024e08ba6680ce3bc68291e18) · [GMGN](https://gmgn.ai/robinhood/token/0xa759c397b6c8470024e08ba6680ce3bc68291e18) · [DEX 交易对](https://dexscreener.com/robinhood/0x9865cabae17d1d65b2012d6eddd211892441c2fbc4687451fb6b9814a1ca4947)

<a id="coin-66"></a>

### 66. JokeBear

Solana · 1 个账号本人参与 / 4 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条转发线索 · 4 条上下文或截图线索

**CA** `93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump`

流通市值 [$46.00K](https://gmgn.ai/sol/token/93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump)（GMGN） · 创建 [5.4 天](https://gmgn.ai/sol/token/93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump)（2026-12-11 03:03 UTC，GMGN） · DEX 最大可见池 SOL $12.90K · [GMGN 报价资产 SOL，流动性 $11.96K](https://gmgn.ai/sol/token/93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump)<br>15 天内、低于 100 万美元 · 创建约 130.4 小时 · 近 1 小时成交 $3.30K · 买入额减卖出额 −$21.83 · 持有人 182 · 前十地址占比 30.94%<br>首帖后价格 · 12-15 17:15 至 12-16 13:15 UTC · 期末 +250.0% · 区间最高 +339.5% · 最低 -24.2%

Nagano 小熊表情包与同人传播，文化热度和授权需分开看。

2026-12-15 17:14:07 至 2026-12-15 18:17:45 UTC · &#64;uncleibbra 生态背景 2、引用 3、回复 1、对话上下文 2、转发线索 2

- &#64;uncleibbra · 转发线索 · 2026-12-15 14:46:36（被转发原帖时间） · 早报已收 · 生态背景 · [X 原帖](https://x.com/jokebearandme/status/2132849812488032310)
- &#64;uncleibbra · 转发线索 · 2026-12-15 16:07:53（被转发原帖时间） · 早报已收 · 生态背景 · [X 原帖](https://x.com/JokeBearOnSol/status/2132870268775243807)
- &#64;uncleibbra · 引用 · 2026-12-15 17:14:07 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132886937145164121) · [被引用帖](https://x.com/i/status/2132330194501611542)
- &#64;uncleibbra · 引用 · 2026-12-15 17:18:12 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132887964846059539) · [被引用帖](https://x.com/i/status/2132562532749709534)
- &#64;uncleibbra · 引用 · 2026-12-15 18:16:58 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132902753164775622) · [被引用帖](https://x.com/i/status/2132330194501611542)
- &#64;uncleibbra · 回复 · 2026-12-15 18:17:45 · 早报已收 · 正文 · [X 原帖](https://x.com/uncleibbra/status/2132902952377737314) · [父帖](https://x.com/i/status/2132902753164775622) · [父帖所引](https://x.com/i/status/2132330194501611542) · 抓取正文含完整 CA
- &#64;uncleibbra · 转发线索 · 2026-12-15 22:41:00（被转发原帖时间） · 补检 · 对话上下文 · [X 原帖](https://x.com/JokeBearOnSol/status/2132969198431125869)
- &#64;uncleibbra · 转发线索 · 2026-12-16 00:26:00（被转发原帖时间） · 补检 · 对话上下文 · [X 原帖](https://x.com/JokeBearOnSol/status/2132995622584111583)
- &#64;uncleibbra · 转发线索 · 2026-12-16 03:31:29（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/caradusxcrypto/status/2133042302121873564)
- &#64;uncleibbra · 转发线索 · 2026-12-16 10:09:36（被转发原帖时间） · 早报后发布 · 正文 · [X 原帖](https://x.com/caradusxcrypto/status/2133142492057125093)

[Solscan](https://solscan.io/token/93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump) · [GMGN](https://gmgn.ai/sol/token/93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump) · [DEX 交易对](https://dexscreener.com/solana/59acxlgzjjktqwqlptj1mfd6mf7qsfckdrno46ufawas) · [DEX 交易对](https://dexscreener.com/solana/8hkff1ec1ebmvfflnnadet3rjgvacafa6phrrbbdfmbw) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/93ST8mtD16FhyurhPtDcw7gzQBxC4cxLukde5U4Qpump)

<a id="coin-67"></a>

### 67. STONK

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `6GmAFSYs4gk3FDao5FzzySQpPZaWsa4rUJHacpMpUNgx`

流通市值 [$38.48M](https://www.geckoterminal.com/solana/tokens/6GmAFSYs4gk3FDao5FzzySQpPZaWsa4rUJHacpMpUNgx)（GeckoTerminal） · 创建 [145.8 天](https://gmgn.ai/sol/token/6GmAFSYs4gk3FDao5FzzySQpPZaWsa4rUJHacpMpUNgx)（2026-07-23 19:06 UTC，GMGN） · DEX 最大可见池 SOL $363.27K · [GMGN 报价资产 GEMS，流动性 $757.00K](https://gmgn.ai/sol/token/6GmAFSYs4gk3FDao5FzzySQpPZaWsa4rUJHacpMpUNgx) · 两处深度口径或池子不同，退出能力待核<br>首帖后价格 · 12-15 15:35 至 12-16 13:15 UTC · 期末 -8.1% · 区间最高 +3.3% · 最低 -10.2%

生态币反弹可能带动平台交易与回购，截图累计数字不能视为当日收入。

2026-12-15 15:30:00 至 2026-12-15 18:15:00 UTC · &#64;fuelkek 原创 2

- &#64;fuelkek · 原创 · 2026-12-15 15:30:00 · 早报已收 · 正文 · [X 原帖](https://x.com/fuelkek/status/2132860734531068382)
- &#64;fuelkek · 原创 · 2026-12-15 18:15:00 · 早报已收 · 正文 · [X 原帖](https://x.com/fuelkek/status/2132902258316648677) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/6GmAFSYs4gk3FDao5FzzySQpPZaWsa4rUJHacpMpUNgx) · [GMGN](https://gmgn.ai/sol/token/6GmAFSYs4gk3FDao5FzzySQpPZaWsa4rUJHacpMpUNgx) · [DEX 交易对](https://dexscreener.com/solana/digumc14glt7egv9tg37qrb4aggpoytummqd1znk3pem) · [DEX 交易对](https://dexscreener.com/solana/j6nhiirmzrds6xrh6uwxhinyekyt5zmfkjhxa4gc4vaj) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/6GmAFSYs4gk3FDao5FzzySQpPZaWsa4rUJHacpMpUNgx) · [DEX 交易对](https://dexscreener.com/solana/7a8xxajbeldo6p9diksyctdw6ce8f4mwr3ahcad8ao49)

<a id="coin-68"></a>

### 68. CLANKER／tokenbot

Base · 1 个账号本人参与 / 3 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `0x1bc0c42215582d5A085795f4baDbaC3ff36d1Bcb`

流通市值 [$8.44M](https://gmgn.ai/base/token/0x1bc0c42215582d5a085795f4badbac3ff36d1bcb)（GMGN） · 创建 [767.7 天](https://gmgn.ai/base/token/0x1bc0c42215582d5a085795f4badbac3ff36d1bcb)（2024-11-08 20:43 UTC，GMGN） · DEX 最大可见池 WETH $931.80K · [GMGN 报价资产 WETH，流动性 $315.62K](https://gmgn.ai/base/token/0x1bc0c42215582d5a085795f4badbac3ff36d1bcb) · 两处深度口径或池子不同，退出能力待核<br>首帖后价格 · 12-15 14:10 至 12-16 13:15 UTC · 期末 +2.4% · 区间最高 +7.4% · 最低 -10.0%

Base 代理发币和生态成交复苏预期，相关代币的成交并不直接等于平台收入。

2026-12-15 14:08:44 至 2026-12-15 17:14:22 UTC · &#64;Shaco_xbt 回复 2、原创 1

- &#64;Shaco_xbt · 回复 · 2026-12-15 14:08:44 · 早报已收 · 正文 · [X 原帖](https://x.com/Shaco_xbt/status/2132840283071230272) · [父帖](https://x.com/i/status/2132802600882094154)
- &#64;Shaco_xbt · 原创 · 2026-12-15 16:30:58 · 早报已收 · 正文 · [X 原帖](https://x.com/Shaco_xbt/status/2132876076498247972)
- &#64;Shaco_xbt · 回复 · 2026-12-15 17:14:22 · 早报已收 · 正文 · [X 原帖](https://x.com/Shaco_xbt/status/2132887001120596157) · [父帖](https://x.com/i/status/2132882637098225796)

[BaseScan](https://basescan.org/token/0x1bc0c42215582d5a085795f4badbac3ff36d1bcb) · [GMGN](https://gmgn.ai/base/token/0x1bc0c42215582d5a085795f4badbac3ff36d1bcb) · [CoinGecko](https://www.coingecko.com/en/coins/tokenbot-2) · [DEX 交易对](https://dexscreener.com/base/0x601d5802d02c5e967cade0d2b60d43bc278d0d7a06693bb73412bb6204dbe41c) · [DEX 交易对](https://dexscreener.com/base/0x55f2960afa9673603a1965a1dbba4a5740229e8b96f5f937257c486331d3d91c) · [DEX 交易对](https://dexscreener.com/base/0xc1a6fbedae68e1472dbb91fe29b51f7a0bd44f97)

<a id="coin-69"></a>

### 69. MOG／Mog Coin

Ethereum · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0xaaeE1A9723aaDB7afA2810263653A34bA2C21C7a`

流通市值 [$20.97M](https://www.coingecko.com/en/coins/mog-coin)（CoinGecko） · 创建 [1245.4 天](https://gmgn.ai/eth/token/0xaaee1a9723aadb7afa2810263653a34ba2c21c7a)（2023-07-20 03:06 UTC，GMGN） · DEX 最大可见池 WETH $2.88M · [GMGN 报价资产 WETH，流动性 $2.87M](https://gmgn.ai/eth/token/0xaaee1a9723aadb7afa2810263653a34ba2c21c7a)<br>首帖后价格 · 12-15 17:05 至 12-16 13:15 UTC · 期末 -4.2% · 区间最高 +1.6% · 最低 -7.3%

周线截图回顾大幅回撤，另一条回复的 mog 也可能是俚语。

2026-12-15 17:00:00 UTC · &#64;Shaco_xbt 对话上下文 1 ／ &#64;fuelkek 原创 1

- &#64;Shaco_xbt · 回复 · 2026-12-15 14:18:20 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/Shaco_xbt/status/2132842700668096776) · [父帖](https://x.com/i/status/2132531261281628368)
- &#64;fuelkek · 原创 · 2026-12-15 17:00:00 · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/fuelkek/status/2132883383948611678)

[Etherscan](https://etherscan.io/token/0xaaee1a9723aadb7afa2810263653a34ba2c21c7a) · [GMGN](https://gmgn.ai/eth/token/0xaaee1a9723aadb7afa2810263653a34ba2c21c7a) · [CoinGecko](https://www.coingecko.com/en/coins/mog-coin) · [DEX 交易对](https://dexscreener.com/ethereum/0xc2eab7d33d3cb97692ecb231a5d0e4a649cb539d) · [DEX 交易对](https://dexscreener.com/ethereum/0x595475980ed45a7c75beaeaad3fd0c3b0075ed30628cc1f5639112b179313eca)

<a id="coin-70"></a>

### 70. EPH

未定 · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

引用代码行的玩笑或暗示，未证明相关开发者发币。

2026-12-15 16:28:18 UTC · &#64;Shaco_xbt 引用 1

- &#64;Shaco_xbt · 引用 · 2026-12-15 16:28:18 · 早报已收 · 正文 · [X 原帖](https://x.com/Shaco_xbt/status/2132875408253345847) · [被引用帖](https://x.com/i/status/2132872115020038389)

<a id="coin-71"></a>

### 71. HWAN

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条转发线索

**CA** `FNxVZo25dGerP4Tw49f4aHg9xac5qw1FER9F7EzK9cTs`

流通市值 [$239.03K](https://gmgn.ai/sol/token/FNxVZo25dGerP4Tw49f4aHg9xac5qw1FER9F7EzK9cTs)（GMGN） · 创建 [37.8 天](https://gmgn.ai/sol/token/FNxVZo25dGerP4Tw49f4aHg9xac5qw1FER9F7EzK9cTs)（2026-11-08 17:46 UTC，GMGN） · DEX 最大可见池 SOL $36.93K · [GMGN 报价资产 SOL，流动性 $36.98K](https://gmgn.ai/sol/token/FNxVZo25dGerP4Tw49f4aHg9xac5qw1FER9F7EzK9cTs)<br>首帖后价格 · 12-15 16:05 至 12-16 13:15 UTC · 期末 -41.1% · 区间最高 +4.2% · 最低 -45.0%

非标准资产预测市场将欧洲央行钞票设计话题做成事件，须查结算规则和交易深度。

2026-12-15 16:03:00 UTC · &#64;LacosteTN26 转发线索 1、回复 1

- &#64;LacosteTN26 · 转发线索 · 2026-12-15 16:01:34（被转发原帖时间） · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/bigwarzeth/status/2132868679453040783)
- &#64;LacosteTN26 · 回复 · 2026-12-15 16:03:00 · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/LacosteTN26/status/2132869039277969423) · [父帖](https://x.com/i/status/2132868679453040783)

[Solscan](https://solscan.io/token/FNxVZo25dGerP4Tw49f4aHg9xac5qw1FER9F7EzK9cTs) · [GMGN](https://gmgn.ai/sol/token/FNxVZo25dGerP4Tw49f4aHg9xac5qw1FER9F7EzK9cTs) · [DEX 交易对](https://dexscreener.com/solana/54gedrrdayfg4zcavcrymcvvzzfmeak3luwhr7q8qwi1) · [DEX 交易对](https://dexscreener.com/solana/3vyoh9ushmkck9wvgnzxudhbbzgvpeagnffzwbvemaqs) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/FNxVZo25dGerP4Tw49f4aHg9xac5qw1FER9F7EzK9cTs)

<a id="coin-72"></a>

### 72. 小4／Four

BNB Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

围绕新底池的评价，语境也可能仅指平台。

2026-12-15 15:51:30 UTC · &#64;A8_Pedro 回复 1

- &#64;A8_Pedro · 回复 · 2026-12-15 15:51:30 · 早报已收 · 正文 · [X 原帖](https://x.com/A8_Pedro/status/2132866146533806332) · [父帖](https://x.com/i/status/2132847981372363121) · [父帖所引](https://x.com/i/status/2132832341529907695)

<a id="coin-73"></a>

### 73. GEN／GenLayer

Ethereum · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x4242424228c275c5b44e24c53f081e9246025a2f`

流通市值 待核实 · 创建 [70.4 天](https://gmgn.ai/eth/token/0x4242424228c275c5b44e24c53f081e9246025a2f)（2026-10-07 03:26 UTC，GMGN）<br>首帖后区间过短或行情不连续，变化待核实。

主网治理及空投话题，区分原生资产和以太坊版本。

2026-12-15 14:38:16 UTC · &#64;xanonxbt 对话上下文 1、回复 1

- &#64;xanonxbt · 回复 · 2026-12-15 13:20:50 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2132828228230480280) · [父帖](https://x.com/i/status/2132823083681825257) · [父帖所引](https://x.com/i/status/2132807954478817672)
- &#64;xanonxbt · 回复 · 2026-12-15 14:38:16 · 早报已收 · 父帖 · [X 原帖](https://x.com/xanonxbt/status/2132847717546385735) · [父帖](https://x.com/i/status/2132845688509940169) · [父帖所引](https://x.com/i/status/2132818484203540548)

[Etherscan](https://etherscan.io/token/0x4242424228c275c5b44e24c53f081e9246025a2f) · [GMGN](https://gmgn.ai/eth/token/0x4242424228c275c5b44e24c53f081e9246025a2f) · [CoinGecko](https://www.coingecko.com/en/coins/genlayer)

<a id="coin-74"></a>

### 74. GROVIA

Robinhood Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `0x3c25bc975dc530dff8f3ccceb2103c51d89c8659`

流通市值 [$2.50K](https://gmgn.ai/robinhood/token/0x3c25bc975dc530dff8f3ccceb2103c51d89c8659)（GMGN） · 创建 [1.0 天](https://gmgn.ai/robinhood/token/0x3c25bc975dc530dff8f3ccceb2103c51d89c8659)（2026-12-15 13:59 UTC，GMGN） · [GMGN 报价资产 ETH，流动性 $70.60](https://gmgn.ai/robinhood/token/0x3c25bc975dc530dff8f3ccceb2103c51d89c8659) · 流动性偏薄，报价易波动<br>15 天内、低于 100 万美元 · 创建约 23.5 小时 · 近 1 小时成交 $114.87 · 买入额减卖出额 −$114.87 · 持有人 15 · 前十地址占比 0.05%<br>首帖后价格 · 12-15 14:20 至 12-16 13:15 UTC · 期末 -69.2% · 区间最高 +5.6% · 最低 -70.8%

股票资产和手续费叙事，需复查真实使用。

2026-12-15 14:15:16 UTC · &#64;mewudi669 回复 1

- &#64;mewudi669 · 回复 · 2026-12-15 14:15:16 · 早报已收 · 正文 · [X 原帖](https://x.com/mewudi669/status/2132841928278626806) · [父帖](https://x.com/i/status/2132841514426392843) · 抓取正文含完整 CA

[Blockscout](https://robinhoodchain.blockscout.com/token/0x3c25bc975dc530dff8f3ccceb2103c51d89c8659) · [GMGN](https://gmgn.ai/robinhood/token/0x3c25bc975dc530dff8f3ccceb2103c51d89c8659)

<a id="coin-75"></a>

### 75. DRB／DebtReliefBot

Base · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条转发线索 · 5 条上下文或截图线索

**CA** `0x3ec2156D4c0A9CBdAB4a016633b7BcF6a8d68Ea2`

流通市值 [$6.88M](https://gmgn.ai/base/token/0x3ec2156d4c0a9cbdab4a016633b7bcf6a8d68ea2)（GMGN） · 创建 [649.1 天](https://gmgn.ai/base/token/0x3ec2156d4c0a9cbdab4a016633b7bcf6a8d68ea2)（2025-03-07 09:58 UTC，GMGN） · DEX 最大可见池 WETH $667.51K · [GMGN 报价资产 URWA.Ai，流动性 $1.00M](https://gmgn.ai/base/token/0x3ec2156d4c0a9cbdab4a016633b7bcf6a8d68ea2)<br>首帖后价格 · 12-15 14:15 至 12-16 13:15 UTC · 期末 -3.8% · 区间最高 +4.1% · 最低 -6.0%

Grok 有钱的长期梗，技术形态是发帖者判断，口号回复另计。

2026-12-15 14:11:22 UTC · &#64;atzebase 引用 1、对话上下文 5、转发线索 1

- &#64;atzebase · 引用 · 2026-12-15 14:11:22 · 早报已收 · 正文 · [X 原帖](https://x.com/atzebase/status/2132840948199547129) · [被引用帖](https://x.com/i/status/2132833567512146028)
- &#64;atzebase · 引用 · 2026-12-15 14:51:57 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/atzebase/status/2132851160625418508) · [被引用帖](https://x.com/i/status/2132575513768259990)
- &#64;atzebase · 回复 · 2026-12-15 15:26:08 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/atzebase/status/2132859762718941537) · [父帖](https://x.com/i/status/2132859410552660212)
- &#64;atzebase · 回复 · 2026-12-15 23:27:41 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/atzebase/status/2132980946660184150) · [父帖](https://x.com/i/status/2132980224761688469) · [父帖所引](https://x.com/i/status/2132908620023206248)
- &#64;atzebase · 引用 · 2026-12-15 23:28:14 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/atzebase/status/2132981085739065699) · [被引用帖](https://x.com/i/status/2132974018571681861)
- &#64;atzebase · 转发线索 · 2026-12-16 00:18:00（被转发原帖时间） · 早报已收 · 正文 · [X 原帖](https://x.com/GrokHasMoney_/status/2132993609406521847)
- &#64;atzebase · 回复 · 2026-12-16 03:22:37 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/atzebase/status/2133040072022978912) · [父帖](https://x.com/i/status/2133036431299748209) · [上一级对话](https://x.com/i/status/2133036406637531316)

[BaseScan](https://basescan.org/token/0x3ec2156d4c0a9cbdab4a016633b7bcf6a8d68ea2) · [GMGN](https://gmgn.ai/base/token/0x3ec2156d4c0a9cbdab4a016633b7bcf6a8d68ea2) · [CoinGecko](https://www.coingecko.com/en/coins/debtreliefbot) · [DEX 交易对](https://dexscreener.com/base/0x5116773e18a9c7bb03ebb961b38678e45e238923) · [DEX 交易对](https://dexscreener.com/base/0x351c957385e9fe0966eb9436ab7bc82918c30f54)

<a id="coin-76"></a>

### 76. FROGE

BNB Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x193E84aD8421f3193f0Eec2Aee21b7A1596aFFff`

流通市值 [$53.16K](https://gmgn.ai/bsc/token/0x193e84ad8421f3193f0eec2aee21b7a1596affff)（GMGN） · 创建 [1.0 天](https://gmgn.ai/bsc/token/0x193e84ad8421f3193f0eec2aee21b7a1596affff)（2026-12-15 13:25 UTC，GMGN） · [GMGN 报价资产 oOPENAI，流动性 $19.26K](https://gmgn.ai/bsc/token/0x193e84ad8421f3193f0eec2aee21b7a1596affff)<br>15 天内、低于 100 万美元 · 创建约 24.0 小时 · 近 1 小时成交 $4.41K · 买入额减卖出额 −$255.41 · 持有人 438 · 前十地址占比 22.98%<br>首帖后价格 · 12-15 13:50 至 12-16 13:15 UTC · 期末 +371.3% · 区间最高 +746.9% · 最低 -3.0%

Four 新配对引出的青蛙梗，回复里也有人质疑深度与表现。

2026-12-15 13:47:43 UTC · &#64;run1ooooo1 回复 1 ／ &#64;A8_Pedro 对话上下文 1

- &#64;run1ooooo1 · 回复 · 2026-12-15 13:47:43 · 早报已收 · 正文 · [X 原帖](https://x.com/run1ooooo1/status/2132834996239085606) · [父帖](https://x.com/i/status/2132834740751487345) · [上一级对话](https://x.com/i/status/2132829480708366734) · 抓取正文含完整 CA
- &#64;A8_Pedro · 回复 · 2026-12-15 15:51:30 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/A8_Pedro/status/2132866146533806332) · [父帖](https://x.com/i/status/2132847981372363121) · [父帖所引](https://x.com/i/status/2132832341529907695)

[BscScan](https://bscscan.com/token/0x193e84ad8421f3193f0eec2aee21b7a1596affff) · [GMGN](https://gmgn.ai/bsc/token/0x193e84ad8421f3193f0eec2aee21b7a1596affff) · [DEX 交易对](https://dexscreener.com/bsc/0xbda513acae26de3c2f9ae8afded839a7b43652b0) · [DEX 交易对](https://dexscreener.com/bsc/0xf71461b8409a513482432643d7a8de5377ec92724d056f4af3c23635338dd007) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x193e84ad8421f3193f0eec2aee21b7a1596affff) · [DEX 交易对](https://dexscreener.com/bsc/0x9c76fa2237e45a1248bc83c1d85ddc8f0450a032bfe9b4293636c4e67c90dc4f)

<a id="coin-77"></a>

### 77. QUOIN

Robinhood Chain · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条转发线索 · 3 条上下文或截图线索

**CA** `0xA01214366ae135b87899B59Ac2e2e3F04efc4C68`

流通市值 [$5.69K](https://gmgn.ai/robinhood/token/0xa01214366ae135b87899b59ac2e2e3f04efc4c68)（GMGN） · 创建 [1.3 天](https://gmgn.ai/robinhood/token/0xa01214366ae135b87899b59ac2e2e3f04efc4c68)（2026-12-15 05:15 UTC，GMGN） · DEX 最大可见池 ETH $4.94K · [GMGN 报价资产 ETH，流动性 $2.62K](https://gmgn.ai/robinhood/token/0xa01214366ae135b87899b59ac2e2e3f04efc4c68) · 两处深度口径或池子不同，退出能力待核<br>15 天内、低于 100 万美元 · 创建约 32.2 小时 · 近 1 小时成交 $165.63 · 买入额减卖出额 −$144.40 · 持有人 105 · 前十地址占比 22.69%<br>首帖后价格 · 12-15 13:30 至 12-16 13:15 UTC · 期末 -76.7% · 区间最高 +0.0% · 最低 -80.6%

代币化股票期权和金库叙事。竞赛公告明确使用模拟资金，不能算新增存款。

2026-12-15 13:29:10 UTC · &#64;mewudi669 回复 1、对话上下文 2、转发线索 1 ／ &#64;dbarobin 历史比较 1

- &#64;mewudi669 · 回复 · 2026-12-15 13:29:10 · 早报已收 · 正文 · [X 原帖](https://x.com/mewudi669/status/2132830327479669212) · [父帖](https://x.com/i/status/2132823748969377971) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)
- &#64;mewudi669 · 回复 · 2026-12-16 01:26:28 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/mewudi669/status/2133010840613949941) · [父帖](https://x.com/i/status/2132810523750113374)
- &#64;mewudi669 · 回复 · 2026-12-16 01:27:12 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/mewudi669/status/2133011023506637218) · [父帖](https://x.com/i/status/2132810523750113374)
- &#64;mewudi669 · 转发线索 · 2026-12-16 01:48:34（被转发原帖时间） · 补检 · 正文 · [X 原帖](https://x.com/quoinmarkets/status/2133016400629289175) · [被引用帖](https://x.com/i/status/2133011801642049743) · 抓取正文含完整 CA

[Blockscout](https://robinhoodchain.blockscout.com/token/0xa01214366ae135b87899b59ac2e2e3f04efc4c68) · [GMGN](https://gmgn.ai/robinhood/token/0xa01214366ae135b87899b59ac2e2e3f04efc4c68) · [DEX 交易对](https://dexscreener.com/robinhood/0xc2f2dc3597884b0c2a2c42436e12dad1dffd05e1d51a32441b4399259a764189) · [DEX 交易对](https://dexscreener.com/robinhood/0x35e1fba23fec087cfb3bbfbc2b98a34405552947fee2ceffe7bcb988e9470ce6)

<a id="coin-78"></a>

### 78. Freefall

Solana · 1 个账号本人参与 / 2 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `4McEPNCrrVbHkzJPiw5p4VCDfeGNPQ3q6DAyJ6BDbKnB`

流通市值 [$2.61K](https://gmgn.ai/sol/token/4McEPNCrrVbHkzJPiw5p4VCDfeGNPQ3q6DAyJ6BDbKnB)（GMGN） · 创建 [1.1 天](https://gmgn.ai/sol/token/4McEPNCrrVbHkzJPiw5p4VCDfeGNPQ3q6DAyJ6BDbKnB)（2026-12-15 11:47 UTC，GMGN） · [GMGN 报价资产 SOL，流动性 $4.33K](https://gmgn.ai/sol/token/4McEPNCrrVbHkzJPiw5p4VCDfeGNPQ3q6DAyJ6BDbKnB)<br>15 天内、低于 100 万美元 · 创建约 25.7 小时 · 近 1 小时成交 待核实 · 买入额减卖出额 +待核实 · 持有人 19 · 前十地址占比 22.55%<br>首帖后价格 · 12-15 13:25 至 12-16 13:15 UTC · 期末 -77.4% · 区间最高 +0.0% · 最低 -82.0%

Skydive 开放替代品，需核验项目交付和持续维护。

2026-12-15 13:22:10 至 2026-12-15 13:26:04 UTC · &#64;uncleibbra 回复 2

- &#64;uncleibbra · 回复 · 2026-12-15 13:22:10 · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/uncleibbra/status/2132828563619684662) · [父帖](https://x.com/i/status/2132826571580817561) · [上一级对话](https://x.com/i/status/2132823911670616108)
- &#64;uncleibbra · 回复 · 2026-12-15 13:26:04 · 早报已收 · 父帖 · [X 原帖](https://x.com/uncleibbra/status/2132829546647015886) · [父帖](https://x.com/i/status/2132826135935553856) · [上一级对话](https://x.com/i/status/2132825673571995692)

[Solscan](https://solscan.io/token/4McEPNCrrVbHkzJPiw5p4VCDfeGNPQ3q6DAyJ6BDbKnB) · [GMGN](https://gmgn.ai/sol/token/4McEPNCrrVbHkzJPiw5p4VCDfeGNPQ3q6DAyJ6BDbKnB) · [DEX 交易对](https://dexscreener.com/solana/ggqb8zoauxbi9szf9crycbmj8qcpdecsvvtsjfr7cncg) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/4McEPNCrrVbHkzJPiw5p4VCDfeGNPQ3q6DAyJ6BDbKnB)

<a id="coin-79"></a>

### 79. ai18z／ai18z FDN

Solana · 1 个账号本人参与 / 1 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖

**CA** `eKJLLykfh1ZMAA9NuqLAiyhYH2ki5npWLXro2tYd18z`

流通市值 [$16.09K](https://gmgn.ai/sol/token/eKJLLykfh1ZMAA9NuqLAiyhYH2ki5npWLXro2tYd18z)（GMGN） · 创建 [4.6 天](https://gmgn.ai/sol/token/eKJLLykfh1ZMAA9NuqLAiyhYH2ki5npWLXro2tYd18z)（2026-12-11 22:29 UTC，GMGN） · DEX 最大可见池 SOL $7.88K · [GMGN 报价资产 SOL，流动性 $8.20K](https://gmgn.ai/sol/token/eKJLLykfh1ZMAA9NuqLAiyhYH2ki5npWLXro2tYd18z)<br>15 天内、低于 100 万美元 · 创建约 111.0 小时 · 近 1 小时成交 $543.92 · 买入额减卖出额 −$394.27 · 持有人 121 · 前十地址占比 30.24%<br>首帖后价格 · 12-15 13:25 至 12-16 13:15 UTC · 期末 +275.4% · 区间最高 +414.7% · 最低 -30.6%

回复中明确提到交易亏损，注意止损与流动性风险。

2026-12-15 13:21:07 UTC · &#64;dbarobin 回复 1

- &#64;dbarobin · 回复 · 2026-12-15 13:21:07 · 早报已收 · 正文 · [X 原帖](https://x.com/dbarobin/status/2132828300464783670) · [父帖](https://x.com/i/status/2132827305248722953) · [上一级对话](https://x.com/i/status/2132823101260108180)

[Solscan](https://solscan.io/token/eKJLLykfh1ZMAA9NuqLAiyhYH2ki5npWLXro2tYd18z) · [GMGN](https://gmgn.ai/sol/token/eKJLLykfh1ZMAA9NuqLAiyhYH2ki5npWLXro2tYd18z) · [DEX 交易对](https://dexscreener.com/solana/dqbsx3zzqzzgac5qj5wkejg9tjbqicabbahcfupmcfve) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/eKJLLykfh1ZMAA9NuqLAiyhYH2ki5npWLXro2tYd18z)

## 二 · 仅见转发线索，转发时刻待核

<a id="coin-80"></a>

### 80. MEIBACH

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条转发线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

转发中的名字，尚不能确认对应的币种。

2026-12-16 00:30:27 UTC（证据帖时间） · &#64;uncleibbra 转发线索 1

- &#64;uncleibbra · 转发线索 · 2026-12-16 00:30:27（被转发原帖时间） · 补检 · 正文 · [X 原帖](https://x.com/rima100x/status/2132996745055666494)

<a id="coin-81"></a>

### 81. Stickman

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条转发线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

火柴人文化梗，未发现唯一合约线索。

2026-12-15 14:05:24 UTC（证据帖时间） · &#64;badattrading_ 转发线索 1

- &#64;badattrading_ · 转发线索 · 2026-12-15 14:05:24（被转发原帖时间） · 早报已收 · 同一讨论线程 · [X 原帖](https://x.com/stickman_PF/status/2132839442935418983)

## 补充 · 仅见于背景或截图的线索

以下内容保留供复核。部分仅是项目名、生态资产、NFT、缩写或未确认发币的话题，不计入本人讨论。

<a id="coin-82"></a>

### 82. ANT（未指明版本）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

一个为做空仓位讨论，另一个为价格闲聊，无法确认对应同一合约。

2026-12-16 10:12:42 至 2026-12-16 12:44:54 UTC（证据帖时间） · &#64;badattrading_ 对话上下文 1 ／ &#64;sadd_asd77675 对话上下文 1

- &#64;badattrading_ · 引用 · 2026-12-16 10:12:42 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/badattrading_/status/2133143271685673193) · [被引用帖](https://x.com/i/status/2132939354524045720)
- &#64;sadd_asd77675 · 回复 · 2026-12-16 12:44:54 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/sadd_asd77675/status/2133181574950891755) · [父帖](https://x.com/i/status/2132496811189469603)

<a id="coin-83"></a>

### 83. QRT／Quantum Resistant Token

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x2414cED6c862aCa861292F8235cB99B5fa217777`

流通市值 [$2.63K](https://gmgn.ai/bsc/token/0x2414ced6c862aca861292f8235cb99b5fa217777)（GMGN） · 创建 [0.1 天](https://gmgn.ai/bsc/token/0x2414ced6c862aca861292f8235cb99b5fa217777)（2026-12-16 11:17 UTC，GMGN） · DEX 最大可见池 WBNB $5.45K · [GMGN 报价资产 BNB，流动性 $193.33](https://gmgn.ai/bsc/token/0x2414ced6c862aca861292f8235cb99b5fa217777) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动

被批评的开发者截图内出现完整合约，宣传的抗量子能力未经验证。

2026-12-16 12:36:24 UTC（证据帖时间） · &#64;feibo03 截图附带 1

- &#64;feibo03 · 原创 · 2026-12-16 12:36:24 · 早报后发布 · 截图附带 · [X 原帖](https://x.com/feibo03/status/2133179434274562143)

[BscScan](https://bscscan.com/token/0x2414ced6c862aca861292f8235cb99b5fa217777) · [GMGN](https://gmgn.ai/bsc/token/0x2414ced6c862aca861292f8235cb99b5fa217777) · [补充原帖](https://x.com/feibo03/status/2133179434274562143) · [DEX 交易对](https://dexscreener.com/bsc/0x098ef62f0f3f2390f02972fd0b28382d3d3784d6) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x2414ced6c862aca861292f8235cb99b5fa217777)

<a id="coin-84"></a>

### 84. MASK／Nullmask

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `HuAXPyDWDaMYFKuwQHpqL1oPnj93zdzWmtvFGzCeCUa7`

流通市值 [$4.76M](https://www.geckoterminal.com/solana/tokens/HuAXPyDWDaMYFKuwQHpqL1oPnj93zdzWmtvFGzCeCUa7)（GeckoTerminal） · 来源读数有差异 · 创建 [84.2 天](https://gmgn.ai/sol/token/HuAXPyDWDaMYFKuwQHpqL1oPnj93zdzWmtvFGzCeCUa7)（2026-09-23 08:50 UTC，GMGN） · DEX 最大可见池 ZEC $323.29K · [GMGN 报价资产 ZEC，流动性 $316.80K](https://gmgn.ai/sol/token/HuAXPyDWDaMYFKuwQHpqL1oPnj93zdzWmtvFGzCeCUa7) · GMGN $8.37M / GeckoTerminal $4.76M

父帖称充值长时间待处理，回复质疑该说法，双方说法均未核实。

2026-12-16 12:19:45 UTC（证据帖时间） · &#64;YangLuo3551 对话上下文 1

- &#64;YangLuo3551 · 回复 · 2026-12-16 12:19:45 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/YangLuo3551/status/2133175245687415240) · [父帖](https://x.com/i/status/2132517165777478121)

[Solscan](https://solscan.io/token/HuAXPyDWDaMYFKuwQHpqL1oPnj93zdzWmtvFGzCeCUa7) · [GMGN](https://gmgn.ai/sol/token/HuAXPyDWDaMYFKuwQHpqL1oPnj93zdzWmtvFGzCeCUa7) · [补充原帖](https://x.com/NullMaskio) · [DEX 交易对](https://dexscreener.com/solana/4gwh5sakgzoukhhj4rh3p5fmpu6ypuaexv6fah5jqyfm) · [DEX 交易对](https://dexscreener.com/solana/d1rdvep78cvbctrekzmpldrnpne3ufmgq6zjmyye9kmq) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/HuAXPyDWDaMYFKuwQHpqL1oPnj93zdzWmtvFGzCeCUa7)

<a id="coin-85"></a>

### 85. SI-01／Super Intelligent Beauty

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

父帖提到的代理身份，未确认有可独立交易的币。

2026-12-16 12:19:33 UTC（证据帖时间） · &#64;mewudi669 对话上下文 1

- &#64;mewudi669 · 回复 · 2026-12-16 12:19:33 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/mewudi669/status/2133175192579145889) · [父帖](https://x.com/i/status/2132844880921858535)

<a id="coin-86"></a>

### 86. Zpepe／Anonymous Pepe

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `EFUXB51cysVms5T4Qc8h8xGJL8CVGLKv3UHgDSLsguYU`

流通市值 [$108.27K](https://gmgn.ai/sol/token/EFUXB51cysVms5T4Qc8h8xGJL8CVGLKv3UHgDSLsguYU)（GMGN） · 创建 [12.5 天](https://gmgn.ai/sol/token/EFUXB51cysVms5T4Qc8h8xGJL8CVGLKv3UHgDSLsguYU)（2026-12-04 02:13 UTC，GMGN） · DEX 最大可见池 ZEC $19.34K · [GMGN 报价资产 ZEC，流动性 $19.29K](https://gmgn.ai/sol/token/EFUXB51cysVms5T4Qc8h8xGJL8CVGLKv3UHgDSLsguYU)

上一级对话带有完整 Solana 地址，本人只是回应。

2026-12-16 11:57:51 UTC（证据帖时间） · &#64;badattrading_ 对话上下文 1

- &#64;badattrading_ · 回复 · 2026-12-16 11:57:51 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/badattrading_/status/2133169734313210226) · [父帖](https://x.com/i/status/2133169417873703258) · [上一级对话](https://x.com/i/status/2133168279736713627)

[Solscan](https://solscan.io/token/EFUXB51cysVms5T4Qc8h8xGJL8CVGLKv3UHgDSLsguYU) · [GMGN](https://gmgn.ai/sol/token/EFUXB51cysVms5T4Qc8h8xGJL8CVGLKv3UHgDSLsguYU) · [DEX 交易对](https://dexscreener.com/solana/6jareawrd5gyksrxpe4hquztaanzi1v7t3ebwhyqz5hj) · [DEX 交易对](https://dexscreener.com/solana/3jzxxuysr9fk3gckiigyrerqcls8neudxx346sitrjk5) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/EFUXB51cysVms5T4Qc8h8xGJL8CVGLKv3UHgDSLsguYU)

<a id="coin-87"></a>

### 87. ZAZU

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

上文用旧行情举例，存在多只同名猫币。

2026-12-16 11:52:13 UTC（证据帖时间） · &#64;badattrading_ 对话上下文 1

- &#64;badattrading_ · 回复 · 2026-12-16 11:52:13 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/badattrading_/status/2133168316394996158) · [父帖](https://x.com/i/status/2133168206517014860) · [上一级对话](https://x.com/i/status/2133167039036662138)

<a id="coin-88"></a>

### 88. BABOON（&#64;baboonera）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `B8bkqfwkisTKcEQHpVZp5YeH5Wii2GWzjRiK4f7Cpump`

流通市值 [$131.96K](https://www.geckoterminal.com/solana/tokens/B8bkqfwkisTKcEQHpVZp5YeH5Wii2GWzjRiK4f7Cpump)（GeckoTerminal） · 创建 [33.1 天](https://gmgn.ai/sol/token/B8bkqfwkisTKcEQHpVZp5YeH5Wii2GWzjRiK4f7Cpump)（2026-11-13 10:27 UTC，GMGN） · DEX 最大可见池 SOL $25.42K · [GMGN 报价资产 SOL，流动性 $24.33K](https://gmgn.ai/sol/token/B8bkqfwkisTKcEQHpVZp5YeH5Wii2GWzjRiK4f7Cpump)

对话对象的个人简介和交易池社交链接一致，互动不等同于推荐。

2026-12-16 10:19:10 至 2026-12-16 10:37:41 UTC（证据帖时间） · &#64;badattrading_ 对话上下文 2

- &#64;badattrading_ · 回复 · 2026-12-16 10:19:10 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/badattrading_/status/2133144897490182626) · [父帖](https://x.com/i/status/2133144666908582140) · [上一级对话](https://x.com/i/status/2133142619286904945)
- &#64;badattrading_ · 回复 · 2026-12-16 10:37:41 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/badattrading_/status/2133149559899697442) · [父帖](https://x.com/i/status/2128852665824329778)

[Solscan](https://solscan.io/token/B8bkqfwkisTKcEQHpVZp5YeH5Wii2GWzjRiK4f7Cpump) · [GMGN](https://gmgn.ai/sol/token/B8bkqfwkisTKcEQHpVZp5YeH5Wii2GWzjRiK4f7Cpump) · [补充原帖](https://x.com/baboonera) · [DEX 交易对](https://dexscreener.com/solana/9zfetbdabuqaeuhayjma7jwjgatbtwlkma8xemvhajay) · [DEX 交易对](https://dexscreener.com/solana/hpk2uxz7l4fhmcoexmex1h7znlsyvtszryynkz3t83ba) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/B8bkqfwkisTKcEQHpVZp5YeH5Wii2GWzjRiK4f7Cpump)

<a id="coin-89"></a>

### 89. PONS

Robinhood Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x39dBED3a2bd333467115dE45665cC57F813C4571`

流通市值 [$93.26M](https://www.coingecko.com/en/coins/pons)（CoinGecko） · 创建 [155.7 天](https://gmgn.ai/robinhood/token/0x39dbed3a2bd333467115de45665cc57f813c4571)（2026-07-13 20:42 UTC，GMGN） · DEX 最大可见池 WETH $1.45M · [GMGN 报价资产 WETH，流动性 $1.58M](https://gmgn.ai/robinhood/token/0x39dbed3a2bd333467115de45665cc57f813c4571)

以历史上限比较应用与纯 Meme，未见该帖披露新收入。

2026-12-16 09:49:50 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 回复 · 2026-12-16 09:49:50 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133137517494812839) · [父帖](https://x.com/i/status/2133134009370910807)

[Blockscout](https://robinhoodchain.blockscout.com/token/0x39dbed3a2bd333467115de45665cc57f813c4571) · [GMGN](https://gmgn.ai/robinhood/token/0x39dbed3a2bd333467115de45665cc57f813c4571) · [CoinGecko](https://www.coingecko.com/en/coins/pons) · [DEX 交易对](https://dexscreener.com/robinhood/0x10cc6bd38112cac182db90b6a71d8bb5939526ba) · [DEX 交易对](https://dexscreener.com/robinhood/0xf2a0be59ab76b96f957bd5e5b967f2b75e8db269)

<a id="coin-90"></a>

### 90. TRUMP／OFFICIAL TRUMP

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN`

流通市值 [$272.41M](https://www.coingecko.com/en/coins/official-trump)（CoinGecko） · 来源读数有差异 · 创建 [698.0 天](https://gmgn.ai/sol/token/6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN)（2025-01-17 14:00 UTC，GMGN） · DEX 最大可见池 SOL $94.77K · [GMGN 报价资产 Time，流动性 $11.87M](https://gmgn.ai/sol/token/6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN) · 两处深度口径或池子不同，退出能力待核 · GMGN $813.06M / GeckoTerminal $272.09M

年度高点与亏损经历回顾，没有新政治事件。

2026-12-16 06:15:21 至 2026-12-16 09:49:50 UTC（证据帖时间） · &#64;feibo03 历史比较 1 ／ &#64;btc2ai 历史比较 1

- &#64;feibo03 · 回复 · 2026-12-16 06:15:21 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/feibo03/status/2133083539289854254) · [父帖](https://x.com/i/status/2133033741098553441)
- &#64;btc2ai · 回复 · 2026-12-16 09:49:50 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133137517494812839) · [父帖](https://x.com/i/status/2133134009370910807)

[Solscan](https://solscan.io/token/6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN) · [GMGN](https://gmgn.ai/sol/token/6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN) · [CoinGecko](https://www.coingecko.com/en/coins/official-trump) · [DEX 交易对](https://dexscreener.com/solana/9kxrp3ba6ryalhpvfcruowy8mjyxzv6ofcoe4xxomfdu) · [DEX 交易对](https://dexscreener.com/solana/ckp1kwzqosalu1h3zwtuambubywm7lx3cxyezrvin7p2) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN) · [DEX 交易对](https://dexscreener.com/solana/9d9mb8kooffad3sctgztkxqypkshx6ezhbkio89ixyy2)

<a id="coin-91"></a>

### 91. PENGU／Pudgy Penguins

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `2zMMhcVQEXDtdE6vsFS7S7D5oUodfJHE8vd1gnBouauv`

流通市值 [$196.38M](https://www.coingecko.com/en/coins/pudgy-penguins)（CoinGecko） · 创建 [746.6 天](https://gmgn.ai/sol/token/2zMMhcVQEXDtdE6vsFS7S7D5oUodfJHE8vd1gnBouauv)（2024-11-29 23:13 UTC，GMGN） · DEX 最大可见池 SOL $672.22K · [GMGN 报价资产 SOL，流动性 $943.71K](https://gmgn.ai/sol/token/2zMMhcVQEXDtdE6vsFS7S7D5oUodfJHE8vd1gnBouauv)

NFT 品牌衍生币历史规模比较。

2026-12-16 09:49:50 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 回复 · 2026-12-16 09:49:50 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133137517494812839) · [父帖](https://x.com/i/status/2133134009370910807)

[Solscan](https://solscan.io/token/2zMMhcVQEXDtdE6vsFS7S7D5oUodfJHE8vd1gnBouauv) · [GMGN](https://gmgn.ai/sol/token/2zMMhcVQEXDtdE6vsFS7S7D5oUodfJHE8vd1gnBouauv) · [CoinGecko](https://www.coingecko.com/en/coins/pudgy-penguins) · [DEX 交易对](https://dexscreener.com/solana/hman1xnheupkttg1geesje4ewlzcy2iyzm8ugepenvjp) · [DEX 交易对](https://dexscreener.com/solana/9qkxzrejsv6bp2zkefxwcbgvg61c3hhei7shxj4fytha) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/2zMMhcVQEXDtdE6vsFS7S7D5oUodfJHE8vd1gnBouauv) · [DEX 交易对](https://dexscreener.com/solana/faqh648xeeatql7du49sztp9nfj5pjrqrfvamccyd9cz)

<a id="coin-92"></a>

### 92. AI（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的AI，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-93"></a>

### 93. CASHCAT（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的CASHCAT，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-94"></a>

### 94. 龙虾（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的龙虾，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-95"></a>

### 95. MARSCOIN（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的MARSCOIN，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-96"></a>

### 96. ANSEM（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的ANSEM，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-97"></a>

### 97. ZCAT（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的ZCAT，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-98"></a>

### 98. 牛来（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的牛来，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-99"></a>

### 99. PENGUIN（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的PENGUIN，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-100"></a>

### 100. AMC（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的AMC，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-101"></a>

### 101. MHORSE（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的MHORSE，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-102"></a>

### 102. BONER（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的BONER，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-103"></a>

### 103. BASECAT（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的BASECAT，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-104"></a>

### 104. ZZZ（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的ZZZ，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-105"></a>

### 105. SI（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的SI，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-106"></a>

### 106. 4STOCK（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的4STOCK，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-107"></a>

### 107. CHUMP（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的CHUMP，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-108"></a>

### 108. PORKU（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的PORKU，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-109"></a>

### 109. BUTTCOIN（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的BUTTCOIN，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-110"></a>

### 110. PUNCH（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的PUNCH，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-111"></a>

### 111. MANIFEST（年度图）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

年度市值峰值回顾中的MANIFEST，仅有简称，未确认对应发行版本。图上历史估值不作当前市值。

2026-12-16 09:35:54 UTC（证据帖时间） · &#64;btc2ai 历史比较 1

- &#64;btc2ai · 原创 · 2026-12-16 09:35:54 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/btc2ai/status/2133134009370910807)

<a id="coin-112"></a>

### 112. NOID／Parano1d

Parano1d · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `本链原生币，无发行合约`

流通市值 [$2.66M](https://www.coingecko.com/en/coins/parano1d)（CoinGecko） · 创建 待核实

引用旧文中的挖矿案例，收益仅为作者自述。

2026-12-16 09:11:40 UTC（证据帖时间） · &#64;xanonxbt 对话上下文 1

- &#64;xanonxbt · 引用 · 2026-12-16 09:11:40 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133127913734373401) · [被引用帖](https://x.com/i/status/2132751960931725737)

[CoinGecko](https://www.coingecko.com/en/coins/parano1d)

<a id="coin-113"></a>

### 113. RESET

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

作者回忆挖矿经历，名称不足以确定具体资产。

2026-12-16 09:11:40 UTC（证据帖时间） · &#64;xanonxbt 对话上下文 1

- &#64;xanonxbt · 引用 · 2026-12-16 09:11:40 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133127913734373401) · [被引用帖](https://x.com/i/status/2132751960931725737)

<a id="coin-114"></a>

### 114. WIF／dogwifhat（原版）（Ticker $WIF）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm`

流通市值 [$104.97M](https://www.coingecko.com/en/coins/dogwifcoin)（CoinGecko） · 创建 [1121.8 天](https://gmgn.ai/sol/token/EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm)（2023-11-20 19:22 UTC，GMGN） · DEX 最大可见池 SOL $3.06M · [GMGN 报价资产 SOL，流动性 $3.06M](https://gmgn.ai/sol/token/EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm)

Achi 题材引用的原版戴帽柴犬，原币与新发盘分开。

2026-12-16 08:05:41 至 2026-12-16 08:05:46 UTC（证据帖时间） · &#64;dbarobin 历史比较 2

- &#64;dbarobin · 原创 · 2026-12-16 08:05:41 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2133111305997262947) · [长文正文](https://x.com/i/article/2133110805852004352)
- &#64;dbarobin · 原创 · 2026-12-16 08:05:46 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2133111328885920223) · [长文正文](https://x.com/i/article/2133111102246678528)

[Solscan](https://solscan.io/token/EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm) · [GMGN](https://gmgn.ai/sol/token/EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm) · [CoinGecko](https://www.coingecko.com/en/coins/dogwifcoin) · [DEX 交易对](https://dexscreener.com/solana/56ekyu6ubptna3lr2qkjhjnbdnkclwk2lt3uwh7j2r8z) · [DEX 交易对](https://dexscreener.com/solana/225qs48hakvkcxdjgf8heenfwaadudrwp1hnn4wfsfgo) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm) · [DEX 交易对](https://dexscreener.com/solana/ep2ib6dydeeqd8mfe2ezhcxx3kp3k2elkkirfpm5eymx)

<a id="coin-115"></a>

### 115. BabyAchi／Baby Achi

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `AAM7McyFMdAMpqNo9idcydYYucpYgSgxqLcawx9spump`

流通市值 [$15.34K](https://gmgn.ai/sol/token/AAM7McyFMdAMpqNo9idcydYYucpYgSgxqLcawx9spump)（GMGN） · 创建 [0.4 天](https://gmgn.ai/sol/token/AAM7McyFMdAMpqNo9idcydYYucpYgSgxqLcawx9spump)（2026-12-16 04:49 UTC，GMGN） · DEX 最大可见池 Achi $9.43K · [GMGN 报价资产 Achi，流动性 $7.30K](https://gmgn.ai/sol/token/AAM7McyFMdAMpqNo9idcydYYucpYgSgxqLcawx9spump)

以 Achi 报价的幼犬衍生盘，双重波动，与原币没有兑换保证。

2026-12-16 08:05:41 至 2026-12-16 08:05:46 UTC（证据帖时间） · &#64;dbarobin 对话上下文 2

- &#64;dbarobin · 原创 · 2026-12-16 08:05:41 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111305997262947) · [长文正文](https://x.com/i/article/2133110805852004352)
- &#64;dbarobin · 原创 · 2026-12-16 08:05:46 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111328885920223) · [长文正文](https://x.com/i/article/2133111102246678528)

[Solscan](https://solscan.io/token/AAM7McyFMdAMpqNo9idcydYYucpYgSgxqLcawx9spump) · [GMGN](https://gmgn.ai/sol/token/AAM7McyFMdAMpqNo9idcydYYucpYgSgxqLcawx9spump) · [DEX 交易对](https://dexscreener.com/solana/hrrmny2yeskmqgxnpf9rxnosqf9tb5kkze39jjqmcqqh) · [DEX 交易对](https://dexscreener.com/solana/htbstng32byb1xqstqsjfqremvqnxuzgs2hqppgscs98) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/AAM7McyFMdAMpqNo9idcydYYucpYgSgxqLcawx9spump)

<a id="coin-116"></a>

### 116. chuchu／Chuchu（D7P8）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `D7P87T4PFqMcw6CgySG6zUgeEVU43yNArx2s4HzhZ3pT`

流通市值 [$8.99K](https://gmgn.ai/sol/token/D7P87T4PFqMcw6CgySG6zUgeEVU43yNArx2s4HzhZ3pT)（GMGN） · 创建 [0.4 天](https://gmgn.ai/sol/token/D7P87T4PFqMcw6CgySG6zUgeEVU43yNArx2s4HzhZ3pT)（2026-12-16 03:53 UTC，GMGN） · [GMGN 报价资产 Achi，流动性 $1.89K](https://gmgn.ai/sol/token/D7P87T4PFqMcw6CgySG6zUgeEVU43yNArx2s4HzhZ3pT) · 流动性偏薄，报价易波动

文章中的两只同名衍生盘之一，交易池对上 Achi，独立合约。

2026-12-16 08:05:41 至 2026-12-16 08:05:46 UTC（证据帖时间） · &#64;dbarobin 对话上下文 2

- &#64;dbarobin · 原创 · 2026-12-16 08:05:41 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111305997262947) · [长文正文](https://x.com/i/article/2133110805852004352)
- &#64;dbarobin · 原创 · 2026-12-16 08:05:46 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111328885920223) · [长文正文](https://x.com/i/article/2133111102246678528)

[Solscan](https://solscan.io/token/D7P87T4PFqMcw6CgySG6zUgeEVU43yNArx2s4HzhZ3pT) · [GMGN](https://gmgn.ai/sol/token/D7P87T4PFqMcw6CgySG6zUgeEVU43yNArx2s4HzhZ3pT) · [DEX 交易对](https://dexscreener.com/solana/ermj1mnqgjn6u53gmnyg1o8p9sv6nenaikvcpbzuo54m) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/D7P87T4PFqMcw6CgySG6zUgeEVU43yNArx2s4HzhZ3pT)

<a id="coin-117"></a>

### 117. Chuchu（Eqvi）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `EqvishQdtgU4Wb51VZ4p1uymkAD8sfwhfX8ir9cHpump`

流通市值 [$3.75K](https://gmgn.ai/sol/token/EqvishQdtgU4Wb51VZ4p1uymkAD8sfwhfX8ir9cHpump)（GMGN） · 创建 [0.4 天](https://gmgn.ai/sol/token/EqvishQdtgU4Wb51VZ4p1uymkAD8sfwhfX8ir9cHpump)（2026-12-16 05:00 UTC，GMGN） · [GMGN 报价资产 Achi，流动性 $414.57](https://gmgn.ai/sol/token/EqvishQdtgU4Wb51VZ4p1uymkAD8sfwhfX8ir9cHpump) · 流动性偏薄，报价易波动

另一只以 Achi 报价的同名币，不能把手续费做市的描述同时归给两只。

2026-12-16 08:05:41 至 2026-12-16 08:05:46 UTC（证据帖时间） · &#64;dbarobin 对话上下文 2

- &#64;dbarobin · 原创 · 2026-12-16 08:05:41 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111305997262947) · [长文正文](https://x.com/i/article/2133110805852004352)
- &#64;dbarobin · 原创 · 2026-12-16 08:05:46 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111328885920223) · [长文正文](https://x.com/i/article/2133111102246678528)

[Solscan](https://solscan.io/token/EqvishQdtgU4Wb51VZ4p1uymkAD8sfwhfX8ir9cHpump) · [GMGN](https://gmgn.ai/sol/token/EqvishQdtgU4Wb51VZ4p1uymkAD8sfwhfX8ir9cHpump) · [DEX 交易对](https://dexscreener.com/solana/bpgnyb9gymtnyodyepkkqwq3jtygwfbdcnhto6bpadyt) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/EqvishQdtgU4Wb51VZ4p1uymkAD8sfwhfX8ir9cHpump)

<a id="coin-118"></a>

### 118. $WIF／dogwifhat（Achi 报价）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `6SQLhckrmZhNoCjcmMrJS1NjgWfi7SVSmVj7hzPVpump`

流通市值 [$14.21K](https://gmgn.ai/sol/token/6SQLhckrmZhNoCjcmMrJS1NjgWfi7SVSmVj7hzPVpump)（GMGN） · 创建 [0.4 天](https://gmgn.ai/sol/token/6SQLhckrmZhNoCjcmMrJS1NjgWfi7SVSmVj7hzPVpump)（2026-12-16 03:34 UTC，GMGN） · [GMGN 报价资产 Achi，流动性 $2.81K](https://gmgn.ai/sol/token/6SQLhckrmZhNoCjcmMrJS1NjgWfi7SVSmVj7hzPVpump)

借用原版名字的新币，报价资产确认为 Achi，不能与原始 WIF 混淆。

2026-12-16 08:05:41 至 2026-12-16 08:05:46 UTC（证据帖时间） · &#64;dbarobin 对话上下文 2

- &#64;dbarobin · 原创 · 2026-12-16 08:05:41 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111305997262947) · [长文正文](https://x.com/i/article/2133110805852004352)
- &#64;dbarobin · 原创 · 2026-12-16 08:05:46 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2133111328885920223) · [长文正文](https://x.com/i/article/2133111102246678528)

[Solscan](https://solscan.io/token/6SQLhckrmZhNoCjcmMrJS1NjgWfi7SVSmVj7hzPVpump) · [GMGN](https://gmgn.ai/sol/token/6SQLhckrmZhNoCjcmMrJS1NjgWfi7SVSmVj7hzPVpump) · [DEX 交易对](https://dexscreener.com/solana/4nftpxaouf4c3eqsufm4m2pqjxvuunuajibkq4zsm4wj) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/6SQLhckrmZhNoCjcmMrJS1NjgWfi7SVSmVj7hzPVpump)

<a id="coin-119"></a>

### 119. AERO（统一交易所）

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x3f5bF3EdAc59d650D8fDf9657a71F2f904A3a4Ee`

流通市值 [$252.73M](https://www.coingecko.com/en/coins/aero)（CoinGecko） · 创建 [60.9 天](https://gmgn.ai/base/token/0x3f5bf3edac59d650d8fdf9657a71f2f904a3a4ee)（2026-10-16 15:46 UTC，GMGN） · DEX 最大可见池 cbBTC $163.84K · [GMGN 报价资产 USDC，流动性 $14.96M](https://gmgn.ai/base/token/0x3f5bf3edac59d650d8fdf9657a71f2f904a3a4ee) · 两处深度口径或池子不同，退出能力待核

报道讨论统一交易所的 LP 奖励，未核实高年化能维持多久，须分清旧 Aerodrome 合约。

2026-12-16 07:59:17 UTC（证据帖时间） · &#64;CoinSlato 对话上下文 1

- &#64;CoinSlato · 原创 · 2026-12-16 07:59:17 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/CoinSlato/status/2133109694596018301)

[BaseScan](https://basescan.org/token/0x3f5bf3edac59d650d8fdf9657a71f2f904a3a4ee) · [GMGN](https://gmgn.ai/base/token/0x3f5bf3edac59d650d8fdf9657a71f2f904a3a4ee) · [CoinGecko](https://www.coingecko.com/en/coins/aero) · [DEX 交易对](https://dexscreener.com/base/0xd84d4c6cf3dacfe46847b633553a7ec667328a25)

<a id="coin-120"></a>

### 120. ANTc

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

文中是 Anthropic 的股票代币交易对，与 Robinhood 版本分开，未确定具体池。

2026-12-16 07:59:17 UTC（证据帖时间） · &#64;CoinSlato 底池报价资产 1

- &#64;CoinSlato · 原创 · 2026-12-16 07:59:17 · 早报后发布 · 底池报价资产 · [X 原帖](https://x.com/CoinSlato/status/2133109694596018301)

<a id="coin-121"></a>

### 121. NVDAc

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

英伟达代币化股票池，多个同名资产，需核对发行渠道。

2026-12-16 07:59:17 UTC（证据帖时间） · &#64;CoinSlato 底池报价资产 1

- &#64;CoinSlato · 原创 · 2026-12-16 07:59:17 · 早报后发布 · 底池报价资产 · [X 原帖](https://x.com/CoinSlato/status/2133109694596018301)

<a id="coin-122"></a>

### 122. 奶龙／Nailong

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 4 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

奶蛙争议中的原型 IP，未见能唯一对应的代币。

2026-12-16 05:55:37 至 2026-12-16 07:55:30 UTC（证据帖时间） · &#64;run1ooooo1 对话上下文 4

- &#64;run1ooooo1 · 回复 · 2026-12-16 05:55:37 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2133078572663459961) · [父帖](https://x.com/i/status/2133078151471534362) · [上一级对话](https://x.com/i/status/2133054036215742564)
- &#64;run1ooooo1 · 回复 · 2026-12-16 05:57:51 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2133079134448554469) · [父帖](https://x.com/i/status/2133078151471534362) · [上一级对话](https://x.com/i/status/2133054036215742564)
- &#64;run1ooooo1 · 回复 · 2026-12-16 06:03:26 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2133080542778454354) · [父帖](https://x.com/i/status/2133080311529713769) · [上一级对话](https://x.com/i/status/2133078572663459961)
- &#64;run1ooooo1 · 回复 · 2026-12-16 07:55:30 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2133108743256875327) · [父帖](https://x.com/i/status/2133107230677573904)

<a id="coin-123"></a>

### 123. ANT（Anthropic Robinhood Token）

Robinhood Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 5 条上下文或截图线索

**CA** `0xbbB6c29bCc3a1028A2B54310DF73F4F7A3bcB373`

流通市值 [$3.46M](https://gmgn.ai/robinhood/token/0xbbb6c29bcc3a1028a2b54310df73f4f7a3bcb373)（GMGN） · 创建 [82.2 天](https://gmgn.ai/robinhood/token/0xbbb6c29bcc3a1028a2b54310df73f4f7a3bcb373)（2026-09-25 08:13 UTC，GMGN） · DEX 最大可见池 USDG $1.11M · [GMGN 报价资产 USDG，流动性 $1.89M](https://gmgn.ai/robinhood/token/0xbbb6c29bcc3a1028a2b54310df73f4f7a3bcb373) · 两处深度口径或池子不同，退出能力待核

核对 COLONY 与 CLAWDE 交易池所得的具体报价资产，不能把底池储备等同于持币人权益。

2026-12-16 02:34:45 至 2026-12-16 06:31:41 UTC（证据帖时间） · &#64;mewudi669 底池报价资产 4 ／ &#64;btc2ai 底池报价资产 1

- &#64;mewudi669 · 回复 · 2026-12-16 02:34:45 · 早报后发布 · 底池报价资产 · [X 原帖](https://x.com/mewudi669/status/2133028024513859675) · [父帖](https://x.com/i/status/2133007838318657988) · [父帖所引](https://x.com/i/status/2133000961392070854)
- &#64;mewudi669 · 回复 · 2026-12-16 02:36:14 · 早报后发布 · 底池报价资产 · [X 原帖](https://x.com/mewudi669/status/2133028397064585724) · [父帖](https://x.com/i/status/2133007838318657988) · [父帖所引](https://x.com/i/status/2133000961392070854)
- &#64;mewudi669 · 回复 · 2026-12-16 02:37:57 · 早报后发布 · 底池报价资产 · [X 原帖](https://x.com/mewudi669/status/2133028828264144941) · [父帖](https://x.com/i/status/2133028330677158104) · [上一级对话](https://x.com/i/status/2133028024513859675)
- &#64;mewudi669 · 回复 · 2026-12-16 02:45:02 · 早报后发布 · 底池报价资产 · [X 原帖](https://x.com/mewudi669/status/2133030611141238798) · [父帖](https://x.com/i/status/2133007838318657988) · [父帖所引](https://x.com/i/status/2133000961392070854)
- &#64;btc2ai · 原创 · 2026-12-16 06:31:41 · 早报后发布 · 底池报价资产 · [X 原帖](https://x.com/btc2ai/status/2133087652102672634)

[Blockscout](https://robinhoodchain.blockscout.com/token/0xbbb6c29bcc3a1028a2b54310df73f4f7a3bcb373) · [GMGN](https://gmgn.ai/robinhood/token/0xbbb6c29bcc3a1028a2b54310df73f4f7a3bcb373) · [DEX 交易对](https://dexscreener.com/robinhood/0x64113adb65868db9f7f4606af80ba813035abc4f90b5cf53fb5111e6ef6a67e5) · [DEX 交易对](https://dexscreener.com/robinhood/0xdf48bfc246fc1952df02d154666e41633ac4124bace7c1fc99ea529269644094) · [DEX 交易对](https://dexscreener.com/robinhood/0x75ae79fd767a7cc410ab4eed13f8d3498e878d6a)

<a id="coin-124"></a>

### 124. TST／Test

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x86Bb94DdD16Efc8bc58e6b056e8df71D9e666429`

流通市值 [$9.13M](https://www.coingecko.com/en/coins/test-3)（CoinGecko） · 创建 [688.0 天](https://gmgn.ai/bsc/token/0x86bb94ddd16efc8bc58e6b056e8df71d9e666429)（2025-01-27 14:08 UTC，GMGN） · DEX 最大可见池 WBNB $503.54K · [GMGN 报价资产 WBNB，流动性 $436.94K](https://gmgn.ai/bsc/token/0x86bb94ddd16efc8bc58e6b056e8df71d9e666429)

亏损复盘提及的 BNB Chain 测试币，非新买盘信号。

2026-12-16 06:15:21 UTC（证据帖时间） · &#64;feibo03 历史比较 1

- &#64;feibo03 · 回复 · 2026-12-16 06:15:21 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/feibo03/status/2133083539289854254) · [父帖](https://x.com/i/status/2133033741098553441)

[BscScan](https://bscscan.com/token/0x86bb94ddd16efc8bc58e6b056e8df71d9e666429) · [GMGN](https://gmgn.ai/bsc/token/0x86bb94ddd16efc8bc58e6b056e8df71d9e666429) · [CoinGecko](https://www.coingecko.com/en/coins/test-3) · [DEX 交易对](https://dexscreener.com/bsc/0x16969fa79651bae11736f2f6576a86fe2726b42b) · [DEX 交易对](https://dexscreener.com/bsc/0xb36c81707e5ca2bd6f68cd6b71b3178d29c48a4b) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x86bb94ddd16efc8bc58e6b056e8df71d9e666429)

<a id="coin-125"></a>

### 125. CLANK／Clank Inu

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `0x0f653DFB831095b61aFe5218Ce2753aDDdc33932`

流通市值 [$247.05K](https://gmgn.ai/base/token/0x0f653dfb831095b61afe5218ce2753adddc33932)（GMGN） · 创建 [0.6 天](https://gmgn.ai/base/token/0x0f653dfb831095b61afe5218ce2753adddc33932)（2026-12-15 22:33 UTC，GMGN） · DEX 最大可见池 ETH $185.21K · [GMGN 报价资产 ETH，流动性 $2.38](https://gmgn.ai/base/token/0x0f653dfb831095b61afe5218ce2753adddc33932) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动

收到代币的对话背景，转账与收款方认可应分开判断。

2026-12-15 17:14:22 至 2026-12-16 05:53:58 UTC（证据帖时间） · &#64;Shaco_xbt 对话上下文 1 ／ &#64;feibo03 引用背景 1

- &#64;Shaco_xbt · 回复 · 2026-12-15 17:14:22 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/Shaco_xbt/status/2132887001120596157) · [父帖](https://x.com/i/status/2132882637098225796)
- &#64;feibo03 · 回复 · 2026-12-16 05:53:58 · 早报后发布 · 引用背景 · [X 原帖](https://x.com/feibo03/status/2133078160992530796) · [父帖](https://x.com/i/status/2132909091177783408) · [父帖所引](https://x.com/i/status/2132887310631047332)

[BaseScan](https://basescan.org/token/0x0f653dfb831095b61afe5218ce2753adddc33932) · [GMGN](https://gmgn.ai/base/token/0x0f653dfb831095b61afe5218ce2753adddc33932) · [DEX 交易对](https://dexscreener.com/base/0x193a8da6c08a7eb7cbcbca6cc7d32c86eebdae516c9f79dd33e617c3f3abc747)

<a id="coin-126"></a>

### 126. DYDX／dYdX

dYdX Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `本链原生币，无发行合约`

流通市值 [$43.63M](https://www.coingecko.com/en/coins/dydx-chain)（CoinGecko） · 创建 待核实

回复提及社区，未给出买卖观点。

2026-12-16 04:43:18 UTC（证据帖时间） · &#64;xanonxbt 对话上下文 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:43:18 · 早报后发布 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2133060377109991440) · [父帖](https://x.com/i/status/2133060116484362369)

[CoinGecko](https://www.coingecko.com/en/coins/dydx-chain)

<a id="coin-127"></a>

### 127. BR／Bedrock

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0xFf7d6A96ae471BbCD7713aF9CB1fEeB16cf56B41`

流通市值 [$87.59M](https://www.coingecko.com/en/coins/bedrock-token)（CoinGecko） · 来源读数有差异 · 创建 [644.5 天](https://gmgn.ai/bsc/token/0xff7d6a96ae471bbcd7713af9cb1feeb16cf56b41)（2025-03-12 02:38 UTC，GMGN） · DEX 最大可见池 USDT $8.52K · [GMGN 报价资产 USDT，流动性 $5.60K](https://gmgn.ai/bsc/token/0xff7d6a96ae471bbcd7713af9cb1feeb16cf56b41) · GMGN $297.34M / GeckoTerminal $86.95M

父帖年度回报对照，列出 BNB Chain 版本，非监测账号主动推荐。

2026-12-16 04:13:42 UTC（证据帖时间） · &#64;xanonxbt 历史比较 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:13:42 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/xanonxbt/status/2133052925614460969) · [父帖](https://x.com/i/status/2132868033819676801)

[BscScan](https://bscscan.com/token/0xff7d6a96ae471bbcd7713af9cb1feeb16cf56b41) · [GMGN](https://gmgn.ai/bsc/token/0xff7d6a96ae471bbcd7713af9cb1feeb16cf56b41) · [CoinGecko](https://www.coingecko.com/en/coins/bedrock-token) · [DEX 交易对](https://dexscreener.com/bsc/0xe2461367e562df374acf8d8a012729721ad5b486) · [DEX 交易对](https://dexscreener.com/bsc/0xf95f84e2bad9c234f93dd66614b82f9a854b452e) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0xff7d6a96ae471bbcd7713af9cb1feeb16cf56b41)

<a id="coin-128"></a>

### 128. DRV／Derive

Ethereum · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0xB1D1eae60EEA9525032a6DCb4c1CE336a1dE71BE`

流通市值 [$333.98M](https://www.coingecko.com/en/coins/derive)（CoinGecko） · 创建 [756.6 天](https://gmgn.ai/eth/token/0xb1d1eae60eea9525032a6dcb4c1ce336a1de71be)（2024-11-19 22:31 UTC，GMGN） · DEX 最大可见池 ETH $137.63K · [GMGN 报价资产 ETH，流动性 $203.75K](https://gmgn.ai/eth/token/0xb1d1eae60eea9525032a6dcb4c1ce336a1de71be)

父帖年度回报对照，列出以太坊版本。

2026-12-16 04:13:42 UTC（证据帖时间） · &#64;xanonxbt 历史比较 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:13:42 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/xanonxbt/status/2133052925614460969) · [父帖](https://x.com/i/status/2132868033819676801)

[Etherscan](https://etherscan.io/token/0xb1d1eae60eea9525032a6dcb4c1ce336a1de71be) · [GMGN](https://gmgn.ai/eth/token/0xb1d1eae60eea9525032a6dcb4c1ce336a1de71be) · [CoinGecko](https://www.coingecko.com/en/coins/derive) · [DEX 交易对](https://dexscreener.com/ethereum/0x20ae5557f7d6ce39a6e5370c331106a87a80ea5c1bec686361bde2d9f5e82631) · [DEX 交易对](https://dexscreener.com/ethereum/0xe365888210ce70d627e4dfe6b6a1d4bac77eabfb063bd0e4724595282bb1c1cc)

<a id="coin-129"></a>

### 129. GEOD／Geodnet

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `7JA5eZdCzztSfQbJvS8aVVxMFfd81Rs9VvwnocV1mKHu`

流通市值 [$139.27M](https://www.coingecko.com/en/coins/geodnet)（CoinGecko） · 来源读数有差异 · 创建 [812.2 天](https://gmgn.ai/sol/token/7JA5eZdCzztSfQbJvS8aVVxMFfd81Rs9VvwnocV1mKHu)（2024-09-25 07:43 UTC，GMGN） · DEX 最大可见池 SOL $118.04K · [GMGN 报价资产 SOL，流动性 $122.28K](https://gmgn.ai/sol/token/7JA5eZdCzztSfQbJvS8aVVxMFfd81Rs9VvwnocV1mKHu) · 链上仍有增发权限 · GMGN $55.66M / GeckoTerminal $138.45M

父帖年度回报对照，展示 Solana 版本。

2026-12-16 04:13:42 UTC（证据帖时间） · &#64;xanonxbt 历史比较 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:13:42 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/xanonxbt/status/2133052925614460969) · [父帖](https://x.com/i/status/2132868033819676801)

[Solscan](https://solscan.io/token/7JA5eZdCzztSfQbJvS8aVVxMFfd81Rs9VvwnocV1mKHu) · [GMGN](https://gmgn.ai/sol/token/7JA5eZdCzztSfQbJvS8aVVxMFfd81Rs9VvwnocV1mKHu) · [CoinGecko](https://www.coingecko.com/en/coins/geodnet) · [DEX 交易对](https://dexscreener.com/solana/4cucfhtmenjklhqbtrt5xbcfww37uskte89taerquajf) · [DEX 交易对](https://dexscreener.com/solana/3ra4pdzaz49nm6hddcnctrnecqqd93ny8ohp4t1cstcr) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/7JA5eZdCzztSfQbJvS8aVVxMFfd81Rs9VvwnocV1mKHu) · [DEX 交易对](https://dexscreener.com/solana/bkx9rshodjgku7pbhiksv3dprdlm3kwgodsfgn9cgj5d)

<a id="coin-130"></a>

### 130. RAY／Raydium

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R`

流通市值 [$283.67M](https://www.coingecko.com/en/coins/raydium)（CoinGecko） · 来源读数有差异 · 创建 [2137.3 天](https://gmgn.ai/sol/token/4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R)（2021-02-08 05:47 UTC，GMGN） · DEX 最大可见池 SOL $1.06M · [GMGN 报价资产 USDC，流动性 $5.01M](https://gmgn.ai/sol/token/4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R) · 两处深度口径或池子不同，退出能力待核 · GMGN $583.06M / GeckoTerminal $283.83M

父帖年度回报对照，未出现独立催化。

2026-12-16 04:13:42 UTC（证据帖时间） · &#64;xanonxbt 历史比较 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:13:42 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/xanonxbt/status/2133052925614460969) · [父帖](https://x.com/i/status/2132868033819676801)

[Solscan](https://solscan.io/token/4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R) · [GMGN](https://gmgn.ai/sol/token/4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R) · [CoinGecko](https://www.coingecko.com/en/coins/raydium) · [DEX 交易对](https://dexscreener.com/solana/a4z9ou6wyikgqe7k9qeyjaglppykpambv5ufpxbl1bqd) · [DEX 交易对](https://dexscreener.com/solana/8w4xfa1dmhgzpnqrwgwhnmusxgxgqpeynketmtf5yblh) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R) · [DEX 交易对](https://dexscreener.com/solana/6ummuiyobjsrhakaobjw8bvkmjtdvxaebtbt7rxwo1mg)

<a id="coin-131"></a>

### 131. MORPHO／Morpho

Ethereum · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x58D97B57BB95320F9a05dC918Aef65434969c2B2`

流通市值 [$956.39M](https://www.coingecko.com/en/coins/morpho)（CoinGecko） · 创建 [766.0 天](https://gmgn.ai/eth/token/0x58d97b57bb95320f9a05dc918aef65434969c2b2)（2024-11-10 12:51 UTC，GMGN） · DEX 最大可见池 WETH $154.41K · [GMGN 报价资产 WETH，流动性 $112.51K](https://gmgn.ai/eth/token/0x58d97b57bb95320f9a05dc918aef65434969c2b2)

父帖年度回报对照，展示以太坊版本。

2026-12-16 04:13:42 UTC（证据帖时间） · &#64;xanonxbt 历史比较 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:13:42 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/xanonxbt/status/2133052925614460969) · [父帖](https://x.com/i/status/2132868033819676801)

[Etherscan](https://etherscan.io/token/0x58d97b57bb95320f9a05dc918aef65434969c2b2) · [GMGN](https://gmgn.ai/eth/token/0x58d97b57bb95320f9a05dc918aef65434969c2b2) · [CoinGecko](https://www.coingecko.com/en/coins/morpho) · [DEX 交易对](https://dexscreener.com/ethereum/0xe28c18965ab110e9db39242566a754b7abbc425e) · [DEX 交易对](https://dexscreener.com/ethereum/0xc8219b876753a85025156b22176c2edea17aac53)

<a id="coin-132"></a>

### 132. INJ／Injective

Injective · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `本链原生币，无发行合约`

流通市值 [$474.97M](https://www.coingecko.com/en/coins/injective-protocol)（CoinGecko） · 创建 待核实

父帖年度回报对照，非本人交易表态。

2026-12-16 04:13:42 UTC（证据帖时间） · &#64;xanonxbt 历史比较 1

- &#64;xanonxbt · 回复 · 2026-12-16 04:13:42 · 早报后发布 · 历史比较 · [X 原帖](https://x.com/xanonxbt/status/2133052925614460969) · [父帖](https://x.com/i/status/2132868033819676801)

[CoinGecko](https://www.coingecko.com/en/coins/injective-protocol)

<a id="coin-133"></a>

### 133. DMR（早期版本）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `7PKApB1eZBx6wJtaHbaFbC1eWhXkXuzbBKfB5KeDpump`

流通市值 [$20.87K](https://gmgn.ai/sol/token/7PKApB1eZBx6wJtaHbaFbC1eWhXkXuzbBKfB5KeDpump)（GMGN） · 创建 [0.8 天](https://gmgn.ai/sol/token/7PKApB1eZBx6wJtaHbaFbC1eWhXkXuzbBKfB5KeDpump)（2026-12-15 18:19 UTC，GMGN） · DEX 最大可见池 SOL $8.81K · [GMGN 报价资产 SOL，流动性 $7.81K](https://gmgn.ai/sol/token/7PKApB1eZBx6wJtaHbaFbC1eWhXkXuzbBKfB5KeDpump)

复盘还涉及更早的同名合约，两版流动性和收益不可相加。

2026-12-15 23:01:56 至 2026-12-15 23:02:01 UTC（证据帖时间） · &#64;dbarobin 历史比较 2

- &#64;dbarobin · 原创 · 2026-12-15 23:01:56 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132974466397581654) · [长文正文](https://x.com/i/article/2132974279084150784) · 抓取正文含完整 CA
- &#64;dbarobin · 原创 · 2026-12-15 23:02:01 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132974487620759996) · [长文正文](https://x.com/i/article/2132974375154634752) · 抓取正文含完整 CA

[Solscan](https://solscan.io/token/7PKApB1eZBx6wJtaHbaFbC1eWhXkXuzbBKfB5KeDpump) · [GMGN](https://gmgn.ai/sol/token/7PKApB1eZBx6wJtaHbaFbC1eWhXkXuzbBKfB5KeDpump) · [DEX 交易对](https://dexscreener.com/solana/fsce1zchjwqhfp6boxqppehq7orckbyzuyhsxyc29omt) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/7PKApB1eZBx6wJtaHbaFbC1eWhXkXuzbBKfB5KeDpump)

<a id="coin-134"></a>

### 134. NCAT

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

用早期脑机接口用户与猫的故事作对照，旧币未定位。

2026-12-15 23:01:56 至 2026-12-15 23:02:01 UTC（证据帖时间） · &#64;dbarobin 历史比较 2

- &#64;dbarobin · 原创 · 2026-12-15 23:01:56 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132974466397581654) · [长文正文](https://x.com/i/article/2132974279084150784)
- &#64;dbarobin · 原创 · 2026-12-15 23:02:01 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132974487620759996) · [长文正文](https://x.com/i/article/2132974375154634752)

<a id="coin-135"></a>

### 135. Chiikawa／吉伊卡哇

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

只提及创作者和角色渊源，未确认代币。

2026-12-15 17:18:12 至 2026-12-15 18:16:58 UTC（证据帖时间） · &#64;uncleibbra 对话上下文 2

- &#64;uncleibbra · 引用 · 2026-12-15 17:18:12 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/uncleibbra/status/2132887964846059539) · [被引用帖](https://x.com/i/status/2132562532749709534)
- &#64;uncleibbra · 引用 · 2026-12-15 18:16:58 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/uncleibbra/status/2132902753164775622) · [被引用帖](https://x.com/i/status/2132330194501611542)

<a id="coin-136"></a>

### 136. REBOOT

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x6F18277E5566090Ad8Ab35e401ce9155739BFb07`

流通市值 [$62.26K](https://gmgn.ai/base/token/0x6f18277e5566090ad8ab35e401ce9155739bfb07)（GMGN） · 创建 [42.8 天](https://gmgn.ai/base/token/0x6f18277e5566090ad8ab35e401ce9155739bfb07)（2026-11-03 18:52 UTC，GMGN） · DEX 最大可见池 WETH $59.87K · [GMGN 报价资产 WETH，流动性 $5.61K](https://gmgn.ai/base/token/0x6f18277e5566090ad8ab35e401ce9155739bfb07) · 两处深度口径或池子不同，退出能力待核

同一对话中的社区项目，未确认新增合作。

2026-12-15 17:14:22 UTC（证据帖时间） · &#64;Shaco_xbt 对话上下文 1

- &#64;Shaco_xbt · 回复 · 2026-12-15 17:14:22 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/Shaco_xbt/status/2132887001120596157) · [父帖](https://x.com/i/status/2132882637098225796)

[BaseScan](https://basescan.org/token/0x6f18277e5566090ad8ab35e401ce9155739bfb07) · [GMGN](https://gmgn.ai/base/token/0x6f18277e5566090ad8ab35e401ce9155739bfb07) · [DEX 交易对](https://dexscreener.com/base/0x66586da3aea24479b77183ef74dca95eb2b28541cb92f45d273e9790a4dd464a)

<a id="coin-137"></a>

### 137. CHILLGUY／Just a chill guy

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `Df6yfrKC8kZE3KNkrHERKzAetSxbrWeniQfyJY4Jpump`

流通市值 [$6.42M](https://www.geckoterminal.com/solana/tokens/Df6yfrKC8kZE3KNkrHERKzAetSxbrWeniQfyJY4Jpump)（GeckoTerminal） · 创建 [801.5 天](https://gmgn.ai/sol/token/Df6yfrKC8kZE3KNkrHERKzAetSxbrWeniQfyJY4Jpump)（2024-10-06 00:31 UTC，GMGN） · DEX 最大可见池 SOL $767.80K · [GMGN 报价资产 SOL，流动性 $768.07K](https://gmgn.ai/sol/token/Df6yfrKC8kZE3KNkrHERKzAetSxbrWeniQfyJY4Jpump)

发帖者把 JokeBear 和过往表情包币作对照。

2026-12-15 17:14:07 UTC（证据帖时间） · &#64;uncleibbra 对话上下文 1

- &#64;uncleibbra · 引用 · 2026-12-15 17:14:07 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/uncleibbra/status/2132886937145164121) · [被引用帖](https://x.com/i/status/2132330194501611542)

[Solscan](https://solscan.io/token/Df6yfrKC8kZE3KNkrHERKzAetSxbrWeniQfyJY4Jpump) · [GMGN](https://gmgn.ai/sol/token/Df6yfrKC8kZE3KNkrHERKzAetSxbrWeniQfyJY4Jpump) · [CoinGecko](https://www.coingecko.com/en/coins/chill-guy) · [DEX 交易对](https://dexscreener.com/solana/93tjgwff5ac5thymi8c4wejvvqq4tumemuyw1leyz7bu) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/Df6yfrKC8kZE3KNkrHERKzAetSxbrWeniQfyJY4Jpump)

<a id="coin-138"></a>

### 138. Milady（NFT）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

社区称谓或头像系列线索，未明确指向可交易代币。

2026-12-15 16:29:13 UTC（证据帖时间） · &#64;Shaco_xbt 对话上下文 1

- &#64;Shaco_xbt · 原创 · 2026-12-15 16:29:13 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/Shaco_xbt/status/2132875636674830432)

<a id="coin-139"></a>

### 139. oOPENAI

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `0xd25b3D6DEB9332BB5951C0318d9f357B1F0DEF71`

流通市值 [$256.21K](https://gmgn.ai/bsc/token/0xd25b3d6deb9332bb5951c0318d9f357b1f0def71)（GMGN） · 创建 [30.1 天](https://gmgn.ai/bsc/token/0xd25b3d6deb9332bb5951c0318d9f357b1f0def71)（2026-11-16 11:52 UTC，GMGN） · DEX 最大可见池 USDT $679.65 · [GMGN 报价资产 U，流动性 $85.09K](https://gmgn.ai/bsc/token/0xd25b3d6deb9332bb5951c0318d9f357b1f0def71) · 两处深度口径或池子不同，退出能力待核

作为 FROGE 的报价资产被提及，不能据此推定持有公司股票。

2026-12-15 13:47:43 至 2026-12-15 15:51:30 UTC（证据帖时间） · &#64;run1ooooo1 底池报价资产 1 ／ &#64;A8_Pedro 底池报价资产 1

- &#64;run1ooooo1 · 回复 · 2026-12-15 13:47:43 · 早报已收 · 底池报价资产 · [X 原帖](https://x.com/run1ooooo1/status/2132834996239085606) · [父帖](https://x.com/i/status/2132834740751487345) · [上一级对话](https://x.com/i/status/2132829480708366734)
- &#64;A8_Pedro · 回复 · 2026-12-15 15:51:30 · 早报已收 · 底池报价资产 · [X 原帖](https://x.com/A8_Pedro/status/2132866146533806332) · [父帖](https://x.com/i/status/2132847981372363121) · [父帖所引](https://x.com/i/status/2132832341529907695)

[BscScan](https://bscscan.com/token/0xd25b3d6deb9332bb5951c0318d9f357b1f0def71) · [GMGN](https://gmgn.ai/bsc/token/0xd25b3d6deb9332bb5951c0318d9f357b1f0def71) · [DEX 交易对](https://dexscreener.com/bsc/0x33352e3700752813edbe38ff98bd18f53907ffff:4meme) · [DEX 交易对](https://dexscreener.com/bsc/0xe09a8a12bb79a926862396cbd3b9c105b2642f88da9502a1875c1b483f098e71) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0xd25b3d6deb9332bb5951c0318d9f357b1f0def71)

<a id="coin-140"></a>

### 140. BIRDS

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

欧元纸币鸟类图案的拟议 ticker，不能据此认定已有官方代币。

2026-12-15 15:11:19 UTC（证据帖时间） · &#64;uncleibbra 对话上下文 1

- &#64;uncleibbra · 转发线索 · 2026-12-15 15:11:19（被转发原帖时间） · 早报已收 · 对话上下文 · [X 原帖](https://x.com/wikiesqueletos/status/2132856034557399057)

<a id="coin-141"></a>

### 141. mfer／mfers

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

可能是 NFT 身份或社区俚语，不能指向唯一同名币。

2026-12-15 14:52:09 UTC（证据帖时间） · &#64;atzebase 对话上下文 1

- &#64;atzebase · 引用 · 2026-12-15 14:52:09 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/atzebase/status/2132851207811052019) · [被引用帖](https://x.com/i/status/1842613785523114453)

<a id="coin-142"></a>

### 142. 屎壳郎／Scarab

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x792A8226cFBA102A5262Fc4C5f31b1Aa47Fe7777`

流通市值 [$674.90K](https://gmgn.ai/bsc/token/0x792a8226cfba102a5262fc4c5f31b1aa47fe7777)（GMGN） · 创建 [8.6 天](https://gmgn.ai/bsc/token/0x792a8226cfba102a5262fc4c5f31b1aa47fe7777)（2026-12-08 00:00 UTC，GMGN） · DEX 最大可见池 WBNB $70.57K · [GMGN 报价资产 WBNB，流动性 $70.46K](https://gmgn.ai/bsc/token/0x792a8226cfba102a5262fc4c5f31b1aa47fe7777)

父帖链接指向 Flap 应用页，讨论自动做市和税收入池，未核实托底效果。

2026-12-15 14:44:53 UTC（证据帖时间） · &#64;xanonxbt 对话上下文 1

- &#64;xanonxbt · 回复 · 2026-12-15 14:44:53 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/xanonxbt/status/2132849380961219071) · [父帖](https://x.com/i/status/2132849143441920355)

[BscScan](https://bscscan.com/token/0x792a8226cfba102a5262fc4c5f31b1aa47fe7777) · [GMGN](https://gmgn.ai/bsc/token/0x792a8226cfba102a5262fc4c5f31b1aa47fe7777) · [DEX 交易对](https://dexscreener.com/bsc/0x721548d23f766a38800dd147e5289327cc6f825a) · [DEX 交易对](https://dexscreener.com/bsc/0x5b58a2f7550800be75ded1239b8f26f2fa65ec6c80b7d78a67da68e65014e083) · [项目资料](https://flap.sh/apps/scarab) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x792a8226cfba102a5262fc4c5f31b1aa47fe7777)

<a id="coin-143"></a>

### 143. 羴／三羊开泰

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x9741624466793a8F271e6ef4092b37C2E2E97777`

流通市值 [$7.10K](https://gmgn.ai/bsc/token/0x9741624466793a8f271e6ef4092b37c2e2e97777)（GMGN） · 创建 [3.3 天](https://gmgn.ai/bsc/token/0x9741624466793a8f271e6ef4092b37c2e2e97777)（2026-12-13 06:19 UTC，GMGN） · DEX 最大可见池 FXIon $10.31K · [GMGN 报价资产 FXIon，流动性 $3.52K](https://gmgn.ai/bsc/token/0x9741624466793a8f271e6ef4092b37c2e2e97777) · 两处深度口径或池子不同，退出能力待核

父帖同时出现两个羊主题合约，切勿混用。

2026-12-15 14:30:10 UTC（证据帖时间） · &#64;run1ooooo1 对话上下文 1

- &#64;run1ooooo1 · 回复 · 2026-12-15 14:30:10 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2132845676577059170) · [父帖](https://x.com/i/status/2132845068512035329) · [上一级对话](https://x.com/i/status/2132844309124895122)

[BscScan](https://bscscan.com/token/0x9741624466793a8f271e6ef4092b37c2e2e97777) · [GMGN](https://gmgn.ai/bsc/token/0x9741624466793a8f271e6ef4092b37c2e2e97777) · [DEX 交易对](https://dexscreener.com/bsc/0x6849eb899f962ed029579297f6577d08eba9d758) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x9741624466793a8f271e6ef4092b37c2e2e97777)

<a id="coin-144"></a>

### 144. 羴／绵绵吉祥喜气羊羊

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x6750A5D96fd46FeB7F2F9d2f0ea20E25b95b7777`

流通市值 [$5.65K](https://gmgn.ai/bsc/token/0x6750a5d96fd46feb7f2f9d2f0ea20e25b95b7777)（GMGN） · 创建 [1.0 天](https://gmgn.ai/bsc/token/0x6750a5d96fd46feb7f2f9d2f0ea20e25b95b7777)（2026-12-15 12:55 UTC，GMGN） · DEX 最大可见池 FXIon $9.22K · [GMGN 报价资产 FXIon，流动性 $2.42K](https://gmgn.ai/bsc/token/0x6750a5d96fd46feb7f2f9d2f0ea20e25b95b7777) · 两处深度口径或池子不同，退出能力待核 · 流动性偏薄，报价易波动

吉祥物相关回复的另一只羊，同名梗需按地址辨别。

2026-12-15 14:30:10 UTC（证据帖时间） · &#64;run1ooooo1 对话上下文 1

- &#64;run1ooooo1 · 回复 · 2026-12-15 14:30:10 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/run1ooooo1/status/2132845676577059170) · [父帖](https://x.com/i/status/2132845068512035329) · [上一级对话](https://x.com/i/status/2132844309124895122)

[BscScan](https://bscscan.com/token/0x6750a5d96fd46feb7f2f9d2f0ea20e25b95b7777) · [GMGN](https://gmgn.ai/bsc/token/0x6750a5d96fd46feb7f2f9d2f0ea20e25b95b7777) · [DEX 交易对](https://dexscreener.com/bsc/0x1db16f97f64a67abb49d4c5d95a53294f8d7cd2c) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x6750a5d96fd46feb7f2f9d2f0ea20e25b95b7777)

<a id="coin-145"></a>

### 145. BUNKER／MOLT BUNKER

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0xCe16Ef461d88256D2D80DFD31F0D9E7a9fD59213`

流通市值 [$191.50K](https://www.coingecko.com/en/coins/molt-bunker)（CoinGecko） · 创建 [318.3 天](https://gmgn.ai/base/token/0xce16ef461d88256d2d80dfd31f0d9e7a9fd59213)（2026-02-01 05:18 UTC，GMGN） · DEX 最大可见池 WETH $87.32K · [GMGN 报价资产 WETH，流动性 $74.24K](https://gmgn.ai/base/token/0xce16ef461d88256d2d80dfd31f0d9e7a9fd59213)

父帖以交易量比较 Base 代理币热度。

2026-12-15 14:08:44 UTC（证据帖时间） · &#64;Shaco_xbt 对话上下文 1

- &#64;Shaco_xbt · 回复 · 2026-12-15 14:08:44 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/Shaco_xbt/status/2132840283071230272) · [父帖](https://x.com/i/status/2132802600882094154)

[BaseScan](https://basescan.org/token/0xce16ef461d88256d2d80dfd31f0d9e7a9fd59213) · [GMGN](https://gmgn.ai/base/token/0xce16ef461d88256d2d80dfd31f0d9e7a9fd59213) · [CoinGecko](https://www.coingecko.com/en/coins/molt-bunker) · [DEX 交易对](https://dexscreener.com/base/0x22d0b6e5b2bfa4a1bb4567114a448fe3cbfb7ba1baa79c8d974464de7e4854b3) · [DEX 交易对](https://dexscreener.com/base/0x99e309f9e93a7d80f22ca79bc426e5cb5eee368b67ac61c5ee48ac5baa0b8e85)

<a id="coin-146"></a>

### 146. MOLT／Moltbook

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0xB695559b26BB2c9703ef1935c37AeaE9526bab07`

流通市值 [$100.19K](https://gmgn.ai/base/token/0xb695559b26bb2c9703ef1935c37aeae9526bab07)（GMGN） · 创建 [321.8 天](https://gmgn.ai/base/token/0xb695559b26bb2c9703ef1935c37aeae9526bab07)（2026-01-28 17:21 UTC，GMGN） · DEX 最大可见池 WETH $60.35K · [GMGN 报价资产 WETH，流动性 $47.13K](https://gmgn.ai/base/token/0xb695559b26bb2c9703ef1935c37aeae9526bab07)

父帖列举的 Base 代理币，与 Solana 的 MOLT 分列。

2026-12-15 14:08:44 UTC（证据帖时间） · &#64;Shaco_xbt 对话上下文 1

- &#64;Shaco_xbt · 回复 · 2026-12-15 14:08:44 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/Shaco_xbt/status/2132840283071230272) · [父帖](https://x.com/i/status/2132802600882094154)

[BaseScan](https://basescan.org/token/0xb695559b26bb2c9703ef1935c37aeae9526bab07) · [GMGN](https://gmgn.ai/base/token/0xb695559b26bb2c9703ef1935c37aeae9526bab07) · [CoinGecko](https://www.coingecko.com/en/coins/moltbook) · [DEX 交易对](https://dexscreener.com/base/0x15f351bf1637b43d70631ba95fb9bbb1ff21761c29b034c1b380aecb922464dd) · [DEX 交易对](https://dexscreener.com/base/0x6f3a1b2054d091b5c14ea8c720142c9ebc4387c1)

<a id="coin-147"></a>

### 147. CLAWD／clawd.atg.eth

Base · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x9f86dB9fc6f7c9408e8Fda3Ff8ce4e78ac7a6b07`

流通市值 [$243.56K](https://www.coingecko.com/en/coins/clawd-atg-eth)（CoinGecko） · 创建 [323.7 天](https://gmgn.ai/base/token/0x9f86db9fc6f7c9408e8fda3ff8ce4e78ac7a6b07)（2026-01-26 21:48 UTC，GMGN） · DEX 最大可见池 WETH $104.22K · [GMGN 报价资产 WETH，流动性 $91.59K](https://gmgn.ai/base/token/0x9f86db9fc6f7c9408e8fda3ff8ce4e78ac7a6b07)

引用的 Base 代理生态成交案例。

2026-12-15 14:08:44 UTC（证据帖时间） · &#64;Shaco_xbt 对话上下文 1

- &#64;Shaco_xbt · 回复 · 2026-12-15 14:08:44 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/Shaco_xbt/status/2132840283071230272) · [父帖](https://x.com/i/status/2132802600882094154)

[BaseScan](https://basescan.org/token/0x9f86db9fc6f7c9408e8fda3ff8ce4e78ac7a6b07) · [GMGN](https://gmgn.ai/base/token/0x9f86db9fc6f7c9408e8fda3ff8ce4e78ac7a6b07) · [CoinGecko](https://www.coingecko.com/en/coins/clawd-atg-eth) · [DEX 交易对](https://dexscreener.com/base/0x9fd58e73d8047cb14ac540acd141d3fc1a41fb6252d674b730faf62fe24aa8ce) · [DEX 交易对](https://dexscreener.com/base/0xcd55381a53da35ab1d7bc5e3fe5f76cac976fac3)

<a id="coin-148"></a>

### 148. LUCI

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `r8RGDh3Seubp9cZwj45mVXwCqGkmswKFEcVHcbnpump`

流通市值 [$5.52K](https://gmgn.ai/sol/token/r8RGDh3Seubp9cZwj45mVXwCqGkmswKFEcVHcbnpump)（GMGN） · 创建 [1.4 天](https://gmgn.ai/sol/token/r8RGDh3Seubp9cZwj45mVXwCqGkmswKFEcVHcbnpump)（2026-12-15 04:57 UTC，GMGN） · DEX 最大可见池 SOL $4.27K · [GMGN 报价资产 SOL，流动性 $3.30K](https://gmgn.ai/sol/token/r8RGDh3Seubp9cZwj45mVXwCqGkmswKFEcVHcbnpump)

AI 艺术家与创作者分费叙事，同时有人排查钱包分布，收益榜不等于实盘收益。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

[Solscan](https://solscan.io/token/r8RGDh3Seubp9cZwj45mVXwCqGkmswKFEcVHcbnpump) · [GMGN](https://gmgn.ai/sol/token/r8RGDh3Seubp9cZwj45mVXwCqGkmswKFEcVHcbnpump) · [DEX 交易对](https://dexscreener.com/solana/8q4s2vbjrrqykdhvycqkpw6xu8kydoy7hcn6bnwkjot4) · [DEX 交易对](https://dexscreener.com/solana/2saer5smfkrc2e4f3rht73eamwz3slfmzpwua1njtcyh) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/r8RGDh3Seubp9cZwj45mVXwCqGkmswKFEcVHcbnpump)

<a id="coin-149"></a>

### 149. BDOG／Anonymous Dog

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH`

流通市值 [$11.71K](https://gmgn.ai/sol/token/Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH)（GMGN） · 创建 [1.9 天](https://gmgn.ai/sol/token/Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH)（2026-12-14 15:12 UTC，GMGN） · DEX 最大可见池 WBTC $8.46K · [GMGN 报价资产 WBTC，流动性 $6.78K](https://gmgn.ai/sol/token/Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH)

匿名狗与比特币符文叙事，地址后缀本身无法证明跨链资产兑付。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

[Solscan](https://solscan.io/token/Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH) · [GMGN](https://gmgn.ai/sol/token/Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH) · [DEX 交易对](https://dexscreener.com/solana/37s7buoxfucbkxhbuvakmqshbefwr89prkguytrrnb1b) · [Etchy 接口](https://api.etchy.fun/api/coins/Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/Ft6GmRyPbmxEY5hmsGzXdrm4iB2AQXTmEMDoDD7QETCH)

<a id="coin-150"></a>

### 150. HAMX（同名记录）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

同一战报的三组起点和高点不同，不能确定有几个合约，也不能把所有倍数合并。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-151"></a>

### 151. SKYNET

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `2s9ycNwMgVCB4SWtXmTu14w1ospd88MVYZdHLVEHLdVC`

流通市值 [$1.29M](https://gmgn.ai/sol/token/2s9ycNwMgVCB4SWtXmTu14w1ospd88MVYZdHLVEHLdVC)（GMGN） · 创建 [97.9 天](https://gmgn.ai/sol/token/2s9ycNwMgVCB4SWtXmTu14w1ospd88MVYZdHLVEHLdVC)（2026-09-09 15:18 UTC，GMGN） · DEX 最大可见池 ANTHROPIC $120.47K · [GMGN 报价资产 ANTHROPIC，流动性 $118.93K](https://gmgn.ai/sol/token/2s9ycNwMgVCB4SWtXmTu14w1ospd88MVYZdHLVEHLdVC)

借终结者讲 AI 失控，也用作其他 AI 梗的历史参照。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

[Solscan](https://solscan.io/token/2s9ycNwMgVCB4SWtXmTu14w1ospd88MVYZdHLVEHLdVC) · [GMGN](https://gmgn.ai/sol/token/2s9ycNwMgVCB4SWtXmTu14w1ospd88MVYZdHLVEHLdVC) · [DEX 交易对](https://dexscreener.com/solana/fvgtd1d9b14pru6siqvpahtap1qmdkjthzgk6abou5r9) · [DEX 交易对](https://dexscreener.com/solana/ewhjzam3t89x8d8wuj5wrp1tmw8cbfjuysf837ebd5wo) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/2s9ycNwMgVCB4SWtXmTu14w1ospd88MVYZdHLVEHLdVC)

<a id="coin-152"></a>

### 152. Skydive

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `BecvMtA2jh7W5NPqQQgM1PtpT6J9CXSknqgJ5T4cRCbX`

流通市值 [$37.16K](https://gmgn.ai/sol/token/BecvMtA2jh7W5NPqQQgM1PtpT6J9CXSknqgJ5T4cRCbX)（GMGN） · 创建 [1.8 天](https://gmgn.ai/sol/token/BecvMtA2jh7W5NPqQQgM1PtpT6J9CXSknqgJ5T4cRCbX)（2026-12-14 19:09 UTC，GMGN） · [GMGN 报价资产 OPENAI，流动性 $14.18K](https://gmgn.ai/sol/token/BecvMtA2jh7W5NPqQQgM1PtpT6J9CXSknqgJ5T4cRCbX)

小型项目被跟踪筹码和历史涨幅，注意与开源替代品 Freefall 区分。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

[Solscan](https://solscan.io/token/BecvMtA2jh7W5NPqQQgM1PtpT6J9CXSknqgJ5T4cRCbX) · [GMGN](https://gmgn.ai/sol/token/BecvMtA2jh7W5NPqQQgM1PtpT6J9CXSknqgJ5T4cRCbX) · [DEX 交易对](https://dexscreener.com/solana/5nvolvyvse4krrblr9vehvnojytuqzej6wjonvv7z7q4) · [DEX 交易对](https://dexscreener.com/solana/7lb7sfdmkjkgecptnqb4j58rqown4fuemjxwuado8qtb) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/BecvMtA2jh7W5NPqQQgM1PtpT6J9CXSknqgJ5T4cRCbX)

<a id="coin-153"></a>

### 153. 2040 Hub（会员 NFT）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

社群会员铸造与战报，收益宣传存在样本选择偏差。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-154"></a>

### 154. CSC／CryptoScamCoin

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `4Grbb8nHgJQytMp4HQGSHEFH3CUfYboenWC5jiX4STNK`

流通市值 [$24.77K](https://gmgn.ai/sol/token/4Grbb8nHgJQytMp4HQGSHEFH3CUfYboenWC5jiX4STNK)（GMGN） · 创建 [1.5 天](https://gmgn.ai/sol/token/4Grbb8nHgJQytMp4HQGSHEFH3CUfYboenWC5jiX4STNK)（2026-12-15 02:11 UTC，GMGN） · DEX 最大可见池 ANT $10.68K · [GMGN 报价资产 ANT，流动性 $10.68K](https://gmgn.ai/sol/token/4Grbb8nHgJQytMp4HQGSHEFH3CUfYboenWC5jiX4STNK)

AI 实验记录中的虚构代币被用作社区梗，发帖者对发行方说法不一致，没有证据证明 Anthropic 官方发币。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

[Solscan](https://solscan.io/token/4Grbb8nHgJQytMp4HQGSHEFH3CUfYboenWC5jiX4STNK) · [GMGN](https://gmgn.ai/sol/token/4Grbb8nHgJQytMp4HQGSHEFH3CUfYboenWC5jiX4STNK) · [DEX 交易对](https://dexscreener.com/solana/daek6i7k7ftopjplol3jw3vmwhycgch1yaz2pgbhtv9s) · [DEX 交易对](https://dexscreener.com/solana/3gai7atymn6fg254dlwc1ja3sru5w6gwxncx5symj9dh) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/4Grbb8nHgJQytMp4HQGSHEFH3CUfYboenWC5jiX4STNK)

<a id="coin-155"></a>

### 155. DOLLAR

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

2040 Hub 收益记录无可唯一对应的合约。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-156"></a>

### 156. DEFIB

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

收益复盘只见名称，无法确定链及版本。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-157"></a>

### 157. NFA

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

被列为捕获的信号，非一般免责声明。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-158"></a>

### 158. TETSUO

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

收益战报未贴具体合约，不确认与同名开发者的关系。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-159"></a>

### 159. TRENCHES

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

信号榜同名项目较多，无法据此认定合约。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-160"></a>

### 160. STEVE（战报版本未定）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

两组数据未注明地址，不并入 Bags 同名币。

2026-12-15 14:05:06 UTC（证据帖时间） · &#64;dbarobin 历史比较 1

- &#64;dbarobin · 原创 · 2026-12-15 14:05:06 · 早报已收 · 历史比较 · [X 原帖](https://x.com/dbarobin/status/2132839369543393301)

<a id="coin-161"></a>

### 161. GOAT（黄羊）

BNB Chain · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `0x6BbCaf6Df66bF3d2103006F9cC97532B837e7777`

流通市值 [$105.99K](https://gmgn.ai/bsc/token/0x6bbcaf6df66bf3d2103006f9cc97532b837e7777)（GMGN） · 创建 [1.0 天](https://gmgn.ai/bsc/token/0x6bbcaf6df66bf3d2103006f9cc97532b837e7777)（2026-12-15 13:13 UTC，GMGN） · DEX 最大可见池 WBNB $25.23K · [GMGN 报价资产 WBNB，流动性 $25.22K](https://gmgn.ai/bsc/token/0x6bbcaf6df66bf3d2103006f9cc97532b837e7777)

围绕交易记录的对话背景，非同名其他链资产。

2026-12-15 13:40:05 UTC（证据帖时间） · &#64;jadedev888 对话上下文 1

- &#64;jadedev888 · 回复 · 2026-12-15 13:40:05 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/jadedev888/status/2132833074362900904) · [父帖](https://x.com/i/status/2132832765397921920) · [父帖所引](https://x.com/i/status/2120842038719438978) · [上一级对话](https://x.com/i/status/2132831278341001524)

[BscScan](https://bscscan.com/token/0x6bbcaf6df66bf3d2103006f9cc97532b837e7777) · [GMGN](https://gmgn.ai/bsc/token/0x6bbcaf6df66bf3d2103006f9cc97532b837e7777) · [DEX 交易对](https://dexscreener.com/bsc/0xd2fffd0d71a14f4294a7aefcf9fd5649628bb8e9) · [GeckoTerminal](https://www.geckoterminal.com/bsc/tokens/0x6bbcaf6df66bf3d2103006f9cc97532b837e7777)

<a id="coin-162"></a>

### 162. KESTREL（浏览器同名）

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `6oHYDbrWRRtBhLTLLibJmPXfek9dGzdCgzfDB4xYpump`

流通市值 [$10.56K](https://gmgn.ai/sol/token/6oHYDbrWRRtBhLTLLibJmPXfek9dGzdCgzfDB4xYpump)（GMGN） · 创建 [99.8 天](https://gmgn.ai/sol/token/6oHYDbrWRRtBhLTLLibJmPXfek9dGzdCgzfDB4xYpump)（2026-09-07 18:41 UTC，GMGN） · DEX 最大可见池 SOL $5.82K · [GMGN 报价资产 SOL，流动性 $4.90K](https://gmgn.ai/sol/token/6oHYDbrWRRtBhLTLLibJmPXfek9dGzdCgzfDB4xYpump)

文章提示 X 标签可能指向浏览器币，不能把前者的技术进展归给这个地址。

2026-12-15 13:24:12 至 2026-12-15 13:24:16 UTC（证据帖时间） · &#64;dbarobin 对话上下文 2

- &#64;dbarobin · 原创 · 2026-12-15 13:24:12 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2132829074586218634) · [长文正文](https://x.com/i/article/2132828914884243457)
- &#64;dbarobin · 原创 · 2026-12-15 13:24:16 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2132829093108617395) · [长文正文](https://x.com/i/article/2132828988553003009)

[Solscan](https://solscan.io/token/6oHYDbrWRRtBhLTLLibJmPXfek9dGzdCgzfDB4xYpump) · [GMGN](https://gmgn.ai/sol/token/6oHYDbrWRRtBhLTLLibJmPXfek9dGzdCgzfDB4xYpump) · [DEX 交易对](https://dexscreener.com/solana/6nbgubppxdnqxqk92vwxvtwtzqkhgawtrsjk1iqhmnoy) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/6oHYDbrWRRtBhLTLLibJmPXfek9dGzdCgzfDB4xYpump)

<a id="coin-163"></a>

### 163. DRKT／DAREKATO

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 2 条上下文或截图线索

**CA** `F9b1WdM5vBivjay9rJDeea3hWpiuZrncqVyPRiVDpump`

流通市值 [$67.76K](https://www.geckoterminal.com/solana/tokens/F9b1WdM5vBivjay9rJDeea3hWpiuZrncqVyPRiVDpump)（GeckoTerminal） · 创建 [1.7 天](https://gmgn.ai/sol/token/F9b1WdM5vBivjay9rJDeea3hWpiuZrncqVyPRiVDpump)（2026-12-14 20:10 UTC，GMGN） · DEX 最大可见池 SOL $17.67K · [GMGN 报价资产 SOL，流动性 $16.84K](https://gmgn.ai/sol/token/F9b1WdM5vBivjay9rJDeea3hWpiuZrncqVyPRiVDpump)

日语随机聊天产品承接 TWO 题材，垃圾流量和网站更新是近期验证点。

2026-12-15 13:24:12 至 2026-12-15 13:24:16 UTC（证据帖时间） · &#64;dbarobin 对话上下文 2

- &#64;dbarobin · 原创 · 2026-12-15 13:24:12 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2132829074586218634) · [长文正文](https://x.com/i/article/2132828914884243457)
- &#64;dbarobin · 原创 · 2026-12-15 13:24:16 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2132829093108617395) · [长文正文](https://x.com/i/article/2132828988553003009)

[Solscan](https://solscan.io/token/F9b1WdM5vBivjay9rJDeea3hWpiuZrncqVyPRiVDpump) · [GMGN](https://gmgn.ai/sol/token/F9b1WdM5vBivjay9rJDeea3hWpiuZrncqVyPRiVDpump) · [DEX 交易对](https://dexscreener.com/solana/3vfynymmrmssbmzk6viweprq356v9wfxwhcdjuih2f67) · [DEX 交易对](https://dexscreener.com/solana/4ysrkypsdqzvxxaqgy4z2pvcz2wmstyhh2bqkoysrfyj) · [项目资料](https://darekato.pengu.info) · [补充原帖](https://x.com/penguin_expo/status/2132757592992797064) · [补充原帖](https://x.com/penguin_expo/status/2133019287879110661) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/F9b1WdM5vBivjay9rJDeea3hWpiuZrncqVyPRiVDpump)

<a id="coin-164"></a>

### 164. RUNE（小盘同名币）

未定 · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `CA待核实`

流通市值 待核实 · 创建 待核实

作者分享止损经历，配图没有给出合约，不套用 THORChain 行情。

2026-12-15 13:21:07 UTC（证据帖时间） · &#64;dbarobin 对话上下文 1

- &#64;dbarobin · 回复 · 2026-12-15 13:21:07 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2132828300464783670) · [父帖](https://x.com/i/status/2132827305248722953) · [上一级对话](https://x.com/i/status/2132823101260108180)

<a id="coin-165"></a>

### 165. MARKET

Solana · 0 个账号本人参与 / 0 条帖 · 近 6 小时 0 条 · 本轮新见 0 条本人帖 · 1 条上下文或截图线索

**CA** `7ZyYXGe5UNdzbGoTb6w1o4YDwYeQEEq7fgswpqG9Rc39`

流通市值 [$1.85K](https://gmgn.ai/sol/token/7ZyYXGe5UNdzbGoTb6w1o4YDwYeQEEq7fgswpqG9Rc39)（GMGN） · 创建 [2.6 天](https://gmgn.ai/sol/token/7ZyYXGe5UNdzbGoTb6w1o4YDwYeQEEq7fgswpqG9Rc39)（2026-12-13 21:58 UTC，GMGN） · DEX 最大可见池 STONK $2.86K · [GMGN 报价资产 STONK，流动性 $2.65K](https://gmgn.ai/sol/token/7ZyYXGe5UNdzbGoTb6w1o4YDwYeQEEq7fgswpqG9Rc39)

父帖的历史对照，不能作为新买入解读。

2026-12-15 13:21:07 UTC（证据帖时间） · &#64;dbarobin 对话上下文 1

- &#64;dbarobin · 回复 · 2026-12-15 13:21:07 · 早报已收 · 对话上下文 · [X 原帖](https://x.com/dbarobin/status/2132828300464783670) · [父帖](https://x.com/i/status/2132827305248722953) · [上一级对话](https://x.com/i/status/2132823101260108180)

[Solscan](https://solscan.io/token/7ZyYXGe5UNdzbGoTb6w1o4YDwYeQEEq7fgswpqG9Rc39) · [GMGN](https://gmgn.ai/sol/token/7ZyYXGe5UNdzbGoTb6w1o4YDwYeQEEq7fgswpqG9Rc39) · [DEX 交易对](https://dexscreener.com/solana/azzpslk4fxqfiqabvbwtifokxvabz6ofprdk6avzkqu) · [GeckoTerminal](https://www.geckoterminal.com/solana/tokens/7ZyYXGe5UNdzbGoTb6w1o4YDwYeQEEq7fgswpqG9Rc39)

<a id="audit"></a>

## 60 个账号逐一覆盖审计

「三站各三页」指 Teapawt、Nitter.gq、Nitter.cf 的主页、回复、转发入口均有可读记录。加号后是其他可解析入口数量。额外页为成功打开的后续分页。旧转发一栏仅表示看到了原帖时间早于本窗口的转发记录，无法确定转发时间。最新可见本人帖限截止前。本次访问中，所有账号的 X 主页、回复、实时搜索均返回 403。嵌入接口 30 次返回 200、30 次返回 429，没有新增可核原帖。各副本可能共享缓存，出现延迟、分页缺失及漏帖。查无记录无法说明未发帖。&#64;Ash_RS9 的主副本接口均返回 404，四种内容都未能检查。

| 序号 | 账号 | 覆盖状态 | 原创 | 回复 | 引用 | 转发线索 | 额外页 | 旧原帖转发 | 最新可见本人帖 UTC | 可读副本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [&#64;xsol9e](https://x.com/xsol9e) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-07-27 08:04:31](https://x.com/xsol9e/status/2081651936928088528) | 三站各三页＋2 |
| 2 | [&#64;degentymo](https://x.com/degentymo) | 检出本人发帖 | 0 | 12 | 1 | 0 | 0 | 20 | [2026-12-16 11:29:48](https://x.com/degentymo/status/2133162672636182602) | 三站各三页 |
| 3 | [&#64;OnChainChef67](https://x.com/OnChainChef67) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 3 | 2 | [2026-12-12 16:30:39](https://x.com/OnChainChef67/status/2131788834668986870) | 三站各三页 |
| 4 | [&#64;HanPGL](https://x.com/HanPGL) | 检出本人发帖 | 2 | 10 | 1 | 4 | 3 | 17 | [2026-12-16 11:43:48](https://x.com/HanPGL/status/2133166198468567403) | 三站各三页 |
| 5 | [&#64;atzebase](https://x.com/atzebase) | 检出本人发帖 | 1 | 5 | 4 | 1 | 0 | 19 | [2026-12-16 11:54:01](https://x.com/atzebase/status/2133168769816047955) | 三站各三页 |
| 6 | [&#64;feibo03](https://x.com/feibo03) | 检出本人发帖 | 1 | 9 | 1 | 0 | 0 | 20 | [2026-12-16 12:55:23](https://x.com/feibo03/status/2133184212606030241) | 三站各三页＋2 |
| 7 | [&#64;_notyeti](https://x.com/_notyeti) | 检出本人发帖 | 3 | 2 | 1 | 0 | 0 | 20 | [2026-12-15 23:00:13](https://x.com/_notyeti/status/2132974036204327013) | 三站各三页＋1 |
| 8 | [&#64;xanonxbt](https://x.com/xanonxbt) | 检出本人发帖 | 0 | 29 | 1 | 1 | 6 | 19 | [2026-12-16 12:58:53](https://x.com/xanonxbt/status/2133185094986957027) | 三站各三页 |
| 9 | [&#64;Hyper_HL](https://x.com/Hyper_HL) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 16 | [2026-10-27 04:10:12](https://x.com/Hyper_HL/status/2114932652197486904) | 三站各三页 |
| 10 | [&#64;YangLuo3551](https://x.com/YangLuo3551) | 检出本人发帖 | 0 | 1 | 0 | 0 | 0 | 20 | [2026-12-16 12:19:45](https://x.com/YangLuo3551/status/2133175245687415240) | 三站各三页＋2 |
| 11 | [&#64;A9Less](https://x.com/A9Less) | 检出本人发帖 | 0 | 1 | 0 | 0 | 0 | 20 | [2026-12-16 04:25:52](https://x.com/A9Less/status/2133055989209600312) | 三站各三页 |
| 12 | [&#64;kingofgoldendog](https://x.com/kingofgoldendog) | 检出本人发帖 | 0 | 1 | 0 | 0 | 0 | 20 | [2026-12-16 09:28:15](https://x.com/kingofgoldendog/status/2133132086295109936) | 三站各三页 |
| 13 | [&#64;MEADGod](https://x.com/MEADGod) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-11 18:00:48](https://x.com/MEADGod/status/2131449132103434679) | 三站各三页＋2 |
| 14 | [&#64;Shaco_xbt](https://x.com/Shaco_xbt) | 检出本人发帖 | 2 | 6 | 1 | 0 | 0 | 20 | [2026-12-16 03:11:19](https://x.com/Shaco_xbt/status/2133037225990598969) | 三站各三页＋1 |
| 15 | [&#64;A8_Pedro](https://x.com/A8_Pedro) | 检出本人发帖 | 0 | 1 | 0 | 1 | 0 | 19 | [2026-12-15 15:51:30](https://x.com/A8_Pedro/status/2132866146533806332) | 三站各三页＋1 |
| 16 | [&#64;anh_to_mi](https://x.com/anh_to_mi) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-11-05 07:41:52](https://x.com/anh_to_mi/status/2118247408954155227) | 三站各三页 |
| 17 | [&#64;LacosteTN26](https://x.com/LacosteTN26) | 检出本人发帖 | 1 | 8 | 0 | 1 | 0 | 19 | [2026-12-16 07:58:29](https://x.com/LacosteTN26/status/2133109496671293465) | 三站各三页＋1 |
| 18 | [&#64;JITUI_Bnb](https://x.com/JITUI_Bnb) | 检出本人发帖 | 0 | 2 | 0 | 0 | 0 | 20 | [2026-12-16 10:05:38](https://x.com/JITUI_Bnb/status/2133141492130840964) | 三站各三页＋2 |
| 19 | [&#64;sadd_asd77675](https://x.com/sadd_asd77675) | 检出本人发帖 | 0 | 3 | 0 | 0 | 0 | 19 | [2026-12-16 12:44:54](https://x.com/sadd_asd77675/status/2133181574950891755) | 三站各三页＋1 |
| 20 | [&#64;xbtDLN](https://x.com/xbtDLN) | 检出本人发帖 | 3 | 4 | 2 | 1 | 0 | 19 | [2026-12-16 05:55:01](https://x.com/xbtDLN/status/2133078424696885432) | 三站各三页＋2 |
| 21 | [&#64;bluezerone](https://x.com/bluezerone) | 检出本人发帖 | 0 | 1 | 1 | 0 | 0 | 20 | [2026-12-15 21:13:02](https://x.com/bluezerone/status/2132947060576174136) | 三站各三页＋1 |
| 22 | [&#64;btc2ai](https://x.com/btc2ai) | 检出本人发帖 | 3 | 2 | 0 | 0 | 0 | 20 | [2026-12-16 09:49:50](https://x.com/btc2ai/status/2133137517494812839) | 三站各三页 |
| 23 | [&#64;eth200000](https://x.com/eth200000) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-13 11:40:11](https://x.com/eth200000/status/2132078121843302472) | 三站各三页＋1 |
| 24 | [&#64;meliboi_sama](https://x.com/meliboi_sama) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-15 12:18:56](https://x.com/meliboi_sama/status/2132812653437600200) | 三站各三页＋1 |
| 25 | [&#64;run1ooooo1](https://x.com/run1ooooo1) | 检出本人发帖 | 2 | 23 | 0 | 0 | 6 | 20 | [2026-12-16 12:55:24](https://x.com/run1ooooo1/status/2133184214694756451) | 三站各三页＋2 |
| 26 | [&#64;cfm_sol](https://x.com/cfm_sol) | 检出本人发帖 | 3 | 0 | 2 | 1 | 0 | 19 | [2026-12-16 13:11:49](https://x.com/cfm_sol/status/2133188345983599001) | 三站各三页＋1 |
| 27 | [&#64;DegenVcap](https://x.com/DegenVcap) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-14 05:24:21](https://x.com/DegenVcap/status/2132345928678101015) | 三站各三页＋2 |
| 28 | [&#64;mewudi669](https://x.com/mewudi669) | 检出本人发帖 | 0 | 14 | 3 | 3 | 3 | 17 | [2026-12-16 13:05:48](https://x.com/mewudi669/status/2133186833941172635) | 三站各三页＋1 |
| 29 | [&#64;0xLeo7769](https://x.com/0xLeo7769) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 9 | [2026-12-06 01:09:52](https://x.com/0xLeo7769/status/2129382782732501487) | 三站各三页＋1 |
| 30 | [&#64;OrdzWorld](https://x.com/OrdzWorld) | 检出本人发帖 | 1 | 0 | 0 | 0 | 0 | 20 | [2026-12-16 09:22:57](https://x.com/OrdzWorld/status/2133130752468688950) | 三站各三页 |
| 31 | [&#64;zhouyuan888](https://x.com/zhouyuan888) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-14 21:10:16](https://x.com/zhouyuan888/status/2132583976716165496) | 三站各三页 |
| 32 | [&#64;KoreanCryptoKOR](https://x.com/KoreanCryptoKOR) | 检出本人发帖 | 1 | 10 | 2 | 1 | 0 | 19 | [2026-12-16 12:33:40](https://x.com/KoreanCryptoKOR/status/2133178746517540959) | 三站各三页＋1 |
| 33 | [&#64;fuelkek](https://x.com/fuelkek) | 检出本人发帖 | 7 | 2 | 0 | 0 | 0 | 19 | [2026-12-16 11:35:01](https://x.com/fuelkek/status/2133163985453420630) | 三站各三页＋1 |
| 34 | [&#64;SixteeN_E16](https://x.com/SixteeN_E16) | 检出本人发帖 | 2 | 1 | 0 | 0 | 0 | 20 | [2026-12-16 10:33:43](https://x.com/SixteeN_E16/status/2133148560619413971) | 三站各三页＋1 |
| 35 | [&#64;timtung_eth](https://x.com/timtung_eth) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-13 20:29:14](https://x.com/timtung_eth/status/2132211265603010660) | 三站各三页＋2 |
| 36 | [&#64;smokey0x](https://x.com/smokey0x) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-14 07:42:00](https://x.com/smokey0x/status/2132380572735713341) | 三站各三页＋1 |
| 37 | [&#64;0xAn2026](https://x.com/0xAn2026) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-14 20:23:43](https://x.com/0xAn2026/status/2132572263551832315) | 三站各三页＋1 |
| 38 | [&#64;CLOUT_COCKS](https://x.com/CLOUT_COCKS) | 仅捕获转发线索 | 0 | 0 | 0 | 3 | 0 | 17 | [2026-12-14 22:57:23](https://x.com/CLOUT_COCKS/status/2132610933856031053) | 三站各三页＋1 |
| 39 | [&#64;Ash_RS9](https://x.com/Ash_RS9) | 未能检查公开时间线 | 0 | 0 | 0 | 0 | 0 | 0 | — | — |
| 40 | [&#64;kkashi_yt](https://x.com/kkashi_yt) | 检出本人发帖 | 4 | 9 | 0 | 0 | 0 | 20 | [2026-12-16 12:26:35](https://x.com/kkashi_yt/status/2133176965771489392) | 三站各三页＋1 |
| 41 | [&#64;CoinSlato](https://x.com/CoinSlato) | 检出本人发帖 | 8 | 8 | 0 | 0 | 0 | 20 | [2026-12-16 07:59:17](https://x.com/CoinSlato/status/2133109694596018301) | 三站各三页＋1 |
| 42 | [&#64;0x_wdb](https://x.com/0x_wdb) | 检出本人发帖 | 0 | 1 | 1 | 0 | 0 | 20 | [2026-12-16 09:40:35](https://x.com/0x_wdb/status/2133135191258587377) | 三站各三页＋1 |
| 43 | [&#64;canhua1023](https://x.com/canhua1023) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-03 10:40:00](https://x.com/canhua1023/status/2128439098633584898) | 三站各三页＋2 |
| 44 | [&#64;uncleibbra](https://x.com/uncleibbra) | 检出本人发帖 | 2 | 3 | 6 | 16 | 6 | 27 | [2026-12-16 11:39:25](https://x.com/uncleibbra/status/2133165096327122977) | 三站各三页 |
| 45 | [&#64;Hueerv](https://x.com/Hueerv) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 18 | [2026-11-24 15:52:02](https://x.com/Hueerv/status/2125256133749432602) | 三站各三页＋1 |
| 46 | [&#64;syk233](https://x.com/syk233) | 检出本人发帖 | 3 | 1 | 0 | 0 | 0 | 20 | [2026-12-16 10:10:04](https://x.com/syk233/status/2133142609644376502) | 三站各三页＋1 |
| 47 | [&#64;monchhh0](https://x.com/monchhh0) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-12 22:06:40](https://x.com/monchhh0/status/2131873393884696862) | 三站各三页 |
| 48 | [&#64;BitClaw_X](https://x.com/BitClaw_X) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 3 | 2 | [2026-12-10 06:13:17](https://x.com/BitClaw_X/status/2130908691922931854) | 三站各三页＋1 |
| 49 | [&#64;Pirate__BTC](https://x.com/Pirate__BTC) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-12 09:04:40](https://x.com/Pirate__BTC/status/2131676597048480245) | 三站各三页＋1 |
| 50 | [&#64;jadedev888](https://x.com/jadedev888) | 检出本人发帖 | 2 | 6 | 1 | 0 | 0 | 20 | [2026-12-16 13:04:13](https://x.com/jadedev888/status/2133186435306168472) | 三站各三页 |
| 51 | [&#64;solssesh](https://x.com/solssesh) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-11-29 10:52:27](https://x.com/solssesh/status/2126992680978981024) | 三站各三页＋1 |
| 52 | [&#64;holdonyourrope](https://x.com/holdonyourrope) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-15 11:48:32](https://x.com/holdonyourrope/status/2132805001601077624) | 三站各三页＋1 |
| 53 | [&#64;goldiewhyte](https://x.com/goldiewhyte) | 检出本人发帖 | 1 | 0 | 0 | 0 | 0 | 20 | [2026-12-16 09:30:34](https://x.com/goldiewhyte/status/2133132667180736905) | 三站各三页 |
| 54 | [&#64;badattrading_](https://x.com/badattrading_) | 检出本人发帖 | 15 | 55 | 9 | 12 | 19 | 8 | [2026-12-16 12:01:03](https://x.com/badattrading_/status/2133170540005269557) | 三站各三页＋1 |
| 55 | [&#64;vanillafunk713](https://x.com/vanillafunk713) | 副本未检出窗口内记录 | 0 | 0 | 0 | 0 | 0 | 20 | [2026-12-14 01:22:01](https://x.com/vanillafunk713/status/2132284946387472549) | 三站各三页＋1 |
| 56 | [&#64;treyerl](https://x.com/treyerl) | 检出本人发帖 | 1 | 2 | 0 | 0 | 0 | 20 | [2026-12-15 20:08:22](https://x.com/treyerl/status/2132930788903862600) | 三站各三页＋1 |
| 57 | [&#64;ruleronchain](https://x.com/ruleronchain) | 检出本人发帖 | 0 | 2 | 0 | 0 | 0 | 20 | [2026-12-15 22:23:07](https://x.com/ruleronchain/status/2132964697527787615) | 三站各三页＋1 |
| 58 | [&#64;biggybaps](https://x.com/biggybaps) | 仅捕获转发线索 | 0 | 0 | 0 | 1 | 0 | 19 | [2026-12-10 02:14:35](https://x.com/biggybaps/status/2130848624032858564) | 三站各三页＋1 |
| 59 | [&#64;chadpatrick](https://x.com/chadpatrick) | 检出本人发帖 | 0 | 0 | 2 | 0 | 0 | 20 | [2026-12-16 07:48:29](https://x.com/chadpatrick/status/2133106976318177727) | 三站各三页＋2 |
| 60 | [&#64;dbarobin](https://x.com/dbarobin) | 检出本人发帖 | 24 | 1 | 0 | 0 | 3 | 20 | [2026-12-16 13:17:30](https://x.com/dbarobin/status/2133189780099989841) | 三站各三页＋1 |

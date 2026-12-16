# Mihomo-RuleSets

[![Last Commit](https://img.shields.io/github/last-commit/PuthsenTaylor/Mihomo-RuleSets)](https://github.com/PuthsenTaylor/Mihomo-RuleSets/commits/main)
![Format](https://img.shields.io/badge/Mihomo-classical%20rule--provider-blue)

这是一座由许多人写就、又经逐字校订的城。仓库里的每一条规则，最初都出自八位公开作者之手，他们各自维护着自己的清单，如各自守着一段河道。本仓库做的事，是把八段河道的水引到一处，全量合并，再逐条审计：归属要对，来历要清，冗余与死条目要剔出去，凭空自建的，一条也没有；极少数无出处却经实证确认的，登记在案，才保留。53 份文件，15,282 条，最终都以 rule-provider（classical）的方式，交给 Mihomo 内核加载。每一份都经内核实载验证，运行时数出来的条数，与文件里写着的，一条不差。

文件直链格式：`https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/<文件夹>/<文件名>`

## 特性

- **多源交叉比对**：同一个服务，从不只信一家之言。多位作者的数据取并集，单家独有的条目，要逐条复核过才肯收，没有一份清单是被整包搬进来的。
- **双闸过滤**：进门有两道闸。误杀闸拦下多租户共用平台的整段与泛关键词，免得伤及无辜；无用闸拦下被宽条目遮蔽的冗余，和早已关停的服务留下的死条目。
- **每日巡检**：每天 08:00（CST），巡检各来源作者的更新，方式见「更新与维护机制」。
- **方法公开**：这座城怎么建、怎么守，不藏着。完整的维护方法与检查清单，都在 [MAINTENANCE.md](MAINTENANCE.md) 里，任人翻看。
- **可复现校验**：校验脚本在 [scripts/validate.py](scripts/validate.py)，公开可跑，查头注条数、YAML 结构、CIDR 合法性与跨集冲突（含域名后缀/关键词遮蔽）；CI 另跑内核实载对账运行时计数。版本演变记在 [CHANGELOG.md](CHANGELOG.md) 里。

## 分流理念

- **先说清定位**：这不是中立的国内外分流库。它按厂商归属取舍，国内厂商的海外面也随伞直连；保的是风控画像前后一致，代价是这部分海外面的可用性。不接受这个代价的，不要整套照搬。
- **按公司归属分流**：谷歌的归谷歌，苹果的归苹果。有总公司归属的服务，只进总公司的集，不按地理名单混编，如人归其家，书归其架。
- **国外全代理、国内全直连**：海外服务第一命中，落自家代理策略组；国内服务一律直连。在服务商眼中，这个人始终是一个国内 IP，前后如一，风控的画像因此连贯。
- 国内厂商旗下的海外面，随伞直连。直连不通，是正常结果，不必惊怪。TikTok、Temu、AliExpress 等独立海外品牌不在此列，归代理一侧，不入直连集。
- **宁可漏、不可误杀**：多租户共用平台的整段域名，宁可不收，让个别域名走兜底，也不能整段劫持，把无关的流量一并卷进来。
- 上一条有个例外：整段本身就是集内厂商自有平台或自有云基础设施的，如 github.io、blogspot、aliyuncs.com、myqcloud.com，流量按定义即归该厂商，不在此限。此禁针对的，是多家无关厂商共用的第三方平台。
- **零自建为原则**：规则须有公开作者的出处，拿不准归属的，不入集。极少数无出处却经实证确认的，是破例，不是通例，按点名登记在案，才保留。
- **字节跳动三分离**：海外的字节，TikTok、CapCut、Lark 海外版、BytePlus 等，连同全球共用基础设施，归 TikTok 集，走代理；国内的字节，抖音、头条、飞书、火山引擎等，归国内直连集。共用根域整段归 TikTok，海外字节 100% 不直连，国内面误伤接受。

## 数据来源与致谢

本仓库不生产原始规则。全部条目整理自以下八家公开作者项目，交叉比对后合并，在此致谢：

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)
- [ddranic/ios-proxy-rules](https://github.com/ddranic/ios-proxy-rules)
- [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)
- [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)
- [Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip)
- [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)
- [MagicRule](https://magicrule.pages.dev/)（原 GitHub 仓已迁至新站）

另有少量 blackmatrix7/ios_rule_script 存量条目：该项目已停更，条目保留在册、不再作为同步来源。

如原作者对条目的整理方式有异议，请通过 Issues 联系。

## 一键使用：覆写脚本（推荐）

不想自己写规则的，用配套覆写脚本 **MihomoOverride.js**：在支持 JavaScript 覆写的 Mihomo 客户端中，把脚本地址填入覆写（脚本）一栏即可。脚本保留订阅自带的节点与传输参数，只重建 DNS、嗅探、策略组与本仓库全套规则引用；节点全部来自你自己的订阅。

脚本地址（raw 直链，可直接粘贴到客户端）：

```
https://gist.github.com/PuthsenTaylor/6d3a119274d974d6dbadf6c05e669ccd/raw/MihomoOverride.js
```

脚本与本仓库配套维护。用脚本接入后，无需再按下面手动逐个添加 rule-provider。

## 架构与口径

- **主本与独立集**
  厂商主本永远全量，不因拆分而瘦身。「独立集」是围绕某个子服务自主体提取、单独成集供单独分流，并非主本条目的严格子集——以 Muse、Grok 两集为例，其条目与主本并不一一对应；与主本重合的部分属设计内，不是重复收录。条数上说清：全仓 15,282 条中，唯一条目 14,983 条，重复出现的 299 条全出于这重合（涉及 298 个条目，其中 YouTube Music 的进程名一条同见于 Google、YouTube、YouTube Music 三份进程文件，重复多计一次）。父集与子集全引时，它们会被重复匹配，这是提取集模型的已知代价；只引一边，就没有这笔重复。
- **ASN 不入集、由配置直达行承载**
  IP-ASN 不入集：classical 集混入一条 IP-ASN，整份集会加载为零。字节海外、Telegram、Meta 与腾讯的 ASN 改由配套配置的 IP-ASN 直达行承载，覆写脚本会一并写入。TikTok 因此不设 `_IP` 文件，其 IP 覆盖由 ASN 直达行与 GEOIP 兜底承担。
- **IP 集的来源与时效**
  _IP 条目整理自上游 geoip 数据（Loyalsoldier/geoip、MetaCubeX/meta-rules-dat），并按 [MAINTENANCE.md](MAINTENANCE.md) 内容检查第 4、21 项以 RIPEstat / BGP 宣告核查：大集逐段须落在厂商 AS 宣告全集之内，或有登记依据；他家宣告且无登记依据的段不收。各文件头注的日期，即该文件最后修订日；IP 集不设固定过期日，时效靠每日巡检比对上游更新、过宣告核查后升版维持。各集头注与条数，逐文件对账如下：Google_IP 6,820 条（2026-12-11，全家共用 ASN 宣告）、Netflix_IP 1,121 条（2026-12-03）、Meta_IP 123 条（2026-12-03）、Domestic-Direct_IP 99 条（2026-12-06，头注名单内厂商自有段）、LAN_IP 29 条（2026-12-03，私有、保留等标准地址段，不涉厂商宣告）、Twitter_IP 20 条（2026-12-15）、Telegram_IP 15 条（2026-12-03）、Apple_IP 14 条（2026-12-15，含整个 17.0.0.0/8）、Github_IP 7 条（2026-12-15，官方 meta 核心段与自有宣告段）、Spotify_IP 4 条（2026-12-03，服务现行解析的 /32 单点，托管于 Google Cloud）、AI_IP 2 条（2026-11-26）。单点条目另行登记：全仓 IPv4 /32 单点共 266 条（Google_IP 205 条、Domestic-Direct_IP 39 条、Netflix_IP 15 条、Spotify_IP 4 条、AI_IP 2 条、Telegram_IP 1 条；IPv6 /128 单点为 0 条），单点地址时效最脆，整批复核到期日定为 2027-03-09，到期未复核的进观察名单。
- **国内直连伞形制**
  国内直连集（Domestic-Direct）按主流厂商伞形收录：伞内全部产品线走直连，旗下海外面随伞直连（直连不通属正常结果）。
  独立海外品牌（TikTok、Temu、AliExpress、Lazada、Poizon 海外版等）除外；字节共用基础设施根域亦除外，整段归 TikTok 集走代理（见「手动接入」第 3 条）。交易所四家（币安、OKX、Gate、Bybit）与国内主要银行维持专套收录；未入集的国内服务由 GEOSITE,cn 兜底直连。
- **只收官方**
  所有服务只收官方域名、IP 与应用，第三方服务与第三方服务器不收；Flow UHD 为点名例外。客户端工具的官方域名与进程按工具性质保留。GEOSITE 分类若混装第三方清单（如 category-emby 的公共服清单），不作兜底推荐。
- **AI 集范围**
  AI 集只收没有总公司集的海外 AI 服务。有总公司集的归各自公司集：Gemini 入 Google 集、Grok 与 Grok Build（原 Cursor）入 Twitter 集、Meta AI 入 Meta 集、GitHub Copilot 入 Github 集。非 AI 服务不寄放本集。

## 进程规则怎么生效

_Process 文件里是 PROCESS-NAME 进程规则。Mihomo 靠配置项 find-process-mode 决定要不要为一条连接查找它由哪个应用/程序发起：

- **strict（默认，推荐）**：按需查找——只有规则走到进程规则时才查，平时不查、开销小，进程规则照常命中。保持默认即可，不需要特意去开什么开关。
- **always**：始终查找——每条连接一进入就先查进程，命中最稳，但开销最大，只在 strict 下仍有个别进程规则漏命中时才用。
- **off**：关闭查找——所有进程规则一律不命中，且不报错（静默失效），只适合路由器等完全不用进程规则的场景。

图形客户端里叫法不一：strict 常显示为「智能 / 按需」、always 常显示为「总是 / 始终」，认准 always / strict / off 三个值即可。

本设置只影响 _Process 文件，_Domain 与 _IP 永远照常生效。Android 上进程名即应用包名，桌面端为程序进程名。

各集进程条目的平台构成（2026-12-08 逐份实数：20 份 _Process 文件、293 条——292 条 PROCESS-NAME 与 TikTok_Process 中 1 条 AND 复合规则，后者含 PROCESS-NAME 条件）：绝大多数是移动端应用包名。桌面与系统端进程名只在少数集里：Apple 19 条中，Android 包名 7 条，苹果系统端与 Windows 进程名 12 条；Emby 7 条中，Windows 进程名 2 条；Github 3 条中，桌面进程名 2 条；Google 主本 37 条中，Windows 进程名 1 条；Telegram 12 条中，桌面进程名 2 条；Domestic-Direct 144 条中，Windows 进程名 2 条（Binance.exe、OKX.exe）。其余各集，全是移动端包名。条目与所在平台对不上时不会报错，只是不命中：跨平台整套引用的人，须知道自己平台之外的那部分是静默失效的，整应用命中还会连带该应用的广告、遥测与第三方域名一并命中，这也是进程层代价。

_Process 条目随每日巡检核对，整批复核到期日定为 2027-03-09，到期未复核的包名进观察名单。

## iOS 怎么引

- iOS 上进程层整层静默失效：系统不提供发起应用的信息，_Process 文件引了也不命中、不报错。iOS 只需引 _Domain 与 _IP 两层。
- 本仓库是 Mihomo classical YAML。iOS 上只有 Mihomo 系客户端（如 Stash、ClashMi）可直引；Surge、Loon、Shadowrocket、Quantumult X 不能直引，须先转换格式。
- 无 GEOSITE 的客户端没有 GEOSITE 兜底：国内长尾与 AI 尾置补漏（见「手动接入」）在这些客户端上不存在，只剩 GEOIP 一道。
- IP 集的 IPv6 段一律写作 IP-CIDR（Mihomo 写法）。转换到 Surge、Loon 时须改名为 IP-CIDR6，Quantumult X 须改名为 ip6-cidr，不改名会被整批丢弃。

## 文件清单

全仓 53 份规则文件，共 15,282 条，按服务分为 14 个文件夹。

每集按三类分文件：域名（`_Domain`）、应用进程（`_Process`）、IP（`_IP`）。

哪一类不存在，就不建该类文件（原因写在各集自己的 README 里）。主本与独立集并存（见「架构与口径」）。

| 文件夹 | 文件 | 条数 | 内容 |
| --- | --- | --- | --- |
| [LAN](LAN/) | LAN_Domain v2.5.7、LAN_IP v2.5.1 | 182 | 局域网本地域名、路由器管理域名、本地服务发现与反向解析域名，及私有、保留、环回、链路本地等地址段，全指向 DIRECT |
| [Google](Google/) | Google_Domain v2.5.21、YouTube_Domain v1.0.2、Gemini_Domain v1.0.3、YTMusic_Domain v1.0.1、Google_IP v2.5.5、Google_Process v1.0.2、YouTube_Process v1.0.0、Gemini_Process v1.0.0、YTMusic_Process v1.0.0 | 7,971 | 谷歌全量主本与全家共用 IP 段；YouTube、Gemini、YouTube Music 另有独立集（域名与进程）可单独分流 |
| [Apple](Apple/) | Apple_Domain v2.5.13、Apple_Process v1.0.1、Apple_IP v2.5.3 | 918 | iCloud、App Store、Apple Music、Apple TV、Beats 等苹果全线服务与苹果全球 IP 地址段（含整个 17.0.0.0/8） |
| [Netflix](Netflix/) | Netflix_Domain v2.5.3、Netflix_Process v1.0.0、Netflix_IP v2.5.6 | 1,157 | Netflix、Fast.com 等奈飞服务与全线应用进程，投递流量主要靠 1,121 条全球 IP 地址段承载 |
| [Disney](Disney/) | Disney_Domain v2.5.10、Disney_Process v1.0.0 | 243 | Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理等迪士尼家族服务与全线应用进程（无 IP 层，投递多借共享 CDN） |
| [Emby](Emby/) | Emby_Domain v2.5.7、Emby_Process v1.0.2 | 17 | Emby 官方、Flow UHD 点名例外与 Infuse、VidHub、Forward、Fileball、AfuseKt 等客户端工具的官方域名及应用进程（全仓最小，分流主力是进程；第三方公共服不收） |
| [TikTok](TikTok/) | TikTok_Domain v2.5.9、TikTok_Process v1.0.1 | 289 | TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico 等字节跳动海外服务及全球共用基础设施（防漏等级全仓最高；无 IP 层，由 ASN 直达行与 GEOIP 接应） |
| [Spotify](Spotify/) | Spotify_Domain v2.5.5、Spotify_Process v1.0.2、Spotify_IP v2.5.1 | 43 | Spotify、Spotify for Creators（原 Anchor）等服务、全线应用进程与 4 条全球 IP 地址段（三层齐全的集里最小） |
| [Telegram](Telegram/) | Telegram_Domain v2.5.3、Telegram_Process v1.0.0、Telegram_IP v2.5.7 | 52 | Telegram、Telegra.ph、Fragment、TON 等服务与全球 IP 地址段，进程以第三方客户端为主 |
| [Meta](Meta/) | Meta_Domain v2.5.9、Instagram_Domain v1.0.0、WhatsApp_Domain v1.0.1、Muse_Domain v1.0.0、Meta_IP v2.5.7、Meta_Process v1.0.3、Instagram_Process v1.0.0、WhatsApp_Process v1.0.0、Muse_Process v1.0.0 | 791 | Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI 等全线服务全量主本与全家共用 IP 段；Instagram、WhatsApp、Muse（Meta AI）另有独立集可单独分流 |
| [Twitter](Twitter/) | Twitter_Domain v2.5.4、Grok_Domain v1.0.0、Twitter_Process v1.0.2、Grok_Process v1.0.1、Twitter_IP v2.5.5 | 62 | X / Twitter、t.co、xAI / Grok、Grok Build（原 Cursor）等全量主本与 X 全球 IP 地址段；Grok 另有独立集可单独分流，想送去 AI 组改一行落点即可 |
| [Github](Github/) | Github_Domain v1.0.2、Copilot_Domain v1.0.0、Github_Process v1.0.2、Github_IP v1.0.0 | 95 | GitHub 全量主本（域名、进程与官方核心 IP 段）；Copilot 另有独立集可单独分流或改指 AI 组，其 CLI 进程名与微软 Copilot 撞名故无进程层 |
| [AI](AI/) | AI_Domain v2.5.23、AI_Process v1.0.4、AI_IP v2.5.1 | 222 | ChatGPT、Claude、Perplexity、Midjourney、Runway、Suno、微软 Copilot 等无总公司集可归的海外 AI 服务与全线官方应用进程 |
| [Domestic-Direct](Domestic-Direct/) | Domestic-Direct_Domain v2.6.34、Domestic-Direct_Process v1.0.8、Domestic-Direct_IP v2.5.10 | 3,240 | 腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、小米等国内主流厂商与点名服务，全指向 DIRECT（独立海外品牌与字节共用根域除外） |

## 手动接入：rule-provider

也可以在 Mihomo 配置中以 rule-provider 逐个引入，按需选用，不必全套照搬：

手动引用多集时，顺序照下面写死，先命中者为准，错序即错结果。顺序骨架如下，其余顺序与配套三件套一致；Github_IP 为新建集、Copilot 为子集，两行均不在三件套内，手动骨架含此两行：

1. LAN 前置：LAN_Domain、LAN_IP 先行，落 DIRECT。
2. 代理各集按块引用，块序为 Spotify → Google → Apple → Netflix → Disney → Emby → TikTok → Telegram → Meta → Twitter → AI。Spotify 排在 Google 之前，是为它那 4 条托管于 Google Cloud 的 /32 先行命中，不被 Google_IP 的大段吞掉。每块内部，父集顺序固定：_Process → _Domain → _IP → 该集的 IP-ASN / GEOSITE / GEOIP（各集按现行配置原序）。子集（YouTube / Gemini / YTMusic、Instagram / WhatsApp / Muse、Grok、Copilot）不在配套三件套内（三件套只含父集）；手动引用时，子集要走与父集不同的出口，须整组排在父集之前（与各集示例「独立集在前、主本在后」一致），否则会被父集先命中；子集与父集同出口时，顺序不影响结果。
3. TikTok 块必须在国内直连块之前。字节共用基础设施根域（pstatp.com、volces.com、volces-test.com、emr-volces.com、volcengineapi 系、amemv.com/.net、zijieapi/cdn/img/url/wap 的 .com/.net、activitybyte/byteactivity 系等）整段归 TikTok 集：海外字节 100% 不直连，抖音等国内面共用同一根域时一并走代理，误伤接受（用户 2026-12-15 裁定）。
4. 国内直连块：DD_Process → DD_Domain → DD_IP → IP-ASN,132203 → GEOSITE,cn → GEOIP,CN。
5. Github 块排在国内直连块之后，保 bybit-exchange.github.io 等条目先落直连；块内顺序为 Github_Process → Copilot_Domain → Github_Domain → Github_IP。
6. GEOSITE,category-ai-!cn 尾置补 AI，最后以 MATCH 收尾。

只引单集的，引该集自己的块内顺序即可，写法见各集 README 的引用示例。

ASN 与兜底直达行不在规则集文件内，手动引用时须连同下面几行一起抄，位置按上面骨架的块序（各自集块内、国内直连块之前，腾讯行在国内直连块内）；各集另有 GEOSITE / GEOIP 行的，按骨架与各集示例补齐：

```yaml
# TikTok 块（字节海外，TikTok 无 _IP 文件，纯 IP 靠这几行）
  - IP-ASN,396986,TikTok,no-resolve
  - IP-ASN,138699,TikTok,no-resolve
  - IP-ASN,150436,TikTok,no-resolve
  - IP-ASN,11983,TikTok,no-resolve
# Telegram 块
  - IP-ASN,62041,Telegram,no-resolve
  - IP-ASN,59930,Telegram,no-resolve
  - IP-ASN,44907,Telegram,no-resolve
  - IP-ASN,62014,Telegram,no-resolve
  - IP-ASN,211157,Telegram,no-resolve
# Meta 块
  - IP-ASN,32934,Meta,no-resolve
  - IP-ASN,63293,Meta,no-resolve
# 国内直连块（腾讯）
  - IP-ASN,132203,DIRECT,no-resolve
  - GEOSITE,cn,DIRECT
  - GEOIP,CN,DIRECT,no-resolve
# AI 尾置（MATCH 之前）
  - GEOSITE,category-ai-!cn,AI
```

只引规则集、不抄直达行，会漏三处：TikTok 没有 IP 层，纯 IP 流量无集可接；国内长尾域名与国内纯 IP 没有 GEOSITE,cn / GEOIP,CN 兜底；AI 集外的新 AI 域名没有尾置补漏。

```yaml
rule-providers:
  Google_Process:
    type: http
    behavior: classical
    format: yaml
    url: "https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Process.yaml"
    path: ./ruleset/Google_Process.yaml
    interval: 86400
    size-limit: 4000
  Google_Domain:
    type: http
    behavior: classical
    format: yaml
    url: "https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Domain.yaml"
    path: ./ruleset/Google_Domain.yaml
    interval: 86400
    size-limit: 56000
  Google_IP:
    type: http
    behavior: classical
    format: yaml
    url: "https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_IP.yaml"
    path: ./ruleset/Google_IP.yaml
    interval: 86400
    size-limit: 443000

rules:
  - RULE-SET,Google_Process,Google
  - RULE-SET,Google_Domain,Google
  - RULE-SET,Google_IP,Google
# 使用 Mihomo 客户端内置的 GeoSite / GeoIP 数据库兜底
  - GEOSITE,google,Google
  - GEOIP,google,Google,no-resolve
```

示例里每份 rule-provider 都带了 `size-limit`：按该文件现行大小向上留约一倍余量取整，是防下载异常膨胀的上限，不是文件大小本身；文件随每日巡检长大后，引用方需同步调高。各集引用示例同此口径。

引用时的 `no-resolve` 口径：

- 域名集（`_Domain`）与 GEOSITE 的规则行不带 `no-resolve`，靠域名本身比对，不涉及解析。
- IP 集（`_IP`）的规则行同样不带，这是**有意为之**：内核会先把域名解析成 IP 再比对地址段，IP 集才能命中域名流量；解析走向由 nameserver-policy 决定。
- GEOIP 与 IP-ASN 的规则行带 `no-resolve`，复用已解析出的 IP 比对。

目标本来就是 IP 时，各行均照常命中。

同一口径，两种引用法，按取舍选：

- **覆盖优先（默认，即上面的写法）**：_IP 不带 no-resolve。域名流量先解析、再比对地址段，IP 集接得住域名流量；代价是多一次解析，解析走向由 nameserver-policy 决定。
- **延迟优先**：给 _IP 的规则行加 no-resolve，省去为 IP 集触发的解析；代价是 IP 集只接得住目标本来就是 IP 的连接，域名流量纵然解析到集内地址段，也不会被它接住，覆盖明显变窄。此法下 _Domain、GEOSITE、GEOIP、IP-ASN 各行写法不变。

## 更新与维护机制

- **同步节奏**：每天 08:00（CST）巡检上述八家来源的公开更新，逐份比对；无更新的来源不重复处理。
- **并入方式**：新增条目过归属、误杀、无用三道审计且在既定原则覆盖内的，自动并入并升补丁版；其余只登记、不并入。
- **人工裁定**：作者删除的、归属存疑的、与既定裁定冲突的，不自动处理，由维护者逐项裁定；已剔除的登记在案，不被自动带回。
- **伞形制范围**：国内直连集按国内厂商伞形同步（见「架构与口径」），伞形范围外的新增一律只登记待裁。
- **点名破例与观察名单**：破例条目与待观察条目由人工维护，同步时不自动增删。

## 使用须知

1. 本仓库只提供规则数据文件，不提供任何代理节点、订阅或网络接入服务；规则要生效，需配合你自己的 Mihomo 配置与节点使用。
2. 与预期不一致时，先核对配套配置的策略组与兜底设置，再判断是规则问题还是配置问题。
3. 引用请用 raw 直链并保留自动更新间隔；下载后静态使用跟不上持续修订。
4. 各集可独立取舍；只用几份时，对应集的 IP-ASN / GEOSITE / GEOIP 直达行须按「手动接入」清单连同一起抄，不抄会漏；GEOSITE 分类若混装第三方清单，不作兜底推荐。
5. 固定版本引用：把直链里的 main 换成某次提交的完整 SHA，即锁定在那个版本，不再随 main 更新。取舍说清：示例默认引 main，是为了跟上每日巡检的更新；引完整 SHA 换来可复现，代价是冻结在旧版、修订不再自动跟进，按需要选一边。校验和：本地检出后运行 `python3 scripts/validate.py --checksums`，逐文件输出 SHA-256，与仓库文件逐一对照。另：全套全引的体量是 53 份文件、15,282 条；各示例的 rule-provider 均已设 size-limit，取值口径见「手动接入」示例后的说明。

## 免责声明

1. 本仓库内容仅供网络流量管理、分流配置的学习与研究使用，不构成任何形式的使用建议或保证。
2. 规则整理自第三方公开清单，虽经交叉比对与逐条审计，仍不保证完整、准确与时效；服务商的域名与 IP 段随时变更，滞后或个别有误在所难免。
3. 本仓库与所涉公司、产品与服务无隶属、合作或授权关系；名称仅用于说明归属，商标与权利归各自权利人。
4. 使用者须自行确认使用行为符合所在地法律法规与所用服务的条款；因使用本仓库内容产生的后果由使用者自行承担。
5. 本仓库维护者保留随时修订本声明与仓库内容的权利；继续使用本仓库内容，视为接受本声明的当前版本。

## 许可与版权

- 规则数据的版权归各原始作者所有，使用与再分发须遵守各来源项目自己的许可协议（见「数据来源与致谢」）。各来源的许可逐家列明如下（2026-12-07 按各项目仓库现行许可文件核对，blackmatrix7 一行于 2026-12-08 补核）：

| 来源 | 许可 | 许可文本 |
| --- | --- | --- |
| v2fly/domain-list-community | MIT License | [LICENSE](https://github.com/v2fly/domain-list-community/blob/HEAD/LICENSE) |
| MetaCubeX/meta-rules-dat | GNU GPL v3 | [LICENSE](https://github.com/MetaCubeX/meta-rules-dat/blob/HEAD/LICENSE) |
| ddranic/ios-proxy-rules | MIT License | [LICENSE](https://github.com/ddranic/ios-proxy-rules/blob/HEAD/LICENSE) |
| ACL4SSR/ACL4SSR | CC BY-SA 4.0 | [LICENCE](https://github.com/ACL4SSR/ACL4SSR/blob/HEAD/LICENCE) |
| DustinWin/ruleset_geodata | GNU GPL v3 | [LICENSE](https://github.com/DustinWin/ruleset_geodata/blob/HEAD/LICENSE) |
| Loyalsoldier/geoip | CC BY-SA 4.0 | [LICENSE](https://github.com/Loyalsoldier/geoip/blob/HEAD/LICENSE) |
| Aethersailor/Custom_OpenClash_Rules | CC BY-SA 4.0 | [LICENCE](https://github.com/Aethersailor/Custom_OpenClash_Rules/blob/HEAD/LICENCE) |
| MagicRule（magical404） | MIT License（原仓登记） | 原仓已迁至新站，现行站点未见许可文本 |
| blackmatrix7/ios_rule_script（存量条目来源，已停更、不再同步） | GNU GPL v2 | [LICENSE](https://github.com/blackmatrix7/ios_rule_script/blob/HEAD/LICENSE) |

- 本仓库没有逐条条目的来源映射表：条目经多源合并、逐条审计后按集编排，单条的原始出处以各来源项目的对应清单为准。再分发时须同时遵守上表各来源的许可，GPL 与 CC BY-SA 来源的条目受其 copyleft 条款约束。
- 本仓库的整理、审计与编排部分以 CC BY-SA 4.0 发布，全文见根目录 LICENSE；转载或再分发请注明出处，改编须以相同许可共享。

## 反馈方式

- 发现条目归属错误、遗漏或已失效，请到 [GitHub Issues](https://github.com/PuthsenTaylor/Mihomo-RuleSets/issues) 反馈，并注明涉及的文件名与具体条目，以便核查。
- 与规则无关的问题（如 Mihomo 内核或客户端本身的故障），请到对应项目的官方渠道反馈，本仓库无法处理。

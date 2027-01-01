# Mihomo-RuleSets

[![Last Commit](https://img.shields.io/github/last-commit/PuthsenTaylor/Mihomo-RuleSets)](https://github.com/PuthsenTaylor/Mihomo-RuleSets/commits/main)
![Format](https://img.shields.io/badge/Mihomo-classical%20rule--provider-blue)

这是一座由许多人写就、又经逐字校订的城。仓库里的规则，绝大多数最初出自公开作者之手。

本仓库做的事，是把各段河道的水引到一处，全量合并，再逐条审计：归属要对，来历要清，冗余与死条目要剔出去。

54 份文件，7,809 条，最终都以 rule-provider（classical）的方式，交给 Mihomo 内核加载。

## 目录

- [一键使用：覆写脚本（推荐）](#一键使用覆写脚本推荐)
- [分流理念](#分流理念)
- [特性](#特性)
- [文件清单](#文件清单)
- [手动接入：rule-provider](#手动接入rule-provider)
- [进程规则怎么生效](#进程规则怎么生效)
- [iOS 怎么引](#ios-怎么引)
- [使用须知](#使用须知)
- [架构与口径](#架构与口径)
- [数据来源与致谢](#数据来源与致谢)
- [更新与维护机制](#更新与维护机制)
- [免责声明](#免责声明)
- [许可与版权](#许可与版权)
- [反馈方式](#反馈方式)

## 一键使用：覆写脚本（推荐）

不想自己写规则的，用配套覆写脚本 **MihomoOverride.js**：在支持 JavaScript 覆写的 Mihomo 客户端中，把脚本地址填入覆写（脚本）一栏即可。

脚本保留订阅自带的节点与传输参数，只重建 DNS、嗅探、策略组与本仓库主本级规则引用（子集与 Github_IP、Disney_IP 不在脚本内，手动骨架含此数行，见「手动接入」）；节点全部来自你自己的订阅。

脚本地址（raw 直链，可直接粘贴到客户端）：

```
https://gist.github.com/PuthsenTaylor/6d3a119274d974d6dbadf6c05e669ccd/raw/MihomoOverride.js
```

脚本与本仓库配套维护。用脚本接入后，无需再按下面手动逐个添加 rule-provider。

## 分流理念

- **先说清定位**：这不是中立的国内外分流库。它按厂商归属取舍，国内厂商的海外面也随伞直连；保的是风控画像前后一致，代价是这部分海外面的可用性。不接受这个代价的，不要整套照搬。
- **按公司归属分流**：谷歌的归谷歌，苹果的归苹果。有总公司归属的服务，只进总公司的集，不按地理名单混编，如人归其家，书归其架。
- **国外全代理、国内全直连（例外登记在案）**：海外服务第一命中，落自家代理策略组；国内服务直连。例外登记在案：字节见下条，交易所见「架构与口径」国内直连伞形制。国内厂商看到的始终是国内直连 IP，海外服务看到的是代理出口，前后如一，风控的画像因此连贯。
- **国内厂商旗下的海外面**，随伞直连。直连不通，是正常结果，不必惊怪。
  - 国内面与海外面是同一生态、同一账号画像：腾讯的 WeTV、快手 Kwai 已在册域（kwai.net 等）、携程的 Trip.com、Bilibili 海外、爱奇艺国际版等海外面与国内本体同走直连，厂商看到的始终是同一国内直连 IP，才是正常用户；
  - 海外面突然改走海外代理 IP，同一生态内 IP 一会儿国内一会儿国外，反而不正常。
  - 字节是唯一例外：TikTok 与抖音生态分开，TikTok 另有专集走代理、绝不直连，见下条。
- **字节双侧全包含、先海外后国内**：
  - 海外的字节，TikTok、CapCut、Lark 海外版、BytePlus 等，连同全球共用基础设施，在 TikTok 集；
  - 国内的字节，抖音、头条、飞书、火山引擎等，连同同一批全球共用根域，在国内直连集。
  - 两侧都全部包含、共用根域双侧在册，重合属设计内；走向由顺序定——TikTok 块写在国内直连块之前先匹配，共用流量先命中海外走代理、不落直连，国内专属没被海外接住的才直连。
  - 此双侧打法只适用于字节一家，不推广到其他国内厂商：其他厂商国内面与海外面同一生态，全部随伞直连（见上条），不另建海外品牌代理集。
- **宁可漏、不可误杀**：多租户共用平台的整段域名，宁可不收，让个别域名走兜底，也不能整段劫持，把无关的流量一并卷进来。

收录口径（多租户整段不收、零自建、只收官方）见「架构与口径」。

## 特性

- **多源交叉比对**：同一个服务，从不只信一家之言。多位作者的数据取并集，单家独有的条目，要逐条复核过才肯收，没有一份清单是被整包搬进来的。
- **双闸过滤**：进门有两道闸。
  - 误杀闸拦下多租户共用平台的整段与无归属的泛关键词，免得伤及无辜；
  - 无用闸拦下被宽条目遮蔽的冗余，和早已关停的服务留下的死条目。
  - 宽关键词与单标签后缀的捕获面登记，见「架构与口径」宽条目捕获面登记。
- **每日巡检**：每天 08:00（中国标准时间，UTC+8），巡检各来源作者的更新，方式见「更新与维护机制」。
- **方法公开**：这座城怎么建、怎么守，不藏着。完整的维护方法与检查清单，都在 [MAINTENANCE.md](MAINTENANCE.md) 里，任人翻看。
- **可复现校验**：校验脚本在 [scripts/validate.py](scripts/validate.py)，公开可跑，查头注条数、YAML 结构、CIDR 合法性与跨集冲突（含域名后缀/关键词遮蔽）；
  - CI 另跑内核实载对账运行时计数。

## 文件清单

全仓 54 份规则文件，共 7,809 条，按服务分为 14 个文件夹。下表顺序为阅读顺序，不是引用顺序；引用顺序见「手动接入」骨架。

每集按三类分文件：域名（`_Domain`）、应用进程（`_Process`）、IP（`_IP`）。

哪一类不存在，就不建该类文件（原因写在各集自己的 README 里）。主本与独立集并存（见「架构与口径」）。

| 文件夹 | 文件 | 条数 | 内容 |
| --- | --- | --- | --- |
| [LAN](LAN/) | LAN_Domain v2.5.9、LAN_IP v2.5.3 | 171 | 局域网本地域名、路由器管理域名、本地服务发现与反向解析域名，及私有、保留、环回、链路本地等地址段；无进程层 |
| [Google](Google/) | Google_Domain v2.5.28、YouTube_Domain v1.0.4、Gemini_Domain v1.0.5、YTMusic_Domain v1.0.3、Google_IP v2.5.6、Google_Process v1.0.3、YouTube_Process v1.0.1、Gemini_Process v1.0.1、YTMusic_Process v1.0.1 | 1,518 | 谷歌全量主本、Alphabet 子公司主域与自有 IP 净段<br>（goog.json 减 cloud.json，GCP 租户不收）；YouTube、Gemini、YouTube Music 另有独立集<br>（域名与进程） |
| [Apple](Apple/) | Apple_Domain v2.5.15、Apple_Process v1.0.3、Apple_IP v2.5.5 | 896 | iCloud、App Store、Apple Music、Apple TV、Beats 等苹果服务与苹果自有 IP 地址段<br>（含整个 17.0.0.0/8 与 AS31128 宣告段） |
| [Netflix](Netflix/) | Netflix_Domain v2.5.4、Netflix_Process v1.0.1、Netflix_IP v2.5.7 | 59 | Netflix、Fast.com 等奈飞服务与安卓应用进程；IP 只收自有 ASN 宣告段 |
| [Disney](Disney/) | Disney_Domain v2.5.11、Disney_Process v1.0.1、Disney_IP v1.0.0 | 297 | Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理等迪士尼家族服务、安卓应用进程与自有流媒体 ASN 宣告段；共享 CDN 段不收 |
| [Emby](Emby/) | Emby_Domain v2.5.7、Emby_Process v1.0.3 | 14 | Emby 官方、Flow UHD 点名例外与 Infuse、VidHub、Forward、Fileball、AfuseKt 等客户端工具的官方域名；进程只收官方应用与服务器<br>（全仓最小；第三方公共服不收） |
| [TikTok](TikTok/) | TikTok_Domain v2.5.15、TikTok_Process v1.0.2 | 270 | TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico、Gauth、Dola、Trae 等字节跳动海外服务及全球共用基础设施<br>（防漏等级全仓最高；无 IP 层） |
| [Spotify](Spotify/) | Spotify_Domain v2.5.6、Spotify_Process v1.0.3、Spotify_IP v2.5.4 | 40 | Spotify、Spotify for Creators<br>（原 Anchor）、WhoSampled 等服务、应用进程与 1 条登记单点<br>（现行解析得证）<br>（三层齐全的集里最小） |
| [Telegram](Telegram/) | Telegram_Domain v2.5.4、Telegram_Process v1.0.1、Telegram_IP v2.5.8 | 52 | Telegram、Telegra.ph、Fragment、TON 等服务与自有 ASN IP 地址段，含第三方客户端官方域名与进程<br>（明示保留） |
| [Meta](Meta/) | Meta_Domain v2.5.11、Instagram_Domain v1.0.3、WhatsApp_Domain v1.0.2、Muse_Domain v1.0.0、Meta_IP v2.5.8、Meta_Process v1.0.6、Instagram_Process v1.0.1、WhatsApp_Process v1.0.2、Muse_Process v1.0.2 | 800 | Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest<br>（oculus 系域名承载）、Meta AI 等服务全量主本与自有 ASN 宣告段；Instagram、WhatsApp、Muse 与 Meta AI 另有独立集<br>（IP 层仍在主本） |
| [Twitter](Twitter/) | Twitter_Domain v2.5.6、Grok_Domain v1.0.1、Twitter_Process v1.0.4、Grok_Process v1.0.2、Twitter_IP v2.5.5 | 65 | X / Twitter、t.co、xAI / Grok、Grok Build<br>（原 Cursor）等全量主本与 X 自有 IP 地址段；Grok 另有独立集<br>（IP 层仍在主本） |
| [Github](Github/) | Github_Domain v1.0.3、Copilot_Domain v1.0.0、Github_Process v1.0.3、Github_IP v1.0.1 | 92 | GitHub 全量主本<br>（域名、进程与官方 meta 核心及 hooks IP 段）；Copilot 另提取独立集、主本仍全量保留；Copilot 无进程层与 IP 层 |
| [AI](AI/) | AI_Domain v2.5.31、AI_Process v1.0.6、AI_IP v2.5.3 | 230 | ChatGPT、Claude、Perplexity、Midjourney、Runway、Suno 等无总公司集可归的海外 AI 服务、AI 开发工具与安卓官方应用进程；IP 只收 OpenAI 与 Anthropic 自有段 |
| [Domestic-Direct](Domestic-Direct/) | Domestic-Direct_Domain v2.6.44、Domestic-Direct_Process v1.0.9、Domestic-Direct_IP v2.5.13 | 3,305 | 腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、小米等国内主流厂商与点名服务<br>（国内厂商海外面随伞直连，字节为唯一例外、共用根域双侧在册；云租户段不收） |

## 手动接入：rule-provider

文件直链格式：`https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/<文件夹>/<文件名>`

也可以在 Mihomo 配置中以 rule-provider 逐个引入，按需选用，不必全套照搬：

### 顺序骨架

手动引用多集时，顺序照下面写死，先命中者为准，错序即错结果。

顺序骨架如下，其余顺序与配套三件套一致；子集与 Github_IP、Disney_IP 均不在三件套内，手动骨架含此数行。

1. LAN 前置：LAN_Domain、LAN_IP 先行，落 DIRECT。LAN 的 localhost.*.qq.com 等条目须 LAN 前置，否则先被国内直连的 qq.com 后缀接住（同为 DIRECT，落点不变，归属以 LAN 为准）。
2. 代理各集按块引用，块序为 Spotify → Google → Apple → Netflix → Disney → Emby → TikTok → Telegram → Meta → Twitter → AI。
   - Spotify 排在 Google 之前，为既定块序。
   - 每块内部，父集顺序固定：_Process → _Domain → _IP → 该集在下文清单中的 IP-ASN / GEOSITE / GEOIP 直达行（清单即仓库文档确认的全部直达行；清单外各集没有另设的 GEOSITE / GEOIP 行）。
   - 子集（YouTube / Gemini / YTMusic、Instagram / WhatsApp / Muse、Grok、Copilot）不在配套三件套内（三件套只含父集）；
   - 手动引用时，子集要走与父集不同的出口，须整组排在父集之前（与各集示例「独立集在前、主本在后」一致），否则会被父集先命中；
   - 子集与父集同出口时，顺序不影响结果。
3. TikTok 块必须在国内直连块之前。
   - 字节双侧全部包含：共用根域在 TikTok 集与国内直连集双侧在册，TikTok 块排在国内直连块之前先匹配；
   - 在此前提下已登记海外字节域名不落直连，共用根域流量先命中海外走代理，国内专属域名没被海外接住的才落直连（用户 2026-12-30 裁定）。
   - 顺序是命门：把国内直连块写到 TikTok 块前面，共用根域将改走直连、海外防漏失效。
   - 已登记的 31 个字节共用根域为双侧在册清单的一部分；保证范围止于已登记根域、GEOSITE,tiktok 与 4 条 ASN 直达行：未登记的新域名、纯 IP 与配置层 GEOSITE,cn / GEOIP,CN 兜底不在本集保证内，落点由 MATCH 与其余规则决定，不得据此宣称一切海外字节流量绝对不直连。
   - 域名整段、四条 ASN 直达行与 GEOSITE,tiktok 直达行之外，共享 CDN 与云投递的纯 IP 无集可接、落 MATCH 走代理；
   - 若其地址被 GEOIP,CN 判为国内，存在直连残余风险，此为已知边界。
4. 国内直连块：Domestic-Direct_Process → Domestic-Direct_Domain → Domestic-Direct_IP → GEOSITE,cn → GEOIP,CN。云 ASN 不设直达行：阿里云、腾讯云 ASN 即租户空间，整段直连误入面过大。
5. Github 块排在国内直连块之后；bybit-exchange.github.io 等点名精确条目仍先落直连（github.io 整段已不收）。块内顺序为 Github_Process → Copilot_Domain → Github_Domain → Github_IP → IP-ASN,36459。
6. GEOSITE,category-ai-!cn 尾置补 AI，最后以 MATCH 收尾，落点须为代理组（如 `MATCH,<代理组>`）。MATCH 落 DIRECT 时，未入集的海外品牌与未登记域名将直连，见「使用须知」。

TUN 与纯 IP 流量下域名规则依赖嗅探或 fake-ip 域名回填，未开启时域名层不命中，只剩 IP 层与直达行。

进程规则的生效前提（find-process-mode）见「进程规则怎么生效」。

各集在骨架中的块位以本节骨架为准，分类 README 不逐集标注，勿按文件清单阅读序拼装。

### 直达行

- 只引单集的，按该集块内顺序引，并连同该集在下文清单中的直达行一起抄；
- 分类 README 示例末尾已附该集直达行（AI 集的 GEOSITE 尾置行除外：该行须剪切到 MATCH 之前，不在 AI 块内生效，AI 示例内以注释标明）。
- 落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

ASN 与兜底直达行不在规则集文件内，手动引用时须连同下面几行一起抄，位置按上面骨架的块序。

下面代码块是 rules 列表片段、无 rules: 键，须插入既有 rules: 列表之下按块序就位，不得整块贴到配置顶层。

下面代码块为全部直达行（33 条 IP-ASN、1 条 GEOSITE,tiktok 与 3 条兜底），位置按骨架块序。清单完整性以仓库文档可确认范围为限，不声称与配套三件套逐行等价。

- GEOSITE、GEOIP、IP-ASN 行依赖客户端的 geosite、geoip、ASN 数据库；数据库无对应类别时该行不命中，须先确认数据库来源含 cn、tiktok、category-ai-!cn 类别与 ASN 数据。
- 云租户 ASN（AS396982、AS16509、AS14618、阿里与腾讯云、AS54113 Fastly、AS13335 Cloudflare）一律不设行。
- GEOIP 服务类（google、facebook、netflix、telegram、twitter）不作兜底推荐：与 IP 文件同源聚合、含云段，重复且放大误入。
- 无 ASN 行的集：LAN、Spotify、Emby、Domestic-Direct，理由见「架构与口径」ASN 小节。

<details>
<summary>展开全部直达行</summary>

```yaml
# Google 块（AS15169 Google LLC 第一方；不设 AS396982 云租户、AS16591 Google Fiber）
  - IP-ASN,15169,Google,no-resolve
# Apple 块（AS714 Apple Inc.；AS6185 Apple CDN，17.0.0.0/8 双宣告）
  - IP-ASN,714,Apple,no-resolve
  - IP-ASN,6185,Apple,no-resolve
  - IP-ASN,31128,Apple,no-resolve
# Netflix 块（AS2906、AS40027 Netflix Streaming Services；AS55095 Netflix Inc.；AS394406、AS136292 已无宣告，不设）
  - IP-ASN,2906,Netflix,no-resolve
  - IP-ASN,40027,Netflix,no-resolve
  - IP-ASN,55095,Netflix,no-resolve
# Disney 块（AS-DSS-ALL 六员：11251、22604 Disney Streaming，23344 DSS-EDGE，23286 Hulu，398849 DSS-CACHE，400805 DS-BACKBONE；企业网 ASN 如 AS8137 不设）
  - IP-ASN,11251,Disney,no-resolve
  - IP-ASN,22604,Disney,no-resolve
  - IP-ASN,23344,Disney,no-resolve
  - IP-ASN,23286,Disney,no-resolve
  - IP-ASN,398849,Disney,no-resolve
  - IP-ASN,400805,Disney,no-resolve
# TikTok 块（GEOSITE,tiktok 补域名层未登记的 TikTok 类域名；396986 Bytedance Inc.、138699 TIKTOK PTE. LTD.、150436 Byteplus Pte. Ltd.、11983 Tiktok U.S. Data Security Inc.；无 GEOIP 行）
  - GEOSITE,tiktok,TikTok
  - IP-ASN,396986,TikTok,no-resolve
  - IP-ASN,138699,TikTok,no-resolve
  - IP-ASN,150436,TikTok,no-resolve
  - IP-ASN,11983,TikTok,no-resolve
# Telegram 块（五员均为 Telegram Messenger Inc.）
  - IP-ASN,62041,Telegram,no-resolve
  - IP-ASN,59930,Telegram,no-resolve
  - IP-ASN,44907,Telegram,no-resolve
  - IP-ASN,62014,Telegram,no-resolve
  - IP-ASN,211157,Telegram,no-resolve
# Meta 块（32934 FACEBOOK、63293 FACEBOOK-OFFNET/CDN、54115 FACEBOOK-CORP、11917 WhatsApp；34825 Facebook Israel/Onavo 无宣告，不设）
  - IP-ASN,32934,Meta,no-resolve
  - IP-ASN,63293,Meta,no-resolve
  - IP-ASN,54115,Meta,no-resolve
  - IP-ASN,11917,Meta,no-resolve
# Twitter 块（13414、35995、54888 Twitter Inc.、63179 XAI/Twitter Inc.；63194 Crashlytics 现属 Google 生态，不设）
  - IP-ASN,13414,Twitter,no-resolve
  - IP-ASN,35995,Twitter,no-resolve
  - IP-ASN,54888,Twitter,no-resolve
  - IP-ASN,63179,Twitter,no-resolve
# AI 块（401518 OpenAI OpCo、399358 Anthropic；其余 AI 服务多在共享云，无自有 ASN 不设）
  - IP-ASN,401518,AI,no-resolve
  - IP-ASN,399358,AI,no-resolve
# 国内直连块（不设云 ASN 行）
  - GEOSITE,cn,DIRECT
  - GEOIP,CN,DIRECT,no-resolve
# Github 块（国内直连块之后；36459 GitHub, Inc.；不设 AS54113 Fastly）
  - IP-ASN,36459,Github,no-resolve
# AI 尾置（MATCH 之前）
  - GEOSITE,category-ai-!cn,AI
```

</details>

只引规则集、不抄直达行，会漏三类：

- 各集 ASN 宣告段的纯 IP（TikTok 无 IP 层、Telegram 与 Meta 的 ASN 段都在此类）；
- 国内长尾（GEOSITE,cn、GEOIP,CN）；
- AI 集外新域名（category-ai-!cn 尾置）。

### 引用示例

以 Google 一集为例，写法如下（只示父集三份，YouTube / Gemini / YTMusic 子集省略；全量 9 份见 Google 集 README）：

<details>
<summary>展开引用示例</summary>

```yaml
rule-providers:
  Google_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Process.yaml
    path: ./ruleset/Google_Process.yaml
    interval: 86400
    size-limit: 4000
  Google_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Domain.yaml
    path: ./ruleset/Google_Domain.yaml
    interval: 86400
    size-limit: 56000
  Google_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_IP.yaml
    path: ./ruleset/Google_IP.yaml
    interval: 86400
    size-limit: 24000

rules:
  - RULE-SET,Google_Process,Google
  - RULE-SET,Google_Domain,Google
  - RULE-SET,Google_IP,Google
  - IP-ASN,15169,Google,no-resolve
```

</details>

示例的 rule-provider 均未设 proxy: 字段，拉取走客户端默认通道、不经规则分流；

直连拉不到 raw.githubusercontent.com 的，先解决拉取通道（如给 provider 加 proxy: 指向可用策略组），否则规则本身无误也加载不进来。

示例里每份 rule-provider 都带 `size-limit`：按现行文件大小留余量取整，是防下载异常膨胀的上限。

警告：超限不是拒绝加载，内核截断响应体，截断后的列表仍可解析，使用者会得到静默残缺的规则集而无报错；文件长大后引用方必须同步调高，不得等更新失败才发现。

各集引用示例同此口径。

### 全量骨架代码

54 份 provider 与全部规则按上文骨架块序拼装如下（落点组名与各集示例一致，组须已在配置中定义）；只引部分集的，按块剪取。

<details>
<summary>展开全量骨架代码（54 份 provider + 规则顺序）</summary>

```yaml
rule-providers:
  # LAN 块
  LAN_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_Domain.yaml
    path: ./ruleset/LAN_Domain.yaml
    interval: 86400
    size-limit: 12000
  LAN_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_IP.yaml
    path: ./ruleset/LAN_IP.yaml
    interval: 86400
    size-limit: 2000
  # Spotify 块
  Spotify_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_Process.yaml
    path: ./ruleset/Spotify_Process.yaml
    interval: 86400
    size-limit: 1000
  Spotify_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_Domain.yaml
    path: ./ruleset/Spotify_Domain.yaml
    interval: 86400
    size-limit: 3000
  Spotify_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_IP.yaml
    path: ./ruleset/Spotify_IP.yaml
    interval: 86400
    size-limit: 1000
  # Google 块
  YTMusic_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Process.yaml
    path: ./ruleset/YTMusic_Process.yaml
    interval: 86400
    size-limit: 1000
  YTMusic_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Domain.yaml
    path: ./ruleset/YTMusic_Domain.yaml
    interval: 86400
    size-limit: 1000
  YouTube_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Process.yaml
    path: ./ruleset/YouTube_Process.yaml
    interval: 86400
    size-limit: 2000
  YouTube_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Domain.yaml
    path: ./ruleset/YouTube_Domain.yaml
    interval: 86400
    size-limit: 12000
  Gemini_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Process.yaml
    path: ./ruleset/Gemini_Process.yaml
    interval: 86400
    size-limit: 1000
  Gemini_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Domain.yaml
    path: ./ruleset/Gemini_Domain.yaml
    interval: 86400
    size-limit: 5000
  Google_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Process.yaml
    path: ./ruleset/Google_Process.yaml
    interval: 86400
    size-limit: 4000
  Google_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Domain.yaml
    path: ./ruleset/Google_Domain.yaml
    interval: 86400
    size-limit: 56000
  Google_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_IP.yaml
    path: ./ruleset/Google_IP.yaml
    interval: 86400
    size-limit: 24000
  # Apple 块
  Apple_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Process.yaml
    path: ./ruleset/Apple_Process.yaml
    interval: 86400
    size-limit: 2000
  Apple_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Domain.yaml
    path: ./ruleset/Apple_Domain.yaml
    interval: 86400
    size-limit: 60000
  Apple_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_IP.yaml
    path: ./ruleset/Apple_IP.yaml
    interval: 86400
    size-limit: 1000
  # Netflix 块
  Netflix_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Process.yaml
    path: ./ruleset/Netflix_Process.yaml
    interval: 86400
    size-limit: 1000
  Netflix_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Domain.yaml
    path: ./ruleset/Netflix_Domain.yaml
    interval: 86400
    size-limit: 3000
  Netflix_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_IP.yaml
    path: ./ruleset/Netflix_IP.yaml
    interval: 86400
    size-limit: 2000
  # Disney 块
  Disney_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Process.yaml
    path: ./ruleset/Disney_Process.yaml
    interval: 86400
    size-limit: 1000
  Disney_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Domain.yaml
    path: ./ruleset/Disney_Domain.yaml
    interval: 86400
    size-limit: 16000
  Disney_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_IP.yaml
    path: ./ruleset/Disney_IP.yaml
    interval: 86400
    size-limit: 4000
  # Emby 块
  Emby_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Process.yaml
    path: ./ruleset/Emby_Process.yaml
    interval: 86400
    size-limit: 1000
  Emby_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Domain.yaml
    path: ./ruleset/Emby_Domain.yaml
    interval: 86400
    size-limit: 1000
  # TikTok 块
  TikTok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Process.yaml
    path: ./ruleset/TikTok_Process.yaml
    interval: 86400
    size-limit: 1000
  TikTok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Domain.yaml
    path: ./ruleset/TikTok_Domain.yaml
    interval: 86400
    size-limit: 19000
  # Telegram 块
  Telegram_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Process.yaml
    path: ./ruleset/Telegram_Process.yaml
    interval: 86400
    size-limit: 1000
  Telegram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Domain.yaml
    path: ./ruleset/Telegram_Domain.yaml
    interval: 86400
    size-limit: 2000
  Telegram_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_IP.yaml
    path: ./ruleset/Telegram_IP.yaml
    interval: 86400
    size-limit: 1000
  # Meta 块
  Muse_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Muse_Process.yaml
    path: ./ruleset/Muse_Process.yaml
    interval: 86400
    size-limit: 1000
  Muse_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Muse_Domain.yaml
    path: ./ruleset/Muse_Domain.yaml
    interval: 86400
    size-limit: 1000
  Instagram_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Instagram_Process.yaml
    path: ./ruleset/Instagram_Process.yaml
    interval: 86400
    size-limit: 1000
  Instagram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Instagram_Domain.yaml
    path: ./ruleset/Instagram_Domain.yaml
    interval: 86400
    size-limit: 6000
  WhatsApp_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/WhatsApp_Process.yaml
    path: ./ruleset/WhatsApp_Process.yaml
    interval: 86400
    size-limit: 1000
  WhatsApp_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/WhatsApp_Domain.yaml
    path: ./ruleset/WhatsApp_Domain.yaml
    interval: 86400
    size-limit: 1000
  Meta_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Process.yaml
    path: ./ruleset/Meta_Process.yaml
    interval: 86400
    size-limit: 2000
  Meta_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Domain.yaml
    path: ./ruleset/Meta_Domain.yaml
    interval: 86400
    size-limit: 38000
  Meta_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_IP.yaml
    path: ./ruleset/Meta_IP.yaml
    interval: 86400
    size-limit: 8000
  # Twitter 块
  Grok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Process.yaml
    path: ./ruleset/Grok_Process.yaml
    interval: 86400
    size-limit: 1000
  Grok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Domain.yaml
    path: ./ruleset/Grok_Domain.yaml
    interval: 86400
    size-limit: 1000
  Twitter_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Process.yaml
    path: ./ruleset/Twitter_Process.yaml
    interval: 86400
    size-limit: 1000
  Twitter_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Domain.yaml
    path: ./ruleset/Twitter_Domain.yaml
    interval: 86400
    size-limit: 3000
  Twitter_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_IP.yaml
    path: ./ruleset/Twitter_IP.yaml
    interval: 86400
    size-limit: 2000
  # AI 块
  AI_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_Process.yaml
    path: ./ruleset/AI_Process.yaml
    interval: 86400
    size-limit: 2000
  AI_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_Domain.yaml
    path: ./ruleset/AI_Domain.yaml
    interval: 86400
    size-limit: 14000
  AI_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_IP.yaml
    path: ./ruleset/AI_IP.yaml
    interval: 86400
    size-limit: 1000
  # Domestic-Direct 块
  Domestic-Direct_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Process.yaml
    path: ./ruleset/Domestic-Direct_Process.yaml
    interval: 86400
    size-limit: 12000
  Domestic-Direct_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Domain.yaml
    path: ./ruleset/Domestic-Direct_Domain.yaml
    interval: 86400
    size-limit: 191000
  Domestic-Direct_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_IP.yaml
    path: ./ruleset/Domestic-Direct_IP.yaml
    interval: 86400
    size-limit: 1000
  # Github 块
  Github_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Process.yaml
    path: ./ruleset/Github_Process.yaml
    interval: 86400
    size-limit: 1000
  Copilot_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Copilot_Domain.yaml
    path: ./ruleset/Copilot_Domain.yaml
    interval: 86400
    size-limit: 2000
  Github_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Domain.yaml
    path: ./ruleset/Github_Domain.yaml
    interval: 86400
    size-limit: 7000
  Github_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_IP.yaml
    path: ./ruleset/Github_IP.yaml
    interval: 86400
    size-limit: 1000

rules:
  # LAN 块
  - RULE-SET,LAN_Domain,DIRECT
  - RULE-SET,LAN_IP,DIRECT
  # Spotify 块
  - RULE-SET,Spotify_Process,Spotify
  - RULE-SET,Spotify_Domain,Spotify
  - RULE-SET,Spotify_IP,Spotify
  # Google 块
  - RULE-SET,YTMusic_Process,Google
  - RULE-SET,YTMusic_Domain,Google
  - RULE-SET,YouTube_Process,Google
  - RULE-SET,YouTube_Domain,Google
  - RULE-SET,Gemini_Process,Google
  - RULE-SET,Gemini_Domain,Google
  - RULE-SET,Google_Process,Google
  - RULE-SET,Google_Domain,Google
  - RULE-SET,Google_IP,Google
  - IP-ASN,15169,Google,no-resolve
  # Apple 块
  - RULE-SET,Apple_Process,Apple
  - RULE-SET,Apple_Domain,Apple
  - RULE-SET,Apple_IP,Apple
  - IP-ASN,714,Apple,no-resolve
  - IP-ASN,6185,Apple,no-resolve
  - IP-ASN,31128,Apple,no-resolve
  # Netflix 块
  - RULE-SET,Netflix_Process,Netflix
  - RULE-SET,Netflix_Domain,Netflix
  - RULE-SET,Netflix_IP,Netflix
  - IP-ASN,2906,Netflix,no-resolve
  - IP-ASN,40027,Netflix,no-resolve
  - IP-ASN,55095,Netflix,no-resolve
  # Disney 块
  - RULE-SET,Disney_Process,Disney
  - RULE-SET,Disney_Domain,Disney
  - RULE-SET,Disney_IP,Disney
  - IP-ASN,11251,Disney,no-resolve
  - IP-ASN,22604,Disney,no-resolve
  - IP-ASN,23344,Disney,no-resolve
  - IP-ASN,23286,Disney,no-resolve
  - IP-ASN,398849,Disney,no-resolve
  - IP-ASN,400805,Disney,no-resolve
  # Emby 块
  - RULE-SET,Emby_Process,Emby
  - RULE-SET,Emby_Domain,Emby
  # TikTok 块
  - RULE-SET,TikTok_Process,TikTok
  - RULE-SET,TikTok_Domain,TikTok
  - GEOSITE,tiktok,TikTok
  - IP-ASN,396986,TikTok,no-resolve
  - IP-ASN,138699,TikTok,no-resolve
  - IP-ASN,150436,TikTok,no-resolve
  - IP-ASN,11983,TikTok,no-resolve
  # Telegram 块
  - RULE-SET,Telegram_Process,Telegram
  - RULE-SET,Telegram_Domain,Telegram
  - RULE-SET,Telegram_IP,Telegram
  - IP-ASN,62041,Telegram,no-resolve
  - IP-ASN,59930,Telegram,no-resolve
  - IP-ASN,44907,Telegram,no-resolve
  - IP-ASN,62014,Telegram,no-resolve
  - IP-ASN,211157,Telegram,no-resolve
  # Meta 块
  - RULE-SET,Muse_Process,Meta
  - RULE-SET,Muse_Domain,Meta
  - RULE-SET,Instagram_Process,Meta
  - RULE-SET,Instagram_Domain,Meta
  - RULE-SET,WhatsApp_Process,Meta
  - RULE-SET,WhatsApp_Domain,Meta
  - RULE-SET,Meta_Process,Meta
  - RULE-SET,Meta_Domain,Meta
  - RULE-SET,Meta_IP,Meta
  - IP-ASN,32934,Meta,no-resolve
  - IP-ASN,63293,Meta,no-resolve
  - IP-ASN,54115,Meta,no-resolve
  - IP-ASN,11917,Meta,no-resolve
  # Twitter 块
  - RULE-SET,Grok_Process,Twitter
  - RULE-SET,Grok_Domain,Twitter
  - RULE-SET,Twitter_Process,Twitter
  - RULE-SET,Twitter_Domain,Twitter
  - RULE-SET,Twitter_IP,Twitter
  - IP-ASN,13414,Twitter,no-resolve
  - IP-ASN,35995,Twitter,no-resolve
  - IP-ASN,54888,Twitter,no-resolve
  - IP-ASN,63179,Twitter,no-resolve
  # AI 块
  - RULE-SET,AI_Process,AI
  - RULE-SET,AI_Domain,AI
  - RULE-SET,AI_IP,AI
  - IP-ASN,401518,AI,no-resolve
  - IP-ASN,399358,AI,no-resolve
# 注意：GEOSITE,category-ai-!cn,AI 不在本块内生效，须剪切到全部块之后、MATCH 之前（见根 README「手动接入」骨架第 6 条），原地取消注释位置错误
  # Domestic-Direct 块
  - RULE-SET,Domestic-Direct_Process,DIRECT
  - RULE-SET,Domestic-Direct_Domain,DIRECT
  - RULE-SET,Domestic-Direct_IP,DIRECT
  - GEOSITE,cn,DIRECT
  - GEOIP,CN,DIRECT,no-resolve
  # Github 块
  - RULE-SET,Github_Process,Github
  - RULE-SET,Copilot_Domain,Github
  - RULE-SET,Github_Domain,Github
  - RULE-SET,Github_IP,Github
  - IP-ASN,36459,Github,no-resolve
  # AI 尾置（MATCH 之前）
  - GEOSITE,category-ai-!cn,AI
  # MATCH 收尾须落代理组，组名按自有配置填写（示例不含策略组与 MATCH 定义）
```

</details>

### no-resolve 口径

同一口径，两种引用法，按取舍选：

- 域名集（`_Domain`）与 GEOSITE 的规则行不带 `no-resolve`，靠域名本身比对，不涉及解析。
- IP 集（`_IP`）的规则行默认同样不带，这是**有意为之**（覆盖优先，即上面的写法）：内核会先把域名解析成 IP 再比对地址段，IP 集才能命中域名流量；代价是多一次解析，解析走向由 nameserver-policy 决定。
  - 延迟优先：给 _IP 的规则行加 no-resolve，省去为 IP 集触发的解析；代价是 IP 集只接得住目标本来就是 IP 的连接，域名流量纵然解析到集内地址段，也不会被它接住，覆盖明显变窄。此法下 _Domain、GEOSITE、GEOIP、IP-ASN 各行写法不变。仓库文档与各集示例口径不变（_IP 行不带），加 no-resolve 是使用者自选的取舍。
- GEOIP 与 IP-ASN 的规则行带 `no-resolve`，复用已解析出的 IP 比对。

目标本来就是 IP 时，IP 集、GEOIP、IP-ASN 行照常命中；域名行不命中。

## 进程规则怎么生效

_Process 文件里是 PROCESS-NAME 进程规则。Mihomo 靠配置项 find-process-mode 决定要不要为一条连接查找它由哪个应用/程序发起：

- **strict（默认，推荐）**：按需查找（官方称由内核判定是否启用），平时不查、开销小，进程规则照常命中。保持默认即可，不需要特意去开什么开关。
- **always**：始终查找——每条连接一进入就先查进程，命中最稳，但开销最大，只在 strict 下仍有个别进程规则漏命中时才用。
- **off**：关闭查找——所有进程规则一律不命中，且不报错（静默失效），只适合路由器等完全不用进程规则的场景。

图形客户端里叫法不一：strict 常显示为「智能 / 按需」、always 常显示为「总是 / 始终」，认准 always / strict / off 三个值即可。

本设置只影响 _Process 文件，_Domain 与 _IP 永远照常生效。Android 上进程名即应用包名，桌面端为程序进程名。

各集进程条目绝大多数是移动端应用包名，桌面与系统端进程名只在少数集里；逐集构成见「架构与口径」进程层构成。

条目与所在平台对不上时不会报错，只是不命中：

- 跨平台整套引用的人，须知道自己平台之外的那部分是静默失效的，
- 整应用命中还会连带该应用的广告、遥测与第三方域名一并命中，这也是进程层代价。

## iOS 怎么引

- iOS 上进程层整层静默失效：系统不提供发起应用信息，_Process 引了也不命中。iOS 只需引 _Domain 与 _IP 两层（34 份 / 7,489 条，按现行实数）。
- 本仓库是 Mihomo classical YAML。iOS 上可直引的是支持 Clash rule-provider 的客户端：ClashMi（Mihomo 内核）、Stash（自研 Clash 兼容引擎，非 Mihomo 内核）。
  - Surge、Loon、Shadowrocket、Quantumult X 不能直引本仓库格式。
- classical 集顺序逐条匹配，Stash 官方提示增多会增加匹配时间与内存，iOS Network Extension 内存上限 50 MB（iOS 15+）。
  - 全引域名与 IP 两层前先评估设备余量，可只引域名层加直达行。
- 无 GEOSITE 的客户端没有 GEOSITE 兜底，国内长尾与 AI 尾置补漏不存在；GEOIP 与 IP-ASN 同样依赖客户端数据库。

## 使用须知

1. 本仓库只提供规则数据文件，不提供任何代理节点、订阅或网络接入服务；规则要生效，需配合你自己的 Mihomo 配置与节点使用。引用请用 raw 直链并保留自动更新间隔；下载后静态使用跟不上持续修订。
2. 与预期不一致时，先核对配套配置的策略组与兜底设置，再判断是规则问题还是配置问题。
3. Temu、AliExpress、Lazada、Poizon 海外版、Shein、Keeta、Joybuy 及 Kwai 主域 kwai.com、snackvideo.com 在本仓库没有条目，其流量落配置的 MATCH；MATCH 落代理组时归代理，落 DIRECT 时直连，仓库本身不保证其落点。
4. 只分流 TikTok 本体者不能仅靠本集实现，TikTok 集是字节海外全家桶。
5. 固定版本引用：把直链里的 main 换成某次提交的完整 SHA，即锁定在那个版本，不再随 main 更新。
   - 取舍说清：示例默认引 main，是为了跟上每日巡检的更新；引完整 SHA 换来可复现，代价是冻结在旧版、修订不再自动跟进，按需要选一边。
   - 校验和：本地检出后运行 `python3 scripts/validate.py --checksums`，逐规则文件输出 SHA-256，与仓库规则文件逐一对照。

## 架构与口径

### 主本与独立集

厂商主本永远全量，不因拆分而瘦身。

「独立集」是围绕某个子服务自主体提取、单独成集供单独分流，并非主本条目的严格子集——以 Muse、Grok 两集为例，其条目与主本并不一一对应；

- Gemini_Domain 57 条中仅 5 条与主本逐字相同、Copilot_Domain 15 条中 6 条不在主本逐字内，余多为被主本宽后缀覆盖的子域具名补入；
- 与主本重合的部分属设计内，不是重复收录。

<details>
<summary>展开重复条目账目</summary>

条数上说清：全仓 7,809 条中，唯一条目 7,289 条，重复出现的 520 条全出于设计内重合：

- 提取集重合 323 条（涉及 318 个条目：313 个出现两次，5 个出现三次——DOMAIN-SUFFIX,ggpht.com、googlevideo.com、ytimg.com、youtubemusic.com 同见于 Google、YouTube、YouTube Music 三份域名文件，YouTube Music 的进程名同见于三份进程文件；313×1+5×2=323），
- 加字节双侧全包含共用根域在 TikTok 与 Domestic-Direct 双侧在册的 197 条（323+197=520，账面相符）。

</details>

父集与子集全引时，它们会被重复匹配，这是提取集模型的已知代价；只引一边，就没有这笔重复。

提取集的引用顺序见「手动接入」顺序骨架。

### ASN 不入集、由配置直达行承载

IP-ASN 不入集是设计选择，非内核不支持。

Mihomo 官方文档称 classical 支持除 RULE-SET、SUB-RULE 外的规则类型；2026-12-16 复核现行内核 v1.19.34：备有 ASN.mmdb 时，含 IP-ASN 的 classical 集正常加载；缺 ASN 数据库时整集不生效（ruleCount=0，日志报 ASN invalid / Can't find ASN.mmdb）。

故 ASN 放在配置直达行，落点、顺序与 no-resolve 在引用处显式可控，并避开各客户端对 IP-ASN 入集的支持差异。

TikTok 因此不设 `_IP` 文件，其纯 IP 覆盖由上文「手动接入」清单中的 4 条 IP-ASN 直达行承担；清单之外没有 TikTok 的 GEOIP 行，未登记的纯 IP 落点由配置的 MATCH 决定。

无 ASN 行的集，理由如下：

- LAN：标准地址段；
- Spotify：AS8403 无宣告，靠 1 条单点与域名；
- Emby：自建服无官方段，Flow UHD 例外不变；
- Domestic-Direct：云 ASN 即租户空间，靠 GEOSITE,cn、GEOIP,CN 与收窄后的 Domestic-Direct_IP。

### IP 集的来源与时效

_IP 集一般由厂商 ASN 现行宣告前缀（RIPEstat announced-prefixes，登记日期）或官方发布清单生成，collapse 后入集；现行例外登记在下表各行，不作通例。

禁止以 IRR 聚合、分配段代替宣告段。单点采样 origin 不作整段归属证据。

他家宣告段须有登记依据并在该集 README 逐条明示，否则删。

头注日期为最后修订日，不证明段的时效；段的依据为生成源登记与单点登记，无登记者按误入处理。

<details>
<summary>展开各集 IP 文件条数对账</summary>

各集条数逐文件对账如下：

| 文件 | 条数 | 依据或例外 |
| --- | --- | --- |
| Google_IP | 397 条 | （2026-12-16，goog.json 减 cloud.json 客户段的净段，GCP 租户与 Google Fiber 不收） |
| Meta_IP | 132 条 | （2026-12-16，四 ASN 现行宣告） |
| Disney_IP | 55 条 | （2026-12-16，六 ASN 现行宣告） |
| LAN_IP | 25 条 | （2026-12-16，私有、保留等标准地址段，不涉厂商宣告；224.0.0.0/4 与 240.0.0.0/4 为标准保留段、非厂商宣告，可合并为 224.0.0.0/3、未 collapse 至最简，保留组播/保留两类分列） |
| Netflix_IP | 23 条 | （2026-12-16，三 ASN 现行宣告，AWS 租户段不收；9.187.0.0/16、9.188.0.0/16 为 NETFLIX-GAMING 登记段） |
| Twitter_IP | 20 条 | （2026-12-15，与现行宣告基本吻合、非逐条等同，含现行无宣告的 104.244.41.0/24，及宽于现行宣告细段的聚合，如 104.244.44.0/22、185.45.4.0/22） |
| Telegram_IP | 15 条 | （2026-12-16） |
| Apple_IP | 19 条 | （2026-12-16 生成、2027-01-01 补 Apple Distribution International AS31128 现行宣告九段，含整个 17.0.0.0/8；57.102.0.0/15 宽于现行宣告） |
| Github_IP | 10 条 | （2026-12-16，官方 meta 核心与 hooks 段；9.234.98.160/28 与 9.234.98.176/28 两条可合并为 /27、未 collapse 至最简） |
| AI_IP | 7 条 | （2026-12-16 生成、2027-01-01 补 OpenAI AS401518 宣告 48.101.202.0/23 并 collapse，OpenAI 与 Anthropic 自有宣告及官方入站段） |
| Spotify_IP | 1 条 | （登记 /32 单点，dealer.spotify.com 现行解析得证，托管于 Google Cloud，非自有宣告；该单点不在 Google_IP 净段内） |
| Domestic-Direct_IP | 4 条 | （2026-12-16 爱奇艺 AS133865 宣告空间三段子集、未按该 AS 全宣告重生成，2027-01-01 补哔哩哔哩 AS140633 香港宣告段 103.151.150.0/23；阿里云、腾讯云租户空间不收） |

</details>

单点条目另行登记：

- 全仓 IPv4 /32 单点共 2 条（Spotify_IP 1 条、Telegram_IP 1 条即 194.221.250.50/32；IPv6 /128 单点为 0 条）。
- 另有 IPv6 /32 大段 22 条（Google_IP 12 条、Apple_IP 4 条、Netflix_IP 2 条、Telegram_IP、Github_IP、LAN_IP、Meta_IP 各 1 条），是大段、非单点，不计入单点登记。
- 单点地址时效最脆，复核到期见「更新与维护机制」。

### 宽条目捕获面登记

宽关键词与单标签后缀的捕获面明写：

- 全仓 DOMAIN-KEYWORD 7 条（Netflix 基础设施窄串 5 条、TikTok 的 tiktok 与 capcut 防漏例外 2 条，均为子串匹配，含该子串的无关主机名亦会被捕获）；
- 单标签 DOMAIN-SUFFIX 37 条（品牌 TLD 与本地后缀为主，android、chrome、hangout、nexus、youtube、google 等未委托标签会捕获任意同名内网后缀；gov.cn 匹配全部中国政府域名并直连）。

这是防漏优先的已知取舍，方向分三侧：

- 关键词 7 条与 Google、YouTube、Apple 的单标签后缀 16 条在代理侧，
- LAN 本地后缀 11 条在本地侧，
- Domestic-Direct 的品牌 TLD 10 条（alibaba、alipay、taobao、unicom、baidu、tmall、weibo、icbc、sina、sohu）在直连侧；
- 另 gov.cn 亦直连（非单标签，不计入 37 条）。

分工说清：宽关键词与单标签后缀是防漏的已知取舍；多租户共用平台整段宁可漏、不可误杀（见「分流理念」）。两者一防漏、一防误杀，不冲突。

### 进程层构成

各集进程条目的平台构成（2026-12-26 逐份实数：20 份 _Process 文件、320 条，全部为 PROCESS-NAME，不设复合规则）：

绝大多数是移动端应用包名。桌面与系统端进程名只在少数集里：

| 集 | 构成 |
| --- | --- |
| Apple | 21 条中，Android 包名 7 条，苹果系统端与 Windows 进程名 14 条 |
| Emby | 4 条中，Windows 进程名 2 条 |
| Github | 3 条中，桌面进程名 2 条 |
| Google 主本 | 41 条中，Windows 进程名 1 条 |
| Telegram | 12 条中，桌面进程名 3 条 |
| Domestic-Direct | 154 条中，Windows 进程名 2 条（Binance.exe、OKX.exe） |
| Meta 与 WhatsApp | Meta 16 条与 WhatsApp 5 条中，桌面进程名各 3 条 |
| Spotify | 8 条中，桌面进程名 2 条 |
| Twitter 与 Grok | Twitter 4 条与 Grok 3 条中，桌面进程名各 2 条（Cursor、Cursor.exe） |

其余各集，全是移动端包名。

### 只收官方

所有服务只收官方域名、IP 与应用，第三方服务与第三方服务器不收。

例外逐类登记如下，口号不覆盖例外：

- Flow UHD 为点名服务器例外；
- 客户端工具的官方域名保留（Telegram、Emby 等集内第三方客户端按工具性质保留其官方域名；通用第三方播放器进程不收，Telegram 专用客户端进程明示保留）；
- 收购资产与防御注册按官方持有保留，防御注册不等于现行服务入口。

收录口径一并登记：

- **代理软件禁收**：代理、VPN、翻墙、内网穿透软件的本体、面板、官网、下载与 API 一律不收；getoutline.org 为 Alphabet/Jigsaw 自家产品，随 Google 集例外保留。字面相似的厂商内部基础设施命名不按代理软件误伤。
- **IP 检测站不收**：本体为 IP 检测 / 查询的站点不入集，也不为此另设显式规则；无显式规则接住时落 MATCH，配置层兜底另论。

- **多租户托管、函数、数据库、对象存储与博客平台的整段后缀不收**，如 github.io、Blogspot 各国后缀、appspot.com、firebaseapp.com、aliyuncs.com、myqcloud.com。
  - 只收厂商自有服务域名与经证据闭环的精确租户主机。
  - 租户站点流量不因托管平台归属被吸入厂商集。
  - 厂商自有 CDN 与资产命名空间不是租户独立站点，按自有服务收录。
  - 平台自有服务命名空间整段按生态归属收录并登记在案：国外 AI 平台的 hf.space、v0.app 等在 AI 集，腾讯 EdgeOne 的 edgeone.cool 等在国内直连集，名单见 MAINTENANCE 内容检查第 6 项。
- **零自建为原则**：规则须有公开作者的出处，拿不准归属的，不入集。
  - 极少数无出处却经实证确认的，是破例，不是通例，按点名登记在案，才保留。
  - 已登记的破例形态：LAN 的 home 等本地后缀、Domestic-Direct 的 gov.cn 整段，均非公开作者清单条目形态，按实证确认保留，登记于 MAINTENANCE 内容检查第 2 项。

基础设施域名按服务实际接入点收录精确主机或精确后缀，如 AI 集的 DOMAIN-SUFFIX,chatgpt.livekit.cloud 与 DOMAIN-SUFFIX,chatgpt.turn.livekit.cloud、Github 集的 Azure 与 S3 精确主机名，不整段收共享云后缀。

GEOSITE 分类若混装第三方清单（如 category-emby 的公共服清单，以 v2fly geosite 数据为准），不作兜底推荐。

### 国内直连伞形制

国内直连集（Domestic-Direct）按主流厂商伞形收录；走向与字节唯一例外见「分流理念」，顺序见上文「手动接入」第 3 条。

- 交易所四家（币安、OKX、Gate、Bybit）为用户点名直连例外，与国内主要银行维持专套收录；其 IP 若在云上，不以云段、云 ASN 接。
- 未入集的国内服务由 GEOSITE,cn 兜底直连。

### AI 集范围

AI 集只收没有总公司集的海外 AI 服务。

有总公司集的归各自公司集：

- Gemini 入 Google 集、Grok 与 Grok Build（原 Cursor）入 Twitter 集、
- Meta AI 与 Muse 入 Meta 集、GitHub Copilot 入 Github 集。

非 AI 且非 AI 开发工具、协议、目录的服务不寄放本集。ai.com 为独立 AI 服务，非 OpenAI 域名。

## 数据来源与致谢

规则条目绝大多数整理自公开作者项目；极少数点名破例（LAN 的 home 等本地后缀、Domestic-Direct 的 gov.cn 整段）与按厂商官方清单、ASN 宣告生成的 IP 段为例外，登记在案。现行同步条目整理自以下公开作者项目，交叉比对后合并，在此致谢：

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)
- [ddranic/ios-proxy-rules](https://github.com/ddranic/ios-proxy-rules)
- [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)
- [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)
- [Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip)
- [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)
- [MagicRule](https://magicrule.pages.dev/)（原 GitHub 仓已迁至新站；规则索引与代理加速站：自动抓取收录第三方清单，不托管原始内容；经其转手的条目，原始出处为被索引的第三方项目；巡检看其索引更新发现第三方清单变化，条目出处与许可仍归被索引的第三方）

另有少量 blackmatrix7/ios_rule_script 存量条目：该项目已停更，条目保留在册、不再作为同步来源。

## 更新与维护机制

- **同步节奏**：每天 08:00（中国标准时间，UTC+8）巡检「数据来源与致谢」所列八家现行同步来源的公开更新（blackmatrix7 存量不再同步），逐份比对；无更新的来源不重复处理。
- **并入方式**：新增条目过归属核对与双闸过滤且在既定原则覆盖内的，自动并入并升补丁版；其余只登记、不并入。
- **人工裁定**：作者删除的、归属存疑的、与既定裁定冲突的，不自动处理，由维护者逐项裁定；已剔除的登记在案，不被自动带回。
- **伞形制范围**：国内直连集按国内厂商伞形同步（见「架构与口径」），伞形范围外的新增一律只登记待裁。
- **点名破例与观察名单**：破例条目与待观察条目由人工维护，同步时不自动增删。
- **复核到期**：_Process 条目随每日巡检核对；_Process 与单点条目整批复核到期日定为 2027-03-09，到期未复核的包名与单点条目进观察名单。
- **版本演变**记在 [CHANGELOG.md](CHANGELOG.md) 里。
- **维护清单**：完整的维护方法与检查清单见 [MAINTENANCE.md](MAINTENANCE.md)。

## 免责声明

1. 本仓库内容仅供网络流量管理、分流配置的学习与研究使用，不构成任何形式的使用建议或保证。
2. 规则整理自第三方公开清单，虽经交叉比对与逐条审计，仍不保证完整、准确与时效；服务商的域名与 IP 段随时变更，滞后或个别有误在所难免。
3. 本仓库与所涉公司、产品与服务无隶属、合作或授权关系；名称仅用于说明归属，商标与权利归各自权利人。
4. 使用者须自行确认使用行为符合所在地法律法规与所用服务的条款；因使用本仓库内容产生的后果由使用者自行承担。
5. 本仓库维护者保留随时修订本声明与仓库内容的权利；继续使用本仓库内容，视为接受本声明的当前版本。

## 许可与版权

- 规则数据的版权归各原始作者所有，使用与再分发须遵守各来源项目自己的许可协议（见「数据来源与致谢」）。
- 各来源的许可逐家列明如下（2026-12-07 按各项目仓库现行许可文件核对，blackmatrix7 一行于 2026-12-08 补核）：

| 来源 | 许可 | 许可文本 |
| --- | --- | --- |
| v2fly/domain-list-community | MIT License | [LICENSE](https://github.com/v2fly/domain-list-community/blob/HEAD/LICENSE) |
| MetaCubeX/meta-rules-dat | GNU GPL v3 | [LICENSE](https://github.com/MetaCubeX/meta-rules-dat/blob/HEAD/LICENSE) |
| ddranic/ios-proxy-rules | MIT License | [LICENSE](https://github.com/ddranic/ios-proxy-rules/blob/HEAD/LICENSE) |
| ACL4SSR/ACL4SSR | CC BY-SA 4.0 | [LICENCE](https://github.com/ACL4SSR/ACL4SSR/blob/HEAD/LICENCE) |
| DustinWin/ruleset_geodata | GNU GPL v3 | [LICENSE](https://github.com/DustinWin/ruleset_geodata/blob/HEAD/LICENSE) |
| Loyalsoldier/geoip | CC BY-SA 4.0 | [LICENSE](https://github.com/Loyalsoldier/geoip/blob/HEAD/LICENSE) |
| Aethersailor/Custom_OpenClash_Rules | CC BY-SA 4.0 | [LICENCE](https://github.com/Aethersailor/Custom_OpenClash_Rules/blob/HEAD/LICENCE) |
| MagicRule<br>（magical404） | MIT License<br>（原仓登记，仅及索引站本身；其索引的第三方规则各受原项目许可约束） | 原仓已迁至新站，现行站点未见许可文本 |
| blackmatrix7/ios_rule_script<br>（存量条目来源，已停更、不再同步） | GNU GPL v2 | [LICENSE](https://github.com/blackmatrix7/ios_rule_script/blob/HEAD/LICENSE) |

- 本仓库没有逐条条目的来源映射表：条目经多源合并、逐条审计后按集编排，单条的原始出处以各来源项目的对应清单为准。
  - 无逐条映射的后果明写：再分发者无法逐条区分 GPL 与 CC BY-SA 来源条目，须按最严口径同时遵守上表全部许可。
- 本仓库的整理、审计与编排部分以 CC BY-SA 4.0 发布（仅及整理、审计与编排部分，不覆盖原始条目），全文见根目录 LICENSE；转载或再分发请注明出处，改编须以相同许可共享。

## 反馈方式

- 发现条目归属错误、遗漏或已失效，请到 [GitHub Issues](https://github.com/PuthsenTaylor/Mihomo-RuleSets/issues) 反馈，并注明涉及的文件名与具体条目，以便核查。
- 原作者对条目的整理方式有异议，也请通过 Issues 联系。
- 与规则无关的问题（如 Mihomo 内核或客户端本身的故障），请到对应项目的官方渠道反馈，本仓库无法处理。

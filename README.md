# Mihomo-RuleSets

[![Last Commit](https://img.shields.io/github/last-commit/PuthsenTaylor/Mihomo-RuleSets)](https://github.com/PuthsenTaylor/Mihomo-RuleSets/commits/main)
![Format](https://img.shields.io/badge/Mihomo-classical%20rule--provider-blue)

自建 Mihomo 分流规则集（Rule Set）合集：多家公开作者规则全量合并、逐条审计、零自建，供 Mihomo 内核以 rule-provider（classical）方式加载。

全仓已经过逐条普查细审：每条域名与每个 IP 段逐一核验归属，并过误杀与无用两道过滤——多租户共用平台整段、别家宣告的地址段、已注销域名等一律剔除。

另以负探针反向核查：未收录的服务应落兜底，不得被任何集误捞。全部集经 Mihomo 内核实载验证，运行时计数与文件条数逐份一致。

文件直链格式：`https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/<文件夹>/<文件名>`（每组一个文件夹，点进文件夹可看该组的域名集、IP 集与该组说明）

## 特性

- **多源交叉比对**：同一服务取多家作者数据的并集，单家独有条目逐条复核后才收，不整包照收任何一家。
- **双闸过滤**：误杀闸拦多租户共用平台整段与泛关键词，无用闸拦被宽条目遮蔽的冗余、已关停服务的死条目。
- **每日巡检**：每天 08:00（CST）巡检各来源作者的更新，并入与裁定的具体方式见下文「更新与维护机制」。
- **方法公开**：本仓库的维护方法与完整检查清单见 [MAINTENANCE.md](MAINTENANCE.md)。

## 分流理念

- **按公司归属分流**：谷歌走谷歌、苹果走苹果，有总公司归属的服务只进总公司集，不按地理名单混编。
- **国外全代理、国内全直连**：海外服务的第一命中落自家代理策略组，不落漏网、不落直连；国内服务一律直连，在服务商眼中始终是国内 IP，账号风控画像连贯。
  国内厂商旗下海外面随伞直连（直连不通属国内用户正常结果）；TikTok、Temu、AliExpress 等独立海外品牌不按国内算，归代理侧、不入直连集。
- **宁可漏、不可误杀**：多租户共用平台的整段域名不入集，宁可让个别域名走兜底，也不劫持无关流量。
- **零自建**：每条规则均有公开作者出处，不凭空编写域名；拿不准归属的条目不入集。极少数无作者出处、但经实证确认归属的条目，按点名破例单独登记保留，不在此限。
- **字节跳动三分离**：海外字节（TikTok、CapCut、Lark 海外版、BytePlus 等）与全球共用基础设施归 TikTok 集走代理，国内字节（抖音、头条、飞书、火山引擎等）不进海外集，归国内直连集走直连，两边彻底划开。

## 数据来源与致谢

本仓库不生产原始规则。全部条目整理自以下八家公开作者项目的当前版本，逐家交叉比对后合并，在此一并致谢：

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)
- [ddranic/ios-proxy-rules](https://github.com/ddranic/ios-proxy-rules)
- [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)
- [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)
- [Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip)
- [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)
- [MagicRule](https://magicrule.pages.dev/)（原 [GitHub 仓](https://github.com/magical404/MagicRule) 已迁至新站）

历史条目中另有少量出自 blackmatrix7/ios_rule_script 的存量条目：该项目已停止更新，其存量条目按既定口径保留在册、不再作为同步来源。

广告集（Ads）为专项来源，不并入上述八家分流来源口径：主源 [privacy-protection-tools/anti-AD](https://github.com/privacy-protection-tools/anti-AD)（MIT），补充来源为 bett-rules / v2fly 系 geosite 分类 category-ads-all；其同步与排除口径见 [MAINTENANCE.md](MAINTENANCE.md) 的 Ads 专项登记。

各条目的具体归属以维护记录为准；如原作者对条目的整理方式有异议，请通过 Issues 联系，将及时处理。

## 一键使用：覆写脚本（推荐）

不想自己写规则的，直接用配套覆写脚本 **MihomoOverride.js**：在支持 JavaScript 覆写的 Mihomo 客户端中，把脚本地址填入覆写（脚本）一栏即可。

脚本保留你订阅自带的节点与传输参数，只重建 DNS、嗅探、全套策略组、本仓库全套规则集的引用与全部分流规则。脚本本身不包含任何节点信息，节点全部来自你自己的订阅。

脚本地址（raw 直链，可直接粘贴到客户端）：

```
https://gist.github.com/PuthsenTaylor/6d3a119274d974d6dbadf6c05e669ccd/raw/MihomoOverride.js
```

脚本版本与本仓库配套维护、同步更新。用脚本接入后，无需再按下面的手动方式逐个添加 rule-provider。

## 架构与口径

- **ASN 不入集、由配置直达行承载**
  classical 规则集只要混入一条 IP-ASN 条目，整份集在内核运行时会加载为零，因此本仓库所有 IP 集均不收 IP-ASN。
  字节海外、Telegram、Meta 与腾讯的 ASN 覆盖，改由配套配置中的 IP-ASN 直达行按号精确承载；使用覆写脚本接入时，脚本会一并写入这些直达行。
  这也是 TikTok 不单设 `_IP` 文件的原因：其 IP 侧覆盖由 ASN 直达行与 GEOIP 兜底承担。
- **国内直连伞形制**
  国内直连集（Domestic-Direct）按国内厂商伞形全量收录，厂商的全部产品线均走直连，旗下海外面随伞直连（国内用户直连不通属正常结果）。
  主要厂商包括腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、小米、华为等，以及三家运营商、物流快递、家电、游戏、媒体、证券、教育等国内行业服务（完整分组见该集 README）。
  TikTok、Temu、AliExpress、Lazada、Poizon 海外版等独立海外品牌除外，仍归代理侧。交易所 5 家与银行 8 家维持专套收录。未入集的国内服务由 GEOSITE,cn 兜底直连。
- **广告集口径**
  Ads 集只收广告投放与广告追踪域名、指向 REJECT，与各厂商集方向天然不同：它按「域名是不是广告本业」收录，不按厂商归属。与厂商集在册域名冲突时逐条分级——广告投放本业（如 admob、doubleclick、穿山甲、阿里妈妈）保留在本集并登记集间覆盖关系；厂商功能、统计、推送、公共 CDN 与冻结条目一律按排除清单剔除（见 MAINTENANCE.md 专项登记），宁可漏拦一个广告，也不误掐一个功能域名。本集只有域名层；现行配套配置（三件套）未引用本集，是否接入另行裁定。
- **AI 集范围**
  AI 集只收没有总公司集的海外 AI 服务，全量收录（ChatGPT、Claude、Perplexity、Mistral、Midjourney、Runway、Suno、Cursor 等）。
  有总公司集的 AI 服务归各自公司集：Google 的 AI 入 Google 集、Grok 入 Twitter 集、Meta AI 入 Meta 集。
  微软 Copilot 与 JetBrains AI 属 AI 服务本体，按本体留在 AI 集；GitHub Copilot 有总公司集、归 Github 集，不在 AI 集；非 AI 服务不以厂商从属寄放本集。

## 文件清单

全仓 53 份文件，共 120,378 条，按服务分为 15 个文件夹。各集原则上按域名与 IP 拆分为 `_Domain` / `_IP` 双文件，只有域名文件的集见本段末尾说明；Google 文件夹另有 YouTube、Gemini、YouTube Music 三份自主体提取的独立域名集，以及 Google、YouTube、Gemini、YouTube Music 四份自主体提取的应用进程集（`_Process`，供开启「查找应用进程」的客户端按 App 分流）；Apple 文件夹另有 Apple_Process v1.0.0/19 一份（苹果全线应用进程）；Netflix 文件夹另有 Netflix_Process v1.0.0/3 一份（奈飞全线应用进程）；Disney 文件夹另有 Disney_Process v1.0.0/5 一份（迪士尼全线应用进程）；Emby 文件夹另有 Emby_Process v1.0.1/7 一份（Emby 官方应用与服务器、第三方客户端应用进程）；TikTok 文件夹另有 TikTok_Process v1.0.0/11 一份（TikTok 各区域本体与 Lite、Pro 版、Studio、Shop Seller、CapCut 海外版、Lemon8 应用进程）；Spotify 文件夹另有 Spotify_Process v1.0.0/6 一份（Spotify 全线应用进程）；Telegram 文件夹另有 Telegram_Process v1.0.0/12 一份（Telegram 官方客户端与现行活跃第三方客户端应用进程）；Twitter 文件夹另有 Twitter_Process v1.0.0/3、Grok_Process v1.0.0/1 两份（X 本体、X-Lite 与 Grok 独立 App 应用进程，提取集与域名侧同模型）；Meta 文件夹另有 Meta_Process v1.0.0/12、Instagram_Process v1.0.0/4、WhatsApp_Process v1.0.0/2、Muse_Process v1.0.0/1 四份（Meta 全线应用进程，提取集与域名侧同模型）；Github 文件夹另有 Github_Process v1.0.0/3 一份（GitHub 移动 App 与 GitHub Desktop 应用进程）；AI 文件夹另有 AI_Process v1.0.0/14 一份（ChatGPT、Claude、Perplexity、微软 Copilot、Manus 等无总公司集海外 AI 服务官方 App 应用进程）；Domestic-Direct 文件夹另有 Domestic-Direct_Process v1.0.2/70 一份（国内头部 App 与交易所客户端应用进程）；YouTube、Gemini、YouTube Music 三个子服务不单设 IP 集，其 IP 流量由全家共用的 Google_IP 承载（前缀同属全家 ASN 宣告、不可按服务拆分，IP 层经审计定性为「无此层」）、Meta 文件夹另有 Instagram、WhatsApp、Muse 三份、Twitter 文件夹另有 Grok 一份、Github 文件夹另有 Copilot 一份（均供单独分流；各家主本仍为包含全部服务的全量）；Grok 不单设 IP 集（其实测解析落点为 Cloudflare 共享 anycast 地址段、无 xAI 专属可拆分宣告，IP 层经审计定性为「无此层」，由全家共用的 Twitter_IP 承载）；Github 不单设 IP 集（Github 的 IP 段与云厂商共享，按既定口径不建 IP 集）；Copilot 不单设进程集（其独立形态 Copilot CLI 的进程名与微软 Copilot 的 Windows 应用进程同名、靠进程名无法区分，桌面 App 进程名无官方逐字证据，其余形态均由宿主 App 进程承载，进程层经审计定性为「无此层」）；Emby 不单设 IP 集（服务器由使用者自选、自建，无官方地址段，IP 层经审计定性为「无此层」）；Disney 不单设 IP 集（投递走共享 CDN、无迪士尼专属宣告段，IP 层经审计定性为「无此层」），TikTok 不单设 IP 集、其 IP 侧覆盖由 ASN 直达行承载（见上文「架构与口径」）。

点进文件夹可看该组的文件、版本、条数与接入示例。

| 文件夹 | 文件 | 条数 | 内容 |
| --- | --- | --- | --- |
| [LAN](LAN/) | LAN_Domain v2.5.5、LAN_IP v2.5.1 | 173 | 局域网本地域名与私有、保留等 IP 地址段 |
| [Ads](Ads/) | Ads_Domain v1.0.0 | 101,096 | 广告投放与广告追踪域名屏蔽集（anti-AD 为主源、category-ads-all 为补充，逐条过误杀闸，排除清单见 MAINTENANCE 专项登记；只有域名层，IP 与进程层经审计定性为「无此层」） |
| [Google](Google/) | Google_Domain v2.5.15、YouTube_Domain v1.0.1、Gemini_Domain v1.0.1、YTMusic_Domain v1.0.0、Google_IP v2.5.4、Google_Process v1.0.1、YouTube_Process v1.0.0、Gemini_Process v1.0.0、YTMusic_Process v1.0.0 | 7,946 | 谷歌全线服务全量主本（YouTube、Gmail、Gemini 等全在内），YouTube、Gemini、YouTube Music 另有独立提取集可单独分流，谷歌全球 IP 地址段，以及全家应用进程集（YouTube、Gemini、YouTube Music 另有独立进程提取集） |
| [Apple](Apple/) | Apple_Domain v2.5.12、Apple_Process v1.0.0、Apple_IP v2.5.1 | 914 | iCloud、App Store、Apple Music 等苹果全线服务与苹果全球 IP 地址段 |
| [Netflix](Netflix/) | Netflix_Domain v2.5.2、Netflix_Process v1.0.0、Netflix_IP v2.5.6 | 1,147 | Netflix、Fast.com 等奈飞服务、奈飞全线应用进程与奈飞全球 IP 地址段 |
| [Disney](Disney/) | Disney_Domain v2.5.5、Disney_Process v1.0.0 | 225 | Disney+、Hulu、ESPN、Marvel 等迪士尼家族服务与迪士尼全线应用进程 |
| [Emby](Emby/) | Emby_Domain v2.5.5、Emby_Process v1.0.1 | 19 | Emby 官方服务与 Infuse、VidHub 等第三方客户端服务域名及应用进程 |
| [TikTok](TikTok/) | TikTok_Domain v2.5.5、TikTok_Process v1.0.0 | 272 | TikTok、CapCut、BytePlus 等字节跳动海外服务及全球共用基础设施 |
| [Spotify](Spotify/) | Spotify_Domain v2.5.3、Spotify_Process v1.0.0、Spotify_IP v2.5.1 | 42 | Spotify、Anchor 等服务、Spotify 全线应用进程与 Spotify 全球 IP 地址段 |
| [Telegram](Telegram/) | Telegram_Domain v2.5.2、Telegram_Process v1.0.0、Telegram_IP v2.5.7 | 55 | Telegram、Telegra.ph、TON 等服务与 Telegram 全球 IP 地址段 |
| [Meta](Meta/) | Meta_Domain v2.5.7、Instagram_Domain v1.0.0、WhatsApp_Domain v1.0.0、Muse_Domain v1.0.0、Meta_IP v2.5.7、Meta_Process v1.0.0、Instagram_Process v1.0.0、WhatsApp_Process v1.0.0、Muse_Process v1.0.0 | 790 | Meta 全线服务全量主本，Instagram、WhatsApp、Muse（Meta AI）另有独立提取集可单独分流，以及 Meta 全球 IP 地址段 |
| [Twitter](Twitter/) | Twitter_Domain v2.5.2、Grok_Domain v1.0.0、Twitter_Process v1.0.0、Grok_Process v1.0.0、Twitter_IP v2.5.4 | 53 | X / Twitter 全量主本，Grok（xAI）另有独立提取集可单独分流或改指 AI 组，X 与 Grok 全线应用进程，以及 X 全球 IP 地址段 |
| [Github](Github/) | Github_Domain v1.0.1、Copilot_Domain v1.0.0、Github_Process v1.0.0 | 88 | GitHub 全量主本（代码托管与 API、GitHub Pages、容器镜像、企业云、状态页与官方博客，及 GitHub Copilot、npm、Actions 制品存储等自家子服务），Copilot 另有独立提取集可单独分流或改指 AI 组，应用进程另有全量进程集（Copilot 无独立进程集） |
| [AI](AI/) | AI_Domain v2.5.16、AI_Process v1.0.0、AI_IP v2.5.1 | 220 | ChatGPT、Claude、Perplexity 等无总公司集的海外 AI 服务（全量收录）与全线官方 App 应用进程 |
| [Domestic-Direct](Domestic-Direct/) | Domestic-Direct_Domain v2.6.19、Domestic-Direct_Process v1.0.2、Domestic-Direct_IP v2.5.8 | 7,338 | 伞形国内直连：腾讯、阿里、京东、百度、字节国内、美团、网易、快手、小米、华为等国内厂商全量产品线，以及云服务、物流、家电、游戏、媒体、金融等国内行业服务（分组名单见该集 README） |

## 手动接入：rule-provider

也可以在 Mihomo 配置中以 rule-provider 逐个引入，按需选用，不必全套照搬：

```yaml
rule-providers:
  Google_Domain:
    type: http
    behavior: classical
    format: yaml
    url: "https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Domain.yaml"
    path: ./ruleset/Google_Domain.yaml
    interval: 86400

rules:
  - RULE-SET,Google_Domain,Google
  - RULE-SET,Google_IP,Google
# 使用代理软件自身数据库兜底
  - GEOSITE,google,Google
  - GEOIP,google,Google,no-resolve
```

引用时的 `no-resolve` 口径：

- 域名集（`_Domain`）与 GEOSITE 的规则行不带 `no-resolve`，靠域名本身比对，不涉及解析。
- IP 集（`_IP`）的规则行同样不带，这是**有意为之**：内核为比对地址段，会先经本地 DNS 把域名解析成 IP，IP 集规则才能对域名流量真正命中；解析走向由配置中的 nameserver-policy 分流决定。
- GEOIP 与 IP-ASN 的规则行带 `no-resolve`，直接复用已解析出的 IP 比对，不重复触发解析。

目标本来就是 IP 时，各行均照常命中。

## 更新与维护机制

- **同步节奏**：每天 08:00（CST）巡检上述八家来源的公开更新，逐份比对；无更新的来源不重复处理。
- **并入方式**：作者新增且通过归属、误杀、无用三道审计、且落在既定原则覆盖范围内的条目，自动并入对应集并升补丁版；过不了闸、或原则覆盖不了的新增只登记、不并入。
- **人工裁定**：作者删除的条目、归属存疑的新增、以及与本仓库既定裁定冲突的内容，不自动处理，攒齐后由维护者逐项裁定。已被裁定剔除的内容登记在案，作者再发也不会被自动带回。
- **伞形制范围**：国内直连集按国内厂商伞形同步（见「架构与口径」），伞形范围外的新增一律只登记待裁。
- **点名破例与观察名单**：少量无作者出处但经实证确认的破例条目、以及状态待观察的条目，由人工维护，同步时不自动增删。

## 使用须知

1. 本仓库只提供规则数据文件，不提供任何代理节点、订阅或网络接入服务；规则要生效，需配合你自己的 Mihomo 配置与节点使用。
2. 规则按「特性」与「分流理念」中的口径整理，与你的预期不一致时，请先核对配套配置中的策略组与兜底设置，再判断是规则问题还是配置问题。
3. 引用地址请用 raw 直链并保留自动更新间隔；把文件下载后静态使用，将无法跟上各来源的持续修订。
4. 各集可独立取舍：只用其中几份时，配套的 GEOSITE / GEOIP 兜底请按你自己的配置习惯补齐，避免未收录服务无处落点。

## 免责声明

1. 本仓库内容仅供网络流量管理、分流配置的学习与研究使用，不构成任何形式的使用建议或保证。
2. 规则数据整理自第三方公开清单，尽管经过交叉比对与逐条审计，仍不保证其完整性、准确性与时效性；各服务商的域名与 IP 段随时可能变更，规则滞后或个别条目有误在所难免。
3. 本仓库与条目所涉的任何公司、产品与服务均无隶属、合作或授权关系；文中提及的名称仅用于说明规则的归属对象，相关商标与权利归其各自权利人所有。
4. 使用者应自行确认其使用行为符合所在地法律法规与所用服务的服务条款；因使用本仓库内容产生的任何后果，由使用者自行承担，与本仓库维护者无关。
5. 本仓库维护者保留随时修订本声明与仓库内容的权利；继续使用本仓库内容，视为接受本声明的当前版本。

## 许可与版权

- 本仓库所收录规则数据的版权归各原始作者所有，其使用与再分发应遵守各来源项目各自的许可协议（见「数据来源与致谢」中的链接）。
- 本仓库的整理、审计与编排成果，如需整体转载或再分发，请注明出处为本仓库，并遵守上一条中各来源的许可要求。
- 本仓库的整理、审计与编排部分以 CC BY-SA 4.0 许可发布，全文见仓库根目录的 LICENSE 文件；署名时请注明本仓库出处，改编与再分发须以相同许可共享。

## 反馈方式

- 发现条目归属错误、遗漏或已失效，请到 [GitHub Issues](https://github.com/PuthsenTaylor/Mihomo-RuleSets/issues) 反馈，并注明涉及的文件名与具体条目，以便核查。
- 与规则无关的问题（如 Mihomo 内核或客户端本身的故障），请到对应项目的官方渠道反馈，本仓库无法处理。

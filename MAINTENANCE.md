# 维护方法与检查清单

本仓库的每条规则都不是整包照收来的：来源数据先要过比对、再逐项检查，最后才并入。这份文档公开本仓库的维护方法与完整检查清单，让使用者能核对每条规则的来历与去留依据。

本清单现行沿袭口径为 58 项，其中可逐项点数者 56 个：比对来源 20 个单位（上游作者 8 家、权威资料 10 类、本仓库规矩 2 条）、内容检查 17 项、形式检查 13 项、流程检查 6 项。下文按此结构逐项列明。

## 一、比对来源

新增与复核一条规则时，不只看一家作者，而是三面交叉对齐：

**上游作者（8 家）**

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)
- [ddranic/ios-proxy-rules](https://github.com/ddranic/ios-proxy-rules)
- [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)
- [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)
- [Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip)
- [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)
- [MagicRule](https://magicrule.pages.dev/)（原 GitHub 仓已迁至新站）

**权威资料（十类）**

- 厂商官方文档与官方域族清单：以服务商自己公布的域名与接入说明为准。
- RDAP 注册信息：注册商、注册人与锁定状态，用来确认域名到底归谁持有。
- 双公共 DoH 解析：两家公共解析器交叉核对域名的实际解析结果。
- NS 委托：权威 DNS 委托指向谁，域名就实际受谁控制，是归属判定的硬证据。
- RIPEstat / BGP 宣告数据：IP 段由哪个自治系统（AS）实际宣告、登记主体是谁。
- Wayback 历史快照：域名过去归谁、现在有没有易主，看历史存档定性。
- 官方站点实取：直接访问站点，看它现在到底提供什么服务。
- 应用商店在架页：进程名（应用包名）逐字核对，以商店现行在架信息为准。
- geosite 数据交叉对照：多份 geosite 数据互相对照，看运行时分类的实际收录情况。
- 运行时准据：geosite 侧判断以使用者客户端实际内置的数据源为准（现行 BettBox 内置 bett-rules 的 geosite.dat 现行发布文件）；与上游 geosite 互为交叉对照，但不互相替代。

**本仓库自己的规矩（两条）**

- 已剔除条目防回潮：被裁定剔除的条目登记在案，上游再发也不会被自动带回。
- 已裁定存量不反向操作：经实证确认保留的条目，不因上游缺失或写法不同被反向删除。

## 二、内容检查（17 项）

每条候选规则逐项过以下检查，任何一项不过就不收：

1. **归属**：是不是这家厂商、这个服务的，有官方证据，不是凭域名长相猜。
2. **出处**：有公开作者来源、非自建；极少数无出处但经实证确认的条目，点名破例单独登记。
3. **存活**：域名没注销、没停放、没易主，现行仍在提供服务或由厂商持有。
4. **宣告**：IP 段确实由这家厂商的 AS 宣告，不是别家宣告的地址段。
5. **进程名**：应用包名逐字核实、现行在架，不用通配猜测。
6. **误杀**：不会捞错无关流量，多租户共用平台整段、过宽后缀一律不收。
7. **关键词捕获面**：DOMAIN-KEYWORD 条目不会抢先捕获不相干的站点，尤其是国内站。
8. **冗余**：不重复收录，不被更宽的条目盖住；遮蔽关系按 Mihomo 的实际命中顺序计算。
9. **跨集**：与其他集不重复、不互相遮蔽、分流方向不冲突。
10. **方向**：国内厂商全直连、国外厂商全代理，两个生态不串道；TikTok 等海外品牌绝不漏到直连。
11. **纯度**：每个集只收本分服务，不以厂商从属为由寄放不相干的服务。
12. **回潮**：已删除的条目不被上游重新带回，已裁定的条目不被反向操作。
13. **完整性**：应收未收的缺口反向排查；未收录的服务应落到兜底，不得被任何集误捞。
14. **代理软件禁收**：代理、VPN、翻墙、内网穿透软件的本体、面板、官网、下载与 API 一律不收；仅已在伞内的大厂自有产品随其厂商集例外保留（如 Outline）；字面相似的厂商内部基础设施命名不算代理软件，不误伤。
15. **品类不一刀切**：特殊品类看真实归属、不看技术形态；如国内游戏加速器按国内直连候选处理，不按品类整簇排除。
16. **防御性注册识别**：NS 委托指向厂商自有 NS、或由品牌保护注册商（Com Laude、RegistrarSEC）持有并企业锁定的域名，视为厂商本人持有，不按域名形态判非归属。
17. **工具站实证**：工具类站点须过 ICP 备案核验与现行站点内容核验，确认国内归属才收；英文换皮站不收。**IP 检测专项（2026-12-05 裁定）**：本体服务为 IP 检测 / 查询的站点一律不入 DD、落漏网之鱼——已删除并登记防回潮的 11 域：ip.cn、ip138.com、ipip.net、ipchaxun.com、ipchaxun.net、ipshudi.com、myip.la、chinaz.com、chinaz.net、aizhan.com、ip.plus（ipshu.com 更早已删、同列防回潮）；上游带回也不得自动并入，删除后自然落漏网之鱼兜底，不为此另设任何规则。

## 三、形式检查（13 项）

内容对了还要形式统一，全仓按同一套规范编排：

1. **头注**：每份文件固定两行头注——版本、日期、时间、条数一行，内容说明一行。
2. **升版**：一经修改即升补丁版，头注的条数、日期、时间同步刷新。
3. **语法**：YAML 结构合法，classical payload 写法正确，编码与换行统一。
4. **内核实载**：用 Mihomo 内核实际加载验证，运行时计数与文件条数逐份一致。
5. **排序**：PROCESS-NAME 不区分大小写升序 → DOMAIN 升序 → DOMAIN-SUFFIX 长度降序、同长升序 → DOMAIN-KEYWORD 殿后；IP 段 v4 在前、前缀长度降序、地址升序。
6. **写法统一**：IP 段一律写作 IP-CIDR（不用 IP-CIDR6）；逻辑规则按其首个子条件的类型归段。
7. **文档同步**：文件头注、分类说明与根目录总表三方的版本与条数必须一致。
8. **致谢名单**：根目录的来源致谢与实际采用的来源保持一致。
9. **命名结构**：文件夹、文件名与分类口径全仓一套，不各写各的。
10. **主本全量**：厂商主本必须包含旗下全部服务；拆分、提取后主本条目集合须与拆分前逐条一致，瘦身不合格。
11. **提取集合格**：提取集须与双源类别全量对齐；厂商共用基础设施不进提取集；原靠宽条目覆盖的子域名具名补入须有证据；提取集与自家主本的条目重合属设计内，不计跨集重复。
12. **对外口径一致**：仓库 About、频道文案中的条数与口径与仓库现状实时一致。
13. **致谢去留核实**：将某位作者移出致谢名单前，须跨其官网、发布节奏与公告等多渠道实时核实确已停止更新；仅凭代码仓库久未提交不得判定不活跃，判定不活跃也不影响其规则条目保留。

## 四、流程检查（6 项）

每次同步按固定流程走完才算完成：

1. **水位比对**：逐家核对上游自上次检查以来的新数据，无更新的来源不重复处理。
2. **过闸才推送**：候选条目过完内容与形式两轮检查、且落在既定原则覆盖范围内的，自动并入推送；原则覆盖不了的只登记、等人工裁定。
3. **推送后逐字节回读**：推送完成后回读远端文件，与并入前备好的版本逐字节比对，一致才算落库。
4. **状态与记录留档**：每轮的水位、并入与裁定结果都留档，下一轮从上次的记录接着查。
5. **配置联动回归**：提取集落地后，配置三件套是否引用提取集以维护者裁定为准（现行三件套不引用提取集、维持叶子组结构）；凡配置引用发生变化，覆写脚本须实跑回归（含链式代理场景），且引用序为提取集在前、主本在后。
6. **受阻来源处置**：来源因防人机验证等原因暂时取不到数据的，只登记监控、不强行突破，按已知水位继续跟踪；取不到数据不等于作者不活跃、也不等于没有更新。

## 五、Ads 集专项登记（2026-12-05 建集）

Ads 集（Ads/Ads_Domain.yaml）为广告屏蔽专项集，来源与巡检口径单独登记于本节，不并入第一节八家分流来源的计数：

- **主源**：privacy-protection-tools/anti-AD（MIT），每日巡检时与 anti-AD 现行版比对水位（以其文件头 VER 与条数为准；建集时 VER=20261205090821、101,200 条）。
- **补充源**：bett-rules geosite 分类 category-ads-all（v2fly 系，建集时 1,519 条）；只补 anti-AD 未覆盖的部分，且补充条目须逐条人工分级后才收（建集时 176 条候选中收 34 条，其余 142 条按本节排除清单同口径剔除）。
- **冲突扫描常态化**：Ads 集每次同步前，先与本仓其余全部规则集做后缀覆盖冲突复扫；新命中本仓在册域名的来源条目自动挂起、按本节分级口径处置（广告投放本业可留并登记理由；厂商功能、统计、推送、公共 CDN、冻结与存疑条目剔除），不得整表自动并入。
- **排除清单防回潮**：下表条目已被裁定剔除，上游（anti-AD、category-ads-all 或任何其他来源）再发也不得自动带回；确需恢复须人工裁定并修改本登记。
- **格式口径**：只收 DOMAIN-SUFFIX / DOMAIN 域名条目；KEYWORD、IP、ABP 与正则条目不收（建集时 category-ads-all 的 1 条正则条目即按此剔除）。被更宽条目覆盖的冗余子条目不重复收录（建集时剔除 19 条，其覆盖关系不变、不属排除清单）。

### 保留的冲突命中（64 条，均为广告投放本业，保留在本集）

下列来源条目覆盖了本仓其他集的在册域名，因其性质为广告投放本业而保留；本集在配置中前置 REJECT 后，厂商组对被覆盖域名不再生效，此集间关系登记知悉。格式：`条目 — 分级理由（命中：在册域名）`。

- `2mdn-cn.net` — Google 广告投放（DoubleClick 素材域）（命中：2mdn-cn.net）
- `2mdn.net` — Google 广告投放（DoubleClick 素材域）（命中：2mdn.net）
- `adbkwai.com` — 快手广告投放（命中：adbkwai.com）
- `adkwai.com` — 快手广告投放（命中：adkwai.com）
- `admob-cn.com` — Google 广告 SDK（AdMob）（命中：admob-cn.com）
- `admob.com` — Google 广告 SDK（AdMob）（命中：admob.com）
- `admobile.top` — 广告联盟投放（命中：admobile.top）
- `ads-twitter.com` — X 广告投放（命中：ads-twitter.com）
- `adsense.com` — Google 广告联盟（AdSense）（命中：adsense.com）
- `adsensecustomsearchads.com` — Google 广告联盟（AdSense）（命中：adsensecustomsearchads.com）
- `adsenseformobileapps.com` — Google 广告联盟（AdSense）（命中：adsenseformobileapps.com）
- `adukwai.com` — 快手广告投放（命中：adukwai.com）
- `adwords.com` — Google 广告投放（Ads）（命中：adwords.com）
- `adwordsexpress.com` — Google 广告投放（Ads）（命中：adwordsexpress.com）
- `alimama.cn` — 阿里妈妈广告投放（命中：alimama.cn）
- `app-ads-services.com` — Google 广告服务（命中：app-ads-services.com）
- `biddingx.com` — 广告竞价投放平台（命中：biddingx.com）
- `byteadverts.com` — 字节海外广告投放（TikTok Ads）（命中：byteadverts.com）
- `cc-dt.com` — DoubleClick 广告投放追踪（命中：clickserve.cc-dt.com）
- `cpatrk.net` — 广告归因追踪投放（命中：cpatrk.net）
- `csjplatform.com` — 穿山甲广告平台（命中：csjplatform.com）
- `dartsearch-cn.net` — Google 搜索广告（DART Search）（命中：dartsearch-cn.net）
- `datayi.cn` — 广告投放平台（双源印证）（命中：datayi.cn）
- `demdex.net` — Adobe Audience Manager 广告数据平台（命中：disney.demdex.net）
- `doubleclick-cn.net` — Google 广告投放（DoubleClick）（命中：doubleclick-cn.net）
- `doubleclick.cn` — Google 广告投放（DoubleClick）（命中：doubleclick.cn）
- `doubleclick.com` — Google 广告投放（DoubleClick）（命中：doubleclick.com）
- `doubleclick.net` — Google 广告投放（DoubleClick）（命中：doubleclick.net）
- `facebookads.com` — Meta 广告投放（命中：facebookads.com）
- `gdtimg.com` — 腾讯广告（广点通）素材（命中：gdtimg.com）
- `googleadapis.com` — Google 广告 API（命中：googleadapis.com）
- `googleads-cn.com` — Google 广告投放（命中：googleads-cn.com）
- `googleads.com` — Google 广告投放（命中：googleads.com）
- `googleadservices-cn.com` — Google 广告投放（命中：googleadservices-cn.com）
- `googleadservices.com` — Google 广告投放（命中：googleadservices.com）
- `googleadsserving.cn` — Google 广告投放（命中：googleadsserving.cn）
- `googlesyndication-cn.com` — Google 广告联盟投放（命中：googlesyndication-cn.com）
- `googlesyndication.com` — Google 广告联盟投放（命中：googlesyndication.com）
- `googletagservices-cn.com` — Google 广告投放（GPT）（命中：googletagservices-cn.com）
- `googletagservices.com` — Google 广告投放（GPT）（命中：googletagservices.com）
- `googletraveladservices-cn.com` — Google 旅行广告投放（命中：googletraveladservices-cn.com）
- `googletraveladservices.com` — Google 旅行广告投放（命中：googletraveladservices.com）
- `googlevads-cn.com` — Google 视频广告投放（命中：googlevads-cn.com）
- `kurogames-ads.com` — 库洛游戏广告投放（命中：kurogames-ads.com）
- `mediav.com` — 广告投放平台（命中：mediav.com）
- `miaozhen.com` — 广告监测投放生态（命中：miaozhen.com）
- `mvad.com` — 广告投放平台（命中：mvad.com）
- `pangle.cn` — 穿山甲广告平台（命中：pangle.cn）
- `pangolin-dsp-toutiao-b.com` — 穿山甲广告 DSP（命中：pangolin-dsp-toutiao-b.com）
- `pangolin-dsp-toutiao.com` — 穿山甲广告 DSP（命中：pangolin-dsp-toutiao.com）
- `pangolin-sdk-toutiao-b.com` — 穿山甲广告 SDK（命中：pangolin-sdk-toutiao-b.com）
- `pangolin-sdk-toutiao.com` — 穿山甲广告 SDK（命中：pangolin-sdk-toutiao.com）
- `pangolin-sdk-toutiao1.com` — 穿山甲广告 SDK（命中：pangolin-sdk-toutiao1.com）
- `panplayable-toutiao-b.com` — 穿山甲试玩广告（命中：panplayable-toutiao-b.com）
- `panplayable-toutiao.com` — 穿山甲试玩广告（命中：panplayable-toutiao.com）
- `pglstatp-toutiao-b.com` — 穿山甲广告 SDK 统计子域（广告 SDK 本体域）（命中：pglstatp-toutiao-b.com）
- `pglstatp-toutiao.com` — 穿山甲广告 SDK 统计子域（广告 SDK 本体域）（命中：pglstatp-toutiao.com）
- `shoppingads.cn` — 购物广告投放（命中：shoppingads.cn）
- `tencentads.com` — 腾讯广告投放（命中：tencentads.com）
- `tencentmind.com` — 腾讯营销投放（命中：tencentmind.com）
- `toutiaopage.com` — 头条广告落地页（命中：toutiaopage.com）
- `ugdtimg.com` — 腾讯广告（广点通）素材（命中：ugdtimg.com）
- `uyunad.com` — 广告投放（命中：uyunad.com）
- `youdaoads.com` — 有道广告投放（命中：youdaoads.com）

### 排除清单（261 条，上游再发不得自动带回）

格式：`条目 — 剔除理由`。前 119 条为两源合并集层面的剔除，后 142 条为补充源候选层面的剔除。

- `0emm.com` — 归属用途存疑（宁漏勿误杀）
- `2345.cc` — 2345 厂商主域（整段拦误掐本体）
- `2345.cn` — 2345 厂商主域（整段拦误掐本体）
- `42r.cn` — 用途存疑（宁漏勿误杀）
- `53kf.com` — 在线客服系统（功能）
- `71.am` — 用途存疑（宁漏勿误杀）
- `admin5.com` — 站长门户主域（整段拦误掐本体）
- `advertisercommunity.com` — Google Ads 帮助社区（内容站）
- `advertiserscommunity.com` — Google Ads 帮助社区（内容站）
- `adwords-community.com` — Google Ads 帮助社区（内容站）
- `alipaylog.com` — 支付宝日志域（厂商功能）
- `app-analytics-services.com` — Google 应用统计（随生态）
- `app-measurement-cn.com` — Firebase 统计分析（随生态）
- `app-measurement.com` — Firebase 统计分析（随生态）
- `appjiagu.com` — 应用加固服务（功能）
- `appsflyersdk.com` — 第三方归因 SDK（统计归因，随生态登记知悉后剔除）
- `baidustatic.com` — 百度公共静态资源 CDN（实锤误杀）
- `bn5x.net` — Disney 内容投递相关（存疑，宁漏勿误杀）
- `bobo.com` — 门户主域（整段拦误掐本体）
- `bootcdn.cn` — 公共前端库 CDN
- `bootcdn.net` — 公共前端库 CDN（实锤误杀）
- `bootcss.com` — 公共前端库 CDN（实锤误杀）
- `click-url.com` — Meta 集在册、用途存疑（宁漏勿误杀）
- `cnzz.com` — CNZZ 统计分析（随生态）
- `cnzz.net` — CNZZ 统计分析（随生态）
- `conductrics.com` — A/B 测试服务（站点功能）
- `coocaatv.com` — 酷开电视厂商主域（整段拦误掐本体）
- `cookiechoices.org` — Google Cookie 政策信息站（功能）
- `copilot-telemetry.githubusercontent.com` — Copilot 遥测（功能）
- `crashlytics.com` — Firebase 崩溃上报（功能遥测）
- `ctobsnssdk.com` — 冻结条目（TikTok 集在册、冻结未清，防 TikTok 泄漏最高优先级）
- `dratio.com` — 广告效果统计（存疑，宁漏勿误杀）
- `dutils.com` — 用途存疑（宁漏勿误杀）
- `e0n.cn` — 用途存疑（宁漏勿误杀）
- `easytomessage.com` — 推送/消息服务（存疑，宁漏勿误杀）
- `fenxi.com` — 统计分析（随生态）
- `gepush.com` — 个推推送服务（功能）
- `getui.cn` — 个推推送服务（功能）
- `getui.com` — 个推推送服务（功能）
- `getui.net` — 个推推送服务（功能）
- `ggpht.cn` — Google 全家共用内容 CDN（实锤误杀）
- `gio.ren` — GrowingIO 统计分析（随生态）
- `giocdn.com` — GrowingIO 统计分析（随生态）
- `gongyichuangyi.net` — 谷歌公益广告计划（非商业广告，存疑宁漏勿误杀）
- `google-analytics-cn.com` — Google 统计分析（随生态）
- `google-analytics.com` — Google 统计分析（随生态）
- `googleanalytics.com` — Google 统计分析（随生态）
- `googlecommerce.com` — Google 商务服务（存疑，宁漏勿误杀）
- `googleflights-cn.net` — Google Flights 功能域（误入，功能）
- `googleoptimize-cn.com` — Google Optimize A/B 测试（站点功能）
- `googleoptimize.com` — Google Optimize A/B 测试（站点功能）
- `googletagmanager-cn.com` — Google Tag Manager 标签管理（站点功能）
- `googletagmanager.com` — Google Tag Manager 标签管理（站点功能）
- `growin.cn` — GrowingIO 统计分析（随生态）
- `growingio.cn` — GrowingIO 统计分析（随生态）
- `growingio.com` — GrowingIO 统计分析（随生态）
- `gvt2.com` — 谷歌软件分发/更新相关域（存疑，宁漏勿误杀）
- `hao222.com` — 导航门户主域（整段拦误掐本体）
- `hnol.net` — 用途存疑（宁漏勿误杀）
- `igehuo.com` — 用途存疑（宁漏勿误杀）
- `igetui.com` — 个推推送服务（功能）
- `igexin.com` — 个推推送服务（功能）
- `japps.cn` — 用途存疑（宁漏勿误杀）
- `jiguang.cn` — 极光推送服务（功能）
- `jmlk.co` — 深度链接营销组件（存疑，宁漏勿误杀）
- `jpush.cn` — 极光推送服务（功能）
- `jpush.io` — 极光推送服务（功能）
- `jpushoa.com` — 极光推送服务（功能）
- `jsurvey.cn` — 问卷服务（存疑，宁漏勿误杀）
- `koowo.com` — 用途存疑（宁漏勿误杀）
- `ku6.com` — 视频门户主域（整段拦误掐本体）
- `lufax.com` — 陆金所金融主域（整段拦误掐本体）
- `meiqia.com` — 在线客服系统（功能）
- `mob.com` — MobTech 开发者服务（功能 SDK）
- `n0q.cn` — 用途存疑（宁漏勿误杀）
- `nr-data.net` — New Relic 性能监控（功能遥测）
- `oneapm.com` — 性能监控（功能遥测）
- `online-metrix.net` — ThreatMetrix 风控服务（功能）
- `open-uc.cn` — 用途存疑（宁漏勿误杀）
- `openai.qualtrics.com` — Qualtrics 问卷反馈（功能）
- `pkoplink.com` — 用途存疑（宁漏勿误杀）
- `puata.info` — 用途存疑（宁漏勿误杀）
- `pushcfg.com` — 推送配置服务（功能）
- `qhupdate.com` — 360 软件更新服务（功能）
- `quyaoya.com` — 用途存疑（宁漏勿误杀）
- `qwapi.com` — Apple 集在册、用途存疑（宁漏勿误杀）
- `rumt-sg.com` — 腾讯云 RUM 监控（功能遥测）
- `rumt-zh.com` — 腾讯云 RUM 监控（功能遥测）
- `sensorsdata.cn` — 神策统计分析（随生态）
- `sentry.io` — 崩溃与错误监控（功能遥测）
- `sharesdk.cn` — ShareSDK 社交分享组件（功能）
- `shujupie.com` — 数据统计分析（随生态）
- `shuqistat.com` — 统计分析（随生态）
- `staticfile.net` — 公共静态资源 CDN
- `staticfile.org` — 公共静态资源 CDN
- `szbdyd.com` — 用途存疑（宁漏勿误杀）
- `talkingdata.com` — TalkingData 统计分析（随生态）
- `talkinggame.com` — TalkingData 统计分析（随生态）
- `tendcloud.com` — TalkingData 统计分析（随生态）
- `tingyun.com` — 性能监控（功能遥测）
- `tjqonline.cn` — 用途存疑（宁漏勿误杀）
- `ucfly.com` — 用途存疑（宁漏勿误杀）
- `uczzd.com` — 用途存疑（宁漏勿误杀）
- `uczzd.net` — 用途存疑（宁漏勿误杀）
- `umeng.co` — 友盟统计分析（随生态）
- `umeng.com` — 友盟统计分析（随生态）
- `umengcloud.com` — 友盟统计分析（随生态）
- `umsns.com` — 友盟社交组件（功能）
- `umtrack.com` — 友盟统计分析（随生态）
- `urchin.com` — Google 统计分析前身（随生态）
- `vnet.cn` — 厂商主域（整段拦误掐本体）
- `volceapplog.com` — 火山引擎应用日志统计（生态功能）
- `volctrack.com` — 火山引擎行为追踪统计（生态功能）
- `webterren.com` — 用途存疑（宁漏勿误杀）
- `whalecloud.com` — 厂商主域（整段拦误掐本体）
- `xycdn.com` — CDN 服务（存疑，宁漏勿误杀）
- `yccdn.com` — CDN 服务（存疑，宁漏勿误杀）
- `zhanzhang.net` — 站长门户（存疑，宁漏勿误杀）
- `zhiziyun.com` — 用途存疑（宁漏勿误杀）
- `2no.co` — 用途存疑（宁漏勿误杀）（补充源候选）
- `abtasty.com` — A/B 测试（站点功能）（补充源候选）
- `analytics-stage.wildberries.ru` — 统计分析（随生态）（补充源候选）
- `analytics.cloud.unity3d.com` — Unity 统计分析（随生态）（补充源候选）
- `analytics.vpc.duolingo.com` — Duolingo 统计分析（随生态）（补充源候选）
- `analytics.wildberries.ru` — 统计分析（随生态）（补充源候选）
- `anva.org.cn` — 行业协会站点（非广告）（补充源候选）
- `appmetrica.yandex.net` — Yandex AppMetrica 统计（随生态）（补充源候选）
- `appmetrica.yandex.ru` — Yandex AppMetrica 统计（随生态）（补充源候选）
- `appmetrica.yango.com` — Yandex AppMetrica 统计（随生态）（补充源候选）
- `appsflyer.club` — AppsFlyer 归因（随生态，与主集口径一致）（补充源候选）
- `appsflyer.com.akamaized.net` — AppsFlyer 归因（随生态）（补充源候选）
- `atm.youku.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `audid-api.taobao.com` — 阿里设备标识 API（存疑，宁漏勿误杀）（补充源候选）
- `bugly.qcloud.com` — 腾讯 Bugly 崩溃上报（功能遥测）（补充源候选）
- `c.evidon.com` — 隐私合规平台（功能）（补充源候选）
- `c.gj.qq.com` — 腾讯电脑管家相关（存疑，宁漏勿误杀）（补充源候选）
- `china-bestmind.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `click.mailerlite.com` — 邮件营销点击重定向（功能，拦之断链）（补充源候选）
- `clicks.aweber.com` — 邮件营销点击重定向（功能）（补充源候选）
- `cnvd.org.cn` — 国家信息安全漏洞库（非广告）（补充源候选）
- `configcat.com` — 特征开关服务（功能）（补充源候选）
- `cookielaw.org` — Cookie 合规平台（功能）（补充源候选）
- `cookies-data.onetrust.io` — 隐私合规平台（功能）（补充源候选）
- `copper6.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `counter.yandex.ru` — Yandex Metrica 统计（随生态）（补充源候选）
- `cpu.js.org` — 用途存疑（宁漏勿误杀）（补充源候选）
- `cryptoloot.org` — 挖矿脚本（纯度闸：非广告不收）（补充源候选）
- `d.reddit.com` — Reddit 功能子域（存疑，宁漏勿误杀）（补充源候选）
- `da.mgtv.com` — 芒果 TV 数据域（存疑，宁漏勿误杀）（补充源候选）
- `device-metrics-us.amazon.com` — Amazon 设备遥测（功能）（补充源候选）
- `didomi.io` — 隐私合规平台（功能）（补充源候选）
- `drmcmm.baidu.com` — 百度 DRM 相关（存疑，宁漏勿误杀）（补充源候选）
- `dt.dbankcloud.ru` — 华为云相关（存疑，宁漏勿误杀）（补充源候选）
- `duiwai.baidu.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `edge.mountaintoys.cn` — 用途存疑（宁漏勿误杀）（补充源候选）
- `error-tracking.megamarket.tech` — 错误追踪（功能遥测）（补充源候选）
- `fanzha.org.cn` — 国家反诈相关站点（非广告）（补充源候选）
- `fhss.com.cn` — 用途存疑（宁漏勿误杀）（补充源候选）
- `flagsmith.com` — 特征开关服务（功能）（补充源候选）
- `fresnel.vimeocdn.com` — Vimeo 内容 CDN（功能）（补充源候选）
- `fzlm.org.cn` — 反诈联盟站点（非广告）（补充源候选）
- `gjfzpt.cn` — 反诈平台站点（非广告）（补充源候选）
- `go2.global` — 用途存疑（宁漏勿误杀）（补充源候选）
- `grow.me` — 营销组件（存疑，宁漏勿误杀）（补充源候选）
- `h2.smtcdns.net` — 用途存疑（宁漏勿误杀）（补充源候选）
- `honeybadger.io` — 错误监控（功能遥测）（补充源候选）
- `i-bestmind.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `ifcert.cn` — 金融认证机构站点（非广告）（补充源候选）
- `insights-collector.gog.com` — GOG 统计收集（随生态）（补充源候选）
- `jwpltx.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `launchdarkly.com` — 特征开关服务（功能）（补充源候选）
- `locationhistory-pa.googleapis.com` — Google 位置历史 API（功能）（补充源候选）
- `locationhistoryaggregates-pa.googleapis.com` — Google 位置历史 API（功能）（补充源候选）
- `locationhistoryplacedetails-pa.googleapis.com` — Google 位置历史 API（功能）（补充源候选）
- `log-upload.mihoyo.com` — 米哈游日志上传（功能遥测）（补充源候选）
- `log.strm.yandex.ru` — Yandex 日志统计（随生态）（补充源候选）
- `log3-applog-hl.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `log3-applog.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `log5-applog-hl.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `log5-applog.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `logger.qmai.cn` — 日志服务（存疑，宁漏勿误杀）（补充源候选）
- `marketplace-sentry.wb.ru` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `mc.yandex.md` — Yandex Metrica 统计（随生态）（补充源候选）
- `mc.yandex.net` — Yandex Metrica 统计（随生态）（补充源候选）
- `mcdn.bilivideo.cn` — 哔哩哔哩内容 CDN（功能，整段误杀风险）（补充源候选）
- `mcdn.bilivideo.com` — 哔哩哔哩内容 CDN（功能）（补充源候选）
- `metrics.21-school.ru` — 统计（随生态）（补充源候选）
- `metrics.duolingo.com` — Duolingo 统计分析（随生态）（补充源候选）
- `metrics.icloud.com` — Apple 遥测统计（随生态）（补充源候选）
- `metrics.viqeo.tv` — 视频统计（存疑，宁漏勿误杀）（补充源候选）
- `metrika.yandex.com` — Yandex Metrica 统计（随生态）（补充源候选）
- `metrika.yandex.net` — Yandex Metrica 统计（随生态）（补充源候选）
- `nelreports.net` — 浏览器错误上报（功能遥测）（补充源候选）
- `opecloud.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `open.convertkit.com` — 邮件营销打开追踪（存疑，宁漏勿误杀）（补充源候选）
- `optimizely.com` — A/B 测试（站点功能）（补充源候选）
- `pendo.io` — 产品分析（功能）（补充源候选）
- `perf.cloud.unity3d.com` — Unity 性能监控（功能遥测）（补充源候选）
- `pi.pardot.com` — B2B 营销自动化追踪（存疑，宁漏勿误杀）（补充源候选）
- `pixel.aweber.com` — 邮件营销追踪（存疑，宁漏勿误杀）（补充源候选）
- `privacy-mgmt.com` — 隐私合规平台（功能）（补充源候选）
- `pv.sohu.com` — 搜狐 PV 统计（随生态）（补充源候选）
- `ravenjs.com` — Sentry 前端 SDK（功能遥测）（补充源候选）
- `raygun.io` — 错误监控（功能遥测）（补充源候选）
- `report.qqweb.qq.com` — 腾讯上报服务（功能遥测）（补充源候选）
- `retcode.taobao.com` — 阿里性能监控 retcode（功能遥测）（补充源候选）
- `rmonitor.qq.com` — 腾讯监控服务（功能遥测）（补充源候选）
- `rtlog3-applog-hl.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `rtlog3-applog.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `rtlog5-applog-hl.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `rtlog5-applog.fqnovel.com` — 番茄小说 applog 日志（国内字节功能遥测）（补充源候选）
- `sealaly.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `sealaly.net` — 用途存疑（宁漏勿误杀）（补充源候选）
- `segment.com` — 客户数据平台（功能）（补充源候选）
- `sentry-ng.g.smailru.net` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.d.mi.com` — 小米 Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.dev` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.dev-my.com` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.dev-my.games` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.hetzner.company` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.iptv.rt.ru` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.kontur.host` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.mindbox.ru` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.ozon.ru` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.rustore.ru` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.sberauto.com` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.viqeo.tv` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.wb.ru` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `sentry.x5.ru` — Sentry 崩溃上报（功能遥测）（补充源候选）
- `smart-tv.cn` — 用途存疑（宁漏勿误杀）（补充源候选）
- `snowflake.qq.com` — 腾讯功能域（存疑，宁漏勿误杀）（补充源候选）
- `sp-prod.net` — 用途存疑（宁漏勿误杀）（补充源候选）
- `spcode.baidu.com` — 百度统计代码（随生态）（补充源候选）
- `split.io` — 特征开关/A/B 测试（功能）（补充源候选）
- `srch-telemeter10.g.smailru.net` — 遥测（功能）（补充源候选）
- `st-widget.s3.amazonaws.com` — S3 托管组件（存疑，宁漏勿误杀）（补充源候选）
- `stat.youku.com` — 优酷统计（随生态）（补充源候选）
- `statis.api.3g.youku.com` — 优酷统计（随生态）（补充源候选）
- `stats.avito.ru` — 统计（随生态）（补充源候选）
- `stats.dahlmessenger.com` — 统计（随生态）（补充源候选）
- `stats.dev.telega.info` — 统计（随生态）（补充源候选）
- `stats.music.xiaomi.com` — 小米音乐统计（随生态）（补充源候选）
- `stats.rustore.ru` — 统计（随生态）（补充源候选）
- `stats.telega.info` — 统计（随生态）（补充源候选）
- `t-bestmind.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `tracing-http.megamarket.tech` — 链路追踪（功能遥测）（补充源候选）
- `tracker.ai.xiaomi.com` — 小米追踪统计（随生态）（补充源候选）
- `tracking.mcdonalds.com.cn` — 麦当劳中国追踪域（厂商功能）（补充源候选）
- `trackingprd.hwwt8.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `trackjs.com` — 错误监控（功能遥测）（补充源候选）
- `trackserver.shuxinyc.com` — 用途存疑（宁漏勿误杀）（补充源候选）
- `trustarc.com` — 隐私合规平台（功能）（补充源候选）
- `unagi-na.amazon.com` — Amazon 遥测（功能）（补充源候选）
- `update.avlyun.sec.miui.com` — 小米安全更新服务（功能）（补充源候选）
- `visualwebsiteoptimizer.com` — A/B 测试（站点功能）（补充源候选）
- `vwo.com` — A/B 测试（站点功能）（补充源候选）
- `web-analytics.wildberries.ru` — 统计分析（随生态）（补充源候选）
- `webvisor.org` — Yandex Webvisor 统计（随生态）（补充源候选）
- `yandex-metrica.ru` — Yandex Metrica 统计（随生态）（补充源候选）
- `yandexmetrica.com` — Yandex Metrica 统计（随生态）（补充源候选）
- `ymatuhin.ru` — 用途存疑（宁漏勿误杀）（补充源候选）

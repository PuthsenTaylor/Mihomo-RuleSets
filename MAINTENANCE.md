# 维护方法与检查清单

没有一条规则是被整包搬进来的。每一条进来之前，都要先与多方来源比对，再逐项过一遍检查，两步都过了，才许并入。这份清单就是这两步的章程，现行共 94 项：总原则与声称 3 项、比对来源 21 个单位（上游作者 8 家现行同步、权威资料 11 类、本仓库规矩 2 条；另 blackmatrix7 存量 1 家不计数）、内容检查 25 项、形式检查 22 项、流程检查 9 项、专项与审计方法 14 项。计数规则：94 = 总原则 3 + 比对来源 21 个单位 + 内容 25 + 形式 22 + 流程 9 + 专项审计 14。比对单位按来源面计数（8 家现行同步上游 + 11 类权威资料 + 2 条本仓库规矩），blackmatrix7 存量不参与比对、不计数。子条款（海外字节、只收官方、iOS 独立成立、脚本回归细则等）不单独计数。同一判据在不同对象上分别执行者分别计数（内容 12 管条目回潮、形式 13 管致谢去留、流程 6 管来源监控），文中已互注。geosite 两类分工：交叉对照看上游分类收录，运行时准据看客户端内置数据源，不互相替代。2026-12-16 清单自 77 项扩为 94 项：原 77 项全保留，新增总原则 3 项与专项审计 14 项（盲审两轮与终极版经验入法，用户 2026-12-16 裁定）。

登记附录与历史登记中的条数、版本号为登记时点快照，不作现行数读；现行数以各文件头注与根 README 总表为准。

## 一、总原则与声称（3 项）

清单之上先立三条总规，管声称与处置，不许以完成之名糊弄：

1. **纯度与覆盖率分开声称**：集内条目纯官方不等于服务流量全覆盖，禁止以「100% 无误 / 终极无漏」绝对声称糊弄。（2026-12-16 增补）
2. **残余风险同报**：完成报告须同报残余边界、未证实层与遗漏路径，不待追问；上游、IP 宣告与包名随时间变化，靠每日巡检维护。（2026-12-16 增补）
3. **存疑保守落定**：证据定不了时按防漏优先落定（TikTok 存疑走代理、官方证据不足不收），不留无主挂起池，落定理由登记。（2026-12-16 增补）

## 二、比对来源

一条规则的新增与复核，要三面交叉对齐，如三方对账，缺一面不算数：

**上游作者（8 家）**

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)
- [ddranic/ios-proxy-rules](https://github.com/ddranic/ios-proxy-rules)
- [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)
- [DustinWin/ruleset_geodata](https://github.com/DustinWin/ruleset_geodata)
- [Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip)
- [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)
- [MagicRule](https://magicrule.pages.dev/)（原 GitHub 仓已迁至新站；规则索引与代理加速站，不托管原始内容）
- blackmatrix7/ios_rule_script：存量条目来源，已停更、不再同步、不参与水位比对；致谢与许可登记见根 README。

**权威资料（十一类）**

- 厂商官方文档与官方域族清单：以服务商公布的域名与接入说明为准。
- RDAP 注册信息：确认域名归谁持有。
- 双公共 DoH 解析：两家公共解析器交叉核对解析结果。
- NS 委托：确认域名实际受谁控制，属归属硬证据。
- RIPEstat / BGP 宣告数据：确认 IP 段的宣告 AS 与登记主体。
- Wayback 历史快照：看域名过去归谁、有没有易主。
- 官方站点实取：看站点现在提供什么服务。
- 应用商店在架页：进程名（应用包名）逐字核对。
- geosite 数据交叉对照：看运行时分类的实际收录。
- 运行时准据：geosite 判断以使用者客户端实际内置的数据源为准（现行 BettBox 内置 bett-rules 的 geosite.dat）；与上游 geosite 互为对照、不互相替代。
- 追踪器 / 实体数据库（如 DuckDuckGo Tracker Radar、AppGoblin）：以应用实际调用记录与实体资产登记反查厂商在用域名全集，专补上游清单与 geosite 均未收录的在用基础设施。（2026-12-07 增补）

**本仓库自己的规矩（两条）**

- 已剔除条目防回潮：登记在案，上游再发不被自动带回。
- 已裁定存量不反向操作：不因上游缺失或写法不同被反向删除。

## 三、内容检查（25 项）

每条候选规则都要逐项过完下面的检查，任何一项不过，就不收。规矩立在这里，不讲情面：

1. **归属**：是不是这家厂商、这个服务的，有官方证据，不是凭域名长相猜。**运营方变更专项（2026-12-06 裁定）**：
  - Star India 于 2024-11 并入 Reliance 控股的 JioStar，Disney 仅余 36.84% 少数股权与内容授权；其运营的服务不再归 Disney。
  - 已自 Disney 集删除并登记防回潮的共 16 域：
    - 运营方已变更为 JioStar 的 6 域：hotstar.com、hotstar-cdn.net、hotstar-labs.com、hotstarext.com、starplus.com、disneyinternationalhd.com。
    - star-brasil.com：Star Channel 巴西信号 2025-03-01 停运。
    - Hotstar 的投递主机 9 个：hses.akamaized.net、hses1.akamaized.net、hses2.akamaized.net、hses3.akamaized.net、hses4.akamaized.net、hses5.akamaized.net、hses6.akamaized.net、hses7.akamaized.net、hsprepack.akamaized.net（上游 v2fly 的 hotstar 类别原文条目，随 Hotstar 一并删除）。
  - 上游带回也不得自动并入。
2. **出处**：有公开作者来源、非自建；极少数无出处但经实证确认的条目，点名破例单独登记。已登记的破例形态：LAN 的 home 等本地后缀、Domestic-Direct 的 gov.cn 整段，均非公开作者清单条目形态，按实证确认保留。
3. **存活**：域名没注销、没停放、没易主，现行仍在提供服务或由厂商持有。SERVFAIL 域名保留不等于服务存活或已覆盖；巡检须以 RDAP 与 NS 复核持有状态，已停运且无防御保留必要者删除登记。DNS 存在不宣称服务存活。
4. **宣告**：IP 段确实由这家厂商的 AS 宣告，不是别家宣告的地址段。_IP 集一般由厂商 ASN 现行宣告前缀（RIPEstat announced-prefixes，登记日期）或官方发布清单生成，collapse 后入集；现行例外登记（不作通例，新增条目不得援引扩宽）：Twitter_IP 与现行宣告基本吻合、非逐条等同（含现行无宣告的 104.244.41.0/24 与宽于宣告细段的聚合），Apple_IP 57.102.0.0/15 宽于现行宣告，Github_IP 两条 /28 可合并为 /27、未 collapse 至最简，LAN_IP 224.0.0.0/4 与 240.0.0.0/4 为标准保留段，Domestic-Direct_IP 为爱奇艺 AS133865 宣告空间内的三段子集、未全量重生成，加哔哩哔哩 AS140633 香港宣告段 103.151.150.0/23（2027-01-01 并入）；禁止以 IRR 聚合、分配段代替宣告段；单点采样 origin 不作整段归属证据；他家宣告段须有登记依据并在该集 README 逐条明示，否则删。云租户整段与云 ASN 不收：阿里云、腾讯云、GCP、AWS 等租户空间不得整段吸入；服务实际出口小段多源证实可保留并明示为出口段、非自有宣告。精确第三方遥测、验证主机按租户证据保留，巡检复核存活；不得改写为共享平台整段后缀。
5. **进程名**：应用包名逐字核实、现行在架，不用通配猜测。通用进程名防误入优先：Music、TV、Chrome、git、gh 等通用名不收，靠域名与 IP 层。第三方通用客户端进程不收；专用客户端进程明示保留。
6. **误杀**：不会捞错无关流量，多租户共用平台整段、过宽后缀一律不收。多租户托管、函数、数据库、对象存储与博客平台的整段后缀不收；只收厂商自有服务域名与经证据闭环的精确租户主机，租户站点流量不因托管平台归属被吸入厂商集。厂商自有 CDN 与资产命名空间不是租户独立站点，按自有服务收录。**平台整段裁定登记（2026-12-16 修订，取代 2026-12-07 登记）**：
  - github.io、Blogspot 各国后缀、appspot.com、cloudfunctions.net、firebaseapp.com、firebaseio.com、aliyuncs.com、myqcloud.com、myqcloud.net、web.app、run.app 整段不收，上游带回不得自动并入。
  - gateway.ai.cloudflare.com、host.livekit.cloud、turn.livekit.cloud、ai.azure.com、bam.nr-data.net 等共享接入整段不收；精确租户主机经证据闭环可收。
  - ts.net、plex.direct、ui.direct 等全体用户共享命名空间不收；自有精确主机由使用者本地添加。
  - **平台服务命名空间整段保留登记（2027-01-01 用户授权按生态归属裁定）**：hf.space、lovableproject.com、claudepages.dev、chatgpt.site、v0.app、v0.dev 为国外 AI 平台自有服务命名空间，整段在 AI 集走代理；edgeone.cool、edgeone.site、edgeone.app、edgeone.run、edgeone.ai 为腾讯 EdgeOne 自有服务命名空间，整段在 Domestic-Direct 直连。依据为国内全直连、国外全代理的生态归属原则，与 githubusercontent.com、oaiusercontent.com 等厂商资产命名空间整段先例一致；doubao.link 为分享短链、内容不可知且涉字节双侧，维持排除，不援引本登记。
7. **关键词捕获面**：DOMAIN-KEYWORD 条目不会抢先捕获不相干的站点，尤其是国内站。普通品牌 DOMAIN-KEYWORD 不得回潮；Netflix 五条基础设施窄串与 TikTok 的 tiktok、capcut 为明示例外，不得扩展为品牌关键词。单标签后缀匹配对应品牌 TLD 下全部域名；gov.cn 匹配全部中国政府域名并直连。
8. **冗余**：不重复收录，不被更宽的条目盖住；遮蔽按实际命中顺序算。同文件遮蔽删除以不改变命中语义为准：被删关键词遮蔽的显式条目转为必要条目、保留；只有被保留覆盖者继续遮蔽的条目可删。**双侧全包含例外（用户 2026-12-30 裁定，只限字节一家）**：字节共用根域在 TikTok 集与 Domestic-Direct 双侧在册，国内侧被排在前面的 TikTok 集遮蔽不算冗余删除对象；其他国内厂商不适用，海外面随伞直连、不另建海外集双侧在册；validate 遮蔽登记须放行已登记的双侧重合，未登记者仍判失败。
9. **跨集**：与其他集不重复、不互相遮蔽、分流方向不冲突。**双侧全包含例外（用户 2026-12-30 裁定，只限字节一家）**：字节共用根域在 TikTok 与 Domestic-Direct 双侧重合属设计内，方向由顺序定（TikTok 块在前先匹配）；其余集仍不重复不遮蔽。其他国内厂商不适用此例外：国内面与海外面同一生态、全部随伞直连，不另建海外品牌代理集（2026-12-30 曾误建 Overseas-Brands 集、同日按生态直连哲学删除，巡检不得重建、不得把国内厂商海外面拆去代理侧）。
10. **方向**：国内厂商全直连、国外厂商全代理，两个生态不串道；TikTok 及字节海外服务绝不漏到直连。**字节双侧全包含子条款（用户 2026-12-30 裁定，取代 2026-12-15 共用根域不得回迁 Domestic-Direct 的旧口径，不单独计数）**：国内字节与海外字节必须全部包含，只不过先走海外、后走国内。TikTok 集收海外专属加全球共用，Domestic-Direct 收国内专属加同一批全球共用，共用根域双侧在册、重合属设计内；配置 Rules 中 TikTok 块必须写在国内直连块之前先匹配，共用流量先命中海外走代理、不落直连，国内专属没被海外接住的才直连。顺序是命门：国内直连块排到 TikTok 块前面即防漏失效，巡检每轮须守。保证范围止于已登记根域、GEOSITE,tiktok 与 4 条 ASN 直达行，未登记域名、纯 IP 与配置层 GEOSITE,cn、GEOIP,CN 兜底不在保证内，不得宣称一切海外字节流量绝对不直连；存疑代理。musemuse.cn 归属未闭环（证据偏海外、疑 Musical.ly 旗下域）、DNS 异常，因海外字节防漏优先暂留 TikTok 集；取得国内归属或注销证据后迁出或双侧在册。字节共用基础设施根域共 31 个（pstatp.com、volces.com、volces-test.com、emr-volces.com、volcengineapi.com、volcengine-api.com、volcengineapi-test.com、volcengine-api-test.com、volcfcdnbyte.com、volclivebyte.com、amemv.com、amemv.net、zijieapi/cdn/img/url/wap 的 .com/.net 共 10 个、activitybyte.com、byteactivity.com、byteactivity11–16.com 共 6 个、bdactivity.com；合计 1+1+1+1+4+1+1+2+10+1+7+1=31）为双侧在册清单的一部分，共用条目合计 197 条双侧在册（31 个登记根域含在其中；2027-01-01 补入 gcloud 系 6 条字节全球共用基础设施：gcloudcstestonly.com、gclouddolphin.com、gcloudcache.com、gcloudsvcs.com、gcloudsdk.com、gcloudcs.com，原仅 Domestic-Direct 一侧、现双侧在册先海外后国内；同日差集雷达第一轮补入 isealsuite.com、applogcdn.com 2 条字节全球共用基础设施）（登记于 scripts/validate.py 设计内重合登记 D），其中存疑 9 条（bytedanceoss.net、bytedancevod.com、bytesmanager.com、byte-ticket.com、bytesfield.com、bytesyscdn.com、tobsnssdk.com、byteperf.com、byteapk.com）倾向共用、巡检复核；Lark/Coze 共用子集（lark-passport-qa-sg.net、larksuitecdn.com、larksuiteimg.com、larksuiteimg-boe.com、larksuiteimg-pre.com、larksuite.com.ttdns1.com、larksuite.com.ttdns2.com、larkmeetings.com、larkrooms.com、coze.site）证据弱于其余强证据条目，巡检逐条证伪，证实海外专属者只删 Domestic-Direct 副本、TikTok 集保留。trae.guru 与 mchost.guru、byteintl.net 的定性与上游标记不一致，方向偏安全维持代理，巡检合并复核。双侧核：海外集不得含纯国内面，Domestic-Direct 不得含 TikTok 集接不住的海外专属面；纯国内产品面（抖音/头条/飞书/火山/西瓜及 .cn 根域）留 Domestic-Direct，海外专属 62 条加存疑暂留的 musemuse.cn 1 条、共 63 条不入 Domestic-Direct（TikTok_Domain 260 = 双侧共用 197 + 海外专属 62 + 存疑 1，账面闭合）。上游带回共用根域至任一侧，按双侧在册口径核对补齐另一侧，不再拦下。**国内厂商海外面随伞直连子条款（用户 2026-12-30 重申，不单独计数）**：国内厂商国内面与海外面同一生态、同一账号画像，全部直连——厂商看到的始终是同一国内直连 IP，才是正常用户；海外面改走海外代理 IP，同一生态内 IP 一会儿国内一会儿国外，反而不正常。腾讯 WeTV、快手 Kwai 已在册域（kwai.net 等）、携程 Trip.com、Bilibili 海外、爱奇艺国际版等海外面随伞在 Domestic-Direct 直连，巡检不得拆去代理侧、不得重建海外品牌代理集（Overseas-Brands 集 2026-12-30 建后同日删除，防回潮）。字节为唯一例外（TikTok 与抖音生态分开，见上字节子条款）。Temu、AliExpress、Lazada、Poizon 海外版、Shein、Keeta、Joybuy 及 Kwai 主域 kwai.com、snackvideo.com 本仓无条目、落 MATCH，上游带回其域名不得自动并入任一集，等用户裁定。共用 CDN 根域（alicdn.com、kwaicdn.com、yximgs.com、dewucdn.com、xhscdn.com、tripcdn.com、pddcdn.com、hdslb.com、bilivideo 系）存量已整段在 Domestic-Direct 在册随伞直连、保留不删；巡检不得再整包扩收新的共用 CDN 根域，随伞直连的品牌域与具名主机经证据闭环可入 Domestic-Direct，无条目品牌（Temu 等）不因此自动并入。**外国起源品牌不入 Domestic-Direct 子条款（用户 2027-01-01 裁定，不单独计数）**：品牌创立于国外、后进入中国市场的外国起源厂商不按国内厂商随伞直连，其域名不入 Domestic-Direct，落 MATCH 走代理方向；现行中国运营、中文品牌与国内网点不改变外国起源定性。极兔速递 J&T Express 2015 年创立于印度尼西亚雅加达（2020 年进入中国、港交所 1519），属外国起源，用户裁定不加；2027-01-01 已自 Domestic-Direct_Domain 删除其全部 13 条并登记防回潮，上游带回不得自动并入：jnt-express.com.cn、jtfulfillment.com、jtfulfillment.cn、jtexpress.com.cn、jtexpress.com、jtexpress.top、jtexpress.cn、jtjms-ae.com、jtjms-br.com、jtjms-eg.com、jtjms-mx.com、jtjms-sa.com、jtg2g.com（逐条经官网实站、跳转、同 ICP 备案主体与同 NS 户互证确属极兔；cdnhwczjt20.com、申通 sto 与顺丰 sf-express 非极兔，不在此列）。删除后 Domestic-Direct_Domain v2.6.44（3,147 条），全仓 54 份 / 7,809 条，唯一条目 7,289 条，重复 520 条（提取集 323 + 字节双侧 197）。具名挂起（口径或证据未闭环，巡检不得自动扩收、等用户裁定或证据闭环；下列品牌存量条目已在 Domestic-Direct 在册随伞直连、保留不删，挂起只管新增扩收与定性）：RedNote（rednote.com 等，同应用同内容池与海外独立运营之争）、滴滴海外（didiglobal.com 等，同品牌海外运营定性）、携程国家站（ctrip.co.id 等，海外面随伞直连口径下归属待核；ctrip.co.th 在防回潮删除名单不得自动恢复）、安克系（anker.com、eufy.com、soundcore.com 等，硬件伞与独立子品牌统一口径）、各品牌基础设施与国家域缺口（Lazada 国家域、Keeta/Joybuy/Shein/Temu/SnackVideo 基础设施域，无条目品牌上游带回不得自动并入）、全球根域现行直连设计（alibaba.com、wechat.com 等，改动牵动数百条、另行立项）。
11. **纯度**：每个集只收本分服务，不以厂商从属为由寄放不相干的服务。**只收官方子条款（2026-12-15 用户裁定，不单独计数）**：所有服务只收官方域名、IP 与应用，第三方服务与第三方服务器不收，Flow UHD 为点名唯一服务器例外；客户端工具的官方域名保留，通用第三方播放器进程不收、专用客户端进程明示保留；收购资产与防御注册按官方持有保留，防御注册不等于现行服务入口。AI 地域归类以现行控制方、主要运营地与服务可达市场为准，不以创始团队来源为准；Manus、YouMind（youmind.site、youmind.com、youmind.ai，2027-01-01 自 Domestic-Direct 迁入）按海外 AI，Kimi、Qwen、MiniMax、Dify 等中国运营服务按国内口径。GEOSITE 分类混装第三方清单的（如 category-emby 公共服清单）不作兜底推荐。已删登记防回潮：Emby uhdnow.online、uhdgo.com（无证据属 Flow UHD 例外）；Telegram telega.one、mbrx.app、usercontent.dev；AI oystermercury.top、sourcegraph.com（代码搜索非 AI 本体）、共享遥测入口 http-intake.logs.us5.datadoghq.com 与 o207216.ingest.sentry.io、o207216.ingest.us.sentry.io（WorkOS 组织号，非精确租户主机）；DD 归属不明小域名 techo.chat、techo.show、techo.pub、whee.com、xyzfm.space、xyzfm.link、workbuddy.host、nocode.host、mynocode.host（2027-01-01 审计删除）；DD binancezh 系 13 域与 DOMAIN-KEYWORD,binance 宽关键词；Disney marvelsuperwar.com、disneyplus.bn5x.net。上游带回不得自动并入。
12. **回潮**：已删除的条目不被上游重新带回，已裁定的条目不被反向操作。**抖音进程改裁登记（2026-12-06）**：
  - 抖音本体与极速版进程（com.ss.android.ugc.aweme、com.ss.android.ugc.aweme.lite）原裁定不收录，用户 2026-12-06 改裁收录于 Domestic-Direct_Process。
  - 进程名精确匹配、与 TikTok 集进程零交集，不构成方向冲突；不得再按旧裁定回退删除。
  - （标注：本项两分句与比对来源「本仓库自己的规矩」两条为同一规矩，本项系其在内容面的执行登记，不另立新规。）
13. **完整性**：应收未收的缺口反向排查；未收录的服务应落到兜底，不得被任何集误捞。**iOS 独立成立子条款（2026-12-15 增补，不单独计数）**：iOS 无进程规则，域名与 IP 两层须能独立成立；进程在册的服务，其核心域名与 IP 覆盖须在 _Domain / _IP 或配置直达行中有着落，不得只靠进程层掩盖域名缺失。新增与复核时按此反查。

**登记附录（不计数）**

**国内补全登记（2026-12-06）**：
- 按国内应用商店分类榜头部系统扫查。
- Domestic-Direct_Process 新增 48 条双源核实包名：
  - 腾讯系：微信读书、QQ 浏览器、腾讯地图、全民 K 歌、腾讯会议、QQ 邮箱、QQ 阅读。
  - 阿里系：夸克、UC 浏览器、1688、千牛、飞猪、书旗小说。
  - 字节国内：西瓜视频、懂车帝、今日头条极速版。
  - 百度：极速版、百度翻译。
  - 其余：豆瓣、掌阅、BOSS 直聘、网易严选、有道词典、芒果 TV、央视频、咪咕视频、喜马拉雅、起点读书、陌陌、Soul、墨迹天气、学习强国、交管 12123、个人所得税、铁路 12306、贝壳找房、汽车之家、58 同城、同程旅行、去哪儿、当当、唯品会、什么值得买、薄荷健康、Keep、下厨房、安居客、斗鱼。
- Domestic-Direct_Domain 新增 2 条：12306.cn（中国铁路官方售票站）、zhangyue.com（掌阅科技官网）。
- IP 层本轮无新增：无新段同时过厂商自有宣告实证与同代理集零冲突两项条件，字节系段照旧不碰。
- 挂起登记已于 2026-12-06 逐项核实销项，见下条登记。

**挂起池核实销项登记（2026-12-06）**：
- 上条挂起 27 项按用户指示逐项赴应用商店与全网核实。
- 进程 19 项双源闭环（商店在架页 URL 逐字或页面明示 + 独立第二源，开发商与 ICP 备案一致），并入 Domestic-Direct_Process v1.0.8，名单如下：
  - 虎牙直播 com.duowan.kiwi（应用宝在架页逐字 + 多站现行版同包名同 MD5 互证，广州虎牙、粤ICP备16120983号-10A；旧包 com.huya.kiwi 为停更线，不收）、斗鱼极速版 com.douyu.rush、苏宁易购 com.suning.mobile.ebuy、美团优选 com.sankuai.youxuan（流传候选 com.meituan.iyouxuan 经核为误传）、学信网 cn.com.chsi.chsiapp、顺丰速运 com.sf.activity、搜狐新闻 com.sohu.newsclient、美颜相机 com.meitu.meiyancamera、脉脉 com.taou.maimai、民生银行 cn.com.cmbc.newmbank、买单吧 com.bankcomm.maidanba、点淘 com.taobao.live、叮咚买菜 com.yaya.zone、迅雷 com.xunlei.downloadprovider、酷安 com.coolapk.market、探探 com.p1.mobile.putong、艺龙旅行 com.dp.android.elong、途牛旅游 com.tuniu.app.ui、醒图 com.xt.retouch。
- 域名 3 项归属硬证据闭环，并入 Domestic-Direct_Domain v2.6.24：
  - tongcheng.com：同程 2011 年购回品牌双拼域名有公开记载；销项核实时 NS 委托至同程艺龙自有 GSLB 节点 tcylgslb.com，其后 NS 已迁至 DNSPod，属托管变更、归属无反证。
  - vipshop.com：HTTPS 跳转唯品会主域 vip.com + 自有 NS ns*.vipshop.com。
  - ireader.com：掌阅官方应用 Google Play 上架页指名官网 www.ireader.com 与 support@ireader.com、站内即掌阅书城，非凭相似名带入。
- 原挂起 4 项已于 2026-12-08 逐项深挖结案，全部不收（上游带回也不得自动并入）：
  - beike.com：站点实取为北京市北科数字医疗技术有限公司官网（京ICP备13016870号-1），与贝壳找房无关、仅名称相近；贝壳官方域名为 ke.com。不收。
  - yanxuan.com：网易严选官方域名为 you.163.com（应用商店在架页明示）；本域现行无解析、无 NS 委托，无网易归属证据。不收。
  - wemeet.com：腾讯会议官方域名为 meeting.tencent.com 与 voovmeeting.com；本域现行站点为 WEMEET PTE. LTD.（新加坡）的会议 AI 翻译平台，与腾讯会议无关。不收。
  - zhunaer.com：现行 CNAME 至虚拟主机商共享主机（vhostgo），属停放状态，无去哪儿归属证据。不收。
- 误传包名 cn.12306.rails12306 维持弃置（铁路 12306 官方包名为已在册的 com.MobileTicket）。

**DD 收录口径定版（2026-12-06 用户裁定，终版）**：
- Domestic-Direct 只收两类：一是按应用商店分类（社交、购物、视频、音乐、出行、金融、办公、游戏、教育、健康、生活服务等）逐类榜单头部的主流应用及其厂商域名、IP 段（伞内厂商整包保留）；二是用户点名过的应用、域名、IP（不受主流与否限制）。
- 非主流一律不收，其流量由配置的 GEOSITE,cn / GEOIP,CN 兜底直连。
- 存量已于 2026-12-06 按此标准全量清理（见下清出登记），不合标准者已删、不回头。
- 此口径管 DD 集的新增并入与存量维持，其余集不受影响。

**按口径清出登记（2026-12-06）**：
- Domestic-Direct_Domain 按上述口径逐条归类，清出非主流长尾 4,152 条（v2.6.22 / 7,174 条 → v2.6.23 / 3,022 条）。
- 清出构成：地方与行业中小站点、地方媒体与政务站点、各地地铁与交通卡、B2B 服务商（云厂商、SDK 与数据服务、客服营销类 SaaS）、中小游戏与内容站点、单一商家与连锁品牌、已停服产品。
- 逐条归类表存审计档案（Domestic-Direct/dd-prune-2026-12-06/classification-domain.csv，含保留 3,022 条的类别标注）。
- Domestic-Direct_Process 125 条与 Domestic-Direct_IP 99 条逐条同标准核查，全部属分类头部、点名或头注名单内厂商段，无清出。
- 每日巡检从上游比对带回上述清出条目时，不得以「上游在发」为由自动并入 DD；有主流归属或用户点名的新证据时，单独报告等裁定。
14. **代理软件禁收**：代理、VPN、翻墙、内网穿透软件的本体、面板、官网、下载与 API 一律不收；仅已在伞内的大厂自有产品随其厂商集例外保留（如 Outline）；字面相似的厂商内部基础设施命名不算代理软件，不误伤。
15. **品类不一刀切**：特殊品类看真实归属、不看技术形态；如国内游戏加速器按国内直连候选处理，不按品类整簇排除。
16. **防御性注册识别**：NS 委托指向厂商自有 NS、或由品牌保护注册商（Com Laude、RegistrarSEC）持有并企业锁定的域名，视为厂商本人持有，不按域名形态判非归属。
17. **工具站实证**：工具类站点须过 ICP 备案与站点内容核验、确认国内归属才收；英文换皮站不收。**IP 检测专项（2026-12-05 裁定）**：
  - 本体服务为 IP 检测 / 查询的站点一律不入 DD，也不为此另设任何显式规则。
  - 已删除并登记防回潮的共 12 域：ip.cn、ip138.com、ipip.net、ipchaxun.com、ipchaxun.net、ipshudi.com、myip.la、chinaz.com、chinaz.net、aizhan.com、ip.plus，以及更早已删的 ipshu.com；上游带回也不得自动并入。
  - 这些站点在具体配置中的最终落点由该配置的其余规则决定，本清单不写死落点。（标注：此句与形式检查第 17 项「落点不写死」同规，系该规则在本登记内的重述。）

18. **运营方变更复核**：已收录服务的运营或控制方发生收购、合并、合资等变更时，按三项测试复核——控制方是谁（以控股与合并报表方为准，少数持股与内容授权不算归属）、品牌是否仍现行、是否仍是独立服务；任一项不过即迁移或删除并登记防回潮。判定以审结当日现行状态为准；收购完成后又被撤销、剥离、回购的交易，按撤销后的状态判定，交易全程（含后续处置）必须追踪核实。**归属迁移登记（2026-12-06）**：
  - Cursor 已被 SpaceX 收购并更名 Grok Build（2026-08 交割、归 xAI 体系），其域名自 AI 集移入 Twitter 集；上游 AI 清单带回 Cursor 也不得再入 AI 集。

**Manus 纠正登记（2026-12-06）**：
  - Manus 已恢复独立运营、归 AI 集；Meta 收购已被撤销（发改委 2026-04 禁止并责令撤销、Meta 2026-08 完成剥离），不得再以该收购为由移入 Meta 集；腾讯系参与回购与后续融资属少数股权投资，按三项测试不构成归属变更。
19. **相似名不作证据**：名称相近、同前缀、同缩写不得作为归属证据——删除与排除一侧同样适用；凭名称怀疑的条目，须先取得运营方实证再动（如 starott.com 经实证为 Disney Streaming 后端域、未删）。
20. **解析异常处置**：域名 NXDOMAIN 或解析为空不单独构成注销证据，须结合 RDAP 注册存续与厂商持有证据判定；证据未闭环的登记存活观察、不自动删除，待证据闭环后再按裁定处置。（2026-12-06 增补）非本地解析名的 NXDOMAIN 且无厂商持有证据者删除并登记防回潮；本地解析名除外。SERVFAIL 只证 DNS 委派异常，不证注销或非官方。
21. **宣告核查方法**：大集 IP 段以厂商 AS 宣告全集做包含判定，逐条须落在厂商宣告内或有登记依据；未宣告的厂商登记空间与由他 AS 宣告的条目逐项登记观察；数据源查询失败经重试仍无果的记为查询失败，不作归属异常。（2026-12-06 增补）**Github_IP 登记（2026-12-15）**：185.199.108.0/22 为 GitHub 登记、Fastly 代播，2606:50c0::/32 为 GitHub 登记、子段 Fastly/Microsoft 代播，均按登记依据收录并观察；2620:112:3000::/44 为 AS36459 自有宣告、官方 meta 未列。Actions/Codespaces/importer/shared_ingress 等共享云出站源与入口段不收，上游或 meta 带回不得自动并入；巡检只盯 meta 核心段变化，含官方 meta 与 hooks 变更核查。AS11983 双宣告复核：与 AS396986 同段宣告属转手迹象，每日巡检核 holder；AS137775、AS398175 无路由、AS137718 国内火山引擎，均不入 TikTok 直达行。
22. **存量证据复核**：已收录条目的证据一时不可复现的，登记待复核，不以单轮查无为由删除；取得反证后再按裁定处置。（2026-12-06 增补）
23. **清单外缺口反查**：定期以厂商实体全集（实体数据库、追踪器库、官方资产清单）与在册集做差集，专挖上游与 geosite 均未收录的在用基础设施根；差集候选须多源证据闭环才可入集，证据不足只登记。（2026-12-07 增补；首例：pglstatp.com 旗下 i18n-pglstatp.com 等 Pangle 海外遥测主机，经 Tracker Radar 与 AppGoblin 实测互证后以精确域名补入 TikTok 集。）
24. **跨集接口配对检查**：字节跨集共享的根域须在 TikTok 与 Domestic-Direct 双侧在册（只限字节一家，其他国内厂商海外面随伞直连、不作双侧配对）、条目形态与分工明确，并按配套配置的规则顺序做命中模拟，验分工无串道——字节海外面不得被国内侧误抓直连，国内专属面不得被 TikTok 集误抓（capcut.cn 被 capcut 关键词遮蔽为登记在案的防漏例外）；双侧全包含的共用根域先命中 TikTok 集属设计内，不算误抓。（2026-12-07 增补；首例范本：TikTok 与 Domestic-Direct 配对专项，共享根 volces.com、pstatp.com 双侧在册、TikTok 块在前先命中（2026-12-30 双侧全包含裁定），akamaized.net 经顺序模拟无串道。）
25. **复核到期登记**：单点 IPv4 /32 条目（现行 2 条：Spotify_IP 1 条、Telegram_IP 1 条；IPv6 /32 大段 22 条非单点、不计入）与 _Process 全部条目整批登记复核到期日 2027-03-09；巡检每轮核对到期登记，到期未复核的条目进观察名单，不自动删除。（2026-12-09 增补）

**缺口抉择执行登记（2026-12-07）**：
- 内容 23 首跑待裁项经裁定后落地。
- Netflix 地域根 10 个（netflix.co.uk、netflix.de、netflix.es、netflix.nl、netflix.pt、netflix.in、netflix.co.jp、netflix.co.nz、netflix.com.br、netflix.com.mx）逐条实证为 Netflix 官方国家站（现行均跳转 netflix.com），成套并入 Netflix_Domain v2.5.3。
- AI 集按服务实质收 deepl.com（DeepL）、replika.com 与 replika.ai（Replika）、janitorai.com（JanitorAI），并入 AI_Domain v2.5.19；canva.com 实质为设计平台、AI 仅为其功能之一，裁定不入 AI 集，上游带回不自动并入。
- 得到 dedao.cn、igetget.com 按 DD 分类头部口径并入 Domestic-Direct_Domain v2.6.26。
- ABC 地方台 8 域逐域核实均为 ABC Owned Television Stations 自有台（abc7ny.com、abc7.com、abc7chicago.com、6abc.com、abc7news.com、abc13.com、abc11.com、abc30.com），全数并入 Disney_Domain v2.5.9，非自有加盟台不在此列。
- changdunovel.com 实证为字节国内阅读产品常读小说的现行站点（页面资产走今日头条 CDN、注册存续），并入 Domestic-Direct_Domain。
- cjsplatform.com 经核为新注册的停放域名（NS 指向停放服务、无在用服务），与在册穿山甲 csjplatform.com 无关，登记「已核、无此物」结案不收。

**盲审分拣落地登记（2026-12-16）**：
- 删除并登记防回潮（上游带回不得自动并入）：aplleipods.com、app0le.com、apple-appstore.cn、apple-ibooks.cn、apple-maps.cn、apple.com.mwcloudcdn.com、appleafrica.com、appleantilles.com、appleappstore.cn、appleclassicipod.com、applecom.com、appledns.com.cn、applepaycash.cn、applepaycash.com.cn、applepaysupplies.cn、applesiri.cn、appletv4.cn、appstoreapple.cn、atom.io、binance.cc、bytevcloudvod.com、copilot-stg.com、crowdtangle.com、ctrip.co.th、facebook.br、faceshift.cn、fbcdn-a.akamaihd.net、gcloudcstest.com、git.io、homepod.cn、icloud.net.cn、icloudapple.cn、igtv.com、itunesapple.cn、jcloudimg.net、lenovocust.cn、onefifteen.net、oppo.mobi、p.to、periscope.tv、pscp.tv、qcloud-edumall.com、qcloudcdntest.cn、qcloudmarket.com、qdwebim.com、qqgameapp.com、qqgamedesign.com、spotify-com.akamaized.net、tdnsdl2.cn、tdnsdl3.cn、tdnsdl5.cn、tellapart.com、tencent-gcloud.com、tencentbyod.com、tencentcloud-aiot.com、tencentcloudmarket.com、tencentdms.com、twitpic.com、vine.co、weibocdn.cn、xn--gtvz22d.wang、zhihu.dev、hulu.jp。Gate 交易所域名为用户点名保留，不在此列；火币与 HTX 已按 2026-12-06 口径清出，不得自动带回。
- 形态红线：github.io、Blogspot 各国后缀、appspot.com、cloudfunctions.net、firebaseapp.com、firebaseio.com、aliyuncs.com、myqcloud.com、myqcloud.net、gateway.ai.cloudflare.com、host.livekit.cloud、turn.livekit.cloud、ai.azure.com、bam.nr-data.net、plex.direct、ui.direct、ts.net 整段不得回潮；普通品牌 DOMAIN-KEYWORD 不得回潮，Netflix 窄串与 TikTok capcut、tiktok 为明示例外。云租户 IP 整段与云 ASN 直达行不得回潮。
- 进程删除登记：Music、TV、WeatherWidget、com.apple.Maps、com.attempt.afusekt、com.oumi.utility.media.hub、com.riri.finflow、nekox.messenger、com.sankuai.youxuan 不得自动带回。Apple Sony TV 包名、DD 存量六包名、TikTok 变体包名保守保留，登记巡检复核（2027-03-09 整批复核到期时未证实者再议）。
- 2026-12-26 终极版清理登记：删死进程 com.microsoft.copilot、com.x.android.lite、ApplePhotoStreams.exe；sanyjp.com、meiawards.com 裁定不收落 GEOSITE,cn；删死域名 phind.com、boce.com（IP 检测同类）、hupun.com、hupun.com.cn、local-ip.online、douyinvod.click（仿冒）、ximalaya.men 及 DD 已关停品牌 52 条（悟空问答/考拉/虾米/拍拍/糯米/搜搜/一号店/ZUK/土豆/蘑菇街等，清单见 CHANGELOG）；LAN 删 hiwifi.com、phicomm.me。以上不得自动带回。字节共用 CDN/GSLB 9 条（bfcdnbf/bfcdnrd/bfcdnsc/bvfcdn/bvfcdn2/bvfcdn3/bhgslb/bplslb/bvgslb 的 .com）自 DD 移入 TikTok 集，amemv.cn 为国内抖音域留 DD。（现状补注：2026-12-30 双侧全包含口径后，此 9 条在 TikTok 与 Domestic-Direct 双侧在册；上句记当日移入动作。）
- 2026-12-30 巡检共享租户登记：doubao.link（字节豆包用户生成应用通配托管后缀）、bcehost.com（百度云虚拟主机租户临时地址后缀）、cn-beijing.maas.aliyuncs.com（阿里云百炼工作空间租户父域）整段不收，上游带回不得自动并入；厂商自有精确主机经证据闭环可收（如 dashscope.aliyuncs.com 已按 DOMAIN 精确收录）。
- 2026-12-27 挂起清零登记：duoduoke.net、zjxingyun.xin、yihetang.com、meta-huanxuan.com、eprintsw.com 经用户裁定全部不收（理由见 CHANGELOG 同日条目），不写显式规则。以上不得自动带回；yihetang.com 不得援引头部连锁为由自动并入 DD，meta-huanxuan.com 无官方关联证据不得并入。
- IP 生成登记（2026-12-16）：Google_IP 为 goog.json 减 cloud.json 净段（Fiber 不在 goog.json 内）；Netflix_IP、Disney_IP、Meta_IP 为 RIPEstat 现行宣告 collapse；Domestic-Direct_IP 中段逐段审计后仅爱奇艺 AS133865 三段保留，其余为阿里云、腾讯云 ASN、无宣告或运营商采样段，已删。Spotify_IP 现行 1 条登记单点 35.186.224.39/32（dealer.spotify.com 现行解析得证）；35.186.224.47/32、104.154.127.126/32、104.154.127.247/32 于 2026-12-16 多源复核未得证（无现行 Spotify 域名解析指向、反向解析 bc.googleusercontent.com、443 无 Spotify 证书、AS396982 GCP 租户空间），已删除并登记防回潮，上游带回不得自动并入。

差集雷达第一轮并入登记（2027-01-01，用户批准按建议全部搞）：数据源为 bett-rules geosite / geoip 差集审计（geosite 候选 2,500 个、geoip 服务类 46 类），逐条联网核方向后并入，未并入候选维持各自原登记、不因本轮落选而删除登记。并入：Meta 防御注册 whatsapp-plus.info / .me / .net（NS 为 facebook.com）入 Meta_Domain；openaimerge.com（MarkMonitor 企业锁、crt.sh oai 子域证书链）入 AI_Domain；qy.net（爱奇艺 NS）、msstatic.com（虎牙 huyatvns NS）入 Domestic-Direct_Domain；Alphabet 子公司 calicolabs.com、isomorphiclabs.com、gfiber.com、webpass.net、wing.com（NS 均为 googledomains.com）入 Google_Domain；字节国内面 maoxiangai.com（猫箱）、shidianguji.com（识典古籍）、qznovel.com / qznovelpic.com / qznovelstatic.com / qznovelvod.com（番茄小说基础设施，bytedns）、pixeldance.com（豆包视频生成，volc-dns）、writingo.net / writingo-editor.com（火山写作）入 Domestic-Direct_Domain；国内 AI 头部 kimi.com、metaso.cn、tiangong.cn、liblib.art / liblib.cloud / liblib.tv、stepfun.com、aispeech.com、unisound.com、xiaohuanxiong.com 入 Domestic-Direct_Domain；字节产品面 arco.design（ArcoDesign）、baike.com（快懂百科）、wukong.com（小悟空）、okr.com（飞书 OKR）、letsign.com（电子牵）入 Domestic-Direct_Domain。双侧新增 2 条（内容 10 登记 D 同步扩至 197 条）：isealsuite.com 为飞连 / SealSuite 共用基础设施（海外面 corplink 子域挂 BytePlus 隐私政策、cdn 子域供 sealsuite.com 门户，国内面为飞连客户端同名 CorpLink），applogcdn.com 为字节遥测 CDN（AppLog / RangersAppLog 全球 SDK 共用，geosite 标 telemetry，与 pstatp.com 同类）；两条证据为产品面与基础设施同源推定、非海外客户端抓包实证，巡检须复核，证据反转时按内容 10 处置。IP 层：AI_IP 补 OpenAI AS401518 宣告 48.101.202.0/23 并与 48.101.200.0/23 collapse 为 48.101.200.0/22（条数仍 7 条）；Apple_IP 补 Apple Distribution International AS31128 现行宣告九段（88.209.219.0/27、139.178.192.0/22、139.178.196.0/23、139.178.198.0/24、2803:3b80:c020::/48、2a01:b746:100::/46、2a01:b746:104::/47、2a01:b746:106::/48、2a0f:3400:500::/48，RIPEstat 宣告 collapse）；Domestic-Direct_IP 补哔哩哔哩 AS140633 唯一宣告段 103.151.150.0/23（同 AS 的 2001:df3:c680::/44 无宣告不收）。挂起登记：三件套待加 Apple 块 IP-ASN,31128,Apple,no-resolve（714 / 6185 之后），须用户审核后才上传 Gist，本轮未改 Gist，根 README 直达行清单与 Apple 集示例暂不加此行（直达行仍 32 条），加行时三处同步。Steam 不建集挂起：Valve AS32590 IPv4 段现行宣告、落 MATCH 已走代理方向不变，geoip steam 类 24 段中 IPv6 为聚合宽段含大量未宣告空洞；将来建集须按三分类成套、只收现行宣告段、IPv6 按宣告细段收窄，等用户确认要用再建，巡检不得自动建集或并入。TikTok 集 README「GEOIP,tiktok（无此类别）」措辞订正为 bett 数据源有 tiktok 类 42 段、聚合宽段维持不收；同集存量总数 262 条订正为 270 条（旧账未跟 2026-12-30 gcloud 并入）。本轮全仓 54 份、7,822 条，唯一条目 7,302 条，重复 520 条（提取集 323 + 字节双侧 197）。

## 四、形式检查（22 项）

内容对了，还只是过了一半。全仓的编排另有一套规矩，一份文件也不能例外：

1. **头注**：每份文件固定两行头注——版本、日期、时间、条数一行，内容说明一行。
2. **升版**：一经修改即升补丁版，头注的条数、日期、时间同步更新。
3. **语法**：YAML 结构合法，classical payload 写法正确，编码与换行统一。
4. **内核实载**：用 Mihomo 内核实际加载验证，运行时计数与文件条数逐份一致。
5. **排序**：PROCESS-NAME 不区分大小写升序 → DOMAIN 升序 → DOMAIN-SUFFIX 长度降序、同长升序 → DOMAIN-KEYWORD 殿后；IP 段 v4 在前、前缀长度降序、地址升序。
6. **写法统一**：IP 段一律写作 IP-CIDR（不用 IP-CIDR6）；逻辑规则按其首个子条件的类型归段。
7. **文档同步**：条数须文件头注、分类说明与根目录总表三方一致；版本号须文件头注与根目录总表一致（分类说明不列版本号）。
8. **致谢名单**：根目录的来源致谢与实际采用的来源保持一致。
9. **命名结构**：文件夹、文件名与分类口径全仓一套，不各写各的。
10. **主本全量**：厂商主本必须包含旗下全部服务；拆出独立集后主本条目集合须与拆分前逐条一致，瘦身不合格。
11. **独立集合格**：独立集须与双源类别全量对齐；共用基础设施不进独立集；靠宽条目覆盖的子域名具名补入须有证据；与主本的条目重合属设计内，不计跨集重复。
12. **对外口径一致**：仓库 About、频道文案的口径与仓库现状一致；文案定版不写分类数、条数等易变数字。
13. **致谢去留核实**：移出致谢名单前，须经官网、发布节奏、公告等多渠道实时核实确已停更；仅凭仓库久未提交不得判定不活跃，判定不活跃也不影响其条目保留。（标注：本项「取不到不等于不活跃」与流程检查第 6 项共用同一判据，两项对象不同——本项管致谢名单去留、第 6 项管来源监控，不重复立规。）
14. **同模检查**：公共说明指向同一出处；指向句须含相同要素（出处章节与概念名），各集独有句式保留，不要求逐字相同。无对应层的文件省略该要素（如 Emby 无 IP 层不写 no-resolve、LAN 无进程层不写进程生效），与现行 14 份分类 README 实际一致。
15. **文案只留结论**：分类 README 与根 README 只写结论与使用必需信息；MAINTENANCE 的登记论证与根 README 的机理说明属维护档案，不在此限。
16. **技术表述核实**：文档中对内核与客户端行为的表述（如 find-process-mode 的三档语义），须以官方文档或源码为准，不得凭界面印象写。
17. **落点不写死**：文档与清单只写规则层面的事实，不把某个具体配置中的最终落点写死（如某站删除后在该配置里实际落哪一组）。
18. **头注描述对齐**：每份文件的头注内容说明须与 payload 的实际构成逐项对得上——列举的主要服务在文件内要有条目，文件内的主要构成在列举中要有着落。
19. **文档叙述逐字校对**：README 与清单中的叙述性表述（家数、构成、口径描述）须逐字与现行文件构成对得上，不止版本与条数的数字对账；叙述与构成不符即不过。（2026-12-06 增补）
20. **数字现数**：文档与报告中的条数、重复数、构成数须当次实测并注明计数口径，不得沿用旧报告或转述的数字；口径不同得出的数字须写明各自口径，不并列混用。（2026-12-09 增补）
21. **size-limit 余量**：size-limit 须对现行文件留余量（目标约一倍，小文件下限 1,000）；超限后果为静默截断残缺，巡检每轮核对示例上限仍高于现行字节数，文件长大同步调高。（2026-12-09 增补）
22. **取舍量化明写**：设计内取舍（父集与子集全引的重复条数、整段归属的覆盖范围、宽关键词的捕获面）须在根 README 以现行实测数字量化明写；巡检核对所写数字与现状一致。（2026-12-09 增补）

## 五、流程检查（9 项）

每次同步，都要按这套固定的流程走完，走完才算完成，少一步都不算：

1. **水位比对**：逐家核对上游自上次检查以来的新数据，无更新的来源不重复处理。
2. **两轮检查才推送**：候选条目过完内容与形式两轮检查、且落在既定原则覆盖范围内的，自动并入推送；原则覆盖不了的只登记、等人工裁定。
3. **推送后逐字节回读**：回读远端与备好版本逐字节比对，一致才算落库。
4. **状态与记录留档**：每轮水位、并入与裁定结果留档，下一轮接着查。
5. **配置联动回归**：独立集是否被三件套引用以维护者裁定为准（现行已接入主本级域名集与进程集及既有 IP 集，不引用独立集，Github_IP、Disney_IP 亦未接入，维持叶子组结构）；引用变化时覆写脚本须实跑回归（含链式代理），引用序为独立集在前、主本在后。此序同样管仓库文档与各集示例的引用顺序：子集与父集出口不同时，子集必须排在父集之前，同出口时顺序不影响结果；巡检须核对文档与示例的引用顺序与此一致。（2026-12-09 增补注：本句后半系外部评价整改经验并入，与本项原句同规、不另立新项。）**脚本回归用例细则（2026-12-07 增补，不单独计数）**：覆写脚本改动须实跑以下用例——
  - 同名不同服务器节点全部保留（第二台按最终名改名、不丢弃）；
  - proxy-provider 的 override.dialer-proxy 引用在节点改名时同步改指；
  - 节点名与保留名碰撞时改名不错位；
  - 链式中转被改名时链不断且中转不进策略组；
  - 引用全环时回退全节点进组防空组；
  - 无同名输入时产物与上一版逐字段一致。
  - 用例基线：MihomoOverride.js v1.3.44 修复时的 6 组实跑用例。
6. **受阻来源处置**：来源暂时取不到数据的，只登记监控、不强行突破；取不到不等于作者不活跃、也不等于没有更新。（标注：「取不到不等于不活跃」与形式检查第 13 项共用同一判据，对象不同，不重复立规。）
7. **CHANGELOG 时效**：每次提交落地后，须在同一轮内为 CHANGELOG 补落地记录；条目只写已落地的事实，禁止留「待生效」「待提交」类表述；被后续提交超越的旧表述以补记条目订正，不回改历史原文。（2026-12-09 增补）
8. **CI 钉版全套**：CI 的运行镜像固定大版本标签（ubuntu-24.04，非 digest）、Python 版本、Action 完整 SHA、依赖版本与哈希清单（scripts/requirements-ci.txt）成套固定；改动其中任何一处，须全套复查其余各项仍处固定状态。现行钉版 checkout v7.0.1、setup-python v7.1.0（完整 SHA 见 workflow）；workflow 的 contents: read 权限、timeout、concurrency 取消同属固定项。（2026-12-09 增补，2027-01-01 审计更新）
9. **校验脚本负例自测**：scripts/validate.py 的九类负例自测（tests/selftest.py：坏 YAML、坏 CIDR、未登记遮蔽、未登记字节双侧遮蔽、缺文件、头注条数错、集内重复、条目值格式坏、同文件遮蔽）须随脚本同步维护；脚本或放行登记改动后自测必跑，九类负例全被拦且正例通过才算完成。（2026-12-09 增补，2027-01-01 审计扩至九类）

## 六、专项与审计方法（14 项）

日常巡检过前五节；本节管专项审查与审计方法，触发条件写明，不靠临场想起：（2026-12-16 增补）

1. **外人盲审**：重大版本与终极版发布前必做。暂时借用新的人格、视角与身份，不带维护记忆、不看既往结论与报告，只看仓库与外部来源，对抗式挑错，只审不改；盲审结果未按维护口径过滤，须逐条分拣（真错修、设计补文档、不采纳写理由）后才算闭环。
2. **独立复核不自证**：生产者结论不得自证，94 项检查与推送前复核须由独立复核者执行；FAIL 项修复后二轮复核。
3. **全仓衔接一致性终检**：重大改动落地前，从第一个字到最后一个字核文字、注释、备注、README、CHANGELOG、计数、版本、链接与结尾链同文件实况衔接，无对不上、无过期残留、无含糊过度声称。
4. **ASN 直达行清单完整性**：根 README 清单号码与厂商逐条对应、漏多核清、与各集对齐、照抄可运行，rules 键与顺序陷阱明示。
5. **死域与遮蔽全量定期扫描**：NXDOMAIN、SERVFAIL 全量统计处置，同文件与跨集遮蔽全量扫描；官方防御注册保留明示，非官方无证据死域删除登记。每日巡检核新增候选，重大版前全量扫。
6. **共享租户专项审查**：共享租户后缀与云租户 IP 段逐条查捕获面，整段吸入第三方流量者收窄或删，保留的精确主机与出口段明示依据（与内容 4、6 并行，本项管全量扫描义务）。
7. **Release 对齐**：每次推送落地同轮发布当日 Release 对齐 main HEAD，tag、提交与条数登记同 CHANGELOG 同步核对，不假称已发。
8. **Gist 冻结边界**：Gist 未经用户当次明确指令不动、不改、不私自读取；仓库巡检授权不扩展至 Gist。
9. **三件套同步纪律**：获授权时按 Custom 主本 → Override 一比一复刻 → 3X-UI 顺序同步；覆写 DIRECT/REJECT 尾与 3X-UI 单组 PROXY 为必需设计，链式代理 dialer-proxy 逻辑不得破坏，节点变更只落 Custom。
10. **Aethersailor 常设口径**：单源、非主流、非点名、无官方闭环四项齐备直接登记不收、一行日报；任一不齐挂起等裁，用户可撤。
11. **DD 收录口径**：只收分类榜头部主流（伞内整包）与用户点名两类，非主流不收、靠 GEOSITE,cn 与 GEOIP,CN 兜底，清出长尾不自动带回（登记细则见内容检查登记附录）。
12. **文档篇幅与文案来源**：README、简介与备注短句正式、不长篇；文案只从该集文件事实得出；分类 README 示例全量保留、独有句式不抹平为千篇一律、世界名著式笔法意象只承载文件事实。
13. **no-resolve 口径**：_Domain 与 GEOSITE 不带、_IP 集故意不带、GEOIP 与 IP-ASN 带且排同块 _IP 之后，不得按通用惯例改。
14. **结构模型**：提取集与全量主本并存、非搬家分家；每集应用、域名、IP 三分类成套，无此层须审计登记、不硬凑；Android 进程与 iOS 域名/IP 双平台量身，进程层不得掩盖域名与 IP 漏项。

# 变更日志

本文件自 2026-12-08 起记。此前的演变以 git 提交历史为准，不在此追记。历史条目中的「待生效 / 待补打 tag」表述以其后补记条目为准，不回改原文；条目日期为落地日。登记口径：tag 与 Release 一一对应、指向该版最终提交，tag 对应行逐版登记于本文件头；各规则文件版本号以文件头注为准、与根 README 文件清单表一致，本日志只记变更涉及的版本升降，不逐份复列现行版。tag 对应（现行）：v2027.01.01.2 = b40131f、v2027.01.01.1 = 155d3a6、v2027.01.01 = 34d88a9、v2026.12.30.2 = acef646、v2026.12.30.1 = 4f3225e、v2026.12.30 = 4bd41a7、v2026.12.27 = 9de4ee9、v2026.12.26.3 = 4cd40a1、v2026.12.26.2 = 670e579、v2026.12.26.1 = 8429854、v2026.12.26 = 3cf4edc、v2026.12.20 = 8fa5400、v2026.12.17 = 13e7e8d、v2026.12.16.4 = 9aa607a、v2026.12.16.3 = aa34da4、v2026.12.16.2 = c2b4d57、v2026.12.16.1 = 789931e、v2026.12.16 = b86bb8f、v2026.12.15.5 = a18cf6d；更早 tag 以远端 tag 列表为准。

## 2027-01-01

- README 两轮重排（用户裁定终极版、原本意思/风格基本不改变）：第一轮提交 0adea9b，15 份 README 拆段拆条、引用示例折叠、根 README 主页化（一键使用上移、加目录）；第二轮提交 717adee，章节纯度归位——特性只讲特性（捕获面账本移架构与口径）、分流理念只讲理念（收录口径移架构、覆盖说明移使用须知）、分类注意只留本集事项、通用指针合并一行、结尾链删下一集数字消除四处重复维护。两轮均为文档版式与归位，规则零改动，全仓仍 54 份 / 7,759 条，唯一条目 7,247 条、重复 512 条不变；三轮合并发布为 v2027.01.01，tag 指向本条目所在提交。同批审计修正本日志三处登记：文件头补登 v2026.12.30.2 = acef646、2026-12-16 节巡检条括注日期误抄订正、2026-12-15 节补条数链排列说明。
- 全仓终极审计修复（83 个文件逐字逐行五路审计后）：validate 新增 54 份期望文件清单、条目值格式与同文件遮蔽校验、登记陈旧校验，selftest 负例扩至九类，workflow 权限收窄至 contents: read 并升级 Actions 钉版；文档口径闭环——代理软件禁收与 IP 检测站不收同步根 README、平台服务命名空间整段保留登记（hf.space、v0.app 等国外 AI 平台在 AI 集，edgeone 五域在国内直连集，按生态归属裁定）、双闸术语统一、手动接入补全量骨架代码折叠块。规则条目零增删，全仓仍 54 份 / 7,759 条。
- 终极版规则修正（用户批准全部，待核项外部证据审结后）：AI_Domain 删除共享遥测入口与 WorkOS 组织号 3 条、sourcegraph.com 1 条，迁入 YouMind 三条（自 Domestic-Direct，新加坡运营海外 AI 与 Manus 同口径）升 v2.5.30（207→206 条）；Domestic-Direct_Domain 删除归属不明小域名 9 条并迁出 YouMind 三条升 v2.6.41（3,126→3,114 条）；TikTok_Domain 补入 gcloud 系 6 条字节全球共用基础设施双侧在册、AppsFlyer 4 条由 DOMAIN-SUFFIX 收窄为 DOMAIN 升 v2.5.14（252→258 条，双侧共用 189→195，258=195+62+1）。全仓 54 份 / 7,752 条，唯一条目 7,234 条，重复 518 条（提取集 323 + 字节双侧 195）。删除项登记防回潮，flxvpn.net 定性为 Netflix 自有内部域名。

- 每日巡检并入（12-31 与 1-1 两轮合并续跑，覆盖 12-30→1-1 上游变化）：Google_Domain v2.5.26/809 → v2.5.27/812 并入 googlegroups.com、adsbygoogle.com（NS 委托 Google）、protobuf.dev（NS 委托 googledomains、Protocol Buffers 官方文档）；Domestic-Direct_Domain v2.6.41/3114 → v2.6.42/3132 并入 18 条——workbuddy.ai（腾讯 WorkBuddy 国际版，国内厂商海外面随伞直连）、oschina.cn（开源中国官方邮箱域）、qmail.com 与 rtxapp.com（NS 委托 qq.com）、tencentmeeting.cn（腾讯会议官网）、qiandai.com（美团钱袋宝）、hstong.com（新浪集团旗下）、occpay.com（携程程付通，携程 SRC 官方明列）、didipayment.com.cn（NS 委托滴滴自有）、aibank.com 与 citicaibank.cn（中信百信银行）、bydauto.com.cn、bydglobal.com、bydoceanauto.com、fangchengbao.com、tengshiauto.com（NS 委托 byd.com.cn，比亚迪海外面随伞直连）、abchina.com.cn（农行）、cnfin.com（新华社中国金融信息网）。同步根/Google/Domestic-Direct README 条数与版本，补登 tag 对应行 v2027.01.01 = 34d88a9、v2027.01.01.1 = 155d3a6。被闸/挂起：v2fly 大批 cn 新增中伞外新家族（金蝶、南方报业、北森、社科院、地方城商行等）与证据未闭环的伞内域（effirst.com、xiaomiauto.com、ifly 系 5 条、xianyu.com 等）挂起等裁定，非主流长尾闸掉靠 GEOSITE,cn/GEOIP,CN 兜底；Aethersailor 投稿 7 域按常设口径登记不收、lanzb.com 疑蓝奏云轮换域挂起。全仓 54 份 / 7,773 条，唯一条目 7,255 条，重复 518 条全为设计内重合。本条目所在提交拟发布为 v2027.01.01.2，其提交号于下次推送时补登 tag 对应行。

- 差集雷达第一轮并入（bett-rules geosite / geoip 全量差集审计后逐条核方向，用户批准按建议全部搞）：Meta 防御注册 whatsapp-plus.info / .me / .net 入 Meta_Domain v2.5.11（552 条）；openaimerge.com 入 AI_Domain v2.5.31（207 条）；Alphabet 子公司 calicolabs.com、isomorphiclabs.com、gfiber.com、webpass.net、wing.com 入 Google_Domain v2.5.28（817 条）；字节国内面 9 条（猫箱、识典古籍、qznovel 系 4 条、pixeldance、writingo 系 2 条）、国内 AI 头部 10 条（kimi.com、metaso.cn、tiangong.cn、liblib 三域、stepfun.com、aispeech.com、unisound.com、xiaohuanxiong.com）、字节产品面 5 条（arco.design、baike.com、wukong.com、okr.com、letsign.com）与 qy.net、msstatic.com 入 Domestic-Direct_Domain v2.6.43（3,160 条）；isealsuite.com、applogcdn.com 共用面双侧在册，TikTok_Domain v2.5.15（260 条），字节双侧登记扩至 197 条。IP 层：AI_IP v2.5.3 补 AS401518 宣告段并 collapse（仍 7 条）；Apple_IP v2.5.5 补 AS31128 现行宣告九段（19 条），三件套 IP-ASN,31128 行待用户审核上传登记于 MAINTENANCE；Domestic-Direct_IP v2.5.13 补哔哩哔哩 AS140633 香港宣告段（4 条）。Steam 不建集挂起登记；TikTok 集 README GEOIP,tiktok 措辞与存量总数 262 条订正。全仓 54 份、7,822 条，唯一条目 7,302 条，重复 520 条（提取集 323 + 字节双侧 197）。v2027.01.01.2 = b40131f 补登于页首。

## 2026-12-30

- 删除 Overseas-Brands 集（用户 2026-12-30 裁定）：国内厂商国内面与海外面同一生态、同一账号画像，全部随伞直连，厂商看到的始终是同一国内直连 IP 才是正常用户；海外面改走海外代理 IP 反而不正常。字节/TikTok 为唯一例外（TikTok 与抖音生态分开、TikTok 绝不直连、海外在前），双侧打法不推广到其他厂商。同日新建的 Overseas-Brands 集（35 条）整集删除，validate 登记 E 与 selftest 海外品牌负例一并移除，根 README、MAINTENANCE、AI/LAN/Domestic-Direct 集 README 与 Domestic-Direct_Domain 头注同步回退；Kwai 已在册域（kwai.net 等）、Trip.com、WeTV、Bilibili 海外、iQIYI International 等海外面在 Domestic-Direct 直连为预期状态，Temu、AliExpress、Lazada、Poizon、Shein、Keeta、Joybuy 及 kwai.com、snackvideo.com 无条目落 MATCH。Domestic-Direct_Domain 的 194 条条目不动、头注注释同步回退并升 v2.6.40；全仓衔接终检同批修复：AI_Domain、Google_Domain、Instagram_Domain、TikTok_Domain 四份排序违规按形式 5 重排并升补丁版（条目集合不变），validate 登记 B 清空过期放行、登记 D 放行范围与代码对齐、AND 复合规则死代码移除，Meta/Github 集 README 表述与 payload 对齐。补登 tag 对应行 v2026.12.30.1 = 4f3225e。全仓 54 份 / 7,759 条，唯一条目 7,247 条，重复 512 条全为设计内重合。本条目所在提交已发布为 v2026.12.30.2 = acef646，tag 对应行已于 2027-01-01 审计时补登本文件头。

- 字节双侧全包含（用户 2026-12-30 裁定：国内与海外必须全部包含、先走海外后走国内，取代共用根域不得回迁 Domestic-Direct 的旧口径）：Domestic-Direct_Domain v2.6.38/2932 → v2.6.39/3126，补入 194 条——全球共用 189 条与 TikTok 集同形双侧在册（pstatp/snssdk/byteimg/bytedance/zijie/activity/volces/Lark-Feishu 共用基础设施等，含存疑 9 条登记巡检复核），加国内面缺失 5 条（capcut.cn、lark.cn、larkmeetings.cn、larkrooms.cn、zjbyte.cn）。TikTok 集条目一条不删（TikTok_Domain 仅头注口径同步升 v2.5.12），海外专属 62 条不入 Domestic-Direct，DD 内海外误入复核为 0。顺序不变：TikTok 块在国内直连块之前先匹配，共用流量先命中海外走代理，国内专属落直连。MAINTENANCE 内容 8/9 加双侧全包含例外、内容 10 换新裁定；scripts/validate.py 新增设计内重合登记 D 放行这 189 条双侧重合与 capcut 关键词遮蔽 capcut.cn，未登记遮蔽仍判失败；根 README、TikTok、Domestic-Direct 与 AI 集 README 同步，根 README iOS 两层条数订正为 35 份 / 7,474 条，根 README 与 TikTok README 补 GEOSITE,tiktok 直达行（配套三件套实有、文档此前漏列）。补登 tag 对应行 v2026.12.30 = 4bd41a7。其他国内厂商同类扫描同批落地：新建 Overseas-Brands 集（Overseas-Brands_Domain v1.0.0，35 条）收独立海外品牌 Temu、AliExpress、Lazada、Poizon、Kwai、Trip.com、Bilibili 海外、WeTV、iQIYI International、Keeta、Joybuy、Shein，排在 Domestic-Direct 之前先匹配；8 条与国内侧同形在册重合、另 8 个具名主机被国内侧后缀覆盖，均属设计内，validate 登记 E 逐条放行；新建 Overseas-Brands README，tests/selftest.py 纳入新集与登记 E 负例；共用 CDN 根域不整包收，RedNote、滴滴海外、携程国家站、安克系等具名挂起（MAINTENANCE 内容 10）；配套三件套尚未引用新集，配置接线待用户指令。全仓 55 份 / 7,794 条，唯一条目 7,274 条，重复 520 条全为设计内重合。本条目所在提交拟发布为 v2026.12.30.1，其提交号于下次推送时补登 tag 对应行。


- 每日巡检并入（覆盖 12-28→12-30 上游变化，12-29 上游核查未完成）：Google_Domain v2.5.24/794 → v2.5.25/809、YouTube_Domain v1.0.3/178 → v1.0.4/192 并入 YouTube 国家域与产品域 14 条（youtube.co.it、youtube.co.me、youtube.co.ni、youtube.co.nl、youtube.co.rs、youtube.com.cy、youtube.com.kh、youtube.ec、youtube.hn、youtube.id、youtube.li、youtubebrandcast.com、youtubemusic.com、youtubetv.com，NS 委托 Google、跳转 youtube.com 族，v2fly/MetaCubeX/DustinWin 三源），youtubemusic.com 同入 YTMusic_Domain v1.0.2/4 → v1.0.3/5；Google_Domain 另入 google.ai（Search AI Mode 官方入口，NS zdns.google、跳转 google.com）。Domestic-Direct_Domain v2.6.37/2910 → v2.6.38/2932 并入 22 条：starrails.com（米哈游持有，与 hoyoverse.com/mihoyo.com 同 NS 委托）、tencentcloudmaas.com 与 tencentmaas.com（腾讯云 MaaS 官方 API 父域）、aipage.cn（百度持有）、baiduyijian.com（百度一见）、cysuo.com（百度词元所）、dashscope.aliyuncs.com（阿里云 DashScope 精确 API 主机，DOMAIN 精确）、minimax.cn、qianwenaiapi.com、siliconflow.cn（硅基流动，国内主流）、modelscope.cn（阿里魔搭，国内主流）、roborock 家族 11 条（石头科技官方域族，品类全球头部）。Twitter_Domain v2.5.5/27 → v2.5.6/28 并入 o30969.ingest.us.sentry.io（X 的 Sentry 精确租户主机，DOMAIN 精确）。同步根 README 与 Google/Domestic-Direct/Twitter/LAN/Meta/AI 集 README 条数与版本，补登 tag 对应行 v2026.12.27 = 9de4ee9。被闸：doubao.link、bcehost.com、cn-beijing.maas.aliyuncs.com 为共享租户托管后缀整段不收（MAINTENANCE 登记防回潮）；zjxingyun.xin 为已裁定不收、上游新收不带回；Aethersailor 投稿 9 域按常设口径登记不收。全仓 54 份 / 7,565 条，唯一条目 7,242 条。本条目所在提交拟发布为 v2026.12.30，其提交号于下次推送时补登 tag 对应行。

## 2026-12-27

- 挂起清零（用户裁定 5 域全部不收）：duoduoke.net（多多开票助手官网，非主流）、zjxingyun.xin（多源在册，非主流、无官方归属闭环）、yihetang.com（益禾堂官方域、头部连锁，与 DD 清出连锁品牌口径相抵，不开先例）、meta-huanxuan.com（疑益禾堂小程序，公开零关联证据，只收官方口径下不收）、eprintsw.com（HP 云打印官方域，外国厂商无集映射）。5 域均不写显式规则，走向由现行配置兜底（GEOSITE,cn / GEOIP,CN / MATCH）决定；MAINTENANCE 补防回潮登记，上游带回不得自动并入。补登 tag 对应行 v2026.12.26.3 = 4cd40a1。本条目所在提交拟发布为 v2026.12.27，其提交号于下次推送时补登 tag 对应行。规则 payload 未动，全仓 54 份 / 7,512 条。

## 2026-12-26

- 全仓低级错误终极版清理（用户授权助手裁定，54 份逐集审计）：删 phind.com（已关停）；补 Google 子公司主域名 looker.com、mandiant.com、virustotal.com、wiz.io，www.destinationurl.com/www.pxcc.com 改 DOMAIN 精确；Instagram 提取集移出 instanttelegram.com（主本保留）、补 instagram.org 对齐主本；DD 删 boce.com（IP 检测同类红线漏网）、hupun.com、hupun.com.cn（非虎扑）、local-ip.online、douyinvod.click（仿冒非官方）、ximalaya.men（查无持有）与已关停品牌 52 条（wukongwenda、kaola、xiami、paipai、nuomi、soso、dbank、yhd/yihaodian、zuk、tudou、soufun、haosou、360buy.cn、yunos、elong、duoshan、laifeng、lemall/lecloud、mogujie/mogu、miaopai、meipai、koubei、58ganji、alitrip、duokan、huoshanxiaoshipin、meilishuo、baifubao、i360mall、china.com.cn、cntv.com.cn 等）；字节共用 CDN/GSLB 9 条自 DD 移入 TikTok 集（共用基础设施无法拆国内/海外，按 TikTok 不直连优先）；LAN 删 hiwifi.com、phicomm.me，LAN_IP 头注登记 Teredo 不收与 PCP anycast 两址。MAINTENANCE 补防回潮登记、订正 X Lite 旧句。同步各集 README 与根 README。全仓 54 份 / 7,512 条，唯一条目 7,204 条。

- 进程层终极版清理（用户授权助手裁定）：删 3 条死条目并登记防回潮——com.microsoft.copilot（微软合并后下架，替代包为 Office 枢纽不入 AI 集）、com.x.android.lite（X-Lite 疑退役）、ApplePhotoStreams.exe（照片流 2023 已关停）；补 WhatsApp Windows 商店版宿主进程 WhatsApp.Root.exe。AI_Process v1.0.5/17 → v1.0.6/16、Twitter_Process v1.0.3/5 → v1.0.4/4、Apple_Process v1.0.2/22 → v1.0.3/21、Meta_Process v1.0.5/15 → v1.0.6/16、WhatsApp_Process v1.0.1/4 → v1.0.2/5。同步 AI、Twitter、Apple、Meta、Telegram 集 README 与根 README 条数。全仓 54 份 / 7,569 条，唯一条目 7,261 条。挂起 sanyjp.com、meiawards.com 裁定不收，落 GEOSITE,cn 兜底，不写显式规则。

- 进程包名全量核对修复：补入 Muse 本体包名 com.facebook.aura（Google Play「Muse from Meta」，此前误定性为 Facebook 后台组件未收）——Meta_Process v1.0.4/14 → v1.0.5/15、Muse_Process v1.0.1/1 → v1.0.2/2（与 Meta AI 的 com.facebook.stella 并列，两 App 两包）。同步 Meta 集 README 与根 README 条数。全仓 54 份 / 7,570 条，唯一条目 7,263 条。

- （12-25 08:00 巡检备好、12-26 推送落地）每日巡检同步：Google_Domain v2.5.22/789 → v2.5.23/790、Gemini_Domain v1.0.4/56 → v1.0.5/57，同收 ai.dev（v2fly google-deepmind 类新增，ddranic、DustinWin ai 类与 MetaCubeX geolocation-!cn 互证；NS 委托 ns1–ns4.googledomains.com，https 301 跳转 aistudio.google.com，为 Google AI Studio 官方入口，主本全量与 Gemini 提取集同收）。同步 Google 集 README、LAN 集结尾链与根 README 条数。全仓 54 份 / 7,568 条，唯一条目 7,262 条。

## 2026-12-23

- 挂起清零（用户裁定全部解决）：AI_Domain v2.5.26/206 → v2.5.27/208，并入 flova.ai 与 flova.tv（新加坡 FLOVA PTE. LTD. 的 AI 视频制作服务，flova.ai 为主站、flova.tv 为同品牌产品站，官方归属闭环；Aethersailor 投稿 flova.tv 触发例外挂起至此结案）。izatcloud.net（Qualcomm IZat/XTRA A-GPS 辅助定位域名）裁定不收，落 MATCH 走代理，不写显式规则。同步 AI 集 README 与根 README 条数（AI 集 230 → 232 条，全仓 54 份 / 7,566 条，唯一条目 7,261 条），并补登本文件 tag 对应行 v2026.12.20 = 8fa5400；独立复核另抓出两处结尾链存量旧数一并修正（Github 集结尾链 AI 域名 203 → 208 条、TikTok 集结尾链 Spotify 43 → 40 条且 IP 单点 4 → 1 条）。

## 2026-12-20

- （08:00 巡检）每日巡检同步：AI_Domain v2.5.26 并入 lovableproject.com（v2fly PR #4373 category-ai-!cn 新增，DustinWin ai.list 互证；Lovable 官方文档将 *.lovableproject.com 列为编辑器预览环境域名，与 lovable.dev 本体同属官方持有。lovable.app 为用户发布应用的共享租户后缀，整段吸入第三方站点，按共享租户口径不收）。同步 AI、Domestic-Direct 两集 README 正文条数与现行一致（12-17 并入后正文未跟改的存量偏差一并修正）。全仓 54 份 / 7,564 条。

## 2026-12-17

- （08:00 巡检）每日巡检同步：AI_Domain v2.5.25 并入 openaifoundation.org（v2fly PR #4468 openai 类别新增，MetaCubeX openai 与 category-ai-!cn 互证，官网为 OpenAI Foundation 本体）与 tabbit.ai（v2fly PR #4469 category-ai-!cn 新增，MetaCubeX category-ai-!cn 互证；国际版由新加坡 Lumina Lab 独立运营，按海外 AI 归 AI 集）；Domestic-Direct_Domain v2.6.36 并入 tabbit.com（美团页问国内版，v2fly category-ai-cn 与 MetaCubeX geolocation-cn 互证）、appmiaoda.com 与 miaoda.cn（百度秒哒，NS 委托 ns1–ns4.baidu.com，appmiaoda.com 实取跳转 miaoda.cn）、moark.com（模力方舟 Gitee AI，v2fly gitee 类别与 MetaCubeX gitee、geolocation-cn 互证）、360caigoubang.com（360 采购帮，Aethersailor 投稿，NS 委托 360safe.com 属 360 伞内官方归属硬证据，触发常设口径例外并入）。全仓 54 份 / 7,563 条。

## 2026-12-16

本日条目按落地时刻新→旧排列。

- （15:15 后）Spotify_IP 未得证单点删除：35.186.224.47/32、104.154.127.126/32、104.154.127.247/32 多源复核未得证（无现行 Spotify 域名解析指向、反向解析 bc.googleusercontent.com、443 无 Spotify 证书、AS396982 GCP 租户空间），删除并登记防回潮；35.186.224.39/32 为 dealer.spotify.com 现行解析保留。Spotify_IP v2.5.3/4 条 → v2.5.4/1 条，根 README、Spotify README、MAINTENANCE 计数与单点登记同步（全仓 IPv4 /32 单点 5 → 2 条）。全仓 54 份 / 7,556 条。

- （14:54 后）清单扩版（盲审两轮与终极版经验入法，用户 2026-12-16 裁定）：检查清单自 77 项扩为 94 项（94 = 总原则 3 + 比对来源 21 + 内容 25 + 形式 22 + 流程 9 + 专项审计 14）。原 77 项全保留；新增总原则 3 项（纯度与覆盖率分开声称、残余风险同报、存疑保守落定）与专项审计 14 项（外人盲审、独立复核不自证、全仓衔接一致性终检、ASN 直达行清单完整性、死域与遮蔽全量扫描、共享租户专项审查、Release 对齐、Gist 冻结边界、三件套同步纪律、Aethersailor 常设口径、DD 收录口径、文档篇幅与文案来源、no-resolve 口径、结构模型）。MAINTENANCE.md 为权威文本，巡检任务书与 state 同步 94 项新闸。规则 payload 未动，全仓 54 份 / 7,559 条。

- （14:47 后）盲审第二轮衔接修复：真不一致 12 处、轻微 5 处、含糊声称 8 类逐条修到文字与实况一致（品牌计数、重复账 297×1+4×2=305、最高级表述、TikTok iOS 层、覆写脚本范围、AI 尾置行注释陷阱、本日志时序与 tag 登记、77 项构成算式、出处与母公司表述、DD IP 表述、文档同步项改述；31 个字节共用根域逐个枚举复算；直达行块照抄陷阱、provider 拉取通道、Github 示例定义序对齐）。规则仅删 Apple_Domain 一条同文件遮蔽冗余（buy.itunes.apple.com 被 apple.com 后缀覆盖，v2.5.14/857 → v2.5.15/856）。全仓 54 份 / 7,559 条。

- （14:39）盲审四路分拣落地（域名、IP/ASN、进程、README/结构）：域名删 216 条、加 21 条（共享租户整段、普通品牌宽关键词、NXDOMAIN 死域、已关停产品与同文件遮蔽冗余删除；Gate 为用户点名保留、火币维持清出）；进程 293 → 319 条（通用名与第三方通用播放器删除，桌面端与主流缺口补齐，AND 复合规则删除）；IP 层按生成规则重生成（Google_IP 为 goog.json 减 cloud.json 净段 397 条、Netflix_IP 自有 ASN 23 条、Meta_IP 四 ASN 132 条、Domestic-Direct_IP 收窄至爱奇艺 AS133865 3 条、AI_IP 换 OpenAI 与 Anthropic 自有段 7 条、新建 Disney_IP 55 条）；ASN 直达行补完整至 32 条，云 ASN 与 GEOIP 服务类不设行；TikTok 边界如实收窄、只收官方例外明示、来源九家与 MagicRule 索引性质写明。MAINTENANCE 防回潮登记与口径子条款同步，77 项计数不变。全仓 54 份 / 7,560 条（差额账：15,282→7,560 共减 7,722 条 = 域名净减 195、进程净增 26、IP 层净减 7,553；Github_IP 由 v1.0.0/7 条升 v1.0.1/10 条，Apple_IP、LAN_IP、Spotify_IP、Telegram_IP、Twitter_IP 现行版见根 README 总表）。逐文件现行版本号以根 README 文件清单表与各文件头注为准，本条不逐份复列；当日巡检版 Google_Domain v2.5.21、YouTube_Domain v1.0.2、AI_Domain v2.5.23 已被本轮升版取代（现行 v2.5.22 / v1.0.3 / v2.5.24）。同日独立复核后修正 5 项文档声称（IPv4 /32 单点实为 5 条、IP-ASN 不入集为设计选择、Spotify 单点待真实解析复核、宽捕获方向含直连侧、Twitter_IP 与生成口径例外限定），规则 payload 未动。

- （12-16 08:00 巡检、12-16 推送落地；原括注误抄为「12-25 08:00 巡检备好、12-26 推送落地」，2027-01-01 审计修正）每日巡检同步：Google_Domain v2.5.21 并入 doubleclick.ne.jp 与 youtube-3rd-party.com（v2fly PR #4445 google 类别与 youtube 类别新增，MetaCubeX google/youtube 类别与 DustinWin youtube.list 互证；两域 NS 委托均为 ns1–ns4.google.com，doubleclick.ne.jp 解析落 Google 地址段，youtube-3rd-party.com 注册商 MarkMonitor、2009 年注册存续，主本全量与 YouTube 提取集 v1.0.2 同收）；AI_Domain v2.5.23 并入 undetectable.ai（v2fly PR #4455 category-ai-!cn 新增，MetaCubeX category-ai-!cn 与 DustinWin ai.list 互证，官网为 AI 服务本体）。全仓 53 份 / 15,282 条。

- （01:16）README 文字口径修订（全量审计 7 处）：根 README 手动骨架改述并注明 Github_IP 与 Copilot 两行不在三件套内（不再称三件套现行 72 条）；国内直连伞形制与 DD、AI 两集补字节共用根域整段归 TikTok 的例外；DD 进程构成改准（含 Binance.exe、OKX.exe 两条 Windows 进程名）；使用须知直达行口径与手动接入对齐；MagicRule 原仓已迁站，来源清单与许可行去除失效链接、许可断言弱化为原仓登记；Emby 开篇与只收官方口径对齐；Github 示例措辞与 rules 顺序对齐。规则条目未动，全仓 53 份 / 15,278 条。

## 2026-12-15

本日四条在文件中的排列与落地时刻不完全一致（每日巡检条排在双平台审计条之前），条数链按落地时刻读：15,270 条（每日巡检）→ 15,287 条（双平台审计第一部分）→ 15,301 条（终极版收尾）→ 15,278 条（TikTok/字节硬化，删被整段遮蔽的冗余 23 条）。

- TikTok/字节海外不直连硬化（用户 2026-12-15 裁定，海外字节 100% 不直连、抖音误伤接受）：pstatp.com、volces.com、volces-test.com、emr-volces.com、volcengineapi/volcengine-api 系 .com、volcfcdnbyte.com、volclivebyte.com、amemv.com/.net、zijieapi/cdn/img/url/wap 的 .com/.net、activitybyte.com、byteactivity 系、bdactivity.com 共 31 个字节共用根域整段自 Domestic-Direct_Domain 搬入 TikTok_Domain v2.5.9（DD 升 v2.6.34）；被整段遮蔽的 pstatp 精确条目、-mus.pstatp.com 窄关键词与 volces 区域条目/关键词共 23 条冗余删除。MAINTENANCE 内容检查第 10 项增海外字节不直连子条款（77 项计数不变），校验脚本遮蔽登记同步。全仓 53 份 / 15,278 条。
- 终极版收尾（只收官方口径，用户 2026-12-15 裁定）：新建 Github_IP v1.0.0（7 条，官方 meta 核心段与 AS36459 自有宣告段，共享云出站源与入口段不收）；Disney_Domain v2.5.10 并入 22 条 Disney/Hulu 官方持有的防御域名、删除 marvelsuperwar.com 与 disneyplus.bn5x.net；TikTok_Domain v2.5.8 扩收 pstatp.com 的 TikTok 子域（-mus.pstatp.com 窄关键词与 5 条精确条目），宽关键词 ttcdn 收窄删除，整段后缀仍归国内直连；Apple_IP v2.5.3 并入 AS714 官方宣告缺口（57.102.0.0/15、144.178.0.0/18 整合、2a01:b747::/32、2620:0:1b00::/48）；LAN_Domain v2.5.7 并入 home 整段后缀（.home 未委托为公网顶级域）；WhatsApp_Domain v1.0.1 并入 DOMAIN-KEYWORD,whatsapp 与主本对齐。第三方存量清理：Emby_Domain v2.5.7、Telegram_Domain v2.5.3、AI_Domain v2.5.22、Domestic-Direct_Domain v2.6.33 共删除 20 条（含 DOMAIN-KEYWORD,binance 宽关键词，防镜像域仍被捕获）第三方/无官方证据条目并登记防回潮；Emby 只收官方与 Flow UHD 点名例外，第三方公共服不收，GEOSITE category-emby 不作兜底推荐。MAINTENANCE 内容检查第 11 项增只收官方子条款（77 项计数不变）。全仓 53 份 / 15,301 条。
- 每日巡检同步：Google_Domain v2.5.19 与 Gemini_Domain v1.0.3 并入 g.ai（v2fly PR #4449 google-deepmind 新增，Google Search AI Mode 入口；NS 委托 googledomains、解析落 Google 地址、实取跳转 google.com AI Mode，主本全量与 Gemini 提取集同收）。全仓 52 份 / 15,270 条。
- Android/iOS 双平台审计修复第一部分（A 桶）：Domestic-Direct_Domain v2.6.31 并入 tuniu.com、coolapk.com、moji.com、maimai.cn、ly.com、gov.cn、acgvideo.com、yximgs.com（进程在册、域名不在册的主流域名，iOS 无进程时靠域名层接住）；AI_Domain v2.5.21 并入 host.livekit.cloud、turn.livekit.cloud（ChatGPT 语音）；Twitter_Domain v2.5.4 并入 tellapart.com，Twitter_IP v2.5.5 并入 185.45.4.0/22、192.48.236.0/23、202.160.128.0/22（Twitter 自有 ASN 宣告）；Apple_IP v2.5.2 并入 63.92.224.0/19、205.180.175.0/24（ARIN 登记 Apple）；Google_Domain v2.5.20 并入 gcr.io。根 README 新增 iOS 引用说明与 IP-ASN / GEOSITE / GEOIP 直达行清单，Google、Emby 两集补独立集单引与 iOS 注意，MAINTENANCE 内容检查第 13 项增 iOS 独立成立子条款（77 项计数不变）。全仓 52 份 / 15,287 条。

## 2026-12-13

- 每日巡检同步：Domestic-Direct_Domain v2.6.30 并入 qwen.com（v2fly PR #4450，阿里巴巴 Qwen 国际门户，随 qwen.ai、qwenlm.ai 入国内直连伞）；Gemini_Domain v1.0.2 并入 5 条精确域名（v2fly PR #4444 google-deepmind 新增的 aicode.clients.google.com、aicode.clients6.google.com、alkalicore-pa.clients.google.com、alkalimakersuite-pa.clients.google.com、webchannel-alkalimakersuite-pa.clients.google.com，Google 主本已由 google.com 后缀覆盖、提取集具名补入）。全仓 52 份 / 15,268 条。

## 2026-12-11

- 每日巡检同步：Domestic-Direct_Domain v2.6.29 并入 qingtingfm.com（v2fly PR #4440，蜻蜓FM 伞内域）；Google_IP v2.5.5 并入 Loyalsoldier 202612100020 新增 10 段（AS396982 宣告 8 段、AS36040 宣告 2 段，RIPEstat 逐段实证）。全仓 52 份 / 15,262 条。

## 2026-12-09

- 清单扩版（外部评价整改经验并入，用户 2026-12-09 批准）：检查清单自 70 项扩为 77 项（比对来源 21 个单位不变；内容 24→25、形式 19→22、流程 6→9）。新增七项：内容 25 复核到期登记（单点 IPv4 /32 现行 266 条与 _Process 整批的复核到期日 2027-03-09）、形式 20 数字现数、形式 21 size-limit 余量、形式 22 取舍量化明写、流程 7 CHANGELOG 时效、流程 8 CI 钉版全套、流程 9 校验脚本负例自测；「子集在前」一条与流程 5 原有「引用序为独立集在前、主本在后」同规，合并入流程 5 并扩明适用面（仓库文档与各集示例、不同出口条件），不新增计数。MAINTENANCE.md 为权威文本，巡检任务书与目标登记同步。规则条目未动。
- 落地记录（补记）：第四轮 CI 工作流备稿已由提交 1e04aaa 经网页端提交入仓（中途提交 76b27f5 因编辑器缩进问题触发 validate #10 失败，已修正重提），Actions validate #11 成功，哈希安装步与负例自测步均在 CI 真跑通；稳定版 tag v2026.12.09 同日补打。本文件第四轮条目中「备稿待经网页端提交后生效」的表述，以本条为准。规则条目未动。
- 第四轮工程项（按评价方最终细节建议）：各引用示例的 rule-provider 按各文件现行大小留约一倍余量补 size-limit（根 README 与 14 份分类 README，共 55 处；取值口径注明于根 README「手动接入」示例后，使用须知原「未设 size-limit」表述同步改准）。根 README 补两处复核登记：IP 集单点条目（IPv4 /32 共 266 条，逐集计数见「IP 集的来源与时效」段）与 _Process 条目整批复核到期日均定为 2027-03-09，到期未复核的进观察名单。新增 scripts/requirements-ci.txt（PyYAML 6.0.4 钉版并钉全部发行文件哈希，本地以 --require-hashes 实装通过）与 tests/ 负例自测（坏 YAML、坏 CIDR、未登记跨集遮蔽三类负例加正例，本地实跑全过）。以上已入仓。工作流两处改动（改走 requirements 哈希安装、新增负例自测步）因 GitHub App 无 workflows 权限，备稿待经网页端提交后生效；稳定版 tag v2026.12.09 待在本轮最终 HEAD 上补打。评价方第 1、3 项（宽关键词与大段云 IP 拆可选严格版、IP 按置信分层）经裁定不做，维持现行结构。规则条目未动。
- 透明度补记（按评价方第三次复看）：根 README 为主本与独立集补记全引重复成本——15,251 条中唯一条目 14,955 条，重复出现 296 条（涉及 295 个条目，其中 YouTube Music 进程名一条同见于 Google、YouTube、YouTube Music 三份进程文件、重复多计一次），父集与子集全引时重复匹配、只引一边则无此重复；使用须知补记 main 默认与完整 SHA 的取舍（默认引 main 为跟上每日巡检更新，完整 SHA 锁定可复现、代价是不再自动跟进修订），并注明示例 rule-provider 未设 size-limit、全套全引体量为 52 份 / 15,251 条。规则条目未动。
- 落地记录（补记）：CI 钉版工作流已由提交 cb17da0 经网页端提交入仓，Actions validate #6 成功；第二轮的 CI 工作流（Actions 完整 SHA 与内核实载步）已由提交 038e446 经网页端提交入仓，Actions validate #4 成功。本文件第二轮、第三轮条目中「待经网页端提交后生效」的表述，以本条为准。规则条目未动。
- 第三轮收尾（按评价方第二次复看）：校验脚本 scripts/validate.py 新增域名遮蔽检查——DOMAIN-SUFFIX 对跨目录条目的后缀覆盖与 DOMAIN-KEYWORD 关键词遮蔽，设计内放行登记六项（DD 的 pstatp.com、volces.com 覆盖 TikTok 集，DD 的 qq.com 覆盖 LAN，Github 的 github.io 覆盖 DD，TikTok 进程 AND 内层条件覆盖 DD，Telegram 关键词覆盖 Meta 的 instanttelegram.com），同目录内覆盖属提取集模型设计内；全仓实测跨目录遮蔽 20 对全有登记依据、无真冲突。CI 工作流余下三处浮动版本钉死（PyYAML 6.0.4、Python 3.13.18、运行镜像 ubuntu-24.04）的备稿已备妥，工作流文件因 GitHub App 无 workflows 权限，待经网页端提交后生效。规则条目未动。
- 第二轮整改（按评价方复看）：根 README 子集引用顺序表述更正——子集要走与父集不同的出口时须排在父集之前（与各集示例「独立集在前、主本在后」一致），同出口时顺序不影响结果；本文件上一条中「插在父集 _Domain 之后」的记述以本条为准。校验脚本 scripts/validate.py 增强：新增 YAML 结构解析、CIDR 合法性与跨集冲突检查（设计内重合登记放行：同厂商目录内父集与提取子集的精确重复、Spotify_IP 落在 Google_IP 段内）。CI 工作流固定 Actions 完整 SHA 并新增内核实载步（Mihomo v1.19.34，运行时计数与文件实数对账）；工作流文件因 GitHub App 无 workflows 权限，待经网页端提交后生效。规则条目未动。
- 文字精度修订（按独立复核）：根 README 引用顺序块内尾序改准（_IP 之后为 IP-ASN / GEOSITE / GEOIP，各集按现行配置原序），并补注子集不在三件套 72 条内、手动引用时子集 _Domain 插在父集 _Domain 之后；IP 集来源与时效的方法句补回「或有登记依据」但书，与 MAINTENANCE 内容检查第 21 项一致；进程平台构成段为 293 条补注构成（292 条 PROCESS-NAME 与 1 条 AND 复合规则）；本文件 2026-12-08 条目中 CI 未入仓的表述同步更正为已入仓。规则条目未动。

## 2026-12-08

- 文档与工程化（按外部评价整改）：
  - 根 README 补定位明话（非中立分流库、厂商归属优先、海外面直连的可用性代价）、全仓引用顺序写死、no-resolve 双模式引用法（覆盖优先 / 延迟优先）、进程条目平台构成、IP 集来源与时效表、许可来源补 blackmatrix7（GPL v2）与无逐条来源映射表的边界说明、固定版本引用与校验和方法。
  - AI 集 README 域名数 203 更正为 204，结尾链 Domestic-Direct 条数更新为 3,275 / 3,032；Github 集 README 结尾链 AI 域名数同步更正为 204。
  - 「独立集」「零自建」两处说法改准：独立集为自主体提取、非主本严格子集；零自建为原则、点名破例登记在案。
  - 新增公开校验脚本 scripts/validate.py。CI 工作流文件（.github/workflows/validate.yml）已入仓：因 GitHub App 集成无 workflows 权限，改经网页端提交（20def97），Actions 首跑 validate #1 成功。
  - Domestic-Direct/dd-prune-2026-12-06/ 审计档案（报告与三份 CSV）标注为 2026-12-06 历史快照。
- 规则并入（同日早些时候，已分别推送）：
  - Domestic-Direct_Domain v2.6.28 并入 nocode.cn、nocode.host；v2.6.27 并入 mynocode.host（挂起清零）。
  - AI_Domain v2.5.20 并入 waifulabs.com（挂起清零）。
  - 14 份分类 README、根 README 与 MAINTENANCE 叙述段换世界名著式统一笔法；审计档案 dd-prune-2026-12-06 移入 Domestic-Direct 组内。

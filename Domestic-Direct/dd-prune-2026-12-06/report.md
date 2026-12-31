> **历史快照（2026-12-06）**：本报告与同目录三份 CSV（classification-domain.csv、classification-process.csv、classification-ip.csv）同为 2026-12-06 DD 瘦身当日的审计档案，记的是当时账目：DD_Domain 3,022 条、DD 分类 3,246 条、全仓 15,174 条。现行条数已变，现行数以各文件头注与根 README 文件清单为准，本报告的数字不得当作现行数读。口径亦为当日快照，已被后续裁定取代者以现行 README/MAINTENANCE 为准。

# DD 瘦身执行报告（2026-12-06）

用户 2026-12-06 13:45 下令执行，口径终版：**只留两类——① 用户点名过的；② 国内主流（应用商店分类头部 + DD README 伞形名单内大厂全家整包保留），其余全删。** 本轮覆盖同日上午「存量保留」旧裁定。

## 结果总账

| 层 | 瘦身前 | 保留 | 删除 | 瘦身后 |
|---|---|---|---|---|
| DD_Domain | v2.6.22 / 7,174 | 3,022 | **4,152** | **v2.6.23 / 3,022** |
| DD_Process | v1.0.6 / 125 | 125 | 0 | v1.0.7 / 125（仅升版头注） |
| DD_IP | v2.5.9 / 99 | 99 | 0 | v2.5.10 / 99（仅升版头注） |
| **DD 分类** | **7,398** | | | **3,246** |
| **全仓（52 份）** | **19,326** | | | **15,174** |

- 规则提交 `739a81e`，文档提交 `919faab`，现行 HEAD = `919faab44acd3d27deec88268168686c2ec670c1`。
- 推送后回读 6/6 文件逐字节一致；Mihomo 1.19.34 内核实载 DD_Domain 3,022 / DD_Process 125 / DD_IP 99，与头注计数全对。
- 三件套 Gist 未动。

## 保留构成（DD_Domain 3,022 条，按归类类别）

字节跳动国内 428、腾讯 355、阿里巴巴 255、华为 221、银行 166、京东 134、百度 106、游戏厂商 103、生活服务与社区 98、家电与硬件 92、运营商 89、媒体 80、物流快递 76、点名-交易所 60、云与企业服务 57、航空与出行服务 52、小米 51、360 与安全 49、网易 49、OPPO 系 46、Bilibili 45、招聘与房产汽车 38、快手 37、国内 AI 33、携程系 31、联想 30、教育 30、东方财富与证券 29、新浪微博 25、得物 22、金山与办公 18、汽车 16、搜狐 15、滴滴 14、点名-已裁定存量 10、小红书 9、央企与工业 8、荣耀 8、美团 8、拼多多 7、vivo 6、爱奇艺 6、知乎 4、政务与公共 4、点名-铁路与政务 2。

**保留数高于任务书粗估（约 1,174 留 / 6,000 删）的原因**：标准明文「伞内厂商整包保留」，而大厂基础设施域名体量极大且逐条归属明确——华为 CDN 编号节点约 150 条、腾讯 DNS/CDN 基础设施（tdnsv*/tdnsdl*/tcdn* 等）、字节火山引擎与负载均衡域名（volc* 约 146 条）、阿里云 CDN 节点（kunlun* 等）。这些不是长尾站点，是伞内厂商自有域名，按口径应留。删除数因此为 4,152 而非约 6,000。

## 删除构成（4,152 条）

地方与行业中小站点、地方媒体与地方政务站点、各地地铁与交通卡、B2B 服务商（中小云厂商、SDK 与数据服务商、客服/营销/推送类 SaaS）、中小游戏与内容站点、单一商家与连锁品牌（餐饮、零售、酒旅单店等）、小众工具与已停服产品、海外品牌在华站点等。删除条目流量落回配置的 GEOSITE,cn / GEOIP,CN 兜底直连，语义不变。

## 需单独说明的判定

- **交易所**：点名三家 Binance / OKX / Gate 全留（含 DOMAIN-KEYWORD,binance）；Bybit 曾由巡检并入、按「已裁定存量」留。**Huobi/HTX、Bitget 从未点名、非主流，已删。**
- **点名-已裁定存量（10 根）全留**：平安 4008000000.com、小红书点点（askdiandian.com、diandianlife.top）、统信畅写（changxie.com 系 3 根）、bjpaa.org、统信 UOS（chinauos.com、uniontech.cn/.com）。
- **Manus 相关**：butterfly* 属 AI 集 Manus，已从 DD 清出（DD 不留 Manus，与「Manus 除外」裁定一致）；mchost.guru（TikTok 圈）删。
- **红线维持**：poizon*（Poizon 海外）全删、byteplus* 与 lark*（字节海外品牌）全删；得物本体 dewu.com / duapp.com / shizhuang-inc.com / shizhuang-inc.net 留（当日归类表与现行 DD 集均为 shizhuang-inc 系，无 shizhuang.com 条目）。
- **与既往裁定的关系（按新标准执行、单独报备）**：2026-12-03 家族并入裁定中的乐鑫 Espressif、IPIP、deepin 在新标准下非主流，已随长尾清出；各地地铁/交通卡域名全清出；游戏加速器仅网易 UU 随网易伞留存（薄荷、玲珑等删）；远程控制类（向日葵、ToDesk）删；萌娘百科 moegirl、瑞幸咖啡属长尾，删。
- **DD_Process / DD_IP 零删除**：进程 125 条逐条核，均为分类头部或点名进程（含抖音 aweme/lite 改裁登记项）；IP 99 条均为文件头注名单内厂商（腾讯、阿里、联通、网易等）自有段。两份仅同步升版头注（版本/日期/时间），条目内容未动。

## 验证

- 归类方法：eTLD+1 根域提取 → 厂商家族/类别匹配（精确根、点分词精确匹配、词干子串/前缀规则）→ 未命中根域约 5,435 个逐批人工通读补判；误报抽检通过（jd/ccb/cmb/jlc/kunlun/360/dji/dxm/yto 等前缀与词干逐簇核对），并修正三处系统性误判（腾讯 gcloud 词干误命中、uxin 词干误命中、火山引擎客户域名误判为字节自有）。
- 新文件：无重复；排序按仓库规范全量重排（顺带归位上一轮遗留的 12306.cn、zhangyue.com 两条排序偏差）；删除只减不增，不产生新的遮蔽关系。
- 内核实载（Mihomo 1.19.34，classical/ipcidr 行为实测）：3,022 / 125 / 99 ✓。

## 防回潮登记

- 仓库 `MAINTENANCE.md`：「DD 收录口径定版」已改版为终版口径；新增「按口径清出登记（2026-12-06）」——明文每日巡检从上游带回清出条目时不得自动并入 DD，有主流/点名新证据时单独报告等裁定。
- `~/workspace/goals/mihomo-rulesets-24/hidden_files/state.json`：`repo_head_current`、`total_current` 已更新，`dd_collection_policy_2026_12_06` 已改版（含 dd_current 新版本计数与清出登记，改前备份在本目录 backup/state.json.bak）。
- 口径备忘 `~/workspace/rulesets-audit/dd-collection-policy-2026-12-06.md` 已同步改版。

## 档案

- 删前全量备份（三份 DD 原文件）：`~/workspace/dd-prune-2026-12-06/backup/`
- 逐条归类表（保留/删除 + 判定类别）：`~/workspace/dd-prune-2026-12-06/classification-domain.csv`（7,174 行）、`classification-process.csv`（125 行）、`classification-ip.csv`（99 行；三份行数均不含表头）；副本存 `~/workspace/rulesets-audit/dd-prune-2026-12-06/`，MAINTENANCE 清出登记已指向该档案。
- DD README 与根 README 已对账（DD 分类 3,246、全仓 15,174；DD README 主要覆盖清单同步去除地铁交通卡、游戏加速器等已清出表述）。

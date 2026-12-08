# 变更日志

本文件自 2026-12-08 起记。此前的演变以 git 提交历史为准，不在此追记。

## 2026-12-09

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

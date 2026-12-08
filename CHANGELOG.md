# 变更日志

本文件自 2026-12-08 起记。此前的演变以 git 提交历史为准，不在此追记。

## 2026-12-08

- 文档与工程化（按外部评价整改）：
  - 根 README 补定位明话（非中立分流库、厂商归属优先、海外面直连的可用性代价）、全仓引用顺序写死、no-resolve 双模式引用法（覆盖优先 / 延迟优先）、进程条目平台构成、IP 集来源与时效表、许可来源补 blackmatrix7（GPL v2）与无逐条来源映射表的边界说明、固定版本引用与校验和方法。
  - AI 集 README 域名数 203 更正为 204，结尾链 Domestic-Direct 条数更新为 3,275 / 3,032；Github 集 README 结尾链 AI 域名数同步更正为 204。
  - 「独立集」「零自建」两处说法改准：独立集为自主体提取、非主本严格子集；零自建为原则、点名破例登记在案。
  - 新增公开校验脚本 scripts/validate.py。CI 工作流文件（.github/workflows/validate.yml）已备好，因 GitHub App 集成无 workflows 权限未入仓，待权限开通后补入。
  - Domestic-Direct/dd-prune-2026-12-06/ 审计档案（报告与三份 CSV）标注为 2026-12-06 历史快照。
- 规则并入（同日早些时候，已分别推送）：
  - Domestic-Direct_Domain v2.6.28 并入 nocode.cn、nocode.host；v2.6.27 并入 mynocode.host（挂起清零）。
  - AI_Domain v2.5.20 并入 waifulabs.com（挂起清零）。
  - 14 份分类 README、根 README 与 MAINTENANCE 叙述段换世界名著式统一笔法；审计档案 dd-prune-2026-12-06 移入 Domestic-Direct 组内。

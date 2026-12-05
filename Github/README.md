# Github

本集收录 GitHub 全线服务：Github_Domain 为全量主本（代码托管与 API、GitHub Pages、容器镜像（GHCR）、企业云数据驻留（GHE.com）、github.dev 网页编辑器、状态页与官方博客等，自家子服务一个不缺），Copilot 另有一份自主体提取的独立集。

只需要 GitHub 整体分流的，引用 Github_Domain 即可；Copilot 需要单独走节点（或改指 AI 组）的，再加引 Copilot_Domain 并排在 Github_Domain 之前（先命中先行）。

自家子服务 GitHub Copilot、npm 与 Actions 制品存储均全量收录于主本（Copilot 归本集、不在 AI 集，AI 集只留微软 Copilot）；GitHub 的 IP 段与云厂商共享，按仓库既定口径不建 IP 集；本集亦无应用进程文件。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Github_Domain.yaml](Github_Domain.yaml) | 域名 | v1.0.1 | 70 |
| [Copilot_Domain.yaml](Copilot_Domain.yaml) | 域名 | v1.0.0 | 15 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Github_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Domain.yaml
    path: ./ruleset/Github_Domain.yaml
    interval: 86400
  Copilot_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Copilot_Domain.yaml
    path: ./ruleset/Copilot_Domain.yaml
    interval: 86400
```

引用时：域名集的规则行不带 no-resolve，靠域名本身比对。

返回 [仓库总目录](../README.md)。

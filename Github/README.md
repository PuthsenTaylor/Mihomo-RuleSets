# Github

本集收录 GitHub 全线服务：Github_Domain 为全量主本（代码托管与 API、GitHub Pages、容器镜像、企业云、状态页与官方博客等，含 Copilot、npm、Actions 制品存储等子服务），Copilot 另有一份独立集；Github_Process 为全量进程集。

只需要 GitHub 整体分流的，引用 Github_Domain 即可；Copilot 需要单独走节点（或改指 AI 组）的，再加引 Copilot_Domain 并排在 Github_Domain 之前（先命中先行）。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

Copilot 归本集、不在 AI 集。本集不设 IP 集：IP 段与云厂商共享。

Copilot 不设进程集（「无此层」）：其 CLI 进程名与微软 Copilot 同名、不可区分，桌面应用进程名无官方证据，其余形态由宿主应用的进程承载。Copilot 的流量由宿主进程与 Copilot_Domain 覆盖。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Github_Domain.yaml](Github_Domain.yaml) | 域名 | v1.0.2 | 70 |
| [Copilot_Domain.yaml](Copilot_Domain.yaml) | 域名 | v1.0.0 | 15 |
| [Github_Process.yaml](Github_Process.yaml) | 应用进程 | v1.0.2 | 3 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Copilot_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Copilot_Domain.yaml
    path: ./ruleset/Copilot_Domain.yaml
    interval: 86400
  Github_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Process.yaml
    path: ./ruleset/Github_Process.yaml
    interval: 86400
  Github_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Domain.yaml
    path: ./ruleset/Github_Domain.yaml
    interval: 86400
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Github_Process,Github
  - RULE-SET,Github_Domain,Github
```

Copilot 单独分流时，在 Github_Domain 之前加一行 `RULE-SET,Copilot_Domain,Github`（或改指 AI 组）。

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

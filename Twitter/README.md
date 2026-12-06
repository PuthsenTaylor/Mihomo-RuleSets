# Twitter

本集收录 X 相关服务：Twitter_Domain 为全量主本（X / Twitter、t.co、xAI / Grok 等全部在内），Grok 另有一份独立集，另有 X 全球 IP 地址段。

只需要 X 整体分流的，引用 Twitter_Domain 与 Twitter_IP 即可；Grok 需要单独走节点（或改指 AI 组）的，再加引 Grok_Domain 并排在 Twitter_Domain 之前。应用进程另按同一结构分两份文件：Twitter_Process 为全量主本，Grok 另有独立集。Grok 不单设 IP 文件：其实测解析落点为 Cloudflare 共享 anycast 地址段，没有 xAI 专属、可按服务拆分的 IP 宣告，IP 层经审计定性为「无此层」，其 IP 流量由全家共用的 Twitter_IP 承载。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Twitter_Domain.yaml](Twitter_Domain.yaml) | 域名 | v2.5.2 | 27 |
| [Grok_Domain.yaml](Grok_Domain.yaml) | 域名 | v1.0.0 | 5 |
| [Twitter_Process.yaml](Twitter_Process.yaml) | 应用进程 | v1.0.0 | 3 |
| [Grok_Process.yaml](Grok_Process.yaml) | 应用进程 | v1.0.0 | 1 |
| [Twitter_IP.yaml](Twitter_IP.yaml) | IP | v2.5.4 | 17 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Grok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Process.yaml
    path: ./ruleset/Grok_Process.yaml
    interval: 86400
  Grok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Domain.yaml
    path: ./ruleset/Grok_Domain.yaml
    interval: 86400
  Twitter_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Process.yaml
    path: ./ruleset/Twitter_Process.yaml
    interval: 86400
  Twitter_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Domain.yaml
    path: ./ruleset/Twitter_Domain.yaml
    interval: 86400
  Twitter_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_IP.yaml
    path: ./ruleset/Twitter_IP.yaml
    interval: 86400
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Twitter_Process,Twitter
  - RULE-SET,Twitter_Domain,Twitter
  - RULE-SET,Twitter_IP,Twitter
```

Grok 单独分流时，把 `RULE-SET,Grok_Process,Twitter` 与 `RULE-SET,Grok_Domain,Twitter` 两行插在 Twitter_Process 之前（或把落点改指 AI 组）。

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

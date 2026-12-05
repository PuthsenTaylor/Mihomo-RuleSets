# Twitter

本集收录 X 相关服务：Twitter_Domain 为全量主本（X / Twitter、t.co、xAI / Grok 等全部在内），Grok 另有一份自主体提取的独立集，另有 X 全球 IP 地址段。

只需要 X 整体分流的，引用 Twitter_Domain 与 Twitter_IP 即可；Grok 需要单独走节点（或改指 AI 组）的，再加引 Grok_Domain 并排在 Twitter_Domain 之前。应用进程另按同一结构分两份文件：Twitter_Process 为全量主本，Grok 另有独立提取集。Grok 不单设 IP 文件：其实测解析落点为 Cloudflare 共享 anycast 地址段，没有 xAI 专属、可按服务拆分的 IP 宣告，IP 层经审计定性为「无此层」，其 IP 流量由全家共用的 Twitter_IP 承载。进程集供开启了「查找应用进程」的客户端按 App 分流，未开启时引用也不生效。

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
  Twitter_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Domain.yaml
    path: ./ruleset/Twitter_Domain.yaml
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
  Grok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Process.yaml
    path: ./ruleset/Grok_Process.yaml
    interval: 86400
  Twitter_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_IP.yaml
    path: ./ruleset/Twitter_IP.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

# Twitter

X 全量主本与 Grok 独立集，命中落 Twitter 组，Grok 可单独分流。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Twitter_Domain.yaml](Twitter_Domain.yaml) | 32 | X 全线服务域名（全量主本） |
| [Grok_Domain.yaml](Grok_Domain.yaml) | 5 | Grok（xAI）独立集域名 |
| [Twitter_Process.yaml](Twitter_Process.yaml) | 3 | X 全量应用进程 |
| [Grok_Process.yaml](Grok_Process.yaml) | 1 | Grok 独立集进程 |
| [Twitter_IP.yaml](Twitter_IP.yaml) | 17 | X 全球 IP 地址段 |

## 无此层

Grok 不设 IP 集：无专属宣告，其 IP 流量由 Twitter_IP 承载。

## 引用示例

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

rules:
  - RULE-SET,Grok_Process,Twitter
  - RULE-SET,Grok_Domain,Twitter
  - RULE-SET,Twitter_Process,Twitter
  - RULE-SET,Twitter_Domain,Twitter
  - RULE-SET,Twitter_IP,Twitter
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- Grok 独立集可自行改指 AI 组。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

# Twitter

X 的全量主本带着一本 Grok 提取集：社交本体走 Twitter 组，xAI 的那份可以单拎出去。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Twitter_Domain.yaml](Twitter_Domain.yaml) | 32 | X 全线服务域名（全量主本） |
| [Grok_Domain.yaml](Grok_Domain.yaml) | 5 | Grok（xAI）独立集域名 |
| [Twitter_Process.yaml](Twitter_Process.yaml) | 3 | X 全量应用进程 |
| [Grok_Process.yaml](Grok_Process.yaml) | 1 | Grok 独立集进程 |
| [Twitter_IP.yaml](Twitter_IP.yaml) | 17 | X 全球 IP 地址段 |

## 无此层

Grok 缺 IP 层：它没有自家宣告段，它的地址流量暂时寄在 Twitter_IP 名下。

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

Twitter 与 Grok 各文件的 no-resolve 细节，根 README「手动接入」口径段有统一说法。

## 注意

- Grok 是按用户点名单独立成集的，想把它送去 AI 组，改它那行规则的落点便是。
- 进程名单只有寥寥几条，它们的生效办法在根 README「进程规则怎么生效」，find-process-mode 记得不要拨到 off。

X 这本合上，去 [仓库总目录](../README.md) 找下一本。

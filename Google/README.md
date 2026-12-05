# Google

本集收录谷歌全线服务，分四份文件：Google_Domain 为全量主本（YouTube、Gmail、Gemini、Google Play、Google Search、Google Maps、Google Drive、Google Photos 等全部在内），YouTube 与 Gemini 另各有一份自主体提取的独立集，另有全家共用的 IP 集。

只需要谷歌整体分流的，引用 Google_Domain 与 Google_IP 即可；YouTube、Gemini 需要单独走节点的，再加引各自的独立集并排在 Google_Domain 之前（先命中先行）。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Google_Domain.yaml](Google_Domain.yaml) | 域名 | v2.5.13 | 869 |
| [YouTube_Domain.yaml](YouTube_Domain.yaml) | 域名 | v1.0.1 | 175 |
| [Gemini_Domain.yaml](Gemini_Domain.yaml) | 域名 | v1.0.1 | 51 |
| [Google_IP.yaml](Google_IP.yaml) | IP | v2.5.4 | 6,810 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Google_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Domain.yaml
    path: ./ruleset/Google_Domain.yaml
    interval: 86400
  Google_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_IP.yaml
    path: ./ruleset/Google_IP.yaml
    interval: 86400
  YouTube_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Domain.yaml
    path: ./ruleset/YouTube_Domain.yaml
    interval: 86400
  Gemini_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Domain.yaml
    path: ./ruleset/Gemini_Domain.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

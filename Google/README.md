# Google

本集收录谷歌全线服务，分九份文件：Google_Domain 为全量主本（YouTube、Gmail、Gemini、Google Play、Google Search、Google Maps、Google Drive、Google Photos 等全部在内），YouTube、Gemini 与 YouTube Music 另各有一份自主体提取的独立集，另有全家共用的 IP 集；应用进程另按同一结构分四份文件：Google_Process 为全量主本，YouTube、Gemini 与 YouTube Music 另各有独立提取集。

子服务不单设 IP 集：YouTube、Gemini、YouTube Music 的 IP 流量全部由全家共用的 Google_IP 承载——三者的投递面前缀均由 Google 全家 ASN（AS15169，含多服务共用的 Google Global Cache）宣告，物理上不可按服务拆分，三者 IP 层经审计定性为「无此层」，不建文件。

只需要谷歌整体分流的，引用 Google_Domain 与 Google_IP 即可；YouTube、Gemini、YouTube Music 需要单独走节点的，再加引各自的独立集并排在 Google_Domain 之前（先命中先行；YouTube Music 的集再排在 YouTube 的集之前）。进程集供开启了「查找应用进程」的客户端按 App 分流，未开启时引用也不生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Google_Domain.yaml](Google_Domain.yaml) | 域名 | v2.5.15 | 863 |
| [YouTube_Domain.yaml](YouTube_Domain.yaml) | 域名 | v1.0.1 | 175 |
| [Gemini_Domain.yaml](Gemini_Domain.yaml) | 域名 | v1.0.1 | 51 |
| [YTMusic_Domain.yaml](YTMusic_Domain.yaml) | 域名 | v1.0.0 | 1 |
| [Google_IP.yaml](Google_IP.yaml) | IP | v2.5.4 | 6,810 |
| [Google_Process.yaml](Google_Process.yaml) | 应用进程 | v1.0.0 | 36 |
| [YouTube_Process.yaml](YouTube_Process.yaml) | 应用进程 | v1.0.0 | 6 |
| [Gemini_Process.yaml](Gemini_Process.yaml) | 应用进程 | v1.0.0 | 2 |
| [YTMusic_Process.yaml](YTMusic_Process.yaml) | 应用进程 | v1.0.0 | 1 |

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
  YTMusic_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Domain.yaml
    path: ./ruleset/YTMusic_Domain.yaml
    interval: 86400
  Google_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_IP.yaml
    path: ./ruleset/Google_IP.yaml
    interval: 86400
  Google_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Process.yaml
    path: ./ruleset/Google_Process.yaml
    interval: 86400
  YouTube_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Process.yaml
    path: ./ruleset/YouTube_Process.yaml
    interval: 86400
  Gemini_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Process.yaml
    path: ./ruleset/Gemini_Process.yaml
    interval: 86400
  YTMusic_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Process.yaml
    path: ./ruleset/YTMusic_Process.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

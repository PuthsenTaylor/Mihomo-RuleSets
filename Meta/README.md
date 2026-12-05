# Meta

本集收录 Meta 全线服务：Meta_Domain 为全量主本（Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI 等全部在内），Instagram、WhatsApp、Muse（Meta AI）另各有一份自主体提取的独立集，另有全家共用的 IP 集。子服务共用 Meta 的 IP 宣告，IP 集同样只在全家一层设立，提取集不另设 IP 文件。

只需要 Meta 整体分流的，引用 Meta_Domain 与 Meta_IP 即可；Instagram、WhatsApp、Muse 需要单独走节点的，再加引各自的独立集并排在 Meta_Domain 之前（先命中先行）；Muse 集也可自行改指 AI 策略组。本集现无应用进程文件，分流靠域名与 IP 两类文件承担。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Meta_Domain.yaml](Meta_Domain.yaml) | 域名 | v2.5.7 | 557 |
| [Instagram_Domain.yaml](Instagram_Domain.yaml) | 域名 | v1.0.0 | 74 |
| [WhatsApp_Domain.yaml](WhatsApp_Domain.yaml) | 域名 | v1.0.0 | 9 |
| [Muse_Domain.yaml](Muse_Domain.yaml) | 域名 | v1.0.0 | 8 |
| [Meta_IP.yaml](Meta_IP.yaml) | IP | v2.5.7 | 123 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Meta_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Domain.yaml
    path: ./ruleset/Meta_Domain.yaml
    interval: 86400
  Instagram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Instagram_Domain.yaml
    path: ./ruleset/Instagram_Domain.yaml
    interval: 86400
  WhatsApp_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/WhatsApp_Domain.yaml
    path: ./ruleset/WhatsApp_Domain.yaml
    interval: 86400
  Muse_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Muse_Domain.yaml
    path: ./ruleset/Muse_Domain.yaml
    interval: 86400
  Meta_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_IP.yaml
    path: ./ruleset/Meta_IP.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

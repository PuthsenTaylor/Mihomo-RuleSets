# Meta

本集收录 Meta 全线服务：Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI 等服务域名，以及 Meta 全球 IP 地址段。

命中本集的流量落 Meta 策略组。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Meta_Domain.yaml](Meta_Domain.yaml) | 域名 | v2.5.7 | 557 |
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

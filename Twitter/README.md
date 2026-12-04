# Twitter

本集收录 X 相关服务：X / Twitter、t.co、xAI / Grok 等服务域名，以及 X 全球 IP 地址段。

命中本集的流量落 Twitter 策略组。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Twitter_Domain.yaml](Twitter_Domain.yaml) | 域名 | v2.5.2 | 27 |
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

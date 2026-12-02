# Twitter

X / Twitter、t.co、xAI / Grok 等服务域名。
X / Twitter 全球 IP 地址段。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Twitter_Domain.yaml](Twitter_Domain.yaml) | 域名 | v2.5.0 | 27 |
| [Twitter_IP.yaml](Twitter_IP.yaml) | IP | v2.5.1 | 16 |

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

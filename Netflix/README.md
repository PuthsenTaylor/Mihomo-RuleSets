# Netflix

本集收录奈飞服务：Netflix、Fast.com 等服务域名，奈飞全线应用进程，以及奈飞全球 IP 地址段。

命中本集的流量落 Netflix 策略组。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Netflix_Domain.yaml](Netflix_Domain.yaml) | 域名 | v2.5.2 | 23 |
| [Netflix_Process.yaml](Netflix_Process.yaml) | 应用进程 | v1.0.0 | 3 |
| [Netflix_IP.yaml](Netflix_IP.yaml) | IP | v2.5.6 | 1,121 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Netflix_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Domain.yaml
    path: ./ruleset/Netflix_Domain.yaml
    interval: 86400
  Netflix_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Process.yaml
    path: ./ruleset/Netflix_Process.yaml
    interval: 86400
  Netflix_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_IP.yaml
    path: ./ruleset/Netflix_IP.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

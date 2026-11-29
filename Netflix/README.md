# Netflix

Netflix、Fast.com 等奈飞服务域名。
奈飞全球 IP 地址段。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Netflix_Domain.yaml](Netflix_Domain.yaml) | 域名 | v2.5.1 | 24 |
| [Netflix_IP.yaml](Netflix_IP.yaml) | IP | v2.5.2 | 1079 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Netflix_Domain:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Domain.yaml
    interval: 86400
  Netflix_IP:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_IP.yaml
    interval: 86400
```

引用时：域名集不带 no-resolve，靠域名本身比对；IP 集带 no-resolve，避免内核为比对地址段提前做 DNS 解析，目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

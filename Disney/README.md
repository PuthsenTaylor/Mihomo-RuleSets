# Disney

本集收录迪士尼家族服务：Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理、Hotstar 等。

本集只有域名文件。命中本集的流量落 Disney 策略组。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Disney_Domain.yaml](Disney_Domain.yaml) | 域名 | v2.5.4 | 223 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Disney_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Domain.yaml
    path: ./ruleset/Disney_Domain.yaml
    interval: 86400
```

引用时：域名集的规则行不带 no-resolve，靠域名本身比对。

返回 [仓库总目录](../README.md)。

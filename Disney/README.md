# Disney

Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理、Hotstar 等迪士尼家族服务。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Disney_Domain.yaml](Disney_Domain.yaml) | 域名 | v2.5.2 | 220 |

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

返回 [仓库总目录](../README.md)。

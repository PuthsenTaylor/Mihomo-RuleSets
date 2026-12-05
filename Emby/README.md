# Emby

本集收录 Emby 及第三方客户端服务：Emby、Infuse、VidHub、Forward、Fileball、AfuseKt、FinFlow 等服务域名与进程名。

本集只有域名文件。命中本集的流量落 Emby 策略组。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Emby_Domain.yaml](Emby_Domain.yaml) | 域名 | v2.5.4 | 18 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Emby_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Domain.yaml
    path: ./ruleset/Emby_Domain.yaml
    interval: 86400
```

引用时：域名集的规则行不带 no-resolve，靠域名本身比对。

返回 [仓库总目录](../README.md)。

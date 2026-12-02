# Emby

Emby、Infuse、VidHub、Forward、Fileball、AfuseKt、FinFlow 等服务与进程名。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Emby_Domain.yaml](Emby_Domain.yaml) | 域名 | v2.5.2 | 17 |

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

返回 [仓库总目录](../README.md)。

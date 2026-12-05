# Emby

本集收录 Emby 媒体服务，分两份文件：Emby_Domain 收 Emby 官方与 Infuse、VidHub、Forward、Fileball、AfuseKt 等第三方客户端厂商的服务域名，Emby_Process 收 Emby 官方应用与服务器进程及 VidHub、FinFlow、AfuseKt 等第三方 Emby 客户端的应用进程。

本集不单设 IP 集：Emby 的服务形态是客户端连接使用者自选（多为自建）的服务器，服务器地址因人而异、没有官方地址段可收，IP 层经审计定性为「无此层」，不建文件。客户端连接自建服务器的流量没有固定域名可认，主要靠进程集按 App 分流兜底，这也是本集进程层的权重高于域名层的原因。

命中本集的流量落 Emby 策略组。

引用两份即可整集分流：域名集按址比对，进程集供开启了「查找应用进程」的客户端按 App 分流，未开启时引用也不生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Emby_Domain.yaml](Emby_Domain.yaml) | 域名 | v2.5.5 | 12 |
| [Emby_Process.yaml](Emby_Process.yaml) | 应用进程 | v1.0.1 | 7 |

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
  Emby_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Process.yaml
    path: ./ruleset/Emby_Process.yaml
    interval: 86400
```

引用时：域名集的规则行不带 no-resolve，靠域名本身比对。

返回 [仓库总目录](../README.md)。

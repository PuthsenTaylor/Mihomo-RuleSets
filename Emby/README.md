# Emby

本集收录 Emby 媒体服务，分两份文件：Emby_Domain 收 Emby 官方与 Infuse、VidHub、Forward、Fileball、AfuseKt 等第三方客户端厂商的服务域名，Emby_Process 收 Emby 官方应用与服务器进程及 VidHub、FinFlow、AfuseKt 等第三方 Emby 客户端的应用进程。

本集不设 IP 集：服务器由使用者自选（多为自建）、无官方地址段（「无此层」）。自建服务器无固定域名，流量主要靠进程集分流。

命中本集的流量落 Emby 策略组。

引用两份即可整集分流：域名集按地址比对，进程集按应用进程比对。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Emby_Domain.yaml](Emby_Domain.yaml) | 域名 | v2.5.6 | 12 |
| [Emby_Process.yaml](Emby_Process.yaml) | 应用进程 | v1.0.2 | 7 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Emby_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Process.yaml
    path: ./ruleset/Emby_Process.yaml
    interval: 86400
  Emby_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Domain.yaml
    path: ./ruleset/Emby_Domain.yaml
    interval: 86400
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Emby_Process,Emby
  - RULE-SET,Emby_Domain,Emby
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

# Telegram

本集收录 Telegram 相关服务：Telegram、Telegra.ph、Fragment、TON 等服务域名，Telegram 官方与第三方客户端应用进程，以及 Telegram 全球 IP 地址段。

命中本集的流量落 Telegram 策略组。

引用 Telegram_Domain、Telegram_Process 与 Telegram_IP 三份即可整集分流。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Telegram_Domain.yaml](Telegram_Domain.yaml) | 域名 | v2.5.2 | 28 |
| [Telegram_Process.yaml](Telegram_Process.yaml) | 应用进程 | v1.0.0 | 12 |
| [Telegram_IP.yaml](Telegram_IP.yaml) | IP | v2.5.7 | 15 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Telegram_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Process.yaml
    path: ./ruleset/Telegram_Process.yaml
    interval: 86400
  Telegram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Domain.yaml
    path: ./ruleset/Telegram_Domain.yaml
    interval: 86400
  Telegram_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_IP.yaml
    path: ./ruleset/Telegram_IP.yaml
    interval: 86400
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Telegram_Process,Telegram
  - RULE-SET,Telegram_Domain,Telegram
  - RULE-SET,Telegram_IP,Telegram
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

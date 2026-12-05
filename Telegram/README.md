# Telegram

本集收录 Telegram 相关服务：Telegram、Telegra.ph、Fragment、TON 等服务域名，Telegram 官方与第三方客户端应用进程，以及 Telegram 全球 IP 地址段。

命中本集的流量落 Telegram 策略组。

引用 Telegram_Domain、Telegram_Process 与 Telegram_IP 三份即可整集分流。应用进程集供开启了「查找应用进程」的客户端按 App 分流，未开启时不生效，域名与 IP 条目照常生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Telegram_Domain.yaml](Telegram_Domain.yaml) | 域名 | v2.5.2 | 28 |
| [Telegram_Process.yaml](Telegram_Process.yaml) | 应用进程 | v1.0.0 | 12 |
| [Telegram_IP.yaml](Telegram_IP.yaml) | IP | v2.5.7 | 15 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Telegram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Domain.yaml
    path: ./ruleset/Telegram_Domain.yaml
    interval: 86400
  Telegram_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Process.yaml
    path: ./ruleset/Telegram_Process.yaml
    interval: 86400
  Telegram_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_IP.yaml
    path: ./ruleset/Telegram_IP.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

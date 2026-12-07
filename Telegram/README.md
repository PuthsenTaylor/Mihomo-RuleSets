# Telegram

Telegram 的本体、桌面端与一众第三方客户端同住一本，流量齐落 Telegram 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Telegram_Domain.yaml](Telegram_Domain.yaml) | 28 | Telegram 相关服务域名 |
| [Telegram_Process.yaml](Telegram_Process.yaml) | 12 | Telegram 官方与第三方客户端进程 |
| [Telegram_IP.yaml](Telegram_IP.yaml) | 15 | Telegram 全球 IP 地址段 |

## 引用示例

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

rules:
  - RULE-SET,Telegram_Process,Telegram
  - RULE-SET,Telegram_Domain,Telegram
  - RULE-SET,Telegram_IP,Telegram
```

Telegram 三份文件的 no-resolve 安排，根 README「手动接入」的口径段统一说了。

## 注意

- 进程名单的 12 条里大半是第三方客户端的包名与进程名——用非官方客户端的人，流量一样能被这本接住。
- 想让进程名单上岗，先满足根 README「进程规则怎么生效」的前置，并确认 find-process-mode 不在 off。

Telegram 这本结束，[仓库总目录](../README.md) 继续。

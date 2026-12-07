# Telegram

Telegram 服务集，命中落 Telegram 组。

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

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

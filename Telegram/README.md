# Telegram

这一集像一间不打烊的电报房。三份文件，55 条。域名 28 条，收 Telegram、Telegra.ph、Fragment、TON 等服务，名头各异，电文却都往一处送。进程 12 条最有意思：官方客户端与第三方客户端的安卓包名、桌面端进程名并排收着，其中大半是第三方客户端。这间电报房不只认自家的电报员，谁来发电报，都替他送到。IP 15 条，是全球地址段，如一张摊开的地图，标着这间电报房在各地的落点。三份文件，55 条，都落到 Telegram 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Telegram_Domain.yaml](Telegram_Domain.yaml) | 28 | Telegram 相关服务域名 |
| [Telegram_Process.yaml](Telegram_Process.yaml) | 12 | Telegram 官方与第三方客户端进程 |
| [Telegram_IP.yaml](Telegram_IP.yaml) | 15 | Telegram 全球 IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

```yaml
rule-providers:
  Telegram_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Process.yaml
    path: ./ruleset/Telegram_Process.yaml
    interval: 86400
    size-limit: 2000
  Telegram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_Domain.yaml
    path: ./ruleset/Telegram_Domain.yaml
    interval: 86400
    size-limit: 2000
  Telegram_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Telegram/Telegram_IP.yaml
    path: ./ruleset/Telegram_IP.yaml
    interval: 86400
    size-limit: 2000

rules:
  - RULE-SET,Telegram_Process,Telegram
  - RULE-SET,Telegram_Domain,Telegram
  - RULE-SET,Telegram_IP,Telegram
```

这三份文件的 no-resolve 安排，根 README「手动接入」的口径段里统一说了，如律例在册，照那段办。

## 注意

- 进程名单的 12 条里大半是第三方客户端的包名与进程名。用非官方客户端的人，流量一样被这一集接住。
- 想让进程名单生效，先满足根 README「进程规则怎么生效」的前置，并确认 find-process-mode 不在 off 那一档。

电报房这一本合上，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 继续。下一本是 [Meta](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Meta)：九份文件，790 条，是一家的全账，Instagram、WhatsApp 与 Muse（Meta AI）三家还从主本里各提了一份独立集。

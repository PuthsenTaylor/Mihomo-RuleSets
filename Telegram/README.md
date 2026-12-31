# Telegram

这一集像一间不打烊的电报房。三份文件，52 条。

域名 25 条，收 Telegram、Telegra.ph、Fragment、TON 等服务，含 iMe、Swiftgram、Nicegram 第三方客户端官方 API 与站点域名，含 Contest、Quiz Directory、Comments、Graph、TON Center 等官方生态域名。

进程 12 条最有意思：官方客户端与第三方客户端的安卓包名、桌面端进程名并排收着，其中大半是第三方客户端。这间电报房不只认自家的电报员，谁来发电报，都替他送到。

IP 15 条，是自有 ASN 地址段，如一张摊开的地图，标着这间电报房在各地的落点。三份文件，52 条，都落到 Telegram 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Telegram_Domain.yaml](Telegram_Domain.yaml) | 25 | Telegram 相关服务域名 |
| [Telegram_Process.yaml](Telegram_Process.yaml) | 12 | Telegram 官方与第三方客户端进程 |
| [Telegram_IP.yaml](Telegram_IP.yaml) | 15 | Telegram 自有 ASN IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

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
  - IP-ASN,62041,Telegram,no-resolve
  - IP-ASN,59930,Telegram,no-resolve
  - IP-ASN,44907,Telegram,no-resolve
  - IP-ASN,62014,Telegram,no-resolve
  - IP-ASN,211157,Telegram,no-resolve
```

</details>

这三份文件的 no-resolve 安排，根 README「手动接入」的口径段里统一说了，如律例在册，照那段办。

## 注意

- 进程名单的 12 条里大半是第三方客户端的包名与进程名，为明示保留，整应用流量进 Telegram 组。
- 用非官方客户端的人，流量一样被这一集接住。
- 桌面端收官方三名：Telegram.exe（Windows）、Telegram（macOS 原生版与 Desktop 版同名）、telegram-desktop（Linux）。
- Unigram 的进程名未经实证坐实，暂不收，其流量靠域名与 IP 层接住。
- IP 名单逐条登记：
  - 194.221.250.50/32 为 FakeTLS 回退端点、Global Network Management 登记；
  - 109.239.140.0/24 为 TELEGRAM-NETWORK 登记、AS31500 宣告；
  - 5.28.208.0/21 为 TELEGRAM-MESSENGER-INFRA-NET 登记、AS1273 宣告；
  - 95.161.64.0/20 现由 AS62041 宣告。
- 不设 AS1273、AS31500 直达行。
- 想让进程名单生效，先满足根 README「进程规则怎么生效」的前置，并确认 find-process-mode 不在 off 那一档。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

电报房这一本合上，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 继续。

下一本是 [Meta](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Meta)：九份文件，797 条，是一家的全账，Instagram、WhatsApp 与 Muse 和 Meta AI 三家还从主本里各提了一份独立集。

# Spotify

在三层齐全的集里，这一集最小，却一层不缺：域名 31 条、进程 8 条、IP 1 条，一共 40 条。

域名收 Spotify、Spotify for Creators（原 Anchor）、Confidence、WhoSampled、Megaphone 等服务与收购生态。

进程含安卓包名与桌面端进程名，本体、Kids、电视端、Spotify for Artists、WhoSampled 各有其位，其中还留着改名前的老包名 fm.anchor.android，像户口本上没有划掉的旧名。

IP 只有一条 /32 登记单点地址，dealer.spotify.com 现行解析得证，托管于 Google Cloud，非自有宣告。AS8403 无宣告，无 ASN 直达行。三份文件，40 条，都落到 Spotify 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Spotify_Domain.yaml](Spotify_Domain.yaml) | 31 | Spotify 相关服务域名 |
| [Spotify_Process.yaml](Spotify_Process.yaml) | 8 | Spotify 应用进程 |
| [Spotify_IP.yaml](Spotify_IP.yaml) | 1 | Spotify 登记单点（现行解析得证） |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  Spotify_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_Process.yaml
    path: ./ruleset/Spotify_Process.yaml
    interval: 86400
    size-limit: 1000
  Spotify_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_Domain.yaml
    path: ./ruleset/Spotify_Domain.yaml
    interval: 86400
    size-limit: 3000
  Spotify_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_IP.yaml
    path: ./ruleset/Spotify_IP.yaml
    interval: 86400
    size-limit: 1000

rules:
  - RULE-SET,Spotify_Process,Spotify
  - RULE-SET,Spotify_Domain,Spotify
  - RULE-SET,Spotify_IP,Spotify
```

</details>

本集没有另设的 IP-ASN / GEOSITE / GEOIP 直达行。

它的 IP 文件只有一条 /32，no-resolve 怎么写，仍以根 README「手动接入」的口径为准，如律例在册，照那段办。

## 注意

- 一条 /32 为登记单点，托管于 Google Cloud，非自有宣告。
- 2026-12-16 多源复核：35.186.224.39 为 dealer.spotify.com 现行解析，保留；35.186.224.47 与 104.154.127.126、104.154.127.247 无现行 Spotify 域名解析指向、反向解析为 bc.googleusercontent.com、443 无 Spotify 证书，属 GCP 租户空间，已删除并登记防回潮。
- 含 Spotify for Creators（原 Anchor）与 2025 年收购的 WhoSampled。
- 进程名单里留着 fm.anchor.android，那是 Spotify for Creators 改名前的旧身份。
- 进程集的生效办法在根 README「进程规则怎么生效」，find-process-mode 不能停在 off 那一档。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

三层齐全里最小的一本翻完了，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 再挑下一本。

下一本是 [Telegram](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Telegram)：域名 25 条，Telegram、Telegra.ph、Fragment、TON 都在里面；进程 12 条里，大半的名额给了第三方客户端。

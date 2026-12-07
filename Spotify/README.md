# Spotify

三层齐全的集里，它最小：域名 33 条、进程 6 条、IP 4 条，一共 43 条。域名收 Spotify 与 Spotify for Creators（原 Anchor）等服务；进程是安卓包名，本体、Kids、电视端、Spotify for Artists、Spotify for Creators 都在里面，还留着改名前的老包名 fm.anchor.android；IP 只有四个 /32 单点地址，全托管在 Google Cloud 上，所以在规则顺序里它排在 Google 集前面先命中。三份文件，43 条，都落到 Spotify 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Spotify_Domain.yaml](Spotify_Domain.yaml) | 33 | Spotify 相关服务域名 |
| [Spotify_Process.yaml](Spotify_Process.yaml) | 6 | Spotify 全线应用进程 |
| [Spotify_IP.yaml](Spotify_IP.yaml) | 4 | Spotify 全球 IP 地址段 |

## 引用示例

```yaml
rule-providers:
  Spotify_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_Process.yaml
    path: ./ruleset/Spotify_Process.yaml
    interval: 86400
  Spotify_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_Domain.yaml
    path: ./ruleset/Spotify_Domain.yaml
    interval: 86400
  Spotify_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Spotify/Spotify_IP.yaml
    path: ./ruleset/Spotify_IP.yaml
    interval: 86400

rules:
  - RULE-SET,Spotify_Process,Spotify
  - RULE-SET,Spotify_Domain,Spotify
  - RULE-SET,Spotify_IP,Spotify
```

Spotify 的 IP 文件只有四个 /32，它的 no-resolve 写法仍以根 README「手动接入」口径为准。

## 注意

- 四个 /32 全是托管在 Google Cloud 上的单点地址，所以这本在规则顺序里排在 Google 集前面先命中，免得被大段吞掉。
- 进程名单里留着 fm.anchor.android 这个老包名，那是 Spotify for Creators 改名前的身份；进程集点火方法见根 README「进程规则怎么生效」，find-process-mode 别用 off。

三层齐全里最小的一本看完，[仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 里还有大部头。下一本是 [Telegram](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Telegram) — 域名 28 条里除了 Telegram 本体，还装着 Telegra.ph、Fragment 与 TON。

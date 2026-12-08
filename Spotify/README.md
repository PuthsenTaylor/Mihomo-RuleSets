# Spotify

在三层齐全的集里，这一集最小，却一层不缺：域名 33 条、进程 6 条、IP 4 条，一共 43 条。域名收 Spotify 与 Spotify for Creators（原 Anchor）等服务，名字的沿革都写在头注里。进程是安卓包名，本体、Kids、电视端、Spotify for Artists、Spotify for Creators 各有其位，其中还留着一个改名前的老包名 fm.anchor.android，像户口本上没有划掉的旧名。最耐人寻味的是 IP：只有四个 /32 单点地址，全托管在 Google Cloud 上，是借住在别人屋檐下的四个门牌。正因如此，它在规则顺序里排在 Google 集前面，先行命中，免得被那片大水吞没。三份文件，43 条，都落到 Spotify 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Spotify_Domain.yaml](Spotify_Domain.yaml) | 33 | Spotify 相关服务域名 |
| [Spotify_Process.yaml](Spotify_Process.yaml) | 6 | Spotify 全线应用进程 |
| [Spotify_IP.yaml](Spotify_IP.yaml) | 4 | Spotify 全球 IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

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

它的 IP 文件只有四个 /32，no-resolve 怎么写，仍以根 README「手动接入」的口径为准，如律例在册，照那段办。

## 注意

- 四个 /32 全是托管在 Google Cloud 上的单点地址，所以这一集在规则顺序里排在 Google 集前面先行命中，免得被大段吞掉。
- 进程名单里留着 fm.anchor.android，那是 Spotify for Creators 改名前的旧身份。进程集的生效办法在根 README「进程规则怎么生效」，find-process-mode 不能停在 off 那一档。

三层齐全里最小的一本翻完了，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 再挑下一本。下一本是 [Telegram](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Telegram)：域名 28 条，Telegram、Telegra.ph、Fragment、TON 都在里面；进程 12 条里，大半的名额给了第三方客户端。

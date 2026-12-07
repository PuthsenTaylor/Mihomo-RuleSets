# Spotify

全仓最小的一本：三层加起来 42 条，域名管本体、进程管客户端、IP 只钉了四个单点地址。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Spotify_Domain.yaml](Spotify_Domain.yaml) | 32 | Spotify 相关服务域名 |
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

最小的一本看完，[仓库总目录](../README.md) 里还有大部头。

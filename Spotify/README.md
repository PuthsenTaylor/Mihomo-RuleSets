# Spotify

Spotify 服务集，命中落 Spotify 组。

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

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- Spotify for Creators 的进程条目沿用其原应用包名 fm.anchor.android。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

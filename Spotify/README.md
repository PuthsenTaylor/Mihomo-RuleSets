# Spotify

本集收录 Spotify 相关服务：Spotify、Spotify for Creators（原 Anchor）等服务域名，Spotify 全线应用进程，以及 Spotify 全球 IP 地址段。Spotify for Creators 的应用包名仍为 fm.anchor.android（沿用原 Anchor 包名），故进程条目沿用该包名。

命中本集的流量落 Spotify 策略组。

引用 Spotify_Domain、Spotify_Process 与 Spotify_IP 三份即可整集分流。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Spotify_Domain.yaml](Spotify_Domain.yaml) | 域名 | v2.5.4 | 32 |
| [Spotify_Process.yaml](Spotify_Process.yaml) | 应用进程 | v1.0.1 | 6 |
| [Spotify_IP.yaml](Spotify_IP.yaml) | IP | v2.5.1 | 4 |

## 接入（Mihomo rule-provider）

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
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Spotify_Process,Spotify
  - RULE-SET,Spotify_Domain,Spotify
  - RULE-SET,Spotify_IP,Spotify
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

# Spotify

本集收录 Spotify 相关服务：Spotify、Anchor 等服务域名，以及 Spotify 全球 IP 地址段；域名文件内含少量 Spotify 客户端应用进程条目，与域名条目同文件存放。

命中本集的流量落 Spotify 策略组。

引用 Spotify_Domain 与 Spotify_IP 两份即可整集分流。其中的应用进程条目供开启了「查找应用进程」的客户端按 App 分流，未开启时不生效，域名条目照常生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Spotify_Domain.yaml](Spotify_Domain.yaml) | 域名 | v2.5.2 | 36 |
| [Spotify_IP.yaml](Spotify_IP.yaml) | IP | v2.5.1 | 4 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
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

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

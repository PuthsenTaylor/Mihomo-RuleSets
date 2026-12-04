# Spotify

本集收录 Spotify 相关服务：Spotify、Anchor 等服务域名，以及 Spotify 全球 IP 地址段。

命中本集的流量落 Spotify 策略组。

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

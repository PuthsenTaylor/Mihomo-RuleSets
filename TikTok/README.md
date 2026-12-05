# TikTok

本集收录字节跳动海外服务：TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico 等，以及字节全球共用基础设施。

本集只有域名文件：IP 侧覆盖由配套配置中的 ASN 直达行与 GEOIP 兜底承担（原因见根目录 README「架构与口径」）；文件内另含少量应用进程条目（如 TikTok Lite 的包名），与域名条目同文件存放。命中本集的流量落 TikTok 策略组。

引用 TikTok_Domain 一份即可。其中的应用进程条目供开启了「查找应用进程」的客户端按 App 分流，未开启时不生效，域名条目照常生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 域名 | v2.5.4 | 267 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  TikTok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Domain.yaml
    path: ./ruleset/TikTok_Domain.yaml
    interval: 86400
```

引用时：域名集的规则行不带 no-resolve，靠域名本身比对。

返回 [仓库总目录](../README.md)。

# LAN

局域网本地域名、路由器管理域名、本地服务发现域名、反向解析域名等。
私有、保留、环回、链路本地、组播、共享地址空间与文档示例等 IP 地址段。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [LAN_Domain.yaml](LAN_Domain.yaml) | 域名 | v2.5.2 | 151 |
| [LAN_IP.yaml](LAN_IP.yaml) | IP | v2.5.0 | 28 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  LAN_Domain:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_Domain.yaml
    interval: 86400
  LAN_IP:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_IP.yaml
    interval: 86400
```

引用时：域名集不带 no-resolve，靠域名本身比对；IP 集带 no-resolve，避免内核为比对地址段提前做 DNS 解析，目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

# LAN

本集收录局域网与本地网络条目：本地域名、路由器管理域名、本地服务发现与反向解析域名，以及私有、保留、环回、链路本地等本地 IP 地址段。

命中本集的流量走直连，不经代理。

本集按目的地定义——流量去往本地地址段或本地域名即命中，与它由哪个 App 发出无关，因此应用进程层经审计定性为「无此层」，不建进程文件：任何 App 访问私有地址段或本地域名，靠域名与 IP 两份文件即全覆盖。

引用 LAN_Domain 与 LAN_IP 两份即可：前者管本地域名、路由器管理域名与反查域名，后者管私有、保留等本地地址段，两份互补。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [LAN_Domain.yaml](LAN_Domain.yaml) | 域名 | v2.5.5 | 144 |
| [LAN_IP.yaml](LAN_IP.yaml) | IP | v2.5.1 | 29 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  LAN_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_Domain.yaml
    path: ./ruleset/LAN_Domain.yaml
    interval: 86400
  LAN_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_IP.yaml
    path: ./ruleset/LAN_IP.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

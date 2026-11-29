# Meta

Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI 等服务域名。
Meta 全球 IP 地址段。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Meta_Domain.yaml](Meta_Domain.yaml) | 域名 | v2.5.2 | 560 |
| [Meta_IP.yaml](Meta_IP.yaml) | IP | v2.5.5 | 139 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Meta_Domain:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Domain.yaml
    interval: 86400
  Meta_IP:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_IP.yaml
    interval: 86400
```

引用时：域名集不带 no-resolve，靠域名本身比对；IP 集带 no-resolve，避免内核为比对地址段提前做 DNS 解析，目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

# Apple

iCloud、App Store、Apple Music、Apple TV、Beats 等苹果全线服务。
苹果全球 IP 地址段。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Apple_Domain.yaml](Apple_Domain.yaml) | 域名 | v2.5.5 | 1441 |
| [Apple_IP.yaml](Apple_IP.yaml) | IP | v2.5.1 | 11 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Apple_Domain:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Domain.yaml
    interval: 86400
  Apple_IP:
    type: http
    behavior: classical
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_IP.yaml
    interval: 86400
```

引用时：域名集不带 no-resolve，靠域名本身比对；IP 集带 no-resolve，避免内核为比对地址段提前做 DNS 解析，目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

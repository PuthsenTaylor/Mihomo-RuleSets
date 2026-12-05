# Apple

本集收录苹果全线服务，分三份文件：Apple_Domain 收 iCloud、App Store、Apple Music、Apple TV、Beats 等服务域名，Apple_Process 收苹果全线应用进程（安卓端苹果 App 的包名、macOS 应用与服务进程、iCloud for Windows 进程），Apple_IP 收苹果全球 IP 地址段。

命中本集的流量落 Apple 策略组。苹果子服务多为 apple.com、icloud.com 的子域，按既定结论不另切提取集，全部收在主本之内。

引用三份即可整集分流：域名与 IP 两份按址比对，进程集供开启了「查找应用进程」的客户端按 App 分流，未开启时引用也不生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Apple_Domain.yaml](Apple_Domain.yaml) | 域名 | v2.5.12 | 884 |
| [Apple_Process.yaml](Apple_Process.yaml) | 应用进程 | v1.0.0 | 19 |
| [Apple_IP.yaml](Apple_IP.yaml) | IP | v2.5.1 | 11 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Apple_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Domain.yaml
    path: ./ruleset/Apple_Domain.yaml
    interval: 86400
  Apple_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Process.yaml
    path: ./ruleset/Apple_Process.yaml
    interval: 86400
  Apple_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_IP.yaml
    path: ./ruleset/Apple_IP.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

# Netflix

本集收录奈飞服务，分三份文件：Netflix_Domain 收 Netflix、Fast.com 等服务域名，Netflix_Process 收奈飞应用进程（安卓与安卓电视客户端、Fast.com 测速 App 的包名），Netflix_IP 收奈飞全球 IP 地址段。

命中本集的流量落 Netflix 策略组。

引用三份即可整集分流：域名与 IP 两份按地址比对，进程集按应用进程比对。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Netflix_Domain.yaml](Netflix_Domain.yaml) | 域名 | v2.5.2 | 23 |
| [Netflix_Process.yaml](Netflix_Process.yaml) | 应用进程 | v1.0.0 | 3 |
| [Netflix_IP.yaml](Netflix_IP.yaml) | IP | v2.5.6 | 1,121 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Netflix_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Process.yaml
    path: ./ruleset/Netflix_Process.yaml
    interval: 86400
  Netflix_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Domain.yaml
    path: ./ruleset/Netflix_Domain.yaml
    interval: 86400
  Netflix_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_IP.yaml
    path: ./ruleset/Netflix_IP.yaml
    interval: 86400
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Netflix_Process,Netflix
  - RULE-SET,Netflix_Domain,Netflix
  - RULE-SET,Netflix_IP,Netflix
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

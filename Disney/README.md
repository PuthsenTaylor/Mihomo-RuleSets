# Disney

本集收录迪士尼家族服务，分两份文件：Disney_Domain 收 Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理、Hotstar 等服务域名，Disney_Process 收迪士尼家族应用进程（Disney+、Hulu 手机与电视端、ESPN、ABC News 的安卓包名）。

本集不单设 IP 集：迪士尼流媒体投递走 Akamai 等多家共享 CDN（域名集内的 akamaized.net、akamaihd.net 投递主机即是），没有可归属迪士尼一家的专属宣告地址段，上游各家亦无迪士尼 IP 清单，IP 层经审计定性为「无此层」，不建文件。

命中本集的流量落 Disney 策略组。

引用两份即可整集分流：域名集按地址比对，进程集按应用进程比对。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Disney_Domain.yaml](Disney_Domain.yaml) | 域名 | v2.5.5 | 220 |
| [Disney_Process.yaml](Disney_Process.yaml) | 应用进程 | v1.0.0 | 5 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Disney_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Process.yaml
    path: ./ruleset/Disney_Process.yaml
    interval: 86400
  Disney_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Domain.yaml
    path: ./ruleset/Disney_Domain.yaml
    interval: 86400
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Disney_Process,Disney
  - RULE-SET,Disney_Domain,Disney
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

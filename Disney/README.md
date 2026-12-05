# Disney

本集收录迪士尼家族服务，分两份文件：Disney_Domain 收 Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理、Hotstar 等服务域名，Disney_Process 收迪士尼家族应用进程（Disney+、Hulu 手机与电视端、ESPN、ABC News 的安卓包名）。

本集不单设 IP 集：迪士尼流媒体投递走 Akamai 等多家共享 CDN（域名集内的 akamaized.net、akamaihd.net 投递主机即是），没有可归属迪士尼一家的专属宣告地址段，上游各家亦无迪士尼 IP 清单，IP 层经审计定性为「无此层」，不建文件。

命中本集的流量落 Disney 策略组。

引用两份即可整集分流：域名集按址比对，进程集供开启了「查找应用进程」的客户端按 App 分流，未开启时引用也不生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Disney_Domain.yaml](Disney_Domain.yaml) | 域名 | v2.5.5 | 220 |
| [Disney_Process.yaml](Disney_Process.yaml) | 应用进程 | v1.0.0 | 5 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Disney_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Domain.yaml
    path: ./ruleset/Disney_Domain.yaml
    interval: 86400
  Disney_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Process.yaml
    path: ./ruleset/Disney_Process.yaml
    interval: 86400
```

引用时：域名集的规则行不带 no-resolve，靠域名本身比对。

返回 [仓库总目录](../README.md)。

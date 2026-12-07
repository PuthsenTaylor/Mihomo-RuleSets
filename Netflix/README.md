# Netflix

奈飞服务集，命中落 Netflix 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Netflix_Domain.yaml](Netflix_Domain.yaml) | 23 | Netflix、Fast.com 等服务域名 |
| [Netflix_Process.yaml](Netflix_Process.yaml) | 3 | 奈飞全线应用进程 |
| [Netflix_IP.yaml](Netflix_IP.yaml) | 1,121 | 奈飞全球 IP 地址段 |

## 引用示例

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

rules:
  - RULE-SET,Netflix_Process,Netflix
  - RULE-SET,Netflix_Domain,Netflix
  - RULE-SET,Netflix_IP,Netflix
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

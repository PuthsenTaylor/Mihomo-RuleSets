# Disney

迪士尼家族服务集，命中落 Disney 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Disney_Domain.yaml](Disney_Domain.yaml) | 204 | 迪士尼家族服务域名 |
| [Disney_Process.yaml](Disney_Process.yaml) | 5 | 迪士尼家族应用进程 |

## 无此层

不设 IP 集：投递走共享 CDN、无专属宣告段。

## 引用示例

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

rules:
  - RULE-SET,Disney_Process,Disney
  - RULE-SET,Disney_Domain,Disney
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

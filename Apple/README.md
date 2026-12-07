# Apple

苹果全线服务集，命中落 Apple 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Apple_Domain.yaml](Apple_Domain.yaml) | 884 | 苹果全线服务域名 |
| [Apple_Process.yaml](Apple_Process.yaml) | 19 | 苹果全线应用进程 |
| [Apple_IP.yaml](Apple_IP.yaml) | 11 | 苹果全球 IP 地址段 |

## 引用示例

```yaml
rule-providers:
  Apple_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Process.yaml
    path: ./ruleset/Apple_Process.yaml
    interval: 86400
  Apple_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Domain.yaml
    path: ./ruleset/Apple_Domain.yaml
    interval: 86400
  Apple_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_IP.yaml
    path: ./ruleset/Apple_IP.yaml
    interval: 86400

rules:
  - RULE-SET,Apple_Process,Apple
  - RULE-SET,Apple_Domain,Apple
  - RULE-SET,Apple_IP,Apple
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 子服务多为 apple.com、icloud.com 的子域，不另设独立集。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

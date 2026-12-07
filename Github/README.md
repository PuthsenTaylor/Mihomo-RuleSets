# Github

GitHub 全量主本与 Copilot 独立集，命中落 Github 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Github_Domain.yaml](Github_Domain.yaml) | 70 | GitHub 全线服务域名（全量主本） |
| [Copilot_Domain.yaml](Copilot_Domain.yaml) | 15 | Copilot 独立集域名 |
| [Github_Process.yaml](Github_Process.yaml) | 3 | GitHub 全量应用进程 |

## 无此层

本集不设 IP 集：IP 段与云厂商共享。Copilot 不设进程集：其 CLI 进程名与微软 Copilot 同名不可区分，流量由宿主进程与 Copilot_Domain 覆盖。

## 引用示例

```yaml
rule-providers:
  Copilot_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Copilot_Domain.yaml
    path: ./ruleset/Copilot_Domain.yaml
    interval: 86400
  Github_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Process.yaml
    path: ./ruleset/Github_Process.yaml
    interval: 86400
  Github_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Domain.yaml
    path: ./ruleset/Github_Domain.yaml
    interval: 86400

rules:
  - RULE-SET,Github_Process,Github
  - RULE-SET,Copilot_Domain,Github
  - RULE-SET,Github_Domain,Github
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- Copilot 单独分流时，可把其规则行落点改指 AI 组。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

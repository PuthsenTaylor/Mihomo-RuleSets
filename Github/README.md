# Github

这一集只有域名和进程，没有 IP。GitHub 全量服务域名 70 条 — 代码托管与 API、GitHub Pages、容器镜像、企业云、状态页等都在里面，还含 Copilot、npm、Actions 制品存储等子服务；进程 3 条，是移动应用与 GitHub Desktop。Copilot 从主本里单拎出一份 15 条的独立集，只有域名：它的 CLI 进程名与微软 Copilot 撞名，分不出彼此，所以不建进程层。主本不建 IP 层，是因为它的地址与云厂商大段交叠、拆不出干净边界。三份文件，88 条，都落到 Github 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Github_Domain.yaml](Github_Domain.yaml) | 70 | GitHub 全线服务域名（全量主本） |
| [Copilot_Domain.yaml](Copilot_Domain.yaml) | 15 | Copilot 独立集域名 |
| [Github_Process.yaml](Github_Process.yaml) | 3 | GitHub 全量应用进程 |

## 无此层

这本有两处留白：主本不建 IP 层，因为它的地址与云厂商大段交叠、拆不出干净边界；Copilot 不建进程层，因为它的 CLI 进程名与微软 Copilot 撞名、分不出彼此。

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

Github 各文件带不带 no-resolve，统一听根 README「手动接入」口径段的安排。

## 注意

- github.io 是 GitHub 自家的托管平台，整段按平台归属留在域名名单里，这是它和多租户共用平台的区别所在。
- Copilot 若想改道 AI 组，把示例里它那行规则的落点换过去就行；其余进程条目的生效门道在根 README「进程规则怎么生效」，find-process-mode 别设 off。

GitHub 这本合上，[仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 见。下一本是 [AI](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/AI) — 203 条域名收着没有总公司集的海外 AI 服务，IP 名单只有 2 条。

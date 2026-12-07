# AI

没有总公司集的海外 AI 服务全量集，命中落 AI 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [AI_Domain.yaml](AI_Domain.yaml) | 199 | 海外 AI 服务域名 |
| [AI_Process.yaml](AI_Process.yaml) | 14 | 全线官方应用进程 |
| [AI_IP.yaml](AI_IP.yaml) | 2 | 相关 IP 地址段 |

## 引用示例

```yaml
rule-providers:
  AI_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_Process.yaml
    path: ./ruleset/AI_Process.yaml
    interval: 86400
  AI_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_Domain.yaml
    path: ./ruleset/AI_Domain.yaml
    interval: 86400
  AI_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_IP.yaml
    path: ./ruleset/AI_IP.yaml
    interval: 86400

rules:
  - RULE-SET,AI_Process,AI
  - RULE-SET,AI_Domain,AI
  - RULE-SET,AI_IP,AI
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 有总公司集的 AI 服务归各自公司集（Gemini 归 Google、Grok 归 Twitter、Copilot 归 Github、Meta AI 归 Meta），不入本集。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

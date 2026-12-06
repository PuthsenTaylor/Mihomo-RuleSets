# AI

本集收录没有总公司集的海外 AI 服务：ChatGPT、Claude、Perplexity、Midjourney、Runway、Suno、Cursor、微软 Copilot 等服务域名，相关 IP 地址段，以及全线官方 App 应用进程，全量收录。

有总公司集的 AI 服务归各自公司集（如 Gemini 归 Google 集、Grok 归 Twitter 集、GitHub Copilot 归 Github 集），其应用进程同样只在各自总公司集的进程文件中（如 Meta AI 在 Meta 集、Gemini 在 Google 集），不入本集。命中本集的流量落 AI 策略组。

引用 AI_Domain 与 AI_IP 两份即可整集分流；应用进程另有一份 AI_Process，按应用进程分流。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [AI_Domain.yaml](AI_Domain.yaml) | 域名 | v2.5.16 | 204 |
| [AI_Process.yaml](AI_Process.yaml) | 应用进程 | v1.0.0 | 14 |
| [AI_IP.yaml](AI_IP.yaml) | IP | v2.5.1 | 2 |

## 接入（Mihomo rule-provider）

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
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,AI_Process,AI
  - RULE-SET,AI_Domain,AI
  - RULE-SET,AI_IP,AI
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

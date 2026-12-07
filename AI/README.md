# AI

收拢没有母公司规则集可归的独立 AI 服务：ChatGPT、Claude、Perplexity 们在这里集合，命中统一送 AI 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [AI_Domain.yaml](AI_Domain.yaml) | 203 | 海外 AI 服务域名 |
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

本集三个文件要不要带 no-resolve，照根 README「手动接入」里那段专门口径办。

## 注意

- 凡是能归回母公司的 AI 产品都不进这本：Gemini 在 Google 集、Grok 在 Twitter 集、Copilot 在 Github 集、Meta AI 在 Meta 集。
- 这本的进程名单想生效，先去根 README 看「进程规则怎么生效」那节，并确认 find-process-mode 没被关成 off。

AI 这本看完，回 [仓库总目录](../README.md) 挑下一集。

# AI

这一集像一所专收无家可归者的客栈。三份文件，221 条，住进来的都有一个共同处境：没有总公司集可归。凡是能归回母公司的，都不在这里，Gemini 归 Google 集，Grok 归 Twitter 集，Copilot 归 Github 集，Muse 归 Meta 集，各有各的家门。留在这里的，是 ChatGPT、Claude、Perplexity、Midjourney、Runway、Suno、微软 Copilot 等海外 AI 服务，域名 205 条；进程 14 条，都是安卓包名，含 ChatGPT、Claude、Perplexity、微软 Copilot、Manus 等；IP 只有 2 条。客栈不大，规矩却只有一条：无家可归者进，有家可归者不进。三份文件，221 条，最终都归到 AI 组名下。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [AI_Domain.yaml](AI_Domain.yaml) | 205 | 海外 AI 服务域名 |
| [AI_Process.yaml](AI_Process.yaml) | 14 | 全线官方应用进程 |
| [AI_IP.yaml](AI_IP.yaml) | 2 | 相关 IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，这顺序不是排版的讲究，而是分流的先后，照抄即可。

```yaml
rule-providers:
  AI_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_Process.yaml
    path: ./ruleset/AI_Process.yaml
    interval: 86400
    size-limit: 2000
  AI_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_Domain.yaml
    path: ./ruleset/AI_Domain.yaml
    interval: 86400
    size-limit: 14000
  AI_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/AI/AI_IP.yaml
    path: ./ruleset/AI_IP.yaml
    interval: 86400
    size-limit: 1000

rules:
  - RULE-SET,AI_Process,AI
  - RULE-SET,AI_Domain,AI
  - RULE-SET,AI_IP,AI
```

本集三份文件带不带 no-resolve，根 README「手动接入」中有一段总交代，如律例在册，照那段办。

## 注意

- 凡是能归回母公司的 AI 产品，都不进这本：Gemini 在 Google 集、Grok 在 Twitter 集、Copilot 在 Github 集、Meta AI 在 Meta 集。客栈只收无家可归的，名册上从不写有家的人。
- 这本的进程名单要生效，先去根 README 看「进程规则怎么生效」那一节，find-process-mode 不能关成 off。

这一集看完，不妨回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，看看全仓的全貌。下一本是最后一本 [Domestic-Direct](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Domestic-Direct)，与这所客栈全然不同：那是全仓第二大的一集，3,240 条，域名一份就装了 2,997 条，而且条条指向 DIRECT，字节共用根域已整段归 TikTok 集。那是一把罩住国内主流的大伞。

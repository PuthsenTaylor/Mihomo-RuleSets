# AI

这一集像一所专收无家可归者的客栈。三份文件，230 条，住进来的都有一个共同处境：没有总公司集可归。凡是有总公司集可归的，都不在这里，Gemini 归 Google 集，Grok 归 Twitter 集，GitHub Copilot 归 Github 集，Muse 与 Meta AI 归 Meta 集，各有各的家门；Adobe Firefly 等有母公司而无总公司集者，仍住本集。留在这里的，是 ChatGPT、Claude、Perplexity、Midjourney、Runway、Suno 等海外 AI 服务、AI 开发工具、协议与目录域名，域名 207 条；ai.com 为独立 AI 服务，非 OpenAI 域名；含官方防御注册域名，防御注册不等于现行服务入口。进程 16 条，都是安卓包名，含 ChatGPT、Claude、Perplexity、Manus、Firefly、Leonardo、ElevenLabs 等；IP 7 条，只收 OpenAI 与 Anthropic 自有宣告及官方入站段，其余 AI 服务在共享云、无自有段不收、靠域名层。客栈不大，规矩却只有一条：没有总公司集可归者进，有总公司集可归者不进。三份文件，230 条，最终都归到 AI 组名下。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [AI_Domain.yaml](AI_Domain.yaml) | 207 | 海外 AI 服务域名 |
| [AI_Process.yaml](AI_Process.yaml) | 16 | 安卓官方应用进程 |
| [AI_IP.yaml](AI_IP.yaml) | 7 | OpenAI 与 Anthropic 自有 IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，这顺序不是排版的讲究，而是分流的先后，照抄即可。落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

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
  - IP-ASN,401518,AI,no-resolve
  - IP-ASN,399358,AI,no-resolve
# 注意：GEOSITE,category-ai-!cn,AI 不在本块内生效，须剪切到全部块之后、MATCH 之前（见根 README「手动接入」骨架第 6 条），原地取消注释位置错误
```

本集三份文件带不带 no-resolve，根 README「手动接入」中有一段总交代，如律例在册，照那段办。

## 注意

- 凡是有总公司集可归的 AI 产品，都不进这本：Gemini 在 Google 集、Grok 在 Twitter 集、GitHub Copilot 在 Github 集、Meta AI 在 Meta 集。微软 Copilot、Adobe Firefly 有母公司而无总公司集，在册不违此规。本集按服务本体判定：AI 开发平台（Replit）、AI 转写（Otter）等以 AI 为本体的服务在册；非 AI 且非 AI 开发工具、协议、目录的服务不寄放。
- 这本的进程名单要生效，先去根 README 看「进程规则怎么生效」那一节，find-process-mode 不能关成 off。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

这一集看完，不妨回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，看看全仓的全貌。下一本是 [Overseas-Brands](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Overseas-Brands)，国内厂商的独立海外品牌先分出去走代理；最后一本才是 [Domestic-Direct](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Domestic-Direct)，与这所客栈全然不同：那是全仓最大的一集，3,283 条，域名一份就装了 3,126 条，而且条条指向 DIRECT，字节共用根域双侧在册、靠 TikTok 集排在前面先命中。那是一把罩住国内主流的大伞。

# Twitter

这一集是 X 的主场，Grok 是寄住在里面的客人。五份文件，58 条。主本是全量的：X / Twitter、t.co、xAI / Grok、Grok Build（原 Cursor）等服务，域名 32 条、进程 3 条、IP 17 条，主人的家当，一件不少。客人另有一份自己的行李：Grok 按点名从主本里提了一份独立集，域名 5 条、进程 1 条，想送去 AI 组，改一行落点即可。只是客人没有自己的地址名单，它没有自家宣告段，地址流量暂时寄在 Twitter_IP 名下，如借住的人共用主人的门牌。五份文件，58 条，都落到 Twitter 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Twitter_Domain.yaml](Twitter_Domain.yaml) | 32 | X 全线服务域名（全量主本） |
| [Grok_Domain.yaml](Grok_Domain.yaml) | 5 | Grok（xAI）独立集域名 |
| [Twitter_Process.yaml](Twitter_Process.yaml) | 3 | X 全量应用进程 |
| [Grok_Process.yaml](Grok_Process.yaml) | 1 | Grok 独立集进程 |
| [Twitter_IP.yaml](Twitter_IP.yaml) | 17 | X 全球 IP 地址段 |

## 无此层

Grok 缺的正是 IP 层。它没有自家宣告段，地址流量暂时寄在 Twitter_IP 名下。独立集三层，它只有域名与进程两层，余下一层，借主本的用。

## 引用示例

五份文件若要全引，写法如下。独立集在前，主本在后，是分流的先后，照抄即可。

```yaml
rule-providers:
  Grok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Process.yaml
    path: ./ruleset/Grok_Process.yaml
    interval: 86400
    size-limit: 1000
  Grok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Domain.yaml
    path: ./ruleset/Grok_Domain.yaml
    interval: 86400
    size-limit: 1000
  Twitter_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Process.yaml
    path: ./ruleset/Twitter_Process.yaml
    interval: 86400
    size-limit: 1000
  Twitter_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Domain.yaml
    path: ./ruleset/Twitter_Domain.yaml
    interval: 86400
    size-limit: 3000
  Twitter_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_IP.yaml
    path: ./ruleset/Twitter_IP.yaml
    interval: 86400
    size-limit: 2000

rules:
  - RULE-SET,Grok_Process,Twitter
  - RULE-SET,Grok_Domain,Twitter
  - RULE-SET,Twitter_Process,Twitter
  - RULE-SET,Twitter_Domain,Twitter
  - RULE-SET,Twitter_IP,Twitter
```

这五份文件的 no-resolve 细节，根 README「手动接入」口径段有统一说法，如律例在册，照那段办。

## 注意

- Grok 是按点名单独立成集的，想把它送去 AI 组，改它那行规则的落点便是。
- 进程名单只有寥寥几条，生效办法在根 README「进程规则怎么生效」，find-process-mode 不要拨到 off 那一档。

X 这一本合上，去 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 找下一本。下一本是 [Github](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Github)：域名主本 70 条，装着代码托管与 API、GitHub Pages、容器镜像、企业云、状态页等全量服务，Copilot 还单有一份 15 条的独立集，同样可以改指 AI 组。

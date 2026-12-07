# Meta

这一集记的是 Meta 一家的全账。Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI 等全线服务，先全量装进主本：域名 557 条、进程 12 条。Instagram、WhatsApp 与 Muse（Meta AI）三家再从主本里各自提取独立集，可单独分流；Muse 那一份想转投 AI 组，改一行落点即可。IP 不分家：123 条全家共用一份。九份文件，790 条，都落到 Meta 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Meta_Domain.yaml](Meta_Domain.yaml) | 557 | Meta 全线服务域名（全量主本） |
| [Instagram_Domain.yaml](Instagram_Domain.yaml) | 74 | Instagram 独立集域名 |
| [WhatsApp_Domain.yaml](WhatsApp_Domain.yaml) | 9 | WhatsApp 独立集域名 |
| [Muse_Domain.yaml](Muse_Domain.yaml) | 8 | Muse（Meta AI）独立集域名 |
| [Meta_Process.yaml](Meta_Process.yaml) | 12 | Meta 全家应用进程（全量主本） |
| [Instagram_Process.yaml](Instagram_Process.yaml) | 4 | Instagram 独立集进程 |
| [WhatsApp_Process.yaml](WhatsApp_Process.yaml) | 2 | WhatsApp 独立集进程 |
| [Muse_Process.yaml](Muse_Process.yaml) | 1 | Muse 独立集进程 |
| [Meta_IP.yaml](Meta_IP.yaml) | 123 | Meta 全家共用 IP 地址段 |

## 无此层

三家提取集都不单设 IP 文件：全家共用同一批 IP 宣告，123 条 Meta_IP 就是四家共同的地址名单。

## 引用示例

```yaml
rule-providers:
  Muse_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Muse_Process.yaml
    path: ./ruleset/Muse_Process.yaml
    interval: 86400
  Muse_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Muse_Domain.yaml
    path: ./ruleset/Muse_Domain.yaml
    interval: 86400
  Instagram_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Instagram_Process.yaml
    path: ./ruleset/Instagram_Process.yaml
    interval: 86400
  Instagram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Instagram_Domain.yaml
    path: ./ruleset/Instagram_Domain.yaml
    interval: 86400
  WhatsApp_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/WhatsApp_Process.yaml
    path: ./ruleset/WhatsApp_Process.yaml
    interval: 86400
  WhatsApp_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/WhatsApp_Domain.yaml
    path: ./ruleset/WhatsApp_Domain.yaml
    interval: 86400
  Meta_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Process.yaml
    path: ./ruleset/Meta_Process.yaml
    interval: 86400
  Meta_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Domain.yaml
    path: ./ruleset/Meta_Domain.yaml
    interval: 86400
  Meta_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_IP.yaml
    path: ./ruleset/Meta_IP.yaml
    interval: 86400

rules:
  - RULE-SET,Muse_Process,Meta
  - RULE-SET,Muse_Domain,Meta
  - RULE-SET,Instagram_Process,Meta
  - RULE-SET,Instagram_Domain,Meta
  - RULE-SET,WhatsApp_Process,Meta
  - RULE-SET,WhatsApp_Domain,Meta
  - RULE-SET,Meta_Process,Meta
  - RULE-SET,Meta_Domain,Meta
  - RULE-SET,Meta_IP,Meta
```

Meta 五份加提取集各文件的 no-resolve 规则，根 README「手动接入」那段口径一并管了。

## 注意

- fbcdn 这类全家共用的基础设施只待在主本里，哪个提取集都不重复装它。
- Muse 想转投 AI 组的人，把它那行规则落点改过去即可；进程集的点火条件在根 README「进程规则怎么生效」，find-process-mode 避开 off。

Meta 这本翻完，[仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 里挑下一本。下一本是 [Twitter](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Twitter) — X 与 Grok 同住一集，Grok 还单有一份 6 条的独立集。

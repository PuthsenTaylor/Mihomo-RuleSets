# Meta

这一集是一个大户人家的全账。九份文件，791 条。Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI 等全线服务，先全量装进主本：域名 557 条、进程 12 条，一家老小，一个不缺。后来有三家从主本里分了出去，各自立集：Instagram，域名 74 条、进程 4 条；WhatsApp，域名 10 条、进程 2 条；Muse（Meta AI），域名 8 条、进程 1 条，想转投 AI 组，改一行落点即可。分了家，却没有分灶：IP 不另立，123 条全家共用一份，如共用的一口井，谁家用水，都到井边来打。九份文件，791 条，都落到 Meta 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Meta_Domain.yaml](Meta_Domain.yaml) | 557 | Meta 全线服务域名（全量主本） |
| [Instagram_Domain.yaml](Instagram_Domain.yaml) | 74 | Instagram 独立集域名 |
| [WhatsApp_Domain.yaml](WhatsApp_Domain.yaml) | 10 | WhatsApp 独立集域名 |
| [Muse_Domain.yaml](Muse_Domain.yaml) | 8 | Muse（Meta AI）独立集域名 |
| [Meta_Process.yaml](Meta_Process.yaml) | 12 | Meta 全家应用进程（全量主本） |
| [Instagram_Process.yaml](Instagram_Process.yaml) | 4 | Instagram 独立集进程 |
| [WhatsApp_Process.yaml](WhatsApp_Process.yaml) | 2 | WhatsApp 独立集进程 |
| [Muse_Process.yaml](Muse_Process.yaml) | 1 | Muse 独立集进程 |
| [Meta_IP.yaml](Meta_IP.yaml) | 123 | Meta 全家共用 IP 地址段 |

## 无此层

三家提取集都不单设 IP 文件。井只有一口：全家共用同一批 IP 宣告，123 条 Meta_IP 就是四家共同的地址名单，想分也分不到各家头上。

## 引用示例

九份文件若要全引，写法如下。独立集在前，主本在后，这顺序不是排版的讲究，而是分流的先后，照抄即可。

```yaml
rule-providers:
  Muse_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Muse_Process.yaml
    path: ./ruleset/Muse_Process.yaml
    interval: 86400
    size-limit: 1000
  Muse_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Muse_Domain.yaml
    path: ./ruleset/Muse_Domain.yaml
    interval: 86400
    size-limit: 1000
  Instagram_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Instagram_Process.yaml
    path: ./ruleset/Instagram_Process.yaml
    interval: 86400
    size-limit: 1000
  Instagram_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Instagram_Domain.yaml
    path: ./ruleset/Instagram_Domain.yaml
    interval: 86400
    size-limit: 6000
  WhatsApp_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/WhatsApp_Process.yaml
    path: ./ruleset/WhatsApp_Process.yaml
    interval: 86400
    size-limit: 1000
  WhatsApp_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/WhatsApp_Domain.yaml
    path: ./ruleset/WhatsApp_Domain.yaml
    interval: 86400
    size-limit: 1000
  Meta_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Process.yaml
    path: ./ruleset/Meta_Process.yaml
    interval: 86400
    size-limit: 2000
  Meta_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_Domain.yaml
    path: ./ruleset/Meta_Domain.yaml
    interval: 86400
    size-limit: 38000
  Meta_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Meta/Meta_IP.yaml
    path: ./ruleset/Meta_IP.yaml
    interval: 86400
    size-limit: 8000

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

这九份文件的 no-resolve 规则，根 README「手动接入」那段口径一并管了，如律例在册，照那段办。

## 注意

- fbcdn 这类全家共用的基础设施只待在主本里，哪个提取集都不重复装它，如公用的门廊，只修一处。
- Muse 想转投 AI 组的，把它那行规则的落点改过去即可。进程集的生效条件在根 README「进程规则怎么生效」，find-process-mode 避开 off 那一档。

这一家的全账翻完，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 挑下一本。下一本是 [Twitter](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Twitter)：五份文件，62 条，X 是主场，Grok 寄住其中，还按点名单提了一份 6 条的独立集。

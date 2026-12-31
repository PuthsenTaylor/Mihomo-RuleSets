# Meta

这一集是一个大户人家的全账。九份文件，797 条。

Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI、Muse 等全线服务，先全量装进主本：域名 549 条、进程 16 条，一家老小，一个不缺。

含官方防御注册域名，防御注册不等于现行服务入口；含 Meta Business Suite（原 Facebook Pages）；workplace.com 为官方持有域名保留，不代表 Workplace 现行服务入口。

后来有三家从主本里分了出去，各自立集：Instagram，域名 72 条、进程 4 条；WhatsApp，域名 9 条、进程 5 条；Muse 与 Meta AI，域名 8 条、进程 2 条，想转投 AI 组，改进程与域名两行落点即可（IP 层仍在主本，纯 IP 流量仍落主本组）。

分了家，却没有分灶：IP 不另立，132 条全家共用一份，如共用的一口井，谁家用水，都到井边来打。九份文件，797 条，都落到 Meta 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Meta_Domain.yaml](Meta_Domain.yaml) | 549 | Meta 全线服务域名（全量主本） |
| [Instagram_Domain.yaml](Instagram_Domain.yaml) | 72 | Instagram 独立集域名 |
| [WhatsApp_Domain.yaml](WhatsApp_Domain.yaml) | 9 | WhatsApp 独立集域名 |
| [Muse_Domain.yaml](Muse_Domain.yaml) | 8 | Muse 与 Meta AI 独立集域名 |
| [Meta_Process.yaml](Meta_Process.yaml) | 16 | Meta 全家应用进程（全量主本） |
| [Instagram_Process.yaml](Instagram_Process.yaml) | 4 | Instagram 独立集进程 |
| [WhatsApp_Process.yaml](WhatsApp_Process.yaml) | 5 | WhatsApp 独立集进程 |
| [Muse_Process.yaml](Muse_Process.yaml) | 2 | Muse 与 Meta AI 独立集进程 |
| [Meta_IP.yaml](Meta_IP.yaml) | 132 | Meta 全家共用 IP 地址段 |

## 无此层

三家提取集都不单设 IP 文件。井只有一口：全家共用同一批 IP 宣告，132 条 Meta_IP 就是四家共同的地址名单。

生成源为 AS32934、AS63293、AS54115、AS11917 现行宣告 collapse，登记日期见头注；完整性由 IP 集与四条 ASN 直达行组合承担。

AS34825 无宣告、Onavo 已停，不设行；AS11917 为 WhatsApp 持有人，设行。想分也分不到各家头上。

## 引用示例

九份文件若要全引，写法如下。独立集在前，主本在后，这顺序不是排版的讲究，而是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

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
  - IP-ASN,32934,Meta,no-resolve
  - IP-ASN,63293,Meta,no-resolve
  - IP-ASN,54115,Meta,no-resolve
  - IP-ASN,11917,Meta,no-resolve
```

</details>

这九份文件的 no-resolve 规则，根 README「手动接入」那段口径一并管了，如律例在册，照那段办。

## 注意

- fbcdn 这类全家共用的基础设施只待在主本里，哪个提取集都不重复装它，如公用的门廊，只修一处。
- Muse 想转投 AI 组的，把进程、域名两行规则的落点一并改过去。
- Messenger 桌面应用与 Workplace 已停用，不收；桌面端只收 WhatsApp 官方客户端三名（WhatsApp、WhatsApp.exe、WhatsApp.Root.exe）。
- instanttelegram.com 属 Meta 防御注册，留本集；Telegram 宽关键词已删，不再跨集抢先捕获。
- 想单独分流 Threads 或 Edits，须自行拆分 Instagram 集。
- 进程集的生效条件在根 README「进程规则怎么生效」，find-process-mode 避开 off 那一档。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

这一家的全账翻完，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 挑下一本。

下一本是 [Twitter](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Twitter)：五份文件，65 条，X 是主场，Grok 寄住其中，还按点名单提了一份域名 10 条、进程 3 条的独立集。

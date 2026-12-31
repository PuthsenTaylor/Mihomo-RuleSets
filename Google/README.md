# Google

在所有规则集里，谷歌这一集最像一片海。1,510 条条目。

域名主本 809 条，YouTube、Gmail、Gemini、Google Play、Search、Maps、Drive、Photos，皆在其列；进程主本 41 条，如船员名册，一一可查。

其余 397 条没有名字。它们是 IP 地址段，是 goog.json 减 cloud.json 客户段后的自有净段，静默，无言，承载着这个家族全部的往来。GCP 租户与 Google Fiber 不在其中。你无法指出哪一段水属于 YouTube，哪一段属于 Gmail，正如你无法把海分给某一条船。

后来，三家从这片海里分了出去：YouTube，域名 192 条、进程 6 条；Gemini，域名 57 条、进程 2 条；YouTube Music，域名 5 条、进程 1 条，自成一家。然而海并未因此变浅，主本仍是 809 条，一页未缺。

含中国区端点，随厂商生态归本集，不按地域拆分；含官方防御注册域名，防御注册不等于现行服务入口；多租户托管平台整段后缀不收。九份文件，至此齐全。它们各有各的去处，最终却都归到同一个名字下面：Google。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Google_Domain.yaml](Google_Domain.yaml) | 809 | 谷歌全线服务域名（全量主本） |
| [YouTube_Domain.yaml](YouTube_Domain.yaml) | 192 | YouTube 独立集域名 |
| [Gemini_Domain.yaml](Gemini_Domain.yaml) | 57 | Gemini 独立集域名 |
| [YTMusic_Domain.yaml](YTMusic_Domain.yaml) | 5 | YouTube Music 独立集域名 |
| [Google_IP.yaml](Google_IP.yaml) | 397 | 谷歌自有 IP 净段（goog.json 减 cloud.json） |
| [Google_Process.yaml](Google_Process.yaml) | 41 | 谷歌全家应用进程（全量主本） |
| [YouTube_Process.yaml](YouTube_Process.yaml) | 6 | YouTube 独立集进程 |
| [Gemini_Process.yaml](Gemini_Process.yaml) | 2 | Gemini 独立集进程 |
| [YTMusic_Process.yaml](YTMusic_Process.yaml) | 1 | YouTube Music 独立集进程 |

## 无此层

有人会问，IP 为什么不随三家一同分出去？因为海是分不了的。

397 条地址是 goog.json 减 cloud.json 客户段的净段 collapse，生成日期登记于头注；细段为官方清单原样切分，非 geoip 聚合产物。

它们生来就是一整片，不属于谁，也就无法判给谁。硬要分割，分出来的只能是假的疆界。所以三家共用 Google_IP 这一本，IP 层只此一本，不随分家而拆。

单独分流只及进程与域名两层；三个子集都没有 IP 层，纯 IP 流量仍由 Google_IP 落 Google 组。

## 引用示例

九份文件若要全引，写法如下。独立集在前，主本在后，这顺序不是排版的讲究，而是分流的先后，如河流必先过支流、再入干流，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  YTMusic_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Process.yaml
    path: ./ruleset/YTMusic_Process.yaml
    interval: 86400
    size-limit: 1000
  YTMusic_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Domain.yaml
    path: ./ruleset/YTMusic_Domain.yaml
    interval: 86400
    size-limit: 1000
  YouTube_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Process.yaml
    path: ./ruleset/YouTube_Process.yaml
    interval: 86400
    size-limit: 2000
  YouTube_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Domain.yaml
    path: ./ruleset/YouTube_Domain.yaml
    interval: 86400
    size-limit: 12000
  Gemini_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Process.yaml
    path: ./ruleset/Gemini_Process.yaml
    interval: 86400
    size-limit: 1000
  Gemini_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Domain.yaml
    path: ./ruleset/Gemini_Domain.yaml
    interval: 86400
    size-limit: 5000
  Google_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Process.yaml
    path: ./ruleset/Google_Process.yaml
    interval: 86400
    size-limit: 4000
  Google_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Domain.yaml
    path: ./ruleset/Google_Domain.yaml
    interval: 86400
    size-limit: 56000
  Google_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_IP.yaml
    path: ./ruleset/Google_IP.yaml
    interval: 86400
    size-limit: 24000

rules:
  - RULE-SET,YTMusic_Process,Google
  - RULE-SET,YTMusic_Domain,Google
  - RULE-SET,YouTube_Process,Google
  - RULE-SET,YouTube_Domain,Google
  - RULE-SET,Gemini_Process,Google
  - RULE-SET,Gemini_Domain,Google
  - RULE-SET,Google_Process,Google
  - RULE-SET,Google_Domain,Google
  - RULE-SET,Google_IP,Google
  - IP-ASN,15169,Google,no-resolve
```

</details>

这九份文件的 no-resolve 取舍，根 README「手动接入」中有一段总交代，如律例在册，照那段办。

## 注意

- 只想单独分流某个子服务的，引它那一集即可，不必九份全上。YouTube Music 域名集含本体及封面、媒体、头像链路域名。
- 提取集与主本重合的条目，是分家时立下的安排，如两家共用一条路，不是重复收录。含 Google News（原 Play 报刊）。
- 进程名单含 Play 商店、电话、通讯录、日历等系统应用，整应用流量（含同步与遥测）一并进 Google 组，为知悉宽捕获。Chrome 为通用浏览器进程名、不收，其流量靠域名与 IP 层。
- 九份里四份是进程集。
- 进程集要生效，find-process-mode 不能停在 off 那一档；三档的分别，根 README「进程规则怎么生效」中写得明白。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

这一集是代理侧最厚的一本，全仓只逊于国内直连集。读完它，不妨回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，看看这片海的全貌。

下一本是 [Apple](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Apple)，与这片海全然不同：只有三份文件，IP 仅 10 条，而其中一条，就是一整个 17.0.0.0/8。那不是水域，那是一整块圈起来的陆地。

# Google

在所有规则集里，谷歌这一集最像一片海。7,968 条条目，真正写得出名字的只有一千余条。域名主本 869 条，YouTube、Gmail、Gemini、Google Play、Search、Maps、Drive、Photos，皆在其列；进程主本 37 条，如船员名册，一一可查。其余 6,820 条没有名字。它们是 IP 地址段，是全家人共用的一整片水域，静默，无言，承载着这个家族全部的往来。你无法指出哪一段水属于 YouTube，哪一段属于 Gmail，正如你无法把海分给某一条船。后来，三家从这片海里分了出去：YouTube，域名 175 条、进程 6 条；Gemini，域名 57 条、进程 2 条；YouTube Music，域名与进程各只一条，单薄得像一封短简，却也自成一家。然而海并未因此变浅，主本仍是 869 条，一页未缺。九份文件，至此齐全。它们各有各的去处，最终却都归到同一个名字下面：Google。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Google_Domain.yaml](Google_Domain.yaml) | 869 | 谷歌全线服务域名（全量主本） |
| [YouTube_Domain.yaml](YouTube_Domain.yaml) | 175 | YouTube 独立集域名 |
| [Gemini_Domain.yaml](Gemini_Domain.yaml) | 57 | Gemini 独立集域名 |
| [YTMusic_Domain.yaml](YTMusic_Domain.yaml) | 1 | YouTube Music 独立集域名 |
| [Google_IP.yaml](Google_IP.yaml) | 6,820 | 谷歌全家共用 IP 地址段 |
| [Google_Process.yaml](Google_Process.yaml) | 37 | 谷歌全家应用进程（全量主本） |
| [YouTube_Process.yaml](YouTube_Process.yaml) | 6 | YouTube 独立集进程 |
| [Gemini_Process.yaml](Gemini_Process.yaml) | 2 | Gemini 独立集进程 |
| [YTMusic_Process.yaml](YTMusic_Process.yaml) | 1 | YouTube Music 独立集进程 |

## 无此层

有人会问，IP 为什么不随三家一同分出去？因为海是分不了的。6,820 条地址同属全家 ASN 宣告，它们生来就是一整片，不属于谁，也就无法判给谁。硬要分割，分出来的只能是假的疆界。所以三家共用 Google_IP 这一本，IP 层只此一本，不随分家而拆。

## 引用示例

九份文件若要全引，写法如下。独立集在前，主本在后，这顺序不是排版的讲究，而是分流的先后，如河流必先过支流、再入干流，照抄即可。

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
    size-limit: 443000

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
```

这九份文件的 no-resolve 取舍，根 README「手动接入」中有一段总交代，如律例在册，照那段办。

## 注意

- 只想单独分流某个子服务的，引它那一集即可，不必九份全上。YouTube Music 是例外：它那一集只有 music.youtube.com 一条，媒体流与 API 域名都在 YouTube 集与 Google 主本里，单独引它接不住，须与 YouTube 集或 Google 主本同引。提取集与主本重合的条目，是分家时立下的安排，如两家共用一条路，不是重复收录。
- 九份里四份是进程集。进程集要生效，find-process-mode 不能停在 off 那一档；三档的分别，根 README「进程规则怎么生效」中写得明白。

这一集是全仓最厚的一本。读完它，不妨回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，看看这片海的全貌。下一本是 [Apple](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Apple)，与这片海全然不同：只有三份文件，IP 仅 13 条，而其中一条，就是一整个 17.0.0.0/8。那不是水域，那是一整块圈起来的陆地。

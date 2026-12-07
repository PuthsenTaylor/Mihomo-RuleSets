# Google

这一本，是谷歌全家。YouTube、Gmail、Gemini、Google Play、Search、Maps、Drive、Photos 等全线服务，都收在域名主本里，共 867 条。YouTube、Gemini 与 YouTube Music 三家再从主本里各自成篇，另设独立集，可单独分流。IP 不分篇：6,810 条全家共用一份，拆不到任何一家头上。九份文件，7,950 条，都落到 Google 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Google_Domain.yaml](Google_Domain.yaml) | 867 | 谷歌全线服务域名（全量主本） |
| [YouTube_Domain.yaml](YouTube_Domain.yaml) | 175 | YouTube 独立集域名 |
| [Gemini_Domain.yaml](Gemini_Domain.yaml) | 51 | Gemini 独立集域名 |
| [YTMusic_Domain.yaml](YTMusic_Domain.yaml) | 1 | YouTube Music 独立集域名 |
| [Google_IP.yaml](Google_IP.yaml) | 6,810 | 谷歌全家共用 IP 地址段 |
| [Google_Process.yaml](Google_Process.yaml) | 37 | 谷歌全家应用进程（全量主本） |
| [YouTube_Process.yaml](YouTube_Process.yaml) | 6 | YouTube 独立集进程 |
| [Gemini_Process.yaml](Gemini_Process.yaml) | 2 | Gemini 独立集进程 |
| [YTMusic_Process.yaml](YTMusic_Process.yaml) | 1 | YouTube Music 独立集进程 |

## 无此层

提取集三家共用一本 Google_IP：6,810 条地址同属全家 ASN 宣告、物理上分不到单个服务头上，所以 IP 层只此一本、不随提取集拆分。

## 引用示例

```yaml
rule-providers:
  YTMusic_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Process.yaml
    path: ./ruleset/YTMusic_Process.yaml
    interval: 86400
  YTMusic_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YTMusic_Domain.yaml
    path: ./ruleset/YTMusic_Domain.yaml
    interval: 86400
  YouTube_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Process.yaml
    path: ./ruleset/YouTube_Process.yaml
    interval: 86400
  YouTube_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/YouTube_Domain.yaml
    path: ./ruleset/YouTube_Domain.yaml
    interval: 86400
  Gemini_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Process.yaml
    path: ./ruleset/Gemini_Process.yaml
    interval: 86400
  Gemini_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Gemini_Domain.yaml
    path: ./ruleset/Gemini_Domain.yaml
    interval: 86400
  Google_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Process.yaml
    path: ./ruleset/Google_Process.yaml
    interval: 86400
  Google_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_Domain.yaml
    path: ./ruleset/Google_Domain.yaml
    interval: 86400
  Google_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Google/Google_IP.yaml
    path: ./ruleset/Google_IP.yaml
    interval: 86400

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

Google 这九份文件的 no-resolve 取舍，根 README「手动接入」有专门一段交代。

## 注意

- 只想给某个子服务单独分流时，引对应的提取集即可，主本与提取集条目重合是设计内安排、不是重复收录。
- 九份里四份是进程集，它们的生效前提写在根 README「进程规则怎么生效」，find-process-mode 保持别动 off 那档。

谷歌这本最厚，翻完回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 歇口气。歇完气，要不要顺道看一下 [Apple](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Apple)？那一本只有三份文件，IP 仅 11 条，却装着一整个 17.0.0.0/8。

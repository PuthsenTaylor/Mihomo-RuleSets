# Google

谷歌全量主本与 YouTube、Gemini、YouTube Music 独立集，命中落 Google 组，独立集可单独分流。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Google_Domain.yaml](Google_Domain.yaml) | 863 | 谷歌全线服务域名（全量主本） |
| [YouTube_Domain.yaml](YouTube_Domain.yaml) | 175 | YouTube 独立集域名 |
| [Gemini_Domain.yaml](Gemini_Domain.yaml) | 51 | Gemini 独立集域名 |
| [YTMusic_Domain.yaml](YTMusic_Domain.yaml) | 1 | YouTube Music 独立集域名 |
| [Google_IP.yaml](Google_IP.yaml) | 6,810 | 谷歌全家共用 IP 地址段 |
| [Google_Process.yaml](Google_Process.yaml) | 37 | 谷歌全家应用进程（全量主本） |
| [YouTube_Process.yaml](YouTube_Process.yaml) | 6 | YouTube 独立集进程 |
| [Gemini_Process.yaml](Gemini_Process.yaml) | 2 | Gemini 独立集进程 |
| [YTMusic_Process.yaml](YTMusic_Process.yaml) | 1 | YouTube Music 独立集进程 |

## 无此层

子服务不设 IP 集：全家共用 Google_IP，前缀同属全家 ASN、不可按服务拆分。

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

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 独立集单独分流时，把其规则行落点改成各自的策略组；引用顺序已按先命中排好。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

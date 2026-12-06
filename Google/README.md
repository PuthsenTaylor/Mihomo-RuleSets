# Google

本集收录谷歌全线服务，分九份文件：Google_Domain 为全量主本（YouTube、Gmail、Gemini、Google Play、Search、Maps、Drive、Photos 等），YouTube、Gemini、YouTube Music 各有独立集（域名与进程各一份），Google_Process 为进程全量主本，另有全家共用的 Google_IP。

子服务不设 IP 集：IP 流量由全家共用的 Google_IP 承载（前缀同属全家 ASN、不可按服务拆分，「无此层」）。

只需要谷歌整体分流的，引用 Google_Domain 与 Google_IP 即可；YouTube、Gemini、YouTube Music 需要单独走节点的，再加引各自的独立集并排在 Google_Domain 之前（先命中先行；YouTube Music 的集再排在 YouTube 的集之前）。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Google_Domain.yaml](Google_Domain.yaml) | 域名 | v2.5.17 | 863 |
| [YouTube_Domain.yaml](YouTube_Domain.yaml) | 域名 | v1.0.1 | 175 |
| [Gemini_Domain.yaml](Gemini_Domain.yaml) | 域名 | v1.0.1 | 51 |
| [YTMusic_Domain.yaml](YTMusic_Domain.yaml) | 域名 | v1.0.1 | 1 |
| [Google_IP.yaml](Google_IP.yaml) | IP | v2.5.4 | 6,810 |
| [Google_Process.yaml](Google_Process.yaml) | 应用进程 | v1.0.2 | 37 |
| [YouTube_Process.yaml](YouTube_Process.yaml) | 应用进程 | v1.0.0 | 6 |
| [Gemini_Process.yaml](Gemini_Process.yaml) | 应用进程 | v1.0.0 | 2 |
| [YTMusic_Process.yaml](YTMusic_Process.yaml) | 应用进程 | v1.0.0 | 1 |

## 接入（Mihomo rule-provider）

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
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Google_Process,Google
  - RULE-SET,Google_Domain,Google
  - RULE-SET,Google_IP,Google
```

YouTube、Gemini、YouTube Music 单独分流时，把各自的 _Process 与 _Domain 两行按接入示例的顺序插在 Google_Process 之前，落点改成各自的策略组即可。

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

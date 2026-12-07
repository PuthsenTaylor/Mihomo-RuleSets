# Meta

Meta 全量主本与 Instagram、WhatsApp、Muse 独立集，命中落 Meta 组，独立集可单独分流。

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

子服务不设 IP 集：共用全家 IP 宣告，由 Meta_IP 承载。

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

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- Muse 独立集可自行改指 AI 组；独立集单独分流时引用顺序已按先命中排好。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

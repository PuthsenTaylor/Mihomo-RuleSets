# Meta

本集收录 Meta 全线服务：Meta_Domain 为全量主本（Facebook、Instagram、WhatsApp、Messenger、Threads、Meta Quest、Meta AI、Manus 等），Instagram、WhatsApp、Muse（Meta AI）各有独立集（域名与进程各一份），Meta_Process 为进程全量主本，另有全家共用的 Meta_IP。独立集不另设 IP 文件（子服务共用全家 IP 宣告）。

只需要 Meta 整体分流的，引用 Meta_Domain 与 Meta_IP 即可；Instagram、WhatsApp、Muse 需要单独走节点的，再加引各自的独立集并排在 Meta_Domain 之前（先命中先行）；Muse 集也可自行改指 AI 策略组。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Meta_Domain.yaml](Meta_Domain.yaml) | 域名 | v2.5.8 | 561 |
| [Instagram_Domain.yaml](Instagram_Domain.yaml) | 域名 | v1.0.0 | 74 |
| [WhatsApp_Domain.yaml](WhatsApp_Domain.yaml) | 域名 | v1.0.0 | 9 |
| [Muse_Domain.yaml](Muse_Domain.yaml) | 域名 | v1.0.0 | 8 |
| [Meta_Process.yaml](Meta_Process.yaml) | 应用进程 | v1.0.2 | 13 |
| [Instagram_Process.yaml](Instagram_Process.yaml) | 应用进程 | v1.0.0 | 4 |
| [WhatsApp_Process.yaml](WhatsApp_Process.yaml) | 应用进程 | v1.0.0 | 2 |
| [Muse_Process.yaml](Muse_Process.yaml) | 应用进程 | v1.0.0 | 1 |
| [Meta_IP.yaml](Meta_IP.yaml) | IP | v2.5.7 | 123 |

## 接入（Mihomo rule-provider）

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
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Meta_Process,Meta
  - RULE-SET,Meta_Domain,Meta
  - RULE-SET,Meta_IP,Meta
```

Instagram、WhatsApp、Muse 单独分流时，把各自的 _Process 与 _Domain 两行按接入示例的顺序插在 Meta_Process 之前，落点改成各自的策略组即可（Muse 也可改指 AI 组）。

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

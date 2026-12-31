# Twitter

这一集是 X 的主场，Grok 是寄住在里面的客人。五份文件，65 条。主本是全量的：X / Twitter、t.co、xAI / Grok、Grok Build（原 Cursor）等服务，域名 28 条、进程 4 条、IP 20 条，主人的家当，一件不少。

客人另有一份自己的行李：Grok 按点名从主本里提了一份独立集，域名 10 条、进程 3 条，想送去 AI 组，改进程与域名两行落点即可（IP 层仍在主本，纯 IP 流量仍落主本组）。

Grok 与 X 同属一家、共用 Twitter ASN 宣告（AS63179 现名 XAI、持有人 Twitter Inc.）；不单独建 IP 集是设计选择，非无段可分。五份文件，65 条，都落到 Twitter 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Twitter_Domain.yaml](Twitter_Domain.yaml) | 28 | X 全线服务域名（全量主本） |
| [Grok_Domain.yaml](Grok_Domain.yaml) | 10 | Grok（xAI）独立集域名 |
| [Twitter_Process.yaml](Twitter_Process.yaml) | 4 | X 全量应用进程 |
| [Grok_Process.yaml](Grok_Process.yaml) | 3 | Grok 独立集进程 |
| [Twitter_IP.yaml](Twitter_IP.yaml) | 20 | X 自有 IP 地址段 |

## 无此层

Grok 缺的正是 IP 层。Grok 与 X 同属一家、共用 Twitter ASN 宣告（AS63179 现名 XAI、持有人 Twitter Inc.）；不单独建 IP 集是设计选择，非无段可分。

Grok 独立集只有域名与进程，纯 IP 随 Twitter 块。

Twitter_IP 20 条与现行宣告基本吻合，非逐条等同：104.244.41.0/24 现行无宣告，多条为宽于现行宣告细段的聚合（如 104.244.44.0/22、185.45.4.0/22）；IRR 聚合含已转手、未宣告段与 Cloudflare、Fastly 段，不整段补入，纯 IP 由四条 ASN 直达行兜底。

## 引用示例

五份文件若要全引，写法如下。独立集在前，主本在后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  Grok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Process.yaml
    path: ./ruleset/Grok_Process.yaml
    interval: 86400
    size-limit: 1000
  Grok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Grok_Domain.yaml
    path: ./ruleset/Grok_Domain.yaml
    interval: 86400
    size-limit: 1000
  Twitter_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Process.yaml
    path: ./ruleset/Twitter_Process.yaml
    interval: 86400
    size-limit: 1000
  Twitter_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_Domain.yaml
    path: ./ruleset/Twitter_Domain.yaml
    interval: 86400
    size-limit: 3000
  Twitter_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Twitter/Twitter_IP.yaml
    path: ./ruleset/Twitter_IP.yaml
    interval: 86400
    size-limit: 2000

rules:
  - RULE-SET,Grok_Process,Twitter
  - RULE-SET,Grok_Domain,Twitter
  - RULE-SET,Twitter_Process,Twitter
  - RULE-SET,Twitter_Domain,Twitter
  - RULE-SET,Twitter_IP,Twitter
  - IP-ASN,13414,Twitter,no-resolve
  - IP-ASN,35995,Twitter,no-resolve
  - IP-ASN,54888,Twitter,no-resolve
  - IP-ASN,63179,Twitter,no-resolve
```

</details>

这五份文件的 no-resolve 细节，根 README「手动接入」口径段有统一说法，如律例在册，照那段办。

## 注意

- Grok 是按点名单独立成集的，想把它送去 AI 组，改进程与域名两行规则的落点便是。
- 进程含 Grok Build（原 Cursor）桌面进程名 Cursor、Cursor.exe。
- 进程名单只有寥寥几条，生效办法在根 README「进程规则怎么生效」，find-process-mode 不要拨到 off 那一档。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

X 这一本合上，去 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 找下一本。

下一本是 [Github](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Github)：域名主本 64 条，装着代码托管与 API、容器镜像、企业云、状态页等全量服务，不含 *.github.io 租户站点，Copilot 还单有一份 15 条的独立集，同样可以改指 AI 组。

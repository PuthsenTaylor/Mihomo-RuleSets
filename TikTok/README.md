# TikTok

本集收录字节跳动海外服务，分两份文件：TikTok_Domain 收 TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico 等海外服务域名及字节全球共用基础设施，TikTok_Process 收 TikTok 各区域本体与 Lite、Pro 版、TikTok Studio、TikTok Shop Seller、CapCut 海外版、Lemon8 的应用进程。国内字节（抖音、今日头条、剪映、飞书国内版等）不在本集，归国内直连集，两边不混。

本集不单设 IP 集：TikTok 的投递走字节全球共用基础设施与共享 CDN，没有 TikTok 专属的 IP 宣告段可按服务拆分，IP 侧覆盖由配套配置中的 ASN 直达行与 GEOIP 兜底承担，IP 层经审计定性为「无此层」，不建文件。

命中本集的流量落 TikTok 策略组。

引用两份即可整集分流：引用顺序上进程集在前、域名集在后（进程集内的复合规则靠进程加域名双条件命中，与域名集同组、同向）。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。进程条目一律逐字全包名：字节系包名同属相近命名空间，严禁通配或前缀匹配，抖音等国内 App 的包名明确不在本集。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 域名 | v2.5.5 | 261 |
| [TikTok_Process.yaml](TikTok_Process.yaml) | 应用进程 | v1.0.0 | 11 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  TikTok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Process.yaml
    path: ./ruleset/TikTok_Process.yaml
    interval: 86400
  TikTok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Domain.yaml
    path: ./ruleset/TikTok_Domain.yaml
    interval: 86400
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,TikTok_Process,TikTok
  - RULE-SET,TikTok_Domain,TikTok
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

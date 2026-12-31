# TikTok

这一集守的是一条界线，全仓没有哪一本比它守得更严。TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico、Gauth、Dola、Trae 等字节跳动海外服务，及全球共用基础设施，252 条域名写在一份文件里，非仅 TikTok 本体；只分流 TikTok 本体者不能仅靠本集实现。

进程 10 条，收 TikTok 各区域版与 Lite、Pro 版、Studio、Shop Seller、CapCut 海外版、Lemon8 等。

两份文件，262 条，最后都归到 TikTok 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 252 | 字节海外服务域名及全球共用基础设施 |
| [TikTok_Process.yaml](TikTok_Process.yaml) | 10 | TikTok 系海外应用进程 |

## 无此层

IP 层不在这一集里建。纯 IP 靠配套配置里的 4 条 ASN 直达行把守（清单见根 README「手动接入」）；没有 GEOIP 行，未登记的纯 IP 落 MATCH。

这一集守域名与进程，地址那一关，另有人守。

## 引用示例

两份文件若要全引，写法如下。进程在前，域名在后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  TikTok_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Process.yaml
    path: ./ruleset/TikTok_Process.yaml
    interval: 86400
    size-limit: 2000
  TikTok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Domain.yaml
    path: ./ruleset/TikTok_Domain.yaml
    interval: 86400
    size-limit: 19000

rules:
  - RULE-SET,TikTok_Process,TikTok
  - RULE-SET,TikTok_Domain,TikTok
  - GEOSITE,tiktok,TikTok
  - IP-ASN,396986,TikTok,no-resolve
  - IP-ASN,138699,TikTok,no-resolve
  - IP-ASN,150436,TikTok,no-resolve
  - IP-ASN,11983,TikTok,no-resolve
```

</details>

这两份文件引用时 no-resolve 如何处理，根 README「手动接入」已有定论，如律例在册，照那段办。

## 注意

- **字节双侧全部包含**：全球共用根域在本集与 Domestic-Direct 双侧在册（已登记的 31 个共用根域为其中一部分），本集排在国内直连块之前先匹配，任意子域先命中 TikTok 走代理、不直连。
- 国内专属域名不在本集、落后面的国内直连。顺序是命门，国内直连块写到本集前面则防漏失效。
- 保证范围止于已登记根域、GEOSITE,tiktok 与 4 条 ASN 直达行：未登记的新域名、共享 CDN 与云厂商 ASN 的纯 IP 不在保证内，落点由 MATCH 与其余规则决定；MATCH 须落代理组。
- 经共享 CDN、云、合作方 ASN 投递且无域名可辨的纯 IP 落 MATCH 走代理；若其地址被 GEOIP,CN 判为国内，存在直连残余风险，此为已知边界，不以 GEOIP,tiktok（无此类别）或云整段补。
- 进程名单不设复合规则：TikTok 本体进程整应用进本集，pstatp.com 等共用根域靠域名整段接住，两路各自独立；iOS 无进程靠域名整段与 ASN 直达行。
- 进程集的生效条件见根 README「进程规则怎么生效」，find-process-mode 切勿设成 off。
- iOS 上进程层整层静默失效，本集无 IP 层，只引域名层并连同 GEOSITE,tiktok 与 4 条 ASN 直达行一起抄（见根 README「iOS 怎么引」）。

这一集责任最重，翻完回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)。

下一本是 [Spotify](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Spotify)，气氛为之一轻：三份文件只有 40 条，域名 31 条、进程 8 条，IP 名单只有 1 条单点。

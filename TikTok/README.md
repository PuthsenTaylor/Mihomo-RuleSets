# TikTok

这一集守的是一条界线，全仓没有哪一本比它守得更严。TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico 等字节跳动海外服务，及全球共用基础设施，270 条域名写在一份文件里，宁可整段全抓，也不许有一条漏去直连。进程 11 条，收 TikTok 各区域版与 Lite、Pro 版、Studio、Shop Seller、CapCut 海外版、Lemon8 等。它的规矩只有一条：过界的东西，一件也不能放过去。两份文件，281 条，最后都归到 TikTok 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 270 | 字节海外服务域名及全球共用基础设施 |
| [TikTok_Process.yaml](TikTok_Process.yaml) | 11 | TikTok 系海外应用进程 |

## 无此层

IP 层不在这一集里建。它的海外流量不靠这一集的地址段接应，而是靠配套配置里的 ASN 直达行与 GEOIP 在后面把守。这一集守域名与进程，地址那一关，另有人守。

## 引用示例

两份文件若要全引，写法如下。进程在前，域名在后，是分流的先后，照抄即可。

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
```

这两份文件引用时 no-resolve 如何处理，根 README「手动接入」已有定论，如律例在册，照那段办。

## 注意

- 与 DD 共用的根域，两边都写：这一集先用区域限定与精确条目挑走海外的份，剩下的国内份，才轮到 DD 的整段接住。顺序就是分工本身，前后不可颠倒。
- 进程名单的收尾藏着一条 AND 复合规则，只认 TikTok 本体进程访问 pstatp.com 这一种组合；iOS 无进程，这条失效，pstatp.com 的 TikTok 子域靠域名集里的精确条目与 -mus.pstatp.com 窄关键词先命中，整段后缀仍归国内直连，纯 IP 靠 ASN 直达行。进程集的生效条件见根 README「进程规则怎么生效」，find-process-mode 切勿设成 off。

这一集责任最重，翻完回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)。下一本是 [Spotify](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Spotify)，气氛为之一轻：三份文件只有 43 条，域名 33 条、进程 6 条，IP 名单更是只有 4 条全球地址段。

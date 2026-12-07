# TikTok

全仓防漏等级最高的一本。TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico 等字节跳动海外服务及全球共用基础设施，265 条域名宁可整段全抓，也不许有一条漏去直连；进程 11 条，收 TikTok 各区域版与 Lite、Pro 版、Studio、Shop Seller、CapCut 海外版、Lemon8 等。IP 层不在这本里建，海外流量靠配套配置的 ASN 直达行与 GEOIP 在后面接应。两份文件，276 条，都落到 TikTok 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 265 | 字节海外服务域名及全球共用基础设施 |
| [TikTok_Process.yaml](TikTok_Process.yaml) | 11 | TikTok 系海外应用进程 |

## 无此层

IP 层不在这本里建：它的海外流量靠配套配置的 ASN 直达行与 GEOIP 在后面接应。

## 引用示例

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

rules:
  - RULE-SET,TikTok_Process,TikTok
  - RULE-SET,TikTok_Domain,TikTok
```

TikTok 两份文件引用时 no-resolve 如何处理，根 README「手动接入」已有定论。

## 注意

- 与 DD 共用的根域两边都写：这本先用区域限定与精确条目挑走海外份，剩下的国内份才轮到 DD 的整段接住，顺序就是分工本身。
- 进程名单收尾藏着一条 AND 复合规则，只认 TikTok 本体进程访问 pstatp.com 这一种组合；进程集的生效条件见根 README「进程规则怎么生效」，find-process-mode 切勿设成 off。

TikTok 这本责任最重，看完回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)。下一本是 [Spotify](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Spotify) — 三份文件只有 43 条，IP 名单更是只有 4 条全球地址段。

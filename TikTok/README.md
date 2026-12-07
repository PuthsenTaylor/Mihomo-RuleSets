# TikTok

全仓防漏等级最高的一本：TikTok 系列宁可整段全抓，也不许有一条漏去直连。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 263 | 字节海外服务域名及全球共用基础设施 |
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

TikTok 这本责任最重，看完回 [仓库总目录](../README.md)。

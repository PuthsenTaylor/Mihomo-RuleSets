# TikTok

字节跳动海外服务集，命中落 TikTok 组；国内字节归 DD 集，两边不混。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 263 | 字节海外服务域名及全球共用基础设施 |
| [TikTok_Process.yaml](TikTok_Process.yaml) | 11 | TikTok 系海外应用进程 |

## 无此层

不设 IP 集：IP 覆盖由配套配置的 ASN 直达行与 GEOIP 兜底承担。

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

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 进程集末尾有一条 AND 复合规则：仅 TikTok 本体进程访问 pstatp.com 时命中。
- 进程条目一律全包名、无通配；生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

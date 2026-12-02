# TikTok

TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico 等字节跳动海外服务及全球共用基础设施。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [TikTok_Domain.yaml](TikTok_Domain.yaml) | 域名 | v2.5.3 | 265 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  TikTok_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/TikTok/TikTok_Domain.yaml
    path: ./ruleset/TikTok_Domain.yaml
    interval: 86400
```

返回 [仓库总目录](../README.md)。

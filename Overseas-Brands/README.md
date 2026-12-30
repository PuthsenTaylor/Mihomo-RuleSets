# Overseas-Brands

国内厂商的独立海外品牌，指向代理。品牌在海外独立运营、独立品牌，就不随国内母体直连——这是分流理念「独立海外品牌走代理」在字节之外的落地。引用时整块排在 Domestic-Direct 之前先匹配：与国内侧同名在册的条目（kwai.net、trip.com、bilibili.tv、biliintl.com、biliintl.co、wetv.vip、wetvinfo.com、iq.com，及被 qq.com 后缀覆盖的 wetv.qq.com、被 tripcdn.com 后缀覆盖的 7 个具名主机）重合属设计内，海外块在前定走向；排反则这些品牌落直连。

| 文件 | 条数 | 内容 |
| --- | --- | --- |
| [Overseas-Brands_Domain.yaml](Overseas-Brands_Domain.yaml) | 35 | Temu、AliExpress、Lazada、Poizon、Kwai、Trip.com、Bilibili 海外、WeTV、iQIYI International、Keeta、Joybuy、Shein 的品牌域与证据闭环的具名主机 |

无进程层：海外品牌安卓包名未逐个经商店实证（仅 Kwai 有据），不凭印象收。无 IP 层：这些品牌跑在共享云与 CDN 上，无自有宣告段可收，纯 IP 靠域名层与 MATCH 代理兜底。共用 CDN 根域（alicdn.com、kwaicdn.com、tripcdn.com 等）不整包收——整包排在国内直连之前会把国内流量一并抓去代理；只收证据闭环的品牌域与具名主机，基础设施缺口具名挂起在 MAINTENANCE 内容 10。

```yaml
rule-providers:
  Overseas-Brands_Domain:
    type: http
    behavior: classical
    format: yaml
    url: "https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Overseas-Brands/Overseas-Brands_Domain.yaml"
    path: ./ruleset/Overseas-Brands_Domain.yaml
    interval: 86400
    size-limit: 10000
rules:
  - RULE-SET,Overseas-Brands_Domain,<代理组>
```

下一集是 [Domestic-Direct](../Domestic-Direct/)：海外品牌先在这里分出去，国内主流随后直连，顺序不可交换。

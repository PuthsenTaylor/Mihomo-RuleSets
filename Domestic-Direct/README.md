# Domestic-Direct

这是最后一集，也是一把伞。它是全仓体量最大的一集：三份文件，3,283 条，全指向 DIRECT。

伞下罩着的，是腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、小米等国内主流厂商及点名服务，域名 3,126 条，在同一把伞下整厂直连；国内厂商海外面随伞直连，字节海外专属除外；字节共用根域双侧在册，本集这一份被排在前面的 TikTok 集遮蔽、永不先命中，属设计内重合，顺序先海外后国内；币安、OKX、Gate、Bybit 为用户点名直连例外。

进程 154 条，以国内头部应用的包名级精确名为主，另含 Binance.exe、OKX.exe 两条 Windows 进程名，按整应用直连；IP 3 条，是爱奇艺 AS133865 宣告空间内的三段子集（未按全宣告重生成），阿里云、腾讯云租户空间不收。

只是伞不是谁都能进的。进这把伞的门槛只有两条：被点过名，或者是应用商店分类榜单的头部；榜外的长尾，一概不收。三份文件，3,283 条，伞外是别人的世界，伞下条条都是回家的路。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Domestic-Direct_Domain.yaml](Domestic-Direct_Domain.yaml) | 3,126 | 国内厂商与服务域名 |
| [Domestic-Direct_Process.yaml](Domestic-Direct_Process.yaml) | 154 | 国内头部应用进程 |
| [Domestic-Direct_IP.yaml](Domestic-Direct_IP.yaml) | 3 | 爱奇艺 AS133865 宣告空间三段子集（非云租户） |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，这顺序不是排版的讲究，而是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  Domestic-Direct_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Process.yaml
    path: ./ruleset/Domestic-Direct_Process.yaml
    interval: 86400
    size-limit: 12000
  Domestic-Direct_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Domain.yaml
    path: ./ruleset/Domestic-Direct_Domain.yaml
    interval: 86400
    size-limit: 191000
  Domestic-Direct_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_IP.yaml
    path: ./ruleset/Domestic-Direct_IP.yaml
    interval: 86400
    size-limit: 1000

rules:
  - RULE-SET,Domestic-Direct_Process,DIRECT
  - RULE-SET,Domestic-Direct_Domain,DIRECT
  - RULE-SET,Domestic-Direct_IP,DIRECT
  - GEOSITE,cn,DIRECT
  - GEOIP,CN,DIRECT,no-resolve
```

</details>

本集 IP 文件带不带 no-resolve，同样受根 README「手动接入」那段口径约束，如律例在册，照那段办。

## 注意

- 进这本的门槛只有两条：被点过名，或者是应用商店分类榜单的头部。榜外的长尾一律不收，它们自有 GEOSITE,cn 与 GEOIP,CN 在后面兜底直连，伞下不收的，另有屋檐接着。
- 存量例外登记：交易所四家（币安、OKX、Gate、Bybit，含 Binance.exe、OKX.exe 进程）与国内主要银行为点名专套，gov.cn 整段为实证保留，均不按分类榜头部口径新增同类。
- 本名单为国内头部精选（点名服务与各分类榜单头部），非全覆盖；未收的国内应用流量由 GEOSITE,cn、GEOIP,CN 兜底直连。
- 币安、OKX、Gate 交易所客户端整进程直连是有意设计，不代表其为国内服务；不认同此走向者引用前自行剔除这 7 条。
- Bybit 只有域名专套，进程层未在册。
- 交易所 IP 若在云上，不以云段、云 ASN 接。
- IPv6 国内面靠 GEOIP,CN，厂商海外 IPv6 纯 IP 为已知漏面，不以云 IPv6 段补。
- dd-prune-2026-12-06/ 为 2026-12-06 瘦身审计档案（历史快照，含维护者本地路径记录），数字不得当现行数读。
- 进程名单按整应用直连设计，154 条以包名级精确名为主，另含 Binance.exe、OKX.exe 两条 Windows 进程名。
- 启用前先读根 README「进程规则怎么生效」，find-process-mode 不能是 off。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

十四集到此翻完。合上这最后一本，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，还能看见其余十三本。

想从头再看，第一本是 [LAN](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/LAN)：只有两份文件，171 条，域名 146 条、地址段 25 条，全指向 DIRECT。

它守的是家门口，不问来者是谁，只问要去哪里。

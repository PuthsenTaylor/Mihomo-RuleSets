# Domestic-Direct

这是最后一集，也是一把伞。它是全仓体量第二大的一集：三份文件，3,240 条，全指向 DIRECT。伞下罩着的，是腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、小米等国内主流厂商及点名服务，域名 2,997 条，在同一把伞下整厂直连，独立海外品牌除外，字节共用基础设施根域亦除外——那一批整段归 TikTok 集走代理；进程 144 条，以国内头部应用的包名级精确名为主，另含 Binance.exe、OKX.exe 两条 Windows 进程名，按整应用直连；IP 99 条，是名单内厂商的地址段。只是伞不是谁都能进的。进这把伞的门槛只有两条：被点过名，或者是应用商店分类榜单的头部；榜外的长尾，一概不收。三份文件，3,240 条，伞外是别人的世界，伞下条条都是回家的路。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Domestic-Direct_Domain.yaml](Domestic-Direct_Domain.yaml) | 2,997 | 国内厂商与服务域名 |
| [Domestic-Direct_Process.yaml](Domestic-Direct_Process.yaml) | 144 | 国内头部应用进程 |
| [Domestic-Direct_IP.yaml](Domestic-Direct_IP.yaml) | 99 | 国内厂商源 IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，这顺序不是排版的讲究，而是分流的先后，照抄即可。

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
    size-limit: 6000

rules:
  - RULE-SET,Domestic-Direct_Process,DIRECT
  - RULE-SET,Domestic-Direct_Domain,DIRECT
  - RULE-SET,Domestic-Direct_IP,DIRECT
```

本集 IP 文件带不带 no-resolve，同样受根 README「手动接入」那段口径约束，如律例在册，照那段办。

## 注意

- 进这本的门槛只有两条：被点过名，或者是应用商店分类榜单的头部。榜外的长尾一律不收，它们自有 GEOSITE,cn 与 GEOIP,CN 在后面兜底直连，伞下不收的，另有屋檐接着。
- 进程名单按整应用直连设计，144 条以包名级精确名为主，另含 Binance.exe、OKX.exe 两条 Windows 进程名。启用前先读根 README「进程规则怎么生效」，find-process-mode 不能是 off。

十四集到此翻完。合上这最后一本，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，还能看见其余十三本。想从头再看，第一本是 [LAN](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/LAN)：只有两份文件，182 条，域名 153 条、地址段 29 条，全指向 DIRECT。它守的是家门口，不问来者是谁，只问要去哪里。

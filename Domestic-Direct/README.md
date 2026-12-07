# Domestic-Direct

全仓体量第二大的直连集，一把伞罩住国内主流。腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、小米等国内主流厂商及点名服务，域名 3,029 条在同一把伞下整厂直连，独立海外品牌除外；进程 144 条，是国内头部应用的包名级精确名，按整应用直连；IP 99 条，是名单内厂商的地址段。进这把伞的门槛只有两条：被点过名，或者是应用商店分类榜单的头部，长尾不收。三份文件，3,272 条，全指向 DIRECT。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Domestic-Direct_Domain.yaml](Domestic-Direct_Domain.yaml) | 3,029 | 国内厂商与服务域名 |
| [Domestic-Direct_Process.yaml](Domestic-Direct_Process.yaml) | 144 | 国内头部应用进程 |
| [Domestic-Direct_IP.yaml](Domestic-Direct_IP.yaml) | 99 | 国内厂商源 IP 地址段 |

## 引用示例

```yaml
rule-providers:
  Domestic-Direct_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Process.yaml
    path: ./ruleset/Domestic-Direct_Process.yaml
    interval: 86400
  Domestic-Direct_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Domain.yaml
    path: ./ruleset/Domestic-Direct_Domain.yaml
    interval: 86400
  Domestic-Direct_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_IP.yaml
    path: ./ruleset/Domestic-Direct_IP.yaml
    interval: 86400

rules:
  - RULE-SET,Domestic-Direct_Process,DIRECT
  - RULE-SET,Domestic-Direct_Domain,DIRECT
  - RULE-SET,Domestic-Direct_IP,DIRECT
```

DD 的 IP 文件同样受根 README「手动接入」那段 no-resolve 口径约束，照那段配。

## 注意

- 进这本的门槛只有两条：被点过名，或者是应用商店分类榜单的头部；榜外的长尾一律不收，靠 GEOSITE,cn 与 GEOIP,CN 在后面兜底直连。
- 进程名单按整应用直连设计，144 条全是包名级精确名；启用前先读根 README「进程规则怎么生效」，并保证 find-process-mode 不为 off。

直连集交代完毕，[仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 里还有十三本等着挑。十四本到此翻完 — 想从头再看，[LAN](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/LAN) 就在第一本。

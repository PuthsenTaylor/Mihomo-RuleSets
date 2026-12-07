# LAN

这一集不问来路，只问去向。不管哪个应用发起，只要去向是本地域名或本地地址段，就在这里被直连接住。域名 153 条，收的是局域网本地域名、路由器管理域名、本地服务发现与反向解析域名；地址段 29 条，从私有、保留、环回、链路本地，到组播、共享地址空间与文档示例段。两份文件，182 条，全指向 DIRECT。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [LAN_Domain.yaml](LAN_Domain.yaml) | 153 | 本地域名、路由器管理域名与反查域名 |
| [LAN_IP.yaml](LAN_IP.yaml) | 29 | 私有、保留、环回、链路本地等 IP 地址段 |

## 无此层

进程层与这本无缘：它的判定只看来访地址、不看来访者是谁，所以从不建进程集。

## 引用示例

```yaml
rule-providers:
  LAN_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_Domain.yaml
    path: ./ruleset/LAN_Domain.yaml
    interval: 86400
  LAN_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_IP.yaml
    path: ./ruleset/LAN_IP.yaml
    interval: 86400

rules:
  - RULE-SET,LAN_Domain,DIRECT
  - RULE-SET,LAN_IP,DIRECT
```

LAN 两份文件怎么配 no-resolve，去根 README「手动接入」查那段口径说明。

## 注意

- 地址名单里除了私有段，还整段收了组播、保留、文档示例等特殊段——它们按定义就不该出公网，留在直连侧最稳妥。

本地这一本交代完，[仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 是其余十三本的入口。看完本地，要不要去看看 [Google](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Google)？那一集九份文件、7,950 条，占了全仓一半还多。

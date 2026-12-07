# LAN

唯一按目的地定义的集：不管哪个应用发起，只要去向是本地域名或本地地址段，就在这里被直连接住。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [LAN_Domain.yaml](LAN_Domain.yaml) | 144 | 本地域名、路由器管理域名与反查域名 |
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

本地这一本交代完，[仓库总目录](../README.md) 是其余十三本的入口。

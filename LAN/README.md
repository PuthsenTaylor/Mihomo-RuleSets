# LAN

本地网络集：本地域名与私有、保留等本地 IP 地址段，命中走直连。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [LAN_Domain.yaml](LAN_Domain.yaml) | 144 | 本地域名、路由器管理域名与反查域名 |
| [LAN_IP.yaml](LAN_IP.yaml) | 29 | 私有、保留、环回、链路本地等 IP 地址段 |

## 无此层

不设进程集：本集按目的地命中，与发起应用无关。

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

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

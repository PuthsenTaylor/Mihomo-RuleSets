# LAN

这一集守的是家门口。它从不问来者是谁，只问要去哪里。两份文件，182 条，去向只要落在本地，就在这里被留下，不再送往外面的世界。域名 153 条，收的是局域网本地域名、路由器管理域名、本地服务发现与反向解析域名，都是院子以内的名字。地址段 29 条，从私有、保留、环回、链路本地，到组播、共享地址空间与文档示例段，都是地图上不该出现在远方的地址。这一集没有别的去处，182 条全部指向 DIRECT，如人回家，不必通报姓名，抬脚就进门。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [LAN_Domain.yaml](LAN_Domain.yaml) | 153 | 本地域名、路由器管理域名与反查域名 |
| [LAN_IP.yaml](LAN_IP.yaml) | 29 | 私有、保留、环回、链路本地等 IP 地址段 |

## 无此层

进程层与这一集无缘。守门的人只看来客要去哪里，从不查来客的身份，判定只认去向，不认来人，所以这一集从不建进程集。

## 引用示例

两份文件全引的写法如下。域名在前，地址段在后，是分流的先后，照抄即可。

```yaml
rule-providers:
  LAN_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_Domain.yaml
    path: ./ruleset/LAN_Domain.yaml
    interval: 86400
    size-limit: 12000
  LAN_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/LAN/LAN_IP.yaml
    path: ./ruleset/LAN_IP.yaml
    interval: 86400
    size-limit: 2000

rules:
  - RULE-SET,LAN_Domain,DIRECT
  - RULE-SET,LAN_IP,DIRECT
```

这两份文件配不配 no-resolve，根 README「手动接入」的口径段里写得明白，如律例在册，照那段办。

## 注意

- 地址名单里除了私有段，还整段收了组播、保留、文档示例等特殊段。它们按定义就不该出现在公网上，如夜里不该出门的人，留在直连这一侧，最稳妥。
- 域名名单含 home 整段后缀：.home 未被委托为公网顶级域，公网上没有这个后缀的站点，它抓的只是局域网设备自报的 *.home 主机名。

本地这一集交代完了。回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，是其余十三集的入口。出了这道门，下一本是 [Google](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Google)：九份文件，7,971 条，占了全仓的一半还多。那是一片海。

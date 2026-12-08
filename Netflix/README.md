# Netflix

这一集是倒着长的。挂在名下的域名只有 33 条，Netflix、Fast.com 等入口，一眼可以数尽；进程更少，只有 3 条，是安卓与安卓电视客户端与 Fast.com 测速的应用进程。然而这薄薄的名册背后，压着 1,121 条 IP 地址段。奈飞的投递流量大多不走这些有名有姓的门，它们在暗处往来，只剩下地址可以追寻。于是这一集的分量几乎全在 IP 那一份里：域名管的是本体与测速那几个入口，地址段管的才是它真正的往来。三份文件，1,157 条，最后都归到 Netflix 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Netflix_Domain.yaml](Netflix_Domain.yaml) | 33 | Netflix、Fast.com 等服务域名 |
| [Netflix_Process.yaml](Netflix_Process.yaml) | 3 | 奈飞全线应用进程 |
| [Netflix_IP.yaml](Netflix_IP.yaml) | 1,121 | 奈飞全球 IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

```yaml
rule-providers:
  Netflix_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Process.yaml
    path: ./ruleset/Netflix_Process.yaml
    interval: 86400
    size-limit: 1000
  Netflix_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Domain.yaml
    path: ./ruleset/Netflix_Domain.yaml
    interval: 86400
    size-limit: 3000
  Netflix_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_IP.yaml
    path: ./ruleset/Netflix_IP.yaml
    interval: 86400
    size-limit: 63000

rules:
  - RULE-SET,Netflix_Process,Netflix
  - RULE-SET,Netflix_Domain,Netflix
  - RULE-SET,Netflix_IP,Netflix
```

这一集的主角是 IP 那一份，它的 no-resolve 配法，根 README「手动接入」的口径段里写得明白，如律例在册，照那段办。

## 注意

- 奈飞的投递流量大多只剩 IP 可抓，所以这本靠地址段干活，域名名单只管本体与测速站那几个入口，分量的轻重，不可看错。
- 那仅有的 3 条进程条目要生效，须照根 README「进程规则怎么生效」备好前置，find-process-mode 不要落在 off。

这一本虽薄，翻完回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，还有更多集可选。下一本是 [Disney](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Disney)：那不是一家，是一整个家族。218 条域名平铺在一份里，Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理全在其中，而它连一份 IP 名单都没有。

# Netflix

这一集是倒着长的。

挂在名下的域名只有 33 条，Netflix、Fast.com 等入口，一眼可以数尽；进程更少，只有 3 条，是安卓与安卓电视客户端与 Fast.com 测速的应用进程。

IP 名单 23 条，只收自有 ASN 宣告段。奈飞在 AWS 上的服务面靠域名层，纯 IP 漏到 MATCH，不以 AWS 租户段补。

域名管本体与测速入口，地址段管自有宣告的往来。三份文件，59 条，最后都归到 Netflix 组。含 Fast.com 与 Netflix 自有基础设施域名。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Netflix_Domain.yaml](Netflix_Domain.yaml) | 33 | Netflix、Fast.com 等服务域名 |
| [Netflix_Process.yaml](Netflix_Process.yaml) | 3 | 奈飞安卓与安卓电视应用进程（桌面靠域名层） |
| [Netflix_IP.yaml](Netflix_IP.yaml) | 23 | 奈飞自有 ASN 宣告 IP 地址段 |

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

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
    size-limit: 2000

rules:
  - RULE-SET,Netflix_Process,Netflix
  - RULE-SET,Netflix_Domain,Netflix
  - RULE-SET,Netflix_IP,Netflix
  - IP-ASN,2906,Netflix,no-resolve
  - IP-ASN,40027,Netflix,no-resolve
  - IP-ASN,55095,Netflix,no-resolve
```

</details>

这一集的主角是 IP 那一份，它的 no-resolve 配法，根 README「手动接入」的口径段里写得明白，如律例在册，照那段办。

## 注意

- 只收自有 ASN 宣告段；AWS 上的服务面靠域名层，纯 IP 漏到 MATCH，不以 AWS 租户段补。
- 桌面端靠域名与 IP 层。
- Netflix 五条 DOMAIN-KEYWORD 为基础设施窄串例外，捕获面为任意含该子串的主机名；不得扩展为品牌关键词。
- 那仅有的 3 条进程条目要生效，须照根 README「进程规则怎么生效」备好前置，find-process-mode 不要落在 off。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

这一本虽薄，翻完回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，还有更多集可选。

下一本是 [Disney](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Disney)：那不是一家，是一整个家族。237 条域名平铺在一份里，Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理全在其中，IP 名单 55 条。

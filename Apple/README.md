# Apple

如果说谷歌是一片海，苹果就是一块地，有墙，有界，寸土都登记在同一个名下。这一集只有三份文件，896 条。域名 856 条，iCloud、App Store、Apple Music、Apple TV、Beats 等全线服务都在墙内，自成一个世界，不与外人混居。

进程 21 条，一份名单管三个平台：Android 的包名、macOS 与 Windows 的进程名并排写着，像同一户人家的三种口音。

IP 最耐人寻味，只有 19 条。其中一条，是整个 17.0.0.0/8，一千六百多万个地址，整段登记在苹果名下，一张地契，圈起一整块领地；另有 Apple Distribution International AS31128 的现行宣告九段，是墙外新登记的九块飞地。所以这一集的 IP 不必多，19 条就够了：地是整块的，界碑自然稀少。

三份文件，896 条，最后都归到 Apple 组。含中国区端点，随厂商生态归本集，不按地域拆分；含官方防御注册域名，防御注册不等于现行服务入口。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Apple_Domain.yaml](Apple_Domain.yaml) | 856 | 苹果全线服务域名 |
| [Apple_Process.yaml](Apple_Process.yaml) | 21 | 苹果应用进程（安卓包名与桌面进程名） |
| [Apple_IP.yaml](Apple_IP.yaml) | 19 | 苹果自有 IP 地址段（含 17.0.0.0/8 与 AS31128 宣告段） |

## 引用示例

三份文件全引的写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  Apple_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Process.yaml
    path: ./ruleset/Apple_Process.yaml
    interval: 86400
    size-limit: 2000
  Apple_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Domain.yaml
    path: ./ruleset/Apple_Domain.yaml
    interval: 86400
    size-limit: 60000
  Apple_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_IP.yaml
    path: ./ruleset/Apple_IP.yaml
    interval: 86400
    size-limit: 1000

rules:
  - RULE-SET,Apple_Process,Apple
  - RULE-SET,Apple_Domain,Apple
  - RULE-SET,Apple_IP,Apple
  - IP-ASN,714,Apple,no-resolve
  - IP-ASN,6185,Apple,no-resolve
  - IP-ASN,31128,Apple,no-resolve
```

</details>

no-resolve 口径见根 README「手动接入」，进程生效见「进程规则怎么生效」，iOS 引法见「iOS 怎么引」，如律例在册，照那段办。

## 注意

- macOS 的 Music、TV 进程名过通用、会误捞同名程序，故不收；该两服务的 macOS 流量靠域名层接住，Windows 端则有 AppleMusic.exe、AppleTV.exe 两条专名。
- 共享 CDN 面不收、靠域名层。

从这块有墙的地里出来，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 看看全貌。

下一本是 [Netflix](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Netflix)，又是一种活法，还收着 Fast.com 的测速。

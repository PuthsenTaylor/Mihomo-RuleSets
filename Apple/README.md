# Apple

如果说谷歌是一片海，苹果就是一块地，有墙，有界，寸土都登记在同一个名下。这一集只有三份文件，887 条。域名 856 条，iCloud、App Store、Apple Music、Apple TV、Beats 等全线服务都在墙内，自成一个世界，不与外人混居。

进程 21 条，一份名单管三个平台：Android 的包名、macOS 与 Windows 的进程名并排写着，像同一户人家的三种口音。

IP 最耐人寻味，只有 10 条。其中一条，是整个 17.0.0.0/8，一千六百多万个地址，整段登记在苹果名下，一张地契，圈起一整块领地。所以这一集的 IP 不必多，10 条就够了：地是整块的，界碑自然稀少。

三份文件，887 条，最后都归到 Apple 组。含中国区端点，随厂商生态归本集，不按地域拆分；含官方防御注册域名，防御注册不等于现行服务入口。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Apple_Domain.yaml](Apple_Domain.yaml) | 856 | 苹果全线服务域名 |
| [Apple_Process.yaml](Apple_Process.yaml) | 21 | 苹果应用进程（安卓包名与桌面进程名） |
| [Apple_IP.yaml](Apple_IP.yaml) | 10 | 苹果自有 IP 地址段（含 17.0.0.0/8） |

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
```

</details>

本集 IP 文件配不配 no-resolve，根 README「手动接入」的口径段里写得明白，如律例在册，照那段办。

## 注意

- IP 名单里躺着整个 17.0.0.0/8。那是苹果登记在自己名下的整段地址，一张地契圈起来的地，所以整段收录，不逐段拆分，拆了反而失了真。
- 进程名单一份管三端：Android 包名、macOS 与 Windows 进程名并排收着。
- macOS 的 Music、TV 进程名过通用、会误捞同名程序，故不收；该两服务的 macOS 流量靠域名层接住，Windows 端则有 AppleMusic.exe、AppleTV.exe 两条专名。
- 共享 CDN 面不收、靠域名层。生效的前提写在根 README「进程规则怎么生效」，find-process-mode 不能停在 off 那一档。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

从这块有墙的地里出来，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 看看全貌。

下一本是 [Netflix](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Netflix)，又是一种活法：域名只有 33 条，IP 23 条，还收着 Fast.com 的测速。

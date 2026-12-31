# Disney

这一集装的不是一家，是一整个家族。Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理，姓氏不同，来历各异，如今都写在同一本名册上：237 条域名，平铺在一份文件里，谁也不单独立册。

进程只有 5 条，都是安卓包名，是这个家族在应用那一层的五个名字。IP 名单 55 条，是自有流媒体 ASN 宣告段。

含上海、香港、东京迪士尼度假区域名，东京为 Oriental Land 运营的品牌家族面；含官方防御注册与历史持有域名，防御注册不等于现行服务入口。不含 Reliance 控股 JioStar 运营的 Hotstar 与 JioHotstar、已停运 Star+、HJ Holdings 运营的 Hulu Japan 及授权第三方服务。三份文件，297 条，最后都归到 Disney 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Disney_Domain.yaml](Disney_Domain.yaml) | 237 | 迪士尼家族服务域名 |
| [Disney_Process.yaml](Disney_Process.yaml) | 5 | 迪士尼家族应用进程 |
| [Disney_IP.yaml](Disney_IP.yaml) | 55 | 迪士尼自有流媒体 ASN 宣告 IP 地址段 |

自有流媒体 ASN 宣告段在此；投递另借共享 CDN，CDN 段不收、靠域名层。

## 引用示例

三份文件若要全引，写法如下。进程在前，域名次之，IP 殿后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  Disney_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Process.yaml
    path: ./ruleset/Disney_Process.yaml
    interval: 86400
    size-limit: 1000
  Disney_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Domain.yaml
    path: ./ruleset/Disney_Domain.yaml
    interval: 86400
    size-limit: 16000
  Disney_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_IP.yaml
    path: ./ruleset/Disney_IP.yaml
    interval: 86400
    size-limit: 4000

rules:
  - RULE-SET,Disney_Process,Disney
  - RULE-SET,Disney_Domain,Disney
  - RULE-SET,Disney_IP,Disney
  - IP-ASN,11251,Disney,no-resolve
  - IP-ASN,22604,Disney,no-resolve
  - IP-ASN,23344,Disney,no-resolve
  - IP-ASN,23286,Disney,no-resolve
  - IP-ASN,398849,Disney,no-resolve
  - IP-ASN,400805,Disney,no-resolve
```

</details>

这三份文件引用时 no-resolve 怎么处理，根 README「手动接入」已经定好口径，如律例在册，照那段办。

## 注意

- 家族里没有谁值得单拆独立集，237 条域名平铺一本，就是这本的用法：一家人，不分册。
- 进程层只含所列 Android 包名，ESPN TV 与桌面端靠域名层。
- 那 5 条进程条目要干活，须去根 README「进程规则怎么生效」确认前置条件，别让 find-process-mode 停在 off。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

迪士尼这一本翻完，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)。

下一本是 [Emby](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Emby)，与这个大家族恰成对照：全仓最小的一集，两份文件一共只有 14 条，只收官方与点名例外的薄册子，Infuse、VidHub 等客户端工具的官方域名也在内。

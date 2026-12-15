# Disney

这一集装的不是一家，是一整个家族。Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理，姓氏不同，来历各异，如今都写在同一本名册上：238 条域名，平铺在一份文件里，谁也不单独立册。进程只有 5 条，都是安卓包名，是这个家族在应用那一层的五个名字。这个家族什么都不缺，独独缺一样东西：它没有自己的 IP 名单。两份文件，243 条，最后都归到 Disney 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Disney_Domain.yaml](Disney_Domain.yaml) | 238 | 迪士尼家族服务域名 |
| [Disney_Process.yaml](Disney_Process.yaml) | 5 | 迪士尼家族应用进程 |

## 无此层

IP 层在这一集缺席。家族的投递大量借共享 CDN 完成，如往来都借别人的路，拿不出自有宣告段。硬凑地址段，只会把邻居误认作自家人，所以这一层宁可空着。

## 引用示例

两份文件若要全引，写法如下。进程在前，域名在后，是分流的先后，照抄即可。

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

rules:
  - RULE-SET,Disney_Process,Disney
  - RULE-SET,Disney_Domain,Disney
```

这两份文件引用时 no-resolve 怎么处理，根 README「手动接入」已经定好口径，如律例在册，照那段办。

## 注意

- 家族里没有谁值得单拆独立集，238 条域名平铺一本，就是这本的用法：一家人，不分册。
- 那 5 条进程条目要干活，须去根 README「进程规则怎么生效」确认前置条件，别让 find-process-mode 停在 off。

迪士尼这一本翻完，回 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)。下一本是 [Emby](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Emby)，与这个大家族恰成对照：全仓最小的一集，两份文件一共只有 17 条，只收官方与 Flow UHD 例外，Infuse、VidHub 等客户端工具的官方域名也在内。那是一本写各家自建服务器的薄册子。

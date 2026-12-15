# Emby

这一集是全仓最小的一本，两份文件，17 条。它守的门面很窄，只认官方。域名只有 10 条，只收 Emby 官方域名、Flow UHD 点名例外，与 Infuse、VidHub、Forward、Fileball、AfuseKt 等客户端工具的官方域名；第三方公共服与自建服不收——那些服务器散落在各处，地址随主人而变，不在本集名册之内。真正的分流主力是 7 条进程，Emby 官方应用与服务器进程，及 VidHub、FinFlow、AfuseKt 等第三方客户端，都在其中。认地址只认官方名册，认不出地址的时候，就认人，这是这一集的办法。两份文件，17 条，最后都归到 Emby 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Emby_Domain.yaml](Emby_Domain.yaml) | 10 | Emby 官方、Flow UHD 例外与客户端工具官方域名 |
| [Emby_Process.yaml](Emby_Process.yaml) | 7 | Emby 官方与第三方客户端应用进程 |

## 无此层

IP 层在这一集天然缺席。服务器是各家自建的，地址随人而变，官方给不出可收的地址段。没有固定门牌的人家，自然编不出地址的名册。

## 引用示例

两份文件若要全引，写法如下。进程在前，域名在后，是分流的先后，照抄即可。

```yaml
rule-providers:
  Emby_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Process.yaml
    path: ./ruleset/Emby_Process.yaml
    interval: 86400
    size-limit: 1000
  Emby_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Domain.yaml
    path: ./ruleset/Emby_Domain.yaml
    interval: 86400
    size-limit: 2000

rules:
  - RULE-SET,Emby_Process,Emby
  - RULE-SET,Emby_Domain,Emby
```

这一集的引用里 no-resolve 一项，跟着根 README「手动接入」的口径走即可，如律例在册，照那段办。

## 注意

- 第三方公共服与自建服不收、地址不在集内，所以这本的分流主力是那 7 条进程条目，域名集只管官方、Flow UHD 例外与客户端工具的云端服务，主次不可颠倒。
- 进程名单要起作用，根 README「进程规则怎么生效」是必读前置，find-process-mode 记得避开 off 那一档。
- iOS 上进程层整层失效，这本只剩 10 条域名，只管官方、Flow UHD 例外与客户端工具的云端服务；第三方公共服与自建服不收、地址不在集内，iOS 上抓不住，用的人自行加自己的服务器域名。GEOSITE 的 category-emby 类装的是第三方公共服清单，不作兜底推荐；GEOIP 没有 Emby 类。

从这一本回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 继续翻。下一本是 [TikTok](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/TikTok)，分量与性情都陡然一变：278 条域名收 TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico 等字节跳动海外服务及全球共用基础设施，11 条进程管着各区域版 TikTok。那是全仓防漏等级最高的一本。

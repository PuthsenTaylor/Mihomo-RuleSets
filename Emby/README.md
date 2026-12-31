# Emby

这一集是全仓最小的一本，两份文件，14 条。它守的门面很窄，只认官方。域名只有 10 条，只收 Emby 官方域名、Flow UHD 点名例外，与 Infuse、VidHub、Forward、Fileball、AfuseKt 等客户端工具的官方域名；第三方公共服与自建服不收——那些服务器散落在各处，地址随主人而变，不在本集名册之内。

进程 4 条，只收 Emby 官方应用与服务器进程；第三方通用播放器整进程会误路由，不收。

域名映射明写：emby.media、emby.tv、mediabrowser.tv、mb3admin.com 为 Emby 官方，uhdnow.com 为 Flow UHD 点名例外，firecore.com 为 Infuse，okaapps.com 为 VidHub，inch.red 为 Forward，fileball.app 为 Fileball，afusekt.cn 为 AfuseKt。

两份文件，14 条，最后都归到 Emby 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Emby_Domain.yaml](Emby_Domain.yaml) | 10 | Emby 官方、Flow UHD 例外与客户端工具官方域名 |
| [Emby_Process.yaml](Emby_Process.yaml) | 4 | Emby 官方应用与服务器进程 |

## 无此层

IP 层在这一集天然缺席。服务器是各家自建的，地址随人而变，官方给不出可收的地址段。

没有固定门牌的人家，自然编不出地址的名册。

## 引用示例

两份文件若要全引，写法如下。进程在前，域名在后，是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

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

</details>

本集没有另设的 IP-ASN / GEOSITE / GEOIP 直达行。

这一集的引用里 no-resolve 一项，跟着根 README「手动接入」的口径走即可，如律例在册，照那段办。

## 注意

- 第三方公共服与自建服不收、地址不在集内。
- 进程只收官方 4 条，EmbyServer.exe 为服务端进程，其刮削、插件与更新出站一并进 Emby 组；域名集只管官方、Flow UHD 例外与客户端工具的云端服务。
- 进程名单要起作用，根 README「进程规则怎么生效」是必读前置，find-process-mode 记得避开 off 那一档。
- iOS 上进程层整层失效，这本只剩 10 条域名，只管官方、Flow UHD 例外与客户端工具的云端服务；第三方公共服与自建服不收、地址不在集内，iOS 上抓不住，用的人自行加自己的服务器域名。
- GEOSITE 的 category-emby 类装的是第三方公共服清单（以 v2fly geosite 数据为准），不作兜底推荐；常用 GEOIP 数据库未见 Emby 类，以所用数据库为准。

从这一本回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 继续翻。

下一本是 [TikTok](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/TikTok)，分量与性情都陡然一变：252 条域名收 TikTok、CapCut、Coze、Lark 海外版、BytePlus、Pico、Gauth、Dola、Trae 等字节跳动海外服务及全球共用基础设施，10 条进程管着各区域版 TikTok。那是全仓防漏等级最高的一本。

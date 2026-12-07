# Disney

这一集装的不是一家，是一整个家族。Disney+、Hulu、ESPN、ABC、Marvel、Star Wars、国家地理等迪士尼家族服务，218 条域名平铺在一份里；进程 5 条，都是安卓包名。IP 层这一集没有：家族投递大量借共享 CDN，拿不出自有宣告段。两份文件，223 条，都落到 Disney 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Disney_Domain.yaml](Disney_Domain.yaml) | 218 | 迪士尼家族服务域名 |
| [Disney_Process.yaml](Disney_Process.yaml) | 5 | 迪士尼家族应用进程 |

## 无此层

这一集缺 IP 层：家族投递大量借共享 CDN 完成、拿不出自有宣告段，硬凑地址段只会误伤邻居。

## 引用示例

```yaml
rule-providers:
  Disney_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Process.yaml
    path: ./ruleset/Disney_Process.yaml
    interval: 86400
  Disney_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Disney/Disney_Domain.yaml
    path: ./ruleset/Disney_Domain.yaml
    interval: 86400

rules:
  - RULE-SET,Disney_Process,Disney
  - RULE-SET,Disney_Domain,Disney
```

Disney 两份文件引用时 no-resolve 怎么处理，根 README「手动接入」已经定好口径。

## 注意

- 家族里没有谁值得单拆独立集，218 条域名平铺一本就是这本的用法。
- 想让那 5 条进程条目干活，去根 README「进程规则怎么生效」确认前置条件，别让 find-process-mode 停在 off。

迪士尼看完打道回府：[仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)。下一本是 [Emby](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Emby) — 全仓最小的一集，两份文件一共 19 条，收的还不只是官方，连 Infuse、VidHub 等第三方客户端也一并在里面。

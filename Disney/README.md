# Disney

迪士尼家族的流媒体与频道资产打包一本：Disney+、Hulu、ESPN、ABC 们的流量归 Disney 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Disney_Domain.yaml](Disney_Domain.yaml) | 204 | 迪士尼家族服务域名 |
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

- 家族里没有谁值得单拆独立集，204 条域名平铺一本就是这本的用法。
- 想让那 5 条进程条目干活，去根 README「进程规则怎么生效」确认前置条件，别让 find-process-mode 停在 off。

迪士尼看完打道回府：[仓库总目录](../README.md)。

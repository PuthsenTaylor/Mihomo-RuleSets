# Emby

一本不靠域名吃饭的集：Emby 官方面与第三方客户端只占 12 条域名，真正的主角是进程名单。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Emby_Domain.yaml](Emby_Domain.yaml) | 12 | Emby 官方与第三方客户端服务域名 |
| [Emby_Process.yaml](Emby_Process.yaml) | 7 | Emby 官方与第三方客户端应用进程 |

## 无此层

IP 层在这本天然缺席——服务器是各家自建的，地址随人而变，官方给不出可收的地址段。

## 引用示例

```yaml
rule-providers:
  Emby_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Process.yaml
    path: ./ruleset/Emby_Process.yaml
    interval: 86400
  Emby_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Emby/Emby_Domain.yaml
    path: ./ruleset/Emby_Domain.yaml
    interval: 86400

rules:
  - RULE-SET,Emby_Process,Emby
  - RULE-SET,Emby_Domain,Emby
```

Emby 的引用细节里 no-resolve 一项，跟着根 README「手动接入」的口径走即可。

## 注意

- 自建服务器大多没有公网域名可匹配，所以这本的分流主力是 7 条进程条目，域名集只管官方与客户端的云端服务。
- 进程名单要起作用，根 README「进程规则怎么生效」是必读前置，find-process-mode 记得避开 off。

从 Emby 这本回到 [仓库总目录](../README.md) 继续翻。

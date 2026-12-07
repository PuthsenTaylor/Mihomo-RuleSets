# Emby

Emby 官方与第三方客户端服务集，命中落 Emby 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Emby_Domain.yaml](Emby_Domain.yaml) | 12 | Emby 官方与第三方客户端服务域名 |
| [Emby_Process.yaml](Emby_Process.yaml) | 7 | Emby 官方与第三方客户端应用进程 |

## 无此层

不设 IP 集：服务器多为使用者自建、无官方地址段。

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

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 自建服务器无固定域名，流量主要靠进程集分流。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

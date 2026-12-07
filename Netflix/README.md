# Netflix

一本倒挂的集：域名只有 23 条、进程只有 3 条，真正的分量全在 1,121 条 IP 上。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Netflix_Domain.yaml](Netflix_Domain.yaml) | 23 | Netflix、Fast.com 等服务域名 |
| [Netflix_Process.yaml](Netflix_Process.yaml) | 3 | 奈飞全线应用进程 |
| [Netflix_IP.yaml](Netflix_IP.yaml) | 1,121 | 奈飞全球 IP 地址段 |

## 引用示例

```yaml
rule-providers:
  Netflix_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Process.yaml
    path: ./ruleset/Netflix_Process.yaml
    interval: 86400
  Netflix_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_Domain.yaml
    path: ./ruleset/Netflix_Domain.yaml
    interval: 86400
  Netflix_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Netflix/Netflix_IP.yaml
    path: ./ruleset/Netflix_IP.yaml
    interval: 86400

rules:
  - RULE-SET,Netflix_Process,Netflix
  - RULE-SET,Netflix_Domain,Netflix
  - RULE-SET,Netflix_IP,Netflix
```

Netflix 的 IP 文件是这本的主角，它的 no-resolve 配法在根 README「手动接入」口径段里写明了。

## 注意

- 奈飞的投递流量大多只剩 IP 可抓，所以这本靠地址段干活、域名名单只管本体与测速站那几个入口。
- 那仅有的 3 条进程条目要生效，照根 README「进程规则怎么生效」备好前置，find-process-mode 不要落在 off。

奈飞这本虽薄，回 [仓库总目录](../README.md) 还有更多集可选。

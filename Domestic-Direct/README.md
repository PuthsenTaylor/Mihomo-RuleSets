# Domestic-Direct

国内主流厂商与行业头部服务集，命中走直连。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Domestic-Direct_Domain.yaml](Domestic-Direct_Domain.yaml) | 3,025 | 国内厂商与服务域名 |
| [Domestic-Direct_Process.yaml](Domestic-Direct_Process.yaml) | 144 | 国内头部应用进程 |
| [Domestic-Direct_IP.yaml](Domestic-Direct_IP.yaml) | 99 | 国内厂商源 IP 地址段 |

## 引用示例

```yaml
rule-providers:
  Domestic-Direct_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Process.yaml
    path: ./ruleset/Domestic-Direct_Process.yaml
    interval: 86400
  Domestic-Direct_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Domain.yaml
    path: ./ruleset/Domestic-Direct_Domain.yaml
    interval: 86400
  Domestic-Direct_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_IP.yaml
    path: ./ruleset/Domestic-Direct_IP.yaml
    interval: 86400

rules:
  - RULE-SET,Domestic-Direct_Process,DIRECT
  - RULE-SET,Domestic-Direct_Domain,DIRECT
  - RULE-SET,Domestic-Direct_IP,DIRECT
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

## 注意

- 收录口径为国内主流 + 点名；非主流长尾不收，由 GEOSITE,cn / GEOIP,CN 兜底直连。
- 进程集生效条件见根 README「进程规则怎么生效」，find-process-mode 不要设为 off。

返回 [仓库总目录](../README.md)。

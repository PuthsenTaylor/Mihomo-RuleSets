# Domestic-Direct

本集收录国内厂商与国内服务的域名，以及国内厂商源 IP 地址段。命中本集的流量走直连。

收录按国内主流厂商伞形展开（伞内整包），厂商旗下海外面随伞直连。TikTok、Temu、AliExpress、Lazada、Poizon 海外版等独立海外品牌除外，不入本集。2026-12-06 起收录口径为「主流 + 点名」：只收国内主流厂商与各品类头部服务及点名条目，非主流长尾不再收录，其流量由 GEOSITE,cn / GEOIP,CN 兜底直连。

主要覆盖（分组列举，均为代表性名称）：

- **互联网与生活**：腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、微博、知乎、Bilibili、小红书、拼多多、得物、滴滴、携程等
- **终端与家电**：小米、华为、荣耀、联想、欧加（OPPO 系）、vivo，以及海尔、美的、格力、TCL、创维等家电厂商
- **云与安全**：天翼云、UCloud、360、嘉立创等
- **金融**：中国平安、中信、东方财富等，以及交易所与国内银行
- **媒体与行业服务**：央视等国内媒体，以及证券、教育类服务
- **游戏**：米哈游、鹰角网络、库洛游戏、心动、4399 等国内游戏厂商
- **出行与公共服务**：顺丰、圆通、中通、极兔等物流快递，中国国际航空、航旅纵横，以及中国联通、中国移动、中国电信三家运营商

引用 Domestic-Direct_Domain 与 Domestic-Direct_IP 两份即可整集分流；另有 Domestic-Direct_Process 一份，收录国内头部应用进程，按应用进程整体直连。进程集的生效条件见根 README「进程规则怎么生效」：find-process-mode 保持默认 strict 即可，不要设为 off。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Domestic-Direct_Domain.yaml](Domestic-Direct_Domain.yaml) | 域名 | v2.6.24 | 3,025 |
| [Domestic-Direct_Process.yaml](Domestic-Direct_Process.yaml) | 应用进程 | v1.0.8 | 144 |
| [Domestic-Direct_IP.yaml](Domestic-Direct_IP.yaml) | IP | v2.5.10 | 99 |

## 接入（Mihomo rule-provider）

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
```

引用顺序（rules 示例，先命中先行，进程集排在域名集之前）：

```yaml
rules:
  - RULE-SET,Domestic-Direct_Process,DIRECT
  - RULE-SET,Domestic-Direct_Domain,DIRECT
  - RULE-SET,Domestic-Direct_IP,DIRECT
```

引用时的 no-resolve 口径见根 README「手动接入」一节。

返回 [仓库总目录](../README.md)。

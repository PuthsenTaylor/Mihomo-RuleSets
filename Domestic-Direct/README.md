# Domestic-Direct

本集收录国内厂商与国内服务的域名，以及国内厂商源 IP 地址段。命中本集的流量走直连。

收录按国内厂商伞形全量展开，厂商旗下海外面随伞直连。TikTok、Temu、AliExpress、Lazada、Poizon 海外版等独立海外品牌除外，不入本集。

主要覆盖（分组列举，均为代表性名称）：

- **互联网与生活**：腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、网易、快手、微博、知乎、Bilibili、小红书、拼多多、得物、滴滴、携程等
- **终端与家电**：小米、华为、荣耀、联想、欧加（OPPO 系）、vivo，以及海尔、美的、格力、TCL、创维等家电厂商
- **云与安全**：天翼云、UCloud、360、嘉立创等
- **金融**：中国平安、中信、东方财富等，以及交易所与国内银行
- **媒体与行业服务**：央视等国内媒体，以及证券、教育类服务
- **游戏**：米哈游、鹰角网络、库洛游戏、心动、4399 等国内游戏厂商，以及国内游戏加速器
- **出行与公共服务**：顺丰、圆通、中通、极兔等物流快递，中国国际航空、航旅纵横，各地地铁与交通卡，以及中国联通、中国移动、中国电信三家运营商

引用 Domestic-Direct_Domain 与 Domestic-Direct_IP 两份即可整集分流；另有 Domestic-Direct_Process 一份，收录国内头部 App 的应用进程，供开启了「查找应用进程」的客户端按 App 整体直连，未开启时不生效，域名与 IP 条目照常生效。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Domestic-Direct_Domain.yaml](Domestic-Direct_Domain.yaml) | 域名 | v2.6.18 | 7,180 |
| [Domestic-Direct_Process.yaml](Domestic-Direct_Process.yaml) | 应用进程 | v1.0.2 | 70 |
| [Domestic-Direct_IP.yaml](Domestic-Direct_IP.yaml) | IP | v2.5.8 | 99 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Domestic-Direct_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Domain.yaml
    path: ./ruleset/Domestic-Direct_Domain.yaml
    interval: 86400
  Domestic-Direct_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_Process.yaml
    path: ./ruleset/Domestic-Direct_Process.yaml
    interval: 86400
  Domestic-Direct_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Domestic-Direct/Domestic-Direct_IP.yaml
    path: ./ruleset/Domestic-Direct_IP.yaml
    interval: 86400
```

引用时：域名集与 IP 集的规则行均不带 no-resolve：域名集靠域名本身比对，IP 集靠内核先解析域名再比对地址段；只有 GEOIP 与 IP-ASN 的规则行带 no-resolve。目标已是 IP 或已解析时照常命中。

返回 [仓库总目录](../README.md)。

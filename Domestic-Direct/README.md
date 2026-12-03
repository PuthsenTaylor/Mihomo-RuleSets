# Domestic-Direct

腾讯、阿里巴巴、京东、百度、字节跳动国内、美团、OPPO 系、拼多多、得物、中国联通、中国移动、中国电信、网易、快手、小米、华为、联想、荣耀、vivo、米哈游、携程、滴滴、Bilibili、知乎、微博、航旅纵横、中国国际航空、奥克斯、中国平安、中信、安克创新、东方财富、鹰角网络、库洛游戏、心动、小红书、统信软件、乐鑫科技、IPIP、创维、各地地铁与交通卡公司、北京市专利代理师协会、币安等交易所与国内银行服务域名（国内厂商伞形全量直连，TikTok / Temu / AliExpress / Lazada / Poizon 海外版等独立海外品牌除外）。
腾讯、阿里巴巴、中国联通等名单内公司作者源 IP 地址段。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Domestic-Direct_Domain.yaml](Domestic-Direct_Domain.yaml) | 域名 | v2.6.12 | 3678 |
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

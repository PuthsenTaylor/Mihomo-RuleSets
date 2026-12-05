# Ads

本集为广告屏蔽专项集，只收广告投放与广告追踪域名，命中后应在配置中指向 REJECT。来源两家：以 [anti-AD](https://github.com/privacy-protection-tools/anti-AD)（MIT）为全量主源，合并 EasyList、AdGuard 系、NeoHosts、AWAvenue 等多源去重、自带官方白名单纠错，现行版本 VER=20261205090821、101,200 条；以 bett-rules 的 geosite 分类 `category-ads-all`（v2fly 系 `@ads` 人工标记、含 bett 自有加工，共 1,519 条）为补充，其中未被 anti-AD 覆盖的 176 条逐条人工分级后收 34 条。两源合并去重、过误杀闸后共 101,096 条。

本集只有域名层：

- **IP 层经审计定性为「无此层」，不建文件**——广告投放走各家 CDN 与云厂商的共享地址段，没有广告专属的 AS 宣告段，整段收录必然误杀无关流量。
- **应用进程层经审计定性为「无此层」，不建文件**——广告按目的地域名判定、与流量来自哪个 App 无关，进程规则无从归因（与 LAN 集进程层为空同一口径）。

零误杀口径：本集与本仓其余各集逐条做过后缀覆盖冲突复扫。凡命中本仓在册域名、且性质为厂商功能、统计分析、推送服务、公共 CDN 或冻结条目的来源条目，一律按排除清单剔除（共 261 条，含冻结条目 ctobsnssdk.com、百度公共静态 CDN baidustatic.com、公共前端库 CDN bootcdn/bootcss、Google 全家共用 CDN ggpht.cn 等），清单全文与逐条理由见 [MAINTENANCE.md](../MAINTENANCE.md) 的 Ads 专项登记，上游再发也不得自动带回。复扫后仍保留的 64 条冲突命中，全部是广告投放本业域名（如 Google 的 admob.com、doubleclick.com、国内的穿山甲 pangolin-sdk-toutiao.com、阿里妈妈 alimama.cn 等——它们同时是厂商集成员，本集前置 REJECT 后厂商组对这批域名不再生效，此集间关系已登记知悉），逐条理由同样见专项登记。

与配置层现行 `GEOSITE,category-ads-all,REJECT` 的关系：本集已把该分类中 anti-AD 未覆盖的部分经分级后并入，两者覆盖大面积重合；现行三件套（Custom / Override / 3X-UI）未引用本集，是否接入配置另行裁定。在自己的配置中引用本集时，将 `RULE-SET,Ads_Domain,REJECT` 排在各厂商集规则之前即可；若同时保留 GEOSITE 广告行，两行并存不冲突，命中先后以排前者为准。

## 文件

| 文件 | 类型 | 版本 | 条数 |
|---|---|---|---|
| [Ads_Domain.yaml](Ads_Domain.yaml) | 域名 | v1.0.0 | 101,096 |

## 接入（Mihomo rule-provider）

```yaml
rule-providers:
  Ads_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Ads/Ads_Domain.yaml
    path: ./ruleset/Ads_Domain.yaml
    interval: 86400
```

```yaml
rules:
  - RULE-SET,Ads_Domain,REJECT
```

引用时：域名集的规则行不带 no-resolve，靠域名本身比对，不涉及解析。

返回 [仓库总目录](../README.md)。

# Github

在所有规则集里，这一集最像一间工坊。四份文件，92 条，做的都是同一件事的周边。

域名主本 64 条，代码托管与 API、容器镜像、企业云、状态页，皆在其列，还含 Copilot、npm、Actions 制品存储（github-cloud.s3.amazonaws.com 与 production-release-asset 等 S3 精确主机承载）、Dependabot、Octocaptcha 等子服务与生态服务；不含 *.github.io 租户站点。

进程只有 3 条，是移动应用与 GitHub Desktop，如工坊门口挂着的几块牌子；git 与 gh 命令行进程名过通用、不收。Copilot 另提取一份 15 条的独立集，主本仍全量保留，只记域名，不记进程。

IP 层 10 条，只收官方 meta 核心与 hooks 段；actions、codespaces、copilot 等共享云段不收，纯 IP 漏面接受。185.199.108.0/22、2606:50c0::/32 为 Fastly 宣告的 Pages 与 hooks 段、官方 meta 登记保留，不设 AS54113 行。

这一集有两处空着：没有 Copilot 的进程层，也没有 Copilot 的 IP 层（copilot 共享云段不收，纯 IP 漏面接受）。四份文件，92 条，最终都归到 Github 组名下。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Github_Domain.yaml](Github_Domain.yaml) | 64 | GitHub 全线服务域名（全量主本） |
| [Copilot_Domain.yaml](Copilot_Domain.yaml) | 15 | Copilot 独立集域名 |
| [Github_Process.yaml](Github_Process.yaml) | 3 | GitHub 全量应用进程 |
| [Github_IP.yaml](Github_IP.yaml) | 10 | GitHub 官方 meta 核心与 hooks IP 段 |

## 无此层

Copilot 没有进程层与 IP 层。Copilot 无 Android 应用、CLI 进程名与微软 Copilot 撞名、桌面应用进程名未经实证坐实，三重理由下不设进程层，靠域名层分流。

IP 层不设：copilot 等共享云段不收，Copilot 纯 IP 流量无集可接、落 MATCH，漏面接受。

## 引用示例

四份文件若要全引，写法如下。rules 顺序为 Github_Process 先行，Copilot 独立集在主本域名之前，Github_IP 收尾；这顺序不是排版的讲究，而是分流的先后，照抄即可。

落点组须已在配置中定义（DIRECT 除外），无同名组先建组；示例不含策略组与 MATCH 定义。

<details>
<summary>展开全量引用示例</summary>

```yaml
rule-providers:
  Github_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Process.yaml
    path: ./ruleset/Github_Process.yaml
    interval: 86400
    size-limit: 1000
  Copilot_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Copilot_Domain.yaml
    path: ./ruleset/Copilot_Domain.yaml
    interval: 86400
    size-limit: 2000
  Github_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Domain.yaml
    path: ./ruleset/Github_Domain.yaml
    interval: 86400
    size-limit: 7000
  Github_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_IP.yaml
    path: ./ruleset/Github_IP.yaml
    interval: 86400
    size-limit: 1000

rules:
  - RULE-SET,Github_Process,Github
  - RULE-SET,Copilot_Domain,Github
  - RULE-SET,Github_Domain,Github
  - RULE-SET,Github_IP,Github
  - IP-ASN,36459,Github,no-resolve
```

</details>

这四份文件带不带 no-resolve，根 README「手动接入」中有一段总交代，如律例在册，照那段办。

## 注意

- github.io 为任意租户站点整段，不收；点名精确条目如 bybit-exchange.github.io 在国内直连集先行命中。
- Copilot 若想改道 AI 组，把示例里它那行域名规则的落点换过去即可；代价见下条。
- Copilot 没有进程层与 IP 层。
- GitHub 应用进程发起的流量先命中 Github_Process 落 Github 组，Copilot 改指 AI 组只对非应用进程的域名流量生效；纯 IP 流量无 Copilot IP 层可接、落 MATCH（Github_IP 只收官方 meta 核心与 hooks 段，不含 copilot 共享云段）。
- 其余进程条目的生效门道，根 README「进程规则怎么生效」中写得明白，find-process-mode 不能停在 off 那一档。
- iOS 上进程层整层静默失效，只引域名与 IP 两层（见根 README「iOS 怎么引」）。

这一集到此合上。读完它，不妨回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，看看全仓的全貌。

下一本是 [AI](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/AI)，与这间工坊全然不同：那一集只收没有总公司集可归的海外 AI 服务，域名 207 条，IP 7 条，薄得像两页附录，却谁也替代不了。

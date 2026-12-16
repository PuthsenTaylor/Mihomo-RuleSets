# Github

在所有规则集里，这一集最像一间工坊。四份文件，95 条，做的都是同一件事的周边。域名主本 70 条，代码托管与 API、GitHub Pages、容器镜像、企业云、状态页，皆在其列，还含 Copilot、npm、Actions 制品存储等子服务；进程只有 3 条，是移动应用与 GitHub Desktop，如工坊门口挂着的几块牌子。后来，Copilot 从主本里单拎了出去，另成一份 15 条的独立集，只记域名，不记进程。IP 层 7 条，只收官方 meta 核心段与自有宣告段，共享云的入口与出站源段不收。这一集只剩一处空着：没有 Copilot 的进程层。四份文件，95 条，最终都归到 Github 组名下。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Github_Domain.yaml](Github_Domain.yaml) | 70 | GitHub 全线服务域名（全量主本） |
| [Copilot_Domain.yaml](Copilot_Domain.yaml) | 15 | Copilot 独立集域名 |
| [Github_Process.yaml](Github_Process.yaml) | 3 | GitHub 全量应用进程 |
| [Github_IP.yaml](Github_IP.yaml) | 7 | GitHub 全球 IP 地址段 |

## 无此层

有人会问，这一处留白是怎么回事。Copilot 不建进程层：它的 CLI 进程名与微软 Copilot 撞了名，两个身影共用一个名字，分不出彼此。分不清的，就不强分，这是这一处留白的道理。

## 引用示例

四份文件若要全引，写法如下。rules 顺序为 Github_Process 先行，Copilot 独立集在主本域名之前，Github_IP 收尾；这顺序不是排版的讲究，而是分流的先后，照抄即可。

```yaml
rule-providers:
  Copilot_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Copilot_Domain.yaml
    path: ./ruleset/Copilot_Domain.yaml
    interval: 86400
    size-limit: 2000
  Github_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Github/Github_Process.yaml
    path: ./ruleset/Github_Process.yaml
    interval: 86400
    size-limit: 1000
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
```

这四份文件带不带 no-resolve，根 README「手动接入」中有一段总交代，如律例在册，照那段办。

## 注意

- github.io 是 GitHub 自家的托管平台，整段按平台归属留在域名名单里。这正是它与多租户共用平台的区别所在：共用的平台不整段收，自家的平台整段留。
- Copilot 若想改道 AI 组，把示例里它那行规则的落点换过去即可。其余进程条目的生效门道，根 README「进程规则怎么生效」中写得明白，find-process-mode 不能停在 off 那一档。

这一集到此合上。读完它，不妨回到 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main)，看看全仓的全貌。下一本是 [AI](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/AI)，与这间工坊全然不同：那一集只收没有总公司集可归的海外 AI 服务，域名 206 条，IP 却只有 2 条，薄得像两页附录，却谁也替代不了。

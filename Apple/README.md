# Apple

苹果的世界自成一体。iCloud、App Store、Apple Music、Apple TV、Beats 等全线服务，域名 885 条收在一份里；进程 19 条，一份名单同时管 Android、macOS 与 Windows 三端；IP 只有 11 条，其中一条就是整个 17.0.0.0/8。三份文件，915 条，都落到 Apple 组。

## 文件

| 文件 | 条数 | 说明 |
| --- | --- | --- |
| [Apple_Domain.yaml](Apple_Domain.yaml) | 885 | 苹果全线服务域名 |
| [Apple_Process.yaml](Apple_Process.yaml) | 19 | 苹果全线应用进程 |
| [Apple_IP.yaml](Apple_IP.yaml) | 11 | 苹果全球 IP 地址段 |

## 引用示例

```yaml
rule-providers:
  Apple_Process:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Process.yaml
    path: ./ruleset/Apple_Process.yaml
    interval: 86400
  Apple_Domain:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_Domain.yaml
    path: ./ruleset/Apple_Domain.yaml
    interval: 86400
  Apple_IP:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/PuthsenTaylor/Mihomo-RuleSets/main/Apple/Apple_IP.yaml
    path: ./ruleset/Apple_IP.yaml
    interval: 86400

rules:
  - RULE-SET,Apple_Process,Apple
  - RULE-SET,Apple_Domain,Apple
  - RULE-SET,Apple_IP,Apple
```

给本集 IP 文件配 no-resolve 与否，答案写在根 README「手动接入」的口径段里。

## 注意

- IP 名单里躺着 17.0.0.0/8——那是苹果登记在自己名下的整段地址，所以整段收录、不逐段拆。
- 进程名单一份同时管三端：Android 包名、macOS 与 Windows 进程名并排收，开启方式见根 README「进程规则怎么生效」，且 find-process-mode 不能是 off。

从苹果这本返回，去 [仓库总目录](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main) 看其余分类。还想接着翻？下一本是 [Netflix](https://github.com/PuthsenTaylor/Mihomo-RuleSets/tree/main/Netflix) — 域名只有 33 条，IP 却有 1,121 条，还收着 Fast.com 的测速。

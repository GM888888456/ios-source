# iOS 游戏源（全能签 / 轻松签）

在 **全能签** 或 **轻松签** 里「添加源」，**优先填这个（JSON，对齐真实公开源 schema）**：

```
https://gm888888456.github.io/ios-source/source.json
```

若仍报「添加失败」，按顺序逐个试下面的变体（结构不同，IPA/图标相同）：

| 顺序 | URL | 结构 | 说明 |
|---|---|---|---|
| 1 | `source.json` | 顶层 dict + `apps` | ESign schema JSON（挖自 634 应用公开源，README 明说轻松签/全能签格式）+ 全能签方言别名键 |
| 2 | `source_qnq.json` | 顶层 dict + `apps` | 全能签自建源 `appstore.json` 方言逐字对齐（bundleId/downUrl/icon/minIos/type="4"） |
| 3 | `source_apps.plist` | 顶层 dict + `apps` | plist 干净标准键 |
| 4 | `source.plist` | 顶层 dict + `apps`+`appList` | plist 全别名版（最初版） |
| 5 | `source_list.plist` | 顶层 dict + `list`/`data`/`source`/`items` | plist 包装键变体 |
| 6 | `source_array.plist` | 顶层直接数组 | plist 裸数组 |
| 7 | `source_itms.plist` | `items`→`assets`/`metadata` | itms-services 企业分发清单（OTA 安装用，非源格式） |

## 添加源步骤

1. 打开 全能签 / 轻松签
2. 进入「资源」/「源」页面，点右上角「+」或「添加源」
3. 粘贴上面的 URL，确认
4. 列表里出现应用后，点应用 →「下载」→ 下载完成后点「签名安装」（用自己的证书/描述文件签名）
5. 签名安装完成后在主屏幕打开应用

## 当前应用

| 应用 | 版本 | Bundle ID | 大小 | IPA |
|---|---|---|---|---|
| 遗弃之地(私服版) 1.16 (build 18 · ASLR/Block 指针修复) · 游戏 | 1.0.16 (build 18 · 未签名需重签) | com.hortor.yqzd.pvt | 36MB | [yqzd_pvt_v1.0.16_b18.ipa](https://github.com/GM888888456/AbandonedLand/releases/download/pvt-v1.0.16-b18/yqzd_pvt_v1.0.16_b18.ipa) |
| 晴空农场物语（简中+真横屏 v8）· 游戏 | 2.0.0 (build 8) | com.kairosoft.gm103E | 13MB | [PocketHarvest_v2.0.0_zh_landscape_v8_arm64.ipa](https://github.com/GM888888456/PocketHarvest/releases/download/v2.0.0-zh-landscape-v8/PocketHarvest_v2.0.0_zh_landscape_v8_arm64.ipa) |
| 亡灵杀手：夏侯惇（arm64 移植）· 游戏 | 3.3.0.5 | com.nhncorp.skundeadck | 66MB | [UndeadSlayer_ios_port.ipa](https://github.com/GM888888456/UndeadSlayer/releases/download/ios-port-v1/UndeadSlayer_ios_port.ipa) |
| DeepSeek Harness（复刻版）· 工具 | 0.2.0 | online.xkit.harness | 310KB | [DeepSeek-Harness.ipa](https://github.com/GM888888456/DeepSeek-Harness/releases/download/ipa-build-9/DeepSeek-Harness.ipa) |
| Astrbot iOS · 工具 | 0.1.0 | com.shaobo.astrbotconsole | 126KB | [Astrbot-iOS.ipa](https://github.com/GM888888456/Astrbot-iOS/releases/download/ipa-20261212-1441/Astrbot-iOS.ipa) |

> 遗弃之地(私服版) v1.0.16：瘦客户端连 103.149.93.127:8443 私服（结算/抽卡/商店全在私服算）+全功能+账号密码登录+GM 聊天指令；资源私服下发，与官方共存（bid 不同号）；需私服可达。取代离线版 v7（用户定替换不并存）。build 2 修复 build 1 的连接前网络门弹窗（四层）；build 3 修复 build 2 启动闪退（code-cave lr 未保存→栈破坏+写只读段）；build 4 修复 build 3 GDT 广告 SDK 闪退（启动链短路+RSA 中和）；build 5 修复弹窗根因（第五条原生路径 0xffea10，34 调用者恒可达）；build 6 修复游戏卡死根因（client JS manifest TypeError + AppSDK http 残留清零）；build 7 弹窗门级击杀（真根因 BTRequestManager isReachable@0x7919c 双 patch）；build 8 P3 源头击杀（showNoNetworkAlert→ret，弹窗永不创建）；build 16（遗弃之地 1.16 A1）：匿名登录+D1 修复 WS close 循环断根，无 cave 无 SIGKILL（含 D1+C1+C2 修复）；build 17-cave（build16 崩溃修复，发布于 yqzd-private-server，未挂本源）已被 build 18 取代；build 18：修 build17 _Block_copy 崩溃（cave handler block descriptor/invoke 指针硬编码绝对地址未考虑 ASLR slide → 改 ADRP+ADD PC-relative，slide-safe）；未签名包需重签安装。iOS 13+，arm64。
> 晴空农场物语 v8：横屏对因修复（真旋转走独立配置机制 CheckScreenRotation/CONFIG_ORIENTATION；强制点组合最大化：orientation 双字段+静态初值=4+autorotate 权限全开）+1326 条界面串简中；CFBundleVersion bump 至 8；取代 v7/v6/v5/v4/v3/v2/v1 旧版。arm64，ldid 重签。
> ⚠ 亡灵杀手：此包曾在部分设备安装失败（install-fail）；若装不上请更换签名工具/证书重试或等修复。官方 v1.0.1 解密包为 armv7 32 位，iOS 11+ 无法安装，不收录。

## 下载链接说明

源内主 `downloadUrl`/`downloadURL`/`downUrl` = **GitHub 原始直链**（有代理的用户走代理直连 github.com 更快）；
`githubProxyUrl`/`ghProxyUrl` 别名字段保留 `https://gh-proxy.com/<直链>` 代理链接（实测国内 200 且字节一致），
供未开代理或直链不通时回退。

## 字段说明

`source.plist` 为苹果 Property List（XML）格式，每个应用放在 `apps` 数组里，
关键字段均带别名（`name`/`title`/`appName`、`ipa`/`downloadUrl`/`downloadURL`/`installUrl`…），
兼容不同版本全能签/轻松签的解析键名。

## 规划清单（陆续追加）

- **游戏**：遗弃之地(私服版) 1.16 / build 18（已挂，ASLR/Block 指针修复）· 晴空农场物语 v8（已挂）· 亡灵杀手（已挂，install-fail 待修）
- **工具**：DeepSeek Harness（已挂）· AstrBot 控制台（已挂）

## 更新方式

仓库根目录 `build_source.py` 是源的生成脚本：在 `APPS` 列表里追加应用条目，
重跑脚本生成 `source.plist`，提交推送即可（Pages 自动重新发布，App 内下拉刷新源即可看到）。
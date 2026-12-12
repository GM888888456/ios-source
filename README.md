# GM888888456 iOS 游戏源（全能签 / 轻松签）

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
| 遗弃之地（离线魔改 v6）· 游戏 | 0.1.12（官方 v1.0.7 基础） | com.hortor.yqzd | 146MB | [yqzd_mod_v6.ipa](https://github.com/GM888888456/AbandonedLand/releases/download/official-mod-v6/yqzd_mod_v6.ipa) |
| 晴空农场物语（简中+真横屏 v2）· 游戏 | 2.0.0 | com.kairosoft.gm103E | 13MB | [PocketHarvest_v2.0.0_zh_landscape_v2_arm64.ipa](https://github.com/GM888888456/PocketHarvest/releases/download/v2.0.0-zh-landscape-v2/PocketHarvest_v2.0.0_zh_landscape_v2_arm64.ipa) |
| 亡灵杀手：夏侯惇（arm64 移植）· 游戏 | 3.3.0.5 | com.nhncorp.skundeadck | 66MB | [UndeadSlayer_ios_port.ipa](https://github.com/GM888888456/UndeadSlayer/releases/download/ios-port-v1/UndeadSlayer_ios_port.ipa) |
| DeepSeek Harness（复刻版）· 工具 | 0.2.0 | online.xkit.harness | 309KB | [DeepHarness-0.2.0.ipa](https://github.com/GM888888456/deepharness-ios/releases/download/v0.2.0/DeepHarness-0.2.0.ipa) |
| AstrBot 控制台 · 工具 | 0.1.0 | com.shaobo.astrbotconsole | 127KB | [AstrBotConsole-0.1.0.ipa](https://github.com/GM888888456/Astrbot-iOS/releases/download/v0.1.0/AstrBotConsole-0.1.0.ipa) |

> 遗弃之地 v6：纯单机全功能，网络门拆除，离线免登录可玩；含限定兑换62条/批量兑换/库存/鬼仆资源本地化/本地结算。iOS 12+，arm64。
> 晴空农场 v2：机器码级横屏修复（游戏内容真正横屏填满）+1326 条界面串简中；取代旧 v2.0.0-zh-landscape（运行时仍竖屏）。arm64，ldid 重签。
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

- **游戏**：遗弃之地 v6（已挂）· 晴空农场物语 v2（已挂）· 亡灵杀手（已挂，install-fail 待修）
- **工具**：DeepSeek Harness（已挂）· AstrBot 控制台（已挂）

## 更新方式

仓库根目录 `build_source.py` 是源的生成脚本：在 `APPS` 列表里追加应用条目，
重跑脚本生成 `source.plist`，提交推送即可（Pages 自动重新发布，App 内下拉刷新源即可看到）。
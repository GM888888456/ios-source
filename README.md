# GM888888456 iOS 游戏源（全能签 / 轻松签）

在 **全能签** 或 **轻松签** 里「添加源」，填下面这个 URL：

```
https://gm888888456.github.io/ios-source/source.plist
```

## 添加源步骤

1. 打开 全能签 / 轻松签
2. 进入「资源」/「源」页面，点右上角「+」或「添加源」
3. 粘贴上面的 URL，确认
4. 列表里出现应用后，点应用 →「下载」→ 下载完成后点「签名安装」（用自己的证书/描述文件签名）
5. 签名安装完成后在主屏幕打开应用

## 当前应用

| 应用 | 版本 | Bundle ID | 大小 | IPA |
|---|---|---|---|---|
| 遗弃之地（离线魔改 v6） | 0.1.12（官方 v1.0.7 基础） | com.hortor.yqzd | 146MB | [yqzd_mod_v6.ipa](https://github.com/GM888888456/AbandonedLand/releases/download/official-mod-v6/yqzd_mod_v6.ipa) |

> 遗弃之地 v6：纯单机全功能，网络门拆除，离线免登录可玩；含限定兑换62条/批量兑换/库存/鬼仆资源本地化/本地结算。iOS 12+，arm64。

## 字段说明

`source.plist` 为苹果 Property List（XML）格式，每个应用放在 `apps` 数组里，
关键字段均带别名（`name`/`title`/`appName`、`ipa`/`downloadUrl`/`downloadURL`/`installUrl`…），
兼容不同版本全能签/轻松签的解析键名。

## 规划清单（陆续追加）

- **游戏**：遗弃之地 v6（已挂）· 晴空农场（横屏+全汉化修好后加）· 亡灵杀手（install-fail 待修）
- **工具**：DeepSeek Harness · AstrBot iOS

## 更新方式

仓库根目录 `build_source.py` 是源的生成脚本：在 `APPS` 列表里追加应用条目，
重跑脚本生成 `source.plist`，提交推送即可（Pages 自动重新发布，App 内下拉刷新源即可看到）。
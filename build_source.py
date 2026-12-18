#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 全能签/轻松签 资源源 source.plist。

追加新应用：在 APPS 列表里加一个 dict，重跑本脚本，git push 即可。
字段用别名全覆盖（name/title/appName、ipa/downloadUrl/... 等），
兼容不同签名 App 的解析键名；多余键会被解析器忽略。
"""
import plistlib, sys, datetime

PAGES_BASE = "https://gm888888456.github.io/ios-source"
# 国内下载加速代理（实测 gh-proxy.com 200+字节一致）；github 字段保留原始直链作别名
GH_PROXY = "https://gh-proxy.com/"

# 更新约定（用户定 2026-12-13）：每次新 build，desc/changelog 删掉旧的、输入新的
# （只保留当前 build 信息），不累积追加历史。
# A? 编号映射（用户定）：build16=A1，build17-cave=A2，build18=A3；name 体现当前编号
# （如「遗弃之地 1.16 A4」），version/build 字段同步 CFBundleShortVersionString/CFBundleVersion。
# 当前映射：build16=A1，build17-cave=A2，build18=A3（superseded），build19=A4（superseded），build20=A5（superseded），build21=A6。
APPS = [
    # ================= 分类：游戏 =================
        {
        "name": "遗弃之地 0.1.78 B02 启动链路修复",
        "version": "0.1.78",
        "build": "2",
        "bid": "com.hortor.yqzd.pvt",
        "icon": f"{PAGES_BASE}/icons/yqzd-icon-120.png",
        "desc": ("遗弃之地 0.1.78（B02 · 私服版 · 新工程计数）：启动链路专项修复——全链路 BootDiagnostics 阶段日志(/bootlog 设备关联)、Manifest 8s 超时+HTTP 状态校验+每 CDN 2 次重试+安全降级、HSDK 原生桥接 10s/20s 超时保护与回调队列清理（不静默放行）；B02 新增 jsb-adapter 下载链诊断（BUNDLE_DL_CONFIG/SCRIPT、ASSET_SCRIPT/ASSET_DL、DL_ORPHAN）与加固：缓存文件存在性校验、require 失败自动清缓存重试、同 URL 回调链式合并、缓存版本 1.4 强清、BOOT_STALL 15/30/45s 看门狗；服务端 keepAliveTimeout 65s。账号密码登录私服；未签名，安装前需重签；版本计数 B02，覆盖安装请先删除旧版。SHA-256 5b995f0f083d8330e276258e58598608ef7fa74c54ae525c3058fff42df4957b；CFBundleVersion=2；BundleID com.hortor.yqzd.pvt。"),
        "ipa": "https://github.com/GM888888456/AbandonedLand/releases/download/pvt-v0.1.78-b02/yqzd_pvt_v0.1.78_b02.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/AbandonedLand/releases/download/pvt-v0.1.78-b02/yqzd_pvt_v0.1.78_b02.ipa",
        "size": "37MB",
        "size_bytes": 38897075,
        "changelog": ("build B02（0.1.78）：jsb-adapter 下载链全阶段诊断与缓存/回调加固、BOOT_STALL 看门狗、detail JSON 序列化；/bootlog 全阶段上报（Manifest/HSDK/Bundle/场景/登录 UI）；未签名需重签；覆盖安装先删除旧版。SHA-256 5b995f0f083d8330e276258e58598608ef7fa74c54ae525c3058fff42df4957b。"),
        "author": "GM888888456",
        "category": "游戏",
        "min_os": "13.0",
    },
{
        "name": "遗弃之地 本地版",
        "version": "1.0.16",
        "build": "34",
        "bid": "com.hortor.yqzd.local",
        "icon": f"{PAGES_BASE}/icons/yqzd-icon-120.png",
        "desc": ("遗弃之地 本地版（单机）build34 slim46：资源本地化+删登录+删网络+聊天框本地 GM（/gold /diamond /ticket /wudi /energy /item /level /maxlevel /all /who /help）；"
                 "补回 audio/pet_dynamic_res/res_movie_clip 及首屏引用纹理/字体/动画分块；新手关 fighter 补 base；加载页保留到真正进游戏，启动失败显示卡点；"
                 "新手关 10101 直接开局（绕过卡死的转盘引导 10015，引导动作异常自动跳过）；"
                 "无服务器无登录直接进游戏；与私服版（com.hortor.yqzd.pvt）共存；未签名包，安装前需重签；"
                 "sha256 0ab7d501b8026de5c835d4d555c97b1c36a8e3eaa80751eede9ccb94a226e2f5；CFBundleVersion=81；BundleID com.hortor.yqzd.local。"),
        "ipa": "https://github.com/GM888888456/AbandonedLand/releases/download/local-v1.0.16-b34-slim8-test/yqzd_local_v1.0.16_b34_slim46.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/AbandonedLand/releases/download/local-v1.0.16-b34-slim8-test/yqzd_local_v1.0.16_b34_slim46.ipa",
        "size": "416MB",
        "size_bytes": 435939029,
        "changelog": ("本地版 build34 slim46（2026-12-18）：覆写改三处保险——setValue 前/后/_b6 catch 内各调 __olApplyRole，setValue 抛异常也必写入真实存档；落日志 [ol] role apply ok；含清理器复查；"
                      "聊天框 GM 增加 /exp 经验指令；沿用引导全局跳过+转盘直接开局+删网络依赖+补依赖资源+fighter.base 修复；"
                      "启动失败保留加载页并显示卡点；未签名包需重签安装；"
                      "sha256 0ab7d501b8026de5c835d4d555c97b1c36a8e3eaa80751eede9ccb94a226e2f5；CFBundleVersion=81；BundleID com.hortor.yqzd.local。"),
        "author": "GM888888456",
        "category": "游戏",
        "min_os": "13.0",
    },
    # ================= 分类：游戏（续） =================
    {
        "name": "晴空农场物语",
        "version": "2.0.0",          # CFBundleShortVersionString
        "build": "8",                 # CFBundleVersion（bump 7→8）
        "bid": "com.kairosoft.gm103E",
        "icon": f"{PAGES_BASE}/icons/ph-icon-120.png",
        "desc": ("晴空农场物语（Pocket Harvest）v2.0.0 简中+真横屏 v8：横屏对因修复——根因为真旋转走"
                 "独立配置机制（CheckScreenRotation/CONFIG_ORIENTATION/正式版门控）而非 orientation 字段；"
                 "v8 强制点组合最大化（orientation 双字段+静态初值=4 + autorotate 旋转权限全开）。"
                 "1326 条简中保留。CFBundleVersion bump 至 8。"
                 "arm64 thin，ldid 重签，全能签/轻松签签名后即可安装。"),
        "ipa": "https://github.com/GM888888456/PocketHarvest/releases/download/v2.0.0-zh-landscape-v8/PocketHarvest_v2.0.0_zh_landscape_v8_arm64.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/PocketHarvest/releases/download/v2.0.0-zh-landscape-v8/PocketHarvest_v2.0.0_zh_landscape_v8_arm64.ipa",
        "size": "13MB",
        "size_bytes": 13443249,
        "changelog": ("v8：横屏对因修复（真旋转走独立配置机制；强制点组合最大化：orientation 双字段+"
                      "静态初值=4+autorotate 权限全开）+1326 条简中；CFBundleVersion bump 至 8；"
                      "取代 v7/v6/v5/v4/v3/v2/v1 旧版。"),
        "author": "GM888888456",
        "category": "游戏",
        "min_os": "7.0",             # 包内 Info.plist MinimumOSVersion 声明值
    },
    # 亡灵杀手（install-fail 待修，修好后加回，category 游戏）

    {
        "name": "亡灵杀手：夏侯惇",
        "version": "3.3.0.5",        # CFBundleShortVersionString
        "build": "41",                 # CFBundleVersion
        "bid": "com.nhncorp.skundeadck",
        "icon": f"{PAGES_BASE}/icons/us-icon-120.png",
        "desc": ("亡灵杀手：夏侯惇 arm64 破解移植版（UnityFramework 合并，v3.3.0.5 build 41，免费内购）。"
                 "ios-port-v2 修复版：已清零 UnityFramework/主程序旧内嵌签名（修复 embedded 签名校验失败），"
                 "并内置 AppIcon 60x60@2x/@3x 与 CFBundleIcons（不再是白图标）。官方解密包 v1.0.1 为 32 位 armv7，iOS 11+ 无法安装，不收录。"),
        "ipa": "https://github.com/GM888888456/UndeadSlayer/releases/download/ios-port-v2/UndeadSlayer_ios_port_v2c_fixed.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/UndeadSlayer/releases/download/ios-port-v2/UndeadSlayer_ios_port_v2c_fixed.ipa",
        "size": "65MB",
        "size_bytes": 67548654,
        "changelog": ("ios-port-v2c：修复签前 Mach-O 准备失败（主程序+UnityFramework 重铸合法 ad-hoc 内嵌签名，CodeDirectory v2，签名块紧贴 linkedit 无尾部填充）；"
                      "补齐应用图标（AppIcon60x60@2x/@3x + CFBundleIcons）；破解版（免费内购）。"),
        "author": "GM888888456",
        "category": "游戏",
        "min_os": "13.0",
    },
    # ================= 分类：工具 =================
    {
        "name": "DeepSeek Harness",
        "version": "0.2.0",          # CFBundleShortVersionString
        "build": "8",                 # CFBundleVersion（bump 7→8，P3 源头击杀版）                 # CFBundleVersion
        "bid": "online.xkit.harness",
        "icon": f"{PAGES_BASE}/icons/dsh-icon-120.png",
        "desc": ("DeepSeek Harness 复刻版 iOS 客户端：手机全屏连接自己电脑上运行的 Harness；"
                 "多连接管理/钥匙串存储/每连接独立网站数据/外观双向同步/十种界面语言。"
                 "一比一复刻 App Store DeepHarness（online.xkit.harness）。arm64，iOS 17+。"),
        "ipa": "https://github.com/GM888888456/deepharness-ios/releases/download/v0.2.0/DeepHarness-0.2.0.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/deepharness-ios/releases/download/v0.2.0/DeepHarness-0.2.0.ipa",
        "size": "309KB",
        "size_bytes": 316379,
        "changelog": "v0.2.0：源内首个版本（复刻版，含 de/zh-Hans/ja/en 等十语言）。",
        "author": "GM888888456",
        "category": "工具",
        "min_os": "17.0",
    },
    {
        "name": "AstrBot 控制台",
        "version": "0.1.0",          # CFBundleShortVersionString
        "build": "8",                 # CFBundleVersion（bump 7→8，P3 源头击杀版）                 # CFBundleVersion
        "bid": "com.shaobo.astrbotconsole",
        "icon": f"{PAGES_BASE}/icons/astrbot-icon-120.png",
        "desc": ("AstrBot 控制台 iOS 客户端（AstrBotConsole）：连接自建 AstrBot 实例，"
                 "管理会话与插件。arm64，iOS 17+。"),
        "ipa": "https://github.com/GM888888456/Astrbot-iOS/releases/download/v0.1.0/AstrBotConsole-0.1.0.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/Astrbot-iOS/releases/download/v0.1.0/AstrBotConsole-0.1.0.ipa",
        "size": "126KB",
        "size_bytes": 129105,
        "changelog": "v0.1.0：源内首个版本。",
        "author": "GM888888456",
        "category": "工具",
        "min_os": "17.0",
    },
    # DeepSeek Harness（本地 /root/DeepSeek-Harness.ipa / DeepHarness-fixed.ipa，
    #   上传到 release 后按下面模板加条目）：
    # {
    #     "name": "DeepSeek Harness",
    #     "version": "<CFBundleShortVersionString>",
    #     "bid": "<bid>",
    #     "icon": f"{PAGES_BASE}/icons/dsh-icon-120.png",
    #     "desc": "...",
    #     "ipa": "<release 直链>",
    #     "size": "...",
    #     "changelog": "...",
    #     "author": "GM888888456",
    #     "category": "工具",
    #     "min_os": "...",
    # },
    # AstrBot iOS（本地 /root/Astrbot-iOS.ipa / /root/AstrBotConsole.ipa，同上模板）
]

# delisted 条目不进源输出（下架开关：删除条目里的 delisted 标志即恢复上架）
APPS = [a for a in APPS if not a.get("delisted")]


def app_entry(a):
    e = {
        # 名称
        "name": a["name"], "title": a["name"], "appName": a["name"],
        # 版本
        "version": a["version"], "versionName": a["version"],
        "build": a.get("build", ""), "buildVersion": a.get("build", ""),
        # Bundle ID（大小写别名全覆盖）
        "bundleIdentifier": a["bid"], "bundleId": a["bid"], "bundleid": a["bid"],
        "bundleID": a["bid"], "identifier": a["bid"],
        # 图标
        "icon": a["icon"], "iconUrl": a["icon"], "iconURL": a["icon"], "appIcon": a["icon"],
        # 描述
        "desc": a["desc"], "description": a["desc"], "summary": a["desc"],
        # 主键 = GitHub 原始直链；ghproxy 代理保留为别名字段（无代理/直链不通回退）
        "githubUrl": a["ipa"],
        "githubProxyUrl": a.get("proxy", ""), "ghProxyUrl": a.get("proxy", ""),
        "ipa": a["ipa"], "downloadUrl": a["ipa"], "downloadURL": a["ipa"],
        "installUrl": a["ipa"], "url": a["ipa"], "packageUrl": a["ipa"],
        "appUrl": a["ipa"], "ipaUrl": a["ipa"],
        # 大小
        "size": a["size"], "fileSize": a["size"], "sizeText": a["size"], "appSize": a["size"],
        # 作者/分类/系统要求
        "author": a.get("author", ""), "publisher": a.get("author", ""),
        "category": a.get("category", "游戏"),
        "minOSVersion": a.get("min_os", ""), "minimumOSVersion": a.get("min_os", ""),
        # 更新说明
        "update": a.get("changelog", ""), "updateDescription": a.get("changelog", ""),
        "changelog": a.get("changelog", ""), "releaseNotes": a.get("changelog", ""),
        "whatsNew": a.get("changelog", ""),
    }
    return e


def build():
    entries = [app_entry(a) for a in APPS]
    root = {
        "apps": entries,
        "appList": entries,          # 别名键：部分解析器读 appList
        "name": "GM888888456 游戏源",
        "title": "GM888888456 游戏源",
        "updateDate": datetime.date.today().isoformat(),
    }
    data = plistlib.dumps(root, fmt=plistlib.FMT_XML)
    with open("publish/source.plist", "wb") as f:
        f.write(data)
    # 同内容 .xml 副本：GitHub Pages 对 .plist 给 application/octet-stream，
    # 对 .xml 给 application/xml；个别解析器在意 content-type 时可改用 source.xml URL。
    with open("publish/source.xml", "wb") as f:
        f.write(data)
    # 回读校验
    with open("publish/source.plist", "rb") as f:
        back = plistlib.load(f)
    assert len(back["apps"]) == len(APPS)
    print(f"OK: {len(APPS)} app(s) -> publish/source.plist + source.xml ({len(data)} bytes)")


if __name__ == "__main__":
    build()
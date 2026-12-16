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
        "name": "遗弃之地 1.16 A45",
        "version": "1.0.16",
        "build": "60",
        "bid": "com.hortor.yqzd.pvt",
        "icon": f"{PAGES_BASE}/icons/yqzd-icon-120.png",
        "desc": ("遗弃之地 1.16 A45（build60 · 私服版）：与 build59 相同的 pthread QoS 剥 MANAGER 修复（48 字节对齐 LINKEDIT），CFBundleVersion=60 以强制刷新全能签旧 b59 缓存。"
                 "账号密码登录私服；未签名，安装前需重签；与本地版共存。"
                 "SHA-256 9779a7a911aea8b19a839a1ef82e6d68da1cfd24e9fb583e63f28210a6f8d5b4；CFBundleVersion=60；BundleID com.hortor.yqzd.pvt。"),
        "ipa": "https://github.com/GM888888456/AbandonedLand/releases/download/pvt-v1.0.16-b60/yqzd_pvt_v1.0.16_b60.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/AbandonedLand/releases/download/pvt-v1.0.16-b60/yqzd_pvt_v1.0.16_b60.ipa",
        "size": "36MB",
        "size_bytes": 37698916,
        "changelog": ("build60（遗弃之地 1.16 A45）：同 build59 对齐版二进制，版本号递增强制刷新下载缓存。"
                      "未签名，需重签；与本地版共存。"
                      "SHA-256 9779a7a911aea8b19a839a1ef82e6d68da1cfd24e9fb583e63f28210a6f8d5b4；CFBundleVersion=60；BundleID com.hortor.yqzd.pvt。"),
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
        "desc": ("遗弃之地 本地版（单机）build34 slim25：资源本地化+删登录+删网络+聊天框本地 GM（/gold /diamond /ticket /wudi /energy /item /level /maxlevel /all /who /help）；"
                 "补回 audio/pet_dynamic_res/res_movie_clip 及首屏引用纹理/字体/动画分块；新手关 fighter 补 base；加载页保留到真正进游戏，启动失败显示卡点；"
                 "新手关 10101 直接开局（绕过卡死的转盘引导 10015，引导动作异常自动跳过）；"
                 "无服务器无登录直接进游戏；与私服版（com.hortor.yqzd.pvt）共存；未签名包，安装前需重签；"
                 "sha256 52d2825fce12421ae1ff066d4ce4aefa4c020ab28f43e0eb0a6133319276a22f；CFBundleVersion=34；BundleID com.hortor.yqzd.local。"),
        "ipa": "https://github.com/GM888888456/AbandonedLand/releases/download/local-v1.0.16-b34-slim8-test/yqzd_local_v1.0.16_b34_slim25.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/AbandonedLand/releases/download/local-v1.0.16-b34-slim8-test/yqzd_local_v1.0.16_b34_slim25.ipa",
        "size": "416MB",
        "size_bytes": 435937387,
        "changelog": ("本地版 build34 slim25（2026-12-16）：修英雄不普攻与稳定卡第五波——普攻：initialize 后 data.skills 为空，补重建 buildSkill(11000)；波次：updatePhase/updateRounds/phaseBegin 全链 try 容错，任一监听抛错不再截断推进；"
                      "聊天框 GM 增加 /exp 经验指令；沿用引导全局跳过+转盘直接开局+删网络依赖+补依赖资源+fighter.base 修复；"
                      "启动失败保留加载页并显示卡点；未签名包需重签安装；"
                      "sha256 52d2825fce12421ae1ff066d4ce4aefa4c020ab28f43e0eb0a6133319276a22f；CFBundleVersion=34；BundleID com.hortor.yqzd.local。"),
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
        "desc": ("亡灵杀手：夏侯惇 arm64 移植版（UnityFramework 合并，v3.3.0.5 build 41）。"
                 "注意：此包曾在部分设备安装失败（install-fail）；若装不上请更换签名工具/证书重试，"
                 "或等待修复更新。官方解密包 v1.0.1 为 32 位 armv7 二进制，iOS 11+ 无法安装，故不收录。"),
        "ipa": "https://github.com/GM888888456/UndeadSlayer/releases/download/ios-port-v1/UndeadSlayer_ios_port.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/UndeadSlayer/releases/download/ios-port-v1/UndeadSlayer_ios_port.ipa",
        "size": "66MB",
        "size_bytes": 69019172,
        "changelog": ("arm64 合并 UnityFramework 移植版；install-fail 待修，如实标注。"
                      "官方 v1.0.1 解密包为 armv7 32 位，iOS 11+ 装不上，不收录。"),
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
    # ================= 分类：轻松签/全能签 源码与资源 =================
    {
        "name": "轻松签 esign 签名工具+引擎源码",
        "version": "2026.12.16",
        "build": "20261216",
        "bid": "com.esign.tools.qsq-src",
        "icon": "https://gm888888456.github.io/ios-source/icons/dsh-icon-120.png",
        "desc": "轻松签 esign：CLI+校验器+zsign C++引擎（SuperBlob/CodeDirectory/CMS 全套，含自签 p12 链补丁）。",
        "ipa": "https://raw.githubusercontent.com/GM888888456/easysign-qingsongqian/main/dist/esign-cli-and-engine.tar.gz",
        "proxy": "https://gh-proxy.com/https://raw.githubusercontent.com/GM888888456/easysign-qingsongqian/main/dist/esign-cli-and-engine.tar.gz",
        "size": "1MB",
        "size_bytes": 1067786,
        "changelog": "轻松签 esign：CLI+校验器+zsign C++引擎（SuperBlob/CodeDirectory/CMS 全套，含自签 p12 链补丁）。",
        "author": "GM888888456",
        "category": "轻松签源",
        "min_os": "12.0",
    },
    {
        "name": "轻松签 Swift 设备端源码",
        "version": "2026.12.16",
        "build": "20261216",
        "bid": "com.esign.tools.qsq-swift",
        "icon": "https://gm888888456.github.io/ios-source/icons/dsh-icon-120.png",
        "desc": "轻松签 Swift 设备端：Vendor/ZSign + Vendor/OpenSSL + Core/Resigning 全套。",
        "ipa": "https://raw.githubusercontent.com/GM888888456/easysign-qingsongqian/main/dist/qingsongqian-easysign-swift.tar.gz",
        "proxy": "https://gh-proxy.com/https://raw.githubusercontent.com/GM888888456/easysign-qingsongqian/main/dist/qingsongqian-easysign-swift.tar.gz",
        "size": "18MB",
        "size_bytes": 18960057,
        "changelog": "轻松签 Swift 设备端：Vendor/ZSign + Vendor/OpenSSL + Core/Resigning 全套。",
        "author": "GM888888456",
        "category": "轻松签源",
        "min_os": "12.0",
    },
    {
        "name": "轻松签 Python 源码",
        "version": "2026.12.16",
        "build": "20261216",
        "bid": "com.esign.tools.qsq-python",
        "icon": "https://gm888888456.github.io/ios-source/icons/dsh-icon-120.png",
        "desc": "轻松签 Python 版：app_signer/code_signing/dylib_injector/entitlements_manager/tweaks 全套。",
        "ipa": "https://raw.githubusercontent.com/GM888888456/easysign-qingsongqian/main/dist/qingsongqian-easysign-python.tar.gz",
        "proxy": "https://gh-proxy.com/https://raw.githubusercontent.com/GM888888456/easysign-qingsongqian/main/dist/qingsongqian-easysign-python.tar.gz",
        "size": "7MB",
        "size_bytes": 7663238,
        "changelog": "轻松签 Python 版：app_signer/code_signing/dylib_injector/entitlements_manager/tweaks 全套。",
        "author": "GM888888456",
        "category": "轻松签源",
        "min_os": "12.0",
    },
    {
        "name": "全能签 TianTianSign 源码",
        "version": "2026.12.16",
        "build": "20261216",
        "bid": "com.esign.tools.qnq-src",
        "icon": "https://gm888888456.github.io/ios-source/icons/dsh-icon-120.png",
        "desc": "全能签（甜甜签）：Swift UI + SigningCore（zsign submodule + tsign_* C 桥接）。",
        "ipa": "https://raw.githubusercontent.com/GM888888456/quannengqian-resources/main/dist/quannengqian-tiantian-src.tar.gz",
        "proxy": "https://gh-proxy.com/https://raw.githubusercontent.com/GM888888456/quannengqian-resources/main/dist/quannengqian-tiantian-src.tar.gz",
        "size": "110KB",
        "size_bytes": 113003,
        "changelog": "全能签（甜甜签）：Swift UI + SigningCore（zsign submodule + tsign_* C 桥接）。",
        "author": "GM888888456",
        "category": "全能签源",
        "min_os": "12.0",
    },
    {
        "name": "越狱依赖 dylib 资源 1（有根/无根）",
        "version": "2026.12.16",
        "build": "20261216",
        "bid": "com.esign.res.dylib1",
        "icon": "https://gm888888456.github.io/ios-source/icons/dsh-icon-120.png",
        "desc": "注入测试用 arm64 dylib（越狱依赖改写验证用）。",
        "ipa": "https://raw.githubusercontent.com/GM888888456/quannengqian-resources/main/resources/demo1.dylib",
        "proxy": "https://gh-proxy.com/https://raw.githubusercontent.com/GM888888456/quannengqian-resources/main/resources/demo1.dylib",
        "size": "50KB",
        "size_bytes": 51296,
        "changelog": "注入测试用 arm64 dylib（越狱依赖改写验证用）。",
        "author": "GM888888456",
        "category": "全能签源",
        "min_os": "12.0",
    },
    {
        "name": "越狱依赖 dylib 资源 2（有根/无根）",
        "version": "2026.12.16",
        "build": "20261216",
        "bid": "com.esign.res.dylib2",
        "icon": "https://gm888888456.github.io/ios-source/icons/dsh-icon-120.png",
        "desc": "注入测试用 arm64 dylib（越狱依赖改写验证用）。",
        "ipa": "https://raw.githubusercontent.com/GM888888456/quannengqian-resources/main/resources/demo2.dylib",
        "proxy": "https://gh-proxy.com/https://raw.githubusercontent.com/GM888888456/quannengqian-resources/main/resources/demo2.dylib",
        "size": "50KB",
        "size_bytes": 51296,
        "changelog": "注入测试用 arm64 dylib（越狱依赖改写验证用）。",
        "author": "GM888888456",
        "category": "全能签源",
        "min_os": "12.0",
    },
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
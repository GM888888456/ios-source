#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 全能签/轻松签 资源源 source.plist。

追加新应用：在 APPS 列表里加一个 dict，重跑本脚本，git push 即可。
字段用别名全覆盖（name/title/appName、ipa/downloadUrl/... 等），
兼容不同签名 App 的解析键名；多余键会被解析器忽略。
"""
import plistlib, sys, datetime

PAGES_BASE = "https://gm888888456.github.io/ios-source"

APPS = [
    # ================= 分类：游戏 =================
    {
        "name": "遗弃之地",
        "version": "0.1.12",          # IPA 内 CFBundleShortVersionString（官方游戏版本 v1.0.7）
        "bid": "com.hortor.yqzd",
        "icon": f"{PAGES_BASE}/icons/yqzd-icon-120.png",
        "desc": ("遗弃之地 官方 v1.0.7 离线魔改版（v6）：纯单机全功能，网络门拆除，"
                 "离线免登录可玩；含 v5 全部功能：限定兑换62条/批量兑换/库存管理/鬼仆资源本地化/本地结算。"
                 "arm64，iOS 12+，ldid 重签，全能签/轻松签签名后即可安装。"),
        "ipa": "https://github.com/GM888888456/AbandonedLand/releases/download/official-mod-v6/yqzd_mod_v6.ipa",
        "size": "146MB",
        "size_bytes": 153033386,
        "changelog": ("v6（2026-12-12）：网络门拆除——5 处假在线修复，启动不再检查网络、不再要求登录；"
                      "含 v5 全部功能（限定兑换62条/批量/库存/鬼仆资源本地化/本地结算）；基于官方 v1.0.7 制作。"),
        "author": "GM888888456",
        "category": "游戏",
        "min_os": "12.0",
    },
    # ================= 分类：游戏（续） =================
    {
        "name": "晴空农场物语",
        "version": "2.0.0",          # CFBundleShortVersionString（CFBundleVersion=1）
        "bid": "com.kairosoft.gm103E",
        "icon": f"{PAGES_BASE}/icons/ph-icon-120.png",
        "desc": ("晴空农场物语（Pocket Harvest）v2.0.0 简中+真横屏版：机器码级横屏修复"
                 "（Screen.orientation icall 跳板强制 AutoRotation，游戏内容真正横屏填满）"
                 "+1326 条界面串简中。arm64 thin，ldid 重签，全能签/轻松签签名后即可安装。"),
        "ipa": "https://github.com/GM888888456/PocketHarvest/releases/download/v2.0.0-zh-landscape-v2/PocketHarvest_v2.0.0_zh_landscape_v2_arm64.ipa",
        "size": "13MB",
        "size_bytes": 13443735,
        "changelog": ("v2.0.0-zh-landscape-v2（2026-12-12）：真横屏版——机器码级横屏修复"
                      "+1326 条界面串简中；取代旧 v2.0.0-zh-landscape（仅改 plist、运行时仍竖屏）。"),
        "author": "GM888888456",
        "category": "游戏",
        "min_os": "7.0",             # 包内 Info.plist MinimumOSVersion 声明值
    },
    # 亡灵杀手（install-fail 待修，修好后加回，category 游戏）

    # ================= 分类：工具 =================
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


def app_entry(a):
    e = {
        # 名称
        "name": a["name"], "title": a["name"], "appName": a["name"],
        # 版本
        "version": a["version"], "versionName": a["version"],
        # Bundle ID（大小写别名全覆盖）
        "bundleIdentifier": a["bid"], "bundleId": a["bid"], "bundleid": a["bid"],
        "bundleID": a["bid"], "identifier": a["bid"],
        # 图标
        "icon": a["icon"], "iconUrl": a["icon"], "iconURL": a["icon"], "appIcon": a["icon"],
        # 描述
        "desc": a["desc"], "description": a["desc"], "summary": a["desc"],
        # IPA 直链（键名别名全覆盖）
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
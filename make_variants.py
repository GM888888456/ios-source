#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 全能签/轻松签 源格式变体（供 App 内逐个"添加源"试错）。

真实格式依据（挖自公开源仓库，2026-12-12）：
- ESign schema JSON（pgyy-source/tmy-source/kukuyuan，634+ 应用，README 明说"轻松签/全能签格式"）：
  顶层 name/identifier/sourceURL/apps[]；应用 name/bundleIdentifier/developerName/version/
  versionDate/versionDescription/downloadURL/localizedDescription/iconURL/tintColor/size(int)/type(int)
- 全能签自建方言 JSON（qnq-source appstore.json）：
  顶层 name/sourceicon/apps[]/news[]；应用 name/type("4")/version/versionDate/versionDescription/
  bundleId/icon/downUrl/minIos
- 变体 plist/itms 为兜底测试（公开源仓库无一使用，轻松签报"这不是一个软件源"即因吃 JSON）

用法：python3 make_variants.py  → 生成 publish/ 下全部变体文件（遍历 build_source.APPS）
"""
import json
import plistlib
from build_source import APPS, PAGES_BASE

TINT = "E74C3C"
DATE_ISO = "2026-12-12T21:00:00+08:00"
SOURCE_URL = f"{PAGES_BASE}/source.json"


def clean_entry(a):
    """变体 plist 用的干净标准键。"""
    return {
        "name": a["name"], "version": a["version"], "versionName": a["version"],
        "bundleIdentifier": a["bid"], "icon": a["icon"], "iconUrl": a["icon"],
        "desc": a["desc"], "description": a["desc"],
        "ipa": a["ipa"], "downloadUrl": a["ipa"], "size": a["size"],
    }


def esign_app(a):
    """ESign schema（pgyy/tmy/kukuyuan 实测）+ 全能签方言别名键。"""
    return {
        "name": a["name"], "bundleIdentifier": a["bid"],
        "developerName": a.get("author", ""),
        "version": a["version"], "build": a.get("build", ""), "versionDate": DATE_ISO,
        "versionDescription": a.get("changelog", ""),
        "downloadURL": a["ipa"], "githubURL": a["ipa"],
        "githubProxyUrl": a.get("proxy", ""), "ghProxyUrl": a.get("proxy", ""),
        "localizedDescription": a["desc"],
        "iconURL": a["icon"], "tintColor": TINT, "isLanZouCloud": 0,
        "size": a.get("size_bytes", 0), "type": 1,
        # 全能签自建方言别名（qnq-source appstore.json）
        "bundleId": a["bid"], "icon": a["icon"], "downUrl": a["ipa"],
        "minIos": a.get("min_os", ""),
        "githubProxyUrl": a.get("proxy", ""), "ghProxyUrl": a.get("proxy", ""),
    }


def qnq_app(a):
    """全能签自建方言（qnq-source appstore.json 原样 schema）。"""
    return {
        "name": a["name"], "type": "4", "version": a["version"],
        "versionDate": DATE_ISO, "versionDescription": a.get("changelog", ""),
        "bundleId": a["bid"], "icon": a["icon"], "downUrl": a["ipa"],
        "minIos": a.get("min_os", ""),
        "githubProxyUrl": a.get("proxy", ""), "ghProxyUrl": a.get("proxy", ""),
    }


def itms_item(a):
    return {"assets": [
        {"kind": "software-package", "url": a["ipa"]},
        {"kind": "full-size-image", "needs-shine": True, "url": a["icon"]},
        {"kind": "display-image", "needs-shine": True, "url": a["icon"]},
    ], "metadata": {
        "title": a["name"], "bundle-identifier": a["bid"],
        "bundle-version": a["version"], "kind": "software",
        "subtitle": a.get("category", "游戏"),
    }}


def write_plist(name, obj):
    with open(f"publish/{name}", "wb") as f:
        f.write(plistlib.dumps(obj, fmt=plistlib.FMT_XML))


def main():
    cleans = [clean_entry(a) for a in APPS]

    # 1. source_apps.plist：顶层 dict + apps，干净标准键
    write_plist("source_apps.plist", {"apps": cleans})

    # 2. source_array.plist：顶层直接是数组
    write_plist("source_array.plist", cleans)

    # 3. source_list.plist：顶层 dict + list/data/source/items 包装键
    write_plist("source_list.plist",
                {"list": cleans, "data": cleans, "source": cleans,
                 "items": cleans, "name": "GM888888456 游戏源"})

    # 4. source_itms.plist：itms-services 企业分发清单
    write_plist("source_itms.plist", {"items": [itms_item(a) for a in APPS]})

    # 5. source.json：对齐真实 ESign schema，主推源
    with open("publish/source.json", "w", encoding="utf-8") as f:
        json.dump({"name": "GM888888456 游戏源",
                   "identifier": "com.gm888888456.ios-source",
                   "sourceURL": SOURCE_URL,
                   "sourceicon": APPS[0]["icon"], "iconURL": APPS[0]["icon"],
                   "tintColor": TINT,
                   "apps": [esign_app(a) for a in APPS]},
                  f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 6. source_qnq.json：全能签自建方言逐字对齐
    with open("publish/source_qnq.json", "w", encoding="utf-8") as f:
        json.dump({"name": "GM888888456 游戏源", "sourceicon": APPS[0]["icon"],
                   "apps": [qnq_app(a) for a in APPS],
                   "news": [{"title": "源更新",
                             "content": "；".join(a["name"] + " " + a["version"] for a in APPS),
                             "time": "2026-12-12"}]},
                  f, ensure_ascii=False, indent=4)
        f.write("\n")

    print(f"generated variants with {len(APPS)} apps: "
          + " ".join(a["name"] for a in APPS))


if __name__ == "__main__":
    main()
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

APPS = [
    # ================= 分类：游戏 =================
    {
        "name": "遗弃之地(私服版)",
        "version": "1.0.16",          # CFBundleShortVersionString（mod 专用；CFBundleVersion=1，后续私服版更新递增）
        "build": "18",                # CFBundleVersion（bump 16→18，ASLR/Block 指针修复；build17-cave 未挂本源，发布于 yqzd-private-server）
        "bid": "com.hortor.yqzd.pvt",  # 与官方 com.hortor.yqzd 不同号，手机可同装共存
        "icon": f"{PAGES_BASE}/icons/yqzd-icon-120.png",  # 私服包内图标与官方版字节相同（md5 b889f862…）
        "desc": ("私服版——连 103.149.93.127:8443 私服（Node.js，结算/抽卡/商店全在私服算），"
                 "全功能+账号密码登录(可绑手机/邮箱)+GM 聊天指令 /gold /item /pet /book /maxlevel /all /who，"
                 "资源私服下发，与官方共存。需私服可达。build 2 修复连接前原生网络门弹窗"
                 "（四层：AppSDK 28 URL 指私服/SCNetworkReachability 恒可达/HTAF manager 恒可达/JS 假在线）；"
                 "build 3 修复 build 2 启动闪退（code-cave lr 未保存→死循环+栈破坏→写只读 __TEXT 保护故障）；"
                 "build 4 修复 build 3 GDT 广告 SDK 闪退（+[GDTAction start]→ret 短路启动链 + "
                 "-[GDTActionRSAHelper encrypt:]→return nil 中和 RSA 崩溃点）；"
                 "build 5 修复 build 4 弹窗根因（第五条原生路径 0xffea10：currentNetworkStatus/"
                 "currentReachabilityStatus 取 reachability flags，w0==0→不可达→弹窗；cave 强制 34 调用者恒可达）；"
                 "build 6 修复 build 5 游戏卡死根因（客户端 JS manifest TypeError：load-manifest.js 加 v.ok 检查+"
                 "错误 JSON 拒绝；AppSDK 3 处 http 残留官方 host 清零）；"
                 "build 7 弹窗真根因门级击杀——弹窗门是 BTRequestManager 自己的 isReachable@0x7919c"
                 "（build2-6 patch 的 HTAFNetworkReachabilityManager isReachable@0x82294 是另一个类）；"
                 "P1 isReachable→恒可达 + P2 viewDidLoad 门 tbnz→b 双保险）；"
                 "build 8 P3 源头击杀——真机 .ips 实锤弹窗=path(b) HTTP 失败链（POST /sapi/test 404→"
                 "getCryptParams 3s 超时→计数器≥4→showNoNetworkAlert）；P3 showNoNetworkAlert IMP 0x790a8 "
                 "首指令→ret（弹窗永不创建，exit 崩溃路径变死代码）；"
                 "build 9 私服登录 UI——官方 HSDK 登录界面（HTMainLoginVC，微信/Apple 按钮私服环境点了就失败）"
                 "门替换为私服账号+密码登录（UIAlertController：登录→私服 /ucenter-app-server 认证+进游戏；"
                 "取消→匿名身份防卡死）；"
                 "build 10 修复 build9 登录 UI 真机崩溃（.ips：cave 取 NSCF 类双重解引用到 metaclass→"
                 "+[__NSCFConstantString stringWithUTF8String:] unrecognized selector→SIGABRT；"
                 "改单次解引用=类对象，metaclass 链达 NSString 命中）+ login fmtClass 槽位修正；"
                 "build 11 修 build10 崩溃（.ips：stringWithUTF8String: 内部 allocWithZone: unrecognized）——"
                 "字符串构造改 CFStringCreateWithCString（纯 C 调用免 ObjC 派发）+ 修 block movk 移位潜伏 bug"
                 "（b9/b10 flags/invoke 写坏，点按钮即崩）；build 12-14 字符串崩溃修复与账号密码登录 UI 延续；"
                 "build 16（遗弃之地 1.16 A1）：匿名登录+D1 修复 WS close 循环断根，无 cave 无 SIGKILL，"
                 "含 D1+C1+C2 修复；build 17-cave（build16 崩溃修复，发布于 yqzd-private-server，未挂本源，"
                 "已被 build 18 取代）；build 18（2026-12-13）：修 build17 _Block_copy 崩溃——cave handler "
                 "block descriptor/invoke 指针硬编码绝对地址（MOVZ/MOVK 静态 VM address，未考虑 ASLR slide，"
                 "163409.ips 实锤），改 ADRP+ADD PC-relative（slide-safe），AppSDK diff 恰 32 字节（4 slot），"
                 "UUID 不变。"
                 "arm64，iOS 13+；build 18 未签名包，安装前需重签"
                 "（全能签/轻松签本地签名即可，见 release RESIGN-GUIDE）。"),
        "ipa": "https://github.com/GM888888456/AbandonedLand/releases/download/pvt-v1.0.16-b18/yqzd_pvt_v1.0.16_b18.ipa",
        "proxy": GH_PROXY + "https://github.com/GM888888456/AbandonedLand/releases/download/pvt-v1.0.16-b18/yqzd_pvt_v1.0.16_b18.ipa",
        "size": "36MB",
        "size_bytes": 37704495,
        "changelog": ("v1.0.16 build 4（2026-12-13）：修复 build 3 GDT 广点通广告 SDK 启动闪退"
                      "（.ips：-[GDTActionRSAHelper encrypt:] 无效 secretKey 调 SecKeyGetBlockSize raise NSException "
                      "未捕获 abort；patch +[GDTAction start]→ret 短路启动链 + encrypt:→return nil 中和崩溃点）；"
                      "保留 build 3 cave x30 修复与 build 2 四层弹窗修复（28 URL 指私服/SCNetworkReachability 恒可达/"
                      "HTAF 恒可达/JS 假在线）；build 5 修弹窗根因：第五条原生路径 0xffea10"
                      "（currentNetworkStatus/currentReachabilityStatus 取 reachability flags，w0==0→不可达→弹窗；"
                      "trampoline br x16→cave 强制 w0=1+flags=2，34 调用者恒可达，cave stp x29,x30 栈平衡）；"
                      "build 6 修游戏卡死根因（client JS manifest TypeError：hortor/load-manifest.js 加 v.ok 检查+"
                      "错误 JSON/非预期结构拒绝；main.js delegate 加 bundleVers 守卫；AppSDK 3 处 http:// 残留官方 "
                      "host 清零，现 AppSDK hortorgames URL 残留=0）；服务器侧配套 manifest 路由 404→200 "
                      '{"bundleVers":{}}（已装 build5 不重装也生效）+ 全量访问日志 + push_message/gmv2 路由；'
                      "build 7 弹窗门级击杀：真根因=BTRequestManager isReachable@0x7919c"
                      "（HTBaseViewController viewDidLoad 门；build2-6 一直 patch 的是 HTAFNetworkReachabilityManager "
                      "isReachable@0x82294 另一个类，故五版仍弹）；P1 isReachable@0x7919c→mov w0,#1;ret"
                      "（覆盖 viewDidLoad/readPlist/upload 三门）+ P2 viewDidLoad 门 0x3d420 tbnz→b"
                      "（无条件跳过弹窗）；path(b) 已排除（真机会话私服日志零 BTRequestManager 流量）；"
                      "build 8 P3 源头击杀：真机 .ips 实锤弹窗=path(b) HTTP 失败链"
                      "（POST /sapi/test 404→getCryptParams/tryGetCryt 3s 超时→计数器≥4→performSelector "
                      "showNoNetworkAlert；确定按钮 handler=exit 期间 C++ 析构 PAC 失败崩溃）；"
                      "P3 showNoNetworkAlert IMP 0x790a8 首指令→ret（两触发点共用入口，弹窗永不创建）；"
                      "保留 b7 P1/P2；服务器平台代理回源非 200→通用成功兜底；"
                      "build 9 私服登录 UI：官方 HSDK 登录界面（HTMainLoginVC 微信/Apple，私服环境点了就失败）"
                      "唯一显示门 -[HTLoginUtils pushLoginVCisOutOPen:withHandler:] 0x5e5e8 首指令→b cave，"
                      "cave 构建 UIAlertController 私服登录（标题「遗弃之地-私服登录」+账号/密码输入框+登录/取消）；"
                      "登录→GET 私服 /ucenter-app-server/v1/account/login?accountNum=&password=（yqzd-auth token 信封）"
                      "+原生桥 sendMessage(\"user-visitorlogin\", meta.errCode=0)→JS weakLogin resolve→进游戏；"
                      "取消→匿名身份（pvt_fake_user）防卡死；官方登录界面永不显示；build6/7/8 patch 全保持。"
                      "build 10 修 build9 真机崩溃：.ips 实锤 +[__NSCFConstantString stringWithUTF8String:] "
                      "unrecognized selector sent to class（cave 取 NSCF 类双重解引用→metaclass→"
                      "root-metaclass 链无此方法）；修复=单次解引用（类对象→metaclass 超类链达 "
                      "M(NSString) 命中）+ login fmtClass 加载槽位修正（[sp+0x40]→[sp+0x08]）；"
                      "私服登录 UI 功能不变；build 11-14 字符串崩溃修复与账号密码登录 UI 延续；"
                      "build 16（遗弃之地 1.16 A1，2026-12-13）：匿名登录+D1 修复 WS close 循环断根，"
                      "无 cave 无 SIGKILL，含 D1+C1+C2 修复；未签名包需重签安装。"
                      "build 17-cave（build16 崩溃修复，发布于 yqzd-private-server，未挂本源）与 build 16 "
                      "均已被 build 18 取代（superseded）；"
                      "build 18（2026-12-13）：修 build17 _Block_copy 崩溃——cave handler 的 block "
                      "descriptor/invoke 指针硬编码绝对地址（MOVZ/MOVK 静态 VM address，未考虑 ASLR slide，"
                      "163409.ips 实锤：x8=0x15CB970 静态 descriptor 未 slide，AppSDK slide=0x104AEC000），"
                      "改 ADRP+ADD PC-relative（slide-safe）；AppSDK diff 恰 32 字节（4 slot），UUID 不变；"
                      "build16 匿名登录+D1 等全部前序修复保持；未签名包需重签安装。"
                      "取代离线版 v7（用户定替换不并存）。CFBundleVersion=18，后续更新递增。"),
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
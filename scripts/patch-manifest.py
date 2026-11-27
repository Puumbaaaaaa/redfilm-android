#!/usr/bin/env python3
"""在 Capacitor 生成的 AndroidManifest.xml 里声明相机权限。

拍立得/instax 扫描需要 getUserMedia，Android WebView 只有在清单里
声明了 CAMERA 才会响应页面的取流请求（运行时授权由 Capacitor 的
BridgeWebChromeClient 负责弹窗）。
"""
import pathlib
import sys

manifest = pathlib.Path("android/app/src/main/AndroidManifest.xml")
if not manifest.exists():
    sys.exit(f"manifest not found: {manifest}")

src = manifest.read_text(encoding="utf-8")

if "android.permission.CAMERA" in src:
    print("CAMERA permission already declared, nothing to do")
    sys.exit(0)

inject = (
    '    <uses-permission android:name="android.permission.CAMERA" />\n'
    '    <uses-feature android:name="android.hardware.camera" android:required="false" />\n'
    '    <uses-feature android:name="android.hardware.camera.autofocus" android:required="false" />\n'
)

marker = "<application"
idx = src.find(marker)
if idx == -1:
    sys.exit("<application> tag not found, manifest layout changed")

line_start = src.rfind("\n", 0, idx) + 1
manifest.write_text(src[:line_start] + inject + src[line_start:], encoding="utf-8")
print("CAMERA permission injected")

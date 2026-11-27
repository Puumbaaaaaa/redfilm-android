# RedFilm 安卓打包指南

本压缩包已配置好 **Capacitor 6 + GitHub Actions 云端编译 + PWA 离线支持**，包含最新的 `www/index.html` 与应用图标。

## 方式一：零本地环境，用 GitHub 云端自动生成 APK（推荐）
1. 在 GitHub 新建一个仓库，把本压缩包解压后的全部文件上传到仓库根目录。
2. 进入仓库顶部的 **Actions** 页面，等待 `Build RedFilm Android APK` 运行完成（约 3 分钟）。
3. 在运行结果底部的 **Artifacts** 中下载 `RedFilm-Android-APK`，解压即可得到 `app-debug.apk`，传到安卓手机直接安装。

## 方式二：在自己电脑用 Android Studio 本地打包
需要安装 Node.js 18+ 与 Android Studio：
```bash
npm install
npx cap add android
npx cap sync android
npx cap open android
```
打开 Android Studio 后，点击顶部菜单 `Build -> Build Bundle(s) / APK(s) -> Build APK(s)` 即可生成安装包。

## 方式三：免打包直接作为 PWA 安装到手机桌面
把 `www/` 目录上传到任意 HTTPS 静态托管（如 GitHub Pages / Vercel / Cloudflare Pages），在安卓 Chrome 打开后点击右上角菜单「添加到主屏幕」，即可全屏离线运行。

# 音频歌词同步播放器 - Electron 客户端版本

这是音频歌词同步播放器的 Electron 桌面客户端版本。

## 功能特点

- 🖥️ **桌面应用** - 独立的桌面应用程序，无需浏览器
- 📁 **文件管理** - 通过菜单栏快速打开音频和歌词文件
- 🎨 **原生体验** - 使用 Electron 提供原生桌面应用体验
- 🔒 **安全隔离** - 使用 contextIsolation 确保安全性

## 安装依赖

```bash
npm install
```

## 开发运行

```bash
npm start
```

## 打包应用

### Windows
```bash
npm run build:win
```

### macOS
```bash
npm run build:mac
```

### Linux
```bash
npm run build:linux
```

打包后的文件会在 `dist` 目录中。

## 使用说明

1. 启动应用后，可以通过菜单栏的"文件"菜单打开音频和歌词文件
2. 也可以使用快捷键：
   - `Ctrl+O` (Windows/Linux) 或 `Cmd+O` (macOS) - 打开音频文件
   - `Ctrl+L` (Windows/Linux) 或 `Cmd+L` (macOS) - 打开歌词文件
3. 其他功能与 Web 版本相同

## 技术栈

- Electron - 跨平台桌面应用框架
- HTML/CSS/JavaScript - 前端界面

## 注意事项

- 首次运行需要安装依赖：`npm install`
- 打包需要安装 electron-builder：`npm install -D electron-builder`
- 图标文件需要放在项目根目录（icon.png, icon.ico, icon.icns）

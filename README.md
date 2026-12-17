# GitHub Status Tray

一个轻量的 Windows 系统托盘工具，实时监测 GitHub 连通性并通过图标颜色与弹窗直观反馈状态。

## 功能特性

- 🟢 **绿色图标** — GitHub 可正常连接
- 🔴 **红色图标** — GitHub 无法连接
- 🪟 **连通弹窗** — GitHub 从不可用变为可用时，自动弹出置顶窗口提示「可以进入 GitHub 啦！」，不用一直盯着右下角
- 每 30 秒自动检测一次
- 右键菜单支持手动检测和退出
- 鼠标悬停显示当前状态文字

## 弹窗说明

- 只在状态由「不可用 / 启动首次检查」变为「可连接」时弹一次；持续连通期间不会每 30 秒重复弹。
- Windows 下使用系统原生置顶消息框（`MessageBoxW`，带信息图标、置顶、自动抢焦点），点「确定」即可关闭；弹窗在后台线程中弹出，不影响继续检测。
- 同一时间最多存在一个弹窗，避免手动检测与定时检测重叠时连弹多个。
- 非 Windows 平台退回系统托盘通知（`icon.notify`）。
- 启动时 GitHub 已经可连接是否也弹窗，由 `POPUP_ON_STARTUP` 控制（默认 `True`）。

## 快速开始

### 方式一：直接运行（需 Python 环境）

```bash
pip install -r requirements.txt
python main.py
```

### 方式二：使用打包好的 exe

直接下载最新 Release 中的 `GitHubStatus.exe`（含连通弹窗功能），双击运行，无需安装 Python：

https://github.com/Jinping557/github-net-test/releases/latest

> `dist/GitHubStatus.exe` 是旧版本打包产物（无弹窗）；带弹窗提示的新版在 Releases 中提供。

## 打包为 exe

```bash
pip install pyinstaller
python -m PyInstaller --onefile --noconsole --name "GitHubStatus" main.py
```

打包产物位于 `dist/GitHubStatus.exe`。

推送到 `main` 分支后，仓库的 GitHub Actions（`.github/workflows/build-windows.yml`）会自动在 `windows-latest` 上重新打包，并把新的 `GitHubStatus.exe` 覆盖上传到 Release `v1.1.0`（也可在 Actions 页面手动触发）。

## 依赖

| 库 | 用途 |
|---|---|
| pystray | 系统托盘图标管理 |
| Pillow | 动态生成状态图标 |
| requests | HTTP 连通性检测 |

弹窗使用 Python 标准库 `ctypes` 调用 Windows API，无需额外依赖。

## 配置

在 `main.py` 顶部可调整以下参数：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `CHECK_INTERVAL` | 30 | 自动检测间隔（秒） |
| `GITHUB_URL` | https://github.com | 检测目标地址 |
| `REQUEST_TIMEOUT` | 10 | 请求超时时间（秒） |
| `POPUP_TITLE` | `GitHub 已连接` | 弹窗标题 |
| `POPUP_MESSAGE` | `可以进入 GitHub 啦！` | 弹窗正文 |
| `POPUP_ON_STARTUP` | `True` | 启动时若已连通是否也弹窗 |

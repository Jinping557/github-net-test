# GitHub Status Tray

一个轻量的 Windows 系统托盘工具，实时监测 GitHub 连通性并通过图标颜色直观反馈状态。

## 功能特性

- 🟢 **绿色图标** — GitHub 可正常连接
- 🔴 **红色图标** — GitHub 无法连接
- 每 30 秒自动检测一次
- 右键菜单支持手动检测和退出
- 鼠标悬停显示当前状态文字

## 快速开始

### 方式一：直接运行（需 Python 环境）

```bash
pip install -r requirements.txt
python main.py
```

### 方式二：使用打包好的 exe

双击 `dist/GitHubStatus.exe` 即可运行，无需安装 Python。

## 打包为 exe

```bash
pip install pyinstaller
python -m PyInstaller --onefile --noconsole --name "GitHubStatus" main.py
```

打包产物位于 `dist/GitHubStatus.exe`。

## 依赖

| 库 | 用途 |
|---|---|
| pystray | 系统托盘图标管理 |
| Pillow | 动态生成状态图标 |
| requests | HTTP 连通性检测 |

## 配置

在 `main.py` 顶部可调整以下参数：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `CHECK_INTERVAL` | 30 | 自动检测间隔（秒） |
| `GITHUB_URL` | https://github.com | 检测目标地址 |
| `REQUEST_TIMEOUT` | 10 | 请求超时时间（秒） |

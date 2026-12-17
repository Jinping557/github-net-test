import ctypes
import sys
import threading
import time

import pystray
import requests
from PIL import Image, ImageDraw

CHECK_INTERVAL = 30
GITHUB_URL = "https://github.com"
REQUEST_TIMEOUT = 10

# 连上 GitHub 时的弹窗提示
POPUP_TITLE = "GitHub 已连接"
POPUP_MESSAGE = "可以进入 GitHub 啦！"
POPUP_ON_STARTUP = True  # 启动时若已连通，是否也弹窗提示


def create_icon_image(color):
    size = 64
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    margin = 4
    draw.ellipse(
        [margin, margin, size - margin, size - margin],
        fill=color,
        outline=(255, 255, 255, 180),
        width=2,
    )
    return image


def check_github():
    try:
        response = requests.get(GITHUB_URL, timeout=REQUEST_TIMEOUT)
        return response.status_code == 200
    except (requests.ConnectionError, requests.Timeout, requests.RequestException):
        return False


def show_popup(title, message, icon=None):
    """弹出提示：Windows 用原生置顶消息框，其它平台退回托盘通知。"""
    if sys.platform == "win32":
        MB_OK = 0x00000000
        MB_ICONINFORMATION = 0x00000040
        MB_TOPMOST = 0x00040000
        MB_SETFOREGROUND = 0x00010000
        try:
            ctypes.windll.user32.MessageBoxW(
                0,
                message,
                title,
                MB_OK | MB_ICONINFORMATION | MB_TOPMOST | MB_SETFOREGROUND,
            )
            return
        except Exception:
            pass
    if icon is not None:
        try:
            icon.notify(message, title)
        except Exception:
            pass


class GitHubStatusApp:
    def __init__(self):
        self.connected = None
        self._popup_lock = threading.Lock()
        self._popup_open = False
        self.icon = pystray.Icon(
            name="GitHub Status",
            icon=create_icon_image((128, 128, 128, 255)),
            title="GitHub Status: Checking...",
        )
        self.icon.menu = pystray.Menu(
            pystray.MenuItem("Check Now", self._on_check_now),
            pystray.MenuItem("Exit", self._on_exit),
        )
        self._running = True

    def _show_connected_popup(self):
        """在后台线程弹窗，避免阻塞状态检测；同一时间只保留一个弹窗。"""
        with self._popup_lock:
            if self._popup_open:
                return
            self._popup_open = True

        def worker():
            try:
                show_popup(POPUP_TITLE, POPUP_MESSAGE, self.icon)
            finally:
                with self._popup_lock:
                    self._popup_open = False

        threading.Thread(target=worker, daemon=True).start()

    def _update_status(self):
        previous = self.connected
        connected = check_github()
        self.connected = connected
        if connected:
            self.icon.icon = create_icon_image((0, 200, 0, 255))
            self.icon.title = "GitHub Status: Connected ✓"
            # 仅在「从不可用变为可用」时弹窗（启动即连通由 POPUP_ON_STARTUP 控制）
            if previous is False or (previous is None and POPUP_ON_STARTUP):
                self._show_connected_popup()
        else:
            self.icon.icon = create_icon_image((220, 0, 0, 255))
            self.icon.title = "GitHub Status: Disconnected ✗"

    def _monitor_loop(self):
        while self._running:
            try:
                self._update_status()
            except Exception:
                pass
            time.sleep(CHECK_INTERVAL)

    def _on_check_now(self, icon, item):
        threading.Thread(target=self._update_status, daemon=True).start()

    def _on_exit(self, icon, item):
        self._running = False
        icon.stop()

    def run(self):
        monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        monitor_thread.start()
        self.icon.run()


if __name__ == "__main__":
    app = GitHubStatusApp()
    app.run()

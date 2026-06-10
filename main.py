import threading
import time
import requests
import pystray
from PIL import Image, ImageDraw

CHECK_INTERVAL = 30
GITHUB_URL = "https://github.com"
REQUEST_TIMEOUT = 10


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


class GitHubStatusApp:
    def __init__(self):
        self.connected = None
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

    def _update_status(self):
        connected = check_github()
        self.connected = connected
        if connected:
            self.icon.icon = create_icon_image((0, 200, 0, 255))
            self.icon.title = "GitHub Status: Connected ✓"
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

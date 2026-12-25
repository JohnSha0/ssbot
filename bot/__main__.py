from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import threading

from .screenshotbot import ScreenShotBot


class _HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, *_args):
        return


def _start_health():
    port = int(os.environ.get("PORT", "8000"))
    try:
        srv = HTTPServer(("0.0.0.0", port), _HealthHandler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
    except OSError:
        pass


if __name__ == "__main__":
    _start_health()
    ScreenShotBot().run()

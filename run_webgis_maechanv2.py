# -*- coding: utf-8 -*-
"""
1-Click Local Web-GIS Server for Mae Chan V2 — Interactive 3D Solar Cadastre
Opens http://localhost:8055 cleanly with zero CORS issues.
"""
import os
import webbrowser
import threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

WEB_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = 8055


class QuietHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)


if __name__ == "__main__":
    url = f"http://localhost:{PORT}/index.html"
    print("=" * 64)
    print("  Mae Chan V2 — Interactive 3D Solar Cadastre Web-GIS")
    print(f"  Serving : {WEB_DIR}")
    print(f"  URL     : {url}")
    print("  Press Ctrl+C to stop.")
    print("=" * 64)
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), QuietHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()

#!/usr/bin/env python3
"""
Lightweight local HTTP server for serving output/iptv.m3u to APTV over LAN.
Usage:
    python3 serve.py [--port 8088]
"""

from __future__ import annotations

import argparse
import http.server
import socket
import socketserver
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"


def get_lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


class IPTVHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(OUTPUT_DIR), **kwargs)

    def end_headers(self) -> None:
        if self.path.endswith((".m3u", ".m3u8")):
            self.send_header("Content-Type", "audio/x-mpegurl; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve generated IPTV M3U playlists for APTV.")
    parser.add_argument("--port", type=int, default=8088, help="Port to listen on (default: 8088)")
    parser.add_argument("--bind", default="0.0.0.0", help="Address to bind (default: 0.0.0.0)")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    lan_ip = get_lan_ip()

    print("=" * 60)
    print("IPTV 本地订阅服务已启动！在 APTV 中添加以下任意链接：")
    print(f"  主订阅（含备用线路）: http://{lan_ip}:{args.port}/iptv.m3u")
    print(f"  精简版（单最快线路）: http://{lan_ip}:{args.port}/iptv_single.m3u")
    print("按 Ctrl+C 停止服务")
    print("=" * 60)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer((args.bind, args.port), IPTVHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n已停止服务。")


if __name__ == "__main__":
    main()

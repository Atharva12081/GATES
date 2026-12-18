#!/usr/bin/env python3
"""Serve the defense replay from the repository root using the Python standard library."""

from __future__ import annotations

import argparse
import http.server
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    handler = lambda *values, **kwargs: http.server.SimpleHTTPRequestHandler(  # noqa: E731
        *values, directory=str(ROOT), **kwargs
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    url = f"http://127.0.0.1:{args.port}/defense_2026_10_30/LIVE_DEMO/index.html"
    print(f"GATES-ACT defense replay: {url}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

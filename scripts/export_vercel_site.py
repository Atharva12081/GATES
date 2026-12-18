from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"
OUTPUT = ROOT / "vercel_site" / "index.html"

sys.path.insert(0, str(APP))

from demo_data import load_evidence  # noqa: E402
from terminal_component import build_terminal_html  # noqa: E402


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_terminal_html(load_evidence()), encoding="utf-8")
    print(f"Exported {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()

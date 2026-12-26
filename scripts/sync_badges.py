#!/usr/bin/env python3
"""Regenerates individual clickable SVG badges (keeping version.svg synced with plugin.json)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def make_badge_svg(left_text: str, right_text: str, left_w: int, right_w: int, right_color: str) -> str:
    total_w = left_w + right_w
    left_cx = left_w / 2
    right_cx = left_w + (right_w / 2)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="20" viewBox="0 0 {total_w} 20" '
        f'role="img" aria-label="{left_text}: {right_text}">\n'
        '  <g font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="10.5" fill="#ffffff" '
        'text-anchor="middle" text-rendering="geometricPrecision">\n'
        f'    <rect x="0" y="0" width="{total_w}" height="20" rx="4" fill="{right_color}"/>\n'
        f'    <rect x="0" y="0" width="{left_w}" height="20" rx="4" fill="#334155"/>\n'
        f'    <rect x="{max(0, left_w - 4)}" y="0" width="4" height="20" fill="#334155"/>\n'
        f'    <text x="{left_cx:g}" y="13.5">{left_text}</text>\n'
        f'    <text x="{right_cx:g}" y="13.5">{right_text}</text>\n'
        '  </g>\n'
        '</svg>\n'
    )


def main() -> int:
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    version = str(manifest["version"])
    badges_dir = ROOT / "assets" / "badges"
    badges_dir.mkdir(parents=True, exist_ok=True)

    specs = {
        "license-mit.svg": ("license", "MIT", 50, 42, "#2563eb"),
        "version.svg": ("version", version, 52, 48, "#059669"),
        "agy-strict.svg": ("agy --strict", "0 warnings", 82, 88, "#16a34a"),
        "zero-telemetry.svg": ("trust", "0 telemetry · AST audited", 42, 152, "#0284c7"),
    }
    for filename, args in specs.items():
        (badges_dir / filename).write_text(make_badge_svg(*args), encoding="utf-8", newline="\n")

    print(f"Synced 4 clickable SVG badges -> v{version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

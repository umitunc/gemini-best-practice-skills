#!/usr/bin/env python3
"""Regenerates assets/badges/badges-row.svg from plugin.json["version"]."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def render_badges_svg(version: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="580" height="22" viewBox="0 0 580 22" '
        f'role="img" aria-label="MIT | v{version} | agy strict: 0 warnings | 0 telemetry AST audited">\n'
        '  <g font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="10.5" fill="#ffffff" '
        'text-anchor="middle" text-rendering="geometricPrecision">\n'
        '    <rect x="0" y="1" width="92" height="20" rx="4" fill="#2563eb"/>\n'
        '    <rect x="0" y="1" width="50" height="20" rx="4" fill="#334155"/>\n'
        '    <rect x="46" y="1" width="4" height="20" fill="#334155"/>\n'
        '    <text x="25" y="14.5">license</text>\n'
        '    <text x="71" y="14.5">MIT</text>\n\n'
        '    <rect x="100" y="1" width="100" height="20" rx="4" fill="#059669"/>\n'
        '    <rect x="100" y="1" width="52" height="20" rx="4" fill="#334155"/>\n'
        '    <rect x="148" y="1" width="4" height="20" fill="#334155"/>\n'
        '    <text x="126" y="14.5">version</text>\n'
        f'    <text x="176" y="14.5">{version}</text>\n\n'
        '    <rect x="208" y="1" width="170" height="20" rx="4" fill="#16a34a"/>\n'
        '    <rect x="208" y="1" width="82" height="20" rx="4" fill="#334155"/>\n'
        '    <rect x="286" y="1" width="4" height="20" fill="#334155"/>\n'
        '    <text x="249" y="14.5">agy --strict</text>\n'
        '    <text x="334" y="14.5">0 warnings</text>\n\n'
        '    <rect x="386" y="1" width="194" height="20" rx="4" fill="#0284c7"/>\n'
        '    <rect x="386" y="1" width="42" height="20" rx="4" fill="#334155"/>\n'
        '    <rect x="424" y="1" width="4" height="20" fill="#334155"/>\n'
        '    <text x="407" y="14.5">trust</text>\n'
        '    <text x="504" y="14.5">0 telemetry · AST audited</text>\n'
        '  </g>\n'
        '</svg>\n'
    )


def main() -> int:
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    version = str(manifest["version"])
    out = ROOT / "assets" / "badges" / "badges-row.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_badges_svg(version), encoding="utf-8", newline="\n")
    print(f"Synced {out.relative_to(ROOT)} -> v{version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

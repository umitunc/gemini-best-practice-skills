#!/usr/bin/env python3
"""Zero-output-token triage & UI visual rubric scorer powered by gemini-decision-2.

Usage examples:
  python decision_triage.py --text " arrived cracked " --yes-no is_damaged="Did the item arrive damaged?"
  python decision_triage.py --image ui_desktop.png --ui-ratchet
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import sys
from pathlib import Path


UI_RATCHET_QUESTIONS = {
    "has_overlap_or_clipping": {
        "type": "noul",
        "instructions": "Is there any overlapping text, clipped control, broken icon, or horizontal overflow bug visible?",
    },
    "is_generic_ai_slop": {
        "type": "noul",
        "instructions": "Does the design look like generic cookie-cutter AI slop (random purple gradients, excessive nested status chips, poor visual hierarchy)?",
    },
    "visual_craft_ clear_hierarchy": {
        "type": "noul",
        "instructions": "Does the interface demonstrate senior editorial visual hierarchy, clean spacing rhythm, crisp contrast, and an unmistakable primary action?",
    },
}


def build_input(text: str | None, image_path: Path | None) -> str | list[dict]:
    if not image_path:
        return text or ""
    mime, _ = mimetypes.guess_type(str(image_path))
    mime = mime or "image/png"
    b64 = base64.b64encode(image_path.read_bytes()).decode("utf-8")
    blocks: list[dict] = [
        {
            "type": "image",
            "mime_type": mime,
            "data": b64,
            "resolution": "ultra_high",
        }
    ]
    if text:
        blocks.append({"type": "text", "text": text})
    return blocks


def main() -> int:
    parser = argparse.ArgumentParser(description="Run gemini-decision-2 zero-output-token checks.")
    parser.add_argument("--text", help="Text payload to evaluate.")
    parser.add_argument("--image", type=Path, help="Image path (evaluated at ultra_high resolution).")
    parser.add_argument(
        "--yes-no",
        action="append",
        default=[],
        metavar="KEY=QUESTION",
        help="Add a noul yes/no question (repeatable).",
    )
    parser.add_argument("--ui-ratchet", action="store_true", help="Run standard UI visual QA checks on --image.")
    args = parser.parse_args()

    from google import genai  # Requires: pip install -U "google-genai>=3.8.0"

    questions: dict[str, dict] = {}
    if args.ui_ratchet:
        questions.update(UI_RATCHET_QUESTIONS)
    for item in args.yes_no:
        if "=" not in item:
            parser.error(f"Expected KEY=QUESTION in --yes-no, got: {item}")
        k, q = item.split("=", 1)
        questions[k.strip()] = {"type": "noul", "instructions": q.strip()}

    if not questions:
        parser.error("Provide --ui-ratchet or at least one --yes-no KEY=QUESTION.")

    client = genai.Client(http_options={"api_version": "v1beta"})
    result = client.decisions.create(
        model="gemini-decision-2",
        input=build_input(args.text, args.image),
        questions=questions,
    )

    out = {}
    for key, ans in (result.answers or {}).items():
        out[key] = {
            "noul": round(float(getattr(ans, "noul", 0.0)), 4),
            "confidence": round(float(getattr(ans, "confidence", 0.0)), 4),
        }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

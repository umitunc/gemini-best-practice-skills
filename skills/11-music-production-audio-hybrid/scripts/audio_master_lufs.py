#!/usr/bin/env python3
"""Local FFmpeg EBU R128 two-pass loudness analyzer and -14 LUFS / -1.0 dBTP master normalizer.

Zero token cost, runs 100% locally using ffmpeg's precision loudnorm filter in 2-pass linear mode.
Usage:
  python audio_master_lufs.py input.wav --out master_48k_24bit.wav --lufs -14.0 --tp -1.0
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def measure_loudnorm(input_path: Path, target_i: float, target_tp: float, target_lra: float) -> dict:
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-i",
        str(input_path),
        "-af",
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    matches = re.findall(r"\{\s*\"input_i\"[\s\S]*?\}", proc.stderr)
    if not matches:
        raise RuntimeError(f"Failed to parse loudnorm JSON from ffmpeg stderr:\n{proc.stderr[-800:]}")
    return json.loads(matches[-1])


def render_master(
    input_path: Path,
    output_path: Path,
    stats: dict,
    target_i: float,
    target_tp: float,
    target_lra: float,
    sample_rate: int,
) -> None:
    af = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:linear=true:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}"
    )
    cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(input_path),
        "-af",
        af,
        "-ar",
        str(sample_rate),
        "-ac",
        "2",
        "-c:a",
        "pcm_s24le",
        str(output_path),
    ]
    subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Two-pass EBU R128 lossless 24-bit WAV mastering via FFmpeg.")
    parser.add_argument("input", type=Path, help="Source audio file (WAV/FLAC/MP3).")
    parser.add_argument("--out", type=Path, required=True, help="Output 24-bit WAV path.")
    parser.add_argument("--lufs", type=float, default=-14.0, help="Target integrated LUFS (default: -14.0).")
    parser.add_argument("--tp", type=float, default=-1.0, help="Target True Peak dBTP ceiling (default: -1.0).")
    parser.add_argument("--lra", type=float, default=11.0, help="Target Loudness Range LRA (default: 11.0).")
    parser.add_argument("--sr", type=int, default=48000, help="Output sample rate Hz (default: 48000).")
    args = parser.parse_args()

    stats = measure_loudnorm(args.input, args.lufs, args.tp, args.lra)
    print(f"Pass 1 Measured: {stats['input_i']} LUFS | True Peak: {stats['input_tp']} dBTP | LRA: {stats['input_lra']}")
    render_master(args.input, args.out, stats, args.lufs, args.tp, args.lra, args.sr)
    print(f"Pass 2 Master Written: {args.out} ({args.sr} Hz, 24-bit stereo PCM, target {args.lufs} LUFS / {args.tp} dBTP)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

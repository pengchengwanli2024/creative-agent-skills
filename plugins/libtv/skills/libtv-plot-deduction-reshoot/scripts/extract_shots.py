#!/usr/bin/env python3
"""Zero-dependency local video breakdown & POP MV audio segmentation helper (LibTV).

Requires only Python 3 stdlib + ffmpeg/ffprobe.
Subcommands:
  - extract-frames: Extract keyframes by scene-change threshold or explicit timestamps.
  - split-audio:    Split audio into strict continuous non-overlapping segments (default 30s),
                    zero overlap, zero silence padding, preserving exact remainder & metadata.
"""

import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys


def _require_ffmpeg():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("ffmpeg and ffprobe must be installed and on PATH.")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_duration(path: str) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", path,
        ],
        text=True,
    ).strip()
    return float(out)


def cmd_extract_frames(args):
    _require_ffmpeg()
    if not os.path.exists(args.input):
        raise FileNotFoundError(args.input)
    os.makedirs(args.output_dir, exist_ok=True)
    dur = probe_duration(args.input)
    frames = []

    if args.timestamps:
        for idx, ts in enumerate(args.timestamps, start=1):
            out_path = os.path.join(args.output_dir, f"{args.prefix}_{idx:02d}_{ts.replace(':', '-')}.png")
            subprocess.check_call(
                ["ffmpeg", "-y", "-v", "error", "-ss", ts, "-i", args.input, "-frames:v", "1", out_path]
            )
            frames.append({"index": idx, "timestamp": ts, "path": out_path, "sha256": sha256_file(out_path)[:12]})
    else:
        pattern = os.path.join(args.output_dir, f"{args.prefix}_%03d.png")
        vf = f"select='eq(n\\,0)+gt(scene\\,{args.scene_threshold})',showinfo"
        proc = subprocess.run(
            ["ffmpeg", "-y", "-i", args.input, "-vf", vf, "-vsync", "vfr", pattern],
            capture_output=True, text=True, check=True,
        )
        pts_list = []
        for line in proc.stderr.splitlines():
            if "pts_time:" in line:
                part = line.split("pts_time:")[1].split()[0]
                try:
                    pts_list.append(round(float(part), 3))
                except ValueError:
                    pass
        created = sorted(
            f for f in os.listdir(args.output_dir)
            if f.startswith(f"{args.prefix}_") and f.endswith(".png")
        )
        for idx, fname in enumerate(created, start=1):
            fpath = os.path.join(args.output_dir, fname)
            frames.append({
                "index": idx,
                "pts_sec": pts_list[idx - 1] if idx - 1 < len(pts_list) else None,
                "path": fpath,
                "sha256": sha256_file(fpath)[:12],
            })

    print(json.dumps({
        "source": args.input,
        "duration_sec": round(dur, 3),
        "frame_count": len(frames),
        "frames": frames,
    }, indent=2, ensure_ascii=False))


def cmd_split_audio(args):
    """Strict LibTV POP MV contract: continuous 0-30, 30-60, ..., exact remainder, zero overlap, zero padding."""
    _require_ffmpeg()
    if not os.path.exists(args.input):
        raise FileNotFoundError(args.input)
    if args.segment <= 0:
        raise ValueError("--segment must be > 0")

    os.makedirs(args.output_dir, exist_ok=True)
    total_dur = probe_duration(args.input)
    n_segments = max(1, math.ceil(total_dur / args.segment))
    segments = []

    for i in range(n_segments):
        start = i * args.segment
        if start >= total_dur - 1e-4:
            break
        end = min((i + 1) * args.segment, total_dur)
        seg_dur = round(end - start, 3)
        ext = args.format
        out_path = os.path.join(args.output_dir, f"{args.prefix}_{i+1:02d}_{int(start)}s-{int(round(end))}s.{ext}")
        cmd = [
            "ffmpeg", "-y", "-v", "error", "-i", args.input,
            "-ss", f"{start:.3f}", "-to", f"{end:.3f}",
            "-ar", "48000", "-ac", "2",
        ]
        if ext == "wav":
            cmd += ["-c:a", "pcm_s16le", out_path]
        else:
            cmd += ["-c:a", "libmp3lame", "-b:a", "192k", out_path]
        subprocess.check_call(cmd)
        actual_dur = round(probe_duration(out_path), 3)
        segments.append({
            "index": i + 1,
            "start_sec": round(start, 3),
            "end_sec": round(end, 3),
            "expected_sec": seg_dur,
            "actual_sec": actual_dur,
            "path": out_path,
            "sha256": sha256_file(out_path)[:12],
        })

    print(json.dumps({
        "source": args.input,
        "total_duration_sec": round(total_dur, 3),
        "segment_length_sec": args.segment,
        "overlap_sec": 0,
        "silence_padding_sec": 0,
        "segment_count": len(segments),
        "segments": segments,
    }, indent=2, ensure_ascii=False))


def main():
    p = argparse.ArgumentParser(description="LibTV local frame breakdown & strict non-overlapping audio splitter.")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_f = sub.add_parser("extract-frames", help="Extract keyframes by scene-change or timestamps")
    p_f.add_argument("--input", required=True)
    p_f.add_argument("--output-dir", required=True)
    p_f.add_argument("--prefix", default="frame")
    p_f.add_argument("--scene-threshold", type=float, default=0.3)
    p_f.add_argument("--timestamps", nargs="*", help="Explicit timestamps like 00:00:02.5 00:00:11.0")
    p_f.set_defaults(func=cmd_extract_frames)

    p_a = sub.add_parser("split-audio", help="Split audio into strict continuous non-overlapping segments")
    p_a.add_argument("--input", required=True)
    p_a.add_argument("--output-dir", required=True)
    p_a.add_argument("--segment", type=float, default=30.0, help="Segment length in seconds (default: 30)")
    p_a.add_argument("--prefix", default="chunk")
    p_a.add_argument("--format", choices=["wav", "mp3"], default="wav")
    p_a.set_defaults(func=cmd_split_audio)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

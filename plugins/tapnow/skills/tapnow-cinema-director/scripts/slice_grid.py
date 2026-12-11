#!/usr/bin/env python3
"""Deterministic 2x2 / 3x3 / 4x4 contact-sheet slicer (TapNow 快速切分 local tool).

Zero-dependency on macOS/Linux: uses Pillow (PIL) when installed, otherwise falls
back automatically to ffmpeg or macOS built-in `sips`. Outputs numbered PNG tiles
with optional inner border trim and SHA-256 verification.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _get_size_sips(path: str) -> tuple[int, int]:
    out = subprocess.check_output(
        ["sips", "-g", "pixelWidth", "-g", "pixelHeight", path],
        text=True,
        stderr=subprocess.DEVNULL,
    )
    w = int(re.search(r"pixelWidth:\s*(\d+)", out).group(1))
    h = int(re.search(r"pixelHeight:\s*(\d+)", out).group(1))
    return w, h


def _get_size_ffprobe(path: str) -> tuple[int, int]:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=width,height", "-of", "csv=s=x:p=0", path,
        ],
        text=True,
    ).strip()
    w_s, h_s = out.split("x")
    return int(w_s), int(h_s)


def _select_backend() -> str:
    try:
        import PIL.Image  # noqa: F401
        return "pil"
    except ImportError:
        pass
    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        return "ffmpeg"
    if shutil.which("sips"):
        return "sips"
    raise RuntimeError("No image backend available (install Pillow, ffmpeg, or run on macOS with sips).")


def slice_grid(input_path: str, rows: int, cols: int, output_dir: str,
               prefix: str = "shot", trim_px: int = 0) -> dict:
    if rows < 1 or cols < 1:
        raise ValueError("rows and cols must be >= 1")
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input not found: {input_path}")

    backend = _select_backend()
    os.makedirs(output_dir, exist_ok=True)
    src_hash = sha256_file(input_path)

    pil_im = None
    if backend == "pil":
        from PIL import Image
        pil_im = Image.open(input_path)
        w, h = pil_im.size
    elif backend == "ffmpeg":
        w, h = _get_size_ffprobe(input_path)
    else:
        w, h = _get_size_sips(input_path)

    cell_w = w / cols
    cell_h = h / rows

    tiles = []
    idx = 1
    for r in range(rows):
        for c in range(cols):
            x0 = int(round(c * cell_w)) + trim_px
            y0 = int(round(r * cell_h)) + trim_px
            x1 = int(round((c + 1) * cell_w)) - trim_px
            y1 = int(round((r + 1) * cell_h)) - trim_px
            tw, th = x1 - x0, y1 - y0
            if tw <= 0 or th <= 0:
                raise ValueError(f"trim_px={trim_px} exceeds cell size ({cell_w:.1f}x{cell_h:.1f})")

            out_name = f"{prefix}_{idx:02d}_r{r+1}c{c+1}.png"
            out_path = os.path.join(output_dir, out_name)

            if backend == "pil":
                tile = pil_im.crop((x0, y0, x1, y1))
                tile.save(out_path, format="PNG")
                out_w, out_h = tile.size
            elif backend == "ffmpeg":
                subprocess.check_call(
                    [
                        "ffmpeg", "-y", "-v", "error", "-i", input_path,
                        "-vf", f"crop={tw}:{th}:{x0}:{y0}", "-frames:v", "1", out_path,
                    ]
                )
                out_w, out_h = _get_size_ffprobe(out_path)
            else:
                # macOS sips: --cropOffset takes (offsetY, offsetX); --cropToHeightWidth takes (height, width)
                subprocess.check_call(
                    [
                        "sips", "-s", "format", "png",
                        "--cropOffset", str(y0), str(x0),
                        "--cropToHeightWidth", str(th), str(tw),
                        input_path, "--out", out_path,
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                out_w, out_h = _get_size_sips(out_path)

            tile_hash = sha256_file(out_path)
            if tile_hash == src_hash:
                raise RuntimeError(f"Sliced tile {out_path} unexpectedly matches source hash")
            tiles.append({
                "index": idx,
                "row": r + 1,
                "col": c + 1,
                "path": out_path,
                "width": out_w,
                "height": out_h,
                "sha256": tile_hash[:12],
            })
            idx += 1

    return {
        "backend": backend,
        "source": input_path,
        "source_size": [w, h],
        "source_sha256": src_hash[:12],
        "grid": f"{rows}x{cols}",
        "trim_px": trim_px,
        "tile_count": len(tiles),
        "tiles": tiles,
    }


def main():
    p = argparse.ArgumentParser(description="Slice a 2x2 / 3x3 / 4x4 contact sheet into individual PNG tiles.")
    p.add_argument("--input", required=True, help="Path to contact-sheet image")
    p.add_argument("--grid", default="3x3", help="Grid dimensions as RxC (e.g. 2x2, 3x3, 4x4)")
    p.add_argument("--output-dir", required=True, help="Directory for sliced PNG tiles")
    p.add_argument("--prefix", default="shot", help="Output filename prefix")
    p.add_argument("--trim", type=int, default=0, help="Inner border pixels to trim per side (removes gridlines)")
    args = p.parse_args()

    try:
        r_str, c_str = args.grid.lower().split("x")
        rows, cols = int(r_str), int(c_str)
    except Exception:
        print(f"Error: invalid --grid '{args.grid}', expected format like 3x3", file=sys.stderr)
        sys.exit(2)

    result = slice_grid(args.input, rows, cols, args.output_dir, args.prefix, args.trim)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

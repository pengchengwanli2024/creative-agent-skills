---
name: tapnow-cinema-director
description: Use when directing cinematic AI films, unbroken one-take continuous tracking shots, 9-grid multi-angle storyboards, cinema camera/lens look development, 3D white-box blocking pre-vis, or 3D multi-angle and spherical relighting across TapNow, Kling AI, Lovart, and invideo.
---

# TapNow Cinema Director

Distills TapNow's pro-film toolkit (`Lens` 4-wheel cinema camera controls, `白模视频预演` 3D pre-vis, `一镜到底成片`, `九宫格多景别` + `快速切分 2×2/3×3/4×4`, `打光` 3D spherical relighting, and `多角度` camera orbit) onto your local stack.

## Required Directing Pipeline (Zero Wasted Video Credits)

1. **Live Pre-Flight & Budget Routing**:
   - Run `kling-ai:who_am_i` + `kling-ai:query_membership_and_credits` and `invideo:current_user`.
   - Route video rendering honestly by live quota: if Kling is `NORMAL` tier (`720p SDR` / low balance), disclose it and route high-res renders to **TapNow** (`app.tapnow.ai`, Seedance 2.5 / Kling 4.0 / Wan 3.0) or **Lovart** (when funded), reserving **invideo MCP** for timeline assembly, grade, and sound.
2. **Stage 1 — 3D White-Box Pre-Vis First (`白模视频预演`)**:
   - Before rendering photorealistic video on complex blocking/tracking shots, lock spatial layout, camera trajectory, speed, and beat timing in a **$0 3D white-box pre-vis** (Three.js/HTML preview or TapNow `白模视频预演` / `3D 片场 智能预演`, OR a timed still animatic in `invideo`). Never burn video credits to discover broken blocking.
3. **Stage 2 — 4-Wheel Cinema Camera Optics (`Lens On/Off`)**:
   - Replace generic filler ("8k cinematic") with TapNow's concrete 4-wheel optical spec locked verbatim across every shot:
     - **Camera Body**: e.g., `IMAX Film Camera`, `Arricam LT`, `ArriFlex 435`
     - **Cinema Lens**: e.g., `Arri Signature Prime`, `Panavision C-series / Primo`, `Cooke S4 / Panchro`, `Canon K-35`, `Hawk Class X`
     - **Focal Length**: `35mm` / `50mm` / `85mm` / `125mm+`
     - **Aperture**: `f/1.4` (shallow isolation), `f/4` (balanced narrative), `f/11` (deep architectural scale)
   - Never contradict aspect/lens formats — lock ONE coherent format (e.g., `2.39:1` anamorphic OR `1.90:1` IMAX 65mm).
4. **Stage 3 — Unified Contact-Sheet Generation + Deterministic Slicing (`九宫格` + `快速切分`)**:
   - Lock canonical Hero Subject + Environment plates first (bind subject via `kling-ai:element_create` or TapNow `主体库`).
   - Generate all 9 multi-angle storyboard shots in **ONE unified `3×3` contact sheet** (locking lighting, palette, wardrobe, and product geometry simultaneously at 1/9 the cost), then deterministically slice into 9 individual PNG frames via TapNow `快速切分 3×3` or locally:
     ```bash
     python3 scripts/slice_grid.py --input storyboard_3x3.png --grid 3x3 --output-dir outputs/shots --trim 4
     ```
   - Use TapNow's **`打光`** (3D spherical light position + `2000K–8000K` Kelvin + rim toggle) or **`多角度`** (rotation/tilt/wide sliders) — or Lovart `变清晰` — to refine only the key anchor tiles before video rendering.
5. **Stage 4 — Unbroken One-Take Chaining (`一镜到底成片`)**:
   - Split a 20–30s continuous take into 4–6s segments (`首尾帧` First/Last Frame mode in TapNow or Kling `image_to_video` `first_image`/`tail_image`).
   - **Exact Tail→Head Frame Bridge**: Extract the sharpest final frame of Segment `N` (`ffmpeg` or video `截帧`) as the exact `first_image` of Segment `N+1`, hiding seams behind natural choreography (pillar pass, whip-pan, mist, floor skim).
   - **Single-Submission Approval**: Confirm exact segment count, models, resolution, and Tapies/credits before rendering; zero blind auto-retries on timeout/failure (poll task status first).
6. **Stage 5 — Mastering in `invideo MCP`**:
   - Stitch segments (`new_project` → `new_timeline` → `add_media` → `edit_timeline`), match speed ramps/motion-blur overlaps, apply unified LUT/grain, sync Foley + ambience + score, inspect via `check_timeline` + `capture` (`read_file`), then `export`.

## Functional & Engineering Architecture

### 4-Wheel Optical & Lighting Data Contract (`cinema-shot-spec.json`)
```json
{
  "optical_lock": {
    "camera_body": "Arricam LT",
    "cinema_lens": "Cooke S4",
    "focal_mm": 50,
    "aperture": "f/2.0",
    "aspect_ratio": "2.39:1"
  },
  "lighting_3d": { "azimuth_deg": 45, "elevation_deg": 35, "kelvin": 5200, "rim_light": true },
  "contact_sheet": { "grid": "3x3", "trim_px": 4, "slicer_cmd": "scripts/slice_grid.py" },
  "one_take_segments": [
    { "seg": 1, "duration_sec": 5, "first_frame": "shot_01.png", "tail_frame": "shot_02.png", "seam_mask": "pillar_pass" }
  ]
}
```

### Model Routing, Failure Recovery & QA Gates
- **Model Capability Routing**: Use $0 Three.js/HTML white-box for camera blocking; TapNow `Lens` / `3×3` image models for locked multi-angle keyframes; TapNow `Seedance 2.5`/`Kling 4.0`/`Wan 3.0` (or Kling MCP `image_to_video` `first_image`/`tail_image`) for 4–6s segments; `invideo MCP` for seamless assembly and grade.
- **Failure Recovery**: Visible seam pop between segments → re-extract sharper pre-blur tail frame (`ffmpeg -sseof -0.15`), shorten segment to 4s, or add 4-frame whip-pan motion-blur bridge in `invideo`; lighting jump across angles → apply TapNow 3D `打光` with locked Kelvin before video gen; gridline bleed after slicing → re-run `slice_grid.py --trim 6`.
- **Batch & QA Criteria**: 1 `3×3` generation + deterministic `slice_grid.py` (verifying `tile_count == 9`, non-zero dimensions, and 9 unique `sha256 != source_sha256`), consistent aspect lock across all segments (never mix `2.39:1` with `1.90:1`), and `invideo:check_timeline` + `capture` frame review via `read_file`.

---
name: tapnow-code-video-pipeline
description: Use when creating kinetic typography videos, animated UI icon showcases, data/metric launch reels, exact brand-color motion graphics, editable parametric marketing videos, or interactive Three.js 3D product orbits and white-box pre-vis scenes using Remotion, Three.js, TapNow Fable Lab, and invideo.
---

# TapNow Code-Driven & Hybrid Video Pipeline

Distills TapNow's **`Fable 5.2 Lab` (`fable-code-video-studio`)**, **`白模视频预演` (`whitebox-to-film`)**, **`Icon 动画制作`**, **`动态文字视频设计`**, and **`3D 交互网页设计`** onto your local **Remotion + Three.js + `remotion-to-invideo` + `invideo MCP`** stack.

## Decision Gate: Code Rendering vs. Neural Diffusion Video

- **Use Deterministic Code Rendering (NEVER end-to-end text-to-video AI)** when the deliverable requires:
  - Crisp kinetic typography, dense feature callouts, or exact CJK/Latin labels
  - Exact brand HEX color fidelity (`#RRGGBB`) and razor-sharp vector/SVG icons
  - Editable numbers, copy, or timing parameters for marketing teams next week
  - Shared interactive 3D web hero + exported launch video, OR a **$0 3D white-box spatial pre-vis** before neural film rendering.
- **Hybrid Neural Layer (Optional Only)**: Use Kling/Lovart/TapNow diffusion clips strictly for ambient backdrop textures or photorealistic B-roll placed **behind** crisp deterministic foreground layers — never let diffusion render UI chrome or metrics.

## Required Pipeline (Connected to Your Installed Skills)

1. **Typed Parameter Card Schema (`config.schema.ts` + `video-config.json`)**:
   - Mirror TapNow `Fable 5.2 Lab`'s editable parameter cards: externalize ALL brand HEX colors, font families, callout titles/numbers, scene durations, and orbit angles into a single JSON + Zod schema (`inputProps`) so marketers tweak numbers without touching animation code.
2. **Deterministic Scene Graph (`Remotion` + `@remotion/three`)**:
   - Invoke your installed **`remotion`** skill conventions for modular frame-driven scenes (`useCurrentFrame()`, `spring()`, `interpolate()`, `<TransitionSeries>` — **never** wall-clock `requestAnimationFrame` or `setTimeout`).
   - Build kinetic typography and animated SVG icons with exact CSS/Tailwind HEX tokens.
   - Build the interactive 3D product orbit in **Three.js / React Three Fiber (`@remotion/three`)**, projecting 3D anchor coordinates to 2D crisp HTML/SVG callout badges (so the same React Three.js component works both interactively on the landing page AND renders frame-accurately to MP4!).
   - *White-Box Pre-Vis Mode*: When planning a photorealistic AI video, first render a fast low-poly white-box Three.js camera pass to lock camera path, focal length, and beat timing at **$0 generation cost** before committing video credits.
3. **Multi-Aspect Render & Deterministic Visual QA**:
   - Render clean 60fps MP4 (`16:9` + `1:1` / `9:16` as needed) via `npx remotion render`.
   - Extract key frames (`ffmpeg` or `npx remotion still`) and **visually inspect via `read_file`** to verify exact HEX palette, zero callout clipping/overlap across all 12 labels, and clean motion readability.
4. **Audio, Grade & Final Mastering (`remotion-to-invideo` + `invideo MCP`)**:
   - Follow your installed **`remotion-to-invideo`** skill: upload the rendered Remotion MP4 to **`invideo MCP`**, add frame-synced UI micro-SFX, music bed, optional voiceover with audio ducking, captions, and unified finishing grade, verify with `invideo:check_timeline` + `invideo:capture` (`read_file`), and run final `invideo:export`.

## Functional & Engineering Architecture

### Parametric Video Data Contract (`video-config.json` + Zod)
```json
{
  "composition_id": "ProductOrbitLaunch",
  "fps": 60,
  "aspect_variants": ["16:9", "1:1", "9:16"],
  "brand_tokens": { "bg_hex": "#0B0F17", "accent_hex": "#38BDF8", "font_sans": "Inter, Noto Sans SC" },
  "callouts": [{ "id": "c1", "anchor_3d": [0.4, 0.8, 0.2], "label": "4K 60fps", "enter_frame": 45 }],
  "mode": "production_mp4"
}
```

### Hybrid Rendering Engine, Failure Recovery & Batch Sweep
- **Deterministic vs. Diffusion Boundary**: Render 100% of typography, UI chrome, charts, SVG icons, and 3D product orbits in `Remotion` + `@remotion/three`; restrict neural diffusion clips (Kling/TapNow/Lovart) strictly to ambient backdrop layers placed behind code foregrounds.
- **Batch Multi-SKU / Multi-Locale Render Sweep**: Loop `npx remotion render <CompId> out/<sku>_<ratio>.mp4 --props=configs/<sku>.json` to generate deterministic, zero-hallucination variations across SKUs, prices, and languages at $0 diffusion credit cost.
- **Failure Recovery & QA Gates**: Flickering or non-deterministic frame jitter → replace any `requestAnimationFrame`/`Math.random()` with pure `useCurrentFrame()` + `random(seed)`; 3D-to-2D callout collision → clamp projected screen coordinates with bounding-box collision solver and verify via `npx remotion still` + `read_file` across peak keyframes before `invideo MCP` audio mastering.

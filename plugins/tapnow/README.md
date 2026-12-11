# TapNow Creative Studio (5-Skill Local Collection)

Complements **Lovart Creative Studio** with TapNow's industrial film-directing, node-graph workflow, character asset pack, growth-ad experimentation, and deterministic code-video capabilities.

## Included Skills (5)

1. **`tapnow-cinema-director`** — 4-wheel Cinema Camera/Lens optics (`Arricam/IMAX + Cooke/Panavision/K-35 + focal + aperture`), 3D white-box pre-vis (`白模视频预演`), unbroken one-take tail→head chaining (`一镜到底`), `2×2 / 3×3 / 4×4` contact-sheet slicing (`scripts/slice_grid.py`), and 3D spherical relighting / multi-angle controls.
2. **`tapnow-character-foundry`** — Character Bibles, multi-view turnaround contact sheets, Kling Elements + TapNow `主体库` binding, anti-drift single-source-of-truth rules, and likeness/compliance gating (`Seedance 2.0 合规验证`).
3. **`tapnow-growth-ad-lab`** — Modular 3s Hook Lab (`TikTok 钩子实验室`), title variants, cultural transcreation (DE text expansion / JP telop & register), cross-platform atomization across `invideo` / `Canva` / `TapNow`, and strict anti-fabrication claim guardrails.
4. **`tapnow-code-video-pipeline`** — Deterministic code-driven motion & 3D pre-vis (`Remotion` + `Three.js` + editable JSON parameter cards) paired with `remotion-to-invideo` and `invideo MCP` mastering.
5. **`tapnow-workflow-canvas`** — Dual-mode `Agent 画布` ↔ `经典画布` DAG orchestration, `手动生成` Dry-Run Safety Gate, Group-as-Template (`整组执行` / `更新模板`), 6-part declarative Skill Contract, and `app.tapnow.ai` browser collaboration guide.

---

## Functional & Engineering Architecture

### 1. Core Industrial Production Engines

| Engine Layer | Mechanism | Input → Output Contract |
| :--- | :--- | :--- |
| **Dual-Mode DAG & Dry-Run Engine** | Compiles prompt/brief into explicit typed nodes + Bézier port wiring under `手动生成` (0 credits spent) with per-node `Tapies` cost preview before execution | Brief + source images → Verified `workflow.json` DAG + credit estimate → Stage-gated execution |
| **4-Wheel Optical & 3D Lighting Compiler** | Translates discrete cinema hardware parameters (`camera_body`, `cinema_lens`, `focal_mm`, `aperture`, 3D spherical azimuth/elevation, `2000K–8000K`) into deterministic conditioning tokens | Optical preset JSON → Shot-locked prompt + lighting spec |
| **Contact-Sheet Grid Slicing Engine** | Generates 1 unified `2×2`/`3×3`/`4×4` multi-angle contact sheet (1/9 cost, locked wardrobe/lighting) and deterministically slices to numbered PNGs via `scripts/slice_grid.py` (`PIL` → `ffmpeg` → `sips` fallback) | Master grid PNG + `RxC` + `trim_px` → `N` verified PNG tiles + `SHA-256` manifest |
| **One-Take First/Last Frame Chainer** | Breaks 20–30s continuous takes into 4–6s segments bridged by exact `ffmpeg`/`截帧` tail→head frame handoffs behind natural occlusion transitions | Master anchor + segment plan → Seamless stitched long-take video |
| **Modular Hook A/B Splice Engine** | Locks `Core Body (3–22s)` and swaps `Hook (0–3s)` + `CTA End-Card (22–30s)` on an `invideo` timeline across markets (`US`/`DE`/`JP`) | 1 locked core clip + N 3s hooks + locale specs → Attributed ad matrix |
| **Parametric Code-Video Engine (Fable / Remotion)** | Separates editable business parameters (`video-config.json` + Zod schema) from frame-exact `Remotion` + `@remotion/three` scene rendering | Typed JSON props → Deterministic 60fps MP4 + shared Three.js web scene |

### 2. Core Data Contracts

- **`workflow.json`** — Machine-readable DAG topology (`nodes[]` with `id`, `type`, `model`, `params`, `estimated_credits`, `cache_hash`, `status`; `edges[]` with `from_node:port -> to_node:port`; `gates[]` marking `selection_gate` pauses; `groups[]` for `整组执行` / template export).
- **`CHARACTERS.md` & `character-manifest.json`** — Immutable Identity DNA blocks, Master Anchor v1.0 `SHA-256`, scale ratios, Kling `element_id`s, TapNow `主体库` slots, voice profiles, and `Seedance 2.0 合规验证` compliance logs.
- **`config.schema.ts` & `video-config.json`** — Zod-validated parameter cards governing brand HEX, fonts, callouts, metrics, durations, and 3D orbit keyframes for code-rendered videos.
- **6-Part Declarative Skill Contract** — `Inputs` → `Starter Use Cases` → `Execution Steps` → `Outputs` → `Scope & Anti-Hallucination Boundaries` → `Next-Step Follow-ups`.
- **Ad Attribution Naming Contract** — `MARKET_PLATFORM_HOOK_BODY_CTA_LANG_RATIO` (e.g., `DE_TIKTOK_PAIN01_COREV2_CTA03_DE_9x16.mp4`).

### 3. Model Capability Matrix

| Task Class | Primary Engines / Models | Control Primitives | Cost / Quality Strategy |
| :--- | :--- | :--- | :--- |
| **Multi-Angle Contact Sheets & Stills** | TapNow 36 Image Models + `Lens` 4-Wheel + `打光` 3D Sphere + `多角度` Orbit | Aspect lock, 2000K–8000K Kelvin, `快速切分 2×2/3×3/4×4` | Generate 1 `3×3` grid first; upscale/relight only selected hero tiles |
| **Continuous Film & Character Video** | TapNow 50+ Video Models (`Seedance 2.0/2.5`, `Kling 4.0`, `Wan 3.0`), Kling AI MCP (`omni_ref_video`, `first_image`/`tail_image`) | First/Last Frame chaining, Subject Element lock, `Seedance 2.0` likeness compliance | Always pre-vis complex blocking in $0 Three.js white-box before video render |
| **Talking-Head Hooks & Native Dubbing** | TapNow `数字人口播` / `OmniHuman 1.5`, `Seed Audio 1.5` / `Fish Audio Lab`, `invideo` VO | 0–3s modular hook clips, native locale prosody (DE/JP) | Validate English winning hooks first before transcreating into DE/JP |
| **Kinetic Text, UI & 3D Product Orbits** | **Remotion** + **`@remotion/three`** + Zod `inputProps` (Fable 5.2 paradigm) | Frame-accurate `useCurrentFrame()`, exact `#RRGGBB` HEX, zero text hallucination | Use code rendering 100% for metrics, UI chrome, CJK labels, and reusable templates |
| **Timeline Assembly & Mastering** | **invideo MCP** (`edit_timeline`, `check_timeline`, `capture`, `export`) | Multi-track splice, audio ducking, LUT/grain unification, platform safe-zone captions | Assemble modular hooks onto identical locked core without re-rendering body |

### 4. Failure Modes & Recovery Gates

1. **Credit Runaway Prevention (`手动生成` Dry-Run Gate)**: Never auto-execute full Image→Video graphs. Pause at `Selection Gate` after Stage 1 stills so expensive video nodes run ONLY on approved winners with cached upstream outputs.
2. **Likeness & Moderation Rejection (`Seedance 2.0 合规验证`)**: Block unauthorized celebrity lookalikes at Stage 0 before generating turnaround sheets or episode video.
3. **One-Take Seam Flicker Recovery**: Extract sharpest unblurred tail frame via `ffmpeg`, shorten segment to 4s, or mask transition behind foreground pass (pillar/whip-pan/mist).
4. **Grid-Slicer Boundary Overflow**: Enforce `trim_px * 2 < min(cell_w, cell_h)` and verify every sliced tile hash differs from source (`tile_sha256 != source_sha256`) and all tiles are distinct.
5. **Cross-Market Text Expansion Overflow**: Reserve `+20–35%` text box width for DE strings and enforce phrase-level Japanese telop line breaks before export.

### 5. Batch Automation Patterns & QA Verification Criteria

- **Batch Patterns**: (a) `1× 3×3 Grid` → `slice_grid.py` → `9× Keyframes` → parallel video fan-out on top winners; (b) `Group-as-Template` (`组` → `整组执行`) batch processing across SKUs; (c) `1× Locked Core × 5× 3s Hooks × M Locales` growth matrix; (d) JSON parameter sweep via `npx remotion render --props=sku_N.json`.
- **QA Verification Criteria**: Zero unverified paid runs; `slice_grid.py` JSON report confirming exact `tile_count == rows * cols` and unique SHA-256 per tile; `CHARACTERS.md` Master Anchor v1.0 lineage check (zero Episode `N-1` video re-ingestion); `invideo:check_timeline` + `read_file` frame inspection on hooks, seams, and HEX/callout legibility; zero fabricated ad claims (`Placeholder Facts` isolated).

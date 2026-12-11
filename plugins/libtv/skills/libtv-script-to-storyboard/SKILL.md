---
name: libtv-script-to-storyboard
description: Use when breaking down a novel, comic-drama script, product story, or MV brief into a structured shot table, auditing cross-scene plot, hook, or foreshadowing ripple impacts during script edits, generating 9-grid or 25-grid continuous storyboard matrices, or compiling batch keyframe plans in LibTV.
---

# LibTV Script-to-Storyboard Engine

Distills LibTV `v1.5`'s **`剧本原创与改编`** (local side-by-side diff + cross-scene hook/foreshadowing ripple alerts), **`script_v2`** structured shot table, **`/多机位九宫格`** & **`/25宫格连贯分镜`** continuous visual matrices, draggable **`宫格切分`**, and batch keyframe planning onto a deterministic local + cloud pipeline.

## Required Pipeline

1. **Stage 1 — Screenplay Breakdown & Hook/Foreshadowing Registry (`screenplay`)**:
   - Break raw brief, novel chapter, or SKU story into numbered scenes (`scene_no`), pacing beats, explicit `hooks[]` (0–3s episode/scroll openers), and a cross-scene `foreshadowing[]` ledger (`{ id, setup_scene, payoff_scene, description, status }`).
   - **Cross-Scene Ripple Impact Gate (`剧本原创与改编`)**: Before accepting ANY local edit to dialogue, conflict, or beat order, scan `hooks[]` and `foreshadowing[]` for downstream dependencies. Surface a side-by-side diff PLUS explicit impact warnings (e.g., *"Editing Scene 2 breaks payoff in Scene 5"*) and require an explicit choice: `sync_update` or `keep_detached`.
2. **Stage 2 — Structured Shot Table Compilation (`script_v2`)**:
   - Expand each scene into atomic shots with mandatory typed fields: `shot_id`, `scene_no`, `shot_no`, `phase` (`hook` | `proof` | `demo` | `bridge` | `cta` | `conflict` | `payoff`), `duration_sec`, `shot_size`, `camera_movement`, `characters[]`, `scene_id`, `prop_ids[]`, `visual_prompt`, `dialogue_vo`, `sfx_bgm`, `grid_page`, `grid_slot`, and `status`.
   - Enforce **Zero Unbound Assets**: every character, scene, and key prop referenced in a shot must resolve to a registered ID in `continuity-ledger.json` (see `libtv-continuity-foundry`) before rendering.
3. **Stage 3 — 9-Grid / 25-Grid Funnel & Draggable Slicing (`宫格切分`)**:
   - Choose grid density by job:
     - **`3×3` (`/多机位九宫格`)**: E-commerce SKU stories, 15–30s commercials, or multi-angle scene exploration (9 coherent shots in 1 latent pass).
     - **`5×5` (`/25宫格连贯分镜`)**: AI comic-drama (`漫剧`) episode sequences where rapid narrative continuity matters most.
   - **Funnel Selection Principle**: Never demand 25/25 perfection from one generation. Budget a **15–25% discard rate** (`整板出图` → keep winning tiles → polish/re-angle weak tiles → batch-promote winners to independent Video nodes).
   - **Tolerance for Uneven Diffusion Grid Borders**: On LibTV canvas, use hover-draggable **`宫格切分`** cut-lines to adjust margins before instantiating child image nodes. Locally, run `slice_grid.py --trim <px>` (from TapNow plugin) and inspect tile boundaries via `read_file`.
4. **Stage 4 — Deterministic Compilation & Dry-Run Node Staging**:
   - Compile and audit your storyboard locally using the bundled zero-dependency Python CLI:
     ```bash
     python3 scripts/storyboard_compiler.py --input screenplay.json --grid 3x3 --output-dir outputs/storyboard
     ```
   - When writing to **LibTV Remote MCP** (`mcp.liblib.tv/mcp`), follow `create/write_screenplay` → `create/edit_script_v2` → `create_node(run=false)` + `manage_group` so the full batch keyframe topology is reviewed at $0 cost before execution (matching `TV Director` manual-gate mode).
5. **Stage 5 — Motivated Dialogue Choreography & Micro-Expression Control (`微表情情绪精控`)**:
   - **Never force every dialogue line into a static frontal medium shot**: flat frontal-only coverage causes jump-cut fatigue and breaks dramatic eyeline chemistry. Favor readable **3/4 singles** and **OTS reverse shots** (preserving 180° axis with unobstructed eyes), use profiles/backs/listener reactions/prop inserts/speech-in-motion when motivated, and reserve dead-on frontal shots for deliberate comedic or revelation beats.
   - Refine subtle gaze and brow/mouth tension with LibTV **`人像调节 情绪点盘` / `微表情情绪精控`** rather than regenerating whole scenes.

## Functional & Engineering Architecture

### Data Contract (`screenplay.json` → `script_v2.json`)
```json
{
  "project_title": "Episode 01 — Neon Tea House",
  "target_duration_sec": 30,
  "assets": { "characters": ["char_lin"], "scenes": ["scn_teahouse"], "props": ["prop_jade_cup"] },
  "hooks": [{ "id": "hk_01", "scene_no": 1, "summary": "Shattered teacup freezes mid-air" }],
  "foreshadowing": [{ "id": "fs_01", "setup_scene": 1, "payoff_scene": 3, "summary": "Hidden seal under cup base", "status": "active" }],
  "shots": [
    {
      "shot_no": 1, "scene_no": 1, "phase": "hook", "duration_sec": 3.0,
      "shot_size": "ECU", "camera_movement": "high-speed push-in",
      "characters": ["char_lin"], "scene_id": "scn_teahouse", "prop_ids": ["prop_jade_cup"],
      "visual_prompt": "Macro freeze-frame of porcelain teacup cracking mid-air under warm lantern rim light",
      "dialogue_vo": "Three seconds before the deal broke.", "sfx_bgm": "ceramic crack + sub drop"
    }
  ]
}
```

### Model Routing, Failure Recovery & QA Gates
- **Script Reasoning Models**: `DeepSeek V4 Pro / V4.1 Flash`, `Qwen 3.8 Max`, `Doubao Seed 2.1 Pro` for long-form breakdown and ripple-impact diffing.
- **Grid Image Models**: `Seedream 5.5` (commercial realism), `Midjourney V8.2 / Niji 8` (anime/comic-drama `漫剧`), `Kling Image 4.0`.
- **Failure Recovery**:
  - *Dangling foreshadowing* (`payoff_scene` deleted or `< setup_scene`) → compiler flags `ERROR`; resolve via `sync_update` before rendering.
  - *Unbound character/prop ID* → block grid generation until registered in `continuity-ledger.json`.
  - *Over-packed 25-grid blurry faces* → split close-up emotional beats into a dedicated `3×3` or standalone hero keyframe pass.
- **QA Verification Criteria**: `storyboard_compiler.py` returns `0` errors (`valid: true`), cumulative shot durations match `target_duration_sec` within `±10%`, zero unbound asset IDs, every `foreshadowing` entry has valid `setup_scene <= payoff_scene` present in the compiled scenes, and every grid batch prompt carries explicit asset locks.

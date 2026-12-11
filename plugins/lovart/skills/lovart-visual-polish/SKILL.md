---
name: lovart-visual-polish
description: Use when cleaning AI image artifacts (plastic skin, grey haze, noisy edges, broken textures), removing backgrounds with hair-level precision, fixing typos inside images, splitting flat graphics into movable layers, changing aspect ratios, or deterministically upscaling images to 4K.
---

# Lovart Visual Polish & Direct-Manipulation Studio

Distills Lovart 2.0's `AI 图片质感清洗` skill and its **17 built-in direct-manipulation tools** (`实用工具`) onto your authorized local stack — eliminating the #1 mistake of re-running text-to-image/image-to-image to fix localized flaws.

## Core Rule: Direct Manipulation Over Full Regeneration

Never re-run `text_to_image` or high-denoise `image_to_image` to fix plastic skin, haze, typos, cutouts, or 4K resolution. Full regeneration mutates faces, lenses, product geometry, lighting, and Chinese glyphs. Route each defect to its exact atomic tool on **Lovart Canvas** (`browser` subagent `Model: "flash"` on logged-in `https://www.lovart.ai`) paired with **Canva/Figma** for live CJK text.

## Lovart 17-Tool Direct-Manipulation Routing Table

| Defect / Operation | Primary Lovart Tool (`实用工具` / Selected-Object Bar) | Companion / Fallback |
| :--- | :--- | :--- |
| Plastic skin, grey haze, noise, broken textures | **`AI 图片质感清洗`** (locks composition, identity, product structure, text, logo & style) | `调色` for subtle black-point / contrast pass |
| Hair / fine-edge background removal | **`发丝去背` / `去背景`** | Verify real RGBA alpha locally (Pillow) |
| Explode flat poster to reposition subject | **`拆分图层`** (separates subject/background/elements) + **`移动位置`** | Clean-plate inpaint with `智能消除` |
| Fix typo in image | **`改文字`** (in-place visual match) OR **`智能消除`** + live vector text | **Canva MCP** / **Figma MCP** (mandatory for dense/critical Chinese headlines!) |
| Deterministic 4K upscale | **`变清晰`** (run AFTER cleanup/layering, BEFORE live vector text!) | Optional CLI `--include-tools upscale_image` if AK/SK set |
| Localized region tweak | **`精准编辑`** / **`快捷编辑`** (Touch Edit semantics) | — |
| Extend canvas / change ratio | **`扩图改比例`** / **`裁剪`** / **`翻转与旋转`** | **Canva MCP** `resize-design` for multi-size layouts |
| Viewpoint / format / motion utilities | **`多角度`**, **`矢量化`**, **`实物效果`**, **`GIF动图`**, **`延长视频`**, **`截帧`** | Local `ffmpeg` / Python Pillow |

## Required Polish Sequence (e.g., Haze + Plastic Skin + Typo + Reposition + 4K)

1. **Stage Source File for Browser Sandbox**: Copy source image (e.g., `poster_v1.png`) to `<Artifact Directory Path>/browser_sandbox/uploads/<filename>` (pass bare filename for upload) and `<Artifact Directory Path>/browser_sandbox/references/<filename>` (for `read_file` visual diff). Reuse existing Lovart project under `最近项目`.
2. **Confirm Credits Before Paid Operations** (single-submission approval; zero blind auto-retries).
3. **Execute Atomic Steps in Strict Order**:
   - **Step A (Clean Plate / Text)**: Remove misspelled baked-in Chinese headline with **`智能消除`** (or minor Latin tweak via `改文字`); plan to re-typeset Chinese copy as live vector text in **Canva/Figma** at the end.
   - **Step B (Layer Separation & Cutout)**: Run **`拆分图层`** (or **`发丝去背`** + **`智能消除`** background clean plate) so the subject can be repositioned cleanly with zero holes or halo edges.
   - **Step C (Fidelity-Locked Texture Cleanup)**: Run **`AI 图片质感清洗`** (plus subtle **`调色`** if grey haze remains) — locks exact pose, identity, product geometry, and style while removing synthetic sheen/noise.
   - **Step D (Deterministic 4K Upscale)**: Run **`变清晰`** on the cleaned layers targeting `≥3840px` long edge **before** adding live vector typography.
   - **Step E (Composite & Live Vector Typography)**: Reposition subject (`移动位置` or **Canva/Figma**), verify contact shadows/lighting match, and place crisp live CJK vector headline on top.
4. **Hard Programmatic + Visual QA** (never trust `"done"` alone):
   - Run Python/Pillow check: `SHA-256(output) != SHA-256(source)` (catches Lovart Issue #17 silent no-op downloads!), `max(w, h) >= 3840` for 4K, and `mode in ("RGBA", "LA")` with `alpha_min == 0` and `alpha_max > 0` for cutouts.
   - Inspect outputs at 100% via `read_file` against both light and dark backdrops (and verify `BROWSER_HOST_FACTS`).

## Functional & Engineering Architecture

### Atomic Operation Order Invariant (Why Sequence Matters)
`INPAINT_TEXT (智能消除)` → `SEPARATE_LAYERS / HAIR_CUTOUT (拆分图层 / 发丝去背)` → `TEXTURE_CLEANUP (AI 质感清洗)` → `UPSCALING_4K (变清晰)` → `COMPOSITE & LIVE_VECTOR_TYPE (Canva/Figma)`.
Running `变清晰` *before* `AI 质感清洗` amplifies synthetic plastic artifacts; placing vector text *before* upscaling introduces raster softening; running full `image_to_image` breaks product geometry.

### Polish Job Data Contract (`polish-audit.json`)
```json
{
  "source": { "path": "poster_v1.png", "sha256": "...", "size": [1024, 1536] },
  "pipeline_steps": ["smart_erase_typo", "hair_cutout", "texture_cleanup", "upscale_4k", "canva_vector_headline"],
  "output": { "path": "poster_4k_final.png", "sha256": "...", "size": [3840, 5760], "mode": "RGBA", "alpha_extrema": [0, 255] },
  "qa_gates": { "hash_changed": true, "meets_4k": true, "real_alpha": true, "visual_diff_passed": true }
}
```

### Failure Recovery & Batch Polish Patterns
- **Silent No-Op Download (Lovart Issue #17)**: If `SHA-256(output) == SHA-256(source)`, do NOT deliver; verify the processed canvas layer (not original base node) is selected before re-exporting.
- **Halo / Clipped Edge on Cutout**: Inspect cutout over both `#000000` and `#FFFFFF` backdrops; if fringing appears, switch from standard `去背景` to `发丝去背` or apply 1px alpha choke before compositing.
- **Localized Inpaint Drift Guard**: For regional edits (`精准编辑` / `智能消除`), assert mean pixel delta outside the edited mask remains within `ΔRGB < 5` so untouched product hardware, logos, and skin stay mathematically preserved.
- **Batch SKU Polish**: Standardize one ordered sequence across a product batch (stage all source images to `browser_sandbox/uploads/` with unique bare filenames, apply identical `发丝去背` → `AI 质感清洗` → `变清晰` chain, then batch-verify via one Pillow assertion script).

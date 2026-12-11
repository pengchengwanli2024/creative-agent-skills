---
name: libtv-continuity-foundry
description: Use when locking cross-episode or cross-SKU continuity across characters (micro-features, horizontal three-view turnaround sheets, voice timbre binding), two-view empty scene continuity, single-product anti-leakage locks (@Image1/@Image2), or 4-axis visual look-dev direction (影视指导) in LibTV and multi-model video production.
---

# LibTV Continuity Foundry (4-Axis Asset & Look-Dev Lock)

Distills LibTV `v1.5–v1.5.1`'s **`角色造型室`** (micro-feature anchoring + horizontal 3-view + voice binding), **Two-View Empty Scene Continuity**, **`product-lock` Commercial Anti-Leakage Rules**, and **`影视指导`** 4-axis Look-Dev lock into a unified crew asset registry (`continuity-ledger.json`) — complementing TapNow's character compliance sheet with full **Character × Scene × Product × Look-Dev × Voice** lock-in.

## Four Mandatory Continuity Axes

### Axis 1 — `CharacterCard` (`角色造型室`: Face + Micro-Features + 3-View + Voice)
1. **Micro-Feature Anchoring**: Define 2–3 unmistakable physical anchors (e.g., left-cheek mole, eyebrow scar, specific eyewear frame, collar emblem) in addition to face/hair/costume so multi-shot diffusion resists generic face homogenization.
2. **Canonical Horizontal 3-View Layout (White `#FFFFFF` Background)**: Follow LibTV's verified production layout (`libtv-blender-live-action`):
   - **Left panel**: Front facial close-up (locks micro-features, iris color, skin texture)
   - **Center panel**: Front full-body standing pose (locks silhouette proportions & garment front)
   - **Right panel**: Back full-body standing pose (locks rear hair, cape/collar, footwear, backpack/props)
3. **Voice Timbre Binding**: Pair each `CharacterCard` with a locked `voice_id` (`list_voice` / `design_voice` via `SeedAudio 1.5` or `MiniMax Voice Design`) so cross-episode dialogue and lip-sync never change vocal identity.

### Axis 2 — `SceneTwin` (Sequential Two-View Empty Scene Continuity)
- **NEVER generate two independent scene images from text alone** — independent draws produce incompatible furniture, lighting angles, and floor plans.
- **Strict Sequential Order**:
  1. Generate **View 1 (`view_1_empty`)**: Uninhabited establishing angle locking architecture, materials, time-of-day, weather, and Kelvin lighting.
  2. Generate **View 2 (`view_2_complement`)**: Condition **strictly via image-to-image referencing `view_1_empty`** to reveal the complementary reverse/side angle (covering camera blind spots while preserving exact materials and shadow direction).

### Axis 3 — `ProductAntiLeakLock` (Commercial E-Commerce & Brand Ads)
Absorbed directly from LibTV's production `product-lock` specification:
- **`@图片1` (Single Product Lock)**: Pure `#FFFFFF` background, flat-lay or straight-on full silhouette, **zero cropping, zero extra props/accessories**. Audit every printed letter/logo character verbatim.
- **`@图片2` (Face-Only Actor Anchor)**: `3:4` pure `#FFFFFF` head-and-shoulders portrait locking **ONLY facial features, hair, and skin texture**. Define wardrobe exclusively inside the video Prompt — **NEVER pass city landmarks or room interiors as secondary reference images** (they corrupt camera perspective and cause background collage glitches).
- **Mandatory Anti-Text-Leak Clause**: Append verbatim to every commercial video/image prompt:
  > *"Product branding, text, and logos appear strictly on the product surface itself — never leaked, repeated, or projected onto walls, vehicles, street signs, clothing, or props."*

### Axis 4 — `LookDevDirective` (`v1.5.1 影视指导`)
Lock four directorial constants across the entire project before batch generation:
1. **`color_palette`**: Dominant/secondary/accent HEX ratios + shadow tint.
2. **`subject_layout`**: Framing grammar (headroom, rule-of-thirds anchor, foreground occlusion policy).
3. **`visual_texture`**: Film stock / micro-contrast / grain floor / matte vs. specular surface rules.
4. **`pacing_rhythm`**: Average shot length (`ASL`), motion speed curve, and cut-transition style.

## Functional & Engineering Architecture

### Unified Registry Data Contract (`continuity-ledger.json`)
```json
{
  "project_id": "prj_neon_teahouse",
  "characters": [
    {
      "id": "char_lin", "name": "Lin",
      "micro_features": ["faint scar above right brow", "matte brass hairpin"],
      "three_view_sheet": { "path": "assets/char_lin_3view.png", "layout": "left_face_cu|center_front_full|right_back_full", "sha256": "..." },
      "voice_binding": { "provider": "minimax_voice_design", "voice_id": "v_lin_calm_cn" },
      "mcp_character_id": "chr_..."
    }
  ],
  "scenes": [
    { "id": "scn_teahouse", "view_1_empty": "assets/scn_01_v1.png", "view_2_complement": "assets/scn_01_v2.png", "conditioned_on_v1": true, "kelvin": 3400 }
  ],
  "products": [
    { "id": "prop_kettle", "image_1_flatlay": "assets/sku_white.png", "verbatim_mark": "KETTLE 92", "anti_text_leak_enforced": true, "image_2_actor_face": "assets/actor_3x4.png" }
  ],
  "look_dev": {
    "color_palette": ["#141210", "#D97706", "#F8FAFC"],
    "subject_layout": "centered macro hero with upper-right negative space",
    "visual_texture": "35mm Kodak subtle grain, crisp condensation droplets",
    "pacing_rhythm": "3-4s lyrical beats with hard spatial whip transitions"
  }
}
```

### MCP Tooling, Reference Budget Limits & QA Gates
- **LibTV Remote MCP Tools**: `list/get/save_character`, `generate_character_style`, `list/get/design_voice`, `search/get_asset`, `save_asset_from_node`, `apply_asset_to_canvas`.
- **Hard Multi-Reference Budget Guard**: Flagship LibTV video models (`Seedance 2.5 Flash`, `MAGI-2`) accept up to **10 images + 5 videos + 5 audios** per call — and **forbid audio-only submission without an image or video anchor**. Never exceed model `inputContract` limits; inspect live bounds via `get_model`.
- **Failure Recovery & QA Criteria**:
  - *Text leaking onto backgrounds* → verify `@图片1` has pure `#FFFFFF` background and re-assert the Anti-Text-Leak clause.
  - *Scene wall/furniture mismatch across cuts* → discard unconditioned View 2 and regenerate conditioned directly on `view_1_empty`.
  - *Cross-episode identity drift* → always bind canonical `three_view_sheet` / `mcp_character_id`, never a compressed frame grabbed from a previous episode MP4. Visually inspect every locked sheet via `read_file` before batch video spend.

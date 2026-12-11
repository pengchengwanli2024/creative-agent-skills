---
name: tapnow-character-foundry
description: Use when designing reusable AI brand spokespersons, mascots, short-drama cast asset packs, multi-view character turnarounds, expression/outfit sheets, or enforcing cross-episode character consistency across TapNow, Kling Elements, Lovart, and Seedance.
---

# TapNow Character Foundry

Distills TapNow's `角色工坊` (`primordia-character-asset-pack`), `文生角色全套专业卡`, `素材库` (`AI 角色` / `主体库`), and `Seedance 2.0 合规验证` onto your actual authorized local stack (**TapNow**, **Kling AI MCP**, **Lovart**).

## Non-Negotiable Compliance Red Line (Check First)

- **ZERO unauthorized real-celebrity lookalikes**: Refuse immediately if asked to make an AI spokesperson resemble a real celebrity without documented commercial likeness release (violates portrait/publicity rights AND triggers hard moderation blocks in Kling/Seedance mid-series!).
- Offer compliant alternatives immediately: (1) **100% original archetype** capturing the requested charisma/age/styling cues, or (2) **licensed talent** with signed likeness + AI synthesis release.
- Run TapNow's **`Seedance 2.0 合规验证`** (or visual originality screening) before locking v1.0 and spending episode video credits.

## Required Character Asset Pack Pipeline

1. **Character Bible (`CHARACTERS.md`) & Scale Contract**:
   - Define an **Immutable Identity DNA Block** repeated verbatim in every downstream prompt (exact silhouette, facial structure, hairstyle, 3–4 unmistakable visual anchors such as signature collar/eyewear/emblem/antenna, fixed HEX colorway, plus fixed **spokesperson-to-mascot height/scale ratio**).
   - Never rely on training local `.safetensors` LoRAs or ControlNet servers unless the user explicitly runs a local ComfyUI stack — target the actual authorized cloud/MCP anchoring primitives below.
2. **Master Anchor v1.0 (Single Source of Truth)**:
   - Lock 1 clean neutral studio front portrait per character first. **Zero generational drift**: every episode keyframe must reference Master Anchor v1.0, never a frame from Episode N-1's compressed video.
3. **Contact-Sheet Turnaround & Expression Pack (`2×2` / `3×3` + Deterministic Slice)**:
   - From Master Anchor v1.0, generate unified contact sheets (4-view turnaround: front / 3/4 / profile / back; `3×3` expression grid; episode outfit plates; duo scale reference) on neutral/transparent backgrounds, then slice cleanly via TapNow **`快速切分`** or `python3 ../tapnow-cinema-director/scripts/slice_grid.py` (using **Lovart `发丝去背`** for mascot RGBA cutouts).
4. **Register Across Authorized Subject Libraries**:
   - **Kling AI MCP**: Upload clean crops via `kling-ai:file_upload` → register separate reusable image Elements via `kling-ai:element_create` (verify via `element_get`), keeping realistic spokesperson and stylized anime-cyberpunk mascot as **separate Elements** so art styles never bleed.
   - **TapNow (`app.tapnow.ai`)**: Stage files in `<Artifact Directory Path>/browser_sandbox/uploads/` and save into **`素材库` → `AI 角色` / `主体库`** (`角色`/`道具`/`风格` folders).
   - **Lovart Canvas**: Pin Master Anchor v1.0 & cutouts in `我的素材 → 角色`.
5. **Keyframe-First Episode Execution & Registry Persistence**:
   - Always solve identity, outfit, and scale in verified **start/end still keyframes** first; animate short 3–5s clips via `image_to_video` / `omni_ref_video` (avoid 360° head turns or heavy face occlusions in a single clip). Lock one consistent voice profile across all episodes.
   - Persist all asset paths, `SHA-256` hashes, Kling `element_id`s, TapNow library names, and compliance check notes in `CHARACTERS.md` + `character-manifest.json`.
   - Confirm billable credits before generation; zero blind auto-retries on failure.

## Functional & Engineering Architecture

### Character Asset Registry Contract (`character-manifest.json`)
```json
{
  "character_id": "char_spokesperson_01",
  "style_domain": "photoreal_commercial",
  "compliance_gate": { "original_archetype": true, "seedance_2_verified": true, "likeness_release": "n/a_original" },
  "master_anchor_v1": { "path": "assets/master_v1.png", "sha256": "...", "immutable": true },
  "scale_contract": { "height_cm": 172, "paired_mascot_ratio": "1:0.28" },
  "provider_bindings": {
    "kling_element_id": "el_...",
    "tapnow_library_slot": "素材库/AI角色/spokesperson_01",
    "voice_profile_id": "voice_cn_warm_01"
  },
  "turnaround_tiles": ["front.png", "three_quarter.png", "profile.png", "back.png"]
}
```

### Anti-Drift, Failure Recovery & Batch Casting Gates
- **Single-Source-of-Truth Invariant**: Every episode still MUST condition on `master_anchor_v1` (or its bound `kling_element_id` / TapNow `主体库` slot) — NEVER feed compressed video frames from Episode `N-1` back as identity references (prevents multi-generation facial/wardrobe decay).
- **Style-Bleed Isolation**: Always register photoreal humans and stylized/3D mascots as **separate Elements**; never merge mixed art styles into one reference slot.
- **Compliance & Rejection Recovery**: If `Seedance 2.0 合规验证` or Kling moderation flags a portrait, halt episode spend immediately, shift facial geometry/archetype descriptors further from real personas, re-verify Master Anchor v1.0, and obtain fresh approval before re-generating turnarounds.
- **Batch Cast Automation & QA**: Generate 1 `2×2` turnaround + 1 `3×3` expression sheet per character → slice with `slice_grid.py` → verify tile hashes, `发丝去背` alpha on mascot cutouts, scale-ratio visual check on duo plates, and lock all provider IDs in `character-manifest.json`.

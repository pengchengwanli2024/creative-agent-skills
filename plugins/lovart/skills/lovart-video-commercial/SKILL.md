---
name: lovart-video-commercial
description: Use when planning or producing 15s or 30s brand TVC commercials, UGC product recommendation videos, 4-15s logo animation videos, motion posters, video remakes, multi-variant mascot or product video campaigns, or webpage video fallback stills using Kling AI, invideo, and Lovart.
---

# Lovart Video & Commercial TVC Studio

Distills Lovart 2.0's video vertical (`新年品牌短片 TVC`, `圣诞好物种草视频`, `动态海报生成器`, `LOGO动画视频`, `视频重制`, plus Lovart Canvas multi-variant consistency and same-source frame extraction) onto **Kling AI MCP**, **invideo MCP**, and **Lovart** (`Seedance 2.5` / `Kling` / `Wan`).

## Required Workflow

1. **Mandatory Live Pre-Flight (Zero Guesswork)**:
   - Call `kling-ai:who_am_i` AND `kling-ai:query_membership_and_credits` to inspect live `availableModels`, supported resolutions/HDR/durations, and balance.
   - Call `invideo:current_user` to confirm workspace and credits.
   - Check `BRAND.md` and `creative-manifest.json` for existing locked stills and Kling `element_id`s.
2. **Single-Theme Storyboard & Invariant Subject DNA (Approve Before Rendering)**:
   - Anchor the entire 15s/30s TVC around **one unified brand theme** broken into discrete 3–5s beats (camera move, lighting, start/end keyframe anchor, sound/foley, voiceover/subtitle).
   - **Multi-Variant Identity Lock**: When showcasing multiple variants of the same mascot/product (e.g., resin, plush, mini blind-box, metallic), define an **Immutable Physical DNA Block** (exact silhouette proportions + signature accessories + emblem + core colorway) repeated verbatim across every variant while changing ONLY craft/material descriptors.
   - **Bind Subjects Before Motion**: First lock approved hero stills, then register subjects via `kling-ai:file_upload` → `kling-ai:element_create` (or pin on Lovart Canvas). Anchor every product/character clip via `image_to_video`, `omni_ref_video`, or `motion_control` — **never** use unanchored `text_to_video` on hero product shots.
   - Present exact live-verified models, resolutions, durations, clip count, and billing disclosure. **Stop for single-submission approval.**
3. **Generate Clips & Run Pre-Edit QA**:
   - Submit approved clips once (Kling AI MCP for 4K/HDR/Elements/motion control; Lovart browser for `Seedance 2.5` / `动态海报生成器` / `延长视频` / `视频重制`).
   - Inspect every clip before editing for morphing, logo distortion, flicker, and actual exported resolution/aspect ratio.
4. **Same-Source Frame-Extraction Fallbacks (For Web Pages)**:
   - Whenever a webpage needs fallback stills if `<video>` fails or `prefers-reduced-motion` triggers, extract fallback stills **directly from the rendered master video** (`ffmpeg` frame capture or Lovart video contextual **`截帧`** tool) so lighting, angle, and color match the video 100% with zero visual jump — and keep fallback stills hidden until video fails/blocks.
5. **Multitrack Mastering in `invideo MCP`**:
   - Assemble verified clips via `invideo:new_project` → `new_timeline` → `add_media` → `edit_timeline`: pace cuts/speed ramps, unify color grade, add music/foley/voiceover with audio ducking, and render clean typography/subtitles/logo end-card in post (never bake text into raw AI video clips).
   - Run `invideo:check_timeline` and `invideo:capture` + inspect frames via `read_file` before `invideo:export`.
   - Persist Element IDs, clip paths, and final master metadata in `creative-manifest.json`.

## Non-Negotiable Rules

- **Zero blind auto-retries on timeout or failure**: Poll `kling-ai:query_tasks` / `invideo:status` first. Any failed, rejected, or ambiguous billable run requires **fresh user approval** before resubmitting.
- **Disclose native resolution/HDR limits honestly** from `who_am_i` before submitting — never silently ship a downgraded export.

## Functional & Engineering Architecture

### Beat-Sheet & Subject-Binding Data Contract (`tvc-manifest.json`)
```json
{
  "campaign_theme": "Single unified commercial thesis",
  "immutable_dna_block": "verbatim silhouette + signature accessories + emblem + colorway",
  "subject_bindings": [{ "name": "hero-sku", "kling_element_id": "...", "anchor_still": "outputs/hero.png", "sha256": "..." }],
  "beats": [
    {
      "beat_id": "B01", "range_sec": "0-5", "provider": "lovart_seedance_2_5",
      "start_frame": "outputs/b01_start.png", "end_frame": "outputs/b01_end.png",
      "camera_move": "slow push-in", "audio_cue": "room tone + subtle riser",
      "status": "approved", "task_id": null
    }
  ],
  "web_fallback_stills": [{ "source_video": "outputs/master.mp4", "timestamp": "00:00:01.200", "output": "outputs/fallback_hero.png" }]
}
```

### Video Model Capability & Quota Routing Matrix
| Stage | Provider / Model | Strengths & Hard Limits | Routing Trigger |
| :--- | :--- | :--- | :--- |
| **Subject-Locked Hero Clips** | **Kling AI MCP** (`element_create` + `image_to_video` / `omni_ref_video` / `motion_control`) | Deterministic Element binding; verify `who_am_i` tier (`NORMAL` caps at 720p SDR) | Paid Pro/4K Kling balance available |
| **High-Res Multi-Model Clips** | **Lovart Canvas** (`Seedance 2.5`, `Kling 4.0`, `Wan 4`, `MiniMax H3`, `延长视频`, `视频重制`) | 1080p+ cinematic motion, dynamic poster animation, built-in `截帧` | High-aesthetic commercial shots or Kling tier/quota constrained |
| **Multitrack Mastering** | **invideo MCP** (`new_timeline`, `edit_timeline`, `check_timeline`, `capture`, `export`) | Frame-accurate cuts, speed ramps, LUT cohesion, VO/BGM ducking, crisp post-rendered titles | Mandatory final edit & text/logo end-card assembly |

### Failure Recovery, Batch Automation & QA Criteria
- **Morphing / Logo Warp Recovery**: Never re-roll unanchored `text_to_video`; lock cleaner start+end keyframes first, shorten clip duration to 3–4s, reduce camera angular velocity, and re-bind `element_id`.
- **Multi-Variant Batch Pattern**: Lock 1 `immutable_dna_block` + shared camera choreography template, then vary ONLY craft/material descriptors (resin/plush/metallic) across parallel hero stills before animating verified winners.
- **Same-Source Fallback Automation**: Run `ffmpeg -ss <ts> -i master.mp4 -frames:v 1 fallback.png` (or Lovart `截帧`) after mastering so web fallback frames match video lighting/grade 100%.
- **Pre-Export QA Gate**: Inspect every raw clip before import, run `invideo:check_timeline` + `invideo:capture`, inspect captured frames via `read_file` for clean typography/safe zones, and confirm exported `ffprobe` resolution/FPS/audio tracks match approved spec.

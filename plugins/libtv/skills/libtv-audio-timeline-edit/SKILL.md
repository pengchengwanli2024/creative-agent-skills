---
name: libtv-audio-timeline-edit
description: Use when designing multi-track AI audio (voiceover with expression control, voice cloning, custom BGM/SFX via SeedAudio 1.5, Mureka V9.5, or MiniMax Speech 2.8), syncing character lip-sync (OmniHuman 1.5), running automated rough cuts or creative title openers (智能剪辑/创意片头), assembling optimistic-locked browser timelines, or safely muting tracks and burning platform-safe subtitles for video export.
---

# LibTV Audio Design, Lip-Sync & Browser Timeline Mastering

Distills LibTV `v1.0–v1.5.1`'s **12-model native audio stack**, **`OmniHuman 1.5` lip-sync**, 4-scenario **`智能剪辑`** + **`创意片头`**, optimistic-locked **browser timeline engine**, and battle-tested **production audio/export safeguards** (including the verified `videoAudioMuted` export bug workaround!).

## Native Audio & Lip-Sync Routing Matrix

| Audio / Sync Job | Primary LibTV Model (`modelKey`) | Control Parameters & Constraints |
| :--- | :--- | :--- |
| **All-in-One Music / SFX / TTS / VoiceDesign** | **`SeedAudio 1.5`** (`seed-audio-1.5`) | 4-in-1 engine (`8k–48kHz`, up to 360s): Music (lyric sections + instrumental switch), SFX, TTS expressiveness (`Calm` / `Natural` / `Rich`), VoiceDesign |
| **Full Song & Structured Vocal Arrangement** | **`Mureka V9.5`** (`mureka-v9.5`) / `ACE Music 1.1` | Section-tagged lyrics (`[Verse]`, `[Chorus]`), tempo/genre lock, clean WAV master for beat-synced ads & POP MVs |
| **Natural CN / Multilingual Narration** | **`MiniMax Speech 2.8 HD / Turbo`** + `MiniMax Voice Design` | High-realism commercial VO, character voice cloning bound to `CharacterCard.voice_id` |
| **Audio-Driven Character Lip-Sync** | **`OmniHuman 1.5`** (`omnihuman-1.5`) | Drives facial micro-expressions and lip movement directly from cleaned WAV dialogue track |

> **Hard Anchor Rule**: Video models like `Seedance 2.5` prohibit audio-only submission — always attach at least one image or video anchor when referencing an Audio node!

## Four-Scenario Smart Edit (`智能剪辑`) & Creative Opener (`创意片头`)

Drag verified media nodes into a LibTV `video-clip` / Timeline node and select the matching pipeline:
1. **`口播视频` (Talking-Head Rough Cut)**: Automatically strips filler words ("um/uh"), awkward pauses, and retakes; auto-inserts Picture-in-Picture framing, matched B-Roll overlays, and kinetic highlight typography.
2. **`批量广告` (Batch Performance Ads)**: Assembles modular product shots + voiceover + promo captions at scale.
3. **`智能混剪` (Beat-Synced Montage)**: Cuts multi-clip visuals to musical transient beats (`Mureka V9.5` / `SeedAudio 1.5`).
4. **`无人出镜解说视频` (Faceless Narrated Explainer)**: Aligns script narration, SFX beds, and visual proof shots with readable captions.
5. **`创意片头` (`v1.5`)**: Pick any strong hero keyframe to generate a stylized kinetic title card opener before the main timeline.

## Critical Production Engineering Safeguards (Zero Silent Audio Bugs!)

1. **MANDATORY MUTE SAFEGUARD (`decibel: -60`, NEVER `videoAudioMuted: true`)**:
   - Verified in official LibTV production audits (`libtv-production.md`): setting `videoAudioMuted: true` or `videoAudioVolume: 0` saves cleanly to timeline JSON **but FAILS to mute original video audio during final render export!**
   - **Required Fix**: Whenever stripping original clip audio (e.g., replacing with custom WAV music or clean VO), ALWAYS apply explicit negative gain attenuation (**`decibel: -60`**) directly on the video clip track AND verify the exported MP4 audio stream before delivery.
2. **Clean Environmental-Only Video Generation for Music-Driven Ads**:
   - When producing one-take or beat-synced commercial videos, explicitly instruct the video model: *"No background music; natural room/product foley only."* Layer studio WAV music on the timeline afterwards so tempo cuts stay razor-sharp.
3. **Exact 30s Non-Overlapping POP MV Audio Chunking (NO Overlap, NO Silence Padding!)**:
   - When generating long music videos (`>30s`), slice master audio cleanly into sequential non-overlapping chunks (`0–30s`, `30–60s`, `60–90s`, `90–remainder`). Preserve the exact natural remainder length on the last chunk — **NEVER pad with silence, NEVER overlap segments (no 3s overlap handles), and NEVER loop audio**.
   - Decode MP3 to `48kHz` stereo WAV first (never `-c copy` MP3 for exact timestamps) using the bundled zero-dependency script, and add `15–25ms` micro-fades (`afade`) on standalone BGM cuts:
     ```bash
     python3 ../libtv-plot-deduction-reshoot/scripts/extract_shots.py split-audio \
       --input song.mp3 --segment 30 --output-dir outputs/audio_chunks --format wav
     ```
   - In final timeline assembly (`apply_timeline_edit` or **`invideo MCP`**), attenuate video-clip audio via `decibel: -60` and lock visuals to the **single uncut 48kHz WAV master song** for zero seam clicks.
4. **Optimistic Concurrency (`revision`) & Separate Output Nodes**:
   - Call `read_timeline` before every `apply_timeline_edit` and pass the exact current `revision`. On conflict, re-read and merge human edits rather than overwriting.
   - Running `video-clip` synthesis creates a **brand-new output Video node** (the clip-editor node itself does NOT receive the final MP4 URL). Always track `outputNodeId` via `export_status` / `inspect_media`.

## Functional & Engineering Architecture

### 4-Track Timeline Data Contract (`timeline-edit-plan.json`)
```json
{
  "timeline_node_id": "node_tl_01",
  "revision": 7,
  "canvas_aspect": "9:16",
  "fps": 30,
  "video_track": [
    { "sourceNodeId": "node_v1", "startTime": 0.0, "duration": 3.0, "sourceOffset": 0.0, "sourceDuration": 3.0, "audio_gain_decibel": -60, "transition_out": "whip_cut" }
  ],
  "dialogue_vo_track": [{ "sourceNodeId": "node_vo1", "startTime": 0.2, "duration": 2.6, "gain_db": 0, "lipsync_model": "omnihuman-1.5" }],
  "sfx_ambience_track": [{ "sourceNodeId": "node_sfx1", "startTime": 0.0, "duration": 3.0, "gain_db": -14 }],
  "music_bed_track": [{ "sourceNodeId": "node_bgm1", "startTime": 0.0, "duration": 18.0, "gain_db": -18, "duck_under_vo_db": -8 }],
  "caption_title_track": { "burn_in_cn_subtitles": true, "safe_zone": "y_18pct_to_72pct_right_clear_15pct", "creative_opener_frame": "node_img_01" }
}
```

### Subtitle Safe-Zone & Export QA Gates
- **Platform Safe Zones**:
  - *TikTok / Reels / Douyin (9:16)*: Keep burned-in subtitles inside `y: 18%–72%`, clear of right-side engagement buttons (`right 15%`) and bottom description bar (`bottom 22%`).
  - *Ozon Video (3:4)* / *Amazon Video (16:9)*: Keep captions inside bottom `10%–20%` safe band with high-contrast semi-opaque backdrop.
- **MCP Export Pipeline**: `design_voice` / `synthesize_speech` → `edit_audio` → `read_timeline` → `apply_timeline_edit` → `export_readiness` → `export_video` → poll `export_status` → `prepare_project_delivery`.
- **QA Verification Criteria**: Run `ffprobe` on exported MP4 to confirm video dimensions/FPS/audio sample rate (`44.1k`/`48kHz`), verify original clip bleed is attenuated (`-60dB` floor where muted), confirm VO intelligibility over ducked BGM, and visually inspect burned-in subtitle keyframes via `read_file` for zero truncation or UI chrome overlap.

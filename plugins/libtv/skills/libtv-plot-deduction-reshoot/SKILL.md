---
name: libtv-plot-deduction-reshoot
description: Use when deducing before/after continuity bridge keyframes (剧情推演), performing non-destructive millisecond-precision single-shot or segment reshoots (单镜重拍/片段重拍) without re-rendering intact scenes, continuing video from an arbitrary timestamp (智能续写), breaking down reference videos frame-by-frame (逐帧拉片), or cloning viral video motion via element replacement (元素替换).
---

# LibTV Plot Deduction, Millisecond Re-Shoot & Viral Deconstruction

Distills LibTV's flagship non-linear video iteration primitives — **`剧情推演`** (before/after/4-grid causal bridge keyframes), millisecond **`片段重拍`** / **`单镜重拍`** (non-destructive surgical repair), arbitrary-timestamp **`智能续写`**, 4-axis **`逐帧拉片`**, and **`深度动作捕捉` / `元素替换`** — eliminating the wasteful "re-render the entire video to fix 1.5 seconds" trap.

## Four Non-Linear Iteration Engines

### 1. Causal Plot Deduction (`剧情推演`)
When an approved keyframe or shot jumps abruptly in motion or narrative causality:
- Trigger **`/剧情推演四宫格`** (4-beat causal arc) OR directional **`/画面推演-5秒前`** (`direction: "before"`) / **`/画面推演-3秒后`** (`direction: "after"`).
- Inherit exact optical constants (`camera_body`, `lens`, `lighting_kelvin`), `continuity-ledger.json` locks, and physical inertia from the anchor shot.
- Insert the deduced bridge shot cleanly before/after `anchor_shot_id`, **renumber `shot_no` sequentially**, and wire its start/end frames into neighboring video transitions (`startFrameNode` / `endFrameNode`).

### 2. Non-Destructive Millisecond Re-Shoot (`片段重拍` / `单镜重拍`)
When 85% of a rendered shot/video is approved and ONLY one micro-moment fails (micro-expression, wardrobe color, prop glitch, awkward gesture):
1. **Lock Immutable Siblings**: Snapshot all intact scenes/segments as read-only (`immutable: true`). Never alter or re-bill approved neighbors.
2. **Bracket Exact Millisecond Window**: Specify `timestamp_range_ms: [start_ms, end_ms]` plus verified `boundary_in_frame` and `boundary_out_frame` anchors.
3. **Delta-Only Director Note**: Write ONLY what changes (`delta_instruction`, e.g., *"Change protagonist expression to restrained relief; keep jacket, camera orbit, and warm backlight identical"*) plus explicit `locked_invariants[]`.
4. **Draft-First Cost Valve (`Seedance 2.5 样片模式`)**: Test surgical repairs on `star-video2.5-draft` (or low-cost `star-video2.5-flash` at ¥0.05/s) first; promote to flagship quality ONLY after inspecting boundary seamlessness via `inspect_media` / `read_file`.
5. **Non-Destructive Versioning**: Preserve `prev_node_id` alongside `new_node_id` and increment `reshoot_count` so every take stays reversible.

### 3. Arbitrary-Timestamp Smart Continuation (`智能续写`)
- Truncate a generated clip at **any mid-clip timestamp** where motion begins to drift (not only the final frame!), optionally inject fresh reference images/videos (`referenceImageNodes` / `referenceVideoNodes`), and redirect the remaining action cleanly from that exact frame.

### 4. Four-Axis Viral Deconstruction (`逐帧拉片`) → Motion Cloning (`元素替换` / `深度动捕`)
Before recreating a high-converting ad or cinematic sequence, decompose the reference video across **4 explicit axes**:
1. **`narrative_beats`**: Shot-by-shot story structure and hook timing.
2. **`camera_choreography`**: Push/pull/orbit/whip-pan trajectory (extractable via **Depth Motion Capture** `深度动作捕捉` to strip original visual style and prevent style contamination!).
3. **`action_segments`**: Exact timestamps of peak physical gestures or product reveals.
4. **`audio_cues`**: Beat drops, speech cadence, and foley accents.
Feed the extracted choreography into **`元素替换`** (retaining original camera/body kinetics while swapping actor, scene, or SKU cleanly against `continuity-ledger.json`).

### Local Extraction Tool & Playback-First QA Gate
- Run the bundled zero-dependency `ffmpeg` helper to extract scene-change keyframes or `0.01s`-precision boundary frames before any breakdown or surgical reshoot:
  ```bash
  python3 scripts/extract_shots.py extract-frames --input viral_ref.mp4 --output-dir outputs/ref_frames --scene-threshold 0.3
  python3 scripts/extract_shots.py extract-frames --input draft.mp4 --output-dir outputs/anchors --timestamps 00:00:10.95 00:00:14.05
  ```
- **Non-Negotiable Playback-First QA**: Static still frames (e.g., 3 thumbnails) **NEVER** prove motion quality, lip-sync, temporal flicker, or splice clicks. Require full real-time playback (audio ON + OFF), `0.25×–0.5×` slow-motion scrub across repair seams (`boundary_in`/`boundary_out`), and start/mid/end lip-sync checks — reporting inspection limits honestly if only stills were viewable.

## Functional & Engineering Architecture

### Surgical Re-Shoot & Deduction State Contract (`reshoot-patch.json`)
```json
{
  "operation": "segment_reshoot",
  "target_shot_id": "S02_SH004",
  "immutable_siblings": ["S01_SH001", "S01_SH002", "S02_SH003", "S03_SH005"],
  "timestamp_range_ms": [1250, 2900],
  "boundary_in_frame": "frames/sh004_1250ms.png",
  "boundary_out_frame": "frames/sh004_2900ms.png",
  "delta_instruction": "Fix spilled water splash physics; keep matte black kettle logo and hand grip locked",
  "locked_invariants": ["char_barista_maya", "prop_matte_kettle", "5200K morning backlight"],
  "draft_model": "star-video2.5-draft",
  "final_model": "star-video2.5-flash",
  "idempotency_key": "reshoot_S02_SH004_v2",
  "reshoot_count": 2,
  "prev_node_id": "node_vid_104",
  "new_node_id": "node_vid_119"
}
```

### Model Capability, Failure Recovery & QA Gates
- **Model Routing**: `Seedance 2.5 样片模式` (`star-video2.5-draft`) for draft validation → `Seedance 2.5 Flash` (`¥0.05/s`) or `MAGI-2` (`>90%` multi-subject reliability) for final reshoots; `kling-v3-motion-control` / `wanx-motion-control` for complex motion transfer; `volcano-subtitle-eraser` & `volcano-portrait-matting` for clean reference prep.
- **Idempotency & Zero Double-Billing Gate**: Assign one deterministic `idempotency_key` per reshoot attempt. On timeout or network drop, ALWAYS poll `task_status` with the original `task_id`/`idempotency_key` — **NEVER mint a new key and blindly resubmit**.
- **Seam-Pop & Identity-Drift Recovery**: If the spliced output flashes at `start_ms` or `end_ms`, expand the reshoot bracket by `±200ms` to land on a cleaner low-motion frame, or mask the cut behind a 4-frame motion-blur/whip bridge on the timeline.
- **QA Verification Criteria**: Confirm (1) all sibling shot hashes/IDs remain byte-identical, (2) `reshoot_count` incremented deterministically, (3) extracted frames at `start_ms - 50ms`, `start_ms + 50ms`, and `end_ms + 50ms` inspected via `read_file` show zero lighting jump, logo warp, or facial drift.

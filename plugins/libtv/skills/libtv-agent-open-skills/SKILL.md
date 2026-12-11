---
name: libtv-agent-open-skills
description: Use when integrating external AI agents with LibTV via the libtv-skills OpenClaw OpenAPI (im.liblib.tv) or LibTV Remote HTTP MCP (mcp.liblib.tv/mcp), orchestrating 5-node infinite canvas graphs (Text/Script/Image/Video/Audio), discovering live model inputContracts for multi-model A/B benchmarks, bridging 3D-BOX or Blender white-models into Seedance 2.5 live-action, or compiling canvas outputs into a 16:9 HTML Director Treatment.
---

# LibTV Agent Open-Skills & 5-Node Canvas Orchestrator

Distills LibTV's industry-unique **Dual-Protocol Open Agent Architecture** (`libtv-skills` OpenClaw thin-client OpenAPI vs. `LibTV Remote HTTP MCP` 35-tool server), **5-Node Infinite Canvas** (`Text`/`Script`/`Image`/`Video`/`Audio` + `/` slash skills + `AutoLink`), **`3D-BOX` (MiniMax M4) & `Blender 插件` Live-Action Bridge**, and **`libtv-to-treatment` 16:9 Director Deck Packaging**.

## Protocol Selection Decision Gate (Pick One Explicitly)

| Criterion | **Protocol A: `libtv-skills` Thin-Client OpenAPI** | **Protocol B: `LibTV Remote HTTP MCP` (35+ Tools)** |
| :--- | :--- | :--- |
| **Endpoint & Auth** | `https://im.liblib.tv` · `Authorization: Bearer <LIBTV_ACCESS_KEY>` | `https://mcp.liblib.tv/mcp` (`type: http`, `tool_timeout_sec: 1200`) · Dynamic OAuth |
| **When to Choose** | User wants one-shot delegation to LibTV's cloud Director Agent OR only holds a `LIBTV_ACCESS_KEY` | External agent needs surgical control: multi-model benchmarks, Blender/3D-BOX bridges, timeline/audio edits, asset libraries, or 16:9 Treatments |
| **Core Philosophy** | **"Pass raw intent, never pre-split"** — NEVER rewrite prompts, split storyboards, or break a 9-grid into 9 calls; hand raw intent + uploaded OSS URL straight to cloud Director | **"External director + deterministic graph writes"** — pass `skillDecision=skipped_by_user`, inspect live `get_model.inputContract`, wire nodes explicitly via `{{Node <id>}}` |

## Protocol A Operational Rules (`libtv-skills` / `im.liblib.tv`)
1. **Verified Upload Endpoint**: Note that while README mentions `/openapi/file/upload`, the live working multipart endpoint is **`POST /openapi/upload`** (`<200MB` images/videos; send both `Authorization: Bearer` header AND form field `accessKey`), returning `libtv-res.liblib.art/claw/{projectUuid}/{uuid}{ext}`.
2. **Session & Incremental Polling**: Start/continue via `POST /openapi/session` (switch projects via `POST /openapi/session/change-project`), then poll `GET /openapi/session/:id?afterSeq=N` every **8 seconds** with `--after-seq`.
3. **Timeout & Link-Leak Guard**: Stop polling after **3 minutes** and gracefully fall back to the canvas link. **NEVER expose `projectUrl` while generation is still in progress** — only present local downloaded assets + `projectUrl` together once complete.

## Protocol B Operational Rules (`LibTV Remote HTTP MCP` / `mcp.liblib.tv/mcp`)
1. **Preflight & Target Lock**: Run `doctor` → `target_project` (`list_projects` / `create_project` / `get_project_snapshot`) before mutating canvas state.
2. **Live Model Contract Discovery (Zero Hard-Coded Guesswork)**:
   - ALWAYS call `search_models` / `recommend_video_models` → `get_model` to inspect live `inputContract.model` and `parameterSchemas` across LibTV's **128 production models**.
   - For **Multi-Model A/B Benchmarks**: keep `count=1` by default, never silently crank resolution or duration to maximum, assign a distinct `idempotency_key` per model node, and place parallel nodes side-by-side in a named group (`manage_group`).
3. **4-Step Direct Upload**: Execute `upload_ticket` → direct byte upload → `upload_complete` → `upload_media` (never fabricate remote URLs).
4. **Dry-Run Graph Staging (`run=false`) & `{{Node <id>}}` Wiring**:
   - Wire the 5-node canvas (`Text` → `Script` → `Image` → `Video` ← `Audio`) using `create_node` / `update_node` (`left`/`leftEnsure` edges + `{{Node <nodeId>}}` prompt references).
   - **No Silent Downgrade**: If inline execution is restricted (`run=false`), write ALL nodes and reference edges completely and instruct the user to click Run on canvas — **NEVER strip reference images just to force a text-only run**.
5. **Idempotent Execution & Inspection**: Call `generation_submit` / `generate_video` (`startFrameNode`, `endFrameNode`, `referenceImageNodes`, `referenceVideoNodes`, `referenceAudioNodes`) with a fixed `idempotency_key`. On timeout, poll `task_status` with the original key; inspect finished outputs via `read_node` and `inspect_media`.

## 3D-BOX & Blender White-Model → Seedance 2.5 Live-Action Bridge
- **Zero-Modeling Cloud Pre-Vis (`3D-BOX` · MiniMax M4)**: Sketch camera paths directly inside 3D-BOX to lock multi-shot blocking (product orbits, car chases, courtyard standoffs) before burning video credits.
- **Professional Blender Loop (`Blender 插件` + `libtv-blender-live-action`)**:
  1. Generate `SceneTwin` empty 2-view plates + `CharacterCard` horizontal 3-view sheets in LibTV (`libtv-continuity-foundry`).
  2. Reconstruct 1:1 scene geometry in Blender with color-coded cylinder/grey-sphere stand-ins and render the exact camera-motion white-model MP4.
  3. Push white-model MP4 directly back to LibTV via `Blender 插件` (or 4-step upload) and feed **White-Model Video + 2 Empty Scene Plates + Character 3-Views** simultaneously into **`Seedance 2.5` video-edit mode** for 100% deterministic camera perspective in photoreal live-action!

## `libtv-to-treatment` 16:9 HTML Director Treatment Packaging
When packaging canvas deliverables into a client-ready Director Treatment:
- Enforce exact **`1920×1080` (16:9)** viewport slides.
- Sample **3–5 brand/film palette colors directly from actual generated assets** (no generic stock palettes).
- Cap storyboard grids at **maximum 8 cuts per slide (`CUT1`..`CUT8`)** for executive readability.
- **Strict Client vs. Internal Isolation**: Keep model debug logs, retry notes, and internal QA records out of client-facing slides; omit missing deliverables honestly rather than fabricating placeholder stills or fake metrics.

## Functional & Engineering Architecture

### Canvas Orchestration Manifest (`libtv-agent-session.json`)
```json
{
  "protocol": "remote_mcp",
  "endpoint": "https://mcp.liblib.tv/mcp",
  "project_uuid": "prj_...",
  "dry_run_enforced": true,
  "nodes": [
    { "node_id": "n_txt_01", "kind": "text", "model": "deepseek-v4-pro" },
    { "node_id": "n_img_01", "kind": "image", "model": "seedream-5.5", "slash_skill": "/多机位九宫格", "refs": ["{{Node n_txt_01}}"] },
    { "node_id": "n_vid_01", "kind": "video", "model": "star-video2.5-flash", "idempotency_key": "vid_01_v1", "refs": ["{{Node n_img_01}}"] }
  ],
  "delivery": { "treatment_html": "outputs/director_treatment_16x9.html", "verified_via_inspect_media": true }
}
```

### Failure Recovery & QA Criteria
- **OAuth / Token Failure**: Run `doctor` (MCP) or verify `LIBTV_ACCESS_KEY` (OpenAPI); never bypass auth or fabricate mock success responses.
- **Model Schema Mismatch**: Re-fetch `get_model` immediately when a parameter is rejected — model schemas evolve across LibTV releases (`v1.5.1` hosts 128 models).
- **QA Verification Criteria**: Confirm protocol choice matches user intent, `idempotency_key` recorded before submission, zero leaked `projectUrl` during active OpenAPI runs, zero stripped references under `run=false`, `inspect_media` / `read_file` visual verification on every delivered asset, and 16:9 Treatment slide overflow/truncation check.

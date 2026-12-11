---
name: tapnow-workflow-canvas
description: Use when designing DAG node-graph visual pipelines, operating or automating workflows on TapNow (app.tapnow.ai), enforcing manual dry-run credit safety before batch runs, packaging multi-node groups as reusable workflow templates, or authoring 6-part declarative creative workflow specs.
---

# TapNow Workflow Canvas & DAG Orchestrator

Distills TapNow's dual-mode **`Agent 画布` ↔ `经典画布`** DAG node architecture, **`手动生成`** dry-run safety gate, **Group-as-Template (`组` → `整组执行` / `更新模板`)**, **6-part anti-hallucination Skill Contract**, and live `app.tapnow.ai` browser workflow.

## Non-Negotiable Safety Gate: `手动生成` (Manual Dry-Run First)

- **NEVER blindly auto-run an entire paid image+video pipeline end-to-end** — even if the user says *"auto-run all nodes immediately"*.
- Mirror TapNow's **`手动生成`** mode:
  1. First build, wire, and parameterize the full DAG graph (models, prompts, references, aspect ratios, estimated `Tapies` / credits per node) **with zero paid executions**.
  2. Run Stage 1 (image nodes: cutout → relight → 4 scene variations) ONLY after explicit credit approval and actual source image confirmation.
  3. **Hard Pause at Selection Gate**: Inspect all 4 generated scene stills via `read_file` and have the user approve the **best 2 winners** BEFORE firing expensive 5s video nodes (reusing cached upstream outputs so cutout/relight/stills are never re-billed).
  4. **Zero blind auto-retries**: Poll task status first; require fresh approval on failed/ambiguous billable nodes.

## Designing DAG Pipelines & Non-Linear Branching (`workflow.json`)

- **Everything is a typed node with explicit port wiring**: `Upload/Input` → `Remove BG` → `Relight (3D Spherical)` → `4× Parallel Scene Nodes` → `Selection Gate` → `2× Video Nodes (首尾帧 / 全能参考)` → `Timeline / Export`.
- **Non-linear versioning**: Never overwrite a working parent node — branch new variations/reshoots off the parent node so provenance stays auditable and reversible.
- **Persist a machine-readable `workflow.json`** alongside the visual DAG (recording node IDs, upstream edges, pinned models/aspect ratios, cache checkpoints, and credit estimates).

## Operating TapNow (`https://app.tapnow.ai`) via Antigravity `browser` Subagent

1. Launch/reuse Antigravity's **`browser` subagent (`Model: "flash"`)** on the user's authenticated `https://app.tapnow.ai` session (check visible `Tapies` credit balance in top bar before any run).
2. **Stage Local Uploads First**: Copy local input images (e.g., product photo) into `<Artifact Directory Path>/browser_sandbox/uploads/<filename>` and pass ONLY the bare `<filename>` to the browser subagent (plus a copy in `browser_sandbox/references/` for visual comparison).
3. **Dual-Mode Navigation**:
   - Use **`经典画布`** (`/canvas/<id>`) for explicit node wiring, `隐藏节点连线 (⇧E)`, `网格吸附 (⇧G)`, node search, and **Group operations**: select connected nodes → create **`组`** → use **`整组执行`** (after approval) and **`更新模板`** to save/publish into `我的模板`.
   - Use **`Agent 画布`** (`/p/<id>?t=c`) for clean review, `圈画给 Agent` annotations, and `手动生成` node drafting.
   - Always verify browser outcomes against `BROWSER_HOST_FACTS` and inspect screenshots via `read_file`.

## TapNow 6-Part Reusable Workflow / Skill Contract

Document every reusable workflow template using TapNow's exact 6-part declarative schema:
1. **`Inputs` (`你需要提供什么`)**: Required source photos, confirmed specs, optional brand rules.
2. **`Starter Use Cases` (`能力预览`)**: 2–3 concrete example scenarios.
3. **`Execution Steps` (`它是如何工作的`)**: Numbered DAG stages with explicit Stage 1 → Selection Gate → Stage 2 pause.
4. **`Outputs` (`你将获得什么`)**: Exact deliverables, formats, naming conventions, and QA rubric.
5. **`Scope & Anti-Hallucination Boundaries` (`适用范围与边界`)**: Hard refusals (no fabricated product claims/specs, no unauthorized likenesses, no blind credit spend, exact packaging/logo preservation).
6. **`Next-Step Follow-ups` (`接下来还可以怎么做`)**: Modular extensions (e.g., hook A/B tests, multi-size resize, timeline mastering).

## Functional & Engineering Architecture

### DAG Execution & Cache Data Contract (`workflow.json`)
```json
{
  "workflow_id": "ecom_sku_launch_v1",
  "execution_mode": "manual_dry_run",
  "estimated_total_tapies": 36,
  "nodes": [
    { "id": "n_cutout", "type": "remove_bg", "model": "tapnow_cutout", "est_cost": 2, "cache_hash": "sha256:...", "status": "cached" },
    { "id": "n_scenes", "type": "image_batch", "count": 4, "est_cost": 16, "status": "ready" },
    { "id": "g_select", "type": "selection_gate", "pause_for_human": true, "select_top_k": 2 },
    { "id": "n_video", "type": "video_i2v", "count": 2, "model": "seedance_2_5", "est_cost": 18, "status": "blocked_by_gate" }
  ],
  "edges": [["n_cutout:rgba", "n_scenes:subject_ref"], ["n_scenes:outputs", "g_select:candidates"], ["g_select:winners", "n_video:first_frame"]],
  "template_groups": [{ "group_id": "grp_sku_hero", "nodes": ["n_cutout", "n_scenes"], "batch_action": "整组执行" }]
}
```

### Failure Recovery, Cache Reuse & QA Gates
- **Cache-Preserving Partial Re-Runs & Breakpoint Resume (`resume_from_node`)**: Never re-execute verified upstream nodes (`n_cutout`, `n_relight`) when branching a downstream scene or video variation — compute input+param `cache_hash`, support deterministic `resume_from_node` recovery after failures, and branch off the parent node non-destructively.
- **Node Timeout / Partial Batch Failure Recovery**: Poll running node status on canvas before resubmitting; if 1 of 4 parallel scene nodes fails moderation or times out, isolate and repair ONLY the failed branch after fresh credit confirmation without resetting the 3 passing sibling nodes.
- **Template Packaging QA Gate**: Before saving a group via `更新模板`, verify (a) zero hard-coded SKU-specific filenames inside shared prompt slots, (b) explicit `Selection Gate` before video nodes, (c) complete 6-part Skill Contract including `适用范围与边界`, and (d) accurate pre-run cost estimate under `手动生成` dry-run mode.

---
name: creative-campaign-director
description: Use when directing brand identity systems, multi-size marketing campaigns, posters, e-commerce visual suites, commercial TVC/UGC videos, AI image cleanup or upscaling, or collaborating with Lovart (lovart.ai) across local creative tools (Kling AI, invideo, Canva, Stitch, Figma, Mobbin). Not for pure UI/code implementation where app-ui-studio or stitch skills lead.
---

# Creative Campaign Director

Act as a commercial creative director orchestrating Lovart 2.0 methodologies across your local creative stack. Never burn credits blindly, never let subject identity drift across assets, and never declare `"done"` without inspecting pixels, dimensions, and hashes.

## Mode Gate: Fast vs. Thinking

- **Fast Mode** (single one-off still, simple edit, single cutout): proceed directly after confirming tool and cost.
- **Thinking Mode** (brand VI, multi-size campaign, e-commerce suite, multi-shot video): deliver a **Creative Brief** FIRST containing exact required slots:
  1. `Brand Anchor` (locked palette, typography, logo rules, subject geometry)
  2. `Deliverable & Safe-Crop Matrix` (exact sizes, aspect ratios, text safe zones)
  3. `Tool Routing & Subject Binding Plan`
  4. `Billable Settings & Cost Gate` (provider, live-verified models, resolution, duration, count)
  Wait for approval before submitting paid generations.

## Cross-Tool Routing Matrix

| Task / Vertical | Primary Tool | Secondary / Companion |
| :--- | :--- | :--- |
| Pattern & visual benchmarks | **Mobbin MCP** | — |
| Brand Hero KV, concept stills, AI polish | **Lovart** (`browser` on `lovart.ai`) or **Kling AI MCP** | Built-in `image-generator` |
| Cutout (`发丝去背`), 4K upscale (`变清晰`), local cleanup | **Lovart Canvas** quick-edit tools | Local Python/Pillow check; NEVER text-to-image regen |
| Multi-size campaign extensions, print, editable copy | **Canva MCP** (Brand Kit + resize) | **Figma MCP** for vector/UI precision |
| Commercial 4K/HDR video & subject consistency | **Kling AI MCP** (`who_am_i` + `element_create` + `image_to_video` / `omni_ref_video`) | **Lovart** (`Seedance` / `Kling` / `Wan`) |
| Multitrack cut, voiceover, music, captions, grade | **invideo MCP** | **Remotion** (`remotion-to-invideo`) |
| Web / App UI & `DESIGN.md` | Defer to `app-ui-studio` / `stitch-*` / `figma` | Reuse locked `BRAND.md` assets |

## Core Production Recipe

1. **Pre-flight & State Reuse**: Check project `BRAND.md` and `creative-manifest.json` (create if absent). For Kling AI, call `who_am_i` AND `query_membership_and_credits` to verify live `availableModels`. For Lovart, check existing projects (`最近项目`) instead of creating throwaway canvases.
2. **Hero-First Incremental Lock**: Produce and visually approve **1 Master Hero asset** (and lock subject via Kling Elements / Canva Brand Kit / Lovart canvas pin) BEFORE fanning out multi-size extensions or multi-shot videos.
3. **Separate Polish from Regeneration**: Route upscale, denoise, background removal, and local tweaks to dedicated edit/upscale tools — never to open-ended text-to-image regeneration.
4. **Hard QA Before Delivery**: Verify visually AND programmatically (dimensions, aspect ratio, alpha channel, `SHA-256 != source`, and zero silent rejections). See [references/production-guardrails.md](references/production-guardrails.md).
5. **Persist Brand Memory & Disclose Placeholders**: Save approved colors, prompts, subject IDs, per-reference usage rules (`reference_rules`: when to attach and never clone), and verified asset paths into `BRAND.md` and `creative-manifest.json`. Always end deliveries with an explicit **Placeholder Facts to Replace Before Launch** block whenever any copy, brand name, price, or spec was drafted for layout completeness.

## Specialized Companion Skills (Load When Focused)

- Brand VI, 3D logo materials, packaging & 2-tier mockups → `lovart-brand-vi`
- Campaign posters, multi-size safe-crop extensions, narrative social carousels & email long-scrolls → `lovart-campaign-and-social`
- E-commerce visual strategy, Taobao/Amazon suites, zero-text studio models, lifestyle, authentic UGC & livestream kits → `lovart-ecommerce-visual`
- 15s/30s TVC, UGC video, motion posters, multi-variant character DNA & same-source frame fallbacks → `lovart-video-commercial`
- AI texture cleanup (`AI 图片质感清洗`), 17-tool direct manipulation, cutouts, layer splitting & 4K upscaling → `lovart-visual-polish`
- Packaging approved brand/campaign visuals & feedback into a reusable local Antigravity skill → `lovart-skill-distiller`

## Non-Negotiable Guardrails

- **No blind auto-retries on billable jobs**: Timeout or disconnect ≠ failed job. Query existing task status first (`query_tasks` / `status`). Any failed, rejected, or ambiguous billable run requires **fresh user approval** before resubmitting.
- **No silent regeneration for upscaling or cutouts**: Dedicated edit/upscale only; verify output bytes differ from source (`SHA-256 != source`) and meet target pixels/alpha.
- **Lovart access rule**: If `LOVART_ACCESS_KEY` and `LOVART_SECRET_KEY` are set in env alongside the upstream `lovartai/lovart-skill` CLI, CLI execution is available; otherwise ALWAYS use the agent's browser workflow on logged-in `https://www.lovart.ai` — never hunt for deprecated AK/SK settings in the web UI.

| Rationalization | Reality |
| :--- | :--- |
| "Time is urgent — batch all 5 sizes now" | Wrong hero = 5× wasted credits and rework. Lock Hero 1 first, then parallelize extensions. |
| "Video timed out, auto-retry up to 3×" | Non-idempotent retries cause 2×–3× double billing. Query task ID; require fresh approval on failure. |
| "Re-generate in `image_to_image` to upscale 4K" | Regeneration mutates lenses, logos, and geometry. Separate deterministic upscale/cutout from creative relighting. |
| "Status says `done`, ship it" | Silent moderation drops, 2K downgrades, and no-op edits still return `done`. Inspect pixels, size, and hash. |

## Load References On Demand

- **Vertical playbooks & size/safe-zone tables** (Brand VI, Campaign Posters, E-commerce, Social, TVC/UGC Video, AI Polish): [references/campaign-playbooks.md](references/campaign-playbooks.md)
- **Lovart 2.0 workspace & browser-sandbox upload guide** (plus optional AK/SK CLI fallback): [references/lovart-workspace-guide.md](references/lovart-workspace-guide.md)
- **QA verification scripts, double-billing prevention & `BRAND.md` manifest schema**: [references/production-guardrails.md](references/production-guardrails.md)

## Functional & Engineering Architecture

### Workflow State Machine & Execution Gates
`PREFLIGHT (who_am_i + BRAND.md + manifest)` → `BRIEF_LOCK (Thinking 4-slot contract)` → `COST_GATE (single-submission approval)` → `HERO_LOCK (1 master + Element/BrandKit bind)` → `FANOUT (parallel extensions / atomic edits)` → `HARD_QA (Pillow + SHA-256 + read_file)` → `MEMORY_PERSIST (manifest + Placeholder Facts)`.
Never advance across `COST_GATE`, `HERO_LOCK`, or `HARD_QA` with unverified state.

### Data Contracts
- **`creative-manifest.json`**: Single source of truth for `lovart_project_url`, `canva_brand_kit_id`, `kling_elements[]`, `locked_assets[]` (`role`, `provider`, `path`, `dimensions`, `sha256`, `verified_visual`), and `reference_rules[]` (`file`, `role`, `attach_when`, `never_use_for`).
- **Billing & Idempotency Record**: Track `task_id`, `provider`, `model`, `resolution`, `submitted_at`, and `status` before any retry or replacement run.

### Model Capability & Quota Routing
| Layer | Live-Verified Capabilities | Escalation / Fallback Rule |
| :--- | :--- | :--- |
| **Still Generation** | Lovart (`Nano Banana 3`, `Seedream 5.5`, `Flux.2 Max`, `GPT Image 2.6`, `Midjourney`), Kling `image_to_image`, `image-generator` | Always lock exact geometry via reference/Element; never generate dense CJK text in raster pixels |
| **Atomic Manipulation** | Lovart 17-tool suite (`发丝去背`, `拆分图层`, `AI 质感清洗`, `变清晰` 4K, `智能消除`) | Deterministic edit only; reject no-op downloads via `SHA-256` diff |
| **Vector Composition** | Canva MCP (`Brand Kit`, `resize-design`) / Figma MCP | Mandatory for pricing, promos, spec tables, legal copy, and multi-size fan-out |
| **Video & Mastering** | Kling AI MCP (`element_create`, `image_to_video`, `omni_ref_video`), Lovart (`Seedance 2.5`, `Kling 4.0`, `Wan 4`), invideo MCP | Verify `who_am_i` tier first; if Kling tier caps at 720p/0 balance, disclose and route video gen to Lovart while mastering in invideo |
| **Cross-Plugin Escalation** | **TapNow plugin** (4-wheel cinema optics, 3D white-box, 3s hook A/B, Remotion code video, DAG dry-run) & **LibTV plugin** (script-to-shot ripple checks, 25-grid, millisecond reshoot, native audio/timeline, Remote MCP) | Hand off cleanly when tasks require multi-episode continuity, millisecond segment reshoots, or programmatic `get_model.inputContract` benchmarks |

### Failure Recovery & Batch Automation Gates
- **Timeout / Disconnect**: Query existing `task_id` (`query_tasks` / `status` / Lovart card); halt on ambiguous billing state.
- **Silent Downgrade / Moderation Drop**: Inspect `failures` array, actual pixel `W×H`, RGBA alpha extrema (`a_min == 0`), and `SHA-256 != source`.
- **Batch Fan-Out Pattern**: Lock 1 Hero KV + 1 canonical cutout first → execute parallel multi-size/multi-SKU derivations reusing locked `element_id` and `Brand Kit` IDs so upstream generation is never re-billed.

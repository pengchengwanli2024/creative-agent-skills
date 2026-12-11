# Lovart Creative Studio (7-Skill Local Collection)

A complete local Antigravity skill collection distilled from **Lovart 2.0's 40 official skills**, **17 built-in direct-manipulation tools**, **ChatCanvas / Reference-Board / Arti methodologies**, and **`lovartai/lovart-skill` production guardrails** — orchestrated across your authorized stack (**Kling AI**, **invideo**, **Canva**, **Stitch**, **Figma**, **Mobbin**, built-in `image-generator`, and **Lovart** via browser).

## Included Skills (7)

1. **`creative-campaign-director`** — Master router, Thinking-mode Creative Brief, cross-tool routing, Reference-Board rules, Placeholder-Fact disclosure, and zero-double-billing / silent-failure QA guardrails.
2. **`lovart-brand-vi`** — Brand VI, 3D logo materiality (`徽标材质探索器`), packaging, two-tier physical mockups (`物品样机`), palette extraction, and controlled style transfer.
3. **`lovart-campaign-and-social`** — Posters, end-to-end multi-size extensions, narrative social carousels (Xiaohongshu/IG), YouTube/web banners, promotional email long-scrolls, and App Store/Play Store kits.
4. **`lovart-ecommerce-visual`** — Selling-point-to-visual strategy (`电商视觉策略师`), Amazon vs. Taobao channel split, modular promo components, zero-text studio lookbooks & lifestyle scenes, authentic non-staged UGC, and livestream overlay kits.
5. **`lovart-video-commercial`** — 15s/30s single-theme TVC, UGC product video, motion posters, 4–15s logo animation, multi-variant invariant character DNA, same-source video frame-extraction fallbacks, and Kling AI + invideo mastering.
6. **`lovart-visual-polish`** — Fidelity-locked `AI 图片质感清洗`, Lovart's 17-tool direct-manipulation routing matrix (`发丝去背`, `拆分图层`, `改文字`, `变清晰`, `精准编辑`, etc.), and programmatic Pillow/SHA-256/alpha QA.
7. **`lovart-skill-distiller`** — Distills approved brand visuals, video keyframes, and revision feedback into reusable Antigravity-native style skills with rule-annotated Reference Boards and provider asset bindings.

---

## Functional & Engineering Architecture

### 1. Core Workflow Engines

| Engine Layer | Mechanism | Input → Output Contract |
| :--- | :--- | :--- |
| **Intent & Mode Router** | Auto-Thinking vs. Fast gate; interactive clarification cards for multi-asset campaigns | Raw brief → Locked `Creative Brief` (`Brand Anchor`, `Safe-Crop Matrix`, `Tool Plan`, `Cost Gate`) |
| **Rule-Annotated Reference Engine** | Separates *visual asset bytes* from *usage constraints* (`attach_when`, `never_use_for`) | Reference image + rule schema → Contamination-free multi-turn conditioning payload |
| **Hero-First Incremental Lock Engine** | Enforces serial validation of 1 Master Hero + Element registration before parallel multi-size/multi-shot fan-out | Brief → Verified Hero (`SHA-256`, visual pass) + `element_id` / Brand Kit ID |
| **17-Tool Atomic Manipulation Pipeline** | Deterministic post-edit sequence (`智能消除` → `拆分图层`/`发丝去背` → `AI 质感清洗` → `变清晰 4K` → Vector Text) | Flawed raster → Fidelity-locked layered/upscaled asset (zero open-ended regeneration) |
| **Hybrid Raster + Live-Vector Composition** | AI generates clean plates / photography (strictly zero baked-in prices or dense CJK); Canva/Figma renders live vector typography | Clean plate PNG + copy JSON → Multi-size editable commercial deliverables |
| **Arti Memory & Skill Distillation Loop** | Captures human review comments, approved HEX/font tokens, keyframes, and provider IDs into reusable local skills | Approved campaign + critique log → `.agents/skills/<brand>/` or `~/.gemini/config/plugins/<brand>/` |

### 2. Core Data Contracts

- **`BRAND.md`** — Canonical human-readable brand constitution (positioning, HEX palette ratios, CN/EN font hierarchy, lighting/material DNA, banned clichés).
- **`creative-manifest.json`** — Machine-readable campaign state ledger tracking `lovart_project_url`, `canva_brand_kit_id`, `kling_elements[]` (`name`, `element_id`, `source_sha256`), `locked_assets[]` (`role`, `provider`, `path`, `dimensions`, `sha256`, `verified_visual`), and `billing_ledger[]`.
- **`references/reference-board.json`** — Rule-annotated reference contract: `{ file, role, attach_when, never_use_for, sha256 }`.
- **Placeholder Facts Ledger** — Mandatory delivery section separating verified client/product facts from layout-completeness placeholders (invented slogans, prices, GSM specs, promo dates).

### 3. Multi-Model Capability & Quota Routing Matrix

| Capability Class | Primary Engine / Models | Resolution / Output Limits | Optimal Production Role |
| :--- | :--- | :--- | :--- |
| **Hero KV / Commercial Still** | Lovart Canvas (`Nano Banana 3`, `Seedream 5.5`, `GPT Image 2.6`, `Flux.2 Max`, `Midjourney`) | Native 1K–2K + deterministic `变清晰` 4K (`≥3840px`) | Hero posters, packaging, studio lookbooks, lifestyle scenes |
| **Deterministic Cutout & Cleanup** | Lovart 17 Tools (`发丝去背`, `拆分图层`, `AI 质感清洗`, `智能消除`, `精准编辑`) | Real RGBA PNG (`alpha_min == 0`) / fidelity-locked pixels | Post-generation defect elimination without geometry drift |
| **Vector Copy & Multi-Size Extensions** | **Canva MCP** (`Brand Kit`, `resize-design`) / **Figma MCP** | Editable vector text, print bleed, exact channel aspect ratios | CJK/Latin typography, price tags, A+ modules, banners, carousels |
| **Subject-Locked Commercial Video** | **Kling AI MCP** (`element_create` + `image_to_video` / `omni_ref_video`) & Lovart (`Seedance 2.5`, `Kling 4.0`, `Wan 4`, `MiniMax H3`) | Always verify live tier via `who_am_i` (e.g., `NORMAL` = 720p SDR vs. Pro/Lovart 1080p–4K) | 3–5s hero product/mascot motion beats & motion posters |
| **Multitrack Mastering & Audio** | **invideo MCP** (`new_timeline`, `edit_timeline`, `check_timeline`, `capture`, `export`) | Multi-track video/VO/BGM/SFX/captions + unified grade | Final 15s/30s TVC assembly, ducking, end-cards, multi-ratio cuts |

### 4. Failure Modes, Idempotency & Recovery Gates

1. **Non-Idempotent Billing Protection**: Never auto-retry on HTTP timeout or disconnect. Query task ID (`kling-ai:query_tasks`, `invideo:status`, or Lovart canvas card) first. Ambiguous or failed runs require explicit fresh user approval.
2. **Silent No-Op & Downgrade Interception (Lovart Issue #17)**: Exported `"done"` files may silently mirror the original source or downgrade resolution. Every processed asset must pass `SHA-256(out) != SHA-256(src)` and target pixel dimension checks.
3. **Reference Contamination Recovery**: If generated output copies layout or marks from a mood reference, tighten `never_use_for` in `reference-board.json`, isolate cutout/element first, and re-run only the affected slot.
4. **Moderation / Rejected Asset Escalation**: Never retry the exact same rejected reference asset; inspect rejection reason, sanitize/swap source or route to compliant alternative, and re-confirm credits.

### 5. Batch Automation Patterns

- **Hero-First Parallel Fan-Out**: Serial Hero KV sign-off (1 credit unit) → parallel multi-size Canva/Figma layout fan-out (XHS `1242×1660`, YouTube `2560×1440`, Taobao `1200×1200`, Desktop/Mobile banners).
- **Cutout-Once, Composite-Many (E-Commerce SKU Matrix)**: 1 canonical `发丝去背` RGBA product master → N studio/lifestyle clean plates → modular swappable promo badge overlays (price/campaign swaps at $0 re-shoot cost).
- **Same-Source Video Fallback Extraction**: Render master video → extract exact frame stills (`ffmpeg` / `截帧`) for zero-jump webpage `prefers-reduced-motion` and `<video>` error fallbacks.

### 6. Programmatic & Visual QA Verification Criteria

- **Byte & Hash Check**: `SHA-256(output) != SHA-256(source)` on all edits, cutouts, cleanups, and upscales.
- **Pixel & Channel Integrity**: Exact target `W×H`; 4K upscales `max(W, H) >= 3840`; cutouts & livestream overlays `mode in ("RGBA", "LA")` with `alpha_min == 0` and `alpha_max > 0`; Amazon main images verified `#FFFFFF` border pixels.
- **Safe-Zone & Typography Audit**: Visual inspection via `read_file` at 100% zoom verifying zero baked-in garbled AI glyphs, YouTube `1546×423px` center compliance, XHS bottom 15% + right chrome clearance, and livestream `≥60%` open center.
- **Honest Fact Boundary**: Every delivery closes with verified assets vs. `Placeholder Facts to Replace Before Launch`.

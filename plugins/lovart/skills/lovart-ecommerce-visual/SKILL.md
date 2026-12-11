---
name: lovart-ecommerce-visual
description: Use when creating e-commerce visual strategies, promotional key visuals and badges, Taobao or Amazon product main images and A+ detail pages, studio model lookbooks, product lifestyle scenes, authentic non-staged UGC posts, or livestream visual overlays.
---

# Lovart E-Commerce Visual Studio

Distills Lovart 2.0's e-commerce vertical (`电商视觉策略师`, `电商促销品牌设计`, `淘宝商品视觉`, `Amazon A+`, `电商高端工作室模特着装摄影设计师`, `电商生活场景设计师`, `时尚UGC帖子创建器`, `电商直播素材`) onto Lovart, Canva, and Kling AI.

## Required Workflow

1. **Selling-Point-to-Visual Strategy First (`电商视觉策略师`)**:
   - Before generating a single image, map every core selling point (fabric/material, silhouette/fit, craftsmanship, usage scenario, comparison advantage) to a specific visual proof shot. Delete any slot that lacks a clear conversion job.
   - Lock canonical product descriptors verbatim (silhouette, buttons/hardware, stitching, color tone, texture) and pin the real product photo. Register the product as a **Kling Element** (`element_create`) or pinned **Lovart Canvas** asset (`browser_sandbox/uploads/`).
2. **Enforce Strict Channel & Style Separation**:
   - **Amazon Compliance-First (Evergreen Only)**: Main image = pure `#FFFFFF` background, product ≥85% frame, ZERO text/badges/props. Gallery & A+ (`2000×2000px`, `1464×600px`) = **ZERO prices, discounts, or time-bound promos**; evergreen benefit callouts only.
   - **Taobao / Domestic Conversion-First (`淘宝商品视觉` + `电商促销品牌设计`)**: Maintain at least 1 clean white/minimal main SKU image for search/feed eligibility; build campaign covers (`1:1` `1200×1200px` / `3:4` `1200×1600px`) and `750px/790px`-wide detail slices with **modular promo components** (badges, price frames, ribbons) layered in **Canva MCP** / **Figma MCP** so promos swap without re-shooting.
   - **Studio Model Lookbook (`电商高端工作室模特着装摄影设计师`)**: Controllable studio lighting, accurate garment drape/fit and fabric texture — **STRICTLY ZERO TEXT** baked into generated images.
   - **Immersive Lifestyle Scenes (`电商生活场景设计师`)**: Realistic home/street/outfit integration matching product highlight direction — **STRICTLY ZERO TEXT** baked in; reserve explicit negative space for downstream overlays.
   - **Authentic UGC (`时尚UGC帖子创建器`)**: Natural, candid, **never staged or studio-lit** (smartphone 24–28mm feel, ambient daylight, lived-in environment, natural fabric creases). If the user asks for "polished studio commercial UGC", explicitly split into two separate deliverables: **Authentic UGC** (trust) vs. **Editorial Paid Ad** (polish).
   - **Livestream Kit (`电商直播素材`)**: Deliver background, cover, handheld promo cards, and transparent PNG overlays with **≥60% open transparent center** so host and live product are never obscured.
3. **Cutout-First + Modular Tool Routing**:
   - Start with canonical transparent cutout via **Lovart Canvas** (`实用工具 → 发丝去背`) or dedicated cutout tool before compositing into scenes or promo layouts.
   - Route clean photography to **Lovart** (`browser` on `lovart.ai`) or **Kling AI MCP** (`image_to_image` with locked Element); route all price badges, spec tables, promo frames, and detail-page typography to **Canva MCP** / **Figma MCP**.
4. **Hard QA & Brand Memory**:
   - Verify visually via `read_file` (garment/hardware fidelity vs. source photo, zero hallucinated text, natural fit/lighting) AND programmatically via Pillow (`SHA-256 != source`, pure `#FFFFFF` check where required, genuine RGBA alpha `a_min == 0` on cutouts & livestream overlays, exact pixel dimensions).
   - Persist locked product references, Element IDs, and Canva Brand Kit into `BRAND.md` + `creative-manifest.json`, and flag any placeholder prices/specs.

## Non-Negotiable Rules

- **Never bake prices, promo badges, or text into studio model or lifestyle AI photos.**
- **Never blend authentic UGC with glossy studio lighting** — separate them explicitly.
- **Confirm billable credits before generation; never auto-retry failed billable jobs.**

## Functional & Engineering Architecture

### SKU Visual Data Contract (`sku-visual-contract.json`)
Lock per-SKU state before generating multi-slot assets:
```json
{
  "sku_id": "SKU-001",
  "canonical_cutout": { "path": "outputs/sku_nobg.png", "sha256": "...", "alpha_verified": true },
  "kling_element_id": "...",
  "immutable_product_dna": "exact silhouette, hardware finish, stitching, colorway HEX",
  "selling_point_slots": [
    { "slot": "main_hero", "channel": "amazon", "proof_job": "silhouette", "zero_text": true },
    { "slot": "lifestyle_01", "channel": "taobao", "proof_job": "use_case", "zero_text": true, "overlay_layer": "canva_promo_frame_v1" }
  ]
}
```

### Channel Compliance & Model Routing Matrix
| Channel | Spec & Compliance Gate | Base Visual Engine | Copy / Promo Layer |
| :--- | :--- | :--- | :--- |
| **Amazon Main / A+** | Pure `#FFFFFF` main (`>=85%` product fill, zero badges); A+ `1464×600` evergreen only (zero prices/dates) | Lovart `发丝去背` + `Seedream 5.5` / `Flux.2 Max` | Canva/Figma evergreen benefit cards |
| **Taobao / Tmall / JD** | `1200×1200` / `3:4` `1200×1600`, `750/790px` detail slices; keep 1 clean white SKU for feed eligibility | Lovart `电商高端工作室` / `生活场景` (strict zero-text) | Modular Canva/Figma swappable promo frames |
| **Authentic UGC** | 24–28mm smartphone lens, ambient daylight, lived-in creases (never studio key light) | Lovart `时尚UGC` / Kling `image_to_image` (locked Element) | Native platform captioning only |
| **Livestream Kit** | `1920×1080` or `1080×1920` RGBA PNG with `>=60%` transparent center | Lovart cutout + Canva vector frame | Verified RGBA alpha overlay |

### Batch Automation, Failure Recovery & QA Criteria
- **Evidence-Tier Anti-Fabrication Gate**: Tag every selling-point claim as `Verified` (backed by SKU spec/test report), `Pending` (isolated in `Placeholder Facts`), or `Blocked` (forbidden clinical/superlative claim). Pair every product reference with an explicit **Anti-Text-Leak clause** (*"Product typography/logo appears ONLY on the product itself — never leaked onto walls, vehicles, props, or signs"*).
- **Batch SKU Pattern (Cutout-Once → Fan-Out)**: Run 1 canonical `发丝去背` cutout → register `element_id` → fan out studio, lifestyle, and detail clean plates → compose modular promo badges across seasonal campaigns without re-shooting base photography.
- **Defect Recovery**: Garment/hardware drift → reduce denoise and re-bind `element_id`/cutout composite; accidental baked-in AI text → `智能消除` clean-plate repair rather than full re-generation; grey studio haze → `AI 图片质感清洗`.
- **Programmatic QA Gate**: Pillow check confirming `SHA-256(out) != SHA-256(src)`, Amazon border pixels `RGB == (255, 255, 255)`, RGBA cutouts/overlays `alpha_min == 0` with `>=60%` transparent center area for livestream frames, and 100% `read_file` visual check for zero hallucinated text or logo warp.

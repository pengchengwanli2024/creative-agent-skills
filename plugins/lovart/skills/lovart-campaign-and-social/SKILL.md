---
name: lovart-campaign-and-social
description: Use when producing campaign posters, multi-size marketing extensions, social media carousels or multi-slide suites (Xiaohongshu, Instagram, YouTube banners), promotional email long-scrolls, double-sided cards, or App Store and Google Play listing assets.
---

# Lovart Campaign, Social & Multi-Size Studio

Distills Lovart 2.0's campaign & social verticals (`海报设计`, `营销宣传物料端到端设计与交付`, `社媒套图`, `邮件长图`, `横幅设计`, `移动应用商店素材工具包`, `贺卡与邀请函`) across Lovart, Canva, Figma, and Mobbin.

## Required Workflow

1. **Benchmark & Pre-Flight**:
   - Check `BRAND.md`, `creative-manifest.json`, and `canva:list-brand-kits`. Use **Mobbin MCP** if App Store / mobile / landing visual benchmarks are needed.
   - Check whether an approved Master KV already exists (**inherit existing master hero** rather than restarting from scratch).
2. **Hero-First Gate (Never Batch Before Hero Lock)**:
   - Produce **1 Master Hero KV** (or Slide 1 Cover) first via **Lovart** (`browser` on `lovart.ai`, using `海报设计` / `营销宣传物料端到端设计与交付` / `横幅设计`) or **Kling AI MCP** / `image-generator`.
   - Choose explicit delivery mode up front:
     - **Pure Background / Clean Plate** (text-free artwork with deliberate negative space for live HTML/CSS or Canva/Figma vector copy), OR
     - **Full Composed Visual** (artwork + editable vector text/price/badge layers built in **Canva MCP** or **Figma MCP** — NEVER bake dense CJK body copy, pricing, or promo terms into AI pixels).
   - Inspect Master Hero at 100% zoom via `read_file` and obtain explicit approval before fanning out.
3. **Channel-Specific Structure Rules**:
   - **Social Suites / Carousels (`社媒套图`, e.g., Xiaohongshu 3:4 `1242×1660px`)**: Lock shared design tokens (palette, grid, typography, header/counter baseline), BUT **vary composition per slide role** to build narrative progression (Cover Hook → Overview/Matrix → Hero Spotlight → Use-Case/Routine → Proof/Perks → Offer CTA). Never duplicate one flat layout across all slides.
   - **Website Banners (`横幅设计`)**: Re-compose separately for Desktop (`1920×650px`, `1200px` center safe container) and Mobile (`750×900–1000px`); never naive-crop desktop to mobile. For YouTube banners (`2560×1440px`), lock all critical elements inside centered `1546×423px`.
   - **Promotional Emails (`邮件长图`)**: Structure on `600px` logical width (`1200px` @2x) with clear vertical reading rhythm (Hero → Product Picks → Offer/Perks → CTA → Footer). Prefer modular sliced visuals + live HTML text/CTAs/alt-text over one giant flat image.
   - **Print / Cards (`印刷展架`, `双面贺卡`)**: Default greeting/invitation cards to double-sided design; keep vector typography, bleed margins, and flag RGB→CMYK pre-press conversion.
   - **App Store / Play Store Kits (`移动应用商店素材工具包`)**: Lock device frame style, headline cadence, and real app screenshots (never fake UI screens with AI).
4. **Parallel Multi-Size Fan-Out & QA**:
   - After Hero sign-off, fan out extensions in parallel via **Canva MCP** (`resize-design` / `create-design` / `edit-design` / `export-design`) or **Figma MCP**.
   - Verify exact pixel dimensions, mobile legibility, safe-zone clearance (XHS bottom 15% + right icons; livestream ≥60% transparent center), real RGBA alpha where transparent, and `SHA-256 != source`.
   - Persist approved campaign assets into `BRAND.md` + `creative-manifest.json` and disclose any placeholder copy/pricing.

## Non-Negotiable Rules

- **No blind batch generation before Hero approval** and **no blind auto-retries on billable jobs**.
- **No baked-in prices, dates, or dense Chinese copy inside AI-generated rasters.**

## Functional & Engineering Architecture

### Multi-Channel Extension Matrix & Data Contract (`campaign-matrix.json`)
Track every derived deliverable against its locked Master Hero KV:
```json
{
  "master_hero": { "path": "outputs/hero_kv.png", "sha256": "...", "delivery_mode": "clean_plate" },
  "extensions": [
    { "channel": "xhs_carousel", "size": "1242x1660", "safe_zone": "clear_bottom_15pct_right_icons", "tool": "canva_mcp" },
    { "channel": "youtube_banner", "size": "2560x1440", "safe_zone": "center_1546x423", "tool": "canva_mcp" },
    { "channel": "web_desktop_banner", "size": "1920x650", "safe_zone": "center_1200px", "tool": "figma_mcp" },
    { "channel": "web_mobile_banner", "size": "750x960", "safe_zone": "recomposed_not_cropped", "tool": "canva_mcp" }
  ]
}
```

### Batch Fan-Out, Failure Recovery & QA Criteria
- **Hero-to-Suite Batch Engine**: Approve 1 Clean-Plate Hero KV → clone into Canva Brand Kit / Figma component master → execute parallel `resize-design` + explicit safe-zone repositioning (never blind auto-crop desktop to mobile).
- **Carousel Rhythm Enforcement**: Enforce distinct per-slide layout templates across Slides 1–N (`Cover Hook` → `Overview` → `Spotlight` → `Routine` → `Proof` → `CTA`) while locking shared grid/margin/HEX/font tokens.
- **Failure Recovery & QA**: If mobile preview clips headlines or collides with platform UI chrome, re-compose focal hierarchy in Canva/Figma rather than shrinking body text below legible thresholds. Verify exact `W×H` pixels, `SHA-256 != source`, real App Store screenshots (never AI-hallucinated UI), CMYK print flag for offline stands, and explicit `Placeholder Facts` disclosure.

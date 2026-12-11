---
name: lovart-brand-vi
description: Use when building brand identity or VI systems, 3D logo material explorations, product packaging, physical mockups (apparel, drinkware, boxes, merch), palette extraction from references, or adaptive style transfer onto brand assets.
---

# Lovart Brand VI & Mockup Studio

Distills Lovart 2.0's brand vertical (`品牌识别`, `徽标材质探索器`, `包装设计`, `物品样机`, `配色方案生成器`, `自适应风格迁移总监`) onto your authorized local stack.

## Required Workflow

1. **Pre-Flight & Asset Lock**:
   - Check project `BRAND.md`, `creative-manifest.json`, and `canva:list-brand-kits`.
   - Inspect uploaded logo (SVG/PNG) geometry, proportions, and negative space first. Lock exact logo contour — never let image generators freely redraw or deform brand marks.
   - Stage local files (`logo`, `ref_mood`) to `<Artifact Directory Path>/browser_sandbox/uploads/` before handing to the `browser` subagent on `https://www.lovart.ai`.
2. **Reference Deconstruction & Palette Extraction (`配色方案生成器` + `自适应风格迁移总监`)**:
   - Extract concrete visual parameters from references: primary/secondary/accent HEX + ratio, lighting direction/hardness, texture/grain, lens/DoF.
   - Write an explicit **Reference-Board Usage Rule** per reference image (e.g., *"Use `ref_mood.jpg` ONLY for lighting temperature and shadow atmosphere; never copy its layout or third-party marks"*).
3. **3D Logo Materiality (`徽标材质探索器`)**:
   - Render 2–4 distinct physical finishes (e.g., brushed metal, smoked glass, debossed paper, matte ceramic) strictly preserving the exact uploaded mark geometry (via Lovart `徽标材质探索器` / `browser`, or Kling `image_to_image` + `element_create` locked reference).
4. **Two-Tier Physical Mockups (`物品样机` + `包装设计`)**:
   - First analyze logo style to choose coherent SKU categories and realistic application techniques (canvas embroidery/screenprint, laser-etched tumbler, foil-stamped/blind-debossed rigid box).
   - Offer/deliver two explicit mockup modes matching Lovart's pattern:
     - **Pure-Logo Minimal**: clean mark application only.
     - **Extended Brand Look**: add restrained micro-typography, edition numbers, rules, and simple vector marks (typeset editable copy in **Canva MCP** / **Figma MCP**, never raw diffusion text).
5. **Lock & Persist Brand Memory**:
   - Save approved palette, logo variants, and mockups into **Canva Brand Kit** (where applicable), register core hero SKU/mascot as **Kling Elements**, and persist `BRAND.md` + `creative-manifest.json`.
   - End with an explicit **Placeholder Facts to Replace Before Launch** block listing every invented brand name, copy line, GSM/material spec, or origin claim.

## Non-Negotiable Rules

- **Confirm billable credits before generation**; follow single-submission approval (no blind auto-retries).
- **Never present invented brand copy or material specs as verified client facts** — isolate them in a dedicated `Placeholder Facts` section.
- **Verify every output visually via `read_file`** against the source logo and run `SHA-256 != source` checks on edited mockups.

## Functional & Engineering Architecture

### Brand VI Data Contract (`brand-vi-tokens.json`)
- **Logo Geometry Lock**: `{ source_svg_path, sha256, aspect_ratio, min_clear_space_ratio, forbidden_distortions }`.
- **Materiality & Mockup Matrix**: `{ material_id, finish_prompt, lighting_kelvin, application_method ("deboss"|"foil"|"embroidery"|"laser_etch"), tier ("pure_logo"|"extended_brand"), vector_overlay_tool }`.
- **Reference-Board Contracts**: Every mood/texture image carries explicit `{ role, attach_when, never_use_for }` so style transfer inherits lighting/surface grain without cloning third-party layouts or marks.

### Batch Automation, Failure Recovery & QA Gates
- **Batch Mockup Pattern**: Lock flat monochrome SVG + 1 verified 3D material master first → fan out coherent SKU mockups (apparel, tumbler, rigid box) sharing identical lighting temperature → typeset Extended Brand Look micro-copy in Canva/Figma vector layers.
- **Logo Deformation Recovery**: If diffusion alters mark stroke weights or kerning, stop regenerating; extract clean substrate surface plate and composite exact vector/PNG logo via perspective warp (`实物效果` / Figma / Canva).
- **QA Verification Criteria**: Side-by-side `read_file` visual overlay check against source logo geometry, HEX delta & WCAG `>=4.5:1` text-contrast audit against locked brand palette, print pre-press checklist (3mm bleed, RGB→CMYK gamut warning), `SHA-256 != source`, and mandatory `Placeholder Facts` block for any invented GSM/origin/copy specs.

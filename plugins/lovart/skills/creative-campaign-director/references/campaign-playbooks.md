# Campaign Playbooks (Distilled from Lovart 2.0 Verticals)

Load only the vertical playbook matching the current deliverable.

---

## 1. Brand Identity & VI System (`品牌识别` / `包装设计` / `品牌风格物料封装器`)

**When:** Building a new brand world, logo/material exploration, packaging, mockups, or packaging approved assets into a reusable kit.

1. **Brand Anchor (`BRAND.md`)**: Lock brand positioning, primary/accent hex palette, typography pairing (CN + EN), surface/material language (e.g., anodized titanium, matte ceramic, architectural glass), lighting signature, and forbidden visual clichés.
2. **Logo & Material Exploration**: Test mark geometry on flat monochrome first, then render 2–3 physical materials (metal deboss, glass etch, woven tag, packaging die-cut) before locking final finishes.
3. **Hero Application & Mockup Suite**: Validate the system on 1 signature touchpoint (e.g., flagship box or hero OOH billboard), then extend to packaging, apparel/merch mockups, and 4–15s logo motion intro (Kling `image_to_video` + invideo sound sting).
4. **Package Reusable Brand Assets**: Save approved logo/palette into **Canva Brand Kit**, register core product/mascot references as **Kling Elements**, and update local `BRAND.md` so every downstream campaign inherits identical identity.

---

## 2. End-to-End Campaign & Multi-Size Extension (`营销宣传物料端到端设计与交付` / `海报设计`)

**When:** Delivering a master poster / Key Visual (KV) plus coordinated multi-channel adaptations.

1. **Brief Lock**: Confirm campaign hook, single visual focal point, mandatory legal/logo items, and exact deliverable list.
2. **Master Hero KV (16:9 or 3:4 Master)**:
   - Generate clean artwork with explicit negative space for typography (never rely on AI generators for dense Chinese body copy or fine legal text).
   - Compose editable headlines, badges, and logos in **Canva** or **Figma** on separate layers over the approved artwork.
3. **Hero Approval Gate**: Inspect Master KV at 100% zoom before fanning out.
4. **Parallel Multi-Size Safe-Crop Matrix** (via Canva `resize-design` / `create-design` + targeted repositioning):

| Deliverable | Standard Size / Ratio | Critical Safe-Zone Rule |
| :--- | :--- | :--- |
| **小红书封面** | `1242×1660px` (3:4) | Keep title + focal subject away from bottom 15% UI overlay and top-right icons |
| **YouTube 频道横幅** | `2560×1440px` (16:9) | All critical logo, text, and product MUST stay inside centered `1546×423px` all-device safe zone |
| **淘宝 / 电商主图** | `1200×1200px` (1:1) or `3:4` | Product occupies ≥55–65% frame; reserve top/bottom bands for price/promo tags without colliding with product |
| **印刷展架 / 易拉宝** | e.g. `80×200cm` (2:5) | Keep text vector/editable; add bleed margins; flag CMYK pre-press conversion if exported as RGB PDF |
| **直播间贴片** | `1920×1080px` or `1080×1920px` PNG | Transparent center (`>=60%` open area) so host & live product are never obscured; verify real RGBA alpha |
| **社媒轮播套图** | `1080×1350px` (4:5) or `1080×1440px` | Slide 1 = hook + Hero; Slides 2–N = locked grid, margin, header baseline, and color tokens |

---

## 3. E-Commerce & Product Visual Suite (`电商促销品牌设计` / `淘宝商品视觉` / `Amazon A+`)

**When:** Producing conversion-focused product imagery, studio model lookbooks, or promotion badges.

1. **Canonical Product Cutout First**: Cleanly remove background (`发丝去背` on Lovart Canvas or dedicated cutout tool) and verify transparent PNG alpha + unchanged product geometry before placing the product into scenes.
2. **Modular Component Separation**: Keep product cutout, lifestyle/studio backdrop, promotional badges/frames, and copy on separate layers so price/date updates never require re-generating imagery.
3. **Conversion Sequence**:
   - Main Hero (instant silhouette recognition on clean/high-contrast backdrop)
   - Key Selling-Point Callout cards (1 benefit per frame, real editable typography)
   - Lifestyle / Real-Scale Context shot (consistent lighting direction matching the product highlights)
   - Detail / Craftsmanship macro or A+ comparison module.

---

## 4. Commercial TVC / UGC Video & Storyboard Pipeline (`产品电视广告` / `好物种草视频` / `视频重制`)

**When:** Producing flagship hero videos (e.g., 15–30s 4K HDR commercial, product launch spot, UGC review, or animated poster).

1. **Pre-flight Discovery (Mandatory)**:
   - Call `kling-ai:who_am_i` and `kling-ai:query_membership_and_credits` to discover live `availableModels`, supported resolutions/durations, and balance.
   - Check `invideo:current_user` for workspace and credit status.
2. **Thinking-Mode Shot List (Approve Before Rendering)**:
   - Break 15s into discrete 5s beats (e.g., `0–5s Studio Reveal` → `5–10s Dynamic Action / Hero Feature` → `10–15s Packshot + Logo End-Card`), specifying camera movement, lighting, first/last frame anchor, and sound design per beat.
   - **Subject Locking**: Upload verified hero product/character stills and bind them via **Kling Elements (`element_create`)** or strict `image_to_video` first-frames — do NOT fall back to unanchored `text_to_video` on product shots where geometry matters.
3. **Cost Gate & Single-Submission Approval**:
   - Present exact workflow, model, resolution, aspect ratio, duration, clip count, and billing disclosure. Submit ONLY after explicit approval.
4. **Clip QA Before Editing**:
   - Inspect every generated clip for geometry morphing, logo distortion, flicker, and actual exported resolution before importing to the timeline.
5. **Timeline Mastering in `invideo`**:
   - Assemble clips on a multitrack timeline (`new_project` → `new_timeline` → `add_media` → `edit_timeline`): add pacing cuts/speed ramps, unified color grade, kinetic callouts/subtitles, music + SFX + voiceover with audio ducking.
   - Visually inspect keyframes (`check_timeline` / `capture`) before final `export`.

---

## 5. AI Visual Polish & Deterministic Post-Processing (`AI 图片质感清洗` / `变清晰` / `精准编辑`)

**When:** Removing AI "plastic" artifacts, upscaling existing shots to 4K, removing backgrounds, or fixing a localized region.

- **Upscale / 变清晰**: Use a dedicated upscaler (Lovart Canvas `变清晰` / dedicated upscale tool). NEVER send an existing product photo to open-ended `text_to_image` or high-denoise `image_to_image` just to increase resolution.
- **Relighting vs. Upscaling Split**: If the user requests BOTH "upscale `hero_raw.png` to 4K" AND "cleaner studio lighting":
  1. First clean/cutout or preserve exact hardware geometry (`hero_raw.png`).
  2. Apply controlled low-drift studio lighting adjustment (or composite cleaned hardware onto a studio-lit backdrop so lenses/logos/buttons stay 100% faithful).
  3. Upscale the verified result to 4K and run pixel + visual hardware-fidelity diff against `hero_raw.png`.
- **AI Texture Cleanup (`AI 图片质感清洗`)**: Target concrete defects — oversaturated cyan/orange glow, waxy skin/plastic reflections, garbled micro-text, uneven grain — with targeted local edit/re-grade + subtle natural film grain rather than full regeneration.

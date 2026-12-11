# Lovart 2.0 Workspace & Browser Collaboration Guide

## Access Mode Predicate (Check First)

1. **If `LOVART_ACCESS_KEY` and `LOVART_SECRET_KEY` are both set in the shell environment** (and upstream [`lovartai/lovart-skill`](https://github.com/lovartai/lovart-skill) is installed):
   - Optional OpenAPI CLI is available via upstream `agent_skill.py`.
   - Always run `config --json` and `threads --json` before `chat` to reuse active project and thread state (`~/.lovart/state.json`), and always inspect `failures` and `generation_succeeded` in the JSON response.
   - For upscaling via CLI, ALWAYS pass `--include-tools upscale_image`.
2. **Otherwise (default browser workflow)**:
   - **Do NOT search the Lovart web UI for `AK/SK 管理`** — Lovart replaced web-UI AK/SK creation with `Codex for Lovart`.
   - Use Antigravity's built-in **`browser` subagent** (`Model: "flash"`) directly on the authenticated `https://www.lovart.ai` session.

---

## Collaborating via Antigravity `browser` Subagent

### 1. Staging Local Files for Upload (Mandatory Sandbox Rule)
The `browser` subagent cannot read arbitrary workspace paths. Before asking it to upload a local reference image (e.g., `shoe.png` or `hero_raw.png`) into Lovart:
1. Copy the file to `<Artifact Directory Path>/browser_sandbox/uploads/<filename>` (single-segment filename).
2. Pass ONLY the bare `<filename>` to the browser subagent for `setInputFiles` / `fileChooser.setFiles`.
3. If the browser subagent also needs to visually compare a reference via `read_file`, stage a copy under `<Artifact Directory Path>/browser_sandbox/references/<filename>` and pass that full path.

### 2. Project & Thread Continuity on `lovart.ai`
- Check **`最近项目`** (left sidebar) before clicking **`+ 新建项目`**. Reuse the active campaign project/canvas so brand assets, cutouts, and style anchors stay on one infinite canvas.
- **Thinking vs. Fast Mode**: Pick the reasoning mode on the **first message** of a thread (Lovart locks reasoning mode per thread — start a new thread only when switching topic or mode).
  - Use **Thinking** for brand VI, multi-poster systems, and complex campaigns.
  - Use **Fast** for quick single variations or simple edits.

### 3. Leveraging Lovart 2.0 Native Capabilities
- **Skills Hub (`https://www.lovart.ai/zh/skills`)**: Lovart organizes curated vertical agents under `Branding`, `Website`, `E-commerce`, `Social Media`, `Ads & Creative` (e.g., `海报设计`, `营销宣传物料端到端设计与交付`, `电商促销品牌设计`, `包装设计`, `AI 图片质感清洗`, `动态海报生成器`). Invoke matching official skills via `试用此技能` when appropriate rather than writing raw prompts from scratch.
- **Canvas Quick-Edit Tools (`实用工具`)**: Use dedicated deterministic canvas actions whenever available:
  - `发丝去背` (hair/edge-preserving background removal)
  - `变清晰` (4K HD upscale — NOT regeneration)
  - `精准编辑` (localized region edit)
  - `延长视频` (video extension)
  - `实物效果` (product mockup application)
- **Multi-Model Canvas Strength**: Route to Lovart when you want models not covered by Kling MCP (e.g., `Nano Banana 3`, `Seedream 5.5`, `GPT Image 2.6`, `Flux.2 Max`, `Midjourney`, `Seedance 2.5`, `Wan 4`, `MiniMax H3`).

### 4. Browser Safety & Verification
- Confirm credit-consuming generations with the user before clicking generate/run in Lovart.
- Always verify claims against the host's `BROWSER_HOST_FACTS` message and inspect the latest screenshot via `read_file`.
- After exporting/downloading any Lovart canvas asset (especially after `发丝去背` or `变清晰`), run the local pixel/alpha/SHA-256 verification commands in [production-guardrails.md](production-guardrails.md) to confirm the download is the processed output rather than an unchanged source copy.

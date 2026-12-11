# Creative Agent Skills

**English** | [简体中文](README_CN.md)

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Agent Skills Standard](https://img.shields.io/badge/Standard-Agent%20Skills-10B981.svg)](https://agentskills.io)
[![Skills: 18](https://img.shields.io/badge/Skills-18-F43F5E.svg)](#included-plugins--skills)
[![Plugins: 3](https://img.shields.io/badge/Plugins-3-38BDF8.svg)](#included-plugins--skills)

An open-source collection of **18 complementary, RED→GREEN tested Agent Skills**, **3 Antigravity-native plugins**, and **3 zero-dependency Python production scripts** for commercial creative direction, cinema directing, short/comic-drama production, growth ad testing, and AI visual polish.

Follows the [Agent Skills](https://agentskills.io) open standard — compatible with **Antigravity**, **Claude Code**, **Codex**, **Cursor**, **GitHub Copilot**, and **OpenCode**.

---

## Quick Start

### Option A — Install All 18 Skills via `npx skills` (Cross-Platform)

```bash
# Install all 18 skills (auto-detects installed coding agents)
npx skills add pengchengwanli2024/creative-agent-skills --skill '*'

# Target a specific agent globally (-g)
npx skills add pengchengwanli2024/creative-agent-skills --skill '*' -a antigravity -g
npx skills add pengchengwanli2024/creative-agent-skills --skill '*' -a claude-code -g
npx skills add pengchengwanli2024/creative-agent-skills --skill '*' -a cursor -g
```

### Option B — Install as Toggleable Native Plugins in Antigravity

Clone and copy the three plugin bundles directly into `~/.gemini/config/plugins/` (global) or `<your-project>/.agents/plugins/` (workspace):

```bash
git clone https://github.com/pengchengwanli2024/creative-agent-skills.git

mkdir -p ~/.gemini/config/plugins
cp -R creative-agent-skills/plugins/lovart \
      creative-agent-skills/plugins/tapnow \
      creative-agent-skills/plugins/libtv \
      ~/.gemini/config/plugins/
```

Each bundle loads live on the next turn and can be toggled individually under **Customizations → Installed**.

> **Note on LibTV Remote MCP:** `plugins/libtv/mcp_config.json` declares the official public LibTV Remote HTTP MCP endpoint (`https://mcp.liblib.tv/mcp`, standard OAuth 2.1 + PKCE + Dynamic Client Registration). No credentials are bundled — each user signs in with their own LibTV account.

---

## Included Plugins & Skills

The 18 skills are cleanly partitioned into **3 orthogonal studio plugins** with zero overlap:

### 1. Lovart Creative Studio (`plugins/lovart` — 7 Skills)
*Commercial brand identity, multi-size marketing campaigns, e-commerce suites, direct-manipulation visual polish, and brand skill distillation.*

| Skill | Focus |
| :--- | :--- |
| [`creative-campaign-director`](plugins/lovart/skills/creative-campaign-director/) | Master creative orchestrator, Fast vs. Thinking Brief gate, Reference-Board contracts, Placeholder-Fact disclosure, cost-gating & silent-failure QA |
| [`lovart-brand-vi`](plugins/lovart/skills/lovart-brand-vi/) | Brand VI, 3D logo material explorations, packaging, two-tier physical mockups (pure-logo minimal vs. extended brand look), palette extraction & style transfer |
| [`lovart-campaign-and-social`](plugins/lovart/skills/lovart-campaign-and-social/) | Campaign posters, multi-size safe-crop extensions (Xiaohongshu, YouTube `1546×423`, Taobao, print, livestream), narrative social carousels, email long-scrolls & App Store kits |
| [`lovart-ecommerce-visual`](plugins/lovart/skills/lovart-ecommerce-visual/) | Selling-point-to-visual strategy, Amazon compliance vs. Taobao modular promos, zero-text studio lookbooks & lifestyle scenes, authentic non-staged UGC & livestream overlays |
| [`lovart-video-commercial`](plugins/lovart/skills/lovart-video-commercial/) | 15s/30s single-theme brand TVC, UGC product video, motion posters, 4–15s logo animation, multi-variant invariant character DNA & same-source video frame-extraction fallbacks |
| [`lovart-visual-polish`](plugins/lovart/skills/lovart-visual-polish/) | Fidelity-locked AI texture cleanup (plastic skin, grey haze, noisy edges), 17-tool direct-manipulation routing, hair cutouts, layer splitting, 4K upscaling & SHA-256/alpha QA |
| [`lovart-skill-distiller`](plugins/lovart/skills/lovart-skill-distiller/) | Packages approved brand visuals, video keyframes, provider bindings, and revision feedback into reusable local Antigravity style skills |

---

### 2. TapNow Creative Studio (`plugins/tapnow` — 5 Skills + 1 Script)
*Cinema camera optics, 3D white-box pre-vis, contact-sheet slicing, character foundries, modular growth ad labs, deterministic code-video, and DAG workflow safety.*

| Skill | Focus |
| :--- | :--- |
| [`tapnow-cinema-director`](plugins/tapnow/skills/tapnow-cinema-director/) | 4-wheel cinema camera/lens optics (`Arricam`/`IMAX` + `Cooke`/`Panavision`/`K-35`), 3D white-box pre-vis, unbroken one-take tail→head chaining, `2×2`/`3×3`/`4×4` contact-sheet slicing & 3D spherical relighting |
| [`tapnow-character-foundry`](plugins/tapnow/skills/tapnow-character-foundry/) | Reusable brand spokesperson & mascot asset packs, turnaround/expression contact sheets, style-isolated subject registration & unauthorized-likeness compliance red line |
| [`tapnow-growth-ad-lab`](plugins/tapnow/skills/tapnow-growth-ad-lab/) | Modular 3-second hook A/B testing (locked body + swappable 0–3s hooks), title variants, cultural transcreation (DE text expansion, JP telop/register), cross-platform atomization & anti-fabrication guardrails |
| [`tapnow-code-video-pipeline`](plugins/tapnow/skills/tapnow-code-video-pipeline/) | Decision gate for deterministic code rendering (`Remotion` + `Three.js` + Zod editable parameter cards + `invideo` mastering) over diffusion video |
| [`tapnow-workflow-canvas`](plugins/tapnow/skills/tapnow-workflow-canvas/) | Dual-mode DAG node-graph design, manual dry-run credit safety gate (`手动生成`), non-linear branching, Group-as-Template packaging & 6-part declarative workflow contracts |

---

### 3. LibTV Film & Drama Studio (`plugins/libtv` — 6 Skills + 2 Scripts + Remote MCP)
*Short/comic-drama factory, 4-axis continuity ledgers, causal plot deduction & surgical reshoots, audio-timeline safeguards, 16:9 HTML Director's Treatments, and dual-protocol open agent orchestration.*

| Skill | Focus |
| :--- | :--- |
| [`libtv-script-to-storyboard`](plugins/libtv/skills/libtv-script-to-storyboard/) | Screenplay breakdown, cross-scene hook/foreshadowing ripple impact alerts, `script_v2` shot tables, `9/25-grid` matrices, motivated dialogue choreography & micro-expression control |
| [`libtv-continuity-foundry`](plugins/libtv/skills/libtv-continuity-foundry/) | 4-axis continuity ledger (`continuity-ledger.json`): `CharacterCard` (micro-features + horizontal white-bg 3-view + `voice_id`), sequential `SceneTwin` empty views, `@Image1/@Image2` product lock & 4-axis look-dev |
| [`libtv-plot-deduction-reshoot`](plugins/libtv/skills/libtv-plot-deduction-reshoot/) | Bidirectional plot deduction (`5s before` / `3s after` / 4-grid), non-destructive millisecond segment reshoots (draft-first cost valve), arbitrary-timestamp continuation, 4-axis viral video breakdown & playback-first QA |
| [`libtv-audio-timeline-edit`](plugins/libtv/skills/libtv-audio-timeline-edit/) | Multi-track AI audio & voice cloning, `OmniHuman 1.5` lip-sync, strict 30s non-overlapping zero-pad POP MV audio chunking, mandatory `decibel: -60` mute safeguard, optimistic-locked timeline revisions & subtitle safe zones |
| [`libtv-director-treatment`](plugins/libtv/skills/libtv-director-treatment/) | Turns project canvases or media folders into offline-playable 16:9 Chinese HTML Director's Treatment decks with 3-tier evidence separation, client-vs-internal isolation & honest missing-asset handling |
| [`libtv-agent-open-skills`](plugins/libtv/skills/libtv-agent-open-skills/) | Dual-protocol agent orchestration (OpenAPI vs. Remote HTTP MCP), live `get_model.inputContract` discovery, `run=false` reference-preserving staging, `idempotency_key` recovery & 9-step Blender white-model → Seedance 2.5 live-action pipeline |

---

## Bundled Zero-Dependency Production Scripts

All three helper scripts use only Python 3 standard library (+ `ffmpeg`/`ffprobe`, or macOS `sips` / optional Pillow):

1. **[`slice_grid.py`](plugins/tapnow/skills/tapnow-cinema-director/scripts/slice_grid.py)** — Slices `2×2`, `3×3`, `4×4`, or `5×5` storyboard/turnaround contact sheets into individual PNG tiles with inner-border trim and SHA-256 verification.
   ```bash
   python3 plugins/tapnow/skills/tapnow-cinema-director/scripts/slice_grid.py \
     --input storyboard_3x3.png --grid 3x3 --output-dir outputs/shots --trim 4
   ```
2. **[`storyboard_compiler.py`](plugins/libtv/skills/libtv-script-to-storyboard/scripts/storyboard_compiler.py)** — Validates screenplay JSON (shot numbering, unbound assets, cross-scene hook/foreshadowing ripple integrity) and compiles `script_v2.json`, `grid_batches.json`, and `director_storyboard.md`.
   ```bash
   python3 plugins/libtv/skills/libtv-script-to-storyboard/scripts/storyboard_compiler.py --help
   ```
3. **[`extract_shots.py`](plugins/libtv/skills/libtv-plot-deduction-reshoot/scripts/extract_shots.py)** — Extracts video keyframes by scene-change threshold or exact timestamps, and splits full songs into strict continuous non-overlapping zero-pad chunks (`0–30s`, `30–60s`, ..., exact remainder) as 48kHz WAV/MP3.
   ```bash
   python3 plugins/libtv/skills/libtv-plot-deduction-reshoot/scripts/extract_shots.py \
     split-audio --input song.mp3 --segment 30 --output-dir outputs/audio_chunks --format wav
   ```

---

## Disclaimer & License

This is an independent open-source skill collection distilled from real-world creative production workflows across modern AI creative canvases (Lovart, TapNow, LibTV) and orchestrated for multi-tool coding agents (Kling AI, invideo, Canva, Stitch, Figma, Mobbin, Remotion). It is **not** officially affiliated with, sponsored by, or endorsed by Lovart, TapNow, or LiblibAI/LibTV. All product names and trademarks belong to their respective owners.

Licensed under the [Apache License 2.0](LICENSE).

---
name: lovart-skill-distiller
description: Use when packaging approved brand posters, campaign visuals, hero videos, or recurring creative feedback into a reusable local Antigravity skill, plugin, or brand style system so future campaigns automatically reproduce the exact visual DNA.
---

# Lovart Skill Distiller (Brand-to-Skill Packager)

Distills Lovart 2.0's **`Skill Creator`**, **`品牌风格物料封装器`**, **`参考` 规则板**, and **`Arti` 自进化技能** into clean, Antigravity-native reusable style skills — following `agy-customizations` and `writing-skills` standards.

## Required Workflow

1. **Choose Scope & Correct Antigravity Discovery Path**:
   - **Project-scoped style skill** (for one brand repo): `<workspace>/.agents/skills/<brand>-brand-style/` (plus optional `<workspace>/.agents/rules/<brand>-style.md`).
   - **Global reusable style skill** (across all projects): `~/.gemini/config/plugins/<brand>-style/` (with `plugin.json` + `skills/<brand>-style/SKILL.md`) or `~/.gemini/config/skills/<brand>-style/SKILL.md`.
   - **Never** invent unsupported paths like `.gemini/rules/`.
2. **Extract Verifiable Visual & Motion DNA** (from approved posters/stills/videos):
   - **Color & Surface**: exact HEX palette, proportion ratios (e.g., 60/30/10), lighting direction/hardness, film grain/finish rules.
   - **Typography & Grid**: CN/EN font stack, weight/tracking hierarchy, safe zones, logo clear-space & minimum size.
   - **Video/Motion Grammar** (if video exists): FPS, beat lengths, permitted vs. banned camera moves, color grade, end-card lockup, audio mood, and keyframe stills extracted via `ffmpeg` / Lovart `截帧` (never embed huge raw `.mp4` binaries inside the skill folder — store light keyframes + external path).
   - **Provider Bindings**: record live IDs (`canva_brand_kit_id`, `kling_elements`, `lovart_project_url`) so downstream skills attach real assets instead of re-guessing.
3. **Build the Rule-Annotated Reference Board (`references/reference-board.json`)**:
   - Mirror Lovart's top-bar `参考` panel: assign EVERY approved reference image/keyframe an explicit machine-readable **usage contract** (`role`, `attach_when`, `never_use_for`, `sha256`), e.g.:
     ```json
     {
       "file": "references/poster-01.png",
       "role": "lighting_and_palette_anchor",
       "attach_when": "generating new campaign backgrounds or hero stills",
       "never_use_for": "copying headline wording or cloning composition verbatim"
     }
     ```
4. **Author a SDO-Compliant Lean Skill (`SKILL.md` + `references/`)**:
   - Keep `SKILL.md` compact (< 500 words) with valid frontmatter: lowercase hyphenated `name`, third-person `description` starting with `"Use when..."` listing ONLY triggering conditions (never summarize the workflow in `description`).
   - Put heavy token tables, prompt skeletons, negative prompts, and `evolution-log.md` (capturing user feedback revisions, `Arti`-style) in `references/`.
   - Include a mandatory pre-delivery QA checklist + `Placeholder Facts` disclosure rule.
5. **Verify Live Discovery & Clean-Session Test**:
   - Verify Antigravity discovers the new skill/plugin live (via `GetAllPlugins` for plugins, or confirming discovery path for workspace skills) and surface `[<DisplayName>](customization://<dir>)` for global plugins.
   - Test with a minimal zero-context prompt (e.g., *"Create a new seasonal poster for `<brand>`"*) via subagent to confirm the skill triggers cleanly and reproduces locked tokens/references without drifting.

## Non-Negotiable Rules

- **Never bundle raw secrets, API keys, or unlicensed font binaries** into a skill package.
- **Never copy bloated 15-folder templates** — use Antigravity's progressive disclosure (`SKILL.md` + `references/` + optional `scripts/`).
- **Always separate verified brand facts from campaign placeholder copy.**

## Functional & Engineering Architecture

### Skill Package Artifact Contract
```text
<scope>/<brand>-brand-style/
├── SKILL.md                       # <500 words; frontmatter name + "Use when..." description
└── references/
    ├── reference-board.json       # [{ file, role, attach_when, never_use_for, sha256 }]
    ├── design-tokens.json         # HEX ratios, CN/EN font stack, safe-zone rects, motion grammar
    ├── provider-bindings.json     # { canva_brand_kit_id, kling_elements[], lovart_project_url }
    └── evolution-log.md           # Arti-style append-only feedback & revision rules
```

### Arti Self-Evolution Loop & Verification Gates
- **Feedback-to-Rule Compilation**: Every human review comment ("too cyan", "logo too close to bottom chrome", "avoid plastic skin") is distilled into an atomic entry in `references/evolution-log.md` and promoted into `SKILL.md` guardrails once confirmed across ≥2 deliverables.
- **Discovery & Packaging Validation**: For global plugins, validate `plugin.json` strictly against allowed top-level fields (`name`, `displayName`, `description`, `version`, `logo`, `suggestedPrompts`, `author`, `homepage`, `repository`, `disabled`) and verify live registration via `GetAllPlugins`.
- **RED → GREEN Behavioral QA Gate**: Run a clean zero-context subagent prompt *before* and *after* loading the distilled skill to prove locked HEX palette, reference-board usage constraints, provider asset bindings, and `Placeholder Facts` separation trigger deterministically without visual drift.

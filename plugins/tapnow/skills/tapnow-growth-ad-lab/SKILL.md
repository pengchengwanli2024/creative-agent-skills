---
name: tapnow-growth-ad-lab
description: Use when building high-converting performance ad campaigns, 3-second TikTok/Reels hook A/B tests, title/CTA variants, multi-market ad localization (e.g., JP, DE, US), cross-platform content atomization, or competitor-grounded product ad kits across TapNow, invideo, Canva, and Mobbin.
---

# TapNow Growth Ad & Hook Lab

Distills TapNow's growth & e-commerce scenarios (`TikTok 钩子实验室`, `开头钩子测试`, `标题变体`, `广告本地化`, `尺寸适配器`, `跨平台内容复用器`, `客户之声广告`, `数字人口播`, and `一键电商组图` competitor grounding) onto **invideo MCP**, **Canva MCP**, **Mobbin MCP**, and **TapNow**.

## Non-Negotiable Pushbacks (Enforce Up Front)

1. **Zero Fabricated Stats or Claims (Strict Anti-Hallucination Boundary)**: Never invent clinical, lab, speed, or comparative metrics. Refuse immediately and substitute verified proof (real telemetry, live visual demo, real customer quotes, or documented benchmarks). Explicitly list any unconfirmed numbers in a **Placeholder Facts** block.
2. **Modular Hook Swaps — Never Remake 5 Full 30s Videos**: Split the winning 30s master into **`Hook (0–3s)` + `Locked Core Demo (3–22s)` + `Swappable Proof/CTA End-Card (22–30s)`**. Test 3–5 distinct 3s hooks spliced onto the identical locked core so spend stays lean and attribution stays clean.
3. **Transcreation — Never Raw Auto-Translated Subtitles**: Adapt idioms, persuasion angle, formality register, currency/units, on-screen UI labels, voiceover, and destination landing page parity per market.

## Required Growth Production Workflow

1. **Competitor & Pattern Grounding (`Mobbin MCP` + Web Search)**:
   - Before drafting hooks or ad frames, benchmark real category ads, landing flows, and visual conventions (mirroring TapNow `design-room` competitor research). Lock verified product facts and compliance boundaries first.
2. **Modular 3-Second Hook Matrix (`TikTok 钩子实验室` / `开头钩子测试`)**:
   - Design 4–5 distinct 0–3s hook archetypes while keeping 3–30s fixed:
     - *Pain-Point Interrupt* / *Payoff-First Result* / *Before-After Split* / *Verified Proof Quote* / *Contrarian Question*.
   - Produce modular 3s video/talking-head hooks via **TapNow** (`数字人口播` / `OmniHuman 1.5` / `TikTok 钩子实验室`) or **Kling AI MCP**, then assemble all 5 hook variants cleanly onto the locked core timeline in **`invideo MCP`** (`edit_timeline` + `export`) — never re-render the full 30s body.
3. **Cross-Platform Atomization (`跨平台内容复用器` — Native Re-Composition, Never Lazy Cropping)**:
   - **TikTok / Reels (9:16)**: Sound-on pacing, fast hook in first 1.5s, bold captions clear of bottom/right UI chrome (**invideo MCP**).
   - **Instagram Feed (4:5)**: High thumb-stop cover + narrative carousel or sound-off captioned cut (**Canva MCP** + **invideo MCP**).
   - **LinkedIn B2B (4:5 or 1:1)**: Sound-off high-contrast captions, ROI/workflow framing, or crisp insight carousel (**Canva MCP** `create-design` / `resize-design`).
4. **Cultural Transcreation Rules (e.g., Japan & Germany)**:
   - Validate winning English hooks first before paying to localize losers.
   - **Germany (DE)**: Proof-driven engineering tone, formal *Sie* (LinkedIn/B2B) vs. *Du* (consumer TikTok), **reserve 20–35% extra text width** in Canva/invideo layouts for German string expansion, strict *UWG* anti-hype compliance, `€` currency.
   - **Japan (JP)**: Reassurance/ease-of-use focus, polite *desu/masu* register, crisp Japanese telop captions with natural phrase-level line breaks (never mid-word splits), *Keihin Hyojiho* compliance, `¥` currency, prioritize TikTok/IG over low-scale LinkedIn JP.
   - Record native voiceover/dubbing via **invideo** / **TapNow (`Seed Audio 1.5` / `Fish Audio Lab`)** rather than English VO + bare subs.
5. **Measurement & Cost Hygiene**:
   - Use modular naming (`MARKET_PLATFORM_HOOK_BODY_CTA_LANG_RATIO`), judge Hooks by 3s thumbstop rate, Body by hold rate, and CTA by CPA (never CTR alone). Confirm billable credits before generating; zero blind auto-retries.

## Functional & Engineering Architecture

### Modular Ad Experiment Data Contract (`ad-matrix.json`)
```json
{
  "campaign_id": "Q4_LAUNCH",
  "verified_claims_only": ["30-second heat-up (spec sheet p.4)"],
  "placeholder_facts_pending": ["final DE promo price EUR"],
  "locked_core_body": { "range_sec": "3-22", "clip_path": "clips/core_v1.mp4", "sha256": "..." },
  "hooks_0_3s": [
    { "hook_id": "H01_PAIN", "archetype": "pain_interrupt", "voice": "native_en", "asset": "clips/h01.mp4" },
    { "hook_id": "H02_PAYOFF", "archetype": "payoff_first", "voice": "native_en", "asset": "clips/h02.mp4" }
  ],
  "locales": [
    { "market": "DE", "register": "Sie_B2B", "text_expansion_pad_pct": 30, "currency": "EUR", "compliance": "UWG" },
    { "market": "JP", "register": "desu_masu", "telop_phrase_break": true, "currency": "JPY", "compliance": "Keihin_Hyojiho" }
  ]
}
```

### Batch Atomization, Failure Recovery & QA Gates
- **Batch Matrix Engine (`1 Core × N Hooks × M Platforms`)**: Validate top 1–2 English hooks first → splice winning 0–3s hooks onto the identical locked `3–22s` body in `invideo MCP` (`edit_timeline`) → only then transcreate proven winners into DE/JP via native VO (`Seed Audio 1.5` / `Fish Audio Lab` / `invideo`) and native Canva/invideo layouts.
- **Failure Recovery**: Unverified superlative/clinical claim requested → reject fabrication immediately, swap to live product proof or isolate in `Placeholder Facts`; German copy wraps/clips → apply `+20–35%` container buffer in Canva/invideo before re-export; TikTok captions collide with right/bottom UI chrome → move captions into vertical center-safe band (`y: 18%–72%`).
- **QA Verification Criteria**: Confirm strict attribution filenames (`MARKET_PLATFORM_HOOK_BODY_CTA_LANG_RATIO`), `invideo:check_timeline` + `capture` frame audit via `read_file` for every locale/ratio, native currency/register check, and zero shared-body re-renders across hook variants.

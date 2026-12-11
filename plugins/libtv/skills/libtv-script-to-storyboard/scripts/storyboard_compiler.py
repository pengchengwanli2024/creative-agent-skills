#!/usr/bin/env python3
"""Zero-dependency LibTV Script-to-Storyboard Compiler & Ripple Auditor.

Validates screenplay/shot JSON for:
- Sequential shot numbering & duration budget tolerance
- Unbound character, scene, and prop asset references
- Cross-scene foreshadowing & hook ripple integrity
- Deterministic compilation into LibTV `script_v2.json`, `grid_batches.json`
  (3x3 or 5x5 contact-sheet prompt matrices with 20% discard budget metadata),
  and a readable `director_storyboard.md` table.
"""

import argparse
import hashlib
import json
import math
import pathlib
import sys
from typing import Any


DEMO_SCREENPLAY: dict[str, Any] = {
    "project_title": "Ozon Ceramic Pour-Over Kettle — 18s Story Spot",
    "target_duration_sec": 18.0,
    "assets": {
        "characters": ["char_barista_maya"],
        "scenes": ["scn_morning_kitchen", "scn_studio_counter"],
        "props": ["prop_matte_kettle", "prop_glass_dripper"],
    },
    "hooks": [
        {
            "id": "hk_01",
            "scene_no": 1,
            "summary": "Precision gooseneck water stream hits dark roast bloom in 1000fps macro",
        }
    ],
    "foreshadowing": [
        {
            "id": "fs_01",
            "setup_scene": 1,
            "payoff_scene": 3,
            "summary": "Digital 92C base readout established in opening cut pays off in final steady-temp pour",
            "status": "active",
        }
    ],
    "shots": [
        {
            "shot_no": 1,
            "scene_no": 1,
            "phase": "hook",
            "duration_sec": 3.0,
            "shot_size": "ECU",
            "camera_movement": "slow macro push-in",
            "characters": ["char_barista_maya"],
            "scene_id": "scn_morning_kitchen",
            "prop_ids": ["prop_matte_kettle", "prop_glass_dripper"],
            "visual_prompt": "5200K morning backlight through steam, precision gooseneck stream from matte black kettle",
            "dialogue_vo": "Why does your home pour-over taste bitter?",
            "sfx_bgm": "gentle water bloom hiss + soft Rhodes chord",
        },
        {
            "shot_no": 2,
            "scene_no": 1,
            "phase": "proof",
            "duration_sec": 3.0,
            "shot_size": "CU",
            "camera_movement": "tilt down to OLED base",
            "characters": ["char_barista_maya"],
            "scene_id": "scn_morning_kitchen",
            "prop_ids": ["prop_matte_kettle"],
            "visual_prompt": "Close-up of clean 92C indicator on kettle base; product logo strictly on kettle body only",
            "dialogue_vo": "Two degrees off ruins delicate acidity.",
            "sfx_bgm": "subtle digital chime",
        },
        {
            "shot_no": 3,
            "scene_no": 2,
            "phase": "demo",
            "duration_sec": 4.0,
            "shot_size": "MS",
            "camera_movement": "orbit 35deg hero arc",
            "characters": ["char_barista_maya"],
            "scene_id": "scn_morning_kitchen",
            "prop_ids": ["prop_matte_kettle", "prop_glass_dripper"],
            "visual_prompt": "Maya pours balanced spiral stream with ergonomic counterweight handle",
            "dialogue_vo": "Precision PID locks 92 degrees to the second.",
            "sfx_bgm": "warm acoustic pulse",
        },
        {
            "shot_no": 4,
            "scene_no": 2,
            "phase": "demo",
            "duration_sec": 4.0,
            "shot_size": "CU",
            "camera_movement": "tracking profile follow",
            "characters": [],
            "scene_id": "scn_studio_counter",
            "prop_ids": ["prop_glass_dripper"],
            "visual_prompt": "Amber coffee swirling cleanly into double-walled glass server",
            "dialogue_vo": "Zero splash, clean extraction every morning.",
            "sfx_bgm": "rich liquid pour foley",
        },
        {
            "shot_no": 5,
            "scene_no": 3,
            "phase": "cta",
            "duration_sec": 4.0,
            "shot_size": "MLS",
            "camera_movement": "gentle pull-back lock",
            "characters": ["char_barista_maya"],
            "scene_id": "scn_studio_counter",
            "prop_ids": ["prop_matte_kettle", "prop_glass_dripper"],
            "visual_prompt": "Hero tabletop composition with negative space on upper right for live vector CTA overlay; 92C readout glowing",
            "dialogue_vo": "Brew cafe clarity at home.",
            "sfx_bgm": "resolved warm cadence",
        },
    ],
}


def parse_grid(grid_str: str) -> tuple[int, int]:
    parts = grid_str.lower().strip().split("x")
    if len(parts) != 2:
        raise ValueError(f"Invalid grid '{grid_str}', expected RxC (e.g., 3x3 or 5x5)")
    rows, cols = int(parts[0]), int(parts[1])
    if rows not in (2, 3, 4, 5) or cols not in (2, 3, 4, 5):
        raise ValueError("Grid rows and cols must each be between 2 and 5")
    return rows, cols


def compile_storyboard(
    data: dict[str, Any],
    rows: int = 3,
    cols: int = 3,
    modified_scenes: list[int] | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    ripple_alerts: list[dict[str, Any]] = []

    project_title = str(data.get("project_title") or "Untitled Storyboard")
    target_duration = float(data.get("target_duration_sec") or 0.0)
    assets = data.get("assets") or {}
    reg_chars = set(assets.get("characters") or [])
    reg_scenes = set(assets.get("scenes") or [])
    reg_props = set(assets.get("props") or [])
    raw_shots = data.get("shots") or []

    if not raw_shots:
        errors.append("No shots supplied in screenplay input.")

    per_grid = rows * cols
    compiled_shots: list[dict[str, Any]] = []
    present_scenes: set[int] = set()
    cumulative_sec = 0.0
    expected_no = 1

    for idx, raw in enumerate(raw_shots, start=1):
        shot_no = int(raw.get("shot_no", idx))
        if shot_no != expected_no:
            warnings.append(
                f"Shot index {idx} has non-sequential shot_no={shot_no} (expected {expected_no}); normalized in compiled output."
            )
        scene_no = int(raw.get("scene_no", 1))
        present_scenes.add(scene_no)
        dur = float(raw.get("duration_sec", 0.0))
        if dur <= 0:
            errors.append(f"Shot #{idx} must have duration_sec > 0 (got {dur}).")

        chars = list(raw.get("characters") or [])
        scene_id = str(raw.get("scene_id") or "")
        props = list(raw.get("prop_ids") or [])

        for c in chars:
            if reg_chars and c not in reg_chars:
                errors.append(f"Shot #{idx} references unbound character '{c}'.")
        if scene_id and reg_scenes and scene_id not in reg_scenes:
            errors.append(f"Shot #{idx} references unbound scene_id '{scene_id}'.")
        for p in props:
            if reg_props and p not in reg_props:
                errors.append(f"Shot #{idx} references unbound prop_id '{p}'.")

        grid_page = ((expected_no - 1) // per_grid) + 1
        slot_index = ((expected_no - 1) % per_grid) + 1
        slot_row = ((slot_index - 1) // cols) + 1
        slot_col = ((slot_index - 1) % cols) + 1

        start_sec = round(cumulative_sec, 2)
        cumulative_sec = round(cumulative_sec + max(dur, 0.0), 2)

        shot_id = str(raw.get("shot_id") or f"S{scene_no:02d}_SH{expected_no:03d}")
        compiled_shots.append(
            {
                "shot_id": shot_id,
                "shot_no": expected_no,
                "scene_no": scene_no,
                "phase": str(raw.get("phase") or "demo"),
                "start_sec": start_sec,
                "end_sec": cumulative_sec,
                "duration_sec": round(dur, 2),
                "shot_size": str(raw.get("shot_size") or "MS"),
                "camera_movement": str(raw.get("camera_movement") or "static"),
                "characters": chars,
                "scene_id": scene_id,
                "prop_ids": props,
                "visual_prompt": str(raw.get("visual_prompt") or "").strip(),
                "dialogue_vo": str(raw.get("dialogue_vo") or "").strip(),
                "sfx_bgm": str(raw.get("sfx_bgm") or "").strip(),
                "grid_page": grid_page,
                "grid_slot": f"r{slot_row}c{slot_col}",
                "status": str(raw.get("status") or "ready"),
            }
        )
        expected_no += 1

    # Duration tolerance check
    if target_duration > 0 and compiled_shots:
        delta_pct = abs(cumulative_sec - target_duration) / target_duration
        if delta_pct > 0.15:
            warnings.append(
                f"Total duration {cumulative_sec:.1f}s deviates from target {target_duration:.1f}s by {delta_pct * 100:.1f}% (>15%)."
            )

    # Cross-scene foreshadowing & hook ripple checks
    mod_set = set(modified_scenes or [])
    for fs in data.get("foreshadowing") or []:
        fs_id = str(fs.get("id") or "fs_unknown")
        setup_s = int(fs.get("setup_scene", -1))
        payoff_s = int(fs.get("payoff_scene", -1))
        summary = str(fs.get("summary") or "")
        if setup_s not in present_scenes:
            errors.append(f"Foreshadowing '{fs_id}' setup_scene={setup_s} is missing from compiled scenes.")
        if payoff_s not in present_scenes:
            errors.append(f"Foreshadowing '{fs_id}' payoff_scene={payoff_s} is missing (dangling setup!).")
        if setup_s > payoff_s:
            errors.append(f"Foreshadowing '{fs_id}' setup_scene={setup_s} occurs after payoff_scene={payoff_s}.")
        if mod_set and (setup_s in mod_set or payoff_s in mod_set):
            ripple_alerts.append(
                {
                    "type": "foreshadowing_ripple",
                    "id": fs_id,
                    "modified_scenes": sorted(mod_set & {setup_s, payoff_s}),
                    "affected_scenes": sorted({setup_s, payoff_s}),
                    "summary": summary,
                    "required_decision": "sync_update | keep_detached",
                }
            )

    for hk in data.get("hooks") or []:
        hk_id = str(hk.get("id") or "hk_unknown")
        hk_scene = int(hk.get("scene_no", 1))
        if hk_scene not in present_scenes:
            errors.append(f"Hook '{hk_id}' targets missing scene_no={hk_scene}.")
        if hk_scene in mod_set:
            ripple_alerts.append(
                {
                    "type": "hook_ripple",
                    "id": hk_id,
                    "modified_scenes": [hk_scene],
                    "affected_scenes": [hk_scene],
                    "summary": str(hk.get("summary") or ""),
                    "required_decision": "verify_0_3s_retention_hook",
                }
            )

    # Build grid batch prompt matrices
    total_pages = math.ceil(len(compiled_shots) / per_grid) if compiled_shots else 0
    grid_batches: list[dict[str, Any]] = []
    for page in range(1, total_pages + 1):
        page_shots = [s for s in compiled_shots if s["grid_page"] == page]
        slot_lines = [
            f"[{s['grid_slot']} · {s['shot_id']} ({s['shot_size']}, {s['camera_movement']})]: {s['visual_prompt']}"
            for s in page_shots
        ]
        grid_batches.append(
            {
                "grid_page": page,
                "grid_spec": f"{rows}x{cols}",
                "capacity": per_grid,
                "occupied_slots": len(page_shots),
                "expected_discard_budget_pct": 20 if per_grid >= 25 else 15,
                "slash_command": "/25宫格连贯分镜" if per_grid >= 25 else "/多机位九宫格",
                "referenced_characters": sorted({c for s in page_shots for c in s["characters"]}),
                "referenced_scenes": sorted({s["scene_id"] for s in page_shots if s["scene_id"]}),
                "referenced_props": sorted({p for s in page_shots for p in s["prop_ids"]}),
                "compiled_grid_prompt": (
                    f"Unified {rows}x{cols} continuous storyboard contact sheet with consistent lighting, "
                    f"costume, and camera color science. Strict clean thin gutters.\n"
                    + "\n".join(slot_lines)
                ),
            }
        )

    fingerprint = hashlib.sha256(
        json.dumps(compiled_shots, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:16]

    script_v2 = {
        "schema": "libtv.script_v2.v1",
        "project_title": project_title,
        "fingerprint": fingerprint,
        "grid_spec": f"{rows}x{cols}",
        "target_duration_sec": target_duration,
        "compiled_duration_sec": round(cumulative_sec, 2),
        "shot_count": len(compiled_shots),
        "scene_count": len(present_scenes),
        "assets": {
            "characters": sorted(reg_chars),
            "scenes": sorted(reg_scenes),
            "props": sorted(reg_props),
        },
        "hooks": data.get("hooks") or [],
        "foreshadowing": data.get("foreshadowing") or [],
        "shots": compiled_shots,
    }

    audit = {
        "valid": len(errors) == 0,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "ripple_alert_count": len(ripple_alerts),
        "errors": errors,
        "warnings": warnings,
        "ripple_alerts": ripple_alerts,
    }

    return {
        "audit": audit,
        "script_v2": script_v2,
        "grid_batches": grid_batches,
    }


def render_markdown(compiled: dict[str, Any]) -> str:
    sv2 = compiled["script_v2"]
    audit = compiled["audit"]
    lines = [
        f"# Director Storyboard — {sv2['project_title']}",
        "",
        f"- **Schema**: `{sv2['schema']}` | **Fingerprint**: `{sv2['fingerprint']}`",
        f"- **Duration**: `{sv2['compiled_duration_sec']}s` (target `{sv2['target_duration_sec']}s`) | **Shots**: `{sv2['shot_count']}` across `{sv2['scene_count']}` scenes",
        f"- **Grid Matrix**: `{sv2['grid_spec']}` (`{len(compiled['grid_batches'])}` page(s))",
        f"- **Audit Gate**: `valid={audit['valid']}` (errors={audit['error_count']}, warnings={audit['warning_count']}, ripples={audit['ripple_alert_count']})",
        "",
        "## Shot Table (`script_v2`)",
        "",
        "| # | Shot ID | Scene | Time | Phase | Size / Move | Assets | Grid | Visual Prompt | Dialogue / Audio |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for s in sv2["shots"]:
        assets_str = ", ".join(filter(None, [s["scene_id"], *s["characters"], *s["prop_ids"]])) or "—"
        audio_str = f"VO: {s['dialogue_vo']} / SFX: {s['sfx_bgm']}".strip(" /")
        lines.append(
            f"| {s['shot_no']} | `{s['shot_id']}` | S{s['scene_no']:02d} | "
            f"{s['start_sec']}–{s['end_sec']}s | `{s['phase']}` | "
            f"{s['shot_size']} · {s['camera_movement']} | `{assets_str}` | "
            f"P{s['grid_page']}:{s['grid_slot']} | {s['visual_prompt']} | {audio_str} |"
        )
    if audit["ripple_alerts"]:
        lines.extend(["", "## Cross-Scene Ripple Impact Alerts", ""])
        for alert in audit["ripple_alerts"]:
            lines.append(
                f"- **[{alert['type']}] `{alert['id']}`** (modified `{alert['modified_scenes']}` → impacts `{alert['affected_scenes']}`): "
                f"{alert['summary']} *(action: `{alert['required_decision']}`)*"
            )
    if audit["errors"] or audit["warnings"]:
        lines.extend(["", "## Validation Findings", ""])
        for err in audit["errors"]:
            lines.append(f"- **ERROR**: {err}")
        for warn in audit["warnings"]:
            lines.append(f"- **WARN**: {warn}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate & compile LibTV screenplay JSON into script_v2, 9/25-grid batches, and Markdown shot tables."
    )
    parser.add_argument("--input", help="Path to input screenplay JSON file")
    parser.add_argument("--demo-sample", action="store_true", help="Compile the built-in 18s e-commerce demo screenplay")
    parser.add_argument("--grid", default="3x3", help="Storyboard contact-sheet grid size (e.g. 3x3 or 5x5)")
    parser.add_argument(
        "--modified-scenes",
        default="",
        help="Comma-separated scene numbers being edited, to trigger cross-scene foreshadowing/hook ripple alerts",
    )
    parser.add_argument("--output-dir", help="Optional output directory to write script_v2.json, grid_batches.json, and director_storyboard.md")
    parser.add_argument("--check-only", action="store_true", help="Print audit summary JSON without writing files")
    args = parser.parse_args()

    if not args.input and not args.demo_sample:
        parser.error("Provide either --input <screenplay.json> or --demo-sample")

    rows, cols = parse_grid(args.grid)
    if args.demo_sample:
        data = DEMO_SCREENPLAY
    else:
        data = json.loads(pathlib.Path(args.input).read_text(encoding="utf-8"))

    mod_scenes = [int(x.strip()) for x in args.modified_scenes.split(",") if x.strip()]
    compiled = compile_storyboard(data, rows=rows, cols=cols, modified_scenes=mod_scenes)

    if args.output_dir and not args.check_only:
        out_dir = pathlib.Path(args.output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "script_v2.json").write_text(
            json.dumps(compiled["script_v2"], indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (out_dir / "grid_batches.json").write_text(
            json.dumps(compiled["grid_batches"], indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (out_dir / "director_storyboard.md").write_text(
            render_markdown(compiled),
            encoding="utf-8",
        )

    summary = {
        "project_title": compiled["script_v2"]["project_title"],
        "fingerprint": compiled["script_v2"]["fingerprint"],
        "shot_count": compiled["script_v2"]["shot_count"],
        "compiled_duration_sec": compiled["script_v2"]["compiled_duration_sec"],
        "grid_pages": len(compiled["grid_batches"]),
        "audit": compiled["audit"],
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0 if compiled["audit"]["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())

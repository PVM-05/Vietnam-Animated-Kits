#!/usr/bin/env python3
"""PVM Studio Engine V18 — Visual-first production CLI.

Usage:
  python code/pvm_engine/pvm.py init <slug> --title "Title"
  python code/pvm_engine/pvm.py status <slug>
  python code/pvm_engine/pvm.py sfx <name> "<query>" [--dur 1.8]
  python code/pvm_engine/pvm.py captions <slug>
  python code/pvm_engine/pvm.py check <slug>
  python code/pvm_engine/pvm.py ui <slug> [--port 8765]
  python code/pvm_engine/pvm.py mix <slug>
  python code/pvm_engine/pvm.py flow <slug> --source <episode.json> --stage proof
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent
CODE_DIR = ENGINE_DIR.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from pvm_engine.schema import (
    TOOLS_DIR,
    ProjectLayout,
    init_project_manifests,
    load_json,
    save_json,
    validate_cameras_schema,
)
from pvm_engine.audio_engine import (
    generate_ricks_hardswap_ass,
    list_bgm_tracks,
    mix_audio_master,
    mux_final_mp4,
)
from pvm_engine.gates_check import check_g9_project_ricks_profile


def cmd_init(args):
    lay = init_project_manifests(args.slug, args.title or args.slug, fps=args.fps, width=args.width, height=args.height)
    print(f"[PVM V12 INIT OK] Created 7-step project -> {lay.root}")


def cmd_status(args):
    lay = ProjectLayout(args.slug)
    proj = load_json(lay.project_json, {})
    st = proj.get("steps_status", {})
    previews = list(lay.preview_dir.glob("*.glb")) if lay.preview_dir.is_dir() else []
    checks = list(lay.check_dir.glob("*.png")) + list(lay.check_dir.glob("*.jpg")) if lay.check_dir.is_dir() else []
    auto = {
        "1 STORY":    lay.story_json.is_file() and lay.voice_wav.is_file(),
        "2 SHOTS":    lay.shots_json.is_file() and lay.timeline_json.is_file(),
        "3 3D WORLD": lay.episode_py.is_file() or bool(previews),
        "4 CAST":     lay.episode_py.is_file() or bool(checks),
        "5 LIGHT":    bool(checks),
        "6 RENDER":   lay.draft_mp4.is_file() or lay.final_mp4.is_file(),
        "7 CHECK":    lay.gates_report.is_file(),
    }
    print(f"=== PVM V12 7-STEP STATUS: {args.slug} ===")
    for k, done in auto.items():
        mark = "[OK]" if done else "[  ]"
        print(f"  {mark} {k}")
    print(f"  Previews (.glb): {len(previews)} | Check-frames: {len(checks)} | Local BGM tracks: {len(list_bgm_tracks())}")


def cmd_sfx(args):
    cmd = [sys.executable, str(TOOLS_DIR / "fetch_cc0_sfx.py"), "--get", args.name, args.query, "--dur", str(args.dur)]
    subprocess.run(cmd, check=True)


def cmd_captions(args):
    lay = ProjectLayout(args.slug)
    if not lay.timeline_json.is_file():
        print(f"[ERR] Missing {lay.timeline_json}")
        sys.exit(1)
    out = generate_ricks_hardswap_ass(lay.timeline_json, lay.captions_ass)
    print(f"[PVM V12 CAPTIONS OK] Hard-Swap 70.5% ASS -> {out}")


def cmd_check(args):
    lay = ProjectLayout(args.slug)
    errs = []
    cam_d = load_json(lay.cameras_json)
    if cam_d:
        errs.extend(validate_cameras_schema(cam_d))
    else:
        errs.append("Missing cameras.json")
    errs.extend(check_g9_project_ricks_profile(lay.shots_json, lay.timeline_json))
    rep = {"slug": args.slug, "ok": len(errs) == 0, "issues": errs,
           "scope": "manifest_only", "scene_qa": "NOT_RUN"}
    save_json(lay.gates_report, rep)
    if errs:
        print(f"[CHECK FAIL] {len(errs)} issue(s):")
        for e in errs:
            print("  -", e)
        sys.exit(1)
    print(f"[CHECK PASS] Manifest checks only, Blender scene QA not run -> {lay.gates_report}")


def cmd_ui(args):
    from pvm_engine.studio_ui.server import run_server
    run_server(port=args.port, default_slug=args.slug)


def cmd_mix(args):
    lay = ProjectLayout(args.slug)
    if not lay.voice_wav.is_file():
        print(f"[ERR] Missing {lay.voice_wav}")
        sys.exit(1)
    audio_cfg = load_json(lay.audio_json, {})
    mixed = mix_audio_master(lay.voice_wav, audio_cfg, lay.out_dir / "master_mix.wav", fps=load_json(lay.project_json, {}).get("fps",30))
    print(f"[PVM V12 AUDIO MIX OK] -> {mixed}")
    if lay.draft_mp4.is_file():
        cap = generate_ricks_hardswap_ass(lay.timeline_json, lay.captions_ass) if lay.timeline_json.is_file() else None
        out = mux_final_mp4(lay.draft_mp4, mixed, lay.final_mp4, captions_ass=cap, grade=audio_cfg.get("grade"))
        print(f"[PVM V12 FINAL MP4 OK] -> {out}")


def main():
    ap = argparse.ArgumentParser(description="PVM Studio Engine V18 — flow and legacy tools")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init")
    p_init.add_argument("slug"); p_init.add_argument("--title", default="")
    p_init.add_argument("--fps", type=int, default=30)
    p_init.add_argument("--width", type=int, default=1080); p_init.add_argument("--height", type=int, default=1920)
    p_init.set_defaults(fn=cmd_init)

    p_st = sub.add_parser("status"); p_st.add_argument("slug"); p_st.set_defaults(fn=cmd_status)

    p_sfx = sub.add_parser("sfx")
    p_sfx.add_argument("name"); p_sfx.add_argument("query"); p_sfx.add_argument("--dur", type=float, default=1.8)
    p_sfx.set_defaults(fn=cmd_sfx)

    p_cap = sub.add_parser("captions"); p_cap.add_argument("slug"); p_cap.set_defaults(fn=cmd_captions)
    p_chk = sub.add_parser("check"); p_chk.add_argument("slug"); p_chk.set_defaults(fn=cmd_check)

    p_ui = sub.add_parser("ui")
    p_ui.add_argument("slug", nargs="?", default=""); p_ui.add_argument("--port", type=int, default=8765)
    p_ui.set_defaults(fn=cmd_ui)

    p_mix = sub.add_parser("mix"); p_mix.add_argument("slug"); p_mix.set_defaults(fn=cmd_mix)

    from pvm_engine import workflow
    workflow.register(sub)
    args = ap.parse_args()
    try:
        args.fn(args)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    main()

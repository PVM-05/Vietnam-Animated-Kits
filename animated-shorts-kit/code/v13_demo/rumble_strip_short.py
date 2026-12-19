"""PVM Studio Engine V13 — Full End-to-End Mini-Short: 'Con Đường Biết Hát' (`v13_rumble_strip_demo`, 13.73s / 412f @ 30fps).

Demonstrates EVERY V13 Ricks-Clips capability in real continuous 30fps motion:
  - Beat 1 (`b1`, f0..f131 + 7f dissolve tail): High Highway Horizon (`high_highway`) -> silky single Catmull-Rom
    swoop down onto Construction Worker walking up (`pose_walk`), kneeling (`pose_kneel_work`), clamping BOTH
    bent rubber-hose hands onto our From-Scratch 3D Concrete Saw (`PropGripSocket`), spinning 18-tooth blade,
    morphing `soft_smile -> sly_grin -> determined` with Head Squash & Stretch Bounce; Plaid Bystander pops `one_brow_up`!
  - Beat 2 (`b2`, f131..f313 + 7f dissolve tail): Ultra-low `road_level` creative angle right beside the asphalt
    as Worker pushes the vibrating 3D Saw forward (`y=-0.30..+1.85m`), carving 8 REAL 3D RECESSED RUMBLE GROOVES
    slot-by-slot INTO the cracked asphalt while live directional sparks + flickering PointLight + billowing dust plume
    track the moving blade! Worker strains (`pain_squeezed` > < + sweat + panic); camera eases out revealing Plaid
    Bystander doing the full 11f continuous eye morph `one_brow_up -> surprised -> worried` (wavy mouth + sweat)!
  - Beat 3 (`b3`, f313..f412): Articulated From-Scratch 3D Blue Sedan rolls smoothly over the carved grooves
    (4 independently spinning wheels, ZERO tire slide!), popping 12 colorful 3D Musical Notes (`♪`) up from the humming
    grooves! Plaid Bystander transforms `worried -> thrilled_grin -> happy` (`^ ^` + rosy cheeks + D-mouth + joyful cheer)
    while Worker stands proudly and delivers `smug -> wink`!

Usage:
  blender --background --factory-startup --python-exit-code 1 --python rumble_strip_short.py -- --check
  python rumble_strip_short.py --compose-check
  blender --background --factory-startup --python-exit-code 1 --python rumble_strip_short.py -- --render b1 [--res 1080]
  python rumble_strip_short.py --master
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
import time
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
MOVIE_DIR = CODE_DIR / "v6_full_movie"
for _p in (str(CODE_DIR), str(MOVIE_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from pvm_engine import audio_engine, gates_check, schema

LAY = schema.ProjectLayout("v13_rumble_strip_demo")
TMP_ROOT = Path(r"E:\remotion-tmp\v13_rumble_strip_demo")
FRAMES_ROOT = TMP_ROOT / "frames"
CLIPS_ROOT = TMP_ROOT / "clips"
BRAIN_DIR = Path(r"C:\Users\ADMIN\.gemini\antigravity\brain\8c3050a8-bfa8-42d2-b8e9-a64df75d29e1")
CHECK_SHEET_OUT = BRAIN_DIR / "v13_demo_phase1_check_sheet.jpg"

# Groove strip geometry shared identically across b1, b2, b3 for seamless cross-dissolves!
GROOVE_X = -1.85
GROOVE_Y0 = -0.35
GROOVE_SP = 0.30
GROOVE_N = 8
GROOVE_W = 0.68
GROOVE_CUTOUT = (
    GROOVE_X - GROOVE_W * 0.5 - 0.22,
    GROOVE_X + GROOVE_W * 0.5 + 0.22,
    GROOVE_Y0 - GROOVE_SP * 0.65,
    GROOVE_Y0 + (GROOVE_N - 1) * GROOVE_SP + GROOVE_SP * 0.65,
)


def _load_shot_cfg(shot_id: str) -> dict:
    sdata = schema.load_json(LAY.shots_json, {})
    for s in sdata.get("shots", []):
        if s["id"] == shot_id:
            return s
    raise KeyError(f"Shot '{shot_id}' not found in {LAY.shots_json}")


def _ensure_clothing_textures() -> tuple[Path, Path]:
    from pvm_engine import scratch_world
    tdir = LAY.root / "textures"
    tdir.mkdir(parents=True, exist_ok=True)
    plaid = tdir / "v13_plaid_vest.png"
    hivis = tdir / "v13_hivis_worker.png"
    # Always refresh 1024x512 true 360° cylindrical clothing textures!
    scratch_world.generate_wrapped_clothing_png("plaid_vest_tie", plaid)
    scratch_world.generate_wrapped_clothing_png("hivis_worker", hivis)
    return plaid, hivis


def _configure_render_scene(w: int, h: int, samples: int, fast_oidn: bool = True):
    from pvm_engine import light_cel
    sc = light_cel.setup_v12_cycles_rtx(None, w=w, h=h, samples=samples, motion_blur=False)
    sc.render.use_persistent_data = False  # RTX 4050 6GB deadlock guard!
    sc.cycles.use_animated_seed = False
    sc.cycles.seed = 0
    sc.cycles.adaptive_threshold = 0.025 if fast_oidn else 0.015
    sc.cycles.max_bounces = 3
    sc.cycles.diffuse_bounces = 1
    sc.cycles.glossy_bounces = 1
    sc.cycles.volume_bounces = 0
    if hasattr(sc.cycles, "denoising_prefilter"):
        sc.cycles.denoising_prefilter = 'FAST' if fast_oidn else 'ACCURATE'
    sc.render.image_settings.compression = 15
    return sc


# =============================================================================
# BEAT 1 (`b1`, f0..f137): HIGH HIGHWAY HORIZON -> WORKER WALKS & GRABS 3D SAW
# =============================================================================

def build_beat_b1(w=540, h=960, samples=16, fast_oidn=True):
    import bpy
    from mathutils import Vector
    import v9_anim_rig as v9
    from pvm_engine import camera_spline, cast_rig, light_cel, scratch_world

    cfg = _load_shot_cfg("b1")
    f0, f1 = int(cfg["f_start"]), int(cfg["f_end"]) + int(cfg.get("transition_frames", 0))
    sc = _configure_render_scene(w, h, samples, fast_oidn=fast_oidn)
    sc.frame_start = f0; sc.frame_end = f1

    plaid_png, hivis_png = _ensure_clothing_textures()
    lstate = light_cel.setup_v12_lighting("day_crisp", with_cloud_gobo=True, f_start=f0, f_end=f1)
    haze = (0.80, 0.88, 0.98)

    # Full intact uncut highway in Beat 1 (grooves aren't carved yet!)
    hw = scratch_world.build_highway_world_3d("B1_Highway", road_len=210.0, road_w=5.8, haze_col=haze, is_night=False)

    # 3D Orange Concrete Saw resting at y=-0.35 ready to be grabbed & started!
    saw = scratch_world.build_concrete_saw_3d(
        "B1_Saw", loc=(GROOVE_X, -0.35, 0.14), rot_deg=(0, 0, -90),
        f_start=f0, f_end=f1, light_state=lstate, spin_deg_per_frame=0.0,
    )
    # Spin blade smoothly up starting at f95 ("đột ngột cầm máy cưa")!
    spin_acc = 0.0
    for f in range(f0, f1 + 1):
        rpm_fac = v9.smootherstep(v9.clamp01((f - 95) / 22.0))
        spin_acc += 44.0 * rpm_fac
        saw["blade_pivot"].rotation_euler = (0.0, math.radians(spin_acc), 0.0)
        saw["blade_pivot"].keyframe_insert("rotation_euler", frame=f)

    # Worker starts standing on right-hand side of saw -> walks up -> kneels & grabs BOTH saw handles!
    c_worker = cast_rig.build_v12_char(
        "B1_Worker", loc=(-0.55, 0.40, 0.0), uni_png_path=hivis_png,
        scale=0.96, rot_z_deg=48.0, helmet_style="hard_hat", light_state=lstate,
    )
    # Plaid Bystander standing curiously on right shoulder watching!
    c_plaid = cast_rig.build_v12_char(
        "B1_Plaid", loc=(1.75, 1.35, 0.0), uni_png_path=plaid_png,
        scale=0.96, rot_z_deg=-42.0, helmet_style="cap_striped", with_mustache=True, light_state=lstate,
    )

    cast_rig.schedule_face_transitions(
        c_worker, [(f0, "soft_smile"), (52, "sly_grin"), (96, "determined")],
        f_start=f0, f_end=f1, auto_blink_interval=75,
    )
    cast_rig.schedule_face_transitions(
        c_plaid, [(f0, "soft_smile"), (88, "one_brow_up")],
        f_start=f0, f_end=f1, auto_blink_interval=85,
    )

    p_walk_start = Vector((-0.55, 0.50, 0.0))
    p_kneel_pos  = Vector((-1.42, 0.06, 0.0))
    # Face direction of travel while walking (`atan2(-dx, -dy)` since local -Y is forward!),
    # then turn smoothly to face STRAIGHT at the saw (`rot_z = +58°`) when kneeling & gripping!
    walk_yaw = math.atan2(-(p_kneel_pos.x - p_walk_start.x), -(p_kneel_pos.y - p_walk_start.y))
    kneel_yaw = math.radians(56.0)

    for f in range(f0, f1 + 1):
        # Saw gentle engine startup rumble after f102
        vibe = 0.009 * math.sin(f * 1.5) * v9.clamp01((f - 102) / 14.0)
        saw["root"].location = Vector((GROOVE_X, -0.35, 0.14 + vibe))
        saw["root"].keyframe_insert("location", frame=f)
        bpy.context.view_layer.update()
        grips = cast_rig.grab_prop(saw["root"], hand="both")

        if f <= 66:
            # True 3D forward walk stepping cleanly along local -Y (ZERO X-crossing legs!)
            u = v9.smootherstep((f - f0) / 66.0)
            w_loc = p_walk_start.lerp(p_kneel_pos, u)
            pw = cast_rig.pose_walk(f * 0.34, stride=0.20 * (1.0 - 0.5 * max(0.0, (u - 0.72) / 0.28)), lift=0.11)
            pw["root_loc"] = w_loc
            pw["root_rot_z"] = walk_yaw + (kneel_yaw - walk_yaw) * v9.smootherstep(max(0.0, (u - 0.70) / 0.30))
            cast_rig.set_v12_pose(c_worker, f, **pw, expected_ground_z=0.0)
        else:
            # Anatomical 1-knee kneel facing squarely INTO the 3D saw clamping BOTH handles!
            uk = v9.smootherstep(v9.clamp01((f - 66) / 28.0))
            pk_full = cast_rig.pose_kneel_work(lean_fwd=0.38 * uk, work_bob=vibe * 1.2)
            pk_full["hip_offset"] = (0.0, 0.0, -0.24 * uk + vibe * 1.2)
            pk_full["foot_l_local"] = (-0.15 - 0.01 * uk, -0.24 * uk, 0.015)
            pk_full["foot_r_local"] = ( 0.15 + 0.01 * uk,  0.34 * uk, 0.015 + 0.010 * uk)
            pk_full["root_loc"] = p_kneel_pos
            pk_full["root_rot_z"] = kneel_yaw
            if uk >= 0.45:
                pk_full.update(grips)
            cast_rig.set_v12_pose(c_worker, f, **pk_full, expected_ground_z=0.0)

        # Plaid Bystander subtle idle breathing + curious lean toward worker
        lean = 0.14 * v9.smootherstep(v9.clamp01((f - 78) / 24.0))
        cast_rig.set_v12_pose(
            c_plaid, f,
            hip_offset=(0.0, 0.0, 0.014 * math.sin(f * 0.16)),
            hip_rot=(lean, 0.0, 0.0),
            head_rot=(-lean * 0.4, 0.05 * math.sin(f * 0.14), 0.10 * v9.clamp01((f - 82) / 18.0)),
            hand_l_local=(-0.24, -0.08, 0.90),
            hand_r_local=( 0.24, -0.08, 0.90),
            expected_ground_z=0.0,
        )

    # ONE silky Catmull-Rom flying move: High Highway Horizon (f0) -> gliding down onto kneeling Worker gripping 3D Saw (f126)!
    fcam = camera_spline.FlyingCameraSpline("B1_Cam", f_start=f0, f_end=f1, fps=30)
    fcam.add_creative_angle(0.0, "high_highway", (0.0, -2.0, 0.0), look_target=(0.0, 32.0, 0.6), fov_deg=44.0)
    fcam.add_key_frame(48,  (0.30, -6.40, 3.85), (-0.45, 4.50, 0.95), lens_mm=38.0)
    fcam.add_key_frame(92,  (0.10, -3.55, 1.85), (-1.25, 0.15, 0.86), lens_mm=36.0)
    fcam.add_key_frame(f1,  (-0.08, -2.55, 1.38), (-1.58, -0.25, 0.72), lens_mm=36.0)
    cam = fcam.bake(sc, motion_blur=False)
    fcam.save_to_cameras_json(LAY.cameras_json, "b1")

    mg = [hw["road"], hw["grass"]] + list(hw["rails"])
    bg = [hw["poles"], hw["root"], hw["grass"]]
    rep = gates_check.run_all_scene_gates(
        sc, cam, fcam, [c_worker, c_plaid],
        [saw["root"], c_worker["root"], c_plaid["root"]], mg, bg,
        terrain_obj=hw["grass"], is_outdoor=True,
        check_frames=[18, 96, 128], label="V13_Demo_B1",
    )
    return sc, cam, fcam, rep, [0, 62, 126]


# =============================================================================
# BEAT 2 (`b2`, f131..f319): ROAD-LEVEL SAW CUTTING REAL GROOVES + SPARKS/DUST + BYSTANDER MORPH
# =============================================================================

def build_beat_b2(w=540, h=960, samples=16, fast_oidn=True):
    import bpy
    from mathutils import Vector
    import v9_anim_rig as v9
    from pvm_engine import camera_spline, cast_rig, light_cel, scratch_world, world_kit

    cfg = _load_shot_cfg("b2")
    f0, f1 = int(cfg["f_start"]), int(cfg["f_end"]) + int(cfg.get("transition_frames", 0))
    sc = _configure_render_scene(w, h, samples, fast_oidn=fast_oidn)
    sc.frame_start = f0; sc.frame_end = f1

    plaid_png, hivis_png = _ensure_clothing_textures()
    lstate = light_cel.setup_v12_lighting("day_crisp", with_cloud_gobo=True, f_start=f0, f_end=f1)
    haze = (0.80, 0.88, 0.98)

    # Highway with clean cutout opening for REAL 3D recessed carved rumble grooves!
    hw = scratch_world.build_highway_world_3d(
        "B2_Highway", road_len=210.0, road_w=5.8, haze_col=haze, is_night=False,
        groove_cutout_xy=GROOVE_CUTOUT,
    )
    # 8 Real 3D recessed grooves carved progressively across f135..f285 as the saw advances!
    f_cut_start, f_cut_end = f0 + 4, f0 + 154
    grooves = scratch_world.build_carved_road_grooves(
        "B2_Grooves", groove_x=GROOVE_X, y_start=GROOVE_Y0, spacing=GROOVE_SP, n_grooves=GROOVE_N,
        groove_w=GROOVE_W, groove_len=0.14, depth=0.068,
        f_start=f_cut_start, f_end=f_cut_end, haze_col=haze,
    )

    def _saw_y(f: int) -> float:
        # Blade sits at local +0.26 along rot_z=-90 -> world y = saw_y - 0.26;
        # Advance saw smoothly from y_blade = GROOVE_Y0 (-0.35) -> GROOVE_Y0 + 7*0.30 (+1.75)!
        u = v9.clamp01((f - f_cut_start) / float(max(1, f_cut_end - f_cut_start)))
        return (GROOVE_Y0 + 0.26) + (GROOVE_N - 1) * GROOVE_SP * u

    def _blade_tip_world(f: int) -> Vector:
        return Vector((GROOVE_X, _saw_y(f) - 0.26, 0.04))

    saw = scratch_world.build_concrete_saw_3d(
        "B2_Saw", loc=(GROOVE_X, _saw_y(f0), 0.14), rot_deg=(0, 0, -90),
        f_start=f0, f_end=f1, light_state=lstate, spin_deg_per_frame=48.0,
    )
    # MOVING Sparks + Flickering PointLight + Rising Translucent Dust Plume tracking the cutting blade!
    sparks = world_kit.make_spark_dust_burst(
        "B2_SawSparks", origin=_blade_tip_world, f_start=f0, f_end=f1,
        kind="sparks_and_dust", count=20, direction=(0.14, -1.0, 0.56), with_dust=True, dust_count=8,
    )

    c_worker = cast_rig.build_v12_char(
        "B2_Worker", loc=(-1.42, _saw_y(f0) + 0.20, 0.0), uni_png_path=hivis_png,
        scale=0.96, rot_z_deg=42.0, helmet_style="hard_hat", light_state=lstate,
    )
    # Plaid Bystander standing beside the cut zone facing cleanly toward camera + cut!
    c_plaid = cast_rig.build_v12_char(
        "B2_Plaid", loc=(0.55, 1.85, 0.0), uni_png_path=plaid_png,
        scale=0.96, rot_z_deg=-26.0, helmet_style="cap_striped", with_mustache=True, light_state=lstate,
    )

    # Rich V13 smooth multi-frame transitions + continuous eye morph (`soft_smile -> surprised`!)
    cast_rig.schedule_face_transitions(
        c_worker, [(f0, "determined"), (f0 + 28, "pain_squeezed")],
        f_start=f0, f_end=f1, auto_blink_interval=0,
    )
    cast_rig.schedule_face_transitions(
        c_plaid, [(f0, "soft_smile"), (f0 + 96, "surprised"), (f0 + 138, "worried")],
        f_start=f0, f_end=f1, auto_blink_interval=0,
    )

    for f in range(f0, f1 + 1):
        sy = _saw_y(f)
        vibe = 0.010 * math.sin(f * 1.65)
        saw["root"].location = Vector((GROOVE_X, sy, 0.14 + vibe))
        saw["root"].keyframe_insert("location", frame=f)
        bpy.context.view_layer.update()
        grips = cast_rig.grab_prop(saw["root"], hand="both")

        # Worker kneels facing squarely INTO the moving 3D saw (natural bent elbows + anatomical 90° back knee!)
        pw = cast_rig.pose_kneel_work(lean_fwd=0.38, work_bob=0.012 * math.sin(f * 1.65))
        pw["root_loc"] = Vector((-1.42, sy + 0.32, 0.0))
        pw["root_rot_z"] = math.radians(56.0)
        step_cyc = math.sin((f - f0) * 0.20)
        pw["foot_l_local"] = (-0.16, -0.24 + 0.05 * step_cyc, 0.015 + max(0.0, 0.03 * step_cyc))
        pw["foot_r_local"] = ( 0.16,  0.34 - 0.05 * step_cyc, 0.025 + max(0.0, -0.03 * step_cyc))
        pw.update(grips)
        cast_rig.set_v12_pose(c_worker, f, **pw, expected_ground_z=0.0)

        # Plaid Bystander reacts visibly as he morphs `soft_smile -> surprised -> worried`!
        u_shk = v9.smootherstep(v9.clamp01((f - (f0 + 96)) / 14.0))
        u_wor = v9.smootherstep(v9.clamp01((f - (f0 + 138)) / 16.0))
        cast_rig.set_v12_pose(
            c_plaid, f,
            hip_offset=(0.0, 0.06 * u_shk, -0.04 * u_wor + 0.015 * math.sin(f * 0.18)),
            hip_rot=(-0.10 * u_shk + 0.12 * u_wor, 0.0, 0.0),
            head_rot=(0.06 * u_shk - 0.08 * u_wor, 0.06 * math.sin(f * 0.22) * u_wor, 0.0),
            hand_l_local=(-0.26 - 0.08 * u_shk, -0.14 - 0.10 * u_wor, 0.88 + 0.36 * u_shk),
            hand_r_local=( 0.26 + 0.08 * u_shk, -0.14 - 0.10 * u_wor, 0.88 + 0.36 * u_shk),
            expected_ground_z=0.0,
        )

    # Silky ONE-ARC Creative Camera (C-39 <= 47% on every frame!):
    #  - Starts at low `road_level` beside freshly cut grooves framing spinning blade, sparks AND worker!
    #  - Smoothly glides back & widens framing BOTH straining Worker AND shocked/worried Plaid Bystander!
    fcam = camera_spline.FlyingCameraSpline("B2_Cam", f_start=f0, f_end=f1, fps=30)
    fcam.add_key_frame(f0,        (-0.72, -2.42, 0.44), (-1.68, -0.15, 0.36), lens_mm=38.0)
    fcam.add_key_frame(f0 + 62,   (-0.45, -1.85, 0.88), (-1.35,  0.80, 0.62), lens_mm=36.0)
    fcam.add_key_frame(f0 + 124,  ( 0.15, -1.55, 1.34), (-0.15,  1.72, 0.98), lens_mm=34.0)
    fcam.add_key_frame(f1,        ( 0.48, -1.35, 1.44), ( 0.22,  1.88, 1.08), lens_mm=34.0)
    cam = fcam.bake(sc, motion_blur=False)
    fcam.save_to_cameras_json(LAY.cameras_json, "b2")

    mg = [hw["road"], hw["grass"]] + list(hw["rails"])
    bg = [hw["poles"], hw["root"], grooves]
    rep = gates_check.run_all_scene_gates(
        sc, cam, fcam, [c_worker, c_plaid],
        [saw["root"], grooves, sparks], mg, bg,
        terrain_obj=hw["grass"], is_outdoor=True,
        check_frames=[f0 + 24, f0 + 106, f1 - 12], label="V13_Demo_B2",
    )
    return sc, cam, fcam, rep, [f0 + 16, f0 + 104, f1 - 14]


# =============================================================================
# BEAT 3 (`b3`, f313..f412): ARTICULATED 3D CAR ROLLING OVER SINGING GROOVES + MUSIC NOTES + HAPPY PAYOFF!
# =============================================================================

def build_beat_b3(w=540, h=960, samples=16, fast_oidn=True):
    import bpy
    from mathutils import Vector, Euler
    import v9_anim_rig as v9
    from pvm_engine import camera_spline, cast_rig, light_cel, scratch_world

    cfg = _load_shot_cfg("b3")
    f0, f1 = int(cfg["f_start"]), int(cfg["f_end"])
    sc = _configure_render_scene(w, h, samples, fast_oidn=fast_oidn)
    sc.frame_start = f0; sc.frame_end = f1

    plaid_png, hivis_png = _ensure_clothing_textures()
    lstate = light_cel.setup_v12_lighting("day_crisp", with_cloud_gobo=True, f_start=f0, f_end=f1)
    haze = (0.80, 0.88, 0.98)

    # Full carved highway with all 8 recessed grooves already cut open!
    hw = scratch_world.build_highway_world_3d(
        "B3_Highway", road_len=210.0, road_w=5.8, haze_col=haze, is_night=False,
        groove_cutout_xy=GROOVE_CUTOUT,
    )
    grooves = scratch_world.build_carved_road_grooves(
        "B3_Grooves", groove_x=GROOVE_X, y_start=GROOVE_Y0, spacing=GROOVE_SP, n_grooves=GROOVE_N,
        groove_w=GROOVE_W, groove_len=0.14, depth=0.068,
        f_start=f0, f_end=f0, haze_col=haze,
    )

    # Articulated From-Scratch 3D Blue Sedan rolling straight along x=-1.05 so its left wheels
    # (`wx = -0.84` -> world x = -1.89) roll RIGHT ACROSS the carved grooves (`GROOVE_X = -1.85`)!!
    car = scratch_world.build_car_3d(
        "B3_BlueSedan", loc=(-1.05, -6.5, 0.0), rot_z_deg=0.0,
        body_col=(0.14, 0.44, 0.84), light_state=lstate,
    )

    def _car_y(f: int) -> float:
        u = (f - f0) / float(max(1, f1 - f0))
        return -3.2 + 17.5 * u  # Full blue sedan cleanly crosses carved grooves right in frame!

    for f in range(f0, f1 + 1):
        cy = _car_y(f)
        # Subtle musical chassis hum/bounce while front or rear tires cross grooves [-0.4 .. +2.0]
        on_grooves = (-1.6 <= cy <= 3.2)
        hum_z = 0.018 * abs(math.sin(f * 1.45)) if on_grooves else 0.0
        car["root"].location = Vector((-1.05, cy, 0.0))
        car["root"].keyframe_insert("location", frame=f)
        car["body"].location = Vector((0.0, 0.0, hum_z))
        car["body"].keyframe_insert("location", frame=f)
        # Physically exact wheel rotation (`angle = -distance / radius` -> ZERO tire sliding!)
        dist = cy - (-3.2)
        w_ang = -dist / car["wheel_r"]
        for wh in car["wheels"]:
            wh.rotation_euler = Euler((w_ang, 0.0, 0.0), 'XYZ')
            wh.keyframe_insert("rotation_euler", frame=f)

    # 14 Bold Colorful 3D Musical Notes (`♪`) popping straight up from the singing grooves & dancing across the sky!
    def _note_origin(f: int) -> Vector:
        ny = max(GROOVE_Y0, min(GROOVE_Y0 + (GROOVE_N - 1) * GROOVE_SP + 1.2, _car_y(f) + 0.4))
        return Vector((-0.65, ny, 0.65))

    notes = scratch_world.build_musical_notes_burst(
        "B3_MusicNotes", origin_fn=_note_origin, f_start=f0 + 8, f_end=f1, n_notes=14, seed=2026,
    )

    # Saw resting cleanly by roadside edge beside proud standing Worker
    saw_idle = scratch_world.build_concrete_saw_3d(
        "B3_SawRest", loc=(0.88, 3.35, 0.14), rot_deg=(0, 0, 18),
        f_start=f0, f_end=f1, light_state=lstate, spin_deg_per_frame=0.0,
    )

    # Plaid Bystander (left) & Construction Worker (right) separated cleanly — ZERO overlapping silhouettes!
    c_plaid = cast_rig.build_v12_char(
        "B3_Plaid", loc=(1.15, 2.30, 0.0), uni_png_path=plaid_png,
        scale=0.96, rot_z_deg=-18.0, helmet_style="cap_striped", with_mustache=True, light_state=lstate,
    )
    c_worker = cast_rig.build_v12_char(
        "B3_Worker", loc=(2.35, 2.65, 0.0), uni_png_path=hivis_png,
        scale=0.96, rot_z_deg=-12.0, helmet_style="hard_hat", light_state=lstate,
    )

    # Emotional payoff transitions:
    #  - Plaid: `worried` -> `thrilled_grin` (f0+28) -> `happy` (^ ^ + rosy cheeks + red tongue! f0+56)
    #  - Worker: `determined` -> `smug` (f0+24) -> `wink` (proud independent L/R wink! f0+58)
    cast_rig.schedule_face_transitions(
        c_plaid, [(f0, "worried"), (f0 + 28, "thrilled_grin"), (f0 + 56, "happy")],
        f_start=f0, f_end=f1, auto_blink_interval=0,
    )
    cast_rig.schedule_face_transitions(
        c_worker, [(f0, "determined"), (f0 + 24, "smug"), (f0 + 58, "wink")],
        f_start=f0, f_end=f1, auto_blink_interval=0,
    )

    for f in range(f0, f1 + 1):
        df = f - f0
        u_joy = v9.smootherstep(v9.clamp01((df - 48) / 18.0))
        # Joyful bouncy hop & raised arms cheer for Plaid Bystander!
        hop = 0.08 * abs(math.sin((df - 48) * 0.34)) * u_joy if df >= 48 else 0.0
        cast_rig.set_v12_pose(
            c_plaid, f,
            hip_offset=(0.0, 0.0, hop),
            hip_rot=(-0.08 * u_joy, 0.05 * math.sin(df * 0.25) * u_joy, 0.0),
            head_rot=(0.04 * u_joy, 0.08 * math.sin(df * 0.25) * u_joy, 0.0),
            hand_l_local=(-0.28 - 0.14 * u_joy, -0.16, 0.88 + 0.62 * u_joy),
            hand_r_local=( 0.28 + 0.14 * u_joy, -0.16, 0.88 + 0.62 * u_joy),
            foot_l_local=(-0.18, 0.0, 0.015 + hop * 0.55),
            foot_r_local=( 0.18, 0.0, 0.015 + hop * 0.55),
            expected_ground_z=0.0,
        )
        # Proud confident akimbo / thumbs-up stance for Worker!
        u_pr = v9.smootherstep(v9.clamp01((df - 32) / 18.0))
        cast_rig.set_v12_pose(
            c_worker, f,
            hip_offset=(0.0, 0.0, 0.018 * math.sin(df * 0.18)),
            hip_rot=(-0.06 * u_pr, 0.0, 0.0),
            head_rot=(-0.04 * u_pr, 0.08 * u_pr, 0.0),
            hand_l_local=(-0.26, -0.06, 0.92),
            hand_r_local=( 0.32, -0.22 * u_pr, 0.95 + 0.36 * u_pr),
            expected_ground_z=0.0,
        )

    # ONE silky sweeping payoff arc: watches full 3D Sedan roll over grooves & launch 3D musical notes -> glides smoothly onto BOTH cheering heroes!
    fcam = camera_spline.FlyingCameraSpline("B3_Cam", f_start=f0, f_end=f1, fps=30)
    fcam.add_key_frame(f0,       ( 1.25, -4.40, 1.48), (-0.75,  0.50, 0.78), lens_mm=34.0)
    fcam.add_key_frame(f0 + 36,  ( 1.35, -2.50, 1.52), ( 0.45,  2.10, 1.05), lens_mm=34.0)
    fcam.add_key_frame(f0 + 72,  ( 1.55, -1.45, 1.50), ( 1.62,  2.50, 1.12), lens_mm=34.0)
    fcam.add_key_frame(f1,       ( 1.60, -1.25, 1.50), ( 1.72,  2.55, 1.14), lens_mm=34.0)
    cam = fcam.bake(sc, motion_blur=False)
    fcam.save_to_cameras_json(LAY.cameras_json, "b3")

    mg = [hw["road"], hw["grass"]] + list(hw["rails"])
    bg = [hw["poles"], hw["root"], grooves]
    rep = gates_check.run_all_scene_gates(
        sc, cam, fcam, [c_plaid, c_worker],
        [car["root"], grooves, notes, saw_idle["root"]], mg, bg,
        terrain_obj=hw["grass"], is_outdoor=True,
        check_frames=[f0 + 28, f0 + 62, f1 - 4], label="V13_Demo_B3",
    )
    return sc, cam, fcam, rep, [f0 + 24, f0 + 58, f1 - 4]


BEAT_BUILDERS = {"b1": build_beat_b1, "b2": build_beat_b2, "b3": build_beat_b3}


# =============================================================================
# CLI MODES: `--check`, `--compose-check`, `--render <beat>`, `--master`
# =============================================================================

def run_check_phase():
    import v6_core as v6
    from pvm_engine import camera_spline

    all_rep = {}
    for bid in ("b1", "b2", "b3"):
        t0 = time.time()
        sc, cam, fcam, rep, cframes = BEAT_BUILDERS[bid](w=540, h=960, samples=16, fast_oidn=True)
        all_rep[bid] = rep
        # Also export Draco preview for 60fps Web Camera Editor!
        camera_spline.export_shot_preview_glb(LAY.preview_dir / f"preview_{bid}.glb", draco=True)
        fdict = {f: (f"{bid}_f{f:04d}", "day") for f in cframes}
        v6.render_frames_batch(sc, fdict, str(LAY.raw_dir), str(LAY.check_dir))
        print(f"CHECK_BEAT_DONE[{bid}]: {rep['passed']}/{rep['total']} PASS in {time.time() - t0:.1f}s")
    schema.save_json(LAY.gates_report, all_rep)
    print("V13_DEMO_CHECK_DONE: run `python rumble_strip_short.py --compose-check`")


def compose_check_sheet():
    rep = schema.load_json(LAY.gates_report, {})
    sdata = schema.load_json(LAY.shots_json, {})
    tiles = []
    labels = {
        "b1": ["B1a | High Highway Horizon", "B1b | Walk + Sly Grin", "B1c | Kneel + 3D Saw Grip"],
        "b2": ["B2a | Road-Level Cut + Sparks", "B2b | Bystander Morph (Surp)", "B2c | Bystander Worried (Wavy)"],
        "b3": ["B3a | 3D Car + Singing Grooves", "B3b | 3D Music Notes + Grin", "B3c | Happy Blush + Proud Wink"],
    }
    raws = sorted(LAY.raw_dir.glob("raw_b*.png"))
    by_beat = {"b1": [], "b2": [], "b3": []}
    for p in raws:
        for k in by_beat:
            if p.name.startswith(f"raw_{k}_"):
                by_beat[k].append(p)
    for k in ("b1", "b2", "b3"):
        for idx, p in enumerate(by_beat[k][:3]):
            lbl = labels[k][idx] if idx < len(labels[k]) else p.stem
            tiles.append((p, lbl))

    tot_p = sum(v.get("passed", 0) for v in rep.values())
    tot_n = sum(v.get("total", 0) for v in rep.values())
    badge = [
        f"Total Gates: {tot_p}/{tot_n} PASS",
        f"Duration: {sdata.get('duration', 0):.2f}s ({sdata.get('total_frames', 0)}f)",
        "Beats: 3 (100% Dissolve 7f)",
        "100% Scratch 3D World",
        "Real Recessed 3D Grooves",
        "Moving Blade Sparks + Dust",
        "Articulated 3D Car + Notes",
        "29-Expr Morph + Squash/Bounce",
    ]
    gates_check.compose_contact_sheet(tiles, CHECK_SHEET_OUT, cols=3, tile_w=340, tile_h=604, badge_lines=badge)
    print(f"V13_DEMO_CHECK_SHEET_OK: {CHECK_SHEET_OUT} | Gates={tot_p}/{tot_n}")
    for k, v in rep.items():
        if not v.get("ok"):
            print(f"  WARN {k}:", json.dumps(v.get("gates", {}), indent=2))


def render_beat_frames(bid: str, res_w: int = 720, res_h: int = 1280, samples: int = 12):
    cfg = _load_shot_cfg(bid)
    f0, f1 = int(cfg["f_start"]), int(cfg["f_end"]) + int(cfg.get("transition_frames", 0))
    sc, cam, fcam, rep, _ = BEAT_BUILDERS[bid](w=res_w, h=res_h, samples=samples, fast_oidn=True)

    out_dir = FRAMES_ROOT / bid
    out_dir.mkdir(parents=True, exist_ok=True)
    total = (f1 - f0) + 1
    t_start = time.time()
    rendered = 0
    for idx, f in enumerate(range(f0, f1 + 1), start=1):
        out_p = out_dir / f"f_{idx - 1:04d}.png"
        if out_p.is_file() and out_p.stat().st_size > 18_000:
            continue
        sc.frame_set(f)
        sc.render.filepath = str(out_p)
        bpy.ops.render.render(write_still=True)
        rendered += 1
        if rendered % 15 == 0 or idx == total:
            dt = time.time() - t_start
            spf = dt / max(1, rendered)
            print(f"[{bid}] {idx}/{total} (f{f}) | {spf:.2f}s/f | elapsed={dt:.1f}s", flush=True)
    print(f"BEAT_RENDER_COMPLETE[{bid}]: {total} frames -> {out_dir}")


def master_final_mp4(upscale_fhd: bool = True):
    sdata = schema.load_json(LAY.shots_json, {})
    shots = sdata["shots"]
    CLIPS_ROOT.mkdir(parents=True, exist_ok=True)

    # 1. Encode each beat PNG sequence -> lossless intermediate H.264 clip (30fps exact!)
    beat_clips = []
    for s in shots:
        bid = s["id"]
        fdir = FRAMES_ROOT / bid
        clip_p = CLIPS_ROOT / f"{bid}.mp4"
        vf = "scale=1080:1920:flags=lanczos" if upscale_fhd else "null"
        subprocess.run(
            [
                "ffmpeg", "-y", "-framerate", "30",
                "-i", str(fdir / "f_%04d.png"),
                "-vf", vf,
                "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                str(clip_p),
            ],
            check=True,
        )
        beat_clips.append((s, clip_p))

    # 2. Stitch all beats with exact zero-drift 7f Cross-Dissolves (`xfade`)!
    stitched_silent = CLIPS_ROOT / "stitched_silent.mp4"
    cmd = ["ffmpeg", "-y"]
    for _, cp in beat_clips:
        cmd += ["-i", str(cp)]
    fc = []
    prev_lbl = "[0:v]"
    offset = 0.0
    for i in range(len(beat_clips) - 1):
        s_cur = beat_clips[i][0]
        dur_main = (int(s_cur["f_end"]) - int(s_cur["f_start"])) / 30.0
        trans_s = int(s_cur.get("transition_frames", 7)) / 30.0
        offset += dur_main
        out_lbl = f"[v{i + 1}]" if i < len(beat_clips) - 2 else "[vout]"
        fc.append(f"{prev_lbl}[{i + 1}:v]xfade=transition=fade:duration={trans_s:.4f}:offset={offset:.4f}{out_lbl}")
        prev_lbl = out_lbl
    cmd += [
        "-filter_complex", ";".join(fc),
        "-map", "[vout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        str(stitched_silent),
    ]
    subprocess.run(cmd, check=True)

    # 3. Refresh captions.ass + broadcast -14 LUFS master_mix.wav & mux CLEAN + CAPTIONED Full HD MP4!
    audio_engine.generate_ricks_hardswap_ass(LAY.timeline_json, LAY.captions_ass)
    acfg = schema.load_json(LAY.audio_json, {})
    master_wav = LAY.out_dir / "master_mix.wav"
    audio_engine.mix_audio_master(LAY.voice_wav, acfg, master_wav)

    clean_mp4 = LAY.out_dir / "v13_demo_fhd_clean.mp4"
    final_mp4 = LAY.out_dir / "v13_demo_fhd_final.mp4"
    audio_engine.mux_final_mp4(stitched_silent, master_wav, clean_mp4, captions_ass=None)
    audio_engine.mux_final_mp4(stitched_silent, master_wav, final_mp4, captions_ass=LAY.captions_ass)

    # Also copy to standard layout `final.mp4`
    import shutil
    shutil.copy2(final_mp4, LAY.final_mp4)
    print(f"V13_DEMO_MASTER_OK:\n  Clean:   {clean_mp4}\n  Final:   {final_mp4}\n  Project: {LAY.final_mp4}")


if __name__ == "__main__":
    if "--check" in sys.argv:
        run_check_phase()
    elif "--compose-check" in sys.argv:
        compose_check_sheet()
    elif "--render" in sys.argv:
        idx = sys.argv.index("--render")
        bid = sys.argv[idx + 1]
        res_w, res_h = (1080, 1920) if ("--res" in sys.argv and sys.argv[sys.argv.index("--res") + 1] == "1080") else (720, 1280)
        import bpy
        render_beat_frames(bid, res_w=res_w, res_h=res_h, samples=12)
    elif "--master" in sys.argv:
        master_final_mp4(upscale_fhd=True)

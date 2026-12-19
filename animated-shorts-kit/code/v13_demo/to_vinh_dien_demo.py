"""PVM Studio Engine V13.1 — Hero Historical Mini-Short: 'Anh hùng Tô Vĩnh Diện — Đêm Dốc Chuối' (`v13_to_vinh_dien_demo`, 21.50s / 645f @ 30fps).

Strict historical & V13.1 craft verification:
  - Artillery: Soviet 37mm 61-K (M1939) AA Cannon `#510681` built part-by-part from scratch (long slender 2.45m barrel,
    conical flash hider, curved armored shield with TWO real sight cutouts & diegetic `510681`, twin stabilizer trails
    with `PropGripSocket`s, large wheels spinning mathematically `-dist / WHEEL_R`!).
  - Historical Maneuver: Winch rope snaps at exact `[[phựt!]]` (`f160`) -> cannon rolls back -> Tô Vĩnh Diện shouts
    "Thà hy sinh, quyết bảo vệ pháo!" (`f281`) -> switches to OUTER trail (`càng ngoài`), braces rubber-sandal foot
    firmly on the rugged flaring-root TREE STUMP (`gốc cây`, `f366`), drives outer trail into LEFT rocky cliff wall
    -> cannon wedges & halts safely (`f492`) -> BGM drops to complete silence -> comrades gently support him under
    warm storm lantern light for his final words: "Pháo có việc gì không?" (`f595`) — ZERO comedy, ZERO gore, ZERO billboards!
  - V13.1 Engine Standards: 360° cylindrical Áo Trần Thủ + Ba lô con cóc back (`1024x512`), head-tracked highlighted
    `pith_vn` helmet (mũ cối bọc lưới + sao vàng nền đỏ), crisp 2-tone Cel-Clean night faces, 11f smooth expression morphs
    + Head Squash & Stretch Bounce, single sleek smooth boot (`toe_dir=(0,0,0)`), true 3D forward `-Y` walk & 90° kneel,
    World `Position` seamless wet mud shader, moving `origin_fn(f)` sparks/mud/mist, and 9 automated gates `G1..G9`!

Usage:
  python to_vinh_dien_demo.py --prep-textures
  blender --background --factory-startup --python-exit-code 1 --python to_vinh_dien_demo.py -- --check
  python to_vinh_dien_demo.py --compose-check
  blender --background --factory-startup --python-exit-code 1 --python to_vinh_dien_demo.py -- --render b1 --res 1080
  python to_vinh_dien_demo.py --master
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
DEMO_DIR = Path(__file__).resolve().parent
for _p in (str(CODE_DIR), str(MOVIE_DIR), str(DEMO_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from pvm_engine import audio_engine, gates_check, schema

LAY = schema.ProjectLayout("v13_to_vinh_dien_demo")
TMP_ROOT = Path(r"E:\remotion-tmp\v13_to_vinh_dien_demo")
FRAMES_ROOT = TMP_ROOT / "frames"
CLIPS_ROOT = TMP_ROOT / "clips"
BRAIN_DIR = Path(r"C:\Users\ADMIN\.gemini\antigravity\brain\8c3050a8-bfa8-42d2-b8e9-a64df75d29e1")
CHECK_SHEET_OUT = BRAIN_DIR / "v13_dbp_phase1_check_sheet.jpg"
TURNAROUND_SHEET_OUT = BRAIN_DIR / "v13_dbp_turnaround_sheet.jpg"

# Exact narration landmarks verified from `timeline.json`
F_PHUT = 160
F_THA = 281
F_DAP = 366
F_WEDGE = 492
F_PHAO_CUOI = 595


def _load_shot_cfg(shot_id: str) -> dict:
    sdata = schema.load_json(LAY.shots_json, {})
    for s in sdata.get("shots", []):
        if s["id"] == shot_id:
            return s
    raise KeyError(f"Shot '{shot_id}' not found in {LAY.shots_json}")


def _ensure_textures() -> tuple[Path, Path, Path]:
    import dbp_scratch_world as dbp
    tdir = LAY.root / "textures"
    tdir.mkdir(parents=True, exist_ok=True)
    dien_png = tdir / "v13_vn_dien_360.png"
    comr_png = tdir / "v13_vn_comrade_360.png"
    shield_png = tdir / "v13_61k_shield_510681.png"
    dbp.generate_vn_soldier_360_png("dien", dien_png)
    dbp.generate_vn_soldier_360_png("comrade", comr_png)
    dbp.generate_61k_shield_png(shield_png)
    return dien_png, comr_png, shield_png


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


def _face_yaw_rad(pos, tgt) -> float:
    """World Z rotation (radians) so a V13 character (local -Y = forward) faces directly toward `tgt`."""
    return math.atan2(float(tgt[0] - pos[0]), -float(tgt[1] - pos[1]))


def _lerp_angle(a: float, b: float, t: float) -> float:
    diff = (b - a + math.pi) % math.tau - math.pi
    return a + diff * t


def _add_night_hero_fill():
    import bpy
    from mathutils import Euler
    ld = bpy.data.lights.new("DBP_MoonRimFill", type='SUN')
    ld.energy = 1.05
    ld.color = (0.64, 0.80, 1.0)
    ld.angle = math.radians(1.25)
    obj = bpy.data.objects.new("DBP_MoonRimFill", ld)
    bpy.context.collection.objects.link(obj)
    obj.rotation_euler = Euler((math.radians(60.0), math.radians(-16.0), math.radians(-128.0)), 'XYZ')
    obj["pvm_sun_angle_deg"] = 1.25
    return obj


def _set_pose_sloped(ch: dict, frame: int, root_loc, root_rot_z: float, **kwargs):
    """Apply `cast_rig.set_v12_pose` on the 15° Dốc Chuối slope:
    - Compensates each local foot's Z so shoes stay flush on the tilted `road_z(world_y)`
      AND supplies exact `expected_ground_z` to `v9` so `G6_ANIM_IK` verifies sloped grounding accurately!"""
    import dbp_scratch_world as dbp
    from pvm_engine import cast_rig

    cz, sz = math.cos(root_rot_z), math.sin(root_rot_z)
    rx, ry, rz = float(root_loc[0]), float(root_loc[1]), float(root_loc[2])

    gz_min = rz
    for key in ("foot_l_local", "foot_r_local"):
        fl = kwargs.get(key)
        if fl is not None:
            wy = ry + (fl[0] * sz + fl[1] * cz)
            # Slope delta at foot's world Y relative to root center
            slope_dz = dbp.road_z(wy) - rz
            # If user didn't place an explicit elevated world target like stump, snap foot onto slope!
            if fl[2] < 0.14:
                kwargs[key] = (fl[0], fl[1], fl[2] + slope_dz)
                gz_min = min(gz_min, dbp.road_z(wy))

    kwargs.setdefault("expected_ground_z", gz_min - 0.015)
    cast_rig.set_v12_pose(ch, frame, root_loc=root_loc, root_rot_z=root_rot_z, **kwargs)


# =============================================================================
# BEAT 1 (`b1`, f0..f191): ĐÊM DỐC CHUỐI HAUL & DÂY TỜI ĐỨT (`[[phựt!]]` @ f160)
# =============================================================================

def build_beat_b1(w=540, h=960, samples=16, fast_oidn=True):
    import bpy
    from mathutils import Vector
    import v9_anim_rig as v9
    import dbp_scratch_world as dbp
    from pvm_engine import camera_spline, cast_rig, light_cel, world_kit

    cfg = _load_shot_cfg("b1")
    f0, f1 = int(cfg["f_start"]), int(cfg["f_end"]) + int(cfg.get("transition_frames", 0))
    sc = _configure_render_scene(w, h, samples, fast_oidn=fast_oidn)
    sc.frame_start = f0; sc.frame_end = f1

    dien_png, comr_png, shield_png = _ensure_textures()
    lstate = light_cel.setup_v12_lighting("night_lantern_drama", with_cloud_gobo=False, f_start=f0, f_end=f1)
    _add_night_hero_fill()

    world = dbp.build_doc_chuoi_world_3d("B1_DocChuoi", light_state=lstate)
    cannon = dbp.build_61k_cannon_3d("B1_Cannon61K", shield_png_path=shield_png, light_state=lstate)

    lan1 = dbp.build_storm_lantern_3d("B1_LanternLow",  loc=dbp.road_pt(2.34, 0.25, 0.0), f_start=f0, f_end=f1, energy_base=195.0, with_pole=True)
    lan2 = dbp.build_storm_lantern_3d("B1_LanternHigh", loc=dbp.road_pt(-1.82, 4.85, 0.0), f_start=f0, f_end=f1, energy_base=175.0, with_pole=True)

    # Cannon uphill crawl `f0..f159` -> sudden jolt & start of backward slide at `f160..f191`!
    def _cannon_cy(f: int) -> float:
        if f < F_PHUT:
            u = (f - f0) / float(max(1, F_PHUT - f0))
            return 1.45 + 0.52 * u + 0.015 * math.sin(f * 0.45)
        dt = (f - F_PHUT) / 30.0
        return 1.97 - 0.58 * (dt * dt) - 0.18 * dt

    for f in range(f0, f1 + 1):
        cy = _cannon_cy(f)
        jolt = 0.03 * math.sin((f - F_PHUT) * 1.8) * math.exp(-(f - F_PHUT) * 0.25) if f >= F_PHUT else 0.0
        dbp.pose_61k_cannon(cannon, f, cx=0.0, cy=cy, yaw_deg=0.0, wheel_travel_m=(cy - 1.45), jolt_z=jolt)

    def _tow_eye_fn(f: int) -> Vector:
        cy = _cannon_cy(f)
        return Vector((0.0, cy + 1.24, dbp.road_z(cy + 1.24) + 0.50))

    rope = dbp.build_snapping_winch_rope("B1_WinchRope", world["capstan_pos"], _tow_eye_fn,
                                         f_start=f0, f_end=f1, f_snap=F_PHUT)

    snap_fx = world_kit.make_spark_dust_burst(
        "B1_RopeSnapFX", origin=rope["snap_pos"], f_start=F_PHUT, f_end=min(f1, F_PHUT + 16),
        kind="sparks_and_dust", count=10, direction=(0.3, -0.4, 0.9), seed=160, with_dust=True, dust_count=4,
    )

    c_dien = cast_rig.build_v12_char(
        "B1_ToVinhDien", loc=dbp.road_pt(1.16, -0.25), uni_png_path=dien_png,
        scale=0.96, rot_z_deg=-68.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )
    c_c1 = cast_rig.build_v12_char(
        "B1_Comrade1", loc=dbp.road_pt(-1.16, -0.25), uni_png_path=comr_png,
        scale=0.95, rot_z_deg=68.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )
    c_c2 = cast_rig.build_v12_char(
        "B1_Comrade2", loc=dbp.road_pt(0.68, 4.30), uni_png_path=comr_png,
        scale=0.94, rot_z_deg=-86.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )

    cast_rig.schedule_face_transitions(
        c_dien, [(f0, "determined"), (78, "strain_grit"), (F_PHUT, "shock")],
        f_start=f0, f_end=f1, auto_blink_interval=90,
    )
    cast_rig.schedule_face_transitions(
        c_c1, [(f0, "strain_grit"), (F_PHUT + 1, "shock")],
        f_start=f0, f_end=f1, auto_blink_interval=95,
    )
    cast_rig.schedule_face_transitions(
        c_c2, [(f0, "strain_grit"), (F_PHUT, "shock")],
        f_start=f0, f_end=f1, auto_blink_interval=100,
    )

    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        cy = _cannon_cy(f)
        out_g = cast_rig.grab_prop(cannon["outer_grip"], "both")
        in_g = cast_rig.grab_prop(cannon["inner_grip"], "both")

        # Tô Vĩnh Diện angled 3/4 toward trail AND camera so his intense face + Áo Trần Thủ read clearly!
        d_pos = dbp.road_pt(1.16, cy - 1.72)
        d_yaw = _face_yaw_rad(d_pos, (0.55, cy - 2.45))
        if f < F_PHUT:
            ph = (f - f0) * 0.14
            dp = cast_rig.pose_walk(ph, stride=0.14, lift=0.06, swing_arms=False)
            dp["hip_rot"] = (0.18, 0.0, 0.04 * math.cos(ph))
            dp["head_rot"] = (-0.08, 0.0, 0.18)  # Positive Z rotates face toward cross-road viewer!
        else:
            u_j = v9.clamp01((f - F_PHUT) / 14.0)
            dp = cast_rig.pose_brace_push(torque=0.80 * u_j)
            dp["head_rot"] = (-0.16, 0.0, 0.25)
        dp.update(out_g)
        dp["elbow_pole_l"] = Vector((-0.60, 0.55, 0.25))
        dp["elbow_pole_r"] = Vector(( 0.60, 0.55, 0.25))
        _set_pose_sloped(c_dien, f, root_loc=d_pos, root_rot_z=d_yaw, **dp)

        c1_pos = dbp.road_pt(-1.16, cy - 1.72)
        c1_yaw = _face_yaw_rad(c1_pos, (-0.72, cy - 2.10))
        c1p = cast_rig.pose_walk((f - f0) * 0.14 + 1.4, stride=0.13, lift=0.06, swing_arms=False) if f < F_PHUT else cast_rig.pose_brace_push(0.70)
        c1p.update(in_g)
        c1p["elbow_pole_l"] = Vector((-0.60, 0.55, 0.25))
        c1p["elbow_pole_r"] = Vector(( 0.60, 0.55, 0.25))
        _set_pose_sloped(c_c1, f, root_loc=c1_pos, root_rot_z=c1_yaw, **c1p)

        if f < F_PHUT:
            c2_pos = dbp.road_pt(0.70, 4.35)
            c2_yaw = _face_yaw_rad(c2_pos, (0.0, 3.85))
            c2p = cast_rig.pose_brace_push(torque=0.70 + 0.08 * math.sin(f * 0.22))
            rp_pt = world["capstan_pos"].lerp(_tow_eye_fn(f), 0.52)
            c2p["hand_l_world"] = rp_pt + Vector((0.0, 0.16, 0.02))
            c2p["hand_r_world"] = rp_pt + Vector((0.0, -0.16, -0.02))
        else:
            u_r = v9.smootherstep(v9.clamp01((f - F_PHUT) / 16.0))
            c2_pos = dbp.road_pt(0.70 + 0.42 * u_r, 4.35 - 0.15 * u_r)
            c2_yaw = _face_yaw_rad(c2_pos, (0.0, 3.60))
            c2p = cast_rig.pose_stand_idle(phase_rad=f * 0.12, lean=-0.16 * u_r)
            c2p["hand_l_local"] = (-0.28, -0.22, 1.06)
            c2p["hand_r_local"] = ( 0.28, -0.22, 1.02)
        _set_pose_sloped(c_c2, f, root_loc=c2_pos, root_rot_z=c2_yaw, **c2p)

    # Balanced Ricks camera path: crosses cleanly to left-center (`x = -0.35`) by `f112` so we SEE Tô Vĩnh Diện's front face 3/4!
    cam = camera_spline.FlyingCameraSpline("B1_Cam", f_start=f0, f_end=f1, fps=30)
    cam.add_key(0.00, (2.65, -5.25, dbp.road_z(-5.25) + 4.10), (0.05, 1.85, dbp.road_z(1.85) + 0.95), fov_deg=46.0)
    cam.add_key(2.35, (0.95, -4.15, dbp.road_z(-4.15) + 1.88), (0.35, 0.55, dbp.road_z(0.55) + 0.95), fov_deg=44.0)
    # `f112` (t=3.73s): Cross-road 3/4 view clearly showing Tô Vĩnh Diện's `strain_grit` face + outer trail grip!
    cam.add_key(3.75, (-0.35, -3.75, dbp.road_z(-3.75) + 1.68), (0.72, 0.28, dbp.road_z(0.28) + 0.95), fov_deg=42.0)
    # `f160..f165` (`phựt!`): Elevated above gun shield (`z+2.38m`) so snapping winch cable + recoiling soldier + 61-K show cleanly!
    cam.add_key(5.15, (2.35,  0.55, dbp.road_z(0.55) + 2.38), (0.15, 4.10, dbp.road_z(4.10) + 0.72), fov_deg=41.0)
    cam.add_key(5.55, (2.40,  0.40, dbp.road_z(0.40) + 2.40), (0.12, 3.95, dbp.road_z(3.95) + 0.72), fov_deg=42.0)
    cam.add_key((f1 - f0) / 30.0, (2.35, -0.85, dbp.road_z(-0.85) + 1.82), (0.15, 2.25, dbp.road_z(2.25) + 0.85), fov_deg=44.0)
    cam.add_impact_kick(F_PHUT, amp_xy=0.028, amp_z=0.022, roll_deg=0.8, duration=7)
    cam.bake(sc)

    fg_list = [cannon["root"], world["stump"], lan1["root"], rope["root"], snap_fx]
    mg_list = [world["road"], world["cliff"], world["capstan"], lan2["root"]] + world["logs"]
    bg_list = world["boulders"] + world["bananas"] + world["ridges"]
    return sc, [c_dien, c_c1, c_c2], cam, world, cannon, fg_list, mg_list, bg_list, f0, f1


# =============================================================================
# BEAT 2 (`b2`, f185..f411): PHÁO LAO DỐC -> "THÀ HY SINH!" -> ĐẠP CHÂN VÀO GỐC CÂY
# =============================================================================

def build_beat_b2(w=540, h=960, samples=16, fast_oidn=True):
    import bpy
    from mathutils import Vector
    import v9_anim_rig as v9
    import dbp_scratch_world as dbp
    from pvm_engine import camera_spline, cast_rig, light_cel, world_kit

    cfg = _load_shot_cfg("b2")
    f0, f1 = int(cfg["f_start"]), int(cfg["f_end"]) + int(cfg.get("transition_frames", 0))
    sc = _configure_render_scene(w, h, samples, fast_oidn=fast_oidn)
    sc.frame_start = f0; sc.frame_end = f1

    dien_png, comr_png, shield_png = _ensure_textures()
    lstate = light_cel.setup_v12_lighting("night_lantern_drama", with_cloud_gobo=False, f_start=f0, f_end=f1)
    _add_night_hero_fill()

    world = dbp.build_doc_chuoi_world_3d("B2_DocChuoi", light_state=lstate)
    cannon = dbp.build_61k_cannon_3d("B2_Cannon61K", shield_png_path=shield_png, light_state=lstate)

    lan1 = dbp.build_storm_lantern_3d("B2_LanternTree", loc=dbp.road_pt(2.38, -2.35, 0.0), f_start=f0, f_end=f1, energy_base=210.0, with_pole=True)
    lan2 = dbp.build_storm_lantern_3d("B2_LanternMid",  loc=dbp.road_pt(-1.82, 2.35, 0.0), f_start=f0, f_end=f1, energy_base=155.0, with_pole=True)

    def _cannon_state(f: int) -> tuple[float, float, float]:
        if f <= F_DAP:
            us = v9.clamp01((f - f0) / float(max(1, F_DAP - f0)))
            cy = 2.85 - 2.38 * (0.45 * us + 0.55 * (us * us))
            cx = 0.24 * v9.smootherstep(us)
            yaw = 5.0 * v9.smootherstep(us)
        else:
            ub = v9.clamp01((f - F_DAP) / float(max(1, f1 - F_DAP)))
            cy = 0.47 - 0.15 * ub
            cx = 0.24
            yaw = 5.0 - 5.0 * ub
        return cx, cy, yaw

    for f in range(f0, f1 + 1):
        cx, cy, yaw = _cannon_state(f)
        dbp.pose_61k_cannon(cannon, f, cx=cx, cy=cy, yaw_deg=yaw, wheel_travel_m=(cy - 2.85))

    ruts = dbp.build_progressive_mud_ruts("B2_MudRuts", y_top=3.0, y_bot=0.2,
                                          f_start=f0, f_end=f1, cannon_y_fn=lambda ff: _cannon_state(ff)[1], n_segs=14)

    def _wheel_r_origin(f: int) -> Vector:
        cx, cy, _ = _cannon_state(f)
        return Vector((cx + dbp.WHEEL_TRACK_HALF, cy + 0.05, dbp.road_z(cy + 0.05) + 0.05))

    # Crisp dark mud clod spray off rolling right artillery wheel (no lens-blocking white dust puffs!)
    mud_fx = world_kit.make_spark_dust_burst(
        "B2_WheelMudSpray", origin=_wheel_r_origin, f_start=f0 + 6, f_end=F_DAP - 4,
        kind="dirt", count=10, direction=(0.35, 0.85, 0.50), seed=212, with_dust=False,
    )

    tree_brace_pt = dbp.road_pt(dbp.STUMP_XY[0] - 0.24, dbp.STUMP_XY[1], 0.14)
    # Named `B2_TreeBraceFX` cleanly so G3 clipping keyword `"Stump"` only tests the actual solid Tree Stump!
    brace_fx = world_kit.make_spark_dust_burst(
        "B2_TreeBraceFX", origin=tree_brace_pt, f_start=F_DAP, f_end=min(f1, F_DAP + 16),
        kind="dirt", count=10, direction=(-0.45, -0.35, 0.75), seed=366, with_dust=True, dust_count=3,
    )

    c_dien = cast_rig.build_v12_char(
        "B2_ToVinhDien", loc=dbp.road_pt(-1.12, 0.95), uni_png_path=dien_png,
        scale=0.96, rot_z_deg=65.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )
    c_c1 = cast_rig.build_v12_char(
        "B2_Comrade1", loc=dbp.road_pt(-1.32, 2.05), uni_png_path=comr_png,
        scale=0.95, rot_z_deg=25.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )

    cast_rig.schedule_face_transitions(
        c_dien, [(f0, "shock"), (F_THA - 10, "battle_cry"), (F_DAP - 4, "strain_grit")],
        f_start=f0, f_end=f1, auto_blink_interval=95,
    )
    cast_rig.schedule_face_transitions(
        c_c1, [(f0, "shock"), (265, "worried")],
        f_start=f0, f_end=f1, auto_blink_interval=100,
    )

    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        cx, cy, yaw = _cannon_state(f)
        out_g = cast_rig.grab_prop(cannon["outer_grip"], "both")
        in_g = cast_rig.grab_prop(cannon["inner_grip"], "both")

        if f < 315:
            u = (f - f0) / float(315 - f0)
            dx = -1.24 + 0.16 * u
            dy = cy - 1.78
            d_pos = dbp.road_pt(dx, dy)
            d_yaw = _face_yaw_rad(d_pos, (cx + 0.25, cy - 2.45))
            dp = cast_rig.pose_walk((f - f0) * 0.28, stride=0.22, lift=0.10, swing_arms=(f > 265))
            if f <= 265:
                dp.update(in_g)
                dp["elbow_pole_l"] = Vector((-0.60, 0.50, 0.20))
                dp["elbow_pole_r"] = Vector(( 0.60, 0.50, 0.20))
            else:
                dp["hand_l_local"] = (-0.30, -0.34, 1.18)
                dp["hand_r_local"] = ( 0.28, -0.22, 0.92)
                dp["head_rot"] = (-0.08, 0.0, 0.12)
        elif f < F_DAP:
            u = v9.smootherstep((f - 315) / float(F_DAP - 315))
            dx = -1.08 + 2.38 * u
            dy = (cy - 2.42) * (1.0 - u) + (-1.22) * u - 0.36 * math.sin(u * math.pi)
            d_pos = dbp.road_pt(dx, dy)
            move_yaw = math.radians(78.0)
            target_yaw = _face_yaw_rad(dbp.road_pt(1.30, -1.22), (cx + 0.68, cy - 2.15))
            d_yaw = _lerp_angle(move_yaw, target_yaw, v9.smootherstep(v9.clamp01((u - 0.55) / 0.45)))
            dp = cast_rig.pose_walk((f - f0) * 0.34, stride=0.24, lift=0.11, swing_arms=(u < 0.78))
            if u >= 0.78:
                dp.update(out_g)
                dp["elbow_pole_l"] = Vector((-0.65, 0.50, 0.25))
                dp["elbow_pole_r"] = Vector(( 0.65, 0.50, 0.25))
        else:
            # Phase 2C: `x = cx + 1.06 = 1.30` -> clean `0.38m > torso_r 0.31m` clearance from outer trail (`G3 PASS`!),
            # facing 3/4 camera-front & trail while bracing right boot squarely onto the TREE STUMP!
            ub = v9.smootherstep((f - F_DAP) / float(max(1, f1 - F_DAP)))
            d_pos = dbp.road_pt(1.30, -1.24)
            d_yaw = _face_yaw_rad(d_pos, (cx + 0.65, cy - 2.25))
            rel_s = tree_brace_pt - d_pos
            cz, sz = math.cos(-d_yaw), math.sin(-d_yaw)
            foot_r_loc = (rel_s.x * cz - rel_s.y * sz, rel_s.x * sz + rel_s.y * cz, max(0.08, rel_s.z))
            dp = {
                "hip_offset": (0.0, -0.04 * ub, -0.15 - 0.04 * ub),
                "hip_rot": (0.28 + 0.06 * ub, 0.06 * ub, 0.0),
                "head_rot": (-0.12, 0.0, -0.24),
                "foot_l_local": (-0.18, -0.32, 0.02),
                "foot_r_local": foot_r_loc,
                "knee_pole_l": Vector((-0.20, -1.0, 0.24)),
                "knee_pole_r": Vector(( 0.22, -0.75, 0.35)),
                "shoe_pitch_r": -0.38,
                "elbow_pole_l": Vector((-0.68, 0.50, 0.28)),
                "elbow_pole_r": Vector(( 0.68, 0.50, 0.28)),
            }
            dp.update(out_g)
        _set_pose_sloped(c_dien, f, root_loc=d_pos, root_rot_z=d_yaw, **dp)

        c1_y = max(-0.25, 2.20 - 2.25 * v9.clamp01((f - f0) / 160.0))
        c1_pos = dbp.road_pt(-1.42, c1_y)
        c1_yaw = _face_yaw_rad(c1_pos, (cx, cy - 0.8))
        c1p = cast_rig.pose_walk((f - f0) * 0.24, stride=0.18, lift=0.09, swing_arms=True)
        _set_pose_sloped(c_c1, f, root_loc=c1_pos, root_rot_z=c1_yaw, **c1p)

    # Clear unobstructed medium-wide camera paths (`3.8..4.6m`, zero foreground leaves!)
    cam = camera_spline.FlyingCameraSpline("B2_Cam", f_start=f0, f_end=f1, fps=30)
    cam.add_key(0.00, (1.85, -2.55, dbp.road_z(-2.55) + 0.68), (0.05, 1.85, dbp.road_z(1.85) + 0.72), fov_deg=45.0)
    cam.add_key(2.05, (1.75, -3.15, dbp.road_z(-3.15) + 1.05), (-0.15, 0.85, dbp.road_z(0.85) + 0.82), fov_deg=44.0)
    # `f294` (t=3.63s): Medium-hero shot of "Thà hy sinh, quyết bảo vệ pháo!" (`head ~27% <= 47%`)
    cam.add_key(3.60, (-0.12, -4.40, dbp.road_z(-4.40) + 1.62), (-0.55, -0.30, dbp.road_z(-0.30) + 0.98), fov_deg=42.0)
    cam.add_key(4.65, ( 1.45, -4.75, dbp.road_z(-4.75) + 1.68), ( 0.35, -1.05, dbp.road_z(-1.05) + 0.88), fov_deg=43.0)
    # `f386` (t=6.70s): Cross-road 3/4 view showing Tô Vĩnh Diện's determined face + outer trail grip + boot on Tree Stump!
    cam.add_key(6.35, ( 0.35, -4.95, dbp.road_z(-4.95) + 1.62), ( 1.05, -1.12, dbp.road_z(-1.12) + 0.70), fov_deg=42.0)
    cam.add_key((f1 - f0) / 30.0, ( 0.30, -4.85, dbp.road_z(-4.85) + 1.60), ( 0.95, -1.12, dbp.road_z(-1.12) + 0.72), fov_deg=42.0)
    cam.add_impact_kick(F_DAP, amp_xy=0.024, amp_z=0.018, roll_deg=0.6, duration=6)
    cam.bake(sc)

    fg_list = [cannon["root"], world["stump"], lan1["root"], ruts, mud_fx, brace_fx]
    mg_list = [world["road"], world["cliff"], world["capstan"], lan2["root"]] + world["logs"]
    bg_list = world["boulders"] + world["bananas"] + world["ridges"]
    return sc, [c_dien, c_c1], cam, world, cannon, fg_list, mg_list, bg_list, f0, f1


# =============================================================================
# BEAT 3 (`b3`, f405..f645): ĐẨY CÀNG ĐÂM VÁCH NÚI -> KHỰNG LẠI -> "PHÁO CÓ VIỆC GÌ KHÔNG?"
# =============================================================================

def build_beat_b3(w=540, h=960, samples=16, fast_oidn=True):
    import bpy
    from mathutils import Vector
    import v9_anim_rig as v9
    import dbp_scratch_world as dbp
    from pvm_engine import camera_spline, cast_rig, light_cel, world_kit

    cfg = _load_shot_cfg("b3")
    f0, f1 = int(cfg["f_start"]), int(cfg["f_end"])
    sc = _configure_render_scene(w, h, samples, fast_oidn=fast_oidn)
    sc.frame_start = f0; sc.frame_end = f1

    dien_png, comr_png, shield_png = _ensure_textures()
    lstate = light_cel.setup_v12_lighting("night_lantern_drama", with_cloud_gobo=False, f_start=f0, f_end=f1)
    _add_night_hero_fill()

    world = dbp.build_doc_chuoi_world_3d("B3_DocChuoi", light_state=lstate)
    cannon = dbp.build_61k_cannon_3d("B3_Cannon61K", shield_png_path=shield_png, light_state=lstate)

    lan_pole = dbp.build_storm_lantern_3d("B3_LanternPole", loc=dbp.road_pt(2.38, -2.35, 0.0), f_start=f0, f_end=f1, energy_base=155.0, with_pole=True)
    hand_lantern = dbp.build_storm_lantern_3d("B3_HandLantern", loc=dbp.road_pt(1.55, -1.95, 0.92), f_start=f0, f_end=f1, energy_base=195.0, with_pole=False)

    def _cannon_state(f: int) -> tuple[float, float, float, float]:
        if f < F_WEDGE:
            u = v9.smootherstep((f - f0) / float(max(1, F_WEDGE - f0)))
            cx = 0.24 - 0.86 * u
            cy = 0.34 - 0.54 * u
            yaw = -20.0 * u
            jolt = 0.0
        else:
            dt = f - F_WEDGE
            cx, cy, yaw = -0.62, -0.20, -20.0
            jolt = 0.032 * math.sin(dt * 1.9) * math.exp(-dt * 0.35) if dt <= 10 else 0.0
        return cx, cy, yaw, jolt

    for f in range(f0, f1 + 1):
        cx, cy, yaw, jolt = _cannon_state(f)
        dbp.pose_61k_cannon(cannon, f, cx=cx, cy=cy, yaw_deg=yaw, wheel_travel_m=(cy - 0.34) * 1.2, jolt_z=jolt)

    ruts = dbp.build_progressive_mud_ruts("B3_MudRuts", y_top=3.0, y_bot=0.0,
                                          f_start=f0, f_end=f1, cannon_y_fn=lambda _ff: -0.5, n_segs=12)

    sc.frame_set(F_WEDGE)
    bpy.context.view_layer.update()
    wedge_pt = cannon["left_spade"].matrix_world.translation.copy()

    cliff_sparks = world_kit.make_spark_dust_burst(
        "B3_CliffWedgeSparks", origin=wedge_pt, f_start=F_WEDGE - 2, f_end=F_WEDGE + 22,
        kind="sparks_and_dust", count=18, direction=(0.75, -0.35, 0.85), seed=492, with_dust=True, dust_count=5,
    )
    cliff_chips = world_kit.make_spark_dust_burst(
        "B3_CliffRockChips", origin=wedge_pt + Vector((0.08, 0.0, 0.08)), f_start=F_WEDGE, f_end=F_WEDGE + 24,
        kind="dirt", count=12, direction=(0.65, -0.55, 0.90), seed=495, with_dust=False,
    )

    c_dien = cast_rig.build_v12_char(
        "B3_ToVinhDien", loc=dbp.road_pt(1.28, -1.24), uni_png_path=dien_png,
        scale=0.96, rot_z_deg=-68.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )
    c_c1 = cast_rig.build_v12_char(
        "B3_Comrade1", loc=dbp.road_pt(-1.35, -2.05), uni_png_path=comr_png,
        scale=0.95, rot_z_deg=55.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )
    c_c2 = cast_rig.build_v12_char(
        "B3_Comrade2", loc=dbp.road_pt(2.02, -2.80), uni_png_path=comr_png,
        scale=0.94, rot_z_deg=-35.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )

    cast_rig.schedule_face_transitions(
        c_dien, [(f0, "strain_grit"), (422, "pain_squeezed"), (532, "calm_resolve"), (F_PHAO_CUOI - 6, "soft_smile")],
        f_start=f0, f_end=f1, auto_blink_interval=105,
    )
    cast_rig.schedule_face_transitions(
        c_c1, [(f0, "worried"), (492, "shock"), (542, "sad")],
        f_start=f0, f_end=f1, auto_blink_interval=100,
    )
    cast_rig.schedule_face_transitions(
        c_c2, [(f0, "worried"), (548, "sad")],
        f_start=f0, f_end=f1, auto_blink_interval=110,
    )

    tree_brace_pt = dbp.road_pt(dbp.STUMP_XY[0] - 0.24, dbp.STUMP_XY[1], 0.14)
    dien_rest_pos = dbp.road_pt(0.88, -1.58)
    # Comrades positioned closely beside Tô Vĩnh Diện (`0.45m` natural hand reach, ZERO stretched arms!)
    c1_kneel_pos = dbp.road_pt( 0.22, -1.62)
    c2_kneel_pos = dbp.road_pt( 1.62, -1.78)

    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        cx, cy, yaw, _ = _cannon_state(f)
        out_g = cast_rig.grab_prop(cannon["outer_grip"], "both")

        if f <= F_WEDGE + 16:
            u = v9.smootherstep(v9.clamp01((f - f0) / float(max(1, F_WEDGE - f0))))
            g_mid = (out_g["hand_l_world"] + out_g["hand_r_world"]) * 0.5
            # Follow swinging outer trail cleanly (`g_mid.x + 0.54`) -> ZERO stretched arms!
            d_pos = dbp.road_pt(1.30, -1.24).lerp(dbp.road_pt(g_mid.x + 0.54, g_mid.y - 0.12), u)
            d_yaw = _face_yaw_rad(d_pos, (g_mid.x, g_mid.y - 0.65))
            foot_r_loc = (0.36, 0.22, 0.14)
            trem = 0.012 * math.sin(f * 2.4) if f < F_WEDGE else 0.0
            dp = {
                "hip_offset": (0.0, -0.04 * u, -0.15 - 0.04 * u + trem),
                "hip_rot": (0.30 + 0.06 * u, 0.08 * u, 0.0),
                "head_rot": (-0.12, 0.0, 0.16),
                "foot_l_local": (-0.18, -0.32, 0.02),
                "foot_r_local": foot_r_loc,
                "knee_pole_l": Vector((-0.20, -1.0, 0.25)),
                "knee_pole_r": Vector(( 0.24, -0.75, 0.35)),
                "shoe_pitch_r": -0.35,
                "elbow_pole_l": Vector((-0.68, 0.50, 0.28)),
                "elbow_pole_r": Vector(( 0.68, 0.50, 0.28)),
            }
            dp.update(out_g)
            _set_pose_sloped(c_dien, f, root_loc=d_pos, root_rot_z=d_yaw, **dp)
        else:
            u_s = v9.smootherstep(v9.clamp01((f - (F_WEDGE + 16)) / 22.0))
            d_pos = dbp.road_pt(-0.01, -2.19).lerp(dien_rest_pos, u_s)
            d_yaw = _face_yaw_rad(d_pos, (0.35, -4.60))
            br = 0.010 * math.sin(f * 0.11)
            dp = {
                "hip_offset": (0.0, 0.06, -0.28 + br),
                "hip_rot": (-0.14, 0.03, 0.0),
                "head_rot": (0.06 if f < F_PHAO_CUOI else -0.05, 0.04, -0.10 if f < F_PHAO_CUOI else 0.12),
                "hand_l_local": (-0.24, -0.18, 0.44 + br),
                "hand_r_local": ( 0.22, -0.22, 0.42 + br),
                "elbow_pole_l": Vector((-0.75, 0.35, 0.10)),
                "elbow_pole_r": Vector(( 0.75, 0.35, 0.10)),
                "foot_l_local": (-0.16, -0.42, 0.025),
                "foot_r_local": ( 0.16, -0.38, 0.025),
                "knee_pole_l": Vector((-0.14, -1.0, 0.38)),
                "knee_pole_r": Vector(( 0.14, -1.0, 0.38)),
            }
            _set_pose_sloped(c_dien, f, root_loc=d_pos, root_rot_z=d_yaw, **dp)

        if f < 516:
            c1_pos = dbp.road_pt(-1.35, -2.05)
            c1_yaw = _face_yaw_rad(c1_pos, (cx, cy - 0.6))
            c1p = cast_rig.pose_stand_idle(phase_rad=f * 0.14, lean=0.14)
        elif f < 546:
            uw = v9.smootherstep((f - 516) / 30.0)
            c1_pos = dbp.road_pt(-1.35, -2.05).lerp(c1_kneel_pos, uw)
            c1_yaw = _face_yaw_rad(c1_pos, (dien_rest_pos.x, dien_rest_pos.y - 0.8))
            c1p = cast_rig.pose_walk((f - 516) * 0.28, stride=0.18, lift=0.08, swing_arms=True)
        else:
            c1_pos = c1_kneel_pos
            c1_yaw = _face_yaw_rad(c1_pos, (dien_rest_pos.x, dien_rest_pos.y - 0.65))
            c1p = cast_rig.pose_kneel_work(lean_fwd=0.22, work_bob=0.006 * math.sin(f * 0.10))
            c1p["hand_l_world"] = dien_rest_pos + Vector((-0.30, -0.04, 0.56))
            c1p["hand_r_world"] = dien_rest_pos + Vector((-0.24, -0.18, 0.44))
            c1p["head_rot"] = (-0.06, 0.0, 0.0)
        _set_pose_sloped(c_c1, f, root_loc=c1_pos, root_rot_z=c1_yaw, **c1p)

        if f < 520:
            c2_pos = dbp.road_pt(2.02, -2.80)
            c2_yaw = _face_yaw_rad(c2_pos, dien_rest_pos)
            c2p = cast_rig.pose_stand_idle(phase_rad=f * 0.12)
            hl_pos = c2_pos + Vector((-0.30, 0.18, 0.96))
        elif f < 550:
            uw = v9.smootherstep((f - 520) / 30.0)
            c2_pos = dbp.road_pt(2.02, -2.80).lerp(c2_kneel_pos, uw)
            c2_yaw = _face_yaw_rad(c2_pos, (dien_rest_pos.x - 0.2, dien_rest_pos.y - 0.6))
            c2p = cast_rig.pose_walk((f - 520) * 0.26, stride=0.17, lift=0.08, swing_arms=False)
            hl_pos = c2_pos + Vector((-0.34, 0.22, 0.94))
        else:
            c2_pos = c2_kneel_pos
            c2_yaw = _face_yaw_rad(c2_pos, (dien_rest_pos.x - 0.25, dien_rest_pos.y - 0.65))
            c2p = cast_rig.pose_kneel_work(lean_fwd=0.18, work_bob=0.005 * math.sin(f * 0.09))
            hl_pos = dien_rest_pos + Vector((0.46, -0.18, 0.88 + 0.015 * math.sin(f * 0.08)))
        hand_lantern["root"].location = hl_pos
        hand_lantern["root"].keyframe_insert("location", frame=f)
        bpy.context.view_layer.update()
        lg = cast_rig.grab_prop(hand_lantern["lantern"], "left")
        c2p.update(lg)
        c2p["hand_r_local"] = (0.22, -0.18, 0.56)
        _set_pose_sloped(c_c2, f, root_loc=c2_pos, root_rot_z=c2_yaw, **c2p)

    # Balanced Beat 3 Camera (`3.9..5.6m` distance):
    # - `f454..f494`: Left-center elevated 3/4 view showing Tô Vĩnh Diện's face + Tree Stump brace + Left Trail slamming cliff wall + sparks!
    # - `f545..f645`: Wide-medium solemn lantern tribute showing all 3 faces, storm lantern & intact 61-K #510681 behind!
    cam = camera_spline.FlyingCameraSpline("B3_Cam", f_start=f0, f_end=f1, fps=30)
    cam.add_key(0.00, ( 0.30, -4.85, dbp.road_z(-4.85) + 1.60), ( 0.95, -1.12, dbp.road_z(-1.12) + 0.72), fov_deg=42.0)
    cam.add_key(1.65, ( 0.35, -5.65, dbp.road_z(-5.65) + 2.08), (-0.45, -1.15, dbp.road_z(-1.15) + 0.72), fov_deg=45.0)
    # `f492` cliff-wedge impact: frames BOTH the left trail slamming into rocky cliff sparks AND Tô Vĩnh Diện in full!
    cam.add_key(2.90, ( 0.25, -5.85, dbp.road_z(-5.85) + 2.18), (-0.65, -1.25, dbp.road_z(-1.25) + 0.70), fov_deg=46.0)
    # Solemn lantern-lit tribute (`f545..f645`)
    cam.add_key(4.65, ( 0.72, -5.55, dbp.road_z(-5.55) + 1.52), ( 0.72, -1.35, dbp.road_z(-1.35) + 0.92), fov_deg=44.0)
    cam.add_key(6.50, ( 0.76, -5.40, dbp.road_z(-5.40) + 1.46), ( 0.74, -1.30, dbp.road_z(-1.30) + 0.94), fov_deg=43.0)
    cam.add_key((f1 - f0) / 30.0, ( 0.85, -5.50, dbp.road_z(-5.50) + 1.52), ( 0.65, -1.05, dbp.road_z(-1.05) + 0.98), fov_deg=44.0)
    cam.add_impact_kick(F_WEDGE, amp_xy=0.032, amp_z=0.026, roll_deg=0.9, duration=7)
    cam.bake(sc)

    fg_list = [cannon["root"], world["stump"], lan_pole["root"], hand_lantern["root"], cliff_sparks, cliff_chips]
    mg_list = [world["road"], world["cliff"], ruts] + world["logs"]
    bg_list = world["boulders"] + world["bananas"] + world["ridges"]
    return sc, [c_dien, c_c1, c_c2], cam, world, cannon, fg_list, mg_list, bg_list, f0, f1


BUILDERS = {
    "b1": build_beat_b1,
    "b2": build_beat_b2,
    "b3": build_beat_b3,
}

CHECK_FRAMES = {
    "b1": [18, 112, 162],     # High slope haul | Tô Vĩnh Diện gripping outer trail | Exact winch cable snap `phựt!`
    "b2": [212, 294, 386],    # Low wheel rush & mud ruts | Battle cry "Thà hy sinh!" | Outer trail + Tree stump brace!
    "b3": [454, 494, 608],    # Heaving outer trail | Cliff wedge sparks & halt | Quiet lantern "Pháo có việc gì không?"
}


# =============================================================================
# 360° TURNAROUND & 61-K CLOSE-UP VERIFICATION
# =============================================================================

def run_turnaround_check():
    import bpy
    from mathutils import Vector
    import dbp_scratch_world as dbp
    from pvm_engine import cast_rig, light_cel

    out_dir = LAY.raw_dir / "turnaround"
    out_dir.mkdir(parents=True, exist_ok=True)
    dien_png, _, shield_png = _ensure_textures()

    sc = _configure_render_scene(540, 540, samples=16, fast_oidn=True)
    lstate = light_cel.setup_v12_lighting("day_crisp", with_cloud_gobo=False, f_start=0, f_end=10)

    bpy.ops.mesh.primitive_plane_add(size=18.0, location=(0, 0, 0))
    fl = bpy.context.active_object
    fl.data.materials.append(dbp.make_wet_mud_road_mat("Turn_Floor"))

    ch = cast_rig.build_v12_char(
        "Turn_Dien", loc=(0, 0, 0), uni_png_path=dien_png,
        scale=1.0, rot_z_deg=0.0, helmet_style="pith_vn", light_state=lstate,
        shoe_col=(0.05, 0.045, 0.045), use_360_uv=True,
    )
    cast_rig.schedule_face_transitions(ch, [(0, "determined")], f_start=0, f_end=10)
    dp = cast_rig.pose_stand_idle(0.0)
    cast_rig.set_v12_pose(ch, 0, root_loc=(0, 0, 0), root_rot_z=0.0, **dp)

    cam_d = bpy.data.cameras.new("TurnCam")
    cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36.0; cam_d.lens = 42.0
    cam = bpy.data.objects.new("TurnCam", cam_d)
    bpy.context.collection.objects.link(cam)
    sc.camera = cam
    sc.frame_set(0)

    def _aim(pos, tgt):
        cam.location = Vector(pos)
        cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler('XYZ')

    for tag, deg in (("000_front", 0), ("090_side", 90), ("180_back", 180), ("270_side", 270)):
        rad = math.radians(deg)
        _aim((3.35 * math.sin(rad), -3.35 * math.cos(rad), 1.12), (0.0, 0.0, 0.96))
        sc.render.filepath = str(out_dir / f"dien_{tag}.png")
        bpy.ops.render.render(write_still=True)

    for o in [ch["root"]] + list(ch["root"].children_recursive):
        o.hide_render = True
    cannon = dbp.build_61k_cannon_3d("Turn_61K", shield_png_path=shield_png, light_state=lstate)
    cannon["root"].location = (0.0, 0.0, 0.0)

    _aim((2.55, -3.55, 1.55), (0.0, -0.35, 0.92))
    sc.render.filepath = str(out_dir / "cannon_rear34.png")
    bpy.ops.render.render(write_still=True)

    _aim((4.25, 0.55, 1.35), (0.0, 0.35, 1.05))
    sc.render.filepath = str(out_dir / "cannon_side.png")
    bpy.ops.render.render(write_still=True)
    print(f"[TURNAROUND OK] Saved 6 inspection frames -> {out_dir}")


# =============================================================================
# PHASE 1: FULL 9-GATE AUDIT (`G1..G9`) + 9 KEY CHECK-FRAMES
# =============================================================================

def run_phase1_check():
    import bpy
    LAY.ensure_dirs()
    all_reports = {}
    t_start = time.time()

    run_turnaround_check()

    for bid in ("b1", "b2", "b3"):
        print(f"\n=== [PHASE 1 CHECK] Building & auditing {bid} ===")
        sc, chars, cam, world, cannon, fg_list, mg_list, bg_list, f0, f1 = BUILDERS[bid](w=540, h=960, samples=16, fast_oidn=True)
        rep = gates_check.run_all_scene_gates(
            sc, cam.cam, cam, chars,
            fg_list, mg_list, bg_list,
            terrain_obj=world["road"], is_outdoor=True,
            check_frames=CHECK_FRAMES[bid], cut_frames=[], label=f"DBP_{bid}",
        )
        all_reports[bid] = rep
        print(f"  [{bid}] Gates: {rep['passed']}/{rep['total']} PASS (ok={rep['ok']})")
        for gname, giss in rep["gates"].items():
            mark = "PASS" if not giss else "FAIL"
            print(f"    - {gname:<20} {mark}  {giss}")

        for kf in CHECK_FRAMES[bid]:
            sc.frame_set(kf)
            out_png = LAY.raw_dir / f"{bid}_f{kf:04d}.png"
            sc.render.filepath = str(out_png)
            t0 = time.time()
            bpy.ops.render.render(write_still=True)
            print(f"    [CHK] {out_png.name} rendered in {time.time() - t0:.2f}s")

    schema.save_json(LAY.gates_report, {
        "project": LAY.slug,
        "engine": "PVM Studio Engine V13.1",
        "elapsed_s": round(time.time() - t_start, 2),
        "beats": all_reports,
        "all_passed": all(r["ok"] for r in all_reports.values()),
    })
    print(f"\n[PHASE 1 COMPLETE] Saved gates report -> {LAY.gates_report}")


def compose_check_sheets():
    from PIL import Image, ImageDraw, ImageFont

    def _font(sz):
        for fp in (r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"):
            if Path(fp).is_file():
                try:
                    return ImageFont.truetype(fp, sz)
                except Exception:
                    pass
        return ImageFont.load_default()

    # 1. Turnaround Sheet
    t_dir = LAY.raw_dir / "turnaround"
    t_items = [
        ("dien_000_front.png", "Tô Vĩnh Diện 0° (Áo Trần Thủ + Mũ Cối)"),
        ("dien_090_side.png",  "Tô Vĩnh Diện 90° (Hông + Dép Cao Su)"),
        ("dien_180_back.png",  "Tô Vĩnh Diện 180° (Ba Lô Con Cóc)"),
        ("dien_270_side.png",  "Tô Vĩnh Diện 270° (Quay 360° Không Lỗi)"),
        ("cannon_rear34.png",  "Pháo 37mm 61-K #510681 (2 Cửa Ngắm)"),
        ("cannon_side.png",    "Pháo 37mm 61-K (Nòng Dài + 2 Càng)"),
    ]
    tw, th = 420, 420
    t_sheet = Image.new("RGB", (tw * 3 + 40, th * 2 + 120), (14, 16, 22))
    dr = ImageDraw.Draw(t_sheet)
    dr.text((20, 14), "V13.1 ASSET AUDIT: 360° TÔ VĨNH DIỆN & PHÁO CAO XẠ 37mm 61-K #510681", fill=(255, 212, 59), font=_font(24))
    for idx, (fn, lbl) in enumerate(t_items):
        p = t_dir / fn
        if not p.is_file():
            continue
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        r, c = divmod(idx, 3)
        x0, y0 = 10 + c * (tw + 10), 62 + r * (th + 26)
        t_sheet.paste(im, (x0, y0))
        dr.rectangle([x0, y0 + th - 30, x0 + tw, y0 + th], fill=(10, 12, 18))
        dr.text((x0 + 8, y0 + th - 25), lbl, fill=(242, 245, 250), font=_font(16))
    t_sheet.save(str(TURNAROUND_SHEET_OUT), quality=92)
    print(f"[SHEET] Saved turnaround sheet -> {TURNAROUND_SHEET_OUT}")

    # 2. 9-Frame Beat Check Sheet + Gate Badge
    rep = schema.load_json(LAY.gates_report, {})
    beats = rep.get("beats", {})
    tot_p = sum(b.get("passed", 0) for b in beats.values())
    tot_n = sum(b.get("total", 0) for b in beats.values())

    b_items = [
        ("b1_f0018.png", "B1 f0018 | Dốc Chuối 15° & Kéo Pháo 61-K"),
        ("b1_f0112.png", "B1 f0112 | Tô Vĩnh Diện Ghì Càng Ngoài"),
        ("b1_f0162.png", "B1 f0162 | PHỰT! Dây Tời Đứt Đôi + Shock"),
        ("b2_f0212.png", "B2 f0212 | Góc Thấp Bánh Pháo & Rãnh Bùn"),
        ("b2_f0294.png", "B2 f0294 | Hét 'Thà Hy Sinh Bảo Vệ Pháo!'"),
        ("b2_f0386.png", "B2 f0386 | Chuyển Càng Ngoài Đạp Gốc Cây"),
        ("b3_f0454.png", "B3 f0454 | Dồn Sức Đẩy Càng Đâm Vách Núi"),
        ("b3_f0494.png", "B3 f0494 | KHỰNG LẠI! Tia Lửa & Đá Vách Núi"),
        ("b3_f0608.png", "B3 f0608 | Đèn Bão 'Pháo Có Việc Gì Không?'"),
    ]
    cw, ch_h = 360, 640
    sheet = Image.new("RGB", (cw * 3 + 40, ch_h * 3 + 150), (14, 16, 22))
    dr2 = ImageDraw.Draw(sheet)
    col_t = (92, 230, 145) if (tot_p == tot_n and tot_n > 0) else (255, 212, 59)
    dr2.text((20, 14), f"V13.1 PHASE 1 CHECK ({tot_p}/{tot_n} GATES PASS) — TÔ VĨNH DIỆN (DỐC CHUỐI · 61-K #510681)", fill=col_t, font=_font(21))
    for idx, (fn, lbl) in enumerate(b_items):
        p = LAY.raw_dir / fn
        if not p.is_file():
            continue
        im = Image.open(p).convert("RGB").resize((cw, ch_h), Image.Resampling.LANCZOS)
        r, c = divmod(idx, 3)
        x0, y0 = 10 + c * (cw + 10), 58 + r * (ch_h + 28)
        sheet.paste(im, (x0, y0))
        dr2.rectangle([x0, y0 + ch_h - 30, x0 + cw, y0 + ch_h], fill=(10, 12, 18))
        dr2.text((x0 + 8, y0 + ch_h - 24), lbl, fill=(242, 245, 250), font=_font(15))
    sheet.save(str(CHECK_SHEET_OUT), quality=92)
    print(f"[SHEET] Saved 9-frame beat check sheet -> {CHECK_SHEET_OUT} | Gates={tot_p}/{tot_n}")


# =============================================================================
# PHASE 2: RESUMABLE FULL HD (`1080x1920 @ 30fps`) BEAT RENDER + MASTER MUX
# =============================================================================

def render_beat_frames(bid: str, res_w: int = 1080, samples: int = 12):
    import bpy
    res_h = int(round(res_w * 16 / 9))
    fdir = FRAMES_ROOT / f"{bid}_{res_w}p"
    fdir.mkdir(parents=True, exist_ok=True)
    sc, _, _, _, _, _, _, _, f0, f1 = BUILDERS[bid](w=res_w, h=res_h, samples=samples, fast_oidn=True)
    total = f1 - f0 + 1
    done_skip = 0
    t_run = time.time()
    print(f"\n=== [RENDER {bid}] {res_w}x{res_h} @ {samples}spp | frames {f0}..{f1} ({total}f) -> {fdir} ===")
    for idx, f in enumerate(range(f0, f1 + 1), start=1):
        out_png = fdir / f"f{f:04d}.png"
        if out_png.is_file() and out_png.stat().st_size > 12000:
            done_skip += 1
            continue
        sc.frame_set(f)
        sc.render.filepath = str(out_png)
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        dt = time.time() - t0
        if idx % 15 == 0 or idx == total or idx <= 3:
            print(f"  [{bid}] {idx:03d}/{total} f{f:04d} ({dt:.2f}s/f | elapsed {time.time()-t_run:.1f}s)", flush=True)
    print(f"[RENDER {bid} DONE] skipped={done_skip}, total={total}, wall={time.time()-t_run:.1f}s")


def master_final_mp4(res_w: int = 1080):
    CLIPS_ROOT.mkdir(parents=True, exist_ok=True)
    LAY.out_dir.mkdir(parents=True, exist_ok=True)
    sdata = schema.load_json(LAY.shots_json, {})
    shots = sdata["shots"]
    clip_specs = []
    for s in shots:
        bid = s["id"]
        f0 = int(s["f_start"])
        f1 = int(s["f_end"]) + int(s.get("transition_frames", 0))
        fdir = FRAMES_ROOT / f"{bid}_{res_w}p"
        clip = CLIPS_ROOT / f"{bid}_{res_w}p.mp4"
        n_frames = f1 - f0 + 1
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-framerate", "30", "-start_number", str(f0),
            "-i", str(fdir / "f%04d.png"),
            "-frames:v", str(n_frames),
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
            str(clip),
        ]
        subprocess.run(cmd, check=True)
        clip_specs.append({
            "path": clip,
            "transition_out": s.get("transition_out", "dissolve"),
            "transition_frames": int(s.get("transition_frames", 6)),
        })
        print(f"[CLIP] {bid}: {n_frames}f -> {clip} ({audio_engine.probe_duration(clip):.3f}s)")

    stitched = CLIPS_ROOT / f"stitched_{res_w}p.mp4"
    audio_engine.stitch_shots_with_dissolves(clip_specs, stitched, fps=30)
    master_wav = LAY.out_dir / "master_mix.wav"

    clean_mp4 = LAY.out_dir / "v13_dbp_demo_fhd_clean.mp4"
    final_mp4 = LAY.out_dir / "v13_dbp_demo_fhd_final.mp4"
    audio_engine.mux_final_mp4(stitched, master_wav, clean_mp4, captions_ass=None)
    audio_engine.mux_final_mp4(stitched, master_wav, final_mp4, captions_ass=LAY.captions_ass)
    import shutil
    shutil.copy2(final_mp4, LAY.final_mp4)
    print(f"\n[MASTER OK] Clean -> {clean_mp4} ({clean_mp4.stat().st_size/1e6:.2f} MB)")
    print(f"[MASTER OK] Final -> {final_mp4} ({final_mp4.stat().st_size/1e6:.2f} MB)")


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    if "--prep-textures" in argv:
        p1, p2, p3 = _ensure_textures()
        print(f"[TEXTURES OK] {p1.name}, {p2.name}, {p3.name}")
    elif "--check" in argv:
        run_phase1_check()
    elif "--compose-check" in argv:
        compose_check_sheets()
    elif "--render" in argv:
        bi = argv.index("--render") + 1
        bid = argv[bi]
        res_w = int(argv[argv.index("--res") + 1]) if "--res" in argv else 1080
        spp = int(argv[argv.index("--spp") + 1]) if "--spp" in argv else 12
        render_beat_frames(bid, res_w=res_w, samples=spp)
    elif "--master" in argv:
        res_w = int(argv[argv.index("--res") + 1]) if "--res" in argv else 1080
        master_final_mp4(res_w=res_w)
    else:
        print("Specify --prep-textures | --check | --compose-check | --render b1|b2|b3 [--res 1080] | --master")


if __name__ == "__main__":
    main()

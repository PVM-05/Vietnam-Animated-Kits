"""PVM V13.1 Visual Proof: True 360° Turnaround Clothing + Clean Single Shoes + 3D Forward Walk +
Anatomical 1-Knee Kneel & Front-Facing 3D Concrete Saw Grip!

Directly verifies ALL 5 user-reported fixes 1:1 in a single 4x5 contact sheet:
  - Row 1: Plaid Vest Guy 360° Turnaround (`0°, 45°, 90°, 135°, 180°`) -> front tie/buttons -> side -> back cinch buckle!
  - Row 2: Hi-Vis Worker 360° Turnaround (`0°, 45°, 90°, 135°, 180°`) -> front zipper -> side -> back safety X-straps!
  - Row 3: 3D Forward Walk Cycle (4 stride phases, ZERO X-crossing legs!) + Foot/Shoe Close-Up (ZERO double-foot!)
  - Row 4: Standing Idle + Front-Facing Kneel 3D Saw Grip (3/4, Side, Close-Up Hands & Back Knee!)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent
CODE_DIR = ENGINE_DIR.parent
MOVIE_DIR = CODE_DIR / "v6_full_movie"
for _p in (str(CODE_DIR), str(MOVIE_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from pvm_engine import gates_check, schema

BRAIN_DIR = Path(r"C:\Users\ADMIN\.gemini\antigravity\brain\8c3050a8-bfa8-42d2-b8e9-a64df75d29e1")
OUT_SHEET = BRAIN_DIR / "v13_1_rig_360_fix_sheet.jpg"


def render_proof():
    import bpy
    from mathutils import Vector
    import v6_core as v6
    from pvm_engine import camera_spline, cast_rig, light_cel, scratch_world

    lay = schema.init_project_manifests("v13_1_rig_proof", "PVM V13.1 360 & Skeleton Proof")
    tdir = lay.root / "textures"
    tdir.mkdir(parents=True, exist_ok=True)
    # Always regenerate fresh 1024x512 360° cylindrical clothing PNGs!
    plaid_png = scratch_world.generate_wrapped_clothing_png("plaid_vest_tie", tdir / "v13_plaid_vest.png")
    hivis_png = scratch_world.generate_wrapped_clothing_png("hivis_worker",   tdir / "v13_hivis_worker.png")

    sc = light_cel.setup_v12_cycles_rtx(None, w=420, h=560, samples=14, motion_blur=False)
    sc.frame_start = 0; sc.frame_end = 25
    lstate = light_cel.setup_v12_lighting("day_crisp", with_cloud_gobo=False)

    # Clean studio asphalt ground + pale sky backdrop
    m_gnd = scratch_world.make_asphalt_road_mat("V131_StudioRoad", road_width=8.0, haze_col=(0.82, 0.90, 0.98))
    bpy.ops.mesh.primitive_plane_add(size=18.0, location=(0.0, 0.0, 0.0))
    bpy.context.active_object.data.materials.append(m_gnd)
    bg_m = v6.a.make_emis_mat("V131_StudioSky", (0.80, 0.90, 0.98), strength=0.92)
    bpy.ops.mesh.primitive_plane_add(size=24.0, location=(0.0, 5.5, 4.0), rotation=(math.radians(90), 0, 0))
    bg = bpy.context.active_object; bg.data.materials.append(bg_m); bg.visible_shadow = False

    # === STAGE 1 (x = 0): Plaid Guy 360° Turnaround (f0..f4 -> 0°, 45°, 90°, 135°, 180°) ===
    c_plaid = cast_rig.build_v12_char(
        "Turn_Plaid", loc=(0.0, 0.0, 0.0), uni_png_path=plaid_png,
        rot_z_deg=0.0, helmet_style="cap_striped", with_mustache=True, light_state=lstate,
    )
    cast_rig.schedule_face_transitions(c_plaid, [(0, "soft_smile")], f_start=0, f_end=20, auto_blink_interval=0)
    angles = (0.0, 45.0, 90.0, 135.0, 180.0)
    for fi, ang in enumerate(angles):
        p = cast_rig.pose_stand_idle(0.0)
        p["root_rot_z"] = math.radians(ang)
        cast_rig.set_v12_pose(c_plaid, fi, **p, expected_ground_z=0.0)

    # === STAGE 2 (x = 4.5): Hi-Vis Worker 360° Turnaround (f5..f9 -> 0°, 45°, 90°, 135°, 180°) ===
    c_work = cast_rig.build_v12_char(
        "Turn_Worker", loc=(4.5, 0.0, 0.0), uni_png_path=hivis_png,
        rot_z_deg=0.0, helmet_style="hard_hat", light_state=lstate,
    )
    cast_rig.schedule_face_transitions(c_work, [(0, "determined")], f_start=0, f_end=20, auto_blink_interval=0)
    for idx, ang in enumerate(angles):
        p = cast_rig.pose_stand_idle(0.0)
        p["root_rot_z"] = math.radians(ang)
        cast_rig.set_v12_pose(c_work, 5 + idx, **p, expected_ground_z=0.0)

    # === STAGE 3 (x = 9.0): True 3D Forward Walk Cycle (f10..f13) + Foot Close-Up (f14) ===
    c_walk = cast_rig.build_v12_char(
        "Walk_Worker", loc=(9.0, 0.0, 0.0), uni_png_path=hivis_png,
        rot_z_deg=35.0, helmet_style="hard_hat", light_state=lstate,
    )
    cast_rig.schedule_face_transitions(c_walk, [(0, "soft_smile")], f_start=0, f_end=20, auto_blink_interval=0)
    for idx, ph in enumerate((0.0, math.pi * 0.5, math.pi, math.pi * 1.5)):
        pw = cast_rig.pose_walk(ph, stride=0.22, lift=0.12)
        pw["root_rot_z"] = math.radians(38.0)  # 3/4 view so forward stride & opposite arm swing read clearly!
        cast_rig.set_v12_pose(c_walk, 10 + idx, **pw, expected_ground_z=0.0)
    # f14: standing foot close-up
    cast_rig.set_v12_pose(c_walk, 14, **cast_rig.pose_stand_idle(0.0), root_rot_z=math.radians(32.0), expected_ground_z=0.0)

    # === STAGE 4 (x = 14.0): Proper Front-Facing 1-Knee Kneel + 3D Concrete Saw Grip (f15..f19) ===
    # Saw placed directly IN FRONT of kneeling worker (`rot_z = 0°` -> saw at `(14.0, -0.46, 0.14)`!)
    # Saw `rot_deg=(0,0,-120)` puts blade forward-left, black arch top handle on worker's LEFT, orange rear trigger on RIGHT!
    saw = scratch_world.build_concrete_saw_3d(
        "Kneel_Saw", loc=(13.94, -0.48, 0.14), rot_deg=(0, 0, -145),
        f_start=15, f_end=19, light_state=lstate, spin_deg_per_frame=35.0,
    )
    c_kneel = cast_rig.build_v12_char(
        "Kneel_Worker", loc=(14.0, 0.02, 0.0), uni_png_path=hivis_png,
        rot_z_deg=0.0, helmet_style="hard_hat", light_state=lstate,
    )
    cast_rig.schedule_face_transitions(c_kneel, [(0, "determined")], f_start=0, f_end=20, auto_blink_interval=0)
    bpy.context.view_layer.update()
    grips = cast_rig.grab_prop(saw["root"], hand="both")
    for fi in range(15, 20):
        pk = cast_rig.pose_kneel_work(lean_fwd=0.38, work_bob=0.0)
        pk["root_rot_z"] = math.radians(0.0)
        pk.update(grips)
        cast_rig.set_v12_pose(c_kneel, fi, **pk, expected_ground_z=0.0)

    # Direct per-frame camera placement for crisp studio inspection
    cd = bpy.data.cameras.new("V131_ProofCam")
    cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36.0; cd.lens = 42.0
    cam = bpy.data.objects.new("V131_ProofCam", cd)
    bpy.context.collection.objects.link(cam); sc.camera = cam

    def _aim(f, pos, tgt, lens=42.0):
        cam.location = Vector(pos)
        cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler('XYZ')
        cam.data.lens = lens
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
        cam.data.keyframe_insert("lens", frame=f)

    # Row 1: Plaid 360° (f0..f4)
    for fi in range(0, 5):
        _aim(fi, (0.0, -3.10, 1.05), (0.0, 0.0, 0.96), 44.0)
    # Row 2: Worker 360° (f5..f9)
    for fi in range(5, 10):
        _aim(fi, (4.5, -3.10, 1.05), (4.5, 0.0, 0.96), 44.0)
    # Row 3: Walk cycle (f10..f13) + Foot close-up (f14)
    for fi in range(10, 14):
        _aim(fi, (9.0, -3.20, 1.02), (9.0, 0.0, 0.94), 44.0)
    _aim(14, (9.35, -1.05, 0.32), (9.0, -0.02, 0.14), 50.0)
    # Row 4: Kneel Saw Grip from 5 inspection angles (Front-3/4 L, Side L, Side R, Hands Close-Up, Back Knee Close-Up!)
    _aim(15, (12.45, -2.25, 0.98), (13.95, -0.18, 0.72), 42.0)  # Front-Left 3/4
    _aim(16, (15.55, -2.15, 0.98), (13.98, -0.18, 0.72), 42.0)  # Front-Right 3/4
    _aim(17, (11.85, -0.15, 0.85), (14.00, -0.15, 0.68), 42.0)  # Pure Side Profile (proves 90° kneel & back knee!)
    _aim(18, (13.05, -1.55, 0.78), (13.96, -0.40, 0.56), 48.0)  # Close-up BOTH hands on 3D saw handles!
    _aim(19, (15.65,  0.45, 0.52), (14.05,  0.12, 0.28), 46.0)  # Back-Right knee & foot grounding check!

    fdict = {i: (f"p_{i:02d}", "day") for i in range(20)}
    v6.render_frames_batch(sc, fdict, str(lay.raw_dir), str(lay.check_dir))
    print("V131_PROOF_RENDER_DONE")


def compose():
    lay = schema.ProjectLayout("v13_1_rig_proof")
    labels = [
        "Plaid 0° (Front Tie)", "Plaid 45°", "Plaid 90° (Side)", "Plaid 135°", "Plaid 180° (Back Buckle)",
        "Worker 0° (Front Zip)", "Worker 45°", "Worker 90° (Side)", "Worker 135°", "Worker 180° (Back X-Strap)",
        "Walk 1 (L Forward)", "Walk 2 (Passing)", "Walk 3 (R Forward)", "Walk 4 (Passing)", "Single Sleek Shoe Close-Up",
        "Kneel Saw (3/4 Left)", "Kneel Saw (3/4 Right)", "Kneel Saw (Side 90°)", "Hands Grip Close-Up", "Back Knee & Boot Check",
    ]
    tiles = [(lay.raw_dir / f"raw_p_{i:02d}.png", labels[i]) for i in range(20)]
    gates_check.compose_contact_sheet(tiles, OUT_SHEET, cols=5, tile_w=280, tile_h=374)
    print(f"V131_PROOF_SHEET_OK: {OUT_SHEET}")


if __name__ == "__main__":
    if "--compose" in sys.argv:
        compose()
    else:
        render_proof()

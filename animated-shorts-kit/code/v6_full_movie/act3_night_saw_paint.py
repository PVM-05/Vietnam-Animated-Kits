"""ACT 3 V8.4 STUDIO CINEMA (f0500-f0699, 16.7s-23.3s):
Midnight Full-Moon Practical Oil Lantern + 3 Real-Lit V7 Soldiers Reciprocating Two-Man H-Frame Saw ->
Painting Identical Bark Crack Close-Up (rich cratered night No Man's Land backdrop!) -> Pan to Felled Real Tree.
- Zero-Grain Cycles RTX OIDN (NO giant sky volume mist box -> 0% grain!)
- Full V8.1 Dense Set Dressing ported cleanly (flooded moonlit crater, 4 chevaux-de-frise, telegraph line, 8 dead stumps,
  slatted duckboard, CC0 bark debris, 55 sparkling sawdust chips, Poly Haven Lantern_01!)
Keyframes audited at 1080p: 07_night_saw (f0528), 08_paint_crack (f0620).
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\v6_full_movie")
import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8
import v8_smart_director as sd


def build_act3(w=1080, h=1920, samples=32, motion_blur=True):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 500
    sc.frame_end = 699

    v6.setup_v6_world("night_lantern")
    v6.add_sun("V84_MoonSaw", rot_deg=(48, 22, -32), energy=1.48, col_rgb=(0.56, 0.70, 1.0), angle_deg=5.0)
    # High full moon visible in wide shot (f0528), out of painter's helmet collision zone in CU (f0620)!
    moon_o = v6.add_full_moon("V84_SawMoon", loc=(-4.9, 24.0, 10.2), radius=1.16)
    for mc in moon_o.children:
        if "Halo" in mc.name and mc.data.materials:
            for nd in mc.data.materials[0].node_tree.nodes:
                if nd.type == 'MATH' and nd.operation == 'MULTIPLY':
                    nd.inputs[1].default_value = 0.20

    # Distant storm cloud bank adding lush volumetric depth WITHOUT noisy Cycles volume box!
    bg_cloud = v6.make_storm_cloud_bank("V84_SawStormClouds", loc=(0.5, 16.5, 3.2), seed=1918)

    # V8.4 ZERO-FIREFLY WET NIGHT MUD (smooth medium ripples, NO high-frequency sandy grain!)
    mud_m = v6.make_v84_wet_mud_mat("V84_SawWetMud", base_col=(0.088, 0.082, 0.112), rough=0.34, coat=0.32, bump_str=0.065)

    # REAL DISPLACED CRATERED NO MAN'S LAND TERRAIN + FLOODED MOONLIT WATER TRENCH ON LEFT! (V8.1 Verified!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_SawCraterTerrain", mat=mud_m, size_x=64.0, size_y=64.0, center=(0.0, 8.0),
        flat_zone_xy=(-2.2, 2.2, -3.5, 2.6),
        craters=[(-3.6, 5.2, 2.8, 0.55), (4.2, 6.2, 3.0, 0.60), (-6.2, 11.5, 3.8, 0.78),
                 (5.8, 12.0, 4.2, 0.85), (0.8, 14.5, 3.6, 0.70), (-1.5, 9.2, 2.6, 0.48)],
        ridge_y=11.0, ridge_amp=1.45, seed=1918
    )
    water_m = bpy.data.materials.new("V84_MoonCraterWater")
    water_m.use_nodes = True; nt_w = water_m.node_tree; nt_w.nodes.clear()
    ow_m = nt_w.nodes.new("ShaderNodeOutputMaterial"); bw_m = nt_w.nodes.new("ShaderNodeBsdfPrincipled")
    bw_m.inputs["Base Color"].default_value = (0.14, 0.18, 0.28, 1.0)
    bw_m.inputs["Roughness"].default_value = 0.08; bw_m.inputs["Metallic"].default_value = 0.25
    if "Emission Color" in bw_m.inputs:
        bw_m.inputs["Emission Color"].default_value = (0.44, 0.54, 0.76, 1.0); bw_m.inputs["Emission Strength"].default_value = 0.24
    nt_w.links.new(bw_m.outputs["BSDF"], ow_m.inputs["Surface"])
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-3.6, 5.2, -0.08))
    w_crater = bpy.context.active_object; w_crater.name = "V84_FloodedCraterWater"
    w_crater.scale = (5.6, 4.2, 1.0); w_crater.data.materials.append(water_m)

    # DENSE MULTI-LAYER NO MAN'S LAND HORIZON (visible in BOTH f0528 wide & f0620 painter close-up!)
    stake_m = v6.make_hazed_matte("V84_BgStake", (0.14, 0.12, 0.15), rough=0.86, haze_col=(0.24, 0.28, 0.42), start_m=5, end_m=24, haze_amt=0.42)
    bag_bg = v6.make_pbr_linen_sandbag_mat("V84_SawBgBags", tint=(0.46, 0.38, 0.28), haze_col=(0.24, 0.28, 0.42), haze_amt=0.45)

    x1 = v8.make_chevaux_de_frise("V84_SawXBar1", loc=(-4.2, 7.6, 0.0), length=2.4, rot_z_deg=14, wood_mat=stake_m)
    x2 = v8.make_chevaux_de_frise("V84_SawXBar2", loc=(-1.6, 8.8, 0.0), length=2.2, rot_z_deg=-8, wood_mat=stake_m)
    x3 = v8.make_chevaux_de_frise("V84_SawXBar3", loc=(2.4, 7.2, 0.0), length=2.4, rot_z_deg=-16, wood_mat=stake_m)
    x4 = v8.make_chevaux_de_frise("V84_SawXBar4", loc=(4.8, 8.5, 0.0), length=2.4, rot_z_deg=12, wood_mat=stake_m)
    w1 = v6.make_concertina_barbed_wire("V84_NightWireL", loc=(-3.4, 8.2, 0.0), length=5.2, n_coils=16, radius=0.35)
    w2 = v6.make_concertina_barbed_wire("V84_NightWireR", loc=(3.6, 8.0, 0.0), length=5.2, n_coils=16, radius=0.35)
    # Closer left barbed wire line clearly legible behind painter's shoulder at f0620!
    w_paint = v6.make_concertina_barbed_wire("V84_PaintBgWire", loc=(-2.2, 4.4, 0.0), length=4.0, n_coils=12, radius=0.30)
    t_line = v8.make_telegraph_line("V84_SawTelegraph", pts=[(-6.2, 12.2), (-2.2, 13.0), (2.4, 11.8), (6.5, 12.8)],
                                    height=3.6, wood_mat=stake_m, wire_mat=v6.get_limb_ink_mat())
    parapet_bg = v6.make_highpoly_sandbag_wall("V84_SawBgTrench", loc=(-4.6, 10.5, 0.0), cols_range=range(-3, 4),
                                               rows_count=3, bag_mat=bag_bg, step_x=0.58, step_z=0.175, jitter_seed=1916, subsurf_lvl=1)
    rng_t = random.Random(1916)
    stumps = []
    for si, sx in enumerate((-5.8, -3.2, -1.8, 1.9, 3.1, 4.5, 5.9, 7.2)):
        sy = rng_t.uniform(11.5, 16.5); sh = rng_t.uniform(1.1, 2.6)
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.16, radius2=0.06, depth=sh, location=(sx, sy, sh * 0.45))
        st = bpy.context.active_object; st.name = f"V84_DeadStump_{si}"
        st.rotation_euler = Euler((rng_t.uniform(-0.1, 0.1), rng_t.uniform(-0.15, 0.15), 0), 'XYZ')
        st.data.materials.append(stake_m); stumps.append(st)

    # Flush bottom-right slatted wooden duckboard + CC0 bark debris + 55 sparkling sawdust chips!
    duck_wood = v6.make_pbr_planks_mat("V84_SawDuckWood", tint=(0.46, 0.30, 0.16))
    duck = v6.make_slatted_duckboard("V84_SawDuckboard", loc=(1.55, -1.18, 0.0), rot_z_deg=6, length=1.85, width=0.84, num_slats=10, wood_mat=duck_wood)
    debris = v7.load_v7_asset("bark_debris_01", "V84_SawBarkDebris", loc=(-0.10, -0.05, 0.0), rot_deg=(0, 0, 18), target_max_dim=1.25)
    sawdust_m = v6.a.make_matte_mat("V84_Sawdust", (0.86, 0.66, 0.34), (0.48, 0.32, 0.14), rough=0.72)
    sawdust = v8.scatter_ground_debris("V84_SparklingSawdust", center=(0.0, 0.12), radius_xy=(1.15, 0.55), count=55,
                                       size_range=(0.012, 0.032), mat=sawdust_m, seed=1918)

    # Hero 144-segment braided tree + painted vertical crack seam (f0620) + felled real tree on right (f0652..f0699)
    bark_m = v6.make_pbr_bark_mat("V84_NightSawBark", tint=(0.76, 0.60, 0.42))
    tree = v6.make_v5_braided_tree("V84_NightHeroTree", bark_m, loc=(0.0, 0.90, -0.04), height=4.85, v_notch=False)
    cd = bpy.data.curves.new("V84_PaintedBarkCrack", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.016
    sp = cd.splines.new('POLY')
    pts = [(-0.08, 0.35, 1.72), (-0.12, 0.36, 1.56), (-0.06, 0.35, 1.40), (-0.10, 0.36, 1.24), (-0.07, 0.35, 1.08)]
    sp.points.add(len(pts) - 1)
    for idx, pt in enumerate(pts): sp.points[idx].co = (*pt, 1.0)
    crk = bpy.data.objects.new("V84_PaintedCrack", cd); bpy.context.collection.objects.link(crk)
    crk.data.materials.append(v6.get_limb_ink_mat())
    v6.key_vis_tree(crk, 500, False); v6.key_vis_tree(crk, 606, True)

    felled = v6.make_v5_braided_tree("V84_FelledRealTree", bark_m, loc=(4.2, 1.4, 0.55), height=4.6, v_notch=False)
    felled.rotation_euler = Euler((0.0, 1.48, 0.32), 'XYZ')
    v6.key_vis_tree(felled, 500, False); v6.key_vis_tree(felled, 645, True)

    # Practical CC0 Poly Haven Lantern_01 + warm golden firelight pool!
    lan_pos = (-0.98, -0.06, 0.36)
    lan = v7.load_v7_asset("Lantern_01", "V84_HeldLantern", loc=lan_pos, rot_deg=(0, 0, 20), target_height=0.38)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.058, location=(lan_pos[0], lan_pos[1], lan_pos[2] + 0.15))
    lc = bpy.context.active_object; lc.visible_shadow = False; lc.data.materials.append(v6.a.make_emis_mat("V84_LanCore", (1.0, 0.80, 0.34), strength=24.0))
    lan_pt = v6.add_point_light("V84_HeldLanternPt", (lan_pos[0], lan_pos[1] - 0.06, lan_pos[2] + 0.17), energy=130.0, col_rgb=(1.0, 0.72, 0.30), radius=0.14)
    # Subtle warm up-lit lantern fill near painter's lantern for f0605..f0648 (no face washout!)
    paint_pt = v6.add_point_light("V84_PainterWarmPt", (-0.36, 0.04, 0.82), energy=0.0, col_rgb=(1.0, 0.70, 0.28), radius=0.20)
    for fi, en in [(600, 0.0), (605, 42.0), (646, 42.0), (650, 0.0)]:
        paint_pt.data.energy = en; paint_pt.data.keyframe_insert(data_path="energy", frame=fi)
    for fi, en in [(600, 130.0), (605, 25.0), (646, 25.0), (650, 90.0)]:
        lan_pt.data.energy = en; lan_pt.data.keyframe_insert(data_path="energy", frame=fi)

    # Reciprocating Two-Man H-Frame Saw (f0500..f0595!)
    saw = v6.make_v6_frame_saw("V84_FrameSaw", loc=(0.0, 0.22, 0.14))
    for fi in range(500, 588, 6):
        dx = 0.22 if ((fi // 6) % 2 == 0) else -0.22
        v6.key_loc(saw, fi, (dx, 0.22, 0.14))
    v6.key_vis_tree(saw, 500, True); v6.key_vis_tree(saw, 595, False)
    if lan:
        v6.key_vis_tree(lan, 500, True); v6.key_vis_tree(lan, 604, False)
    v6.key_vis_tree(lc, 500, True); v6.key_vis_tree(lc, 604, False)

    # 3 REAL-LIT V7 BRITISH SOLDIERS (V8.1 Verified ZERO-Clipping Coordinates!)
    sl = v7.build_v7_char(
        "V84_LanternSoldier", loc=(-1.38, -0.06, 0.0), uniform_png="uni_british.png", face_png="face_lantern_eager.png",
        helmet_style="brodie", scale=0.96, hip_lean_y=-0.04, head_tilt_y=0.05,
        ambient_floor=(0.10, 0.12, 0.18), rim_col=(1.0, 0.72, 0.30), rim_str=0.08,
        arm_l_world=(-1.78, -0.14, 1.44), arm_r_world=(lan_pos[0], lan_pos[1], lan_pos[2] + 0.36), elbow_out_r=0.10,
    )
    sm = v7.build_v7_char(
        "V84_MidWatcher", loc=(-1.18, 1.26, 0.0), uniform_png="uni_british.png", face_png="face_smug.png",
        helmet_style="brodie", scale=0.88, ambient_floor=(0.09, 0.11, 0.17), rim_str=0.05,
    )
    sr = v7.build_v7_char(
        "V84_SawSoldierR", loc=(1.36, 0.16, 0.0), uniform_png="uni_british.png", face_png="face_angry.png",
        helmet_style="brodie", scale=0.95, hip_lean_y=-0.14, head_tilt_y=-0.06,
        ambient_floor=(0.10, 0.12, 0.18), rim_col=(1.0, 0.72, 0.30), rim_str=0.08,
        arm_l_world=(0.95, 0.22, 0.88),
        arm_r_pts=((0.19, -0.02, 0.48), (0.32, -0.10, 0.28), (0.04, -0.18, 0.18)), elbow_out_l=0.08,
    )
    # Alive sawing rock on right soldier!
    for fi in range(500, 588, 6):
        ry = -0.18 if ((fi // 6) % 2 == 0) else -0.06
        v6.key_rot(sr["hip"], fi, (0.0, ry, 0.0))
    for ch_w in (sl, sm, sr):
        v6.key_vis_tree(ch_w["root"], 500, True); v6.key_vis_tree(ch_w["root"], 604, False)

    # V8.4 REAL-LIT PAINTER SOLDIER (f0605..f0648 — Keyframe 08_paint_crack @ f0620! Red-handled fine paintbrush touching crack!)
    crack_pt = Vector((-0.14, 0.34, 1.44))
    painter = v7.build_v7_char(
        "V84_NightBarkPainter", loc=(-0.78, 0.22, 0.0), uniform_png="uni_british.png", face_png="face_smug.png",
        helmet_style="brodie", scale=1.02, hip_lean_y=-0.06, head_tilt_y=0.04, gaze_yaw=0.18,
        ambient_floor=(0.14, 0.15, 0.22), rim_col=(1.0, 0.74, 0.32), rim_str=0.14,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.30, -0.06, 0.30), (-0.22, -0.12, 0.18)),
        arm_r_world=crack_pt + Vector((-0.26, -0.08, -0.02)), elbow_out_r=0.10,
    )
    # Red-handled artist paintbrush touching exact bark crack (f0620 REF!)
    brush = bpy.data.objects.new("V84_PaintBrush", None); bpy.context.collection.objects.link(brush)
    brush.location = crack_pt + Vector((-0.24, -0.08, -0.02))
    brush.rotation_euler = Euler((0.0, 1.48, -0.18), 'XYZ')
    red_hdl = v6.a.make_matte_mat("V84_BrushRed", (0.76, 0.14, 0.12), (0.38, 0.06, 0.05), rough=0.45)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.014, depth=0.34, location=(0, 0, 0.12))
    bh = bpy.context.active_object; bh.parent = brush; bh.data.materials.append(red_hdl)
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.020, radius2=0.004, depth=0.09, location=(0, 0, 0.32))
    bt = bpy.context.active_object; bt.parent = brush; bt.data.materials.append(v6.get_limb_ink_mat())
    v6.key_rot(brush, 608, (0, 1.42, -0.18)); v6.key_rot(brush, 620, (0, 1.54, -0.18)); v6.key_rot(brush, 634, (0, 1.40, -0.18))
    v6.key_vis_tree(brush, 500, False); v6.key_vis_tree(brush, 605, True); v6.key_vis_tree(brush, 648, False)
    v6.key_vis_tree(painter["root"], 500, False); v6.key_vis_tree(painter["root"], 605, True); v6.key_vis_tree(painter["root"], 648, False)

    # SMART RICKS CAMERA (CONTINUOUS 1-TAKE RAIL + OPTICAL DOF!)
    smart_cam = sd.SmartRicksCamera("Cam_Act3", f_start=500, f_end=699)
    smart_cam.add_segment(500, 528, (0.0, -5.65, 1.38),  (0.0, -5.15, 1.32),  (0.0, 0.85, 1.66),  (0.0, 0.85, 1.60),  27.5, 28.5, curve="ease_in_out")
    smart_cam.add_segment(528, 600, (0.0, -5.15, 1.32),  (-0.18, -4.65, 1.36),(0.0, 0.85, 1.60),  (0.0, 0.85, 1.56),  28.5, 29.8, curve="linear", creep_hold=True)
    smart_cam.add_segment(600, 610, (-0.18, -4.65, 1.36),(-0.62, -2.55, 1.48),(0.0, 0.85, 1.56),  (-0.18, 0.55, 1.42),29.8, 35.0, curve="smootherstep")
    smart_cam.add_segment(610, 646, (-0.62, -2.55, 1.48),(-0.52, -2.35, 1.44),(-0.18, 0.55, 1.42),(-0.12, 0.55, 1.40),35.0, 36.5, curve="linear", creep_hold=True)
    smart_cam.add_segment(646, 699, (-0.52, -2.35, 1.44),(3.55, -1.40, 1.28), (-0.12, 0.55, 1.40),(4.20, 1.40, 0.62), 36.5, 36.0, curve="smootherstep")

    smart_cam.set_auto_rack_focus(lambda f: Vector((-0.45, 0.28, 1.45)) if 605 <= f <= 648 else Vector((0.0, 0.55, 1.35)), fstop=3.0)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(
        fg_objs=[duck, debris, sawdust],
        mg_objs=[tree, saw, lan, w_crater, w_paint],
        bg_objs=[bg_cloud, x1, x2, x3, x4, w1, w2, t_line, parapet_bg] + stumps[:3],
        terrain_obj=terrain, label="Act3_NightSawPaint"
    )
    return sc


if __name__ == "__main__":
    mode = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1] in ("keyframes", "full") else "keyframes"
    if mode == "keyframes":
        raw_d = r"E:\remotion-tmp\v84_movie_raw"
        out_d = r"e:\Animation\animated-shorts-kit\code\out\v84_movie_keyframes"
        sc = build_act3(w=1080, h=1920, samples=32, motion_blur=False)
        v6.render_frames_batch(sc, {528: ("07_night_saw", "night"), 620: ("08_paint_crack", "night")}, raw_d, out_d)
    else:
        sc = build_act3(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc, {f: (f"f_{f:04d}", "night") for f in range(500, 700)}, r"E:\remotion-tmp\v84_full_frames_raw", r"E:\remotion-tmp\v84_full_frames")

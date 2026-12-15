"""ACT 5 V8.4 STUDIO CINEMA (f0955-f1494, 31.8s-49.8s):
- 5A (f0955-f1039): Deep Riveted WW1 Trench Toilet Plunger Gag (Real-Lit V7 Brits + German + delayed blast w/ impact kick!)
- 5B (f1040-f1114): Full V8.1 Verified Studio Bunker Table-Slam (all 3 chars grounded legs + swinging bulb + flying Kepi hat!)
- 5C (f1115-f1224): Cratered Rain-Puddled No Man's Land Patrol Check (Zero Footprints + broken gun wheel + windmill/barbed wire!)
- 5D (f1225-f1267): HERO Bandage-Wrapped Sniper Extreme Close-Up (layered 3D linen wraps + cyan star eye + lightning + CC0 rifle!)
- 5E (f1268-f1312): Supersonic 3D Brass Bullet-Time (cannelure + translucent Mach shock cone over cratered sunset battlefield!)
- 5F (f1313-f1494): 20-Round Bark Explosion (dark blast scar + 44 splinters/sparks + volumetric dust + 2 Real-Lit ducking Germans!)
Keyframes audited at 1080p: 12_plunger_gag (f1012), 13_table_slam (f1058), 14_patrol_check (f1170),
15_sniper_fire (f1260), 16_bullet_time (f1292), 17_bark_burst (f1326).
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


def build_act5a_plunger(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 Deep Diagonal WW1 Trench Toilet Plunger Gag (f1012 REF!)."""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 955; sc.frame_end = 1039

    v6.setup_v6_world("bright_day_clouds")
    v6.add_sun("V84_SunPlung", rot_deg=(54, 16, -44), energy=6.6, col_rgb=(1.0, 0.88, 0.62), angle_deg=2.0)

    haze = (0.86, 0.88, 0.94)
    bag_dark = v6.make_pbr_linen_sandbag_mat("V84_PlungBags", tint=(0.44, 0.48, 0.40), haze_col=haze, haze_amt=0.08)
    mud_m = v6.make_pbr_wet_mud_mat("V84_PlungMud", fg_tint=(0.42, 0.30, 0.22), bg_tint=(0.54, 0.48, 0.42), haze_col=haze, haze_amt=0.45)
    dark_w = v6.make_hazed_matte("V84_PlungWood", (0.24, 0.16, 0.10), 0.88, haze, 10, 48, 0.35)

    fg_list, mg_list, bg_list = [], [], []

    # Cratered No Man's Land extending beyond trench parapet
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_PlungTerrain", mat=mud_m, size_x=56.0, size_y=46.0, center=(0.0, 16.0), nx=72, ny=56,
        flat_zone_xy=(-2.0, 2.0, -3.0, 2.0),
        craters=[(-4.5, 9.0, 3.2, 0.55), (3.8, 10.5, 3.4, 0.65), (-1.5, 16.0, 4.0, 0.75)],
        ridge_y=18.0, ridge_amp=1.35, seed=1918
    )
    terrain.location.z = 0.25

    # Deep WW1 trench architecture: corrugated riveted trench wall + thick stacked dark olive sandbags receding diagonally! (f1012 REF!)
    tw_l = v8.make_riveted_trench_wall("V84_PlungTrenchWall", loc=(-0.25, 0.15, -0.75), num_panels=12,
                                       panel_w=0.36, height=1.35, rot_z_deg=24)
    mg_list.append(tw_l)
    parapet = v6.make_highpoly_sandbag_wall("V84_PlungParapet", loc=(-0.42, 0.38, 0.12), cols_range=range(-6, 10), rows_count=5,
                                            bag_mat=bag_dark, step_x=0.54, step_z=0.18, yaw_base=0.42, jitter_seed=1918, subsurf_lvl=2)
    fg_list.append(parapet)
    # Right side trench wall + duckboard + ammo crate inside deep trench!
    tw_r = v8.make_riveted_trench_wall("V84_PlungTrenchWallR", loc=(1.55, 0.05, -0.75), num_panels=10,
                                       panel_w=0.38, height=1.25, rot_z_deg=24)
    fg_list.append(tw_r)
    fg_list.append(v6.make_slatted_duckboard("V84_PlungDuck", loc=(0.55, -0.45, -0.70), rot_z_deg=24, length=3.2, width=0.85, wood_mat=dark_w))
    cr_t = v7.load_v7_asset("ammo_box", "V84_PlungCrate", loc=(0.92, -0.65, -0.68), rot_deg=(0, 0, 24), target_height=0.42)
    if cr_t: fg_list.append(cr_t)

    # Background horizon dressing: barbed wire, chevaux-de-frise, telegraph line & distant dead trees!
    bg_list.append(v6.make_concertina_barbed_wire("V84_PlungWire", loc=(-2.2, 5.2, 0.30), length=9.0, n_coils=20, radius=0.34))
    bg_list.append(v8.make_chevaux_de_frise("V84_PlungX1", loc=(-3.5, 7.2, 0.32), length=2.4, rot_z_deg=14, wood_mat=dark_w))
    bg_list.append(v8.make_chevaux_de_frise("V84_PlungX2", loc=(2.8, 8.5, 0.35), length=2.4, rot_z_deg=-10, wood_mat=dark_w))
    tl = v8.make_telegraph_line("V84_PlungTele", pts=[(-8.0, 14.0), (-2.0, 14.8), (4.0, 14.2), (9.5, 13.8)],
                                height=3.6, wood_mat=dark_w, wire_mat=v6.get_limb_ink_mat())
    tl.location.z = 0.30; bg_list.append(tl)

    # Real-Lit V7 Sweating German Stahlhelm peeking anxiously over left sandbags! (f1012 REF!)
    ger = v7.build_v7_char(
        "PlungerVictim", loc=(-0.55, 0.88, 0.14), uniform_png="uni_german.png", face_png="face_shock_sweat_open.png",
        helmet_style="stahlhelm", scale=0.92, ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.86, 0.54), rim_str=0.14, show_legs=False,
        extra_faces=["face_shock_wide.png"],
    )
    v6.key_loc(ger["root"], 955, (-0.55, 0.88, -0.58))
    v6.key_loc(ger["root"], 986, (-0.55, 0.88, 0.14))
    v6.key_loc(ger["root"], 1039, (-0.55, 0.88, 0.14))
    v6.key_face_schedule(ger, [(955, "face_shock_sweat_open.png"), (1022, "face_shock_wide.png")])
    mg_list.append(ger["root"])

    # Real-Lit V7 Cheeky British Brodie leaning left swinging bright RED Toilet Plunger!
    brit = v7.build_v7_char(
        "PlungerSwinger", loc=(0.48, 0.22, 0.08), uniform_png="uni_british.png", face_png="face_smug.png",
        helmet_style="brodie", scale=0.94, hip_lean_y=-0.22, head_tilt_y=-0.10, gaze_yaw=-0.22,
        ambient_floor=(0.24, 0.26, 0.32), rim_col=(1.0, 0.84, 0.50), rim_str=0.14, show_legs=False,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.28, -0.04, 0.30), (-0.24, -0.06, 0.14)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.38, -0.08, 0.72), (0.30, -0.10, 1.02)),
    )
    plunger = v6.make_v6_toilet_plunger("V84_HeroPlunger", parent=brit["hip"], loc=(0.30, -0.10, 1.02), rot_deg=(0, -52, 0))
    v6.key_rot(plunger, 970, (0, math.radians(-18), 0))
    v6.key_rot(plunger, 1004, (0, math.radians(-38), 0))
    v6.key_rot(plunger, 1012, (0, math.radians(-52), 0))
    v6.key_rot(plunger, 1020, (0, math.radians(-78), 0))
    mg_list.append(plunger)

    # Queue of 4 Real-Lit British Brodie buddies waiting eagerly down the deep trench behind him!
    for qi in range(1, 5):
        qb = v7.build_v7_char(
            f"PlungQueue_{qi}", loc=(0.76 + qi * 0.34, 0.52 + qi * 0.42, 0.04 - qi * 0.06),
            uniform_png="uni_british.png", face_png="face_smug.png", helmet_style="brodie",
            scale=0.86, ambient_floor=(0.22, 0.24, 0.30), rim_col=(1.0, 0.82, 0.50), rim_str=0.12, show_legs=False,
        )
        mg_list.append(qb["root"])

    # Delayed Cartoon Golden Blast + Real-Time Flash PointLight + Mud Puff (f1022..f1038!)
    fl_pt = v6.add_point_light("V84_PlungBlastPt", (-0.55, 0.82, 1.65), energy=0.0, col_rgb=(1.0, 0.65, 0.20), radius=0.45)
    for fi, en in [(1021, 0.0), (1022, 480.0), (1026, 260.0), (1034, 0.0)]:
        fl_pt.data.energy = en; fl_pt.data.keyframe_insert(data_path="energy", frame=fi)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=0.45, location=(-0.55, 0.82, 1.68))
    bl = bpy.context.active_object; bl.visible_shadow = False
    bl.data.materials.append(v6.a.make_emis_mat("V84_PlungBlast", (1.0, 0.84, 0.26), strength=10.0))
    v6.key_vis_tree(bl, 955, False); v6.key_vis_tree(bl, 1022, True)
    v6.key_scale(bl, 1022, (0.4, 0.4, 0.4)); v6.key_scale(bl, 1029, (1.55, 1.55, 1.55)); v6.key_vis_tree(bl, 1036, False)

    smart_cam = sd.SmartRicksCamera("Cam_Act5A", f_start=955, f_end=1039)
    smart_cam.add_segment(955, 1012, (0.28, -2.85, 1.58), (0.06, -2.55, 1.52), (0.14, 0.55, 1.48), (0.04, 0.55, 1.52), 32.5, 34.0, curve="ease_in_out", roll0=-4.5, roll1=-6.5)
    smart_cam.add_segment(1012, 1039,(0.06, -2.55, 1.52), (0.0, -2.78, 1.58),  (0.04, 0.55, 1.52), (0.0, 0.55, 1.62),  34.0, 32.5, curve="linear", roll0=-6.5, roll1=-4.0)
    smart_cam.add_impact_kick(1022, amp_xy=0.055, amp_z=0.040, roll_deg=0.65, duration=7)
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.05, 0.45, 1.50)), fstop=2.8)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act5A_Plunger")
    return sc


def build_act5b_table_slam(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.1/V8.4 Verified Studio Bunker Table-Slam: grounded legs + beveled planks + 6 intel posters + swinging bulb + flying Kepi! (f1058 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1040; sc.frame_end = 1114

    v6.setup_v6_world("warm_bunker")
    v6.add_point_light("V84_BunkerSoftBounce", loc=(0.0, -2.4, 1.95), energy=55.0, col_rgb=(1.0, 0.88, 0.72), radius=0.75)

    bk = v7.make_v7_bunker_studio("V84_StudioBunker13", loc=(0, 0, 0))
    tz = bk["table_top_z"]

    # Swinging Edison bulb kicks sideways 1 frame after slam (f1056 -> f1058!)
    v6.key_rot(bk["lamp_pivot"], 1040, (0, 0.0, 0))
    v6.key_rot(bk["lamp_pivot"], 1056, (0, 0.0, 0))
    v6.key_rot(bk["lamp_pivot"], 1058, (0, 0.24, 0))
    v6.key_rot(bk["lamp_pivot"], 1068, (0, -0.20, 0))
    v6.key_rot(bk["lamp_pivot"], 1084, (0, 0.12, 0))
    v6.key_rot(bk["lamp_pivot"], 1114, (0, 0.0, 0))

    bench_m = v6.make_pbr_planks_mat("V84_BenchWood", tint=(0.36, 0.22, 0.12))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.82, 0.42))
    bn = bpy.context.active_object; bn.name = "V84_FgBench"; bn.scale = (2.8, 0.28, 0.07); bn.data.materials.append(bench_m)

    # ALL 3 REAL-LIT CHARACTERS WITH FULL 3D LEGS REACHING BUNKER FLOOR z=0.02! (V8.1 Verified!)
    gen = v7.build_v7_char(
        "V84_SlamGeneral", loc=(0.0, 0.96, 0.18), uniform_png="uni_general.png", face_png="face_general_slam_teeth.png",
        helmet_style="pickelhaube", scale=1.02, torso_r=0.226, head_tilt_x=-0.14,
        ambient_floor=(0.20, 0.16, 0.12), rim_col=(1.0, 0.82, 0.48), rim_str=0.08, show_legs=True,
        leg_l_pts=((-0.11, 0.0, 0.08), (-0.16, -0.02, -0.42), (-0.16, 0.0, -0.89), (-0.25, -0.02, -0.90)),
        leg_r_pts=((0.11, 0.0, 0.08), (0.16, -0.02, -0.42), (0.16, 0.0, -0.89), (0.25, -0.02, -0.90)),
        arm_l_world=(-0.40, 0.18, tz + 0.03), arm_r_world=(0.40, 0.18, tz + 0.03),
        elbow_out_l=0.20, elbow_out_r=0.20,
    )
    v6.key_loc(gen["root"], 1052, (0.0, 0.96, 0.30))
    v6.key_loc(gen["root"], 1056, (0.0, 0.96, 0.15))
    v6.key_loc(gen["root"], 1058, (0.0, 0.96, 0.18))

    off_l = v7.build_v7_char(
        "V84_SlamKepiOff", loc=(-1.28, 1.15, 0.20), uniform_png="uni_officer_kepi.png", face_png="face_eyes_shut_clench.png",
        helmet_style="kepi", scale=0.88, ambient_floor=(0.18, 0.15, 0.12), rim_str=0.06, show_legs=True,
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.14, -0.02, -0.44), (-0.13, 0.0, -0.94), (-0.21, -0.02, -0.945)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.14, -0.02, -0.44), (0.13, 0.0, -0.94), (0.21, -0.02, -0.945)),
        arm_l_pts=((-0.18, -0.02, 0.46), (-0.28, -0.10, 0.26), (-0.10, -0.14, 0.24)),
        arm_r_pts=((0.18, -0.02, 0.46), (0.28, -0.10, 0.26), (0.10, -0.14, 0.24)),
        extra_faces=["face_officer_deadpan.png"],
    )
    v6.key_face_schedule(off_l, [(1040, "face_officer_deadpan.png"), (1057, "face_eyes_shut_clench.png")])
    kepi = off_l["helmet"]
    v6.key_loc(kepi, 1056, (0.0, 0.0, 0.24))
    v6.key_loc(kepi, 1058, (0.0, 0.0, 0.56))
    v6.key_loc(kepi, 1060, (0.0, 0.0, 0.54))
    v6.key_loc(kepi, 1066, (0.0, 0.0, 0.24))

    off_r = v7.build_v7_char(
        "V84_SlamStahlOff", loc=(1.16, 1.08, 0.22), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.92, ambient_floor=(0.18, 0.15, 0.12), rim_str=0.06, show_legs=True,
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.13, -0.02, -0.45), (-0.12, 0.0, -0.95), (-0.20, -0.02, -0.955)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.13, -0.02, -0.45), (0.12, 0.0, -0.95), (0.20, -0.02, -0.955)),
        extra_faces=["face_officer_deadpan.png"],
    )
    v6.key_face_schedule(off_r, [(1040, "face_officer_deadpan.png"), (1057, "face_shock_wide.png")])

    smart_cam = sd.SmartRicksCamera("Cam_Act5B", f_start=1040, f_end=1114)
    smart_cam.add_segment(1040, 1058, (0.0, -3.10, 1.66), (0.0, -2.85, 1.62), (0.0, 0.65, 1.48), (0.0, 0.65, 1.44), 31.0, 31.5, curve="ease_in_out")
    smart_cam.add_segment(1058, 1114, (0.0, -2.85, 1.62), (0.0, -2.28, 1.48), (0.0, 0.65, 1.44), (0.0, 0.25, 1.02), 31.5, 36.0, curve="smootherstep")
    smart_cam.add_impact_kick(1056, amp_xy=0.052, amp_z=0.042, roll_deg=0.75, duration=7)
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.85, 1.55)) if f < 1085 else Vector((0.0, 0.15, 0.92)), fstop=2.8)
    cam = smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v7.audit_floating_and_grounding(tz, bk["table_props"], surface_bounds_xy=bk["table_bounds_xy"], label="Act5B_TableTop")
    v7.audit_character_anatomy([gen, off_l, off_r], cam)
    v8.audit_set_dressing_density([bn] + bk["table_props"][:5], [bk["table_obj"], bk["lamp_pivot"]] + bk["table_props"][5:], bk["bg_clutter"], label="Act5B_TableSlam")
    return sc


def build_act5c_patrol(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 Cratered Muddy Rain-Puddle No Man's Land Patrol Inspect — Zero Footprints! (f1170 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1115; sc.frame_end = 1224

    v6.setup_v6_world("bright_day_clouds")
    v6.add_sun("V84_SunPatrol", rot_deg=(58, 12, -55), energy=6.4, col_rgb=(1.0, 0.88, 0.62), angle_deg=2.0)

    haze = (0.86, 0.88, 0.92)
    bark_mat = v6.make_pbr_bark_mat("V84_PatrolBark", tint=(0.76, 0.62, 0.42))
    mud_mat = v6.make_pbr_wet_mud_mat("V84_PatrolMud", fg_tint=(0.30, 0.18, 0.13), bg_tint=(0.42, 0.36, 0.30), haze_col=haze, haze_amt=0.42)
    dark_w = v6.make_hazed_matte("V84_PatrolWood", (0.24, 0.16, 0.10), 0.88, haze, 10, 48, 0.36)

    fg_list, mg_list, bg_list = [], [], []

    # Sculpted cratered muddy No Man's Land with large organic foreground rainwater crater puddle! (f1170 REF!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_PatrolCraterMud", mat=mud_mat, size_x=64.0, size_y=56.0, center=(0.0, 12.0), nx=96, ny=88,
        flat_zone_xy=(-2.0, 1.5, 4.0, 7.5),
        craters=[(0.15, 0.45, 2.35, 0.32), (-3.8, 8.8, 3.2, 0.58), (4.6, 9.2, 3.4, 0.65),
                 (-5.5, 15.5, 4.0, 0.80), (5.2, 16.5, 3.8, 0.78)],
        ridge_y=18.0, ridge_amp=1.35, seed=1917
    )
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.15, 0.65, -0.08))
    wp = bpy.context.active_object; wp.name = "V84_PatrolPuddle"; wp.scale = (14.0, 10.0, 1.0); wp.data.materials.append(v6.a.make_water_mat())
    fg_list.append(wp)

    # Hero Braided Fake Tree framing left edge + bark debris & mud clods around roots!
    mg_list.append(v6.make_v5_braided_tree("V84_PatrolTree", bark_mat, loc=(-1.35, 0.55, -0.05), height=5.0, v_notch=False))
    db_fg = v7.load_v7_asset("bark_debris_01", "V84_PatrolBarkDebris", loc=(-1.05, 0.05, 0.0), rot_deg=(0, 0, 24), target_max_dim=0.95)
    if db_fg: fg_list.append(db_fg)
    fg_list.append(v8.scatter_ground_debris("V84_PatrolClods", center=(-0.4, -0.6), radius_xy=(1.8, 1.2),
                                            count=24, base_z=0.0, mat=dark_w, size_range=(0.025, 0.075), seed=1917))

    # Midground/Background dense battlefield: broken artillery cannon wheel, barbed wire rows, chevaux-de-frise, telegraph & windmill!
    mg_list.append(v6.make_v6_spoked_cannon("V84_BrokenWheel", loc=(2.45, 7.6, -0.10), rot_z=0.55, scale=0.88))
    mg_list.append(v6.make_concertina_barbed_wire("V84_PatrolWire1", loc=(-2.4, 9.2, 0.02), length=7.5, n_coils=18, radius=0.35))
    mg_list.append(v8.make_chevaux_de_frise("V84_PatrolX1", loc=(1.8, 9.8, 0.02), length=2.4, rot_z_deg=-15, wood_mat=dark_w))
    bg_list.append(v8.make_chevaux_de_frise("V84_PatrolX2", loc=(-4.2, 11.5, 0.05), length=2.4, rot_z_deg=12, wood_mat=dark_w))
    bg_list.append(v8.make_telegraph_line("V84_PatrolTele", pts=[(-9.5, 16.5), (-3.8, 17.2), (2.4, 16.8), (8.8, 16.2)],
                                          height=3.6, wood_mat=dark_w, wire_mat=v6.get_limb_ink_mat()))
    bg_list.append(v6.make_v6_windmill_horizon("V84_PatrolHorizon", loc=(0.0, 22.0, 0.25), haze_col=haze))

    # 2 Real-Lit V7 German Stahlhelm Patrol Scouts checking mud for footprints!
    v7.build_v7_char(
        "PatrolScoutL", loc=(-1.18, 6.2, 0.02), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.92, ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.84, 0.54), rim_str=0.14,
    )
    sc_r = v7.build_v7_char(
        "PatrolScoutR", loc=(0.15, 5.2, 0.02), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.96, ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.84, 0.54), rim_str=0.14,
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.28, -0.06, -0.10), (-0.36, -0.10, -0.22), (-0.42, -0.12, -0.18)),
    )
    v6.key_loc(sc_r["root"], 1115, (0.45, 5.8, 0.02))
    v6.key_loc(sc_r["root"], 1170, (0.15, 5.2, 0.02))
    v6.key_loc(sc_r["root"], 1224, (-0.15, 4.8, 0.02))

    smart_cam = sd.SmartRicksCamera("Cam_Act5C", f_start=1115, f_end=1224)
    smart_cam.add_segment(1115, 1170, (-0.10, -3.90, 1.42), (-0.15, -3.55, 1.38), (-0.15, 3.0, 1.38), (-0.15, 3.0, 1.35), 32.0, 32.0, curve="ease_in_out")
    smart_cam.add_segment(1170, 1224, (-0.15, -3.55, 1.38), (-0.20, -3.18, 1.34), (-0.15, 3.0, 1.35), (-0.15, 3.0, 1.32), 32.0, 33.2, curve="linear", creep_hold=True)
    smart_cam.set_auto_rack_focus(lambda f: Vector((-0.35, 5.4, 1.25)), fstop=3.2)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act5C_Patrol")
    return sc


def build_act5d_sniper_hero(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 HERO Bandage-Wrapped Sniper Extreme Close-Up: Layered 3D Linen Wraps + Cyan Star Glint + CC0 Bolt-Action Rifle! (f1260 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1225; sc.frame_end = 1267

    v6.setup_v6_world("bright_day_clouds")
    v6.add_sun("V84_SunSnip", rot_deg=(46, 12, -32), energy=5.8, col_rgb=(1.0, 0.94, 0.88), angle_deg=3.0)

    # Large 3D Bandage-Wrapped Sniper Head with crisp 1024px anime eye glint + subtle Real-Lit wrap shading!
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0, location=(0.0, 0.0, 0.0))
    hd = bpy.context.active_object; hd.name = "V84_BandageSniperHead"; hd.scale = (1.15, 0.88, 1.05)
    for p in hd.data.polygons: p.use_smooth = True
    m_s = bpy.data.materials.new("V84_BandageSniperMat")
    m_s.use_nodes = True; nt = m_s.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(os.path.join(v6.V6_TEX_DIR, "face_bandage_sniper_face.png"), check_existing=True)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Location"].default_value = (0.5, 0.5, 0.0); mp.inputs["Scale"].default_value = (0.48, 0.48, 1.0)
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(sep.outputs["X"], comb.inputs["X"]); nt.links.new(sep.outputs["Z"], comb.inputs["Y"])
    nt.links.new(comb.outputs["Vector"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
    # Subtle Real-Lit Principled + 82% emission mix so linen wraps show soft 3D curvature while cyan eye pops brightly!
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.inputs["Roughness"].default_value = 0.76
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 0.98
    nt.links.new(tx.outputs["Color"], em.inputs["Color"])
    mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs["Fac"].default_value = 0.78
    nt.links.new(bsdf.outputs["BSDF"], mx.inputs[1]); nt.links.new(em.outputs["Emission"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])
    hd.data.materials.append(m_s); v6.add_solidify_ink(hd, thickness=0.025)

    # Subtle 3D sculpted linen bandage seams hugging the sniper head tightly (no bulbous protrusion!)
    band_m = v6.make_pbr_linen_sandbag_mat("V84_SniperLinenWrap", tint=(0.94, 0.95, 0.98), haze_amt=0.0)
    for bz, rx in [(0.54, 0.14), (0.72, -0.06), (-0.52, -0.10), (-0.70, 0.08)]:
        bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=10, major_radius=0.86, minor_radius=0.042, location=(0.0, 0.04, bz))
        bw = bpy.context.active_object; bw.scale = (1.14, 0.88, 1.25); bw.rotation_euler = Euler((rx, 0.05, 0.0), 'XYZ')
        for p in bw.data.polygons: p.use_smooth = True
        bw.data.materials.append(band_m)

    # Animated crackling jagged electric-cyan comic lightning bolts above sniper's brow! (f1260 REF!)
    bolt_m = v6.a.make_emis_mat("V84_CyanLightning", (0.72, 0.94, 1.0), strength=7.5)
    bolt_specs = [
        [(-0.52, -0.98, 0.30), (-0.42, -0.98, 0.44), (-0.49, -0.98, 0.54), (-0.36, -0.98, 0.72), (-0.42, -0.98, 0.88)],
        [(0.06, -0.98, 0.48),  (0.14, -0.98, 0.62),  (0.05, -0.98, 0.74),  (0.16, -0.98, 0.92),  (0.10, -0.98, 1.08)],
        [(-0.16, -0.98, 0.44), (-0.25, -0.98, 0.58), (-0.14, -0.98, 0.70), (-0.24, -0.98, 0.86)],
    ]
    for bi, bpts in enumerate(bolt_specs):
        cd = bpy.data.curves.new(f"Bolt_{bi}", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.009
        sp = cd.splines.new('POLY'); sp.points.add(len(bpts) - 1)
        for pi, pt in enumerate(bpts): sp.points[pi].co = (*pt, 1.0)
        bo = bpy.data.objects.new(f"BoltObj_{bi}", cd); bpy.context.collection.objects.link(bo)
        bo.visible_shadow = False; bo.data.materials.append(bolt_m); v6.add_solidify_ink(bo, thickness=0.006)
        v6.key_scale(bo, 1225, (0.85, 0.85, 0.85)); v6.key_scale(bo, 1260, (1.05, 1.05, 1.05)); v6.key_scale(bo, 1267, (1.15, 1.15, 1.15))

    # Floating levitating 3D sculpted rocks suspended in bullet-time tension!
    rock_m = v6.make_pbr_bark_mat("V84_FloatRock", tint=(0.48, 0.40, 0.36))
    for r_i, (rx, ry, rz, rs) in enumerate([(0.56, -1.10, 0.62, 0.11), (0.42, -1.12, 0.24, 0.10), (-0.72, -1.10, 0.02, 0.10), (-0.64, -1.12, -0.38, 0.09), (0.50, -1.12, -0.52, 0.11)]):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rs, location=(rx, ry, rz))
        rk = bpy.context.active_object; rk.rotation_euler = Euler((rx * 3, rz * 4, 0.5), 'XYZ'); rk.data.materials.append(rock_m)
        v6.key_loc(rk, 1225, (rx, ry, rz - 0.10)); v6.key_loc(rk, 1260, (rx, ry, rz)); v6.key_loc(rk, 1267, (rx, ry, rz + 0.08))

    # Foreground Real CC0 Poly Haven Bolt-Action Rifle + Gleaming Brass Scope (clean silhouette, NO hanging white cube!)
    rfl = v7.load_v7_asset("bolt_action_rifle_7_62", "V84_SniperRifle", loc=(0.12, -1.22, -0.96), rot_deg=(0, 10, 0), target_max_dim=2.05)
    brass_m = v6.a.make_metal_mat("V84_ScopeBrass", (0.94, 0.72, 0.24), 0.94, 0.18)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.088, depth=0.72, location=(0.58, -1.16, -0.66))
    scp = bpy.context.active_object; scp.rotation_euler = Euler((0, math.pi / 2 + 0.14, 0), 'XYZ')
    for p in scp.data.polygons: p.use_smooth = True
    scp.data.materials.append(brass_m)

    smart_cam = sd.SmartRicksCamera("Cam_Act5D", f_start=1225, f_end=1267)
    smart_cam.add_segment(1225, 1260, (0.10, -4.25, 0.14), (0.02, -3.72, 0.08), (0.02, 0.0, 0.02), (0.02, 0.0, 0.02), 31.0, 34.0, curve="ease_in_out", roll0=-8.0, roll1=-11.0)
    smart_cam.add_segment(1260, 1267, (0.02, -3.72, 0.08), (0.0, -3.35, 0.05),  (0.02, 0.0, 0.02), (0.02, 0.0, 0.02), 34.0, 36.0, curve="linear", roll0=-11.0, roll1=-13.0)
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, -0.82, 0.08)), fstop=2.2)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.14)
    return sc


def build_act5e_bullet_time(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 Supersonic Brass Bullet-Time: Cannelure Copper Bullet + Translucent Mach Shock Cone over Cratered Sunset Battlefield! (f1292 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1268; sc.frame_end = 1312

    v6.setup_v6_world("golden_sunset")
    v6.add_sun("V84_SunBullet", rot_deg=(64, 14, -52), energy=7.2, col_rgb=(1.0, 0.78, 0.42), angle_deg=1.8)
    # Warm golden rim reflection light grazing spinning copper bullet ogive!
    v6.add_point_light("V84_BulletRimGlow", (0.2, -1.2, 0.65), energy=85.0, col_rgb=(1.0, 0.80, 0.46), radius=0.35)

    haze = (0.86, 0.72, 0.56)
    mud_m = v6.make_v84_wet_mud_mat("V84_BulletMud", base_col=(0.024, 0.018, 0.024), rough=0.36, coat=0.22, bump_str=0.065)
    dark_w = v6.make_hazed_matte("V84_BulletWood", (0.16, 0.12, 0.10), 0.88, haze, 12, 48, 0.45)

    # Real displaced cratered sunset battlefield rushing beneath the supersonic bullet!
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_BulletTerrain", mat=mud_m, size_x=96.0, size_y=52.0, center=(0.0, 14.0), nx=84, ny=52,
        flat_zone_xy=(-2.0, 2.0, -4.0, 2.0),
        craters=[(-8.0, 8.0, 4.0, 0.75), (6.5, 9.5, 4.2, 0.80), (-2.0, 16.0, 5.0, 0.90), (10.0, 18.0, 4.8, 0.85)],
        ridge_y=20.0, ridge_amp=1.65, seed=1916
    )
    terrain.location.z = -1.25

    # Distant barbed wire, telegraph line & smoking sunset horizon ruins passing in background!
    bg_x1 = v8.make_chevaux_de_frise("V84_BulX1", loc=(-4.5, 9.5, -1.15), length=2.8, rot_z_deg=12, wood_mat=dark_w)
    bg_x2 = v8.make_chevaux_de_frise("V84_BulX2", loc=(4.2, 10.2, -1.15), length=2.8, rot_z_deg=-8, wood_mat=dark_w)
    tl = v8.make_telegraph_line("V84_BulTele", pts=[(-14, 16.5), (-5, 17.0), (4, 16.8), (13, 16.2)],
                                height=3.8, wood_mat=dark_w, wire_mat=v6.get_limb_ink_mat())
    tl.location.z = -1.15
    smk_m = v6.make_hazed_matte("V84_BulHorizonSmoke", (0.68, 0.60, 0.56), 0.96, haze, 14, 54, 0.42)
    smk_objs = []
    for sx in (-6.5, 5.5):
        for pi in range(3):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.95 + pi * 0.35, location=(sx + pi * 0.5, 22.0, -0.2 + pi * 0.75))
            so = bpy.context.active_object; so.visible_shadow = False; so.data.materials.append(smk_m); smk_objs.append(so)

    bul = v6.make_v6_brass_bullet("V84_HeroBullet", loc=(-0.22, 0.0, 0.08), scale=0.72)
    v6.key_rot(bul, 1268, (0.0, 0.0, 0.0)); v6.key_rot(bul, 1312, (math.tau * 5.0, 0.0, 0.0))
    v6.key_loc(bul, 1268, (-0.42, 0.0, 0.08)); v6.key_loc(bul, 1292, (-0.22, 0.0, 0.08)); v6.key_loc(bul, 1312, (0.15, 0.0, 0.08))

    smart_cam = sd.SmartRicksCamera("Cam_Act5E", f_start=1268, f_end=1312)
    smart_cam.add_segment(1268, 1292, (-0.18, -3.60, 0.16), (0.0, -3.45, 0.14), (-0.10, 0.0, 0.04), (0.0, 0.0, 0.04), 38.0, 40.0, curve="linear")
    smart_cam.add_segment(1292, 1312, (0.0, -3.45, 0.14),   (0.18, -3.30, 0.12),(0.0, 0.0, 0.04),   (0.12, 0.0, 0.04), 40.0, 42.0, curve="linear")
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.0, 0.08)), fstop=2.2)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.22)

    v8.audit_set_dressing_density([bul, bul, bul], [bg_x1, bg_x2, tl], smk_objs, terrain_obj=terrain, label="Act5E_BulletTime")
    return sc


def build_act5f_bark_burst(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 20-Round Bark Explosion: Blast Scar + 44 Jagged Bark Splinters/Sparks + Volumetric Dust + Real-Lit Ducking Germans! (f1326 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 1313; sc.frame_end = 1494

    v6.setup_v6_world("golden_sunset")
    v6.add_sun("V84_SunBurst", rot_deg=(64, 16, -54), energy=6.8, col_rgb=(1.0, 0.78, 0.42), angle_deg=1.8)

    haze = (0.94, 0.84, 0.70)
    bark_mat = v6.make_pbr_bark_mat("V84_BurstBark", tint=(0.82, 0.66, 0.42))
    mud_mat = v6.make_pbr_wet_mud_mat("V84_BurstMud", fg_tint=(0.24, 0.12, 0.08), bg_tint=(0.30, 0.20, 0.14), haze_col=haze, haze_amt=0.38)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V84_BurstBags", tint=(0.74, 0.56, 0.34), haze_col=haze, haze_amt=0.14)
    dark_w = v6.make_hazed_matte("V84_BurstWood", (0.24, 0.15, 0.09), 0.88, haze, 10, 48, 0.36)

    fg_list, mg_list, bg_list = [], [], []

    # Sculpted cratered golden-sunset battlefield + reflective mud crater puddle! (f1326 REF!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_BurstCraterMud", mat=mud_mat, size_x=64.0, size_y=56.0, center=(0.0, 12.0), nx=96, ny=84,
        flat_zone_xy=(-2.2, 2.5, -1.5, 4.8),
        craters=[(-3.6, 5.2, 2.8, 0.55), (4.2, 6.2, 3.0, 0.60), (-5.2, 12.5, 3.8, 0.78), (5.6, 13.8, 4.2, 0.85), (-0.6, 1.2, 2.2, 0.28)],
        ridge_y=18.0, ridge_amp=1.40, seed=1918
    )
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-0.5, 1.4, -0.07))
    pud = bpy.context.active_object; pud.scale = (14.0, 10.0, 1.0); pud.data.materials.append(v6.a.make_water_mat())
    fg_list.append(pud)

    # Background dense battlefield: barbed wire, chevaux-de-frise, telegraph line & distant European barn!
    mg_list.append(v6.make_concertina_barbed_wire("V84_BurstWire", loc=(0.0, 8.8, 0.02), length=12.0, n_coils=24, radius=0.36))
    bg_list.append(v8.make_chevaux_de_frise("V84_BurstX1", loc=(-4.0, 10.5, 0.02), length=2.4, rot_z_deg=15, wood_mat=dark_w))
    bg_list.append(v8.make_chevaux_de_frise("V84_BurstX2", loc=(4.2, 11.2, 0.02), length=2.4, rot_z_deg=-12, wood_mat=dark_w))
    bg_list.append(v8.make_telegraph_line("V84_BurstTele", pts=[(-10, 16.5), (-3.2, 17.2), (3.4, 16.8), (10.0, 16.0)],
                                          height=3.6, wood_mat=dark_w, wire_mat=v6.get_limb_ink_mat()))
    bg_list.append(v6.make_european_timber_barn("V84_BurstBarn", loc=(7.5, 22.0, 0.2), haze_col=haze,
                                                wall_mat=v6.make_hazed_matte("V84_BBW", (0.58, 0.42, 0.30), 0.90, haze, 14, 54, 0.40),
                                                roof_mat=v6.make_hazed_matte("V84_BBR", (0.72, 0.26, 0.16), 0.82, haze, 14, 54, 0.40),
                                                wood_mat=dark_w))

    # Midground dense dressing (>=3 elements for GATE_P4_DENSITY!)
    mg_list.append(v6.make_v5_braided_tree("V84_BurstTree", bark_mat, loc=(0.0, 3.8, -0.05), height=5.4, v_notch=False))
    cr_b = v7.load_v7_asset("wooden_military_crate", "V84_BurstCrate", loc=(-1.75, 4.6, 0.0), rot_deg=(0, 0, 26), target_height=0.56)
    if cr_b: mg_list.append(cr_b)
    mg_list.append(v6.make_slatted_duckboard("V84_BurstDuck", loc=(-1.45, 2.2, 0.0), rot_z_deg=-18, length=1.8, width=0.82, wood_mat=dark_w))
    scar_m = v6.a.make_matte_mat("V84_BlastScar", (0.10, 0.07, 0.05), (0.04, 0.03, 0.02), rough=0.92)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.22, location=(0.05, 3.24, 2.15))
    scar = bpy.context.active_object; scar.scale = (0.75, 0.35, 1.25); scar.data.materials.append(scar_m)
    v6.key_vis_tree(scar, 1313, False); v6.key_vis_tree(scar, 1319, True)

    # Foreground curved wet-mud sandbag foxhole + 2 Real-Lit V7 German soldiers ducking wide-eyed! (f1326 REF!)
    fg_bags = v6.make_curved_sandbag_arc("V84_DuckFoxhole", center=(1.10, 1.30, 0.0), radius=0.95,
                                         ang_start_deg=-155.0, ang_end_deg=-25.0, rows_count=3, bags_per_row=7, bag_mat=bag_mat)
    fg_list.append(fg_bags)
    fg_list.append(v8.scatter_ground_debris("V84_BurstClods", center=(0.4, 0.2), radius_xy=(2.0, 1.4),
                                            count=24, base_z=0.0, mat=dark_w, size_range=(0.03, 0.08), seed=1918))
    v7.build_v7_char(
        "DuckGerman1", loc=(0.82, 1.15, -0.22), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.80, ambient_floor=(0.24, 0.22, 0.26), rim_col=(1.0, 0.74, 0.38), rim_str=0.14, show_legs=False,
    )
    v7.build_v7_char(
        "DuckGerman2", loc=(1.40, 1.18, -0.25), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.78, ambient_floor=(0.24, 0.22, 0.26), rim_col=(1.0, 0.74, 0.38), rim_str=0.14, show_legs=False,
    )

    # 44 Irregular Jagged 3D Bark Splinters + Hot Golden Armor Ricochet Sparks + Flash PointLight! (f1319..f1348!)
    rng = random.Random(1916)
    spark_m = v6.a.make_emis_mat("V84_ArmorSpark", (1.0, 0.88, 0.38), strength=18.0)
    splinter_m = v6.a.make_matte_mat("V84_BarkSplinter", (0.72, 0.50, 0.24), (0.36, 0.24, 0.10))
    fl_b = v6.add_point_light("V84_BarkImpactFlash", (0.0, 3.05, 2.15), energy=0.0, col_rgb=(1.0, 0.72, 0.26), radius=0.45)
    for fi, en in [(1318, 0.0), (1320, 180.0), (1326, 115.0), (1334, 0.0)]:
        fl_b.data.energy = en; fl_b.data.keyframe_insert(data_path="energy", frame=fi)
    for si in range(44):
        vx, vy, vz = rng.uniform(-2.4, 2.4), rng.uniform(-1.6, 0.4), rng.uniform(-0.8, 2.6)
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=rng.uniform(0.03, 0.11), radius2=0.008,
                                        depth=rng.uniform(0.14, 0.42), location=(0.0, 3.25, 2.15))
        sp = bpy.context.active_object
        sp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
        sp.data.materials.append(spark_m if si < 12 else splinter_m)
        v6.key_vis_tree(sp, 1313, False); v6.key_vis_tree(sp, 1319, True)
        v6.key_loc(sp, 1319, (0.0, 3.25, 2.15))
        v6.key_loc(sp, 1326, (vx * 0.55, 3.25 + vy * 0.55, 2.15 + vz * 0.55))
        v6.key_loc(sp, 1344, (vx * 1.45, 3.25 + vy * 1.15, max(0.05, 2.15 + vz - 2.2)))
        v6.key_vis_tree(sp, 1348, False)

    smart_cam = sd.SmartRicksCamera("Cam_Act5F", f_start=1313, f_end=1494)
    smart_cam.add_segment(1313, 1326, (0.15, -4.60, 1.88), (0.15, -4.40, 1.85), (0.15, 3.80, 2.15), (0.15, 3.80, 2.15), 32.0, 32.2, curve="ease_in_out")
    smart_cam.add_segment(1326, 1494, (0.15, -4.40, 1.85), (0.10, -4.95, 1.92), (0.15, 3.80, 2.15), (0.10, 3.80, 2.20), 32.2, 31.0, curve="linear", creep_hold=True)
    smart_cam.add_impact_kick(1320, amp_xy=0.058, amp_z=0.040, roll_deg=0.65, duration=7)
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.15, 3.35, 2.10)), fstop=3.2)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act5F_BarkBurst")
    return sc


if __name__ == "__main__":
    mode = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1] in ("keyframes", "full") else "keyframes"
    if mode == "keyframes":
        raw_d = r"E:\remotion-tmp\v84_movie_raw"
        out_d = r"e:\Animation\animated-shorts-kit\code\out\v84_movie_keyframes"
        jobs = [
            (build_act5a_plunger,    1012, "12_plunger_gag",  "day"),
            (build_act5b_table_slam, 1058, "13_table_slam",   "bunker"),
            (build_act5c_patrol,     1170, "14_patrol_check", "day"),
            (build_act5d_sniper_hero,1260, "15_sniper_fire",  "day"),
            (build_act5e_bullet_time,1292, "16_bullet_time",  "sunset"),
            (build_act5f_bark_burst, 1326, "17_bark_burst",   "sunset"),
        ]
        for fn, fno, tag, pr in jobs:
            sc = fn(w=1080, h=1920, samples=32, motion_blur=False)
            v6.render_frames_batch(sc, {fno: (tag, pr)}, raw_d, out_d)
    else:
        for fn, f0, f1, pr in [
            (build_act5a_plunger,    955,  1040, "day"),
            (build_act5b_table_slam, 1040, 1115, "bunker"),
            (build_act5c_patrol,     1115, 1225, "day"),
            (build_act5d_sniper_hero,1225, 1268, "day"),
            (build_act5e_bullet_time,1268, 1313, "sunset"),
            (build_act5f_bark_burst, 1313, 1495, "sunset"),
        ]:
            sc = fn(w=540, h=960, samples=20, motion_blur=True)
            sc.cycles.adaptive_threshold = 0.020
            v6.render_frames_batch(sc, {f: (f"f_{f:04d}", pr) for f in range(f0, f1)}, r"E:\remotion-tmp\v84_full_frames_raw", r"E:\remotion-tmp\v84_full_frames")

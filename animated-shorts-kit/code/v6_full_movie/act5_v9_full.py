"""ACT 5 V9 FULL RICKS-GRADE ANIMATION & ENVIRONMENT LOOK-DEV (f0955-f1494, 18.0s @ 30fps).

Six modular scene builders (short isolated GPU renders -> ZERO OOM, `use_persistent_data=False`):
  - 5A (`build_act5a_v9`, f0955..f1039 — audited at `f1012`):
    Deep Diagonal British Trench Toilet-Plunger Ambush w/ `V9DynamicRig` dynamic plunger windup & slam, muted khaki
    uniforms, sweating German Stahlhelm peeking left, queue of 4 British buddies, V9 sky + church spire & smoke!
  - 5B (`build_act5b_v9`, f1040..f1114 — audited at `f1058`):
    Studio Bunker Table-Slam w/ corrugated zigzag ceiling, swinging Edison bulb, `V9DynamicRig` Furious Pickelhaube
    General slamming BOTH fists onto parchment war map (w/ 3D miniature fake-tree piece & rulers), Left Kepi Officer
    (`face_shut_sweat_teeth.png`) with Kepi flying mid-air, Right Stahlhelm Officer (`face_look_up_wavy.png`)!
  - 5C (`build_act5c_v9`, f1115..f1224 — audited at `f1170`):
    Rain-Puddled No Man's Land Patrol Check (Zero Footprints!): Unified height-blended `make_v9_wet_clay_puddle_mat`
    smooth mirror puddles around `make_v9_crisp_bark_mat` fake tree root + `V9DynamicRig` German Patrol lifting left knee high!
  - 5D (`build_act5d_v9`, f1225..f1267 — audited at `f1258`):
    HERO Bandage-Wrapped Sniper Extreme Close-Up: Layered 3D wraps + glowing cyan star eye + animated crackling lightning
    arcs + levitating bark/mud shards + CC0 bolt-action rifle & gleaming brass scope!
  - 5E (`build_act5e_v9`, f1268..f1312 — audited at `f1292`):
    Supersonic 3D Copper-Brass Bullet-Time: Cannelure copper bullet + translucent white Mach shock cone + white high-speed
    motion streaks racing across sunset battlefield & distant smoking ruins!
  - 5F (`build_act5f_v9`, f1313..f1494 — audited at `f1326`):
    20-Round Bark Explosion: `make_v9_crisp_bark_mat` fake tree blasted open exposing dark riveted steel armor plate inside,
    44 parabolic flying bark splinters & tracer streak, unified wet-mud puddles + 2 `V9DynamicRig` ducking Germans plugging ears!

Usage:
  blender -b --factory-startup --python-exit-code 1 --python act5_v9_full.py -- review_5a .. review_5f
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
HYBRID_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4"
EXACT_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact"
for p in (MOVIE_DIR, HYBRID_DIR, EXACT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8
import v8_smart_director as sd
import v9_anim_rig as v9
import v9_env_lookdev as v9env
import act5_plunger_slam_sniper as a5_v8
import act4_v9_full as a4_v9


def _setup_cycles_safe(sc, samples=24, adaptive_thr=0.016, motion_blur=False):
    sc.render.use_persistent_data = False
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = adaptive_thr
    sc.cycles.use_animated_seed = False
    sc.cycles.seed = 0
    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 1.6
    sc.cycles.sample_clamp_direct = 10.0
    sc.cycles.sample_clamp_indirect = 3.0
    sc.cycles.use_denoising = True
    sc.cycles.denoising_use_gpu = True
    try:
        sc.cycles.denoiser = 'OPENIMAGEDENOISE'
        sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
        sc.cycles.denoising_prefilter = 'ACCURATE'
    except Exception:
        pass
    sc.render.use_motion_blur = motion_blur


def _mute_british_khaki(ch, sat=0.60, val=0.74):
    hip = ch.get("hip")
    if hip is None:
        return
    for o in [hip] + list(hip.children):
        if o.type == 'MESH' and o.data and o.data.materials:
            for m in o.data.materials:
                if m and m.use_nodes and ("Uniform" in m.name or "Body" in m.name or "Torso" in m.name):
                    nt = m.node_tree
                    bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
                    if bsdf and bsdf.inputs["Base Color"].is_linked:
                        src = bsdf.inputs["Base Color"].links[0].from_socket
                        hsv = nt.nodes.new("ShaderNodeHueSaturation")
                        hsv.inputs["Hue"].default_value = 0.495
                        hsv.inputs["Saturation"].default_value = sat
                        hsv.inputs["Value"].default_value = val
                        nt.links.new(src, hsv.inputs["Color"])
                        nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])


# ==================== 5A: BRITISH TRENCH TOILET-PLUNGER AMBUSH (`f1012`) ====================

def build_act5a_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 955, 1039
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    v9env.setup_v9_day_world(glossy_reflects_sky=True, env_strength=0.34)
    v6.add_sun("V9_SunPlung", rot_deg=(54, 16, -44), energy=6.2, col_rgb=(1.0, 0.90, 0.68), angle_deg=2.2)

    haze = (0.84, 0.86, 0.92)
    # V9.13 Richer weathered dark olive-slate trench sandbags & damp trench walls (`REF f1012/1029` exact contrast!)
    bag_dark = v6.make_pbr_linen_sandbag_mat("V9_PlungBags", tint=(0.24, 0.28, 0.22), haze_col=haze, haze_amt=0.06)
    mud_m = v9env.make_v9_wet_clay_puddle_mat("V9_PlungMud", puddle_z=0.14, dry_col=(0.22, 0.13, 0.09),
                                              wet_col=(0.08, 0.055, 0.048), haze_col=haze, haze_amt=0.38)
    dark_w = v6.make_hazed_matte("V9_PlungWood", (0.14, 0.09, 0.06), 0.88, haze, 10, 48, 0.30)

    fg_list, mg_list, bg_list = [], [], []
    terrain = v8.make_cratered_battlefield_terrain(
        "V9_PlungTerrain", mat=mud_m, size_x=56.0, size_y=46.0, center=(0.0, 16.0), nx=72, ny=56,
        flat_zone_xy=(-2.0, 2.0, -3.0, 2.0), craters=[(-4.5, 9.0, 3.2, 0.50), (3.8, 10.5, 3.4, 0.55)],
        ridge_y=18.0, ridge_amp=1.20, seed=1918
    )
    terrain.location.z = 0.25

    tw_l = v8.make_riveted_trench_wall("V9_PlungTrenchWall", loc=(-0.25, 0.15, -0.75), num_panels=12, panel_w=0.36, height=1.35, rot_z_deg=24)
    mg_list.append(tw_l)
    fg_list.append(v6.make_highpoly_sandbag_wall("V9_PlungParapet", loc=(-0.42, 0.38, 0.12), cols_range=range(-6, 10), rows_count=5,
                                                 bag_mat=bag_dark, step_x=0.54, step_z=0.18, yaw_base=0.42, jitter_seed=1918, subsurf_lvl=2))
    tw_r = v8.make_riveted_trench_wall("V9_PlungTrenchWallR", loc=(1.55, 0.05, -0.75), num_panels=10, panel_w=0.38, height=1.25, rot_z_deg=24)
    fg_list.append(tw_r)
    trench_plank_dk = v6.make_pbr_planks_mat("V9_PlungDarkRevet", tint=(0.24, 0.18, 0.14))
    for tw_o in (tw_l, tw_r):
        for ch_w in tw_o.children_recursive:
            if ch_w.type == 'MESH' and ch_w.data and ch_w.data.materials:
                ch_w.data.materials[0] = trench_plank_dk
    fg_list.append(v6.make_slatted_duckboard("V9_PlungDuck", loc=(0.55, -0.45, -0.70), rot_z_deg=24, length=3.2, width=0.85, wood_mat=dark_w))
    import v10_real3d_kit as v10
    cr_t = v10.load_v10_isolated_asset("old_military_crate", "V10_PlungCrate", loc=(0.92, -0.65, -0.68),
                                       rot_deg=(0, 0, 24), keep_submeshes=["_a"], target_height=0.40, darken_mult=0.62)
    if cr_t: fg_list.append(cr_t)
    for aid, nm, lp, rz, th in [
        ("metal_jerrycan_green", "V10_PlungJerry", (0.28, -0.78, -0.68), -18, 0.44),
        ("old_gas_mask",         "V10_PlungMask",  (0.68, -0.25, -0.66),  32, 0.28),
    ]:
        pr = v10.load_v10_isolated_asset(aid, nm, loc=lp, rot_deg=(0, 0, rz), target_height=th, darken_mult=0.62)
        if pr: fg_list.append(pr)

    bg_list.append(v9env.make_v9_dense_wire_field("V9_PlungWire", y_rows=[5.5, 8.2, 12.0], x_range=(-12.0, 12.0), base_z=0.28, haze_col=haze, seed=1918))
    bg_list.append(v9env.make_v9_connected_telegraph_line("V9_PlungCC0Tele", pts_xyz=[(-14, 16, 0.30), (-4, 16.4, 0.32), (6, 16.2, 0.32), (16, 15.8, 0.30)], height=4.0, darken_mult=0.52))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_PlungEuroVillage", loc=(2.8, 36.0, 0.55), rot_z_deg=-12.0, scale=0.72, include_church=True, haze_col=haze))
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_PlungFarmlandHorizon", y_start=34.0, y_end=230.0, x_half=210.0, z_base=0.50, z_rise=4.6, side=1, haze_col=haze))
    bg_list.append(v9env.make_v9_diagonal_smoke_plume("V9_PlungSmoke", loc=(1.8, 32.0, 4.8), length=8.5, radius=1.25, tilt_deg=26.0,
                                                      col_rgb=(0.86, 0.88, 0.92), density=1.8, f_start=F_START, f_end=F_END))
    sp_5a = v7.load_v7_asset("rusted_spade_01", "V9_PlungSpade", loc=(1.22, -0.15, -0.68), rot_deg=(0, 0, -18), target_height=0.92, darken_mult=0.65)
    if sp_5a: fg_list.append(sp_5a)

    # V9DynamicRig Sweating German Victim peeking anxiously -> SURPRISE SHELL BLAST KNOCKOUT (`X X` eyes sliding left @ f1024..f1030!)
    ger = v9.build_v9_char("V9_PlungerVictim", loc=(-0.55, 0.88, 0.14), uniform_png="uni_german.png",
                           face_png="face_shock_sweat_open.png", helmet_style="stahlhelm", scale=0.92, show_legs=False,
                           ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.86, 0.54), rim_str=0.14,
                           extra_faces=["face_shock_sweat_open.png", "face_shock_wide.png", "face_dead_xx.png"])
    v9.schedule_faces_with_blinks(ger, [(F_START, "face_shock_sweat_open.png"), (1020, "face_shock_wide.png"), (1024, "face_dead_xx.png")])

    # V9DynamicRig Cheeky British Plunger Ambusher holding plunger READY HIGH -> winces at shell blast (`f1022`) -> hilarious deadpan (`f1028`)!
    brit = v9.build_v9_char("V9_PlungerSwinger", loc=(0.48, 0.22, 0.08), uniform_png="uni_british.png",
                            face_png="face_smug_grin_v9.png", helmet_style="brodie", scale=0.94, show_legs=False,
                            ambient_floor=(0.24, 0.26, 0.32), rim_col=(1.0, 0.84, 0.50), rim_str=0.14,
                            extra_faces=["face_smug_grin_v9.png", "face_brace_clench_clean.png", "face_officer_deadpan.png"])
    _mute_british_khaki(brit, sat=0.58, val=0.74)
    v9.schedule_faces_with_blinks(brit, [
        (F_START, "face_smug_grin_v9.png"),
        (1022,    "face_brace_clench_clean.png"),  # Blast flinch!
        (1027,    "face_officer_deadpan.png"),     # Hilarious "welp... okay then" deadpan!
    ])
    plunger = v6.make_v6_toilet_plunger("V9_HeroPlunger", parent=None, loc=(0.80, 0.12, 1.82), rot_deg=(0, -52, 0))
    mg_list.append(plunger)

    # SURPRISE ARTILLERY SHELL BLAST RIGHT BEHIND GERMAN (`f1022` fireball -> `f1025` orange puffs -> `f1029` soot + flying dirt clods!)
    blast_c = Vector((-0.58, 1.85, 1.92))
    fb_yel = v6.a.make_emis_mat("V9_PlungFireYel", (1.0, 0.94, 0.38), strength=14.0)
    fb_wht = v6.a.make_emis_mat("V9_PlungFireWht", (1.0, 0.99, 0.88), strength=22.0)
    fb_org = v6.a.make_matte_mat("V9_PlungSmokeOrg", (0.98, 0.56, 0.14), (0.65, 0.24, 0.04), rough=0.72)
    fb_crm = v6.a.make_matte_mat("V9_PlungSmokeCrm", (0.96, 0.92, 0.72), (0.68, 0.62, 0.44), rough=0.78)
    clod_m = v6.a.make_matte_mat("V9_PlungDirtClod", (0.16, 0.10, 0.07), (0.06, 0.04, 0.03), rough=0.90)

    # 1. Cartoon Fireball Cluster (`f1022..f1024`) + warm blast point flash!
    fb_grp = bpy.data.objects.new("V9_PlungFireball", None); bpy.context.collection.objects.link(fb_grp)
    fb_grp.location = blast_c
    for fi, (fx, fy, fz, fr, fm) in enumerate([
        (-0.22, 0.0, 0.08, 0.44, fb_yel), (0.18, -0.05, 0.05, 0.48, fb_wht), (0.0, 0.05, -0.08, 0.38, fb_yel)
    ]):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=fr, location=(fx, fy, fz))
        fo = bpy.context.active_object; fo.parent = fb_grp; fo.visible_shadow = False; fo.data.materials.append(fm)
    v6.key_vis_tree(fb_grp, F_START, False); v6.key_vis_tree(fb_grp, 1022, True); v6.key_vis_tree(fb_grp, 1025, False)
    v6.key_scale(fb_grp, 1022, (1.15, 1.0, 1.10)); v6.key_scale(fb_grp, 1023, (1.35, 1.0, 1.25)); v6.key_scale(fb_grp, 1024, (0.85, 0.85, 0.85))
    b_pt = v6.add_point_light("V9_PlungBlastLight", tuple(blast_c + Vector((0, -0.6, 0.1))), energy=0.0, col_rgb=(1.0, 0.82, 0.34), radius=0.45)
    for fi, en in [(1021, 0.0), (1022, 260.0), (1023, 180.0), (1024, 65.0), (1025, 0.0)]:
        b_pt.data.energy = en; b_pt.data.keyframe_insert("energy", frame=fi)

    # 2. Rising Cartoon Orange & Cream Smoke Puffs (`f1024..f1028`, exact `f1025` REF!)
    smk_grp = bpy.data.objects.new("V9_PlungSmokePuffs", None); bpy.context.collection.objects.link(smk_grp)
    smk_grp.location = blast_c
    for si, (sx, sy, sz, sr, sm) in enumerate([
        (-0.26, 0.0, 0.24, 0.24, fb_org), (-0.12, -0.04, 0.38, 0.19, fb_org),
        (0.10, -0.02, 0.16, 0.28, fb_crm), (0.30, 0.04, 0.22, 0.16, fb_org), (-0.04, 0.02, 0.04, 0.22, fb_crm),
    ]):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=sr, location=(sx, sy, sz))
        so = bpy.context.active_object; so.parent = smk_grp; so.visible_shadow = False; so.data.materials.append(sm)
    v6.key_vis_tree(smk_grp, F_START, False); v6.key_vis_tree(smk_grp, 1024, True); v6.key_vis_tree(smk_grp, 1028, False)
    v6.key_loc(smk_grp, 1024, blast_c); v6.key_loc(smk_grp, 1027, blast_c + Vector((0.0, 0.0, 0.42)))
    v6.key_scale(smk_grp, 1024, (0.95, 0.95, 0.95)); v6.key_scale(smk_grp, 1027, (1.28, 1.10, 1.28))

    # 3. Dark Soot Puff + 20 Parabolic Brown Dirt Clods Spraying Outward (`f1026..f1036`, exact `f1029` REF!)
    soot = v9env.add_v9_golden_parapet_haze("V9_PlungSootCloud", loc=tuple(blast_c + Vector((0.0, 0.15, 0.28))), scale=(1.65, 1.15, 1.30), density=2.15)
    for nd in soot.data.materials[0].node_tree.nodes:
        if nd.type == 'PRINCIPLED_VOLUME':
            nd.inputs["Color"].default_value = (0.10, 0.08, 0.07, 1.0)
            nd.inputs["Emission Strength"].default_value = 0.0
    v6.key_vis_tree(soot, F_START, False); v6.key_vis_tree(soot, 1026, True); v6.key_vis_tree(soot, 1036, False)
    v6.key_scale(soot, 1026, (0.9, 0.8, 0.9)); v6.key_scale(soot, 1031, (2.2, 1.4, 1.8))

    rng_p = random.Random(1917)
    for ci in range(20):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rng_p.uniform(0.032, 0.085), location=blast_c)
        cl = bpy.context.active_object; cl.scale = (rng_p.uniform(0.8, 1.4), rng_p.uniform(0.7, 1.2), rng_p.uniform(0.6, 1.1))
        cl.data.materials.append(clod_m)
        v9.animate_parabolic_tumble(cl, 1025, 1038, blast_c + Vector((rng_p.uniform(-0.2, 0.2), 0.0, 0.0)),
                                    Vector((rng_p.uniform(-2.6, 2.6), rng_p.uniform(-0.5, 0.8), rng_p.uniform(1.2, 4.4))),
                                    gravity=-11.5, ground_z=0.10, bounce=0.1, spin_vel=(0.25, 0.22, 0.18), hide_after=True)

    for f in range(F_START, F_END + 1):
        pop_g = v9.interp_track(f, [(F_START, 0.0, "hold"), (985, 0.0, "out_back"), (990, 1.0, "hold"), (F_END, 1.0)])
        ko_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (1024, 0.0, "ease_in"), (1031, 1.0, "hold"), (F_END, 1.0)])
        # German victim gets blown slightly sideways & slides off-screen left (`f1024..f1031` matching REF `f1025/f1029`!)
        v9.set_v9_pose(ger, f,
                       root_loc=(-0.55 - 1.08 * ko_u, 0.88 + 0.15 * ko_u, -0.58 + 0.72 * pop_g - 0.34 * ko_u),
                       hip_offset=(0, 0, 0.015 * math.sin(f * 0.4) * (1.0 - ko_u)),
                       hip_rot=(0.0, 0.34 * ko_u, 0.0),
                       head_rot=(-0.10 * ko_u, 0.20 * ko_u, 0.0),
                       helmet_rot=(0.0, -0.35 * ko_u, 0.0),
                       hand_l_local=(-0.22, -0.06, 0.82), hand_r_local=(0.22, -0.06, 0.82))

        bob = 0.025 * math.sin(f * 0.45) if f <= 1021 else 0.0
        flinch_b = 1.0 if 1022 <= f <= 1025 else 0.0
        # British soldier holds plunger FROZEN READY HIGH (never swings — shell steals his kill!)
        ang_y = math.radians(-50.0 + 4.0 * math.sin(f * 0.45) * (1.0 - flinch_b) + 8.0 * flinch_b)
        p_grip = Vector((0.80 + 0.06 * flinch_b, 0.14, 1.82 - 0.06 * flinch_b + bob))
        plunger.location = p_grip; plunger.rotation_euler = Euler((0.0, ang_y, 0.0), 'XYZ')
        plunger.keyframe_insert("location", frame=f); plunger.keyframe_insert("rotation_euler", frame=f)

        v9.set_v9_pose(brit, f,
                       hip_offset=(0.05 * flinch_b, 0.0, bob - 0.04 * flinch_b),
                       hip_rot=(0.0, -0.26 + 0.08 * flinch_b, 0.0),
                       head_rot=(0.0, -0.10 + 0.06 * flinch_b, -0.22),
                       hand_l_local=(-0.24, -0.06, 0.86),
                       hand_r_world=p_grip,
                       elbow_pole_r=Vector((1.05, -0.35, 0.35)))

    # Queue of 4 British buddies receding behind him (`f1012` exact!)
    for qi in range(1, 5):
        qb = v7.build_v7_char(f"V9_PlungQueue_{qi}", loc=(0.76 + qi * 0.34, 0.52 + qi * 0.42, 0.04 - qi * 0.06),
                              uniform_png="uni_british_olive.png", face_png="face_smug.png", helmet_style="brodie",
                              scale=0.86, ambient_floor=(0.22, 0.24, 0.30), rim_col=(1.0, 0.82, 0.50), rim_str=0.12, show_legs=False)
        mg_list.append(qb["root"])

    smart_cam = sd.SmartRicksCamera("Cam_Act5A_V9", f_start=F_START, f_end=F_END)
    smart_cam.add_segment(955, 1012, (0.28, -2.85, 1.58), (0.06, -2.55, 1.52), (0.14, 0.55, 1.48), (0.04, 0.55, 1.52), 32.5, 34.0, curve="ease_in_out", roll0=-4.5, roll1=-6.5)
    smart_cam.add_segment(1012, 1039,(0.06, -2.55, 1.52), (0.0, -2.78, 1.58),  (0.04, 0.55, 1.52), (0.0, 0.55, 1.62),  34.0, 32.5, curve="linear", roll0=-6.5, roll1=-4.0)
    smart_cam.add_impact_kick(1022, amp_xy=0.055, amp_z=0.040, roll_deg=0.65, duration=7)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)
    v9.audit_v9_animation_integrity([ger, brit], label="Act5A_Plunger")
    return sc


# ==================== 5B: STUDIO BUNKER TABLE-SLAM (`f1058`) ====================

def build_act5b_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 1040, 1114
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    v6.setup_v6_world("warm_bunker")
    # Crisp neutral-warm studio frontal bunker key (matches REF `f1058` clean white heads, bright map & balanced Luma ~124!)
    v6.add_point_light("V9_SlamFrontBounce", loc=(0.0, -2.55, 1.92), energy=128.0, col_rgb=(1.0, 0.96, 0.91), radius=1.15)
    v6.add_point_light("V9_SlamTableGlow", loc=(0.0, -0.35, 1.55), energy=36.0, col_rgb=(1.0, 0.97, 0.92), radius=0.55)

    bk = v7.make_v7_bunker_studio("V9_StudioBunker13", loc=(0, 0, 0))
    tz = bk["table_top_z"]
    # Tone down overly yellow Edison point light near ceiling so corrugated roof reads cool steel-gray (NOT blown-out yellow!)
    for lo in bpy.data.objects:
        if lo.type == 'LIGHT' and "V9_Slam" not in lo.name:
            lo.data.energy *= 0.42
            lo.data.color = (1.0, 0.92, 0.80)
    # Use authentic fine 46-rib galvanized corrugated roof from `make_v7_bunker_studio` (removed chunky giant pipes!)
    if "lamp_pivot" in bk and bk["lamp_pivot"] is not None:
        bk["lamp_pivot"].location.x = -0.52
        bk["lamp_pivot"].location.y = 0.15
        bk["lamp_pivot"].location.z = 2.66
    # Crisp bright ivory tactical war map sheet + COMPLETE INTERACTIVE 3D WAR-TABLE CHESS BOARD (`f1056..f1114`!)
    map_m = v6.a.make_matte_mat("V9_SlamWarMap_M", (0.92, 0.89, 0.81), (0.68, 0.62, 0.50), rough=0.84)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.04, tz + 0.004))
    smap = bpy.context.active_object; smap.name = "V9_SlamWarMap"; smap.scale = (1.76, 0.96, 0.006); smap.data.materials.append(map_m)
    board = a4_v9.make_interactive_war_board("V9_Act5BBoard", tz, hide_legacy=True)
    z0_b = board["z0"]
    mini_tree = board["mini_tree"]
    patrol_pc = board["patrol_piece"]
    blue_blk = board["blue_hero"]
    red_blk = board["red_hero"]

    # Swinging Edison bulb shifted slightly left of Pickelhaube spike so it swings cleanly in open ceiling space (`f1056 -> f1058`!)
    if "lamp_pivot" in bk and bk["lamp_pivot"] is not None:
        bk["lamp_pivot"].location.x -= 0.28
    for fi, ry in [(1040, 0.0), (1056, 0.0), (1058, 0.26), (1068, -0.20), (1084, 0.12), (1114, 0.0)]:
        v6.key_rot(bk["lamp_pivot"], fi, (0.0, ry, 0.0))

    # 4 V9DynamicRig GROUNDED OFFICERS (Slamming/Commanding General + Flying-Kepi Officer + 2 Nervous Patrol Soldiers!)
    gen = v9.build_v9_char("V9_SlamGeneral", loc=(0.0, 0.96, 0.02), uniform_png="uni_general.png",
                           face_png="face_general_slam_teeth.png", helmet_style="pickelhaube", scale=1.02, torso_r=0.226,
                           ambient_floor=(0.22, 0.18, 0.14), rim_col=(1.0, 0.84, 0.50), rim_str=0.10, show_legs=True,
                           extra_faces=["face_general_slam_teeth.png", "face_general_grim.png"])
    off_l = v9.build_v9_char("V9_SlamKepiOff", loc=(-1.16, 1.15, 0.02), uniform_png="uni_officer_kepi.png",
                             face_png="face_officer_deadpan.png", helmet_style="kepi", scale=0.88,
                             ambient_floor=(0.20, 0.16, 0.12), rim_str=0.08, show_legs=True,
                             extra_faces=["face_officer_deadpan.png", "face_shut_sweat_teeth.png"])
    off_r = v9.build_v9_char("V9_SlamStahlOff", loc=(0.98, 1.08, 0.02), uniform_png="uni_german.png",
                             face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.90,
                             ambient_floor=(0.20, 0.16, 0.12), rim_str=0.08, show_legs=True,
                             extra_faces=["face_officer_deadpan.png", "face_look_up_wavy.png", "face_worried_sweat.png"])
    pat_r2 = v9.build_v9_char("V9_SlamPatrol2", loc=(1.58, 1.24, 0.02), uniform_png="uni_german.png",
                              face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.86, rot_z=0.16,
                              ambient_floor=(0.18, 0.15, 0.12), rim_str=0.08, show_legs=True,
                              extra_faces=["face_officer_deadpan.png", "face_worried_sweat.png", "face_shut_wavy.png"])

    v9.schedule_faces_with_blinks(gen, [(F_START, "face_general_slam_teeth.png"), (1094, "face_general_grim.png")])
    v9.schedule_faces_with_blinks(off_l, [(F_START, "face_officer_deadpan.png"), (1057, "face_shut_sweat_teeth.png"), (1070, "face_officer_deadpan.png")])
    v9.schedule_faces_with_blinks(off_r, [(F_START, "face_officer_deadpan.png"), (1057, "face_look_up_wavy.png"), (1072, "face_worried_sweat.png")])
    v9.schedule_faces_with_blinks(pat_r2, [(F_START, "face_officer_deadpan.png"), (1058, "face_worried_sweat.png"), (1086, "face_shut_wavy.png"), (1094, "face_worried_sweat.png")])

    # Helper for crisp parabolic bounce + post-slam wobble/topple on individual 3D war-board pieces!
    def _piece_hop(f, f_imp=1056, dur=6.0, amp=0.10):
        if f < f_imp or f > f_imp + dur:
            return 0.0
        u = (f - f_imp) / dur
        return amp * 4.0 * u * (1.0 - u)

    for f in range(F_START, F_END + 1):
        slam_z = v9.interp_track(f, [(F_START, 0.02, "hold"), (1051, 0.02, "ease_out"), (1054, 0.16, "expo_in"), (1056, -0.06, "out_back"), (1058, 0.0, "hold"), (F_END, 0.0)])
        fists_z = z0_b + 0.02 + max(0.0, slam_z * 2.2)
        sq = 1.0 - 0.10 * max(0.0, -slam_z / 0.06)
        kepi_pop = v9.interp_track(f, [(F_START, 0.0, "hold"), (1056, 0.0, "expo_out"), (1058, 0.36, "smooth"), (1061, 0.32, "ease_in"), (1067, 0.0, "hold"), (F_END, 0.0)])
        flinch = 1.0 if 1057 <= f <= 1066 else 0.0

        # --- BEAT 1 PHYSICS (`f1056..f1064`): EVERY 3D CHESS PIECE HOPS, TILTS & SOME TOPPLE FROM SLAM SHOCKWAVE! ---
        # 1. Miniature Fake Tree jumps +11cm at f1058, tilts 16° mid-air, lands & wobbles cleanly!
        mt_hop = _piece_hop(f, 1056, 5.5, 0.115)
        mt_wob = math.radians(16.0) * math.sin((f - 1056) * 1.05) * math.exp(-0.28 * (f - 1056)) if 1056 <= f <= 1068 else 0.0
        mt_pos = Vector((-0.26, 0.06, z0_b + mt_hop))
        mini_tree.location = mt_pos
        mini_tree.rotation_euler = Euler((mt_wob * 0.6, mt_wob, 0.0), 'XYZ')
        mini_tree.keyframe_insert("location", frame=f); mini_tree.keyframe_insert("rotation_euler", frame=f)

        # 2. 8 Individual 3D Tin Soldiers jump mid-air (`f1058`) and 3 of them PHYSICALLY TOPPLE OVER SIDEWAYS (`rot_x=84°`)!
        for si, (s_obj, s_base) in enumerate(board["soldiers"]):
            sh = _piece_hop(f, 1056, 5.0 + (si % 3) * 0.8, 0.075 + (si % 4) * 0.020)
            will_topple = (si in (1, 4, 6))
            if f < 1056:
                s_loc = s_base; s_rot = (0.0, 0.0, 0.0)
            elif will_topple:
                tu = v9.ease_out_cubic(min(1.0, (f - 1056) / 6.5))
                s_loc = s_base + Vector(((0.035 if si % 2 else -0.035) * tu, -0.03 * tu, sh + 0.014 * tu))
                s_rot = (math.radians(84.0 * tu), math.radians((18.0 if si % 2 else -22.0) * tu), math.radians((35.0 if si == 4 else -40.0) * tu))
            else:
                s_loc = s_base + Vector((0.0, 0.0, sh))
                sw = math.radians(12.0) * math.sin((f - 1056) * 1.2 + si) * math.exp(-0.32 * (f - 1056)) if f <= 1066 else 0.0
                s_rot = (sw, sw * 0.7, 0.0)
            s_obj.location = s_loc; s_obj.rotation_euler = Euler(s_rot, 'XYZ')
            s_obj.keyframe_insert("location", frame=f); s_obj.keyframe_insert("rotation_euler", frame=f)

        # 3. Tactical Blocks, Twin Map Rulers & Blue Inkwell hop & scatter slightly on slam!
        for bi, (b_obj, b_base) in enumerate(board["blocks"] + [(blue_blk, Vector((-0.22, -0.14, z0_b + 0.013))), (red_blk, Vector((0.12, -0.16, z0_b + 0.013)))]):
            bh = _piece_hop(f, 1056, 5.2 + (bi % 2) * 0.8, 0.085 + (bi % 3) * 0.018)
            su = v9.ease_out_cubic(min(1.0, max(0.0, (f - 1056) / 6.0)))
            b_obj.location = b_base + Vector(((0.025 if bi % 2 else -0.025) * su, (-0.02 if bi % 2 else 0.02) * su, bh))
            b_obj.rotation_euler = Euler((math.radians(24.0 * math.sin(min(1.0, max(0.0, (f - 1056) / 5.5)) * math.pi)), 0.0, math.radians((18.0 if bi % 2 else -24.0) * su)), 'XYZ')
            b_obj.keyframe_insert("location", frame=f); b_obj.keyframe_insert("rotation_euler", frame=f)

        for ri, (rl_obj, rl_base) in enumerate(board["rulers"]):
            rh = _piece_hop(f, 1056, 4.5, 0.042)
            ru = v9.ease_out_cubic(min(1.0, max(0.0, (f - 1056) / 5.0)))
            rl_obj.location = rl_base + Vector(((0.02 if ri == 0 else -0.015) * ru, 0.0, rh))
            rl_obj.rotation_euler = Euler((0.0, 0.0, math.radians((6.5 if ri == 0 else -4.5) * ru)), 'XYZ')
            rl_obj.keyframe_insert("location", frame=f); rl_obj.keyframe_insert("rotation_euler", frame=f)

        ink_obj, ink_base = board["inkwell"]
        ink_obj.location = ink_base + Vector((0.0, 0.0, _piece_hop(f, 1056, 4.8, 0.055)))
        ink_obj.keyframe_insert("location", frame=f)

        # --- BEAT 2 (`f1065..f1092`): GENERAL GRABS & PHYSICALLY SLIDES 3D GERMAN PATROL PIECE ACROSS MAP TO FAKE TREE! ---
        pat_hop = _piece_hop(f, 1056, 5.0, 0.090)
        slide_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (1070, 0.0, "smooth"), (1088, 1.0, "hold"), (F_END, 1.0)])
        pat_p0 = Vector((0.02, -0.06, z0_b))
        pat_p1 = Vector((-0.14, 0.04, z0_b))  # Clean uncrossed push straight up nose-to-trunk beside Miniature Fake Tree (`-0.30, 0.06`)!
        pat_lift = 0.022 * math.sin(slide_u * math.pi)
        pat_pos = pat_p0.lerp(pat_p1, slide_u) + Vector((0.0, 0.0, pat_hop + pat_lift))
        patrol_pc.location = pat_pos
        patrol_pc.rotation_euler = Euler((0.0, math.radians(-10.0 * math.sin(slide_u * math.pi)), math.radians(-14.0 * slide_u)), 'XYZ')
        patrol_pc.keyframe_insert("location", frame=f); patrol_pc.keyframe_insert("rotation_euler", frame=f)

        # General's Hands Choreography: Slam (`f1051..1063`) -> Grab & Slide Patrol Piece + Point at Patrol (`f1065..1092`) -> Rest Framing Board (`f1094..1114`)!
        pt_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (1066, 0.0, "out_back"), (1071, 1.0, "hold"), (1090, 1.0, "smooth"), (1096, 0.0, "hold"), (F_END, 0.0)])
        if f < 1064:
            hl_w = Vector((-0.44, 0.14, fists_z))
            hr_w = Vector((0.44, 0.14, fists_z))
            ep_l = Vector((-1.45, -0.30, 0.35)); ep_r = Vector((1.45, -0.30, 0.35))
            g_yaw = 0.0
        elif f < 1070:
            u_reach = v9.smootherstep((f - 1064) / 6.0)
            hl_w = Vector((-0.44, 0.14, z0_b + 0.02)).lerp(pat_pos + Vector((-0.02, -0.02, 0.08)), u_reach)
            hr_w = Vector((0.44, 0.14, z0_b + 0.02)).lerp(Vector((0.68, 0.52, 1.56)), pt_u)
            ep_l = Vector((-1.35, -0.35, 0.25)); ep_r = Vector((1.25, -0.25, 0.25))
            g_yaw = -0.10 * u_reach
        elif f <= 1091:
            # Right hand (`hand_l_world`) LOCKED physically onto sliding 3D German Patrol Squad; left hand points sharply right!
            hl_w = pat_pos + Vector((-0.02, -0.02, 0.08))
            hr_w = Vector((0.44, 0.14, z0_b + 0.02)).lerp(Vector((0.68, 0.52, 1.56 + 0.03 * math.sin(f * 0.6))), pt_u)
            ep_l = Vector((-1.35, -0.45, 0.28)); ep_r = Vector((1.20, -0.20, 0.25))
            g_yaw = -0.14 * pt_u
        else:
            u_set = v9.smootherstep(min(1.0, (f - 1091) / 6.0))
            hl_w = (pat_pos + Vector((-0.02, -0.02, 0.08))).lerp(Vector((-0.38, 0.14, z0_b + 0.02)), u_set)
            hr_w = Vector((0.68, 0.52, 1.56)).lerp(Vector((0.36, 0.14, z0_b + 0.02)), u_set)
            ep_l = Vector((-1.35, -0.35, 0.22)); ep_r = Vector((1.25, -0.35, 0.22))
            g_yaw = 0.0

        v9.set_v9_pose(gen, f, hip_offset=(0, -0.06, slam_z), hip_rot=(0.22, 0, g_yaw),
                       hip_scale=(1.0 / math.sqrt(sq), 1.0, sq), head_rot=(-0.22, 0, -g_yaw * 1.4),
                       hand_l_world=hl_w, hand_r_world=hr_w,
                       elbow_pole_l=ep_l, elbow_pole_r=ep_r, expected_ground_z=0.02)
        v9.set_v9_pose(off_l, f, hip_offset=(0, 0, -0.04 * flinch), helmet_offset=(0, 0, kepi_pop),
                       hand_l_local=(-0.14, -0.14, 0.94), hand_r_local=(0.14, -0.14, 0.94), expected_ground_z=0.02)
        v9.set_v9_pose(off_r, f, hip_offset=(0, 0, 0.04 * flinch), helmet_offset=(0, 0, 0.12 * flinch),
                       hand_l_local=(-0.24, -0.08, 0.86), hand_r_local=(0.24, -0.08, 0.86), expected_ground_z=0.02)
        # Far-right patrol soldier nervously salutes when General commands them (`f1084..f1098` matching REF `f1094`!)
        sal_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (1084, 0.0, "out_back"), (1089, 1.0, "hold"), (1102, 1.0, "smooth"), (1108, 0.0, "hold"), (F_END, 0.0)])
        sal_hl = Vector((-0.24, -0.08, 0.86)).lerp(Vector((-0.30, -0.14, 1.54)), sal_u)
        v9.set_v9_pose(pat_r2, f, hip_offset=(0, 0, 0.03 * flinch), helmet_offset=(0, 0, 0.08 * flinch),
                       hand_l_local=sal_hl, hand_r_local=(0.24, -0.08, 0.86),
                       elbow_pole_l=Vector((-0.85, -0.45, 0.15)), expected_ground_z=0.02)

    # Elevated slightly-downward table angle showcasing ALL hopping/toppling/sliding 3D pieces on bright ivory map (`REF f1058/f1082`!)
    smart_cam = sd.SmartRicksCamera("Cam_Act5B_V9", f_start=F_START, f_end=F_END)
    smart_cam.add_segment(1040, 1058, (0.0, -3.30, 1.94), (0.0, -3.15, 1.90), (0.0, 0.45, 1.24), (0.0, 0.45, 1.20), 29.0, 30.0, curve="ease_in_out")
    smart_cam.add_segment(1058, 1094, (0.0, -3.15, 1.90), (0.0, -3.40, 1.92), (0.0, 0.45, 1.20), (0.14, 0.45, 1.20), 30.0, 29.5, curve="ease_in_out")
    smart_cam.add_segment(1094, 1114, (0.0, -3.40, 1.92), (0.0, -2.05, 1.72), (0.14, 0.45, 1.20), (-0.04, 0.18, 1.02), 29.5, 35.0, curve="smootherstep")
    smart_cam.add_impact_kick(1056, amp_xy=0.052, amp_z=0.042, roll_deg=0.75, duration=7)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)
    v9.audit_v9_animation_integrity([gen, off_l, off_r, pat_r2], label="Act5B_TableSlam")
    return sc


# ==================== 5C: RAIN-PUDDLED NO MAN'S LAND PATROL CHECK (`f1170`) ====================

def build_act5c_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 1115, 1224
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    v9env.setup_v9_backlit_morning_world(env_strength=0.44, sun_dir_xyz=(0.35, 0.90, 0.22))
    v6.add_sun("V9_SunPatrol", rot_deg=(58, 12, -55), energy=5.8, col_rgb=(1.0, 0.90, 0.68), angle_deg=2.2)

    haze = (0.84, 0.85, 0.90)
    bark_mat = v9env.make_v9_crisp_bark_mat("V9_PatrolBark", ridge_col=(0.68, 0.56, 0.38), crevice_col=(0.025, 0.02, 0.025))
    # V9.13 Deep wet chocolate WWI mud + weathered dark khaki canvas bell tents + war-torn skyline (`REF f1185 / f1218`!)
    mud_mat = v9env.make_v9_wet_clay_puddle_mat("V9_PatrolWetClay", puddle_z=-0.085, dry_col=(0.17, 0.088, 0.058),
                                                wet_col=(0.055, 0.036, 0.034), water_col=(0.045, 0.068, 0.105),
                                                haze_col=haze, haze_start=14.0, haze_end=56.0, haze_amt=0.36)
    dark_w = v6.make_hazed_matte("V9_PatrolWood", (0.24, 0.16, 0.10), 0.88, haze, 10, 48, 0.34)

    terrain = v8.make_cratered_battlefield_terrain(
        "V9_PatrolCraterMud", mat=mud_mat, size_x=64.0, size_y=56.0, center=(0.0, 12.0), nx=96, ny=88,
        flat_zone_xy=(-2.0, 1.5, 4.2, 7.2),
        craters=[(-0.10, -0.35, 2.25, 0.28), (-3.8, 8.8, 3.2, 0.52), (4.6, 9.2, 3.4, 0.58)],
        ridge_y=18.0, ridge_amp=1.15, seed=1917
    )
    v6.make_v5_braided_tree("V9_PatrolTree", bark_mat, loc=(-1.35, 0.55, -0.05), height=5.0, v_notch=False)
    import v10_real3d_kit as v10
    v9env.make_v9_hero_ww1_field_gun("V9_BrokenWheel", loc=(2.45, 7.6, -0.06), rot_z=0.55, scale=0.88)
    v7.load_v7_asset("bark_debris_01", "V9_PatrolBarkDebris", loc=(-0.95, 0.25, 0.0), rot_deg=(0, 0, 22), target_height=0.26, darken_mult=0.65)
    v10.load_v10_isolated_asset("dead_tree_trunk_02", "V10_PatrolDeadTree1", loc=(-5.8, 17.5, 0.25), rot_deg=(0, 6, 18), target_max_dim=4.2, darken_mult=0.58)
    v10.load_v10_isolated_asset("dead_quiver_trunk",  "V10_PatrolDeadTree2", loc=( 1.8, 26.5, 0.35), rot_deg=(0, -4, -22), target_max_dim=4.4, darken_mult=0.56)
    v10.load_v10_isolated_asset("tree_stump_01",      "V10_PatrolStump",     loc=(-3.4, 8.6,  0.0),  rot_deg=(0, 0, 28), target_height=0.68, darken_mult=0.58)
    v10.load_v10_isolated_asset("namaqualand_boulder_02", "V10_PatrolRock",  loc=( 3.2, 4.4, -0.06), rot_deg=(0, 0, -40), target_height=0.46, darken_mult=0.55)
    v9env.make_v9_dense_wire_field("V9_PatrolWire", y_rows=[8.8, 10.6, 15.5], x_range=(-16.0, 16.0), base_z=0.02, haze_col=haze, seed=1917)
    # Continuous Connected CC0 Telegraph Line + Distant European Village (far left horizon!) + Rolling Farmland Horizon!
    v9env.make_v9_connected_telegraph_line("V9_PatrolCC0Tele", pts_xyz=[(-18, 18.5, 0.20), (-6, 19.0, 0.24), (6, 18.8, 0.22), (18, 18.4, 0.20)], height=4.4, darken_mult=0.55)
    v9env.make_v9_european_horizon_village("V9_PatrolEuroVillage", loc=(-18.5, 56.0, 0.55), rot_z_deg=-8.0, scale=0.58, include_church=True, haze_col=haze)
    v9env.make_v9_farmland_horizon_band("V9_PatrolFarmlandHorizon", y_start=42.0, y_end=240.0, x_half=220.0, z_base=0.45, z_rise=2.4, side=1, haze_col=haze)
    v9env.make_v9_diagonal_smoke_plume("V9_PatrolHorizonSmoke", loc=(7.5, 44.0, 5.2), length=10.5, radius=1.45, tilt_deg=-24.0, col_rgb=(0.18, 0.17, 0.20), density=1.7, f_start=F_START, f_end=F_END)

    # Authentic WWI Canvas Bell-Tent Sniper Camp (`skf_military_tent` auto-hook if downloaded, else sculpted bell tents!)
    bag_dk = v6.make_pbr_linen_sandbag_mat("V9_CampDarkBags", tint=(0.11, 0.11, 0.13), haze_col=haze, haze_amt=0.04)
    for bi, (tx, ty, ts, trz) in enumerate([
        (-1.85, 34.4, 0.90, 16.0), (1.75, 34.3, 0.94, -14.0), (3.8, 34.8, 0.92, -22.0), (-4.2, 35.2, 0.88, 12.0),
    ]):
        if v10.has_3d_asset("skf_military_tent"):
            v10.load_v10_isolated_asset("skf_military_tent", f"V10_CampTentSKF_{bi}", loc=(tx, ty, 0.26),
                                        rot_deg=(0, 0, trz), target_height=2.65 * ts, darken_mult=0.58)
        else:
            v9env.make_v9_ww1_bell_tent(f"V9_CampBellTent_{bi}", loc=(tx, ty, 0.26), scale=ts, rot_z_deg=trz,
                                        tint=(0.34, 0.30, 0.23), haze_col=haze)
    v6.make_curved_sandbag_arc("V9_CampSnipBags", center=(0.2, 31.35, 0.26), radius=1.08,
                               ang_start_deg=-155.0, ang_end_deg=-25.0, rows_count=7, bags_per_row=10,
                               bag_mat=bag_dk, step_z=0.145, jitter_seed=1917)
    # Dense wider foreground dark-charcoal sandbag bunker tier filling bottom 42% of `f1218` wall-to-wall (`REF f1218` exact!)
    v6.make_curved_sandbag_arc("V9_CampSnipFgBags", center=(0.2, 31.35, 0.18), radius=1.62,
                               ang_start_deg=-158.0, ang_end_deg=-22.0, rows_count=5, bags_per_row=13,
                               bag_mat=bag_dk, step_z=0.155, jitter_seed=1924)
    v10.load_v10_isolated_asset("old_military_crate", "V10_CampSnipCrate", loc=(1.55, 31.2, 0.26),
                                rot_deg=(0, 0, -24), keep_submeshes=["_a"], target_height=0.46, darken_mult=0.52)
    v7.load_v7_asset("ammo_box", "V9_CampSnipAmmo", loc=(1.42, 31.15, 0.72), rot_deg=(0, 0, 12), target_height=0.34, darken_mult=0.58)
    v10.load_v10_isolated_asset("metal_jerrycan_green", "V10_CampSnipJerry", loc=(-1.28, 31.4, 0.26),
                                rot_deg=(0, 0, 22), target_height=0.46, darken_mult=0.52)
    # Unified High-Craft Sculpted White-Hooded Hero Sniper rising cleanly above parapet w/ full rifle & chest sash (`REF f1218`!)
    _build_v9_hero_sniper("V9_CampHeroSniper", loc=(0.2, 31.45, 0.42), scale=1.0, with_rifle=True, cyan_eye_strength=6.5)

    # 2 V9DynamicRig German Stahlhelm Patrol Scouts (Right Scout dynamically lifts left knee high stepping over puddle @ f1170!)
    sl = v9.build_v9_char("V9_PatrolScoutL", loc=(-1.18, 6.2, 0.02), uniform_png="uni_german.png",
                          face_png="face_shock_wide.png", helmet_style="stahlhelm", scale=0.92,
                          ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.84, 0.54), rim_str=0.14)
    sr = v9.build_v9_char("V9_PatrolScoutR", loc=(0.15, 5.2, 0.02), uniform_png="uni_german.png",
                          face_png="face_shock_wide.png", helmet_style="stahlhelm", scale=0.96,
                          ambient_floor=(0.24, 0.26, 0.34), rim_col=(1.0, 0.84, 0.54), rim_str=0.14)
    for f in range(F_START, F_END + 1):
        u = (f - F_START) / float(F_END - F_START)
        step_lift = max(0.0, math.sin((f - 1152) * 0.14)) if 1152 <= f <= 1188 else 0.0
        v9.set_v9_pose(sl, f, hip_offset=(0, 0, 0.015 * math.sin(f * 0.15)), expected_ground_z=0.02)
        v9.set_v9_pose(sr, f,
                       root_loc=(0.45 - 0.60 * u, 5.8 - 1.0 * u, 0.02),
                       hip_offset=(0, 0, 0.04 * step_lift),
                       foot_l_local=(-0.34 * step_lift - 0.14 * (1 - step_lift), -0.10, 0.02 + 0.42 * step_lift),
                       foot_r_local=(0.14, 0.0, 0.02),
                       hand_l_local=(-0.34, -0.06, 0.96 + 0.12 * step_lift),
                       hand_r_local=(0.34, -0.06, 0.96 + 0.12 * step_lift),
                       expected_ground_z=0.02)

    # DYNAMIC RICKS CLIPS CAMERA: Patrol Check (`f1115..f1174`) -> HIGH-SPEED 30m FPV DRONE DIVE LANDING AT EXACT `REF f1218` MEDIUM FRAMING!
    smart_cam = sd.SmartRicksCamera("Cam_Act5C_V9", f_start=F_START, f_end=F_END)
    smart_cam.add_segment(1115, 1174, (-0.10, -3.90, 1.42), (-0.15, -3.45, 1.38), (-0.15, 3.0, 1.38), (-0.15, 3.0, 1.35), 32.0, 32.0, curve="ease_in_out")
    smart_cam.add_segment(1174, 1196, (-0.15, -3.45, 1.38), (0.35,  14.50, 3.85), (-0.15, 3.0, 1.35), (0.20, 31.2, 1.45), 32.0, 26.0, curve="smootherstep", roll0=0.0, roll1=3.0)
    smart_cam.add_segment(1196, 1216, (0.35,  14.50, 3.85), (0.14,  28.45, 1.38), (0.20, 31.2, 1.45), (0.22, 31.45, 1.50), 26.0, 34.5, curve="smootherstep", roll0=3.0, roll1=0.0)
    smart_cam.add_segment(1216, 1224, (0.14,  28.45, 1.38), (0.12,  28.60, 1.37), (0.22, 31.45, 1.50), (0.22, 31.45, 1.50), 34.5, 35.5, curve="linear", creep_hold=True)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)
    v9.audit_v9_animation_integrity([sl, sr], label="Act5C_Patrol")
    return sc


def _build_v9_hero_sniper(name="V9_HeroSniper", loc=(0.0, 0.0, 0.0), scale=1.0,
                          with_rifle=True, cyan_eye_strength=7.5):
    """Studio-Craft Sculpted Ricks Clips White-Hooded Sniper (`REF f1216 / f1218 / f1258` exact!):
    - Draped peaked white keffiyeh headscarf hood + lower face-wrap muffler + trailing chest sash + bold dark ink outline
    - Recessed arched charcoal eye-slit visor with furrowed hood brow, fierce squinted almond eyes, glowing electric-cyan
      iris & anime lens-flare cross (ZERO boxy marshmallow / robot visor!)
    - White cloth tunic + dark leather bandolier + ink arms gripping real CC0 `bolt_action_rifle_7_62` + gleaming brass scope!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc); root.scale = (scale, scale, scale)

    # Crisp sunlit off-white draped linen shader (cool blue-grey shadow shading + subtle cloth micro-bump!)
    cloth_m = bpy.data.materials.new(f"{name}_WhiteCloth")
    cloth_m.use_nodes = True; nt = cloth_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.94, 0.95, 0.98, 1.0); bsdf.inputs["Roughness"].default_value = 0.78
    tc = nt.nodes.new("ShaderNodeTexCoord"); n_w = nt.nodes.new("ShaderNodeTexNoise")
    n_w.inputs["Scale"].default_value = 42.0; n_w.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n_w.inputs["Vector"])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.08; bmp.inputs["Distance"].default_value = 0.006
    nt.links.new(n_w.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (0.90, 0.93, 0.98, 1.0); em.inputs["Strength"].default_value = 0.36
    mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs["Fac"].default_value = 0.34
    nt.links.new(bsdf.outputs["BSDF"], mx.inputs[1]); nt.links.new(em.outputs["Emission"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])

    shadow_cloth_m = v6.a.make_matte_mat(f"{name}_WrapShadow", (0.76, 0.80, 0.88), (0.46, 0.50, 0.60), rough=0.80)
    # Authentic cool shadowed slate-blue skin inside arched keffiyeh eye opening (`REF f1218 / f1258` exact!)
    slit_m   = v6.a.make_matte_mat(f"{name}_EyeSlit", (0.42, 0.50, 0.64), (0.18, 0.24, 0.36), rough=0.72)
    sclera_m = v6.a.make_emis_mat(f"{name}_EyeWhite", (0.96, 0.99, 1.0), strength=1.20)
    cyan_m   = v6.a.make_emis_mat(f"{name}_CyanIris", (0.28, 0.92, 1.0), strength=cyan_eye_strength)
    core_m   = v6.a.make_emis_mat(f"{name}_FlareCore", (0.94, 0.99, 1.0), strength=cyan_eye_strength * 1.55)
    pupil_m  = v6.a.make_matte_mat(f"{name}_RightPupil", (0.04, 0.14, 0.22), (0.01, 0.04, 0.08), rough=0.32)
    leather_m = v6.a.make_matte_mat(f"{name}_Bandolier", (0.22, 0.12, 0.06), (0.08, 0.04, 0.02), rough=0.58)
    ink_m = v6.get_limb_ink_mat()

    # 1. White Wrapped Torso Tunic (`z = 0.52..1.18`) + Diagonal Leather Bandolier + Draped Front Scarf Tail!
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.23, depth=0.66, location=(0.0, 0.02, 0.85))
    body = bpy.context.active_object; body.parent = root; body.scale = (1.06, 0.78, 1.0)
    for p in body.data.polygons: p.use_smooth = True
    body.data.materials.append(cloth_m); v6.add_solidify_ink(body, thickness=0.015)

    # Draped white scarf sash sweeping from right neck down over left chest (`REF f1218` iconic detail!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.10, -0.175, 0.88))
    sash = bpy.context.active_object; sash.parent = root; sash.scale = (0.14, 0.055, 0.44)
    sash.rotation_euler = Euler((0.06, 0.24, 0.12), 'XYZ')
    bv = sash.modifiers.new("Bv", 'BEVEL'); bv.width = 0.018; bv.segments = 2
    for p in sash.data.polygons: p.use_smooth = True
    sash.data.materials.append(cloth_m); v6.add_solidify_ink(sash, thickness=0.012)

    # Diagonal dark leather ammo strap across chest
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.05, -0.165, 0.88))
    strap = bpy.context.active_object; strap.parent = root; strap.scale = (0.065, 0.045, 0.62)
    strap.rotation_euler = Euler((0.0, -0.46, 0.0), 'XYZ'); strap.data.materials.append(leather_m)

    # 2. Sculpted Peaked White Keffiyeh Hood Head (`z = 1.48`, gracefully peaked cloth crown + draped cheek flaps!)
    bm_h = bmesh.new()
    bmesh.ops.create_uvsphere(bm_h, u_segments=36, v_segments=24, radius=0.335)
    for v in bm_h.verts:
        # Soft oval head widening slightly in X, flatter front/back
        v.co.x *= 1.12; v.co.y *= 0.88; v.co.z *= 1.04
        # Sculpt graceful rounded Bedouin keffiyeh arch crest (`REF f1218`: smooth curved dome, NOT pointy egg!)
        if v.co.z > 0.16:
            top_u = (v.co.z - 0.16) / 0.22
            v.co.z += 0.042 * (top_u ** 1.4) * math.exp(-((v.co.x / 0.30) ** 2))
            v.co.y += 0.025 * (top_u ** 1.4)
        elif v.co.z < -0.16:
            bot_u = (-0.16 - v.co.z) / 0.20
            v.co.x *= (1.0 + 0.14 * bot_u)
    bmesh.ops.recalc_face_normals(bm_h, faces=bm_h.faces)
    me_h = bpy.data.meshes.new(f"{name}_HoodMesh"); bm_h.to_mesh(me_h); bm_h.free()
    for p in me_h.polygons: p.use_smooth = True
    hood = bpy.data.objects.new(f"{name}_Hood", me_h); bpy.context.collection.objects.link(hood)
    hood.parent = root; hood.location = (0.0, 0.0, 1.48)
    hood.data.materials.append(cloth_m); v6.add_solidify_ink(hood, thickness=0.018)

    # Sleek lower face-wrap cloth hugging jaw tightly + curved ink forehead linen-wrap fold lines (`REF f1218 / f1258`!)
    bpy.ops.mesh.primitive_torus_add(major_segments=36, minor_segments=10, major_radius=0.315, minor_radius=0.038, location=(0.0, -0.02, 1.25))
    fw = bpy.context.active_object; fw.parent = root; fw.scale = (1.12, 0.88, 1.35)
    fw.rotation_euler = Euler((-0.08, 0.08, 0.0), 'XYZ')
    for p in fw.data.polygons: p.use_smooth = True
    fw.data.materials.append(cloth_m); v6.add_solidify_ink(fw, thickness=0.011)

    for fi_c, z_seam in enumerate((1.68, 1.78)):
        cd_s = bpy.data.curves.new(f"{name}_HoodSeam_{fi_c}C", 'CURVE'); cd_s.dimensions = '3D'; cd_s.bevel_depth = 0.0055
        sp_s = cd_s.splines.new('NURBS'); sp_s.points.add(2); sp_s.use_endpoint_u = True; sp_s.order_u = 3
        r_s = 0.34 if fi_c == 0 else 0.27
        sp_s.points[0].co = (-r_s * 0.85, -r_s * 0.45, z_seam - 0.06, 1.0)
        sp_s.points[1].co = (0.0,         -r_s * 0.92, z_seam + 0.04, 1.0)
        sp_s.points[2].co = ( r_s * 0.85, -r_s * 0.45, z_seam - 0.03, 1.0)
        so_s = bpy.data.objects.new(f"{name}_HoodSeam_{fi_c}", cd_s); bpy.context.collection.objects.link(so_s)
        so_s.parent = root; so_s.data.materials.append(ink_m)

    # 3. Large Dramatic Arched Slate-Blue Shadowed Eye Window framed by crisp curved black ink arch (`REF f1218 / f1258`!)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=20, radius=0.258, location=(0.0, -0.172, 1.50))
    vis = bpy.context.active_object; vis.parent = root; vis.scale = (1.12, 0.56, 0.56)
    for p in vis.data.polygons: p.use_smooth = True
    vis.data.materials.append(slit_m); v6.add_solidify_ink(vis, thickness=0.018)

    # Sleek Dark Furrowed Anime Eyebrows + Sharp Winged Upper Eyelashes inside the arched eye window (`REF f1258`!)
    for side_s in (-1.0, 1.0):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(side_s * 0.115, -0.320, 1.572))
        br = bpy.context.active_object; br.parent = root; br.scale = (0.16, 0.020, 0.022)
        br.rotation_euler = Euler((0.0, side_s * 0.22, -side_s * 0.16), 'XYZ')
        br.data.materials.append(ink_m)
        # Sharp curved black anime upper eyeliner contour hugging top of each eye!
        cd_el = bpy.data.curves.new(f"{name}_Eyeliner_{int(side_s)}C", 'CURVE'); cd_el.dimensions = '3D'; cd_el.bevel_depth = 0.0085
        sp_el = cd_el.splines.new('NURBS'); sp_el.points.add(2); sp_el.use_endpoint_u = True; sp_el.order_u = 3
        cx_e = side_s * 0.112
        sp_el.points[0].co = (cx_e - side_s * 0.075, -0.315, 1.500, 1.0)
        sp_el.points[1].co = (cx_e,                  -0.326, 1.535, 1.0)
        sp_el.points[2].co = (cx_e + side_s * 0.105, -0.305, 1.522, 1.0)
        el_o = bpy.data.objects.new(f"{name}_Eyeliner_{int(side_s)}", cd_el); bpy.context.collection.objects.link(el_o)
        el_o.parent = root; el_o.data.materials.append(ink_m)

    # 4. FIERCE ANIME EYES: Left Blazing Aquamarine-Cyan Eye + Crisp Sharp 4-Point White Diamond Star | Right Focused Eye!
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.076, location=(-0.112, -0.306, 1.495))
    el_w = bpy.context.active_object; el_w.parent = root; el_w.scale = (1.32, 0.24, 0.64)
    el_w.rotation_euler = Euler((0.0, 0.10, 0.18), 'XYZ'); el_w.data.materials.append(sclera_m)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=18, ring_count=12, radius=0.048, location=(-0.108, -0.320, 1.494))
    el_i = bpy.context.active_object; el_i.parent = root; el_i.scale = (1.12, 0.22, 0.85)
    el_i.visible_shadow = False; el_i.data.materials.append(cyan_m)
    # Razor-crisp 4-point white anime diamond star glint right on pupil (refined scale so iris & dark lashes stay sharp `REF f1258`!)
    for sx, sz in [(0.115, 0.0065), (0.0075, 0.088)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.5, location=(-0.108, -0.332, 1.494))
        fl = bpy.context.active_object; fl.parent = root; fl.scale = (sx, 0.008, sz)
        fl.visible_shadow = False; fl.data.materials.append(core_m)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.070, location=(0.112, -0.306, 1.495))
    er_w = bpy.context.active_object; er_w.parent = root; er_w.scale = (1.28, 0.24, 0.60)
    er_w.rotation_euler = Euler((0.0, -0.10, -0.18), 'XYZ'); er_w.data.materials.append(sclera_m)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.038, location=(0.108, -0.320, 1.494))
    er_p = bpy.context.active_object; er_p.parent = root; er_p.scale = (1.0, 0.22, 0.84)
    er_p.data.materials.append(pupil_m)

    # 5. Crisp Black Ink Arms + Real CC0 `bolt_action_rifle_7_62` + Gleaming Brass Scope!
    if with_rifle:
        rfl = v7.load_v7_asset("bolt_action_rifle_7_62", f"{name}_Rifle", loc=(0.24, -0.34, 1.02), rot_deg=(0, 6, 4), target_max_dim=1.28)
        if rfl: rfl.parent = root
        brass_m = v6.a.make_metal_mat(f"{name}_ScopeBrass", (0.94, 0.72, 0.24), 0.94, 0.18)
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.036, depth=0.36, location=(0.26, -0.34, 1.13))
        scp = bpy.context.active_object; scp.parent = root; scp.rotation_euler = Euler((0.0, math.pi / 2 + 0.08, 0.0), 'XYZ')
        for p in scp.data.polygons: p.use_smooth = True
        scp.data.materials.append(brass_m)
        for tag, pts in [
            ("ArmL", [(-0.22, -0.02, 1.06), (-0.20, -0.24, 0.92), (-0.02, -0.34, 0.99)]),
            ("ArmR", [( 0.22, -0.02, 1.06), ( 0.36, -0.22, 0.94), ( 0.42, -0.34, 1.02)]),
        ]:
            cd = bpy.data.curves.new(f"{name}_{tag}C", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.026; cd.bevel_resolution = 4
            sp = cd.splines.new('NURBS'); sp.points.add(2); sp.use_endpoint_u = True; sp.order_u = 3
            for pi, pt in enumerate(pts): sp.points[pi].co = (*pt, 1.0)
            ao = bpy.data.objects.new(f"{name}_{tag}", cd); bpy.context.collection.objects.link(ao)
            ao.parent = root; ao.data.materials.append(ink_m)
    return root


# ==================== 5D: BANDAGE SNIPER MEDIUM -> EXTREME CYAN-EYE MACRO (`f1225..f1267`) ====================

def build_act5d_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 1225, 1267
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # Match Act 5C (`f1218..f1224`) backlit golden sky + dark charcoal wall-to-wall AO sandbags for 100% SEAMLESS 5C->5D handoff (`REF f1230`!)
    v9env.setup_v9_backlit_morning_world(env_strength=0.44, sun_dir_xyz=(0.35, 0.90, 0.22))
    v6.add_sun("V9_SunSnipHero", rot_deg=(58, 12, -55), energy=5.8, col_rgb=(1.0, 0.90, 0.68), angle_deg=2.2)
    haze = (0.84, 0.85, 0.90)

    # 1. Unified High-Craft Sculpted White-Hooded Hero Sniper (scale=2.2 so macro & medium share razor-sharp 3D cloth & optics!)
    sniper = _build_v9_hero_sniper("V9_Act5DHeroSniper", loc=(0.0, 0.0, -3.26), scale=2.20, with_rifle=True, cyan_eye_strength=4.2)

    # 2. Medium-Shot Intro Set (`f1225..f1236`, matching `REF f1230` & seamless with `Act 5C f1218`!): dark charcoal dual-tier AO sandbags + bell tents!
    intro_grp = bpy.data.objects.new("V9_SniperIntroSet", None); bpy.context.collection.objects.link(intro_grp)
    bag_m = v6.make_pbr_linen_sandbag_mat("V9_SnipIntroBags", tint=(0.11, 0.11, 0.13), haze_col=haze, haze_amt=0.04)
    gnd_m = v6.make_pbr_wet_mud_mat("V9_SnipIntroMud", fg_tint=(0.24, 0.16, 0.11), bg_tint=(0.34, 0.24, 0.16), haze_amt=0.18)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 8.0, -3.26))
    gp = bpy.context.active_object; gp.parent = intro_grp; gp.scale = (56.0, 48.0, 1.0); gp.data.materials.append(gnd_m)
    bg_wall = v6.make_curved_sandbag_arc("V9_SnipFgBags", center=(0.0, 0.15, -3.26), radius=2.35,
                                         ang_start_deg=-155.0, ang_end_deg=-25.0, rows_count=7, bags_per_row=10,
                                         bag_mat=bag_m, step_z=0.31, jitter_seed=1917)
    for bch in bg_wall.children:
        bch.scale = (bch.scale.x * 1.65, bch.scale.y * 1.65, bch.scale.z * 1.65)
    bg_wall.parent = intro_grp
    bg_outer = v6.make_curved_sandbag_arc("V9_SnipFgBagsOuter", center=(0.0, 0.15, -3.40), radius=3.52,
                                          ang_start_deg=-158.0, ang_end_deg=-22.0, rows_count=5, bags_per_row=13,
                                          bag_mat=bag_m, step_z=0.33, jitter_seed=1924)
    for bch in bg_outer.children:
        bch.scale = (bch.scale.x * 1.72, bch.scale.y * 1.72, bch.scale.z * 1.72)
    bg_outer.parent = intro_grp
    for bi, (tx, ty, ts, trz) in enumerate([(-4.1, 6.8, 1.75, 16.0), (3.8, 6.5, 1.82, -14.0), (7.6, 8.2, 1.65, -22.0), (-7.8, 8.6, 1.58, 12.0)]):
        bt = v9env.make_v9_ww1_bell_tent(f"V9_SnipIntroTent_{bi}", loc=(tx, ty, -3.26), scale=ts, rot_z_deg=trz,
                                         tint=(0.34, 0.30, 0.23), haze_col=haze)
        bt.parent = intro_grp
    cr_i = v7.load_v7_asset("wooden_military_crate", "V9_SnipCampCrate", loc=(2.9, 1.8, -3.26), rot_deg=(0, 0, -24), target_height=1.05, darken_mult=0.52)
    if cr_i: cr_i.parent = intro_grp
    v6.key_vis_tree(intro_grp, F_START, True); v6.key_vis_tree(intro_grp, 1237, False)

    # 3. Animated Crackling Electric-Cyan Lightning Bolts (crisp multi-kink jagged anime-toon arcs!) & Stylized Toon-Matte Pebbles (`REF f1258`!)
    fx_grp = bpy.data.objects.new("V9_SniperMacroFX", None); bpy.context.collection.objects.link(fx_grp)
    bolt_m = v6.a.make_emis_mat("V9_CyanLightning", (0.54, 0.92, 1.0), strength=9.5)
    for bi, bpts in enumerate([
        [(-0.48, -0.78, 0.28), (-0.43, -0.78, 0.36), (-0.49, -0.78, 0.43), (-0.40, -0.78, 0.51), (-0.46, -0.78, 0.59), (-0.36, -0.78, 0.69), (-0.42, -0.78, 0.78), (-0.34, -0.78, 0.90)],
        [( 0.04, -0.78, 0.48), ( 0.11, -0.78, 0.56), ( 0.05, -0.78, 0.63), ( 0.14, -0.78, 0.72), ( 0.08, -0.78, 0.80), ( 0.18, -0.78, 0.92)],
        [(-0.16, -0.78, 0.44), (-0.23, -0.78, 0.52), (-0.15, -0.78, 0.60), (-0.24, -0.78, 0.68), (-0.17, -0.78, 0.78), (-0.23, -0.78, 0.88)],
        # Crisp jagged side crackle forks (`REF f1258` exact electric spark style!)
        [(-0.46, -0.78, 0.59), (-0.53, -0.78, 0.64), (-0.49, -0.78, 0.71), (-0.55, -0.78, 0.77)],
        [(-0.23, -0.78, 0.52), (-0.10, -0.78, 0.57), (-0.14, -0.78, 0.64), (-0.04, -0.78, 0.72)],
        [(-0.41, -0.78, -0.18), (-0.35, -0.78, -0.10), (-0.42, -0.78, -0.02), (-0.33, -0.78, 0.07)],
    ]):
        cd = bpy.data.curves.new(f"Bolt_{bi}", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.0028 if bi < 3 else 0.0020
        sp = cd.splines.new('POLY'); sp.points.add(len(bpts) - 1)
        for pi, pt in enumerate(bpts): sp.points[pi].co = (*pt, 1.0)
        bo = bpy.data.objects.new(f"BoltObj_{bi}", cd); bpy.context.collection.objects.link(bo)
        bo.parent = fx_grp; bo.visible_shadow = False; bo.data.materials.append(bolt_m)
        v6.add_solidify_ink(bo, thickness=0.0014)
        v6.key_scale(bo, 1237, (0.88, 0.88, 0.88)); v6.key_scale(bo, 1258, (1.06, 1.06, 1.06)); v6.key_scale(bo, 1267, (1.16, 1.16, 1.16))

    # 5 Levitating REAL Poly Haven `stone_01` Geological Focus Pebbles in Clean Stylized Toon-Matte (`REF f1258` — ZERO speckled PBR!)
    import v10_real3d_kit as v10
    rock_m = v6.make_hazed_matte("V11_SnipFloatRockToon", (0.44, 0.36, 0.30), rough=0.86, haze_amt=0.0)
    bs_rk = rock_m.node_tree.nodes.get("Principled BSDF")
    if bs_rk and "Specular IOR Level" in bs_rk.inputs:
        bs_rk.inputs["Specular IOR Level"].default_value = 0.10
    st_aid = "stone_01" if v10.has_3d_asset("stone_01") else "namaqualand_boulder_02"
    for ri, (rx, ry, rz, rs) in enumerate([(-0.46, -0.96, 0.36, 0.052), (0.04, -0.98, 0.32, 0.060), (-0.48, -0.96, -0.06, 0.048), (-0.42, -0.96, -0.34, 0.056), (0.03, -0.98, -0.26, 0.052)]):
        rk = v10.spawn_v11_glb_instance(
            st_aid, f"V11_SnipRock_{ri}", loc=(rx, ry, rz),
            rot_deg=(rx * 220, rz * 280, 30), target_dims=(rs * 2.2, rs * 1.6, rs * 1.8),
            parent=fx_grp, center_z=True, override_mat=rock_m,
        )
        if rk:
            v6.add_solidify_ink(rk, thickness=0.045)
            v6.key_loc(rk, 1237, (rx, ry, rz - 0.06)); v6.key_loc(rk, 1258, (rx, ry, rz)); v6.key_loc(rk, 1267, (rx, ry, rz + 0.06))
    v6.key_vis_tree(fx_grp, F_START, False); v6.key_vis_tree(fx_grp, 1237, True)

    # 4. 2-BEAT CAMERA: Hero Medium Behind Dark Sandbags & Bell Tents (`f1225..f1236`) -> Super-Tight Left-Eye Cyan Macro (`f1237..f1267`, `REF f1258`!)
    smart_cam = sd.SmartRicksCamera("Cam_Act5D_V9", f_start=F_START, f_end=F_END)
    smart_cam.add_segment(1225, 1236, (-0.12, -6.55, -0.78), (-0.08, -6.15, -0.72), (0.04, 0.0, -0.48), (0.04, 0.0, -0.44), 34.5, 36.0, curve="ease_in_out")
    smart_cam.add_segment(1237, 1258, (-0.16, -2.55, 0.12),  (-0.26, -2.12, 0.08),  (-0.18, 0.0, 0.04), (-0.22, 0.0, 0.04), 36.0, 39.5, curve="ease_in_out", roll0=-10.0, roll1=-14.0)
    smart_cam.add_segment(1258, 1267, (-0.26, -2.12, 0.08),  (-0.30, -1.94, 0.06),  (-0.22, 0.0, 0.04), (-0.24, 0.0, 0.04), 39.5, 42.0, curve="linear", roll0=-14.0, roll1=-16.0)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.14)
    return sc


# ==================== 5E: MATRIX/RICKS 3D ORBITING SUPERSONIC BULLET-TIME (`f1268..f1312`, `REF_FULL_05_ACT5EF.jpg`!) ====================

def build_act5e_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 1268, 1312
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # Rich Painterly Cumulus Golden Sunset Sky + Low Warm Grazing Sun (`REF f1285 / f1296 / f1308`!)
    v6.setup_v6_world("golden_sunset", glossy_reflects_sky=True)
    v6.add_sun("V9_SunBullet", rot_deg=(72, 14, -52), energy=7.2, col_rgb=(1.0, 0.78, 0.44), angle_deg=1.6)
    haze = (0.94, 0.84, 0.70)

    # 1. HIGH-POLY LATHE-TURNED GLOSSY COPPER-BRASS FMJ BOAT-TAIL RIFLE BULLET (`x = -0.58..+0.68`, rapid axial spin!)
    bul_root = bpy.data.objects.new("V9_HeroFMJBullet", None); bpy.context.collection.objects.link(bul_root)
    bul_root.location = Vector((0.0, 0.0, 1.55))
    bul_root.scale = (0.84, 0.80, 0.80)

    copper_m = v6.a.make_metal_mat("V9_BulletCopperFMJ", (0.74, 0.38, 0.12), 0.96, 0.14)
    crimp_m  = v6.a.make_metal_mat("V9_BulletCannelure", (0.48, 0.22, 0.07), 0.92, 0.26)
    base_m   = v6.a.make_metal_mat("V9_BulletLeadCore",  (0.32, 0.28, 0.24), 0.82, 0.38)

    # Authentic .303 / 7.92mm Mauser Spitzer Boat-Tail Lathe Profile (48 radial segments, sleek flush cannelure crimp groove!)
    profile_xr = [
        (-0.56, 0.00), (-0.56, 0.125), (-0.42, 0.165), (-0.20, 0.168),
        (-0.14, 0.168), (-0.12, 0.163), (-0.08, 0.163), (-0.06, 0.168),  # Subtle machined cannelure groove!
        ( 0.08, 0.168), ( 0.26, 0.150), ( 0.44, 0.106), ( 0.58, 0.052), ( 0.70, 0.008), ( 0.72, 0.00),
    ]
    bm_b = bmesh.new()
    n_seg = 48
    rings = []
    for x_p, r_p in profile_xr:
        if r_p <= 1e-4:
            rings.append([bm_b.verts.new((x_p, 0.0, 0.0))])
        else:
            rings.append([bm_b.verts.new((x_p, r_p * math.cos(i * math.tau / n_seg), r_p * math.sin(i * math.tau / n_seg))) for i in range(n_seg)])
    for ri in range(len(rings) - 1):
        r0, r1 = rings[ri], rings[ri + 1]
        m_idx = 1 if (4 <= ri <= 6) else (2 if ri == 0 else 0)
        if len(r0) == 1:
            for i in range(n_seg):
                f_b = bm_b.faces.new((r0[0], r1[(i + 1) % n_seg], r1[i])); f_b.material_index = m_idx
        elif len(r1) == 1:
            for i in range(n_seg):
                f_b = bm_b.faces.new((r0[i], r0[(i + 1) % n_seg], r1[0])); f_b.material_index = m_idx
        else:
            for i in range(n_seg):
                i2 = (i + 1) % n_seg
                f_b = bm_b.faces.new((r0[i], r0[i2], r1[i2], r1[i])); f_b.material_index = m_idx
    bmesh.ops.recalc_face_normals(bm_b, faces=bm_b.faces)
    me_b = bpy.data.meshes.new("V9_FMJBulletMesh"); bm_b.to_mesh(me_b); bm_b.free()
    for p in me_b.polygons: p.use_smooth = True
    bul_obj = bpy.data.objects.new("V9_FMJBulletBody", me_b); bpy.context.collection.objects.link(bul_obj)
    bul_obj.parent = bul_root
    bul_obj.data.materials.append(copper_m); bul_obj.data.materials.append(crimp_m); bul_obj.data.materials.append(base_m)

    # 2. TWIN GRACEFUL SPINNING WHITE HELICAL AERODYNAMIC VORTEX RIBBONS TRAILING BOAT-TAIL (`REF f1285 / f1296`!)
    rib_m = bpy.data.materials.new("V9_HelixAirRibbonM"); rib_m.use_nodes = True; rnt = rib_m.node_tree; rnt.nodes.clear()
    ro = rnt.nodes.new("ShaderNodeOutputMaterial")
    rem = rnt.nodes.new("ShaderNodeEmission"); rem.inputs["Color"].default_value = (1.0, 0.99, 0.96, 1.0); rem.inputs["Strength"].default_value = 3.2
    rtr = rnt.nodes.new("ShaderNodeBsdfTransparent")
    rmx = rnt.nodes.new("ShaderNodeMixShader"); rmx.inputs["Fac"].default_value = 0.58
    rnt.links.new(rtr.outputs["BSDF"], rmx.inputs[1]); rnt.links.new(rem.outputs["Emission"], rmx.inputs[2])
    rnt.links.new(rmx.outputs["Shader"], ro.inputs["Surface"])

    helix_piv = bpy.data.objects.new("V9_BulletHelixPivot", None); bpy.context.collection.objects.link(helix_piv)
    helix_piv.parent = bul_root
    for hi, ph0 in enumerate((0.0, math.pi)):
        cd_h = bpy.data.curves.new(f"V9_HelixRibbon_{hi}C", 'CURVE'); cd_h.dimensions = '3D'
        cd_h.bevel_depth = 0.022; cd_h.bevel_resolution = 3; cd_h.resolution_u = 12
        sp_h = cd_h.splines.new('NURBS'); n_pts = 20; sp_h.points.add(n_pts - 1); sp_h.use_endpoint_u = True; sp_h.order_u = 4
        for pi in range(n_pts):
            u = pi / float(n_pts - 1)
            hx = -0.45 - u * 4.2
            hr = 0.14 + 0.34 * (u ** 0.85)
            ang = ph0 + u * 8.2
            sp_h.points[pi].co = (hx, hr * math.cos(ang), hr * math.sin(ang), 1.0)
            sp_h.points[pi].radius = 0.35 + 0.95 * math.sin(u * math.pi)
        ho = bpy.data.objects.new(f"V9_HelixRibbon_{hi}", cd_h); bpy.context.collection.objects.link(ho)
        ho.parent = helix_piv; ho.visible_shadow = False; ho.data.materials.append(rib_m)

    # Rapid supersonic rifling spin (`bul_obj` + trailing double-helix vortex ribbons!)
    for f in range(F_START, F_END + 1):
        dt = f - F_START
        bul_obj.rotation_euler = Euler((dt * 0.95, 0.0, 0.0), 'XYZ'); bul_obj.keyframe_insert("rotation_euler", frame=f)
        helix_piv.rotation_euler = Euler((-dt * 0.42, 0.0, 0.0), 'XYZ'); helix_piv.keyframe_insert("rotation_euler", frame=f)

    # 3. HIGH-SPEED RUSHING BATTLEFIELD WORLD UNDERNEATH (`world_scroll` rushes past bullet at 18m/sec!)
    world_scroll = bpy.data.objects.new("V9_BulletWorldScroll", None); bpy.context.collection.objects.link(world_scroll)
    for f in (F_START, F_END):
        v6.key_loc(world_scroll, f, (-26.0 * ((f - F_START) / float(F_END - F_START)), 0.0, 0.0))

    # V9.13 Hyper-Real Dark Glossy Speed-Streaked Midnight-Umber Battlefield Highway (`World Position`, `REF f1296` 1:1!)
    smud_m = bpy.data.materials.new("V9_StreakMudM"); smud_m.use_nodes = True; snt = smud_m.node_tree; snt.nodes.clear()
    so = snt.nodes.new("ShaderNodeOutputMaterial"); sb = snt.nodes.new("ShaderNodeBsdfPrincipled")
    sgeom = snt.nodes.new("ShaderNodeNewGeometry"); smp = snt.nodes.new("ShaderNodeMapping")
    smp.inputs["Scale"].default_value = (0.055, 2.4, 1.0)
    snt.links.new(sgeom.outputs["Position"], smp.inputs["Vector"])
    sn = snt.nodes.new("ShaderNodeTexNoise"); sn.inputs["Scale"].default_value = 2.6; sn.inputs["Detail"].default_value = 5.0
    snt.links.new(smp.outputs["Vector"], sn.inputs["Vector"])
    srmp = snt.nodes.new("ShaderNodeValToRGB")
    srmp.color_ramp.elements[0].position = 0.28; srmp.color_ramp.elements[0].color = (0.008, 0.008, 0.012, 1.0)
    srmp.color_ramp.elements[1].position = 0.74; srmp.color_ramp.elements[1].color = (0.042, 0.028, 0.022, 1.0)
    snt.links.new(sn.outputs["Fac"], srmp.inputs["Fac"])
    snt.links.new(srmp.outputs["Color"], sb.inputs["Base Color"])
    rmr = snt.nodes.new("ShaderNodeMapRange"); rmr.inputs["From Min"].default_value = 0.32; rmr.inputs["From Max"].default_value = 0.68
    rmr.inputs["To Min"].default_value = 0.24; rmr.inputs["To Max"].default_value = 0.54; rmr.clamp = True
    snt.links.new(sn.outputs["Fac"], rmr.inputs["Value"]); snt.links.new(rmr.outputs["Result"], sb.inputs["Roughness"])
    if "Specular IOR Level" in sb.inputs:
        sb.inputs["Specular IOR Level"].default_value = 0.22
    if "Coat Weight" in sb.inputs:
        sb.inputs["Coat Weight"].default_value = 0.06; sb.inputs["Coat Roughness"].default_value = 0.22
    snt.links.new(sb.outputs["BSDF"], so.inputs["Surface"])
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(10.0, 20.0, 0.0))
    gp = bpy.context.active_object; gp.parent = world_scroll; gp.scale = (160.0, 90.0, 1.0); gp.data.materials.append(smud_m)

    # 12 Sleek Varied White-Silver Supersonic Motion-Streak Lines across dark rushing ground (`REF f1285 / f1296 / f1308`!)
    stk_m = v6.a.make_emis_mat("V9_BulletSpeedStreak", (1.0, 0.99, 0.96), strength=4.2)
    streak_specs = [
        (2.0, -0.6, 0.92, 5.5, 0.0055), (12.0, 1.2, 0.55, 6.5, 0.0065), (6.0, 3.2, 1.95, 5.0, 0.0050),
        (18.0, 0.5, 2.35, 4.8, 0.0050), (22.0, 2.4, 0.75, 7.0, 0.0065), (14.5, 0.4, 0.22, 7.5, 0.0070),
        (16.5, 2.1, 0.14, 8.0, 0.0075), (11.0, 4.2, 0.30, 8.5, 0.0070), (19.0, 5.8, 0.18, 9.0, 0.0075),
        (9.5, 1.6, 0.08, 6.5, 0.0065), (15.2, 3.4, 0.42, 6.0, 0.0055), (13.4, 2.8, 1.72, 5.4, 0.0045),
    ]
    for sx, sy, sz, slen, srad in streak_specs:
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=srad * 0.65, depth=slen, location=(sx, sy, sz))
        st = bpy.context.active_object; st.parent = world_scroll; st.visible_shadow = False
        st.rotation_euler = Euler((0.0, math.pi / 2, 0.0), 'XYZ'); st.data.materials.append(stk_m)

    # Panoramic Distant Golden-Sunset Battlefield Skyline + Curved Volumetric Smoke + Tiny WWI Kite Balloons (`REF f1285/f1296`!)
    v9env.make_v9_farmland_horizon_band("V9_BulFarmlandHorizon", y_start=48.0, y_end=250.0, x_half=240.0, z_base=0.45, z_rise=2.4, side=1, haze_col=haze)
    v9env.make_v9_connected_telegraph_line("V9_BulCC0Tele", pts_xyz=[(-18, 22, 0.05), (-4, 22.2, 0.08), (10, 22.0, 0.08), (24, 21.8, 0.05), (38, 21.5, 0.05)], height=4.0, darken_mult=0.52).parent = world_scroll
    v9env.make_v9_european_horizon_village("V9_BulEuroVillage", loc=(10.0, 82.0, 0.65), rot_z_deg=-8.0, scale=0.40, include_church=True, haze_col=haze).parent = world_scroll
    import v10_real3d_kit as v10
    v10.spawn_v11_glb_instance("pf_ruined_gable", "V11_BulRuinsA", loc=(28.0, 76.0, 0.35), rot_deg=(0, 0, -18),
                               target_height=3.4, parent=world_scroll, darken_mult=0.48, haze_col=haze, haze_fac=0.68)
    v10.spawn_v11_glb_instance("pf_bell_tower", "V11_BulRuinsB", loc=(34.0, 80.0, 0.35), rot_deg=(0, 0, 12),
                               target_height=4.4, parent=world_scroll, darken_mult=0.48, haze_col=haze, haze_fac=0.70)
    for sm_nm, sm_loc, sm_t in [
        ("V9_BulVolSmoke1", (4.0,  40.0, 5.2), 34.0),
        ("V9_BulVolSmoke2", (18.0, 44.0, 5.5), 38.0),
        ("V9_BulVolSmoke3", (32.0, 42.0, 5.0), 32.0),
    ]:
        sm = v9env.make_v9_diagonal_smoke_plume(sm_nm, loc=sm_loc, length=11.0, radius=1.55, tilt_deg=sm_t, col_rgb=(0.56, 0.50, 0.56), density=0.58, f_start=F_START, f_end=F_END)
        sm.parent = world_scroll
    bln_m = v6.a.make_emis_mat("V9_BulSkyBalloon", (0.98, 0.96, 0.92), strength=1.05)
    for bi, (bx, by, bz) in enumerate([(2.0, 52.0, 11.5), (16.0, 58.0, 12.8)]):
        v10.spawn_v11_glb_instance(
            "pf_barrage_balloon", f"V11_BulBalloon_{bi}", loc=(bx, by, bz), rot_deg=(6, 4, -80),
            keep_submeshes=["balloon"], target_dims=(1.35, 2.75, 1.35), parent=world_scroll,
            center_z=True, override_mat=bln_m,
        )

    # 4. TRUE 3D ORBITING BULLET-TIME CAMERA (`f1268` front-side -> `f1285` crisp profile -> `f1296..f1312` rear-3/4 chase + +15° banking Dutch roll!)
    smart_cam = sd.SmartRicksCamera("Cam_Act5E_V9", f_start=F_START, f_end=F_END)
    smart_cam.add_segment(1268, 1286, (0.35, -3.15, 1.72), (0.04, -2.85, 1.62), (0.04, 0.0, 1.54), (0.02, 0.0, 1.54), 34.0, 35.0, curve="ease_in_out", roll0=-2.0, roll1=3.5)
    smart_cam.add_segment(1286, 1300, (0.04, -2.85, 1.62), (-1.15, -2.55, 1.78), (0.02, 0.0, 1.54), (0.06, 0.0, 1.52), 35.0, 33.0, curve="smootherstep", roll0=3.5, roll1=12.5)
    smart_cam.add_segment(1300, 1312, (-1.15, -2.55, 1.78), (-1.85, -2.15, 1.92), (0.06, 0.0, 1.52), (0.12, 0.0, 1.50), 33.0, 30.0, curve="ease_out", roll0=12.5, roll1=16.5)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.14)
    return sc


# ==================== 5F: 20-ROUND BARK EXPLOSION + DUCKING GERMANS (`f1326`) ====================

def build_act5f_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 1313, 1494
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    v6.setup_v6_world("golden_sunset", glossy_reflects_sky=True)
    v6.add_sun("V9_SunBurst", rot_deg=(64, 16, -54), energy=6.5, col_rgb=(1.0, 0.80, 0.46), angle_deg=1.8)

    haze = (0.94, 0.84, 0.70)
    bark_mat = v9env.make_v9_crisp_bark_mat("V9_BurstBark", ridge_col=(0.82, 0.68, 0.42), crevice_col=(0.04, 0.03, 0.03))
    mud_mat = v9env.make_v9_wet_clay_puddle_mat("V9_BurstWetClay", puddle_z=-0.08, dry_col=(0.28, 0.14, 0.09),
                                                wet_col=(0.12, 0.07, 0.06), water_col=(0.06, 0.07, 0.11),
                                                haze_col=haze, haze_start=14.0, haze_end=56.0, haze_amt=0.36)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V9_BurstBags", tint=(0.48, 0.30, 0.16), haze_col=haze, haze_amt=0.08)
    dark_w = v6.make_hazed_matte("V9_BurstWood", (0.24, 0.15, 0.09), 0.88, haze, 10, 48, 0.34)

    terrain = v8.make_cratered_battlefield_terrain(
        "V9_BurstCraterMud", mat=mud_mat, size_x=64.0, size_y=56.0, center=(0.0, 12.0), nx=96, ny=84,
        flat_zone_xy=(-2.2, 2.5, -1.5, 4.8),
        craters=[(-0.5, 1.0, 2.4, 0.28), (-3.6, 5.2, 2.8, 0.52), (4.2, 6.2, 3.0, 0.56)],
        ridge_y=18.0, ridge_amp=1.30, seed=1918
    )
    v9env.make_v9_dense_wire_field("V9_BurstWire", y_rows=[8.4, 10.6, 14.2], x_range=(-16.0, 16.0), base_z=0.02, haze_col=haze, seed=1918)
    v9env.make_v9_connected_telegraph_line("V9_BurstCC0Tele", pts_xyz=[(-14, 17.0, 0.2), (-4, 17.4, 0.25), (6, 17.2, 0.22), (16, 16.8, 0.2)], height=4.0, darken_mult=0.55)
    v9env.make_v9_european_horizon_village("V9_BurstEuroVillage", loc=(18.5, 72.0, 0.72), rot_z_deg=-12.0, scale=0.42, include_church=True, haze_col=haze)
    v9env.make_v9_farmland_horizon_band("V9_BurstFarmlandHorizon", y_start=38.0, y_end=240.0, x_half=220.0, z_base=0.65, z_rise=2.4, side=1, haze_col=haze)
    v9env.make_v9_diagonal_smoke_plume("V9_BurstHorizonSmoke", loc=(14.5, 52.0, 5.8), length=11.0, radius=1.45, tilt_deg=-24.0, col_rgb=(0.38, 0.32, 0.36), density=1.35, f_start=F_START, f_end=F_END)
    import v10_real3d_kit as v10
    v10.load_v10_isolated_asset("dead_tree_trunk_02", "V10_BurstDeadLog", loc=(-5.8, 11.5, 0.05), rot_deg=(0, 6, 26), target_max_dim=4.2, darken_mult=0.56)
    v10.load_v10_isolated_asset("tree_stump_02",      "V10_BurstStump",   loc=( 4.4,  9.2, 0.02), rot_deg=(0, 0, -34), target_height=0.68, darken_mult=0.56)
    v10.load_v10_isolated_asset("old_military_crate", "V10_BurstCrate",   loc=( 1.92, 1.35, 0.0), rot_deg=(0, 0, -22), keep_submeshes=["_a"], target_height=0.40, darken_mult=0.60)
    v10.load_v10_isolated_asset("old_gas_mask",       "V10_BurstMask",    loc=( 1.55, 0.72, 0.0), rot_deg=(0, 0, 35),  target_height=0.28, darken_mult=0.62)

    # Hero Fake Tree + REAL JAGGED SHATTERED-BARK TEARDROP CAVITY exposing RECESSED DARK GUNMETAL STEEL CORE (`f1320..f1494`, exact `f1475` REF!)
    v6.make_v5_braided_tree("V9_BurstTree", bark_mat, loc=(-0.45, 3.6, -0.05), height=5.4, v_notch=False)
    cavity_root = bpy.data.objects.new("V9_BlastedBarkCrater", None); bpy.context.collection.objects.link(cavity_root)
    # Positioned cleanly flush on front face of sculpted bark flutes (`y=2.99`) so jagged teardrop opening & steel core are 100% unobstructed!
    cavity_root.location = Vector((-0.44, 2.99, 2.04))

    steel_in_m = v6.a.make_metal_mat("V9_ExposedSteelArmor", (0.24, 0.25, 0.27), 0.65, 0.44)
    seam_lip_m = v6.a.make_metal_mat("V9_SteelSeamLip", (0.68, 0.64, 0.56), 0.72, 0.30)
    wood_tear_m = v6.a.make_matte_mat("V9_TornInnerWood", (0.88, 0.60, 0.26), (0.48, 0.28, 0.10), rough=0.76)
    rim_dark_m = v6.a.make_matte_mat("V9_TornBarkCavityRim", (0.032, 0.016, 0.010), (0.008, 0.005, 0.004), rough=0.95)

    # 1. Build organic asymmetric vertical wood-fiber tear (`bmesh` — tall jagged vertical wood splinters at top/bottom, tight ragged bark sides, ZERO symmetric cartoon star!)
    bm = bmesh.new()
    n_pts = 28
    rng_c = random.Random(1917)
    outer_ring, mid_ring, inner_ring = [], [], []
    for i in range(n_pts):
        ang = (i / float(n_pts)) * math.tau
        ca, sa = math.cos(ang), math.sin(ang)
        # Vertical grain splintering: elongated sharp wood shards at top/bottom (`abs(sa)` high), narrow torn edge on left/right!
        vert_spike = 0.24 * (abs(sa) ** 2.4) * rng_c.uniform(0.35, 1.35)
        rand_jag   = rng_c.uniform(-0.08, 0.14)
        rx_o = 0.165 * (1.0 + rand_jag)
        rz_o = 0.365 * (1.0 + vert_spike + rand_jag * 0.7)
        rx_i = 0.115 * (1.0 + rng_c.uniform(-0.08, 0.08))
        rz_i = 0.255 * (1.0 + rng_c.uniform(-0.07, 0.10))
        xo, zo = rx_o * ca, rz_o * sa
        xi, zi = rx_i * ca, rz_i * sa
        yo_curve = 0.58 * (xo * xo)
        yi_curve = 0.58 * (xi * xi)
        # Outer border tucks tightly INTO bark (+0.075), torn wood lip sits flush with bark ridges (-0.022), dark recessed shadow throat (+0.015)!
        outer_ring.append(bm.verts.new((xo, yo_curve + 0.075, zo)))
        mid_ring.append(bm.verts.new((xi * 1.15, yi_curve - 0.024, zi * 1.16)))
        inner_ring.append(bm.verts.new((xi * 0.94, yi_curve + 0.012, zi * 0.94)))
    for i in range(n_pts):
        j = (i + 1) % n_pts
        f_out = bm.faces.new((outer_ring[i], outer_ring[j], mid_ring[j], mid_ring[i]))
        f_out.material_index = 0
        f_in = bm.faces.new((mid_ring[i], mid_ring[j], inner_ring[j], inner_ring[i]))
        f_in.material_index = 1
    me_rim = bpy.data.meshes.new("V9_JaggedSplinterRimMesh")
    bm.to_mesh(me_rim); bm.free()
    rim_obj = bpy.data.objects.new("V9_JaggedSplinterRim", me_rim); bpy.context.collection.objects.link(rim_obj)
    rim_obj.parent = cavity_root
    rim_obj.data.materials.append(wood_tear_m)
    rim_obj.data.materials.append(rim_dark_m)

    # 2. Dark recessed oval cavity backdrop (`y=-0.002`) + curved dark gunmetal-grey armored steel core (`y=-0.012`) flush inside the tear!
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=1.0, location=(0.0, -0.002, 0.0))
    cav_bg = bpy.context.active_object; cav_bg.name = "V9_CraterDarkBackdrop"; cav_bg.parent = cavity_root
    cav_bg.scale = (0.125, 0.014, 0.275); cav_bg.data.materials.append(rim_dark_m)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=1.0, location=(0.0, -0.014, -0.01))
    armor_c = bpy.context.active_object; armor_c.name = "V9_RecessedSteelCore"; armor_c.parent = cavity_root
    armor_c.scale = (0.098, 0.018, 0.228)
    for p in armor_c.data.polygons: p.use_smooth = True
    armor_c.data.materials.append(steel_in_m)
    # Crisp horizontal steel flange/seam lip right across the upper-middle of the exposed steel core (`REF f1475` signature detail!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.032, 0.075))
    s_lip = bpy.context.active_object; s_lip.name = "V9_SteelCoreSeamLip"; s_lip.parent = cavity_root
    s_lip.scale = (0.19, 0.018, 0.018); s_lip.data.materials.append(seam_lip_m)
    # 3 smaller grazed wood bullet-nick scars higher on the trunk (`REF f1420` detail!)
    for s_idx, (sx, sy, sz, ssx, ssz) in enumerate([(-0.14, 0.04, 0.72, 0.055, 0.085), (0.10, 0.03, 1.10, 0.048, 0.072), (-0.08, 0.03, -0.45, 0.045, 0.068)]):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1.0, location=(sx, sy, sz))
        sc_o = bpy.context.active_object; sc_o.parent = cavity_root; sc_o.scale = (ssx, 0.022, ssz); sc_o.data.materials.append(wood_tear_m)
    v6.key_vis_tree(cavity_root, F_START, False); v6.key_vis_tree(cavity_root, 1320, True)

    # Foreground sandbag foxhole + 2 V9DynamicRig Germans: startled (`f1313..1319`) -> violent duck (`f1320..1358`) -> peek (`f1365`) -> stand up staggered & baffled (`f1410..1455`, exact `f1420` REF!)
    v6.make_curved_sandbag_arc("V9_DuckFoxhole", center=(0.85, 1.35, 0.0), radius=0.92,
                               ang_start_deg=-155.0, ang_end_deg=-25.0, rows_count=3, bags_per_row=7, bag_mat=bag_mat)
    dg1 = v9.build_v9_char("V9_DuckGerman1", loc=(0.56, 1.25, -0.10), uniform_png="uni_german.png",
                           face_png="face_shock_wide.png", helmet_style="stahlhelm", scale=0.80, show_legs=True,
                           ambient_floor=(0.26, 0.24, 0.26), rim_col=(1.0, 0.78, 0.42), rim_str=0.16,
                           extra_faces=["face_shock_wide.png", "face_brace_clench_clean.png", "face_worried_wavy.png", "face_officer_deadpan.png"])
    dg2 = v9.build_v9_char("V9_DuckGerman2", loc=(1.12, 1.48, -0.08), uniform_png="uni_german.png",
                           face_png="face_shock_wide.png", helmet_style="stahlhelm", scale=0.80, show_legs=True,
                           ambient_floor=(0.26, 0.24, 0.26), rim_col=(1.0, 0.78, 0.42), rim_str=0.16,
                           extra_faces=["face_shock_wide.png", "face_brace_clench_clean.png", "face_worried_wavy.png", "face_officer_deadpan.png"])
    v9.schedule_faces_with_blinks(dg1, [(F_START, "face_shock_wide.png"), (1320, "face_brace_clench_clean.png"), (1362, "face_worried_wavy.png"), (1412, "face_worried_wavy.png")])
    v9.schedule_faces_with_blinks(dg2, [(F_START, "face_shock_wide.png"), (1320, "face_brace_clench_clean.png"), (1364, "face_worried_wavy.png"), (1410, "face_officer_deadpan.png")])
    for f in range(F_START, F_END + 1):
        du = v9.interp_track(f, [(F_START, 0.0, "hold"), (1319, 0.0, "expo_out"), (1323, 1.0, "hold"),
                                 (1358, 1.0, "smooth"), (1372, 0.25, "hold"), (1402, 0.25, "out_back"), (1414, -0.35, "hold"), (F_END, -0.35)])
        shrug_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (1404, 0.0, "out_back"), (1416, 1.0, "hold"), (F_END, 1.0)])
        ear_u = max(0.0, du)
        # dg1 (front-left): ducks plugging ears -> peeks -> rises confused throwing BOTH arms UP wide in a bewildered shrug (`f1420` REF!)
        dg1_hl = Vector((-0.26, -0.06, 1.08)).lerp(Vector((-0.28, -0.06, 1.32)), ear_u).lerp(Vector((-0.56, -0.10, 1.66)), shrug_u)
        dg1_hr = Vector((0.26, -0.06, 1.08)).lerp(Vector((0.28, -0.06, 1.32)), ear_u).lerp(Vector((0.48, -0.10, 1.56)), shrug_u)
        # dg2 (back-right): climbs up noticeably taller behind dg1 (`+0.38m`!) staring deadpan with arms out at sides (`f1420` REF!)
        dg2_hl = Vector((-0.26, -0.06, 1.08)).lerp(Vector((-0.28, -0.06, 1.34)), ear_u).lerp(Vector((-0.46, -0.06, 1.24)), shrug_u)
        dg2_hr = Vector((0.26, -0.06, 1.08)).lerp(Vector((0.28, -0.06, 1.34)), ear_u).lerp(Vector((0.52, -0.06, 1.28)), shrug_u)

        v9.set_v9_pose(dg1, f, hip_offset=(0, 0, -0.22 * du), hip_rot=(0.16 * ear_u, 0.05, 0),
                       head_rot=(-0.06 * shrug_u, 0.04 * shrug_u, 0.08 * shrug_u),
                       hand_l_local=dg1_hl, hand_r_local=dg1_hr,
                       elbow_pole_l=Vector((-1.15, -0.25, 0.25 - 0.45 * shrug_u)), elbow_pole_r=Vector((1.15, -0.25, 0.25 - 0.45 * shrug_u)),
                       expected_ground_z=-0.10)
        v9.set_v9_pose(dg2, f, root_loc=(1.12, 1.48, -0.08 + 0.44 * shrug_u),
                       hip_offset=(0, 0, -0.22 * ear_u), hip_rot=(0.14 * ear_u, -0.04, 0),
                       head_rot=(0.0, 0.0, -0.14 * shrug_u),
                       hand_l_local=dg2_hl, hand_r_local=dg2_hr,
                       elbow_pole_l=Vector((-1.15, -0.25, 0.25 - 0.30 * shrug_u)), elbow_pole_r=Vector((1.15, -0.25, 0.25 - 0.30 * shrug_u)),
                       expected_ground_z=-0.08 + 0.44 * shrug_u)

    # 36 FLAT CURVED JAGGED BARK SLABS (incl. 8 hero slabs tumbling RIGHT ONTO FOREGROUND SANDBAGS @ f1334-f1340!) + 14 GOLDEN SPARKS!
    # Extended physics end to `f1392` w/ stronger gravity `-12.8` so 100% of chips settle on mud/sandbags — ZERO mid-air hover at `f1420`!
    rng = random.Random(1916)
    spark_m = v6.a.make_emis_mat("V9_ArmorSpark", (1.0, 0.88, 0.38), strength=24.0)
    slab_outer_m = v6.a.make_matte_mat("V9_BarkSlabOuter", (0.64, 0.44, 0.22), (0.28, 0.18, 0.08), rough=0.80)
    slab_inner_m = v6.a.make_matte_mat("V9_BarkSlabInner", (0.90, 0.72, 0.40), (0.52, 0.38, 0.18), rough=0.74)
    burst_p0 = Vector((-0.42, 2.98, 2.02))
    for si in range(50):
        if si < 14:
            # Bright metallic ricochet spark needle (`f1320..f1325`)
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.025, radius2=0.003, depth=rng.uniform(0.18, 0.42), location=burst_p0)
            sp = bpy.context.active_object; sp.data.materials.append(spark_m)
            sp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
            v9.animate_parabolic_tumble(sp, 1320, 1327, burst_p0,
                                        Vector((rng.uniform(-4.5, 4.5), rng.uniform(-2.8, 0.2), rng.uniform(0.4, 4.8))),
                                        gravity=-9.5, ground_z=0.04, bounce=0.1, spin_vel=(0.3, 0.3, 0.2), hide_after=True)
        elif si < 22:
            # 8 HERO FOREGROUND BARK SLABS exploding forward straight over & settling onto the German sandbag foxhole (`f1320..f1390`)!
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=burst_p0)
            sp = bpy.context.active_object
            sp.scale = (rng.uniform(0.14, 0.34), rng.uniform(0.018, 0.032), rng.uniform(0.08, 0.22))
            sp.data.materials.append(slab_inner_m if si % 2 else slab_outer_m)
            sp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
            v9.animate_parabolic_tumble(sp, 1320, 1392, burst_p0,
                                        Vector((rng.uniform(0.8, 2.8), rng.uniform(-3.4, -1.9), rng.uniform(1.6, 3.6))),
                                        gravity=-12.8, ground_z=0.08, bounce=0.16, spin_vel=(0.24, 0.30, 0.22), hide_after=False)
        else:
            # 28 WIDE CURVED BARK CHUNKS & SPLINTERS blasting outward across the sunset frame & settling cleanly by `f1390`!
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=burst_p0)
            sp = bpy.context.active_object
            sp.scale = (rng.uniform(0.08, 0.38), rng.uniform(0.016, 0.032), rng.uniform(0.04, 0.16))
            sp.data.materials.append(slab_outer_m if si % 3 else slab_inner_m)
            sp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
            v9.animate_parabolic_tumble(sp, 1320, 1392, burst_p0,
                                        Vector((rng.uniform(-4.4, 4.8), rng.uniform(-1.8, 0.8), rng.uniform(0.8, 4.6))),
                                        gravity=-12.8, ground_z=0.04, bounce=0.14, spin_vel=(0.22, 0.28, 0.20), hide_after=False)

    # Expanding Volumetric Golden Sawdust Cloud billowing smoothly across the trunk (`f1320 -> f1340` exact REF!)
    puff = v9env.add_v9_golden_parapet_haze("V9_BurstDustPuff", loc=(-0.15, 2.95, 2.15), scale=(0.8, 0.8, 0.9), density=0.46)
    v6.key_vis_tree(puff, F_START, False); v6.key_vis_tree(puff, 1320, True); v6.key_vis_tree(puff, 1348, False)
    v6.key_scale(puff, 1320, (0.85, 0.75, 0.95)); v6.key_loc(puff, 1320, (-0.35, 2.95, 2.08))
    v6.key_scale(puff, 1326, (2.40, 1.45, 2.20)); v6.key_loc(puff, 1326, (0.10, 2.95, 2.35))
    v6.key_scale(puff, 1336, (4.10, 1.85, 3.30)); v6.key_loc(puff, 1336, (0.65, 2.95, 2.65))

    # CONTINUOUS CAMERA: Bark Explosion (`f1320..f1365`) -> Scouts Stand Up Confused (`f1420`!) -> TIGHT MACRO INTO SHATTERED CRATER (`f1475`!)
    smart_cam = sd.SmartRicksCamera("Cam_Act5F_V9", f_start=F_START, f_end=F_END)
    smart_cam.add_segment(1313, 1365, (0.15, -4.60, 1.88), (0.15, -4.40, 1.85), (0.05, 3.60, 2.15), (0.05, 3.60, 2.15), 32.0, 32.2, curve="ease_in_out")
    smart_cam.add_segment(1365, 1438, (0.15, -4.40, 1.85), (0.40, -2.55, 1.65), (0.05, 3.60, 2.15), (0.38, 2.10, 1.72), 32.2, 34.0, curve="smootherstep")
    smart_cam.add_segment(1438, 1494, (0.40, -2.55, 1.65), (-0.44, 1.56, 2.04), (0.38, 2.10, 1.72), (-0.44, 3.09, 2.04), 34.0, 56.0, curve="smootherstep")
    smart_cam.add_impact_kick(1320, amp_xy=0.058, amp_z=0.040, roll_deg=0.65, duration=7)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)
    v9.audit_v9_animation_integrity([dg1, dg2], label="Act5F_BarkBurst")
    return sc


if __name__ == "__main__":
    mode = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "review_5a"
    raw_rev = r"E:\remotion-tmp\v9_act5_review_raw"
    out_rev = r"e:\Animation\animated-shorts-kit\code\out\v9_act5_review"
    os.makedirs(raw_rev, exist_ok=True); os.makedirs(out_rev, exist_ok=True)
    jobs = {
        "review_5a": (build_act5a_v9, 1012, "v9_a5_f1012", "day"),
        "review_5b": (build_act5b_v9, 1058, "v9_a5_f1058", "bunker"),
        "review_5c": (build_act5c_v9, 1170, "v9_a5_f1170", "day"),
        "review_5d": (build_act5d_v9, 1258, "v9_a5_f1258", "day"),
        "review_5e": (build_act5e_v9, 1292, "v9_a5_f1292", "sunset"),
        "review_5f": (build_act5f_v9, 1326, "v9_a5_f1326", "sunset"),
    }
    fn, fno, nm, pr = jobs[mode]
    sc = fn(w=540, h=960, samples=24, motion_blur=False)
    v6.render_frames_batch(sc, {fno: (nm, pr)}, raw_rev, out_rev)
    print(f"ACT5_V9_{mode.upper()}_DONE")

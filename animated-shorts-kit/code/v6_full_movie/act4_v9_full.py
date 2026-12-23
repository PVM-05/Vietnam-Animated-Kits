"""ACT 4 V9 FULL RICKS-GRADE ANIMATION & ENVIRONMENT LOOK-DEV (f0695-f0955, 8.7s @ 30fps).

Three modular scene builders (short isolated GPU renders -> ZERO OOM, `use_persistent_data=False`):
  - Part 1 (`build_act4_p1_sunrise_binos`, f0695..f0748 — audited at `f0732`):
    Sunrise Drone Fly-Over along Fake Tree Shadow -> 3 V9DynamicRig German Stahlhelm Soldiers Staring Over Sandbags
    with smooth 3D Binocular Lift (`f0726-f0730`), staggered wide-eyed reactions (`f0729`, `f0731`), giant diagonal tree shadow,
    white observation balloon, splintered dead trees, foreground red tin can & grass tufts!

  - Part 2 (`build_act4_p2_periscope`, f0749..f0815 — audited at `f0765` & `f0799`):
    COMPLETE CONTINUOUS 1-TAKE SHOT S2-C:
      * Interior German trench fire-step with slatted floor duckboards, plank wall, harsh sunlit diagonal split,
        TWO tall riveted steel-gray box periscopes wrapped in tan canvas + crossed ropes, black swivel collar!
      * Foreground V9DynamicRig bored German soldier sipping steaming white enamel coffee mug w/ cobalt-blue rim
        (`f0778-f0783`) + 2 undulating white translucent steam ribbons + Midground bored German!
      * Continuous 3D crane-up & 110° clockwise orbit past helmet & parapet to macro close-up of real Cycles 45° mirror
        reflecting No Man's Land + barbed wire + FAKE TREE DEAD-CENTER (`f0799` exact!) + tiny kite balloon overhead!

  - Part 3 (`build_act4_p3_bunker`, f0816..f0955 — audited at `f0835`, `f0930`, `f0948`):
    COMPLETE CONTINUOUS 1-TAKE SHOT S2-D:
      * Battlefield surface with reflective sky-blue puddles, ruined gothic spire + 3 smoke plumes (`f0835`!)
      * 4-layer Geological Earth Cutaway strata (dark topsoil -> rust loam -> golden cracked clay -> beige sandy subsoil!)
      * Continuous crane-down 20ft underground into Studio Command Bunker (`f0930`!) -> 4 V9DynamicRig grounded Germans
        (officers straighten upright `f0887-f0892` w/ synchronized blink `f0891`, sentry turns head `f0907-f0909`)!
      * Continuous dolly push-in to Tight Close-Up on grim Pickelhaube General (`face_general_grim.png`, both arms planted
        flat on parchment war map!) with 3D miniature fake-tree chess piece, tin soldiers, blocks, rulers & blue inkwell (`f0948`!)

Usage:
  blender -b --factory-startup --python-exit-code 1 --python act4_v9_full.py -- review_p1
  blender -b --factory-startup --python-exit-code 1 --python act4_v9_full.py -- review_p2
  blender -b --factory-startup --python-exit-code 1 --python act4_v9_full.py -- review_p3
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler, Matrix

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
    if motion_blur:
        sc.render.motion_blur_shutter = 0.16


# ==============================================================================
# PART 1: SUNRISE SHADOW FLY-OVER & 3 GERMAN SOLDIERS W/ BINOCULARS (f0695..f0748)
# ==============================================================================

def build_act4_p1_sunrise_binos(w=540, h=960, samples=24, motion_blur=False):
    """Exact `act4_sunrise_binos_f0732.png` with V9DynamicRig 3D Binocular Lift & Staggered Reactions!"""
    F_START, F_END = 695, 748
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    v6.setup_v6_world("sunrise_band")
    v6.add_sun("V9_SunSunrise", rot_deg=(68, -10, 44), energy=6.5, col_rgb=(1.0, 0.84, 0.50), angle_deg=1.8)

    haze_col = (0.78, 0.82, 0.90)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V9_BinosLinen", tint=(0.82, 0.70, 0.44), haze_col=haze_col, haze_amt=0.14)
    far_bag_mat = v6.make_pbr_linen_sandbag_mat("V9_FarLinenWhite", tint=(0.86, 0.86, 0.90), haze_col=haze_col, haze_amt=0.45)
    trench_floor = v6.make_pbr_wet_mud_mat("V9_BinosFgClayMud", fg_tint=(0.36, 0.21, 0.13), bg_tint=(0.32, 0.20, 0.14),
                                           haze_col=haze_col, haze_amt=0.14, scale=0.35)
    dust_hill = v6.make_pbr_wet_mud_mat("V9_BinosDustHills", fg_tint=(0.60, 0.54, 0.48), bg_tint=(0.64, 0.62, 0.60),
                                        haze_col=haze_col, haze_amt=0.56, scale=0.28)
    bark_grey = v9env.make_v9_crisp_bark_mat("V9_BinosDeadBark", ridge_col=(0.56, 0.48, 0.42),
                                             crevice_col=(0.06, 0.05, 0.06), haze_col=haze_col, haze_amt=0.35)
    pale_splinter = v6.make_hazed_matte("V9_PaleSplinter", (0.94, 0.90, 0.80), 0.82, haze_col, 8, 44, 0.28)
    dark_wood = v6.make_hazed_matte("V9_PostWood", (0.36, 0.22, 0.14), 0.88, haze_col, 8, 44, 0.32)
    bino_rim = v6.a.make_matte_mat("V9_BinoDarkRim", (0.14, 0.16, 0.19), (0.05, 0.055, 0.065), rough=0.46, spec=0.30)
    steel_mat = v6.a.make_metal_mat("V9_BinoSteel", (0.12, 0.13, 0.16), 0.45, 0.40)

    fg_list, mg_list, bg_list = [], [], []
    # Extended smooth mud ground (`y = -21..+3`) so `f0705` opening flyover (`cam_y = -12.68`) has ZERO bottom sky gap!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -9.0, 0.0))
    fg_fl = bpy.context.active_object; fg_fl.scale = (26.0, 24.0, 1.0); fg_fl.data.materials.append(trench_floor)

    terrain = v8.make_cratered_battlefield_terrain(
        "V9_BinosCraterHills", mat=dust_hill, size_x=52.0, size_y=36.0, center=(0.0, 20.5), nx=72, ny=56,
        flat_zone_xy=(-2.5, 2.5, -1.0, 3.5),
        craters=[(-4.2, 8.0, 3.0, 0.52), (4.6, 9.5, 3.4, 0.60), (-1.8, 15.0, 3.8, 0.72), (6.5, 17.5, 4.2, 0.80)],
        ridge_y=18.0, ridge_amp=1.55, seed=1917
    )
    terrain.location.z = 0.72

    mg_list.append(v6.make_highpoly_sandbag_wall("V9_FrontParapet", loc=(0.0, 0.0, 0.01), cols_range=range(-6, 7), rows_count=5,
                                                 bag_mat=bag_mat, step_x=0.58, step_z=0.185, jitter_seed=1917, subsurf_lvl=2))
    bg_list.append(v6.make_highpoly_sandbag_wall("V9_RearParapet", loc=(0.0, 4.8, 0.80), cols_range=range(-12, 13), rows_count=3,
                                                 bag_mat=far_bag_mat, step_x=0.62, step_z=0.19, jitter_seed=2026, subsurf_lvl=1))
    fg_list.append(v6.make_concertina_barbed_wire("V9_FrontConcertina", loc=(0.0, -0.52, 0.0), length=3.4, n_coils=10, radius=0.35))

    # V11.3 REAL Poly Haven `russian_food_cans_01` + grass tufts + pebbles + silhouetted No Man's Land midground obstacles (`REF f0705`!)
    import v10_real3d_kit as v10
    tin = v10.load_v10_isolated_asset("russian_food_cans_01", "V11_BinoFgRationCan",
                                      loc=(-0.56, -1.18, 0.0), rot_deg=(0, 0, 26),
                                      target_height=0.14, darken_mult=0.86)
    if tin: fg_list.append(tin)
    grass_m = v6.a.make_matte_mat("V9_GrassTuft", (0.86, 0.78, 0.38), (0.44, 0.38, 0.16))
    for gx, gy in [(-0.88, -1.35), (-0.76, -1.42), (-0.64, -1.30), (0.72, -1.45)]:
        for ang in (-0.35, 0.0, 0.32):
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.012, radius2=0.002, depth=0.22, location=(gx, gy, 0.10))
            gr = bpy.context.active_object; gr.rotation_euler = Euler((0, ang, 0), 'XYZ'); gr.data.materials.append(grass_m)
    fg_list.append(v8.scatter_ground_debris("V9_BinosClods", center=(0.0, -1.15), radius_xy=(1.5, 0.65),
                                            count=20, base_z=0.0, mat=dark_wood, size_range=(0.02, 0.05), seed=1917))
    # Silhouetted midground Polyfork WWI obstacles flanking No Man's Land corridor (`REF f0705` opening sunrise fly-over!)
    for bi_m, (aid_m, b_loc, b_rz, b_dims) in enumerate([
        ("pf_field_barricade", (-2.15, -4.60, 0.0),  18.0, (2.25, 1.05, 1.05)),
        ("pf_barbed_fence",    ( 2.35, -3.40, 0.0), -14.0, (2.65, 0.85, 1.02)),
        ("pf_field_barricade", (-1.85, -2.05, 0.0),  -8.0, (1.95, 0.92, 0.92)),
    ]):
        ob_m = v10.spawn_v11_glb_instance(aid_m, f"V11_BinoMidObst_{bi_m}", loc=b_loc, rot_deg=(0, 0, b_rz),
                                          target_dims=b_dims, override_mat=dark_wood)
        if ob_m: mg_list.append(ob_m)

    # Real Foreground Sunlit Fake Tree at `(0.76, -9.5, 0.0)` framing right ~32% of `f0705` (`cam_y=-12.68`, exact `REF f0705`!)
    # Camera rockets cleanly past its left flank (`0.42m` clearance) and leaves it `5.35m` behind camera on `f0725/f0738`!
    bark_fg = v9env.make_v9_crisp_bark_mat("V9_BinosFgFakeTreeBark", ridge_col=(0.94, 0.78, 0.50),
                                           crevice_col=(0.04, 0.03, 0.035), haze_col=haze_col, haze_amt=0.04)
    fg_fake_tree = v6.make_v5_braided_tree("V9_BinosOpeningFakeTree", bark_fg, loc=(0.76, -9.5, 0.0), height=6.4, v_notch=False)
    fg_list.append(fg_fake_tree)
    # Tight-spread warm sunrise key bounce illuminating ONLY the foreground opening Fake Tree trunk (`REF f0705` crisp golden bark w/ deep flutes!)
    ld_ft = bpy.data.lights.new("V9_OpeningTreeSunKey", type='AREA')
    ld_ft.energy = 320.0; ld_ft.color = (1.0, 0.84, 0.52); ld_ft.size = 1.6
    try: ld_ft.spread = math.radians(38.0)
    except Exception: pass
    lo_ft = bpy.data.objects.new("V9_OpeningTreeSunKey", ld_ft); bpy.context.collection.objects.link(lo_ft)
    lo_ft.location = Vector((-3.2, -12.6, 3.6))
    lo_ft.rotation_euler = (Vector((0.76, -9.5, 2.3)) - lo_ft.location).to_track_quat('-Z', 'Y').to_euler()

    # Giant Fake Tree Sunrise Shadow Casters (real opaque-shadow cubes casting crisp diagonal tree crown shadow across sandbags & foreground!)
    sh_mat = v6.a.make_matte_mat("V9_ShadowCasterM", (0.20, 0.14, 0.08), (0.08, 0.05, 0.03))
    for nm_sh, pl, ps, ry in [
        ("V9_OffcamCrownShadow", (1.65, -1.45, 1.55), (2.40, 0.65, 1.15), 0.02),
        ("V9_OffcamJaggedTwigL", (0.52, -1.40, 1.78), (0.65, 0.40, 0.52), -0.35),
        ("V9_OffcamFloorTrunk",  (3.10, -2.35, 0.90), (2.75, 2.25, 1.80), 0.0),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        sc_o = bpy.context.active_object; sc_o.name = nm_sh; sc_o.scale = ps
        sc_o.rotation_euler = Euler((0, ry, 0), 'XYZ'); sc_o.visible_camera = False; sc_o.data.materials.append(sh_mat)

    import v10_real3d_kit as v10
    for wx in (-1.38, 1.38):
        po = v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"V11_BinoPost_{wx:+.1f}",
                                        loc=(wx, 0.45, 0.85), rot_deg=(0, 90, 0),
                                        target_dims=(1.75, 0.16, 0.16), center_z=True, override_mat=dark_wood)
        if po: mg_list.append(po)

    # 3 V9DynamicRig GERMAN STAHLHELM SOLDIERS (Smooth binocular raise `f0726-f0730` + staggered reactions!)
    gl = v9.build_v9_char("V9_GermanLeft", loc=(-0.86, 0.48, -0.14), uniform_png="uni_german.png",
                          face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.92, show_legs=False,
                          ambient_floor=(0.22, 0.24, 0.32), rim_col=(1.0, 0.62, 0.38), rim_str=0.16,
                          extra_faces=["face_officer_deadpan.png", "face_shock_wide.png"])
    gm = v9.build_v9_char("V9_GermanCenterBinos", loc=(0.0, 0.44, -0.24), uniform_png="uni_german.png",
                          face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.92, show_legs=False,
                          ambient_floor=(0.22, 0.24, 0.32), rim_col=(1.0, 0.62, 0.38), rim_str=0.16,
                          extra_faces=["face_officer_deadpan.png", "face_focus_bino.png"])
    gr_c = v9.build_v9_char("V9_GermanRight", loc=(0.86, 0.50, -0.34), uniform_png="uni_german.png",
                            face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.90, show_legs=False,
                            ambient_floor=(0.22, 0.24, 0.32), rim_col=(1.0, 0.62, 0.38), rim_str=0.16,
                            extra_faces=["face_officer_deadpan.png", "face_shock_wide.png"])

    v9.schedule_faces_with_blinks(gl,   [(F_START, "face_officer_deadpan.png"), (729, "face_shock_wide.png")])
    v9.schedule_faces_with_blinks(gm,   [(F_START, "face_officer_deadpan.png"), (729, "face_focus_bino.png")])
    v9.schedule_faces_with_blinks(gr_c, [(F_START, "face_officer_deadpan.png"), (731, "face_shock_wide.png")])

    # 3D Twin-Barrel Military Binoculars animated smoothly from sandbag rest (`f0725`) up onto eyes (`f0730..f0748`)!
    bino_root = bpy.data.objects.new("V9_CenterBinosRoot", None); bpy.context.collection.objects.link(bino_root)
    bino_mesh = v6.a.make_3d_front_binoculars(bino_root, loc=(0.0, 0.0, 0.0), brass_mat=bino_rim, steel_mat=steel_mat)
    bino_mesh.scale = (0.80, 0.82, 0.80)

    for f in range(F_START, F_END + 1):
        raise_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (725, 0.0, "out_back"), (730, 1.0, "hold"), (F_END, 1.0)])
        br = 0.012 * math.sin(f * 0.16)
        # Binoculars travel smoothly from `(0, 0.16, 0.92)` up to eyes `(0, 0.25, 1.37)`!
        b_loc = Vector((0.0, 0.16, 0.92)).lerp(Vector((0.0, 0.25, 1.37 + br)), raise_u)
        bino_root.location = b_loc; bino_root.keyframe_insert("location", frame=f)

        v9.set_v9_pose(gl, f, hip_offset=(0, 0, br), hip_rot=(0, 0.04, 0),
                       hand_l_local=(-0.28, -0.10, 0.96 + 0.06 * raise_u), hand_r_local=(0.30, -0.12, 0.98 + 0.08 * raise_u))
        v9.set_v9_pose(gm, f, hip_offset=(0, 0, br),
                       hand_l_world=b_loc + Vector((-0.18, -0.02, -0.02)),
                       hand_r_world=b_loc + Vector((0.18, -0.02, -0.02)),
                       elbow_pole_l=Vector((-0.90, -0.55, -0.35)), elbow_pole_r=Vector((0.90, -0.55, -0.35)))
        v9.set_v9_pose(gr_c, f, hip_offset=(0, 0, br * 0.8), hip_rot=(0, -0.04, 0),
                       hand_l_local=(-0.28, -0.10, 0.94), hand_r_local=(0.28, -0.10, 0.94))

    for nm, loc_t, ht, rd, ly in [
        ("BgTreeL1", (-2.6, 9.5, 1.0), 4.6, 0.24, 0.08),
        ("BgTreeL2", (-4.4, 15.0, 1.3), 3.9, 0.20, -0.06),
        ("BgTreeMid", (-0.9, 22.0, 1.8), 4.5, 0.16, -0.08),
        ("BgTreeR1", (3.1, 10.2, 1.1), 5.6, 0.26, -0.08),
        ("BgTreeR2", (1.6, 17.5, 1.5), 3.3, 0.16, 0.05),
        ("BgTreeFarR", (3.8, 5.2, 0.9), 6.2, 0.34, 0.02),
    ]:
        bg_list.append(v6.make_splintered_bg_tree(nm, loc_t, height=ht, radius=rd, lean_y=ly, bark_mat=bark_grey, pale_mat=pale_splinter))
    bg_list.append(v9env.make_v9_connected_telegraph_line(
        "V9_BinoCC0Tele", pts_xyz=[(-6.5, 11.0, 0.72), (-2.6, 11.2, 0.72), (2.6, 11.0, 0.72), (6.8, 10.8, 0.72)],
        height=3.4, darken_mult=0.52
    ))
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_BinoFarmlandHorizon", y_start=34.0, y_end=240.0, x_half=220.0, z_base=1.55, z_rise=2.4, side=1, haze_col=haze_col))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_BinoEuroVillage", loc=(-11.5, 52.0, 1.85), rot_z_deg=12.0, scale=0.48, include_church=True, haze_col=haze_col))
    for aid, nm, lp, rz, th in [
        ("ammo_box",   "V9_BinoFgAmmo", (1.28, -1.05, 0.0), -18, 0.34),
        ("can_rusted", "V9_BinoFgCan2", (0.48, -1.25, 0.0), 32,  0.14),
    ]:
        pr = v7.load_v7_asset(aid, nm, loc=lp, rot_deg=(0, 0, rz), target_height=th, darken_mult=0.68)
        if pr: fg_list.append(pr)
    bg_list.append(v8.make_chevaux_de_frise("V9_BinoX1", loc=(-2.2, 6.2, 0.85), length=2.4, rot_z_deg=10, wood_mat=dark_wood))
    bg_list.append(v8.make_chevaux_de_frise("V9_BinoX2", loc=(2.4, 6.5, 0.85), length=2.4, rot_z_deg=-12, wood_mat=dark_wood))

    # V11 REAL Polyfork `pf_barrage_balloon` White WWI Observation Kite Balloon (`REF f0732` — ZERO UV spheres!)
    bln_m = v6.make_hazed_matte("V9_WhiteBalloon", (0.96, 0.95, 0.94), 0.72, haze_col, 14, 58, 0.24)
    bln_root = v10.load_v10_isolated_asset(
        "pf_barrage_balloon", "V9_ObsBalloon", loc=(0.35, 31.0, 8.2), rot_deg=(5, 7, -115),
        keep_submeshes=["balloon"], target_dims=(2.0, 4.1, 2.0), center_z=True,
        override_mat=bln_m, preferred_skf_id="skf_caquot_balloon",
    )
    if bln_root: bg_list.append(bln_root)

    smart_cam = sd.SmartRicksCamera("Cam_Act4P1", f_start=F_START, f_end=F_END)
    # Epic sunrise fly-over right past Fake Tree (`f0705` tree looms along right 35%!) -> glides smoothly onto 3 Germans (`f0725/f0738`)!
    smart_cam.add_segment(695, 722, (-0.15, -15.8, 2.28), (0.0, -4.15, 1.62), (0.18, 0.60, 1.38), (0.0, 0.60, 1.08), 30.0, 36.0, curve="smootherstep")
    smart_cam.add_segment(722, 748, (0.0, -4.15, 1.62),   (0.02, -4.10, 1.61),(0.0, 0.60, 1.08), (0.0, 0.60, 1.08), 36.0, 36.2, curve="linear", creep_hold=True)
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.44, 1.25)), fstop=2.8)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act4P1_Binos")
    v9.audit_v9_animation_integrity([gl, gm, gr_c], label="Act4P1_Binos")
    return sc


# ==============================================================================
# PART 2: INTERIOR TRENCH PERISCOPES + STEAMING COFFEE SIP -> 45° MIRROR MACRO (f0749..f0815)
# ==============================================================================

def _make_enamel_coffee_mug(name="V9_EnamelMug"):
    """V11 100% Real-GLB White Enamel Camp Coffee Mug (`pf_office_mug` + cobalt-blue rim accent + 2 steam ribbons, `REF f0765`!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    white_m = v6.a.make_matte_mat(f"{name}_W", (0.96, 0.96, 0.97), (0.72, 0.74, 0.78), rough=0.22, spec=0.65)
    bsdf_w = white_m.node_tree.nodes.get("Principled BSDF")
    if bsdf_w and "Emission Color" in bsdf_w.inputs:
        bsdf_w.inputs["Emission Color"].default_value = (0.94, 0.95, 0.98, 1.0)
        bsdf_w.inputs["Emission Strength"].default_value = 0.24
    blue_m = v6.a.make_matte_mat(f"{name}_RimBlue", (0.14, 0.36, 0.86), (0.06, 0.16, 0.42), rough=0.24)

    v10.spawn_v11_glb_instance("pf_office_mug", f"{name}_GLB", loc=(0, 0, 0), rot_deg=(0, 0, 180),
                               target_dims=(0.175, 0.145, 0.148), parent=root,
                               center_z=True, override_mat=white_m)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.068, minor_radius=0.0085, major_segments=20, minor_segments=8, location=(0.012, 0, 0.072))
    rim = bpy.context.active_object; rim.parent = root; rim.data.materials.append(blue_m)

    # Two wispy translucent white sinuous steam ribbons rising continuously upward (`f0765` exact!)
    st_m = bpy.data.materials.new(f"{name}_SteamM")
    st_m.use_nodes = True; nts = st_m.node_tree; nts.nodes.clear()
    os_n = nts.nodes.new("ShaderNodeOutputMaterial")
    em_s = nts.nodes.new("ShaderNodeEmission"); em_s.inputs["Color"].default_value = (0.96, 0.97, 1.0, 1.0); em_s.inputs["Strength"].default_value = 1.4
    tr_s = nts.nodes.new("ShaderNodeBsdfTransparent")
    mx_s = nts.nodes.new("ShaderNodeMixShader"); mx_s.inputs["Fac"].default_value = 0.42
    nts.links.new(tr_s.outputs["BSDF"], mx_s.inputs[1]); nts.links.new(em_s.outputs["Emission"], mx_s.inputs[2])
    nts.links.new(mx_s.outputs["Shader"], os_n.inputs["Surface"])

    ribbons = []
    for ri, rx in enumerate((-0.022, 0.022)):
        cd = bpy.data.curves.new(f"{name}_Steam_{ri}", 'CURVE'); cd.dimensions = '3D'
        cd.bevel_depth = 0.011; cd.resolution_u = 12
        sp = cd.splines.new('NURBS'); sp.points.add(3); sp.use_endpoint_u = True; sp.order_u = 3
        for k in range(4):
            sp.points[k].co = (rx + 0.018 * math.sin(k * 1.4 + ri), 0.0, 0.09 + k * 0.11, 1.0)
        ro = bpy.data.objects.new(f"{name}_SteamObj_{ri}", cd); bpy.context.collection.objects.link(ro)
        ro.parent = root; ro.visible_shadow = False; ro.data.materials.append(st_m)
        ribbons.append((ro, sp, rx, ri))
    return root, ribbons


def _make_tall_trench_periscope(name, loc, rot_z=0.0, with_optical_mirror=False, mirror_pitch=0.005):
    """V10 Exact `REF f0765`/`f0805` Tall Riveted Slate-Blue Sheet-Metal Trench Periscope w/ Tan Canvas & X-Laced Hemp Rope!"""
    if with_optical_mirror:
        peri, mir = v7.make_v7_periscope_studio(name, loc=(loc[0], loc[1], loc[2] + 1.34), rot_z=rot_z, mirror_pitch=mirror_pitch)
        return peri, mir
    else:
        import v10_real3d_kit as v10
        return v10.make_v10_hero_trench_periscope(name, loc=loc, rot_z=rot_z), None


def build_act4_p2_periscope(w=540, h=960, samples=24, motion_blur=False):
    """Exact `f0765` Interior Trench Coffee Sip -> Continuous Crane-Up & Orbit to `f0799` Optical 45° Mirror Reflecting Fake Tree!"""
    F_START, F_END = 749, 815
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # Rich vivid cobalt blue morning sky with crisp sculptural cel clouds (`glossy_reflects_sky=True` for real Cycles 45° mirror!)
    v6.setup_v6_world("sunrise_band", glossy_reflects_sky=True)
    v6.add_sun("V9_SunPeri", rot_deg=(54, -14, 52), energy=6.0, col_rgb=(1.0, 0.88, 0.62), angle_deg=2.0)

    haze = (0.76, 0.82, 0.92)
    # Matte dark No Man's Land mud inside optical mirror (ZERO blown-out white glare!)
    mud_m = v6.make_hazed_matte("V9_PeriMud", (0.22, 0.12, 0.08), rough=0.92, haze_col=haze, start_m=18.0, end_m=62.0, haze_amt=0.24)
    bark_m = v9env.make_v9_crisp_bark_mat("V9_PeriFakeBark", ridge_col=(1.00, 0.86, 0.56), crevice_col=(0.14, 0.10, 0.09))
    bag_m = v6.make_pbr_linen_sandbag_mat("V9_PeriBags", tint=(0.82, 0.74, 0.52), haze_col=haze, haze_amt=0.10)
    # V9.12b Dark weathered WWI timber trench duckboards & slate-charcoal trench revetment wall (`REF f0765` exact!)
    plank_m = v6.make_pbr_planks_mat("V9_PeriTrenchWood", tint=(0.24, 0.22, 0.20))
    dark_step_m = v6.make_pbr_planks_mat("V9_PeriFireStep", tint=(0.22, 0.13, 0.08))
    post_m = v6.make_hazed_matte("V9_PeriPost", (0.22, 0.13, 0.08), 0.88, haze, 6, 36, 0.06)

    terrain = v8.make_cratered_battlefield_terrain(
        "V9_PeriTerrain", mat=mud_m, size_x=88.0, size_y=88.0, center=(4.0, -2.0), nx=84, ny=84,
        flat_zone_xy=(-4.5, 4.5, -3.5, 4.0),
        craters=[(11.5, -11.5, 3.2, 0.45), (15.5, -12.0, 3.5, 0.50), (14.0, -17.5, 4.0, 0.55)],
        ridge_y=24.0, ridge_amp=1.0, seed=1915
    )

    # V10 HERO INTERIOR CURVED MULTI-PLANK WWI TRENCH + BACK-LEFT STAIRWAY + RIVETED ROPE-LACED PERISCOPES (`REF f0765` 1:1!)
    import v10_real3d_kit as v10
    t_off = Vector((-6.5, 0.0, 0.0))
    # Warm sunlit bounce fill inside trench corridor + golden sunlight spill hitting curved far-left duckboard corner & stairs (`REF f0765`!)
    v6.add_point_light("V9_PeriTrenchFill", tuple(t_off + Vector((-0.85, 0.85, 1.48))), energy=82.0, col_rgb=(1.0, 0.88, 0.72), radius=0.95)
    v6.add_point_light("V10_PeriCornerSunSpill", tuple(t_off + Vector((-1.15, 3.45, 1.38))), energy=185.0, col_rgb=(1.0, 0.72, 0.36), radius=0.65)
    curved_trench = v10.make_v10_curved_ww1_trench("V10_CurvedPeriTrench", loc=tuple(t_off), bag_mat=bag_m)
    dk_t = curved_trench; fstep = curved_trench; twall = curved_trench; bags_main = curved_trench; bags_back = curved_trench
    # Two tall riveted slate-blue sheet-metal / canvas-wrapped / X-laced hemp-rope periscopes (`REF f0765` exact!)
    peri_int1, _ = _make_tall_trench_periscope("V9_IntPeriscope1", loc=tuple(t_off + Vector((0.20, 0.36, 0.04))), rot_z=0.0, with_optical_mirror=False)
    peri_int2, _ = _make_tall_trench_periscope("V9_IntPeriscope2", loc=tuple(t_off + Vector((0.20, 2.08, 0.02))), rot_z=0.0, with_optical_mirror=False)

    # HERO OPTICAL MIRROR PERISCOPE MACRO STAGE (`X = 0` — pitched gently upward `-0.048` so vivid blue cloudy sky fills top 55% of mirror!)
    peri1, mir1 = _make_tall_trench_periscope("V9_HeroPeriscope1", loc=(-0.22, 0.54, 0.0), rot_z=0.26, with_optical_mirror=True, mirror_pitch=-0.048)
    trench_w_m = v8.make_riveted_trench_wall("V9_RivetedWallMacro", loc=(0.12, 0.66, 0.0), num_panels=8, panel_w=0.30, height=1.22, rot_z_deg=-4)
    bags_m_r = v6.make_highpoly_sandbag_wall("V9_MacroBagsStack", loc=(1.55, 2.35, 0.22), cols_range=range(-2, 3), rows_count=4,
                                             bag_mat=bag_m, step_x=0.52, step_z=0.175, jitter_seed=1915, subsurf_lvl=2)
    # Bored German Stahlhelm tucked down below right parapet so `f0805` 45° mirror stays unobstructed (`REF f0805`!)
    peek_ger = v9.build_v9_char("V9_PeriPeekGerman", loc=(1.18, 1.35, -0.18), uniform_png="uni_german.png",
                                face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.82, show_legs=False,
                                ambient_floor=(0.24, 0.26, 0.32), rim_col=(1.0, 0.86, 0.56), rim_str=0.14)
    v9.set_v9_pose(peek_ger, 799, hip_offset=(0, 0, 0.01), hand_l_local=(-0.24, -0.06, 0.85), hand_r_local=(0.24, -0.06, 0.85))
    v9.set_v9_pose(peek_ger, 815, hip_offset=(0, 0, 0.03), hand_l_local=(-0.24, -0.06, 0.85), hand_r_local=(0.24, -0.06, 0.85))
    # Hide stray right-edge peeking scout cleanly during 45° mirror macro (`REF f0805` clean wooden wall + sky!)
    v6.key_vis_tree(peek_ger["root"], 749, True)
    v6.key_vis_tree(peek_ger["root"], 792, False)

    # REFLECTED WORLD BEHIND CAMERA (sunlit golden Fake Tree + vivid cloudy sky + dark mud/barbed wire inside 45° mirror on `f0805`!)
    ref_tree = v6.make_v5_braided_tree("V9_ReflectedFakeTree", bark_m, loc=(18.6, -18.4, 0.25), height=4.9, v_notch=False)
    ref_tree.rotation_euler = Euler((0.0, 0.10, 0.0), 'XYZ')
    # Dedicated warm golden sunrise bounce lighting the mirror-facing flank of `V9_ReflectedFakeTree` (`REF f0805` glowing golden trunk!)
    ld_rt = bpy.data.lights.new("V9_RefTreeSunBounce", type='AREA')
    ld_rt.energy = 3200.0; ld_rt.color = (1.0, 0.86, 0.54); ld_rt.size = 2.6
    try: ld_rt.spread = math.radians(48.0)
    except Exception: pass
    lo_rt = bpy.data.objects.new("V9_RefTreeSunBounce", ld_rt); bpy.context.collection.objects.link(lo_rt)
    lo_rt.location = Vector((12.4, -12.8, 4.4))
    lo_rt.rotation_euler = (Vector((18.6, -18.4, 2.4)) - lo_rt.location).to_track_quat('-Z', 'Y').to_euler()
    rng_p = random.Random(1915)
    for row_d in (11.2, 13.8, 16.2):
        for k in range(-2, 3):
            px = row_d + k * 2.2
            py = -row_d + k * 2.2
            v10.spawn_v11_glb_instance("pf_barbed_fence", f"V11_RefWireRow_{int(row_d)}_{k}",
                                       loc=(px, py, 0.0), rot_deg=(0, 0, 45.0),
                                       target_dims=(3.2, 0.95, 1.15), override_mat=post_m)
    bw1 = v6.make_concertina_barbed_wire("V9_RefWire1", loc=(12.4, -12.2, 0.0), length=11.5, n_coils=28, radius=0.38)
    bw1.rotation_euler = Euler((0, 0, math.radians(45.0)), 'XYZ')
    # V11 REAL Polyfork `pf_barrage_balloon` White WWI Observation Kite Balloon (`REF f0799` — ZERO UV spheres!)
    bln_m = v6.a.make_emis_mat("V9_PeriSkyBalloonM", (0.98, 0.98, 1.0), strength=1.15)
    p_bln = v10.load_v10_isolated_asset(
        "pf_barrage_balloon", "V9_PeriKiteBalloon", loc=(6.0, 16.5, 9.2), rot_deg=(5, 8, -120),
        keep_submeshes=["balloon"], target_dims=(1.2, 2.5, 1.2), center_z=True,
        override_mat=bln_m, preferred_skf_id="skf_caquot_balloon",
    )
    # Keep cobalt sky above the 45° mirror hood pure & uncluttered at `f0792..f0815` (`REF f0805`!)
    v6.key_vis_tree(p_bln, 749, True)
    v6.key_vis_tree(p_bln, 792, False)
    v9env.make_v9_farmland_horizon_band("V9_PeriFarmlandHorizon", y_start=34.0, y_end=240.0, x_half=220.0, z_base=0.40, z_rise=2.2, side=1, haze_col=haze)
    # Distant misty ruined Gothic cathedral town silhouette softly hazed on far right horizon (`REF f0805`!)
    v9env.make_v9_european_horizon_village("V9_PeriGothicVillage", loc=(11.8, 44.0, 0.55), rot_z_deg=-12.0, scale=0.86, include_church=True, haze_col=haze)
    # Keep interior trench clean (V10 curved trench already places isolated `old_military_crate`, `metal_jerrycan_green`, `old_gas_mask`, `stick_grenade`!)
    v7.load_v7_asset("rusted_spade_01", "V9_PeriTrenchSpade", loc=tuple(t_off + Vector((0.08, 1.70, 0.48))), rot_deg=(0, 0, -18), target_height=0.92, darken_mult=0.68)

    # TWO V9DynamicRig BORED GERMAN SOLDIERS TURNED 3/4 RIGHT (`+34°/+38°`) SO DEADPAN EYE PRESSES DIRECTLY AGAINST EYEPIECE & SHOWS CLEARLY TO CAMERA (`REF f0765` 1:1!)
    fg_ger = v9.build_v9_char(
        "V9_PeriGermanFG", loc=tuple(t_off + Vector((-0.24, 0.34, 0.48))), uniform_png="uni_german.png",
        face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.88, rot_z=math.radians(34.0),
        ambient_floor=(0.28, 0.30, 0.35), rim_col=(1.0, 0.86, 0.56), rim_str=0.16,
        extra_faces=["face_officer_deadpan.png", "face_comedic_ooo.png"],
    )
    mg_ger = v9.build_v9_char(
        "V9_PeriGermanMG", loc=tuple(t_off + Vector((-0.24, 2.06, 0.48))), uniform_png="uni_german.png",
        face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.84, rot_z=math.radians(38.0),
        ambient_floor=(0.28, 0.30, 0.35), rim_col=(1.0, 0.86, 0.56), rim_str=0.14,
    )
    mug, steam_ribbons = _make_enamel_coffee_mug("V9_BoredCoffeeMug")
    v9.schedule_faces_with_blinks(fg_ger, [(F_START, "face_officer_deadpan.png"), (779, "face_comedic_ooo.png"), (785, "face_officer_deadpan.png")])

    for f in range(F_START, F_END + 1):
        sip_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (777, 0.0, "smooth"), (781, 1.0, "hold"), (785, 1.0, "smooth"), (790, 0.0, "hold"), (F_END, 0.0)])
        mug_w = (t_off + Vector((-0.18, 0.08, 1.20))).lerp(t_off + Vector((-0.16, 0.16, 1.56)), sip_u)
        mug.location = mug_w
        mug.rotation_euler = Euler((0.0, math.radians(-22.0 * sip_u), math.radians(34.0)), 'XYZ')
        mug.keyframe_insert("location", frame=f); mug.keyframe_insert("rotation_euler", frame=f)
        for ro, sp, rx, ri in steam_ribbons:
            for k in range(4):
                wob = 0.022 * math.sin(f * 0.28 + k * 1.5 + ri * 2.0)
                sp.points[k].co = (rx + wob, 0.0, 0.09 + k * 0.11, 1.0)
                sp.points[k].keyframe_insert("co", frame=f)

        # Lean torso gently toward periscope eyepiece (+X) while keeping boots planted firmly on beveled timber fire-step!
        v9.set_v9_pose(
            fg_ger, f,
            hip_offset=(0.07 - 0.04 * sip_u, 0.0, -0.05 + 0.01 * math.sin(f * 0.14)),
            hip_rot=(0.06 * (1.0 - sip_u), 0.04 * (1.0 - sip_u), 0.0),
            head_rot=(-0.03 * (1.0 - sip_u), 0.0, 0.0),
            hand_l_world=mug_w + Vector((-0.07, -0.04, 0.0)),
            hand_r_world=t_off + Vector((0.06, 0.36, 1.24)) if sip_u < 0.3 else (mug_w + Vector((0.06, -0.02, 0.0))),
            elbow_pole_l=Vector((-0.95, -0.45, -0.20)),
            elbow_pole_r=Vector((0.85, -0.45, -0.20)),
            expected_ground_z=0.48,
        )
        v9.set_v9_pose(
            mg_ger, f,
            hip_offset=(0.06, 0.0, -0.04 + 0.008 * math.sin(f * 0.13 + 1.0)),
            hip_rot=(0.06, 0.04, 0.0),
            hand_l_world=t_off + Vector((0.04, 1.98, 1.22)),
            hand_r_world=t_off + Vector((0.06, 2.18, 1.22)),
            expected_ground_z=0.48,
        )

    # CAMERA: Tighter Deeper Diagonal 1-Point Perspective INSIDE Trench Corridor showing FULL foreground X-laced periscope + stairs (`REF f0765` exact!)
    smart_cam = sd.SmartRicksCamera("Cam_Act4P2", f_start=F_START, f_end=F_END)
    c_int0 = tuple(t_off + Vector((-1.26, -1.96, 1.48)))
    c_int1 = tuple(t_off + Vector((-1.20, -1.86, 1.50)))
    t_int0 = tuple(t_off + Vector((-0.18,  1.45, 1.42)))
    smart_cam.add_segment(749, 787, c_int0, c_int1, t_int0, t_int0, 26.0, 27.0, curve="linear", creep_hold=True)
    smart_cam.add_segment(787, 798, c_int1, (-0.76, -2.04, 1.66), t_int0, (0.04, 0.50, 1.50), 25.5, 33.0, curve="smootherstep")
    smart_cam.add_segment(798, 815, (-0.76, -2.04, 1.66), (-0.60, -1.84, 1.64), (0.04, 0.50, 1.50), (0.06, 0.50, 1.50), 33.0, 34.5, curve="linear", creep_hold=True)
    smart_cam.set_auto_rack_focus(lambda f: (t_off + Vector((-0.24, 0.36, 1.50))) if f < 792 else Vector((-0.18, 0.42, 1.58)), fstop=3.4)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density([dk_t, fstep, peri1, trench_w_m], [twall, bags_main, peri_int1, peri_int2, bags_m_r], [bags_back, ref_tree, bw1, p_bln], terrain_obj=terrain, label="Act4P2_Periscope")
    v9.audit_v9_animation_integrity([fg_ger, mg_ger, peek_ger], label="Act4P2_Periscope")
    return sc


# ==============================================================================
# PART 3: 4-STRATA EARTH CUTAWAY -> 20FT UNDERGROUND BUNKER -> GENERAL WAR MAP (f0816..f0955)
# ==============================================================================

def _make_mini_tin_soldier(name, loc, coat_col=(0.28, 0.34, 0.42), helm_col=(0.18, 0.22, 0.28), with_flag=False):
    """V11.3 100% Real-GLTF Carved Tactical War-Table Chess Figurine (`chess_set` verified object names + crisp ink rim!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    coat_m = v6.a.make_matte_mat(f"{name}_Coat", coat_col, tuple(c * 0.45 for c in coat_col), rough=0.72, spec=0.14)
    sub_k = "piece_king_black" if with_flag else "piece_pawn_black_01"
    pc = v10.spawn_v11_glb_instance(
        "chess_set", f"{name}_Piece", loc=(0, 0, 0), rot_deg=(0, 0, 0),
        target_height=0.145 if with_flag else 0.115, parent=root,
        keep_submeshes=[sub_k], override_mat=coat_m, cache_key=f"war_chess_{sub_k}_{coat_m.name}",
    )
    if pc:
        v6.add_solidify_ink(pc, thickness=0.024)
    return root


def make_interactive_war_board(name, tz, hide_legacy=True):
    """V11 100% Real-GLTF/GLB Animatable 3D War-Table Chess Set (`chess_set`, `pf_oak_plank_tile`, `pf_office_mug`):
    - Returns identical dict keys so the General can physically grab, slide, bounce & topple pieces!"""
    import v10_real3d_kit as v10
    if hide_legacy:
        for obj in list(bpy.data.objects):
            if any(k in obj.name for k in ("_MiniTree", "_ToySquad", "_TacBlock", "_TacPiece", "_Pointer", "_Inkwell", "_TableMug")):
                if not obj.name.startswith(name):
                    v6.key_vis_tree(obj, 1, False)
                    obj.hide_render = True; obj.hide_viewport = True

    z0 = tz + 0.008
    # 1. Hero Carved Miniature Fake-Tree Chess Piece (`dead_tree_trunk_02` on `chess_set` pedestal!)
    mini_tree = _make_mini_fake_tree_chess_piece(f"{name}_MiniTree", loc=(-0.34, 0.06, z0))

    # 2. Hero Movable 3D German Patrol Squad Piece (3 real `chess_set` figurines on real `pf_oak_plank_tile` red base!)
    patrol_root = bpy.data.objects.new(f"{name}_PatrolSquadHero", None); bpy.context.collection.objects.link(patrol_root)
    patrol_root.location = Vector((0.24, 0.04, z0))
    base_m = v6.a.make_matte_mat(f"{name}_PatrolBase", (0.76, 0.14, 0.12), (0.38, 0.06, 0.05), rough=0.38)
    v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_PatrolPlinth", loc=(0, 0, 0.009),
                               rot_deg=(0, 0, 0), target_dims=(0.145, 0.088, 0.018),
                               parent=patrol_root, center_z=True, override_mat=base_m)
    for pi, px in enumerate((-0.042, 0.0, 0.042)):
        ps = _make_mini_tin_soldier(f"{name}_PatrolMan_{pi}", (px, 0.0, 0.016),
                                    coat_col=(0.24, 0.30, 0.38), helm_col=(0.14, 0.18, 0.24), with_flag=(pi == 1))
        ps.parent = patrol_root

    # 3. Individually Animatable Real `chess_set` Figurines (4 Allied left + 4 German right!)
    soldiers = []
    soldier_specs = [
        (-0.62, -0.02, (0.48, 0.44, 0.24), (0.32, 0.34, 0.16), False),
        (-0.55,  0.04, (0.48, 0.44, 0.24), (0.32, 0.34, 0.16), False),
        (-0.48, -0.04, (0.48, 0.44, 0.24), (0.32, 0.34, 0.16), True),
        (-0.56, -0.10, (0.48, 0.44, 0.24), (0.32, 0.34, 0.16), False),
        ( 0.44, -0.04, (0.26, 0.32, 0.40), (0.16, 0.20, 0.26), False),
        ( 0.51,  0.04, (0.26, 0.32, 0.40), (0.16, 0.20, 0.26), True),
        ( 0.56, -0.08, (0.26, 0.32, 0.40), (0.16, 0.20, 0.26), False),
        ( 0.38,  0.12, (0.26, 0.32, 0.40), (0.16, 0.20, 0.26), False),
    ]
    for si, (sx, sy, cc, hc, flg) in enumerate(soldier_specs):
        s_obj = _make_mini_tin_soldier(f"{name}_Soldier_{si}", (sx, sy, z0), coat_col=cc, helm_col=hc, with_flag=flg)
        soldiers.append((s_obj, Vector((sx, sy, z0))))

    # 4. Real `pf_oak_plank_tile` Red & Blue Tactical Command Blocks (individually slidable & bounceable!)
    red_m = v6.a.make_matte_mat(f"{name}_RedBlkM", (0.82, 0.14, 0.12), (0.40, 0.06, 0.05), rough=0.32)
    blu_m = v6.a.make_matte_mat(f"{name}_BluBlkM", (0.16, 0.34, 0.78), (0.07, 0.16, 0.42), rough=0.32)
    def _mk_blk(bnm, loc_b, mat_b):
        return v10.spawn_v11_glb_instance("pf_oak_plank_tile", bnm, loc=loc_b, rot_deg=(0, 0, 0),
                                          target_dims=(0.078, 0.046, 0.026), center_z=True, override_mat=mat_b)
    blue_hero = _mk_blk(f"{name}_HeroBlueBlock", (-0.22, -0.14, z0 + 0.013), blu_m)
    red_hero  = _mk_blk(f"{name}_HeroRedBlock",  (0.12, -0.16, z0 + 0.013), red_m)
    extra_blocks = [
        (_mk_blk(f"{name}_Blk_0", (-0.42, -0.18, z0 + 0.013), blu_m), Vector((-0.42, -0.18, z0 + 0.013))),
        (_mk_blk(f"{name}_Blk_1", ( 0.32, -0.18, z0 + 0.013), red_m), Vector(( 0.32, -0.18, z0 + 0.013))),
        (_mk_blk(f"{name}_Blk_2", ( 0.16,  0.16, z0 + 0.013), red_m), Vector(( 0.16,  0.16, z0 + 0.013))),
    ]

    # 5. Real `pf_oak_plank_tile` Pointer Rulers + Real `pf_office_mug` Blue Inkwell Cup!
    ruler_m = v6.a.make_matte_mat(f"{name}_MapRuler", (0.76, 0.62, 0.38), (0.42, 0.32, 0.16), rough=0.55)
    rulers = []
    for ri, ry in enumerate((-0.34, -0.30)):
        rl = v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_Ruler_{ri}", loc=(0.0, ry, z0 + 0.006),
                                        rot_deg=(0, 0, 0), target_dims=(0.76, 0.024, 0.012), center_z=True, override_mat=ruler_m)
        rulers.append((rl, Vector((0.0, ry, z0 + 0.006))))
    ink_m = v6.a.make_matte_mat(f"{name}_BlueInkwell", (0.08, 0.16, 0.42), (0.02, 0.05, 0.16), rough=0.18, spec=0.8)
    ink = v10.spawn_v11_glb_instance("pf_office_mug", f"{name}_Inkwell", loc=(0.74, 0.12, z0 + 0.038),
                                     rot_deg=(0, 0, -25), target_dims=(0.085, 0.085, 0.078), center_z=True, override_mat=ink_m)

    return {
        "z0": z0, "mini_tree": mini_tree, "patrol_piece": patrol_root,
        "blue_hero": blue_hero, "red_hero": red_hero,
        "soldiers": soldiers, "blocks": extra_blocks,
        "rulers": rulers, "inkwell": (ink, Vector((0.74, 0.12, z0 + 0.038))),
    }


def _make_mini_fake_tree_chess_piece(name, loc):
    """V11.3 Upright Carved Miniature Fake-Tree Chess Piece (upright braided tree atop verified `piece_rook_black_01` pedestal, `REF f0948/f1058`!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    green_m = v6.a.make_matte_mat(f"{name}_GreenBase", (0.14, 0.44, 0.24), (0.05, 0.18, 0.10), rough=0.72, spec=0.14)
    wood_m = v6.a.make_matte_mat(f"{name}_CarvedWood", (0.58, 0.38, 0.20), (0.24, 0.15, 0.07), rough=0.80, spec=0.10)
    bs = v10.spawn_v11_glb_instance("chess_set", f"{name}_Base", loc=(0, 0, 0), rot_deg=(0, 0, 0),
                                    target_dims=(0.125, 0.125, 0.042), parent=root,
                                    keep_submeshes=["piece_rook_black_01"], override_mat=green_m,
                                    cache_key=f"war_pedestal_{green_m.name}")
    if bs:
        v6.add_solidify_ink(bs, thickness=0.024)
    tr = v6.make_v5_braided_tree(f"{name}_Trunk", wood_m, loc=(0, 0, 0.036), height=1.2, v_notch=False)
    tr.parent = root
    tr.scale = (0.095, 0.095, 0.175)
    v6.add_solidify_ink(tr, thickness=0.028)
    return root


def build_act4_p3_bunker(w=540, h=960, samples=24, motion_blur=False):
    """Exact `f0835` 4-Strata Cutaway -> `f0930` Underground Bunker -> `f0948` Tight Pickelhaube General War Map Close-Up!"""
    F_START, F_END = 816, 955
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # Clear daylight cobalt sky visible at top during surface cutaway (`f0835`)!
    v9env.setup_v9_day_world(glossy_reflects_sky=True, env_strength=0.28)
    v6.add_sun("V9_CutawaySun", rot_deg=(48, 8, -24), energy=4.2, col_rgb=(1.0, 0.90, 0.72), angle_deg=3.5)
    v6.add_point_light("V9_BunkerFrontFill", loc=(0.0, -2.6, 1.85), energy=55.0, col_rgb=(1.0, 0.86, 0.66), radius=0.65)

    # Studio Command Bunker (`z = 0.0..2.55m`) — hide legacy V7 upper earth facade (`z > 2.68`) + shift hanging bulb slightly left so it doesn't sit behind General's spike in `f0948`!
    bk = v7.make_v7_bunker_studio("V9_Act4StudioBunker", loc=(0, 0, 0))
    tz = bk["table_top_z"]
    if "lamp_pivot" in bk and bk["lamp_pivot"] is not None:
        bk["lamp_pivot"].location.x -= 0.44
        bk["lamp_pivot"].location.z += 0.34
    bpy.context.view_layer.update()
    for obj in list(bpy.data.objects):
        if obj.type == 'MESH' and not obj.name.startswith("V9_Strata") and not obj.name.startswith("V9_Cutaway"):
            if obj.matrix_world.translation.z > 2.75 or any(k in obj.name for k in ("Earth", "Soil", "Cutaway", "Rock", "Crack")):
                if "Table" not in obj.name and "Bunker" in obj.name:
                    obj.hide_render = True; obj.hide_viewport = True

    # Bright Ivory Tactical Paper War Map covering tabletop (`f0948` iconic bright lower third!)
    map_m = bpy.data.materials.new("V9_HeroWarMap_M"); map_m.use_nodes = True; mnt = map_m.node_tree; mnt.nodes.clear()
    mo = mnt.nodes.new("ShaderNodeOutputMaterial"); mb = mnt.nodes.new("ShaderNodeBsdfPrincipled")
    mtc = mnt.nodes.new("ShaderNodeTexCoord")
    mns = mnt.nodes.new("ShaderNodeTexNoise"); mns.inputs["Scale"].default_value = 9.0; mns.inputs["Detail"].default_value = 5.0
    mnt.links.new(mtc.outputs["Object"], mns.inputs["Vector"])
    mwv = mnt.nodes.new("ShaderNodeTexWave"); mwv.wave_type = 'RINGS'; mwv.inputs["Scale"].default_value = 5.5
    mwv.inputs["Distortion"].default_value = 3.5; mwv.inputs["Detail"].default_value = 3.0
    mnt.links.new(mtc.outputs["Object"], mwv.inputs["Vector"])
    mcr = mnt.nodes.new("ShaderNodeValToRGB"); mcr.color_ramp.elements[0].position = 0.0; mcr.color_ramp.elements[0].color = (0.16, 0.14, 0.11, 1.0)
    mcr.color_ramp.elements[1].position = 0.09; mcr.color_ramp.elements[1].color = (0.96, 0.94, 0.88, 1.0)
    mnt.links.new(mwv.outputs["Fac"], mcr.inputs["Fac"])
    mmx = mnt.nodes.new("ShaderNodeMix"); mmx.data_type = 'RGBA'; mmx.inputs["Factor"].default_value = 0.08
    mnt.links.new(mcr.outputs["Color"], mmx.inputs["A"])
    mmx.inputs["B"].default_value = (0.88, 0.84, 0.74, 1.0)
    mnt.links.new(mmx.outputs["Result"], mb.inputs["Base Color"])
    mb.inputs["Roughness"].default_value = 0.84
    mnt.links.new(mb.outputs["BSDF"], mo.inputs["Surface"])
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.04, tz + 0.004))
    wmap = bpy.context.active_object; wmap.name = "V9_HeroWarMap"; wmap.scale = (1.76, 0.96, 0.006); wmap.data.materials.append(map_m)

    # V9.13 Sculpted 4-Layer Geological Cutaway Wall w/ Polygonal Dried-Earth Crack Webs (`Voronoi DISTANCE_TO_EDGE`),
    # Pale Limestone Pebble Inclusions & Organic Wavy Strata (`REF f0832 / f0895` 1:1!)
    strata_m = bpy.data.materials.new("V9_OrganicStrata_M"); strata_m.use_nodes = True; snt = strata_m.node_tree; snt.nodes.clear()
    so = snt.nodes.new("ShaderNodeOutputMaterial"); sb = snt.nodes.new("ShaderNodeBsdfPrincipled")
    stc = snt.nodes.new("ShaderNodeTexCoord"); ssep = snt.nodes.new("ShaderNodeSeparateXYZ")
    snt.links.new(stc.outputs["Object"], ssep.inputs["Vector"])
    smp = snt.nodes.new("ShaderNodeMapping"); smp.inputs["Scale"].default_value = (0.28, 0.28, 0.12)
    snt.links.new(stc.outputs["Object"], smp.inputs["Vector"])
    swv_n = snt.nodes.new("ShaderNodeTexNoise"); swv_n.inputs["Scale"].default_value = 1.6; swv_n.inputs["Detail"].default_value = 4.0
    snt.links.new(smp.outputs["Vector"], swv_n.inputs["Vector"])
    swv_amp = snt.nodes.new("ShaderNodeMath"); swv_amp.operation = 'MULTIPLY'; swv_amp.inputs[1].default_value = 0.28
    snt.links.new(swv_n.outputs["Fac"], swv_amp.inputs[0])
    sz_wavy = snt.nodes.new("ShaderNodeMath"); sz_wavy.operation = 'ADD'
    snt.links.new(ssep.outputs["Z"], sz_wavy.inputs[0]); snt.links.new(swv_amp.outputs["Value"], sz_wavy.inputs[1])
    # Map Z in [2.65, 6.95] -> [0, 1]: sandy ochre subsoil -> warm golden clay -> caramel loam -> dark chocolate topsoil
    smr = snt.nodes.new("ShaderNodeMapRange"); smr.inputs["From Min"].default_value = 2.65; smr.inputs["From Max"].default_value = 7.02
    snt.links.new(sz_wavy.outputs["Value"], smr.inputs["Value"])
    srmp = snt.nodes.new("ShaderNodeValToRGB"); srmp.color_ramp.interpolation = 'LINEAR'
    el0 = srmp.color_ramp.elements[0]; el0.position = 0.00; el0.color = (0.42, 0.34, 0.18, 1.0)
    el1 = srmp.color_ramp.elements[1]; el1.position = 0.70; el1.color = (0.56, 0.42, 0.20, 1.0)
    el2 = srmp.color_ramp.elements.new(0.74); el2.color = (0.58, 0.30, 0.08, 1.0)
    el3 = srmp.color_ramp.elements.new(0.87); el3.color = (0.44, 0.20, 0.055, 1.0)
    el4 = srmp.color_ramp.elements.new(0.90); el4.color = (0.14, 0.068, 0.030, 1.0)
    el5 = srmp.color_ramp.elements.new(1.00); el5.color = (0.09, 0.045, 0.022, 1.0)
    snt.links.new(smr.outputs["Result"], srmp.inputs["Fac"])
    # Delicate hair-thin polygonal dried-earth clay cracks strictly localized in a soft patch (`REF f0895` — ZERO heavy giraffe mosaic!)
    vor_cr = snt.nodes.new("ShaderNodeTexVoronoi"); vor_cr.feature = 'DISTANCE_TO_EDGE'
    vor_cr.inputs["Scale"].default_value = 3.2; vor_cr.inputs["Randomness"].default_value = 0.88
    snt.links.new(stc.outputs["Object"], vor_cr.inputs["Vector"])
    cr_mr = snt.nodes.new("ShaderNodeMapRange"); cr_mr.interpolation_type = 'SMOOTHSTEP'
    cr_mr.inputs["From Min"].default_value = 0.004; cr_mr.inputs["From Max"].default_value = 0.018
    cr_mr.inputs["To Min"].default_value = 0.34; cr_mr.inputs["To Max"].default_value = 0.0; cr_mr.clamp = True
    snt.links.new(vor_cr.outputs["Distance"], cr_mr.inputs["Value"])
    # Mask cracks softly by macro noise so only natural dry patches show faint hairline cracks (clean warm sandy subsoil elsewhere!)
    cr_patch = snt.nodes.new("ShaderNodeTexNoise"); cr_patch.inputs["Scale"].default_value = 0.42; cr_patch.inputs["Detail"].default_value = 2.0
    snt.links.new(stc.outputs["Object"], cr_patch.inputs["Vector"])
    cp_mr = snt.nodes.new("ShaderNodeMapRange"); cp_mr.interpolation_type = 'SMOOTHSTEP'
    cp_mr.inputs["From Min"].default_value = 0.50; cp_mr.inputs["From Max"].default_value = 0.66; cp_mr.clamp = True
    snt.links.new(cr_patch.outputs["Fac"], cp_mr.inputs["Value"])
    cr_fac = snt.nodes.new("ShaderNodeMath"); cr_fac.operation = 'MULTIPLY'
    snt.links.new(cr_mr.outputs["Result"], cr_fac.inputs[0]); snt.links.new(cp_mr.outputs["Result"], cr_fac.inputs[1])

    # Fine dark mineral dust speckles & subtle painterly clay mottling (ZERO white Voronoi polka dots!)
    sp_n = snt.nodes.new("ShaderNodeTexNoise"); sp_n.inputs["Scale"].default_value = 20.0; sp_n.inputs["Detail"].default_value = 6.0; sp_n.inputs["Roughness"].default_value = 0.65
    snt.links.new(stc.outputs["Object"], sp_n.inputs["Vector"])
    sp_mr = snt.nodes.new("ShaderNodeMapRange"); sp_mr.interpolation_type = 'SMOOTHSTEP'
    sp_mr.inputs["From Min"].default_value = 0.24; sp_mr.inputs["From Max"].default_value = 0.38
    sp_mr.inputs["To Min"].default_value = 0.22; sp_mr.inputs["To Max"].default_value = 0.0; sp_mr.clamp = True
    snt.links.new(sp_n.outputs["Fac"], sp_mr.inputs["Value"])

    nt_l = snt.links
    mx_cr = snt.nodes.new("ShaderNodeMix"); mx_cr.data_type = 'RGBA'
    nt_l.new(cr_fac.outputs["Value"], mx_cr.inputs["Factor"])
    nt_l.new(srmp.outputs["Color"], mx_cr.inputs["A"])
    mx_cr.inputs["B"].default_value = (0.14, 0.08, 0.04, 1.0)
    mx_pb = snt.nodes.new("ShaderNodeMix"); mx_pb.data_type = 'RGBA'
    nt_l.new(sp_mr.outputs["Result"], mx_pb.inputs["Factor"])
    nt_l.new(mx_cr.outputs["Result"], mx_pb.inputs["A"])
    mx_pb.inputs["B"].default_value = (0.16, 0.12, 0.07, 1.0)
    nt_l.new(mx_pb.outputs["Result"], sb.inputs["Base Color"])
    sb.inputs["Roughness"].default_value = 0.94
    sbmp = snt.nodes.new("ShaderNodeBump"); sbmp.inputs["Strength"].default_value = 0.14; sbmp.inputs["Distance"].default_value = 0.02
    nt_l.new(sp_n.outputs["Fac"], sbmp.inputs["Height"]); nt_l.new(sbmp.outputs["Normal"], sb.inputs["Normal"])
    nt_l.new(sb.outputs["BSDF"], so.inputs["Surface"])

    # Build subdivided cutaway vertical wall (`y = -2.85`, `z = 2.65..6.86`) w/ organic top lip & right-side trench cutaway notch!
    bm = bmesh.new()
    nx_w, nz_w = 56, 36
    x_min, x_max = -7.5, 7.5
    z_bot, z_top_base = 2.65, 6.84
    verts = []
    for iz in range(nz_w + 1):
        vz_u = iz / nz_w
        row = []
        for ix in range(nx_w + 1):
            vx = x_min + (x_max - x_min) * (ix / nx_w)
            # Subtle wavy top profile + iconic right-side trench V-notch around x=2.0..2.7!
            notch = -0.46 * math.exp(-((vx - 2.35) / 0.45) ** 2)
            z_top = z_top_base + 0.06 * math.sin(vx * 0.9) + notch
            vz = z_bot + (z_top - z_bot) * vz_u
            vy = -2.85 + 0.05 * math.sin(vx * 1.4 + vz * 1.2)
            row.append(bm.verts.new((vx, vy, vz)))
        verts.append(row)
    for iz in range(nz_w):
        for ix in range(nx_w):
            bm.faces.new((verts[iz][ix], verts[iz][ix + 1], verts[iz + 1][ix + 1], verts[iz + 1][ix]))
    strata_mesh = bpy.data.meshes.new("V9_Strata_OrganicWall_Mesh")
    bm.to_mesh(strata_mesh); bm.free()
    strata_obj = bpy.data.objects.new("V9_Strata_OrganicWall", strata_mesh)
    bpy.context.collection.objects.link(strata_obj)
    for p in strata_obj.data.polygons: p.use_smooth = True
    strata_obj.data.materials.append(strata_m)

    # V11 REAL Poly Haven `stone_01` Geological Stones embedded flush across cutaway earth face (ZERO ico-spheres!)
    import v10_real3d_kit as v10
    rng_st = random.Random(1917)
    peb_lt = v6.a.make_matte_mat("V9_StrataPebLight", (0.76, 0.68, 0.54), (0.42, 0.36, 0.28), rough=0.88)
    peb_dk = v6.a.make_matte_mat("V9_StrataPebDark",  (0.24, 0.16, 0.10), (0.10, 0.06, 0.04), rough=0.90)
    st_aid = "stone_01" if v10.has_3d_asset("stone_01") else "namaqualand_boulder_02"
    for pi in range(36):
        px = rng_st.uniform(-4.4, 4.4)
        pz = rng_st.uniform(2.85, 6.45)
        rs = rng_st.uniform(0.11, 0.25)
        v10.spawn_v11_glb_instance(
            st_aid, f"V9_StrataPeb_{pi}", loc=(px, -2.81, pz),
            rot_deg=(rng_st.uniform(0, 180), rng_st.uniform(-35, 35), rng_st.uniform(0, 180)),
            target_dims=(rs * rng_st.uniform(1.1, 1.7), rs * 0.20, rs * rng_st.uniform(0.5, 0.85)),
            center_z=True, override_mat=(peb_lt if pi % 3 != 0 else peb_dk),
        )
    # V11.1 Real Sculpted Geological Boulders flush-embedded in strata (`y=-2.82`, thin flat depth -> ZERO floating shadows!)
    for nm_b, lp_b, rd_b, td_b in [
        ("V10_StrataRockL", (-2.65, -2.81, 5.45), (14, 18, 28), (0.48, 0.14, 0.28)),
        ("V10_StrataRockR", ( 2.40, -2.81, 4.15), (-12, 24, 65), (0.52, 0.14, 0.30)),
    ]:
        v10.load_v10_isolated_asset("namaqualand_boulder_02", nm_b, loc=lp_b, rot_deg=rd_b,
                                    target_dims=td_b, darken_mult=0.55, override_mat=peb_dk, center_z=True)
    v10.load_v10_isolated_asset("dead_tree_trunk_02", "V10_SurfDeadLog", loc=(4.2, 10.5, 6.84),
                                rot_deg=(0, 8, -28), target_max_dim=3.8, darken_mult=0.52)
    # (Redundant coarse cylinder pipes removed — `make_v7_bunker_studio` fine 46-rib rusted corrugated ceiling shines cleanly!)

    # Surface Battlefield Roof (`z = 6.84`, starting cleanly at `y = -2.85`!) w/ wet dark mud, distant gothic spire & 3 crisp smoke plumes (`f0835` exact!)
    surf_m = v9env.make_v9_wet_clay_puddle_mat("V9_SurfaceMud", puddle_z=6.78, dry_col=(0.16, 0.095, 0.062),
                                               wet_col=(0.075, 0.048, 0.036), haze_col=(0.68, 0.76, 0.88), haze_amt=0.22)
    surf_t = v8.make_cratered_battlefield_terrain("V9_CutawaySurface", mat=surf_m, size_x=38.0, size_y=32.0, center=(0.0, 13.15),
                                                  nx=64, ny=48, flat_zone_xy=(-4.0, 4.0, -3.2, 2.0),
                                                  craters=[(-1.8, 1.8, 1.6, 0.24), (1.4, 3.8, 1.8, 0.24), (-0.4, 7.2, 2.2, 0.26)],
                                                  ridge_y=24.0, ridge_amp=0.5, seed=1918)
    surf_t.location.z = 6.84
    v9env.make_v9_farmland_horizon_band("V9_SurfFarmlandHorizon", y_start=28.0, y_end=220.0, x_half=200.0, z_base=7.10, z_rise=4.2, side=1, haze_col=(0.68, 0.76, 0.88))
    v9env.make_v9_european_horizon_village("V9_SurfEuroVillage", loc=(-10.5, 54.0, 7.35), rot_z_deg=12.0, scale=0.42, include_church=True, haze_col=(0.68, 0.76, 0.88))
    v9env.make_v9_connected_telegraph_line("V9_SurfCC0Tele", pts_xyz=[(-12, 18, 6.86), (-4, 18.2, 6.88), (4, 18.0, 6.88), (12, 17.8, 6.86)], height=3.8, darken_mult=0.52)
    for si, (sx, sy, tilt, col, dens, rad) in enumerate([
        (-2.8, 22.0, 26.0, (0.95, 0.96, 0.99), 2.3, 1.35),
        (-1.4, 27.0, 32.0, (0.88, 0.90, 0.96), 2.0, 1.15),
        ( 1.4, 22.0, 28.0, (0.95, 0.96, 0.99), 2.3, 1.35),
    ]):
        v9env.make_v9_diagonal_smoke_plume(f"V9_SurfSmoke_{si}", loc=(sx, sy, 9.8), length=7.2, radius=rad,
                                           tilt_deg=tilt, col_rgb=col, density=dens, f_start=F_START, f_end=F_END)

    # COMPLETE INTERACTIVE 3D WAR-TABLE CHESS SET (General physically lifts MiniTree & slides Blue Tactical Block on map!)
    board = make_interactive_war_board("V9_Act4Board", tz, hide_legacy=True)
    z0_b = board["z0"]
    mini_tree = board["mini_tree"]
    blue_blk = board["blue_hero"]

    # 4 V9DynamicRig GROUNDED GERMAN FIGURES INSIDE BUNKER (`f0930` & `f0948`!)
    gen = v9.build_v9_char("V9_BunkerGeneral", loc=(0.0, 0.88, 0.02), uniform_png="uni_general.png",
                           face_png="face_general_grim.png", helmet_style="pickelhaube", scale=0.98, torso_r=0.222,
                           ambient_floor=(0.24, 0.20, 0.16), rim_col=(1.0, 0.86, 0.54), rim_str=0.16, show_legs=True)
    off_l = v9.build_v9_char("V9_BunkerOfficerL", loc=(-1.55, 0.28, 0.02), uniform_png="uni_officer_kepi.png",
                             face_png="face_officer_deadpan.png", helmet_style="kepi", scale=0.90, rot_z=-0.26,
                             ambient_floor=(0.22, 0.18, 0.14), rim_col=(1.0, 0.84, 0.50), rim_str=0.12, show_legs=True,
                             extra_faces=["face_officer_deadpan.png", "face_deadpan_blink.png"])
    off_r = v9.build_v9_char("V9_BunkerOfficerR", loc=(1.48, 0.28, 0.02), uniform_png="uni_officer_kepi.png",
                             face_png="face_officer_deadpan.png", helmet_style="kepi", scale=0.90, rot_z=0.26,
                             ambient_floor=(0.22, 0.18, 0.14), rim_col=(1.0, 0.84, 0.50), rim_str=0.12, show_legs=True,
                             extra_faces=["face_officer_deadpan.png", "face_deadpan_blink.png"])
    grd = v9.build_v9_char("V9_BunkerSentryR", loc=(2.46, 0.56, 0.02), uniform_png="uni_german.png",
                           face_png="face_officer_deadpan.png", helmet_style="stahlhelm", scale=0.90, rot_z=0.25,
                           ambient_floor=(0.20, 0.16, 0.12), rim_col=(1.0, 0.82, 0.48), rim_str=0.12, show_legs=True)

    v9.schedule_faces_with_blinks(off_l, [(F_START, "face_officer_deadpan.png")], blink_frames=(891,), default_blink="face_deadpan_blink.png")
    v9.schedule_faces_with_blinks(off_r, [(F_START, "face_officer_deadpan.png")], blink_frames=(891,), default_blink="face_deadpan_blink.png")

    for f in range(F_START, F_END + 1):
        br = 0.010 * math.sin(f * 0.14)
        lean_off = 1.0 - v9.interp_track(f, [(F_START, 0.0, "hold"), (886, 0.0, "smooth"), (892, 1.0, "hold"), (F_END, 1.0)])
        turn_grd = v9.interp_track(f, [(F_START, 0.0, "hold"), (906, 0.0, "smooth"), (910, 1.0, "hold"), (F_END, 1.0)])
        lean_gen = v9.interp_track(f, [(F_START, 0.0, "hold"), (934, 0.0, "smooth"), (946, 1.0, "hold"), (F_END, 1.0)])

        # PHYSICAL 3D CHESS-PIECE INTERACTION (`f0936..f0952`!):
        # 1) General grabs & repositions 3D Miniature Fake Tree (`f0936..f0942`), lifting +4.5cm in a crisp arc!
        mt_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (936, 0.0, "smooth"), (942, 1.0, "hold"), (F_END, 1.0)])
        mt_lift = 0.048 * math.sin(mt_u * math.pi)
        mt_pos = Vector((-0.44, 0.16, z0_b)).lerp(Vector((-0.34, 0.06, z0_b)), mt_u) + Vector((0, 0, mt_lift))
        mini_tree.location = mt_pos
        mini_tree.rotation_euler = Euler((0.0, math.radians(-8.0 * math.sin(mt_u * math.pi)), 0.0), 'XYZ')
        mini_tree.keyframe_insert("location", frame=f); mini_tree.keyframe_insert("rotation_euler", frame=f)

        # 2) Then General slides the 3D Blue Tactical Block forward right next to the Fake Tree (`f0944..f0951` — LIVE at `f0948`!)
        bl_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (944, 0.0, "smooth"), (951, 1.0, "hold"), (F_END, 1.0)])
        bl_pos = Vector((-0.30, -0.20, z0_b + 0.013)).lerp(Vector((-0.14, 0.04, z0_b + 0.013)), bl_u)
        blue_blk.location = bl_pos
        blue_blk.rotation_euler = Euler((0.0, 0.0, math.radians(-18.0 + 18.0 * bl_u)), 'XYZ')
        blue_blk.keyframe_insert("location", frame=f); blue_blk.keyframe_insert("rotation_euler", frame=f)

        # Lock General's right hand (`hand_l_world`, viewer-left) seamlessly onto MiniTree -> BlueBlock -> Map rest!
        if f < 934:
            hl_w = Vector((-0.34, 0.20, z0_b + 0.02))
        elif f < 936:
            hl_w = Vector((-0.34, 0.20, z0_b + 0.02)).lerp(mt_pos + Vector((0.0, -0.02, 0.13)), (f - 934) / 2.0)
        elif f <= 942:
            hl_w = mt_pos + Vector((0.0, -0.02, 0.13))
        elif f < 944:
            hl_w = (mt_pos + Vector((0.0, -0.02, 0.13))).lerp(bl_pos + Vector((0.0, 0.0, 0.02)), (f - 942) / 2.0)
        else:
            hl_w = bl_pos + Vector((0.0, 0.0, 0.02))

        v9.set_v9_pose(gen, f, hip_offset=(0, -0.06 * lean_gen, br), hip_rot=(0.12 + 0.16 * lean_gen, 0, 0),
                       head_rot=(-0.18 - 0.18 * lean_gen, 0, 0.10 * (1.0 - bl_u) - 0.04 * bl_u),
                       hand_l_world=hl_w, hand_r_world=Vector((0.32, 0.12, z0_b + 0.02)),
                       elbow_pole_l=Vector((-1.25, -0.35, 0.18)), elbow_pole_r=Vector((1.15, -0.35, 0.12)), expected_ground_z=0.02)
        v9.set_v9_pose(off_l, f, hip_offset=(0, 0, br), hip_rot=(0.12 * lean_off, 0.28 * lean_off, 0),
                       head_rot=(0.06 * lean_off, 0, -0.18),
                       hand_l_local=(-0.22, -0.10, 0.86), hand_r_local=(0.34, -0.14, 0.90), expected_ground_z=0.02)
        v9.set_v9_pose(off_r, f, hip_offset=(0, 0, br), hip_rot=(0.12 * lean_off, -0.28 * lean_off, 0),
                       head_rot=(0.06 * lean_off, 0, 0.18),
                       hand_l_local=(-0.34, -0.14, 0.90), hand_r_local=(0.22, -0.10, 0.86), expected_ground_z=0.02)
        v9.set_v9_pose(grd, f, hip_offset=(0, 0, br), head_rot=(0, 0, -0.55 + 0.72 * turn_grd), expected_ground_z=0.02)

    # CONTINUOUS CRANE-DOWN (`f0832` surface) -> BUNKER WIDE (`f0928`) -> MID PUSH-IN (`f0938`) -> TIGHT GENERAL MAP (`f0948`!)
    smart_cam = sd.SmartRicksCamera("Cam_Act4P3", f_start=F_START, f_end=F_END)
    # Complete the exposed soil below and beside the room for a wide cutaway.
    for x,z,width,height in [(0,-6.04,16.,12.),(-5.42,1.31,5.16,2.7),(5.42,1.31,5.16,2.7)]:
        bpy.ops.mesh.primitive_cube_add(size=1.,location=(x,-2.71,z))
        earth=bpy.context.object
        earth.name='Bunker_section'
        earth.dimensions=(width,.23,height)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        earth.data.materials.append(strata_m)
    # Track down from the surface, hold the wide section through 910,
    # then pass through the open wall to the general's map.
    marks=[
        (816,(0.,-8.4,9.8),(0.,0.,7.24),31.),
        (837,(0.,-10.2,9.3),(0.,0.,6.63),31.),
        (868,(0.,-17.9,3.5),(0.,0.,2.38),31.),
        (893,(0.,-15.,2.37),(0.,0.,1.86),31.5),
        (910,(0.,-13.6,2.13),(0.,0.,1.79),32.),
        (928,(0.,-7.5,1.65),(0.,0.,1.42),33.),
        (942,(0.,-3.62,1.64),(0.,.35,1.31),34.),
        (955,(0.,-2.18,1.85),(0.,.28,1.24),34.4)]
    for (a,u,v,m),(b,w,y,n) in zip(marks,marks[1:]):
        smart_cam.add_segment(a,b,u,w,v,y,m,n,curve="linear")
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.35, 1.25)) if f > 860 else Vector((0.0, 6.0, 6.8)), fstop=9.5)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v9.audit_v9_animation_integrity([gen, off_l, off_r, grd], label="Act4P3_Bunker")
    return sc


if __name__ == "__main__":
    mode = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "review_p1"
    raw_rev = r"E:\remotion-tmp\v9_act4_review_raw"
    out_rev = r"e:\Animation\animated-shorts-kit\code\out\v9_act4_review"
    os.makedirs(raw_rev, exist_ok=True); os.makedirs(out_rev, exist_ok=True)

    if mode == "review_p1":
        sc = build_act4_p1_sunrise_binos(w=540, h=960, samples=24, motion_blur=False)
        v6.render_frames_batch(sc, {732: ("v9_a4_f0732", "sunrise")}, raw_rev, out_rev)
    elif mode == "review_p2":
        sc = build_act4_p2_periscope(w=540, h=960, samples=24, motion_blur=False)
        v6.render_frames_batch(sc, {765: ("v9_a4_f0765", "day"), 799: ("v9_a4_f0799", "day")}, raw_rev, out_rev)
    elif mode == "review_p3":
        sc = build_act4_p3_bunker(w=540, h=960, samples=24, motion_blur=False)
        v6.render_frames_batch(sc, {835: ("v9_a4_f0835", "day"), 930: ("v9_a4_f0930", "bunker"), 948: ("v9_a4_f0948", "bunker")}, raw_rev, out_rev)
    elif mode == "review_p3_surg":
        sc = build_act4_p3_bunker(w=540, h=960, samples=24, motion_blur=False)
        v6.render_frames_batch(sc, {835: ("v9_a4_f0835", "day"), 948: ("v9_a4_f0948", "bunker")}, raw_rev, out_rev)
    print(f"ACT4_V9_{mode.upper()}_DONE")

"""Beats 7 to 9 Blender 5.3 Cycles V11.3 Toon-Real3D Builders for 'Tô Vĩnh Diện — Khẩu Pháo Số 510681':
  - Beat 7 (`build_beat7_halt_respect`): Wheel slams into left cliffside & HALTS on ravine edge (CAMERA LOCKED STILL, ZERO impact/injury!)
  - Beat 8 (`build_beat8_victory`): 3-Beat Climax: (8B) 61-K #510681 skyward AA fire vs C-47 -> (8C) French monocle drop -> (8D) 7/5/1954 De Castries Flag!
  - Beat 9 (`build_beat9_treasure_loop`): Golden Dawn on Dốc Chuối — National Treasure #510681 w/ Mũ Nan on trail + Spent Brass Shells + Seamless Loop!
"""
import bpy
import math
import os
import sys
from mathutils import Vector, Euler

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
for p in (THIS_DIR, MOVIE_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8
import v8_smart_director as sd
import v9_anim_rig as v9
import v9_env_lookdev as v9env
import v10_real3d_kit as v10
import dbp_hero_kit as dbp
from beats_1_to_3 import _build_doc_chuoi_slope


# ==================== BEAT 7: WHEEL WEDGES INTO CLIFF & DEAD STILLNESS (STRICT RESPECT LAW!) ====================

def build_beat7_halt_respect(f_start=1080, f_end=1289, w=540, h=960, samples=22, motion_blur=False):
    """STRICT RESPECT LAW: ZERO collision or injury frame on Tô Vĩnh Diện!
    Tells the full weight of his sacrifice through:
      - The 61-K #510681 front-left wheel slamming & wedging tightly into the rocky left cliff face,
      - Rear wheel hovering right on the brink of the dark ravine,
      - Pebbles trickling down into darkness & snapped hemp rope lying motionless on the ground,
      - Camera LOCKING 100% STILL for the only time in the entire film,
      - Warm fallen lantern illuminating the halted gun & squad silhouettes steadying the trail!
    """
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("C")
    terrain, fg_list, mg_list, bg_list = _build_doc_chuoi_slope(haze, mode="night", seed=1957)

    # Fallen amber storm lantern + moonlight readability fill highlighting the halted wheel wedged into left cliff!
    lan = dbp.add_storm_lantern_prop("B7_FallenLantern", loc=(-0.95, -2.15, -0.48), energy=265.0,
                                     col=(1.0, 0.74, 0.38), radius=0.28, tilt_deg=68.0)
    fg_list.append(lan)
    v6.add_point_light("B7_MoonAbyssRim", loc=(2.8, -3.2, 2.8), energy=195.0, col_rgb=(0.60, 0.76, 1.0), radius=1.4)

    # Prominent rock abutment cleanly at left edge (`x=-1.85`) where the front-left wheel wedges to a dead stop!
    rock_m = v6.make_hazed_matte("B7_WedgeRockM", (0.20, 0.20, 0.24), 0.88, haze, 6, 30, 0.16)
    wedge_rock = v10.spawn_v11_glb_instance("namaqualand_boulder_02", "B7_WedgeCliffRock",
                                            loc=(-1.85, -0.75, -0.18), rot_deg=(0, 0, 22),
                                            target_dims=(1.25, 1.45, 1.15), override_mat=rock_m)
    if wedge_rock:
        v6.add_solidify_ink(wedge_rock, thickness=0.016)
        fg_list.append(wedge_rock)

    # HERO 61-K #510681 slamming hard inward (`f_start..f_halt`), then DEAD STILL wedged against left cliff!
    f_halt = f_start + 14
    gun = dbp.make_hero_61k_510681("B7_61K_Halted", loc=(-0.38, -0.42, -0.08), rot_deg=(13.5, 0.0, 28.0), mode="towing")
    mg_list.append(gun["root"])

    # Snapped hemp winch rope lying completely motionless across foreground mud
    snapped_rest = dbp.make_twisted_rope_curve(
        "B7_DeadRopeRest",
        [(0.12, -1.65, -0.34), (0.65, -1.95, -0.44), (1.28, -2.18, -0.50), (1.72, -2.05, -0.48)],
        radius=0.024,
    )
    fg_list.append(snapped_rest)

    # Tiny pebbles trickling off right ravine edge into dark abyss after the gun halts!
    peb_m = v6.make_hazed_matte("B7_TricklePebM", (0.34, 0.30, 0.26), 0.86, haze, 4, 24, 0.08)
    pebbles = []
    for pi, (px, py, pz) in enumerate([(1.52, -0.92, -0.22), (1.74, -0.62, -0.16), (1.88, -1.18, -0.30)]):
        pk = v10.spawn_v11_glb_instance("stone_01", f"B7_AbyssPeb_{pi}", loc=(px, py, pz),
                                        target_dims=(0.11, 0.09, 0.08), center_z=True, override_mat=peb_m)
        if pk:
            v6.add_solidify_ink(pk, thickness=0.045)
            pebbles.append((pk, Vector((px, py, pz)), pi))
            fg_list.append(pk)

    # Two respectful squadmates arriving on the far side — V12 Cel-Clean White Night Heads + 4-Beat `shock_solemn` -> `worried`!
    sq1 = dbp.build_dbp_char("B7_SquadSteady1", loc=(-0.85, 1.85, 0.42), role="vn_squad",
                             face_png="face_vn_shock_solemn.png", scale=0.92, rot_z=math.radians(175))
    sq2 = dbp.build_dbp_char("B7_SquadSteady2", loc=( 0.42, 2.05, 0.48), role="vn_squad",
                             face_png="face_vn_shock_solemn.png", scale=0.92, rot_z=math.radians(-165))
    dbp.schedule_dbp_emotions(sq1, [(f_start, "shock_solemn"), (f_halt + 35, "worried")], f_start, f_end)
    dbp.schedule_dbp_emotions(sq2, [(f_start, "shock_solemn"), (f_halt + 40, "worried")], f_start, f_end)

    for f in range(f_start, f_end + 1):
        u_h = v9.ease_out_cubic(v9.clamp01((f - f_start) / float(max(1, f_halt - f_start))))
        gun["root"].location = Vector((-0.05, 0.15, 0.06)).lerp(Vector((-0.44, -0.48, -0.10)), u_h)
        gun["root"].rotation_euler = Euler((math.radians(13.5), 0.0, math.radians(14.0 + 18.0 * u_h)), 'XYZ')
        gun["root"].keyframe_insert("location", frame=f)
        gun["root"].keyframe_insert("rotation_euler", frame=f)
        for wp in gun["wheels"]:
            wp.rotation_euler = Euler((u_h * 1.1, 0.0, 0.0), 'XYZ'); wp.keyframe_insert("rotation_euler", frame=f)
        for pk, p0, pi in pebbles:
            u_p = v9.clamp01((f - (f_halt + pi * 10)) / 36.0)
            pk.location = p0 + Vector((0.75 * u_p, -0.25 * u_p, -2.4 * (u_p ** 2)))
            pk.keyframe_insert("location", frame=f)
        u_sq = v9.smootherstep(v9.clamp01((f - (f_halt + 18)) / 42.0))
        dbp.set_dbp_pose(sq1, f, root_loc=(-0.85, 2.65 - 0.85 * u_sq, 0.60 - 0.20 * u_sq),
                         hip_rot=(0.14, 0.0, 0.0), hand_l_local=(-0.22, -0.18, 0.85), hand_r_local=(0.22, -0.18, 0.85),
                         expected_ground_z=0.60 - 0.20 * u_sq)
        dbp.set_dbp_pose(sq2, f, root_loc=(0.42, 2.85 - 0.85 * u_sq, 0.65 - 0.20 * u_sq),
                         hip_rot=(0.14, 0.0, 0.0), hand_l_local=(-0.22, -0.18, 0.85), hand_r_local=(0.22, -0.18, 0.85),
                         expected_ground_z=0.65 - 0.20 * u_sq)

    # V12 FlyingCameraSpline: CAMERA LOCKED 100% STILL AFTER IMPACT KICK (`f_halt`) — THE ONLY STILL SHOT IN THE FILM!
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b7", f_start, f_end, [{
        "f0": f_start, "f1": f_end, "dof_macro": False,
        "kicks": [{"f_hit": f_halt, "amp_xy": 0.055, "amp_z": 0.045, "roll_deg": 1.6, "duration": 7}],
        "keys": [
            (0.00, (1.42, -3.75, 0.72), (-0.22, -0.35, 0.45), 32.0, 0.0),
            (0.10, (1.35, -3.85, 0.70), (-0.28, -0.40, 0.44), 34.0, 0.0),
            (1.00, (1.35, -3.85, 0.70), (-0.28, -0.40, 0.44), 34.0, 0.0),
        ],
    }], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [sq1, sq2], fg_list, mg_list, bg_list, terrain,
                          shot_id="b7", is_outdoor=True, check_frames=[f_start + int((f_end - f_start) * 0.35)])
    return sc


# ==================== BEAT 8: 61-K AA BARRAGE + MONOCLE DROP + 7/5/1954 DE CASTRIES FLAG ====================

def build_beat8_victory(f_start=1290, f_end=1574, w=540, h=960, samples=22, motion_blur=False):
    """4-Stage Master v4 Climactic Payoff (ZERO comedy after 0:25! 100% serious heroic arc!):
      - Stage S18 (`x = -22`, `f_start..f_b`): Illuminated Mường Thanh 3D Relief Map w/ 18 orange artillery muzzle blooms!
      - Stage S19 (`x = 0`,   `f_b..f_c`): `13/3/1954` Hillside 61-K #510681 in `mode="firing"` firing bright orange tracers skyward at French `pf_c47_aircraft`!
      - Stage S20 (`x = +22`, `f_c..f_d`): SERIOUS French command map shaking under shell flashes as miniature French Tricolor & strongpoint tents collapse before stunned French officer (ZERO comedy, ZERO fake text cards!).
      - Stage S21 (`x = +44`, `f_d..f_end`): `7/5/1954` De Castries Corrugated Bunker Roof — 3 victorious soldiers hoisting `QUYẾT CHIẾN QUYẾT THẮNG` flag against sunrise Tây Bắc mountains!
    """
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("D", with_cloud_gobo=True, f_start=f_start, f_end=f_end)
    mud_m = v6.make_hazed_matte("B8_DawnMud", (0.28, 0.16, 0.10), 0.90, haze, 12, 56, 0.34)
    bag_m = v6.make_pbr_linen_sandbag_mat("B8_DawnBags", tint=(0.62, 0.52, 0.36), haze_col=haze, haze_amt=0.18)
    terrain = v8.make_cratered_battlefield_terrain(
        "B8_HillsideGround", mat=mud_m, size_x=116.0, size_y=46.0, center=(12.0, 6.0), nx=72, ny=56,
        flat_zone_xy=(-28.0, 52.0, -4.0, 4.0), craters=[], ridge_y=16.0, ridge_amp=1.6, seed=1954,
    )
    fg_list, mg_list, bg_list = [], [terrain], []
    bg_list.append(dbp.make_tay_bac_mountain_horizon("B8_DawnMountains", mode="dawn", y_offset=6.0, z_base=-0.5))

    f_b = f_start + int((f_end - f_start) * 0.28)
    f_c = f_start + int((f_end - f_start) * 0.56)
    f_d = f_start + int((f_end - f_start) * 0.70)

    # --- STAGE S18 (`x = -22.0`): MOODY TWILIGHT MƯỜNG THANH RELIEF MAP w/ 18 FIERY ORANGE ARTILLERY BLOOMS! ---
    x_a = -22.0
    wood_a = v6.make_pbr_planks_mat("B8A_WallPlanks", tint=(0.18, 0.12, 0.09))
    v8.make_beveled_plank_wall("B8A_BackWall", loc=(x_a, 2.25, 1.55), width=6.4, height=3.2, wood_mat=wood_a)
    # Dark roof slab over Stage S18 blocking daylight sky spill so the 18 glowing orange fire blooms pop dramatically!
    v10.spawn_v11_glb_instance("pf_boardwalk_plank", "B8A_DarkRoof", loc=(x_a, 0.0, 3.05),
                               target_dims=(5.8, 5.2, 0.14), center_z=True, override_mat=wood_a)
    v6.add_point_light("B8A_Lamp", (x_a, -0.4, 2.15), energy=36.0, col_rgb=(0.68, 0.74, 0.92), radius=0.55)
    v6.add_point_light("B8A_FireGlow", (x_a, 0.02, 1.38), energy=75.0, col_rgb=(1.0, 0.42, 0.10), radius=0.45)
    tbl_a = v7.load_v7_asset("wooden_table_02", "B8A_Table", loc=(x_a, 0.0, 0.0), target_height=0.82)
    if tbl_a: tbl_a.scale.x *= 1.85; tbl_a.scale.y *= 1.32
    bpy.context.view_layer.update()
    tz_a = v7.get_world_aabb(tbl_a)[1].z
    map_m_a = dbp.make_toon_image_mat("B8A_MapM", "dbp_map_dien_bien.png", rough=0.86, spec=0.06)
    rel_a = v8.make_cratered_battlefield_terrain("B8A_Relief", mat=map_m_a, size_x=1.56, size_y=1.02, center=(0.0, 0.02),
                                                 nx=44, ny=32, flat_zone_xy=(-0.38, 0.38, -0.22, 0.22), craters=[], ridge_y=0.0, ridge_amp=0.0, seed=1954)
    for v in rel_a.data.vertices:
        rn = math.hypot(v.co.x / 0.44, (v.co.y - 0.02) / 0.28)
        v.co.z = min(0.32, ((rn - 0.85) ** 1.25) * 0.28) if rn > 0.85 else 0.012
    rel_a.data.update(); rel_a.location = Vector((x_a, 0.0, tz_a + 0.005))
    if not rel_a.data.uv_layers: rel_a.data.uv_layers.new(name="UVMap")
    uv_a = rel_a.data.uv_layers.active.data
    for poly in rel_a.data.polygons:
        for li in poly.loop_indices:
            co = rel_a.data.vertices[rel_a.data.loops[li].vertex_index].co
            uv_a[li].uv = ((co.x + 0.78) / 1.56, (co.y + 0.49) / 1.02)
    # 18 Glowing Fiery Orange-Red Artillery Muzzle Blooms ringing the mountain crests firing inward into Mường Thanh!
    bloom_m = v6.a.make_emis_mat("B8A_BloomOrange", (1.0, 0.26, 0.02), strength=7.5)
    blooms = []
    for bi in range(18):
        ang = bi * (math.tau / 18.0)
        bx, by = x_a + 0.56 * math.cos(ang), 0.02 + 0.36 * math.sin(ang)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.036, location=(bx, by, tz_a + 0.24))
        bl = bpy.context.active_object; bl.name = f"B8A_Bloom_{bi}"; bl.visible_shadow = False; bl.data.materials.append(bloom_m)
        blooms.append((bl, bi))

    # --- STAGE S19 (`x = 0`): `13/3/1954` 61-K #510681 SKYWARD ANTI-AIRCRAFT BARRAGE vs FRENCH C-47! ---
    mg_list.append(v6.make_curved_sandbag_arc("B8_AAPitBags", center=(0.0, 0.5, 0.0), radius=2.45,
                                              ang_start_deg=-155, ang_end_deg=155, rows_count=5, bags_per_row=16,
                                              bag_mat=bag_m, step_z=0.17, jitter_seed=1954))
    dug = v10.spawn_v11_glb_instance("pf_timber_dugout", "B8_AADugout", loc=(-2.8, 2.2, 0.0),
                                     rot_deg=(0, 0, 28), target_height=2.2, darken_mult=0.68)
    if dug: mg_list.append(dug)
    gun_aa = dbp.make_hero_61k_510681("B8_61K_Firing", loc=(0.0, 0.35, 0.02), rot_deg=(0, 0, -28),
                                      mode="firing", barrel_pitch_deg=32.0)
    mg_list.append(gun_aa["root"])

    # Two Vietnamese AA Gunners turned inward operating the 61-K (V12 4-beat `determined` -> `strain_grit`) + brass shell casings!
    g1 = dbp.build_dbp_char("B8_Gunner1", loc=(-0.92, -0.05, 0.0), role="vn_squad", face_png="face_vn_determined.png", scale=0.92, rot_z=math.radians(32))
    g2 = dbp.build_dbp_char("B8_Gunner2", loc=( 0.96,  0.15, 0.0), role="vn_squad", face_png="face_vn_determined.png", scale=0.92, rot_z=math.radians(-38))
    dbp.schedule_dbp_emotions(g1, [(f_start, "determined"), (f_b + 12, "strain_grit")], f_start, f_end)
    dbp.schedule_dbp_emotions(g2, [(f_start, "determined"), (f_b + 16, "strain_grit")], f_start, f_end)
    for si in range(5):
        sh = v10.spawn_v11_glb_instance("pf_artillery_shell", f"B8_SpentShell_{si}",
                                        loc=(-0.6 + si * 0.32, -1.25 + (si % 2) * 0.22, 0.04),
                                        rot_deg=(90, 0, si * 37), target_height=0.22, darken_mult=0.86)
        if sh: fg_list.append(sh)

    # Glowing Orange 37mm Anti-Aircraft Tracer Streaks aligned STRAIGHT along the 61-K barrel axis toward C-47!
    tr_m = v6.a.make_emis_mat("B8_TracerOrange", (1.0, 0.56, 0.12), strength=16.0)
    tracers = []
    for ti in range(3):
        p0 = Vector((-0.42 - ti * 0.62, 0.85 + ti * 2.2, 2.25 + ti * 1.95))
        p1 = p0 + Vector((-0.24, 0.85, 0.78))
        cd_t = bpy.data.curves.new(f"B8_TracerC_{ti}", 'CURVE'); cd_t.dimensions = '3D'; cd_t.bevel_depth = 0.024
        sp_t = cd_t.splines.new('POLY'); sp_t.points.add(1)
        sp_t.points[0].co = (*p0, 1.0); sp_t.points[1].co = (*p1, 1.0)
        tr = bpy.data.objects.new(f"B8_Tracer_{ti}", cd_t); bpy.context.collection.objects.link(tr)
        tr.visible_shadow = False; tr.data.materials.append(tr_m)
        tracers.append(tr); fg_list.append(tr)
    muzzle_pt = v6.add_point_light("B8_MuzzleFlashPt", (-0.38, 0.75, 2.15), energy=280.0, col_rgb=(1.0, 0.62, 0.18), radius=0.45)

    # French Twin-Engine C-47 Supply Plane banking overhead right along the tracer path!
    c47 = v10.load_v10_isolated_asset("pf_c47_aircraft", "B8_FrenchC47", loc=(-1.2, 16.5, 9.6),
                                      rot_deg=(-12, 24, -145), target_max_dim=5.6, darken_mult=0.62,
                                      haze_col=haze, haze_fac=0.28)
    if c47: bg_list.append(c47)
    sm_aa = v9env.make_v9_diagonal_smoke_plume("B8_ValleySmoke", loc=(-4.5, 18.0, 4.2), length=9.5, radius=1.45,
                                               tilt_deg=26.0, col_rgb=(0.56, 0.48, 0.54), density=0.65, f_start=f_start, f_end=f_end)
    bg_list.append(sm_aa)
    dbp.scatter_northwest_jungle("B8_HillJungle", [
        ("pf_banana_plant", (-3.8, 3.2, 0.0), 3.6, 20),
        ("pf_bamboo_grove", ( 3.4, 4.2, 0.0), 5.4, -22),
        ("pf_tall_pine",    (-6.5, 11.5, 0.6), 7.8, 15),
    ], haze_col=haze, haze_fac=0.24, seed=1954)

    # --- STAGE S20 (`x = +22.0`): PURE VISUAL FRENCH HQ COLLAPSE UNDER SHELL BARRAGE (0% COMEDY, 0% FAKE TEXT CARD!) ---
    x_c = 22.0
    wood_w = v6.make_pbr_planks_mat("B8C_WallPlanks", tint=(0.24, 0.16, 0.11))
    v8.make_beveled_plank_wall("B8C_BackWall", loc=(x_c, 2.25, 1.55), width=6.4, height=3.2, wood_mat=wood_w)
    v10.spawn_v11_glb_instance("pf_boardwalk_plank", "B8C_DarkRoof", loc=(x_c, 0.0, 3.05),
                               target_dims=(5.8, 5.2, 0.14), center_z=True, override_mat=wood_w)
    shell_flash = v6.add_point_light("B8C_ShellFlash", (x_c - 0.85, -0.55, 1.85), energy=240.0, col_rgb=(1.0, 0.48, 0.14), radius=0.40)
    v6.add_point_light("B8C_DimKey", (x_c + 0.5, -0.9, 2.25), energy=85.0, col_rgb=(0.82, 0.86, 0.96), radius=0.55)
    tbl_c = v7.load_v7_asset("wooden_table_02", "B8C_Table", loc=(x_c, 0.0, 0.0), target_height=0.82)
    if tbl_c: tbl_c.scale.x *= 1.65; tbl_c.scale.y *= 1.15
    bpy.context.view_layer.update()
    tz_c = v7.get_world_aabb(tbl_c)[1].z
    # Real 3D Mường Thanh valley relief map shaking under artillery barrage + miniature French HQ & Tricolor toppling over!
    map_m_c = dbp.make_toon_image_mat("B8C_MapM", "dbp_map_dien_bien.png", rough=0.84, spec=0.08)
    rel_c = v8.make_cratered_battlefield_terrain("B8C_Relief", mat=map_m_c, size_x=1.42, size_y=0.92, center=(0.0, 0.02),
                                                 nx=36, ny=28, flat_zone_xy=(-0.34, 0.34, -0.20, 0.20), craters=[], ridge_y=0.0, ridge_amp=0.0, seed=1954)
    for v in rel_c.data.vertices:
        rn = math.hypot(v.co.x / 0.40, (v.co.y - 0.02) / 0.26)
        v.co.z = min(0.24, ((rn - 0.85) ** 1.25) * 0.22) if rn > 0.85 else 0.010
    rel_c.data.update(); rel_c.location = Vector((x_c, 0.0, tz_c + 0.005))
    if not rel_c.data.uv_layers: rel_c.data.uv_layers.new(name="UVMap")
    uv_c = rel_c.data.uv_layers.active.data
    for poly in rel_c.data.polygons:
        for li in poly.loop_indices:
            co = rel_c.data.vertices[rel_c.data.loops[li].vertex_index].co
            uv_c[li].uv = ((co.x + 0.71) / 1.42, (co.y + 0.44) / 0.92)

    # Miniature French Tricolor flag snapping & collapsing face-down onto the smoking map + knocked-over strongpoint tents & chess pins!
    fr_flag_fall = dbp.make_dbp_flag("B8C_FallingFrFlag", kind="french", loc=(x_c - 0.04, 0.02, tz_c + 0.02),
                                     rot_deg=(0, 0, -10), height=0.46)
    for ti, (tx_m, ty_m, trz_m) in enumerate([(-0.18, -0.05, 22), (0.16, 0.06, -34), (0.04, -0.14, 48)]):
        v10.spawn_v11_glb_instance("pf_soldiers_tent", f"B8C_MiniTentFall_{ti}", loc=(x_c + tx_m, ty_m, tz_c + 0.02),
                                   rot_deg=(48 if ti == 1 else 0, -35 if ti == 2 else 0, trz_m), target_height=0.072, darken_mult=0.68)
    red_c = v6.a.make_matte_mat("B8C_FallenPin", (0.76, 0.14, 0.14), (0.34, 0.06, 0.06), rough=0.76)
    for fi, (fx, fy, frx) in enumerate([(-0.28, -0.12, 82), (0.28, 0.06, -78), (0.12, -0.18, 86)]):
        v10.spawn_v11_glb_instance("chess_set", f"B8C_ToppledPin_{fi}", loc=(x_c + fx, fy, tz_c + 0.025),
                                   rot_deg=(frx, 0, fi * 44), keep_submeshes=["piece_pawn_black_01"],
                                   target_height=0.09, override_mat=red_c)
    # Serious stunned French Officer gripping the shaking war table behind the collapsing Tricolor (0% monocle gag!)
    fr_stun = dbp.build_dbp_char("B8C_FrenchStunned", loc=(x_c + 0.04, 0.88, 0.0), role="fr_officer",
                                 face_png="face_vn_shock_solemn.png", scale=0.96, rot_z=0.0)
    dbp.schedule_dbp_emotions(fr_stun, [(f_start, "worried"), (f_c + 4, "shock_solemn")], f_start, f_end)
    sm_c = v9env.make_v9_diagonal_smoke_plume("B8C_MapSmoke", loc=(x_c + 0.18, 0.28, tz_c + 0.28), length=0.85, radius=0.14,
                                              tilt_deg=18.0, col_rgb=(0.30, 0.26, 0.26), density=0.65, f_start=f_start, f_end=f_end)

    # --- STAGE S21 (`x = +44.0`): `7/5/1954` DE CASTRIES CORRUGATED BUNKER ROOF + 3 VICTORIOUS SOLDIERS! ---
    x_d = 44.0
    corr_m = dbp.make_toon_olive_steel_mat("B8D_DeCastriesCorr", (0.24, 0.26, 0.28), rough=0.68, metallic=0.22)
    for ri, (rx, rz, ry_deg) in enumerate([(-1.25, 0.72, -18), (0.0, 0.96, 0), (1.25, 0.72, 18)]):
        v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"B8D_RoofCorr_{ri}",
                                   loc=(x_d + rx, 0.15, rz), rot_deg=(0, ry_deg, 0),
                                   target_dims=(1.65, 3.4, 0.16), center_z=True, override_mat=corr_m)
    v6.make_highpoly_sandbag_wall("B8D_RoofBagsL", loc=(x_d - 1.55, -0.4, 0.35), cols_range=range(-3, 4), rows_count=4, bag_mat=bag_m, step_x=0.52, step_z=0.17)
    v6.make_highpoly_sandbag_wall("B8D_RoofBagsR", loc=(x_d + 1.55, -0.4, 0.35), cols_range=range(-3, 4), rows_count=4, bag_mat=bag_m, step_x=0.52, step_z=0.17)
    v10.spawn_v11_glb_instance("pf_barbed_fence", "B8D_RoofWire", loc=(x_d - 2.4, 1.4, 0.0), rot_deg=(0, 0, 18), target_dims=(2.8, 0.9, 1.0), darken_mult=0.52)
    flag_d = dbp.make_dbp_flag("B8D_FlagQCQT", kind="vn_qcqt", loc=(x_d + 0.14, -0.05, 1.05), rot_deg=(0, -8, -12), height=3.1)
    hero_d = dbp.build_dbp_char("B8D_FlagSoldier", loc=(x_d - 0.18, -0.05, 1.02), role="vn_squad",
                                face_png="face_vn_determined.png", scale=0.94, rot_z=math.radians(14))
    ally_l = dbp.build_dbp_char("B8D_CheerL", loc=(x_d - 1.18, 0.18, 0.78), role="vn_squad",
                                face_png="face_vn_determined.png", scale=0.88, rot_z=math.radians(-18))
    ally_r = dbp.build_dbp_char("B8D_CheerR", loc=(x_d + 1.12, 0.22, 0.78), role="vn_squad",
                                face_png="face_vn_determined.png", scale=0.88, rot_z=math.radians(22))
    dbp.schedule_dbp_emotions(hero_d, [(f_start, "determined"), (f_d + 10, "calm_resolve")], f_start, f_end)
    dbp.schedule_dbp_emotions(ally_l, [(f_start, "determined"), (f_d + 8,  "laugh")], f_start, f_end)
    dbp.schedule_dbp_emotions(ally_r, [(f_start, "determined"), (f_d + 12, "laugh")], f_start, f_end)
    sm_d = v9env.make_v9_diagonal_smoke_plume("B8D_DawnValleySmoke", loc=(x_d + 4.8, 16.0, 3.8), length=10.5, radius=1.55,
                                              tilt_deg=-24.0, col_rgb=(0.68, 0.56, 0.62), density=0.55, f_start=f_start, f_end=f_end)

    for f in range(f_start, f_end + 1):
        # Animate S18 blinking orange encirclement artillery blooms on Mường Thanh relief map!
        for bl, bi in blooms:
            sc_b = 0.55 + 0.95 * (0.5 + 0.5 * math.sin(f * 0.45 + bi * 1.1))
            bl.scale = (sc_b, sc_b, sc_b); bl.keyframe_insert("scale", frame=f)
        # Animate S19 firing pulse & C-47 pass
        pulse = 1.0 if ((f - f_b) % 8) < 3 else 0.0
        muzzle_pt.data.energy = 320.0 * pulse
        muzzle_pt.data.keyframe_insert("energy", frame=f)
        u_b = v9.clamp01((f - f_b) / float(max(1, f_c - f_b)))
        if c47:
            c47.location = Vector((3.2 - 5.8 * u_b, 16.5, 9.6 + 0.4 * math.sin(u_b * 3.0)))
            c47.keyframe_insert("location", frame=f)
        recoil = 0.045 * pulse
        dbp.set_dbp_pose(g1, f, hip_offset=(0.0, -recoil, -0.02 * pulse), hip_rot=(0.12 + 0.06 * pulse, 0.0, 0.0),
                         hand_l_local=(-0.18, -0.18 - recoil, 1.05 + 0.04 * math.sin(f * 0.45)),
                         hand_r_local=(0.34, -0.16 - recoil, 1.08 + 0.04 * math.cos(f * 0.45)), expected_ground_z=0.0)
        dbp.set_dbp_pose(g2, f, hip_offset=(0.0, -recoil, -0.02 * pulse), hip_rot=(0.12 + 0.06 * pulse, 0.0, 0.0),
                         hand_l_local=(-0.34, -0.16 - recoil, 1.08 + 0.04 * math.sin(f * 0.45)),
                         hand_r_local=(0.18, -0.18 - recoil, 1.05 + 0.04 * math.cos(f * 0.45)), expected_ground_z=0.0)
        # Animate S20 SERIOUS collapse of miniature French Tricolor flag onto shaking valley map + stunned French officer!
        u_c = v9.ease_in_cubic(v9.clamp01((f - f_c) / float(max(1, f_d - f_c - 6))))
        fr_flag_fall.rotation_euler = Euler((math.radians(66.0 * u_c), math.radians(24.0 * u_c), math.radians(-14.0)), 'XYZ')
        fr_flag_fall.keyframe_insert("rotation_euler", frame=f)
        sh_j = 0.018 * math.sin(f * 2.2) if (f_c <= f < f_d) else 0.0
        dbp.set_dbp_pose(fr_stun, f, hip_offset=(0.0, 0.06 * u_c, sh_j), hip_rot=(0.14 - 0.06 * u_c, 0.0, 0.0),
                         head_rot=(-0.14 + 0.06 * u_c, 0.0, 0.0),
                         hand_l_world=Vector((x_c - 0.36, 0.30, tz_c + 0.25)),
                         hand_r_world=Vector((x_c + 0.42, 0.30, tz_c + 0.25)), expected_ground_z=0.0)
        shell_flash.data.energy = 280.0 if ((f - f_c) % 10) < 4 else 65.0
        shell_flash.data.keyframe_insert("energy", frame=f)
        # Animate S21 triumphant flag wave + 2 cheering teammates on De Castries roof!
        sw = math.radians(7.0 * math.sin(f * 0.22))
        flag_d.rotation_euler = Euler((0.0, math.radians(-8.0) + sw, math.radians(-12.0)), 'XYZ')
        flag_d.keyframe_insert("rotation_euler", frame=f)
        cheer_l = 0.14 * math.sin(f * 0.34)
        cheer_r = 0.14 * math.sin(f * 0.34 + 1.2)
        dbp.set_dbp_pose(hero_d, f, hip_offset=(0.0, 0.0, 0.02 * math.sin(f * 0.16)),
                         hand_l_world=Vector((x_d + 0.12, -0.06, 2.02)), hand_r_world=Vector((x_d + 0.14, -0.06, 2.38)), expected_ground_z=1.02)
        dbp.set_dbp_pose(ally_l, f, hip_offset=(0.0, 0.0, 0.025 * abs(math.sin(f * 0.34))),
                         hand_l_local=(-0.32, -0.12, 1.56 + cheer_l), hand_r_local=(0.24, -0.12, 1.12 + 0.06 * cheer_l), expected_ground_z=0.78)
        dbp.set_dbp_pose(ally_r, f, hip_offset=(0.0, 0.0, 0.025 * abs(math.sin(f * 0.34 + 1.2))),
                         hand_l_local=(-0.24, -0.12, 1.12 + 0.06 * cheer_r), hand_r_local=(0.32, -0.12, 1.56 + cheer_r), expected_ground_z=0.78)

    # V12 4-Stage FlyingCameraSpline (DOF OFF everywhere; gentle 45-deg crane-up on S21!)
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b8", f_start, f_end, [
        {"f0": f_start, "f1": f_b - 1, "dof_macro": False, "keys": [
            (0.0, (x_a - 0.25, -1.65, tz_a + 1.55), (x_a, 0.02, tz_a + 0.14), 30.0, 0.0),
            (1.0, (x_a + 0.15, -2.15, tz_a + 1.85), (x_a, 0.02, tz_a + 0.14), 26.0, 0.0),
        ]},
        {"f0": f_b, "f1": f_c - 1, "dof_macro": False,
         "kicks": [{"f_hit": f_b + 4, "amp_xy": 0.032, "amp_z": 0.028, "roll_deg": 0.8, "duration": 6}],
         "keys": [
            (0.0, (-1.85, -4.65, 1.25), (0.15, 0.85, 1.55), 26.0, 0.0),
            (1.0, ( 1.15, -4.45, 1.38), (0.35, 1.15, 2.15), 28.0, 0.0),
        ]},
        {"f0": f_c, "f1": f_d - 1, "dof_macro": False,
         "kicks": [{"f_hit": f_c + 6, "amp_xy": 0.028, "amp_z": 0.024, "roll_deg": 0.7, "duration": 6}],
         "keys": [
            (0.0, (x_c + 0.05, -2.05, tz_c + 1.05), (x_c + 0.02, 0.25, tz_c + 0.42), 34.0, 0.0),
            (1.0, (x_c + 0.04, -1.78, tz_c + 0.92), (x_c + 0.02, 0.28, tz_c + 0.40), 38.0, 0.0),
        ]},
        {"f0": f_d, "f1": f_end, "dof_macro": False, "keys": [
            (0.0, (x_d - 1.15, -4.85, 2.10), (x_d + 0.12, 0.0, 2.45), 28.0, 0.0),
            (1.0, (x_d + 1.10, -4.65, 2.75), (x_d + 0.14, 0.0, 2.60), 30.0, 0.0),
        ]},
    ], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [g1, g2, fr_stun, hero_d, ally_l, ally_r], fg_list, mg_list, bg_list, terrain,
                          shot_id="b8", is_outdoor=True,
                          check_frames=[f_start + int((f_end - f_start) * 0.42), f_start + int((f_end - f_start) * 0.67), f_start + int((f_end - f_start) * 0.86)])
    return sc


# ==================== BEAT 9: DAWN ON DỐC CHUỐI · NATIONAL TREASURE #510681 + SEAMLESS LOOP ====================

def build_beat9_treasure_loop(f_start=1575, f_end=1754, w=540, h=960, samples=22, motion_blur=False):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("D", with_cloud_gobo=True, f_start=f_start, f_end=f_end)
    terrain, fg_list, mg_list, bg_list = _build_doc_chuoi_slope(haze, mode="dawn", seed=1954)

    # Hero 61-K #510681 shifted cleanly right of left cliff in heroic 3/4 sunrise silhouette showing `510681` + Mũ Nan!
    gun = dbp.make_hero_61k_510681(
        "B9_61K_Treasure", loc=(0.35, 0.25, 0.06), rot_deg=(11.0, 0.0, -52.0),
        mode="towing", with_munan_on_shield=True,
    )
    mg_list.append(gun["root"])

    # Wooden wheel chocks (`pf_oak_plank_tile`) cleanly wedged behind wheels!
    chock_m = v6.a.make_matte_mat("B9_ChockWood", (0.38, 0.25, 0.14), (0.16, 0.10, 0.05), rough=0.84)
    for cx, cy in [(-0.35, -0.45), (0.95, -0.58)]:
        v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"B9_Chock_{cx:+.1f}",
                                   loc=(cx, cy, -0.10), rot_deg=(11, 0, -52),
                                   target_dims=(0.34, 0.16, 0.15), center_z=True, override_mat=chock_m)

    # Pure Golden Dawn Hero Monument on Dốc Chuối (ZERO fake museum billboard stuck in jungle mud!):
    # Diegetic brass spent shells + wooden wheel chocks + seated Mũ Nan + `510681` gun shield stencil tell the whole story!
    for si, (sx, sy) in enumerate([(-0.15, -1.15), (0.45, -1.28), (0.85, -1.05)]):
        sh = v10.spawn_v11_glb_instance("pf_artillery_shell", f"B9_DawnShell_{si}", loc=(sx, sy, -0.22),
                                        rot_deg=(90, 0, 25 + si * 42), target_height=0.22, darken_mult=0.88)
        if sh: fg_list.append(sh)

    # Warm golden sunrise front-key & rim catching `510681` stencil, woven mũ nan & spent brass shells warmly!
    v6.add_point_light("B9_DawnRimHero", loc=(2.6, -2.8, 2.2), energy=260.0, col_rgb=(1.0, 0.78, 0.44), radius=1.2)
    v6.add_point_light("B9_DawnFrontKey", loc=(-0.2, -4.4, 2.3), energy=290.0, col_rgb=(1.0, 0.84, 0.56), radius=1.4)
    sm_mist = v9env.make_v9_diagonal_smoke_plume("B9_DawnValleyMist", loc=(3.8, 12.0, 1.8), length=10.0, radius=1.8,
                                                tilt_deg=14.0, col_rgb=(0.96, 0.84, 0.72), density=0.35, f_start=f_start, f_end=f_end)
    bg_list.append(sm_mist)

    # V12 Smooth Catmull-Rom Dawn Push-In framing 3/4 61-K #510681 + Seated Mũ Nan + Spent Shells -> Loop Match!
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b9", f_start, f_end, [{
        "f0": f_start, "f1": f_end, "dof_macro": False,
        "keys": [
            (0.00, (1.15, -4.65, 1.15), (0.45, 0.05, 0.62), 30.0,  0.0),
            (0.88, (0.85, -4.15, 1.02), (0.45, 0.10, 0.66), 32.0,  0.0),
            (1.00, (1.92, -3.55, 0.72), (0.24, 0.35, 0.74), 24.0, -3.5),
        ],
    }], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [], fg_list, mg_list, bg_list, terrain,
                          shot_id="b9", is_outdoor=True, check_frames=[f_start + int((f_end - f_start) * 0.55)])
    return sc

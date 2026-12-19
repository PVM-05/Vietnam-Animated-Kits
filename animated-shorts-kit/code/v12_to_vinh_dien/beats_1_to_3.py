"""Beats 1 to 3 Blender 5.3 Cycles V11.3 Toon-Real3D Builders for 'Tô Vĩnh Diện — Khẩu Pháo Số 510681':
  - Beat 1 (`build_beat1_hook`): Dốc Chuối Night Bullet-Time Freeze Hook (Diện bracing foot on stump, steering outer trail inward!)
  - Beat 2 (`build_beat2_french_map`): Mường Thanh 3D Relief Map Table + `INFRANCHISSABLE` + Smug French Indochina Officer
  - Beat 3 (`build_beat3_jungle_haul`): Northwest Night Forest Haul by Hand (6 soldiers + camouflaged 61-K #510681 + 3 lantern islands)
"""
import bpy
import math
import os
import sys
import random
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


def _build_doc_chuoi_slope(haze_col, mode="night", seed=1954):
    """Build 4-Plane Dốc Chuối 20-deg mountain cliff road (Master v4):
    - Plane 0: Wet clay wheel ruts + historical wooden corduroy anti-mud logs + overhanging wild banana fronds
    - Plane 1: Steep cliff cut left (`namaqualand_cliff_01` + exposed `pine_roots` + mossy boulders) & ravine drop right
    - Plane 2: Wild `pf_banana_plant`, `pf_bamboo_grove`, `pf_tree_fern` + distant glowing haul-team lanterns
    - Plane 3: 3-layer misty Tây Bắc sawtooth mountain horizon + distant valley hỏa châu flares (night)!
    """
    fg_list, mg_list, bg_list = [], [], []
    mud_m = v9env.make_v9_wet_clay_puddle_mat(
        "DBP_DocChuoiMud", puddle_z=-0.22,
        dry_col=(0.14, 0.095, 0.068), wet_col=(0.045, 0.032, 0.028),
        water_col=(0.032, 0.048, 0.082), haze_col=haze_col, haze_amt=0.30,
        water_rough=0.16, coat_weight=0.36, coat_rough=0.16,
    )
    terrain = v8.make_cratered_battlefield_terrain(
        "DBP_SlopeRoad", mat=mud_m, size_x=28.0, size_y=36.0, center=(0.0, 2.0), nx=64, ny=72,
        flat_zone_xy=(-2.0, 2.0, -6.0, 8.0), craters=[], ridge_y=18.0, ridge_amp=0.35, seed=seed,
    )
    for v in terrain.data.vertices:
        vx, vy = v.co.x, v.co.y
        slope_z = 0.24 * vy
        if vx < -1.75:
            slope_z += min(5.5, ((-1.75 - vx) ** 1.35) * 0.95)
        elif vx > 1.85:
            slope_z -= min(7.5, ((vx - 1.85) ** 1.35) * 1.15)
        v.co.z += slope_z
    terrain.data.update()
    mg_list.append(terrain)

    # Historical Wooden Corduroy Anti-Mud Road Planks (`pf_boardwalk_plank`) embedded across steep Dốc Chuối track!
    cord_m = v6.make_hazed_matte("DBP_CorduroyLogM", (0.24, 0.16, 0.10), 0.88, haze_col, 6, 30, 0.16)
    for pi, py in enumerate((-2.4, -1.3, -0.2, 0.9, 2.0, 3.2, 4.4)):
        pl = v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"DBP_CordPlank_{pi}",
                                        loc=(-0.05 + (pi % 2) * 0.08, py, 0.24 * py - 0.02),
                                        rot_deg=(13.5, 0.0, (pi % 3 - 1) * 3.0),
                                        target_dims=(2.85, 0.34, 0.075), center_z=True, override_mat=cord_m)
        if pl and pi < 3: fg_list.append(pl)

    cliff_m = v6.make_hazed_matte("DBP_CliffRockM", (0.17, 0.19, 0.23), 0.88, haze_col, 6, 36, 0.20)
    for ci, (cx, cy, cz, rz, th) in enumerate([
        (-4.35, -3.2, -0.8, 12, 4.8),
        (-4.25,  1.2,  0.1, -8, 5.2),
        (-4.35,  5.6,  1.1, 16, 5.6),
        (-4.45, 10.2,  2.2, -12, 6.0),
    ]):
        cl = v10.spawn_v11_glb_instance("namaqualand_cliff_01", f"DBP_LeftCliff_{ci}",
                                        loc=(cx, cy, cz), rot_deg=(0, 0, rz),
                                        target_dims=(3.6, 5.0, th), override_mat=cliff_m)
        if cl: mg_list.append(cl)
        fb = v10.spawn_v11_glb_instance("pf_fern_boulder", f"DBP_CliffBoulder_{ci}",
                                        loc=(-2.25, cy + 0.8, 0.24 * (cy + 0.8) - 0.05),
                                        rot_deg=(0, 0, rz * 2), target_height=0.82, darken_mult=0.68,
                                        haze_col=haze_col, haze_fac=0.14)
        if fb: fg_list.append(fb)
    # World-Reactive mud tire ruts carved along Dốc Chuối artillery road!
    rut_l = dbp.pvm_world.make_wheel_ruts("DBP_DocChuoiRutL", [(-0.78, y, 0.24 * y) for y in (-4.0, -1.0, 2.0, 5.0, 8.0)], width=0.22, depth=0.04)
    rut_r = dbp.pvm_world.make_wheel_ruts("DBP_DocChuoiRutR", [( 0.78, y, 0.24 * y) for y in (-4.0, -1.0, 2.0, 5.0, 8.0)], width=0.22, depth=0.04)
    if rut_l: fg_list.append(rut_l)
    if rut_r: fg_list.append(rut_r)

    # Exposed subterranean roots clinging out of the left clay cut bank (`pine_roots`)!
    rt_m = v6.make_hazed_matte("DBP_CutBankRootM", (0.20, 0.14, 0.09), 0.90, haze_col, 6, 28, 0.15)
    for ri, ry in enumerate((-0.8, 2.6)):
        v10.spawn_v11_glb_instance("pine_roots", f"DBP_CliffRoot_{ri}",
                                   loc=(-2.15, ry, 0.24 * ry + 1.35), rot_deg=(0, 75, 15),
                                   target_height=0.95, override_mat=rt_m)

    # Signature Wild Banana Plants (`pf_banana_plant`) & Bamboo overhanging Dốc Chuối ravine!
    j_root, j_objs = dbp.scatter_northwest_jungle("DBP_DocChuoiJungle", [
        ("pf_banana_plant", ( 2.55, -1.8, -1.35), 3.4,  28),
        ("pf_banana_plant", ( 2.75,  2.2, -0.55), 3.8, -42),
        ("pf_banana_plant", ( 2.90,  6.2,  0.25), 3.6,  16),
        ("pf_banana_plant", (-3.40,  2.4,  2.10), 3.5, -20),
        ("pf_tropical_fern",( 2.10, -0.4, -0.25), 1.05, 14),
        ("pf_tropical_fern",(-1.95, -0.8,  0.05), 0.95, 65),
        ("pf_tree_fern",    ( 2.35,  4.1,  0.40), 2.1, -30),
        ("pf_bamboo_grove", (-4.20,  6.8,  2.60), 6.2,  12),
        ("pf_bamboo_grove", ( 4.60, 10.5, -0.80), 6.8, -22),
        ("pf_tall_pine",    (-5.50, 14.5,  3.80), 8.2,  35),
        ("pf_tall_pine",    ( 5.80, 16.5,  1.20), 8.6, -15),
    ], haze_col=haze_col, haze_fac=0.22, seed=seed)
    bg_list.extend(j_objs)

    # Plane 3: 3-Layer Misty Tây Bắc Sawtooth Mountain Ranges + Distant Valley Hỏa Châu Flares (night)!
    bg_list.append(dbp.make_tay_bac_mountain_horizon("DBP_SlopeMountains", mode=mode, y_offset=0.0, z_base=-1.2))
    if mode == "night":
        bg_list.append(dbp.make_distant_hoa_chau_flares("DBP_ValleyFlares", locs=((10.5, 36.0, 9.2), (18.0, 52.0, 13.0))))
    return terrain, fg_list, mg_list, bg_list


# ==================== BEAT 1: BULLET-TIME HOOK (DỐC CHUỐI NIGHT) ====================

def build_beat1_hook(f_start=0, f_end=119, w=540, h=960, samples=22, motion_blur=False):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("C")
    terrain, fg_list, mg_list, bg_list = _build_doc_chuoi_slope(haze, seed=1954)

    # Tilted glowing amber storm lantern + warm moonlight readability fill illuminating 61-K #510681 & Tô Vĩnh Diện!
    lan = dbp.add_storm_lantern_prop("B1_TiltedLantern", loc=(-1.45, -1.65, -0.36), energy=260.0,
                                     col=(1.0, 0.74, 0.38), radius=0.28, tilt_deg=26.0)
    fg_list.append(lan)
    v6.add_point_light("B1_MoonRimFill", loc=(2.6, -3.6, 3.0), energy=190.0, col_rgb=(0.60, 0.76, 1.0), radius=1.5)
    v6.add_point_light("B1_HeroFaceKey", loc=(1.4, -1.8, 1.9), energy=120.0, col_rgb=(1.0, 0.82, 0.56), radius=0.65)

    # Gnarled Tree Stump + Roots right where Tô Vĩnh Diện plants his foot to leverage the outer trail!
    stump = v10.load_v10_isolated_asset("tree_stump_01", "B1_BraceStump", loc=(1.18, 0.92, 0.18),
                                        rot_deg=(0, 0, 32), target_height=0.58, darken_mult=0.78)
    if stump: fg_list.append(stump)

    # HERO 37MM 61-K #510681 angled steeply on Dốc Chuối, turning its nose inward toward the left cliff!
    gun_loc0 = Vector((-0.05, -0.55, -0.10))
    gun_loc1 = Vector((-0.12, -0.78, -0.16))
    gun = dbp.make_hero_61k_510681("B1_61K_510681", loc=tuple(gun_loc0), rot_deg=(13.5, 0.0, 22.0), mode="towing")
    mg_list.append(gun["root"])

    # HERO TÔ VĨNH DIỆN positioned snugly beside outer steering trail — V12 Cel-Clean White Night Head + 4-Beat ParamFace!
    dien = dbp.build_dbp_char(
        "B1_ToVinhDien", loc=(0.64, 1.12, 0.22), role="vn_dien", face_png="face_vn_strain_teeth.png",
        scale=0.96, rot_z=math.radians(-42.0),
    )
    dbp.schedule_dbp_emotions(dien, [(f_start, "strain_grit"), (f_start + 36, "calm_resolve")], f_start, f_end)

    # Frozen mid-air kicking pebbles (`stone_01` inked toon) + snapped whipping winch rope!
    peb_m = v6.make_hazed_matte("B1_FlyPebbleM", (0.34, 0.30, 0.26), 0.86, haze, 4, 24, 0.08)
    for pi, (px, py, pz, ps) in enumerate([
        (-0.55, -1.42, 0.14, 0.09), (0.85, -1.10, 0.32, 0.08), (1.35, -0.42, 0.55, 0.11),
        (-0.22, -1.78, 0.38, 0.07), (1.05,  0.42, 0.85, 0.08),
    ]):
        pk = v10.spawn_v11_glb_instance("stone_01", f"B1_FrozenPeb_{pi}", loc=(px, py, pz),
                                        rot_deg=(pi * 55, pi * 37, pi * 20),
                                        target_dims=(ps * 1.4, ps, ps * 1.1), center_z=True, override_mat=peb_m)
        if pk:
            v6.add_solidify_ink(pk, thickness=0.045)
            fg_list.append(pk)

    # Snapped hemp winch rope whipping dramatically across foreground air
    rope = dbp.make_twisted_rope_curve(
        "B1_SnappedRope", [], radius=0.024,
        snapped_gap=[
            [(0.05, 1.55, 0.55), (0.28, 2.35, 1.05), (0.12, 3.05, 1.42)],
            [(-0.22, 4.10, 1.48), (-0.42, 5.20, 1.58), (-0.65, 6.20, 1.72)],
        ]
    )
    fg_list.append(rope)

    # Animate 0.6s live slide (`f_start..f_start+18`) -> BULLET-TIME FREEZE (`f_start+18..f_end`)!
    f_freeze = f_start + 18
    for f in range(f_start, f_end + 1):
        u_slide = v9.clamp01((f - f_start) / 18.0)
        gl = gun_loc0.lerp(gun_loc1, v9.ease_out_cubic(u_slide))
        gun["root"].location = gl
        gun["root"].keyframe_insert("location", frame=f)
        for wp in gun["wheels"]:
            wp.rotation_euler = Euler((u_slide * 0.95, 0.0, 0.0), 'XYZ')
            wp.keyframe_insert("rotation_euler", frame=f)
        bpy.context.view_layer.update()
        # World-space IK grip directly onto outer trail handle bars!
        g_l = gun["grips"]["outer_trail_l"].matrix_world.translation
        g_r = gun["grips"]["outer_trail_r"].matrix_world.translation
        dbp.set_dbp_pose(
            dien, f,
            hip_offset=(0.0, -0.05 * u_slide, -0.14),
            hip_rot=(0.34, 0.16, 0.0),
            head_rot=(-0.18, 0.0, 0.24),
            hand_l_world=g_l, hand_r_world=g_r,
            elbow_pole_l=Vector((-0.55, -0.75, 0.35)),
            elbow_pole_r=Vector(( 0.65, -0.65, 0.35)),
            foot_l_local=(-0.18, -0.36, 0.14),   # Oriented 3D rubber sandal braced into gnarled tree stump!
            foot_r_local=( 0.22,  0.22, 0.04),
            expected_ground_z=0.22,
        )

    # V12 Centripetal Catmull-Rom Flying Camera (`24mm`, subtle Dutch `-4°`, DOF OFF per Master v4!)
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b1", f_start, f_end, [{
        "f0": f_start, "f1": f_end, "dof_macro": False,
        "keys": [
            (0.00, (1.92, -3.55, 0.72), (0.24, 0.35, 0.74), 24.0, -3.5),
            (0.20, (1.76, -3.66, 0.70), (0.24, 0.28, 0.74), 24.5, -4.0),
            (1.00, (0.98, -3.95, 0.80), (0.22, 0.32, 0.78), 25.5, -2.5),
        ],
    }], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [dien], fg_list, mg_list, bg_list, terrain,
                          shot_id="b1", is_outdoor=True, check_frames=[f_start + int((f_end - f_start) * 0.25)])
    return sc


# ==================== BEAT 2: MƯỜNG THANH 3D RELIEF MAP & FRENCH OFFICER ====================

def build_beat2_french_map(f_start=120, f_end=299, w=540, h=960, samples=22, motion_blur=False):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("A")
    # Warm daylight French command headquarters room (real `pf_boardwalk_plank` walls + `wooden_table_02` + `caged_hanging_light`!)
    wood_wall = v6.make_pbr_planks_mat("B2_WallPlanks", tint=(0.46, 0.34, 0.22))
    wood_fl   = v6.make_pbr_planks_mat("B2_FloorWood", tint=(0.28, 0.19, 0.12))
    v8.make_beveled_plank_wall("B2_BackWall", loc=(0.0, 2.35, 1.55), width=7.4, height=3.3, wood_mat=wood_wall)
    for fx in (-2.0, 0.0, 2.0):
        v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"B2_Floor_{fx:+.0f}", loc=(fx, 0.0, -0.04),
                                   target_dims=(2.4, 5.2, 0.10), center_z=True, override_mat=wood_fl)
    v6.add_point_light("B2_TableLampKey", (0.0, -0.35, 2.45), energy=190.0, col_rgb=(1.0, 0.88, 0.68), radius=0.45)
    v6.add_point_light("B2_FrontFill",    (-0.6, -2.5, 1.80), energy=65.0, col_rgb=(0.86, 0.92, 1.0), radius=0.80)
    cage = v7.load_v7_asset("caged_hanging_light", "B2_CeilingLamp", loc=(0.0, 0.10, 2.38), rot_deg=(0, 0, 0), target_max_dim=0.44)

    # Real CC0 `wooden_table_02` War Map Table
    tbl = v7.load_v7_asset("wooden_table_02", "B2_WarTable", loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 0), target_height=0.82)
    if tbl:
        tbl.scale.x *= 1.85; tbl.scale.y *= 1.32
    bpy.context.view_layer.update()
    t_min, t_max, t_sz = v7.get_world_aabb(tbl)
    tz = t_max.z

    # Sculpted 3D Mường Thanh Valley Relief Diorama sitting cleanly ON tabletop (oval basin + encircling mountains!)
    map_m = dbp.make_toon_image_mat("B2_ValleyMapM", "dbp_map_dien_bien.png", rough=0.82, spec=0.10)
    relief = v8.make_cratered_battlefield_terrain(
        "B2_MuongThanhRelief", mat=map_m, size_x=1.56, size_y=1.02, center=(0.0, 0.02),
        nx=48, ny=36, flat_zone_xy=(-0.38, 0.38, -0.22, 0.22), craters=[], ridge_y=0.0, ridge_amp=0.0, seed=1954,
    )
    # Sculpt authentic oval valley basin surrounded by dramatic rising highland mountain ring!
    for v in relief.data.vertices:
        vx, vy = v.co.x, v.co.y - 0.02
        rn = math.hypot(vx / 0.44, vy / 0.28)
        if rn > 0.85:
            h_mtn = min(0.32, ((rn - 0.85) ** 1.25) * 0.28) * (0.75 + 0.25 * math.sin(vx * 9.0 + vy * 7.0))
            v.co.z = h_mtn
        else:
            v.co.z = 0.012
    relief.data.update()
    relief.location.z = tz + 0.005
    # Generate clean planar UVs [0..1] across tabletop relief so `dbp_map_dien_bien.png` maps edge-to-edge!
    if not relief.data.uv_layers:
        relief.data.uv_layers.new(name="UVMap")
    uv_l = relief.data.uv_layers.active.data
    for poly in relief.data.polygons:
        for li in poly.loop_indices:
            co = relief.data.vertices[relief.data.loops[li].vertex_index].co
            uv_l[li].uv = ((co.x + 0.78) / 1.56, (co.y + 0.49) / 1.02)

    # Miniature Pop-Up French Strongpoints (`cement_bag`, `pf_soldiers_tent`, French Tricolor flags!)
    fg_list, mg_list, bg_list = [relief], [tbl], []
    if cage: bg_list.append(cage)
    bag_m = v6.a.make_matte_mat("B2_MiniBag", (0.76, 0.68, 0.50), (0.42, 0.36, 0.24), rough=0.84)
    for si, (sx, sy) in enumerate([(-0.18, 0.05), (0.16, -0.06), (0.02, 0.08), (-0.06, -0.10)]):
        sb = v10.spawn_v11_glb_instance("pf_sandbag_wall", f"B2_MiniFort_{si}", loc=(sx, sy, tz + 0.015),
                                        rot_deg=(0, 0, si * 48), target_height=0.055, override_mat=bag_m)
        if sb: fg_list.append(sb)
        tn = v10.spawn_v11_glb_instance("pf_soldiers_tent", f"B2_MiniTent_{si}", loc=(sx + 0.07, sy + 0.04, tz + 0.015),
                                        rot_deg=(0, 0, si * 32), target_height=0.062, darken_mult=0.80)
        if tn: mg_list.append(tn)
    # 2 Miniature Waving French Tricolor Flags + 2 Miniature `pf_c47_aircraft` on Mường Thanh Airstrip!
    for fi, (fx, fy) in enumerate([(0.0, 0.02), (0.22, -0.04)]):
        fg_list.append(dbp.make_dbp_flag(f"B2_MiniFrFlag_{fi}", kind="french", loc=(fx, fy, tz + 0.015),
                                         rot_deg=(0, 0, -15 + fi * 28), height=0.22))
    for ai, (ax, ay, arz) in enumerate([(-0.08, -0.04, 24), (0.10, -0.11, 18)]):
        ap = v10.load_v10_isolated_asset("pf_c47_aircraft", f"B2_MiniC47_{ai}", loc=(ax, ay, tz + 0.018),
                                         rot_deg=(0, 0, arz), target_max_dim=0.14, darken_mult=0.82)
        if ap: bg_list.append(ap)

    # Pure Ricks Visual Storytelling (ZERO fake pinned text cards!): steep sculpted mountains + French strongpoints + C-47s!
    # Add extra miniature mountain pine clusters on the high northern rim so the valley looks genuinely fortified!
    pine_m_mini = v6.a.make_matte_mat("B2_MiniRidgePine", (0.14, 0.28, 0.12), (0.06, 0.12, 0.05), rough=0.86)
    for mi, (mx, my, mz) in enumerate([(-0.48, 0.22, tz + 0.18), (0.46, 0.24, tz + 0.18), (-0.42, -0.22, tz + 0.16)]):
        mp = v10.spawn_v11_glb_instance("pf_tall_pine", f"B2_MiniMtnTree_{mi}", loc=(mx, my, mz),
                                        rot_deg=(0, 0, mi * 45), target_height=0.14, override_mat=pine_m_mini)
        if mp: fg_list.append(mp)

    # Real Polyfork Wine Glass + Wine Bottle on right corner of war table!
    wglass = v10.load_v10_isolated_asset("pf_wine_glass", "B2_FrWineGlass", loc=(0.66, -0.22, tz),
                                         rot_deg=(0, 0, 0), target_height=0.18, darken_mult=0.92)
    wbottle = v10.load_v10_isolated_asset("pf_wine_bottle", "B2_FrWineBottle", loc=(0.78, -0.10, tz),
                                          rot_deg=(0, 0, 20), target_height=0.28, darken_mult=0.80)
    if wglass: fg_list.append(wglass)
    if wbottle: mg_list.append(wbottle)

    # Background shelf & radio inside French HQ (`vintage_radio_transceiver`, `pf_boardwalk_plank` shelf)
    v10.spawn_v11_glb_instance("pf_boardwalk_plank", "B2_BgShelf", loc=(0.0, 2.15, 1.92),
                               target_dims=(3.6, 0.34, 0.065), center_z=True, override_mat=wood_wall)
    bg_rad = v10.load_v10_isolated_asset("vintage_radio_transceiver", "B2_BgRadio", loc=(-0.95, 2.12, 1.95),
                                         rot_deg=(0, 0, 14), target_height=0.36, darken_mult=0.72)
    if bg_rad: bg_list.append(bg_rad)
    bg_ch = v7.load_v7_asset("WoodenChair_01", "B2_BgChair", loc=(1.55, 1.35, 0.0), rot_deg=(0, 0, -120), target_height=0.90)
    if bg_ch: bg_list.append(bg_ch)

    # Giant-Scale Smug French Indochina Officer w/ 3D Mustache & V12 4-Beat Smug -> Laugh transition!
    fr = dbp.build_dbp_char(
        "B2_FrenchOfficer", loc=(0.06, 0.92, 0.0), role="fr_officer", face_png="face_fr_smug.png",
        scale=0.98, rot_z=0.0, show_legs=True,
    )
    f_laugh = f_start + int((f_end - f_start) * 0.56)
    dbp.schedule_dbp_emotions(fr, [(f_start, "smug"), (f_laugh - 5, "laugh")], f_start, f_end)

    # Wooden pointer swagger stick with standardized V12 `PropGripSocket`!
    stk_m = v6.a.make_matte_mat("B2_SwaggerStickM", (0.28, 0.14, 0.06), (0.12, 0.06, 0.02), rough=0.62)
    stick = v10.spawn_v11_glb_instance("pf_oak_plank_tile", "B2_SwaggerStick", loc=(-0.34, 0.24, tz + 0.36),
                                       rot_deg=(28, 0, -24), target_dims=(0.024, 0.54, 0.024),
                                       center_z=True, override_mat=stk_m)
    if stick:
        v6.add_solidify_ink(stick, thickness=0.025)
        dbp.pvm_world.register_prop_grips(stick, left_local=(0.0, 0.14, 0.0))

    for f in range(f_start, f_end + 1):
        laugh_u = v9.interp_track(f, [(f_start, 0.0, "hold"), (f_laugh - 4, 0.0, "out_back"), (f_laugh + 4, 1.0, "hold"), (f_end, 1.0)])
        chuckle = 0.022 * math.sin(f * 0.85) * laugh_u
        tap_z = 0.045 * abs(math.sin(f * 0.35)) * (1.0 - laugh_u)
        hl_w = Vector((-0.36, 0.28, tz + 0.38 + tap_z))
        hr_w = Vector((0.56, 0.14, tz + 0.22 + chuckle * 1.5))
        if stick:
            stick.location = hl_w + Vector((-0.08, -0.06, -0.04))
            stick.keyframe_insert("location", frame=f)
        dbp.set_dbp_pose(
            fr, f,
            hip_offset=(0.0, 0.0, chuckle),
            hip_rot=(0.10 - 0.18 * laugh_u, 0.0, 0.0),
            head_rot=(-0.10 + 0.26 * laugh_u, 0.0, 0.08 * math.sin(f * 0.18)),
            hand_l_world=hl_w, hand_r_world=hr_w,
            elbow_pole_l=Vector((-1.15, -0.35, 0.22)),
            elbow_pole_r=Vector(( 1.15, -0.35, 0.18)),
            expected_ground_z=0.0,
        )

    # V12 Smooth Catmull-Rom Crane-Down Orbit around Mường Thanh 3D Relief Map -> Smug Laughing French Officer!
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b2", f_start, f_end, [{
        "f0": f_start, "f1": f_end, "dof_macro": False,
        "keys": [
            (0.00, (-1.15, -2.55, 2.38), (0.00, 0.05, tz + 0.12), 34.0, 0.0),
            (0.52, ( 0.05, -2.45, 1.88), (0.04, 0.32, tz + 0.58), 36.0, 0.0),
            (1.00, ( 0.04, -2.14, 1.78), (0.05, 0.55, tz + 0.72), 42.0, 0.0),
        ],
    }], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [fr], fg_list, mg_list, bg_list, relief,
                          shot_id="b2", is_outdoor=False, check_frames=[f_start + int((f_end - f_start) * 0.72)])
    return sc


# ==================== BEAT 3: NORTHWEST JUNGLE NIGHT HAUL BY HAND ====================

def build_beat3_jungle_haul(f_start=300, f_end=524, w=540, h=960, samples=22, motion_blur=False):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("B")
    mud_m = v9env.make_v9_wet_clay_puddle_mat(
        "B3_JungleMud", puddle_z=-0.08,
        dry_col=(0.15, 0.095, 0.065), wet_col=(0.048, 0.034, 0.032),
        water_col=(0.038, 0.055, 0.095), haze_col=haze, haze_amt=0.28,
        water_rough=0.14, coat_weight=0.45, coat_rough=0.14,
    )
    terrain = v8.make_cratered_battlefield_terrain(
        "B3_JungleTrack", mat=mud_m, size_x=42.0, size_y=28.0, center=(0.0, 2.0), nx=72, ny=56,
        flat_zone_xy=(-10.0, 10.0, -2.5, 2.5), craters=[(-3.5, -3.5, 1.8, 0.16), (2.8, -3.2, 2.0, 0.18)],
        ridge_y=9.5, ridge_amp=1.35, seed=1954,
    )
    fg_list, mg_list, bg_list = [], [terrain], []

    # 3 Warm Amber Storm Lantern Islands + Soft Overhead Moonlight Fill so night jungle haul reads richly!
    pole_m = v6.a.make_matte_mat("B3_LanternStakeM", (0.24, 0.15, 0.08), (0.10, 0.06, 0.03), rough=0.86)
    for li, lx in enumerate((-2.8, 0.4, 3.6)):
        v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"B3_LanStake_{li}", loc=(lx, 1.75, 0.95),
                                   target_dims=(0.10, 0.10, 1.90), center_z=True, override_mat=pole_m)
        ln = dbp.add_storm_lantern_prop(f"B3_TrailLantern_{li}", loc=(lx, 1.55, 1.62), energy=265.0,
                                        col=(1.0, 0.72, 0.36), radius=0.35)
        mg_list.append(ln)
    v6.add_point_light("B3_MoonFrontBounce", loc=(0.2, -4.8, 3.2), energy=240.0, col_rgb=(0.66, 0.78, 1.0), radius=1.8)

    # Dense Stylized Northwest Vietnam Jungle Backdrop + Foreground Ferns & Fallen Log (`dead_tree_trunk_02` horizontal!)
    j_root, j_objs = dbp.scatter_northwest_jungle("B3_JungleFoliage", [
        ("pf_banana_plant",  (-5.2, 3.4, 0.0), 3.8,  24),
        ("pf_banana_plant",  (-1.4, 4.0, 0.0), 3.6, -32),
        ("pf_banana_plant",  ( 2.6, 3.8, 0.0), 4.0,  18),
        ("pf_banana_plant",  ( 6.2, 3.5, 0.0), 3.7, -45),
        ("pf_bamboo_grove",  (-3.5, 5.2, 0.0), 5.6,  14),
        ("pf_bamboo_grove",  ( 0.8, 5.6, 0.0), 6.0, -18),
        ("pf_bamboo_grove",  ( 4.8, 5.0, 0.0), 5.8,  32),
        ("pf_tree_fern",     (-2.2, 2.5, 0.0), 1.85, 12),
        ("pf_tree_fern",     ( 3.2, 2.6, 0.0), 1.95,-25),
        ("pf_tropical_fern", (-3.8,-2.4, 0.0), 0.92, 42),
        ("pf_tropical_fern", ( 1.8,-2.6, 0.0), 0.88,-18),
        ("pf_tall_pine",     (-6.5, 8.8, 0.3), 7.8,  10),
        ("pf_tall_pine",     (-0.5, 9.2, 0.4), 8.2, -24),
        ("pf_tall_pine",     ( 5.5, 8.6, 0.3), 7.6,  28),
    ], haze_col=haze, haze_fac=0.20, seed=1954)
    bg_list.extend(j_objs)
    bg_list.append(dbp.make_tay_bac_mountain_horizon("B3_NightMountains", mode="night", y_offset=6.0, z_base=-0.5))
    # Historical corduroy anti-mud wooden planks embedded along the jungle haul road!
    cord_j = v6.make_hazed_matte("B3_CorduroyWood", (0.24, 0.16, 0.10), 0.88, haze, 6, 30, 0.18)
    for pi, px in enumerate((-3.2, -1.6, 0.0, 1.6, 3.2, 4.8)):
        v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"B3_CordPlank_{pi}", loc=(px, 0.0, 0.01),
                                   rot_deg=(0, 0, 90 + (pi % 3 - 1) * 4), target_dims=(2.6, 0.36, 0.06),
                                   center_z=True, override_mat=cord_j)
    log_fg = v10.load_v10_isolated_asset("dead_tree_trunk_02", "B3_FallenLog", loc=(-4.4, -2.2, 0.0),
                                         rot_deg=(0, 0, 12), target_max_dim=2.6, darken_mult=0.58)
    cr_fg = v10.load_v10_isolated_asset("wooden_crate_01", "B3_AmmoCrate", loc=(3.2, 2.2, 0.0),
                                        rot_deg=(0, 0, -18), target_height=0.48, darken_mult=0.68)
    if log_fg: fg_list.append(log_fg)
    if cr_fg: mg_list.append(cr_fg)

    # HERO CAMOUFLAGED 61-K #510681 hauled Left -> Right along +X (`rot_z=-90°` so towing trails point +X!)
    gun = dbp.make_hero_61k_510681("B3_61K_Camo", loc=(-2.2, 0.0, 0.0), rot_deg=(0, 0, -90),
                                   mode="towing", with_camo_net=True)
    mg_list.append(gun["root"])

    # 5 Vietnamese Soldiers turned 3/4 toward camera — V12 Cel-Clean White Night Heads + 4-Beat ParamFace + Oriented Sandals!
    dien = dbp.build_dbp_char(
        "B3_ToVinhDien", loc=(-0.15, -0.58, 0.0), role="vn_dien", face_png="face_vn_strain_teeth.png",
        scale=0.96, rot_z=math.radians(44.0),
    )
    dbp.schedule_dbp_emotions(dien, [(f_start, "determined"), (f_start + 55, "strain_grit")], f_start, f_end)
    haulers = []
    hauler_specs = [
        (0.85, -0.52, "face_vn_grit.png"),
        (1.75, -0.48, "face_vn_tired_sweat.png"),
        (2.65, -0.52, "face_vn_grit.png"),
        (1.25,  0.54, "face_vn_tired_sweat.png"),
        (2.25,  0.56, "face_vn_grit.png"),
    ]
    for hi, (hx, hy, hf) in enumerate(hauler_specs):
        h_ch = dbp.build_dbp_char(
            f"B3_Hauler_{hi}", loc=(hx, hy, 0.0), role="vn_squad", face_png=hf,
            scale=0.93, rot_z=math.radians(48.0),
        )
        dbp.schedule_dbp_emotions(h_ch, [(f_start, "tired" if hi % 2 else "determined"), (f_start + 45 + hi * 8, "strain_grit")], f_start, f_end)
        haulers.append((h_ch, hx, hy))

    # Twin Taut Hemp Haul Ropes moving together with the squad & cannon!
    rope_grp = bpy.data.objects.new("B3_HaulRopesGrp", None); bpy.context.collection.objects.link(rope_grp)
    r_front = dbp.make_twisted_rope_curve("B3_RopeFront", [(0.02, -0.10, 0.48), (0.85, -0.46, 0.92), (1.75, -0.44, 0.94), (2.75, -0.48, 0.92)], radius=0.022)
    r_back  = dbp.make_twisted_rope_curve("B3_RopeBack",  [(0.02,  0.10, 0.48), (1.25,  0.48, 0.92), (2.35,  0.50, 0.92)], radius=0.022)
    r_front.parent = rope_grp; r_back.parent = rope_grp
    fg_list.extend([r_front, r_back])

    # Animate heavy rhythmic pulling forward (`+2.2m` over the beat) + brief domino stumble at 72% beat!
    f_dom = f_start + int((f_end - f_start) * 0.72)
    for f in range(f_start, f_end + 1):
        u = (f - f_start) / float(max(1, f_end - f_start))
        # Rhythmic heave-ho progression (`u` + rhythmic pulse)
        dx = u * 2.15 + 0.06 * math.sin(f * 0.22)
        gun["root"].location = Vector((-2.2 + dx, 0.0, 0.0))
        gun["root"].keyframe_insert("location", frame=f)
        rope_grp.location = Vector((dx, 0.0, 0.0))
        rope_grp.keyframe_insert("location", frame=f)
        for wp in gun["wheels"]:
            wp.rotation_euler = Euler((-dx / 0.41, 0.0, 0.0), 'XYZ')
            wp.keyframe_insert("rotation_euler", frame=f)

        heave = 0.05 * math.sin(f * 0.22)
        dbp.set_dbp_pose(
            dien, f,
            root_loc=(-0.15 + dx, -0.58, 0.0),
            hip_offset=(0.0, 0.0, -0.06 + heave),
            hip_rot=(0.24, 0.0, 0.0),
            hand_l_world=Vector((0.02 + dx, -0.26, 0.56)),
            hand_r_world=Vector((0.12 + dx, -0.10, 0.52)),
            foot_l_local=(-0.14, -0.24, 0.0),
            foot_r_local=( 0.14,  0.22, 0.0),
            expected_ground_z=0.0,
        )
        # Domino slip & collective recovery around `f_dom`
        dom_u = math.exp(-((f - f_dom) / 9.0) ** 2)
        for hi, (h_ch, hx, hy) in enumerate(haulers):
            step = 0.10 * math.sin(f * 0.22 + hi * 0.9)
            slip_lean = 0.28 * dom_u * (1.0 if hi in (0, 1, 2) else 0.5)
            dbp.set_dbp_pose(
                h_ch, f,
                root_loc=(hx + dx, hy, 0.0),
                hip_offset=(0.0, 0.0, -0.05 - 0.08 * dom_u + heave),
                hip_rot=(0.28 + slip_lean, 0.0, 0.0),
                hand_l_world=Vector((hx + dx - 0.18, hy + (0.04 if hy < 0 else -0.04), 0.92)),
                hand_r_world=Vector((hx + dx + 0.16, hy + (0.04 if hy < 0 else -0.04), 0.94)),
                foot_l_local=(-0.12, -0.22 + step, 0.0),
                foot_r_local=( 0.12,  0.20 - step, 0.0),
                expected_ground_z=0.0,
            )

    # V12 4-Stage FlyingCameraSpline: S04 Wide Track (DOF OFF) -> S05 50mm Shoulder Rope Macro (DOF ON f/2.2) ->
    # S06 42mm Mud Sandal Macro (DOF ON f/2.4) -> S07 Wide Domino Catch (DOF OFF)!
    f_s05 = f_start + int((f_end - f_start) * 0.42)
    f_s06 = f_start + int((f_end - f_start) * 0.58)
    f_s07 = f_start + int((f_end - f_start) * 0.72)
    dx_s5 = 0.49 * 2.15
    dx_s6 = 0.65 * 2.15
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b3", f_start, f_end, [
        {"f0": f_start, "f1": f_s05 - 1, "dof_macro": False, "keys": [
            (0.0, (-0.85, -5.85, 1.38), (-0.45, 0.0, 0.92), 28.0, 0.0),
            (1.0, ( 0.35, -5.65, 1.35), ( 0.35, 0.0, 0.90), 29.0, 0.0),
        ]},
        {"f0": f_s05, "f1": f_s06 - 1, "dof_macro": True, "fstop": 2.2, "keys": [
            (0.0, (0.85 + dx_s5 + 1.15, -2.05, 1.24), (0.85 + dx_s5 + 0.04, -0.50, 1.06), 46.0, 0.0),
            (1.0, (0.85 + dx_s5 + 1.32, -1.92, 1.24), (0.85 + dx_s5 + 0.14, -0.50, 1.08), 50.0, 0.0),
        ]},
        {"f0": f_s06, "f1": f_s07 - 1, "dof_macro": True, "fstop": 2.4, "keys": [
            (0.0, (-0.15 + dx_s6 + 1.45, -2.45, 0.34), (-0.45 + dx_s6, -0.25, 0.32), 40.0, 0.0),
            (1.0, (-0.15 + dx_s6 + 1.65, -2.35, 0.34), (-0.30 + dx_s6, -0.25, 0.32), 44.0, 0.0),
        ]},
        {"f0": f_s07, "f1": f_end, "dof_macro": False, "keys": [
            (0.0, (0.95, -5.45, 1.32), (0.85, 0.0, 0.88), 30.0, 0.0),
            (1.0, (1.55, -5.45, 1.32), (1.25, 0.0, 0.88), 31.0, 0.0),
        ]},
    ], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [dien] + [h[0] for h in haulers], fg_list, mg_list, bg_list, terrain,
                          shot_id="b3", is_outdoor=True, check_frames=[f_start + int((f_end - f_start) * 0.25)])
    return sc

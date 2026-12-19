"""Beats 4 to 6 Blender 5.3 Cycles V11.3 Toon-Real3D Builders for 'Tô Vĩnh Diện — Khẩu Pháo Số 510681':
  - Beat 4 (`build_beat4_pullout`): Stage A/B "Kéo Ra!" Deadpan Twist + Stage C Command Tent (Hands-Only on Map, ZERO face!)
  - Beat 5 (`build_beat5_doc_chuoi_snap`): `ĐÊM 1/2/1954 · DỐC CHUỐI` Wide Slope -> 100mm Macro Winch Rope Snap!
  - Beat 6 (`build_beat6_pivot_brace`): "Thà Hy Sinh, Quyết Bảo Vệ Pháo!" — Vertigo Dolly-Zoom + Outer Trail Switch & Stump Foot Brace!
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


# ==================== BEAT 4: "KÉO RA!" DEADPAN + COMMAND TENT (HANDS-ONLY) ====================

def build_beat4_pullout(f_start=525, f_end=704, w=540, h=960, samples=22, motion_blur=False):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("B")
    mud_m = v6.make_hazed_matte("B4_PitMud", (0.14, 0.09, 0.06), 0.90, haze, 10, 42, 0.25)
    terrain = v8.make_cratered_battlefield_terrain(
        "B4_PitGround", mat=mud_m, size_x=38.0, size_y=28.0, center=(4.0, 2.0), nx=48, ny=48,
        flat_zone_xy=(-6.0, 16.0, -4.0, 6.0), craters=[], ridge_y=12.0, ridge_amp=0.8, seed=1954,
    )
    fg_list, mg_list, bg_list = [], [terrain], []

    # --- STAGE 1 (`x = 0`): Dug-in Gun Emplacement ("Kéo Ra!" Deadpan Gag — last comedy in the film!) ---
    bag_m = v6.make_pbr_linen_sandbag_mat("B4_PitBags", tint=(0.38, 0.34, 0.24), haze_col=haze, haze_amt=0.14)
    mg_list.append(v6.make_curved_sandbag_arc("B4_EmplaceArc", center=(0.0, 1.5, 0.0), radius=2.6,
                                              ang_start_deg=25, ang_end_deg=155, rows_count=5, bags_per_row=12,
                                              bag_mat=bag_m, step_z=0.16, jitter_seed=1954))
    gun = dbp.make_hero_61k_510681("B4_61K_Settled", loc=(-0.95, 1.25, 0.0), rot_deg=(0, 0, -25),
                                   mode="towing", with_camo_net=True)
    mg_list.append(gun["root"])
    lan_p = dbp.add_storm_lantern_prop("B4_PitLantern", loc=(0.45, -0.55, 0.0), energy=130.0)
    fg_list.append(lan_p)
    j_r, j_o = dbp.scatter_northwest_jungle("B4_PitJungle", [
        ("pf_banana_plant", (-3.2, 3.8, 0.0), 3.6, 20),
        ("pf_bamboo_grove", ( 2.8, 4.4, 0.0), 5.2, -18),
        ("pf_tropical_fern",(-2.2,-0.8, 0.0), 0.90, 35),
        ("pf_tall_pine",    ( 0.0, 8.2, 0.2), 7.5, 12),
    ], haze_col=haze, haze_fac=0.18, seed=1954)
    bg_list.extend(j_o)

    # 3 Exhausted Squadmates transitioning via V12 4-beat `tired` -> `deadpan` + Courier `worried` -> `shock_solemn`!
    f_deadpan = f_start + int((f_end - f_start) * 0.32)
    f_tent    = f_start + int((f_end - f_start) * 0.64)
    sq_chars = []
    for si, (sx, sy, rz) in enumerate([(-0.22, 0.25, -8), (0.50, 0.22, 6), (1.22, 0.32, 16)]):
        ch = dbp.build_dbp_char(
            f"B4_Squad_{si}", loc=(sx, sy, 0.0), role="vn_squad", face_png="face_vn_tired_sweat.png",
            scale=0.95, rot_z=math.radians(rz),
        )
        dbp.schedule_dbp_emotions(ch, [(f_start, "tired"), (f_deadpan - 5, "deadpan")], f_start, f_end)
        sq_chars.append(ch)
    courier = dbp.build_dbp_char(
        "B4_Courier", loc=(-1.05, -0.55, 0.0), role="vn_squad", face_png="face_vn_breathless.png",
        scale=0.90, rot_z=math.radians(-32),
    )
    dbp.schedule_dbp_emotions(courier, [(f_start, "worried"), (f_deadpan, "shock_solemn")], f_start, f_end)
    # Real small folded military dispatch paper held in courier's hand (ZERO giant text billboard!)
    # Courier gestures urgently BACKWARD while 3 exhausted squadmates drop to deadpan staring at the gun!
    paper_m = v6.a.make_matte_mat("B4_SmallDispatchM", (0.90, 0.84, 0.70), (0.55, 0.48, 0.36), rough=0.86)
    note = v10.spawn_v11_glb_instance("pf_boardwalk_plank", "B4_SmallDispatchPaper",
                                      loc=(-0.58, -0.88, 1.02), rot_deg=(18, -12, -16),
                                      target_dims=(0.18, 0.015, 0.24), center_z=True, override_mat=paper_m)
    if note: v6.add_solidify_ink(note, thickness=0.008)
    cr_b4 = v10.load_v10_isolated_asset("wooden_crate_01", "B4_PitCrate", loc=(-1.55, -0.35, 0.0),
                                        rot_deg=(0, 0, 18), target_height=0.42, darken_mult=0.65)
    if note: fg_list.append(note)
    if cr_b4: fg_list.append(cr_b4)

    for f in range(f_start, f_end + 1):
        u_arr = v9.clamp01((f - f_start) / float(max(1, f_deadpan - f_start)))
        dp_u = 1.0 if f >= f_deadpan else 0.0
        for si, ch in enumerate(sq_chars):
            dbp.set_dbp_pose(
                ch, f,
                hip_offset=(0.0, 0.0, -0.04 * (1.0 - dp_u)),
                hip_rot=(0.08 * (1.0 - dp_u), 0.0, 0.0),
                hand_l_local=(-0.22, -0.10, 0.88),
                hand_r_local=( 0.22, -0.10, 0.88),
                expected_ground_z=0.0,
            )
        cx = -1.55 + 0.50 * v9.ease_out_cubic(u_arr)
        dbp.set_dbp_pose(
            courier, f,
            root_loc=(cx, -0.55, 0.0),
            hip_rot=(0.14 * (1.0 - u_arr), 0.0, 0.0),
            hand_l_world=Vector((cx - 0.34, -0.62, 1.24)),  # Left arm points urgently BACKWARD down trail!
            hand_r_world=Vector((cx + 0.36, -0.78, 0.96)),  # Right hand holds small folded dispatch paper!
            expected_ground_z=0.0,
        )
        if note:
            note.location = Vector((cx + 0.38, -0.82, 1.02))
            note.keyframe_insert("location", frame=f)

    # --- STAGE 2 (`x = +12.0`): Command Tent Interior — HANDS-ONLY ON WAR MAP (STRICT RESPECT LAW: ZERO FACE!) ---
    tx0 = 12.0
    tent = v10.load_v10_isolated_asset("pf_commander_tent", "B4_CmdTent", loc=(tx0, 0.4, 0.0),
                                       rot_deg=(0, 0, 180), target_height=3.4, darken_mult=0.45)
    tbl = v7.load_v7_asset("wooden_table_02", "B4_CmdTable", loc=(tx0, 0.0, 0.0), rot_deg=(0, 0, 0), target_height=0.82)
    if tbl: tbl.scale.x *= 1.65; tbl.scale.y *= 1.15
    bpy.context.view_layer.update()
    tz = v7.get_world_aabb(tbl)[1].z
    # Mường Thanh map spread flat on command table + warm amber lantern!
    dbp.make_inworld_card("B4_CmdMap", "dbp_map_dien_bien.png", loc=(tx0, 0.0, tz + 0.008),
                          rot_deg=(0, 0, 0), dims=(1.28, 0.86), emission=0.04)
    dbp.add_storm_lantern_prop("B4_CmdLantern", loc=(tx0 - 0.56, 0.28, tz), energy=145.0, col=(1.0, 0.68, 0.30))
    # Chess pin being physically moved backward ("Đánh chắc, tiến chắc") by silhouetted commander's gloved/inked hand!
    red_m = v6.a.make_matte_mat("B4_RedPinM", (0.86, 0.14, 0.12), (0.42, 0.05, 0.05), rough=0.72)
    pin_hero = v10.spawn_v11_glb_instance("chess_set", "B4_MovingPin", loc=(tx0 + 0.05, -0.05, tz + 0.01),
                                          keep_submeshes=["piece_king_black"], target_height=0.14, override_mat=red_m)
    if pin_hero: v6.add_solidify_ink(pin_hero, thickness=0.025)
    for pi, (px, py) in enumerate([(-0.24, 0.14), (0.28, 0.12), (-0.18, -0.18)]):
        p_st = v10.spawn_v11_glb_instance("chess_set", f"B4_StaticPin_{pi}", loc=(tx0 + px, py, tz + 0.01),
                                          keep_submeshes=["piece_pawn_black_01"], target_height=0.11, override_mat=red_m)
        if p_st: v6.add_solidify_ink(p_st, thickness=0.025)
    # Commander silhouette (curved arms + rounded hands ONLY — head kept cleanly OFF-FRAME above camera!)
    cmd_arm_r = dbp.make_twisted_rope_curve("B4_CmdArmR", [(tx0 + 0.55, 0.65, tz + 0.48), (tx0 + 0.34, 0.32, tz + 0.28), (tx0 + 0.20, 0.16, tz + 0.14)],
                                            radius=0.032, mat=v6.get_limb_ink_mat())
    cmd_arm_l = dbp.make_twisted_rope_curve("B4_CmdArmL", [(tx0 - 0.52, 0.62, tz + 0.42), (tx0 - 0.38, 0.26, tz + 0.20), (tx0 - 0.30, 0.04, tz + 0.06)],
                                            radius=0.032, mat=v6.get_limb_ink_mat())
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.058, location=(tx0 + 0.20, 0.16, tz + 0.14))
    hand_r = bpy.context.active_object; hand_r.name = "B4_CmdHandR"; hand_r.data.materials.append(v6.get_limb_ink_mat())
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.056, location=(tx0 - 0.30, 0.04, tz + 0.06))
    hand_l = bpy.context.active_object; hand_l.name = "B4_CmdHandL"; hand_l.data.materials.append(v6.get_limb_ink_mat())
    for f in range(f_tent, f_end + 1):
        u_mv = v9.smootherstep(v9.clamp01((f - f_tent) / float(max(1, f_end - f_tent - 8))))
        p_cur = Vector((tx0 + 0.05, -0.05, tz + 0.01)).lerp(Vector((tx0 + 0.24, 0.22, tz + 0.01)), u_mv) + Vector((0, 0, 0.08 * math.sin(u_mv * math.pi)))
        if pin_hero:
            pin_hero.location = p_cur
            pin_hero.keyframe_insert("location", frame=f)
        hand_r.location = p_cur + Vector((0.0, 0.0, 0.13))
        hand_r.keyframe_insert("location", frame=f)

    # V12 FlyingCameraSpline: Medium Pit (`KÉO PHÁO RA!` + 3 deadpan faces) -> Top-Down Hands-Only Command Map!
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b4a", f_start, f_end, [
        {"f0": f_start, "f1": f_tent - 1, "dof_macro": False, "keys": [
            (0.00, (-0.05, -3.75, 1.38), (0.02, 0.05, 1.10), 31.0, 0.0),
            (0.50, (-0.05, -3.55, 1.38), (0.04, 0.05, 1.14), 32.0, 0.0),
            (1.00, ( 0.02, -3.35, 1.38), (0.06, 0.05, 1.16), 34.0, 0.0),
        ]},
        {"f0": f_tent, "f1": f_end, "dof_macro": False, "keys": [
            (0.00, (tx0 + 0.02, -0.82, tz + 1.45), (tx0 + 0.05, 0.05, tz + 0.02), 44.0, 0.0),
            (1.00, (tx0 + 0.06, -0.68, tz + 1.18), (tx0 + 0.12, 0.12, tz + 0.02), 50.0, 0.0),
        ]},
    ], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, sq_chars + [courier], fg_list, mg_list, bg_list, terrain,
                          shot_id="b4a", is_outdoor=True, check_frames=[f_start + int((f_end - f_start) * 0.45)])
    return sc


# ==================== BEAT 5: ĐÊM 1/2/1954 DỐC CHUỐI -> MACRO WINCH ROPE SNAP ====================

def build_beat5_doc_chuoi_snap(f_start=705, f_end=884, w=540, h=960, samples=22, motion_blur=False):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("C")
    terrain, fg_list, mg_list, bg_list = _build_doc_chuoi_slope(haze, mode="night", seed=1955)

    # Capstan Winch Stump uphill (`y = 4.6`) + crisp moonlight & lantern readability on Dốc Chuối!
    winch_stump = v10.load_v10_isolated_asset("tree_stump_01", "B5_WinchCapstan", loc=(-0.55, 4.65, 1.05),
                                              rot_deg=(0, 0, 18), target_height=0.88, darken_mult=0.76)
    if winch_stump: mg_list.append(winch_stump)
    lan = dbp.add_storm_lantern_prop("B5_WinchLantern", loc=(-1.15, 3.85, 1.95), energy=240.0,
                                     col=(1.0, 0.72, 0.36), radius=0.25)
    fg_list.append(lan)
    v6.add_point_light("B5_DienWarmKey", loc=(-1.35, -1.65, 1.45), energy=210.0, col_rgb=(1.0, 0.76, 0.42), radius=0.45)
    v6.add_point_light("B5_MoonRimFill", loc=(2.8, -3.8, 3.2), energy=180.0, col_rgb=(0.60, 0.76, 1.0), radius=1.5)

    # Pure Ricks Night Atmosphere (ZERO floating sky date card! Voice & hard-swap captions tell "Đêm 1/2/1954 · Dốc Chuối"!)

    # Hero 61-K #510681 descending slowly on winch line + Tô Vĩnh Diện w/ V12 Cel-Clean White Night Head & 4-Beat ParamFace!
    gun = dbp.make_hero_61k_510681("B5_61K_510681", loc=(0.05, 0.45, 0.14), rot_deg=(13.5, 0.0, 12.0), mode="towing")
    mg_list.append(gun["root"])
    dien = dbp.build_dbp_char(
        "B5_ToVinhDien", loc=(0.28, -1.85, -0.44), role="vn_dien", face_png="face_vn_strain_teeth.png",
        scale=0.96, rot_z=math.radians(32.0),
    )
    sq1 = dbp.build_dbp_char("B5_WinchMan1", loc=(-0.82, 5.15, 1.24), role="vn_squad", face_png="face_vn_grit.png", scale=0.94, rot_z=math.radians(-165))
    sq2 = dbp.build_dbp_char("B5_WinchMan2", loc=( 0.22, 5.25, 1.26), role="vn_squad", face_png="face_vn_grit.png", scale=0.94, rot_z=math.radians(170))
    dbp.schedule_dbp_emotions(dien, [(f_start, "determined"), (f_start + 30, "strain_grit")], f_start, f_end)
    dbp.schedule_dbp_emotions(sq1,  [(f_start, "strain_grit"), (f_start + 90, "shock_solemn")], f_start, f_end)
    dbp.schedule_dbp_emotions(sq2,  [(f_start, "strain_grit"), (f_start + 90, "shock_solemn")], f_start, f_end)

    # --- DEDICATED CLEAN 64MM MACRO BOKEH STUDIO FOR S12 (`x = +22.0`) — STUMP LEFT, BOTH FRAYED ROPE HALVES CENTER! ---
    f_macro = f_start + int((f_end - f_start) * 0.68)
    f_snap  = f_end - 12
    mx0 = 22.0
    m_stump = v10.load_v10_isolated_asset("tree_stump_01", "B5_MacroCapstan", loc=(mx0 - 0.86, 0.22, 0.08),
                                          rot_deg=(0, 0, 24), target_height=0.68, darken_mult=0.62)
    # 4 thick coiled turns of braided hemp rope wrapped tightly around capstan trunk on LEFT!
    hemp_m = v6.a.make_matte_mat("B5_MacroHempM", (0.86, 0.72, 0.46), (0.38, 0.30, 0.16), rough=0.84, spec=0.08)
    coil_pts = []
    for k in range(36):
        ang = k * (math.tau / 9.0)
        coil_pts.append((mx0 - 0.86 + 0.24 * math.cos(ang), 0.22 + 0.24 * math.sin(ang), 0.34 + k * 0.010))
    dbp.make_twisted_rope_curve("B5_MacroCapstanCoils", coil_pts, radius=0.025, mat=hemp_m)

    # Diagonal Taut Winch Rope stretching cleanly across dark night bokeh (intact -> snapped wide center gap!)
    rope_intact = dbp.make_twisted_rope_curve(
        "B5_MacroRopeIntact",
        [(mx0 - 0.65, 0.04, 0.56), (mx0 - 0.10, 0.0, 0.62), (mx0 + 0.30, -0.02, 0.68), (mx0 + 0.85, -0.04, 0.76)],
        radius=0.030, mat=hemp_m,
    )
    rope_snapped = dbp.make_twisted_rope_curve(
        "B5_MacroRopeSnapped", [], radius=0.030, mat=hemp_m,
        snapped_gap=[
            [(mx0 - 0.65, 0.04, 0.56), (mx0 - 0.38, 0.02, 0.59), (mx0 - 0.14, 0.00, 0.63)],
            [(mx0 + 0.16, -0.01, 0.61), (mx0 + 0.44, -0.02, 0.68), (mx0 + 0.85, -0.04, 0.76)],
        ],
    )
    v6.key_vis_tree(rope_intact, f_start, True); v6.key_vis_tree(rope_intact, f_snap, False)
    v6.key_vis_tree(rope_snapped, f_start, False); v6.key_vis_tree(rope_snapped, f_snap, True)
    fg_list.extend([rope_intact, rope_snapped])

    # Crisp frayed multi-strand brush tips on BOTH severed rope ends + glowing warm amber bokeh orbs behind!
    fray_grp = bpy.data.objects.new("B5_MacroFrayTips", None); bpy.context.collection.objects.link(fray_grp)
    for end_pt, sgn in [((mx0 - 0.14, 0.00, 0.63), 1.0), ((mx0 + 0.16, -0.01, 0.61), -1.0)]:
        for ki, dz in enumerate((-0.055, -0.022, 0.025, 0.058)):
            fr = dbp.make_twisted_rope_curve(
                f"B5_Fray_{int(sgn)}_{ki}",
                [end_pt, (end_pt[0] + sgn * 0.075, end_pt[1], end_pt[2] + dz)],
                radius=0.007, mat=hemp_m,
            )
            fr.parent = fray_grp
    v6.key_vis_tree(fray_grp, f_start, False); v6.key_vis_tree(fray_grp, f_snap, True)
    # Warm golden bokeh lantern lights far behind macro plane (`y = 5.0..7.5`)!
    bokeh_m = v6.a.make_emis_mat("B5_BokehAmber", (1.0, 0.74, 0.32), strength=10.0)
    for bi, (bx, by, bz, br) in enumerate([(mx0 - 0.35, 5.4, 1.05, 0.16), (mx0 + 0.58, 6.2, 0.52, 0.20), (mx0 + 0.15, 7.2, 1.38, 0.14)]):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8, radius=br, location=(bx, by, bz))
        bo = bpy.context.active_object; bo.visible_shadow = False; bo.data.materials.append(bokeh_m)
    v6.add_point_light("B5_MacroBackKey", (mx0 + 0.0, 0.65, 1.15), energy=110.0, col_rgb=(1.0, 0.78, 0.42), radius=0.28)
    v6.add_point_light("B5_MacroFrontRim", (mx0 - 0.25, -1.45, 1.05), energy=85.0, col_rgb=(0.68, 0.82, 1.0), radius=0.45)

    for f in range(f_start, f_end + 1):
        sway = 0.08 * math.sin(f * 0.16)
        lan.rotation_euler = Euler((0.0, sway, 0.0), 'XYZ'); lan.keyframe_insert("rotation_euler", frame=f)
        vib = 0.010 * math.sin(f * 2.6) if (f_macro <= f < f_snap) else 0.0
        rope_intact.location = Vector((0.0, 0.0, vib)); rope_intact.keyframe_insert("location", frame=f)
        hv = 0.028 * math.sin(f * 0.24)
        dbp.set_dbp_pose(
            dien, f,
            hip_offset=(0.0, 0.0, -0.06 + hv), hip_rot=(0.18 + 0.03 * math.sin(f * 0.24), 0.0, 0.0),
            hand_l_world=Vector((-0.05, -1.25, 0.18 + hv)), hand_r_world=Vector((0.35, -1.25, 0.18 + hv)),
            expected_ground_z=-0.44,
        )
        dbp.set_dbp_pose(sq1, f, hip_offset=(0.0, 0.0, hv), hip_rot=(-0.18, 0.0, 0.0),
                         hand_l_world=Vector((-0.72, 4.90, 1.62 + hv)), hand_r_world=Vector((-0.64, 4.78, 1.56 + hv)), expected_ground_z=1.24)
        dbp.set_dbp_pose(sq2, f, hip_offset=(0.0, 0.0, -hv), hip_rot=(-0.18, 0.0, 0.0),
                         hand_l_world=Vector((-0.44, 4.75, 1.52 - hv)), hand_r_world=Vector((-0.38, 4.88, 1.58 - hv)), expected_ground_z=1.26)

    # V12 FlyingCameraSpline: S11 Wide Ravine-Edge (DOF OFF) -> HARD CUT #2 to S12 64mm Macro Capstan Snap (DOF ON f/2.0)!
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b5", f_start, f_end, [
        {"f0": f_start, "f1": f_macro - 1, "dof_macro": False, "keys": [
            (0.0, (2.35, -4.85, 0.55), (-0.10, 0.55, 0.55), 23.0, -3.0),
            (1.0, (2.15, -4.35, 0.62), (-0.12, 1.05, 0.68), 25.0, -3.5),
        ]},
        {"f0": f_macro, "f1": f_end, "dof_macro": True, "fstop": 2.0,
         "kicks": [{"f_hit": f_snap, "amp_xy": 0.032, "amp_z": 0.028, "roll_deg": 1.4, "duration": 6}],
         "keys": [
            (0.0, (mx0 - 0.12, -2.08, 0.64), (mx0 - 0.16, 0.02, 0.62), 58.0, 0.0),
            (1.0, (mx0 - 0.10, -1.92, 0.64), (mx0 - 0.16, 0.02, 0.62), 64.0, 0.0),
        ]},
    ], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [dien, sq1, sq2], fg_list, mg_list, bg_list, terrain,
                          shot_id="b5", is_outdoor=True, check_frames=[f_start + int((f_end - f_start) * 0.35)])
    return sc


# ==================== BEAT 6: BATTLE CRY + OUTER TRAIL SWITCH & TREE-STUMP BRACE ====================

def build_beat6_pivot_brace(f_start=885, f_end=1079, w=540, h=960, samples=22, motion_blur=False):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = f_start; sc.frame_end = f_end
    dbp.setup_dbp_cycles_safe(sc, samples=samples, motion_blur=motion_blur)

    haze = dbp.setup_dbp_lighting("C")
    terrain, fg_list, mg_list, bg_list = _build_doc_chuoi_slope(haze, mode="night", seed=1956)

    lan = dbp.add_storm_lantern_prop("B6_SlopeLantern", loc=(-1.40, -0.85, -0.18), energy=260.0,
                                     col=(1.0, 0.74, 0.38), radius=0.28, tilt_deg=18.0)
    fg_list.append(lan)
    v6.add_point_light("B6_MoonFaceRim", loc=(2.4, -2.2, 2.4), energy=190.0, col_rgb=(0.62, 0.78, 1.0), radius=1.2)
    v6.add_point_light("B6_DienFaceKey", loc=(1.55, -0.15, 1.85), energy=125.0, col_rgb=(1.0, 0.80, 0.52), radius=0.55)

    stump = v10.load_v10_isolated_asset("tree_stump_01", "B6_BraceStump", loc=(1.38, 1.15, 0.24),
                                        rot_deg=(0, 0, 28), target_height=0.58, darken_mult=0.78)
    if stump: fg_list.append(stump)

    gun = dbp.make_hero_61k_510681("B6_61K_510681", loc=(0.05, 0.15, 0.06), rot_deg=(13.5, 0.0, 10.0), mode="towing")
    mg_list.append(gun["root"])

    # Tô Vĩnh Diện facing 3/4 toward camera — V12 Cel-Clean White Night Head + 4-Beat `battle_cry` -> `calm_resolve`!
    f_cry_end = f_start + int((f_end - f_start) * 0.54)
    dien = dbp.build_dbp_char(
        "B6_ToVinhDien", loc=(0.86, 1.48, 0.32), role="vn_dien", face_png="face_vn_battle_cry.png",
        scale=0.96, rot_z=math.radians(-36.0),
    )
    dbp.schedule_dbp_emotions(dien, [(f_start, "battle_cry"), (f_cry_end - 6, "calm_resolve")], f_start, f_end)

    # Squadmate uphill shocked solemnly as rope whips past
    sq = dbp.build_dbp_char("B6_SquadShock", loc=(-0.75, 4.10, 0.96), role="vn_squad", face_png="face_vn_shock_solemn.png",
                            scale=0.92, rot_z=math.radians(-170))
    dbp.schedule_dbp_emotions(sq, [(f_start, "determined"), (f_start + 18, "shock_solemn")], f_start, f_end)

    for f in range(f_start, f_end + 1):
        u_br = v9.smootherstep(v9.clamp01((f - f_cry_end) / float(max(1, f_end - f_cry_end))))
        gun["root"].location = Vector((0.15 - 0.08 * u_br, 0.15 - 0.55 * u_br, 0.06 - 0.14 * u_br))
        gun["root"].rotation_euler = Euler((math.radians(13.5), 0.0, math.radians(6.0 + 10.0 * u_br)), 'XYZ')
        gun["root"].keyframe_insert("location", frame=f)
        gun["root"].keyframe_insert("rotation_euler", frame=f)
        for wp in gun["wheels"]:
            wp.rotation_euler = Euler((u_br * 1.4, 0.0, 0.0), 'XYZ'); wp.keyframe_insert("rotation_euler", frame=f)
        bpy.context.view_layer.update()
        g_l = gun["grips"]["outer_trail_l"].matrix_world.translation
        g_r = gun["grips"]["outer_trail_r"].matrix_world.translation
        dbp.set_dbp_pose(
            dien, f,
            hip_offset=(0.0, 0.0, -0.06 - 0.08 * u_br),
            hip_rot=(0.18 + 0.18 * u_br, 0.12 * u_br, 0.0),
            head_rot=(-0.08 - 0.10 * u_br, 0.0, 0.16 + 0.10 * u_br),
            hand_l_world=g_l, hand_r_world=g_r,
            foot_l_local=(-0.18, -0.34, 0.12 * u_br),  # Oriented 3D rubber sandal locks squarely against stump!
            foot_r_local=( 0.20,  0.22, 0.02),
            expected_ground_z=0.32,
        )
        sq_sw = 0.03 * math.sin(f * 0.28)
        dbp.set_dbp_pose(sq, f, hip_offset=(0.0, 0.0, sq_sw), hip_rot=(0.24, 0.0, 0.0),
                         hand_l_local=(-0.32, -0.18, 1.05 + sq_sw), hand_r_local=(0.32, -0.18, 1.05 + sq_sw), expected_ground_z=0.96)

    # V12 FlyingCameraSpline: S14 Smooth Ricks Push-In (C-39 <= 47% verified by G9!) -> S15 Full Stump-Brace!
    cam_obj, fcam = dbp.bake_dbp_flying_cam(sc, "b6", f_start, f_end, [
        {"f0": f_start, "f1": f_cry_end - 1, "dof_macro": False, "keys": [
            (0.0, (1.85, -1.65, 1.56), (0.76, 1.45, 1.38), 34.0, -2.0),
            (1.0, (1.72, -1.32, 1.54), (0.76, 1.45, 1.40), 40.0, -3.0),
        ]},
        {"f0": f_cry_end, "f1": f_end, "dof_macro": False, "keys": [
            (0.0, (1.88, -2.55, 0.78), (0.62, 0.88, 0.68), 26.0, -3.0),
            (1.0, (1.72, -3.15, 0.72), (0.48, 0.55, 0.68), 25.0, -4.0),
        ]},
    ], motion_blur=motion_blur, shutter=0.14)

    dbp.finalize_dbp_beat(sc, cam_obj, fcam, [dien, sq], fg_list, mg_list, bg_list, terrain,
                          shot_id="b6", is_outdoor=True,
                          check_frames=[f_start + int((f_end - f_start) * 0.35), f_start + int((f_end - f_start) * 0.88)])
    return sc

"""ACT 4 V8.4 STUDIO CINEMA (f0700-f0954, 23.3s-31.8s):
- Sub-Scene 4A (f0700-f0789): Sunrise German Trench Binos + Giant Fake Tree Diagonal Shadow + Real-Lit V7 Soldiers + Dense Crater Horizon (f0732 REF!).
- Sub-Scene 4B (f0790-f0834): Full V8.1 Verified Optical Mirror Periscope (`glossy_reflects_sky=True`, Gothic Cathedral, Riveted Trench Wall, 30 reflected stakes)! (f0805 REF!)
- Sub-Scene 4C (f0835-f0954): V8.4 Stratified Geological Earth Cutaway + V7/V8 Studio Bunker (`make_v7_bunker_studio`, 14 beveled planks, 6 intel posters, 4 Real-Lit grounded officers)! (f0925 REF!)
Keyframes audited at 1080p: 09_sunrise_binos (f0732), 10_periscope_mirror (f0805), 11_bunker_cutaway (f0925).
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


def build_act4a_binos(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 Sunrise German Binos + Iconic Diagonal Tree Shadow + Cratered Horizon + Real-Lit V7 Soldiers (f0732 REF!)."""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 700; sc.frame_end = 789

    v6.setup_v6_world("sunrise_band")
    v6.add_sun("V84_SunSunrise", rot_deg=(68, -10, 44), energy=6.8, col_rgb=(1.0, 0.82, 0.46), angle_deg=1.8)

    haze_col = (0.78, 0.82, 0.90)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V84_BinosLinen", tint=(0.82, 0.70, 0.44), haze_col=haze_col, haze_amt=0.14)
    far_bag_mat = v6.make_pbr_linen_sandbag_mat("V84_FarLinenWhite", tint=(0.86, 0.86, 0.90), haze_col=haze_col, haze_amt=0.45)
    trench_floor = v6.make_pbr_planks_mat("V84_TrenchFloorPlanks", tint=(0.56, 0.36, 0.28))
    dust_hill = v6.make_pbr_wet_mud_mat("V84_BinosDustHills", fg_tint=(0.60, 0.54, 0.48), bg_tint=(0.64, 0.62, 0.60),
                                        haze_col=haze_col, haze_amt=0.56, scale=0.28)
    bark_grey = v6.make_pbr_bark_mat("V84_BinosDeadBark", tint=(0.56, 0.48, 0.42), haze_col=haze_col, haze_amt=0.35)
    pale_splinter = v6.make_hazed_matte("V84_PaleSplinter", (0.94, 0.90, 0.80), 0.82, haze_col, 8, 44, 0.28)
    dark_wood = v6.make_hazed_matte("V84_PostWood", (0.36, 0.22, 0.14), 0.88, haze_col, 8, 44, 0.32)
    bino_rim = v6.a.make_matte_mat("V84_BinoDarkRim", (0.11, 0.12, 0.14), (0.04, 0.045, 0.055), rough=0.48, spec=0.28)
    steel_mat = v6.a.make_metal_mat("V84_BinoSteel", (0.10, 0.11, 0.13), 0.35, 0.44)

    fg_list, mg_list, bg_list = [], [], []

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -2.5, 0.0))
    fg_fl = bpy.context.active_object; fg_fl.scale = (18.0, 10.0, 1.0); fg_fl.data.materials.append(trench_floor)

    # V8.4 Cratered No Man's Land horizon hills (replaces smooth sine plane!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_BinosCraterHills", mat=dust_hill, size_x=52.0, size_y=40.0, center=(0.0, 18.0), nx=72, ny=56,
        flat_zone_xy=(-2.5, 2.5, -3.0, 1.8),
        craters=[(-4.2, 8.0, 3.0, 0.52), (4.6, 9.5, 3.4, 0.60), (-1.8, 15.0, 3.8, 0.72), (6.5, 17.5, 4.2, 0.80)],
        ridge_y=16.0, ridge_amp=1.55, seed=1917
    )
    terrain.location.z = 0.72

    mg_list.append(v6.make_highpoly_sandbag_wall("V84_FrontParapet", loc=(0.0, 0.0, 0.01), cols_range=range(-6, 7), rows_count=5,
                                                 bag_mat=bag_mat, step_x=0.58, step_z=0.185, jitter_seed=1917, subsurf_lvl=2))
    bg_list.append(v6.make_highpoly_sandbag_wall("V84_RearParapet", loc=(0.0, 4.8, 0.80), cols_range=range(-12, 13), rows_count=3,
                                                 bag_mat=far_bag_mat, step_x=0.62, step_z=0.19, jitter_seed=2026, subsurf_lvl=1))
    fg_list.append(v6.make_concertina_barbed_wire("V84_FrontConcertina", loc=(0.0, -0.52, 0.0), length=3.4, n_coils=10, radius=0.35))

    # Foreground red tin can + grass tufts + scattered pebbles (exact f0732 REF!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.042, depth=0.14, location=(-0.56, -1.18, 0.042))
    tin = bpy.context.active_object; tin.rotation_euler = Euler((math.pi / 2, 0.0, 0.45), 'XYZ')
    tin.data.materials.append(v6.a.make_matte_mat("V84_TinRed", (0.78, 0.14, 0.14), (0.32, 0.06, 0.06), rough=0.35, spec=0.6))
    fg_list.append(tin)
    grass_m = v6.a.make_matte_mat("V84_GrassTuft", (0.86, 0.78, 0.38), (0.44, 0.38, 0.16))
    for gx, gy in [(-0.88, -1.35), (-0.76, -1.42), (-0.64, -1.30), (0.72, -1.45)]:
        for ang in (-0.35, 0.0, 0.32):
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.012, radius2=0.002, depth=0.22, location=(gx, gy, 0.10))
            gr = bpy.context.active_object; gr.rotation_euler = Euler((0, ang, 0), 'XYZ'); gr.data.materials.append(grass_m)
    fg_list.append(v8.scatter_ground_debris("V84_BinosClods", center=(0.0, -1.15), radius_xy=(1.5, 0.65),
                                            count=20, base_z=0.0, mat=dark_wood, size_range=(0.02, 0.05), seed=1917))

    # LOCKED Giant Fake Tree Sunrise Shadow Casters!
    sh_mat = v6.a.make_matte_mat("V84_ShadowCaster", (0.28, 0.18, 0.10), (0.10, 0.06, 0.04))
    for nm_sh, pl, ps, ry in [
        ("OffcamCrownShadow", (1.84, -1.61, 1.48), (2.30, 0.52, 1.06), 0.02),
        ("OffcamJaggedTwigL", (0.68, -1.55, 1.72), (0.55, 0.35, 0.45), -0.35),
        ("OffcamFloorTrunk",  (3.38, -2.56, 0.85), (2.55, 2.15, 1.70), 0.0),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        sc_o = bpy.context.active_object; sc_o.name = nm_sh; sc_o.scale = ps
        sc_o.rotation_euler = Euler((0, ry, 0), 'XYZ'); sc_o.visible_camera = False; sc_o.data.materials.append(sh_mat)

    for wx in (-1.38, 1.38):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(wx, 0.45, 0.85))
        po = bpy.context.active_object; po.scale = (0.16, 0.16, 1.75); po.data.materials.append(dark_wood); mg_list.append(po)

    # 3 REAL-LIT V7 GERMAN STAHLHELM SOLDIERS peeking intently over sandbags!
    gl = v7.build_v7_char(
        "GermanLeft", loc=(-0.86, 0.48, -0.14), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.92, hip_lean_y=0.04, ambient_floor=(0.20, 0.22, 0.30),
        rim_col=(1.0, 0.62, 0.38), rim_str=0.14, show_legs=False,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.30, -0.06, 0.32), (-0.28, -0.08, 0.16)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.30, -0.10, 0.30), (0.42, -0.14, 0.38)),
    )
    gm = v7.build_v7_char(
        "GermanCenterBinos", loc=(0.0, 0.44, -0.24), uniform_png="uni_german.png", face_png="face_focus_bino.png",
        helmet_style="stahlhelm", scale=0.92, ambient_floor=(0.20, 0.22, 0.30),
        rim_col=(1.0, 0.62, 0.38), rim_str=0.14, show_legs=False,
        arm_l_pts=((-0.19, -0.04, 0.46), (-0.28, -0.20, 0.64), (-0.20, -0.32, 0.92)),
        arm_r_pts=((0.19, -0.04, 0.46), (0.28, -0.20, 0.64), (0.20, -0.32, 0.92)),
    )
    bino_obj = v6.a.make_3d_front_binoculars(gm["head"], loc=(0.0, -0.19, 0.03), brass_mat=bino_rim, steel_mat=steel_mat)
    bino_obj.scale = (0.82, 0.85, 0.82)
    gr_c = v7.build_v7_char(
        "GermanRight", loc=(0.86, 0.50, -0.34), uniform_png="uni_german.png", face_png="face_shock_wide.png",
        helmet_style="stahlhelm", scale=0.90, hip_lean_y=-0.04, ambient_floor=(0.20, 0.22, 0.30),
        rim_col=(1.0, 0.62, 0.38), rim_str=0.14, show_legs=False,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.32, -0.08, 0.30), (-0.36, -0.10, 0.24)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.34, -0.08, 0.30), (0.38, -0.10, 0.26)),
    )
    for ch_o, dz in [(gl, 0.04), (gm, 0.06), (gr_c, 0.04)]:
        base_loc = ch_o["root"].location.copy()
        v6.key_loc(ch_o["root"], 700, base_loc + Vector((0, 0, -0.12)))
        v6.key_loc(ch_o["root"], 716, base_loc)
        v6.key_loc(ch_o["root"], 750, base_loc + Vector((0, 0, dz)))
        v6.key_loc(ch_o["root"], 789, base_loc)

    # Dense splintered background trees + telegraph line + chevaux-de-frise + distant observation balloon!
    for nm, loc_t, ht, rd, ly in [
        ("BgTreeL1", (-2.6, 9.5, 1.0), 4.6, 0.24, 0.08),
        ("BgTreeL2", (-4.4, 15.0, 1.3), 3.9, 0.20, -0.06),
        ("BgTreeMid", (-0.9, 22.0, 1.8), 4.5, 0.16, -0.08),
        ("BgTreeR1", (3.1, 10.2, 1.1), 5.6, 0.26, -0.08),
        ("BgTreeR2", (1.6, 17.5, 1.5), 3.3, 0.16, 0.05),
        ("BgTreeFarR", (3.8, 5.2, 0.9), 6.2, 0.34, 0.02),
    ]:
        bg_list.append(v6.make_splintered_bg_tree(nm, loc_t, height=ht, radius=rd, lean_y=ly, bark_mat=bark_grey, pale_mat=pale_splinter))
    tl = v8.make_telegraph_line("V84_BinoTele", pts=[(-3.2, 7.2), (-1.4, 7.2), (1.4, 7.2), (3.4, 7.2)],
                                height=2.6, wood_mat=dark_wood, wire_mat=v6.get_limb_ink_mat())
    tl.location.z = 0.65; bg_list.append(tl)
    bg_list.append(v8.make_chevaux_de_frise("V84_BinoX1", loc=(-2.2, 6.2, 0.85), length=2.4, rot_z_deg=10, wood_mat=dark_wood))
    bg_list.append(v8.make_chevaux_de_frise("V84_BinoX2", loc=(2.4, 6.5, 0.85), length=2.4, rot_z_deg=-12, wood_mat=dark_wood))

    bln_m = v6.make_hazed_matte("V84_WhiteBalloon", (0.96, 0.95, 0.94), 0.72, haze_col, 14, 58, 0.28)
    bln_root = bpy.data.objects.new("ObsBalloon", None); bpy.context.collection.objects.link(bln_root)
    bln_root.location = (0.45, 31.0, 8.2); bln_root.scale = (0.70, 0.70, 0.70); bln_root.rotation_euler = Euler((0.08, 0.12, -0.45), 'XYZ')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=1.55, location=(0, 0, 0))
    bh = bpy.context.active_object; bh.parent = bln_root; bh.scale = (1.32, 0.92, 0.94)
    for p in bh.data.polygons: p.use_smooth = True
    bh.data.materials.append(bln_m)
    for fl_p in [(1.55, 0.0, -0.68), (1.55, 0.62, 0.0), (1.55, -0.62, 0.0)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.58, location=fl_p)
        fn = bpy.context.active_object; fn.parent = bln_root; fn.scale = (1.25, 0.65, 0.65)
        for p in fn.data.polygons: p.use_smooth = True
        fn.data.materials.append(bln_m)
    bg_list.append(bln_root)

    smart_cam = sd.SmartRicksCamera("Cam_Act4A", f_start=700, f_end=789)
    smart_cam.add_segment(700, 732, (-0.12, -4.35, 1.66), (0.0, -4.15, 1.62), (0.0, 0.60, 1.12), (0.0, 0.60, 1.08), 35.5, 36.0, curve="ease_in_out")
    smart_cam.add_segment(732, 789, (0.0, -4.15, 1.62),   (0.18, -3.85, 1.56),(0.0, 0.60, 1.08), (0.05, 0.60, 1.05), 36.0, 37.0, curve="linear", creep_hold=True)
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.44, 1.25)), fstop=2.8)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act4A_Binos")
    return sc


def build_act4b_periscope(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.1/V8.4 Verified Optical Mirror Periscope: Gothic Cathedral + Riveted Trench Wall + 30 Reflected Stakes! (f0805 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 790; sc.frame_end = 834

    w_peri = v6.setup_v6_world("sunrise_band", glossy_reflects_sky=True)
    for nd in w_peri.node_tree.nodes:
        if nd.type == 'VALTORGB' and len(nd.color_ramp.elements) == 3:
            nd.color_ramp.elements[1].position = 0.065
            nd.color_ramp.elements[2].position = 0.24
        elif nd.type == 'MAP_RANGE' and abs(nd.inputs["From Min"].default_value - 0.255) < 0.02:
            nd.inputs["From Min"].default_value = 0.115
            nd.inputs["From Max"].default_value = 0.068
    v6.add_sun("V84_SunPeri", rot_deg=(54, -14, 52), energy=5.8, col_rgb=(1.0, 0.88, 0.62), angle_deg=2.0)

    haze = (0.76, 0.82, 0.92)
    mud_m = bpy.data.materials.new("V84_PeriSoilTextured")
    mud_m.use_nodes = True; nt = mud_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 0.55; n1.inputs["Detail"].default_value = 6.0
    nt.links.new(geom.outputs["Position"], n1.inputs["Vector"])
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].position = 0.30; rmp.color_ramp.elements[0].color = (0.30, 0.17, 0.11, 1.0)
    rmp.color_ramp.elements[1].position = 0.72; rmp.color_ramp.elements[1].color = (0.50, 0.32, 0.21, 1.0)
    nt.links.new(n1.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"]); bsdf.inputs["Roughness"].default_value = 0.84
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.12
    nt.links.new(n1.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    bark_m = v6.make_pbr_bark_mat("V84_PeriBark", tint=(0.86, 0.72, 0.50))
    bag_m = v6.make_pbr_linen_sandbag_mat("V84_PeriBags", tint=(0.82, 0.74, 0.52), haze_col=haze, haze_amt=0.10)
    spire_m = v6.make_hazed_matte("V84_Cathedral", (0.72, 0.77, 0.86), 0.85, haze, 10, 38, 0.22)
    tree_sil_m = v6.make_hazed_matte("V84_CathedralTrees", (0.62, 0.68, 0.78), 0.88, haze, 10, 38, 0.26)

    terrain = v8.make_cratered_battlefield_terrain(
        "V84_PeriCraterTerrain", mat=mud_m, size_x=88.0, size_y=88.0, center=(4.0, -2.0), nx=96, ny=96,
        flat_zone_xy=(-2.0, 2.5, -2.5, 3.0),
        craters=[(11.5, -11.5, 3.2, 0.45), (15.5, -12.0, 3.5, 0.50), (14.0, -17.5, 4.0, 0.55),
                 (4.5, 9.5, 3.4, 0.50), (9.5, 13.0, 4.2, 0.65)],
        ridge_y=24.0, ridge_amp=1.1, seed=1915
    )

    peri, mir = v7.make_v7_periscope_studio("V84_HeroPeriscope", loc=(-0.22, 0.54, 1.34), rot_z=0.26, mirror_pitch=0.005)
    trench_wall = v8.make_riveted_trench_wall("V84_RivetedTrenchWall", loc=(0.12, 0.66, 0.0), num_panels=8,
                                              panel_w=0.30, height=1.22, rot_z_deg=-4)
    bags_r = v6.make_highpoly_sandbag_wall("V84_PeriBagsStack", loc=(1.55, 2.35, 0.22), cols_range=range(-2, 3), rows_count=4,
                                           bag_mat=bag_m, step_x=0.52, step_z=0.175, jitter_seed=1915, subsurf_lvl=2)
    bags_r2 = v6.make_highpoly_sandbag_wall("V84_PeriBagsMid", loc=(2.85, 5.20, 0.0), cols_range=range(-3, 4), rows_count=3,
                                            bag_mat=bag_m, step_x=0.55, step_z=0.175, jitter_seed=1916, subsurf_lvl=1)
    cathedral = v8.make_ruined_gothic_cathedral("V84_RuinedGothicCathedral", loc=(10.2, 18.5, 0.0), scale=1.08,
                                                stone_mat=spire_m, tree_mat=tree_sil_m, seed=1916)

    ref_tree = v6.make_v5_braided_tree("V84_ReflectedFakeTree", bark_m, loc=(18.6, -18.4, 0.0), height=3.8, v_notch=False)
    post_m = v6.make_hazed_matte("V84_RefPost", (0.28, 0.16, 0.10), 0.88, haze, 6, 36, 0.05)
    rng_p = random.Random(1915)
    ref_stakes = []
    for row_d in (11.2, 13.8, 16.2):
        for k in range(-5, 5):
            px = row_d + k * 0.74 + rng_p.uniform(-0.22, 0.22)
            py = -row_d + k * 0.74 + rng_p.uniform(-0.22, 0.22)
            sh = rng_p.uniform(0.95, 1.45)
            bpy.ops.mesh.primitive_cylinder_add(vertices=7, radius=0.048, depth=sh, location=(px, py, sh * 0.45))
            po = bpy.context.active_object; po.rotation_euler = Euler((rng_p.uniform(-0.18, 0.18), rng_p.uniform(-0.18, 0.18), 0), 'XYZ')
            po.data.materials.append(post_m); ref_stakes.append(po)
    bw1 = v6.make_concertina_barbed_wire("V84_RefWire1", loc=(12.4, -12.2, 0.0), length=11.5, n_coils=28, radius=0.38)
    bw1.rotation_euler = Euler((0, 0, math.radians(45.0)), 'XYZ')
    bw2 = v6.make_concertina_barbed_wire("V84_RefWire2", loc=(15.4, -15.2, 0.0), length=12.5, n_coils=28, radius=0.36)
    bw2.rotation_euler = Euler((0, 0, math.radians(45.0)), 'XYZ')
    xb1 = v8.make_chevaux_de_frise("V84_RefXBar1", loc=(14.5, -12.0, 0.0), length=2.4, rot_z_deg=45, wood_mat=post_m)
    xb2 = v8.make_chevaux_de_frise("V84_RefXBar2", loc=(12.2, -14.8, 0.0), length=2.4, rot_z_deg=45, wood_mat=post_m)
    ref_parapet = v6.make_highpoly_sandbag_wall("V84_RefHorizonTrench", loc=(21.5, -21.3, 0.0), cols_range=range(-9, 10),
                                                rows_count=3, bag_mat=bag_m, step_x=0.68, step_z=0.18,
                                                yaw_base=math.radians(45.0), jitter_seed=1917, subsurf_lvl=1)
    ref_clods = v8.scatter_ground_debris("V84_RefMudDebris", center=(14.0, -14.0), radius_xy=(6.5, 6.5), count=55,
                                         size_range=(0.06, 0.16), mat=post_m, seed=1915)

    smart_cam = sd.SmartRicksCamera("Cam_Act4B", f_start=790, f_end=834)
    smart_cam.add_segment(790, 805, (-1.08, -2.25, 1.66), (-0.82, -2.08, 1.62), (0.10, 0.50, 1.48), (0.14, 0.50, 1.48), 31.0, 32.0, curve="ease_in_out")
    smart_cam.add_segment(805, 834, (-0.82, -2.08, 1.62), (-0.64, -1.85, 1.60), (0.14, 0.50, 1.48), (0.16, 0.50, 1.48), 32.0, 34.0, curve="linear", creep_hold=True)
    smart_cam.set_auto_rack_focus(lambda f: Vector((-0.18, 0.42, 1.58)), fstop=2.8)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v8.audit_set_dressing_density([peri, trench_wall, bags_r], [bags_r2, ref_tree, bw1, bw2, xb1, xb2],
                                  [cathedral, ref_parapet, ref_clods] + ref_stakes[:4], terrain_obj=terrain, label="Act4B_Periscope")
    return sc


def build_act4c_bunker(w=1080, h=1920, samples=32, motion_blur=True):
    """V8.4 Multi-Strata Underground Earth Cutaway + V8 Studio Bunker + 4 Real-Lit Grounded Officers! (f0925 REF!)"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 835; sc.frame_end = 954

    v6.setup_v6_world("warm_bunker")
    v6.add_sun("V84_CutawayEarthKey", rot_deg=(48, 8, -20), energy=2.2, col_rgb=(1.0, 0.88, 0.68), angle_deg=8.0)
    v6.add_point_light("V84_BunkerFrontFill", loc=(0.0, -2.8, 1.85), energy=52.0, col_rgb=(1.0, 0.86, 0.66), radius=0.65)

    bk = v7.make_v7_bunker_studio("V84_Act4StudioBunker", loc=(0, 0, 0))
    tz = bk["table_top_z"]

    # 1. Center Pickelhaube General standing firmly behind table (`show_legs=True` — 0 missing legs under table!)
    gen = v7.build_v7_char(
        "BunkerGeneral", loc=(0.0, 0.96, 0.02), uniform_png="uni_general.png", face_png="face_general_furious.png",
        helmet_style="pickelhaube", scale=0.96, torso_r=0.222, head_tilt_x=-0.10,
        ambient_floor=(0.18, 0.14, 0.10), rim_col=(1.0, 0.82, 0.48), rim_str=0.14, show_legs=True,
        arm_l_world=(-0.44, 0.34, tz + 0.03), arm_r_world=(0.44, 0.34, tz + 0.03),
        elbow_out_l=0.16, elbow_out_r=0.16,
    )
    # 2. Left & Right Kepi Officers seated on WoodenChair_01 with visible legs!
    off_l = v7.build_v7_char(
        "BunkerOfficerL", loc=(-1.72, 0.25, 0.02), uniform_png="uni_officer_kepi.png", face_png="face_officer_deadpan.png",
        helmet_style="kepi", scale=0.90, rot_z=-0.32, gaze_yaw=0.20,
        ambient_floor=(0.18, 0.14, 0.10), rim_col=(1.0, 0.82, 0.48), rim_str=0.12, show_legs=True,
        arm_l_pts=((-0.18, -0.02, 0.46), (-0.28, -0.08, 0.28), (-0.18, -0.10, 0.12)),
        arm_r_pts=((0.18, -0.02, 0.46), (0.38, -0.12, 0.32), (0.52, -0.18, 0.20)),
    )
    off_r = v7.build_v7_char(
        "BunkerOfficerR", loc=(1.60, 0.25, 0.02), uniform_png="uni_officer_kepi.png", face_png="face_officer_deadpan.png",
        helmet_style="kepi", scale=0.90, rot_z=0.32, gaze_yaw=-0.20,
        ambient_floor=(0.18, 0.14, 0.10), rim_col=(1.0, 0.82, 0.48), rim_str=0.12, show_legs=True,
        arm_l_pts=((-0.18, -0.02, 0.46), (-0.38, -0.12, 0.32), (-0.52, -0.18, 0.20)),
        arm_r_pts=((0.18, -0.02, 0.46), (0.28, -0.08, 0.28), (0.18, -0.10, 0.12)),
    )
    # 3. Standing Stahlhelm Guard on far right!
    grd = v7.build_v7_char(
        "BunkerGuardR", loc=(2.58, 0.56, 0.02), uniform_png="uni_german.png", face_png="face_officer_deadpan.png",
        helmet_style="stahlhelm", scale=0.90, rot_z=0.25,
        ambient_floor=(0.18, 0.14, 0.10), rim_col=(1.0, 0.82, 0.48), rim_str=0.12, show_legs=True,
    )

    smart_cam = sd.SmartRicksCamera("Cam_Act4C", f_start=835, f_end=954)
    smart_cam.add_segment(835, 892, (0.0, -8.4, 5.45), (0.0, -7.8, 1.72), (0.0, 0.0, 5.20), (0.0, 0.0, 1.62), 33.0, 34.0, curve="smootherstep")
    smart_cam.add_segment(892, 925, (0.0, -7.8, 1.72), (0.0, -7.1, 1.60), (0.0, 0.0, 1.62), (0.0, 0.0, 1.50), 34.0, 35.0, curve="ease_in_out")
    smart_cam.add_segment(925, 954, (0.0, -7.1, 1.60), (0.0, -4.5, 1.56), (0.0, 0.0, 1.50), (0.0, 0.65, 1.46), 35.0, 38.0, curve="smootherstep")
    smart_cam.set_auto_rack_focus(lambda f: Vector((0.0, 0.45, 1.38)), fstop=3.4)
    cam = smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    v7.audit_character_anatomy([gen, off_l, off_r, grd], cam)
    v8.audit_set_dressing_density(bk["table_props"][:5], [bk["table_obj"], bk["lamp_pivot"]] + bk["table_props"][5:], bk["bg_clutter"], label="Act4C_BunkerCutaway")
    return sc


if __name__ == "__main__":
    mode = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1] in ("keyframes", "full") else "keyframes"
    if mode == "keyframes":
        raw_d = r"E:\remotion-tmp\v84_movie_raw"
        out_d = r"e:\Animation\animated-shorts-kit\code\out\v84_movie_keyframes"
        sc_a = build_act4a_binos(w=1080, h=1920, samples=32, motion_blur=False)
        v6.render_frames_batch(sc_a, {732: ("09_sunrise_binos", "sunrise")}, raw_d, out_d)
        sc_b = build_act4b_periscope(w=1080, h=1920, samples=32, motion_blur=False)
        v6.render_frames_batch(sc_b, {805: ("10_periscope_mirror", "day")}, raw_d, out_d)
        sc_c = build_act4c_bunker(w=1080, h=1920, samples=32, motion_blur=False)
        v6.render_frames_batch(sc_c, {925: ("11_bunker_cutaway", "bunker")}, raw_d, out_d)
    else:
        for fn, f0, f1, pr in [
            (build_act4a_binos,     700, 790, "sunrise"),
            (build_act4b_periscope, 790, 835, "day"),
            (build_act4c_bunker,    835, 955, "bunker"),
        ]:
            sc = fn(w=540, h=960, samples=20, motion_blur=True)
            sc.cycles.adaptive_threshold = 0.020
            v6.render_frames_batch(sc, {f: (f"f_{f:04d}", pr) for f in range(f0, f1)}, r"E:\remotion-tmp\v84_full_frames_raw", r"E:\remotion-tmp\v84_full_frames")

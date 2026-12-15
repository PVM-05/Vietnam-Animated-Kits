"""ACT 1 V8.4 STUDIO CINEMA (f0000-f0299, 0.0s-10.0s):
Chop Impact -> Stitched Blimp Drop + Dust Puff -> Smug Vertical Axe Lean -> Sweeping Two-Trench Aerial Crane-Up.
- Zero-Grain Cycles RTX OIDN (32 samples keyframes / 24 samples animation, fixed seed=0)
- Real-Lit Hybrid V7 Characters (ZERO Emission=1 stickers, ZERO lip-sync!)
- Dense 3-Layer Set Dressing (v8_density_dressing: cratered mud, ruined Gothic spire, chevaux-de-frise, telegraph lines, Poly Haven CC0 crates/debris)
- SmartRicksCamera + Optical DOF + Impact Kick + Motion Blur
Keyframes audited at 1080p: 01_chop (f0008), 02_blimp_drop (f0060), 03_smug_crane (f0100).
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


def build_act1(w=1080, h=1920, samples=32, motion_blur=True):
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, adaptive_thr=0.014)
    sc.frame_start = 0
    sc.frame_end = 299

    v6.setup_v6_world("day_sweeping")
    # Warm golden side-left sunlight matching f0008/f0060/f0100 REF!
    v6.add_sun("V84_SunDay", rot_deg=(62, 16, -72), energy=6.8, col_rgb=(1.0, 0.79, 0.42), angle_deg=1.8)

    haze_day = (0.78, 0.84, 0.94)
    bark_mat = v6.make_pbr_bark_mat("V84_Act1Bark", tint=(0.76, 0.62, 0.42))
    mud_mat = v6.make_pbr_wet_mud_mat("V84_Act1Mud", fg_tint=(0.30, 0.145, 0.105), bg_tint=(0.15, 0.15, 0.20),
                                      haze_col=haze_day, haze_amt=0.46)
    water_mat = v6.a.make_water_mat()
    dark_wood = v6.make_hazed_matte("V84_Act1DarkWood", (0.22, 0.15, 0.09), 0.88, haze_day, 12, 55, 0.42)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V84_Act1Bags", tint=(0.82, 0.72, 0.52), haze_col=haze_day, haze_amt=0.34)
    steel_mat = v6.a.make_metal_mat("V84_Act1Steel", (0.24, 0.28, 0.34), 0.82, 0.26)
    iron_ring_mat = v6.a.make_metal_mat("V84_IronRing", (0.14, 0.16, 0.20), 0.86, 0.30)
    smoke_mat = v6.make_hazed_matte("V84_Act1Smoke", (0.76, 0.77, 0.82), 0.96, haze_day, 16, 65, 0.36)
    pale_cut = v6.a.make_matte_mat("V84_FreshCut", (0.88, 0.74, 0.48), (0.44, 0.32, 0.18), rough=0.76)

    fg_list, mg_list, bg_list = [], [], []

    # 1. V8.4 SCULPTED CRATERED BATTLEFIELD TERRAIN + REFLECTIVE PUDDLE CRATERS (Real 3D Relief!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V84_Act1CraterMud", mat=mud_mat, size_x=64.0, size_y=64.0, center=(0.0, 12.0), nx=104, ny=104,
        flat_zone_xy=(-2.8, 2.8, -2.5, 2.8),
        craters=[
            (-4.2, 4.8, 2.8, 0.65), (3.8, 5.6, 3.1, 0.72), (-1.2, 8.8, 3.6, 0.80),
            (5.5, 11.5, 3.8, 0.85), (-6.8, 12.5, 4.2, 0.90), (0.8, 15.8, 4.0, 0.82),
            (-9.5, 7.5, 3.5, 0.70), (8.8, 6.2, 3.2, 0.65), (0.2, -3.6, 2.4, 0.45),
        ],
        ridge_y=18.0, ridge_amp=1.45, seed=1916
    )

    # Reflective waterlogged crater puddles right below mud surface in depressed craters!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 5.5, -0.09))
    wp = bpy.context.active_object; wp.name = "V84_Act1Puddles"; wp.scale = (36.0, 32.0, 1.0); wp.data.materials.append(water_mat)
    mg_list.append(wp)

    # 2. DENSE 3-LAYER WW1 BATTLEFIELD WORLD (Two Opposing Trenches + Ruined Gothic Cathedral + Telegraph + Barricades!)
    # Distant ruined Gothic cathedral skyline + shattered dead forest cluster!
    spire_m = v6.make_hazed_matte("V84_Act1CathedralStone", (0.64, 0.68, 0.78), 0.86, haze_day, 14, 62, 0.44)
    tree_sil_m = v6.make_hazed_matte("V84_Act1DeadTrees", (0.50, 0.54, 0.62), 0.90, haze_day, 14, 62, 0.46)
    bg_list.append(v8.make_ruined_gothic_cathedral("V84_Act1Cathedral", loc=(4.8, 29.0, 0.35), scale=0.88,
                                                   stone_mat=spire_m, tree_mat=tree_sil_m))
    # Distant European barn + factory chimney silhouettes with drifting smoke columns!
    barn_w = v6.make_hazed_matte("V84_BarnW", (0.58, 0.48, 0.40), 0.90, haze_day, 16, 62, 0.45)
    barn_r = v6.make_hazed_matte("V84_BarnR", (0.62, 0.30, 0.22), 0.84, haze_day, 16, 62, 0.45)
    bg_list.append(v6.make_european_timber_barn("V84_Act1BarnL", loc=(-8.5, 28.0, 0.5), haze_col=haze_day,
                                                wall_mat=barn_w, roof_mat=barn_r, wood_mat=dark_wood))
    # Soft wide drifting distant battlefield smoke columns (pushed cleanly into background horizon!)
    for si, (sx, sy, sz, sc_s) in enumerate([(3.6, 33.0, 1.4, 1.05), (-6.8, 34.0, 1.2, 0.88)]):
        s_root = bpy.data.objects.new(f"V84_BattleSmoke_{si}", None); bpy.context.collection.objects.link(s_root)
        s_root.location = (sx, sy, sz)
        for pi in range(4):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=sc_s * (0.75 + pi * 0.28),
                                                 location=(pi * 0.72, pi * 0.20, pi * 0.62))
            sp = bpy.context.active_object; sp.parent = s_root; sp.visible_shadow = False
            sp.scale = (1.35, 0.9, 0.72)
            for p in sp.data.polygons: p.use_smooth = True
            sp.data.materials.append(smoke_mat)
        bg_list.append(s_root)

    # Distant tiny observation blimp hovering in sky (f0008 REF Easter egg!)
    bg_list.append(v6.make_v6_blimp("V84_DistantBgBlimp", loc=(2.2, 34.0, 10.5), scale=0.18, rot_deg=(0, 4, -18)))

    # Opposing WW1 Trenches (revealed during f0110..f0299 Aerial Crane-Up: "between the two armies' trenches"!)
    # Left British trench & Right German trench flanking No Man's Land!
    mg_list.append(v6.make_highpoly_sandbag_wall("V84_TrenchBagsLeft", loc=(-6.5, 7.5, 0.0), cols_range=range(-5, 6),
                                                 rows_count=3, bag_mat=bag_mat, step_x=0.58, step_z=0.18, yaw_base=0.45, subsurf_lvl=1))
    mg_list.append(v6.make_highpoly_sandbag_wall("V84_TrenchBagsRight", loc=(6.2, 8.2, 0.0), cols_range=range(-6, 7),
                                                 rows_count=3, bag_mat=bag_mat, step_x=0.58, step_z=0.18, yaw_base=-0.38, subsurf_lvl=1))
    # Multi-row Chevaux-de-Frise wooden X-barricades + Telegraph line across No Man's Land!
    for bx, by, rz in [(2.6, 5.8, -12), (5.0, 6.2, -8), (-3.8, 6.4, 15), (-6.2, 7.0, 10), (1.2, 11.5, -5), (-2.2, 12.2, 8)]:
        mg_list.append(v8.make_chevaux_de_frise(f"V84_XBar_{bx:.1f}_{by:.1f}", loc=(bx, by, 0.0), length=2.4, rot_z_deg=rz, wood_mat=dark_wood))
    bg_list.append(v8.make_telegraph_line(
        "V84_Act1TeleLine",
        pts=[(-11.0, 14.5), (-5.2, 15.2), (0.8, 15.8), (6.4, 15.0), (12.0, 14.2)],
        height=3.6, wood_mat=dark_wood, wire_mat=v6.get_limb_ink_mat()
    ))
    # Concertina wire & scattered CC0 Poly Haven crates, ammo boxes, boulders & bark debris!
    mg_list.append(v6.make_concertina_barbed_wire("V84_Act1WireR", loc=(3.2, 4.6, 0.02), length=4.6, n_coils=11, radius=0.34))
    mg_list.append(v6.make_concertina_barbed_wire("V84_Act1WireL", loc=(-4.2, 4.8, 0.02), length=4.2, n_coils=10, radius=0.34))
    cr1 = v7.load_v7_asset("wooden_military_crate", "V84_Act1Crate1", loc=(1.85, 5.2, 0.0), rot_deg=(0, 0, 22), target_height=0.58)
    cr2 = v7.load_v7_asset("ammo_box", "V84_Act1Ammo1", loc=(2.65, 4.8, 0.0), rot_deg=(0, 0, -14), target_height=0.40)
    cr3 = v7.load_v7_asset("wooden_military_crate", "V84_Act1CrateL", loc=(-2.85, 5.6, 0.0), rot_deg=(0, 0, -28), target_height=0.55)
    for o in (cr1, cr2, cr3):
        if o: mg_list.append(o)
    # Foreground mud clods & pebbles (grounded flush at Z=0!)
    clod_m = v6.make_hazed_matte("V84_Act1Clods", (0.24, 0.12, 0.08), rough=0.65, haze_amt=0.05)
    fg_list.append(v8.scatter_ground_debris("V84_Act1Clods", center=(0.1, -0.4), radius_xy=(2.4, 1.5),
                                            count=24, base_z=0.0, mat=clod_m, size_range=(0.03, 0.09), seed=1916))

    # 3. REAL TREE (Chopped & launches backward f0000..f0039) + PERMANENT CUT STUMP + RIVETED HOLLOW FAKE TREE!
    tree_loc = (-0.82, 0.85, -0.05)
    real_tree = v6.make_v5_braided_tree("V84_RealTree", bark_mat, loc=tree_loc, height=4.70, v_notch=True)
    v6.key_rot(real_tree, 0, (0, 0, 0))
    v6.key_rot(real_tree, 18, (0, 0, 0))
    v6.key_rot(real_tree, 36, (0, -1.52, 0))
    v6.key_vis_tree(real_tree, 0, True)
    v6.key_vis_tree(real_tree, 39, False)

    # Fresh bright V-notch wedge inside cut!
    cut_root = bpy.data.objects.new("V84_CutNotchWedge", None); bpy.context.collection.objects.link(cut_root)
    cut_root.location = tree_loc
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.48, depth=0.04, location=(0.06, -0.06, 0.86))
    c1 = bpy.context.active_object; c1.parent = cut_root; c1.scale = (1.15, 0.85, 1.0); c1.data.materials.append(pale_cut)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.46, depth=0.04, location=(0.04, -0.06, 1.06))
    c2 = bpy.context.active_object; c2.parent = cut_root; c2.rotation_euler = Euler((0, -0.34, 0), 'XYZ'); c2.scale = (1.10, 0.85, 1.0); c2.data.materials.append(pale_cut)
    v6.key_vis_tree(cut_root, 0, False); v6.key_vis_tree(cut_root, 6, True); v6.key_vis_tree(cut_root, 20, False)

    # Cut low stump left in mud during Blimp Drop (f0038..f0078)!
    stump = v6.make_v5_braided_tree("V84_CutStump", bark_mat, loc=tree_loc, height=0.82, v_notch=False)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.52, depth=0.04, location=(tree_loc[0], tree_loc[1], tree_loc[2] + 0.80))
    st_top = bpy.context.active_object; st_top.parent = stump; st_top.location = (0, 0, 0.80); st_top.data.materials.append(pale_cut)
    v6.key_vis_tree(stump, 0, False); v6.key_vis_tree(stump, 38, True); v6.key_vis_tree(stump, 80, False)

    # HOLLOW FAKE TREE LOWERED BY V8.4 STITCHED BLIMP (with dark riveted iron base collar matching f0060/f0100 REF!)
    fake_tree = v6.make_v5_braided_tree("V84_FakeTree", bark_mat, loc=(tree_loc[0], tree_loc[1], 11.0), height=4.70, v_notch=False)
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.66, depth=0.09, location=(0, 0, 0.05))
    hbot = bpy.context.active_object; hbot.parent = fake_tree; hbot.data.materials.append(iron_ring_mat)
    # Iron seam collar band & rivets at base of hollow fake tree (exact f0100 REF detail!)
    bpy.ops.mesh.primitive_torus_add(major_segments=32, minor_segments=8, major_radius=0.67, minor_radius=0.025, location=(0, 0, 0.14))
    ft_ring = bpy.context.active_object; ft_ring.parent = fake_tree; ft_ring.data.materials.append(iron_ring_mat)
    for ri in range(12):
        ang = ri / 12.0 * math.tau
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.016,
                                             location=(0.685 * math.cos(ang), 0.685 * math.sin(ang), 0.14))
        rv = bpy.context.active_object; rv.parent = fake_tree; rv.data.materials.append(steel_mat)
    v6.key_vis_tree(fake_tree, 0, False)
    v6.key_vis_tree(fake_tree, 39, True)
    v6.key_loc(fake_tree, 39, (tree_loc[0], tree_loc[1], 10.6))
    v6.key_loc(fake_tree, 60, (tree_loc[0], tree_loc[1], 3.45))   # Suspended dramatically mid-air at f0060!
    v6.key_loc(fake_tree, 78, tree_loc)                           # Lands THUD right onto stump at f0078!
    v6.key_loc(fake_tree, 299, tree_loc)

    # V8.4 STITCHED RIBBED WW1 OBSERVATION BLIMP + TAUT WINCH CABLE (f0040..f0088)!
    blimp = v6.make_v6_blimp("V84_Act1Blimp", loc=(-1.7, 2.4, 14.2), scale=1.22, rot_deg=(0, 11, -24))
    v6.key_vis_tree(blimp, 0, False); v6.key_vis_tree(blimp, 39, True)
    v6.key_loc(blimp, 40, (-2.5, 2.4, 14.6))
    v6.key_loc(blimp, 60, (-1.7, 2.4, 14.0))
    v6.key_loc(blimp, 88, (-1.0, 2.4, 16.0))
    v6.key_vis_tree(blimp, 92, False)

    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.018, depth=6.2, location=(tree_loc[0], tree_loc[1], 7.8))
    cable = bpy.context.active_object; cable.name = "V84_BlimpCable"; cable.data.materials.append(v6.get_limb_ink_mat())
    v6.key_vis_tree(cable, 0, False); v6.key_vis_tree(cable, 39, True)
    v6.key_loc(cable, 60, (tree_loc[0] - 0.12, tree_loc[1], 10.3))
    v6.key_loc(cable, 78, (tree_loc[0] - 0.12, tree_loc[1], 7.3))
    v6.key_loc(cable, 88, (tree_loc[0] - 0.12, tree_loc[1], 13.0))
    v6.key_vis_tree(cable, 90, False)

    # Soft localized puff impact dust cloud at f0078..f0088!
    dust_root = bpy.data.objects.new("V84_ImpactDustRing", None); bpy.context.collection.objects.link(dust_root)
    dust_root.location = (tree_loc[0], tree_loc[1], 0.18)
    dust_m = v6.make_hazed_matte("V84_DustCol", (0.86, 0.74, 0.56), 0.96, haze_day, 14, 60, 0.20)
    for di in range(10):
        ang = di / 10.0 * math.tau
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.34,
                                             location=(0.82 * math.cos(ang), 0.82 * math.sin(ang), 0.08))
        dp = bpy.context.active_object; dp.parent = dust_root; dp.visible_shadow = False
        for p in dp.data.polygons: p.use_smooth = True
        dp.data.materials.append(dust_m)
    v6.key_vis_tree(dust_root, 0, False); v6.key_vis_tree(dust_root, 77, True)
    v6.key_scale(dust_root, 77, (0.45, 0.45, 0.35))
    v6.key_scale(dust_root, 83, (1.85, 1.85, 0.85))
    v6.key_scale(dust_root, 90, (2.60, 2.60, 0.12))
    v6.key_vis_tree(dust_root, 91, False)

    # 4. REAL-LIT V7 BRITISH CHOPPER SOLDIER (f0000..f0039) + SMUG VERTICAL-AXE LEANER (f0039..f0299!)
    ch_chop = v7.build_v7_char(
        "BritishChopper", loc=(1.12, 0.56, 0.0), uniform_png="uni_british.png", face_png="face_angry.png",
        helmet_style="brodie", scale=1.02, hip_lean_y=-0.16, head_tilt_y=-0.06, helmet_tilt_y=-0.12,
        gaze_yaw=-0.16, ambient_floor=(0.24, 0.25, 0.32), rim_col=(1.0, 0.78, 0.40), rim_str=0.14,
        arm_l_pts=((-0.18, -0.05, 0.50), (-0.30, -0.16, 0.44), (-0.36, -0.20, 0.44)),
        arm_r_pts=((0.16, -0.06, 0.50), (-0.02, -0.18, 0.47), (-0.18, -0.20, 0.47)),
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.28, -0.02, -0.30), (-0.28, 0.0, -0.74), (-0.39, -0.02, -0.74)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.30, -0.02, -0.32), (0.50, 0.0, -0.74), (0.61, -0.02, -0.74)),
    )
    v6.key_rot(ch_chop["hip"], 0, (0, 0.18, 0))
    v6.key_rot(ch_chop["hip"], 5, (0, -0.16, 0))
    v6.key_rot(ch_chop["hip"], 13, (0, -0.16, 0))
    v6.key_rot(ch_chop["hip"], 22, (0, -0.05, 0))

    # 3D Long-Handled Woodcutter Axe biting cleanly into V-notch!
    axe_root = bpy.data.objects.new("V84_HeroAxe3D", None); bpy.context.collection.objects.link(axe_root)
    axe_root.parent = ch_chop["hip"]
    axe_root.location = (-0.20, -0.20, 0.47)
    axe_root.rotation_euler = Euler((0.0, -0.22, -0.12), 'XYZ')
    axe_wood = v6.a.make_matte_mat("V84_AxeWood", (0.90, 0.66, 0.28), (0.52, 0.34, 0.14), rough=0.68)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.036, depth=1.66, location=(-0.74, 0, 0))
    hdl = bpy.context.active_object; hdl.parent = axe_root; hdl.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    for p in hdl.data.polygons: p.use_smooth = True
    hdl.data.materials.append(axe_wood); v6.add_solidify_ink(hdl, thickness=0.008)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.48, 0, -0.08))
    bld = bpy.context.active_object; bld.parent = axe_root; bld.scale = (0.28, 0.08, 0.36)
    bld.data.materials.append(steel_mat); v6.add_solidify_ink(bld, thickness=0.010)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.14, radius2=0.01, depth=0.16, location=(-1.48, 0, -0.28))
    edg = bpy.context.active_object; edg.parent = axe_root; edg.rotation_euler = Euler((math.pi, 0, math.pi / 4), 'XYZ')
    edg.scale = (1.1, 0.25, 1.0); edg.data.materials.append(v6.a.make_metal_mat("V84_AxeEdge", (0.88, 0.90, 0.95), 0.90, 0.18))
    v6.key_rot(axe_root, 0, (0, 0.52, -0.12))
    v6.key_rot(axe_root, 5, (0, -0.22, -0.12))
    v6.key_rot(axe_root, 14, (0, -0.22, -0.12))
    # Hide chopper AND attached hero axe cleanly at f0039 AFTER building axe_root!
    v6.key_vis_tree(ch_chop["root"], 0, True); v6.key_vis_tree(ch_chop["root"], 39, False)

    # Crisp translucent white axe-swing motion arc smear (f0006..f0009, matching f0008 REF!)
    smear_m = v6.a.make_emis_mat("V84_AxeSmear", (0.96, 0.98, 1.0), strength=2.6)
    cd_s = bpy.data.curves.new("V84_AxeSmearArc", 'CURVE'); cd_s.dimensions = '3D'; cd_s.bevel_depth = 0.012
    sp_s = cd_s.splines.new('POLY'); sp_s.points.add(4)
    for si, pt in enumerate([(-0.45, 0.42, 2.05), (-0.15, 0.42, 1.78), (0.05, 0.42, 1.48), (-0.12, 0.42, 1.15), (-0.34, 0.42, 0.92)]):
        sp_s.points[si].co = (*pt, 1.0)
    smear_o = bpy.data.objects.new("V84_AxeSmearObj", cd_s); bpy.context.collection.objects.link(smear_o)
    smear_o.visible_shadow = False; smear_o.data.materials.append(smear_m)
    v6.key_vis_tree(smear_o, 0, False); v6.key_vis_tree(smear_o, 6, True); v6.key_vis_tree(smear_o, 11, False)

    # Animated Flying Wood Chips during chop (f0006..f0035) + Dense Ground Wood Chips around stump!
    rng = random.Random(1916)
    chip_dark = v6.a.make_matte_mat("V84_ChipBark", (0.24, 0.15, 0.08), (0.08, 0.05, 0.03))
    chips_air = bpy.data.objects.new("V84_AirChips", None); bpy.context.collection.objects.link(chips_air)
    for ci in range(18):
        vx, vy, vz = rng.uniform(0.18, 1.15), rng.uniform(-0.28, 0.25), rng.uniform(0.12, 0.95)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tree_loc[0] + 0.35, tree_loc[1] - 0.16, 0.92))
        cp = bpy.context.active_object; cp.parent = chips_air
        cp.scale = (rng.uniform(0.05, 0.13), rng.uniform(0.03, 0.06), rng.uniform(0.04, 0.11))
        cp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
        cp.data.materials.append(pale_cut if ci % 2 == 0 else chip_dark)
        v6.key_loc(cp, 6,  (tree_loc[0] + 0.32, tree_loc[1] - 0.16, 0.92))
        v6.key_loc(cp, 8,  (tree_loc[0] + 0.35 + vx * 0.45, tree_loc[1] - 0.16 + vy * 0.45, 0.92 + vz * 0.55))
        v6.key_loc(cp, 24, (tree_loc[0] + 0.35 + vx * 1.4, tree_loc[1] - 0.16 + vy * 1.2, 0.04))
    v6.key_vis_tree(chips_air, 0, False); v6.key_vis_tree(chips_air, 6, True); v6.key_vis_tree(chips_air, 34, False)
    fg_list.append(chips_air)

    chips_grd = bpy.data.objects.new("V84_GroundChips", None); bpy.context.collection.objects.link(chips_grd)
    for ci in range(44):
        ang = rng.uniform(-1.35, 1.45)
        rad = rng.uniform(0.75, 2.35)
        gx, gy = tree_loc[0] + 0.7 + rad * math.cos(ang), tree_loc[1] - 0.65 + rad * math.sin(ang) * 0.72
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(gx, gy, 0.025))
        cp = bpy.context.active_object; cp.parent = chips_grd
        cp.scale = (rng.uniform(0.06, 0.16), rng.uniform(0.04, 0.10), 0.028)
        cp.rotation_euler = Euler((0, 0, rng.uniform(0, 3)), 'XYZ')
        cp.data.materials.append(pale_cut if ci % 3 != 0 else chip_dark)
    v6.key_vis_tree(chips_grd, 0, False); v6.key_vis_tree(chips_grd, 38, True)
    fg_list.append(chips_grd)

    # V8.4 SMUG LEANING SOLDIER (f0039..f0299 — EXACT f0100 REF: BOTH hands resting on VERTICAL planted axe handle, ZERO clipping!)
    axe_world_top = Vector((0.66, 0.42, 1.08))
    ch_smug = v7.build_v7_char(
        "BritishSmug", loc=(0.82, 0.72, 0.0), uniform_png="uni_british.png", face_png="face_smug.png",
        helmet_style="brodie", scale=0.96, hip_lean_y=-0.04, head_tilt_y=0.05, gaze_yaw=-0.10,
        ambient_floor=(0.24, 0.25, 0.32), rim_col=(1.0, 0.78, 0.40), rim_str=0.14,
        arm_l_world=axe_world_top + Vector((-0.02, 0.0, 0.02)),
        arm_r_world=axe_world_top + Vector((0.02, -0.01, -0.02)),
        elbow_out_l=0.14, elbow_out_r=0.16,
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.15, -0.02, -0.34), (-0.18, 0.0, -0.73), (-0.28, -0.02, -0.74)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.18, -0.02, -0.34), (0.24, 0.0, -0.73), (0.34, -0.02, -0.74)),
        extra_faces=["face_squint_grin.png"],
    )
    # Vertical planted axe blade embedded cleanly in mud right in front of soldier! (ZERO torso clipping!)
    pax_root = bpy.data.objects.new("V84_PlantedAxe", None); bpy.context.collection.objects.link(pax_root)
    pax_root.location = (0.64, 0.40, 0.0)
    pax_root.rotation_euler = Euler((0.06, -0.05, 0.12), 'XYZ')
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.030, depth=1.18, location=(0.0, 0.0, 0.59))
    pax = bpy.context.active_object; pax.parent = pax_root; pax.data.materials.append(axe_wood); v6.add_solidify_ink(pax, 0.008)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.10))
    pbld = bpy.context.active_object; pbld.parent = pax_root; pbld.scale = (0.28, 0.075, 0.22); pbld.data.materials.append(steel_mat)
    v6.key_vis_tree(pax_root, 0, False); v6.key_vis_tree(pax_root, 39, True)
    v6.key_vis_tree(ch_smug["root"], 0, False); v6.key_vis_tree(ch_smug["root"], 39, True)
    v6.key_face_schedule(ch_smug, [(39, "face_squint_grin.png"), (82, "face_smug.png")])
    fg_list.append(pax_root)

    # 5. SMART RICKS CAMERA (CONTINUOUS 1-TAKE RAIL + IMPACT KICKS + AUTO RACK-FOCUS DOF!)
    smart_cam = sd.SmartRicksCamera("Cam_Act1", f_start=0, f_end=299)
    smart_cam.add_segment(0, 38,   (0.28, -4.95, 1.28), (0.25, -5.20, 1.32), (0.06, 0.85, 1.84), (0.02, 0.85, 1.85), 29.5, 29.0, curve="linear", creep_hold=True)
    smart_cam.add_segment(38, 60,  (0.25, -5.20, 1.32), (0.10, -13.4, 2.15), (0.02, 0.85, 1.85), (-0.45, 0.85, 5.45), 29.0, 24.0, curve="smootherstep")
    smart_cam.add_segment(60, 78,  (0.10, -13.4, 2.15), (0.10, -12.6, 1.95), (-0.45, 0.85, 5.45), (-0.35, 0.85, 3.80), 24.0, 25.0, curve="ease_in_out")
    smart_cam.add_segment(78, 100, (0.10, -12.6, 1.95), (0.12, -5.95, 1.48), (-0.35, 0.85, 3.80), (-0.16, 0.85, 1.86), 25.0, 29.0, curve="smootherstep")
    smart_cam.add_segment(100, 115,(0.12, -5.95, 1.48), (0.10, -5.65, 1.46), (-0.16, 0.85, 1.86), (-0.16, 0.85, 1.86), 29.0, 29.5, curve="linear", creep_hold=True)
    smart_cam.add_segment(115, 180,(0.10, -5.65, 1.46), (0.0, -18.5, 6.80),  (-0.16, 0.85, 1.86), (-0.40, 2.20, 1.60), 29.5, 24.0, curve="smootherstep")
    smart_cam.add_segment(180, 299,(0.0, -18.5, 6.80),  (-0.5, -21.0, 7.80), (-0.40, 2.20, 1.60), (-0.50, 3.00, 1.50), 24.0, 23.5, curve="linear")

    # Crisp 6-7f alternating Impact Kicks at Chop Impact (f0006) & Fake Tree Thud Landing (f0078)!
    smart_cam.add_impact_kick(6,  amp_xy=0.045, amp_z=0.032, roll_deg=0.45, duration=7)
    smart_cam.add_impact_kick(78, amp_xy=0.060, amp_z=0.045, roll_deg=0.55, duration=7)

    def focus_act1(f):
        if f < 39:
            return Vector((0.35, 0.65, 1.45))
        elif f < 80:
            return Vector((-0.82, 0.85, 4.2))
        return Vector((0.10, 0.78, 1.45))
    smart_cam.set_auto_rack_focus(focus_act1, fstop=3.2)
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    # Run Gate P4 Density Audit!
    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act1_ChopBlimp")
    return sc


if __name__ == "__main__":
    mode = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1] in ("keyframes", "full") else "keyframes"
    if mode == "keyframes":
        raw_d = r"E:\remotion-tmp\v84_movie_raw"
        out_d = r"e:\Animation\animated-shorts-kit\code\out\v84_movie_keyframes"
        sc = build_act1(w=1080, h=1920, samples=32, motion_blur=False)
        v6.render_frames_batch(sc, {
            8:   ("01_chop", "day"),
            60:  ("02_blimp_drop", "day"),
            100: ("03_smug_crane", "day"),
        }, raw_d, out_d)
    else:
        sc = build_act1(w=540, h=960, samples=24, motion_blur=True)
        frames = {f: (f"f_{f:04d}", "day") for f in range(0, 300)}
        v6.render_frames_batch(sc, frames, r"E:\remotion-tmp\v84_full_frames_raw", r"E:\remotion-tmp\v84_full_frames")

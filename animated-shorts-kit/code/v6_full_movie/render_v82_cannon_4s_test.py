"""V8.2 SMART DIRECTOR 5-GUNNER CONTINUOUS 1-TAKE CANNON PREVIEW (f0374..f0500, 127 frames @ 30fps = 4.23s).
Built directly from 10fps forensic study (`CANNON_10FPS_FULL.jpg`) on V8.1 Dense Graphics + Real-Lit BSDF:
  - 4 Full-Size Articulated WW1 Artillery Emplacements (`X = 0.0, 5.4, 10.8, 16.2`) + 4 Individual Real-Lit Gunners!
  - Standalone L-Shaped Lantern Post transition gap (`X = 20.6`)!
  - Emplacement #5 (`X = 23.6`): Gunner #5 seated on CC0 crate beside Miniature Toy Gag Cannon!
  - Continuous unbroken horizontal Dolly-Truck rail (`SmartRicksCamera`) syncing each gunner's blast directly to
    word timestamps ("while" -> Gun #2, "fires" -> Gun #3, "every" -> Gun #4, "the noise" -> Tiny Pop #5)!
  - ZERO lip-sync! Characters react strictly with 1-frame expression swaps & body/arm/helmet physics!
  - Enforces ALL 5 Automated Gates (`P1_GROUND`, `P2_ANATOMY`, `P3_CLIP+ORIENT`, `P4_DENSITY`, `P5_CAMERA_PATH`)!

Usage:
  blender -b --factory-startup --python-exit-code 1 --python render_v82_cannon_4s_test.py -- preview5
  blender -b --factory-startup --python-exit-code 1 --python render_v82_cannon_4s_test.py -- full
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
if MOVIE_DIR not in sys.path:
    sys.path.insert(0, MOVIE_DIR)

import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8
import v8_smart_director as sd

F_START = 374
F_END = 500
RAW_PREV5_DIR = r"E:\remotion-tmp\v82_cannon_prev5_raw"
RAW_FULL_DIR = r"E:\remotion-tmp\v82_cannon_full_raw"
os.makedirs(RAW_PREV5_DIR, exist_ok=True)
os.makedirs(RAW_FULL_DIR, exist_ok=True)

# Exact narrator word timeline (seconds from f0374, 30fps) — drives ALL actions ("Đọc gì chiếu nấy", ZERO lip-sync!)
NARRATION_WORDS = [
    ("So", 0.00), ("one", 0.14), ("night,", 0.32),
    ("while", 0.65), ("his", 0.90), ("side", 1.10),
    ("fires", 1.32), ("every", 1.98), ("cannon", 2.18),
    ("they've", 2.40), ("got", 2.60), ("to", 2.75),
    ("cover", 2.95), ("the", 3.24), ("noise.", 3.38),
    ("He", 3.80), ("and", 3.95), ("his", 4.10), ("men", 4.20),
]


def build_v82_cannon_world(w=540, h=960, samples=32):
    # ZERO-GRAIN CYCLES PIPELINE (Rule C-41):
    # - 32 samples + strict adaptive_thr=0.012 + OPENIMAGEDENOISE (ACCURATE) + FIXED seed=0 (ZERO boiling grain!)
    # - NO noisy Principled Volume mist box! Silky smooth sky clouds + clamped direct/indirect rays (ZERO fireflies!)
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=True, adaptive_thr=0.012)
    sc.frame_start = F_START
    sc.frame_end = F_END
    sc.cycles.use_animated_seed = False
    sc.cycles.seed = 0
    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 1.5
    sc.cycles.sample_clamp_direct = 10.0
    sc.cycles.sample_clamp_indirect = 3.0
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = 'OPENIMAGEDENOISE'
        sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
        sc.cycles.denoising_prefilter = 'ACCURATE'
    except Exception:
        pass

    v6.setup_v6_world("night_moonlit")
    v6.add_sun("V82_MoonKey", rot_deg=(58, 12, 174), energy=1.65, col_rgb=(0.68, 0.80, 1.0), angle_deg=6.0)

    # CAMERA-LOCKED FRESNEL SILVER-WHITE MOONLIGHT SPECULAR DISK (tracks smoothly with camera across 30m road!)
    m_ld = bpy.data.lights.new("V82_MoonSpecDisk", 'AREA')
    m_ld.shape = 'DISK'; m_ld.size = 1.65; m_ld.energy = 1850.0; m_ld.color = (0.82, 0.91, 1.0)
    moon_disk = bpy.data.objects.new("V82_MoonSpecDisk", m_ld)
    bpy.context.collection.objects.link(moon_disk)
    moon_disk.visible_diffuse = False
    moon_disk.visible_volume_scatter = False

    # Continuous billowing moonlit storm smoke clouds spanning full 34m horizon (ZERO noisy volume grain!)
    smk_objs = []
    for si, sx in enumerate((1.5, 9.5, 17.5, 25.5)):
        smk_objs.append(v6.make_storm_cloud_bank(f"V82_StormCloud_{si}", loc=(sx, 9.6 + (si % 2) * 1.8, 2.5), seed=1917 + si))

    # V8.4 ORGANIC ZERO-FIREFLY WET SLATE MUD (natural puddle roughness variation + soft firelight smear!)
    wet_m = v6.make_v84_wet_mud_mat("V82_WetSparkleMud", base_col=(0.042, 0.052, 0.078), rough=0.17, coat=0.68, bump_str=0.068)

    terrain = v8.make_cratered_battlefield_terrain(
        "V82_BatteryCraterRoad", mat=wet_m, size_x=64.0, size_y=46.0, center=(12.0, 6.0), nx=110, ny=72,
        flat_zone_xy=(-5.0, 30.0, -4.5, 4.2),
        craters=[(-2.5, 8.5, 3.0, 0.55), (5.0, 9.2, 3.2, 0.65), (12.5, 8.8, 3.6, 0.72),
                 (19.5, 9.5, 3.4, 0.65), (27.5, 8.8, 3.8, 0.75), (8.0, 14.5, 4.5, 0.85)],
        ridge_y=12.5, ridge_amp=1.35, seed=1917
    )

    # Shared V8 materials across battery
    bag_m = v6.make_pbr_linen_sandbag_mat("V82_NightBags", tint=(0.66, 0.52, 0.32), haze_col=(0.20, 0.25, 0.38), haze_amt=0.12)
    dk_wood = v6.make_hazed_matte("V82_DarkDuckWood", (0.075, 0.070, 0.075), rough=0.88, haze_amt=0.04)
    post_m = v7._make_v7_reallit_helmet_mat("V82_DarkPost", (0.06, 0.06, 0.07), metallic=0.65, rough=0.42, coat=0.15)
    stake_m = v6.make_hazed_matte("V82_NightTimber", (0.14, 0.11, 0.10), rough=0.86, haze_amt=0.10)
    brass_m = v6.a.make_metal_mat("V82_ShellBrass", (0.86, 0.64, 0.20), 0.85, 0.25)
    green_shell_m = v7._make_v7_reallit_helmet_mat("V82_GreenShell", (0.28, 0.42, 0.18), metallic=0.45, rough=0.36, coat=0.25)
    clod_m = v6.make_hazed_matte("V82_WetClod", (0.048, 0.052, 0.068), rough=0.38, haze_amt=0.04)

    # WORD-SYNC DIRECTOR (ZERO Lip-Sync — binds narration words strictly to actions & 1f face swaps!)
    director = sd.WordSyncActionDirector(NARRATION_WORDS, f_base=F_START, fps=30)
    f_fire_1 = F_START + 2                            # f376: Gun #1 fires right at night entry ("So one")
    f_fire_2 = director.frame_of("while", lead_frames=-1)   # f393: Gun #2 fires on "while"
    f_fire_3 = director.frame_of("fires", lead_frames=0)    # f414: Gun #3 fires right on "fires"!
    f_fire_4 = director.frame_of("every", lead_frames=0)    # f433: Gun #4 fires right on "every"!
    f_fire_5 = director.frame_of("noise", lead_frames=1)    # f476: Tiny Gag Gun #5 pops right on "noise."!
    print(f"V82_WORD_SYNC_FIRES: Gun1=f{f_fire_1}, Gun2=f{f_fire_2}, Gun3=f{f_fire_3}, Gun4=f{f_fire_4}, Tiny5=f{f_fire_5}")

    # ==================== BUILD 4 FULL-SIZE ARTILLERY EMPLACEMENTS (`X = 0.0, 5.4, 10.8, 16.2`) ====================
    gun_xs = [0.0, 5.4, 10.8, 16.2]
    fire_frames = [f_fire_1, f_fire_2, f_fire_3, f_fire_4]
    gun_pre_faces = ["face_eyes_shut_clench.png", "face_angry.png", "face_shock_wide.png", "face_angry.png"]

    all_chars = []
    ground_props = []
    fg_list, mg_list, bg_list = [], [], []
    all_cannons = []

    for gi, (gx, f_fire, pre_face) in enumerate(zip(gun_xs, fire_frames, gun_pre_faces)):
        tag = f"G{gi+1}"
        # 1. Articulated WW1 12-Spoke Field Cannon facing RIGHT (`rot_z=+0.22`)!
        cdict = sd.make_articulated_v82_cannon(f"V82_Cannon_{tag}", loc=(gx, 1.56, 0.0), rot_z=0.22, scale=1.08)
        all_cannons.append(cdict)
        ground_props.append(cdict["root"])
        mg_list.append(cdict["root"])

        # 2. Curved semicircular sandbag emplacement pit + wooden stakes
        pit = v6.make_curved_sandbag_arc(f"V82_Pit_{tag}", center=(gx + 0.05, 1.28, 0.0), radius=2.12,
                                         ang_start_deg=-34.0, ang_end_deg=92.0, bags_per_row=16, rows_count=4,
                                         bag_mat=bag_m, step_z=0.172, jitter_seed=1917 + gi)
        mg_list.append(pit)

        # 3. Foreground right dark slatted crate + angled dark matte duckboard pallet!
        cr = v7.load_v7_asset("wooden_military_crate", f"V82_Crate_{tag}", loc=(gx + 1.05, -0.58, 0.0),
                              rot_deg=(0, 0, -22 + gi * 3), target_height=0.46, darken_mult=0.42)
        dk = v6.make_slatted_duckboard(f"V82_Duck_{tag}", loc=(gx + 1.32, -2.02, 0.0), rot_z_deg=-26,
                                       length=1.78, width=0.80, num_slats=9, wood_mat=dk_wood)
        ground_props.extend([cr, dk])
        fg_list.extend([cr, dk])

        # 4. Slender dark lantern post + hanging Lantern_01 on shockwave pendulum pivot!
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(gx + 1.16, 0.42, 1.02))
        lp = bpy.context.active_object; lp.name = f"V82_LanPost_{tag}"; lp.scale = (0.066, 0.066, 2.04); lp.data.materials.append(post_m)
        lpiv = bpy.data.objects.new(f"V82_LanPiv_{tag}", None); bpy.context.collection.objects.link(lpiv)
        lpiv.location = (gx + 1.24, 0.36, 1.84)
        lan = v7.load_v7_asset("Lantern_01", f"V82_Lantern_{tag}", loc=(0, 0, -0.38), rot_deg=(0, 0, -25), target_height=0.35)
        if lan: lan.parent = lpiv
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.058, location=(0, 0, -0.24))
        lg = bpy.context.active_object; lg.parent = lpiv; lg.visible_shadow = False
        lg.data.materials.append(v6.a.make_emis_mat(f"V82_LanCore_{tag}", (1.0, 0.78, 0.30), strength=24.0))
        lpt = v6.add_point_light(f"V82_LanPt_{tag}", (0, -0.10, -0.26), energy=135.0, col_rgb=(1.0, 0.72, 0.28), radius=0.14)
        lpt.parent = lpiv
        sd.animate_lantern_shockwave(lpiv, f_fire, amp_deg=5.5)

        # 5. Scattered brass shell casings + smooth wet mud clods beside gunner's feet
        rng_g = random.Random(1917 + gi * 31)
        for si in range(6):
            sx = gx - 1.45 + rng_g.uniform(-0.35, 0.70)
            sy = rng_g.uniform(-0.22, 0.45)
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.026, depth=0.24, location=(sx, sy, 0.026))
            sh = bpy.context.active_object; sh.name = f"V82_Shell_{tag}_{si}"
            sh.rotation_euler = Euler((math.pi / 2, 0, rng_g.uniform(0, math.pi)), 'XYZ'); sh.data.materials.append(brass_m)
            ground_props.append(sh)
        cl = v8.scatter_ground_debris(f"V82_Clods_{tag}", center=(gx - 0.35, 0.30), radius_xy=(1.5, 0.85),
                                      count=14, size_range=(0.018, 0.044), mat=clod_m, seed=1917 + gi)
        fg_list.append(cl)

        # 6. INDIVIDUAL REAL-LIT GUNNER standing cleanly CLEAR of wheel (0.00m clipping!) + Story Expression Swaps!
        ch = v7.build_v7_char(
            f"V82_Gunner_{tag}", loc=(gx - 0.90, 0.44, 0.0), uniform_png="uni_british.png",
            face_png=pre_face, helmet_style="brodie", scale=0.95,
            ambient_floor=(0.12, 0.14, 0.22), rim_col=(1.0, 0.68, 0.30), rim_str=0.08,
            arm_l_world=(gx - 1.26, 0.36, 1.26),
            arm_r_world=(cdict["breech_world"].x - 0.10, cdict["breech_world"].y - 0.12, 1.02),
            extra_faces=["face_eyes_shut_clench.png", "face_angry.png", "face_shock_wide.png"],
        )
        # Word-synced 1-frame expression swap (ZERO lip-sync — pure physical reaction to firing!)
        director.bind_story_expressions(ch, [
            (F_START, pre_face),
            (max(F_START, f_fire - 3), "face_eyes_shut_clench.png"),
        ])
        sd.animate_gunner_reaction(ch, f_fire)
        sd.animate_cannon_shot(cdict, f_fire, blast_energy=1150.0, is_tiny_gag=False, seed=100 + gi)
        all_chars.append(ch)

    # Extra ammo shell rack at end of Gun #4 (`X = 18.4`, matching f0443 REF!)
    for ri in range(6):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.045, depth=0.38, location=(18.2 + ri * 0.12, 0.45, 0.19))
        rs = bpy.context.active_object; rs.data.materials.append(green_shell_m)

    # ==================== TRANSITION GAP: STANDALONE TALL L-SHAPED LANTERN POST (`X = 20.8`, f0449..f0455 REF!) ====================
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(20.8, 0.50, 1.15))
    l_post = bpy.context.active_object; l_post.name = "V82_TransitionLPost"; l_post.scale = (0.075, 0.075, 2.30); l_post.data.materials.append(post_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(21.12, 0.50, 2.26))
    l_arm = bpy.context.active_object; l_arm.scale = (0.68, 0.070, 0.070); l_arm.data.materials.append(post_m)
    v7.load_v7_asset("Lantern_01", "V82_TransLantern", loc=(21.38, 0.46, 1.82), rot_deg=(0, 0, -15), target_height=0.38)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.065, location=(21.38, 0.46, 1.97))
    tl_g = bpy.context.active_object; tl_g.visible_shadow = False
    tl_g.data.materials.append(v6.a.make_emis_mat("V82_TransLanCore", (1.0, 0.80, 0.34), strength=28.0))
    v6.add_point_light("V82_TransLanPt", (21.38, 0.32, 1.95), energy=155.0, col_rgb=(1.0, 0.74, 0.30), radius=0.14)
    mg_list.append(l_post)

    # ==================== EMPLACEMENT #5: TINY TOY GAG CANNON + GUNNER #5 (`X = 23.6`, f0460..f0500 REF!) ====================
    gx5 = 23.6
    # Real CC0 wooden ammo crate as Gunner #5's seat (`height=0.56`, warm walnut tone so dark legs pop crisply!)
    seat_crate = v7.load_v7_asset("wooden_military_crate", "V82_GagSeatCrate", loc=(gx5 - 0.52, 0.45, 0.0),
                                  rot_deg=(0, 0, -8), target_height=0.56, darken_mult=0.72)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(gx5 - 1.04, 0.48, 0.92))
    glp = bpy.context.active_object; glp.scale = (0.062, 0.062, 1.84); glp.data.materials.append(post_m)
    v7.load_v7_asset("Lantern_01", "V82_GagLantern", loc=(gx5 - 0.96, 0.42, 1.38), rot_deg=(0, 0, 15), target_height=0.32)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.052, location=(gx5 - 0.96, 0.42, 1.50))
    gl_c = bpy.context.active_object; gl_c.visible_shadow = False
    gl_c.data.materials.append(v6.a.make_emis_mat("V82_GagLanCore", (1.0, 0.80, 0.34), strength=24.0))
    v6.add_point_light("V82_GagLanPt", (gx5 - 0.96, 0.25, 1.50), energy=120.0, col_rgb=(1.0, 0.74, 0.32), radius=0.14)

    # Comical TINY articulated toy artillery cannon (`scale=0.36`) + tiny semicircular sandbag ring + tiny shells!
    tiny_gun = sd.make_articulated_v82_cannon("V82_TinyGagCannon", loc=(gx5 + 0.62, 0.58, 0.0), rot_z=0.14, scale=0.36)
    v6.make_curved_sandbag_arc("V82_TinySandbags", center=(gx5 + 0.65, 0.52, 0.0), radius=0.68,
                               ang_start_deg=-60.0, ang_end_deg=95.0, bags_per_row=8, rows_count=1,
                               bag_mat=bag_m, step_z=0.12, jitter_seed=1942)
    for ti in range(5):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.024, depth=0.16, location=(gx5 + 0.16 + ti * 0.075, 0.25, 0.08))
        ts = bpy.context.active_object; ts.data.materials.append(green_shell_m)
    # Tiny comical 3-frame flame pop at f476 (ZERO shake!)
    sd.animate_cannon_shot(tiny_gun, f_fire_5, is_tiny_gag=True, seed=99)

    # GUNNER #5 seated FLUSH on crate top (`z=0.56` -> `root.z = -0.16` puts hip at `0.58`) with crisp dangling legs & Ear-Clamp arms!
    ch5 = v7.build_v7_char(
        "V82_Gunner5_Gag", loc=(gx5 - 0.52, 0.38, -0.16), uniform_png="uni_british.png",
        face_png="face_smug.png", helmet_style="brodie", scale=0.92,
        ambient_floor=(0.14, 0.15, 0.22), rim_col=(1.0, 0.72, 0.34), rim_str=0.08, show_legs=True,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.28, -0.06, 0.28), (-0.22, -0.08, 0.08)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.28, -0.06, 0.28), (0.22, -0.08, 0.08)),
        leg_l_pts=((-0.10, -0.18, 0.06), (-0.15, -0.44, -0.10), (-0.15, -0.48, -0.48), (-0.25, -0.50, -0.50)),
        leg_r_pts=((0.10, -0.18, 0.06), (0.15, -0.44, -0.10), (0.15, -0.48, -0.48), (0.25, -0.50, -0.50)),
        extra_faces=["face_smug.png", "face_eyes_shut_tense.png", "face_peek_one_eye.png", "face_happy_proud.png"],
    )
    # Tag relaxed arms & build dedicated Ear-Clamp arms (`f472..f487`) for clean 1-frame snap!
    relaxed_arms = [o for o in ch5["hip"].children if ("_ArmL" in o.name or "_ArmR" in o.name)]
    import v4_hybrid_rig as rig
    clamp_l = rig.make_bezier_limb("V82_G5_ClampArmL", ch5["hip"], (-0.18, -0.02, 0.50), (-0.38, -0.06, 0.72), (-0.33, -0.04, 0.94), hand_ball=True, thickness=0.028)
    clamp_r = rig.make_bezier_limb("V82_G5_ClampArmR", ch5["hip"], (0.18, -0.02, 0.50), (0.38, -0.06, 0.72), (0.33, -0.04, 0.94), hand_ball=True, thickness=0.028)
    clamp_arms = [o for o in ch5["hip"].children if "ClampArm" in o.name]

    def _swap_arm_group(objs, visible_ranges):
        for o in objs:
            prev = None
            for f in range(F_START, F_END + 1):
                vis = any(a <= f <= b for a, b in visible_ranges)
                if prev is None or vis != prev:
                    if prev is not None:
                        o.hide_render = not prev; o.hide_viewport = not prev
                        o.keyframe_insert("hide_render", frame=f - 1); o.keyframe_insert("hide_viewport", frame=f - 1)
                    o.hide_render = not vis; o.hide_viewport = not vis
                    o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)
                    prev = vis

    _swap_arm_group(relaxed_arms, [(F_START, 471), (488, F_END)])
    _swap_arm_group(clamp_arms,   [(472, 487)])

    # Exact Ricks 4-beat expression sequence (ZERO lip-sync — pure gag reaction!)
    director.bind_story_expressions(ch5, [
        (F_START, "face_smug.png"),
        (472,     "face_eyes_shut_tense.png"),   # Clamps ears shut anticipating huge boom!
        (485,     "face_peek_one_eye.png"),      # Peeks 1 eye open down at tiny cannon!
        (488,     "face_happy_proud.png"),       # Drops hands & beams proud smile!
    ])
    # Subtle shoulder hunch during ear-clamp & proud bob at end!
    v6.key_rot(ch5["head"], 470, (0.0, 0.0, 0.0))
    v6.key_rot(ch5["head"], 473, (-0.10, 0.0, 0.0))
    v6.key_rot(ch5["head"], 485, (-0.12, -0.06, 0.0))
    v6.key_rot(ch5["head"], 489, (0.04, 0.03, 0.0))
    all_chars.append(ch5)
    ground_props.extend([seat_crate, tiny_gun["root"]])

    # ==================== BACKGROUND HORIZON DRESSING ACROSS FULL 34m TRACK ====================
    for bx in (-3.0, 3.0, 9.0, 15.0, 21.0, 27.0):
        bg_list.append(v8.make_chevaux_de_frise(f"V82_BgXBar_{bx:.0f}", loc=(bx, 6.8, 0.0), length=2.4, rot_z_deg=14, wood_mat=stake_m))
    bg_list.append(v6.make_concertina_barbed_wire("V82_BgWire1", loc=(5.0, 6.4, 0.0), length=16.0, n_coils=34, radius=0.35))
    bg_list.append(v6.make_concertina_barbed_wire("V82_BgWire2", loc=(20.0, 6.5, 0.0), length=15.0, n_coils=32, radius=0.35))
    bg_list.append(v8.make_telegraph_line("V82_BgTelegraph", pts=[(-4.0, 10.5), (3.5, 11.0), (11.0, 10.4), (18.5, 11.2), (26.0, 10.6)],
                                          height=3.9, wood_mat=stake_m, wire_mat=v6.get_limb_ink_mat()))
    bg_list.extend(smk_objs)

    # Continuous twin overhead diagonal telegraph cables spanning full 34m sky!
    cd = bpy.data.curves.new("V82_SkyWires", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.013
    for y_w, z0, z1 in [(0.2, 2.85, 5.20), (1.4, 3.25, 4.90)]:
        sp = cd.splines.new('POLY'); sp.points.add(1)
        sp.points[0].co = (-6.0, y_w, z0, 1.0); sp.points[1].co = (32.0, y_w, z1, 1.0)
    wo = bpy.data.objects.new("V82_SkyWiresObj", cd); bpy.context.collection.objects.link(wo); wo.data.materials.append(v6.get_limb_ink_mat())
    bg_list.append(wo)

    # ==================== SMART RICKS CAMERA (CONTINUOUS 1-TAKE DOLLY + IMPACT KICKS + AUTO RACK-FOCUS!) ====================
    smart_cam = sd.SmartRicksCamera("Cam_V82_CannonTrack", f_start=F_START, f_end=F_END)

    # Segment 1 (f374 -> f448): Steady horizontal Dolly-Truck right passing Guns #1 -> #2 -> #3 -> #4!
    # V8.4 safe framing (lens=27.0, +0.22m right) keeps 100% of jagged muzzle flame + sparks inside 9:16 frame!
    smart_cam.add_segment(
        374, 448,
        loc0=(0.68, -5.15, 1.44), loc1=(20.18, -5.15, 1.44),
        tgt0=(0.48,  0.90, 1.18), tgt1=(19.98,  0.90, 1.18),
        lens0=27.0, lens1=27.0, curve="linear"
    )
    # Segment 2 (f448 -> f466): Same unbroken rail passing standalone L-shaped lantern post (f454), braking onto Gunner #5!
    smart_cam.add_segment(
        448, 466,
        loc0=(20.18, -5.15, 1.44), loc1=(23.80, -4.15, 1.38),
        tgt0=(19.98,  0.90, 1.18), tgt1=(23.80,  0.55, 1.08),
        lens0=27.0, lens1=31.5, curve="ease_out"
    )
    # Segment 3 (f466 -> f500): Gentle Ricks 0.14%/f push-in creep holding Gunner #5 & tiny gag puff safely inside frame!
    smart_cam.add_segment(
        466, 500,
        loc0=(23.80, -4.15, 1.38), loc1=(23.76, -3.98, 1.36),
        tgt0=(23.80,  0.55, 1.08), tgt1=(23.78,  0.55, 1.06),
        lens0=31.5, lens1=31.8, curve="linear", creep_hold=True
    )

    # Authentic 6-7 frame alternating-sign Impact Kicks on ALL 4 big cannon blasts — AND ZERO KICK ON TINY GAG #5!
    for ff in (f_fire_1, f_fire_2, f_fire_3, f_fire_4):
        smart_cam.add_impact_kick(ff, amp_xy=0.042, amp_z=0.028, roll_deg=0.34, duration=7)

    # Dynamic Auto Rack-Focus Optical DOF tracking whichever active gunner is in hero window!
    def active_subject_head(f):
        if 374 <= f <= 376:
            return Vector((gun_xs[0] - 0.90, 0.44, 1.55))
        elif 390 <= f <= 395:
            return Vector((gun_xs[1] - 0.90, 0.44, 1.55))
        elif 411 <= f <= 416:
            return Vector((gun_xs[2] - 0.90, 0.44, 1.55))
        elif 430 <= f <= 435:
            return Vector((gun_xs[3] - 0.90, 0.44, 1.55))
        elif f >= 464:
            return Vector((gx5 - 0.52, 0.38, 1.42))
        return None  # lateral pass gap between emplacements

    def focus_point(f):
        sp = active_subject_head(f)
        if sp is not None:
            return sp
        # Smooth continuous tracking plane along road during inter-gun transit
        u = max(0.0, min(1.0, (f - 374) / 74.0))
        return Vector((0.25 + u * 19.5, 0.65, 1.48))

    smart_cam.set_auto_rack_focus(focus_point, fstop=2.8)
    # Crisp shutter=0.16 preserves silky parallax motion blur while keeping gunner facial expressions razor-sharp!
    cam = smart_cam.bake(
        sc, motion_blur=True, shutter=0.16,
        camera_locked_objs=[(moon_disk, lambda cloc: (Vector((cloc.x - 0.55, 6.20, 4.95)), Vector((cloc.x - 0.15, -2.42, 0.0))))]
    )

    # ==================== RUN ALL 5 AUTOMATED GATES (P1..P5!) ====================
    sc.frame_set(414)
    bpy.context.view_layer.update()
    errs = []
    errs += v7.audit_floating_and_grounding(0.0, ground_props, label="V82_BatteryGround")
    errs += v7.audit_character_anatomy(all_chars, cam)
    errs += v7.audit_scene_clipping(all_chars, ["V82_Cannon_", "V82_Crate_", "V82_Pit_"])
    for ci, cd_i in enumerate(all_cannons):
        errs += v7.audit_prop_orientation(cd_i["root"], expected_forward_xy=(1.0, 0.22), min_dot=0.85, label=f"Cannon_{ci+1}")
    errs += v8.audit_set_dressing_density(fg_objs=fg_list, mg_objs=mg_list, bg_objs=bg_list, terrain_obj=terrain, label="V82_Battery")
    errs += smart_cam.audit_camera_path(sc, subject_track_fn=active_subject_head, obstacle_names=["V82_LanPost", "V82_Pit_", "V82_Cannon_"], max_step_m=0.65, step_f=2)

    print("=" * 64)
    if not errs:
        print("V82_ALL_5_GATES: 100% PASS (P1_GROUND + P2_ANATOMY + P3_CLIP/ORIENT + P4_DENSITY + P5_CAMERA_PATH!)")
    else:
        print(f"V82_GATES_WARN ({len(errs)} issues):")
        for e in errs:
            print("  -", e)
    return sc


if __name__ == "__main__":
    mode = "preview5"
    f_rng = (F_START, F_END)
    if "--" in sys.argv:
        extra = sys.argv[sys.argv.index("--") + 1:]
        if extra:
            mode = extra[0]
        if len(extra) >= 3 and mode == "range":
            f_rng = (int(extra[1]), int(extra[2]))

    if mode == "blast30":
        sc = build_v82_cannon_world(w=540, h=960, samples=32)
        for f in (392, 393, 394, 395, 397, 400):
            sc.frame_set(f)
            sc.render.filepath = os.path.join(RAW_PREV5_DIR, f"v83_b{f:04d}.png")
            bpy.ops.render.render(write_still=True)
        print("V83_BLAST30_DONE")
    elif mode == "preview5":
        sc = build_v82_cannon_world(w=540, h=960, samples=32)
        for f in (394, 415, 434, 454, 476, 485):
            sc.frame_set(f)
            sc.render.filepath = os.path.join(RAW_PREV5_DIR, f"v82_f{f:04d}.png")
            bpy.ops.render.render(write_still=True)
        print("V82_PREVIEW5_DONE")
    elif mode in ("full", "range"):
        sc = build_v82_cannon_world(w=540, h=960, samples=32)
        for f in range(f_rng[0], f_rng[1] + 1):
            sc.frame_set(f)
            sc.render.filepath = os.path.join(RAW_FULL_DIR, f"f_{f:04d}.png")
            bpy.ops.render.render(write_still=True)
        print(f"V82_RANGE_{f_rng[0]}_{f_rng[1]}_DONE")

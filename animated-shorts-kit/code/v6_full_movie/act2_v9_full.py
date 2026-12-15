"""ACT 2 V9 FULL RICKS-GRADE ANIMATION & ENVIRONMENT LOOK-DEV (f0300-f0499, 6.67s @ 30fps).

Two modular scene builders (short isolated GPU renders -> ZERO OOM, `use_persistent_data=False`):
  - Part 1 (`build_act2_part1_dummy`, f0300..f0373):
    Shot 3 Allied Wattle Trench Decoy Dummy Head & Sniper Shot:
      * Backlit morning horizon sky with golden-white sun glare behind lone dark fake tree (`f0335` REF!)
      * Woven horizontal willow wattle wall + debarked vertical posts + 4-row sandbags + coarse FG burlap bags
      * Unified height-blended wet No Man's Land mud with silvery sky-reflecting pools + dense barbed-wire field
      * V9DynamicRig Left & Right Scouts: synchronized 2-frame blinks (`f0315-f0316`), 5-frame smooth arm IK stick hoist
        (`f0322-f0326`), anime sweat-drop escalation (`f0342->f0345->f0351->f0354`), TRUE Foot-Pin IK deep knee-bend
        crouch (`f0357-f0373`), right arm whipping akimbo (`f0359`), shocked sweat-drop double-take (`f0370`)!
      * Full 6-stage sniper VFX: tree muzzle halo (`f0343`) -> blazing bullet tracer fireball flight (`f0344-f0349`) ->
        4-pt impact starburst + spiderweb cracked dummy face (`f0350-f0352`) -> expanding circular shockwave ring +
        sculpted curved papier-mache shards + 36 yellow straw sticks (`f0353-f0368`) -> parabolic tumbling Brodie helmet
        + jagged splintered broomstick tip!

  - Part 2 (`build_act2_part2_night_cannons`, f0374..f0499):
    Shot 4A Night Artillery Barrage & Shot 4B Miniature Brass Toy Cannon Punchline (ONE unbroken 3D camera move!):
      * V9 Stormy Moonlit Night Sky + zero-firefly rain-slicked dark-slate wet mud catching moon & lantern pools
      * 4 articulated WWI 12-spoke field cannons firing on exact 20-frame cadence (`f0375, f0394, f0414, f0434`)
        with lush teardrop incandescent orange fireball + volumetric lit smoke dome + dynamic 1400W orange splash
      * 4 V9DynamicRig gunners (left arm raised covering ear, right arm on lanyard, recoil squash + helmet bounce ->
        dazed wide-eyed OO aftermath!) + Gun #4 assistant crewman + upright green shell rack
      * Continuous curved orbit past standalone tall L-bracket lamp post (`f0448->f0458->f0472`) framing:
          - Seated Hero #5 on dark walnut-and-black ammo chest (left foreground) with dangling legs & taut yellow lanyard
          - Sculpted shiny antique brass 4-wheeled naval toy cannon inside tiny sandbag ring (center foreground)
          - Full-size Cannon #4 & deadpan crewmen in upper-center-right midground for maximum scale-contrast comedy!
      * Hero #5 V9 micro-acting: smug smirk -> dramatic 1-arm ear plug (`f0463-f0479`) -> tiny 2-inch conical "poof!"
        (`f0476-f0478`, ZERO camera shake!) -> relaxing wavy frown -> iconic ONE-EYED PEEK (`f0484`) ->
        one-eyed grin + hand proudly akimbo on hip (`f0485-f0487`) -> beaming proud crescent smile (`f0488-f0499`)!

Usage:
  blender -b --factory-startup --python-exit-code 1 --python act2_v9_full.py -- review_p1
  blender -b --factory-startup --python-exit-code 1 --python act2_v9_full.py -- review_p2
  blender -b --factory-startup --python-exit-code 1 --python act2_v9_full.py -- range_p1 300 373
  blender -b --factory-startup --python-exit-code 1 --python act2_v9_full.py -- range_p2 374 499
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
    """Apply proven RTX 4050 zero-OOM Cycles OPTIX settings (`use_persistent_data=False`, GPU OIDN)."""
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


def _mute_british_khaki(ch, sat=0.66, val=0.76):
    """Calibrate bright canary yellow `uni_british.png` down to Ricks Clips' authentic muted WWI khaki-tan!"""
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
                        src_sock = bsdf.inputs["Base Color"].links[0].from_socket
                        hsv = nt.nodes.new("ShaderNodeHueSaturation")
                        hsv.inputs["Hue"].default_value = 0.495
                        hsv.inputs["Saturation"].default_value = sat
                        hsv.inputs["Value"].default_value = val
                        nt.links.new(src_sock, hsv.inputs["Color"])
                        nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])


def _add_brodie_helmet_rivets(ch, name_prefix="V9_Rivets"):
    """Subtle twin recessed/dark rivet dots on Brodie helmet crown matching `f0335`/`f0359` REF."""
    helm = ch.get("helmet")
    if helm is None:
        return
    riv_m = v6.a.make_matte_mat(f"{name_prefix}_Mat", (0.12, 0.15, 0.08), (0.04, 0.05, 0.03), rough=0.72)
    for rx, ry, rz in [(-0.085, -0.22, 0.14), (0.105, -0.21, 0.13)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.022, location=(rx, ry, rz))
        rv = bpy.context.active_object; rv.name = f"{name_prefix}_{rx:+.2f}"
        rv.parent = helm; rv.scale = (1.1, 0.55, 1.0); rv.data.materials.append(riv_m)


def _make_curved_papier_mache_shard(name, radius=0.28, theta_span=0.58, phi_span=0.52,
                                    thickness=0.016, seed=1, mat=None):
    """Sculpted curved spherical-cap papier-mache shell shard (authentic curved bowl fragments — ZERO flat cubes!)."""
    rng = random.Random(seed)
    bm = bmesh.new()
    nu, nv = 5, 5
    outer = []
    inner = []
    for iv in range(nv + 1):
        v = (iv / nv - 0.5) * phi_span
        ro, ri = [], []
        for iu in range(nu + 1):
            u = (iu / nu - 0.5) * theta_span
            # Clean smooth curved eggshell contour (ZERO spiky folded napkin corners!)
            r_o = radius
            r_i = radius - thickness
            nx = math.cos(v) * math.sin(u)
            ny = -math.cos(v) * math.cos(u)
            nz = math.sin(v)
            ro.append(bm.verts.new((r_o * nx, r_o * ny + radius * 0.85, r_o * nz)))
            ri.append(bm.verts.new((r_i * nx, r_i * ny + radius * 0.85, r_i * nz)))
        outer.append(ro)
        inner.append(ri)
    for iv in range(nv):
        for iu in range(nu):
            bm.faces.new((outer[iv][iu], outer[iv][iu + 1], outer[iv + 1][iu + 1], outer[iv + 1][iu]))
            bm.faces.new((inner[iv][iu], inner[iv + 1][iu], inner[iv + 1][iu + 1], inner[iv][iu + 1]))
    # Stitch rim edges
    for iu in range(nu):
        bm.faces.new((outer[0][iu], inner[0][iu], inner[0][iu + 1], outer[0][iu + 1]))
        bm.faces.new((outer[nv][iu], outer[nv][iu + 1], inner[nv][iu + 1], inner[nv][iu]))
    for iv in range(nv):
        bm.faces.new((outer[iv][0], outer[iv + 1][0], inner[iv + 1][0], inner[iv][0]))
        bm.faces.new((outer[iv][nu], inner[iv][nu], inner[iv + 1][nu], outer[iv + 1][nu]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"{name}_M"); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    obj = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(obj)
    if mat is not None:
        obj.data.materials.append(mat)
    return obj


def _make_dummy_face_patch(name, parent, face_png, radius_xyz=(0.312, 0.264, 0.286)):
    """Curved decal patch over the cream papier-mache dummy head."""
    bm_f = bmesh.new(); uv_f = bm_f.loops.layers.uv.new("UVMap")
    nu, nv = 10, 10; fg = []
    rx, ry, rz = radius_xyz
    for iv in range(nv + 1):
        phi = (iv / nv - 0.5) * 1.45; row = []
        for iu in range(nu + 1):
            th = -math.pi / 2 + (iu / nu - 0.5) * 1.55
            row.append(bm_f.verts.new((rx * math.cos(phi) * math.cos(th),
                                       ry * math.cos(phi) * math.sin(th),
                                       rz * math.sin(phi))))
        fg.append(row)
    for iv in range(nv):
        for iu in range(nu):
            fc = bm_f.faces.new((fg[iv][iu], fg[iv][iu + 1], fg[iv + 1][iu + 1], fg[iv + 1][iu]))
            for lp, uv in zip(fc.loops, [
                (0.2 + 0.6 * iu / nu, 0.2 + 0.6 * iv / nv),
                (0.2 + 0.6 * (iu + 1) / nu, 0.2 + 0.6 * iv / nv),
                (0.2 + 0.6 * (iu + 1) / nu, 0.2 + 0.6 * (iv + 1) / nv),
                (0.2 + 0.6 * iu / nu, 0.2 + 0.6 * (iv + 1) / nv),
            ]):
                lp[uv_f].uv = uv
    mf = bpy.data.meshes.new(f"{name}_M"); bm_f.to_mesh(mf); bm_f.free()
    fo = bpy.data.objects.new(name, mf); bpy.context.collection.objects.link(fo)
    fo.parent = parent; fo.visible_shadow = False
    fo.data.materials.append(v7._make_v7_reallit_face_mat(face_png, ambient_floor=(0.24, 0.22, 0.16)))
    return fo


# ==============================================================================
# PART 1: SHOT 3 — ALLIED WATTLE TRENCH DECOY DUMMY & SNIPER (f0300..f0373)
# ==============================================================================

def build_act2_part1_dummy(w=540, h=960, samples=24, motion_blur=False):
    """Act 2 Part 1 (f0300..f0373): Exact `f0335/f0349/f0351/f0354/f0359` Backlit Allied Wattle Trench + Sniper Shatter!"""
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = 300
    sc.frame_end = 373
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # 1. V9 BACKLIT MORNING WORLD + BACKLIGHT SUN BEHIND LONE TREE + WARM TRENCH BOUNCE FILL!
    v9env.setup_v9_backlit_morning_world(env_strength=0.46, sun_dir_xyz=(-0.22, 0.96, 0.13))
    # Strong golden backlight shining from behind the distant fake tree toward the trench!
    v6.add_sun("V9_DummyBackSun", rot_deg=(72, 0, -162), energy=4.8, col_rgb=(1.0, 0.90, 0.72), angle_deg=3.5)
    # Soft warm-daylight bounce area light illuminating trench front (keeps wattle wall, FG bags & faces crisp!)
    ld_fill = bpy.data.lights.new("V9_TrenchSkyFill", 'AREA')
    ld_fill.shape = 'RECTANGLE'; ld_fill.size = 6.5; ld_fill.size_y = 3.2
    ld_fill.energy = 105.0; ld_fill.color = (0.98, 0.94, 0.88)
    fill_o = bpy.data.objects.new("V9_TrenchSkyFill", ld_fill); bpy.context.collection.objects.link(fill_o)
    fill_o.location = (0.3, -4.4, 2.65); fill_o.rotation_euler = Euler((math.radians(60), 0.0, 0.0), 'XYZ')

    haze = (0.86, 0.85, 0.90)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V9_DummyParapetBags", tint=(0.62, 0.54, 0.32), haze_col=haze, haze_amt=0.06)
    fg_bag_mat = v9env.make_v9_coarse_burlap_mat("V9_DummyFgBurlap", tint=(0.82, 0.70, 0.36))
    dark_wood = v6.make_hazed_matte("V9_DummyWood", (0.18, 0.13, 0.10), 0.86, haze, 14, 52, 0.28)

    # Unified height-blended wet No Man's Land mud: dark slate-grey flats + gleaming silvery sky-reflecting pools!
    mud_bg = v9env.make_v9_wet_clay_puddle_mat(
        "V9_DummyNoMansMud", puddle_z=1.55,
        dry_col=(0.14, 0.135, 0.16), wet_col=(0.055, 0.060, 0.082), water_col=(0.045, 0.064, 0.100),
        haze_col=(0.80, 0.81, 0.86), haze_start=14.0, haze_end=56.0, haze_amt=0.38
    )
    far_plain_m = v6.make_hazed_matte("V9_DummyFarPlain", (0.28, 0.30, 0.36), rough=0.90,
                                      haze_col=(0.82, 0.83, 0.88), start_m=18.0, end_m=66.0, haze_amt=0.45)
    bark_sil = v9env.make_v9_crisp_bark_mat("V9_DummyTreeBark", ridge_col=(0.28, 0.21, 0.16),
                                            crevice_col=(0.02, 0.018, 0.024), haze_col=haze,
                                            haze_start=18.0, haze_end=58.0, haze_amt=0.15)

    fg_list, mg_list, bg_list = [], [], []

    # 2. TRENCH FLOOR PLANKS + V9 WOVEN WATTLE WALL + PLUMP 3-ROW SANDBAG PARAPET + TWO COARSE FG BURLAP BAGS!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -1.35, 0.0))
    fl = bpy.context.active_object; fl.name = "V9_DummyFloor"; fl.scale = (14.0, 4.0, 1.0)
    fl.data.materials.append(v6.make_pbr_planks_mat("V9_DummyFloorMat", tint=(0.46, 0.29, 0.16)))

    # Woven horizontal willow wattle wall + pale-tan vertical debarked posts (`act2_wattle_f0335.png` exact!)
    mg_list.append(v9env.make_v9_wattle_wall("V9_DummyWattle", loc=(0.0, 0.38, 0.0), width=7.6, height=1.24, post_spacing=1.06))
    # Plump chunky pillowy parapet sandbags (3 staggered rows -> top at z~1.74m, ZERO thin pancake gaps!)
    parapet = bpy.data.objects.new("V9_DummyParapet", None); bpy.context.collection.objects.link(parapet)
    rng_p = random.Random(1916)
    for row in range(3):
        rz_b = 1.24 + row * 0.185
        x_off = 0.24 if (row % 2 == 1) else 0.0
        for col in range(-7, 8):
            bx = col * 0.48 + x_off + rng_p.uniform(-0.02, 0.02)
            by = 0.72 + (row * 0.04) + rng_p.uniform(-0.03, 0.03)
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(bx, by, rz_b + 0.11))
            sb_o = bpy.context.active_object; sb_o.parent = parapet
            sb_o.scale = (0.50 + rng_p.uniform(-0.03, 0.04), 0.44, 0.235)
            sb_o.rotation_euler = Euler((rng_p.uniform(-0.04, 0.04), rng_p.uniform(-0.04, 0.04), rng_p.uniform(-0.07, 0.07)), 'XYZ')
            sub = sb_o.modifiers.new("Sub", 'SUBSURF'); sub.levels = 2; sub.render_levels = 2
            for p in sb_o.data.polygons: p.use_smooth = True
            sb_o.data.materials.append(bag_mat)
    # Dark earth berm tucked behind lower parapet so ZERO sky leaks between bags!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 1.05, 1.44))
    berm = bpy.context.active_object; berm.parent = parapet; berm.scale = (8.0, 0.45, 0.50)
    berm.data.materials.append(v6.a.make_matte_mat("V9_ParapetBerm", (0.18, 0.15, 0.10), (0.08, 0.06, 0.04)))
    mg_list.append(parapet)

    # TWO prominent coarse-woven bright golden-tan FG sandbags framing bottom edge (`f0335` exact framing!)
    fg_bags_root = bpy.data.objects.new("V9_DummyFgBags", None); bpy.context.collection.objects.link(fg_bags_root)
    for bi, (bx, by, bz, rz, sx) in enumerate([(-0.66, -2.08, 0.76, 4.0, 1.18), (0.64, -2.08, 0.77, -5.0, 1.20),
                                                (-1.68, -2.10, 0.72, 8.0, 0.95), (1.68, -2.10, 0.72, -7.0, 0.95)]):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(bx, by, bz))
        b = bpy.context.active_object; b.name = f"V9_FgBag_{bi}"; b.parent = fg_bags_root
        b.scale = (sx, 0.64, 0.46); b.rotation_euler = Euler((0.08, 0.0, math.radians(rz)), 'XYZ')
        sb = b.modifiers.new("Sub", 'SUBSURF'); sb.levels = 2; sb.render_levels = 2
        for p in b.data.polygons: p.use_smooth = True
        b.data.materials.append(fg_bag_mat)
        fg_list.append(b)

    # 3. NO MAN'S LAND CRATERS WITH GLEAMING SILVERY PUDDLES + BARBED WIRE + TELEGRAPH POLES + BACKLIT LONE FAKE TREE!
    # Raised slightly & gently sloped up so 100% of dark mud craters, silvery pools, wire & far plain read cleanly above parapet (`f0335`!)
    terrain = v8.make_cratered_battlefield_terrain(
        "V9_DummyNoMansLand", mat=mud_bg, size_x=54.0, size_y=36.0, center=(0.0, 19.5), nx=96, ny=72,
        flat_zone_xy=(-2.0, 2.0, -4.0, 1.5),
        craters=[
            (-3.0, 5.2, 2.6, 0.42), (-0.4, 5.6, 2.8, 0.44), (2.4, 5.4, 2.5, 0.40),
            (-4.4, 9.6, 3.2, 0.48), (-0.6, 10.4, 3.4, 0.50), (3.4, 10.8, 3.1, 0.46),
            (-2.0, 15.8, 3.6, 0.52), (4.8, 16.5, 3.8, 0.54),
        ],
        ridge_y=28.0, ridge_amp=0.85, seed=1918
    )
    terrain.location.z = 1.66
    # Vast 260m rolling French countryside horizon band + CONNECTED CC0 TELEGRAPH LINE + distant European village silhouettes!
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_DummyFarmlandHorizon", y_start=36.0, y_end=250.0, x_half=240.0, z_base=1.82, z_rise=4.8, side=1, haze_col=haze))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_DummyEuroVillageL", loc=(-12.0, 48.0, 2.05), rot_z_deg=12.0, scale=0.68, include_church=True, haze_col=haze))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_DummyEuroVillageR", loc=(13.5,  50.0, 2.10), rot_z_deg=-10.0, scale=0.62, include_church=False, haze_col=haze))

    # Dense V9 barbed-wire wooden pickets + crisscrossing wire strands + CONNECTED CC0 TELEGRAPH POLES (`f0335`!)
    bg_list.append(v9env.make_v9_dense_wire_field(
        "V9_DummyWireField", y_rows=[7.2, 9.8, 12.6], x_range=(-14.0, 14.0), base_z=1.64, haze_col=haze, seed=1918
    ))
    bg_list.append(v9env.make_v9_connected_telegraph_line(
        "V9_DummyCC0Tele", pts_xyz=[(-14.0, 23.0, 1.72), (-5.0, 23.2, 1.74), (4.0, 23.0, 1.74), (13.0, 22.8, 1.72)],
        height=4.0, darken_mult=0.52
    ))
    # Real CC0 interior wattle-trench props (`ammo_box`, `rusted_spade_01`, `can_rusted`) & shattered distant dead tree!
    for aid, nm, lp, rz, th in [
        ("ammo_box",        "V9_DummyTrenchAmmo",  (-1.85, -0.42, 0.0), 16, 0.36),
        ("rusted_spade_01", "V9_DummyTrenchSpade", (1.92,  0.18, 0.0), -22, 0.94),
        ("can_rusted",      "V9_DummyTrenchCan",   (-0.85, -0.75, 0.0), 42, 0.14),
    ]:
        pr = v7.load_v7_asset(aid, nm, loc=lp, rot_deg=(0, 0, rz), target_height=th, darken_mult=0.62)
        if pr: fg_list.append(pr)
    dt_d = v7.load_v7_asset("dead_tree_trunk", "V9_DummyDeadTreeR", loc=(7.8, 20.5, 1.66), rot_deg=(0, 86, -24), target_max_dim=4.0, darken_mult=0.50)
    if dt_d: bg_list.append(dt_d)

    # Dark backlit silhouette of the LONE FAKE TREE at left-of-center (`x_screen ~ 31%`, exact `f0335`!)
    tree_loc = Vector((-2.35, 19.5, 1.66))
    far_tree = v6.make_v5_braided_tree("V9_DummyFarTree", bark_sil, loc=tuple(tree_loc), height=4.55, v_notch=False)
    bg_list.append(far_tree)

    # 4. V9 DYNAMIC RIG ALLIED SCOUTS (Left Olive Scout + Right Muted-Khaki Scout holding Dummy Stick!)
    scout_l_faces = [
        "face_worried_wavy.png", "face_worried_blink.png", "face_worried_sweat.png",
        "face_worried_sweat_blink.png", "face_shock_sweat_teeth.png",
        "face_wince_sweat_teeth.png", "face_shut_sweat_teeth.png", "face_brace_clench_clean.png",
    ]
    scout_r_faces = [
        "face_smug_grin_v9.png", "face_smug_blink.png",
        "face_brace_clench_clean.png", "face_doubletake_sweat.png",
    ]
    s_l = v9.build_v9_char(
        "V9_ScoutLeft", loc=(-0.72, -0.26, 0.0), uniform_png="uni_british_olive.png",
        face_png="face_worried_wavy.png", helmet_style="brodie", scale=0.92,
        ambient_floor=(0.28, 0.30, 0.34), rim_col=(1.0, 0.88, 0.62), rim_str=0.18,
        extra_faces=scout_l_faces,
        foot_l_default=(-0.15, 0.0, 0.015), foot_r_default=(0.15, 0.0, 0.015),
    )
    _add_brodie_helmet_rivets(s_l, "V9_ScoutLRiv")

    s_r = v9.build_v9_char(
        "V9_ScoutRight", loc=(0.26, -0.26, 0.0), uniform_png="uni_british.png",
        face_png="face_smug_grin_v9.png", helmet_style="brodie", scale=0.92,
        ambient_floor=(0.28, 0.30, 0.34), rim_col=(1.0, 0.88, 0.62), rim_str=0.18,
        extra_faces=scout_r_faces,
        foot_l_default=(-0.15, 0.0, 0.015), foot_r_default=(0.15, 0.0, 0.015),
    )
    _mute_british_khaki(s_r, sat=0.58, val=0.72)
    _add_brodie_helmet_rivets(s_r, "V9_ScoutRRiv")

    # Exact Ricks micro-acting face schedules (including SYNCHRONIZED 2-frame blink at f0315-f0316!)
    v9.schedule_faces_with_blinks(
        s_l,
        [
            (300, "face_worried_wavy.png"),
            (342, "face_worried_sweat.png"),       # Anime blue sweat drop pops!
            (343, "face_worried_sweat_blink.png"), # Nervous 2-frame blink w/ sweat drop!
            (345, "face_shock_sweat_teeth.png"),   # Wide-eyed panic + clenched teeth (`f0349`!)
            (350, "face_wince_sweat_teeth.png"),   # Impact wince squint (`f0351`!)
            (353, "face_shut_sweat_teeth.png"),    # Shatter flinch squeezed shut (`f0354`!)
            (358, "face_brace_clench_clean.png"),  # Deep crouch duck (`f0359`! ZERO stray sweat drop!)
        ],
        blink_frames=(315,),
        blink_map={"face_worried_wavy.png": "face_worried_blink.png"},
    )
    v9.schedule_faces_with_blinks(
        s_r,
        [
            (300, "face_smug_grin_v9.png"),        # Cocky half-lidded grin (`f0335` exact!)
            (349, "face_brace_clench_clean.png"),  # Clean squeeze-shut brace (`f0349/f0354/f0359` — ZERO sweat drop!)
            (370, "face_doubletake_sweat.png"),    # Shocked wide-eyed sweat-drop double-take (`f0370`!)
        ],
        blink_frames=(315,),
        blink_map={"face_smug_grin_v9.png": "face_smug_blink.png"},
    )

    # 5. WOODEN DUMMY STICK + PAPIER-MACHE HEAD + CRACKED FACE + SPLINTERED TIP + PARABOLIC HELMET!
    dum_root = bpy.data.objects.new("V9_DummyStickRoot", None); bpy.context.collection.objects.link(dum_root)
    stick_x_track = [(300, 0.72, "smooth"), (321, 0.72, "ease_out"), (326, 0.78, "smooth"), (353, 0.78, "ease_out"), (359, 0.80, "smooth"), (373, 0.80)]
    stick_z_track = [(300, 0.92, "hold"), (321, 0.92, "ease_out"), (326, 1.48, "smooth"), (352, 1.49, "ease_out"), (359, 1.38, "smooth"), (373, 1.38)]
    stick_ry_track = [(300, -0.09, "smooth"), (321, -0.09, "ease_out"), (326, -0.05, "smooth"), (353, -0.05, "out_back"), (359, -0.08, "smooth"), (373, -0.08)]

    stick_wood_m = v6.a.make_matte_mat("V9_DummyStickWood", (0.64, 0.42, 0.22), (0.34, 0.22, 0.10), rough=0.76)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.022, depth=1.28, location=(0, 0, -0.04))
    stk = bpy.context.active_object; stk.name = "V9_DummyStickPole"; stk.parent = dum_root
    stk.data.materials.append(stick_wood_m)
    mg_list.append(dum_root)

    # Splintered jagged tip revealed at top of broomstick right when dummy head shatters (`f0353..f0373`!)
    splinter_grp = bpy.data.objects.new("V9_StickSplinterTip", None); bpy.context.collection.objects.link(splinter_grp)
    splinter_grp.parent = dum_root; splinter_grp.location = (0, 0, 0.62)
    spl_wood_m = v6.a.make_matte_mat("V9_SplinterPale", (0.86, 0.72, 0.48), (0.50, 0.38, 0.22), rough=0.80)
    for si, (sx, sy, sh, tilt_x, tilt_y) in enumerate([
        (-0.012, 0.0, 0.14, 0.05, -0.22), (0.014, -0.005, 0.16, -0.04, 0.20),
        (0.0, 0.012, 0.11, 0.18, 0.05), (-0.004, -0.010, 0.10, -0.15, -0.08),
    ]):
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.013, radius2=0.002, depth=sh, location=(sx, sy, sh * 0.42))
        sp = bpy.context.active_object; sp.parent = splinter_grp
        sp.rotation_euler = Euler((tilt_x, tilt_y, si * 0.8), 'XYZ'); sp.data.materials.append(spl_wood_m)
    v6.key_vis_tree(splinter_grp, 300, False); v6.key_vis_tree(splinter_grp, 353, True)

    # Papier-mache dummy head (intact f0300..f0352 -> switches face to `face_dummy_cracked.png` at f0350..f0352 -> shatters at f0353!)
    dum_head_grp = bpy.data.objects.new("V9_DummyHeadGrp", None); bpy.context.collection.objects.link(dum_head_grp)
    dum_head_grp.parent = dum_root; dum_head_grp.location = (0, 0, 0.72)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=18, radius=0.295, location=(0, 0, 0))
    dh = bpy.context.active_object; dh.name = "V9_DummyHeadSphere"; dh.parent = dum_head_grp; dh.scale = (1.05, 0.88, 0.96)
    for p in dh.data.polygons: p.use_smooth = True
    dm = v7._make_v7_reallit_head_mat(ambient_floor=(0.30, 0.27, 0.19), rim_col=(1.0, 0.90, 0.62), rim_str=0.16)
    for nd in dm.node_tree.nodes:
        if nd.type == 'BSDF_PRINCIPLED':
            nd.inputs["Base Color"].default_value = (0.96, 0.90, 0.70, 1.0)
            nd.inputs["Roughness"].default_value = 0.74
    dh.data.materials.append(dm)

    f_smile = _make_dummy_face_patch("V9_DummyFaceSmile", dum_head_grp, "face_dummy_smile.png")
    f_crack = _make_dummy_face_patch("V9_DummyFaceCrack", dum_head_grp, "face_dummy_cracked.png")
    v6.key_vis_tree(f_smile, 300, True);  v6.key_vis_tree(f_smile, 350, False)
    v6.key_vis_tree(f_crack, 300, False); v6.key_vis_tree(f_crack, 350, True); v6.key_vis_tree(f_crack, 353, False)
    v6.key_vis_tree(dh, 300, True);       v6.key_vis_tree(dh, 353, False)

    # Dummy's Olive Brodie Helmet (attached on dummy f0300..f0352 -> POPS OFF & tumbles parabolically f0353..f0373!)
    dum_helm_attached = bpy.data.objects.new("V9_DummyHelmStatic", None); bpy.context.collection.objects.link(dum_helm_attached)
    dum_helm_attached.parent = dum_head_grp
    v6.rig.build_helmet_3d("brodie", dum_helm_attached, sun_dir=(-0.75, -0.35, 0.55), rim_col=(1.0, 0.84, 0.52))
    v6.key_vis_tree(dum_helm_attached, 300, True); v6.key_vis_tree(dum_helm_attached, 353, False)

    dum_helm_fly = bpy.data.objects.new("V9_DummyHelmFly", None); bpy.context.collection.objects.link(dum_helm_fly)
    v6.rig.build_helmet_3d("brodie", dum_helm_fly, sun_dir=(-0.75, -0.35, 0.55), rim_col=(1.0, 0.84, 0.52))
    v6.key_vis_tree(dum_helm_fly, 300, False); v6.key_vis_tree(dum_helm_fly, 353, True)
    # Pops straight up on f0354 -> arcs upper-right (`f0359` mid-air REF!) -> falls back near right edge!
    dum_helm_fly.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')
    v9.animate_parabolic_tumble(
        dum_helm_fly, f_start=353, f_end=373,
        p0=Vector((0.82, -0.36, 2.22)),
        vel0=Vector((0.95, -0.18, 4.35)),
        gravity=-13.5, ground_z=0.06, bounce=0.22,
        spin_vel=(0.09, 0.14, -0.06), hide_before=True, hide_after=False,
    )

    # Animate stick root & BOTH V9DynamicRig Scouts per frame (100% locked hand-to-stick grip + Foot-Pin IK crouch!)
    for f in range(300, 374):
        sx = v9.interp_track(f, stick_x_track)
        sz = v9.interp_track(f, stick_z_track)
        sry = v9.interp_track(f, stick_ry_track)
        # Subtle bullet impact shudder on stick at f0350-f0355
        if 350 <= f <= 355:
            sx += math.sin((f - 350) * 2.2) * 0.045 * (1.0 - (f - 350) / 6.0)
            sry += math.sin((f - 350) * 2.2) * 0.07
        dum_root.location = Vector((sx, -0.36, sz))
        dum_root.rotation_euler = Euler((0.0, sry, 0.0), 'XYZ')
        dum_root.keyframe_insert("location", frame=f)
        dum_root.keyframe_insert("rotation_euler", frame=f)

        # Exact world grip point on the wooden pole where Right Scout's left hand clasps it!
        grip_w = dum_root.location + Euler((0.0, sry, 0.0), 'XYZ').to_matrix() @ Vector((0.0, 0.0, -0.32))

        # --- LEFT SCOUT: Subtle idle breathing -> tense shiver (f0345-f0356) -> DEEP KNEE-BEND CROUCH (f0357-f0373!) ---
        breath_l = math.sin(f * 0.14) * 0.012
        crouch_l = v9.interp_track(f, [(300, 0.0, "hold"), (356, 0.0, "expo_out"), (361, 1.0, "smooth"), (373, 1.0)])
        shiver_l = math.sin(f * 2.6) * 0.014 if 345 <= f <= 356 else 0.0
        hl_off_z = breath_l - 0.33 * crouch_l
        hl_rot_x = 0.24 * crouch_l
        hl_sq = 1.0 - 0.08 * crouch_l
        v9.set_v9_pose(
            s_l, f,
            hip_offset=(shiver_l, -0.04 * crouch_l, hl_off_z),
            hip_rot=(0.14 * crouch_l, 0.03 * crouch_l, 0.0),
            hip_scale=(1.0 / math.sqrt(hl_sq), 1.0, hl_sq),
            head_rot=(-0.10 * crouch_l, 0.0, 0.06 * (1.0 - crouch_l)),
            helmet_offset=(0.0, 0.0, 0.03 * math.sin(max(0, f - 356) * 0.8) * math.exp(-0.35 * max(0, f - 356)) if f >= 356 else 0.0),
            hand_l_local=(-0.22 + 0.04 * crouch_l, -0.05, 0.72 - 0.25 * crouch_l),
            hand_r_local=(0.22 - 0.04 * crouch_l, -0.05, 0.72 - 0.25 * crouch_l),
            elbow_pole_l=Vector((-0.42, -0.20, -0.88)),
            elbow_pole_r=Vector((0.42, -0.20, -0.88)),
            knee_pole_l=Vector((-0.45, -0.95, 0.15)),
            knee_pole_r=Vector((0.45, -0.95, 0.15)),
            expected_ground_z=0.0,
        )

        # --- RIGHT SCOUT: Smug hoist (`f0322-f0326`) -> brace (`f0349`) -> slight duck + right arm akimbo (`f0357-f0373`!) ---
        breath_r = math.sin(f * 0.13 + 1.2) * 0.010
        hoist_u = v9.interp_track(f, [(300, 0.0, "hold"), (321, 0.0, "ease_out"), (326, 1.0, "smooth"), (373, 1.0)])
        duck_r = v9.interp_track(f, [(300, 0.0, "hold"), (355, 0.0, "out_back"), (360, 1.0, "smooth"), (373, 1.0)])
        akimbo_u = v9.interp_track(f, [(300, 0.0, "hold"), (355, 0.0, "expo_out"), (359, 1.0, "smooth"), (373, 1.0)])

        # Right-screen arm (character's left arm `arm_r` in +X) grips stick continuously!
        # Left-screen arm (character's right arm `arm_l` in -X) hangs straight down -> whips sharp akimbo onto ribs (`f0359`!)
        hand_l_rest = Vector((-0.22, -0.05, 0.74))
        hand_l_akimbo = Vector((-0.20, -0.08, 0.96 - 0.10 * duck_r))
        hand_l_cur = hand_l_rest.lerp(hand_l_akimbo, akimbo_u)
        el_pole_l = Vector((-0.42, -0.20, -0.88)).lerp(Vector((-1.32, -0.18, 0.30)), akimbo_u)
        # Stick-holding elbow swings from downward-hooked (`f0315`) to neatly bent below hand (`f0325+`)!
        el_pole_r = Vector((0.70, -0.35, -0.85)).lerp(Vector((0.85, -0.45, -0.45)), hoist_u)

        v9.set_v9_pose(
            s_r, f,
            hip_offset=(0.0, -0.04 * duck_r, breath_r - 0.24 * duck_r),
            hip_rot=(0.14 * duck_r, -0.03 * hoist_u, 0.0),
            head_rot=(0.08 * duck_r, -0.04 * hoist_u, -0.04 * (1.0 - duck_r)),
            helmet_offset=(0.0, 0.0, 0.025 * v9.spring_damped(f - 353, freq_hz=4.0, decay=0.32) if f >= 353 else 0.0),
            hand_l_local=hand_l_cur,
            hand_r_world=grip_w,
            elbow_pole_l=el_pole_l,
            elbow_pole_r=el_pole_r,
            expected_ground_z=0.0,
        )

    # 6. FULL 6-STAGE SNIPER VFX & SHATTER SEQUENCE (`f0342..f0373`)!
    # 6A. Sniper Muzzle Halo Ring at base of distant lone fake tree (`f0342` spark -> `f0343` crisp glowing halo!)
    muzzle_pt = Vector((-2.15, 19.2, 2.55))
    impact_pt = Vector((0.72, -0.38, 2.20))

    halo_m = v6.a.make_emis_mat("V9_SniperHaloM", (1.0, 0.92, 0.56), strength=26.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.62, minor_radius=0.055, major_segments=32, minor_segments=8, location=muzzle_pt)
    m_halo = bpy.context.active_object; m_halo.name = "V9_SniperMuzzleHalo"; m_halo.visible_shadow = False
    m_halo.rotation_euler = Euler((math.pi / 2, 0.0, 0.0), 'XYZ'); m_halo.data.materials.append(halo_m)
    v6.key_vis_tree(m_halo, 300, False); v6.key_vis_tree(m_halo, 342, True); v6.key_vis_tree(m_halo, 345, False)
    v6.key_scale(m_halo, 342, (0.35, 0.35, 0.35)); v6.key_scale(m_halo, 343, (1.15, 1.15, 1.15)); v6.key_scale(m_halo, 344, (1.55, 1.55, 1.55))

    # 6B. Blazing Golden-White Bullet Tracer Fireball + Fiery Orange Halo + Tail (`f0344..f0349`!)
    tracer_root = bpy.data.objects.new("V9_BulletTracerRoot", None); bpy.context.collection.objects.link(tracer_root)
    flight_dir = (impact_pt - muzzle_pt).normalized()
    t_core_m = v6.a.make_emis_mat("V9_TracerCoreM", (1.0, 0.98, 0.82), strength=55.0)
    t_halo_m = bpy.data.materials.new("V9_TracerOrangeHalo")
    t_halo_m.use_nodes = True; nth = t_halo_m.node_tree; nth.nodes.clear()
    oh = nth.nodes.new("ShaderNodeOutputMaterial")
    lwh = nth.nodes.new("ShaderNodeLayerWeight"); lwh.inputs["Blend"].default_value = 0.5
    invh = nth.nodes.new("ShaderNodeMath"); invh.operation = 'SUBTRACT'; invh.inputs[0].default_value = 1.0
    nth.links.new(lwh.outputs["Facing"], invh.inputs[1])
    pwh = nth.nodes.new("ShaderNodeMath"); pwh.operation = 'POWER'; pwh.inputs[1].default_value = 2.0
    nth.links.new(invh.outputs["Value"], pwh.inputs[0])
    emh = nth.nodes.new("ShaderNodeEmission"); emh.inputs["Color"].default_value = (1.0, 0.54, 0.06, 1.0); emh.inputs["Strength"].default_value = 28.0
    trh = nth.nodes.new("ShaderNodeBsdfTransparent")
    mxh = nth.nodes.new("ShaderNodeMixShader")
    nth.links.new(pwh.outputs["Value"], mxh.inputs["Fac"])
    nth.links.new(trh.outputs["BSDF"], mxh.inputs[1]); nth.links.new(emh.outputs["Emission"], mxh.inputs[2])
    nth.links.new(mxh.outputs["Shader"], oh.inputs["Surface"])

    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.14, location=(0, 0, 0))
    t_orb = bpy.context.active_object; t_orb.parent = tracer_root; t_orb.visible_shadow = False; t_orb.data.materials.append(t_core_m)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.34, location=(0, 0, 0))
    t_glo = bpy.context.active_object; t_glo.parent = tracer_root; t_glo.visible_shadow = False; t_glo.data.materials.append(t_halo_m)
    # Tapered blazing fiery streak trailing directly back toward tree (`f0349` exact look!)
    bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=0.22, radius2=0.012, depth=2.15, location=(-1.05, 0, 0))
    t_tail = bpy.context.active_object; t_tail.parent = tracer_root; t_tail.visible_shadow = False
    t_tail.rotation_euler = Euler((0.0, -math.pi / 2, 0.0), 'XYZ'); t_tail.data.materials.append(t_halo_m)
    q_tr = Vector((1, 0, 0)).rotation_difference(flight_dir)
    tracer_root.rotation_euler = q_tr.to_euler()
    v6.key_vis_tree(tracer_root, 300, False); v6.key_vis_tree(tracer_root, 344, True); v6.key_vis_tree(tracer_root, 350, False)
    for f, frac in [(344, 0.08), (345, 0.22), (346, 0.38), (347, 0.52), (348, 0.64), (349, 0.72)]:
        p = muzzle_pt.lerp(impact_pt, frac)
        sc_t = 1.65 - 0.72 * frac
        v6.key_loc(tracer_root, f, p)
        v6.key_scale(tracer_root, f, (sc_t, sc_t, sc_t))

    # 6C. Direct Bullet Impact 4-Point Blinding Starburst + Long Orange Streak (`f0350..f0352` exact `f0351`!)
    imp_star = v6.make_4pt_star_glint("V9_DummyImpactStar", loc=tuple(impact_pt + Vector((-0.18, -0.22, 0.02))), size=0.58)
    imp_streak_m = v6.a.make_emis_mat("V9_ImpStreakM", (1.0, 0.78, 0.28), strength=32.0)
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.055, radius2=0.004, depth=2.8, location=(0, 0, 0))
    imp_stk = bpy.context.active_object; imp_stk.name = "V9_ImpTracerLine"; imp_stk.visible_shadow = False
    imp_stk.location = impact_pt.lerp(muzzle_pt, 0.14) + Vector((-0.12, -0.10, 0.02))
    imp_stk.rotation_euler = q_tr.to_euler()
    imp_stk.rotation_euler.rotate_axis('Y', -math.pi / 2)
    imp_stk.data.materials.append(imp_streak_m)
    v6.key_vis_tree(imp_star, 300, False); v6.key_vis_tree(imp_star, 350, True); v6.key_vis_tree(imp_star, 353, False)
    v6.key_vis_tree(imp_stk, 300, False);  v6.key_vis_tree(imp_stk, 350, True);  v6.key_vis_tree(imp_stk, 352, False)
    v6.key_scale(imp_star, 350, (1.15, 1.15, 1.15)); v6.key_scale(imp_star, 351, (1.0, 1.0, 1.0)); v6.key_scale(imp_star, 352, (0.45, 0.45, 0.45))

    # 6D. Thin Translucent Expanding White Circular Shockwave Ring (`f0353..f0355` exact `f0354`!)
    ring_m = bpy.data.materials.new("V9_ShockRingMat")
    ring_m.use_nodes = True; nt_r = ring_m.node_tree; nt_r.nodes.clear()
    or_n = nt_r.nodes.new("ShaderNodeOutputMaterial")
    em_r = nt_r.nodes.new("ShaderNodeEmission"); em_r.inputs["Color"].default_value = (1.0, 0.98, 0.94, 1.0); em_r.inputs["Strength"].default_value = 3.2
    tr_r = nt_r.nodes.new("ShaderNodeBsdfTransparent")
    mx_r = nt_r.nodes.new("ShaderNodeMixShader"); mx_r.inputs["Fac"].default_value = 0.40
    nt_r.links.new(tr_r.outputs["BSDF"], mx_r.inputs[1]); nt_r.links.new(em_r.outputs["Emission"], mx_r.inputs[2])
    nt_r.links.new(mx_r.outputs["Shader"], or_n.inputs["Surface"])

    bpy.ops.mesh.primitive_torus_add(major_radius=0.52, minor_radius=0.0046, major_segments=48, minor_segments=8,
                                     location=(0.80, -0.46, 2.18))
    sw_ring = bpy.context.active_object; sw_ring.name = "V9_ShatterShockRing"; sw_ring.visible_shadow = False
    sw_ring.rotation_euler = Euler((math.pi / 2, 0.0, 0.0), 'XYZ'); sw_ring.data.materials.append(ring_m)
    v6.key_vis_tree(sw_ring, 300, False); v6.key_vis_tree(sw_ring, 353, True); v6.key_vis_tree(sw_ring, 356, False)
    v6.key_scale(sw_ring, 353, (0.65, 0.65, 0.65))
    v6.key_scale(sw_ring, 354, (1.35, 1.35, 1.35))
    v6.key_scale(sw_ring, 355, (1.95, 1.95, 1.95))

    # 6E. Sculpted Curved 3D Papier-Mache Shards (16) + Bright Golden Straw Sticks (36) + Warm Burst Dust Puff!
    rng = random.Random(1916)
    straw_m = v6.a.make_matte_mat("V9_DummyStraw", (0.96, 0.84, 0.28), (0.64, 0.52, 0.14), rough=0.72)
    shard_m = v6.a.make_matte_mat("V9_DummyShard", (0.95, 0.89, 0.68), (0.62, 0.54, 0.36), rough=0.74)
    burst_origin = Vector((0.80, -0.36, 2.16))

    for si in range(16):
        sh = _make_curved_papier_mache_shard(
            f"V9_DummyShard_{si}",
            radius=rng.uniform(0.24, 0.34),
            theta_span=rng.uniform(0.45, 0.82),
            phi_span=rng.uniform(0.42, 0.72),
            thickness=0.015, seed=1916 + si, mat=shard_m,
        )
        ang = (si / 16.0) * math.tau + rng.uniform(-0.18, 0.18)
        spd = rng.uniform(1.6, 3.6)
        v0 = Vector((math.cos(ang) * spd, rng.uniform(-0.65, 0.55), math.sin(ang) * spd * 0.85 + rng.uniform(0.8, 2.2)))
        sh.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
        v9.animate_parabolic_tumble(
            sh, f_start=353, f_end=373, p0=burst_origin + Vector((math.cos(ang) * 0.14, 0.0, math.sin(ang) * 0.14)),
            vel0=v0, gravity=-7.2, ground_z=0.04, bounce=0.18,
            spin_vel=(rng.uniform(-0.24, 0.24), rng.uniform(-0.24, 0.24), rng.uniform(-0.24, 0.24)),
            hide_before=True, hide_after=False,
        )

    for ki in range(36):
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.009, depth=rng.uniform(0.16, 0.34), location=burst_origin)
        st = bpy.context.active_object; st.name = f"V9_DummyStraw_{ki}"
        st.data.materials.append(straw_m)
        ang = rng.uniform(0, math.tau)
        spd = rng.uniform(0.8, 2.8)
        v0 = Vector((math.cos(ang) * spd, rng.uniform(-0.45, 0.45), math.sin(ang) * spd * 0.7 + rng.uniform(0.4, 1.8)))
        st.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
        v9.animate_parabolic_tumble(
            st, f_start=353, f_end=373, p0=burst_origin + Vector((rng.uniform(-0.12, 0.12), 0.0, rng.uniform(-0.10, 0.10))),
            vel0=v0, gravity=-4.6, ground_z=0.02, bounce=0.10,
            spin_vel=(rng.uniform(-0.32, 0.32), rng.uniform(-0.32, 0.32), rng.uniform(-0.32, 0.32)),
            hide_before=True, hide_after=False,
        )

    # Warm dusty burst puff lingering briefly around shattered stick tip (`f0353..f0365` exact `f0359`!)
    puff = v9env.add_v9_golden_parapet_haze("V9_ShatterDustPuff", loc=(0.80, -0.32, 2.04), scale=(0.85, 0.65, 0.65), density=0.62)
    v6.key_vis_tree(puff, 300, False); v6.key_vis_tree(puff, 353, True); v6.key_vis_tree(puff, 368, False)
    v6.key_scale(puff, 353, (0.55, 0.45, 0.45)); v6.key_scale(puff, 359, (1.15, 0.85, 0.82)); v6.key_scale(puff, 367, (1.45, 1.05, 0.95))

    # 7. SMART RICKS CAMERA (Elevated to z=2.02 looking slightly down so 100% of dark wet No Man's Land puddles,
    # barbed wire, far plain & backlit fake tree show cleanly above parapet — EXACT `f0335/f0349/f0354/f0359`!)
    smart_cam = sd.SmartRicksCamera("Cam_Act2P1_Dummy", f_start=300, f_end=373)
    smart_cam.add_segment(300, 349, (0.04, -4.08, 2.02), (0.02, -4.02, 2.01), (0.02, 0.42, 1.38), (0.02, 0.42, 1.38), 30.0, 30.3, curve="linear", creep_hold=True)
    smart_cam.add_segment(349, 373, (0.02, -4.02, 2.01), (0.00, -3.96, 2.00), (0.02, 0.42, 1.38), (0.02, 0.42, 1.36), 30.3, 30.5, curve="linear", creep_hold=True)
    smart_cam.add_impact_kick(350, amp_xy=0.036, amp_z=0.024, roll_deg=0.35, duration=6)
    smart_cam.set_auto_rack_focus(lambda f: Vector((-0.18, -0.26, 1.38)), fstop=2.8)
    cam = smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)

    # Automated Quality Gates
    sc.frame_set(335)
    bpy.context.view_layer.update()
    errs = []
    errs += v7.audit_character_anatomy([s_l, s_r], cam)
    errs += v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act2P1_Dummy")
    errs += smart_cam.audit_camera_path(sc, subject_track_fn=lambda f: Vector((0.0, -0.26, 1.38)), obstacle_names=["V9_DummyParapet"], max_step_m=0.45, step_f=4)
    errs += v9.audit_v9_animation_integrity([s_l, s_r], label="Act2P1_Dummy")
    print("=" * 64)
    if not errs:
        print("ACT2_P1_V9_ALL_GATES: 100% PASS!")
    else:
        print(f"ACT2_P1_V9_GATES_WARN ({len(errs)}):")
        for e in errs: print("  -", e)
    return sc


# ==============================================================================
# PART 2: SHOT 4A & 4B — NIGHT ARTILLERY BARRAGE + MINI BRASS CANNON (f0374..f0499)
# ==============================================================================

def _make_v9_lanyard_cord(name, p_start_fn, p_end_fn, f_start, f_end, col_rgb=(0.92, 0.84, 0.48), radius=0.011, emis=0.18, mid_lift_z=0.0):
    """Per-frame keyframed taut firing lanyard cord clearing crate edges cleanly."""
    m = bpy.data.materials.new(f"{name}_Mat")
    m.use_nodes = True; nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*col_rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.55
    if "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*col_rgb, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emis

    cd = bpy.data.curves.new(f"{name}_Curve", 'CURVE')
    cd.dimensions = '3D'; cd.bevel_depth = radius; cd.bevel_resolution = 4; cd.use_fill_caps = True
    sp = cd.splines.new('NURBS'); sp.points.add(2); sp.use_endpoint_u = True; sp.order_u = 3
    obj = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(obj)
    obj.data.materials.append(m)
    for f in range(f_start, f_end + 1):
        p0 = Vector(p_start_fn(f))
        p2 = Vector(p_end_fn(f))
        p1 = p0.lerp(p2, 0.42) + Vector((0.0, -0.06, mid_lift_z))
        for idx, pt in enumerate((p0, p1, p2)):
            sp.points[idx].co = (pt.x, pt.y, pt.z, 1.0); sp.points[idx].keyframe_insert("co", frame=f)
    return obj


def _add_v9_teardrop_cannon_blast(cannon, f_fire, blast_energy=1450.0, seed=101):
    """Upgraded V9 Lush Teardrop Incandescent Fireball + Lit Smoke Dome (`f0414` exact REF look!)
    combined with articulated barrel recoil, carriage buck, wheel roll, and 1450W warm light splash!"""
    # Run base recoil + volumetric smoke + sparks from V8 Smart Director first, then layer lush teardrop core!
    sd.animate_cannon_shot(cannon, f_fire, blast_energy=blast_energy, is_tiny_gag=False, seed=seed)

    mz = cannon["muzzle_world"]
    rz = cannon["rot_z"]
    fwd = Vector((math.cos(rz), math.sin(rz), 0.0))

    # Soft Fresnel-faded incandescent orange-gold teardrop fireball matching `f0414`!
    fb_m = bpy.data.materials.new(f"{cannon['root'].name}_TeardropMat")
    fb_m.use_nodes = True; nt = fb_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.52
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs["Facing"], inv.inputs[1])
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.8
    nt.links.new(inv.outputs["Value"], pw.inputs[0])
    # Center blazing yellow-white -> rim fiery orange
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.15; cr.color_ramp.elements[0].color = (1.0, 0.36, 0.04, 1.0)
    cr.color_ramp.elements[1].position = 0.85; cr.color_ramp.elements[1].color = (1.0, 0.94, 0.66, 1.0)
    nt.links.new(pw.outputs["Value"], cr.inputs["Fac"])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 24.0
    nt.links.new(cr.outputs["Color"], em.inputs["Color"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(pw.outputs["Value"], mx.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mx.inputs[1]); nt.links.new(em.outputs["Emission"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])

    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.62, location=mz + fwd * 0.82 + Vector((0, 0, 0.08)))
    fb = bpy.context.active_object; fb.name = f"{cannon['root'].name}_TeardropCore"
    fb.visible_shadow = False; fb.rotation_euler = Euler((0.0, -0.06, rz), 'XYZ')
    for p in fb.data.polygons: p.use_smooth = True
    fb.data.materials.append(fb_m)
    v6.key_vis_tree(fb, f_fire - 1, False); v6.key_vis_tree(fb, f_fire, True); v6.key_vis_tree(fb, f_fire + 2, False)
    v6.key_scale(fb, f_fire,     (1.75, 0.92, 0.88))
    v6.key_scale(fb, f_fire + 1, (2.15, 1.15, 1.08))


def _make_dark_ammo_chest_hero(name, loc, rot_z=0.0):
    """Exact `f0458/f0476/f0489` Two-Tone Dark Ammo Chest:
    - Dark charcoal-black LEFT front panel w/ curved metal pull-handle
    - Brighter warm honey-walnut RIGHT side panel right behind Hero #5's dangling black stick legs so BOTH legs pop!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc); root.rotation_euler = Euler((0, 0, rot_z), 'XYZ')

    warm_wood = v6.make_pbr_planks_mat(f"{name}_WarmWood", tint=(0.76, 0.52, 0.30))
    black_m = v6.a.make_matte_mat(f"{name}_BlackFront", (0.04, 0.04, 0.05), (0.015, 0.015, 0.02), rough=0.62)
    trim_m = v6.a.make_metal_mat(f"{name}_CornerTrim", (0.36, 0.34, 0.32), 0.72, 0.36)

    # Main chest rotated slightly so camera sees BOTH dark left-front panel AND bright warm-wood right panel (`f0476`!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.29))
    bx = bpy.context.active_object; bx.parent = root; bx.scale = (0.94, 0.64, 0.58)
    bv = bx.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.015; bv.segments = 2
    bx.data.materials.append(warm_wood)

    # Dark black panel strictly on LEFT 62% of front face (leaves bright warm wood on right side under dangling black legs!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.18, -0.312, 0.28))
    fp = bpy.context.active_object; fp.parent = root; fp.scale = (0.56, 0.028, 0.52); fp.data.materials.append(black_m)
    for hz in (0.14, 0.30, 0.46):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.18, -0.326, hz))
        st = bpy.context.active_object; st.parent = root; st.scale = (0.56, 0.015, 0.016); st.data.materials.append(trim_m)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.072, minor_radius=0.011, major_segments=18, minor_segments=6,
                                     location=(-0.18, -0.334, 0.24))
    hd = bpy.context.active_object; hd.parent = root; hd.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
    hd.scale = (1.15, 0.72, 1.0); hd.data.materials.append(trim_m)
    return root


def build_act2_part2_night_cannons(w=540, h=960, samples=24, motion_blur=False):
    """Act 2 Part 2 (f0374..f0499): Night Artillery 4-Cannon Continuous Track + Curved Orbit onto Hero #5 & Tiny Brass Cannon!"""
    F_START, F_END = 374, 499
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START
    sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # 1. V9 STORMY MOONLIT NIGHT SKY + CALIBRATED MOON KEY + DAMPED SPECULAR MOON POOL + SILKY WET MUD!
    v9env.setup_v9_night_storm_world(env_strength=0.22, moon_dir_xyz=(0.58, 0.78, 0.22))
    v6.add_sun("V9_MoonKey", rot_deg=(58, 12, 174), energy=1.10, col_rgb=(0.64, 0.76, 1.0), angle_deg=6.0)

    # Silvery-white moon Fresnel disk active during Shot 4A tracking, gently dimmed during Shot 4B so FG stays deep moody slate!
    m_ld = bpy.data.lights.new("V9_MoonSpecDisk", 'AREA')
    m_ld.shape = 'DISK'; m_ld.size = 1.45; m_ld.energy = 680.0; m_ld.color = (0.76, 0.86, 1.0)
    moon_disk = bpy.data.objects.new("V9_MoonSpecDisk", m_ld); bpy.context.collection.objects.link(moon_disk)
    moon_disk.visible_diffuse = False; moon_disk.visible_volume_scatter = False
    for fi, en in [(F_START, 680.0), (446, 620.0), (465, 110.0), (F_END, 110.0)]:
        m_ld.energy = en; m_ld.keyframe_insert("energy", frame=fi)

    wet_m = v9env.make_v9_night_wet_mud_mat("V9_NightWetMudMat")
    terrain = v8.make_cratered_battlefield_terrain(
        "V9_NightBatteryTerrain", mat=wet_m, size_x=66.0, size_y=46.0, center=(11.0, 4.0), nx=104, ny=68,
        flat_zone_xy=(-5.0, 28.0, -9.5, 4.4),
        craters=[(-2.5, 9.2, 3.0, 0.55), (5.0, 9.6, 3.2, 0.62), (12.5, 9.2, 3.6, 0.70), (20.5, 9.8, 3.4, 0.65)],
        ridge_y=14.0, ridge_amp=1.20, seed=1917
    )

    bag_m = v6.make_pbr_linen_sandbag_mat("V9_NightBags", tint=(0.72, 0.58, 0.36), haze_col=(0.20, 0.26, 0.38), haze_amt=0.10)
    dk_wood = v6.make_hazed_matte("V9_DarkDuckWood", (0.068, 0.065, 0.072), rough=0.84, haze_amt=0.04)
    post_m = v7._make_v7_reallit_helmet_mat("V9_DarkPost", (0.06, 0.06, 0.07), metallic=0.55, rough=0.44, coat=0.12)
    wood_post_m = v6.a.make_matte_mat("V9_WarmLampWood", (0.48, 0.28, 0.14), (0.22, 0.12, 0.06), rough=0.72)
    stake_m = v6.make_hazed_matte("V9_NightTimber", (0.14, 0.11, 0.10), rough=0.86, haze_amt=0.10)
    brass_m = v6.a.make_metal_mat("V9_ShellBrass", (0.86, 0.64, 0.20), 0.85, 0.25)
    green_shell_m = v7._make_v7_reallit_helmet_mat("V9_GreenShell", (0.26, 0.44, 0.16), metallic=0.35, rough=0.38, coat=0.22)
    clod_m = v6.make_hazed_matte("V9_WetClod", (0.044, 0.048, 0.064), rough=0.36, haze_amt=0.04)

    # Low smooth billowing silvery smoke bank hugging the horizon (ZERO pointy Alpine ridge peaks!)
    smk_objs = []
    for si, sx in enumerate((0.5, 8.5, 16.5, 24.5)):
        smk = v6.make_storm_cloud_bank(f"V9_StormSmoke_{si}", loc=(sx, 11.2 + (si % 2) * 1.2, 1.45), seed=1917 + si)
        smk.scale = (1.15, 0.85, 0.44)
        smk_objs.append(smk)

    # 2. BUILD 4 FULL-SIZE ARTILLERY EMPLACEMENTS ON EXACT 20-FRAME RICKS CADENCE (`f0375, f0394, f0414, f0434`)!
    gun_xs = [0.0, 5.4, 10.8, 16.2]
    fire_frames = [375, 394, 414, 434]
    all_chars = []
    fg_list, mg_list, bg_list = [], [], []

    for gi, (gx, f_fire) in enumerate(zip(gun_xs, fire_frames)):
        tag = f"G{gi+1}"
        cdict = sd.make_articulated_v82_cannon(f"V9_Cannon_{tag}", loc=(gx, 1.56, 0.0), rot_z=0.20, scale=1.08)
        mg_list.append(cdict["root"])

        pit = v6.make_curved_sandbag_arc(f"V9_Pit_{tag}", center=(gx + 0.05, 1.28, 0.0), radius=2.12,
                                         ang_start_deg=-34.0, ang_end_deg=92.0, bags_per_row=16, rows_count=4,
                                         bag_mat=bag_m, step_z=0.172, jitter_seed=1917 + gi)
        mg_list.append(pit)

        # Foreground slatted dark ammo crates + angled dark duckboard pallet (omit Gun #4 FG duckboard so Shot 4B stays clean!)
        if gi < 3:
            cr = v7.load_v7_asset("wooden_military_crate", f"V9_Crate_{tag}", loc=(gx + 1.05, -0.58, 0.0),
                                  rot_deg=(0, 0, -22 + gi * 3), target_height=0.46, darken_mult=0.40)
            dk = v6.make_slatted_duckboard(f"V9_Duck_{tag}", loc=(gx + 1.32, -2.02, 0.0), rot_z_deg=-26,
                                           length=1.78, width=0.80, num_slats=9, wood_mat=dk_wood)
            if cr: fg_list.append(cr)
            fg_list.append(dk)
        else:
            cr = v7.load_v7_asset("wooden_military_crate", f"V9_Crate_{tag}", loc=(gx + 0.35, -0.22, 0.0),
                                  rot_deg=(0, 0, -8), target_height=0.38, darken_mult=0.42)
            if cr: fg_list.append(cr)

        # Lantern post + swinging Lantern_01 + warm amber light reflecting vertically in wet mud!
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(gx + 1.16, 0.42, 1.02))
        lp = bpy.context.active_object; lp.name = f"V9_LanPost_{tag}"; lp.scale = (0.066, 0.066, 2.04); lp.data.materials.append(post_m)
        lpiv = bpy.data.objects.new(f"V9_LanPiv_{tag}", None); bpy.context.collection.objects.link(lpiv)
        lpiv.location = (gx + 1.24, 0.36, 1.84)
        lan = v7.load_v7_asset("Lantern_01", f"V9_Lantern_{tag}", loc=(0, 0, -0.38), rot_deg=(0, 0, -25), target_height=0.35)
        if lan: lan.parent = lpiv
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.058, location=(0, 0, -0.24))
        lg = bpy.context.active_object; lg.parent = lpiv; lg.visible_shadow = False
        lg.data.materials.append(v6.a.make_emis_mat(f"V9_LanCore_{tag}", (1.0, 0.80, 0.32), strength=26.0))
        lpt = v6.add_point_light(f"V9_LanPt_{tag}", (0, -0.10, -0.26), energy=145.0, col_rgb=(1.0, 0.74, 0.28), radius=0.14)
        lpt.parent = lpiv
        sd.animate_lantern_shockwave(lpiv, f_fire, amp_deg=5.5)

        # Scattered brass shell casings + wet clods beside wheels & trail
        rng_g = random.Random(1917 + gi * 31)
        for si in range(7):
            sx = gx - 1.45 + rng_g.uniform(-0.35, 0.85)
            sy = rng_g.uniform(-0.22, 0.48)
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.026, depth=0.24, location=(sx, sy, 0.026))
            sh = bpy.context.active_object; sh.name = f"V9_Shell_{tag}_{si}"
            sh.rotation_euler = Euler((math.pi / 2, 0, rng_g.uniform(0, math.pi)), 'XYZ'); sh.data.materials.append(brass_m)
        fg_list.append(v8.scatter_ground_debris(f"V9_Clods_{tag}", center=(gx - 0.35, 0.30), radius_xy=(1.5, 0.85),
                                                count=12, size_range=(0.018, 0.042), mat=clod_m, seed=1917 + gi))

        # V9DynamicRig GUNNER: clean `face_brace_clench_clean.png` (ZERO stray sweat drop!), muted khaki uniform!
        # Shift Gun #4 gunner slightly left-forward (`gx - 1.35`) so he stands cleanly separated between Hero #5 & Gun #4 wheel!
        g_loc_x = (gx - 1.32) if gi == 3 else (gx - 0.90)
        g_loc_y = 0.72 if gi == 3 else 0.44
        ch = v9.build_v9_char(
            f"V9_Gunner_{tag}", loc=(g_loc_x, g_loc_y, 0.0), uniform_png="uni_british.png",
            face_png="face_brace_clench_clean.png", helmet_style="brodie", scale=0.95,
            ambient_floor=(0.14, 0.16, 0.24), rim_col=(1.0, 0.70, 0.30), rim_str=0.10,
            extra_faces=["face_brace_clench_clean.png", "face_shock_wide.png", "face_blink.png"],
        )
        _mute_british_khaki(ch, sat=0.58, val=0.72)
        v9.schedule_faces_with_blinks(
            ch,
            [
                (F_START, "face_brace_clench_clean.png"),
                (min(F_END, f_fire + 5), "face_shock_wide.png"),
            ],
            blink_frames=(f_fire + 28,) if (f_fire + 28) < F_END - 2 else (),
        )
        # Keyframe V9DynamicRig per frame across Gunner's active window + hold pose cleanly outside!
        for f in range(F_START, F_END + 1):
            dt = f - f_fire
            # Brace intensity: 1.0 before & during blast -> eases down to 0.0 after dt=+5 (dazed aftermath!)
            brace_u = 1.0 if dt <= 4 else (1.0 - v9.smootherstep((dt - 4) / 6.0))
            # Sharp recoil squash + backward kick on blast (`dt in 0..7`)!
            rec_u = math.exp(-0.55 * dt) * math.sin(dt * 1.15) if 0 <= dt <= 9 else 0.0
            sq = 1.0 - 0.11 * max(0.0, rec_u)
            h_bounce = 0.065 * max(0.0, rec_u)
            # Right-screen arm (+X `arm_r`) plugs right-side ear (up beside helmet rim!), then drops down!
            hr_plug = Vector((0.30, -0.06, 1.54))
            hr_rest = Vector((0.26, -0.06, 0.86))
            hr_cur = hr_rest.lerp(hr_plug, brace_u)
            # Left-screen arm (-X `arm_l`) pulls lanyard near belly/hip, then relaxes!
            hl_pull = Vector((-0.14, -0.18, 0.94 + 0.06 * max(0.0, rec_u)))
            hl_rest = Vector((-0.25, -0.06, 0.86))
            hl_cur = hl_rest.lerp(hl_pull, brace_u)
            # On Gun #4 during Shot 4B (`f >= 445`), head turns slightly right staring deadpan at Hero #5!
            look_g5 = v9.smootherstep((f - 445) / 14.0) if gi == 3 else 0.0
            v9.set_v9_pose(
                ch, f,
                hip_offset=(-0.05 * max(0.0, rec_u), 0.0, -0.06 * max(0.0, rec_u)),
                hip_rot=(0.06 * brace_u - 0.08 * rec_u, -0.08 * max(0.0, rec_u), 0.0),
                hip_scale=(1.0 / math.sqrt(sq), 1.0, sq),
                head_rot=(0.04 * brace_u, 0.0, -0.22 * look_g5),
                helmet_offset=(0.0, 0.0, h_bounce),
                hand_l_local=hl_cur,
                hand_r_local=hr_cur,
                elbow_pole_l=Vector((-0.90, -0.55, -0.15)),
                elbow_pole_r=Vector((1.05, -0.30, 0.35)) if brace_u > 0.3 else Vector((0.85, -0.50, -0.15)),
                expected_ground_z=0.0,
            )
        _add_v9_teardrop_cannon_blast(cdict, f_fire, blast_energy=760.0, seed=100 + gi)
        all_chars.append(ch)

    # Extra Gun #4 Assistant Crewman standing behind shield staring deadpan (`f0454/f0476`!)
    asst4 = v9.build_v9_char(
        "V9_Gunner4_Asst", loc=(15.45, 1.92, 0.0), uniform_png="uni_british_olive.png",
        face_png="face_shock_wide.png", helmet_style="brodie", scale=0.88,
        ambient_floor=(0.14, 0.16, 0.24), rim_col=(1.0, 0.70, 0.30), rim_str=0.08,
    )
    for f in (F_START, 445, 476, F_END):
        v9.set_v9_pose(asst4, f, head_rot=(0.0, 0.0, -0.18), expected_ground_z=0.0)
    all_chars.append(asst4)

    # Upright Green Artillery Shells in Open Wooden Rack right beside Gun #4 (`X = 17.55`, exact `f0448/f0476/f0489`!)
    rack_root = bpy.data.objects.new("V9_ShellRackG4", None); bpy.context.collection.objects.link(rack_root)
    rack_root.location = (17.55, 0.58, 0.0)
    for ri in range(4):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.056, depth=0.52, location=(ri * 0.15, 0.0, 0.26))
        rs = bpy.context.active_object; rs.parent = rack_root; rs.data.materials.append(green_shell_m)
        bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.056, radius2=0.012, depth=0.16, location=(ri * 0.15, 0.0, 0.60))
        rc = bpy.context.active_object; rc.parent = rack_root; rc.data.materials.append(green_shell_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.22, 0.0, 0.16))
    rk = bpy.context.active_object; rk.parent = rack_root; rk.scale = (0.72, 0.24, 0.26); rk.data.materials.append(dk_wood)

    # 3. SHOT 4B STAGE: TALL WOODEN L-BRACKET LAMP POST + HERO #5 ON DARK AMMO CHEST + TINY BRASS NAVAL CANNON!
    # Vector-verified 3D coordinates so continuous camera orbit from Gun #4 frames Hero #5 LEFT, Tiny Cannon CENTER,
    # and Full-Size Gun #4 + Green Shells RIGHT-MIDGROUND (`f0476/f0484/f0489` exact scale-contrast composition!)
    h5_yaw = math.radians(22.0)  # Faces angled camera cleanly!
    # 3A. Tall Warm Wooden L-Bracket Lamp Post directly behind Hero #5's right shoulder (`f0454/f0458/f0476`!)
    l_base = Vector((17.36, -3.72, 0.0))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=l_base + Vector((0, 0, 1.15)))
    l_post = bpy.context.active_object; l_post.name = "V9_Shot4B_LPost"; l_post.scale = (0.072, 0.072, 2.30); l_post.data.materials.append(wood_post_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=l_base + Vector((0.24, 0.10, 2.26)))
    l_arm = bpy.context.active_object; l_arm.scale = (0.56, 0.068, 0.068); l_arm.rotation_euler = Euler((0, 0, h5_yaw), 'XYZ'); l_arm.data.materials.append(post_m)
    lan_pos = l_base + Vector((0.44, 0.18, 1.80))
    v7.load_v7_asset("Lantern_01", "V9_Shot4B_Lantern", loc=tuple(lan_pos), rot_deg=(0, 0, 15), target_height=0.38)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.064, location=lan_pos + Vector((0, 0, 0.14)))
    tl_g = bpy.context.active_object; tl_g.visible_shadow = False
    tl_g.data.materials.append(v6.a.make_emis_mat("V9_Shot4B_LanCore", (1.0, 0.82, 0.36), strength=30.0))
    v6.add_point_light("V9_Shot4B_LanPt", tuple(lan_pos + Vector((0.0, -0.15, 0.10))), energy=165.0, col_rgb=(1.0, 0.74, 0.30), radius=0.14)
    mg_list.append(l_post)

    # 3B. Two-Tone Dark Ammo Chest + Miniature Antique Brass 4-Wheeled Naval Cannon + SLIM Tiny Sandbag Ring!
    h5_loc = Vector((17.85, -4.18, 0.0))
    seat_crate = _make_dark_ammo_chest_hero("V9_Hero5SeatCrate", loc=h5_loc, rot_z=h5_yaw)
    fg_list.append(seat_crate)

    tc_loc = Vector((18.92, -3.68, 0.0))
    tiny_gun = v9env.make_v9_mini_brass_naval_cannon("V9_TinyBrassCannon", loc=tc_loc, rot_z=h5_yaw)
    tsb = v6.make_curved_sandbag_arc("V9_TinySandbags", center=(tc_loc.x + 0.12, tc_loc.y + 0.05, 0.0), radius=0.46,
                                     ang_start_deg=-68.0, ang_end_deg=110.0, bags_per_row=10, rows_count=2,
                                     bag_mat=bag_m, step_z=0.072, jitter_seed=1942)
    # Slim miniature sandbags (scale ~0.55) so 4-wheeled dark mahogany carriage & brass barrel shine proudly (`f0476`!)
    for child in tsb.children:
        child.scale = (child.scale.x * 0.56, child.scale.y * 0.56, child.scale.z * 0.54)
        child.location.z *= 0.58

    # Comical TINY soft Fresnel-faded glowing orange-yellow teardrop "poof!" at `f0476..f0478` (ZERO hard cone edges!)
    f_tiny = 476
    t_fwd = Vector((math.cos(h5_yaw), math.sin(h5_yaw), 0.0))
    mz_t = tiny_gun["muzzle_world"]
    tf_m = bpy.data.materials.new("V9_TinyPoofSoftGlow")
    tf_m.use_nodes = True; ntf = tf_m.node_tree; ntf.nodes.clear()
    otf = ntf.nodes.new("ShaderNodeOutputMaterial")
    lwtf = ntf.nodes.new("ShaderNodeLayerWeight"); lwtf.inputs["Blend"].default_value = 0.50
    invtf = ntf.nodes.new("ShaderNodeMath"); invtf.operation = 'SUBTRACT'; invtf.inputs[0].default_value = 1.0
    ntf.links.new(lwtf.outputs["Facing"], invtf.inputs[1])
    pwtf = ntf.nodes.new("ShaderNodeMath"); pwtf.operation = 'POWER'; pwtf.inputs[1].default_value = 2.0
    ntf.links.new(invtf.outputs["Value"], pwtf.inputs[0])
    crtf = ntf.nodes.new("ShaderNodeValToRGB")
    crtf.color_ramp.elements[0].position = 0.15; crtf.color_ramp.elements[0].color = (1.0, 0.34, 0.04, 1.0)
    crtf.color_ramp.elements[1].position = 0.85; crtf.color_ramp.elements[1].color = (1.0, 0.94, 0.62, 1.0)
    ntf.links.new(pwtf.outputs["Value"], crtf.inputs["Fac"])
    emtf = ntf.nodes.new("ShaderNodeEmission"); emtf.inputs["Strength"].default_value = 38.0
    ntf.links.new(crtf.outputs["Color"], emtf.inputs["Color"])
    trtf = ntf.nodes.new("ShaderNodeBsdfTransparent")
    mxtf = ntf.nodes.new("ShaderNodeMixShader")
    ntf.links.new(pwtf.outputs["Value"], mxtf.inputs["Fac"])
    ntf.links.new(trtf.outputs["BSDF"], mxtf.inputs[1]); ntf.links.new(emtf.outputs["Emission"], mxtf.inputs[2])
    ntf.links.new(mxtf.outputs["Shader"], otf.inputs["Surface"])

    bpy.ops.mesh.primitive_uv_sphere_add(segments=18, ring_count=12, radius=0.125, location=mz_t + t_fwd * 0.16)
    t_flame = bpy.context.active_object; t_flame.name = "V9_TinyPoofFlame"; t_flame.visible_shadow = False
    t_flame.rotation_euler = Euler((0.0, -0.05, h5_yaw), 'XYZ')
    for p in t_flame.data.polygons: p.use_smooth = True
    t_flame.data.materials.append(tf_m)
    v6.key_vis_tree(t_flame, F_START, False); v6.key_vis_tree(t_flame, f_tiny, True); v6.key_vis_tree(t_flame, f_tiny + 3, False)
    v6.key_scale(t_flame, f_tiny,     (2.25, 1.05, 1.05))
    v6.key_scale(t_flame, f_tiny + 1, (2.60, 1.18, 1.18))
    v6.key_scale(t_flame, f_tiny + 2, (1.25, 0.62, 0.62))

    # Tiny cozy warm orange bounce light illuminating miniature sandbags & brass barrel (`f0476..f0479`)
    t_pt = v6.add_point_light("V9_TinyPoofPt", tuple(mz_t + t_fwd * 0.18 + Vector((0, 0, 0.06))), energy=0.0, col_rgb=(1.0, 0.66, 0.20), radius=0.08)
    for fi, en in [(f_tiny - 1, 0.0), (f_tiny, 85.0), (f_tiny + 1, 70.0), (f_tiny + 2, 30.0), (f_tiny + 3, 0.0)]:
        t_pt.data.energy = en; t_pt.data.keyframe_insert("energy", frame=fi)
    # Tiny 3cm barrel recoil twitch!
    v6.key_loc(tiny_gun["barrel"], f_tiny - 1, (0.04, 0.0, 0.31))
    v6.key_loc(tiny_gun["barrel"], f_tiny,     (0.00, 0.0, 0.31))
    v6.key_loc(tiny_gun["barrel"], f_tiny + 3, (0.04, 0.0, 0.31))

    # 3C. V9DynamicRig HERO #5 SEATED TOWARD RIGHT WOODEN CORNER OF CHEST (dangling black legs pop crisply!)
    rm5 = Euler((0.0, 0.0, h5_yaw), 'XYZ').to_matrix()
    # Warm cozy lantern key fill lighting Hero #5's beaming smile, 3D tunic pockets, & shiny brass toy cannon (`f0489`!)
    v6.add_point_light("V9_Hero5LanternGlow", tuple(h5_loc + rm5 @ Vector((0.35, -0.95, 1.45))),
                       energy=72.0, col_rgb=(1.0, 0.80, 0.48), radius=0.32)
    h5_seat = h5_loc + rm5 @ Vector((0.14, 0.0, -0.14))
    ch5 = v9.build_v9_char(
        "V9_Hero5_Gag", loc=tuple(h5_seat), uniform_png="uni_british.png",
        face_png="face_smug.png", helmet_style="brodie", scale=0.92, rot_z=h5_yaw,
        ambient_floor=(0.18, 0.18, 0.24), rim_col=(1.0, 0.76, 0.36), rim_str=0.14,
        extra_faces=[
            "face_smug.png", "face_brace_clench_clean.png", "face_shut_wavy.png",
            "face_peek_one_eye_wavy.png", "face_peek_one_eye_grin.png", "face_happy_proud_v9.png",
        ],
    )
    _mute_british_khaki(ch5, sat=0.58, val=0.72)
    v9.schedule_faces_with_blinks(
        ch5,
        [
            (F_START, "face_smug.png"),
            (464,     "face_brace_clench_clean.png"),  # Clean dramatic ear-plug brace (`f0476` — ZERO sweat drop!)
            (481,     "face_shut_wavy.png"),           # Teeth relax into wavy frown (`f0481-f0483`)
            (484,     "face_peek_one_eye_wavy.png"),   # ICONIC 1-EYED PEEK (`f0484` exact!)
            (485,     "face_peek_one_eye_grin.png"),   # 1-eyed mischievous grin (`f0485-f0487`)
            (488,     "face_happy_proud_v9.png"),      # Beaming proud crescent smile (`f0489` exact!)
        ],
    )

    lanyard_hand_pts = {}
    r5_origin = h5_seat.copy()

    for f in range(F_START, F_END + 1):
        ear_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (461, 0.0, "out_back"), (465, 1.0, "hold"),
                                    (480, 1.0, "smooth"), (484, 0.42, "smooth"), (487, 0.0, "hold"), (F_END, 0.0)])
        akimbo_u = v9.interp_track(f, [(F_START, 0.0, "hold"), (484, 0.0, "out_back"), (487, 1.0, "hold"), (F_END, 1.0)])
        proud_bob = 0.03 * math.sin((f - 488) * 0.45) * math.exp(-0.18 * (f - 488)) if f >= 488 else 0.0

        hl_lap = Vector((-0.24, -0.14, 0.88))
        hl_ear = Vector((-0.30, -0.06, 1.50))
        hl_hip = Vector((-0.25, -0.02, 0.95))   # Crisp high hip plant for iconic triangle akimbo silhouette (`f0489`!)
        if akimbo_u > 0.001:
            hl_cur = hl_lap.lerp(hl_ear, ear_u).lerp(hl_hip, akimbo_u)
            el_l_pole = Vector((-1.55, 0.05, 0.25))
        else:
            hl_cur = hl_lap.lerp(hl_ear, ear_u)
            el_l_pole = Vector((-0.85, -0.45, -0.15)).lerp(Vector((-1.15, -0.25, 0.20)), ear_u)

        pull_t = 0.05 if f == f_tiny else 0.0
        hr_cur = Vector((0.06 - pull_t, -0.22, 0.92))
        lanyard_hand_pts[f] = r5_origin + rm5 @ ((hr_cur + Vector((0.14, -0.04, 0.02))) * 0.92)

        # Seated legs dangling over the bright warm-wood right edge of crate (crisp black silhouette contrast!)
        swing = 0.025 * math.sin(f * 0.16) if f >= 488 else 0.0
        v9.set_v9_pose(
            ch5, f,
            hip_offset=(0.0, 0.0, proud_bob),
            hip_rot=(-0.05 * ear_u + 0.03 * akimbo_u, 0.0, 0.0),
            head_rot=(-0.06 * ear_u + 0.05 * akimbo_u, 0.0, -0.05 * ear_u),
            hand_l_local=hl_cur,
            hand_r_local=hr_cur,
            elbow_pole_l=el_l_pole,
            elbow_pole_r=Vector((0.88, -0.42, -0.10)),
            foot_l_local=(-0.04, -0.46, 0.18 + swing),
            foot_r_local=(0.24, -0.46, 0.18 - swing),
            toe_l_vec=(0.05, -0.08, 0.0),
            toe_r_vec=(0.08, -0.08, 0.0),
            knee_pole_l=Vector((0.02, -1.0, 0.36)),
            knee_pole_r=Vector((0.18, -1.0, 0.36)),
            leg_seg_len=0.45,
            expected_ground_z=0.02,
        )
    all_chars.append(ch5)

    # Taut glowing-yellow firing lanyard clearing the crate corner cleanly (`mid_lift_z=0.06`)!
    _make_v9_lanyard_cord(
        "V9_TinyCannonLanyard",
        p_start_fn=lambda f: lanyard_hand_pts[f],
        p_end_fn=lambda f: tiny_gun["breech_world"],
        f_start=F_START, f_end=F_END,
        col_rgb=(0.98, 0.88, 0.42), radius=0.011, emis=0.35, mid_lift_z=0.06,
    )

    # 4. NIGHT HORIZON DRESSING: CONNECTED CC0 TELEGRAPH POLES + SILHOUETTED EUROPEAN FARMHOUSE (`REF f0464`!) + NIGHT COUNTRYSIDE + CC0 BATTERY PROPS!
    for bx in (-3.0, 3.0, 9.0, 15.0, 21.0, 27.0):
        bg_list.append(v8.make_chevaux_de_frise(f"V9_BgXBar_{bx:.0f}", loc=(bx, 7.2, 0.0), length=2.4, rot_z_deg=14, wood_mat=stake_m))
    bg_list.append(v9env.make_v9_connected_telegraph_line(
        "V9_BgCC0Telegraph",
        pts_xyz=[(-6.0, 12.0, 0.0), (3.0, 12.2, 0.0), (12.0, 12.0, 0.0), (21.0, 12.2, 0.0), (30.0, 12.0, 0.0)],
        height=4.4, darken_mult=0.45
    ))
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_NightFarmlandHorizon", y_start=26.0, y_end=220.0, x_half=220.0, z_base=0.15, z_rise=3.8, side=1, haze_col=(0.06, 0.09, 0.16), albedo_mult=0.20))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_NightVillageSil", loc=(8.5, 36.0, 0.25), rot_z_deg=-8.0, scale=0.58, include_church=True, haze_col=(0.06, 0.09, 0.16), albedo_mult=0.20))
    for aid, nm, lp, rz, th in [
        ("wooden_barrels_01", "V9_NightBarrel1", (2.4,  0.4, 0.0), 18, 0.76),
        ("ammo_box",          "V9_NightAmmo1",   (8.2, -0.3, 0.0), -22, 0.36),
        ("rusted_spade_01",   "V9_NightSpade1",  (13.6, 0.1, 0.0), 34, 0.92),
    ]:
        pr = v7.load_v7_asset(aid, nm, loc=lp, rot_deg=(0, 0, rz), target_height=th, darken_mult=0.45)
        if pr: mg_list.append(pr)
    bg_list.extend(smk_objs)

    # Iconic single taut diagonal overhead wire slicing upper-right to mid-left across sky (`f0414/f0420/f0476`!)
    cd_w = bpy.data.curves.new("V9_NightSkyWire", 'CURVE'); cd_w.dimensions = '3D'; cd_w.bevel_depth = 0.015
    sp_w = cd_w.splines.new('POLY'); sp_w.points.add(1)
    sp_w.points[0].co = (-6.0, 2.2, 2.40, 1.0); sp_w.points[1].co = (28.0, -0.6, 5.85, 1.0)
    wo = bpy.data.objects.new("V9_NightSkyWireObj", cd_w); bpy.context.collection.objects.link(wo)
    wo.data.materials.append(v6.get_limb_ink_mat()); bg_list.append(wo)

    # 5. SMART RICKS CAMERA — CONTINUOUS 1-TAKE DOLLY RIGHT + CURVED ORBIT ONTO HERO #5 & TINY CANNON!
    smart_cam = sd.SmartRicksCamera("Cam_Act2P2_NightCannons", f_start=F_START, f_end=F_END)
    # Segment 1 (`f374 -> f444`): Fast steady lateral dolly right (+0.38m framing -> Gunner #3 centered-left, full blast right!)
    smart_cam.add_segment(
        374, 444,
        loc0=(1.02, -5.20, 1.42), loc1=(18.32, -5.20, 1.42),
        tgt0=(0.82,  0.90, 1.18), tgt1=(18.02,  0.90, 1.18),
        lens0=27.0, lens1=27.0, curve="linear"
    )
    # Segment 2 (`f444 -> f470`): Smooth curved orbit settling so Hero #5 is LEFT, Tiny Brass Cannon CENTER,
    # and Gunner #4 + Assistant + Full-Size Gun #4 sit cleanly separated in upper-center-right midground!
    smart_cam.add_segment(
        444, 470,
        loc0=(18.32, -5.20, 1.42), loc1=(19.80, -7.42, 1.24),
        tgt0=(18.02,  0.90, 1.18), tgt1=(16.25,  1.15, 1.02),
        lens0=27.0, lens1=30.5, curve="ease_in_out"
    )
    # Segment 3 (`f470 -> f499`): Ultra-gentle hold/micro-drift framing Hero #5, Tiny Cannon & Gun #4!
    smart_cam.add_segment(
        470, 499,
        loc0=(19.80, -7.42, 1.24), loc1=(19.86, -7.28, 1.23),
        tgt0=(16.25,  1.15, 1.02), tgt1=(16.28,  1.15, 1.01),
        lens0=30.5, lens1=30.8, curve="linear", creep_hold=True
    )

    # Authentic 7-frame Impact Kicks on ALL 4 big cannon blasts — ZERO shake on Tiny Brass Cannon #5!
    for ff in fire_frames:
        smart_cam.add_impact_kick(ff, amp_xy=0.042, amp_z=0.028, roll_deg=0.34, duration=7)

    def _focus_pt(f):
        if f < 448:
            u = (f - 374) / 74.0
            return Vector((0.4 + u * 16.5, 0.50, 1.38))
        return Vector((18.15, -4.05, 1.15))

    smart_cam.set_auto_rack_focus(_focus_pt, fstop=3.2)
    cam = smart_cam.bake(
        sc, motion_blur=motion_blur, shutter=0.16,
        camera_locked_objs=[(moon_disk, lambda cloc: (Vector((cloc.x - 0.55, 6.20, 4.95)), Vector((cloc.x - 0.15, -2.42, 0.0))))]
    )

    # Automated Quality Gates
    sc.frame_set(414)
    bpy.context.view_layer.update()
    errs = []
    errs += v7.audit_character_anatomy(all_chars[:4], cam)
    errs += v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act2P2_NightCannons")
    errs += v9.audit_v9_animation_integrity(all_chars, label="Act2P2_NightCannons")
    print("=" * 64)
    if not errs:
        print("ACT2_P2_V9_ALL_GATES: 100% PASS!")
    else:
        print(f"ACT2_P2_V9_GATES_WARN ({len(errs)}):")
        for e in errs: print("  -", e)
    return sc


if __name__ == "__main__":
    mode = "review_p1"
    f_rng = None
    if "--" in sys.argv:
        extra = sys.argv[sys.argv.index("--") + 1:]
        if extra:
            mode = extra[0]
        if len(extra) >= 3:
            f_rng = (int(extra[1]), int(extra[2]))

    raw_rev = r"E:\remotion-tmp\v9_act2_review_raw"
    out_rev = r"e:\Animation\animated-shorts-kit\code\out\v9_act2_review"
    os.makedirs(raw_rev, exist_ok=True)
    os.makedirs(out_rev, exist_ok=True)

    if mode == "review_p1":
        # ONLY 4 essential surgical check frames for Shot 3 Dummy Sniper!
        sc = build_act2_part1_dummy(w=540, h=960, samples=24, motion_blur=False)
        frames = {
            335: ("v9_a2_f0335", "day"),
            349: ("v9_a2_f0349", "day"),
            354: ("v9_a2_f0354", "day"),
            359: ("v9_a2_f0359", "day"),
        }
        v6.render_frames_batch(sc, frames, raw_rev, out_rev)
        print("ACT2_V9_REVIEW_P1_DONE")
    elif mode == "review_p2":
        # ONLY 4 essential surgical check frames for Shot 4A Night Cannons + Shot 4B Mini Brass Cannon!
        sc = build_act2_part2_night_cannons(w=540, h=960, samples=24, motion_blur=False)
        frames = {
            414: ("v9_a2_f0414", "night"),
            476: ("v9_a2_f0476", "night"),
            484: ("v9_a2_f0484", "night"),
            489: ("v9_a2_f0489", "night"),
        }
        v6.render_frames_batch(sc, frames, raw_rev, out_rev)
        print("ACT2_V9_REVIEW_P2_DONE")
    elif mode == "range_p1" and f_rng:
        sc = build_act2_part1_dummy(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc, {f: (f"f_{f:04d}", "day") for f in range(f_rng[0], f_rng[1] + 1)},
                               r"E:\remotion-tmp\v9_act2_full_raw", r"e:\Animation\animated-shorts-kit\code\out\v9_act2_full")
    elif mode == "range_p2" and f_rng:
        sc = build_act2_part2_night_cannons(w=540, h=960, samples=24, motion_blur=True)
        v6.render_frames_batch(sc, {f: (f"f_{f:04d}", "night") for f in range(f_rng[0], f_rng[1] + 1)},
                               r"E:\remotion-tmp\v9_act2_full_raw", r"e:\Animation\animated-shorts-kit\code\out\v9_act2_full")

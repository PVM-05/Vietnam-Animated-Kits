"""ACT 6 V9 FULL RICKS-GRADE ANIMATION & ENVIRONMENT LOOK-DEV (f1495-f1999, 16.8s @ 30fps).

Three modular scene builders (short isolated GPU renders -> ZERO OOM, `use_persistent_data=False`):
  - 6A (`build_act6a_v9`, f1495..f1739 — audited at `f1535`):
    4-Panel Bark Peel-Open Cutaway exposing Riveted Armored Steel Tube over Golden-Sunset Cratered Battlefield
    upgraded with `make_v9_crisp_bark_mat` + `make_v9_wet_clay_puddle_mat` unified mirror rainwater craters!
  - 6B (`build_act6b_v9`, f1740..f1858 — audited at `f1790`):
    Cramped Hollow Steel Tree Observation Seat: 48 rivets + jagged torn bark + bronze hatch cap + bolted wall seat +
    mounted CC0 vintage binoculars + golden sunset battlefield exterior + `V9DynamicRig` Helmetless British Spotter
    (muted khaki tunic, tired sigh w/ sweat drop & sly smirk, arms locked gripping mounted binoculars, dangling legs on ladder rungs!)
  - 6C (`build_act6c_v9`, f1859..f1999 — audited at `f1985`):
    Golden-Hour Sunset Furious Pickelhaube General Finale: `V9DynamicRig` General shaking raised left fist angrily while
    planting right arm akimbo on hip + 4 rising/pulsing cartoon ear-steam clouds + unified sunset wet-clay puddles +
    distant fake tree with pulsing 4-point sniper glint + European barn & distant farmland!

Usage:
  blender -b --factory-startup --python-exit-code 1 --python act6_v9_full.py -- review_6a
  blender -b --factory-startup --python-exit-code 1 --python act6_v9_full.py -- review_6b
  blender -b --factory-startup --python-exit-code 1 --python act6_v9_full.py -- review_6c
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
import act6_peel_seat_iris_finale as a6_v8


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


def _mute_british_khaki(ch, sat=0.60, val=0.78):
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


def _make_cutaway_earth_mat(name, col_a, col_b, strata_scale=2.2, bump_str=0.35):
    """Procedural textured cross-section earth/subsoil shader (layered soil strata + Voronoi pebbles — ZERO flat cream plastic!)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.94
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.0, strata_scale)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    n_big = nt.nodes.new("ShaderNodeTexNoise"); n_big.inputs["Scale"].default_value = 3.2; n_big.inputs["Detail"].default_value = 8.0; n_big.inputs["Roughness"].default_value = 0.65
    nt.links.new(mp.outputs["Vector"], n_big.inputs["Vector"])
    vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 14.0
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])
    mix_col = nt.nodes.new("ShaderNodeMix"); mix_col.data_type = 'RGBA'
    mix_col.inputs[6].default_value = (*col_a, 1.0); mix_col.inputs[7].default_value = (*col_b, 1.0)
    nt.links.new(n_big.outputs["Fac"], mix_col.inputs[0])
    nt.links.new(mix_col.outputs[2], bsdf.inputs["Base Color"])
    math_b = nt.nodes.new("ShaderNodeMath"); math_b.operation = 'MULTIPLY_ADD'; math_b.inputs[1].default_value = 0.65
    nt.links.new(n_big.outputs["Fac"], math_b.inputs[0]); nt.links.new(vor.outputs["Distance"], math_b.inputs[2])
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = bump_str; bump.inputs["Distance"].default_value = 0.04
    nt.links.new(math_b.outputs["Value"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


# ==================== 6A: 4-PANEL PEEL ARMOR CUTAWAY (`f1535`) ====================

def build_act6a_v9(w=540, h=960, samples=24, motion_blur=False):
    F_START, F_END = 1495, 1739
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    v6.setup_v6_world("golden_sunset", glossy_reflects_sky=True)
    v6.add_sun("V9_SunPeel", rot_deg=(64, 14, -56), energy=6.5, col_rgb=(1.0, 0.80, 0.46), angle_deg=1.8)

    haze = (0.94, 0.84, 0.70)
    bark_mat = v9env.make_v9_crisp_bark_mat("V9_PeelBark", ridge_col=(0.82, 0.64, 0.38), crevice_col=(0.03, 0.024, 0.024))
    mud_mat = v9env.make_v9_wet_clay_puddle_mat("V9_PeelWetClay", puddle_z=-0.08, dry_col=(0.28, 0.16, 0.11),
                                                wet_col=(0.12, 0.075, 0.06), water_col=(0.06, 0.08, 0.12),
                                                haze_col=haze, haze_start=14.0, haze_end=58.0, haze_amt=0.36)
    bag_mat = v6.make_pbr_linen_sandbag_mat("V9_PeelFgBags", tint=(0.68, 0.56, 0.42), haze_col=haze, haze_amt=0.14)
    dark_w = v6.make_hazed_matte("V9_PeelWood", (0.26, 0.16, 0.10), 0.88, haze, 10, 48, 0.34)

    terrain = v8.make_cratered_battlefield_terrain(
        "V9_PeelCraterMud", mat=mud_mat, size_x=64.0, size_y=56.0, center=(0.0, 12.0), nx=96, ny=84,
        flat_zone_xy=(-1.8, 1.8, -0.4, 2.2),
        craters=[(0.6, -1.2, 2.4, 0.34), (-3.8, 6.2, 3.2, 0.56), (4.5, 7.5, 3.6, 0.62)],
        ridge_y=18.0, ridge_amp=1.35, seed=1918
    )
    fg_bags = v6.make_highpoly_sandbag_wall("V9_PeelFgBags", loc=(-1.05, -2.15, -0.04), cols_range=range(-2, 2), rows_count=2,
                                            bag_mat=bag_mat, step_x=0.52, step_z=0.18, yaw_base=-0.38, jitter_seed=1918, subsurf_lvl=2)
    v9env.make_v9_dense_wire_field("V9_PeelWire", y_rows=[7.2, 9.6, 13.5], x_range=(-16.0, 16.0), base_z=0.02, haze_col=haze, seed=1918)
    v9env.make_v9_connected_telegraph_line("V9_PeelCC0Tele", pts_xyz=[(-14, 16.2, 0.2), (-4, 16.6, 0.24), (6, 16.4, 0.22), (16, 16.0, 0.2)], height=4.0, darken_mult=0.55)
    v9env.make_v9_european_horizon_village("V9_PeelEuroVillage", loc=(-7.5, 42.0, 0.72), rot_z_deg=8.0, scale=0.68, include_church=True, haze_col=haze)
    v9env.make_v9_farmland_horizon_band("V9_PeelFarmlandHorizon", y_start=38.0, y_end=240.0, x_half=220.0, z_base=0.65, z_rise=5.6, side=1, haze_col=haze)

    # 4-Panel Peeling Armor Tree (`f1535` peak open reveal!) -> closes at `f1635` as camera dives underground into timber tunnel!
    pt = v6.make_v6_peel_armor_tree("V9_HeroPeelTree", bark_mat=bark_mat, loc=(0.0, 0.8, 0.0), height=4.70)
    # Upgrade exposed inner armor cylinder from bright chrome cone to authentic MATTE DARK GUNMETAL ARMORED STEEL TUBE (`REF f1535`!)
    dark_armor_m = v6.a.make_metal_mat("V9_PeelMatteGunmetal", (0.14, 0.16, 0.20), 0.72, 0.44)
    for ch_o in list(pt["root"].children):
        if ch_o.type == 'MESH' and ch_o.data:
            if "Cone" in ch_o.name and abs(ch_o.location.z - 0.34) < 0.12:
                bpy.data.objects.remove(ch_o, do_unlink=True)
            elif ch_o.data.materials and "ArmorSteel" in ch_o.data.materials[0].name:
                ch_o.data.materials[0] = dark_armor_m
    cap = pt["cap"]; cap_z0 = cap.location.z
    # Upgrade blunt crown cap with 5 gnarled splintered branch stubs + dark hollow underside + 2 thin steel hydraulic lift rods (`REF f1535`!)
    hollow_cap_m = v6.a.make_matte_mat("V9_CapHollowDark", (0.04, 0.025, 0.018), (0.01, 0.008, 0.006), rough=0.95)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.39, depth=0.10, location=(0.0, 0.0, -0.18))
    ch_d = bpy.context.active_object; ch_d.parent = cap; ch_d.data.materials.append(hollow_cap_m)
    for bi in range(5):
        ang = bi * (math.tau / 5.0) + 0.25
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.14, radius2=0.045, depth=0.68,
                                        location=(0.34 * math.cos(ang), 0.34 * math.sin(ang), 0.42))
        br_o = bpy.context.active_object; br_o.parent = cap
        br_o.rotation_euler = Euler((0.46 * math.sin(ang), -0.46 * math.cos(ang), ang), 'XYZ')
        br_o.data.materials.append(bark_mat)
    # Two thin dark-steel hydraulic lifting rods extending from top of inner armor cylinder into lifted crown!
    for rx_r in (-0.11, 0.11):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.014, depth=1.55, location=(rx_r, 0.0, -0.82))
        rd_o = bpy.context.active_object; rd_o.parent = cap; rd_o.data.materials.append(dark_armor_m)

    v6.key_loc(cap, 1505, (0, 0, cap_z0)); v6.key_rot(cap, 1505, (0.0, 0.0, 0.0))
    v6.key_loc(cap, 1532, (0, 0, cap_z0 + 1.25)); v6.key_rot(cap, 1532, (0.10, -0.16, 0.04))
    v6.key_loc(cap, 1605, (0, 0, cap_z0 + 1.25)); v6.key_rot(cap, 1605, (0.10, -0.16, 0.04))
    v6.key_loc(cap, 1638, (0, 0, cap_z0)); v6.key_rot(cap, 1638, (0.0, 0.0, 0.0))
    for po, ang_mid in pt["panels"]:
        dx, dy = 0.72 * math.cos(ang_mid), 0.72 * math.sin(ang_mid)
        v6.key_loc(po, 1505, (0, 0, 0)); v6.key_loc(po, 1532, (dx, dy, 0))
        v6.key_loc(po, 1605, (dx, dy, 0)); v6.key_loc(po, 1638, (0, 0, 0))

    # UNDERGROUND EARTH-CUTAWAY TIMBER TUNNEL + ORGANIC SCULPTED SOIL & ROOTS + WALKING BRITISH SOLDIER (`f1605..f1739`, exact `f1650/f1695` REF!)
    tun_grp = bpy.data.objects.new("V9_UndergroundTunnelGrp", None); bpy.context.collection.objects.link(tun_grp)
    earth_top_m = _make_cutaway_earth_mat("V9_TunEarthTop", (0.14, 0.058, 0.026), (0.055, 0.022, 0.010), strata_scale=2.8, bump_str=0.48)
    earth_sub_m = _make_cutaway_earth_mat("V9_TunEarthSub", (0.38, 0.165, 0.095), (0.24, 0.105, 0.062), strata_scale=1.8, bump_str=0.42)
    root_bark_m = v6.a.make_matte_mat("V9_TunTreeRoots", (0.24, 0.14, 0.07), (0.09, 0.05, 0.025), rough=0.86)
    pebble_m    = v6.a.make_matte_mat("V9_TunPebble", (0.58, 0.48, 0.36), (0.26, 0.20, 0.14), rough=0.86)
    tun_wood_m  = v6.make_pbr_planks_mat("V9_TunTimber", tint=(0.44, 0.25, 0.10))
    tun_dark_m  = v6.a.make_matte_mat("V9_TunDarkBeam", (0.18, 0.10, 0.05), (0.07, 0.04, 0.02), rough=0.88)

    # Rich textured earth cutaway panels surrounding tunnel mouth + SCULPTED WAVY ORGANIC MUD TOP-LIP (`ZERO flat rectangle!`)
    for ename, eloc, esc, emat in [
        ("V9_CutEarthL", (-4.8, 0.35, -1.85), (8.6, 0.65, 3.85), earth_top_m),
        ("V9_CutEarthBot", (1.2, 0.32, -3.65), (14.5, 0.65, 3.00), earth_sub_m),
        ("V9_CutEarthR", (7.4, 0.35, -1.85), (6.0, 0.65, 3.85), earth_top_m),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=eloc)
        eo = bpy.context.active_object; eo.name = ename; eo.parent = tun_grp; eo.scale = esc; eo.data.materials.append(emat)

    # Organic sculpted undulating upper earth cutaway slab (`x=-6.0..8.5`, wavy mud lip + root hillock around tree at `x=0`!)
    bm_lip = bmesh.new()
    nx_l, ny_l = 48, 8
    lip_top, lip_bot = [], []
    for ix in range(nx_l + 1):
        u = ix / float(nx_l)
        vx = -6.0 + 14.5 * u
        # Organic mud hillock mounding gently under the Fake Tree (`x=0`) + natural crater dips (`REF f1650/f1695`!)
        mound = 0.26 * math.exp(-((vx - 0.0) / 0.95) ** 2)
        wave  = 0.08 * math.sin(vx * 1.35) + 0.05 * math.cos(vx * 2.8)
        z_t = 0.02 + mound + wave
        z_b = -0.34 - 0.06 * math.sin(vx * 1.9 + 0.6)
        vy_f = -0.18 + 0.04 * math.sin(vx * 2.2)
        lip_top.append((bm_lip.verts.new((vx, vy_f, z_t)), bm_lip.verts.new((vx, 1.55, z_t + 0.04))))
        lip_bot.append((bm_lip.verts.new((vx, vy_f, z_b)), bm_lip.verts.new((vx, 1.55, z_b))))
    for ix in range(nx_l):
        bm_lip.faces.new((lip_bot[ix][0], lip_bot[ix + 1][0], lip_top[ix + 1][0], lip_top[ix][0]))  # Front cutaway face
        bm_lip.faces.new((lip_top[ix][0], lip_top[ix + 1][0], lip_top[ix + 1][1], lip_top[ix][1]))  # Top muddy ground lip
    bmesh.ops.recalc_face_normals(bm_lip, faces=bm_lip.faces)
    me_lip = bpy.data.meshes.new("V9_OrganicCutLipM"); bm_lip.to_mesh(me_lip); bm_lip.free()
    for p in me_lip.polygons: p.use_smooth = True
    lip_o = bpy.data.objects.new("V9_CutLipTop", me_lip); bpy.context.collection.objects.link(lip_o)
    lip_o.parent = tun_grp; lip_o.data.materials.append(earth_top_m)

    # 10 Winding 3D Sculpted Tree Roots gripping down from Fake Tree base through soil strata into tunnel ceiling (`REF f1650/f1695`!)
    rng_t = random.Random(1918)
    for ri in range(10):
        ang_r = -2.4 + ri * 0.52
        rx0 = 0.36 * math.cos(ang_r)
        rx1 = rx0 + rng_t.uniform(-0.85, 0.95)
        rx2 = rx1 + rng_t.uniform(-0.45, 0.55)
        cd_rt = bpy.data.curves.new(f"V9_TunRoot_{ri}C", 'CURVE'); cd_rt.dimensions = '3D'
        cd_rt.bevel_depth = 0.042 if ri % 2 == 0 else 0.026; cd_rt.bevel_resolution = 4
        sp_rt = cd_rt.splines.new('NURBS'); sp_rt.points.add(2); sp_rt.use_endpoint_u = True; sp_rt.order_u = 3
        sp_rt.points[0].co = (rx0, 0.25, 0.16, 1.0)
        sp_rt.points[1].co = (rx1, -0.14, -0.22 - rng_t.uniform(0.05, 0.25), 1.0)
        sp_rt.points[2].co = (rx2, -0.16, -0.52 - rng_t.uniform(0.10, 0.45), 1.0)
        sp_rt.points[0].radius = 1.4; sp_rt.points[1].radius = 0.85; sp_rt.points[2].radius = 0.25
        ro = bpy.data.objects.new(f"V9_TunRoot_{ri}", cd_rt); bpy.context.collection.objects.link(ro)
        ro.parent = tun_grp; ro.data.materials.append(root_bark_m)

    # 22 Embedded 3D Stones/Pebbles across cutaway soil strata + CC0 Military Crates inside cozy tunnel!
    for pi in range(22):
        px = rng_t.uniform(-3.6, 5.2)
        pz = rng_t.choice([rng_t.uniform(-3.2, -2.25), rng_t.uniform(-0.30, -0.04)])
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rng_t.uniform(0.045, 0.12), location=(px, -0.12, pz))
        pb = bpy.context.active_object; pb.parent = tun_grp; pb.scale = (1.35, 0.55, 0.72); pb.data.materials.append(pebble_m)
    for aid, nm, lp, rz, th in [
        ("wooden_military_crate", "V9_TunCrate1", (3.45, 1.18, -2.08), -14, 0.44),
        ("ammo_box",              "V9_TunAmmo1",  (2.85, 1.24, -2.08),  22, 0.30),
        ("wooden_military_crate", "V9_TunCrate2", (-0.18, 1.26, -2.08), 10, 0.38),
    ]:
        pr = v7.load_v7_asset(aid, nm, loc=lp, rot_deg=(0, 0, rz), target_height=th, darken_mult=0.68)
        if pr: pr.parent = tun_grp

    # Warm-lit timber tunnel chamber (`x = -0.55..4.4`, `y = 0.25..1.55`, `z = -2.18..-0.35`) + wooden duckboard floor + vertical ladder!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(1.9, 1.52, -1.26))
    tbk = bpy.context.active_object; tbk.parent = tun_grp; tbk.scale = (5.0, 0.12, 1.95); tbk.data.materials.append(tun_wood_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(1.9, 0.90, -0.35))
    tce = bpy.context.active_object; tce.parent = tun_grp; tce.scale = (5.0, 1.35, 0.12); tce.data.materials.append(tun_dark_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.55, 0.90, -1.26))
    tlw = bpy.context.active_object; tlw.parent = tun_grp; tlw.scale = (0.14, 1.35, 1.95); tlw.data.materials.append(tun_wood_m)
    # Slatted wooden tunnel duckboard floor (`z = -2.14`) + vertical timber shoring posts every 0.85m!
    dk_tun = v6.make_slatted_duckboard("V9_TunDuckFloor", loc=(1.9, 0.86, -2.14), rot_z_deg=0, length=4.8, width=1.15, num_slats=22, wood_mat=tun_wood_m)
    dk_tun.parent = tun_grp
    for px in (-0.42, 0.48, 1.35, 2.22, 3.10, 3.95):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, 0.36, -1.26))
        po = bpy.context.active_object; po.parent = tun_grp; po.scale = (0.12, 0.14, 1.84); po.data.materials.append(tun_dark_m)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, 1.44, -1.26))
        po2 = bpy.context.active_object; po2.parent = tun_grp; po2.scale = (0.12, 0.14, 1.84); po2.data.materials.append(tun_dark_m)
    # Vertical steel access ladder climbing straight up into the hollow fake tree base (`x = 0.0, y = 0.82, z = -2.08..0.05`)!
    lad_m = v6.a.make_metal_mat("V9_TunLadder", (0.24, 0.26, 0.30), 0.80, 0.38)
    for lx in (-0.22, 0.22):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.022, depth=2.18, location=(lx, 0.82, -1.04))
        lr = bpy.context.active_object; lr.parent = tun_grp; lr.data.materials.append(lad_m)
    for rz in range(7):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.015, depth=0.44, location=(0.0, 0.82, -1.96 + rz * 0.28))
        rg = bpy.context.active_object; rg.parent = tun_grp; rg.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ'); rg.data.materials.append(lad_m)

    # Physical hanging brass oil lanterns + balanced warm amber glow (78W -> cozy glow WITHOUT blowing out soldier's white face!)
    glow_m = v6.a.make_emis_mat("V9_TunLanternGlass", (1.0, 0.72, 0.26), strength=14.0)
    for l_idx, lx in enumerate((0.85, 2.55)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.055, depth=0.14, location=(lx, 1.05, -0.52))
        lg = bpy.context.active_object; lg.name = f"V9_TunLamp_{l_idx}"; lg.parent = tun_grp; lg.data.materials.append(glow_m)
    t_l1 = v6.add_point_light("V9_TunnelLantern1", (0.85, 1.05, -0.66), energy=0.0, col_rgb=(1.0, 0.62, 0.18), radius=0.22)
    t_l2 = v6.add_point_light("V9_TunnelLantern2", (2.55, 1.05, -0.66), energy=0.0, col_rgb=(1.0, 0.62, 0.18), radius=0.22)
    for fi, en in [(F_START, 0.0), (1590, 0.0), (1615, 118.0), (F_END, 118.0)]:
        t_l1.data.energy = en; t_l1.data.keyframe_insert("energy", frame=fi)
        t_l2.data.energy = en * 0.85; t_l2.data.keyframe_insert("energy", frame=fi)
    v6.key_vis_tree(tun_grp, F_START, False); v6.key_vis_tree(tun_grp, 1590, True)

    # V9DynamicRig BRITISH SOLDIER ACTIVELY WALKING LEFTWARD THROUGH THE UNDERGROUND TUNNEL (`f1625..f1720`, crisp visible face!)
    crawler = v9.build_v9_char(
        "V9_TunnelBritishWalker", loc=(3.05, 0.88, -2.08), uniform_png="uni_british.png",
        face_png="face_smug_grin_v9.png", helmet_style="brodie", scale=0.78, rot_z=math.radians(22.0),
        ambient_floor=(0.20, 0.16, 0.12), rim_col=(1.0, 0.72, 0.30), rim_str=0.12, show_legs=True,
    )
    _mute_british_khaki(crawler, sat=0.58, val=0.72)
    v6.key_vis_tree(crawler["root"], F_START, False); v6.key_vis_tree(crawler["root"], 1595, True)
    for f in range(F_START, F_END + 1):
        wu = v9.interp_track(f, [(F_START, 0.0, "hold"), (1625, 0.0, "linear"), (1725, 1.0, "hold"), (F_END, 1.0)])
        wx = 3.05 - 2.45 * wu   # Walks smoothly right-to-left: `f1650 (x=2.44)` -> `f1695 (x=1.34)` -> ladder (`x=0.60`)!
        wc = v9.eval_walk_cycle((f - 1625) * 0.34, stride_x=0.18, lift_z=0.11, bounce_z=0.030, forward_sign=-1.0)
        v9.set_v9_pose(crawler, f, root_loc=(wx, 0.88, -2.08), expected_ground_z=-2.08, **wc)

    # Hide foreground surface mud lip & sandbags smoothly during cutaway (`f1605+`) so tunnel cross-section is 100% unobstructed!
    v6.key_vis_tree(fg_bags, F_START, True); v6.key_vis_tree(fg_bags, 1605, False)
    # Shift terrain slightly back during cutaway (`y >= 0.25`) so front earth cross-section reveals tunnel cleanly!
    for f in (F_START, 1595, 1612, F_END):
        ty = 0.0 if f <= 1595 else 14.5
        v6.key_loc(terrain, f, (0.0, ty, 0.0))

    smart_cam = sd.SmartRicksCamera("Cam_Act6A_V9", f_start=F_START, f_end=F_END)
    smart_cam.add_segment(1495, 1535, (-0.10, -4.60, 1.85), (-0.12, -5.75, 2.02), (0.0, 0.8, 2.15), (0.0, 0.8, 2.58), 31.0, 28.5, curve="smootherstep")
    smart_cam.add_segment(1535, 1605, (-0.12, -5.75, 2.02), (0.45, -5.95, 1.40),  (0.0, 0.8, 2.58), (0.45, 0.8, 1.25), 28.5, 29.0, curve="ease_in_out")
    smart_cam.add_segment(1605, 1655, (0.45, -5.95, 1.40),  (1.25, -5.85, 0.65),  (0.45, 0.8, 1.25), (1.15, 0.8, -0.45), 29.0, 29.5, curve="smootherstep")
    smart_cam.add_segment(1655, 1715, (1.25, -5.85, 0.65),  (0.95, -5.55, 0.45),  (1.15, 0.8, -0.45),(0.85, 0.8, -0.62), 29.5, 30.5, curve="linear")
    smart_cam.add_segment(1715, 1739, (0.95, -5.55, 0.45),  (0.05, -4.45, 1.45),  (0.85, 0.8, -0.62),(0.0, 0.8, 1.45),  30.5, 31.5, curve="smootherstep")
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)
    v9.audit_v9_animation_integrity([crawler], label="Act6A_TunnelWalker")
    return sc


def _remove_hierarchy(prefix):
    """Recursively delete any legacy character root AND ALL its child meshes (including helmets/spikes!) so zero orphans remain."""
    to_del = set()
    def _collect(o):
        if o in to_del:
            return
        to_del.add(o)
        for c in list(o.children):
            _collect(c)
    for o in list(bpy.data.objects):
        if prefix in o.name:
            _collect(o)
    for o in to_del:
        if o.name in bpy.data.objects:
            bpy.data.objects.remove(o, do_unlink=True)


# ==================== 6B: CRAMPED HOLLOW STEEL SEAT (`f1790`) ====================

def build_act6b_v9(w=540, h=960, samples=24, motion_blur=False):
    sc = a6_v8.build_act6b_inside_seat(w=w, h=h, samples=samples, motion_blur=motion_blur)
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)
    # Cleanly remove static V7 spotter + all descendants AND remove the two protruding silver rods above the bronze hatch cap!
    _remove_hierarchy("V84_TreeSpotter")
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and abs(o.location.z - 2.86) < 0.08 and abs(o.location.y - 0.34) < 0.08:
            bpy.data.objects.remove(o, do_unlink=True)
    # Recalibrate hollow steel tube (`V84_SteelWall`) to authentic COOL SLATE-BLUE RIVETED IRON + cool sky light (`REF f1755/f1845`!)
    cool_steel = v6.a.make_metal_mat("V10_CoolArmorTube", (0.28, 0.34, 0.44), 0.68, 0.36)
    dark_hatch = v6.a.make_metal_mat("V10_DarkSteelHatch", (0.18, 0.20, 0.25), 0.78, 0.34)
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.data and o.data.materials:
            if any(k in o.name for k in ("V84_SteelWall", "SteelTube", "InnerWall", "Shell", "Tube")):
                o.data.materials[0] = cool_steel
            elif "BronzeHatchCap" in o.name:
                o.data.materials[0] = dark_hatch
        elif o.type == 'LIGHT' and o.data.type == 'POINT':
            o.data.color = (0.76, 0.86, 1.0)
            o.data.energy *= 0.58
    # Reposition CC0 `V84_PeepBinos` cleanly right in front of the Spotter's face (`x=-0.16`) so BOTH hands & eyes lock flush onto eyepieces (`REF f1845`!)
    if "V84_PeepBinos" in bpy.data.objects:
        bp_o = bpy.data.objects["V84_PeepBinos"]
        bp_o.location = Vector((-0.24, -0.14, 1.56))
    # Add bolted steel ladder rungs along the inner left cylinder wall right underneath the Spotter's boots (`f1755` exact!)
    rung_m = v6.a.make_metal_mat("V9_LadderRungSteel", (0.18, 0.20, 0.24), 0.85, 0.36)
    for rz in (0.18, 0.46, 0.74):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.018, depth=0.38, location=(-0.48, -0.22, rz))
        rg = bpy.context.active_object; rg.name = f"V9_LadderRung_{int(rz*100)}"
        rg.rotation_euler = Euler((0.0, math.pi / 2, 0.15), 'XYZ'); rg.data.materials.append(rung_m)
        for bx in (-0.66, -0.30):
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.014, depth=0.18, location=(bx, -0.14, rz))
            br = bpy.context.active_object; br.rotation_euler = Euler((math.pi / 2, 0.0, 0.0), 'XYZ'); br.data.materials.append(rung_m)

    spot = v9.build_v9_char(
        "V9_TreeSpotter", loc=(0.18, -0.06, -0.06), uniform_png="uni_british.png",
        face_png="face_shut_sweat_teeth.png", helmet_style="none", scale=1.02,
        ambient_floor=(0.24, 0.22, 0.22), rim_col=(0.88, 0.92, 1.0), rim_str=0.14,
        extra_faces=["face_shut_sweat_teeth.png", "face_worried_sweat.png", "face_officer_deadpan.png", "face_sly_side_smirk.png", "face_deadpan_blink.png"],
    )
    _mute_british_khaki(spot, sat=0.62, val=0.84)
    # Exact 4-beat Ricks Clips Spotter arc (`REF_FULL_07`: f1755 strained clench+sweat -> f1785 tired side-eye -> f1815 deadpan -> f1845 smug grin!)
    v9.schedule_faces_with_blinks(
        spot,
        [(1740, "face_shut_sweat_teeth.png"), (1770, "face_worried_sweat.png"), (1800, "face_officer_deadpan.png"), (1825, "face_sly_side_smirk.png")],
        blink_frames=(1794, 1821), default_blink="face_deadpan_blink.png",
    )
    for f in range(1740, 1859):
        sigh = 0.022 * math.sin((f - 1740) * 0.14)
        v9.set_v9_pose(
            spot, f,
            hip_offset=(0.0, 0.0, sigh),
            hip_rot=(0.0, 0.05 + 0.02 * math.sin(f * 0.14), 0.0),
            head_rot=(0.02 * math.sin(f * 0.14), 0.04, -0.08),
            hand_l_world=Vector((-0.24, -0.18, 1.56)),   # Left hand firmly gripping binocular left barrel!
            hand_r_world=Vector((-0.18, -0.10, 1.53)),   # Right hand firmly gripping binocular right barrel!
            elbow_pole_l=Vector((-0.85, -0.45, -0.55)),
            elbow_pole_r=Vector((-0.25, -0.65, -0.65)),
            foot_l_local=(-0.56, -0.16, 0.54),           # Left boot planted on bolted steel ladder rung (`z=0.46`)!
            foot_r_local=(-0.50, -0.16, 0.26),           # Right boot planted on lower ladder rung (`z=0.18`)!
            knee_pole_l=Vector((-0.65, -0.55, 0.72)),
            knee_pole_r=Vector((-0.45, -0.55, 0.62)),
            leg_seg_len=0.46,
            expected_ground_z=0.10,
        )
    # Upgrade Act 6B camera so `f1845` frames Spotter's smug face + binoculars cleanly right in front of his eyes (`REF f1845`!)
    if "Cam_Act6B" in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects["Cam_Act6B"], do_unlink=True)
    smart_cam = sd.SmartRicksCamera("Cam_Act6B_V9", f_start=1740, f_end=1858)
    smart_cam.add_segment(1740, 1805, (0.04, -3.72, 1.38), (0.02, -3.28, 1.44), (0.0, 0.05, 1.38), (0.02, 0.05, 1.45), 30.0, 31.5, curve="ease_in_out")
    smart_cam.add_segment(1805, 1858, (0.02, -3.28, 1.44), (-0.02, -2.28, 1.52),(0.02, 0.05, 1.45), (0.02, 0.0, 1.52), 31.5, 38.0, curve="smootherstep")
    smart_cam.bake(sc, motion_blur=motion_blur, shutter=0.16)
    v9.audit_v9_animation_integrity([spot], label="Act6B_TunnelSeat")
    return sc


# ==================== 6C: 360-DEGREE COHESIVE WWI WORLD & UNBROKEN 140-FRAME FPV DRONE ORBIT (`f1859..f1999`) ====================

def _eval_catmull_rom_track(f, keyframes):
    """Smooth C1-continuous Catmull-Rom cubic spline evaluator for fluid Ricks Clips FPV drone flight (ZERO jerky stops or hard cuts!).
    `keyframes`: list of `(frame, Vector_or_float)` sorted by frame."""
    if f <= keyframes[0][0]:
        return keyframes[0][1]
    if f >= keyframes[-1][0]:
        return keyframes[-1][1]
    idx = 0
    for i in range(len(keyframes) - 1):
        if keyframes[i][0] <= f <= keyframes[i + 1][0]:
            idx = i
            break
    f1, p1 = keyframes[idx]
    f2, p2 = keyframes[idx + 1]
    p0 = keyframes[max(0, idx - 1)][1]
    p3 = keyframes[min(len(keyframes) - 1, idx + 2)][1]
    t = (f - f1) / max(1e-6, float(f2 - f1))
    t2 = t * t; t3 = t2 * t
    return 0.5 * ((2.0 * p1) + (-p0 + p2) * t + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2 + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3)


def _build_act6c_360_mud_terrain(mat, name="V9_Act6C360Field"):
    """360-degree cohesive 120m x 100m displaced muddy WWI battlefield (`150x130` mesh) spanning BOTH North No Man's Land
    AND South German Rear Staging Yard, with:
    - Real sculpted curved muddy wagon/cannon wheel-rut tracks in staging yard (`REF f1902/f1962`!)
    - Subtle natural mud rainwater puddles (`puddle_z=-0.105` -> realistic muddy reflections, ZERO oversized icy cyan pools!)
    - Seamless transition at `y = ±44m` into `make_v9_farmland_horizon_band` golden-green countryside!"""
    bm = bmesh.new()
    nx, ny = 150, 130
    x0, x1 = -62.0, 62.0
    y0, y1 = -46.0, 48.0

    # Natural subtle mud puddles & No Man's Land shell craters
    puddles = [
        (-4.2, -7.8, 1.8, 0.125), (3.8, -8.5, 2.0, 0.128), (-2.8, -4.4, 1.4, 0.118),
        (5.5, 9.5, 3.0, 0.24), (-6.8, 11.5, 3.4, 0.36), (1.2, 14.5, 2.8, 0.28),
        (-12.0, 15.0, 3.6, 0.42), (10.5, 16.5, 3.8, 0.44), (-2.5, -18.0, 3.2, 0.32),
        (8.5, -19.5, 3.5, 0.35),
    ]
    verts_grid = []
    for iy in range(ny + 1):
        vy = y0 + (y1 - y0) * (iy / float(ny))
        row = []
        for ix in range(nx + 1):
            vx = x0 + (x1 - x0) * (ix / float(nx))
            z = 0.0
            in_yard = (-7.5 <= vx <= 8.5 and -11.5 <= vy <= 1.6)
            und = (0.045 * math.sin(vx * 0.26 + vy * 0.18) + 0.03 * math.cos(vx * 0.41 - vy * 0.29))
            z += und * (0.20 if in_yard else 1.0)

            # Curved double muddy wheel-rut tracks sweeping across the German staging yard (`REF f1902/f1962`!)
            for cx, cy, rr in [(-1.8, -6.2, 4.4), (-1.8, -6.2, 5.5), (1.8, -4.8, 5.2), (1.8, -4.8, 6.3)]:
                d_arc = abs(math.hypot(vx - cx, vy - cy) - rr)
                if d_arc < 0.22 and -12.0 <= vy <= 1.2:
                    z -= 0.030 * (1.0 - d_arc / 0.22) ** 2

            for px, py, pr, pd in puddles:
                d = math.hypot(vx - px, vy - py)
                if d < pr:
                    u = d / pr
                    if pd > 0.20:
                        z += -pd * (1.0 - u * u) ** 1.6 + pd * 0.16 * math.exp(-((u - 0.88) / 0.14) ** 2)
                    else:
                        z -= pd * (1.0 - u * u) ** 1.8

            # Gentle ground lift near `y = ±44m` so mud battlefield blends seamlessly into the rolling French farmland horizon!
            ay = abs(vy)
            if ay > 24.0:
                hy = min(1.0, (ay - 24.0) / 22.0)
                z += 0.68 * (hy ** 1.4) + 0.15 * hy * math.sin(vx * 0.12)

            # Keep character walkways strictly flush so zero boots ever sink!
            if (-4.5 <= vx <= 6.5 and -9.8 <= vy <= -4.4) or (-1.6 <= vx <= 1.6 and -1.0 <= vy <= 1.0):
                z = max(-0.015, min(0.015, z))
            row.append(bm.verts.new((vx, vy, z)))
        verts_grid.append(row)

    for iy in range(ny):
        for ix in range(nx):
            bm.faces.new((verts_grid[iy][ix], verts_grid[iy][ix + 1], verts_grid[iy + 1][ix + 1], verts_grid[iy + 1][ix]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"{name}_Mesh"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    obj = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def _make_real_cc0_trench_ladder(name="V9_CC0TrenchLadder"):
    """Real 16,315-vert Poly Haven CC0 `ladder_sectioned_01` extended cleanly to a 3.3m wooden WWI trench assault ladder,
    centered EXACTLY at `(0,0,0)` along local X and rolled cleanly around its own rail (`44°`) so BOTH hands grip dead-on!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    roll_piv = bpy.data.objects.new(f"{name}_RollPiv", None); bpy.context.collection.objects.link(roll_piv)
    roll_piv.parent = root
    roll_piv.rotation_euler = Euler((math.radians(44.0), 0.0, 0.0), 'XYZ')
    lad_imp = v7.load_v7_asset("ladder_sectioned_01", f"{name}_Imp", loc=(0, 0, 0), rot_deg=(0, 0, 0), target_height=1.95, darken_mult=0.56)
    if lad_imp is None:
        return root
    off_p = lad_imp.children[0] if lad_imp.children else lad_imp
    for o in list(off_p.children):
        for sub in ([o] + list(o.children)):
            if "ribbon" in sub.name.lower() or "section_03" in sub.name.lower():
                bpy.data.objects.remove(sub, do_unlink=True)
            elif "section_02" in sub.name.lower():
                sub.location.z += 1.55
                sub.location.x -= 0.02
    lad_imp.parent = roll_piv
    lad_imp.rotation_euler = Euler((0.0, math.radians(90.0), 0.0), 'XYZ')
    lad_imp.location = Vector((-1.65, 0.0, 0.0))
    return root


def _make_corrugated_german_trench(name, bag_mat, corrug_m, wood_m, dugout_earth_m):
    """Authentic WWI Double-Parapet Corrugated-Iron Revetted Trench (`REF f1872..f1896` & `f1962..f1998`!):
    - Sweeping front & rear weathered sandbag walls framing a real 1.25m wide corrugated-iron trench corridor
    - Dark wooden floor duckboards inside trench + angled bend corner (`f1890`)
    - Corrugated-iron vaulted dugout tunnel entrance tucked under sculpted brown-terracotta earth berm (`x=+2.4, y=+3.5`)!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)

    # Rear parapet facing staging yard (`y ~ +1.85m`) & Front parapet facing No Man's Land (`y ~ +3.35m`), sweeping smoothly across X!
    p_rear = v6.make_curved_sandbag_arc(f"{name}_RearBags", center=(0.4, -10.8, 0.0), radius=12.6,
                                        ang_start_deg=48.0, ang_end_deg=132.0, rows_count=5, bags_per_row=32,
                                        bag_mat=bag_mat, step_z=0.178, jitter_seed=1918)
    p_rear.parent = root
    p_curb = v6.make_curved_sandbag_arc(f"{name}_CurbBags", center=(0.4, -10.8, 0.0), radius=11.8,
                                        ang_start_deg=54.0, ang_end_deg=126.0, rows_count=2, bags_per_row=26,
                                        bag_mat=bag_mat, step_z=0.168, jitter_seed=1954)
    p_curb.parent = root
    p_front = v6.make_curved_sandbag_arc(f"{name}_FrontBags", center=(0.4, -10.8, 0.0), radius=14.1,
                                         ang_start_deg=46.0, ang_end_deg=134.0, rows_count=4, bags_per_row=34,
                                         bag_mat=bag_mat, step_z=0.180, jitter_seed=1916)
    p_front.parent = root

    # Vertical corrugated-iron revetment sheets & timber revetment posts lining the inner trench channel (`REF f1884/f1896`!)
    for idx in range(-9, 10):
        ang = math.radians(90.0 + idx * 4.2)
        for rad, off_z in [(12.95, 0.42), (13.75, 0.42)]:
            tx = 0.4 + rad * math.cos(ang); ty = -10.8 + rad * math.sin(ang)
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(tx, ty, off_z))
            sh = bpy.context.active_object; sh.parent = root
            sh.scale = (0.96, 0.08, 0.88); sh.rotation_euler = Euler((0, 0, ang - math.pi / 2), 'XYZ')
            sh.data.materials.append(corrug_m)
        # Slatted trench floor timber plank inside corridor (`r = 13.35`)
        fx = 0.4 + 13.35 * math.cos(ang); fy = -10.8 + 13.35 * math.sin(ang)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(fx, fy, 0.03))
        fl = bpy.context.active_object; fl.parent = root
        fl.scale = (1.02, 0.78, 0.06); fl.rotation_euler = Euler((0, 0, ang - math.pi / 2), 'XYZ')
        fl.data.materials.append(wood_m)

    # Vaulted Corrugated-Iron Dugout Entrance tucked under sculpted brown-terracotta earth mound (`x = +2.3, y = +3.9`)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=1.08, depth=2.8, location=(2.3, 3.85, 0.08))
    dug_iron = bpy.context.active_object; dug_iron.parent = root
    dug_iron.rotation_euler = Euler((math.pi / 2, 0, -0.16), 'XYZ')
    dug_iron.scale = (1.15, 0.85, 1.0); dug_iron.data.materials.append(corrug_m)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=18, radius=1.0, location=(2.3, 4.15, 0.05))
    dug_berm = bpy.context.active_object; dug_berm.name = "V9_EarthyDugoutBerm"; dug_berm.parent = root
    dug_berm.scale = (2.45, 1.80, 0.98)
    sub_b = dug_berm.modifiers.new("Sub", 'SUBSURF'); sub_b.levels = 2; sub_b.render_levels = 2
    for p in dug_berm.data.polygons: p.use_smooth = True
    dug_berm.data.materials.append(dugout_earth_m)
    return root


def build_act6c_v9(w=540, h=960, samples=24, motion_blur=False):
    """Act 6C V9++ TRUE 360° COHESIVE WORLD & UNBROKEN 140-FRAME FPV DRONE FLY-THROUGH + 180° ORBIT (`f1859..f1999`):
    Matches Ricks Clips `REF_CAM_ACT6C_MOTION.jpg` frame-by-frame:
      - `f1859..f1896`: Launches from Fake Tree across No Man's Land -> vaults over Corrugated-Iron German Trench!
      - `f1897..f1928`: Swoops low into German Staging Yard past 2-Man Ladder Squad (CC0 16k-vert `ladder_sectioned_01`)!
      - `f1929..f1956`: Banks smoothly around 3-Man Cannon Squad + 14-Spoke Dark Gunmetal WWI Field Gun!
      - `f1957..f1974`: Whips 180° NORTH across curved wheel tracks & glowing CC0 `barrel_stove` brazier onto Solo General!
      - `f1975..f1999`: General simmers akimbo -> erupts shaking left fist + 4 crisp inked ear-steam clouds against
        detailed distant red-tile European farmhouse village, church spire ruin, connected CC0 telegraph wires & golden-green horizon!"""
    F_START, F_END = 1859, 1999
    sc = v6.reset_v6_scene(w=w, h=h, samples=samples, persistent=False, adaptive_thr=0.016)
    sc.frame_start = F_START; sc.frame_end = F_END
    _setup_cycles_safe(sc, samples=samples, adaptive_thr=0.016, motion_blur=motion_blur)

    # 1. GOLDEN-HOUR SUNSET SKY + LOW SIDE-BACKLIGHT SUN (`14.5°` elevation from West -> LONG CRISP SHADOWS IN ALL 360°!)
    v6.setup_v6_world("golden_sunset", glossy_reflects_sky=True)
    v6.add_sun("V9_Act6CLowSun", rot_deg=(75.5, 4.0, -76.0), energy=6.8, col_rgb=(1.0, 0.78, 0.44), angle_deg=1.6)

    haze_sun = (0.94, 0.84, 0.70)
    # Rich reddish-brown wet mud (`puddle_z=-0.105` -> realistic small muddy pools, ZERO giant icy blue lake cutouts!)
    mud_mat = v9env.make_v9_wet_clay_puddle_mat(
        "V9_Act6C360Mud", puddle_z=-0.105,
        dry_col=(0.30, 0.145, 0.082), wet_col=(0.14, 0.072, 0.044),
        water_col=(0.07, 0.085, 0.12), haze_col=haze_sun, haze_start=20.0, haze_end=88.0, haze_amt=0.40
    )
    bag_mat = v6.make_pbr_linen_sandbag_mat("V9_Act6CParapetBags", tint=(0.64, 0.52, 0.36), haze_col=haze_sun, haze_amt=0.14)
    bark_mat = v9env.make_v9_crisp_bark_mat("V9_Act6CFakeBark", ridge_col=(0.76, 0.58, 0.36), crevice_col=(0.03, 0.024, 0.024),
                                            haze_col=haze_sun, haze_start=18.0, haze_end=68.0, haze_amt=0.20)
    dugout_earth_m = _make_cutaway_earth_mat("V9_Act6CDugoutMud", (0.34, 0.16, 0.08), (0.18, 0.08, 0.04), strata_scale=2.2, bump_str=0.38)
    corrug_m = v6.a.make_metal_mat("V9_Act6CCorrugIron", (0.20, 0.19, 0.19), 0.72, 0.48)
    dark_wood = v6.make_hazed_matte("V9_Act6CWood", (0.24, 0.15, 0.09), 0.88, haze_sun, 14, 62, 0.34)

    fg_list, mg_list, bg_list = [], [], []

    # 2. 360-DEGREE MUD BATTLEFIELD + INFINITE NORTH & SOUTH GOLDEN-GREEN FRENCH FARMLAND HORIZON BANDS ("có đường chân trời"!)
    terrain = _build_act6c_360_mud_terrain(mud_mat)
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_NorthFarmlandHorizon", y_start=42.0, y_end=260.0, x_half=250.0, z_base=0.62, z_rise=6.4, side=1, haze_col=haze_sun))
    bg_list.append(v9env.make_v9_farmland_horizon_band("V9_SouthFarmlandHorizon", y_start=42.0, y_end=250.0, x_half=250.0, z_base=0.62, z_rise=5.8, side=-1, haze_col=haze_sun))

    # 3. DETAILED NORTH HORIZON (`f1962..f1999`): BARBED WIRE + CONNECTED CC0 TELEGRAPH LINE + EUROPEAN FARMHOUSE VILLAGE + VOLUMETRIC SMOKE!
    mg_list.append(v9env.make_v9_dense_wire_field("V9_NorthWireNear", y_rows=[6.2, 9.2, 12.8], x_range=(-26.0, 26.0), base_z=0.04, haze_col=haze_sun, seed=1918))
    bg_list.append(v9env.make_v9_dense_wire_field("V9_NorthWireFar",  y_rows=[17.5, 22.0], x_range=(-30.0, 30.0), base_z=0.14, haze_col=haze_sun, seed=1919))
    for wx, wy, wr in [(-5.5, 8.2, 14), (4.8, 8.8, -16), (-1.5, 13.8, 8), (8.2, 14.5, -12)]:
        mg_list.append(v8.make_chevaux_de_frise(f"V9_NorthX_{int(wx*10)}", loc=(wx, wy, 0.04), length=2.4, rot_z_deg=wr, wood_mat=dark_wood))

    # Continuous Connected CC0 Telegraph Pole Line (`preset_02` poles + 3 continuous sagging dark catenary telephone wires!)
    north_poles = [(-32, 28, 0.25), (-20, 28.5, 0.28), (-9, 29, 0.30), (2, 29.2, 0.30), (13, 28.8, 0.28), (24, 28.2, 0.26), (35, 27.8, 0.24)]
    bg_list.append(v9env.make_v9_connected_telegraph_line("V9_NorthCC0Telegraph", pts_xyz=north_poles, height=4.6, darken_mult=0.52))

    # Authentic Far-Horizon European Farmhouse Villages ("ngôi nhà xa xa" — delicate distant horizon scale at `y=48..52m`!)
    bg_list.append(v9env.make_v9_european_horizon_village("V9_NorthEuroVillageA", loc=(-7.2, 48.0, 0.85), rot_z_deg=-6.0, scale=0.68, include_church=True, haze_col=haze_sun))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_NorthEuroVillageB", loc=(18.5, 50.0, 0.92), rot_z_deg=12.0, scale=0.60, include_church=False, haze_col=haze_sun))
    # ONE organic billowing conical volumetric smoke plume rising right out of the ruined church spire (`f1962/f1968` — cleanly clear of General's spike in `f1980/f1990`!)
    bg_list.append(v9env.make_v9_diagonal_smoke_plume("V9_NorthChurchSmoke", loc=(1.8, 50.0, 6.4), length=12.5, radius=1.70,
                                                      tilt_deg=-24.0, col_rgb=(0.11, 0.095, 0.095), density=2.8, f_start=F_START, f_end=F_END))

    # 4. DETAILED SOUTH HORIZON (`f1860..f1956`, visible behind Ladder & Cannon Squads as drone flies South!):
    south_poles = [(-26, -26, 0.20), (-14, -26.5, 0.22), (-2, -27, 0.24), (10, -26.5, 0.22), (22, -26, 0.20)]
    bg_list.append(v9env.make_v9_connected_telegraph_line("V9_SouthCC0Telegraph", pts_xyz=south_poles, height=4.5, darken_mult=0.52))
    bg_list.append(v9env.make_v9_european_horizon_village("V9_SouthEuroVillage", loc=(5.2, -49.0, 0.85), rot_z_deg=174.0, scale=0.64, include_church=True, haze_col=haze_sun))
    # ONE lush billowing volumetric smoke plume rising from southern ruined village (`REF f1902..f1950` exact!)
    bg_list.append(v9env.make_v9_diagonal_smoke_plume("V9_SouthRuinSmoke", loc=(-3.5, -50.0, 6.4), length=12.5, radius=1.75,
                                                      tilt_deg=24.0, col_rgb=(0.09, 0.075, 0.08), density=3.1, f_start=F_START, f_end=F_END))
    # Real CC0 Shattered Dead Trees across both North & South No Man's Land!
    for idx, (tx, ty, tz, th, ry) in enumerate([
        (-13.5, 22.0, 0.15, 4.2, 18), (11.5, 25.0, 0.20, 4.4, -24), (-10.5, -22.0, 0.12, 4.0, 32), (14.5, -24.0, 0.15, 4.3, -15),
    ]):
        dt = v7.load_v7_asset("dead_tree_trunk", f"V9_CC0DeadTree_{idx}", loc=(tx, ty, tz), rot_deg=(0, 86, ry), target_max_dim=th, darken_mult=0.58)
        if dt: bg_list.append(dt)

    # Hero Slender Gnarled Fake Tree (`_make_gnarled_hero_tree_v9` w/ 5 jagged top branches) at `(2.9, 21.5, 0.18)`!
    import act1_v9_full as a1_v9
    ft_loc = (2.9, 21.5, 0.18)
    fake_tree = a1_v9._make_gnarled_hero_tree_v9("V9_Act6CFakeTree", bark_mat, loc=ft_loc, height=5.1, mode="intact")
    bg_list.append(fake_tree)
    glint = v6.make_4pt_star_glint("V9_SniperGlintStar", loc=(ft_loc[0] - 0.12, ft_loc[1] - 0.65, ft_loc[2] + 4.20), size=0.58)
    for fi in range(1940, 2000, 10):
        v6.key_scale(glint, fi, 1.0 if ((fi // 10) % 2 == 0) else 0.72)

    # 5. CENTER: AUTHENTIC CORRUGATED-IRON GERMAN TRENCH + DUGOUT + REAL CC0 `barrel_stove` FIRE-BRAZIER & TRENCH PROPS!
    trench = _make_corrugated_german_trench("V9_Act6CGermanTrench", bag_mat, corrug_m, dark_wood, dugout_earth_m)
    fg_list.append(trench)

    bx_c, by_c = -2.25, 0.92
    stove = v7.load_v7_asset("barrel_stove", "V9_CC0BarrelStove", loc=(bx_c, by_c, 0.0), rot_deg=(0, 0, -28), target_height=0.72, darken_mult=0.40)
    if stove: fg_list.append(stove)
    # Vivid layered flickering orange-gold campfire flames inside open barrel stove top (`REF f1963` jewel glow!)
    emb_m = v6.a.make_emis_mat("V9_StoveEmberCore", (1.0, 0.32, 0.02), strength=18.0)
    flm_o = v6.a.make_emis_mat("V9_StoveFlameOuter", (1.0, 0.45, 0.04), strength=16.0)
    flm_i = v6.a.make_emis_mat("V9_StoveFlameInner", (1.0, 0.88, 0.35), strength=24.0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.19, location=(bx_c, by_c, 0.64))
    emb = bpy.context.active_object; emb.scale = (1.0, 1.0, 0.45); emb.visible_shadow = False; emb.data.materials.append(emb_m)
    for fi_t, (dx, dy, dz, sr, sh, fm) in enumerate([
        (0.0, 0.0, 0.80, 0.14, 0.34, flm_i), (-0.07, -0.04, 0.78, 0.11, 0.28, flm_o),
        (0.08, 0.03, 0.77, 0.10, 0.26, flm_o), (0.01, -0.07, 0.76, 0.09, 0.24, flm_o),
    ]):
        bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=sr, radius2=0.012, depth=sh, location=(bx_c + dx, by_c + dy, dz))
        fo = bpy.context.active_object; fo.visible_shadow = False; fo.data.materials.append(fm)
        for p in fo.data.polygons: p.use_smooth = True
        for f_k in range(1950, 2000, 5):
            sc_z = 0.88 + 0.24 * abs(math.sin((f_k + fi_t * 3) * 0.45))
            v6.key_scale(fo, f_k, (1.0, 1.0, sc_z))
    v6.add_point_light("V9_BrazierPt", (bx_c, by_c, 0.88), energy=260.0, col_rgb=(1.0, 0.44, 0.05), radius=0.26)

    # Diagonal foreground wire/cable cutting through staging yard for dynamic low-altitude parallax (`REF f1902`!)
    cd_fg = bpy.data.curves.new("V9_YardLeadWireC", 'CURVE'); cd_fg.dimensions = '3D'; cd_fg.bevel_depth = 0.010
    sp_fg = cd_fg.splines.new('POLY'); sp_fg.points.add(2)
    for idx, pt in enumerate([(2.4, -0.4, 0.36), (3.4, -5.2, 0.36), (5.0, -14.0, 0.40)]):
        sp_fg.points[idx].co = (*pt, 1.0)
    fg_wire = bpy.data.objects.new("V9_YardLeadWire", cd_fg); bpy.context.collection.objects.link(fg_wire)
    fg_wire.data.materials.append(v6.get_limb_ink_mat())
    fg_list.append(fg_wire)

    # Real CC0 Trench & Staging Yard Props (`wooden_military_crate`, `ammo_box`, `wooden_barrels_01`, `rusted_spade_01`, `boulder_01`, `bark_debris_01`)
    for aid, nm, loc_p, rot_z_p, th_p, dk_p in [
        ("wooden_military_crate", "V9_CC0Crate1",  (-3.8, 0.75, 0.0), 18, 0.52, 0.62),
        ("ammo_box",              "V9_CC0Ammo1",   (-3.1, 1.02, 0.0), -24, 0.34, 0.68),
        ("wooden_barrels_01",     "V9_CC0Barrels", (3.6,  1.25, 0.0), 12, 0.78, 0.60),
        ("rusted_spade_01",       "V9_CC0Spade1",  (-1.62, 0.90, 0.0), 42, 0.92, 0.72),
        ("boulder_01",            "V9_CC0Rock1",   (3.8, -3.6, -0.05), 35, 0.30, 0.55),
        ("bark_debris_01",        "V9_CC0Debr1",   (-4.4, -5.2, 0.0), 14, 0.24, 0.62),
        ("grass_medium_01",       "V9_CC0Grass1",  (-4.6, 2.2, 0.0), 22, 0.36, 0.52),
        ("grass_medium_01",       "V9_CC0Grass2",  (3.8,  2.8, 0.0), -30, 0.34, 0.52),
    ]:
        pr = v7.load_v7_asset(aid, nm, loc=loc_p, rot_deg=(0, 0, rot_z_p), target_height=th_p, darken_mult=dk_p)
        if pr: mg_list.append(pr)

    # 6. LIVE ANIMATED GERMAN TROOPS IN 360° STAGING YARD (facing NORTH toward incoming drone during `f1860..f1956`!):
    #    - 2-Man Ladder Squad carrying REAL CC0 16k-vert `ladder_sectioned_01` walking `+X` (= screen-LEFT when looking South!)
    lad_root = _make_real_cc0_trench_ladder("V9_CarriedCC0Ladder")
    lm1 = v9.build_v9_char("V9_LadderMan1", loc=(1.6, -5.6, 0.0), uniform_png="uni_german.png", face_png="face_angry_exert.png",
                           helmet_style="stahlhelm", scale=0.92, rot_z=math.radians(156.0),
                           ambient_floor=(0.24, 0.20, 0.22), rim_col=(1.0, 0.74, 0.34), rim_str=0.14, show_legs=True)
    lm2 = v9.build_v9_char("V9_LadderMan2", loc=(0.0, -5.2, 0.0), uniform_png="uni_german.png", face_png="face_angry_exert.png",
                           helmet_style="stahlhelm", scale=0.92, rot_z=math.radians(156.0),
                           ambient_floor=(0.24, 0.20, 0.22), rim_col=(1.0, 0.74, 0.34), rim_str=0.14, show_legs=True)

    #    - 3-Man Cannon Squad (`REF f1932..f1956` exact 3 haulers!) pulling Cinema 14-Spoke Dark Gunmetal WWI Field Gun toward `+X`!
    gun_dict = v9env.make_v9_hero_ww1_field_gun("V9_HeroWW1FieldGun", loc=(-2.6, -8.4, 0.0), rot_z=math.radians(-10.0), scale=1.08)
    gun_root = gun_dict["root"]; gun_wheels = gun_dict["wheels"]
    hl1 = v9.build_v9_char("V9_CannonHauler1", loc=(-0.5, -8.3, 0.0), uniform_png="uni_german.png", face_png="face_angry_exert.png",
                           helmet_style="stahlhelm", scale=0.94, rot_z=math.radians(152.0),
                           ambient_floor=(0.24, 0.20, 0.22), rim_col=(1.0, 0.74, 0.34), rim_str=0.14, show_legs=True)
    hl2 = v9.build_v9_char("V9_CannonHauler2", loc=(-0.9, -7.7, 0.0), uniform_png="uni_german.png", face_png="face_angry_exert.png",
                           helmet_style="stahlhelm", scale=0.94, rot_z=math.radians(152.0),
                           ambient_floor=(0.24, 0.20, 0.22), rim_col=(1.0, 0.74, 0.34), rim_str=0.14, show_legs=True)
    hl3 = v9.build_v9_char("V9_CannonHauler3", loc=(-0.8, -9.0, 0.0), uniform_png="uni_german.png", face_png="face_angry_exert.png",
                           helmet_style="stahlhelm", scale=0.94, rot_z=math.radians(152.0),
                           ambient_floor=(0.24, 0.20, 0.22), rim_col=(1.0, 0.74, 0.34), rim_str=0.14, show_legs=True)

    #    - SOLO Prussian Pickelhaube General standing right at `(0.0, 0.0, 0.0)` facing `-Y` (SOUTH)!
    #      Seen from behind-left during drone fly-over (`f1878..f1896`), then met FACE-TO-FACE after 180° orbit (`f1968..f1999`)!
    gen = v9.build_v9_char(
        "V9_GeneralFinale", loc=(0.0, 0.0, 0.0), uniform_png="uni_general.png",
        face_png="face_general_grim.png", helmet_style="pickelhaube", scale=1.10, torso_r=0.228,
        ambient_floor=(0.24, 0.20, 0.24), rim_col=(1.0, 0.74, 0.34), rim_str=0.16, show_legs=True,
        extra_faces=["face_general_grim.png", "face_general_furious.png"],
    )
    v9.schedule_faces_with_blinks(gen, [(1859, "face_general_grim.png"), (1983, "face_general_furious.png")])

    # Crisp punchy snow-white ink-outlined cartoon ear-steam clouds jetting diagonally UP-OUTWARD from under Pickelhaube (`REF f1990`!)
    for snm, sloc, ssc, sflip in [
        ("V9_SteamL", (-0.28, -0.04, 1.96), 0.40, True),
        ("V9_SteamR", ( 0.28, -0.04, 1.96), 0.40, False),
    ]:
        so = v9env.make_v9_inked_steam_cloud(snm, loc=sloc, scale=ssc, flip_x=sflip)
        so.rotation_euler = Euler((0.0, math.radians(-18.0 if sflip else 18.0), 0.0), 'XYZ')
        v6.key_vis_tree(so, 1859, False); v6.key_vis_tree(so, 1983, True)
        v6.key_loc(so, 1983, Vector(sloc))
        v6.key_scale(so, 1983, (ssc * 0.55, ssc * 0.55, ssc * 0.55))
        v6.key_loc(so, 1987, Vector(sloc) + Vector((-0.05 if sflip else 0.05, 0.0, 0.05)))
        v6.key_scale(so, 1987, (ssc * 1.05, ssc * 1.05, ssc * 1.05))
        v6.key_loc(so, 1999, Vector(sloc) + Vector((-0.11 if sflip else 0.11, 0.0, 0.14)))
        v6.key_scale(so, 1999, (ssc * 1.12, ssc * 1.12, ssc * 1.12))

    # 7. PER-FRAME ANIMATION FOR ALL 6 DYNAMIC RIGS + ROLLING 14-SPOKE CANNON WHEELS!
    for f in range(F_START, F_END + 1):
        # Ladder Squad marches smoothly toward `+X` (= screen-LEFT when looking South!) gripping REAL CC0 ladder squarely in BOTH hands!
        lu = v9.interp_track(f, [(1859, 0.0, "linear"), (1955, 1.0, "hold"), (1999, 1.0)])
        lx = -0.20 + 4.80 * lu
        ly = -5.45 - 0.55 * lu
        l_bob = 0.03 * abs(math.sin((f - 1859) * 0.28))
        lad_pos = Vector((lx, ly + 0.16, 1.00 + l_bob))
        lad_root.location = lad_pos
        lad_root.rotation_euler = Euler((0.0, 0.04 * math.sin(f * 0.22), math.radians(-8.0)), 'XYZ')
        lad_root.keyframe_insert("location", frame=f); lad_root.keyframe_insert("rotation_euler", frame=f)

        wc1 = v9.eval_walk_cycle((f - 1859) * 0.28, stride_x=0.22, lift_z=0.13, bounce_z=0.035, swing_arms=False, forward_sign=1.0)
        v9.set_v9_pose(lm1, f, root_loc=(lx + 0.85, ly - 0.10, 0.0),
                       hand_l_world=lad_pos + Vector((0.92, -0.05, -0.04)),
                       hand_r_world=lad_pos + Vector((0.62, -0.02, -0.04)), expected_ground_z=0.0, **wc1)
        wc2 = v9.eval_walk_cycle((f - 1859) * 0.28 + 0.5, stride_x=0.22, lift_z=0.13, bounce_z=0.035, swing_arms=False, forward_sign=1.0)
        v9.set_v9_pose(lm2, f, root_loc=(lx - 0.85, ly + 0.14, 0.0),
                       hand_l_world=lad_pos + Vector((-0.62, 0.08, -0.04)),
                       hand_r_world=lad_pos + Vector((-0.92, 0.12, -0.04)), expected_ground_z=0.0, **wc2)

        # 3-Man Cannon Squad hauls 14-Spoke WWI Field Gun toward `+X` + physically spins both spoked wheels!
        cu = v9.interp_track(f, [(1859, 0.0, "linear"), (1962, 1.0, "hold"), (1999, 1.0)])
        gx_cur = -3.80 + 2.75 * cu
        gy_cur = -8.35 - 0.35 * cu
        gun_root.location = (gx_cur, gy_cur, 0.0); gun_root.keyframe_insert("location", frame=f)
        roll_rad = (2.75 * cu) / (0.72 * 1.08)
        for wh in gun_wheels:
            wh.rotation_euler = Euler((0.0, roll_rad, 0.0), 'XYZ')
            wh.keyframe_insert("rotation_euler", frame=f)

        for hi, (h_rig, dx_h, dy_h, ph) in enumerate([
            (hl1, 2.22, 0.14, 0.0), (hl2, 1.72, 0.52, 1.1), (hl3, 1.90, -0.48, 2.2),
        ]):
            wc_h = v9.eval_walk_cycle((f - 1859) * 0.24 + ph, stride_x=0.20, lift_z=0.11, bounce_z=0.025, swing_arms=False, forward_sign=1.0)
            wc_h["hip_rot"] = (0.0, -0.22, 0.0)
            v9.set_v9_pose(h_rig, f, root_loc=(gx_cur + dx_h, gy_cur + dy_h, 0.0),
                           hand_l_world=Vector((gx_cur + dx_h - 0.52, gy_cur + dy_h * 0.72, 0.88)),
                           hand_r_world=Vector((gx_cur + dx_h - 0.68, gy_cur + dy_h * 0.64, 0.84)),
                           expected_ground_z=0.0, **wc_h)

        # Solo General 2-Stage Finale: Simmering Akimbo (`f1859..f1982`) -> Raised-Left-Fist Rage + Ear Steam (`f1983..f1999`)!
        erupt = v9.interp_track(f, [(1859, 0.0, "hold"), (1982, 0.0, "out_back"), (1986, 1.0, "hold"), (1999, 1.0)])
        rage_shake = math.sin((f - 1983) * 1.15) * erupt
        hl_akimbo = Vector((-0.24, -0.04, 0.96))
        hl_fist   = Vector((-0.72, -0.08, 1.72 + 0.07 * rage_shake))
        el_l_pole = Vector((-1.45, -0.10, 0.25)).lerp(Vector((-1.05, -0.25, -0.35)), erupt)
        v9.set_v9_pose(
            gen, f,
            hip_offset=(0.015 * rage_shake, 0.0, 0.025 * abs(rage_shake)),
            hip_rot=(0.04, 0.03 * rage_shake, 0.0),
            head_rot=(-0.04, 0.02 * rage_shake, 0.0),
            helmet_offset=(0.0, 0.0, 0.02 * abs(rage_shake)),
            hand_l_local=hl_akimbo.lerp(hl_fist, erupt),
            hand_r_local=(0.24, -0.04, 0.96),
            elbow_pole_l=el_l_pole,
            elbow_pole_r=Vector((1.45, -0.10, 0.25)),
            expected_ground_z=0.0,
        )

    # 8. SINGLE UNBROKEN 140-FRAME CATMULL-ROM 3D FPV DRONE FLY-OVER + 180° ORBIT (`ZERO HARD CUTS`, `REF_CAM_ACT6C_MOTION.jpg` 1:1!)
    cam_d = bpy.data.cameras.new("Cam_Act6C_V9_Data")
    cam_d.clip_start = 0.1; cam_d.clip_end = 420.0
    cam = bpy.data.objects.new("Cam_Act6C_V9", cam_d); bpy.context.collection.objects.link(cam)
    sc.camera = cam
    if motion_blur:
        sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.16

    kf_loc = [
        (1859, Vector((2.50, 17.50, 4.10))),   # Launch out of Fake Tree over No Man's Land!
        (1876, Vector((0.80,  7.80, 4.45))),   # Vaulting high over Corrugated-Iron German Trench!
        (1894, Vector((-1.45, 1.80, 3.85))),   # Swooping over trench corner, glowing brazier & General on screen-left!
        (1910, Vector((1.15, -1.00, 2.35))),   # Gliding low right past 2-Man Ladder Squad (+ Cannon behind-right)!
        (1928, Vector((-0.65, -2.80, 1.82))),  # Ladder exits bottom-left, banking smoothly toward Cannon!
        (1944, Vector((-1.95, -3.55, 1.62))),  # Hero 3/4 wide-medium on 14-spoke Cannon Wheel + 3 Haulers!
        (1955, Vector((2.85,  -7.10, 1.78))),  # Whip-orbit framing all 3 Haulers cleanly before whipping North!
        (1963, Vector((0.95,  -6.35, 2.40))),  # Sweeping NORTH across curved mud tracks, brazier, village & smoke!
        (1969, Vector((0.40,  -4.55, 2.08))),  # Solo General glides smoothly in from LEFT frame edge!
        (1975, Vector((0.00,  -3.52, 1.96))),  # Locks heroically onto Solo General facing North horizon (`REF f1980` scale!)
        (1999, Vector((0.02,  -3.22, 1.92))),  # Subtle push-in during akimbo simmer -> fist-shake ear-steam!
    ]
    kf_tgt = [
        (1859, Vector((0.40, -4.50, 0.80))),
        (1876, Vector((0.20, -5.00, 0.85))),
        (1894, Vector((-0.20, -5.80, 0.90))),
        (1910, Vector((1.55, -5.60, 0.96))),
        (1928, Vector((-0.30, -8.30, 0.96))),
        (1944, Vector((-0.55, -8.45, 0.98))),
        (1955, Vector((0.55,  -8.40, 1.05))),
        (1963, Vector((-2.75,  1.35, 0.88))),
        (1969, Vector((-0.55,  1.40, 1.18))),
        (1975, Vector((0.03,   0.35, 1.34))),
        (1999, Vector((0.05,   0.35, 1.34))),
    ]
    kf_lens = [
        (1859, 24.0), (1876, 24.0), (1894, 24.5), (1910, 25.0), (1928, 25.5),
        (1944, 26.0), (1955, 25.5), (1963, 25.0), (1969, 27.0), (1975, 29.5), (1999, 31.0),
    ]
    kf_roll = [
        (1859, 0.0), (1876, 1.8), (1894, 2.5), (1910, -1.8), (1928, -3.5),
        (1944, -1.5), (1955, 5.2), (1963, 2.5), (1969, 0.8), (1975, 0.0), (1999, 0.0),
    ]
    for f in range(F_START, F_END + 1):
        cloc = _eval_catmull_rom_track(f, kf_loc)
        ctgt = _eval_catmull_rom_track(f, kf_tgt)
        clen = _eval_catmull_rom_track(f, kf_lens)
        crol = _eval_catmull_rom_track(f, kf_roll)
        v6.key_camera_pose(cam, f, cloc, ctgt, lens=clen, roll_deg=crol)

    v8.audit_set_dressing_density(fg_list, mg_list, bg_list, terrain_obj=terrain, label="Act6C_360DroneOrbit")
    v9.audit_v9_animation_integrity([gen, lm1, lm2, hl1, hl2, hl3], label="Act6C_Finale")
    return sc


if __name__ == "__main__":
    mode = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "review_6a"
    raw_rev = r"E:\remotion-tmp\v9_act6_review_raw"
    out_rev = r"e:\Animation\animated-shorts-kit\code\out\v9_act6_review"
    os.makedirs(raw_rev, exist_ok=True); os.makedirs(out_rev, exist_ok=True)
    jobs = {
        "review_6a": (build_act6a_v9, 1535, "v9_a6_f1535", "sunset"),
        "review_6b": (build_act6b_v9, 1790, "v9_a6_f1790", "sunset"),
        "review_6c": (build_act6c_v9, 1985, "v9_a6_f1985", "sunset"),
    }
    fn, fno, nm, pr = jobs[mode]
    sc = fn(w=540, h=960, samples=24, motion_blur=False)
    v6.render_frames_batch(sc, {fno: (nm, pr)}, raw_rev, out_rev)
    print(f"ACT6_V9_{mode.upper()}_DONE")

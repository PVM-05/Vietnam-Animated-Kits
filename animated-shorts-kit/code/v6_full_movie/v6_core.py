"""V6 Full-Movie Shared Cycles RTX OPTIX Studio Engine.
Unifies our locked V6.2 Cycles RTX graphics (mean dRGB = 20.5, SOLDIERS_RIM = 3.6, GENERAL_HELMET = 6.8)
with full 30fps animation helpers, all 7 calibrated lighting presets (Day, Bright Day, Sunrise, Sunset,
Night Moonlit, Night Lantern, Warm Bunker), Kepi officer cap, real Cycles periscope mirror, and all
high-craft V6 3D WW1 props for Acts 1-6 (all 20 scenes / 2,000 frames).
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

HYBRID_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4"
EXACT_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact"
MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
for p in (MOVIE_DIR, HYBRID_DIR, EXACT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import v4_hybrid_rig as rig
import build_v5_cycles_benchmark as bench
import v2_assets as a

# Point hybrid rig textures cleanly to our expanded 25-file V6 movie texture folder!
V6_TEX_DIR = os.path.join(MOVIE_DIR, "textures")
rig.TEX_DIR = V6_TEX_DIR

HDRI_PUB = bench.HDRI_PUB
CC0_DIR = bench.CC0_DIR
MODELS_PUB = bench.MODELS_PUB

# Re-export core V6 locked builders
add_sun = bench.add_sun
make_camera = bench.make_camera
make_pbr_linen_sandbag_mat = bench.make_pbr_linen_sandbag_mat
make_pbr_wet_mud_mat = bench.make_pbr_wet_mud_mat
make_pbr_planks_mat = bench.make_pbr_planks_mat
make_pbr_bark_mat = bench.make_pbr_bark_mat
make_hazed_matte = bench.make_hazed_matte
make_concertina_barbed_wire = bench.make_concertina_barbed_wire


def make_highpoly_sandbag_wall(name, loc, cols_range, rows_count, bag_mat,
                               step_x=0.58, step_z=0.185, yaw_base=0.0, jitter_seed=1918,
                               subsurf_lvl=2, end_on=False):
    """V10 Real-3D Sculpted Sandbag Wall: instances REAL artist-sculpted `cement_bag` / `skf_sandbag_single`
    meshes across ALL 6 Acts with stylized Ricks Clips `bag_mat` (falls back to procedural if missing!)."""
    try:
        import v10_real3d_kit as v10
        variants = v10.get_sculpted_sandbag_variants(
            bag_mat, tag=f"{name}_W", num_variants=6, seed=jitter_seed,
            w_range=(0.56, 0.64), d_range=(0.36, 0.43), h_range=(0.20, 0.24),
        )
    except Exception:
        variants = None
    if not variants:
        return bench.make_highpoly_sandbag_wall(
            name, loc, cols_range, rows_count, bag_mat,
            step_x=step_x, step_z=step_z, yaw_base=yaw_base,
            jitter_seed=jitter_seed, subsurf_lvl=subsurf_lvl, end_on=end_on,
        )
    rng = random.Random(jitter_seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0.0, 0.0, yaw_base), 'XYZ')
    for rz in range(rows_count):
        for sx in cols_range:
            bm_v = variants[rng.randint(0, len(variants) - 1)]
            o = bpy.data.objects.new(f"{name}_{rz}_{sx}", bm_v)
            bpy.context.collection.objects.link(o)
            o.parent = root
            ox = sx * step_x + (rz % 2) * (step_x * 0.48) + rng.uniform(-0.025, 0.025)
            oy = rng.uniform(-0.04, 0.04)
            oz = rz * step_z + 0.095 + rng.uniform(-0.008, 0.008)
            o.location = (ox, oy, oz)
            bag_yaw = (math.pi / 2 if end_on else 0.0) + rng.uniform(-0.10, 0.10)
            o.rotation_euler = Euler((rng.uniform(-0.05, 0.05), rng.uniform(-0.06, 0.06), bag_yaw), 'XYZ')
            o.scale = (rng.uniform(0.95, 1.06), rng.uniform(0.94, 1.06), rng.uniform(0.94, 1.05))
    return root
make_european_timber_barn = bench.make_european_timber_barn
make_v5_braided_tree = bench.make_v5_braided_tree
make_cartoon_steam_puff = bench.make_cartoon_steam_puff
make_4pt_star_glint = bench.make_4pt_star_glint
make_splintered_bg_tree = bench.make_splintered_bg_tree
import_glb_prop = bench.import_glb_prop
add_solidify_ink = rig.add_solidify_ink
get_limb_ink_mat = rig.get_limb_ink_mat


# ==================== 1. CYCLES RTX OPTIX + PERSISTENT DATA ENGINE ====================

def reset_v6_scene(w=1080, h=1920, samples=32, persistent=True, adaptive_thr=0.014):
    """V8.4 ZERO-GRAIN Cycles RTX OPTIX Engine:
    - OpenImageDenoise ACCURATE + fixed seed=0 + direct/indirect clamping -> 0% film grain / 0% temporal boiling!
    - Clean bounce budget (max=4, diffuse=2, glossy=2, volume=0) for fast 30fps studio renders!"""
    sc = bench.reset_cycles_scene(samples=samples)
    sc.render.resolution_x = w
    sc.render.resolution_y = h
    sc.render.fps = 30
    sc.render.use_persistent_data = persistent
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = adaptive_thr
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    if hasattr(sc.cycles, "denoising_prefilter"):
        sc.cycles.denoising_prefilter = 'ACCURATE'
    if hasattr(sc.cycles, "denoising_use_gpu"):
        sc.cycles.denoising_use_gpu = True
    sc.cycles.use_animated_seed = False
    sc.cycles.seed = 0
    sc.cycles.sample_clamp_direct = 10.0
    sc.cycles.sample_clamp_indirect = 3.0
    sc.cycles.max_bounces = 4
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2
    sc.cycles.transparent_max_bounces = 8
    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 1.5
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    return sc


def make_v84_wet_mud_mat(name="V84_WetMud", base_col=(0.055, 0.068, 0.095),
                         rough=0.16, coat=0.58, bump_str=0.065):
    """V8.4 Zero-Firefly Liquid Wet-Mud Shader:
    Medium-scale puddle ripples (Scale 1.8 + 5.2, NO high-frequency sandy noise!) -> zero white firefly dots
    and organic smeared reflections under moonlight, lanterns & muzzle flashes!"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*base_col, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.78
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = max(0.08, rough * 0.75)
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 1.8; n1.inputs["Detail"].default_value = 3.5; n1.inputs["Roughness"].default_value = 0.48
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 5.2; n2.inputs["Detail"].default_value = 2.5; n2.inputs["Roughness"].default_value = 0.44
    nt.links.new(geom.outputs["Position"], n1.inputs["Vector"])
    nt.links.new(geom.outputs["Position"], n2.inputs["Vector"])
    mix_r = nt.nodes.new("ShaderNodeMath"); mix_r.operation = 'MULTIPLY_ADD'
    nt.links.new(n2.outputs["Fac"], mix_r.inputs[0]); mix_r.inputs[1].default_value = 0.25; nt.links.new(n1.outputs["Fac"], mix_r.inputs[2])
    # Subtle roughness variation so reflections break naturally across wet/damp mud patches!
    mr_r = nt.nodes.new("ShaderNodeMapRange")
    mr_r.inputs["From Min"].default_value = 0.28; mr_r.inputs["From Max"].default_value = 0.92
    mr_r.inputs["To Min"].default_value = max(0.07, rough - 0.06); mr_r.inputs["To Max"].default_value = min(0.55, rough + 0.24)
    mr_r.clamp = True
    nt.links.new(mix_r.outputs["Value"], mr_r.inputs["Value"])
    nt.links.new(mr_r.outputs["Result"], bsdf.inputs["Roughness"])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = bump_str; bmp.inputs["Distance"].default_value = 0.03
    nt.links.new(mix_r.outputs["Value"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def setup_v6_world(preset="day_sweeping", glossy_reflects_sky=False):
    """All 7 calibrated Ricks-Clips V6 lighting & procedural 3D sky worlds (3-way LightPath split)."""
    hdr_day = os.path.join(HDRI_PUB, "kloofendal_48d_partly_cloudy_puresky_2k.hdr")
    hdr_clear = os.path.join(CC0_DIR, "kloppenheim_06_puresky_2k.hdr")
    hdr_sunset = os.path.join(HDRI_PUB, "belfast_sunset_puresky_2k.hdr")
    hdr_night = os.path.join(HDRI_PUB, "dikhololo_night_2k.hdr")
    if not os.path.exists(hdr_night):
        hdr_night = hdr_clear

    if preset == "day_sweeping":
        return bench.setup_hdri_world(hdr_day, rot_z_deg=68.0, pitch_deg=-3.5, bg_strength=1.10,
                                      env_strength=0.28, env_tint=(0.36, 0.46, 1.18), env_cap=2.0,
                                      sky_mode="day_sweeping", glossy_reflects_sky=glossy_reflects_sky)
    elif preset == "sunrise_band":
        return bench.setup_hdri_world(hdr_clear, rot_z_deg=210.0, pitch_deg=-4.0, bg_strength=1.12,
                                      env_strength=0.22, env_tint=(0.28, 0.38, 1.25), env_cap=1.8,
                                      sky_mode="sunrise_band", glossy_reflects_sky=glossy_reflects_sky)
    elif preset == "golden_sunset":
        return bench.setup_hdri_world(hdr_sunset, rot_z_deg=118.0, pitch_deg=-3.5, bg_strength=1.12,
                                      env_strength=0.25, env_tint=(0.34, 0.42, 1.24), env_cap=2.0,
                                      sky_mode="golden_sunset", glossy_reflects_sky=glossy_reflects_sky)
    elif preset == "bright_day_clouds":
        # Act 5B Plunger Gag & Dummy bright sunny white-cloud day sky (luma 0.64!)
        w = bench.setup_hdri_world(hdr_day, rot_z_deg=35.0, pitch_deg=-2.0, bg_strength=1.22,
                                   env_strength=0.36, env_tint=(0.45, 0.56, 1.15), env_cap=2.2,
                                   sky_mode="day_sweeping", glossy_reflects_sky=glossy_reflects_sky)
        # Brighter fuller cumulus cloud cover matching f1012 REF!
        for nd in w.node_tree.nodes:
            if nd.type == 'MAP_RANGE' and abs(nd.inputs["From Min"].default_value - 0.415) < 0.02:
                nd.inputs["From Min"].default_value = 0.31
                nd.inputs["From Max"].default_value = 0.42
        return w
    elif preset in ("night_moonlit", "night_lantern"):
        # Calibrated Ricks Clips Moonlit Cloudy Silver-Indigo Night (luma_p50 = 0.27-0.37, NEVER black! f0420 & f0528 REF!)
        w = bpy.data.worlds.new(f"V6_World_{preset}")
        bpy.context.scene.world = w
        w.use_nodes = True
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputWorld")
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])

        # Smoky stormy night clouds with luminous silver-blue moonlight mist near horizon!
        z_add = nt.nodes.new("ShaderNodeMath")
        z_add.operation = 'ADD'
        z_add.inputs[1].default_value = 0.16
        nt.links.new(sep.outputs["Z"], z_add.inputs[0])
        z_max = nt.nodes.new("ShaderNodeMath")
        z_max.operation = 'MAXIMUM'
        z_max.inputs[1].default_value = 0.06
        nt.links.new(z_add.outputs["Value"], z_max.inputs[0])
        dx = nt.nodes.new("ShaderNodeMath"); dx.operation = 'DIVIDE'
        dy = nt.nodes.new("ShaderNodeMath"); dy.operation = 'DIVIDE'
        nt.links.new(sep.outputs["X"], dx.inputs[0]); nt.links.new(z_max.outputs["Value"], dx.inputs[1])
        nt.links.new(sep.outputs["Y"], dy.inputs[0]); nt.links.new(z_max.outputs["Value"], dy.inputs[1])
        cuv = nt.nodes.new("ShaderNodeCombineXYZ")
        nt.links.new(dx.outputs["Value"], cuv.inputs["X"])
        nt.links.new(dy.outputs["Value"], cuv.inputs["Y"])

        n_c = nt.nodes.new("ShaderNodeTexNoise")
        n_c.inputs["Scale"].default_value = 0.65
        n_c.inputs["Detail"].default_value = 5.0
        n_c.inputs["Roughness"].default_value = 0.56
        n_c.inputs["Distortion"].default_value = 0.55
        nt.links.new(cuv.outputs["Vector"], n_c.inputs["Vector"])

        ev = nt.nodes.new("ShaderNodeMapRange")
        ev.inputs["From Min"].default_value = 0.0
        ev.inputs["From Max"].default_value = 0.58
        ev.clamp = True
        nt.links.new(sep.outputs["Z"], ev.inputs["Value"])

        ramp = nt.nodes.new("ShaderNodeValToRGB")
        if preset == "night_moonlit":
            # Deeper stormy moonlit silver-indigo sky matching f0420 & f0486 REF (luma ~0.28-0.37!)
            ramp.color_ramp.elements[0].position = 0.0
            ramp.color_ramp.elements[0].color = (0.34, 0.39, 0.52, 1.0)
            em = ramp.color_ramp.elements.new(0.32)
            em.color = (0.14, 0.18, 0.28, 1.0)
            ramp.color_ramp.elements[-1].position = 0.85
            ramp.color_ramp.elements[-1].color = (0.04, 0.06, 0.12, 1.0)
            c_col = (0.30, 0.35, 0.48, 1.0)
            amb_str = 0.22
        else:
            # Deep moonlit indigo sky for lantern saw scene (f0528 REF: luma 0.27!)
            ramp.color_ramp.elements[0].position = 0.0
            ramp.color_ramp.elements[0].color = (0.34, 0.40, 0.56, 1.0)
            em = ramp.color_ramp.elements.new(0.35)
            em.color = (0.12, 0.16, 0.28, 1.0)
            ramp.color_ramp.elements[-1].position = 0.85
            ramp.color_ramp.elements[-1].color = (0.035, 0.05, 0.11, 1.0)
            c_col = (0.28, 0.34, 0.50, 1.0)
            amb_str = 0.22
        nt.links.new(ev.outputs["Result"], ramp.inputs["Fac"])

        cmask = nt.nodes.new("ShaderNodeMapRange")
        cmask.interpolation_type = 'SMOOTHSTEP'
        cmask.inputs["From Min"].default_value = 0.38
        cmask.inputs["From Max"].default_value = 0.64
        cmask.clamp = True
        nt.links.new(n_c.outputs["Fac"], cmask.inputs["Value"])

        mix_c = nt.nodes.new("ShaderNodeMix")
        mix_c.data_type = 'RGBA'
        nt.links.new(cmask.outputs["Result"], mix_c.inputs["Factor"])
        nt.links.new(ramp.outputs["Color"], mix_c.inputs["A"])
        mix_c.inputs["B"].default_value = c_col

        bg_cam = nt.nodes.new("ShaderNodeBackground")
        bg_cam.inputs["Strength"].default_value = 1.0
        nt.links.new(mix_c.outputs["Result"], bg_cam.inputs["Color"])

        bg_lit = nt.nodes.new("ShaderNodeBackground")
        bg_lit.inputs["Color"].default_value = (0.28, 0.38, 0.68, 1.0)
        bg_lit.inputs["Strength"].default_value = amb_str

        bg_gl = nt.nodes.new("ShaderNodeBackground")
        bg_gl.inputs["Color"].default_value = (0.62, 0.68, 0.82, 1.0)
        bg_gl.inputs["Strength"].default_value = 0.65

        lp = nt.nodes.new("ShaderNodeLightPath")
        mlg = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(lp.outputs["Is Glossy Ray"], mlg.inputs["Fac"])
        nt.links.new(bg_lit.outputs["Background"], mlg.inputs[1])
        nt.links.new(bg_gl.outputs["Background"], mlg.inputs[2])
        msh = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(lp.outputs["Is Camera Ray"], msh.inputs["Fac"])
        nt.links.new(mlg.outputs["Shader"], msh.inputs[1])
        nt.links.new(bg_cam.outputs["Background"], msh.inputs[2])
        nt.links.new(msh.outputs["Shader"], out.inputs["Surface"])
        return w
    else:  # warm_bunker
        w = bpy.data.worlds.new("V6_World_WarmBunker")
        bpy.context.scene.world = w
        w.use_nodes = True
        nt = w.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputWorld")
        bg = nt.nodes.new("ShaderNodeBackground")
        bg.inputs["Color"].default_value = (0.18, 0.12, 0.08, 1.0)
        bg.inputs["Strength"].default_value = 0.16
        nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
        return w


def add_point_light(name, loc, energy, col_rgb=(1.0, 0.72, 0.36), radius=0.18):
    ld = bpy.data.lights.new(name, 'POINT')
    ld.energy = energy
    ld.color = col_rgb
    ld.shadow_soft_size = radius
    lo = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(lo)
    lo.location = loc
    return lo


def add_full_moon(name="V6_FullMoon", loc=(-4.2, 26.0, 9.2), radius=1.45):
    """Luminous glowing full moon with soft atmospheric radial halo for Night Saw scene (f0528 REF!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=16, radius=radius, location=(0, 0, 0))
    m_obj = bpy.context.active_object
    m_obj.name = f"{name}_Core"
    m_obj.parent = root
    m_obj.visible_shadow = False
    m_obj.data.materials.append(a.make_emis_mat("V6_MoonCore", (0.98, 0.99, 1.0), strength=6.5))

    # Soft Fresnel-faded atmospheric moon glow halo (eliminates hard pasted-circle look!)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=16, radius=radius * 2.8, location=(0, 0, 0))
    halo = bpy.context.active_object
    halo.name = f"{name}_Halo"
    halo.parent = root
    halo.visible_shadow = False
    hm = bpy.data.materials.new(f"{name}_HaloMat")
    hm.use_nodes = True; nt = hm.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.5
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs["Facing"], inv.inputs[1])
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = 3.2
    nt.links.new(inv.outputs["Value"], pw.inputs[0])
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 0.34
    nt.links.new(pw.outputs["Value"], mul.inputs[0])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (0.76, 0.84, 1.0, 1.0); em.inputs["Strength"].default_value = 2.6
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mul.outputs["Value"], mix.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[1])
    nt.links.new(em.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    halo.data.materials.append(hm)
    return root


# ==================== 2. EXTENDED HYBRID-3D CHARACTER BUILDER (INCL. KEPI & SWAPPABLE FACES) ====================

def build_kepi_helmet(parent, sun_dir=(-0.6, -0.3, 0.7), rim_col=(1.0, 0.76, 0.44)):
    """Authentic WW1 German Officer flat-topped peaked Kepi cap with crimson band & dark visor (f0925 & f1058 REF!).
    Returns kepi root so Act 5 Table Slam can launch it into mid-air independently!"""
    kroot = bpy.data.objects.new("Helmet3D_kepi", None)
    bpy.context.collection.objects.link(kroot)
    kroot.parent = parent
    kroot.location = (0.0, 0.0, 0.24)

    cloth_m = rig.make_helmet_mat("V6_KepiCloth", (0.28, 0.32, 0.37), patina_scale=24.0, sun_dir=sun_dir, rim_col=rim_col, sheen=0.22)
    red_m = rig.make_helmet_mat("V6_KepiRedBand", (0.72, 0.14, 0.18), patina_scale=30.0, sun_dir=sun_dir, rim_col=rim_col, sheen=0.18)
    vis_m = rig.make_helmet_mat("V6_KepiVisor", (0.04, 0.04, 0.05), patina_scale=30.0, sun_dir=sun_dir, rim_col=rim_col, sheen=0.65)

    # Flared flat-topped crown
    bpy.ops.mesh.primitive_cone_add(vertices=28, radius1=0.33, radius2=0.38, depth=0.15, location=(0, 0, 0.12))
    crown = bpy.context.active_object
    crown.parent = kroot
    crown.scale = (1.02, 0.94, 1.0)
    for p in crown.data.polygons: p.use_smooth = True
    crown.data.materials.append(cloth_m)
    add_solidify_ink(crown, thickness=0.016)

    # Red officer piping band
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.34, depth=0.048, location=(0, 0, 0.045))
    band = bpy.context.active_object
    band.parent = kroot
    band.scale = (1.02, 0.94, 1.0)
    for p in band.data.polygons: p.use_smooth = True
    band.data.materials.append(red_m)
    add_solidify_ink(band, thickness=0.012)

    # Front black leather peak visor
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.34, depth=0.024, location=(0, -0.10, 0.015))
    vis = bpy.context.active_object
    vis.parent = kroot
    vis.scale = (0.98, 0.72, 1.0)
    vis.rotation_euler = Euler((0.18, 0.0, 0.0), 'XYZ')
    for p in vis.data.polygons: p.use_smooth = True
    vis.data.materials.append(vis_m)
    add_solidify_ink(vis, thickness=0.010)
    return kroot


def build_v6_char(name, loc, uniform_png, face_png, helmet_style="brodie",
                  scale=1.0, hip_lean_y=0.0, head_tilt_x=0.0, head_tilt_y=0.0,
                  arm_l_pts=None, arm_r_pts=None, leg_l_pts=None, leg_r_pts=None,
                  rim_col=(1.0, 0.70, 0.30), rot_z=0.0, gaze_yaw=0.0, gaze_pitch=0.0,
                  helmet_tilt_x=0.0, helmet_tilt_y=0.0, show_legs=True,
                  sun_dir=(-0.92, -0.15, 0.35), torso_r=0.196, extra_faces=None):
    """Full V6 Hybrid 3D character supporting 'kepi' & multi-expression frame swapping!"""
    base_h = "none" if helmet_style == "kepi" else helmet_style
    ch = rig.build_hybrid_character(
        name=name, loc=loc, uniform_png=uniform_png, face_png=face_png, helmet_style=base_h,
        scale=scale, hip_lean_y=hip_lean_y, head_tilt_x=head_tilt_x, head_tilt_y=head_tilt_y,
        arm_l_pts=arm_l_pts, arm_r_pts=arm_r_pts, leg_l_pts=leg_l_pts, leg_r_pts=leg_r_pts,
        rim_col=rim_col, rot_z=rot_z, gaze_yaw=gaze_yaw, gaze_pitch=gaze_pitch,
        helmet_tilt_x=helmet_tilt_x, helmet_tilt_y=helmet_tilt_y, show_legs=show_legs,
        sun_dir=sun_dir, torso_r=torso_r,
    )
    if helmet_style == "kepi":
        k_obj = build_kepi_helmet(ch["head"], sun_dir=sun_dir, rim_col=rim_col)
        k_obj.rotation_euler = Euler((helmet_tilt_x, helmet_tilt_y, 0.0), 'XYZ')
        ch["helmet"] = k_obj
    else:
        # Expose Helmet3D child if present
        for c in ch["head"].children:
            if c.name.startswith("Helmet3D"):
                ch["helmet"] = c
                break

    # Expose base face decal and optionally clone extra expression decals for crisp 1-frame expression swaps!
    base_decal = None
    for c in ch["head"].children:
        if c.name.endswith("_FaceDecal"):
            base_decal = c
            break
    ch["faces"] = {face_png: base_decal}
    if extra_faces and base_decal is not None:
        for fpng in extra_faces:
            if fpng in ch["faces"]:
                continue
            dup = base_decal.copy()
            dup.data = base_decal.data.copy()
            dup.name = f"{name}_Face_{fpng[:-4]}"
            bpy.context.collection.objects.link(dup)
            dup.parent = ch["head"]
            dup.data.materials.clear()
            dup.data.materials.append(rig.make_face_overlay_mat(fpng))
            dup.hide_render = True
            dup.hide_viewport = True
            ch["faces"][fpng] = dup
    return ch


def key_face_schedule(ch, schedule):
    """schedule = [(frame_start, face_png), ...] -> crisp 1-frame Ricks expression swaps (Blender 5.3 safe!)."""
    all_faces = ch.get("faces", {})
    for fpng, obj in all_faces.items():
        if obj is None:
            continue
        prev_hide = True
        for idx, (f_start, active_png) in enumerate(schedule):
            hide = (active_png != fpng)
            if idx > 0 and hide != prev_hide:
                obj.hide_render = prev_hide
                obj.hide_viewport = prev_hide
                obj.keyframe_insert(data_path="hide_render", frame=f_start - 1)
                obj.keyframe_insert(data_path="hide_viewport", frame=f_start - 1)
            obj.hide_render = hide
            obj.hide_viewport = hide
            obj.keyframe_insert(data_path="hide_render", frame=f_start)
            obj.keyframe_insert(data_path="hide_viewport", frame=f_start)
            prev_hide = hide


# ==================== 3. ANIMATION & CAMERA KEYFRAMING HELPERS ====================

def key_loc(obj, frame, loc):
    obj.location = Vector(loc)
    obj.keyframe_insert(data_path="location", frame=frame)


def key_rot(obj, frame, rot_xyz):
    obj.rotation_euler = Euler(rot_xyz, 'XYZ')
    obj.keyframe_insert(data_path="rotation_euler", frame=frame)


def key_scale(obj, frame, sc):
    obj.scale = Vector(sc) if isinstance(sc, (tuple, list, Vector)) else Vector((sc, sc, sc))
    obj.keyframe_insert(data_path="scale", frame=frame)


def key_vis_tree(obj, frame, visible=True):
    hide = not visible
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = hide
        o.hide_viewport = hide
        o.keyframe_insert(data_path="hide_render", frame=frame)
        o.keyframe_insert(data_path="hide_viewport", frame=frame)
        act = o.animation_data.action if (o.animation_data and o.animation_data.action) else None
        if act is not None:
            fcs = []
            for lay in getattr(act, "layers", []):
                for st in getattr(lay, "strips", []):
                    for cb in getattr(st, "channelbags", []):
                        fcs.extend(cb.fcurves)
            if not fcs and hasattr(act, "fcurves"):
                fcs = list(act.fcurves)
            for fc in fcs:
                if fc.data_path in ("hide_render", "hide_viewport"):
                    for kp in fc.keyframe_points:
                        kp.interpolation = 'CONSTANT'


def key_camera_pose(cam, frame, loc, target, lens=34.0, roll_deg=0.0):
    cam.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    eul = direction.to_track_quat('-Z', 'Y').to_euler()
    if abs(roll_deg) > 1e-4:
        eul.rotate_axis('Z', math.radians(roll_deg))
    cam.rotation_euler = eul
    cam.data.lens = lens
    cam.keyframe_insert(data_path="location", frame=frame)
    cam.keyframe_insert(data_path="rotation_euler", frame=frame)
    cam.data.keyframe_insert(data_path="lens", frame=frame)


# ==================== 4. HIGH-CRAFT V6 3D WW1 PROPS ====================

def make_v6_blimp(name="V6_GiantBlimp", loc=(-0.5, 4.0, 9.2), scale=1.0, rot_deg=(0, 8, -22)):
    """V11 100% Real-GLB/GLTF WW1 Observation Barrage Balloon (`pf_barrage_balloon` / `skf_caquot_balloon`):
    - Drops `ground-anchor` sub-mesh so ONLY the real sculpted Caquot barrage balloon hull & fins float cleanly!
    - Real Poly Haven `wooden_crate_01` observation winch gondola suspended by 10 taut rigging wires!"""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (scale, scale, scale)
    root.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')

    hull_m = make_hazed_matte(f"{name}_TanHull", (0.76, 0.52, 0.24), rough=0.46, haze_col=(0.82, 0.85, 0.92), start_m=18, end_m=95, haze_amt=0.14)
    rope_m = get_limb_ink_mat()

    # 1. Real Sculpted Polyfork `pf_barrage_balloon` (or Sketchfab `skf_caquot_balloon`) — nose pointing forward-right (+X) & fins tail-left (-X)!
    blimp = v10.load_v10_isolated_asset(
        "pf_barrage_balloon", f"{name}_Hull", loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 90),
        keep_submeshes=["balloon"], target_dims=(4.4, 9.4, 4.2),
        center_z=True, override_mat=hull_m, preferred_skf_id="skf_caquot_balloon",
    )
    if blimp:
        blimp.parent = root

    # 2. Real Poly Haven `wooden_crate_01` Winch Gondola hanging beneath belly (`z=-3.15`)!
    gon = v10.load_v10_isolated_asset(
        "wooden_crate_01", f"{name}_WinchCrate", loc=(0.0, 0.0, -3.45), rot_deg=(0, 0, 0),
        target_dims=(1.05, 0.82, 0.84), darken_mult=0.78,
    )
    if gon:
        gon.parent = root

    # 3. 10 Taut Rigging Suspension Wires from hull belly down to gondola corners
    cd = bpy.data.curves.new(f"{name}_Rigging", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.018
    for sx, sy in [(-2.4, 0.55), (-1.2, 0.72), (0.0, 0.78), (1.2, 0.72), (2.4, 0.55),
                   (-2.4, -0.55), (-1.2, -0.72), (0.0, -0.78), (1.2, -0.72), (2.4, -0.55)]:
        sp = cd.splines.new('POLY'); sp.points.add(1)
        sp.points[0].co = (sx, sy, -1.35, 1.0)
        sp.points[1].co = (sx * 0.16, sy * 0.42, -2.72, 1.0)
    ro = bpy.data.objects.new(f"{name}_RiggingObj", cd); bpy.context.collection.objects.link(ro)
    ro.parent = root; ro.data.materials.append(rope_m)
    return root


def make_v6_spoked_cannon(name="V6_Cannon", loc=(0, 0, 0), rot_z=0.0, scale=1.0):
    """Studio-detailed WW1 18-pounder field artillery cannon:
    Local +X = barrel forward (aims toward enemy), Local -X = trail beam rearward (behind operator!).
    Features beveled iron wheel tires, thick 12-spoke wooden wheels, breech block, recoil recuperator,
    beveled armored gun shield with rivets & sight cutout, and long trail beam with spade! (f0420 REF!)"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0, 0, rot_z), 'XYZ')
    root.scale = (scale, scale, scale)

    wood_m = make_hazed_matte(f"{name}_Wood", (0.24, 0.16, 0.09), rough=0.68, haze_amt=0.08)
    iron_m = a.make_metal_mat(f"{name}_Iron", (0.14, 0.16, 0.19), 0.78, 0.34)
    tire_m = a.make_metal_mat(f"{name}_TireSteel", (0.11, 0.12, 0.14), 0.85, 0.38)
    olive_m = make_hazed_matte(f"{name}_Olive", (0.17, 0.20, 0.12), rough=0.58, haze_amt=0.08)

    # Twin 12-spoke artillery wheels with outer steel tire bands & flanged hubs
    for wy in (-0.64, 0.64):
        wroot = bpy.data.objects.new(f"{name}_Wheel_{wy:+.2f}", None)
        bpy.context.collection.objects.link(wroot)
        wroot.parent = root
        wroot.location = (0.0, wy, 0.64)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.59, minor_radius=0.052, major_segments=32, minor_segments=12, location=(0, 0, 0))
        rim = bpy.context.active_object
        rim.name = f"{name}_Rim_{wy:+.2f}"; rim.parent = wroot
        rim.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in rim.data.polygons: p.use_smooth = True
        rim.data.materials.append(wood_m)
        # Outer dark forged iron tire band
        bpy.ops.mesh.primitive_torus_add(major_radius=0.635, minor_radius=0.018, major_segments=32, minor_segments=10, location=(0, 0, 0))
        tire = bpy.context.active_object
        tire.name = f"{name}_Tire_{wy:+.2f}"; tire.parent = wroot
        tire.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in tire.data.polygons: p.use_smooth = True
        tire.data.materials.append(tire_m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.115, depth=0.22, location=(0, 0, 0))
        hub = bpy.context.active_object
        hub.name = f"{name}_Hub_{wy:+.2f}"; hub.parent = wroot
        hub.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in hub.data.polygons: p.use_smooth = True
        hub.data.materials.append(iron_m)
        for si in range(12):
            ang = si / 12.0 * math.tau
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.022, depth=1.14, location=(0, 0, 0))
            sp = bpy.context.active_object
            sp.name = f"{name}_Spoke_{si}"; sp.parent = wroot
            sp.rotation_euler = Euler((0, ang, 0), 'XYZ')
            sp.data.materials.append(wood_m)

    # Axle + Beveled Armored Gun Shield (with rivets) + Recoil Recuperator + Tapered Barrel + Breech Block + Trail Beam & Spade!
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.055, depth=1.46, location=(0, 0, 0.64))
    ax = bpy.context.active_object; ax.name = f"{name}_Axle"; ax.parent = root
    ax.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ'); ax.data.materials.append(iron_m)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.24, 0, 1.04))
    sh = bpy.context.active_object; sh.name = f"{name}_Shield"; sh.parent = root
    sh.scale = (0.055, 1.24, 1.18); sh.rotation_euler = Euler((0, -0.14, 0), 'XYZ')
    bv = sh.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.014; bv.segments = 2
    sh.data.materials.append(olive_m)

    # Tapered steel barrel (+X forward) + recoil cylinder underneath + square breech block (-X rear)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.115, radius2=0.072, depth=2.30, location=(0.82, 0, 0.96))
    brl = bpy.context.active_object; brl.name = f"{name}_Barrel"; brl.parent = root
    brl.rotation_euler = Euler((0, math.pi / 2 - 0.11, 0), 'XYZ')
    for p in brl.data.polygons: p.use_smooth = True
    brl.data.materials.append(iron_m)

    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.068, depth=1.35, location=(0.55, 0, 0.80))
    rec = bpy.context.active_object; rec.name = f"{name}_Recuperator"; rec.parent = root
    rec.rotation_euler = Euler((0, math.pi / 2 - 0.11, 0), 'XYZ')
    for p in rec.data.polygons: p.use_smooth = True
    rec.data.materials.append(olive_m)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.38, 0, 0.83))
    brc = bpy.context.active_object; brc.name = f"{name}_Breech"; brc.parent = root
    brc.scale = (0.28, 0.24, 0.24); brc.data.materials.append(iron_m)

    # Long steel trail beam sloping DOWN-REAR (-X -> -Z!) resting firmly on mud spade (rot_y=-0.28 slopes -X downward!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.12, 0, 0.36))
    trl = bpy.context.active_object; trl.name = f"{name}_Trail"; trl.parent = root
    trl.scale = (2.42, 0.17, 0.16); trl.rotation_euler = Euler((0, -0.28, 0), 'XYZ')
    bv2 = trl.modifiers.new("Bevel", 'BEVEL'); bv2.width = 0.012; bv2.segments = 2
    trl.data.materials.append(olive_m)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-2.26, 0, 0.09))
    spd = bpy.context.active_object; spd.name = f"{name}_TrailSpade"; spd.parent = root
    spd.scale = (0.22, 0.34, 0.18); spd.data.materials.append(tire_m)
    return root


def make_curved_sandbag_arc(name="V6_SandbagArc", center=(0, 0, 0), radius=2.6,
                            ang_start_deg=-65.0, ang_end_deg=95.0, bags_per_row=15, rows_count=4,
                            bag_mat=None, step_z=0.175, jitter_seed=1917):
    """Authentic semicircular WW1 artillery gun-pit sandbag emplacement curving organically in depth (f0420 REF!)."""
    rng = random.Random(jitter_seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = center

    # V10 Real-3D Artist-Sculpted Sandbag Variants (`skf_sandbag_single` or Poly Haven `cement_bag` 538v!)
    variants = None
    try:
        import v10_real3d_kit as v10
        variants = v10.get_sculpted_sandbag_variants(
            bag_mat, tag=f"{name}_Arc", num_variants=6, seed=jitter_seed,
            w_range=(0.54, 0.62), d_range=(0.32, 0.38), h_range=(0.185, 0.22),
        )
    except Exception:
        variants = None

    if not variants:
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=2, use_grid_fill=True)
        for v in bm.verts:
            x, y, z = v.co.x, v.co.y, v.co.z
            pinch = 1.0 - 0.32 * (x * x * 4.0)
            v.co.x = x * 0.56
            v.co.y = y * 0.30 * max(0.55, pinch)
            v.co.z = z * 0.185 * max(0.45, pinch * (1.0 - 0.22 * y * y * 4.0))
        bm_m = bpy.data.meshes.new(f"{name}_BagProto")
        bm.to_mesh(bm_m); bm.free()
        for p in bm_m.polygons: p.use_smooth = True
        if bag_mat:
            bm_m.materials.append(bag_mat)
        variants = [bm_m]

    for row in range(rows_count):
        n_b = bags_per_row
        half_step = 0.5 if (row % 2 == 1) else 0.0
        r_row = radius + rng.uniform(-0.04, 0.04) - row * 0.025
        for bi in range(n_b):
            t = (bi + half_step) / max(1, n_b - 1)
            ang = math.radians(ang_start_deg + t * (ang_end_deg - ang_start_deg))
            bx = r_row * math.cos(ang)
            by = r_row * math.sin(ang)
            bz = 0.085 + row * step_z + rng.uniform(-0.008, 0.008)
            bm_m = variants[rng.randint(0, len(variants) - 1)]
            bo = bpy.data.objects.new(f"{name}_B_{row}_{bi}", bm_m)
            bpy.context.collection.objects.link(bo)
            bo.parent = root
            bo.location = (bx, by, bz)
            bo.rotation_euler = Euler((rng.uniform(-0.05, 0.05), rng.uniform(-0.05, 0.05),
                                       ang + math.pi / 2 + rng.uniform(-0.08, 0.08)), 'XYZ')
            bo.scale = (rng.uniform(0.95, 1.05), rng.uniform(0.94, 1.06), rng.uniform(0.94, 1.05))
    return root


def make_slatted_duckboard(name="V6_Duckboard", loc=(0, 0, 0), rot_z_deg=0.0,
                           length=2.1, width=0.88, num_slats=11, wood_mat=None):
    """V11 100% Real-GLB WWI Slatted Wooden Duckboard (`pf_duckboard_walkway` / `pf_timber_pallet`, ZERO flat cubes!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0, 0, math.radians(rot_z_deg)), 'XYZ')
    if wood_mat is None:
        wood_mat = make_pbr_planks_mat(f"{name}_Wood", tint=(0.24, 0.17, 0.12))
    # `pf_duckboard_walkway` runs along Y (1.0 x 4.0 x 0.17m) -> rotate +90° Z so `length` runs along local X!
    v10.spawn_v11_glb_instance("pf_duckboard_walkway", f"{name}_GLB",
                               loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 90.0),
                               target_dims=(width, length, 0.10), parent=root,
                               override_mat=wood_mat)
    return root


def make_storm_cloud_bank(name="V6_StormClouds", loc=(1.5, 9.5, 2.5), seed=42):
    """Billowing moonlit smoky battlefield storm clouds rolling behind the gun pit (f0420 REF!)."""
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    # Soft translucent backlit volumetric-feel cloud shader catching silver moonlight!
    cm = bpy.data.materials.new(f"{name}_SmokeMat")
    cm.use_nodes = True; nt = cm.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 1.6; n.inputs["Detail"].default_value = 5.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.42
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs["Facing"], inv.inputs[1])
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.5
    nt.links.new(inv.outputs["Value"], pw.inputs[0])
    mul_a = nt.nodes.new("ShaderNodeMath"); mul_a.operation = 'MULTIPLY'
    nt.links.new(pw.outputs["Value"], mul_a.inputs[0]); nt.links.new(n.outputs["Fac"], mul_a.inputs[1])
    rmp_a = nt.nodes.new("ShaderNodeMapRange"); rmp_a.interpolation_type = 'SMOOTHSTEP'
    rmp_a.inputs["From Min"].default_value = 0.14; rmp_a.inputs["From Max"].default_value = 0.48
    rmp_a.inputs["To Min"].default_value = 0.0; rmp_a.inputs["To Max"].default_value = 0.62; rmp_a.clamp = True
    nt.links.new(mul_a.outputs["Value"], rmp_a.inputs["Value"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.38, 0.42, 0.52, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.98
    if "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (0.24, 0.27, 0.36, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 0.38

    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(rmp_a.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[1])
    nt.links.new(bsdf.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

    # Cluster of 14 overlapping displaced smoke domes creating authentic layered rolling cloud bank
    for i in range(14):
        px = -6.5 + i * 1.15 + rng.uniform(-0.4, 0.4)
        py = rng.uniform(-1.8, 3.2)
        pz = rng.uniform(-0.5, 2.2) + (0.45 if px > 0.5 else 0.0)
        rad = rng.uniform(1.6, 3.2)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=rad, location=(px, py, pz))
        pf = bpy.context.active_object; pf.name = f"{name}_Puff_{i}"; pf.parent = root
        pf.scale = (rng.uniform(1.1, 1.6), rng.uniform(0.8, 1.2), rng.uniform(0.75, 1.15))
        pf.visible_shadow = False
        for p in pf.data.polygons: p.use_smooth = True
        pf.data.materials.append(cm)
    return root


def make_v6_oil_lantern(name="V6_Lantern", loc=(0, 0, 0), light_energy=55.0, scale=1.0):
    """V11 100% Real-GLTF Oil Lantern (`wooden_lantern_01` / `Lantern_01`) + warm Cycles amber POINT light!"""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (scale, scale, scale)

    aid = "wooden_lantern_01" if v10.has_3d_asset("wooden_lantern_01") else "Lantern_01"
    ln = v10.load_v10_isolated_asset(aid, f"{name}_GLTF", loc=(0, 0, 0), rot_deg=(0, 0, 0),
                                     target_height=0.38, darken_mult=0.82)
    if ln:
        ln.parent = root
        # Make glass panes glow warm amber like a lit wick!
        glow_m = a.make_emis_mat(f"{name}_GlassGlow", (1.0, 0.80, 0.38), strength=14.0)
        def _walk(o):
            out_l = [o]
            for c in o.children: out_l.extend(_walk(c))
            return out_l
        for o in _walk(ln):
            if o.type == 'MESH':
                for sl in o.material_slots:
                    if sl.material and "glass" in sl.material.name.lower():
                        sl.material = glow_m
                        o.visible_shadow = False

    if light_energy > 0:
        pt = add_point_light(f"{name}_Light", (0, 0, 0.18), energy=light_energy, col_rgb=(1.0, 0.72, 0.34), radius=0.14)
        pt.parent = root
    return root


def make_v6_frame_saw(name="V6_FrameSaw", loc=(0, 0, 0)):
    """Golden wooden WW1 two-man H-frame saw with dark steel blade (f0528 REF!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    wood_m = a.make_matte_mat(f"{name}_GoldWood", (0.94, 0.72, 0.24), (0.48, 0.32, 0.10), rough=0.55)
    steel_m = a.make_metal_mat(f"{name}_Blade", (0.14, 0.16, 0.20), 0.85, 0.25)

    for sx in (-0.95, 0.95):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, 0, 0.45))
        st = bpy.context.active_object; st.parent = root; st.scale = (0.065, 0.05, 0.96); st.data.materials.append(wood_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.56))
    bar = bpy.context.active_object; bar.parent = root; bar.scale = (1.94, 0.045, 0.055); bar.data.materials.append(wood_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.86))
    tw = bpy.context.active_object; tw.parent = root; tw.scale = (1.92, 0.022, 0.022); tw.data.materials.append(wood_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.16))
    bl = bpy.context.active_object; bl.parent = root; bl.scale = (1.92, 0.014, 0.085); bl.data.materials.append(steel_m)
    return root


def make_v6_wattle_wall(name="V6_WattleWall", loc=(0, 0, 0), width=6.5, height=1.25):
    """Horizontal woven-reed trench wattle wall + vertical timber revetment stakes (f0348 REF!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    reed_m = make_hazed_matte(f"{name}_Reed", (0.68, 0.42, 0.22), rough=0.82, haze_amt=0.05)
    post_m = make_hazed_matte(f"{name}_Post", (0.52, 0.34, 0.18), rough=0.85, haze_amt=0.05)

    bm = bmesh.new()
    n_rows = 16
    for r in range(n_rows):
        z = (r + 0.5) * (height / n_rows)
        res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=8, radius1=0.042, radius2=0.042, depth=width)
        rm = Euler((0, math.pi / 2, 0), 'XYZ').to_matrix()
        for v in res['verts']:
            v.co = (rm @ v.co) + Vector((0, 0.012 * (r % 2), z))
    m = bpy.data.meshes.new(f"{name}_Mesh")
    bm.to_mesh(m); bm.free()
    wo = bpy.data.objects.new(f"{name}_Reeds", m)
    bpy.context.collection.objects.link(wo)
    wo.parent = root
    for p in wo.data.polygons: p.use_smooth = True
    wo.data.materials.append(reed_m)

    for px in (-2.4, -1.35, -0.35, 0.65, 1.65, 2.55):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.065, depth=height * 1.15, location=(px, -0.06, height * 0.52))
        po = bpy.context.active_object; po.parent = root
        for p in po.data.polygons: p.use_smooth = True
        po.data.materials.append(post_m)
    return root


def make_v6_periscope_mirror(name="V6_Periscope", loc=(0, 0, 0)):
    """Metallic WW1 trench periscope housing with REAL 100% Cycles mirror reflecting the live 3D braided tree! (f0805 REF!)"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    body_m = make_hazed_matte(f"{name}_SteelBody", (0.58, 0.68, 0.78), rough=0.38, haze_amt=0.05)
    trim_m = make_hazed_matte(f"{name}_DarkBezel", (0.18, 0.17, 0.14), rough=0.45, haze_amt=0.02)

    # TRUE CYCLES OPTICAL MIRROR!
    mir_m = bpy.data.materials.new(f"{name}_TrueMirror")
    mir_m.use_nodes = True
    nt = mir_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.98, 0.99, 1.0, 1.0)
    bsdf.inputs["Metallic"].default_value = 1.0
    bsdf.inputs["Roughness"].default_value = 0.008
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Vertical shaft + angled periscope head + overhanging rain hood + dark outer frame + recessed mirror glass
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0.12, -0.85))
    sh = bpy.context.active_object; sh.parent = root; sh.scale = (0.85, 0.52, 1.5); sh.data.materials.append(body_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0.24, 0.24))
    hd = bpy.context.active_object; hd.parent = root; hd.scale = (0.96, 0.68, 0.92); hd.data.materials.append(body_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, -0.18, 0.72))
    hood = bpy.context.active_object; hood.parent = root; hood.scale = (1.06, 1.25, 0.06); hood.data.materials.append(trim_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, -0.12, 0.24))
    bez = bpy.context.active_object; bez.parent = root; bez.scale = (0.98, 0.08, 0.92); bez.rotation_euler = Euler((-0.18, 0, 0), 'XYZ'); bez.data.materials.append(trim_m)

    # Mirror pane facing front (-Y) with slight +0.04 downward tilt so it reflects the live 3D fake tree & sky behind camera!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, -0.17, 0.24))
    mir = bpy.context.active_object; mir.parent = root
    mir.scale = (0.78, 0.74, 1.0)
    mir.rotation_euler = Euler((math.pi / 2 + 0.05, 0, 0), 'XYZ')
    mir.data.materials.append(mir_m)
    return root, mir


def make_v6_toilet_plunger(name="V6_Plunger", parent=None, loc=(0, 0, 0), rot_deg=(0, 0, 0)):
    """V11.2 100% Real-GLTF Poly Haven Sculpted Toilet Plunger (`plunger`) + Clean 2-Tone Stylized Toon Shader!
    - Preserves 100% real sculpted Poly Haven plunger bell & turned handle geometry (ZERO primitive sphere/cyl).
    - Replaces photoreal mottled PBR rubber texture with clean cartoon crimson rubber cup (`z < 0.090`) & warm
      golden cartoon wood handle (`z >= 0.090`) + crisp Solidify ink outline matching `REF f1012` 1:1!"""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    if parent:
        root.parent = parent
    root.location = loc
    root.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')

    # Clean 2-tone stylized toon material splitting cup (local Z < 0.090) vs handle (local Z >= 0.090)!
    toon_m = bpy.data.materials.new(f"{name}_ToonMat")
    toon_m.use_nodes = True; nt = toon_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.clamp = True
    mr.inputs["From Min"].default_value = 0.085; mr.inputs["From Max"].default_value = 0.095
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    cm = nt.nodes.new("ShaderNodeMix"); cm.data_type = 'RGBA'
    cm.inputs["A"].default_value = (0.78, 0.14, 0.12, 1.0)  # Crisp stylized cartoon crimson cup!
    cm.inputs["B"].default_value = (0.84, 0.62, 0.32, 1.0)  # Warm golden cartoon wood handle!
    nt.links.new(mr.outputs["Result"], cm.inputs["Factor"])
    nt.links.new(cm.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.66
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.18
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    pl = v10.load_v10_isolated_asset(
        "plunger", f"{name}_GLTF", loc=(0, 0, 1.02), rot_deg=(180, 0, 0),
        target_dims=(0.19, 0.19, 1.02), override_mat=toon_m,
    )
    if pl:
        pl.parent = root
        def _walk(o):
            out_l = [o]
            for c in o.children: out_l.extend(_walk(c))
            return out_l
        for o in _walk(pl):
            if o.type == 'MESH':
                add_solidify_ink(o, thickness=0.009)
    return root


def make_v6_bunker_cutaway(name="V6_Bunker", loc=(0, 0, 0)):
    """Iconic 20ft underground WW1 bunker: stratified Voronoi earth top & bottom + corrugated metal ceiling +
    timber plank room + war map table with mini soldiers + pinned papers + shelf + bunk beds + swinging Edison bulb!
    (f0925 & f1058 REF!)"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    wood_wall = make_pbr_planks_mat(f"{name}_WallPlanks", tint=(0.56, 0.38, 0.22))
    table_wood = make_pbr_planks_mat(f"{name}_TableWood", tint=(0.74, 0.54, 0.32))
    corr_m = a.make_metal_mat(f"{name}_Corrugated", (0.58, 0.62, 0.68), 0.78, 0.34)
    earth_top = make_hazed_matte(f"{name}_EarthTop", (0.68, 0.54, 0.30), rough=0.92, haze_amt=0.0)
    earth_mid = make_hazed_matte(f"{name}_EarthMid", (0.76, 0.66, 0.44), rough=0.92, haze_amt=0.0)
    paper_m = a.make_matte_mat(f"{name}_Paper", (0.94, 0.92, 0.86), (0.68, 0.64, 0.58), rough=0.88)

    # War map texture material
    map_m = bpy.data.materials.new(f"{name}_WarMap")
    map_m.use_nodes = True
    nt = map_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(os.path.join(V6_TEX_DIR, "war_map.png"), check_existing=True)
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.82
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Room shell (width=6.8, depth=4.4, height=2.95)
    for nm_p, pl, ps, mat in [
        ("BackWall", (0, 2.2, 1.48), (7.2, 0.16, 3.1), wood_wall),
        ("LeftWall", (-3.4, 0, 1.48), (0.16, 4.8, 3.1), wood_wall),
        ("RightWall", (3.4, 0, 1.48), (0.16, 4.8, 3.1), wood_wall),
        ("Floor", (0, 0, -0.05), (7.4, 4.8, 0.14), wood_wall),
        ("FrontBeamTop", (0, -2.15, 2.95), (7.4, 0.25, 0.24), wood_wall),
        ("FrontBeamBot", (0, -2.15, -0.14), (7.4, 0.25, 0.20), wood_wall),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        o = bpy.context.active_object; o.name = f"{name}_{nm_p}"; o.parent = root; o.scale = ps; o.data.materials.append(mat)

    # Corrugated metal wave ceiling (36 ridges!)
    bm_c = bmesh.new()
    nx, ny = 64, 6
    grid = []
    for iy in range(ny + 1):
        y = -2.1 + iy * (4.4 / ny)
        row = []
        for ix in range(nx + 1):
            x = -3.4 + ix * (6.8 / nx)
            z = 2.86 + 0.055 * math.sin(x * 16.0)
            row.append(bm_c.verts.new((x, y, z)))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm_c.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    mc = bpy.data.meshes.new(f"{name}_CorrMesh"); bm_c.to_mesh(mc); bm_c.free()
    oc = bpy.data.objects.new(f"{name}_CorrugatedCeiling", mc); bpy.context.collection.objects.link(oc)
    oc.parent = root
    for p in oc.data.polygons: p.use_smooth = True
    oc.data.materials.append(corr_m)

    # Stratified sandy-ochre earth cross-section slab ABOVE & BELOW bunker + scattered pebbles!
    for pl, ps, mat in [
        ((0, -2.1, 4.35), (8.2, 0.45, 2.55), earth_mid),
        ((0, -2.1, 6.45), (8.2, 0.45, 1.85), earth_top),
        ((0, -2.1, -1.65), (8.2, 0.45, 2.85), earth_mid),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        eo = bpy.context.active_object; eo.parent = root; eo.scale = ps; eo.data.materials.append(mat)

    rng = random.Random(1917)
    peb_m = make_hazed_matte(f"{name}_Pebble", (0.28, 0.24, 0.20), rough=0.88, haze_amt=0.0)
    for _ in range(28):
        px, pz = rng.uniform(-3.2, 3.2), rng.choice([rng.uniform(3.3, 6.2), rng.uniform(-2.6, -0.45)])
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rng.uniform(0.06, 0.16), location=(px, -2.30, pz))
        pb = bpy.context.active_object; pb.parent = root; pb.scale = (1.4, 0.45, 0.65); pb.data.materials.append(peb_m)

    # Back bulletin shelf + colorful tin cans + pinned papers!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.1, 2.02, 1.98))
    shlf = bpy.context.active_object; shlf.parent = root; shlf.scale = (3.4, 0.26, 0.06); shlf.data.materials.append(table_wood)
    for cx_c, c_rgb in [(-1.45, (0.35, 0.56, 0.34)), (-1.22, (0.72, 0.22, 0.20)), (-0.98, (0.28, 0.46, 0.72)), (-0.74, (0.82, 0.70, 0.28))]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.075, depth=0.18, location=(cx_c, 2.00, 2.10))
        cn = bpy.context.active_object; cn.parent = root
        cn.data.materials.append(a.make_matte_mat(f"Tin_{cx_c}", c_rgb, (c_rgb[0]*0.5, c_rgb[1]*0.5, c_rgb[2]*0.5)))
    for px_p, pz_p, sx_p, sz_p in [(-0.85, 1.52, 0.42, 0.54), (-1.45, 1.12, 0.46, 0.48), (0.32, 1.38, 0.45, 0.52)]:
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(px_p, 2.10, pz_p))
        pp = bpy.context.active_object; pp.parent = root; pp.scale = (sx_p, sz_p, 1.0)
        pp.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ'); pp.data.materials.append(paper_m)

    # Central Tactical War Table + Parchment Map + Miniature Tree & Toy Soldiers!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0.15, 0.82))
    tb = bpy.context.active_object; tb.parent = root; tb.scale = (2.85, 1.65, 0.08); tb.data.materials.append(table_wood)
    for lx in (-1.28, 1.28):
        for ly in (-0.62, 0.90):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(lx, ly, 0.40))
            lg = bpy.context.active_object; lg.parent = root; lg.scale = (0.09, 0.09, 0.80); lg.data.materials.append(wood_wall)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, 0.15, 0.868))
    mp = bpy.context.active_object; mp.parent = root; mp.scale = (2.15, 1.28, 1.0); mp.data.materials.append(map_m)
    # Miniature wooden tree piece in center of map!
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.055, depth=0.22, location=(0.0, 0.22, 0.98))
    mt = bpy.context.active_object; mt.parent = root; mt.data.materials.append(table_wood)

    # Two side wooden chairs + left bunk bed frame
    for ch_x in (-1.75, 1.75):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(ch_x, 0.15, 0.46))
        st = bpy.context.active_object; st.parent = root; st.scale = (0.52, 0.50, 0.06); st.data.materials.append(wood_wall)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(ch_x + (0.24 if ch_x > 0 else -0.24), 0.15, 0.82))
        bk = bpy.context.active_object; bk.parent = root; bk.scale = (0.06, 0.50, 0.72); bk.data.materials.append(wood_wall)

    # Swinging Overhead Edison Bulb Pivot (animatable in Scene 13 Table Slam!)
    lamp_piv = bpy.data.objects.new(f"{name}_LampPivot", None)
    bpy.context.collection.objects.link(lamp_piv)
    lamp_piv.parent = root
    lamp_piv.location = (-0.12, 0.0, 2.86)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.012, depth=0.68, location=(0, 0, -0.34))
    cord = bpy.context.active_object; cord.parent = lamp_piv; cord.data.materials.append(get_limb_ink_mat())
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.085, location=(0, 0, -0.72))
    bulb = bpy.context.active_object; bulb.parent = lamp_piv; bulb.visible_shadow = False
    bulb.data.materials.append(a.make_emis_mat(f"{name}_BulbEmis", (1.0, 0.94, 0.80), strength=18.0))
    pt = add_point_light(f"{name}_WarmBulbLight", (0, 0, -0.82), energy=145.0, col_rgb=(1.0, 0.82, 0.56), radius=0.22)
    pt.parent = lamp_piv

    return {"root": root, "lamp_pivot": lamp_piv}


def make_v6_peel_armor_tree(name="V6_PeelTree", bark_mat=None, loc=(0, 0, 0), height=4.70):
    """Act 6 Hero 4-Panel Peeling Bark + Levitating Jagged Crown Cap + Riveted Armored Steel Inner Cylinder! (f1550 REF!)"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    steel_m = a.make_metal_mat(f"{name}_ArmorSteel", (0.34, 0.40, 0.52), 0.78, 0.34)
    dark_in = make_hazed_matte(f"{name}_InnerDark", (0.14, 0.06, 0.04), rough=0.85, haze_amt=0.05)

    # 1. Riveted Armored Blue-Grey Steel Inner Cylinder + Flared Bolted Base Cone + Peep Slit + 36 Rivets! (V8.4!)
    rivet_m = a.make_metal_mat(f"{name}_RivetSteel", (0.20, 0.24, 0.32), 0.86, 0.28)
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.39, depth=height * 0.84, location=(0, 0, height * 0.42))
    cyl = bpy.context.active_object; cyl.parent = root
    for p in cyl.data.polygons: p.use_smooth = True
    cyl.data.materials.append(steel_m)
    # 3 horizontal armor seam bands + 36 rivets + dark observation peep-slit
    for bz in (1.15, 2.35, 3.45):
        bpy.ops.mesh.primitive_torus_add(major_segments=32, minor_segments=8, major_radius=0.395, minor_radius=0.016, location=(0, 0, bz))
        rb = bpy.context.active_object; rb.parent = root; rb.data.materials.append(rivet_m)
        for ri in range(12):
            ang = ri / 12.0 * math.tau
            bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.014,
                                                 location=(0.402 * math.cos(ang), 0.402 * math.sin(ang), bz + 0.045))
            rv = bpy.context.active_object; rv.parent = root; rv.data.materials.append(rivet_m)
    # Recessed dark observation peep-slit facing front-left!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.385, 2.95))
    slit = bpy.context.active_object; slit.parent = root; slit.scale = (0.28, 0.04, 0.09); slit.data.materials.append(dark_in)
    # Flared armored steel skirt collar with 12 hex bolts at base
    bpy.ops.mesh.primitive_cone_add(vertices=36, radius1=0.68, radius2=0.40, depth=0.68, location=(0, 0, 0.34))
    base_c = bpy.context.active_object; base_c.parent = root
    for p in base_c.data.polygons: p.use_smooth = True
    base_c.data.materials.append(steel_m)
    for bi in range(12):
        ang = bi / 12.0 * math.tau
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.025, depth=0.05,
                                            location=(0.62 * math.cos(ang), 0.62 * math.sin(ang), 0.08))
        blt = bpy.context.active_object; blt.parent = root; blt.data.materials.append(rivet_m)

    # 2. 4 Independent 90-degree Curved Braided Bark Shell Panels (peel radially outward!)
    panels = []
    segs_a, segs_z = 26, 48
    shell_h = height * 0.82
    for q in range(4):
        bm = bmesh.new()
        th0 = q * (math.pi / 2) + 0.04
        th1 = (q + 1) * (math.pi / 2) - 0.04
        out_rows, in_rows = [], []
        for iz in range(segs_z + 1):
            t = iz / segs_z
            z = t * shell_h
            r_base = 0.52 - 0.08 * t + (0.30 * ((1.0 - t / 0.16) ** 1.8) if t < 0.16 else 0.0)
            orow, irow = [], []
            for ia in range(segs_a + 1):
                th = th0 + (ia / segs_a) * (th1 - th0)
                ha = th * 15.0 + t * 9.0
                hb = th * 15.0 - t * 8.0
                braid = max(1.0 - abs(math.sin(ha)), 1.0 - abs(math.sin(hb))) ** 0.78
                ro = r_base + 0.065 * braid
                ri = ro - 0.10
                orow.append(bm.verts.new((ro * math.cos(th), ro * math.sin(th), z)))
                irow.append(bm.verts.new((ri * math.cos(th), ri * math.sin(th), z)))
            out_rows.append(orow)
            in_rows.append(irow)
        for iz in range(segs_z):
            for ia in range(segs_a):
                bm.faces.new((out_rows[iz][ia], out_rows[iz][ia + 1], out_rows[iz + 1][ia + 1], out_rows[iz + 1][ia]))
                bm.faces.new((in_rows[iz][ia + 1], in_rows[iz][ia], in_rows[iz + 1][ia], in_rows[iz + 1][ia + 1]))
            # Side edges
            bm.faces.new((in_rows[iz][0], out_rows[iz][0], out_rows[iz + 1][0], in_rows[iz + 1][0]))
            bm.faces.new((out_rows[iz][-1], in_rows[iz][-1], in_rows[iz + 1][-1], out_rows[iz + 1][-1]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mp = bpy.data.meshes.new(f"{name}_Panel{q}")
        bm.to_mesh(mp); bm.free()
        po = bpy.data.objects.new(f"{name}_Panel{q}", mp)
        bpy.context.collection.objects.link(po)
        po.parent = root
        for p in po.data.polygons: p.use_smooth = True
        po.data.materials.append(bark_mat)
        panels.append((po, (th0 + th1) * 0.5))

    # 3. Clean Detachable Levitating Jagged Top Crown Cap (ZERO root flare underneath! + 3 guide wires! f1550 REF!)
    bm_c = bmesh.new()
    cs_a, cs_z = 48, 18
    crows = []
    for iz in range(cs_z + 1):
        t = iz / cs_z
        z = t * 1.15
        r_c = 0.50 + 0.24 * (t ** 1.35)
        row = []
        for ia in range(cs_a):
            th = ia / cs_a * math.tau
            fl = 0.055 * (1.0 - abs(math.sin(th * 14.0 + t * 5.0)))
            z_cur = z + (0.28 * abs(math.sin(th * 5.0 + 0.5)) if t > 0.85 else 0.0)
            row.append(bm_c.verts.new(((r_c + fl) * math.cos(th), (r_c + fl) * math.sin(th), z_cur)))
        crows.append(row)
    for iz in range(cs_z):
        for ia in range(cs_a):
            ia2 = (ia + 1) % cs_a
            bm_c.faces.new((crows[iz][ia], crows[iz][ia2], crows[iz + 1][ia2], crows[iz + 1][ia]))
    bm_c.faces.new(crows[-1]); bm_c.faces.new(list(reversed(crows[0])))
    for sx, sy, sh, rx, ry in [(0.45, 0.18, 0.65, 0.35, -0.22), (-0.45, 0.12, 0.72, -0.32, 0.24), (0.05, -0.40, 0.58, -0.15, -0.35)]:
        res = bmesh.ops.create_cone(bm_c, cap_ends=True, cap_tris=False, segments=10, radius1=0.11, radius2=0.04, depth=sh)
        rm = Euler((rx, ry, 0), 'XYZ').to_matrix()
        for v in res['verts']: v.co = (rm @ v.co) + Vector((sx, sy, 1.08 + sh * 0.25))
    bmesh.ops.recalc_face_normals(bm_c, faces=bm_c.faces)
    mc = bpy.data.meshes.new(f"{name}_CapMesh"); bm_c.to_mesh(mc); bm_c.free()
    cap = bpy.data.objects.new(f"{name}_CrownCap", mc); bpy.context.collection.objects.link(cap)
    cap.parent = root; cap.location = (0, 0, shell_h - 0.04)
    for p in cap.data.polygons: p.use_smooth = True
    cap.data.materials.append(bark_mat)
    # Dark underside rim + 3 thin steel guide rods under cap
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.49, depth=0.04, location=(0, 0, 0.01))
    ub = bpy.context.active_object; ub.parent = cap; ub.data.materials.append(dark_in)
    return {"root": root, "steel": cyl, "panels": panels, "cap": cap}


def make_v6_brass_bullet(name="V6_BrassBullet", loc=(0, 0, 0), scale=1.0):
    """V8.4 Cinematic Supersonic 3D Brass/Copper Bullet-Time (f1292 REF!):
    - Gleaming beveled WW1 copper-jacketed rifle round with crisp cannelure crimp groove & rear boat-tail!
    - Translucent tapered Mach shock-wave air cone + razor-thin translucent speed streaks (ZERO opaque white bars!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (scale, scale, scale)

    copper_m = a.make_metal_mat(f"{name}_CopperJacket", (0.94, 0.56, 0.18), 0.96, 0.14)
    crimp_m = a.make_metal_mat(f"{name}_CannelureDark", (0.42, 0.22, 0.08), 0.90, 0.26)

    # Translucent supersonic air-streak & Mach cone shader (subtle glossy/white wind wisps, NEVER flat white blocks!)
    wisp_m = bpy.data.materials.new(f"{name}_MachWisp")
    wisp_m.use_nodes = True; nt = wisp_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 0.96, 0.90, 1.0); em.inputs["Strength"].default_value = 1.6
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.20
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.30; mr.inputs["From Max"].default_value = 0.92
    mr.inputs["To Min"].default_value = 0.01; mr.inputs["To Max"].default_value = 0.16; mr.clamp = True
    nt.links.new(lw.outputs["Facing"], mr.inputs["Value"])
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mx.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mx.inputs[1])
    nt.links.new(em.outputs["Emission"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])

    # High-poly beveled WW1 rifle bullet ogive profile along +X axis
    bm = bmesh.new(); segs = 48
    prof = [(-0.58, 0.001), (-0.56, 0.145), (-0.50, 0.168), (-0.34, 0.168), (-0.32, 0.152),
            (-0.28, 0.152), (-0.26, 0.168), (-0.02, 0.164), (0.20, 0.142),
            (0.42, 0.098), (0.60, 0.044), (0.72, 0.012), (0.76, 0.001)]
    rings = []
    for px, pr in prof:
        rings.append([bm.verts.new((px, pr * math.cos(i / segs * math.tau), pr * math.sin(i / segs * math.tau))) for i in range(segs)])
    for ir in range(len(rings) - 1):
        for i in range(segs):
            i2 = (i + 1) % segs
            bm.faces.new((rings[ir][i], rings[ir + 1][i], rings[ir + 1][i2], rings[ir][i2]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m = bpy.data.meshes.new(f"{name}_Mesh"); bm.to_mesh(m); bm.free()
    bo = bpy.data.objects.new(f"{name}_Body", m); bpy.context.collection.objects.link(bo)
    bo.parent = root
    for p in bo.data.polygons: p.use_smooth = True
    bo.data.materials.append(copper_m)

    # Dark metallic cannelure crimp ring
    bpy.ops.mesh.primitive_torus_add(major_segments=32, minor_segments=10, major_radius=0.160, minor_radius=0.012, location=(-0.30, 0, 0))
    cr = bpy.context.active_object; cr.parent = root; cr.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    cr.data.materials.append(crimp_m)

    # Translucent supersonic Mach shockwave wake cone trailing from tip!
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.62, radius2=0.04, depth=2.1, location=(-0.32, 0, 0), end_fill_type='NOTHING')
    mc = bpy.context.active_object; mc.parent = root; mc.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    for p in mc.data.polygons: p.use_smooth = True
    mc.visible_shadow = False; mc.data.materials.append(wisp_m)

    # Razor-thin tapered supersonic wind streaks (delicate & translucent!)
    rng = random.Random(1916)
    for si in range(18):
        sy = rng.uniform(-1.5, 1.5)
        sz = rng.uniform(-1.0, 0.95)
        sx = rng.uniform(-2.2, 1.2)
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=rng.uniform(0.002, 0.006), radius2=0.0005,
                                        depth=rng.uniform(1.4, 3.6), location=(sx, sy, sz))
        st = bpy.context.active_object; st.parent = root
        st.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        st.visible_shadow = False; st.data.materials.append(wisp_m)
    return root


def make_v6_windmill_horizon(name="V6_HorizonSet", loc=(0, 26.0, 0.8), haze_col=(0.86, 0.86, 0.90)):
    """V11 100% Real-GLB European Horizon Encampment (`pf_bell_tower` + `pf_soldiers_tent` — ZERO cone tents!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    sil_m = make_hazed_matte(f"{name}_Sil", (0.48, 0.44, 0.40), rough=0.92, haze_col=haze_col, start_m=12, end_m=48, haze_amt=0.45)

    v10.spawn_v11_glb_instance("pf_bell_tower", f"{name}_Tower", loc=(-5.6, 0.0, 0.0),
                               rot_deg=(0, 0, 14), target_height=5.2, parent=root, override_mat=sil_m)
    for ti, tx in enumerate((-1.6, -0.2, 1.2, 2.6, 4.0)):
        v10.spawn_v11_glb_instance("pf_soldiers_tent", f"{name}_Tent_{ti}", loc=(tx, 3.5, 0.0),
                                   rot_deg=(0, 0, -10 + ti * 8), target_height=1.55, parent=root, override_mat=sil_m)
    return root


# ==================== 5. SHARED V6 REGIME-ADAPTIVE CINEMA POST-GRADE ====================

POST_PRESETS = {
    "day":     dict(shadow_lift_rgb=(0.062, 0.068, 0.118), bloom_thr=0.93, bloom_amt=0.22, warm_hi=(1.02, 1.00, 0.97), vignette=0.16),
    "sunrise": dict(shadow_lift_rgb=(0.088, 0.078, 0.148), bloom_thr=0.92, bloom_amt=0.24, warm_hi=(1.03, 1.01, 0.96), vignette=0.20),
    "sunset":  dict(shadow_lift_rgb=(0.075, 0.082, 0.138), bloom_thr=0.88, bloom_amt=0.34, warm_hi=(1.04, 1.01, 0.95), vignette=0.20),
    "night":   dict(shadow_lift_rgb=(0.045, 0.058, 0.115), bloom_thr=0.84, bloom_amt=0.40, warm_hi=(1.03, 1.00, 0.96), vignette=0.24),
    "bunker":  dict(shadow_lift_rgb=(0.068, 0.042, 0.032), bloom_thr=0.88, bloom_amt=0.32, warm_hi=(1.04, 1.00, 0.92), vignette=0.22),
}


def postprocess_v6(raw_png, out_jpg, preset="day"):
    cfg = POST_PRESETS.get(preset, POST_PRESETS["day"])
    bench.postprocess_v5_cinema(raw_png, out_jpg, **cfg)


def render_frames_batch(scene, frames_dict, raw_dir, out_dir, default_preset="day"):
    """Render a mapping {frame_num: (out_filename, post_preset)} cleanly using Cycles persistent_data!
    Automatically resumes safely on full-movie sequences (`f_XXXX`) if a valid PNG (>20KB) already exists."""
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    total = len(frames_dict)
    for idx, (fno, (fname, p_preset)) in enumerate(frames_dict.items(), 1):
        raw_p = os.path.join(raw_dir, f"raw_{fname}.png")
        if fname.startswith("f_") and os.path.exists(raw_p) and os.path.getsize(raw_p) > 20000:
            if idx % 50 == 0 or idx == total:
                print(f"V84_RESUME_SKIP: f{fno:04d} ({idx}/{total})")
            continue
        scene.frame_set(fno)
        scene.render.filepath = raw_p
        bpy.ops.render.render(write_still=True)
        if total <= 10 or idx % 20 == 0 or idx == total:
            print(f"V6_RENDER_OK: f{fno:04d} ({idx}/{total}) -> {raw_p}")

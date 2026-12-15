"""V9v4 STUDIO ENVIRONMENT LOOK-DEV ENGINE for Blender 5.3 Cycles RTX OPTIX.
Reusable across ALL Acts 1-6 & future PVM videos — closes ALL 6 environment craft gaps measured vs 1080p Ricks Clips:
  1. `setup_v9_day_world`: Calibrated steel-azure sky (`Shadow B/R ~3.2`) + 2-tone painterly cumulus clouds
     with bold lavender-indigo bellies + glossy sky reflection for natural puddles!
  2. `make_v9_wet_clay_puddle_mat`: Unified height-blended wet-clay -> glossy wet rim -> mirror puddle shader
     (ZERO hard polygon blue cutouts!) + sculpted foreground cloud-shadow gobo for dramatic wide-shot depth!
  3. `make_v9_crisp_bark_mat`: High-frequency vertical bark fiber + `AmbientOcclusion × Pointiness` deep dark crevices
     vs bright sunlit warm-oat ridges (`Edge` 3x sharper!).
  4. `make_v9_distant_war_skyline` & `make_v9_diagonal_smoke_plume`: Low dark war-torn European ruins blended into
     violet horizon haze + true slanted volumetric smoke streaks (ZERO bright cartoon barns/balloons!).
  5. `make_v9_dense_wire_field`: Multi-row dense reddish-brown wooden pickets + sagging wire strands + far grey-green plain.
  6. `make_v9_coarse_burlap_mat`, `add_v9_shadow_gobo`, `add_v9_golden_parapet_haze`: Cool-shaded trench interior,
     coarse textured FG burlap sandbags, and cinematic golden backlight haze behind parapet!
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
for p in (MOVIE_DIR, HYBRID_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import v6_core as v6


# ==================== 1. CALIBRATED 2-TONE PAINTERLY DAY SKY (`Shadow B/R ~3.2`) ====================

def setup_v9_day_world(glossy_reflects_sky=True, env_strength=0.30, vivid_cobalt=False):
    """V9v4 Calibrated Ricks Clips Day World:
    - Steel-azure or vivid royal-cobalt sky (`vivid_cobalt=True` for crisp Act 1 Ricks azure openings!)
    - Bold 2-tone stylized cumulus clouds: bright cream tops + deep lavender-indigo undersides!
    - Glossy rays reflect actual painterly sky & clouds so unified wet-clay puddles gleam naturally!"""
    w = v6.setup_v6_world("day_sweeping", glossy_reflects_sky=glossy_reflects_sky)
    nt = w.node_tree
    for nd in nt.nodes:
        # Refine sky gradient: steel-azure default OR crisp Ricks Clips cobalt-azure (`vivid_cobalt=True`)!
        if nd.type == 'VALTORGB' and len(nd.color_ramp.elements) == 3:
            if vivid_cobalt:
                nd.color_ramp.elements[0].position = 0.0
                nd.color_ramp.elements[0].color = (0.82, 0.87, 0.96, 1.0)
                nd.color_ramp.elements[1].position = 0.22
                nd.color_ramp.elements[1].color = (0.20, 0.44, 0.86, 1.0)
                nd.color_ramp.elements[2].position = 0.62
                nd.color_ramp.elements[2].color = (0.045, 0.22, 0.78, 1.0)
            else:
                nd.color_ramp.elements[0].position = 0.0
                nd.color_ramp.elements[0].color = (0.86, 0.85, 0.90, 1.0)
                nd.color_ramp.elements[1].position = 0.28
                nd.color_ramp.elements[1].color = (0.34, 0.48, 0.78, 1.0)
                nd.color_ramp.elements[2].position = 0.72
                nd.color_ramp.elements[2].color = (0.11, 0.30, 0.70, 1.0)
        # Deepen cloud belly undersides into iconic lavender-indigo 2-tone blocks!
        elif nd.type == 'MIX' and nd.data_type == 'RGBA':
            a_col = tuple(nd.inputs["A"].default_value)[:3]
            b_col = tuple(nd.inputs["B"].default_value)[:3]
            if 0.30 <= a_col[0] <= 0.46 and 0.55 <= a_col[2] <= 0.72 and b_col[0] > 0.90:
                nd.inputs["A"].default_value = (0.34, 0.36, 0.54, 1.0) if vivid_cobalt else (0.30, 0.31, 0.46, 1.0)
                nd.inputs["B"].default_value = (0.98, 0.975, 0.99, 1.0) if vivid_cobalt else (0.96, 0.955, 0.975, 1.0)
        # Crisp cloud islands (`vivid_cobalt`: ~45% sculpted clouds showing generous royal-blue sky!)
        elif nd.type == 'MAP_RANGE' and abs(nd.inputs["From Min"].default_value - 0.415) < 0.02:
            if vivid_cobalt:
                nd.inputs["From Min"].default_value = 0.420
                nd.inputs["From Max"].default_value = 0.488
            else:
                nd.inputs["From Min"].default_value = 0.375
                nd.inputs["From Max"].default_value = 0.465
        elif nd.type == 'BACKGROUND' and abs(nd.inputs["Strength"].default_value - 0.28) < 0.06:
            nd.inputs["Strength"].default_value = env_strength
    return w


# ==================== 2. UNIFIED HEIGHT-BLENDED WET CLAY + PUDDLE SHADER ====================

def make_v9_wet_clay_puddle_mat(name="V9_WetClayPuddle", puddle_z=-0.125,
                                dry_col=(0.24, 0.108, 0.074), wet_col=(0.072, 0.044, 0.050),
                                water_col=(0.038, 0.054, 0.088),
                                haze_col=(0.68, 0.70, 0.80), haze_start=12.0, haze_end=56.0, haze_amt=0.40):
    """Unified Height-Blended Clay-to-Puddle Shader (ZERO hard polygon water seams & ZERO chrome flat floor!):
    - Below `puddle_z`: Mirror-smooth rainwater puddle (`Roughness=0.032, Coat=0.88`) reflecting painterly sky!
    - Narrow damp rim (`puddle_z .. puddle_z+0.062m`): Darker damp clay transition (`Roughness 0.24->0.64`)!
    - Above rim (`z > puddle_z+0.062m`): Velvety matte sculpted terracotta-brown clay (`Roughness=0.64, Coat=0.0`)!
    """
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom.outputs["Position"], sep.inputs["Vector"])

    # Macro organic irregularity breaking up exact Z contour so puddle edges feel organic!
    n_macro = nt.nodes.new("ShaderNodeTexNoise")
    n_macro.inputs["Scale"].default_value = 0.38; n_macro.inputs["Detail"].default_value = 4.0
    n_macro.inputs["Roughness"].default_value = 0.52
    nt.links.new(geom.outputs["Position"], n_macro.inputs["Vector"])

    # Micro sculpted clay undulations (silky clay look — NO sandy firefly noise!)
    n_clay = nt.nodes.new("ShaderNodeTexNoise")
    n_clay.inputs["Scale"].default_value = 2.4; n_clay.inputs["Detail"].default_value = 3.0
    n_clay.inputs["Roughness"].default_value = 0.45
    nt.links.new(geom.outputs["Position"], n_clay.inputs["Vector"])

    # Multi-scale organic edge perturbation: Z + (n_macro - 0.5) * 0.055 + (n_clay - 0.5) * 0.018
    sub_n = nt.nodes.new("ShaderNodeMath"); sub_n.operation = 'SUBTRACT'; sub_n.inputs[1].default_value = 0.5
    nt.links.new(n_macro.outputs["Fac"], sub_n.inputs[0])
    mul_n = nt.nodes.new("ShaderNodeMath"); mul_n.operation = 'MULTIPLY'; mul_n.inputs[1].default_value = 0.055
    nt.links.new(sub_n.outputs["Value"], mul_n.inputs[0])
    sub_c = nt.nodes.new("ShaderNodeMath"); sub_c.operation = 'SUBTRACT'; sub_c.inputs[1].default_value = 0.5
    nt.links.new(n_clay.outputs["Fac"], sub_c.inputs[0])
    mul_c = nt.nodes.new("ShaderNodeMath"); mul_c.operation = 'MULTIPLY'; mul_c.inputs[1].default_value = 0.018
    nt.links.new(sub_c.outputs["Value"], mul_c.inputs[0])
    z_p0 = nt.nodes.new("ShaderNodeMath"); z_p0.operation = 'ADD'
    nt.links.new(sep.outputs["Z"], z_p0.inputs[0]); nt.links.new(mul_n.outputs["Value"], z_p0.inputs[1])
    z_pert = nt.nodes.new("ShaderNodeMath"); z_pert.operation = 'ADD'
    nt.links.new(z_p0.outputs["Value"], z_pert.inputs[0]); nt.links.new(mul_c.outputs["Value"], z_pert.inputs[1])

    # Mask 1: Organic Rainwater Puddle Factor (soft irregular mud-to-water blend over 4.2cm — ZERO hard circular decals!)
    wat_mr = nt.nodes.new("ShaderNodeMapRange"); wat_mr.interpolation_type = 'SMOOTHSTEP'
    wat_mr.inputs["From Min"].default_value = puddle_z - 0.008
    wat_mr.inputs["From Max"].default_value = puddle_z + 0.036
    wat_mr.inputs["To Min"].default_value = 1.0; wat_mr.inputs["To Max"].default_value = 0.0; wat_mr.clamp = True
    nt.links.new(z_pert.outputs["Value"], wat_mr.inputs["Value"])

    # Mask 2: Rich Damp Dark-Chocolate Mud Rim (13.5cm around rainwater pools!)
    wet_mr = nt.nodes.new("ShaderNodeMapRange"); wet_mr.interpolation_type = 'SMOOTHSTEP'
    wet_mr.inputs["From Min"].default_value = puddle_z + 0.006
    wet_mr.inputs["From Max"].default_value = puddle_z + 0.138
    wet_mr.inputs["To Min"].default_value = 1.0; wet_mr.inputs["To Max"].default_value = 0.0; wet_mr.clamp = True
    nt.links.new(z_pert.outputs["Value"], wet_mr.inputs["Value"])

    # Base clay variation (terracotta ridges vs darker wet-earth patches)
    clay_mix = nt.nodes.new("ShaderNodeMix"); clay_mix.data_type = 'RGBA'
    clay_mix.inputs["A"].default_value = (dry_col[0] * 0.64, dry_col[1] * 0.64, dry_col[2] * 0.74, 1.0)
    clay_mix.inputs["B"].default_value = (*dry_col, 1.0)
    nt.links.new(n_macro.outputs["Fac"], clay_mix.inputs["Factor"])

    # Blend dry clay -> saturated dark wet rim -> dark muddy-brown rainwater base (never bright neon blue paint!)
    c_wet = nt.nodes.new("ShaderNodeMix"); c_wet.data_type = 'RGBA'
    nt.links.new(wet_mr.outputs["Result"], c_wet.inputs["Factor"])
    nt.links.new(clay_mix.outputs["Result"], c_wet.inputs["A"])
    c_wet.inputs["B"].default_value = (*wet_col, 1.0)

    mud_wat_col = (
        water_col[0] * 0.45 + wet_col[0] * 0.55,
        water_col[1] * 0.42 + wet_col[1] * 0.55,
        water_col[2] * 0.40 + wet_col[2] * 0.55,
        1.0,
    )
    c_wat = nt.nodes.new("ShaderNodeMix"); c_wat.data_type = 'RGBA'
    nt.links.new(wat_mr.outputs["Result"], c_wat.inputs["Factor"])
    nt.links.new(c_wet.outputs["Result"], c_wat.inputs["A"])
    c_wat.inputs["B"].default_value = mud_wat_col

    # Distance atmospheric perspective haze (keeps far horizon soft violet-blue!)
    cam_d = nt.nodes.new("ShaderNodeCameraData")
    hz_mr = nt.nodes.new("ShaderNodeMapRange"); hz_mr.interpolation_type = 'SMOOTHSTEP'
    hz_mr.inputs["From Min"].default_value = haze_start; hz_mr.inputs["From Max"].default_value = haze_end
    hz_mr.inputs["To Min"].default_value = 0.0; hz_mr.inputs["To Max"].default_value = haze_amt; hz_mr.clamp = True
    nt.links.new(cam_d.outputs["View Z Depth"], hz_mr.inputs["Value"])

    c_fin = nt.nodes.new("ShaderNodeMix"); c_fin.data_type = 'RGBA'
    nt.links.new(hz_mr.outputs["Result"], c_fin.inputs["Factor"])
    nt.links.new(c_wat.outputs["Result"], c_fin.inputs["A"])
    c_fin.inputs["B"].default_value = (*haze_col, 1.0)
    nt.links.new(c_fin.outputs["Result"], bsdf.inputs["Base Color"])

    # Smooth continuous Roughness: 0.68 (velvety matte terracotta clay) -> 0.28 (damp rim) -> 0.068 (organic muddy rainwater!)
    r_wet = nt.nodes.new("ShaderNodeMapRange")
    r_wet.inputs["From Min"].default_value = 0.0; r_wet.inputs["From Max"].default_value = 1.0
    r_wet.inputs["To Min"].default_value = 0.68; r_wet.inputs["To Max"].default_value = 0.28; r_wet.clamp = True
    nt.links.new(wet_mr.outputs["Result"], r_wet.inputs["Value"])

    r_fin = nt.nodes.new("ShaderNodeMix"); r_fin.data_type = 'FLOAT'
    nt.links.new(wat_mr.outputs["Result"], r_fin.inputs["Factor"])
    nt.links.new(r_wet.outputs["Result"], r_fin.inputs["A"])
    r_fin.inputs["B"].default_value = 0.068
    nt.links.new(r_fin.outputs["Result"], bsdf.inputs["Roughness"])

    if "Specular IOR Level" in bsdf.inputs:
        sp_rim = nt.nodes.new("ShaderNodeMix"); sp_rim.data_type = 'FLOAT'
        nt.links.new(wet_mr.outputs["Result"], sp_rim.inputs["Factor"])
        sp_rim.inputs["A"].default_value = 0.20; sp_rim.inputs["B"].default_value = 0.42
        sp_fin = nt.nodes.new("ShaderNodeMix"); sp_fin.data_type = 'FLOAT'
        nt.links.new(wat_mr.outputs["Result"], sp_fin.inputs["Factor"])
        nt.links.new(sp_rim.outputs["Result"], sp_fin.inputs["A"])
        sp_fin.inputs["B"].default_value = 0.62
        nt.links.new(sp_fin.outputs["Result"], bsdf.inputs["Specular IOR Level"])
    if "Coat Weight" in bsdf.inputs:
        # Realistic muddy rainwater clearcoat (soft sky gleam without turning into neon blue chrome!)
        coat_mul = nt.nodes.new("ShaderNodeMath"); coat_mul.operation = 'MULTIPLY'; coat_mul.inputs[1].default_value = 0.58
        nt.links.new(wat_mr.outputs["Result"], coat_mul.inputs[0])
        nt.links.new(coat_mul.outputs["Value"], bsdf.inputs["Coat Weight"])
        bsdf.inputs["Coat Roughness"].default_value = 0.075

    # 3-Scale Tactile Battlefield Mud & Gravel Micro-Relief (pebbles + fine dirt grain; flattens cleanly inside puddles!)
    n_gravel = nt.nodes.new("ShaderNodeTexVoronoi"); n_gravel.inputs["Scale"].default_value = 18.0
    nt.links.new(geom.outputs["Position"], n_gravel.inputs["Vector"])
    n_grain = nt.nodes.new("ShaderNodeTexNoise")
    n_grain.inputs["Scale"].default_value = 46.0; n_grain.inputs["Detail"].default_value = 10.0; n_grain.inputs["Roughness"].default_value = 0.72
    nt.links.new(geom.outputs["Position"], n_grain.inputs["Vector"])

    # Combine macro clay undulation + Voronoi pebbles + fine soil grain into rich bump & subtle pebble color mottling!
    h_mix1 = nt.nodes.new("ShaderNodeMath"); h_mix1.operation = 'MULTIPLY_ADD'; h_mix1.inputs[1].default_value = 0.45
    nt.links.new(n_gravel.outputs["Distance"], h_mix1.inputs[0]); nt.links.new(n_clay.outputs["Fac"], h_mix1.inputs[2])
    h_mix2 = nt.nodes.new("ShaderNodeMath"); h_mix2.operation = 'MULTIPLY_ADD'; h_mix2.inputs[1].default_value = 0.35
    nt.links.new(n_grain.outputs["Fac"], h_mix2.inputs[0]); nt.links.new(h_mix1.outputs["Value"], h_mix2.inputs[2])

    inv_wat = nt.nodes.new("ShaderNodeMath"); inv_wat.operation = 'SUBTRACT'; inv_wat.inputs[0].default_value = 1.0
    nt.links.new(wat_mr.outputs["Result"], inv_wat.inputs[1])
    bmp_str = nt.nodes.new("ShaderNodeMath"); bmp_str.operation = 'MULTIPLY'; bmp_str.inputs[1].default_value = 0.36
    nt.links.new(inv_wat.outputs["Value"], bmp_str.inputs[0])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Distance"].default_value = 0.035
    nt.links.new(bmp_str.outputs["Value"], bmp.inputs["Strength"])
    nt.links.new(h_mix2.outputs["Value"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


# ==================== 3. HIGH-CONTRAST CRISP BARK SHADER (`AO × Pointiness`, 3x Edge!) ====================

def make_v9_crisp_bark_mat(name="V9_CrispBark", ridge_col=(0.66, 0.51, 0.31),
                           crevice_col=(0.016, 0.012, 0.018), haze_col=(0.76, 0.80, 0.90),
                           haze_start=14.0, haze_end=58.0, haze_amt=0.28):
    """High-Frequency Crisp Ricks Clips Bark Shader:
    - Uses Cycles `AmbientOcclusion` + stretched vertical bark fibers + deep micro-bump (`Strength=0.64`)
      to carve razor-sharp dark crevices (`RGB ~18,14,20`) between sunlit warm-oat ridges (`Luma ~116`)!"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (26.0, 26.0, 2.8)   # Crisp fine vertical bark grain striations!
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    # Sharp vertical fibrous bark ridges
    n_fib = nt.nodes.new("ShaderNodeTexNoise")
    n_fib.inputs["Scale"].default_value = 3.2; n_fib.inputs["Detail"].default_value = 12.0
    n_fib.inputs["Roughness"].default_value = 0.76; n_fib.inputs["Distortion"].default_value = 0.32
    nt.links.new(mp.outputs["Vector"], n_fib.inputs["Vector"])

    # Real Cycles Ambient Occlusion darkening deep geometric flutes sharply!
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 0.30

    # Crisp contrast curve on AO (pushes flute bottoms to deep ink shadow!)
    ao_rmp = nt.nodes.new("ShaderNodeMapRange"); ao_rmp.interpolation_type = 'SMOOTHSTEP'
    ao_rmp.inputs["From Min"].default_value = 0.38; ao_rmp.inputs["From Max"].default_value = 0.88; ao_rmp.clamp = True
    nt.links.new(ao.outputs["AO"], ao_rmp.inputs["Value"])

    # Combine AO * stretched fiber value -> dramatic striped ridge-vs-crevice mask
    fib_rmp = nt.nodes.new("ShaderNodeMapRange"); fib_rmp.interpolation_type = 'SMOOTHSTEP'
    fib_rmp.inputs["From Min"].default_value = 0.30; fib_rmp.inputs["From Max"].default_value = 0.70; fib_rmp.clamp = True
    nt.links.new(n_fib.outputs["Fac"], fib_rmp.inputs["Value"])

    comb = nt.nodes.new("ShaderNodeMath"); comb.operation = 'MULTIPLY'
    nt.links.new(ao_rmp.outputs["Result"], comb.inputs[0])
    nt.links.new(fib_rmp.outputs["Result"], comb.inputs[1])

    col_mix = nt.nodes.new("ShaderNodeMix"); col_mix.data_type = 'RGBA'
    col_mix.inputs["A"].default_value = (*crevice_col, 1.0)
    col_mix.inputs["B"].default_value = (*ridge_col, 1.0)
    nt.links.new(comb.outputs["Value"], col_mix.inputs["Factor"])

    # Distance atmospheric haze for far trees (zero effect on hero foreground tree < 14m)
    cam_d = nt.nodes.new("ShaderNodeCameraData")
    hz_mr = nt.nodes.new("ShaderNodeMapRange"); hz_mr.interpolation_type = 'SMOOTHSTEP'
    hz_mr.inputs["From Min"].default_value = haze_start; hz_mr.inputs["From Max"].default_value = haze_end
    hz_mr.inputs["To Min"].default_value = 0.0; hz_mr.inputs["To Max"].default_value = haze_amt; hz_mr.clamp = True
    nt.links.new(cam_d.outputs["View Z Depth"], hz_mr.inputs["Value"])
    c_fin = nt.nodes.new("ShaderNodeMix"); c_fin.data_type = 'RGBA'
    nt.links.new(hz_mr.outputs["Result"], c_fin.inputs["Factor"])
    nt.links.new(col_mix.outputs["Result"], c_fin.inputs["A"])
    c_fin.inputs["B"].default_value = (*haze_col, 1.0)

    nt.links.new(c_fin.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.84
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.14

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.64; bmp.inputs["Distance"].default_value = 0.032
    nt.links.new(n_fib.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


# ==================== 4. CLOUD-SHADOW GOBO & TRENCH SHADE ROOF ====================

def add_v9_shadow_gobo(name, loc, scale, rot_deg=(0, 0, 0)):
    """Invisible overhead shadow-caster plane (`visible_camera=False, visible_diffuse=False, visible_glossy=False`):
    Casts silky-soft Cycles cool-indigo cloud shadow over wide foreground mud (`f0060`) or trench interior (`f0176`)!"""
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc)
    g = bpy.context.active_object; g.name = name
    g.scale = scale
    g.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')
    g.visible_camera = False
    g.visible_diffuse = False
    g.visible_glossy = False
    g.visible_transmission = False
    g.visible_volume_scatter = False
    g.visible_shadow = True
    return g


# ==================== 5. DISTANT DARK WAR-RUIN SKYLINE & DIAGONAL VOLUMETRIC SMOKE ====================

def make_v9_distant_war_skyline(name="V9_WarSkyline", y_dist=48.0, z_base=0.05,
                                haze_col=(0.66, 0.69, 0.80), seed=1916, x_range=(-26.0, 26.0)):
    """Authentic LOW dark war-torn European skyline matching `act1_chop_f0008.png` & `act1_blimp_f0062.png`:
    compact dark silhouettes hugging the horizon line (ZERO pale giant skyscraper towers!)."""
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = (0.0, y_dist, z_base)

    ruin_m = v6.make_hazed_matte(f"{name}_DarkRuin", (0.09, 0.08, 0.11), rough=0.94,
                                 haze_col=haze_col, start_m=24.0, end_m=95.0, haze_amt=0.30)
    spire_m = v6.make_hazed_matte(f"{name}_Spire", (0.12, 0.10, 0.13), rough=0.90,
                                  haze_col=haze_col, start_m=24.0, end_m=95.0, haze_amt=0.32)

    # Compact low jagged bombed-out village silhouette blocks hugging the horizon (`h = 0.55..1.45m`)
    x = x_range[0]
    while x <= x_range[1]:
        bx = x + rng.uniform(-0.35, 0.35)
        by = rng.uniform(-2.0, 2.0)
        bw = rng.uniform(1.1, 2.3)
        bh = rng.uniform(0.55, 1.45)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(bx, by, bh * 0.5))
        b = bpy.context.active_object; b.parent = root; b.scale = (bw, rng.uniform(0.8, 1.4), bh)
        b.data.materials.append(ruin_m)
        x += 1.75

    # Subtle distant church spires & factory chimneys (`h = 2.0..2.9m` — stays strictly low on horizon!)
    for sx, sh, is_spire in [(-15.5, 2.7, True), (-11.8, 2.3, False), (4.2, 2.6, True),
                             (8.2, 2.9, True), (12.0, 2.2, False), (16.2, 2.4, False)]:
        if not (x_range[0] <= sx <= x_range[1]):
            continue
        if is_spire:
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, 0.5, sh * 0.28))
            tw = bpy.context.active_object; tw.parent = root; tw.scale = (0.75, 0.75, sh * 0.56)
            tw.data.materials.append(spire_m)
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.45, radius2=0.04, depth=sh * 0.50,
                                            location=(sx, 0.5, sh * 0.56 + sh * 0.25))
            sp = bpy.context.active_object; sp.parent = root; sp.data.materials.append(spire_m)
        else:
            bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.16, depth=sh, location=(sx, 0.0, sh * 0.5))
            ch = bpy.context.active_object; ch.parent = root; ch.data.materials.append(ruin_m)
    return root


def make_v9_diagonal_smoke_plume(name, loc, length=9.0, radius=1.35, tilt_deg=36.0,
                                 col_rgb=(0.24, 0.21, 0.24), density=0.65,
                                 f_start=0, f_end=175):
    """Sculpted Wind-Bent J-Curve Billowing Volumetric Battlefield Smoke Plume (`Principled Volume`):
    - Rises upright from the burning ruin at base, then curves parabolically with the wind (`x_shift ~ z_u^1.55`)!
    - Carved with crisp multi-octave cauliflower smoke lobes (`Noise` + `Voronoi` puffs) so it reads as solid sculpted
      turbulent Ricks Clips smoke clouds (NEVER a straight blurry diagonal pencil streak!)."""
    vol_m = bpy.data.materials.new(f"{name}_VolMat")
    vol_m.use_nodes = True; nt = vol_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")

    sep_raw = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep_raw.inputs["Vector"])

    # Normalized height z_u in 0..1 from bottom (-0.5) to top (+0.5)
    z_map = nt.nodes.new("ShaderNodeMapRange")
    z_map.inputs["From Min"].default_value = -0.5; z_map.inputs["From Max"].default_value = 0.5; z_map.clamp = True
    nt.links.new(sep_raw.outputs["Z"], z_map.inputs["Value"])

    # Parabolic wind-bent centerline with true 35-42° sweeping wind plume (`REF f0835 / f1910 / f1963`!)
    bend_dir = 1.0 if tilt_deg >= 0.0 else -1.0
    bend_amt = max(0.32, min(0.54, abs(tilt_deg) / 55.0 * 0.48))
    z_pow = nt.nodes.new("ShaderNodeMath"); z_pow.operation = 'POWER'; z_pow.inputs[1].default_value = 1.45
    nt.links.new(z_map.outputs["Result"], z_pow.inputs[0])
    x_ctr = nt.nodes.new("ShaderNodeMath"); x_ctr.operation = 'MULTIPLY_ADD'
    x_ctr.inputs[1].default_value = bend_dir * bend_amt
    x_ctr.inputs[2].default_value = -bend_dir * (bend_amt * 0.50)
    nt.links.new(z_pow.outputs["Value"], x_ctr.inputs[0])

    # Local X relative to curved spine (normalized cleanly for wider sweeping box `scale_x = radius * 6.2`)
    dx_raw = nt.nodes.new("ShaderNodeMath"); dx_raw.operation = 'SUBTRACT'
    nt.links.new(sep_raw.outputs["X"], dx_raw.inputs[0]); nt.links.new(x_ctr.outputs["Value"], dx_raw.inputs[1])
    dx_scl = nt.nodes.new("ShaderNodeMath"); dx_scl.operation = 'MULTIPLY'; dx_scl.inputs[1].default_value = 2.45
    nt.links.new(dx_raw.outputs["Value"], dx_scl.inputs[0])

    # Aspect-corrected 3D noise mapping so cauliflower puffs are CHUNKY & ROUND in world space (NEVER vertically stretched cigars!)
    mp_iso = nt.nodes.new("ShaderNodeMapping")
    mp_iso.inputs["Scale"].default_value = (2.2, 1.2, 3.6)
    nt.links.new(tc.outputs["Object"], mp_iso.inputs["Vector"])

    # Strong 3D turbulent cauliflower warp carving chunky billowing lobes along plume silhouette!
    n_warp = nt.nodes.new("ShaderNodeTexNoise")
    n_warp.inputs["Scale"].default_value = 2.4; n_warp.inputs["Detail"].default_value = 5.0; n_warp.inputs["Roughness"].default_value = 0.65
    nt.links.new(mp_iso.outputs["Vector"], n_warp.inputs["Vector"])
    warp_sub = nt.nodes.new("ShaderNodeVectorMath"); warp_sub.operation = 'SUBTRACT'; warp_sub.inputs[1].default_value = (0.5, 0.5, 0.5)
    nt.links.new(n_warp.outputs["Color"], warp_sub.inputs[0])
    warp_scl = nt.nodes.new("ShaderNodeVectorMath"); warp_scl.operation = 'SCALE'; warp_scl.inputs["Scale"].default_value = 0.44
    nt.links.new(warp_sub.outputs["Vector"], warp_scl.inputs[0])
    w_sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(warp_scl.outputs["Vector"], w_sep.inputs["Vector"])

    wx = nt.nodes.new("ShaderNodeMath"); wx.operation = 'ADD'
    nt.links.new(dx_scl.outputs["Value"], wx.inputs[0]); nt.links.new(w_sep.outputs["X"], wx.inputs[1])
    wy = nt.nodes.new("ShaderNodeMath"); wy.operation = 'ADD'
    nt.links.new(sep_raw.outputs["Y"], wy.inputs[0]); nt.links.new(w_sep.outputs["Y"], wy.inputs[1])

    # Conical billowing radius: narrow smoky base (0.14) -> thick bulbous billowing crown (0.52)
    r_cone = nt.nodes.new("ShaderNodeMapRange")
    r_cone.inputs["From Min"].default_value = 0.0; r_cone.inputs["From Max"].default_value = 1.0
    r_cone.inputs["To Min"].default_value = 0.14; r_cone.inputs["To Max"].default_value = 0.52; r_cone.clamp = True
    nt.links.new(z_map.outputs["Result"], r_cone.inputs["Value"])

    comb_xy = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(wx.outputs["Value"], comb_xy.inputs["X"]); nt.links.new(wy.outputs["Value"], comb_xy.inputs["Y"])
    r_len = nt.nodes.new("ShaderNodeVectorMath"); r_len.operation = 'LENGTH'
    nt.links.new(comb_xy.outputs["Vector"], r_len.inputs[0])

    # Crisp puffy smoke core (`r_norm` 0.25 -> 0.96)
    r_div = nt.nodes.new("ShaderNodeMath"); r_div.operation = 'DIVIDE'
    nt.links.new(r_len.outputs["Value"], r_div.inputs[0]); nt.links.new(r_cone.outputs["Result"], r_div.inputs[1])
    r_mr = nt.nodes.new("ShaderNodeMapRange"); r_mr.interpolation_type = 'SMOOTHSTEP'
    r_mr.inputs["From Min"].default_value = 0.25; r_mr.inputs["From Max"].default_value = 0.96
    r_mr.inputs["To Min"].default_value = 1.0; r_mr.inputs["To Max"].default_value = 0.0; r_mr.clamp = True
    nt.links.new(r_div.outputs["Value"], r_mr.inputs["Value"])

    # Vertical envelope: solid rising column -> bulbous crown -> soft top dissipation
    z_ramp = nt.nodes.new("ShaderNodeValToRGB")
    z_ramp.color_ramp.elements[0].position = 0.0; z_ramp.color_ramp.elements[0].color = (0.0, 0, 0, 1)
    e1 = z_ramp.color_ramp.elements.new(0.10); e1.color = (1.0, 1, 1, 1)
    e2 = z_ramp.color_ramp.elements.new(0.76); e2.color = (0.90, 0.90, 0.90, 1)
    z_ramp.color_ramp.elements[-1].position = 1.0; z_ramp.color_ramp.elements[-1].color = (0.0, 0, 0, 1)
    nt.links.new(z_map.outputs["Result"], z_ramp.inputs["Fac"])

    # High-contrast cauliflower smoke puff carving using isotropic world-round coordinates!
    p_billow = nt.nodes.new("ShaderNodeVectorMath"); p_billow.operation = 'ADD'
    nt.links.new(mp_iso.outputs["Vector"], p_billow.inputs[0]); nt.links.new(warp_scl.outputs["Vector"], p_billow.inputs[1])
    n_puff = nt.nodes.new("ShaderNodeTexNoise")
    n_puff.inputs["Scale"].default_value = 3.2; n_puff.inputs["Detail"].default_value = 8.0
    n_puff.inputs["Roughness"].default_value = 0.68; n_puff.inputs["Distortion"].default_value = 1.15
    nt.links.new(p_billow.outputs["Vector"], n_puff.inputs["Vector"])
    n_mr = nt.nodes.new("ShaderNodeMapRange"); n_mr.interpolation_type = 'SMOOTHSTEP'
    n_mr.inputs["From Min"].default_value = 0.36; n_mr.inputs["From Max"].default_value = 0.62; n_mr.clamp = True
    nt.links.new(n_puff.outputs["Fac"], n_mr.inputs["Value"])

    lobe_boost = nt.nodes.new("ShaderNodeMath"); lobe_boost.operation = 'MULTIPLY_ADD'
    lobe_boost.inputs[1].default_value = 0.85; lobe_boost.inputs[2].default_value = 0.15
    nt.links.new(n_mr.outputs["Result"], lobe_boost.inputs[0])

    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = 'MULTIPLY'
    nt.links.new(r_mr.outputs["Result"], m1.inputs[0]); nt.links.new(z_ramp.outputs["Color"], m1.inputs[1])
    m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = 'MULTIPLY'
    nt.links.new(m1.outputs["Value"], m2.inputs[0]); nt.links.new(lobe_boost.outputs["Value"], m2.inputs[1])
    m3 = nt.nodes.new("ShaderNodeMath"); m3.operation = 'MULTIPLY'; m3.inputs[1].default_value = density * 2.6
    nt.links.new(m2.outputs["Value"], m3.inputs[0])

    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*col_rgb, 1.0)
    vol.inputs["Anisotropy"].default_value = 0.12
    nt.links.new(m3.outputs["Value"], vol.inputs["Density"])
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])

    # Wide sweeping upright box so 35-42° J-curve billows freely without clipping edges!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    o = bpy.context.active_object; o.name = name
    o.scale = (radius * 6.2, radius * 2.8, length)
    o.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')
    o.visible_shadow = False
    o.data.materials.append(vol_m)
    v6.key_loc(o, f_start, loc)
    v6.key_loc(o, f_end, (loc[0] + 0.7 * bend_dir, loc[1], loc[2] + 0.35))
    return o


# ==================== 6. BLIMP LOOK-DEV ENHANCEMENT & MULTI-ROW WIRE FIELD ====================

def upgrade_v9_blimp_look(blimp_root):
    """Deepen blimp tan-ochre hull richness + add visible dark side rigging cleats matching `act1_blimp_f0062.png`!"""
    for o in blimp_root.children:
        if o.type == 'MESH' and o.data.materials:
            m = o.data.materials[0]
            if m and m.use_nodes and "TanHull" in m.name:
                for nd in m.node_tree.nodes:
                    if nd.type == 'BSDF_PRINCIPLED':
                        nd.inputs["Roughness"].default_value = 0.52
                    elif nd.type == 'MIX' and nd.data_type == 'RGBA':
                        nd.inputs["A"].default_value = (0.46, 0.26, 0.09, 1.0)  # Deep rich caramel-ochre matching REF!
    # Add crisp dark horizontal belly cleat band + 14 side rigging cleat tabs!
    cleat_m = v6.a.make_matte_mat("V9_BlimpCleat", (0.14, 0.09, 0.05), (0.05, 0.03, 0.02), rough=0.65)
    for side in (-1.0, 1.0):
        for ci in range(11):
            u = ci / 10.0
            x = -3.4 + u * 6.8
            r_lat = math.sqrt(max(0.05, 1.0 - (x / 4.95) ** 2))
            y = side * r_lat * 1.84
            z = -r_lat * 0.72
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x, y, z))
            cl = bpy.context.active_object; cl.parent = blimp_root
            cl.scale = (0.14, 0.12, 0.16); cl.rotation_euler = Euler((0.0, 0.0, side * 0.25), 'XYZ')
            cl.data.materials.append(cleat_m)


def make_v9_dense_wire_field(name, y_rows, x_range=(-14.0, 18.0), base_z=2.02,
                             haze_col=(0.76, 0.80, 0.90), seed=1917):
    """Multi-row dense reddish-brown wooden barbed-wire pickets + horizontal crisscross wire strands (`REF f0275`!)."""
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    picket_m = v6.make_hazed_matte(f"{name}_RedPost", (0.17, 0.06, 0.04), rough=0.88,
                                   haze_col=haze_col, start_m=14.0, end_m=56.0, haze_amt=0.22)
    wire_m = v6.get_limb_ink_mat()

    bm = bmesh.new()
    cd = bpy.data.curves.new(f"{name}_WireStrands", 'CURVE')
    cd.dimensions = '3D'; cd.bevel_depth = 0.006; cd.resolution_u = 4

    for ry in y_rows:
        row_pts = []
        x = x_range[0]
        while x <= x_range[1]:
            px = x + rng.uniform(-0.22, 0.22)
            py = ry + rng.uniform(-0.32, 0.32)
            ph = rng.uniform(0.52, 0.84)
            lean_x = rng.uniform(-0.14, 0.14)
            lean_y = rng.uniform(-0.14, 0.14)
            res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=6,
                                        radius1=0.025, radius2=0.015, depth=ph)
            rm = Euler((lean_x, lean_y, 0.0), 'XYZ').to_matrix()
            off = Vector((px, py, base_z + ph * 0.44))
            for v in res['verts']:
                v.co = (rm @ v.co) + off
            row_pts.append((px, py, base_z + ph * 0.72))
            x += rng.uniform(1.05, 1.55)
        # Connect 2 heights of sagging wire strands along row!
        for z_off in (-0.22, 0.0):
            sp = cd.splines.new('POLY'); sp.points.add(len(row_pts) - 1)
            for idx, (px, py, pz) in enumerate(row_pts):
                sp.points[idx].co = (px, py, pz + z_off + rng.uniform(-0.08, 0.08), 1.0)

    me = bpy.data.meshes.new(f"{name}_PostsMesh"); bm.to_mesh(me); bm.free()
    po = bpy.data.objects.new(f"{name}_Posts", me); bpy.context.collection.objects.link(po)
    po.parent = root; po.data.materials.append(picket_m)

    wo = bpy.data.objects.new(f"{name}_Wires", cd); bpy.context.collection.objects.link(wo)
    wo.parent = root; wo.data.materials.append(wire_m)
    return root


# ==================== 7. COARSE TEXTURED FG BURLAP & GOLDEN PARAPET BACKLIGHT HAZE ====================

def make_v9_coarse_burlap_mat(name="V9_CoarseFgBurlap", tint=(0.56, 0.55, 0.62)):
    """High-detail coarse woven burlap sandbag shader for foreground trench bottom-left (`act1_trench_f0195.png`!)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (16.0, 16.0, 16.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    # Cross-hatched woven burlap texture via twin high-freq wave grids + coarse fiber noise
    w1 = nt.nodes.new("ShaderNodeTexWave"); w1.wave_type = 'BANDS'; w1.bands_direction = 'X'
    w1.inputs["Scale"].default_value = 3.2; w1.inputs["Distortion"].default_value = 1.2
    nt.links.new(mp.outputs["Vector"], w1.inputs["Vector"])
    w2 = nt.nodes.new("ShaderNodeTexWave"); w2.wave_type = 'BANDS'; w2.bands_direction = 'Y'
    w2.inputs["Scale"].default_value = 3.2; w2.inputs["Distortion"].default_value = 1.2
    nt.links.new(mp.outputs["Vector"], w2.inputs["Vector"])

    weave = nt.nodes.new("ShaderNodeMath"); weave.operation = 'MULTIPLY'
    nt.links.new(w1.outputs["Fac"], weave.inputs[0]); nt.links.new(w2.outputs["Fac"], weave.inputs[1])

    col_m = nt.nodes.new("ShaderNodeMix"); col_m.data_type = 'RGBA'
    col_m.inputs["A"].default_value = (tint[0] * 0.52, tint[1] * 0.52, tint[2] * 0.58, 1.0)
    col_m.inputs["B"].default_value = (*tint, 1.0)
    nt.links.new(weave.outputs["Value"], col_m.inputs["Factor"])
    nt.links.new(col_m.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.94

    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.38; bmp.inputs["Distance"].default_value = 0.012
    nt.links.new(weave.outputs["Value"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def add_v9_golden_parapet_haze(name="V9_GoldenHaze", loc=(2.2, 4.2, 2.85), scale=(12.0, 3.2, 1.55), density=0.18):
    """Soft golden sunlit dust haze ribbon drifting just behind trench parapet (`act1_trench_f0195.png`!)."""
    vol_m = bpy.data.materials.new(f"{name}_Mat")
    vol_m.use_nodes = True; nt = vol_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    vlen = nt.nodes.new("ShaderNodeVectorMath"); vlen.operation = 'LENGTH'
    nt.links.new(tc.outputs["Object"], vlen.inputs[0])
    rmr = nt.nodes.new("ShaderNodeMapRange"); rmr.interpolation_type = 'SMOOTHSTEP'
    rmr.inputs["From Min"].default_value = 0.08; rmr.inputs["From Max"].default_value = 0.48
    rmr.inputs["To Min"].default_value = 1.0; rmr.inputs["To Max"].default_value = 0.0; rmr.clamp = True
    nt.links.new(vlen.outputs["Value"], rmr.inputs["Value"])
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 2.8; n.inputs["Detail"].default_value = 5.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = 'MULTIPLY'
    nt.links.new(rmr.outputs["Result"], m1.inputs[0]); nt.links.new(n.outputs["Fac"], m1.inputs[1])
    m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = density
    nt.links.new(m1.outputs["Value"], m2.inputs[0])
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (1.0, 0.82, 0.52, 1.0)
    vol.inputs["Anisotropy"].default_value = 0.55
    vol.inputs["Emission Color"].default_value = (1.0, 0.78, 0.42, 1.0)
    vol.inputs["Emission Strength"].default_value = 0.08
    nt.links.new(m2.outputs["Value"], vol.inputs["Density"])
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    hz = bpy.context.active_object; hz.name = name; hz.scale = scale
    hz.visible_shadow = False; hz.data.materials.append(vol_m)
    return hz


# ==================== 8. ACT 2+ REUSABLE PRESETS: BACKLIT MORNING, WATTLE WALL, NIGHT STORM & MINI BRASS CANNON ====================

def setup_v9_backlit_morning_world(env_strength=0.44, sun_dir_xyz=(-0.22, 0.96, 0.13)):
    """Exact `act2_wattle_f0335.png` Backlit Morning Horizon Sky:
    - Crisp muted steel-blue upper-left sky (`RGB ~0.24,0.34,0.68`) + sweeping warm cream cloud deck upper-right
    - Localized golden-white horizon glare strictly behind the lone backlit fake tree (ZERO washed-out upper sky!)
    - Glossy rays reflect sky+glare so wet No Man's Land craters gleam bright silvery-white!"""
    sc = bpy.context.scene
    w = bpy.data.worlds.new("V9_BacklitMorningWorld")
    sc.world = w
    w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])

    # Sky vertical gradient: bright peach-cream horizon strip -> soft lavender-blue mid -> steel-blue zenith
    sky_rmp = nt.nodes.new("ShaderNodeValToRGB")
    sky_rmp.color_ramp.elements[0].position = 0.0
    sky_rmp.color_ramp.elements[0].color = (0.98, 0.90, 0.80, 1.0)
    e1 = sky_rmp.color_ramp.elements.new(0.11)
    e1.color = (0.86, 0.80, 0.84, 1.0)
    e2 = sky_rmp.color_ramp.elements.new(0.24)
    e2.color = (0.44, 0.52, 0.78, 1.0)
    sky_rmp.color_ramp.elements[-1].position = 0.55
    sky_rmp.color_ramp.elements[-1].color = (0.22, 0.32, 0.64, 1.0)
    nt.links.new(sep.outputs["Z"], sky_rmp.inputs["Fac"])

    # Sweeping warm painterly cumulus cloud bank concentrated toward upper-right (`+X` side, leaving steel-blue left!)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.35, 1.05, 3.2)
    mp.inputs["Location"].default_value = (0.42, 0.15, 0.0)
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])

    n_cld = nt.nodes.new("ShaderNodeTexNoise")
    n_cld.inputs["Scale"].default_value = 2.0; n_cld.inputs["Detail"].default_value = 6.0
    n_cld.inputs["Roughness"].default_value = 0.55; n_cld.inputs["Distortion"].default_value = 0.22
    nt.links.new(mp.outputs["Vector"], n_cld.inputs["Vector"])

    # Bias cloud coverage slightly right (+X) so left sky shows clean steel-blue gradient (`act2_wattle_f0335.png`!)
    x_bias = nt.nodes.new("ShaderNodeMapRange"); x_bias.interpolation_type = 'SMOOTHSTEP'
    x_bias.inputs["From Min"].default_value = -0.35; x_bias.inputs["From Max"].default_value = 0.35
    x_bias.inputs["To Min"].default_value = -0.10; x_bias.inputs["To Max"].default_value = 0.16; x_bias.clamp = True
    nt.links.new(sep.outputs["X"], x_bias.inputs["Value"])
    n_biased = nt.nodes.new("ShaderNodeMath"); n_biased.operation = 'ADD'
    nt.links.new(n_cld.outputs["Fac"], n_biased.inputs[0]); nt.links.new(x_bias.outputs["Result"], n_biased.inputs[1])

    cld_mask = nt.nodes.new("ShaderNodeMapRange"); cld_mask.interpolation_type = 'SMOOTHSTEP'
    cld_mask.inputs["From Min"].default_value = 0.44; cld_mask.inputs["From Max"].default_value = 0.68; cld_mask.clamp = True
    nt.links.new(n_biased.outputs["Value"], cld_mask.inputs["Value"])

    # Warm cream cloud tops vs dusty lavender-taupe cloud bellies
    cld_col = nt.nodes.new("ShaderNodeMix"); cld_col.data_type = 'RGBA'
    cld_col.inputs["A"].default_value = (0.56, 0.52, 0.60, 1.0)
    cld_col.inputs["B"].default_value = (1.02, 0.96, 0.89, 1.0)
    nt.links.new(n_cld.outputs["Fac"], cld_col.inputs["Factor"])

    z_cld = nt.nodes.new("ShaderNodeMapRange"); z_cld.interpolation_type = 'SMOOTHSTEP'
    z_cld.inputs["From Min"].default_value = 0.04; z_cld.inputs["From Max"].default_value = 0.18; z_cld.clamp = True
    nt.links.new(sep.outputs["Z"], z_cld.inputs["Value"])
    cld_fac = nt.nodes.new("ShaderNodeMath"); cld_fac.operation = 'MULTIPLY'
    nt.links.new(cld_mask.outputs["Result"], cld_fac.inputs[0]); nt.links.new(z_cld.outputs["Result"], cld_fac.inputs[1])

    sky_cld = nt.nodes.new("ShaderNodeMix"); sky_cld.data_type = 'RGBA'
    nt.links.new(cld_fac.outputs["Value"], sky_cld.inputs["Factor"])
    nt.links.new(sky_rmp.outputs["Color"], sky_cld.inputs["A"])
    nt.links.new(cld_col.outputs["Result"], sky_cld.inputs["B"])

    # Tight localized backlit horizon sun glare strictly behind the lone fake tree (`dot 0.90..0.996`)!
    sun_v = Vector(sun_dir_xyz).normalized()
    dot_s = nt.nodes.new("ShaderNodeVectorMath"); dot_s.operation = 'DOT_PRODUCT'
    nt.links.new(tc.outputs["Generated"], dot_s.inputs[0])
    dot_s.inputs[1].default_value = (sun_v.x, sun_v.y, sun_v.z)
    halo_mr = nt.nodes.new("ShaderNodeMapRange"); halo_mr.interpolation_type = 'SMOOTHSTEP'
    halo_mr.inputs["From Min"].default_value = 0.88; halo_mr.inputs["From Max"].default_value = 0.996; halo_mr.clamp = True
    nt.links.new(dot_s.outputs["Value"], halo_mr.inputs["Value"])
    halo_pow = nt.nodes.new("ShaderNodeMath"); halo_pow.operation = 'POWER'; halo_pow.inputs[1].default_value = 2.6
    nt.links.new(halo_mr.outputs["Result"], halo_pow.inputs[0])

    sky_fin = nt.nodes.new("ShaderNodeMix"); sky_fin.data_type = 'RGBA'
    nt.links.new(halo_pow.outputs["Value"], sky_fin.inputs["Factor"])
    nt.links.new(sky_cld.outputs["Result"], sky_fin.inputs["A"])
    sky_fin.inputs["B"].default_value = (1.85, 1.72, 1.52, 1.0)

    lp = nt.nodes.new("ShaderNodeLightPath")
    vis_or_gloss = nt.nodes.new("ShaderNodeMath"); vis_or_gloss.operation = 'MAXIMUM'
    nt.links.new(lp.outputs["Is Camera Ray"], vis_or_gloss.inputs[0])
    nt.links.new(lp.outputs["Is Glossy Ray"], vis_or_gloss.inputs[1])

    bg_cam = nt.nodes.new("ShaderNodeBackground"); bg_cam.inputs["Strength"].default_value = 0.88
    nt.links.new(sky_fin.outputs["Result"], bg_cam.inputs["Color"])
    bg_env = nt.nodes.new("ShaderNodeBackground"); bg_env.inputs["Strength"].default_value = env_strength
    bg_env.inputs["Color"].default_value = (0.82, 0.82, 0.88, 1.0)

    mix_sh = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(vis_or_gloss.outputs["Value"], mix_sh.inputs["Fac"])
    nt.links.new(bg_env.outputs["Background"], mix_sh.inputs[1])
    nt.links.new(bg_cam.outputs["Background"], mix_sh.inputs[2])
    nt.links.new(mix_sh.outputs["Shader"], out.inputs["Surface"])
    return w


def make_v9_wattle_wall(name="V9_WattleWall", loc=(0.0, 0.42, 0.0), width=7.2, height=1.28, post_spacing=0.98):
    """High-Craft Woven Horizontal Willow/Wattle Trench Wall matching `act2_wattle_f0335.png`:
    - Crisp individual horizontal golden-cinnamon rounded canes (zero flat striped box!)
    - Alternating subtle weave wave + Cycles AmbientOcclusion dark crevices between canes
    - Clean debarked pale-tan vertical cylindrical timber bracing stakes!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)

    # Warm golden-cinnamon willow cane shader with AO crevice darkening
    cane_m = bpy.data.materials.new(f"{name}_CaneMat")
    cane_m.use_nodes = True; nt = cane_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.2, 12.0, 18.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 4.5; n.inputs["Detail"].default_value = 8.0
    nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.samples = 6; ao.inputs["Distance"].default_value = 0.09
    cmix = nt.nodes.new("ShaderNodeMix"); cmix.data_type = 'RGBA'
    cmix.inputs["A"].default_value = (0.34, 0.16, 0.06, 1.0)
    cmix.inputs["B"].default_value = (0.64, 0.34, 0.14, 1.0)
    nt.links.new(n.outputs["Fac"], cmix.inputs["Factor"])
    aomix = nt.nodes.new("ShaderNodeMix"); aomix.data_type = 'RGBA'; aomix.blend_type = 'MULTIPLY'; aomix.inputs["Factor"].default_value = 0.85
    nt.links.new(cmix.outputs["Result"], aomix.inputs["A"]); nt.links.new(ao.outputs["Color"], aomix.inputs["B"])
    nt.links.new(aomix.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.78
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.25; bmp.inputs["Distance"].default_value = 0.01
    nt.links.new(n.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Pale debarked tan timber posts shader
    post_m = bpy.data.materials.new(f"{name}_PostMat")
    post_m.use_nodes = True; nt2 = post_m.node_tree; nt2.nodes.clear()
    out2 = nt2.nodes.new("ShaderNodeOutputMaterial"); b2 = nt2.nodes.new("ShaderNodeBsdfPrincipled")
    tc2 = nt2.nodes.new("ShaderNodeTexCoord"); mp2 = nt2.nodes.new("ShaderNodeMapping"); mp2.inputs["Scale"].default_value = (14.0, 14.0, 2.2)
    nt2.links.new(tc2.outputs["Object"], mp2.inputs["Vector"])
    n2 = nt2.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 3.2; n2.inputs["Detail"].default_value = 8.0
    nt2.links.new(mp2.outputs["Vector"], n2.inputs["Vector"])
    c2 = nt2.nodes.new("ShaderNodeMix"); c2.data_type = 'RGBA'
    c2.inputs["A"].default_value = (0.48, 0.30, 0.16, 1.0); c2.inputs["B"].default_value = (0.76, 0.56, 0.36, 1.0)
    nt2.links.new(n2.outputs["Fac"], c2.inputs["Factor"])
    nt2.links.new(c2.outputs["Result"], b2.inputs["Base Color"]); b2.inputs["Roughness"].default_value = 0.76
    bmp2 = nt2.nodes.new("ShaderNodeBump"); bmp2.inputs["Strength"].default_value = 0.30; bmp2.inputs["Distance"].default_value = 0.012
    nt2.links.new(n2.outputs["Fac"], bmp2.inputs["Height"]); nt2.links.new(bmp2.outputs["Normal"], b2.inputs["Normal"])
    nt2.links.new(b2.outputs["BSDF"], out2.inputs["Surface"])

    # Build horizontal woven willow rods (28 tight rounded rows!)
    bm = bmesh.new()
    n_rows = 28
    rod_r = (height / n_rows) * 0.54
    n_segs_x = 36
    for r in range(n_rows):
        zc = (r + 0.5) * (height / n_rows)
        phase = 0.0 if (r % 2 == 0) else math.pi
        rings = []
        for ix in range(n_segs_x + 1):
            x = -width * 0.5 + width * (ix / n_segs_x)
            y_weave = math.sin(x * (math.pi / post_spacing) + phase) * 0.018
            ring = []
            for k in range(6):
                ang = k * (math.tau / 6.0)
                ring.append(bm.verts.new((x, y_weave + rod_r * math.cos(ang), zc + rod_r * math.sin(ang))))
            rings.append(ring)
        for ix in range(n_segs_x):
            r0, r1 = rings[ix], rings[ix + 1]
            for k in range(6):
                k2 = (k + 1) % 6
                bm.faces.new((r0[k], r1[k], r1[k2], r0[k2]))
    me = bpy.data.meshes.new(f"{name}_CanesM"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    co = bpy.data.objects.new(f"{name}_Canes", me); bpy.context.collection.objects.link(co)
    co.parent = root; co.data.materials.append(cane_m)

    # Dark backing plank behind canes so ZERO daylight leaks through slits
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.055, height * 0.5))
    bk = bpy.context.active_object; bk.parent = root; bk.scale = (width, 0.05, height)
    bk.data.materials.append(v6.a.make_matte_mat(f"{name}_BackDark", (0.14, 0.08, 0.04), (0.06, 0.03, 0.02)))

    # Vertical debarked cylindrical timber posts evenly spaced across trench front!
    n_posts = int(width / post_spacing) + 1
    x0 = -((n_posts - 1) * post_spacing) * 0.5
    bm_p = bmesh.new()
    for ip in range(n_posts):
        px = x0 + ip * post_spacing
        res = bmesh.ops.create_cone(bm_p, cap_ends=True, cap_tris=False, segments=12,
                                    radius1=0.052, radius2=0.048, depth=height + 0.08)
        for v in res["verts"]:
            v.co += Vector((px, -0.028, (height + 0.08) * 0.5))
    mp_me = bpy.data.meshes.new(f"{name}_PostsM"); bm_p.to_mesh(mp_me); bm_p.free()
    for p in mp_me.polygons: p.use_smooth = True
    po = bpy.data.objects.new(f"{name}_Posts", mp_me); bpy.context.collection.objects.link(po)
    po.parent = root; po.data.materials.append(post_m)
    return root


def setup_v9_night_storm_world(env_strength=0.24, moon_dir_xyz=(0.55, 0.78, 0.22)):
    """Exact `act3_night_art_f0420.png` / `f0476` / `f0489` Stormy Moonlit Night Sky:
    - Deep brooding slate-navy zenith `(0.015, 0.026, 0.058)` rolling into stormy charcoal-blue cloud banks
    - Calibrated silvery-blue moonlit horizon glow (`Luma ~72` matching Ricks REF — ZERO over-bright fog!)"""
    sc = bpy.context.scene
    w = bpy.data.worlds.new("V9_NightStormWorld")
    sc.world = w
    w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])

    # Base night vertical gradient: misty slate horizon -> deep moody navy zenith
    grad = nt.nodes.new("ShaderNodeValToRGB")
    grad.color_ramp.elements[0].position = 0.0
    grad.color_ramp.elements[0].color = (0.34, 0.40, 0.52, 1.0)
    e1 = grad.color_ramp.elements.new(0.18)
    e1.color = (0.18, 0.23, 0.34, 1.0)
    e2 = grad.color_ramp.elements.new(0.42)
    e2.color = (0.048, 0.068, 0.125, 1.0)
    grad.color_ramp.elements[-1].position = 0.78
    grad.color_ramp.elements[-1].color = (0.015, 0.026, 0.058, 1.0)
    nt.links.new(sep.outputs["Z"], grad.inputs["Fac"])

    # Stretched stormy diagonal overcast cloud layers (`f0476/f0489` exact striated storm deck!)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.6, 1.4, 5.2)
    mp.inputs["Rotation"].default_value = (0.0, 0.12, 0.35)
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    n_st = nt.nodes.new("ShaderNodeTexNoise")
    n_st.inputs["Scale"].default_value = 2.6; n_st.inputs["Detail"].default_value = 7.0
    n_st.inputs["Roughness"].default_value = 0.60; n_st.inputs["Distortion"].default_value = 0.45
    nt.links.new(mp.outputs["Vector"], n_st.inputs["Vector"])

    st_mr = nt.nodes.new("ShaderNodeMapRange"); st_mr.interpolation_type = 'SMOOTHSTEP'
    st_mr.inputs["From Min"].default_value = 0.34; st_mr.inputs["From Max"].default_value = 0.68; st_mr.clamp = True
    nt.links.new(n_st.outputs["Fac"], st_mr.inputs["Value"])

    # Mix storm cloud dark bellies vs moonlit silver cloud streaks
    st_col = nt.nodes.new("ShaderNodeMix"); st_col.data_type = 'RGBA'
    st_col.inputs["A"].default_value = (0.032, 0.046, 0.085, 1.0)
    st_col.inputs["B"].default_value = (0.42, 0.48, 0.60, 1.0)
    nt.links.new(st_mr.outputs["Result"], st_col.inputs["Factor"])

    sky_mix = nt.nodes.new("ShaderNodeMix"); sky_mix.data_type = 'RGBA'; sky_mix.inputs["Factor"].default_value = 0.48
    nt.links.new(grad.outputs["Color"], sky_mix.inputs["A"])
    nt.links.new(st_col.outputs["Result"], sky_mix.inputs["B"])

    # Subtle silvery moonlit horizon glow peaking right-front (NEVER blinding white!)
    mv = Vector(moon_dir_xyz).normalized()
    mdot = nt.nodes.new("ShaderNodeVectorMath"); mdot.operation = 'DOT_PRODUCT'
    nt.links.new(tc.outputs["Generated"], mdot.inputs[0])
    mdot.inputs[1].default_value = (mv.x, mv.y, mv.z)
    mmr = nt.nodes.new("ShaderNodeMapRange"); mmr.interpolation_type = 'SMOOTHSTEP'
    mmr.inputs["From Min"].default_value = 0.72; mmr.inputs["From Max"].default_value = 0.99; mmr.clamp = True
    nt.links.new(mdot.outputs["Value"], mmr.inputs["Value"])
    mpow = nt.nodes.new("ShaderNodeMath"); mpow.operation = 'POWER'; mpow.inputs[1].default_value = 2.6
    nt.links.new(mmr.outputs["Result"], mpow.inputs[0])

    sky_fin = nt.nodes.new("ShaderNodeMix"); sky_fin.data_type = 'RGBA'
    nt.links.new(mpow.outputs["Value"], sky_fin.inputs["Factor"])
    nt.links.new(sky_mix.outputs["Result"], sky_fin.inputs["A"])
    sky_fin.inputs["B"].default_value = (0.72, 0.78, 0.90, 1.0)

    lp = nt.nodes.new("ShaderNodeLightPath")
    vis_or_g = nt.nodes.new("ShaderNodeMath"); vis_or_g.operation = 'MAXIMUM'
    nt.links.new(lp.outputs["Is Camera Ray"], vis_or_g.inputs[0])
    nt.links.new(lp.outputs["Is Glossy Ray"], vis_or_g.inputs[1])

    bg_cam = nt.nodes.new("ShaderNodeBackground"); bg_cam.inputs["Strength"].default_value = 0.62
    nt.links.new(sky_fin.outputs["Result"], bg_cam.inputs["Color"])
    bg_env = nt.nodes.new("ShaderNodeBackground"); bg_env.inputs["Strength"].default_value = env_strength
    bg_env.inputs["Color"].default_value = (0.26, 0.34, 0.50, 1.0)

    mix_sh = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(vis_or_g.outputs["Value"], mix_sh.inputs["Fac"])
    nt.links.new(bg_env.outputs["Background"], mix_sh.inputs[1])
    nt.links.new(bg_cam.outputs["Background"], mix_sh.inputs[2])
    nt.links.new(mix_sh.outputs["Shader"], out.inputs["Surface"])
    return w


def make_v9_night_wet_mud_mat(name="V9_NightWetMud"):
    """Silky zero-firefly rain-slicked dark-slate battlefield mud matching `f0414`, `f0420`, `f0476`:
    Smooth specular sheen catching silvery moonlight pools and warm vertical amber lantern streaks!"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    n_big = nt.nodes.new("ShaderNodeTexNoise")
    n_big.inputs["Scale"].default_value = 0.34; n_big.inputs["Detail"].default_value = 4.0
    n_big.inputs["Roughness"].default_value = 0.50
    nt.links.new(geom.outputs["Position"], n_big.inputs["Vector"])

    n_rip = nt.nodes.new("ShaderNodeTexNoise")
    n_rip.inputs["Scale"].default_value = 2.6; n_rip.inputs["Detail"].default_value = 3.0
    n_rip.inputs["Roughness"].default_value = 0.42
    nt.links.new(geom.outputs["Position"], n_rip.inputs["Vector"])

    col_m = nt.nodes.new("ShaderNodeMix"); col_m.data_type = 'RGBA'
    col_m.inputs["A"].default_value = (0.028, 0.036, 0.062, 1.0)
    col_m.inputs["B"].default_value = (0.062, 0.074, 0.108, 1.0)
    nt.links.new(n_big.outputs["Fac"], col_m.inputs["Factor"])
    nt.links.new(col_m.outputs["Result"], bsdf.inputs["Base Color"])

    # Smooth puddles (Roughness 0.07) vs damp mud (0.26) — silky reflection without sparkling noise!
    r_mr = nt.nodes.new("ShaderNodeMapRange"); r_mr.interpolation_type = 'SMOOTHSTEP'
    r_mr.inputs["From Min"].default_value = 0.38; r_mr.inputs["From Max"].default_value = 0.64
    r_mr.inputs["To Min"].default_value = 0.07; r_mr.inputs["To Max"].default_value = 0.28; r_mr.clamp = True
    nt.links.new(n_big.outputs["Fac"], r_mr.inputs["Value"])
    nt.links.new(r_mr.outputs["Result"], bsdf.inputs["Roughness"])

    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.72
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.62
        bsdf.inputs["Coat Roughness"].default_value = 0.11

    # Tactile wet gravel + muddy wheel-rut tracks matching `f0535` & `f0489` granular night ground!
    n_grv = nt.nodes.new("ShaderNodeTexVoronoi"); n_grv.inputs["Scale"].default_value = 22.0
    nt.links.new(geom.outputs["Position"], n_grv.inputs["Vector"])
    n_sand = nt.nodes.new("ShaderNodeTexNoise")
    n_sand.inputs["Scale"].default_value = 48.0; n_sand.inputs["Detail"].default_value = 9.0; n_sand.inputs["Roughness"].default_value = 0.72
    nt.links.new(geom.outputs["Position"], n_sand.inputs["Vector"])
    # Subtle curved wheel-rut ridges sweeping gently across foreground!
    n_rut = nt.nodes.new("ShaderNodeTexWave"); n_rut.wave_type = 'RINGS'; n_rut.rings_direction = 'Z'
    n_rut.inputs["Scale"].default_value = 0.72; n_rut.inputs["Distortion"].default_value = 1.6; n_rut.inputs["Detail"].default_value = 3.0
    nt.links.new(geom.outputs["Position"], n_rut.inputs["Vector"])

    hb1 = nt.nodes.new("ShaderNodeMath"); hb1.operation = 'MULTIPLY_ADD'; hb1.inputs[1].default_value = 0.42
    nt.links.new(n_grv.outputs["Distance"], hb1.inputs[0]); nt.links.new(n_rip.outputs["Fac"], hb1.inputs[2])
    hb2 = nt.nodes.new("ShaderNodeMath"); hb2.operation = 'MULTIPLY_ADD'; hb2.inputs[1].default_value = 0.34
    nt.links.new(n_sand.outputs["Fac"], hb2.inputs[0]); nt.links.new(hb1.outputs["Value"], hb2.inputs[2])
    hb3 = nt.nodes.new("ShaderNodeMath"); hb3.operation = 'MULTIPLY_ADD'; hb3.inputs[1].default_value = 0.25
    nt.links.new(n_rut.outputs["Fac"], hb3.inputs[0]); nt.links.new(hb2.outputs["Value"], hb3.inputs[2])

    # Damp mud gets crisp tactile gravel bump while deepest wet pools stay mirror-smooth!
    bmp_wt = nt.nodes.new("ShaderNodeMapRange")
    bmp_wt.inputs["From Min"].default_value = 0.07; bmp_wt.inputs["From Max"].default_value = 0.28
    bmp_wt.inputs["To Min"].default_value = 0.04; bmp_wt.inputs["To Max"].default_value = 0.34; bmp_wt.clamp = True
    nt.links.new(r_mr.outputs["Result"], bmp_wt.inputs["Value"])

    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Distance"].default_value = 0.032
    nt.links.new(bmp_wt.outputs["Result"], bmp.inputs["Strength"])
    nt.links.new(hb3.outputs["Value"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_v9_mini_brass_naval_cannon(name="V9_MiniBrassCannon", loc=(0, 0, 0), rot_z=0.0):
    """Exact `f0476`/`f0484`/`f0489` 1/6-Scale Shiny Antique Brass Naval Toy Cannon:
    - Lathe-turned tapered metallic brass barrel with reinforcing rings, flared muzzle & cascabel knob
    - Dark mahogany stepped 4-wheeled wooden naval carriage with brass axle hubs!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0.0, 0.0, rot_z), 'XYZ')

    brass_m = bpy.data.materials.new(f"{name}_Brass")
    brass_m.use_nodes = True; nt = brass_m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.86, 0.64, 0.16, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.94
    bsdf.inputs["Roughness"].default_value = 0.18

    wood_m = v6.a.make_matte_mat(f"{name}_Mahogany", (0.14, 0.055, 0.032), (0.05, 0.02, 0.01), rough=0.62)
    iron_m = v6.a.make_metal_mat(f"{name}_DarkIron", (0.10, 0.10, 0.12), 0.80, 0.36)

    # 1. Stepped dark mahogany naval carriage cheeks (2 sides + cross transom)
    for sy in (-0.105, 0.105):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, sy, 0.155))
        ck = bpy.context.active_object; ck.parent = root; ck.scale = (0.50, 0.048, 0.16); ck.data.materials.append(wood_m)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.06, sy, 0.255))
        ck2 = bpy.context.active_object; ck2.parent = root; ck2.scale = (0.32, 0.048, 0.08); ck2.data.materials.append(wood_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.125))
    tr = bpy.context.active_object; tr.parent = root; tr.scale = (0.44, 0.19, 0.09); tr.data.materials.append(wood_m)

    # 2. Four sturdy solid wooden naval truck wheels sitting FLUSH on ground (`r=0.072 -> z=0.072`)!
    for wx in (-0.16, 0.16):
        for wy in (-0.142, 0.142):
            bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.072, depth=0.042, location=(wx, wy, 0.072))
            wh = bpy.context.active_object; wh.parent = root; wh.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
            wh.data.materials.append(iron_m)
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.022, depth=0.055, location=(wx, wy, 0.072))
            hb = bpy.context.active_object; hb.parent = root; hb.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
            hb.data.materials.append(brass_m)

    # 3. Lathe-turned tapered shiny brass barrel (pointing along +X!)
    barrel_piv = bpy.data.objects.new(f"{name}_BarrelPiv", None)
    bpy.context.collection.objects.link(barrel_piv)
    barrel_piv.parent = root; barrel_piv.location = (0.04, 0.0, 0.31)
    barrel_piv.rotation_euler = Euler((0.0, -0.05, 0.0), 'XYZ')  # Slight upward elevation!

    bm = bmesh.new()
    # Profile (x along barrel, radius) from cascabel rear (-0.34) to flared muzzle (+0.48)
    prof = [
        (-0.34, 0.008), (-0.32, 0.036), (-0.28, 0.036), (-0.26, 0.024),
        (-0.24, 0.088), (-0.21, 0.094), (-0.18, 0.080),
        (-0.02, 0.072), (0.00, 0.080), (0.03, 0.070),
        (0.24, 0.058), (0.26, 0.066), (0.29, 0.056),
        (0.42, 0.050), (0.45, 0.068), (0.48, 0.062), (0.48, 0.036), (0.36, 0.034),
    ]
    n_seg = 24
    rings = []
    for px, pr in prof:
        ring = [bm.verts.new((px, pr * math.cos(k * math.tau / n_seg), pr * math.sin(k * math.tau / n_seg))) for k in range(n_seg)]
        rings.append(ring)
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for k in range(n_seg):
            k2 = (k + 1) % n_seg
            bm.faces.new((r0[k], r1[k], r1[k2], r0[k2]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    me = bpy.data.meshes.new(f"{name}_BarrelM"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    bo = bpy.data.objects.new(f"{name}_Barrel", me); bpy.context.collection.objects.link(bo)
    bo.parent = barrel_piv; bo.data.materials.append(brass_m)

    # Trunnions locking barrel into cheeks
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.024, depth=0.28, location=(0.0, 0.0, -0.02))
    trn = bpy.context.active_object; trn.parent = barrel_piv; trn.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
    trn.data.materials.append(brass_m)

    # Compute exact world muzzle & breech coordinates
    rm = Euler((0.0, 0.0, rot_z), 'XYZ').to_matrix()
    muzzle_w = Vector(loc) + rm @ Vector((0.54, 0.0, 0.335))
    breech_w = Vector(loc) + rm @ Vector((-0.26, 0.0, 0.315))
    return {"root": root, "barrel": barrel_piv, "muzzle_world": muzzle_w, "breech_world": breech_w}


def make_v9_hero_ww1_field_gun(name="V9_WW1FieldGun", loc=(0, 0, 0), rot_z=0.0, scale=1.0):
    """Cinema-Grade Dark Gunmetal WWI 77mm Field Artillery Gun matching `REF f1945`:
    - Huge slender 14-spoke steel-tired artillery wheels (`r=0.72m`) casting crisp spiderweb wheel shadows!
    - Lathe-turned tapered dark gunmetal barrel + hydraulic recuperator cylinder + breech block + hand-crank wheel
    - Curved riveted dark-slate armor gun shield + twin angled tow shafts pointing cleanly along +X for haulers!
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0.0, 0.0, rot_z), 'XYZ')
    root.scale = (scale, scale, scale)

    gunmetal_m = v6.a.make_metal_mat(f"{name}_Gunmetal", (0.12, 0.14, 0.18), 0.84, 0.32)
    dark_steel = v6.a.make_metal_mat(f"{name}_DarkSteel", (0.08, 0.09, 0.11), 0.88, 0.36)
    wheel_wood = v6.make_pbr_planks_mat(f"{name}_SpokeWood", tint=(0.24, 0.15, 0.09))
    brass_m    = v6.a.make_metal_mat(f"{name}_BrassTrim", (0.68, 0.50, 0.18), 0.88, 0.28)

    r_wheel = 0.72
    wheels = []
    for wy in (-0.68, 0.68):
        wroot = bpy.data.objects.new(f"{name}_Wheel_{wy:+.2f}", None)
        bpy.context.collection.objects.link(wroot)
        wroot.parent = root
        wroot.location = (0.0, wy, r_wheel)
        # Slender dark wood felloe rim + thin dark-steel outer tire band (lets crisp sunlight pass through all 14 spokes!)
        bpy.ops.mesh.primitive_torus_add(major_radius=r_wheel - 0.042, minor_radius=0.032, major_segments=36, minor_segments=10, location=(0, 0, 0))
        rim = bpy.context.active_object; rim.parent = wroot; rim.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in rim.data.polygons: p.use_smooth = True
        rim.data.materials.append(wheel_wood)

        bpy.ops.mesh.primitive_torus_add(major_radius=r_wheel - 0.012, minor_radius=0.014, major_segments=36, minor_segments=8, location=(0, 0, 0))
        tire = bpy.context.active_object; tire.parent = wroot; tire.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in tire.data.polygons: p.use_smooth = True
        tire.data.materials.append(dark_steel)

        # Riveted cast-iron hub & brass axle cap
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.095, depth=0.22, location=(0, 0, 0))
        hub = bpy.context.active_object; hub.parent = wroot; hub.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        for p in hub.data.polygons: p.use_smooth = True
        hub.data.materials.append(gunmetal_m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.052, depth=0.28, location=(0, 0, 0))
        cap = bpy.context.active_object; cap.parent = wroot; cap.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        cap.data.materials.append(brass_m)

        # 14 slender tapered spokes (`r=0.014`) matching authentic Krupp 7.7cm wheel silhouette (`REF f1945`!)
        for si in range(14):
            ang = si * math.tau / 14.0
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.0145, depth=(r_wheel - 0.05) * 2.0, location=(0, 0, 0))
            sp = bpy.context.active_object; sp.parent = wroot
            sp.rotation_euler = Euler((0.0, ang, 0.0), 'XYZ'); sp.data.materials.append(wheel_wood)
        wheels.append(wroot)

    # Heavy forged steel axle + chassis cradle + elevation hand-crank
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.048, depth=1.54, location=(0, 0, r_wheel))
    ax = bpy.context.active_object; ax.parent = root; ax.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ'); ax.data.materials.append(dark_steel)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.10, 0.0, r_wheel + 0.14))
    cradle = bpy.context.active_object; cradle.parent = root; cradle.scale = (0.95, 0.28, 0.24); cradle.data.materials.append(gunmetal_m)
    bv = cradle.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.012; bv.segments = 2

    # Curved thin beveled dark-slate armor gun shield + vertical vision slit + 8 rivets (ZERO bulky green Lego wall!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.20, 0.0, r_wheel + 0.36))
    sh = bpy.context.active_object; sh.parent = root; sh.scale = (0.032, 1.18, 1.12); sh.rotation_euler = Euler((0.0, -0.16, 0.0), 'XYZ')
    bv2 = sh.modifiers.new("Bevel", 'BEVEL'); bv2.width = 0.008; bv2.segments = 2
    sh.data.materials.append(gunmetal_m)
    for rz in (-0.36, 0.0, 0.36):
        for ry in (-0.50, 0.50):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.014, location=(0.22 - rz * 0.16, ry, r_wheel + 0.36 + rz))
            rv = bpy.context.active_object; rv.parent = root; rv.data.materials.append(dark_steel)

    # Lathe-turned multi-stepped dark gunmetal barrel + under-barrel recoil recuperator cylinder (pointing along +X!)
    bm = bmesh.new()
    b_prof = [
        (-0.55, 0.095), (-0.52, 0.102), (-0.20, 0.092), (0.18, 0.078),
        (0.22, 0.084), (0.26, 0.074), (1.35, 0.056), (1.68, 0.052),
        (1.74, 0.066), (1.80, 0.064), (1.80, 0.038), (1.50, 0.036),
    ]
    n_s = 24
    rings = [[bm.verts.new((px, pr * math.cos(k * math.tau / n_s), pr * math.sin(k * math.tau / n_s))) for k in range(n_s)] for px, pr in b_prof]
    for i in range(len(rings) - 1):
        for k in range(n_s):
            k2 = (k + 1) % n_s
            bm.faces.new((rings[i][k], rings[i + 1][k], rings[i + 1][k2], rings[i][k2]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    me_b = bpy.data.meshes.new(f"{name}_BarrelMesh"); bm.to_mesh(me_b); bm.free()
    for p in me_b.polygons: p.use_smooth = True
    bo = bpy.data.objects.new(f"{name}_Barrel", me_b); bpy.context.collection.objects.link(bo)
    bo.parent = root; bo.location = (0.15, 0.0, r_wheel + 0.34); bo.rotation_euler = Euler((0.0, -0.04, 0.0), 'XYZ')
    bo.data.materials.append(gunmetal_m)

    # Hydraulic recoil recuperator cylinder slung cleanly under barrel
    bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.058, depth=1.35, location=(0.55, 0.0, r_wheel + 0.19))
    rec = bpy.context.active_object; rec.parent = root; rec.rotation_euler = Euler((0.0, math.pi / 2 - 0.04, 0.0), 'XYZ')
    for p in rec.data.polygons: p.use_smooth = True
    rec.data.materials.append(dark_steel)

    # Heavy riveted steel box-trail sloping back-down to earth spade (`-X`) + front tow yoke shafts (`+X`)!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.95, 0.0, 0.44))
    trail = bpy.context.active_object; trail.parent = root; trail.scale = (1.85, 0.18, 0.12)
    trail.rotation_euler = Euler((0.0, -0.32, 0.0), 'XYZ'); trail.data.materials.append(gunmetal_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.80, 0.0, 0.14))
    spade = bpy.context.active_object; spade.parent = root; spade.scale = (0.12, 0.54, 0.30)
    spade.rotation_euler = Euler((0.0, 0.25, 0.0), 'XYZ'); spade.data.materials.append(dark_steel)
    # Twin slender dark wood/iron forward haul shafts (`+X` tow harness gripped directly by the 2 German haulers!)
    for sy in (-0.34, 0.34):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.020, depth=1.65, location=(0.95, sy, r_wheel + 0.10))
        shf = bpy.context.active_object; shf.parent = root; shf.rotation_euler = Euler((0.0, math.pi / 2 + 0.12, 0.0), 'XYZ')
        shf.data.materials.append(wheel_wood)

    return {"root": root, "wheels": wheels}


def make_v9_inked_steam_cloud(name, loc, scale=0.68, flip_x=False):
    """Crisp Multi-Lobed Ricks Clips Cartoon Ear-Steam Cloud with Clean Dark Ink Outline (ZERO blurry blown-out ovals!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.scale = (scale, scale, scale)

    # Pure crisp snow-white cartoon cloud material (`1.0, 1.0, 1.0`) + bold ink solidify outline matching `REF f1990`!
    cld_m = bpy.data.materials.new(f"{name}_Mat")
    cld_m.use_nodes = True; nt = cld_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.88
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0); em.inputs["Strength"].default_value = 0.96
    mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs["Fac"].default_value = 0.84
    nt.links.new(bsdf.outputs["BSDF"], mx.inputs[1]); nt.links.new(em.outputs["Emission"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])

    # Tapered steam-jet cloud shooting diagonally UP-OUTWARD from right beneath Pickelhaube ear rim (`REF f1990`!)
    sgn = -1.0 if flip_x else 1.0
    lobes = [
        ((0.0, 0.0, 0.0), 0.13),
        ((0.14 * sgn, 0.0, 0.08), 0.21),
        ((0.28 * sgn, 0.0, 0.18), 0.26),
        ((0.36 * sgn, 0.0, 0.06), 0.18),
        ((0.18 * sgn, 0.0, 0.24), 0.19),
    ]
    parts = []
    for li, (lp, lr) in enumerate(lobes):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=lr, location=lp)
        o = bpy.context.active_object; o.scale = (1.06, 0.48, 0.96)
        for p in o.data.polygons: p.use_smooth = True
        o.data.materials.append(cld_m)
        parts.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    cloud = bpy.context.active_object
    cloud.name = f"{name}_Mesh"; cloud.parent = root; cloud.visible_shadow = False
    v6.add_solidify_ink(cloud, thickness=0.022)
    return root


# ==================== 10. CINEMA HORIZON SYSTEM: FARMLAND COUNTRYSIDE, EUROPEAN FARMHOUSE VILLAGE & CONNECTED CC0 TELEGRAPH LINES ====================

def make_v9_farmland_horizon_band(name="V9_FarmlandHorizon", y_start=40.0, y_end=260.0,
                                  x_half=240.0, z_base=0.65, z_rise=6.2, side=1,
                                  haze_col=(0.94, 0.84, 0.70), albedo_mult=1.0):
    """Vast rolling French/Belgian golden-wheat & olive-sage pastoral countryside stretching 260m to a CRISP HORIZON LINE!
    Eliminates the abrupt muddy-edge cutoff and gives authentic Ricks Clips infinite depth (`REF f1965/f1980/f1990`)!"""
    m = bpy.data.materials.new(f"{name}_Mat")
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.94
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.08

    tc = nt.nodes.new("ShaderNodeTexCoord")
    # Patchwork agricultural field grid (golden wheat strips, muted olive-green meadows, warm plowed loam + dark hedgerows!)
    mp_grid = nt.nodes.new("ShaderNodeMapping"); mp_grid.inputs["Scale"].default_value = (0.022, 0.032, 0.02)
    nt.links.new(tc.outputs["Object"], mp_grid.inputs["Vector"])
    vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.feature = 'F1'; vor.inputs["Scale"].default_value = 1.6
    vor.inputs["Randomness"].default_value = 0.35
    nt.links.new(mp_grid.outputs["Vector"], vor.inputs["Vector"])

    # Color-ramp mapping field cells into delicate muted European countryside tones (olive pasture, warm wheat, plowed loam, dark hedgerow)
    _sc = lambda r, g, b: (r * albedo_mult, g * albedo_mult, b * albedo_mult, 1.0)
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.interpolation = 'CONSTANT'
    rmp.color_ramp.elements[0].position = 0.0;  rmp.color_ramp.elements[0].color = _sc(0.24, 0.27, 0.14)  # Deep olive pasture
    rmp.color_ramp.elements[1].position = 0.84; rmp.color_ramp.elements[1].color = _sc(0.16, 0.19, 0.10)  # Dark hedgerow grove
    e1 = rmp.color_ramp.elements.new(0.26);     e1.color = _sc(0.46, 0.35, 0.18)                          # Muted golden wheat
    e2 = rmp.color_ramp.elements.new(0.58);     e2.color = _sc(0.32, 0.24, 0.14)                          # Harvested stubble / loam
    nt.links.new(vor.outputs["Color"], rmp.inputs["Fac"])

    # Subtle macro soil/grass breakup noise
    n_det = nt.nodes.new("ShaderNodeTexNoise"); n_det.inputs["Scale"].default_value = 0.18; n_det.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n_det.inputs["Vector"])
    mx_det = nt.nodes.new("ShaderNodeMix"); mx_det.data_type = 'RGBA'; mx_det.blend_type = 'MULTIPLY'; mx_det.inputs["Factor"].default_value = 0.26
    nt.links.new(rmp.outputs["Color"], mx_det.inputs["A"]); nt.links.new(n_det.outputs["Color"], mx_det.inputs["B"])

    # Smooth atmospheric aerial perspective blending far countryside delicately into horizon sky (`50m -> 240m`)
    cd_n = nt.nodes.new("ShaderNodeCameraData")
    hz_mr = nt.nodes.new("ShaderNodeMapRange"); hz_mr.interpolation_type = 'SMOOTHSTEP'
    hz_mr.inputs["From Min"].default_value = 48.0; hz_mr.inputs["From Max"].default_value = 240.0
    hz_mr.inputs["To Min"].default_value = 0.14; hz_mr.inputs["To Max"].default_value = 0.68; hz_mr.clamp = True
    nt.links.new(cd_n.outputs["View Z Depth"], hz_mr.inputs["Value"])
    mx_hz = nt.nodes.new("ShaderNodeMix"); mx_hz.data_type = 'RGBA'
    mx_hz.inputs["B"].default_value = (*haze_col, 1.0)
    nt.links.new(hz_mr.outputs["Result"], mx_hz.inputs["Factor"])
    nt.links.new(mx_det.outputs["Result"], mx_hz.inputs["A"])
    nt.links.new(mx_hz.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Cap rise gently so countryside hugs a vast cinematic low horizon rather than climbing like a steep desert wall!
    eff_rise = min(z_rise, 2.75)
    bm = bmesh.new()
    nx, ny = 64, 36
    grid = []
    for iy in range(ny + 1):
        u = iy / float(ny)
        vy = side * (y_start + (y_end - y_start) * u)
        row = []
        for ix in range(nx + 1):
            vx = -x_half + (2.0 * x_half) * (ix / float(nx))
            # Gentle panoramic rolling French hill profile tapering cleanly to a crisp straight horizon line!
            hill = z_base + eff_rise * (u ** 1.15)
            und  = (1.0 - 0.65 * u) * (0.75 * math.sin(vx * 0.032 + 0.5) + 0.42 * math.cos(vx * 0.068 - u * 2.4))
            row.append(bm.verts.new((vx, vy, hill + und * u)))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            if side >= 0:
                bm.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
            else:
                bm.faces.new((grid[iy][ix], grid[iy + 1][ix], grid[iy + 1][ix + 1], grid[iy][ix + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"{name}_Mesh"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    obj = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(obj)
    obj.data.materials.append(m)
    return obj


def make_v9_european_horizon_village(name="V9_EuroVillage", loc=(0.0, 42.0, 0.8),
                                     rot_z_deg=0.0, scale=1.0, include_church=True,
                                     haze_col=(0.94, 0.84, 0.70), albedo_mult=1.0):
    """Detailed Distant Belgian/French Farmhouse + Timber Barn + Hedgerow Trees + Optional Gothic Church Spire Ruin!
    Matches the authentic distant village silhouettes (`REF f1965/f1980/f1990` — pitched red-tile roof, recessed windows, chimney, trees!)."""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc); root.rotation_euler = Euler((0, 0, math.radians(rot_z_deg)), 'XYZ')
    root.scale = (scale, scale, scale)

    _sc = lambda rgb: tuple(c * albedo_mult for c in rgb)
    plaster_m = v6.make_hazed_matte(f"{name}_Plaster", _sc((0.78, 0.66, 0.52)), 0.90, haze_col, 24, 96, 0.36)
    stone_m   = v6.make_hazed_matte(f"{name}_Stone",   _sc((0.46, 0.40, 0.34)), 0.92, haze_col, 24, 96, 0.38)
    tile_m    = v6.make_hazed_matte(f"{name}_RedTile", _sc((0.62, 0.20, 0.11)), 0.80, haze_col, 24, 96, 0.32)
    slate_m   = v6.make_hazed_matte(f"{name}_Slate",   _sc((0.24, 0.22, 0.24)), 0.84, haze_col, 24, 96, 0.36)
    timber_m  = v6.make_hazed_matte(f"{name}_Timber",  _sc((0.22, 0.14, 0.08)), 0.88, haze_col, 24, 96, 0.34)
    win_m     = v6.make_hazed_matte(f"{name}_DarkWin", _sc((0.07, 0.06, 0.08)), 0.35, haze_col, 24, 96, 0.25)
    tree_m    = v6.make_hazed_matte(f"{name}_Cypress", _sc((0.16, 0.20, 0.11)), 0.92, haze_col, 24, 96, 0.38)

    def _add_gabled_house(tag, hx, hy, w, d, wall_h, roof_h, w_mat, r_mat, yaw=0.0):
        h_r = bpy.data.objects.new(f"{name}_{tag}", None); bpy.context.collection.objects.link(h_r)
        h_r.parent = root; h_r.location = (hx, hy, 0.0); h_r.rotation_euler = Euler((0, 0, yaw), 'XYZ')
        # Main masonry wall body
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, wall_h * 0.5))
        wb = bpy.context.active_object; wb.parent = h_r; wb.scale = (w, d, wall_h); wb.data.materials.append(w_mat)
        # Steep overhanging gabled pitched roof (real triangular prism w/ eaves!)
        bm = bmesh.new()
        hw, hd, ov = w * 0.5 + 0.28, d * 0.5 + 0.24, 0.12
        v0 = bm.verts.new((-hw, -hd, wall_h - ov)); v1 = bm.verts.new((hw, -hd, wall_h - ov))
        v2 = bm.verts.new((hw,  hd, wall_h - ov));  v3 = bm.verts.new((-hw, hd, wall_h - ov))
        vr0 = bm.verts.new((-hw, 0.0, wall_h + roof_h)); vr1 = bm.verts.new((hw, 0.0, wall_h + roof_h))
        bm.faces.new((v0, v1, vr1, vr0)); bm.faces.new((v2, v3, vr0, vr1))
        bm.faces.new((v3, v0, vr0)); bm.faces.new((v1, v2, vr1))
        bm.faces.new((v0, v3, v2, v1))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(f"{name}_{tag}_RoofM"); bm.to_mesh(me); bm.free()
        rf = bpy.data.objects.new(f"{name}_{tag}_Roof", me); bpy.context.collection.objects.link(rf)
        rf.parent = h_r; rf.data.materials.append(r_mat)
        # Brick chimney + dark multi-pane windows + timber door facing BOTH front & back (`±Y`)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(w * 0.26, 0.15, wall_h + roof_h * 0.85))
        ch = bpy.context.active_object; ch.parent = h_r; ch.scale = (0.42, 0.42, roof_h * 0.85); ch.data.materials.append(stone_m)
        for side_y in (-1.0, 1.0):
            for wx in (-w * 0.28, 0.0, w * 0.28):
                bpy.ops.mesh.primitive_cube_add(size=1.0, location=(wx, side_y * (d * 0.5 + 0.03), wall_h * 0.58))
                wn = bpy.context.active_object; wn.parent = h_r; wn.scale = (0.44, 0.08, 0.62); wn.data.materials.append(win_m)
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, side_y * (d * 0.5 + 0.03), 0.72))
            dr = bpy.context.active_object; dr.parent = h_r; dr.scale = (0.64, 0.08, 1.44); dr.data.materials.append(timber_m)
        return h_r

    # 1. Main Red-Tile Belgian Farmhouse + Attached Wooden Barn + Low Courtyard Stone Wall
    _add_gabled_house("MainFarm", 0.0, 0.0, w=5.6, d=3.6, wall_h=2.45, roof_h=1.75, w_mat=plaster_m, r_mat=tile_m, yaw=0.05)
    _add_gabled_house("SideBarn", 4.6, 0.6, w=3.8, d=3.0, wall_h=2.05, roof_h=1.35, w_mat=timber_m,  r_mat=slate_m, yaw=-0.12)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-4.2, -0.4, 0.52))
    wl = bpy.context.active_object; wl.parent = root; wl.scale = (3.4, 0.35, 1.05); wl.data.materials.append(stone_m)

    # 2. Cluster of dark village cypress/hedgerow trees framing the farmhouse naturally!
    for tx, ty, tr, th in [(-4.8, 1.2, 0.95, 3.8), (-3.5, 1.8, 0.78, 3.1), (7.2, 1.1, 1.05, 4.1), (8.6, 0.4, 0.80, 3.0)]:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=tr, location=(tx, ty, th * 0.58))
        tr_o = bpy.context.active_object; tr_o.parent = root; tr_o.scale = (0.95, 0.95, 1.65)
        for p in tr_o.data.polygons: p.use_smooth = True
        tr_o.data.materials.append(tree_m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.14, depth=th * 0.45, location=(tx, ty, th * 0.22))
        tk = bpy.context.active_object; tk.parent = root; tk.data.materials.append(timber_m)

    # 3. Optional Shattered Gothic Church Bell-Tower Ruin (right where smoking plume rises!)
    if include_church:
        cx, cy = 11.2, 1.8
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy, 2.8))
        tw = bpy.context.active_object; tw.parent = root; tw.scale = (2.1, 2.1, 5.6); tw.data.materials.append(stone_m)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.35, radius2=0.16, depth=3.2, location=(cx, cy, 7.1))
        sp = bpy.context.active_object; sp.parent = root; sp.rotation_euler = Euler((0, 0, math.pi / 4), 'XYZ'); sp.data.materials.append(slate_m)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx - 2.6, cy, 1.45))
        nv = bpy.context.active_object; nv.parent = root; nv.scale = (3.8, 2.4, 2.9); nv.data.materials.append(stone_m)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy - 1.08, 3.8))
        arch = bpy.context.active_object; arch.parent = root; arch.scale = (0.65, 0.14, 1.35); arch.data.materials.append(win_m)
    return root


def make_v9_connected_telegraph_line(name="V9_CC0TelegraphLine", pts_xyz=(), height=4.6, darken_mult=0.52):
    """Places INDIVIDUAL clean CC0 wooden utility poles (`preset_02` isolated from `modular_electricity_poles` — ZERO spare kit parts!)
    at each waypoint AND drapes 3 continuous sagging dark telephone wires pole-to-pole across the battlefield!"""
    import v7_studio_engine as v7
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    if not pts_xyz:
        return root

    wire_m = v6.get_limb_ink_mat()
    top_anchors = []
    for i, (px, py, pz) in enumerate(pts_xyz):
        pole = v7.load_v7_asset("modular_electricity_poles", f"{name}_Pole_{i}", loc=(px, py, pz),
                                rot_deg=(0, 0, 0), target_height=height, darken_mult=darken_mult)
        if pole is None:
            continue
        pole.parent = root
        # Isolate ONLY `preset_02` (single clean centered wooden telegraph pole w/ dual crossarms & ceramic insulators!)
        def _walk(o):
            out_l = [o]
            for c in list(o.children): out_l.extend(_walk(c))
            return out_l
        kept = []
        for o in _walk(pole):
            if o.type == 'MESH':
                if o.name.startswith("preset_02"):
                    kept.append(o)
                else:
                    bpy.data.objects.remove(o, do_unlink=True)
        # Re-center the kept single pole's local X onto exact `(px, py, pz)`!
        if kept:
            bpy.context.view_layer.update()
            avg_x = sum((o.matrix_world.translation.x) for o in kept) / len(kept)
            pole.location.x += (px - avg_x)
        top_anchors.append(Vector((px, py, pz + height * 0.78)))

    # Drape 3 parallel sagging dark catenary telephone wires continuously from pole to pole!
    if len(top_anchors) >= 2:
        cd = bpy.data.curves.new(f"{name}_CatenaryWires", 'CURVE')
        cd.dimensions = '3D'; cd.bevel_depth = 0.011; cd.resolution_u = 8
        for dy_off, dz_off in [(-0.28, 0.0), (0.0, 0.06), (0.28, 0.0)]:
            for idx in range(len(top_anchors) - 1):
                p0 = top_anchors[idx] + Vector((0, dy_off, dz_off))
                p1 = top_anchors[idx + 1] + Vector((0, dy_off, dz_off))
                span = (p1 - p0).length
                sag = min(0.65, span * 0.055)
                pm = p0.lerp(p1, 0.5) - Vector((0, 0, sag))
                sp = cd.splines.new('NURBS'); sp.points.add(2); sp.use_endpoint_u = True; sp.order_u = 3
                sp.points[0].co = (*p0, 1.0); sp.points[1].co = (*pm, 1.0); sp.points[2].co = (*p1, 1.0)
        wo = bpy.data.objects.new(f"{name}_WiresObj", cd); bpy.context.collection.objects.link(wo)
        wo.parent = root; wo.data.materials.append(wire_m)
    return root


def make_v9_ww1_bell_tent(name="V9_BellTent", loc=(0.0, 0.0, 0.0), scale=1.0, rot_z_deg=0.0,
                          tint=(0.74, 0.66, 0.50), haze_col=(0.86, 0.84, 0.82)):
    """High-Craft Sculpted WWI Military Canvas Bell-Tent (`REF f1216/f1218` exact silhouette!):
    - 24-sided vertical canvas skirt wall + gently sagging fluted canvas conical roof (smooth shaded + cloth folds!)
    - Wooden finial peak + dark recessed triangular open tent doorway + twin parted entry flaps + guy ropes & wooden stakes!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0.0, 0.0, math.radians(rot_z_deg)), 'XYZ')
    root.scale = (scale, scale, scale)

    # Woven canvas material with subtle vertical panel seams & warm weathered dirt gradient near base!
    cv_m = bpy.data.materials.new(f"{name}_Canvas")
    cv_m.use_nodes = True; nt = cv_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])
    n_c = nt.nodes.new("ShaderNodeTexNoise"); n_c.inputs["Scale"].default_value = 14.0; n_c.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n_c.inputs["Vector"])
    z_mud = nt.nodes.new("ShaderNodeMapRange"); z_mud.inputs["From Min"].default_value = 0.0; z_mud.inputs["From Max"].default_value = 0.75; z_mud.clamp = True
    nt.links.new(sep.outputs["Z"], z_mud.inputs["Value"])
    mx_b = nt.nodes.new("ShaderNodeMix"); mx_b.data_type = 'RGBA'
    mx_b.inputs["A"].default_value = (tint[0] * 0.45, tint[1] * 0.40, tint[2] * 0.34, 1.0)
    mx_b.inputs["B"].default_value = (*tint, 1.0)
    nt.links.new(z_mud.outputs["Result"], mx_b.inputs["Factor"])
    mx_n = nt.nodes.new("ShaderNodeMix"); mx_n.data_type = 'RGBA'; mx_n.blend_type = 'MULTIPLY'; mx_n.inputs["Factor"].default_value = 0.16
    nt.links.new(mx_b.outputs["Result"], mx_n.inputs["A"]); nt.links.new(n_c.outputs["Color"], mx_n.inputs["B"])
    nt.links.new(mx_n.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.90
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.12; bmp.inputs["Distance"].default_value = 0.015
    nt.links.new(n_c.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    dark_in_m = v6.make_hazed_matte(f"{name}_DarkDoor", (0.045, 0.038, 0.034), 0.96, haze_col, 15, 60, 0.14)
    wood_m    = v6.make_hazed_matte(f"{name}_PoleWood", (0.30, 0.18, 0.09), 0.84, haze_col, 15, 60, 0.14)
    rope_m    = v6.make_hazed_matte(f"{name}_Rope",     (0.54, 0.46, 0.34), 0.88, haze_col, 15, 60, 0.14)

    # Sculpted canvas bell-tent mesh with gentle catenary roof drape & vertical tension pleats (`bmesh`)
    bm = bmesh.new()
    n_u = 24
    rings = []
    profile = [
        (0.00, 1.72), (0.35, 1.68), (0.72, 1.64),  # Vertical canvas skirt wall
        (1.05, 1.38), (1.45, 1.02), (1.92, 0.64), (2.38, 0.28), (2.72, 0.05)  # Gently concave draped bell roof
    ]
    for ri, (rz, rr) in enumerate(profile):
        row = []
        pleat_amp = 0.035 if 1 <= ri <= 5 else 0.010
        for iu in range(n_u):
            ang = (iu / float(n_u)) * math.tau
            r_cur = rr + pleat_amp * math.cos(ang * 12.0)
            row.append(bm.verts.new((r_cur * math.cos(ang), r_cur * math.sin(ang), rz)))
        rings.append(row)
    for ri in range(len(rings) - 1):
        for iu in range(n_u):
            iu2 = (iu + 1) % n_u
            bm.faces.new((rings[ri][iu], rings[ri][iu2], rings[ri + 1][iu2], rings[ri + 1][iu]))
    tip = bm.verts.new((0.0, 0.0, 2.78))
    for iu in range(n_u):
        bm.faces.new((rings[-1][iu], rings[-1][(iu + 1) % n_u], tip))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"{name}_BodyM"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    body = bpy.data.objects.new(f"{name}_Body", me); bpy.context.collection.objects.link(body)
    body.parent = root; body.data.materials.append(cv_m)

    # Wooden center finial mast poking cleanly out of peak
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.042, depth=0.38, location=(0.0, 0.0, 2.86))
    fin = bpy.context.active_object; fin.parent = root; fin.data.materials.append(wood_m)

    # Dark recessed triangular tent doorway opening facing -Y + two curled back entry flaps!
    bm_d = bmesh.new()
    v0 = bm_d.verts.new((-0.56, -1.66, 0.0)); v1 = bm_d.verts.new((0.56, -1.66, 0.0))
    v2 = bm_d.verts.new((0.0, -1.10, 1.48))
    bm_d.faces.new((v0, v1, v2))
    me_d = bpy.data.meshes.new(f"{name}_DoorM"); bm_d.to_mesh(me_d); bm_d.free()
    door = bpy.data.objects.new(f"{name}_Door", me_d); bpy.context.collection.objects.link(door)
    door.parent = root; door.data.materials.append(dark_in_m)

    # 6 angled taut guy ropes & small wooden stakes anchoring tent eaves into mud!
    cd_r = bpy.data.curves.new(f"{name}_RopesC", 'CURVE'); cd_r.dimensions = '3D'; cd_r.bevel_depth = 0.008
    for gi in range(6):
        ang = gi * (math.tau / 6.0) + 0.52
        sp = cd_r.splines.new('POLY'); sp.points.add(1)
        sp.points[0].co = (1.64 * math.cos(ang), 1.64 * math.sin(ang), 0.72, 1.0)
        sp.points[1].co = (2.35 * math.cos(ang), 2.35 * math.sin(ang), 0.04, 1.0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.024, depth=0.22,
                                            location=(2.35 * math.cos(ang), 2.35 * math.sin(ang), 0.08))
        st = bpy.context.active_object; st.parent = root
        st.rotation_euler = Euler((0.25 * math.sin(ang), -0.25 * math.cos(ang), 0.0), 'XYZ')
        st.data.materials.append(wood_m)
    ro = bpy.data.objects.new(f"{name}_Ropes", cd_r); bpy.context.collection.objects.link(ro)
    ro.parent = root; ro.data.materials.append(rope_m)
    return root


def make_v9_wood_rings_mat(name="V9_SawnWoodRings", light_col=(0.86, 0.66, 0.36), dark_col=(0.44, 0.28, 0.13)):
    """Authentic Freshly Sawn Tree Stump / Fallen Log Concentric Growth-Ring & Radial Crack Material (`REF f0648`!)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.wave_type = 'RINGS'; wv.rings_direction = 'Z'
    wv.inputs["Scale"].default_value = 9.5; wv.inputs["Distortion"].default_value = 3.2; wv.inputs["Detail"].default_value = 5.0
    nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])

    # Subtle radial heartwood darkening near core + outer sapwood brightness
    n_gr = nt.nodes.new("ShaderNodeTexNoise"); n_gr.inputs["Scale"].default_value = 24.0; n_gr.inputs["Detail"].default_value = 8.0
    nt.links.new(tc.outputs["Object"], n_gr.inputs["Vector"])

    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].position = 0.18; rmp.color_ramp.elements[0].color = (*dark_col, 1.0)
    rmp.color_ramp.elements[1].position = 0.72; rmp.color_ramp.elements[1].color = (*light_col, 1.0)
    nt.links.new(wv.outputs["Fac"], rmp.inputs["Fac"])

    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs["Factor"].default_value = 0.18
    nt.links.new(rmp.outputs["Color"], mx.inputs["A"]); nt.links.new(n_gr.outputs["Color"], mx.inputs["B"])
    nt.links.new(mx.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.76

    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.22; bmp.inputs["Distance"].default_value = 0.012
    nt.links.new(wv.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m

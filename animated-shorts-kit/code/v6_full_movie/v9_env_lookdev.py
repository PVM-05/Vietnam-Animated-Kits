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
        # Preserve crisp V9.12b windswept cel cumulus silhouette (`0.468..0.512`, open royal-cobalt sky windows!)
        elif nd.type == 'MAP_RANGE' and abs(nd.inputs["From Min"].default_value - 0.468) < 0.04:
            if vivid_cobalt:
                nd.inputs["From Min"].default_value = 0.474
                nd.inputs["From Max"].default_value = 0.518
            else:
                nd.inputs["From Min"].default_value = 0.462
                nd.inputs["From Max"].default_value = 0.506
        elif nd.type == 'BACKGROUND' and abs(nd.inputs["Strength"].default_value - 0.28) < 0.06:
            nd.inputs["Strength"].default_value = env_strength
    return w


# ==================== 2. UNIFIED HEIGHT-BLENDED WET CLAY + PUDDLE SHADER ====================

def make_v9_wet_clay_puddle_mat(name="V9_WetClayPuddle", puddle_z=-0.125,
                                dry_col=(0.24, 0.108, 0.074), wet_col=(0.072, 0.044, 0.050),
                                water_col=(0.038, 0.054, 0.088),
                                haze_col=(0.68, 0.70, 0.80), haze_start=12.0, haze_end=56.0, haze_amt=0.40,
                                water_rough=0.025, coat_weight=0.90, coat_rough=0.032):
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

    # Macro organic irregularity breaking up exact Z contour into fractal jagged WWI crater shorelines (ZERO oval blue eggs!)
    n_macro = nt.nodes.new("ShaderNodeTexNoise")
    n_macro.inputs["Scale"].default_value = 0.34; n_macro.inputs["Detail"].default_value = 5.5
    n_macro.inputs["Roughness"].default_value = 0.62; n_macro.inputs["Distortion"].default_value = 0.35
    nt.links.new(geom.outputs["Position"], n_macro.inputs["Vector"])

    # Secondary ragged shoreline breakup + subtle sculpted clay relief (ZERO concentric rings!)
    n_clay = nt.nodes.new("ShaderNodeTexNoise")
    n_clay.inputs["Scale"].default_value = 1.45; n_clay.inputs["Detail"].default_value = 5.5
    n_clay.inputs["Roughness"].default_value = 0.64
    nt.links.new(geom.outputs["Position"], n_clay.inputs["Vector"])

    # Multi-scale fractal shoreline perturbation (`0.135` macro + `0.052` ragged micro -> irregular broken puddles!)
    sub_n = nt.nodes.new("ShaderNodeMath"); sub_n.operation = 'SUBTRACT'; sub_n.inputs[1].default_value = 0.5
    nt.links.new(n_macro.outputs["Fac"], sub_n.inputs[0])
    mul_n = nt.nodes.new("ShaderNodeMath"); mul_n.operation = 'MULTIPLY'; mul_n.inputs[1].default_value = 0.135
    nt.links.new(sub_n.outputs["Value"], mul_n.inputs[0])
    sub_c = nt.nodes.new("ShaderNodeMath"); sub_c.operation = 'SUBTRACT'; sub_c.inputs[1].default_value = 0.5
    nt.links.new(n_clay.outputs["Fac"], sub_c.inputs[0])
    mul_c = nt.nodes.new("ShaderNodeMath"); mul_c.operation = 'MULTIPLY'; mul_c.inputs[1].default_value = 0.052
    nt.links.new(sub_c.outputs["Value"], mul_c.inputs[0])
    z_p0 = nt.nodes.new("ShaderNodeMath"); z_p0.operation = 'ADD'
    nt.links.new(sep.outputs["Z"], z_p0.inputs[0]); nt.links.new(mul_n.outputs["Value"], z_p0.inputs[1])
    z_pert = nt.nodes.new("ShaderNodeMath"); z_pert.operation = 'ADD'
    nt.links.new(z_p0.outputs["Value"], z_pert.inputs[0]); nt.links.new(mul_c.outputs["Value"], z_pert.inputs[1])

    # Mask 1: Organic Jagged Rainwater Puddle Factor (crisp mirror pools breaking organically across mud!)
    wat_mr = nt.nodes.new("ShaderNodeMapRange"); wat_mr.interpolation_type = 'SMOOTHSTEP'
    wat_mr.inputs["From Min"].default_value = puddle_z - 0.004
    wat_mr.inputs["From Max"].default_value = puddle_z + 0.024
    wat_mr.inputs["To Min"].default_value = 1.0; wat_mr.inputs["To Max"].default_value = 0.0; wat_mr.clamp = True
    nt.links.new(z_pert.outputs["Value"], wat_mr.inputs["Value"])

    # Mask 2: Rich Damp Dark-Chocolate Mud Rim (18cm around rainwater pools!)
    wet_mr = nt.nodes.new("ShaderNodeMapRange"); wet_mr.interpolation_type = 'SMOOTHSTEP'
    wet_mr.inputs["From Min"].default_value = puddle_z + 0.004
    wet_mr.inputs["From Max"].default_value = puddle_z + 0.185
    wet_mr.inputs["To Min"].default_value = 1.0; wat_mr.clamp = True
    wet_mr.inputs["To Max"].default_value = 0.0; wet_mr.clamp = True
    nt.links.new(z_pert.outputs["Value"], wet_mr.inputs["Value"])

    # V9.12b Organic Damp Mud Mottling & Subtle Directional Wheel-Streak Relief (ZERO concentric target bullseye RINGS!)
    mp_strk = nt.nodes.new("ShaderNodeMapping")
    mp_strk.inputs["Scale"].default_value = (0.28, 0.72, 0.40)
    nt.links.new(geom.outputs["Position"], mp_strk.inputs["Vector"])
    n_mottle = nt.nodes.new("ShaderNodeTexNoise")
    n_mottle.inputs["Scale"].default_value = 0.85; n_mottle.inputs["Detail"].default_value = 4.5
    n_mottle.inputs["Roughness"].default_value = 0.56; n_mottle.inputs["Distortion"].default_value = 0.45
    nt.links.new(mp_strk.outputs["Vector"], n_mottle.inputs["Vector"])
    rut_rmp = nt.nodes.new("ShaderNodeMapRange"); rut_rmp.interpolation_type = 'SMOOTHSTEP'
    rut_rmp.inputs["From Min"].default_value = 0.42; rut_rmp.inputs["From Max"].default_value = 0.72
    rut_rmp.inputs["To Min"].default_value = 0.0; rut_rmp.inputs["To Max"].default_value = 1.0; rut_rmp.clamp = True
    nt.links.new(n_mottle.outputs["Fac"], rut_rmp.inputs["Value"])

    # Base clay variation + rich damp dark-soil patches
    clay_mix = nt.nodes.new("ShaderNodeMix"); clay_mix.data_type = 'RGBA'
    clay_mix.inputs["A"].default_value = (dry_col[0] * 0.50, dry_col[1] * 0.48, dry_col[2] * 0.54, 1.0)
    clay_mix.inputs["B"].default_value = (*dry_col, 1.0)
    nt.links.new(n_macro.outputs["Fac"], clay_mix.inputs["Factor"])

    rut_col = nt.nodes.new("ShaderNodeMix"); rut_col.data_type = 'RGBA'
    rut_fac = nt.nodes.new("ShaderNodeMath"); rut_fac.operation = 'MULTIPLY'; rut_fac.inputs[1].default_value = 0.36
    nt.links.new(rut_rmp.outputs["Result"], rut_fac.inputs[0])
    nt.links.new(rut_fac.outputs["Value"], rut_col.inputs["Factor"])
    nt.links.new(clay_mix.outputs["Result"], rut_col.inputs["A"])
    rut_col.inputs["B"].default_value = (wet_col[0] * 0.85, wet_col[1] * 0.82, wet_col[2] * 0.88, 1.0)

    # Blend dry clay -> saturated dark wet rim -> deep dark sky-mirroring rainwater pool!
    c_wet = nt.nodes.new("ShaderNodeMix"); c_wet.data_type = 'RGBA'
    nt.links.new(wet_mr.outputs["Result"], c_wet.inputs["Factor"])
    nt.links.new(rut_col.outputs["Result"], c_wet.inputs["A"])
    c_wet.inputs["B"].default_value = (*wet_col, 1.0)

    mud_wat_col = (
        water_col[0] * 0.35 + wet_col[0] * 0.35,
        water_col[1] * 0.35 + wet_col[1] * 0.35,
        water_col[2] * 0.42 + wet_col[2] * 0.35,
        1.0,
    )
    c_wat = nt.nodes.new("ShaderNodeMix"); c_wat.data_type = 'RGBA'
    nt.links.new(wat_mr.outputs["Result"], c_wat.inputs["Factor"])
    nt.links.new(c_wet.outputs["Result"], c_wat.inputs["A"])
    c_wat.inputs["B"].default_value = mud_wat_col

    # Distance atmospheric perspective haze (kept off close puddles so sky mirror pops cleanly!)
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

    # Smooth continuous Roughness: 0.62 (velvety matte clay) -> 0.24 (damp rim/ruts) -> 0.025 (crisp sky-mirroring puddles!)
    r_wet = nt.nodes.new("ShaderNodeMapRange")
    r_wet.inputs["From Min"].default_value = 0.0; r_wet.inputs["From Max"].default_value = 1.0
    r_wet.inputs["To Min"].default_value = 0.62; r_wet.inputs["To Max"].default_value = 0.24; r_wet.clamp = True
    nt.links.new(wet_mr.outputs["Result"], r_wet.inputs["Value"])

    r_fin = nt.nodes.new("ShaderNodeMix"); r_fin.data_type = 'FLOAT'
    nt.links.new(wat_mr.outputs["Result"], r_fin.inputs["Factor"])
    nt.links.new(r_wet.outputs["Result"], r_fin.inputs["A"])
    r_fin.inputs["B"].default_value = water_rough
    nt.links.new(r_fin.outputs["Result"], bsdf.inputs["Roughness"])

    if "Specular IOR Level" in bsdf.inputs:
        sp_rim = nt.nodes.new("ShaderNodeMix"); sp_rim.data_type = 'FLOAT'
        nt.links.new(wet_mr.outputs["Result"], sp_rim.inputs["Factor"])
        sp_rim.inputs["A"].default_value = 0.24; sp_rim.inputs["B"].default_value = 0.50
        sp_fin = nt.nodes.new("ShaderNodeMix"); sp_fin.data_type = 'FLOAT'
        nt.links.new(wat_mr.outputs["Result"], sp_fin.inputs["Factor"])
        nt.links.new(sp_rim.outputs["Result"], sp_fin.inputs["A"])
        sp_fin.inputs["B"].default_value = 0.82
        nt.links.new(sp_fin.outputs["Result"], bsdf.inputs["Specular IOR Level"])
    if "Coat Weight" in bsdf.inputs:
        # Crisp Ricks Clips sky-mirroring puddle sheen!
        coat_mul = nt.nodes.new("ShaderNodeMath"); coat_mul.operation = 'MULTIPLY'; coat_mul.inputs[1].default_value = coat_weight
        nt.links.new(wat_mr.outputs["Result"], coat_mul.inputs[0])
        nt.links.new(coat_mul.outputs["Value"], bsdf.inputs["Coat Weight"])
        bsdf.inputs["Coat Roughness"].default_value = coat_rough

    # V9.12b Silky Sculpted Clay + Organic Mottled Mud Relief (flattens completely inside rainwater mirrors!)
    inv_wat = nt.nodes.new("ShaderNodeMath"); inv_wat.operation = 'SUBTRACT'; inv_wat.inputs[0].default_value = 1.0
    nt.links.new(wat_mr.outputs["Result"], inv_wat.inputs[1])
    h_comb = nt.nodes.new("ShaderNodeMath"); h_comb.operation = 'MULTIPLY_ADD'; h_comb.inputs[1].default_value = -0.24
    nt.links.new(rut_rmp.outputs["Result"], h_comb.inputs[0]); nt.links.new(n_clay.outputs["Fac"], h_comb.inputs[2])
    bmp_str = nt.nodes.new("ShaderNodeMath"); bmp_str.operation = 'MULTIPLY'; bmp_str.inputs[1].default_value = 0.22
    nt.links.new(inv_wat.outputs["Value"], bmp_str.inputs[0])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Distance"].default_value = 0.032
    nt.links.new(bmp_str.outputs["Value"], bmp.inputs["Strength"])
    nt.links.new(h_comb.outputs["Value"], bmp.inputs["Height"])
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
    mp.inputs["Scale"].default_value = (9.5, 9.5, 1.1)     # V9.12 Clean bold graphic Ricks Clips wood flutes (ZERO fuzzy static!)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    # Clean painterly vertical bark grain (Detail=3.5 -> smooth illustrated ridges!)
    n_fib = nt.nodes.new("ShaderNodeTexNoise")
    n_fib.inputs["Scale"].default_value = 2.6; n_fib.inputs["Detail"].default_value = 3.5
    n_fib.inputs["Roughness"].default_value = 0.48; n_fib.inputs["Distortion"].default_value = 0.42
    nt.links.new(mp.outputs["Vector"], n_fib.inputs["Vector"])

    # Real Cycles Ambient Occlusion + Pointiness carving crisp graphic ink crevices into 3D flutes (`samples=2` fast!)
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 2
    ao.inputs["Distance"].default_value = 0.30

    ao_rmp = nt.nodes.new("ShaderNodeMapRange"); ao_rmp.interpolation_type = 'SMOOTHSTEP'
    ao_rmp.inputs["From Min"].default_value = 0.36; ao_rmp.inputs["From Max"].default_value = 0.84; ao_rmp.clamp = True
    nt.links.new(ao.outputs["AO"], ao_rmp.inputs["Value"])

    geom_b = nt.nodes.new("ShaderNodeNewGeometry")
    pt_rmp = nt.nodes.new("ShaderNodeMapRange"); pt_rmp.interpolation_type = 'SMOOTHSTEP'
    pt_rmp.inputs["From Min"].default_value = 0.478; pt_rmp.inputs["From Max"].default_value = 0.522; pt_rmp.clamp = True
    nt.links.new(geom_b.outputs["Pointiness"], pt_rmp.inputs["Value"])

    fib_rmp = nt.nodes.new("ShaderNodeMapRange"); fib_rmp.interpolation_type = 'SMOOTHSTEP'
    fib_rmp.inputs["From Min"].default_value = 0.28; fib_rmp.inputs["From Max"].default_value = 0.66; fib_rmp.clamp = True
    nt.links.new(n_fib.outputs["Fac"], fib_rmp.inputs["Value"])

    c0 = nt.nodes.new("ShaderNodeMath"); c0.operation = 'MULTIPLY'
    nt.links.new(ao_rmp.outputs["Result"], c0.inputs[0]); nt.links.new(pt_rmp.outputs["Result"], c0.inputs[1])
    comb = nt.nodes.new("ShaderNodeMath"); comb.operation = 'MULTIPLY'
    nt.links.new(c0.outputs["Value"], comb.inputs[0]); nt.links.new(fib_rmp.outputs["Result"], comb.inputs[1])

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
    bsdf.inputs["Roughness"].default_value = 0.80
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.16

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.26; bmp.inputs["Distance"].default_value = 0.020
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
    """V11 100% Real-GLB Low War-Torn European Horizon Skyline (`pf_ruined_gable`, `pf_ruined_nave`,
    `pf_timber_barn`, `pf_bell_tower`, `pf_brick_church` — ZERO grey cube/cone horizon blocks!)."""
    import v10_real3d_kit as v10
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = (0.0, y_dist, z_base)

    ruin_m = v6.make_hazed_matte(f"{name}_DarkRuin", (0.09, 0.08, 0.11), rough=0.94,
                                 haze_col=haze_col, start_m=24.0, end_m=95.0, haze_amt=0.30)
    spire_m = v6.make_hazed_matte(f"{name}_Spire", (0.12, 0.10, 0.13), rough=0.90,
                                  haze_col=haze_col, start_m=24.0, end_m=95.0, haze_amt=0.32)

    # Low bombed-out European village ruin silhouettes hugging the horizon (`h = 1.1..2.1m`)
    ruin_pool = ["pf_ruined_gable", "pf_ruined_nave", "pf_timber_barn"]
    x = x_range[0]
    idx = 0
    while x <= x_range[1]:
        bx = x + rng.uniform(-0.45, 0.45)
        by = rng.uniform(-2.2, 2.2)
        bh = rng.uniform(1.05, 1.95)
        aid = ruin_pool[idx % len(ruin_pool)]
        v10.spawn_v11_glb_instance(
            aid, f"{name}_Ruin_{idx}", loc=(bx, by, 0.0),
            rot_deg=(0, 0, rng.uniform(-35, 35)), target_height=bh,
            parent=root, override_mat=ruin_m,
        )
        x += 3.1
        idx += 1

    # Distant church bell towers & ruined church spires hugging the horizon (`h = 2.6..3.6m`)
    for si, (sx, sh, aid_s) in enumerate([
        (-15.5, 3.2, "pf_bell_tower"), (-10.8, 2.7, "pf_ruined_gable"),
        (  4.2, 3.1, "pf_bell_tower"), (  8.6, 3.6, "pf_brick_church"),
        ( 14.5, 2.8, "pf_ruined_nave"),
    ]):
        if not (x_range[0] <= sx <= x_range[1]):
            continue
        v10.spawn_v11_glb_instance(
            aid_s, f"{name}_Spire_{si}", loc=(sx, 0.6, 0.0),
            rot_deg=(0, 0, rng.uniform(-25, 25)), target_height=sh,
            parent=root, override_mat=spire_m,
        )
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
    """Deepen real `pf_barrage_balloon` `.glb` tan-ochre hull richness cleanly (ZERO floating cube cleats!)."""
    def _walk(o):
        out_l = [o]
        for c in o.children: out_l.extend(_walk(c))
        return out_l
    for o in _walk(blimp_root):
        if o.type == 'MESH' and o.data.materials:
            m = o.data.materials[0]
            if m and m.use_nodes and "TanHull" in m.name:
                for nd in m.node_tree.nodes:
                    if nd.type == 'BSDF_PRINCIPLED':
                        nd.inputs["Roughness"].default_value = 0.52
                    elif nd.type == 'MIX' and nd.data_type == 'RGBA':
                        nd.inputs["A"].default_value = (0.48, 0.28, 0.11, 1.0)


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

    # V9.13 Planar Windswept Stratocumulus Clouds (`comb_uv = (X/(Z+0.09), Y/(Z+0.09))`) — crisp horizontal sunlit morning clouds (`REF f0349 / f1185 / f1218 / f1230`!)
    z_add = nt.nodes.new("ShaderNodeMath"); z_add.operation = 'ADD'; z_add.inputs[1].default_value = 0.09
    nt.links.new(sep.outputs["Z"], z_add.inputs[0])
    z_max = nt.nodes.new("ShaderNodeMath"); z_max.operation = 'MAXIMUM'; z_max.inputs[1].default_value = 0.055
    nt.links.new(z_add.outputs["Value"], z_max.inputs[0])
    div_x = nt.nodes.new("ShaderNodeMath"); div_x.operation = 'DIVIDE'
    nt.links.new(sep.outputs["X"], div_x.inputs[0]); nt.links.new(z_max.outputs["Value"], div_x.inputs[1])
    div_y = nt.nodes.new("ShaderNodeMath"); div_y.operation = 'DIVIDE'
    nt.links.new(sep.outputs["Y"], div_y.inputs[0]); nt.links.new(z_max.outputs["Value"], div_y.inputs[1])
    comb_uv = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(div_x.outputs["Value"], comb_uv.inputs["X"]); nt.links.new(div_y.outputs["Value"], comb_uv.inputs["Y"])

    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.48, 1.75, 1.0)
    mp.inputs["Location"].default_value = (0.55, 0.22, 0.0)
    nt.links.new(comb_uv.outputs["Vector"], mp.inputs["Vector"])

    n_cld = nt.nodes.new("ShaderNodeTexNoise")
    n_cld.inputs["Scale"].default_value = 1.18; n_cld.inputs["Detail"].default_value = 5.0
    n_cld.inputs["Roughness"].default_value = 0.52; n_cld.inputs["Distortion"].default_value = 0.36
    nt.links.new(mp.outputs["Vector"], n_cld.inputs["Vector"])

    mp_sh = nt.nodes.new("ShaderNodeMapping"); mp_sh.inputs["Location"].default_value = (0.18, -0.30, 0.0)
    nt.links.new(mp.outputs["Vector"], mp_sh.inputs["Vector"])
    n_sh = nt.nodes.new("ShaderNodeTexNoise")
    n_sh.inputs["Scale"].default_value = 1.18; n_sh.inputs["Detail"].default_value = 4.4
    n_sh.inputs["Roughness"].default_value = 0.48; n_sh.inputs["Distortion"].default_value = 0.32
    nt.links.new(mp_sh.outputs["Vector"], n_sh.inputs["Vector"])

    # Crisp painterly cloud silhouette edge (`0.452..0.496`) with 2-tone warm sunlit top vs dusty lavender belly!
    cld_mask = nt.nodes.new("ShaderNodeMapRange"); cld_mask.interpolation_type = 'SMOOTHSTEP'
    cld_mask.inputs["From Min"].default_value = 0.452; cld_mask.inputs["From Max"].default_value = 0.496; cld_mask.clamp = True
    nt.links.new(n_cld.outputs["Fac"], cld_mask.inputs["Value"])

    lit_d = nt.nodes.new("ShaderNodeMath"); lit_d.operation = 'SUBTRACT'
    nt.links.new(n_cld.outputs["Fac"], lit_d.inputs[0]); nt.links.new(n_sh.outputs["Fac"], lit_d.inputs[1])
    lit_mr = nt.nodes.new("ShaderNodeMapRange"); lit_mr.interpolation_type = 'SMOOTHSTEP'
    lit_mr.inputs["From Min"].default_value = -0.022; lit_mr.inputs["From Max"].default_value = 0.024; lit_mr.clamp = True
    nt.links.new(lit_d.outputs["Value"], lit_mr.inputs["Value"])

    cld_col = nt.nodes.new("ShaderNodeMix"); cld_col.data_type = 'RGBA'
    cld_col.inputs["A"].default_value = (0.48, 0.46, 0.62, 1.0)
    cld_col.inputs["B"].default_value = (1.02, 0.96, 0.86, 1.0)
    nt.links.new(lit_mr.outputs["Result"], cld_col.inputs["Factor"])

    z_cld = nt.nodes.new("ShaderNodeMapRange"); z_cld.interpolation_type = 'SMOOTHSTEP'
    z_cld.inputs["From Min"].default_value = 0.025; z_cld.inputs["From Max"].default_value = 0.12; z_cld.clamp = True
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
    """V11 100% Real-GLB Woven Willow/Wattle Trench Wall (`pf_wattle_fence`, `REF f0349` — ZERO flat cubes!).
    Tiles real Polyfork `pf_wattle_fence` (`4.00 x 0.23 x 1.26m`) across `width` with warm golden-cinnamon tint
    and real `pf_oak_plank_tile` dark backing behind slits so ZERO sky light leaks through!"""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)

    n_seg = max(2, int(math.ceil(width / 3.6)))
    seg_w = width / float(n_seg)
    for si in range(n_seg):
        sx = -width * 0.5 + (si + 0.5) * seg_w
        v10.spawn_v11_glb_instance(
            "pf_wattle_fence", f"{name}_Seg_{si}", loc=(sx, 0.0, 0.0), rot_deg=(0, 0, 0),
            target_dims=(seg_w + 0.06, 0.24, height), parent=root,
            darken_mult=0.92, tint_rgb=(1.08, 0.78, 0.52),
        )
    # Dark real-GLB plank backing behind woven wattle so zero daylight leaks through weave gaps
    back_m = v6.a.make_matte_mat(f"{name}_BackDark", (0.14, 0.08, 0.04), (0.06, 0.03, 0.02))
    v10.spawn_v11_glb_instance(
        "pf_oak_plank_tile", f"{name}_BackPlank", loc=(0.0, 0.11, height * 0.5),
        rot_deg=(90, 0, 0), target_dims=(width, height, 0.05),
        parent=root, center_z=True, override_mat=back_m,
    )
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

    # V9.13 Planar Stormy Moonlit Overcast Deck (`comb_uv = (X/(Z+0.12), Y/(Z+0.12))` — silky dramatic clouds, ZERO zebra noise stripes!)
    z_add = nt.nodes.new("ShaderNodeMath"); z_add.operation = 'ADD'; z_add.inputs[1].default_value = 0.12
    nt.links.new(sep.outputs["Z"], z_add.inputs[0])
    z_max = nt.nodes.new("ShaderNodeMath"); z_max.operation = 'MAXIMUM'; z_max.inputs[1].default_value = 0.06
    nt.links.new(z_add.outputs["Value"], z_max.inputs[0])
    dx = nt.nodes.new("ShaderNodeMath"); dx.operation = 'DIVIDE'
    nt.links.new(sep.outputs["X"], dx.inputs[0]); nt.links.new(z_max.outputs["Value"], dx.inputs[1])
    dy = nt.nodes.new("ShaderNodeMath"); dy.operation = 'DIVIDE'
    nt.links.new(sep.outputs["Y"], dy.inputs[0]); nt.links.new(z_max.outputs["Value"], dy.inputs[1])
    cuv = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(dx.outputs["Value"], cuv.inputs["X"]); nt.links.new(dy.outputs["Value"], cuv.inputs["Y"])

    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.46, 1.20, 1.0)
    mp.inputs["Location"].default_value = (0.35, -0.25, 0.0)
    nt.links.new(cuv.outputs["Vector"], mp.inputs["Vector"])
    n_st = nt.nodes.new("ShaderNodeTexNoise")
    n_st.inputs["Scale"].default_value = 0.92; n_st.inputs["Detail"].default_value = 4.2
    n_st.inputs["Roughness"].default_value = 0.50; n_st.inputs["Distortion"].default_value = 0.32
    nt.links.new(mp.outputs["Vector"], n_st.inputs["Vector"])

    st_mr = nt.nodes.new("ShaderNodeMapRange"); st_mr.interpolation_type = 'SMOOTHSTEP'
    st_mr.inputs["From Min"].default_value = 0.36; st_mr.inputs["From Max"].default_value = 0.66; st_mr.clamp = True
    nt.links.new(n_st.outputs["Fac"], st_mr.inputs["Value"])

    # Mix deep midnight storm cloud bellies vs soft moonlit slate-silver cloud tops
    st_col = nt.nodes.new("ShaderNodeMix"); st_col.data_type = 'RGBA'
    st_col.inputs["A"].default_value = (0.022, 0.034, 0.068, 1.0)
    st_col.inputs["B"].default_value = (0.28, 0.34, 0.46, 1.0)
    nt.links.new(st_mr.outputs["Result"], st_col.inputs["Factor"])

    # Keep upper zenith brooding dark navy while horizon carries soft stormy clouds!
    z_cldf = nt.nodes.new("ShaderNodeMapRange"); z_cldf.interpolation_type = 'SMOOTHSTEP'
    z_cldf.inputs["From Min"].default_value = 0.02; z_cldf.inputs["From Max"].default_value = 0.55
    z_cldf.inputs["To Min"].default_value = 0.52; z_cldf.inputs["To Max"].default_value = 0.24; z_cldf.clamp = True
    nt.links.new(sep.outputs["Z"], z_cldf.inputs["Value"])

    sky_mix = nt.nodes.new("ShaderNodeMix"); sky_mix.data_type = 'RGBA'
    nt.links.new(z_cldf.outputs["Result"], sky_mix.inputs["Factor"])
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

    # V9.13 Velvety Matte Night Charcoal Mud (`70%`, Roughness=0.66, Coat=0) + Localized Organic Wet Puddle Patches (`30%`, Roughness=0.16, Coat=0.45) — ZERO chrome floor & ZERO RINGS!
    puddle_mask = nt.nodes.new("ShaderNodeMapRange"); puddle_mask.interpolation_type = 'SMOOTHSTEP'
    puddle_mask.inputs["From Min"].default_value = 0.52; puddle_mask.inputs["From Max"].default_value = 0.66
    puddle_mask.inputs["To Min"].default_value = 0.0; puddle_mask.inputs["To Max"].default_value = 1.0; puddle_mask.clamp = True
    nt.links.new(n_big.outputs["Fac"], puddle_mask.inputs["Value"])

    r_mr = nt.nodes.new("ShaderNodeMapRange"); r_mr.interpolation_type = 'SMOOTHSTEP'
    r_mr.inputs["From Min"].default_value = 0.0; r_mr.inputs["From Max"].default_value = 1.0
    r_mr.inputs["To Min"].default_value = 0.66; r_mr.inputs["To Max"].default_value = 0.15; r_mr.clamp = True
    nt.links.new(puddle_mask.outputs["Result"], r_mr.inputs["Value"])
    nt.links.new(r_mr.outputs["Result"], bsdf.inputs["Roughness"])

    if "Specular IOR Level" in bsdf.inputs:
        sp_m = nt.nodes.new("ShaderNodeMix"); sp_m.data_type = 'FLOAT'
        sp_m.inputs["A"].default_value = 0.22; sp_m.inputs["B"].default_value = 0.62
        nt.links.new(puddle_mask.outputs["Result"], sp_m.inputs["Factor"])
        nt.links.new(sp_m.outputs["Result"], bsdf.inputs["Specular IOR Level"])
    if "Coat Weight" in bsdf.inputs:
        ct_m = nt.nodes.new("ShaderNodeMath"); ct_m.operation = 'MULTIPLY'; ct_m.inputs[1].default_value = 0.45
        nt.links.new(puddle_mask.outputs["Result"], ct_m.inputs[0])
        nt.links.new(ct_m.outputs["Value"], bsdf.inputs["Coat Weight"])
        bsdf.inputs["Coat Roughness"].default_value = 0.12

    # Clean sculpted Ricks Clips painterly night mud relief (flattens cleanly inside wet puddle patches — ZERO concentric RINGS!)
    bmp_wt = nt.nodes.new("ShaderNodeMapRange")
    bmp_wt.inputs["From Min"].default_value = 0.0; bmp_wt.inputs["From Max"].default_value = 1.0
    bmp_wt.inputs["To Min"].default_value = 0.18; bmp_wt.inputs["To Max"].default_value = 0.02; bmp_wt.clamp = True
    nt.links.new(puddle_mask.outputs["Result"], bmp_wt.inputs["Value"])

    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Distance"].default_value = 0.024
    nt.links.new(bmp_wt.outputs["Result"], bmp.inputs["Strength"])
    nt.links.new(n_rip.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_v9_mini_brass_naval_cannon(name="V9_MiniBrassCannon", loc=(0, 0, 0), rot_z=0.0):
    """V11 100% Real-GLB 1/6-Scale Shiny Antique Brass Naval Toy Cannon (`pf_deck_cannon`, `REF f0476`!):
    - Loads real Polyfork `pf_deck_cannon` (6 sub-meshes: `barrel-iron`, `carriage`, 4 truck wheels!),
      rotated `+90°` around Z so barrel aims cleanly along local `+X`!
    - Shades barrel in shiny antique metallic brass & carriage in dark mahogany + dark iron trucks!"""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0.0, 0.0, rot_z), 'XYZ')

    brass_m = bpy.data.materials.new(f"{name}_Brass")
    brass_m.use_nodes = True; nt = brass_m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.88, 0.66, 0.18, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.48
    bsdf.inputs["Roughness"].default_value = 0.38
    wood_m = v6.a.make_matte_mat(f"{name}_Mahogany", (0.16, 0.068, 0.038), (0.06, 0.024, 0.014), rough=0.78)
    iron_m = v6.a.make_matte_mat(f"{name}_DarkIron", (0.12, 0.12, 0.14), (0.05, 0.05, 0.06), rough=0.68)

    barrel_piv = bpy.data.objects.new(f"{name}_BarrelPiv", None)
    bpy.context.collection.objects.link(barrel_piv)
    barrel_piv.parent = root; barrel_piv.location = (0.0, 0.0, 0.0)

    # Load real `pf_deck_cannon` (`-Y` muzzle -> rot_z=+90° aims muzzle along `+X`!)
    cn = v10.load_v10_isolated_asset(
        "pf_deck_cannon", f"{name}_GLB", loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 90.0),
        target_dims=(0.42, 0.86, 0.38), darken_mult=0.85,
    )
    if cn:
        cn.parent = barrel_piv
        def _walk(o):
            out_l = [o]
            for c in o.children: out_l.extend(_walk(c))
            return out_l
        for o in _walk(cn):
            if o.type == 'MESH':
                nl = o.name.lower()
                o.data.materials.clear()
                if "barrel" in nl:
                    o.data.materials.append(brass_m)
                elif "truck" in nl:
                    o.data.materials.append(iron_m)
                else:
                    o.data.materials.append(wood_m)

    rm = Euler((0.0, 0.0, rot_z), 'XYZ').to_matrix()
    muzzle_w = Vector(loc) + rm @ Vector((0.50, 0.0, 0.28))
    breech_w = Vector(loc) + rm @ Vector((-0.30, 0.0, 0.26))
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

    # V9.12b True Atmospheric Aerial Scattering: blend backlit far hills into luminous sky-mist Emission (ZERO black backlit horizon bar!)
    cd_n = nt.nodes.new("ShaderNodeCameraData")
    hz_mr = nt.nodes.new("ShaderNodeMapRange"); hz_mr.interpolation_type = 'SMOOTHSTEP'
    hz_mr.inputs["From Min"].default_value = 42.0; hz_mr.inputs["From Max"].default_value = 210.0
    hz_mr.inputs["To Min"].default_value = 0.22; hz_mr.inputs["To Max"].default_value = 0.78; hz_mr.clamp = True
    nt.links.new(cd_n.outputs["View Z Depth"], hz_mr.inputs["Value"])
    mx_hz = nt.nodes.new("ShaderNodeMix"); mx_hz.data_type = 'RGBA'
    mx_hz.inputs["B"].default_value = (*haze_col, 1.0)
    nt.links.new(hz_mr.outputs["Result"], mx_hz.inputs["Factor"])
    nt.links.new(mx_det.outputs["Result"], mx_hz.inputs["A"])
    nt.links.new(mx_hz.outputs["Result"], bsdf.inputs["Base Color"])

    em_mr = nt.nodes.new("ShaderNodeMapRange"); em_mr.interpolation_type = 'SMOOTHSTEP'
    em_mr.inputs["From Min"].default_value = 55.0; em_mr.inputs["From Max"].default_value = 185.0
    em_mr.inputs["To Min"].default_value = 0.08; em_mr.inputs["To Max"].default_value = 0.76; em_mr.clamp = True
    nt.links.new(cd_n.outputs["View Z Depth"], em_mr.inputs["Value"])
    em_mist = nt.nodes.new("ShaderNodeEmission")
    em_mist.inputs["Color"].default_value = (*haze_col, 1.0)
    em_mist.inputs["Strength"].default_value = 0.80
    sh_mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(em_mr.outputs["Result"], sh_mix.inputs["Fac"])
    nt.links.new(bsdf.outputs["BSDF"], sh_mix.inputs[1])
    nt.links.new(em_mist.outputs["Emission"], sh_mix.inputs[2])
    nt.links.new(sh_mix.outputs["Shader"], out.inputs["Surface"])

    # Gentle organic rolling skyline ridge (retains natural low hill silhouettes all the way to horizon — ZERO ruler-straight flat bar!)
    eff_rise = min(z_rise, 2.25)
    bm = bmesh.new()
    nx, ny = 64, 36
    grid = []
    for iy in range(ny + 1):
        u = iy / float(ny)
        vy = side * (y_start + (y_end - y_start) * u)
        row = []
        for ix in range(nx + 1):
            vx = -x_half + (2.0 * x_half) * (ix / float(nx))
            hill = z_base + eff_rise * (u ** 1.15)
            und  = (0.35 + 0.65 * u) * (1.20 * math.sin(vx * 0.028 + 0.5) + 0.60 * math.cos(vx * 0.064 - u * 1.8))
            row.append(bm.verts.new((vx, vy, hill + und)))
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
    obj.visible_shadow = False
    obj.data.materials.append(m)
    return obj


def make_v9_european_horizon_village(name="V9_EuroVillage", loc=(0.0, 42.0, 0.8),
                                     rot_z_deg=0.0, scale=1.0, include_church=True,
                                     haze_col=(0.94, 0.84, 0.70), albedo_mult=1.0):
    """V11 100% Real-GLB Belgian/French Horizon Village (`pf_detached_house`, `pf_timber_barn`,
    `pf_field_barn`, `pf_parish_church` / `pf_brick_church`, `pf_ruined_nave`, `dead_tree_trunk_02` —
    ZERO hand-drawn cube houses, pyramid roofs, or ico-sphere lollipop trees!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc); root.rotation_euler = Euler((0, 0, math.radians(rot_z_deg)), 'XYZ')
    root.scale = (scale, scale, scale)

    dk = max(0.18, min(0.82, 0.62 * albedo_mult))
    h_fac = 0.56 if albedo_mult >= 0.6 else 0.32

    # 1. Main Real Polyfork European Farmhouse (`pf_detached_house`) + Timber Barn (`pf_timber_barn`) + Ruined Wall (`pf_ruined_nave`)!
    v10.spawn_v11_glb_instance(
        "pf_detached_house", f"{name}_MainFarm", loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 5.0),
        target_height=4.8, parent=root, darken_mult=dk, haze_col=haze_col, haze_fac=h_fac,
    )
    v10.spawn_v11_glb_instance(
        "pf_timber_barn", f"{name}_SideBarn", loc=(5.2, 0.7, 0.0), rot_deg=(0, 0, -14.0),
        target_height=3.9, parent=root, darken_mult=dk * 0.94, haze_col=haze_col, haze_fac=h_fac,
    )
    v10.spawn_v11_glb_instance(
        "pf_ruined_nave", f"{name}_CourtWall", loc=(-4.4, -0.3, 0.0), rot_deg=(0, 0, 82.0),
        target_height=1.9, parent=root, darken_mult=dk * 0.88, haze_col=haze_col, haze_fac=h_fac,
    )

    # 2. Real Scanned Upright Village Hedgerow / Bare Stumps (`shrub_01` + `tree_stump_01` — NEVER horizontal fallen logs!)
    tree_m = v6.make_hazed_matte(f"{name}_Cypress", tuple(c * albedo_mult for c in (0.14, 0.17, 0.11)),
                                 0.94, haze_col, 18, 72, 0.62)
    shrub_aid = "shrub_01" if v10.has_3d_asset("shrub_01") else "tree_stump_01"
    for ti, (tx, ty, th) in enumerate([(-5.2, 1.4, 3.2), (-3.5, 1.9, 2.6), (8.2, 1.2, 3.4), (9.6, 0.5, 2.7)]):
        v10.spawn_v11_glb_instance(
            shrub_aid if ti % 2 == 0 else "tree_stump_01", f"{name}_Tree_{ti}",
            loc=(tx, ty, 0.0), rot_deg=(0, 0, ti * 65.0),
            target_dims=(1.25, 1.25, th) if ti % 2 == 0 else (0.65, 0.65, th),
            parent=root, override_mat=tree_m,
        )

    # 3. Real Polyfork Gothic Brick Church Spire + Ruined Gable (`pf_brick_church` + `pf_ruined_gable` / `skf_ruined_church`!)
    if include_church:
        cx, cy = 11.4, 1.8
        if v10.has_3d_asset("skf_ruined_church"):
            v10.load_v10_isolated_asset(
                "skf_ruined_church", f"{name}_SKFChurch", loc=(cx, cy, 0.0), rot_deg=(0, 0, -18),
                target_height=9.2, darken_mult=dk, haze_col=haze_col, haze_fac=h_fac,
            ).parent = root
        else:
            v10.spawn_v11_glb_instance(
                "pf_brick_church", f"{name}_Church", loc=(cx, cy, 0.0), rot_deg=(0, 0, -18.0),
                target_height=9.2, parent=root, darken_mult=dk, haze_col=haze_col, haze_fac=h_fac,
            )
            v10.spawn_v11_glb_instance(
                "pf_ruined_gable", f"{name}_RuinedWing", loc=(cx - 3.6, cy + 0.6, 0.0), rot_deg=(0, 0, 12.0),
                target_height=4.0, parent=root, darken_mult=dk * 0.90, haze_col=haze_col, haze_fac=h_fac,
            )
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
    """V11 100% Real-GLB WWI Military Canvas Tent (`pf_commander_tent` / `pf_soldiers_tent` / `skf_military_tent`,
    `REF f1216/f1218` — ZERO procedural cone/cylinder tents!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0.0, 0.0, math.radians(rot_z_deg)), 'XYZ')
    root.scale = (scale, scale, scale)

    if v10.has_3d_asset("skf_military_tent"):
        t_obj = v10.load_v10_isolated_asset("skf_military_tent", f"{name}_SKF", loc=(0, 0, 0),
                                            target_dims=(2.8, 2.8, 2.45), darken_mult=0.82, tint_rgb=tint,
                                            haze_col=haze_col, haze_fac=0.14)
        if t_obj: t_obj.parent = root
    else:
        # Compact military camp proportions (`2.6 x 2.6 x 2.25m`) so sky & horizon camp silhouette breathe (`REF f1218`!)
        v10.spawn_v11_glb_instance(
            "pf_soldiers_tent", f"{name}_GLB", loc=(0, 0, 0), rot_deg=(0, 0, 0),
            target_dims=(2.60, 2.60, 2.25), parent=root, darken_mult=0.84, tint_rgb=tint,
            haze_col=haze_col, haze_fac=0.18,
        )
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

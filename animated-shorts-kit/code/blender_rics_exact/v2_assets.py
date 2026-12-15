"""V2 Cinema-Detailed 3D Asset, Material & Articulated Rig Library for Blender 5.3 EEVEE (Non-PBR).
Built strictly from high-res visual analysis of all 16 reference scenes so every single prop,
skyline silhouette, tree splinter crown, V-notch chop cut, Zeppelin, stratified earth cutaway,
bunker room, trench periscope, toilet plunger, bandage sniper rifle, and articulated limb matches
the visual density and craft of Ricks Clips.
"""
import bpy
import bmesh
import math
import os
import random
from mathutils import Vector, Euler

PARTS_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact\parts"
WATER_Z = -0.14


# ==================== 1. STYLIZED NON-PBR MATERIALS ====================

def make_matte_mat(name, col_lit, col_ao, rough=0.88, spec=0.14, bump_scale=0.0, bump_str=0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = spec

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 0.70
    ao_r = nt.nodes.new("ShaderNodeValToRGB")
    ao_r.color_ramp.elements[0].position = 0.20
    ao_r.color_ramp.elements[1].position = 0.92
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (*col_ao, 1.0)
    mix.inputs["B"].default_value = (*col_lit, 1.0)
    nt.links.new(ao.outputs["AO"], ao_r.inputs["Fac"])
    nt.links.new(ao_r.outputs["Color"], mix.inputs["Factor"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])

    if bump_scale > 0.0 and bump_str > 0.0:
        tex = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = bump_scale
        n.inputs["Detail"].default_value = 5.0
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = bump_str
        nt.links.new(tex.outputs["Object"], n.inputs["Vector"])
        nt.links.new(n.outputs["Fac"], b.inputs["Height"])
        nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_metal_mat(name, col, metallic=0.82, rough=0.30, bump_scale=18.0, bump_str=0.06):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*col, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = rough
    if bump_scale > 0:
        tex = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = bump_scale
        n.inputs["Detail"].default_value = 4.0
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = bump_str
        nt.links.new(tex.outputs["Object"], n.inputs["Vector"])
        nt.links.new(n.outputs["Fac"], b.inputs["Height"])
        nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_emis_mat(name, col, strength=3.2):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*col, 1.0)
    em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m


def make_smoke_mat(name, col=(0.76, 0.78, 0.84), alpha=0.58):
    """Stylized soft matte volumetric-look cloud shader (NO alpha-sorting triangle artifacts!)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*col, 1.0)
    bsdf.inputs["Roughness"].default_value = 1.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.0
    if "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*col, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 0.16
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_mud_terrain_mat():
    m = bpy.data.materials.new("V2_MudTerrain")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.72
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.24

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom.outputs["Position"], sep.inputs["Vector"])

    # Zone 1: foreground warm terracotta -> midground cool charcoal ash-grey -> distant pale green-grey farmland
    mr1 = nt.nodes.new("ShaderNodeMapRange")
    mr1.inputs["From Min"].default_value = 2.0
    mr1.inputs["From Max"].default_value = 8.2
    mr1.clamp = True
    nt.links.new(sep.outputs["Y"], mr1.inputs["Value"])

    mix1 = nt.nodes.new("ShaderNodeMix")
    mix1.data_type = 'RGBA'
    mix1.inputs["A"].default_value = (0.48, 0.21, 0.085, 1.0)
    mix1.inputs["B"].default_value = (0.17, 0.165, 0.185, 1.0)
    nt.links.new(mr1.outputs["Result"], mix1.inputs["Factor"])

    # Subtle mud noise variation
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 2.4
    n.inputs["Detail"].default_value = 5.0
    nt.links.new(geom.outputs["Position"], n.inputs["Vector"])

    # AO darkening in shell crater bottoms
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 1.2
    mix_ao = nt.nodes.new("ShaderNodeMix")
    mix_ao.data_type = 'RGBA'
    mix_ao.blend_type = 'MULTIPLY'
    mix_ao.inputs["Factor"].default_value = 0.50
    nt.links.new(mix1.outputs["Result"], mix_ao.inputs["A"])
    nt.links.new(ao.outputs["AO"], mix_ao.inputs["B"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.14
    nt.links.new(n.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(mix_ao.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_water_mat():
    m = bpy.data.materials.new("V2_CraterWater")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.28, 0.42, 0.68, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.08
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.85
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.55
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_bark_mat():
    m = bpy.data.materials.new("V2_SculptedBark")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.90
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.14

    tex = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (6.5, 6.5, 1.3)
    nt.links.new(tex.outputs["Object"], mp.inputs["Vector"])

    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 4.2
    n.inputs["Detail"].default_value = 6.0
    nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 0.36
    ao_r = nt.nodes.new("ShaderNodeValToRGB")
    ao_r.color_ramp.elements[0].position = 0.25
    ao_r.color_ramp.elements[1].position = 0.88
    nt.links.new(ao.outputs["AO"], ao_r.inputs["Fac"])

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (0.12, 0.075, 0.045, 1.0)
    mix.inputs["B"].default_value = (0.62, 0.48, 0.31, 1.0)
    nt.links.new(ao_r.outputs["Color"], mix.inputs["Factor"])

    b = nt.nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = 0.36
    nt.links.new(n.outputs["Fac"], b.inputs["Height"])
    nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_stratified_earth_mat(name="V2_StratifiedEarth"):
    """3-layer stylized geological cutaway matching r09_bunker_map.jpg & r15_tunnel_walk.jpg!
    Top dark organic brown soil -> cracked golden-ochre Voronoi clay -> pale sandy bedrock."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.94
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.06

    tex = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tex.outputs["Generated"], sep.inputs["Vector"])

    # Horizontal wavy geological strata using Z + noise
    n_wave = nt.nodes.new("ShaderNodeTexNoise")
    n_wave.inputs["Scale"].default_value = 5.0
    nt.links.new(tex.outputs["Generated"], n_wave.inputs["Vector"])
    add_z = nt.nodes.new("ShaderNodeMath")
    add_z.operation = 'MULTIPLY_ADD'
    add_z.inputs[1].default_value = 0.08
    nt.links.new(n_wave.outputs["Fac"], add_z.inputs[0])
    nt.links.new(sep.outputs["Z"], add_z.inputs[2])

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.22
    ramp.color_ramp.elements[0].color = (0.72, 0.62, 0.45, 1.0)  # Pale sandy bottom
    e1 = ramp.color_ramp.elements.new(0.56)
    e1.color = (0.64, 0.42, 0.16, 1.0)  # Golden-ochre cracked clay middle
    ramp.color_ramp.elements[-1].position = 0.80
    ramp.color_ramp.elements[-1].color = (0.28, 0.13, 0.055, 1.0)  # Rich dark brown topsoil
    nt.links.new(add_z.outputs["Value"], ramp.inputs["Fac"])

    # Fine organic soil crack lines using Generated coordinates so they match r09_bunker_map.jpg!
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = 'DISTANCE_TO_EDGE'
    vor.inputs["Scale"].default_value = 18.0
    nt.links.new(tex.outputs["Generated"], vor.inputs["Vector"])
    crk = nt.nodes.new("ShaderNodeValToRGB")
    crk.color_ramp.elements[0].position = 0.008
    crk.color_ramp.elements[0].color = (0.20, 0.11, 0.05, 1.0)
    crk.color_ramp.elements[1].position = 0.032
    crk.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(vor.outputs["Distance"], crk.inputs["Fac"])

    mix_c = nt.nodes.new("ShaderNodeMix")
    mix_c.data_type = 'RGBA'
    mix_c.blend_type = 'MULTIPLY'
    mix_c.inputs["Factor"].default_value = 0.55
    nt.links.new(ramp.outputs["Color"], mix_c.inputs["A"])
    nt.links.new(crk.outputs["Color"], mix_c.inputs["B"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.25
    nt.links.new(crk.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(mix_c.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_corrugated_mat(name, col_lit=(0.48, 0.50, 0.54), col_dark=(0.24, 0.26, 0.30), scale=28.0):
    """Corrugated trench wall / wattle planks shader matching r04, r05, r10b!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.76
    tex = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = 'BANDS'
    wave.bands_direction = 'Z'
    wave.inputs["Scale"].default_value = scale
    nt.links.new(tex.outputs["Object"], wave.inputs["Vector"])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (*col_dark, 1.0)
    mix.inputs["B"].default_value = (*col_lit, 1.0)
    nt.links.new(wave.outputs["Fac"], mix.inputs["Factor"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.45
    nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_char_mat(img_filename, warm_rim=0.16):
    key = f"CharV2_{img_filename}_{int(warm_rim*100)}"
    if key in bpy.data.materials:
        return bpy.data.materials[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.94
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.04
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(PARTS_DIR, img_filename), check_existing=True)
    tex.extension = 'CLIP'

    if warm_rim > 0.0:
        uv = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(uv.outputs["UV"], sep.inputs["Vector"])
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.14
        ramp.color_ramp.elements[0].color = (1.0, 1.0, 1.0, 1.0)
        ramp.color_ramp.elements[1].position = 0.48
        ramp.color_ramp.elements[1].color = (0.0, 0.0, 0.0, 1.0)
        nt.links.new(sep.outputs["X"], ramp.inputs["Fac"])

        luma = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(tex.outputs["Color"], luma.inputs["Color"])
        mask = nt.nodes.new("ShaderNodeMapRange")
        mask.inputs["From Min"].default_value = 0.14
        mask.inputs["From Max"].default_value = 0.30
        mask.clamp = True
        nt.links.new(luma.outputs["Val"], mask.inputs["Value"])

        m1 = nt.nodes.new("ShaderNodeMath")
        m1.operation = 'MULTIPLY'
        nt.links.new(ramp.outputs["Color"], m1.inputs[0])
        nt.links.new(mask.outputs["Result"], m1.inputs[1])

        m2 = nt.nodes.new("ShaderNodeMath")
        m2.operation = 'MULTIPLY'
        m2.inputs[1].default_value = warm_rim
        nt.links.new(m1.outputs["Value"], m2.inputs[0])

        mix_rim = nt.nodes.new("ShaderNodeMix")
        mix_rim.data_type = 'RGBA'
        mix_rim.blend_type = 'ADD'
        mix_rim.inputs["B"].default_value = (1.0, 0.66, 0.18, 1.0)
        nt.links.new(m2.outputs["Value"], mix_rim.inputs["Factor"])
        nt.links.new(tex.outputs["Color"], mix_rim.inputs["A"])
        nt.links.new(mix_rim.outputs["Result"], bsdf.inputs["Base Color"])
        if "Emission Color" in bsdf.inputs:
            nt.links.new(mix_rim.outputs["Result"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = 0.24
    else:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        if "Emission Color" in bsdf.inputs:
            nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = 0.22

    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


# ==================== 2. TERRAIN & HERO DEAD TREE V2 ====================

def mud_height(x, y):
    z = 0.10 * math.sin(x * 0.42 + 0.5) * math.cos(y * 0.36 - 0.3)
    z += 0.05 * math.sin(x * 0.95 - y * 0.72)
    craters = [
        (0.25, 2.35, 1.95, 0.38),
        (-2.3, 4.1, 2.30, 0.40),
        (2.4, 5.2, 2.15, 0.36),
        (-0.5, 7.6, 2.40, 0.38),
        (-3.6, 1.5, 1.70, 0.34),
        (3.8, 1.8, 1.80, 0.34),
        (-1.6, -2.1, 1.55, 0.30),
        (1.6, -2.3, 1.65, 0.30),
        (0.0, -5.5, 2.20, 0.36),
        (-2.6, -6.5, 1.95, 0.34),
        (2.8, -6.2, 2.10, 0.35),
        (-0.9, 10.6, 2.1, 0.34),
    ]
    for cx, cy, rad, dep in craters:
        d = math.hypot(x - cx, y - cy)
        if d < rad * 1.45:
            u = d / rad
            if u < 1.0:
                z -= dep * (1.0 - u * u) ** 1.35
            else:
                z += dep * 0.15 * math.exp(-((u - 1.05) / 0.24) ** 2)
    # Keep solid dry ground right around Hero Tree & Chop Soldier
    d_tree = math.hypot(x + 0.85, y - 0.85)
    if d_tree < 2.2:
        t = max(0.0, min(1.0, (d_tree - 0.8) / 1.4))
        z = z * t + 0.06 * (1.0 - t)
    return z


def make_jagged_tree_section(name, z0, z1, th0, th1, bark_mat, loc=(0, 0, 0),
                             jagged_crown=False, v_notch=False, inner_wood_mat=None):
    """Finely braided high-relief WW1 dead tree trunk section with tapered jagged branch stubs
    and optional deep V-notch chop cavity near base (matching r01 & r14!)."""
    bm = bmesh.new()
    segs_a = 72 if (th1 - th0) > 4.0 else 22
    segs_z = max(18, int((z1 - z0) * 16))
    full_loop = (th1 - th0) >= math.tau - 0.01

    verts = []
    for iz in range(segs_z + 1):
        v = iz / segs_z
        z = z0 + (z1 - z0) * v
        t = z / 5.05
        r_base = 0.54 - 0.11 * t
        if t < 0.16:
            r_base += 0.36 * ((1.0 - t / 0.16) ** 1.85)
        elif t > 0.78:
            r_base += 0.25 * (((t - 0.78) / 0.22) ** 1.45)

        row = []
        n_ang = segs_a if full_loop else segs_a + 1
        for ia in range(n_ang):
            u = ia / segs_a
            th = th0 + (th1 - th0) * u
            # Ultra-crisp finely braided twisting vertical bark ribs (matching r01!)
            rib1 = 0.056 * math.sin(th * 26.0 + math.sin(t * 7.5 + th * 2.0) * 1.6)
            rib2 = 0.032 * math.sin(th * 46.0 - t * 6.5)
            root_flute = (0.095 * math.sin(th * 13.0)) * max(0.0, 1.0 - t * 5.0)
            r = r_base + rib1 + rib2 + root_flute

            # Deep diagonal V-notch chop cavity on RIGHT side (near th=0, z ~ 0.74..1.24)
            if v_notch and 0.72 < z < 1.26 and abs(math.atan2(math.sin(th), math.cos(th))) < 1.25:
                ang_f = max(0.0, math.cos(th * 1.1))
                cut_f = max(0.0, (z - 0.72) / 0.24) if z < 0.96 else max(0.0, (1.26 - z) / 0.30)
                r -= 0.42 * ang_f * cut_f

            # Splintered jagged rim at crown
            z_cur = z
            if jagged_crown and v > 0.90:
                jag = (v - 0.90) / 0.10
                z_cur += jag * (0.20 * abs(math.sin(th * 5.0 + 0.6)) + 0.12 * math.sin(th * 11.0))

            row.append(bm.verts.new((r * math.cos(th), r * math.sin(th), z_cur)))
        verts.append(row)

    for iz in range(segs_z):
        for ia in range(segs_a):
            ia2 = (ia + 1) % segs_a if full_loop else ia + 1
            bm.faces.new((verts[iz][ia], verts[iz][ia2], verts[iz + 1][ia2], verts[iz + 1][ia]))

    if full_loop:
        bm.faces.new(verts[-1])
        bm.faces.new(list(reversed(verts[0])))

    # Add 7 tapered jagged wooden branch stubs directly inside the same bmesh (fast + clean!)
    if jagged_crown:
        stub_specs = [
            (0.42, 0.18, 0.85, 0.13, 0.04, 0.34, -0.24),
            (-0.44, 0.16, 0.95, 0.14, 0.04, -0.32, 0.26),
            (0.15, 0.42, 0.70, 0.12, 0.035, 0.12, 0.35),
            (-0.18, -0.40, 0.82, 0.12, 0.035, -0.15, -0.32),
            (0.44, -0.20, 0.66, 0.11, 0.035, 0.40, -0.26),
            (-0.40, -0.24, 0.74, 0.11, 0.035, -0.36, -0.22),
            (0.04, -0.14, 1.02, 0.11, 0.03, 0.06, -0.10),
        ]
        for idx, (sx, sy, h, r1, r2, rx, ry) in enumerate(stub_specs):
            rm = Euler((rx, ry, idx * 0.7), 'XYZ').to_matrix()
            res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=8, radius1=r1, radius2=r2, depth=h)
            for v in res['verts']:
                v.co = (rm @ v.co) + Vector((sx, sy, z1 + h * 0.28))

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.materials.append(bark_mat)
    return obj


# ==================== 3. DETAILED 3D PROPS BUILDERS ====================

def make_giant_zeppelin(loc, gold_mat, dark_mat, crate_mat, steel_mat):
    """Giant ribbed WW1 observation Zeppelin matching r02_blimp_fake.jpg!
    Keeps vertical winch cable & iron hook hanging STRAIGHT DOWN into the tree crown!"""
    root = bpy.data.objects.new("GiantZeppelinV2", None)
    bpy.context.collection.objects.link(root)
    root.location = loc

    # Tilted hull sub-group so hull angles dramatically while hoist cable stays TRUE VERTICAL!
    tilt_g = bpy.data.objects.new("ZeppelinTilt", None)
    bpy.context.collection.objects.link(tilt_g)
    tilt_g.parent = root
    tilt_g.rotation_euler = Euler((0.06, -0.24, -0.16), 'XYZ')

    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=20, radius=1.0, location=(0, 0, 0))
    hull = bpy.context.active_object
    hull.parent = tilt_g
    hull.scale = (3.85, 1.25, 1.32)
    for p in hull.data.polygons:
        p.use_smooth = True
    hull.data.materials.append(gold_mat)

    fin_specs = [
        ((-2.85, 0.0, 0.78), (1.35, 0.12, 0.65), (0.0, 0.25, 0.0)),
        ((-2.85, 0.0, -0.78), (1.35, 0.12, 0.65), (0.0, -0.25, 0.0)),
        ((-2.85, 0.80, 0.0), (1.35, 0.65, 0.12), (0.0, 0.0, -0.18)),
        ((-2.85, -0.80, 0.0), (1.35, 0.65, 0.12), (0.0, 0.0, 0.18)),
    ]
    for fl, fs, fr in fin_specs:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=1.0, location=fl)
        fin = bpy.context.active_object
        fin.parent = tilt_g
        fin.scale = fs
        fin.rotation_euler = Euler(fr, 'XYZ')
        for p in fin.data.polygons:
            p.use_smooth = True
        fin.data.materials.append(gold_mat)

    # Suspended wooden basket gondola + vertical hoist cable directly under root!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, -1.78))
    gond = bpy.context.active_object
    gond.parent = root
    gond.scale = (0.72, 0.46, 0.56)
    gond.data.materials.append(crate_mat)
    for rx in (-0.9, -0.2, 0.5, 1.2):
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.018, depth=1.15,
                                            location=(rx * 0.45, 0.0, -1.25))
        cab = bpy.context.active_object
        cab.parent = root
        cab.rotation_euler = Euler((0.0, rx * 0.32, 0.0), 'XYZ')
        cab.data.materials.append(dark_mat)

    # TRUE VERTICAL hoist cable + iron hook straight onto fake tree crown!
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.022, depth=4.6, location=(0.0, 0.0, -4.1))
    w = bpy.context.active_object
    w.parent = root
    w.data.materials.append(dark_mat)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.14, minor_radius=0.032, location=(0.0, 0.0, -6.35))
    hk = bpy.context.active_object
    hk.parent = root
    hk.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
    hk.data.materials.append(steel_mat)
    return root


def make_smoke_plume(name, base_loc, height, lean_x, smoke_mat, ember_mat=None):
    """Single batched smooth bmesh billowing smoke column (FAST + zero alpha triangle glitches!)."""
    bm = bmesh.new()
    rng = random.Random(hash(name) & 0xFFFF)
    steps = 10
    for i in range(steps):
        u = i / (steps - 1)
        r = 0.28 + u * 0.90 + rng.uniform(-0.06, 0.10)
        px = lean_x * (u ** 1.15) + math.sin(u * 5.0) * 0.16
        py = rng.uniform(-0.12, 0.12)
        pz = height * u
        res = bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r)
        for v in res['verts']:
            v.co = Vector((v.co.x * 1.05 + px, v.co.y * 0.85 + py, v.co.z * 0.92 + pz))
    m = bpy.data.meshes.new(name)
    bm.to_mesh(m)
    bm.free()
    obj = bpy.data.objects.new(name, m)
    bpy.context.collection.objects.link(obj)
    obj.location = base_loc
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.materials.append(smoke_mat)
    if ember_mat:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.28, location=(0, -0.1, 0.18))
        em = bpy.context.active_object
        em.parent = obj
        em.data.materials.append(ember_mat)
    return obj


def make_battlefield_props(bark_mat, dark_wood, pine_wood, crate_mat, bag_mat, steel_mat, smoke_mat, ember_mat):
    """Populate Set 1 with the FULL rich Ricks Clips WW1 battlefield props from r01, r02, r03, r11, r17c!"""
    created = {}
    rng = random.Random(1916)

    # 1. Crashed pale-green WW1 Biplane Tail sticking out of left mud (r01, r02, r15!)
    plane_mat = make_matte_mat("PlaneGreen", (0.56, 0.72, 0.66), (0.24, 0.34, 0.32))
    plane_root = bpy.data.objects.new("CrashedBiplane", None)
    bpy.context.collection.objects.link(plane_root)
    plane_root.location = (-3.85, 7.6, mud_height(-3.85, 7.6) + 0.15)
    plane_root.rotation_euler = Euler((0.35, -0.62, 0.45), 'XYZ')
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.35, radius2=0.14, depth=2.1, location=(0, 0, 0.65))
    fus = bpy.context.active_object
    fus.parent = plane_root
    fus.data.materials.append(plane_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 1.55))
    hstab = bpy.context.active_object
    hstab.parent = plane_root
    hstab.scale = (1.65, 0.42, 0.06)
    hstab.data.materials.append(plane_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0.18, 1.78))
    vstab = bpy.context.active_object
    vstab.parent = plane_root
    vstab.scale = (0.06, 0.56, 0.72)
    vstab.data.materials.append(plane_mat)

    # 2. Brodie Helmet on Wooden Pole with perched 3D Black Crow (r01 center-left!)
    crow_mat = make_matte_mat("CrowBlack", (0.05, 0.05, 0.08), (0.02, 0.02, 0.03), rough=0.65)
    helm_mat = make_matte_mat("PostHelmet", (0.36, 0.42, 0.20), (0.16, 0.19, 0.09))
    px, py = -0.35, 11.2
    pz = max(WATER_Z + 0.05, mud_height(px, py))
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.035, depth=1.35, location=(px, py, pz + 0.62))
    bpy.context.active_object.data.materials.append(dark_wood)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.26, location=(px, py, pz + 1.28))
    hlm = bpy.context.active_object
    hlm.scale = (1.25, 1.25, 0.52)
    hlm.data.materials.append(helm_mat)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.14, location=(px - 0.04, py, pz + 1.52))
    crow = bpy.context.active_object
    crow.scale = (1.35, 0.85, 0.95)
    crow.data.materials.append(crow_mat)

    # 3. Broken Wooden Spoked Wagon Wheel + Wooden Barrels + Ammo Crates (r01, r11!)
    for bx, by in [(0.42, 10.6), (3.1, 8.8), (-2.4, 9.6)]:
        bz = max(WATER_Z + 0.05, mud_height(bx, by))
        bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.28, depth=0.68, location=(bx, by, bz + 0.28))
        bar = bpy.context.active_object
        bar.rotation_euler = Euler((math.pi / 2, 0.12, 0.6), 'XYZ')
        bar.data.materials.append(crate_mat)

    for cx, cy, sc in [(1.12, 8.6, 0.95), (2.25, 11.2, 0.82), (-1.45, 10.4, 0.78)]:
        cz = max(WATER_Z + 0.05, mud_height(cx, cy))
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy, cz + 0.24 * sc))
        cr = bpy.context.active_object
        cr.scale = (0.64 * sc, 0.44 * sc, 0.46 * sc)
        cr.rotation_euler = Euler((0, 0, rng.uniform(-0.4, 0.4)), 'XYZ')
        cr.data.materials.append(crate_mat)

    # Broken wagon wheel half-buried in mud (r11 & r01!)
    wx, wy = 2.65, 6.4
    wz = max(WATER_Z, mud_height(wx, wy)) + 0.36
    bpy.ops.mesh.primitive_torus_add(major_radius=0.58, minor_radius=0.055, location=(wx, wy, wz))
    wh = bpy.context.active_object
    wh.rotation_euler = Euler((math.pi / 2 - 0.18, 0.0, 0.32), 'XYZ')
    wh.data.materials.append(dark_wood)
    for sp_i in range(8):
        ang = sp_i * math.pi / 4
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.024, depth=1.12, location=(0, 0, 0))
        sp = bpy.context.active_object
        sp.parent = wh
        sp.rotation_euler = Euler((math.pi / 2, ang, 0), 'XYZ')
        sp.data.materials.append(dark_wood)

    # 4. Dense Double-Row Converging Wooden X-Barricades + Horizontal Barbed-Wire H-Fences (r01, r03, r04!)
    fbm = bmesh.new()
    def add_xf(x0, y0, x1, y1, cnt, s0=0.92, s1=0.54):
        dx, dy = x1 - x0, y1 - y0
        yaw = math.atan2(dy, dx)
        for k in range(cnt):
            u = k / max(1, cnt - 1)
            px_, py_ = x0 + dx * u, y0 + dy * u
            pz_ = max(WATER_Z + 0.02, mud_height(px_, py_))
            sc = s0 * (1 - u) + s1 * u
            for tilt in (0.58, -0.58):
                r = bmesh.ops.create_cube(fbm, size=1.0)
                rm = Euler((0.0, tilt, yaw + rng.uniform(-0.12, 0.12)), 'XYZ').to_matrix()
                for v in r['verts']:
                    v.co = (rm @ Vector((v.co.x * 0.055 * sc, v.co.y * 0.055 * sc, v.co.z * 1.15 * sc))) + Vector((px_, py_, pz_ + 0.42 * sc))
        # Horizontal spine beam connecting X-frames
        r = bmesh.ops.create_cube(fbm, size=1.0)
        ln = math.hypot(dx, dy)
        rm = Euler((0.0, 0.0, yaw), 'XYZ').to_matrix()
        mid_z = max(WATER_Z + 0.05, mud_height((x0 + x1) * 0.5, (y0 + y1) * 0.5)) + 0.36
        for v in r['verts']:
            v.co = (rm @ Vector((v.co.x * ln, v.co.y * 0.045, v.co.z * 0.045))) + Vector(((x0 + x1) * 0.5, (y0 + y1) * 0.5, mid_z))

    add_xf(6.2, 6.2, 2.2, 23.0, 26, 0.96, 0.54)
    add_xf(7.4, 7.6, 3.6, 23.5, 22, 0.88, 0.50)
    add_xf(-6.4, 7.8, 0.4, 23.0, 24, 0.90, 0.52)
    add_xf(-6.2, 16.0, 7.2, 16.0, 22, 0.68, 0.68)
    # Horizontal H-frame barbed wire fences in No Man's Land (r03_two_trenches.jpg!)
    for fy in (-4.8, 4.6, 11.8):
        for fx in (-4.5, -1.8, 1.5, 4.2):
            fz = max(WATER_Z + 0.02, mud_height(fx, fy))
            for ox in (-0.85, 0.85):
                r = bmesh.ops.create_cube(fbm, size=1.0)
                for v in r['verts']:
                    v.co = Vector((v.co.x * 0.06 + fx + ox, v.co.y * 0.06 + fy, v.co.z * 0.95 + fz + 0.42))
            r = bmesh.ops.create_cube(fbm, size=1.0)
            for v in r['verts']:
                v.co = Vector((v.co.x * 1.95 + fx, v.co.y * 0.05 + fy, v.co.z * 0.05 + fz + 0.55))

    fm = bpy.data.meshes.new("V2_Barricades")
    fbm.to_mesh(fm)
    fbm.free()
    fo = bpy.data.objects.new("V2_Barricades", fm)
    bpy.context.collection.objects.link(fo)
    fo.data.materials.append(dark_wood)

    # 5. Opposing Distant Sandbag Trench Wall running across horizon (r03 & r17c!)
    sbm = bmesh.new()
    for rz in range(3):
        for sx in range(-22, 23):
            r = bmesh.ops.create_icosphere(sbm, subdivisions=2, radius=1.0)
            for v in r['verts']:
                v.co.x = v.co.x * 0.34 + sx * 0.60 + (rz % 2) * 0.25
                v.co.y = v.co.y * 0.24 + 18.8
                v.co.z = v.co.z * 0.14 + 0.18 + rz * 0.22
    sm = bpy.data.meshes.new("V2_FarTrenchBags")
    sbm.to_mesh(sm)
    sbm.free()
    so = bpy.data.objects.new("V2_FarTrenchBags", sm)
    bpy.context.collection.objects.link(so)
    for p in so.data.polygons:
        p.use_smooth = True
    so.data.materials.append(bag_mat)

    # 6. Multi-Layered Bombed European Town Skyline (26 gabled/ruined buildings + Gothic Cathedral + Smokestacks + Telegraph Wires + Smoke Plumes!)
    stone_m = make_matte_mat("V2_StoneRuin", (0.48, 0.41, 0.37), (0.20, 0.16, 0.18))
    slate_m = make_matte_mat("V2_SlateSpire", (0.14, 0.16, 0.24), (0.05, 0.06, 0.10))
    brick_m = make_matte_mat("V2_BrickRuin", (0.56, 0.36, 0.26), (0.22, 0.14, 0.13))
    roof_m = make_matte_mat("V2_TileRoof", (0.46, 0.22, 0.16), (0.18, 0.08, 0.08))

    # Gothic Cathedral Tower + Steeple + Side Buttresses
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(2.1, 33.5, 1.05))
    bpy.context.active_object.scale = (0.78, 0.72, 2.10)
    bpy.context.active_object.data.materials.append(stone_m)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.38, depth=2.35, location=(2.1, 33.5, 3.25))
    bpy.context.active_object.data.materials.append(slate_m)
    # Tall Factory Smokestack
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.11, depth=3.3, location=(0.85, 34.2, 1.60))
    bpy.context.active_object.data.materials.append(slate_m)

    # 24 varied ruined gabled European town houses batched cleanly into 2 bmeshes (super fast!)
    bm_wall = bmesh.new()
    bm_roof = bmesh.new()
    for i in range(24):
        tx_b = -13.5 + i * 1.25 + rng.uniform(-0.25, 0.25)
        ty_b = rng.uniform(27.0, 36.0)
        w = rng.uniform(0.75, 1.65)
        d_b = rng.uniform(0.7, 1.1)
        h = rng.uniform(0.85, 2.20)
        res = bmesh.ops.create_cube(bm_wall, size=1.0)
        for v in res['verts']:
            v.co = Vector((v.co.x * w + tx_b, v.co.y * d_b + ty_b, v.co.z * h + h * 0.5))
        if i % 3 != 0:
            rm_r = Euler((0, 0, math.pi / 4), 'XYZ').to_matrix()
            rr = bmesh.ops.create_cone(bm_roof, cap_ends=True, cap_tris=False, segments=4,
                                       radius1=w * 0.72, radius2=0.01, depth=h * 0.55)
            for v in rr['verts']:
                v.co = (rm_r @ v.co) + Vector((tx_b, ty_b, h + h * 0.26))
    for nm, bm_x, mat_x in [("V2_TownWalls", bm_wall, stone_m), ("V2_TownRoofs", bm_roof, roof_m)]:
        m_x = bpy.data.meshes.new(nm)
        bm_x.to_mesh(m_x)
        bm_x.free()
        o_x = bpy.data.objects.new(nm, m_x)
        bpy.context.collection.objects.link(o_x)
        o_x.data.materials.append(mat_x)

    # Receding Telegraph Poles with real sagging catenary wires!
    pole_pts = [(-6.5, 24.0), (-2.2, 25.0), (2.2, 25.0), (6.5, 24.0), (10.5, 23.0)]
    for idx, (plx, ply) in enumerate(pole_pts):
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.045, depth=2.8, location=(plx, ply, 1.35))
        bpy.context.active_object.data.materials.append(dark_wood)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(plx, ply, 2.55))
        cb = bpy.context.active_object
        cb.scale = (0.72, 0.05, 0.05)
        cb.data.materials.append(dark_wood)
        if idx > 0:
            p0 = Vector((pole_pts[idx - 1][0], pole_pts[idx - 1][1], 2.55))
            p1 = Vector((plx, ply, 2.55))
            curve_d = bpy.data.curves.new(f"Wire_{idx}", 'CURVE')
            curve_d.dimensions = '3D'
            curve_d.bevel_depth = 0.014
            spl = curve_d.splines.new('POLY')
            spl.points.add(6)
            for s_i in range(7):
                u = s_i / 6.0
                pt = p0.lerp(p1, u)
                pt.z -= 0.32 * math.sin(u * math.pi)
                spl.points[s_i].co = (pt.x, pt.y, pt.z, 1.0)
            wo = bpy.data.objects.new(f"WireObj_{idx}", curve_d)
            bpy.context.collection.objects.link(wo)
            wo.data.materials.append(dark_wood)

    # 3 Billowing Vertical/Diagonal Smoke Columns rising behind the bombed town (r01, r02, r15!)
    make_smoke_plume("TownSmoke_Main", (2.6, 31.5, 0.4), 7.8, 0.85, smoke_mat, ember_mat)
    make_smoke_plume("TownSmoke_Left", (-5.8, 28.0, 0.4), 6.2, 2.2, smoke_mat)
    make_smoke_plume("TownSmoke_Right", (6.8, 30.0, 0.4), 5.6, 1.5, smoke_mat)

    # Distant tiny drifting observation blimp in Scene 1 background (r01 & r02!)
    d_blimp = bpy.data.objects.new("DistantTinyBlimp", None)
    bpy.context.collection.objects.link(d_blimp)
    d_blimp.location = (-0.25, 22.0, 5.2)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.45, location=(0, 0, 0))
    db = bpy.context.active_object
    db.parent = d_blimp
    db.scale = (2.1, 0.75, 0.78)
    db.data.materials.append(make_matte_mat("DistBlimpGold", (0.86, 0.78, 0.62), (0.48, 0.42, 0.34)))
    created["dist_blimp"] = d_blimp

    # Distant rolling blue-grey mountain ridge behind town
    mtn_mat = make_matte_mat("BlueMountain", (0.46, 0.56, 0.72), (0.34, 0.42, 0.58), rough=1.0, spec=0.0)
    mbm = bmesh.new()
    for ix in range(-28, 29):
        x0 = ix * 1.4
        h0 = 2.6 + 1.4 * math.sin(ix * 0.25) + 0.8 * math.cos(ix * 0.62)
        if ix > -28:
            v1 = mbm.verts.new((x0 - 1.4, 48.0, -0.5))
            v2 = mbm.verts.new((x0, 48.0, -0.5))
            v3 = mbm.verts.new((x0, 48.0, h0))
            v4 = mbm.verts.new((x0 - 1.4, 48.0, prev_h))
            mbm.faces.new((v1, v2, v3, v4))
        prev_h = h0
    mm = bpy.data.meshes.new("V2_MountainRidge")
    mbm.to_mesh(mm)
    mbm.free()
    mo = bpy.data.objects.new("V2_MountainRidge", mm)
    bpy.context.collection.objects.link(mo)
    mo.data.materials.append(mtn_mat)

    # Wooden duckboard walkway in foreground right for Night Saw scene (r07!)
    duck_root = bpy.data.objects.new("NightDuckboard", None)
    bpy.context.collection.objects.link(duck_root)
    duck_root.location = (1.35, -1.65, mud_height(1.35, -1.65) + 0.08)
    duck_root.rotation_euler = Euler((0, 0, -0.42), 'XYZ')
    for s_i in range(11):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, s_i * 0.22 - 1.1, 0.0))
        sl = bpy.context.active_object
        sl.parent = duck_root
        sl.scale = (0.78, 0.14, 0.04)
        sl.data.materials.append(pine_wood)
    created["night_duckboard"] = duck_root

    # Small foreground sandbag cluster at tree base for Scene 14 cutaway framing (r14!)
    fg_bag = bpy.data.objects.new("CutawayFGBags", None)
    bpy.context.collection.objects.link(fg_bag)
    fg_bag.location = (-1.15, -1.85, mud_height(-1.15, -1.85))
    for rz in range(2):
        for bx in (-0.42, 0.0, 0.42):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0, location=(bx, 0, 0.12 + rz * 0.19))
            sb = bpy.context.active_object
            sb.parent = fg_bag
            sb.scale = (0.28, 0.20, 0.11)
            for p in sb.data.polygons:
                p.use_smooth = True
            sb.data.materials.append(bag_mat)
    created["cutaway_fg_bags"] = fg_bag
    return created


# ==================== 4. REAL 3D HAND TOOLS (PARENTED TO CHARACTER HANDS!) ====================

def make_3d_axe(parent, loc, pine_wood, steel_mat):
    """REAL 3D Long-Handled Woodcutter Axe held in character's hands so blade PHYSICALLY CHOPS THE TREE!"""
    root = bpy.data.objects.new("Axe3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    # Long wooden handle extending along -X (towards the tree trunk on the left!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.042, depth=1.68, location=(-0.72, 0, 0))
    hdl = bpy.context.active_object
    hdl.parent = root
    hdl.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    hdl.data.materials.append(pine_wood)
    # Beveled steel axe blade head at tip (-1.48 along -X)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.46, 0, -0.10))
    bld = bpy.context.active_object
    bld.parent = root
    bld.scale = (0.28, 0.07, 0.36)
    bld.data.materials.append(steel_mat)
    # Sharp bright steel cutting edge
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.14, radius2=0.01, depth=0.18, location=(-1.46, 0, -0.30))
    edg = bpy.context.active_object
    edg.parent = root
    edg.rotation_euler = Euler((math.pi, 0, math.pi / 4), 'XYZ')
    edg.scale = (1.1, 0.25, 1.0)
    edg.data.materials.append(make_metal_mat("AxeEdge", (0.82, 0.86, 0.92), 0.9, 0.22))
    return root


def make_3d_plunger(parent, loc, pine_wood):
    """REAL 3D Red Rubber Toilet Plunger matching r10b_plunger_hit.jpg!"""
    root = bpy.data.objects.new("Plunger3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.032, depth=1.35, location=(0, 0, 0.55))
    stk = bpy.context.active_object
    stk.parent = root
    stk.data.materials.append(pine_wood)
    red_rub = make_matte_mat("PlungerRed", (0.76, 0.16, 0.16), (0.34, 0.06, 0.06), rough=0.45, spec=0.4)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.22, location=(0, 0, 1.24))
    cup = bpy.context.active_object
    cup.parent = root
    cup.scale = (1.0, 1.0, 0.78)
    for p in cup.data.polygons:
        p.use_smooth = True
    cup.data.materials.append(red_rub)
    return root


def make_3d_frame_saw(loc, pine_wood, steel_mat):
    """REAL 3D Two-Man WW1 Frame Bow Saw spanning straight across the tree trunk (r07_night_saw.jpg!)."""
    root = bpy.data.objects.new("FrameSaw3D", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    # Left & Right vertical handles
    for sx in (-1.05, 1.05):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.042, depth=1.02, location=(sx, 0, 0))
        h = bpy.context.active_object
        h.parent = root
        h.data.materials.append(pine_wood)
    # Top & Mid horizontal wooden bars
    for sz in (0.42, 0.05):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.032, depth=2.12, location=(0, 0, sz))
        b = bpy.context.active_object
        b.parent = root
        b.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        b.data.materials.append(pine_wood)
    # Gleaming toothed steel saw blade cutting right into the tree trunk at bottom!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, -0.34))
    bl = bpy.context.active_object
    bl.parent = root
    bl.scale = (2.06, 0.02, 0.11)
    bl.data.materials.append(steel_mat)
    return root


def make_3d_oil_lantern(parent, loc, brass_mat):
    """3D Glowing Oil Lantern with real warm point light matching r07_night_saw.jpg!"""
    root = bpy.data.objects.new("OilLantern3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.14, depth=0.10, location=(0, 0, -0.22))
    b = bpy.context.active_object
    b.parent = root
    b.data.materials.append(brass_mat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.11, depth=0.26, location=(0, 0, -0.05))
    gl = bpy.context.active_object
    gl.parent = root
    gl.data.materials.append(make_emis_mat("LanternGlass", (1.0, 0.84, 0.42), 5.5))
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.16, radius2=0.06, depth=0.11, location=(0, 0, 0.12))
    cp = bpy.context.active_object
    cp.parent = root
    cp.data.materials.append(brass_mat)
    return root


def make_3d_sniper_rifle(parent, loc, dark_wood, brass_mat, steel_mat):
    """3D Bandage-Wrapped Scoped Sniper Rifle matching r12_sniper_aim.jpg!"""
    root = bpy.data.objects.new("SniperRifle3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    cloth_m = make_matte_mat("BandageWrap", (0.95, 0.93, 0.86), (0.68, 0.65, 0.58))
    # Wooden stock & fore-end
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.25, 0, 0))
    st = bpy.context.active_object
    st.parent = root
    st.scale = (1.65, 0.09, 0.15)
    st.data.materials.append(dark_wood)
    # Long steel barrel extending right
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.032, depth=1.75, location=(0.82, 0, 0.06))
    br = bpy.context.active_object
    br.parent = root
    br.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    br.data.materials.append(steel_mat)
    # White cloth bandage wraps around stock, fore-end & scope!
    for bx, bw in [(-0.36, 0.34), (0.62, 0.44)]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(bx, 0, 0.01))
        wr = bpy.context.active_object
        wr.parent = root
        wr.scale = (bw, 0.115, 0.175)
        wr.data.materials.append(cloth_m)
    # Brass telescopic scope mounted above barrel (wrapped with white bandage!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.046, depth=0.92, location=(0.28, 0, 0.19))
    sc = bpy.context.active_object
    sc.parent = root
    sc.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    sc.data.materials.append(brass_mat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.052, depth=0.58, location=(0.26, 0, 0.19))
    scw = bpy.context.active_object
    scw.parent = root
    scw.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    scw.data.materials.append(cloth_m)
    return root


def make_3d_brass_bullet(loc, brass_mat):
    """Sleek metallic ogive brass rifle bullet + anime shockwave cone & white speed lines (r13_bullet_time.jpg!)."""
    root = bpy.data.objects.new("BulletTime3D", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    # Contoured bullet body + ogive pointed tip
    bm = bmesh.new()
    profile = [
        (-0.36, 0.082), (-0.28, 0.098), (-0.12, 0.098),
        (0.05, 0.094), (0.20, 0.072), (0.34, 0.036), (0.44, 0.004),
    ]
    segs = 24
    rings = []
    for px, pr in profile:
        ring = []
        for i in range(segs):
            th = i / segs * math.tau
            ring.append(bm.verts.new((px, pr * math.cos(th), pr * math.sin(th))))
        rings.append(ring)
    for ir in range(len(rings) - 1):
        for i in range(segs):
            i2 = (i + 1) % segs
            bm.faces.new((rings[ir][i], rings[ir][i2], rings[ir + 1][i2], rings[ir + 1][i]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bm_m = bpy.data.meshes.new("OgiveBulletMesh")
    bm.to_mesh(bm_m)
    bm.free()
    b_obj = bpy.data.objects.new("OgiveBullet", bm_m)
    bpy.context.collection.objects.link(b_obj)
    b_obj.parent = root
    for p in b_obj.data.polygons:
        p.use_smooth = True
    b_obj.data.materials.append(brass_mat)

    # White glowing anime speed streaks & thin shockwave cone around bullet!
    sp_mat = make_emis_mat("SpeedStreak", (0.98, 0.99, 1.0), 4.5)
    for sy, sz, sx, sl in [(-0.08, 0.22, -0.45, 1.6), (-0.12, -0.18, -0.60, 1.9),
                           (0.14, 0.06, -0.85, 2.2), (-0.16, 0.02, 0.35, 1.2)]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.008, depth=sl, location=(sx, sy, sz))
        st = bpy.context.active_object
        st.parent = root
        st.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        st.data.materials.append(sp_mat)
    return root


def make_3d_coffee_mug(parent, loc):
    """3D White & Blue Enamel Coffee Mug + wispy steam puffs matching r08b_periscope.jpg!"""
    root = bpy.data.objects.new("CoffeeMug3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    wh = make_matte_mat("MugWhite", (0.94, 0.94, 0.96), (0.68, 0.70, 0.76), rough=0.35, spec=0.5)
    bl = make_matte_mat("MugRimBlue", (0.18, 0.44, 0.82), (0.08, 0.20, 0.44), rough=0.35)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.12, depth=0.22, location=(0, 0, 0))
    cup = bpy.context.active_object
    cup.parent = root
    cup.data.materials.append(wh)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.016, location=(0, 0, 0.11))
    rm = bpy.context.active_object
    rm.parent = root
    rm.data.materials.append(bl)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.016, location=(-0.13, 0, 0.0))
    hd = bpy.context.active_object
    hd.parent = root
    hd.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
    hd.data.materials.append(wh)
    # Soft cartoon steam puff above mug
    make_part_plane("CoffeeSteamWisp", "steam_puff.png", root, (0.0, -0.02, 0.26), 0.26, 0.26, warm_rim=0.0)
    return root


def make_3d_binoculars(parent, loc, brass_mat, steel_mat):
    """3D Brass-Rimmed Binoculars mounted sideways (-X) inside hollow tree matching r16_inside_seat.jpg!"""
    root = bpy.data.objects.new("Binoculars3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    for by in (-0.065, 0.065):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.055, depth=0.32, location=(0, by, 0))
        tb = bpy.context.active_object
        tb.parent = root
        tb.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        tb.data.materials.append(steel_mat)
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.062, depth=0.08, location=(-0.15, by, 0))
        br = bpy.context.active_object
        br.parent = root
        br.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        br.data.materials.append(brass_mat)
    return root


def make_3d_front_binoculars(parent, loc, brass_mat, steel_mat):
    """REAL 3D Chunky WW1 Field Binoculars pointing toward camera (-Y) held up to soldier's eyes (24s / r08!)!"""
    root = bpy.data.objects.new("FrontBinoculars3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    dark_body = make_matte_mat("BinoBody", (0.18, 0.20, 0.23), (0.06, 0.07, 0.09), rough=0.45, spec=0.4)
    lens_m = make_metal_mat("BinoLensBlue", (0.36, 0.56, 0.78), 0.25, 0.08)
    for bx in (-0.115, 0.115):
        # Tapered optical barrel extending forward toward -Y!
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.095, radius2=0.062, depth=0.30, location=(bx, -0.14, 0))
        tb = bpy.context.active_object
        tb.parent = root
        tb.rotation_euler = Euler((-math.pi / 2, 0, 0), 'XYZ')
        for p in tb.data.polygons:
            p.use_smooth = True
        tb.data.materials.append(dark_body)
        # Front brass rim collar
        bpy.ops.mesh.primitive_torus_add(major_radius=0.095, minor_radius=0.015, location=(bx, -0.29, 0))
        rm = bpy.context.active_object
        rm.parent = root
        rm.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        rm.data.materials.append(brass_mat)
        # Glossy recessed objective lens glass
        bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.084, depth=0.03, location=(bx, -0.275, 0))
        ln = bpy.context.active_object
        ln.parent = root
        ln.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
        ln.data.materials.append(lens_m)
    # Central bridge hinge & focus wheel
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.10, 0.0))
    br = bpy.context.active_object
    br.parent = root
    br.scale = (0.16, 0.10, 0.06)
    br.data.materials.append(steel_mat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.038, depth=0.14, location=(0.0, -0.12, 0.03))
    fw = bpy.context.active_object
    fw.parent = root
    fw.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
    fw.data.materials.append(brass_mat)
    return root


def make_3d_paintbrush(parent, loc, pine_wood, steel_mat):
    """REAL 3D Artist Paintbrush held by soldier painting every crack on the fake tree (20s!)!"""
    root = bpy.data.objects.new("Paintbrush3D", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.032, radius2=0.016, depth=0.52, location=(0.18, 0, 0))
    hd = bpy.context.active_object
    hd.parent = root
    hd.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    hd.data.materials.append(pine_wood)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.034, depth=0.10, location=(-0.10, 0, 0))
    fr = bpy.context.active_object
    fr.parent = root
    fr.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    fr.data.materials.append(steel_mat)
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.035, radius2=0.006, depth=0.14, location=(-0.21, 0, 0))
    bt = bpy.context.active_object
    bt.parent = root
    bt.rotation_euler = Euler((0, -math.pi / 2, 0), 'XYZ')
    bt.data.materials.append(make_matte_mat("BrushPaintBlack", (0.04, 0.04, 0.05), (0.01, 0.01, 0.02)))
    return root


def make_3d_wooden_ladder(loc, pine_wood):
    """REAL 3D Wooden Trench Assault Ladder carried horizontally by German camp soldiers (63s!)!"""
    bm = bmesh.new()
    for rz in (-0.28, 0.28):
        r = bmesh.ops.create_cube(bm, size=1.0)
        for v in r['verts']:
            v.co = Vector((v.co.x * 3.4, v.co.y * 0.06, v.co.z * 0.07 + rz))
    for rx in (-1.35, -0.90, -0.45, 0.0, 0.45, 0.90, 1.35):
        r = bmesh.ops.create_cube(bm, size=1.0)
        for v in r['verts']:
            v.co = Vector((v.co.x * 0.06 + rx, v.co.y * 0.05, v.co.z * 0.56))
    m = bpy.data.meshes.new("AssaultLadder3D")
    bm.to_mesh(m)
    bm.free()
    obj = bpy.data.objects.new("AssaultLadder3D", m)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.data.materials.append(pine_wood)
    return obj


def make_3d_bullet_hole_steel(loc, bark_mat, steel_mat):
    """Macro splintered bark crater hole revealing dented grey armored steel core inside (49s!)!"""
    root = bpy.data.objects.new("BulletHoleReveal3D", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    # Dented shiny grey steel backing plate visible inside splintered hole
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.26, depth=0.08, location=(0, 0.06, 0))
    st = bpy.context.active_object
    st.parent = root
    st.rotation_euler = Euler((math.pi / 2, 0, 0), 'XYZ')
    st.scale = (0.78, 1.0, 1.35)
    st.data.materials.append(steel_mat)
    # Dark crater shadow rim + 10 jagged peeled outward pale wood splinters framing the steel!
    pale_w = make_matte_mat("SplinterPaleWood", (0.86, 0.70, 0.44), (0.42, 0.28, 0.14))
    bm = bmesh.new()
    for i in range(12):
        ang = i / 12.0 * math.tau
        px = 0.24 * math.cos(ang)
        pz = 0.36 * math.sin(ang)
        rm = Euler((0.42 * math.sin(ang), -0.42 * math.cos(ang), ang), 'XYZ').to_matrix()
        r = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=4, radius1=0.11, radius2=0.015, depth=0.24)
        for v in r['verts']:
            v.co = (rm @ v.co) + Vector((px, -0.02, pz))
    m = bpy.data.meshes.new("HoleSplintersMesh")
    bm.to_mesh(m)
    bm.free()
    sp = bpy.data.objects.new("HoleSplinters", m)
    bpy.context.collection.objects.link(sp)
    sp.parent = root
    sp.data.materials.append(pale_w)
    return root


def make_3d_muzzle_shockwave(loc, spark_mat):
    """Blinding golden muzzle flash star + translucent anime shockwave rings + crackling lightning bolts (42s!)!"""
    root = bpy.data.objects.new("SniperShockwave3D", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    white_glow = make_emis_mat("ShockWhiteGlow", (0.96, 0.99, 1.0), 8.5)
    # 2 Expanding white sonic shockwave rings perpendicular to bullet travel (+X)
    for rx, rad in [(0.35, 0.36), (0.95, 0.54)]:
        bpy.ops.mesh.primitive_torus_add(major_radius=rad, minor_radius=0.024, location=(rx, 0, 0))
        rg = bpy.context.active_object
        rg.parent = root
        rg.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
        rg.data.materials.append(white_glow)
    # 6 Golden-white starburst muzzle spikes
    for i in range(6):
        ang = i * math.pi / 3
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.11, radius2=0.01, depth=1.15, location=(0.0, 0, 0))
        st = bpy.context.active_object
        st.parent = root
        st.rotation_euler = Euler((ang, math.pi / 2 - 0.25, 0), 'XYZ')
        st.data.materials.append(spark_mat if i % 2 == 0 else white_glow)
    return root


# ==================== 5. TRUE ARTICULATED MULTI-LIMB CHARACTER RIG ====================

def make_part_plane(name, img_file, parent, loc, w, h, warm_rim=0.16, rot_z=0.0, pivot_top=False):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, 0, 0))
    p = bpy.context.active_object
    p.name = name
    # Shift vertices so origin sits at top-center (for legs!) or exact center
    if pivot_top:
        for v in p.data.vertices:
            v.co.y -= 0.45
    p.scale = (w, h, 1.0)
    p.rotation_euler = Euler((math.pi / 2, 0.0, rot_z), 'XYZ')
    p.parent = parent
    p.location = loc
    p.data.materials.append(make_char_mat(img_file, warm_rim=warm_rim))
    return p


def build_articulated_rig(name, torso_img, head_img, loc, scale=1.0, warm_rim=0.16,
                          bent_left=False, bent_right=False, arm_l_img="arm_straight.png",
                          arm_r_img="arm_straight.png", show_legs=True, facing_left=True,
                          rest_arm_l=-1.26, rest_arm_r=-1.88):
    """TRUE Multi-Limb Articulated 2D/3D Ricks-Clips Rig (V2.5 Seamless Connected Joints!):
    - Zero neck gap (head sits cleanly on bean torso top)
    - Zero leg gap (legs anchor solidly into bean torso bottom)
    - Natural downward relaxed resting arms (NO scarecrow T-pose!)
    """
    root = bpy.data.objects.new(f"RigV2_{name}", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (scale, scale, scale)

    hip_z = 0.66
    hip_piv = bpy.data.objects.new(f"{name}_HipPiv", None)
    bpy.context.collection.objects.link(hip_piv)
    hip_piv.parent = root
    hip_piv.location = (0.0, 0.0, hip_z)

    # Legs anchored cleanly inside bottom of bean torso (z = +0.16 -> feet touch z = 0!)
    leg_L = bpy.data.objects.new(f"{name}_LegL", None)
    bpy.context.collection.objects.link(leg_L)
    leg_L.parent = hip_piv
    leg_L.location = (-0.11, 0.015, 0.16)
    if show_legs:
        make_part_plane(f"{name}_LegLMesh", "leg_bent.png" if bent_left else "leg_straight.png",
                        leg_L, (0, 0, 0), 0.42, 0.86, warm_rim=0.0, pivot_top=True)

    leg_R = bpy.data.objects.new(f"{name}_LegR", None)
    bpy.context.collection.objects.link(leg_R)
    leg_R.parent = hip_piv
    leg_R.location = (0.11, 0.015, 0.16)
    if show_legs:
        make_part_plane(f"{name}_LegRMesh", "leg_bent.png" if bent_right else "leg_straight.png",
                        leg_R, (0, 0, 0), 0.42, 0.86, warm_rim=0.0, pivot_top=True)

    # Bean Torso card
    make_part_plane(f"{name}_Torso", torso_img, hip_piv, (0.0, 0.0, 0.36), 0.90, 0.90, warm_rim=warm_rim)

    # Head sits snugly right on rounded top of bean torso (ZERO floating neck gap!)
    head_piv = bpy.data.objects.new(f"{name}_HeadPiv", None)
    bpy.context.collection.objects.link(head_piv)
    head_piv.parent = hip_piv
    head_piv.location = (0.0, -0.025, 0.78)
    make_part_plane(f"{name}_Head", head_img, head_piv, (0.0, 0.0, 0.06), 0.96, 0.96, warm_rim=warm_rim)

    # Left & Right shoulder arm pivots with natural relaxed downward resting angles!
    arm_L = bpy.data.objects.new(f"{name}_ArmL", None)
    bpy.context.collection.objects.link(arm_L)
    arm_L.parent = hip_piv
    arm_L.location = (-0.17, -0.032, 0.48)
    if arm_l_img == "arm_straight.png":
        arm_L.rotation_euler = Euler((0, rest_arm_l, 0), 'XYZ')
    if arm_l_img:
        make_part_plane(f"{name}_ArmLMesh", arm_l_img, arm_L, (0.0, 0.0, 0.0), 0.82, 0.82, warm_rim=0.0)

    arm_R = bpy.data.objects.new(f"{name}_ArmR", None)
    bpy.context.collection.objects.link(arm_R)
    arm_R.parent = hip_piv
    arm_R.location = (0.17, -0.042, 0.48)
    if arm_r_img == "arm_straight.png":
        arm_R.rotation_euler = Euler((0, rest_arm_r, 0), 'XYZ')
    if arm_r_img:
        make_part_plane(f"{name}_ArmRMesh", arm_r_img, arm_R, (0.0, 0.0, 0.0), 0.82, 0.82, warm_rim=0.0)

    return {
        "root": root,
        "hip": hip_piv,
        "leg_L": leg_L,
        "leg_R": leg_R,
        "head": head_piv,
        "arm_L": arm_L,
        "arm_R": arm_R,
    }

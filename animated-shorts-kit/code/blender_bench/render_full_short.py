"""Full 59.5s (1786 frames @ 30fps, 1080x1920) Blender 5.3 EEVEE Animated Short:
WW1 Fake Observation Tree (Ricks Clips style — private local quality benchmark).
Usage:
  blender --background --python render_full_short.py -- --preview-stills
  blender --background --python render_full_short.py -- --full
"""
import math
import os
import random
import sys
import bpy
import bmesh
from mathutils import Vector, Euler, noise

SPRITES_DIR = r"e:\Animation\animated-shorts-kit\code\blender_bench\sprites"
SKY_PNG = r"e:\Animation\animated-shorts-kit\code\blender_bench\ricks_sky_backdrop.png"
PREVIEW_DIR = r"e:\Animation\animated-shorts-kit\code\out\blender_short_preview"
FRAMES_DIR = r"E:\remotion-tmp\blender_short_v1_frames"

WATER_Z = -0.14
TOTAL_FRAMES = 1786

def generate_craters():
    rng = random.Random(1916)
    craters = [
        (0.20, 3.05, 2.35, 0.72),
        (-2.65, 2.1, 1.95, 0.65),
        (2.85, 2.8, 1.55, 0.50),
        (-3.8, 5.2, 2.15, 0.58),
        (-0.7, 5.8, 2.00, 0.56),
        (2.3, 6.2, 1.85, 0.54),
        (-2.2, -2.5, 1.65, 0.52),
        (2.6, -2.8, 1.75, 0.52),
        (0.0, -4.4, 1.85, 0.56),
    ]
    for _ in range(18):
        cx = rng.uniform(-11.0, 11.0)
        cy = rng.uniform(3.5, 13.0)
        if math.hypot(cx + 0.92, cy - 0.85) < 1.8 or math.hypot(cx - 1.35, cy - 1.05) < 1.6:
            continue
        craters.append((cx, cy, rng.uniform(1.0, 2.1), rng.uniform(0.35, 0.60)))
    return craters

CRATERS = generate_craters()

def mud_height(x, y):
    base = (
        0.04
        + math.sin(x * 0.42 + 0.5) * math.cos(y * 0.36 - 0.2) * 0.08
        + noise.noise(Vector((x * 0.30 + 3.1, y * 0.30 + 7.4, 0.4))) * 0.09
    )
    crater_sum = 0.0
    for cx, cy, rad, dep in CRATERS:
        d = math.hypot(x - cx, y - cy) / rad
        if d < 1.35:
            if d < 1.0:
                crater_sum -= (dep * 0.62) * math.pow(math.cos(d * math.pi * 0.5), 1.55)
            crater_sum += dep * 0.09 * math.exp(-((d - 1.02) ** 2) / 0.055)
    h_tree = 0.08 * math.exp(-((x + 0.92) ** 2 + (y - 0.85) ** 2) / 1.6)
    h_sol = 0.06 * math.exp(-((x - 1.35) ** 2 + (y - 1.05) ** 2) / 1.5)
    fg = max(0.0, (-y - 1.2) * 0.030) if y < -1.2 else 0.0
    return base + crater_sum + h_tree + h_sol + fg

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def setup_render(width=1080, height=1920, samples=20):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = 30
    scene.frame_start = 0
    scene.frame_end = TOTAL_FRAMES - 1
    scene.render.image_settings.file_format = 'JPEG'
    scene.render.image_settings.quality = 92

    eevee = scene.eevee
    if hasattr(eevee, 'taa_render_samples'):
        eevee.taa_render_samples = samples
    if hasattr(eevee, 'use_raytracing'):
        eevee.use_raytracing = True
    if hasattr(eevee, 'use_shadows'):
        eevee.use_shadows = True
    if hasattr(eevee, 'shadow_resolution_scale'):
        eevee.shadow_resolution_scale = 1.5

    scene.view_settings.view_transform = 'AgX'
    for look in ('AgX - Punchy', 'AgX - High Contrast', 'None'):
        try:
            scene.view_settings.look = look
            break
        except Exception:
            pass
    scene.view_settings.exposure = -0.16

    world = bpy.data.worlds.new("RicksAnimWorld")
    scene.world = world
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.name = "WorldBG"
    bg.inputs["Color"].default_value = (0.30, 0.40, 0.72, 1.0)
    bg.inputs["Strength"].default_value = 0.55
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    return bg

# ---------- SHARED NON-PBR STYLIZED SHADERS ----------
def make_matte_mat(name, base_col, shadow_tint=(0.10, 0.08, 0.13), roughness=0.84, ao_str=0.45):
    mat = bpy.data.materials.new(name)
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.10
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 12
    ao.inputs["Distance"].default_value = 0.65
    ao_ramp = nt.nodes.new("ShaderNodeValToRGB")
    ao_ramp.color_ramp.elements[0].position = 0.15
    ao_ramp.color_ramp.elements[0].color = (*shadow_tint, 1.0)
    ao_ramp.color_ramp.elements[1].position = 0.88
    ao_ramp.color_ramp.elements[1].color = (*base_col, 1.0)
    nt.links.new(ao.outputs["AO"], ao_ramp.inputs["Fac"])
    mix_c = nt.nodes.new("ShaderNodeMix")
    mix_c.data_type = 'RGBA'
    mix_c.inputs["Factor"].default_value = ao_str
    mix_c.inputs["A"].default_value = (*base_col, 1.0)
    nt.links.new(ao_ramp.outputs["Color"], mix_c.inputs["B"])
    nt.links.new(mix_c.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat

def make_wet_4zone_mud_mat():
    mat = bpy.data.materials.new("Wet4ZoneMud")
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.44
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.22
        bsdf.inputs["Coat Roughness"].default_value = 0.18

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom.outputs["Position"], sep.inputs["Vector"])

    wet_map = nt.nodes.new("ShaderNodeMapRange")
    wet_map.inputs["From Min"].default_value = WATER_Z - 0.02
    wet_map.inputs["From Max"].default_value = WATER_Z + 0.36
    nt.links.new(sep.outputs["Z"], wet_map.inputs["Value"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 12
    ao.inputs["Distance"].default_value = 1.0
    mul_h = nt.nodes.new("ShaderNodeMath")
    mul_h.operation = 'MULTIPLY'
    nt.links.new(wet_map.outputs["Result"], mul_h.inputs[0])
    nt.links.new(ao.outputs["AO"], mul_h.inputs[1])

    col_ramp = nt.nodes.new("ShaderNodeValToRGB")
    col_ramp.color_ramp.interpolation = 'EASE'
    col_ramp.color_ramp.elements[0].position = 0.06
    col_ramp.color_ramp.elements[0].color = (0.045, 0.018, 0.014, 1.0)
    em = col_ramp.color_ramp.elements.new(0.45)
    em.color = (0.18, 0.068, 0.036, 1.0)
    col_ramp.color_ramp.elements[2].position = 0.90
    col_ramp.color_ramp.elements[2].color = (0.35, 0.140, 0.064, 1.0)
    nt.links.new(mul_h.outputs["Value"], col_ramp.inputs["Fac"])

    ash_zone = nt.nodes.new("ShaderNodeMapRange")
    ash_zone.clamp = True
    ash_zone.inputs["From Min"].default_value = 2.2
    ash_zone.inputs["From Max"].default_value = 4.2
    nt.links.new(sep.outputs["Y"], ash_zone.inputs["Value"])

    ash_col = nt.nodes.new("ShaderNodeMix")
    ash_col.data_type = 'RGBA'
    nt.links.new(ash_zone.outputs["Result"], ash_col.inputs["Factor"])
    nt.links.new(col_ramp.outputs["Color"], ash_col.inputs["A"])
    ash_col.inputs["B"].default_value = (0.11, 0.115, 0.135, 1.0)

    rough_ramp = nt.nodes.new("ShaderNodeMapRange")
    rough_ramp.inputs["To Min"].default_value = 0.14
    rough_ramp.inputs["To Max"].default_value = 0.46
    nt.links.new(wet_map.outputs["Result"], rough_ramp.inputs["Value"])

    n_bump = nt.nodes.new("ShaderNodeTexNoise")
    n_bump.inputs["Scale"].default_value = 2.6
    n_bump.inputs["Detail"].default_value = 4.0
    nt.links.new(geom.outputs["Position"], n_bump.inputs["Vector"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.14
    bump.inputs["Distance"].default_value = 0.04
    nt.links.new(n_bump.outputs["Fac"], bump.inputs["Height"])

    nt.links.new(ash_col.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(rough_ramp.outputs["Result"], bsdf.inputs["Roughness"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat

def make_braided_bark_mat():
    mat = bpy.data.materials.new("BraidedBarkMat")
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.86
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.08
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (14.0, 14.0, 1.1)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    ng = nt.nodes.new("ShaderNodeTexNoise")
    ng.inputs["Scale"].default_value = 3.2
    ng.inputs["Detail"].default_value = 8.0
    nt.links.new(mp.outputs["Vector"], ng.inputs["Vector"])
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 12
    ao.inputs["Distance"].default_value = 0.36
    ap = nt.nodes.new("ShaderNodeMath")
    ap.operation = 'POWER'
    ap.inputs[1].default_value = 3.4
    nt.links.new(ao.outputs["AO"], ap.inputs[0])
    gm = nt.nodes.new("ShaderNodeMix")
    gm.data_type = 'FLOAT'
    gm.inputs["Factor"].default_value = 0.24
    nt.links.new(ap.outputs["Value"], gm.inputs["A"])
    nt.links.new(ng.outputs["Fac"], gm.inputs["B"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.interpolation = 'EASE'
    cr.color_ramp.elements[0].position = 0.06
    cr.color_ramp.elements[0].color = (0.010, 0.005, 0.003, 1.0)
    em = cr.color_ramp.elements.new(0.42)
    em.color = (0.36, 0.20, 0.075, 1.0)
    cr.color_ramp.elements[2].position = 0.85
    cr.color_ramp.elements[2].color = (0.86, 0.56, 0.22, 1.0)
    nt.links.new(gm.outputs["Result"], cr.inputs["Fac"])
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.55
    bmp.inputs["Distance"].default_value = 0.04
    nt.links.new(ng.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(cr.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat

def make_sprite_card(name, png_name, loc, w=1.68, h=2.52, yaw=-0.06):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc)
    card = bpy.context.active_object
    card.name = name
    card.scale = (w, h, 1.0)
    card.rotation_euler = Euler((math.pi / 2, 0.0, yaw), 'XYZ')

    mat = bpy.data.materials.new(f"Mat_{name}")
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(SPRITES_DIR, png_name))
    tex.image.colorspace_settings.name = 'sRGB'

    # Warm golden sunlit left-rim masked by luminance so dark ink outlines & legs stay pure black!
    uv = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(uv.outputs["UV"], sep.inputs["Vector"])
    srim = nt.nodes.new("ShaderNodeMapRange")
    srim.clamp = True
    srim.inputs["From Min"].default_value = 0.18
    srim.inputs["From Max"].default_value = 0.58
    srim.inputs["To Min"].default_value = 0.28
    srim.inputs["To Max"].default_value = 0.0
    nt.links.new(sep.outputs["X"], srim.inputs["Value"])

    bw = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(tex.outputs["Color"], bw.inputs["Color"])
    imask = nt.nodes.new("ShaderNodeMapRange")
    imask.clamp = True
    imask.inputs["From Min"].default_value = 0.14
    imask.inputs["From Max"].default_value = 0.30
    nt.links.new(bw.outputs["Val"], imask.inputs["Value"])

    mrim = nt.nodes.new("ShaderNodeMath")
    mrim.operation = 'MULTIPLY'
    nt.links.new(srim.outputs["Result"], mrim.inputs[0])
    nt.links.new(imask.outputs["Result"], mrim.inputs[1])

    wtint = nt.nodes.new("ShaderNodeMix")
    wtint.data_type = 'RGBA'
    wtint.blend_type = 'ADD'
    nt.links.new(mrim.outputs["Value"], wtint.inputs["Factor"])
    nt.links.new(tex.outputs["Color"], wtint.inputs["A"])
    wtint.inputs["B"].default_value = (1.0, 0.72, 0.20, 1.0)

    emis = nt.nodes.new("ShaderNodeEmission")
    emis.inputs["Strength"].default_value = 1.15
    nt.links.new(wtint.outputs["Result"], emis.inputs["Color"])
    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
    nt.links.new(transp.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emis.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    card.data.materials.append(mat)
    return card

# ---------- BUILD SCULPTED BRAIDED DEAD TREE (Reusable for Battlefield + Workshop Cutaway!) ----------
def build_braided_tree(name, loc, bark_mat, add_saw=False, scale=1.0):
    bm = bmesh.new()
    seg_r, seg_h = 160, 110
    H = 5.05
    rings = []
    for j in range(seg_h + 1):
        t = j / seg_h
        z = t * H
        r_base = 0.68 * (1 - t) + 0.42 * t
        if t < 0.16:
            k = 1 - t / 0.16
            r_base *= 1.0 + k * k * 0.36
        elif t > 0.74:
            k = (t - 0.74) / 0.26
            r_base *= 1.0 + math.sin(k * math.pi * 0.72) * 0.56
        lean_x = t * 0.22 + math.sin(t * 2.5) * 0.04
        ring = []
        for i in range(seg_r):
            ang = (i / seg_r) * math.tau
            ca, sa = math.cos(ang), math.sin(ang)
            n1 = noise.noise(Vector((ca * 1.8 + 3.1, sa * 1.8 + 1.4, t * 2.8)))
            w1 = abs(math.sin(ang * 13 + t * 5.5 + n1 * 4.0))
            w2 = abs(math.sin(ang * 13 - t * 5.2 - n1 * 3.5))
            root_f = abs(math.sin(ang * 22 + n1 * 1.1))
            mk = min(1.0, t / 0.18)
            comb = root_f * (1 - mk) + max(w1 * 0.92, w2 * 0.88) * mk
            ridge = math.pow(comb, 0.58) - 0.54
            da = math.atan2(math.sin(ang + 1.15), math.cos(ang + 1.15))
            scar = min(1.0, math.exp(-((da / 0.20) ** 2 + ((t - 0.48) / 0.055) ** 2))
                       + math.exp(-((da / 0.18) ** 2 + ((t - 0.72) / 0.038) ** 2)))
            amp = (0.16 + (0.06 * (1 - t / 0.16) if t < 0.16 else 0.0)) * (1.0 - scar * 0.85)
            r = r_base + ridge * amp - scar * 0.08
            ring.append(bm.verts.new((ca * r + lean_x, sa * r, z)))
        rings.append(ring)
    for j in range(seg_h):
        for i in range(seg_r):
            i2 = (i + 1) % seg_r
            bm.faces.new((rings[j][i], rings[j][i2], rings[j + 1][i2], rings[j + 1][i]))
    tc = bm.verts.new((0.22, 0.0, H - 0.08))
    for i in range(seg_r):
        bm.faces.new((rings[-1][i], rings[-1][(i + 1) % seg_r], tc))
    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.scale = (scale, scale, scale)
    obj.rotation_euler = Euler((0.02, 0.02, 0.16), 'XYZ')
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.materials.append(bark_mat)

    for idx, (sloc, srot, rb, rt, ln) in enumerate([
        ((-0.44, 0.05, 4.78), (0.05, -0.62, 0.15), 0.22, 0.11, 0.68),
        ((-0.18, 0.12, 4.92), (-0.08, -0.26, 0.4), 0.25, 0.13, 0.92),
        ((0.14, 0.16, 4.95), (-0.12, 0.05, 0.7), 0.26, 0.14, 0.85),
        ((0.46, 0.06, 4.90), (0.06, 0.24, 0.9), 0.23, 0.12, 0.88),
        ((0.72, -0.04, 4.72), (0.02, 0.56, 0.2), 0.20, 0.10, 0.74),
    ]):
        bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=rb, depth=ln, location=sloc)
        so = bpy.context.active_object
        so.name = f"{name}_Stub{idx}"
        so.parent = obj
        so.location = (sloc[0], sloc[1], sloc[2] + ln * 0.35)
        so.rotation_euler = Euler(srot, 'XYZ')
        for p in so.data.polygons:
            p.use_smooth = True
        so.data.materials.append(bark_mat)
    return obj

def build_steel_sniper_core(name, loc, scale=1.0):
    """Armored hollow steel sniper tube with internal ladder rungs & observation eye-slits."""
    steel_mat = make_matte_mat(f"{name}_Steel", (0.14, 0.16, 0.20), (0.04, 0.05, 0.07), 0.55, 0.5)
    ring_mat = make_matte_mat(f"{name}_Ring", (0.58, 0.60, 0.64), (0.20, 0.22, 0.25), 0.45, 0.4)
    slit_mat = bpy.data.materials.new(f"{name}_Slit")
    snt = slit_mat.node_tree
    snt.nodes.clear()
    sout = snt.nodes.new("ShaderNodeOutputMaterial")
    sem = snt.nodes.new("ShaderNodeEmission")
    sem.inputs["Color"].default_value = (1.0, 0.86, 0.48, 1.0)
    sem.inputs["Strength"].default_value = 3.2
    snt.links.new(sem.outputs["Emission"], sout.inputs["Surface"])

    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (scale, scale, scale)

    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.46, depth=4.2, location=(0, 0, 2.1))
    cyl = bpy.context.active_object
    cyl.parent = root
    for p in cyl.data.polygons:
        p.use_smooth = True
    cyl.data.materials.append(steel_mat)

    # Reinforced armor bands + ladder rungs
    for rz in (0.6, 1.8, 3.0, 4.0):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.48, minor_radius=0.055, location=(0, 0, rz))
        rg = bpy.context.active_object
        rg.parent = root
        rg.data.materials.append(ring_mat)
    for lz in [0.5 + i * 0.45 for i in range(8)]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.46, lz))
        rung = bpy.context.active_object
        rung.parent = root
        rung.scale = (0.42, 0.05, 0.045)
        rung.data.materials.append(ring_mat)
    # Glowing observation slits near top
    for sz in (2.95, 3.35):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.47, sz))
        sl = bpy.context.active_object
        sl.parent = root
        sl.scale = (0.38, 0.04, 0.09)
        sl.data.materials.append(slit_mat)
    return root

# ---------- SET 1: NO-MAN'S-LAND (x=0, y=0) ----------
def build_set_nomansland(bark_mat):
    # Sky backdrop plane with keyframable tint (Day -> Night Indigo -> Golden Sunset!)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 52.0, 20.0))
    sky = bpy.context.active_object
    sky.name = "SkyBackdropPlane"
    sky.scale = (56.0, 99.5, 1.0)
    sky.rotation_euler = Euler((math.pi / 2 + 0.24, 0.0, 0.0), 'XYZ')
    smat = bpy.data.materials.new("AnimSkyMat")
    snt = smat.node_tree
    snt.nodes.clear()
    sout = snt.nodes.new("ShaderNodeOutputMaterial")
    stex = snt.nodes.new("ShaderNodeTexImage")
    stex.image = bpy.data.images.load(SKY_PNG)
    stex.image.colorspace_settings.name = 'sRGB'
    stint = snt.nodes.new("ShaderNodeMix")
    stint.name = "SkyTintMix"
    stint.data_type = 'RGBA'
    stint.blend_type = 'MULTIPLY'
    stint.inputs["Factor"].default_value = 1.0
    stint.inputs["B"].default_value = (1.0, 1.0, 1.0, 1.0)
    snt.links.new(stex.outputs["Color"], stint.inputs["A"])
    sem = snt.nodes.new("ShaderNodeEmission")
    sem.name = "SkyEmis"
    sem.inputs["Strength"].default_value = 1.22
    snt.links.new(stint.outputs["Result"], sem.inputs["Color"])
    snt.links.new(sem.outputs["Emission"], sout.inputs["Surface"])
    sky.data.materials.append(smat)

    # 4-zone cratered mud terrain + mirror water table
    bm = bmesh.new()
    nx, ny = 160, 150
    sx, sy = 44.0, 42.0
    grid = []
    for j in range(ny + 1):
        row = []
        y = -8.0 + (j / ny) * sy
        for i in range(nx + 1):
            x = -sx / 2 + (i / nx) * sx
            row.append(bm.verts.new((x, y, mud_height(x, y))))
        grid.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
    mesh = bpy.data.meshes.new("NomansMud")
    bm.to_mesh(mesh)
    bm.free()
    mobj = bpy.data.objects.new("NomansMud", mesh)
    bpy.context.collection.objects.link(mobj)
    for p in mobj.data.polygons:
        p.use_smooth = True
    mobj.data.materials.append(make_wet_4zone_mud_mat())

    bpy.ops.mesh.primitive_plane_add(size=42.0, location=(0.0, 5.0, WATER_Z))
    wat = bpy.context.active_object
    wmat = bpy.data.materials.new("WaterMirror")
    bsdf = wmat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.58, 0.78, 0.98, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.02
    bsdf.inputs["Metallic"].default_value = 0.65
    wat.data.materials.append(wmat)

    # Hero Dead Tree + Hidden Steel Sniper Core inside for Sunset Cutaway Reveal!
    tz = mud_height(-0.92, 0.85) - 0.20
    hero_tree = build_braided_tree("HeroDeadTree", (-0.92, 0.85, tz), bark_mat)
    hero_core = build_steel_sniper_core("HeroSteelCore", (-0.92, 0.85, tz + 0.1), scale=0.88)

    # 1-Point Perspective Converging Battlefield Horizon
    dark_wood = make_matte_mat("DarkStake", (0.24, 0.13, 0.07), (0.05, 0.025, 0.018))
    wire_mat = make_matte_mat("FineWire", (0.08, 0.07, 0.08), (0.02, 0.02, 0.02))
    crate_mat = make_matte_mat("WarmCrate", (0.82, 0.46, 0.10), (0.20, 0.09, 0.03))
    brick_ruin = make_matte_mat("BrickRuins", (0.48, 0.34, 0.28), (0.18, 0.13, 0.14))
    stone_ruin = make_matte_mat("StoneRuins", (0.42, 0.36, 0.36), (0.16, 0.14, 0.16))
    slate_spire = make_matte_mat("SlateSpire", (0.12, 0.14, 0.22), (0.04, 0.05, 0.08))
    mtn_mat = make_matte_mat("BlueRidge", (0.44, 0.50, 0.62), (0.32, 0.38, 0.50), 0.95, 0.10)

    rng = random.Random(1918)
    fbm = bmesh.new()
    def add_xfence(x0, y0, x1, y1, count, s0=0.90, s1=0.50):
        dx, dy = x1 - x0, y1 - y0
        yaw = math.atan2(dy, dx)
        for k in range(count):
            u = k / max(1, count - 1)
            px, py = x0 + dx * u, y0 + dy * u
            pz = max(WATER_Z + 0.02, mud_height(px, py))
            sc = s0 * (1 - u) + s1 * u
            for tilt in (0.56, -0.56):
                r = bmesh.ops.create_cube(fbm, size=1.0)
                rm = Euler((0.0, tilt, yaw + rng.uniform(-0.15, 0.15)), 'XYZ').to_matrix()
                for v in r['verts']:
                    v.co = (rm @ Vector((v.co.x * 0.05 * sc, v.co.y * 0.05 * sc, v.co.z * 1.1 * sc))) + Vector((px, py, pz + 0.40 * sc))
    add_xfence(5.2, 6.2, 2.5, 22.0, 20, 0.94, 0.50)
    add_xfence(-5.5, 8.2, 0.6, 22.5, 20, 0.86, 0.48)
    add_xfence(-4.5, 16.5, 5.5, 16.5, 14, 0.62, 0.62)
    fm = bpy.data.meshes.new("PerspXFence")
    fbm.to_mesh(fm)
    fbm.free()
    fo = bpy.data.objects.new("PerspXFence", fm)
    bpy.context.collection.objects.link(fo)
    fo.data.materials.append(dark_wood)

    # Receding telegraph poles + ammo crate + barrel + far-right dugout shelter
    for px, py, ph in [(5.6, 13.5, 1.95), (4.5, 18.0, 1.85), (3.6, 22.5, 1.75), (2.8, 27.0, 1.65)]:
        for tilt in (-0.11, 0.11):
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.04, depth=ph, location=(px + tilt * 0.7, py, ph * 0.5))
            po = bpy.context.active_object
            po.rotation_euler = Euler((0.0, tilt, 0.0), 'XYZ')
            po.data.materials.append(wire_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(1.05, 9.0, max(WATER_Z, mud_height(1.05, 9.0)) + 0.24))
    cr = bpy.context.active_object
    cr.scale = (0.62, 0.40, 0.44)
    cr.data.materials.append(crate_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(4.65, 7.6, max(WATER_Z, mud_height(4.65, 7.6)) + 0.90))
    rf = bpy.context.active_object
    rf.scale = (1.55, 1.05, 0.14)
    rf.data.materials.append(dark_wood)

    # Distant Gothic Church + Factory Stack + Ruined Town + Blue Mountain Ridge + Blimp
    VP_X, VP_Y = 2.05, 34.0
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(VP_X, VP_Y, 0.65))
    tw = bpy.context.active_object
    tw.scale = (0.52, 0.52, 1.30)
    tw.data.materials.append(stone_ruin)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.25, depth=1.75, location=(VP_X, VP_Y, 2.10))
    bpy.context.active_object.data.materials.append(slate_spire)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.075, depth=2.55, location=(VP_X - 1.05, VP_Y + 0.5, 1.25))
    bpy.context.active_object.data.materials.append(slate_spire)
    for rx, ry, sx, sy, sz in [(7.8, 22.0, 1.3, 0.8, 1.35), (5.3, 28.0, 1.1, 0.8, 0.95),
                               (3.1, 33.2, 1.0, 0.7, 0.85), (-4.0, 27.5, 1.2, 0.8, 0.95), (-0.2, 32.5, 1.1, 0.7, 0.92)]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(rx, ry, sz * 0.5))
        b = bpy.context.active_object
        b.scale = (sx, sy, sz)
        b.data.materials.append(brick_ruin)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 44.0, 0.6))
    mt = bpy.context.active_object
    mt.scale = (52.0, 1.0, 1.8)
    mt.data.materials.append(mtn_mat)

    blimp_mat = make_matte_mat("BlimpMat", (0.94, 0.84, 0.66), (0.36, 0.30, 0.26))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.19, location=(0.08, 14.5, 3.65))
    bl = bpy.context.active_object
    bl.scale = (1.85, 0.62, 0.62)
    for p in bl.data.polygons:
        p.use_smooth = True
    bl.data.materials.append(blimp_mat)

    return hero_tree, hero_core, stint, sem, bl

# ---------- SET 2: WOODEN WW1 TRENCH (x = 55, y = 0) ----------
def build_set_trench(bark_mat):
    OX = 55.0
    plank_mat = make_matte_mat("TrenchPlank", (0.44, 0.27, 0.14), (0.14, 0.08, 0.04))
    bag_mat = make_matte_mat("TrenchSandbag", (0.76, 0.66, 0.46), (0.32, 0.26, 0.18))
    crate_mat = make_matte_mat("TrenchCrate", (0.38, 0.42, 0.30), (0.12, 0.14, 0.10))

    # Trench duckboard floor + back timber retaining wall
    bpy.ops.mesh.primitive_plane_add(size=14.0, location=(OX, 0.0, 0.0))
    bpy.context.active_object.data.materials.append(plank_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX, 2.2, 0.82))
    wall = bpy.context.active_object
    wall.scale = (12.0, 0.25, 1.65)
    wall.data.materials.append(plank_mat)

    # Stacked sandbag parapet along top of trench wall!
    sbm = bmesh.new()
    for rz in range(3):
        for sx in range(-10, 11):
            r = bmesh.ops.create_icosphere(sbm, subdivisions=2, radius=1.0)
            for v in r['verts']:
                v.co.x = v.co.x * 0.32 + OX + sx * 0.56 + (rz % 2) * 0.24
                v.co.y = v.co.y * 0.24 + 2.25
                v.co.z = v.co.z * 0.13 + 1.72 + rz * 0.21
    sm = bpy.data.meshes.new("TrenchSandbags")
    sbm.to_mesh(sm)
    sbm.free()
    so = bpy.data.objects.new("TrenchSandbags", sm)
    bpy.context.collection.objects.link(so)
    for p in so.data.polygons:
        p.use_smooth = True
    so.data.materials.append(bag_mat)

    # Ammo crate inside trench + distant dead tree silhouette peeking over sandbags + sky backdrop!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX - 1.5, 1.2, 0.40))
    cr = bpy.context.active_object
    cr.scale = (1.1, 0.65, 0.80)
    cr.data.materials.append(crate_mat)

    build_braided_tree("TrenchViewTree", (OX + 0.1, 7.5, -0.3), bark_mat, scale=0.88)

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(OX, 28.0, 9.0))
    tsky = bpy.context.active_object
    tsky.scale = (34.0, 60.0, 1.0)
    tsky.rotation_euler = Euler((math.pi / 2 + 0.15, 0.0, 0.0), 'XYZ')
    tsky.data.materials.append(bpy.data.materials["AnimSkyMat"])

# ---------- SET 3: ARMY ARTIST WORKSHOP + TWO-WAY MIRROR (x = -55, y = 0) ----------
def build_set_workshop(bark_mat):
    OX = -55.0
    floor_mat = make_matte_mat("WorkFloor", (0.58, 0.34, 0.15), (0.20, 0.11, 0.05), 0.78)
    wall_mat = make_matte_mat("WorkWall", (0.48, 0.42, 0.38), (0.18, 0.15, 0.14), 0.90)
    bp_mat = make_matte_mat("BlueprintMat", (0.09, 0.28, 0.62), (0.04, 0.12, 0.32), 0.85)
    table_mat = make_matte_mat("WorkTable", (0.42, 0.24, 0.12), (0.14, 0.08, 0.04))

    bpy.ops.mesh.primitive_plane_add(size=14.0, location=(OX, 0.0, 0.0))
    bpy.context.active_object.data.materials.append(floor_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX, 3.2, 3.0))
    w = bpy.context.active_object
    w.scale = (14.0, 0.2, 6.0)
    w.data.materials.append(wall_mat)
    # Blueprint poster on wall
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX - 1.5, 3.05, 2.35))
    bp = bpy.context.active_object
    bp.scale = (2.2, 0.04, 1.35)
    bp.data.materials.append(bp_mat)
    # Workbench table
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX - 2.1, 2.2, 0.92))
    tb = bpy.context.active_object
    tb.scale = (1.6, 0.85, 0.08)
    tb.data.materials.append(table_mat)

    # Hanging industrial warm lamp
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.55, depth=0.35, location=(OX, 0.8, 3.95))
    bpy.context.active_object.data.materials.append(wall_mat)
    lamp_d = bpy.data.lights.new("WorkshopLamp", type='POINT')
    lamp_d.energy = 850.0
    lamp_d.color = (1.0, 0.82, 0.50)
    lamp_d.shadow_soft_size = 0.45
    lamp = bpy.data.objects.new("WorkshopLamp", lamp_d)
    bpy.context.collection.objects.link(lamp)
    lamp.location = (OX, 0.8, 3.65)

    # Animated Cutaway Hollow Tree in Workshop!
    ws_core = build_steel_sniper_core("WorkshopSteelCore", (OX + 0.25, 1.1, 0.0), scale=0.72)
    ws_bark = build_braided_tree("WorkshopBarkShell", (OX + 0.25, 1.1, 0.0), bark_mat, scale=0.68)

    # Shot 10 Two-Way Mirror Glass Frame (positioned at x = OX - 0.1, y = 0.5, hidden except Shot 10!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(OX, 0.6, 1.55))
    mirror = bpy.context.active_object
    mirror.name = "TwoWayMirror"
    mirror.scale = (0.08, 2.2, 2.9)
    mmat = bpy.data.materials.new("MirrorGlassMat")
    bsdf = mmat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.45, 0.82, 1.0, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.05
    bsdf.inputs["Alpha"].default_value = 0.45
    mirror.data.materials.append(mmat)
    return ws_core, ws_bark, mirror

# ---------- ANIMATION & 16-SHOT CAMERA CHOREOGRAPHY ----------
def key_vis(obj, show_ranges):
    """Hide object AND all its children everywhere except inside [(start, end), ...] frame ranges."""
    targets = [obj] + list(obj.children_recursive)
    for t in targets:
        t.hide_render = True
        t.keyframe_insert("hide_render", frame=0)
        for f0, f1 in show_ranges:
            t.hide_render = False
            t.keyframe_insert("hide_render", frame=f0)
            t.hide_render = True
            t.keyframe_insert("hide_render", frame=f1)

def add_living_bob(obj, base_loc, f0, f1, amp_z=0.055, amp_rot=0.045, period=12, step=4):
    """Continuous Ricks-Clips living bob + tilt animation (never frozen static!)."""
    bx, by, bz = base_loc
    base_rx, base_ry, base_rz = obj.rotation_euler
    for f in range(f0, f1 + 1, step):
        ph = ((f - f0) / period) * math.tau
        obj.location = (bx, by, bz + abs(math.sin(ph)) * amp_z)
        obj.rotation_euler = Euler((base_rx, base_ry + math.sin(ph) * amp_rot, base_rz), 'XYZ')
        obj.keyframe_insert("location", frame=f)
        obj.keyframe_insert("rotation_euler", frame=f)

def animate_all(cam, cam_data, sun, spot, world_bg, sky_tint, sky_emis,
                hero_tree, hero_core, ws_bark, mirror, blimp, chars):
    # Camera target empty for effortless smooth look-at choreography
    tgt = bpy.data.objects.new("CamTarget", None)
    bpy.context.collection.objects.link(tgt)
    tr = cam.constraints.new('TRACK_TO')
    tr.target = tgt
    tr.track_axis = 'TRACK_NEGATIVE_Z'
    tr.up_axis = 'UP_Y'

    def shot_cam(f0, f1, loc0, loc1, tgt0, tgt1, lens0=24.0, lens1=26.0):
        cam.location = loc0
        cam.keyframe_insert("location", frame=f0)
        cam.location = loc1
        cam.keyframe_insert("location", frame=f1)
        tgt.location = tgt0
        tgt.keyframe_insert("location", frame=f0)
        tgt.location = tgt1
        tgt.keyframe_insert("location", frame=f1)
        cam_data.lens = lens0
        cam_data.keyframe_insert("lens", frame=f0)
        cam_data.lens = lens1
        cam_data.keyframe_insert("lens", frame=f1)

    # 16-SHOT RICKS-CLIPS CAMERA CHOREOGRAPHY (exact match to SHOT_START frames in timeline.ts!)
    # s01 (0-55): Hook low-angle worm's-eye 22mm push-in on dead tree & Brodie soldier!
    shot_cam(0, 55, (0.14, -4.15, 0.84), (0.10, -3.55, 0.88), (0.08, 3.5, 2.48), (0.12, 3.5, 2.32), 22.0, 23.5)
    # s02 (56-124): Closer glide past tree & measuring soldier
    shot_cam(56, 124, (0.35, -3.20, 0.92), (0.65, -2.55, 1.05), (0.25, 1.2, 1.65), (0.55, 1.2, 1.55), 25.0, 27.0)
    # s03 (125-233): SET 2 TRENCH — Officer yelling at deadpan scout ("Cậu bị điên à?")
    shot_cam(125, 233, (55.0, -3.4, 1.38), (54.7, -2.85, 1.42), (55.0, 0.8, 1.38), (54.85, 0.8, 1.40), 30.0, 32.0)
    # s04 (234-305): TRENCH — Close-up on deadpan Brodie scout
    shot_cam(234, 305, (55.65, -2.3, 1.45), (55.75, -1.95, 1.48), (55.85, 0.8, 1.45), (55.85, 0.8, 1.48), 34.0, 36.0)
    # s05 (306-381): TRENCH — Rise over sandbags toward dead tree in No-Man's-Land
    shot_cam(306, 381, (55.1, -3.1, 1.65), (55.05, -2.1, 2.25), (55.08, 4.5, 1.95), (55.08, 6.5, 2.25), 28.0, 32.0)
    # s06 (382-542): NO-MAN'S-LAND — Elevated wide establishing shot (matching media_1797182046055_6c4bdc7e.jpg!)
    shot_cam(382, 542, (-0.92, -12.8, 5.8), (-0.92, -10.4, 4.9), (-0.92, 6.5, 1.45), (-0.92, 5.2, 1.65), 28.0, 30.0)
    # s07 (543-621): SET 3 WORKSHOP — Army artist gets crazy idea next to blueprint
    shot_cam(543, 621, (-55.4, -3.4, 1.55), (-55.1, -2.7, 1.58), (-55.2, 1.2, 1.65), (-55.0, 1.2, 1.68), 28.0, 31.0)
    # s08 (622-721): WORKSHOP — Orbit toward hollow fake tree being cast
    shot_cam(622, 721, (-54.4, -3.1, 1.62), (-54.9, -2.4, 1.72), (-54.75, 1.1, 1.75), (-54.75, 1.1, 1.85), 30.0, 33.0)
    # s09 (722-885): WORKSHOP — Animated 3D Cutaway Split revealing hollow steel sniper tube!
    shot_cam(722, 885, (-54.7, -3.2, 1.68), (-54.6, -2.35, 1.82), (-54.65, 1.1, 1.78), (-54.65, 1.1, 1.95), 28.0, 32.0)
    # s10 (886-1058): WORKSHOP — Two-Way Mirror Analogy (Smug Scout vs Clueless German Sentry!)
    shot_cam(886, 1058, (-55.0, -3.8, 1.52), (-55.0, -3.05, 1.56), (-55.0, 0.6, 1.48), (-55.0, 0.6, 1.52), 28.0, 31.0)
    # s11 (1059-1217): NO-MAN'S-LAND NIGHT — Sneaking under artillery flashes, cutting down real tree!
    shot_cam(1059, 1217, (0.35, -4.4, 0.92), (0.15, -3.6, 0.98), (-0.25, 1.2, 1.85), (-0.45, 1.2, 1.55), 23.0, 25.0)
    # s12 (1218-1336): NO-MAN'S-LAND NIGHT — Raising the iron fake tree into exact old spot!
    shot_cam(1218, 1336, (-0.15, -4.5, 0.86), (0.05, -3.8, 1.10), (-0.65, 1.0, 1.85), (-0.75, 1.0, 2.35), 22.0, 24.0)
    # s13 (1337-1406): NO-MAN'S-LAND MORNING — German sentry peering through binoculars!
    shot_cam(1337, 1406, (1.15, -2.2, 1.32), (1.30, -1.75, 1.36), (1.42, 1.0, 1.32), (1.42, 1.0, 1.36), 34.0, 37.0)
    # s14 (1407-1482): NO-MAN'S-LAND MORNING — Looking at fake tree, totally fooled!
    shot_cam(1407, 1482, (-0.10, -4.8, 1.15), (-0.45, -3.6, 1.35), (-0.85, 1.0, 2.15), (-0.90, 1.0, 2.35), 25.0, 29.0)
    # s15 (1483-1640): NO-MAN'S-LAND SUNSET — Dramatic Cutaway Reveal of smug scout inside hollow steel tree!
    shot_cam(1483, 1640, (-0.45, -3.4, 1.65), (-0.72, -2.25, 1.85), (-0.88, 0.85, 1.85), (-0.88, 0.85, 1.95), 26.0, 32.0)
    # s16 (1641-1785): NO-MAN'S-LAND SUNSET PAYOFF — Hero pull-back on glowing sunset tree & scout!
    shot_cam(1641, 1785, (-0.65, -2.6, 1.75), (0.12, -4.25, 0.96), (-0.80, 0.9, 1.95), (-0.30, 1.2, 1.85), 28.0, 23.0)

    # (Blender 5.x Slotted Actions default smooth bezier glide within each shot; 1-frame shot boundaries snap cleanly!)

    # 5-STAGE LIGHTING & SKY COLOR ANIMATION
    def set_light_stage(f, sun_e, sun_c, spot_e, world_c, world_s, sky_c, sky_s):
        sun.data.energy = sun_e
        sun.data.color = sun_c
        sun.data.keyframe_insert("energy", frame=f)
        sun.data.keyframe_insert("color", frame=f)
        spot.data.energy = spot_e
        spot.data.keyframe_insert("energy", frame=f)
        world_bg.inputs["Color"].default_value = (*world_c, 1.0)
        world_bg.inputs["Strength"].default_value = world_s
        world_bg.inputs["Color"].keyframe_insert("default_value", frame=f)
        world_bg.inputs["Strength"].keyframe_insert("default_value", frame=f)
        sky_tint.inputs["B"].default_value = (*sky_c, 1.0)
        sky_emis.inputs["Strength"].default_value = sky_s
        sky_tint.inputs["B"].keyframe_insert("default_value", frame=f)
        sky_emis.inputs["Strength"].keyframe_insert("default_value", frame=f)

    # Act 1-2 Day Golden Afternoon (0..1058)
    set_light_stage(0, 7.4, (1.0, 0.68, 0.22), 5200.0, (0.30, 0.40, 0.72), 0.55, (1.0, 1.0, 1.0), 1.22)
    set_light_stage(1058, 7.4, (1.0, 0.68, 0.22), 5200.0, (0.30, 0.40, 0.72), 0.55, (1.0, 1.0, 1.0), 1.22)
    # Act 4 Night Artillery Swap (1059..1336)
    set_light_stage(1059, 0.65, (0.35, 0.50, 1.0), 0.0, (0.04, 0.06, 0.16), 0.35, (0.14, 0.18, 0.42), 0.72)
    set_light_stage(1336, 0.65, (0.35, 0.50, 1.0), 0.0, (0.04, 0.06, 0.16), 0.35, (0.14, 0.18, 0.42), 0.72)
    # Act 5 Morning Clear Day (1337..1482)
    set_light_stage(1337, 7.2, (1.0, 0.76, 0.36), 4600.0, (0.34, 0.46, 0.78), 0.60, (1.0, 1.0, 1.0), 1.25)
    set_light_stage(1482, 7.2, (1.0, 0.76, 0.36), 4600.0, (0.34, 0.46, 0.78), 0.60, (1.0, 1.0, 1.0), 1.25)
    # Act 6 Golden-Hour Sunset Payoff (1483..1785)
    set_light_stage(1483, 8.6, (1.0, 0.48, 0.16), 6400.0, (0.42, 0.24, 0.46), 0.62, (1.0, 0.68, 0.54), 1.15)
    set_light_stage(1785, 8.6, (1.0, 0.48, 0.16), 6400.0, (0.42, 0.24, 0.46), 0.62, (1.0, 0.68, 0.54), 1.15)

    # Night Artillery Muzzle Flashes + Lantern Point Light!
    flash_d = bpy.data.lights.new("NightFlash", type='POINT')
    flash_d.color = (1.0, 0.56, 0.18)
    flash = bpy.data.objects.new("NightFlash", flash_d)
    bpy.context.collection.objects.link(flash)
    flash.location = (2.2, 6.5, 3.2)
    flash_d.energy = 0.0
    flash_d.keyframe_insert("energy", frame=1058)
    for ff in (1075, 1110, 1148, 1185, 1230, 1275, 1310):
        flash_d.energy = 0.0
        flash_d.keyframe_insert("energy", frame=ff - 2)
        flash_d.energy = 18000.0
        flash_d.keyframe_insert("energy", frame=ff)
        flash_d.energy = 0.0
        flash_d.keyframe_insert("energy", frame=ff + 5)

    lant_d = bpy.data.lights.new("NightLantern", type='POINT')
    lant_d.color = (1.0, 0.68, 0.24)
    lant = bpy.data.objects.new("NightLantern", lant_d)
    bpy.context.collection.objects.link(lant)
    lant.location = (0.65, 0.65, 1.35)
    for f, e in [(0, 0.0), (1058, 0.0), (1059, 650.0), (1336, 650.0), (1337, 0.0)]:
        lant_d.energy = e
        lant_d.keyframe_insert("energy", frame=f)

    # ANIMATED PROPS:
    # 1) Blimp slowly drifts right across the sky!
    blimp.location = (-0.35, 14.5, 3.65)
    blimp.keyframe_insert("location", frame=0)
    blimp.location = (1.15, 14.5, 3.85)
    blimp.keyframe_insert("location", frame=1785)

    # 2) Workshop Cutaway Bark Shell peels smoothly to the right during Shot 9 (722..885)
    ws_bark.location = (-54.75, 1.1, 0.0)
    ws_bark.keyframe_insert("location", frame=722)
    ws_bark.location = (-53.55, 1.1, 0.0)
    ws_bark.keyframe_insert("location", frame=780)
    ws_bark.keyframe_insert("location", frame=885)
    key_vis(mirror, [(886, 1058)])

    # 3) Hero Dead Tree: falls at night (1140..1210), replaced by rising fake tree (1218..1285), peels open at sunset (1490..1555)!
    tz = hero_tree.location.z
    hero_tree.rotation_euler = Euler((0.02, 0.02, 0.16), 'XYZ')
    hero_tree.location = (-0.92, 0.85, tz)
    hero_tree.keyframe_insert("rotation_euler", frame=1135)
    hero_tree.keyframe_insert("location", frame=1135)
    # Tree falls sideways during night swap!
    hero_tree.rotation_euler = Euler((0.02, -1.42, 0.16), 'XYZ')
    hero_tree.keyframe_insert("rotation_euler", frame=1215)
    # Iron fake tree rises upright into exact old spot!
    hero_tree.rotation_euler = Euler((0.02, 0.02, 0.16), 'XYZ')
    hero_tree.location = (-0.92, 0.85, tz - 2.6)
    hero_tree.keyframe_insert("rotation_euler", frame=1218)
    hero_tree.keyframe_insert("location", frame=1218)
    hero_tree.location = (-0.92, 0.85, tz)
    hero_tree.keyframe_insert("location", frame=1290)
    hero_tree.keyframe_insert("location", frame=1488)
    # Sunset Cutaway Reveal: bark slides aside revealing hollow steel core + smug scout inside!
    hero_tree.location = (-2.15, 0.85, tz)
    hero_tree.keyframe_insert("location", frame=1550)
    hero_tree.keyframe_insert("location", frame=1785)
    key_vis(hero_core, [(1483, 1785)])

    # 4) CHARACTER VISIBILITY & LIVING ANIMATION
    key_vis(chars["hook_brodie"], [(0, 125)])
    add_living_bob(chars["hook_brodie"], chars["hook_brodie"].location, 0, 124, amp_z=0.04, amp_rot=0.05, period=10)

    key_vis(chars["trench_officer"], [(125, 382)])
    add_living_bob(chars["trench_officer"], chars["trench_officer"].location, 125, 381, amp_z=0.07, amp_rot=0.06, period=8)

    key_vis(chars["trench_scout"], [(125, 382)])
    add_living_bob(chars["trench_scout"], chars["trench_scout"].location, 125, 381, amp_z=0.025, amp_rot=0.02, period=18)

    key_vis(chars["ws_scout"], [(543, 886)])
    add_living_bob(chars["ws_scout"], chars["ws_scout"].location, 543, 885, amp_z=0.04, amp_rot=0.03, period=14)

    key_vis(chars["mirror_scout"], [(886, 1059)])
    add_living_bob(chars["mirror_scout"], chars["mirror_scout"].location, 886, 1058, amp_z=0.03, amp_rot=0.03, period=14)
    key_vis(chars["mirror_german"], [(886, 1059)])
    add_living_bob(chars["mirror_german"], chars["mirror_german"].location, 886, 1058, amp_z=0.03, amp_rot=0.04, period=16)

    key_vis(chars["night_sneak"], [(1059, 1337)])
    add_living_bob(chars["night_sneak"], chars["night_sneak"].location, 1059, 1336, amp_z=0.05, amp_rot=0.06, period=10)

    key_vis(chars["morning_german"], [(1337, 1483)])
    add_living_bob(chars["morning_german"], chars["morning_german"].location, 1337, 1482, amp_z=0.025, amp_rot=0.04, period=16)

    key_vis(chars["sunset_scout"], [(1483, 1786)])
    add_living_bob(chars["sunset_scout"], chars["sunset_scout"].location, 1483, 1785, amp_z=0.035, amp_rot=0.03, period=14)

def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["--preview-stills"]
    is_full = "--full" in args

    clear_scene()
    world_bg = setup_render(1080, 1920, samples=16 if is_full else 24)
    bark_mat = make_braided_bark_mat()

    hero_tree, hero_core, sky_tint, sky_emis, blimp = build_set_nomansland(bark_mat)
    build_set_trench(bark_mat)
    ws_core, ws_bark, mirror = build_set_workshop(bark_mat)

    # Lights
    sun_d = bpy.data.lights.new("GoldenSunKey", type='SUN')
    sun_d.energy = 7.4
    sun_d.color = (1.0, 0.68, 0.22)
    sun_d.angle = math.radians(2.0)
    sun = bpy.data.objects.new("GoldenSunKey", sun_d)
    bpy.context.collection.objects.link(sun)
    sun.rotation_euler = Euler((math.radians(66), math.radians(-10), math.radians(-80)), 'XYZ')

    spot_d = bpy.data.lights.new("GoldenBeamSpot", type='SPOT')
    spot_d.energy = 5200.0
    spot_d.color = (1.0, 0.66, 0.18)
    spot_d.spot_size = math.radians(52)
    spot_d.spot_blend = 0.55
    spot = bpy.data.objects.new("GoldenBeamSpot", spot_d)
    bpy.context.collection.objects.link(spot)
    spot.location = (-6.8, -1.8, 4.4)
    spot.rotation_euler = (Vector((0.2, 1.0, 1.6)) - spot.location).to_track_quat('-Z', 'Y').to_euler()

    fill_d = bpy.data.lights.new("SkyFill", type='SUN')
    fill_d.energy = 0.85
    fill_d.color = (0.36, 0.54, 1.0)
    fill_d.use_shadow = False
    fill = bpy.data.objects.new("SkyFill", fill_d)
    bpy.context.collection.objects.link(fill)
    fill.rotation_euler = Euler((math.radians(52), 0.0, math.radians(115)), 'XYZ')

    # Camera
    cd = bpy.data.cameras.new("MainAnimCam")
    cd.sensor_fit = 'VERTICAL'
    cd.sensor_height = 36.0
    cd.clip_end = 250.0
    cam = bpy.data.objects.new("MainAnimCam", cd)
    bpy.context.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    # Characters across all 3 sets
    sol_z = mud_height(1.35, 1.05) + 1.12
    chars = {
        "hook_brodie": make_sprite_card("HookBrodie", "brodie_angry_tool.png", (1.35, 1.05, sol_z)),
        "trench_officer": make_sprite_card("TrenchOfficer", "officer_yell.png", (54.4, 0.8, 1.15), 1.65, 2.48, 0.06),
        "trench_scout": make_sprite_card("TrenchScout", "brodie_deadpan.png", (55.85, 0.8, 1.15), 1.60, 2.40, -0.06),
        "ws_scout": make_sprite_card("WsScout", "brodie_smug_radio.png", (-55.48, 1.0, 1.15), 1.55, 2.32, 0.08),
        "mirror_scout": make_sprite_card("MirrorScout", "brodie_smug_radio.png", (-55.85, 0.6, 1.15), 1.52, 2.28, 0.08),
        "mirror_german": make_sprite_card("MirrorGerman", "german_sentry_bino.png", (-54.15, 0.6, 1.15), 1.52, 2.28, -0.08),
        "night_sneak": make_sprite_card("NightSneak", "brodie_sneak.png", (0.75, 0.95, mud_height(0.75, 0.95) + 1.10)),
        "morning_german": make_sprite_card("MorningGerman", "german_sentry_bino.png", (1.42, 1.0, mud_height(1.42, 1.0) + 1.12)),
        "sunset_scout": make_sprite_card("SunsetScout", "brodie_smug_radio.png", (-0.88, 0.22, mud_height(-0.88, 0.22) + 1.58), 1.38, 2.08, 0.02),
    }

    animate_all(cam, cd, sun, spot, world_bg, sky_tint, sky_emis,
                hero_tree, hero_core, ws_bark, mirror, blimp, chars)

    if is_full:
        os.makedirs(FRAMES_DIR, exist_ok=True)
        bpy.context.scene.render.filepath = os.path.join(FRAMES_DIR, "f_")
        bpy.ops.render.render(animation=True)
        print("FULL_ANIM_RENDER_OK:", FRAMES_DIR)
    else:
        os.makedirs(PREVIEW_DIR, exist_ok=True)
        test_frames = [
            (25, "01_hook.jpg"),
            (180, "02_trench.jpg"),
            (450, "03_wide.jpg"),
            (790, "04_workshop_cutaway.jpg"),
            (1148, "05_night_swap.jpg"),
            (1560, "06_sunset_reveal.jpg"),
        ]
        for fnum, fname in test_frames:
            bpy.context.scene.frame_set(fnum)
            bpy.context.scene.render.filepath = os.path.join(PREVIEW_DIR, fname)
            bpy.ops.render.render(write_still=True)
            print("PREVIEW_STILL_OK:", fname)

if __name__ == "__main__":
    main()

"""Blender 5.3 EEVEE Stylized Ricks-Clips WW1 Scene Match V11.
Targets all 3 exact upgrades from the user's latest feedback:
1. TRUE 1-POINT PERSPECTIVE CONVERGENCE INTO DEPTH:
   - Left & right battlefield rows (X-barricades, coiled barbed wire, A-frame telegraph pole line,
     bombed brick town walls & trench dugout) converge diagonally toward the vanishing point at the
     distant Gothic church spire (x=1.8, y=30) instead of sitting as flat horizontal walls!
2. RICH GOLDEN-YELLOW SUNLIGHT (NOT WHITE!):
   - Saturated golden-amber SunKey + GoldenBeamSpot casting deep golden-yellow sunlit highlights on the
     left side of the tree & mud (no white AgX washout!) + cool indigo-slate shadows on the right.
   - Soldier card warm golden left-rim masked by pixel luminance so dark ink legs & outlines stay 100% crisp black!
3. EXACT SCULPTED BRAIDED DEAD TREE MATCHING IMAGE 3:
   - 260x180 high-res braided/interlocking diamond bark ribs (not straight celery stripes!),
     2 smooth recessed peeled-bark scars on the front-right trunk, wide fluted roots, AND a thick
     gnarled flared crown with 5 outward-forking stubby broken branches!
"""
import math
import os
import random
import bpy
import bmesh
from mathutils import Vector, Euler, noise

OUT_RAW = r"e:\Animation\animated-shorts-kit\code\out\blender_v12_close_raw.png"
SOLDIER_PNG = r"e:\Animation\animated-shorts-kit\code\blender_bench\soldier_brodie.png"
SKY_PNG = r"e:\Animation\animated-shorts-kit\code\blender_bench\ricks_sky_backdrop.png"

WATER_Z = -0.14

def generate_craters():
    rng = random.Random(1916)
    craters = [
        # Wide dark-rimmed blue-water shell crater spanning cleanly between tree & soldier legs (exact ref!)
        (0.20, 3.05, 2.35, 0.72),
        # Bright sky-blue puddle peeking on far-left edge behind tree base!
        (-2.65, 2.1, 1.95, 0.65),
        # Far-right puddle glint near soldier's right foot
        (2.85, 2.8, 1.55, 0.50),
        (-3.8, 5.2, 2.15, 0.58),
        (-0.7, 5.8, 2.00, 0.56),
        (2.3, 6.2, 1.85, 0.54),
    ]
    for _ in range(16):
        cx = rng.uniform(-11.0, 11.0)
        cy = rng.uniform(3.5, 13.0)
        if math.hypot(cx + 0.92, cy - 0.85) < 1.8:
            continue
        if math.hypot(cx - 1.35, cy - 1.05) < 1.6:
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
    fg = max(0.0, (-y - 1.2) * 0.032) if y < -1.2 else 0.0
    return base + crater_sum + h_tree + h_sol + fg

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def setup_render(width=1080, height=1920):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE'
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = OUT_RAW

    eevee = scene.eevee
    if hasattr(eevee, 'taa_render_samples'):
        eevee.taa_render_samples = 64
    if hasattr(eevee, 'use_raytracing'):
        eevee.use_raytracing = True
    if hasattr(eevee, 'use_shadows'):
        eevee.use_shadows = True
    if hasattr(eevee, 'shadow_resolution_scale'):
        eevee.shadow_resolution_scale = 2.0

    # Standard / AgX Punchy with lower exposure so golden-yellow sun stays RICH GOLDEN YELLOW, NOT white!
    scene.view_settings.view_transform = 'AgX'
    for look in ('AgX - Punchy', 'AgX - High Contrast', 'None'):
        try:
            scene.view_settings.look = look
            break
        except Exception:
            pass
    scene.view_settings.exposure = -0.18

    # Cool blue-violet sky ambient world (contrasts strongly against golden-yellow sunlight!)
    world = bpy.data.worlds.new("RicksCoolWorld")
    scene.world = world
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (0.30, 0.40, 0.72, 1.0)
    bg.inputs["Strength"].default_value = 0.55
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

# ---------- SHADERS ----------
def make_painted_matte_mat(name, base_col, shadow_tint=(0.10, 0.08, 0.13), roughness=0.84, ao_str=0.45):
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
    ao.samples = 16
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

def make_wet_stylized_mud_mat():
    mat = bpy.data.materials.new("WetStylizedMudV11")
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
    wet_map.inputs["To Min"].default_value = 0.0
    wet_map.inputs["To Max"].default_value = 1.0
    nt.links.new(sep.outputs["Z"], wet_map.inputs["Value"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 16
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

    # KEY DEPTH SECRET (from media_1797181724361_ca72d505.png!):
    # Foreground (Y < 2.4m) = warm terracotta clay mud; Midground (Y > 3.6m) = cool charcoal ash-grey scorched earth!
    ash_zone = nt.nodes.new("ShaderNodeMapRange")
    ash_zone.clamp = True
    ash_zone.inputs["From Min"].default_value = 2.2
    ash_zone.inputs["From Max"].default_value = 4.2
    ash_zone.inputs["To Min"].default_value = 0.0
    ash_zone.inputs["To Max"].default_value = 1.0
    nt.links.new(sep.outputs["Y"], ash_zone.inputs["Value"])

    ash_col = nt.nodes.new("ShaderNodeMix")
    ash_col.data_type = 'RGBA'
    nt.links.new(ash_zone.outputs["Result"], ash_col.inputs["Factor"])
    nt.links.new(col_ramp.outputs["Color"], ash_col.inputs["A"])
    ash_col.inputs["B"].default_value = (0.11, 0.115, 0.135, 1.0)  # cool slate-charcoal scorched ash midground!

    rough_ramp = nt.nodes.new("ShaderNodeMapRange")
    rough_ramp.inputs["From Min"].default_value = 0.0
    rough_ramp.inputs["From Max"].default_value = 1.0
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

def make_mirror_puddle_mat():
    mat = bpy.data.materials.new("MirrorPuddleWaterV11")
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.58, 0.78, 0.98, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.02
    bsdf.inputs["Metallic"].default_value = 0.65
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 1.0
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat

def make_braided_golden_bark_mat():
    """Rich weathered warm-amber wood with deep real AO in braided physical crevices."""
    mat = bpy.data.materials.new("BraidedGoldenBarkV11")
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.86
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.08

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (14.0, 14.0, 1.1)
    nt.links.new(tc.outputs["Object"], mapping.inputs["Vector"])

    n_grain = nt.nodes.new("ShaderNodeTexNoise")
    n_grain.inputs["Scale"].default_value = 3.2
    n_grain.inputs["Detail"].default_value = 10.0
    n_grain.inputs["Roughness"].default_value = 0.70
    nt.links.new(mapping.outputs["Vector"], n_grain.inputs["Vector"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 16
    ao.inputs["Distance"].default_value = 0.36
    ao_pow = nt.nodes.new("ShaderNodeMath")
    ao_pow.operation = 'POWER'
    ao_pow.inputs[1].default_value = 3.4
    nt.links.new(ao.outputs["AO"], ao_pow.inputs[0])

    grain_mix = nt.nodes.new("ShaderNodeMix")
    grain_mix.data_type = 'FLOAT'
    grain_mix.inputs["Factor"].default_value = 0.24
    nt.links.new(ao_pow.outputs["Value"], grain_mix.inputs["A"])
    nt.links.new(n_grain.outputs["Fac"], grain_mix.inputs["B"])

    col_ramp = nt.nodes.new("ShaderNodeValToRGB")
    col_ramp.color_ramp.interpolation = 'EASE'
    col_ramp.color_ramp.elements[0].position = 0.06
    col_ramp.color_ramp.elements[0].color = (0.010, 0.005, 0.003, 1.0)
    em = col_ramp.color_ramp.elements.new(0.42)
    em.color = (0.36, 0.20, 0.075, 1.0)
    col_ramp.color_ramp.elements[2].position = 0.85
    col_ramp.color_ramp.elements[2].color = (0.86, 0.56, 0.22, 1.0)
    nt.links.new(grain_mix.outputs["Result"], col_ramp.inputs["Fac"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.58
    bump.inputs["Distance"].default_value = 0.04
    nt.links.new(n_grain.outputs["Fac"], bump.inputs["Height"])

    nt.links.new(col_ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat

# ---------- 1. SKY BACKDROP PLANE ----------
def build_sky_backdrop_plane():
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 52.0, 20.0))
    sky = bpy.context.active_object
    sky.name = "RicksSkyBackdrop"
    sky.scale = (56.0, 99.5, 1.0)
    sky.rotation_euler = Euler((math.pi / 2 + 0.24, 0.0, 0.0), 'XYZ')

    mat = bpy.data.materials.new("SkyBackdropMat")
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(SKY_PNG)
    tex.image.colorspace_settings.name = 'sRGB'
    emis = nt.nodes.new("ShaderNodeEmission")
    emis.inputs["Strength"].default_value = 1.25
    nt.links.new(tex.outputs["Color"], emis.inputs["Color"])
    nt.links.new(emis.outputs["Emission"], out.inputs["Surface"])
    sky.data.materials.append(mat)

# ---------- 2. TERRAIN + WATER TABLE ----------
def build_terrain_and_water():
    bm = bmesh.new()
    nx, ny = 200, 180
    sx, sy = 46.0, 44.0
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
    mesh = bpy.data.meshes.new("CrateredMudV11")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("CrateredMudV11", mesh)
    bpy.context.collection.objects.link(obj)
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.materials.append(make_wet_stylized_mud_mat())

    bpy.ops.mesh.primitive_plane_add(size=44.0, location=(0.0, 5.0, WATER_Z))
    water = bpy.context.active_object
    water.name = "WaterTablePlane"
    water.data.materials.append(make_mirror_puddle_mat())

# ---------- 3. EXACT BRAIDED-BARK SCULPTED DEAD TREE MATCHING IMAGE 3! ----------
def build_exact_braided_dead_tree(x, y):
    z_base = mud_height(x, y)
    bm = bmesh.new()
    seg_r, seg_h = 260, 180
    H = 5.05
    rings = []
    for j in range(seg_h + 1):
        t = j / seg_h
        z = t * H
        # Flared grooved root base -> graceful trunk -> wide gnarled bulbous crown collar at t=0.78..1.0!
        r_base = 0.68 * (1 - t) + 0.42 * t
        if t < 0.16:
            k = 1 - t / 0.16
            r_base *= 1.0 + k * k * 0.36
        elif t > 0.74:
            k = (t - 0.74) / 0.26
            r_base *= 1.0 + math.sin(k * math.pi * 0.72) * 0.62
        lean_x = t * 0.24 + math.sin(t * 2.5) * 0.04
        ring = []
        for i in range(seg_r):
            ang = (i / seg_r) * math.tau
            ca, sa = math.cos(ang), math.sin(ang)

            # INTERLOCKING BRAIDED DIAMOND BARK RIBS (two counter-twisting waves -> exact weave of Image 3!)
            n1 = noise.noise(Vector((ca * 1.8 + 3.1, sa * 1.8 + 1.4, t * 2.8)))
            n2 = noise.noise(Vector((ca * 4.2 + 7.2, sa * 4.2 - 2.1, t * 6.0)))
            # Counter-twisting ribs create elongated diamond braids that split & merge organically!
            twist_a = ang * 13 + t * 5.5 + n1 * 4.2
            twist_b = ang * 13 - t * 5.2 - n1 * 3.6
            w1 = abs(math.sin(twist_a))
            w2 = abs(math.sin(twist_b))
            # Blend braid with base root flutes at bottom (straighter root ribs at bottom, braided mid-trunk!)
            root_flute = abs(math.sin(ang * 24 + n1 * 1.2))
            braid = max(w1 * 0.92, w2 * 0.88)
            mix_k = min(1.0, t / 0.18)
            combined = root_flute * (1.0 - mix_k) + braid * mix_k
            ridge = math.pow(combined, 0.58) - 0.54

            # Carve 2 exact recessed peeled-bark scars on front-right trunk (matching Image 3!)
            # Front-right faces camera at ang ~ -1.25 rad
            da = math.atan2(math.sin(ang + 1.15), math.cos(ang + 1.15))
            scar1 = math.exp(-((da / 0.20) ** 2 + ((t - 0.48) / 0.055) ** 2))
            scar2 = math.exp(-((da / 0.18) ** 2 + ((t - 0.72) / 0.038) ** 2))
            scar_mask = min(1.0, scar1 + scar2)

            amp = (0.165 + (0.06 * (1 - t / 0.16) if t < 0.16 else 0.0)) * (1.0 - scar_mask * 0.85)
            r = r_base + ridge * amp - scar_mask * 0.08 + n2 * 0.02

            ring.append(bm.verts.new((ca * r + lean_x, sa * r, z)))
        rings.append(ring)

    for j in range(seg_h):
        for i in range(seg_r):
            i2 = (i + 1) % seg_r
            bm.faces.new((rings[j][i], rings[j][i2], rings[j + 1][i2], rings[j + 1][i]))
    top_c = bm.verts.new((0.24, 0.0, H - 0.08))
    for i in range(seg_r):
        bm.faces.new((rings[-1][i], rings[-1][(i + 1) % seg_r], top_c))

    mesh = bpy.data.meshes.new("BraidedDeadTreeMesh")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("HeroDeadTree", mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (x, y, z_base - 0.20)
    obj.rotation_euler = Euler((0.02, 0.02, 0.16), 'XYZ')
    for p in obj.data.polygons:
        p.use_smooth = True
    bark_mat = make_braided_golden_bark_mat()
    obj.data.materials.append(bark_mat)

    # 5 Thick, Stubby, Outward-Forking Broken Branch Stubs emerging from the flared crown (exact silhouette of Image 3!)
    stubs = [
        ((-0.44, 0.05, 4.78), (0.05, -0.62, 0.15), 0.22, 0.11, 0.68),  # far-left outward stub
        ((-0.18, 0.12, 4.92), (-0.08, -0.26, 0.4), 0.25, 0.13, 0.92),  # upper-left tall stub
        ((0.14, 0.16, 4.95), (-0.12, 0.05, 0.7), 0.26, 0.14, 0.85),    # center-front stub
        ((0.46, 0.06, 4.90), (0.06, 0.24, 0.9), 0.23, 0.12, 0.88),     # upper-right stub
        ((0.72, -0.04, 4.72), (0.02, 0.56, 0.2), 0.20, 0.10, 0.74),    # far-right outward stub
    ]
    for idx, (loc, rot, rb, rt, ln) in enumerate(stubs):
        sbm = bmesh.new()
        sr, sh = 40, 24
        srings = []
        for jj in range(sh + 1):
            tt = jj / sh
            rr = rb * (1 - tt) + rt * tt
            sring = []
            for ii in range(sr):
                a = (ii / sr) * math.tau
                fl = abs(math.sin(a * 11 + tt * 2.5)) * 0.045
                sring.append(sbm.verts.new((math.cos(a) * (rr + fl), math.sin(a) * (rr + fl), tt * ln)))
            srings.append(sring)
        for jj in range(sh):
            for ii in range(sr):
                ii2 = (ii + 1) % sr
                sbm.faces.new((srings[jj][ii], srings[jj][ii2], srings[jj + 1][ii2], srings[jj + 1][ii]))
        tc = sbm.verts.new((0.0, 0.0, ln))
        for ii in range(sr):
            sbm.faces.new((srings[-1][ii], srings[-1][(ii + 1) % sr], tc))
        sm = bpy.data.meshes.new(f"CrownStub_{idx}")
        sbm.to_mesh(sm)
        sbm.free()
        so = bpy.data.objects.new(f"CrownStub_{idx}", sm)
        bpy.context.collection.objects.link(so)
        so.parent = obj
        so.location = loc
        so.rotation_euler = Euler(rot, 'XYZ')
        for p in so.data.polygons:
            p.use_smooth = True
        so.data.materials.append(bark_mat)

    # Serrated brown circular saw blade peeking behind crown
    saw_bm = bmesh.new()
    teeth = 40
    r_in, r_out = 0.56, 0.65
    vf, vb = [], []
    for k in range(teeth * 2):
        a = (k / (teeth * 2)) * math.tau
        rad = r_out if k % 2 == 0 else r_in
        vf.append(saw_bm.verts.new((math.cos(a) * rad, -0.03, math.sin(a) * rad)))
        vb.append(saw_bm.verts.new((math.cos(a) * rad, 0.03, math.sin(a) * rad)))
    saw_bm.faces.new(vf)
    saw_bm.faces.new(list(reversed(vb)))
    for k in range(teeth * 2):
        k2 = (k + 1) % (teeth * 2)
        saw_bm.faces.new((vf[k], vf[k2], vb[k2], vb[k]))
    saw_mesh = bpy.data.meshes.new("SawDisk")
    saw_bm.to_mesh(saw_mesh)
    saw_bm.free()
    saw_obj = bpy.data.objects.new("TopSawDisk", saw_mesh)
    bpy.context.collection.objects.link(saw_obj)
    saw_obj.parent = obj
    saw_obj.location = (0.52, 0.48, 5.72)
    saw_obj.rotation_euler = Euler((0.08, 0.0, 0.08), 'XYZ')
    saw_obj.data.materials.append(make_painted_matte_mat("SawMat", (0.42, 0.16, 0.07), (0.12, 0.04, 0.02)))
    return obj

# ---------- 4. 1-POINT PERSPECTIVE CONVERGING BATTLEFIELD (Depth Tunnel toward Vanishing Point!) ----------
def build_one_point_perspective_battlefield():
    dark_wood = make_painted_matte_mat("DarkStakeWood", (0.24, 0.13, 0.07), (0.05, 0.025, 0.018), 0.88, 0.50)
    wire_mat = make_painted_matte_mat("FineWire", (0.08, 0.07, 0.08), (0.02, 0.02, 0.02), 0.72, 0.35)
    crate_mat = make_painted_matte_mat("WarmAmmoCrate", (0.82, 0.46, 0.10), (0.20, 0.09, 0.03), 0.76, 0.50)
    barrel_mat = make_painted_matte_mat("WoodBarrel", (0.60, 0.33, 0.10), (0.16, 0.07, 0.03), 0.80, 0.48)
    brick_ruin = make_painted_matte_mat("BrickRuins", (0.48, 0.34, 0.28), (0.18, 0.13, 0.14), 0.90, 0.45)
    stone_ruin = make_painted_matte_mat("StoneRuins", (0.42, 0.36, 0.36), (0.16, 0.14, 0.16), 0.92, 0.45)
    slate_spire = make_painted_matte_mat("SlateSpire", (0.12, 0.14, 0.22), (0.04, 0.05, 0.08), 0.85, 0.40)
    wreck_mat = make_painted_matte_mat("CrashedPlaneTeal", (0.34, 0.48, 0.50), (0.12, 0.18, 0.20), 0.85, 0.35)
    clod_mat = make_painted_matte_mat("AshMudClods", (0.12, 0.125, 0.145), (0.04, 0.042, 0.05), 0.55, 0.50)
    mtn_mat = make_painted_matte_mat("DistantBlueRidge", (0.44, 0.50, 0.62), (0.32, 0.38, 0.50), 0.95, 0.10)

    rng = random.Random(1918)
    # 1-Point Vanishing Point right at the distant Gothic Church Spire!
    VP_X, VP_Y = 2.05, 30.0

    # Helper: build a receding perspective line of X-barricades from (x0, y0) -> (x1, y1)
    bm = bmesh.new()
    def add_receding_xfence(x0, y0, x1, y1, count, sc_start=0.88, sc_end=0.52):
        dx, dy = x1 - x0, y1 - y0
        line_yaw = math.atan2(dy, dx)
        for k in range(count):
            u = k / max(1, count - 1)
            px = x0 + dx * u
            py = y0 + dy * u
            pz = max(WATER_Z + 0.02, mud_height(px, py))
            sc = sc_start * (1 - u) + sc_end * u
            for tilt in (0.56, -0.56):
                r = bmesh.ops.create_cube(bm, size=1.0)
                rm = Euler((0.0, tilt, line_yaw + rng.uniform(-0.15, 0.15)), 'XYZ').to_matrix()
                for v in r['verts']:
                    p = Vector((v.co.x * 0.05 * sc, v.co.y * 0.05 * sc, v.co.z * 1.12 * sc))
                    v.co = (rm @ p) + Vector((px, py, pz + 0.40 * sc))
        # Receding horizontal rail wires along the diagonal perspective line!
        length = math.hypot(dx, dy)
        mx, my = (x0 + x1) * 0.5, (y0 + y1) * 0.5
        for hz in (0.20, 0.40, 0.58):
            r = bmesh.ops.create_cube(bm, size=1.0)
            rm = Euler((0.0, 0.0, line_yaw), 'XYZ').to_matrix()
            for v in r['verts']:
                p = Vector((v.co.x * length, v.co.y * 0.016, v.co.z * 0.016))
                v.co = (rm @ p) + Vector((mx, my, 0.05 + hz * 0.7))

    # RIGHT PERSPECTIVE CORRIDOR (converging diagonally from right-midground toward VP!)
    add_receding_xfence(5.2, 6.2, 2.5, 22.0, count=22, sc_start=0.95, sc_end=0.50)
    add_receding_xfence(6.8, 7.8, 3.6, 23.5, count=20, sc_start=0.90, sc_end=0.48)
    # LEFT PERSPECTIVE CORRIDOR (converging diagonally from left-midground toward VP!)
    add_receding_xfence(-5.5, 8.2, 0.6, 22.5, count=22, sc_start=0.86, sc_end=0.48)
    # Cross-connecting distant fence band near town edge
    add_receding_xfence(-4.5, 16.5, 5.5, 16.5, count=14, sc_start=0.62, sc_end=0.62)

    fmesh = bpy.data.meshes.new("PerspectiveXFence")
    bm.to_mesh(fmesh)
    bm.free()
    fobj = bpy.data.objects.new("PerspectiveXFence", fmesh)
    bpy.context.collection.objects.link(fobj)
    fobj.data.materials.append(dark_wood)

    # Receding coiled barbed wire along BOTH converging corridors!
    for idx, (x0, y0, x1, y1) in enumerate([(4.6, 6.8, 2.2, 21.5), (-4.6, 8.8, 0.5, 21.5)]):
        cd = bpy.data.curves.new(f"PerspCoil_{idx}", type='CURVE')
        cd.dimensions = '3D'
        cd.bevel_depth = 0.010
        cd.bevel_resolution = 2
        sp = cd.splines.new('POLY')
        steps = 220
        sp.points.add(steps)
        for i in range(steps + 1):
            u = i / steps
            wx = x0 + (x1 - x0) * u
            wy = y0 + (y1 - y0) * u
            ph = u * 180.0
            wz0 = max(WATER_Z + 0.05, mud_height(wx, wy)) + 0.24
            sp.points[i].co = (wx + math.cos(ph) * 0.16, wy, wz0 + math.sin(ph) * 0.16, 1.0)
        co = bpy.data.objects.new(f"PerspCoil_{idx}", cd)
        bpy.context.collection.objects.link(co)
        co.data.materials.append(wire_mat)

    # RIGHT RECEDING TELEGRAPH POLE LINE (delicate far scale — NOT oversized!)
    pole_line = [
        (5.6, 13.5, 1.95),
        (4.5, 18.0, 1.85),
        (3.6, 22.5, 1.75),
        (2.8, 27.0, 1.65),
    ]
    for px, py, ph in pole_line:
        for tilt in (-0.11, 0.11):
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.04, depth=ph, location=(px + tilt * 0.7, py, ph * 0.5))
            po = bpy.context.active_object
            po.rotation_euler = Euler((0.0, tilt, 0.0), 'XYZ')
            po.data.materials.append(wire_mat)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, py, ph - 0.12))
        cb = bpy.context.active_object
        cb.scale = (0.50, 0.05, 0.05)
        cb.data.materials.append(wire_mat)
    for idx in range(len(pole_line) - 1):
        xA, yA, hA = pole_line[idx]
        xB, yB, hB = pole_line[idx + 1]
        cd = bpy.data.curves.new(f"PerspWire_{idx}", type='CURVE')
        cd.dimensions = '3D'
        cd.bevel_depth = 0.010
        sp = cd.splines.new('POLY')
        sp.points.add(16)
        for k in range(17):
            u = k / 16.0
            sag = -0.32 * 4.0 * u * (1.0 - u)
            sp.points[k].co = (xA + u * (xB - xA), yA + u * (yB - yA), (hA * (1 - u) + hB * u) - 0.12 + sag, 1.0)
        co = bpy.data.objects.new(f"PerspWire_{idx}", cd)
        bpy.context.collection.objects.link(co)
        co.data.materials.append(wire_mat)

    # Planked golden-orange ammo crate, wooden barrel, crow on helmet-post & far-right trench shelter
    cx, cy = 1.05, 9.0
    cz = max(WATER_Z + 0.02, mud_height(cx, cy))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy, cz + 0.24))
    cr = bpy.context.active_object
    cr.scale = (0.62, 0.40, 0.44)
    cr.rotation_euler = Euler((0, 0, 0.18), 'XYZ')
    cr.data.materials.append(crate_mat)
    for bz in (-0.12, 0.0, 0.12):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy - 0.20, cz + 0.24 + bz))
        slat = bpy.context.active_object
        slat.scale = (0.63, 0.02, 0.02)
        slat.rotation_euler = Euler((0, 0, 0.18), 'XYZ')
        slat.data.materials.append(dark_wood)

    bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.18, depth=0.52,
                                        location=(-0.05, 11.2, max(WATER_Z, mud_height(-0.05, 11.2)) + 0.19))
    bar = bpy.context.active_object
    bar.rotation_euler = Euler((0.0, math.pi / 2, 0.22), 'XYZ')
    for p in bar.data.polygons:
        p.use_smooth = True
    bar.data.materials.append(barrel_mat)

    crow_x, crow_y = -0.38, 10.2
    cz_c = max(WATER_Z, mud_height(crow_x, crow_y))
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.035, depth=0.82, location=(crow_x, crow_y, cz_c + 0.41))
    bpy.context.active_object.data.materials.append(dark_wood)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.14, location=(crow_x, crow_y, cz_c + 0.80))
    ch = bpy.context.active_object
    ch.scale = (1.1, 1.1, 0.55)
    ch.data.materials.append(wreck_mat)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.095, location=(crow_x + 0.02, crow_y, cz_c + 0.94))
    crw = bpy.context.active_object
    crw.scale = (1.35, 0.9, 1.0)
    crw.data.materials.append(wire_mat)

    # Far-right wooden dugout shelter (close right edge, establishing strong foreground-right perspective anchor!)
    shx, shy = 4.65, 7.6
    shz = max(WATER_Z, mud_height(shx, shy))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(shx, shy, shz + 0.90))
    roof = bpy.context.active_object
    roof.scale = (1.55, 1.05, 0.14)
    roof.rotation_euler = Euler((0.12, -0.05, -0.22), 'XYZ')
    roof.data.materials.append(dark_wood)
    for px_off in (-0.62, 0.62):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(shx + px_off, shy - 0.35, shz + 0.44))
        leg = bpy.context.active_object
        leg.scale = (0.10, 0.10, 0.92)
        leg.data.materials.append(dark_wood)

    # Far-left crashed biplane & spoked wheel
    wx, wy = -5.6, 13.5
    wz = max(WATER_Z, mud_height(wx, wy)) + 0.25
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(wx, wy, wz))
    fus = bpy.context.active_object
    fus.scale = (1.7, 0.38, 0.42)
    fus.rotation_euler = Euler((0.0, -0.25, 0.32), 'XYZ')
    fus.data.materials.append(wreck_mat)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(wx + 0.18, wy, wz + 0.52))
    wing = bpy.context.active_object
    wing.scale = (0.24, 0.38, 1.40)
    wing.rotation_euler = Euler((0.1, 0.32, 0.15), 'XYZ')
    wing.data.materials.append(wreck_mat)

    # VANISHING-POINT DELICATE FAR RUINED TOWN (True distant miniature scale at Y = 34m + blue mountain ridge behind!)
    VP_X, VP_Y = 2.05, 34.0
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(VP_X, VP_Y, 0.65))
    tower = bpy.context.active_object
    tower.scale = (0.52, 0.52, 1.30)
    tower.data.materials.append(stone_ruin)
    for wx_o in (-0.11, 0.11):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(VP_X + wx_o, VP_Y - 0.27, 0.98))
        win = bpy.context.active_object
        win.scale = (0.08, 0.04, 0.26)
        win.data.materials.append(wire_mat)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.25, depth=1.75, location=(VP_X, VP_Y, 2.10))
    bpy.context.active_object.data.materials.append(slate_spire)

    # Slender factory smokestack left of church
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.075, depth=2.55, location=(VP_X - 1.05, VP_Y + 0.5, 1.25))
    bpy.context.active_object.data.materials.append(slate_spire)

    # Low pale blue-grey distant mountain ridge spanning behind the entire town horizon!
    mbm = bmesh.new()
    mpts = 28
    top_v, bot_v = [], []
    for i in range(mpts):
        u = i / (mpts - 1)
        mx = -26.0 + u * 52.0
        mh = 1.4 + math.sin(u * 9.0 + 0.5) * 0.55 + math.sin(u * 19.0) * 0.25
        bot_v.append(mbm.verts.new((mx, 44.0, -0.5)))
        top_v.append(mbm.verts.new((mx, 44.0, mh)))
    for i in range(mpts - 1):
        mbm.faces.new((bot_v[i], bot_v[i + 1], top_v[i + 1], top_v[i]))
    mmesh = bpy.data.meshes.new("DistantBlueRidge")
    mbm.to_mesh(mmesh)
    mbm.free()
    mobj = bpy.data.objects.new("DistantBlueRidge", mmesh)
    bpy.context.collection.objects.link(mobj)
    mobj.data.materials.append(mtn_mat)

    # Delicate distant bombed brick town ruins (smaller, jagged, realistic scale — NOT giant smooth blocks!)
    ruins_bm = bmesh.new()
    ruin_specs = [
        (7.8, 22.0, 1.3, 0.8, 1.35), (6.5, 25.0, 1.2, 0.8, 1.15), (5.3, 28.0, 1.1, 0.8, 0.95),
        (4.1, 31.0, 1.1, 0.7, 0.90), (3.1, 33.2, 1.0, 0.7, 0.85),
        (-6.2, 24.5, 1.3, 0.8, 1.05), (-4.0, 27.5, 1.2, 0.8, 0.95), (-2.0, 30.5, 1.1, 0.8, 0.88),
        (-0.2, 32.5, 1.1, 0.7, 0.92), (0.85, 33.8, 0.95, 0.7, 0.80),
    ]
    for rx, ry, sx, sy, sz in ruin_specs:
        r = bmesh.ops.create_cube(ruins_bm, size=1.0)
        for v in r['verts']:
            top_jit = rng.uniform(-0.18, 0.22) if v.co.z > 0 else 0.0
            v.co.x = v.co.x * sx + rx
            v.co.y = v.co.y * sy + ry
            v.co.z = (v.co.z + 0.5) * (sz + top_jit)
        if rng.random() > 0.30:
            r2 = bmesh.ops.create_cube(ruins_bm, size=1.0)
            cx_off = rng.uniform(-sx * 0.3, sx * 0.3)
            for v in r2['verts']:
                v.co.x = v.co.x * (sx * 0.32) + rx + cx_off
                v.co.y = v.co.y * (sy * 0.5) + ry
                v.co.z = (v.co.z + 0.5) * rng.uniform(0.3, 0.65) + sz * 0.88
    rmesh = bpy.data.meshes.new("PerspectiveTownRuins")
    ruins_bm.to_mesh(rmesh)
    ruins_bm.free()
    robj = bpy.data.objects.new("PerspectiveTownRuins", rmesh)
    bpy.context.collection.objects.link(robj)
    robj.data.materials.append(brick_ruin)

    # Scattered mud clods & tiny WW1 Observation Blimp
    clod_bm = bmesh.new()
    for _ in range(55):
        mx, my = rng.uniform(-5.5, 6.5), rng.uniform(3.0, 10.0)
        mz = mud_height(mx, my)
        if mz < WATER_Z + 0.02:
            continue
        r = bmesh.ops.create_icosphere(clod_bm, subdivisions=2, radius=rng.uniform(0.06, 0.16))
        for v in r['verts']:
            v.co.x = v.co.x * 1.45 + mx
            v.co.y = v.co.y * 1.2 + my
            v.co.z = v.co.z * 0.55 + mz
    cmesh = bpy.data.meshes.new("MudClods")
    clod_bm.to_mesh(cmesh)
    clod_bm.free()
    cobj = bpy.data.objects.new("MudClods", cmesh)
    bpy.context.collection.objects.link(cobj)
    for p in cobj.data.polygons:
        p.use_smooth = True
    cobj.data.materials.append(clod_mat)

    blimp_mat = make_painted_matte_mat("BlimpMat", (0.94, 0.84, 0.66), (0.36, 0.30, 0.26), 0.82, 0.35)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=16, radius=0.19, location=(0.08, 14.5, 3.65))
    bl = bpy.context.active_object
    bl.scale = (1.85, 0.62, 0.62)
    bl.rotation_euler = Euler((0.0, -0.10, 0.12), 'XYZ')
    for p in bl.data.polygons:
        p.use_smooth = True
    bl.data.materials.append(blimp_mat)

# ---------- 5. 2D RICKS-CLIPS BRITISH WW1 BRODIE SOLDIER (Warm Golden Rim Masked to Protect Black Ink Legs!) ----------
def build_soldier_card(x, y):
    z_base = mud_height(x, y)
    w, h = 1.68, 2.52
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(x, y, z_base + h * 0.44))
    card = bpy.context.active_object
    card.name = "HeroSoldierBrodie"
    card.scale = (w, h, 1.0)
    card.rotation_euler = Euler((math.pi / 2, 0.0, -0.06), 'XYZ')

    mat = bpy.data.materials.new("SoldierCardMatV11")
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(SOLDIER_PNG)
    tex.image.colorspace_settings.name = 'sRGB'

    # Warm golden-yellow left sunlight boost ONLY on non-black pixels (luma > 0.20) so black ink legs stay PURE DARK INK!
    uv_node = nt.nodes.new("ShaderNodeTexCoord")
    sep_uv = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(uv_node.outputs["UV"], sep_uv.inputs["Vector"])

    sun_rim = nt.nodes.new("ShaderNodeMapRange")
    sun_rim.clamp = True
    sun_rim.inputs["From Min"].default_value = 0.18
    sun_rim.inputs["From Max"].default_value = 0.60
    sun_rim.inputs["To Min"].default_value = 0.34
    sun_rim.inputs["To Max"].default_value = 0.0
    nt.links.new(sep_uv.outputs["X"], sun_rim.inputs["Value"])

    # Luminance mask protecting dark ink outlines & legs!
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(tex.outputs["Color"], bw.inputs["Color"])
    ink_mask = nt.nodes.new("ShaderNodeMapRange")
    ink_mask.clamp = True
    ink_mask.inputs["From Min"].default_value = 0.14
    ink_mask.inputs["From Max"].default_value = 0.30
    ink_mask.inputs["To Min"].default_value = 0.0
    ink_mask.inputs["To Max"].default_value = 1.0
    nt.links.new(bw.outputs["Val"], ink_mask.inputs["Value"])

    masked_rim = nt.nodes.new("ShaderNodeMath")
    masked_rim.operation = 'MULTIPLY'
    nt.links.new(sun_rim.outputs["Result"], masked_rim.inputs[0])
    nt.links.new(ink_mask.outputs["Result"], masked_rim.inputs[1])

    warm_tint = nt.nodes.new("ShaderNodeMix")
    warm_tint.data_type = 'RGBA'
    warm_tint.blend_type = 'ADD'
    nt.links.new(masked_rim.outputs["Value"], warm_tint.inputs["Factor"])
    nt.links.new(tex.outputs["Color"], warm_tint.inputs["A"])
    warm_tint.inputs["B"].default_value = (1.0, 0.72, 0.20, 1.0)  # rich golden-yellow sunbeam!

    emis = nt.nodes.new("ShaderNodeEmission")
    emis.inputs["Strength"].default_value = 1.18
    nt.links.new(warm_tint.outputs["Result"], emis.inputs["Color"])

    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
    nt.links.new(transp.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emis.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    card.data.materials.append(mat)
    return card

# ---------- 6. RICH GOLDEN-YELLOW SUNLIGHT + 22MM WIDE POV ----------
def build_lights_and_camera():
    # Deep saturated GOLDEN-YELLOW sunlight (NOT white!) raking from left!
    sun_data = bpy.data.lights.new("GoldenSunKey", type='SUN')
    sun_data.energy = 7.4
    sun_data.color = (1.0, 0.68, 0.22)  # rich saturated golden-yellow sun!
    sun_data.angle = math.radians(2.0)
    sun = bpy.data.objects.new("GoldenSunKey", sun_data)
    bpy.context.collection.objects.link(sun)
    sun.rotation_euler = Euler((math.radians(66), math.radians(-10), math.radians(-80)), 'XYZ')

    # Focused warm golden-amber beam spotlight bathing left edge of tree & clay mud
    spot_data = bpy.data.lights.new("GoldenBeamSpot", type='SPOT')
    spot_data.energy = 5200.0
    spot_data.color = (1.0, 0.66, 0.18)
    spot_data.spot_size = math.radians(52)
    spot_data.spot_blend = 0.55
    spot = bpy.data.objects.new("GoldenBeamSpot", spot_data)
    bpy.context.collection.objects.link(spot)
    spot.location = (-6.8, -1.8, 4.4)
    spot.rotation_euler = (Vector((0.2, 1.0, 1.6)) - spot.location).to_track_quat('-Z', 'Y').to_euler()

    # Cool blue-violet sky bounce from right (enhances golden-vs-blue contrast!)
    fill_data = bpy.data.lights.new("SkyFill", type='SUN')
    fill_data.energy = 0.85
    fill_data.color = (0.36, 0.54, 1.0)
    fill_data.use_shadow = False
    fill = bpy.data.objects.new("SkyFill", fill_data)
    bpy.context.collection.objects.link(fill)
    fill.rotation_euler = Euler((math.radians(52), 0.0, math.radians(115)), 'XYZ')

    cd = bpy.data.cameras.new("CamWidePOV")
    cd.lens = 22.0
    cd.sensor_fit = 'VERTICAL'
    cd.sensor_height = 36.0
    cd.clip_end = 250.0
    cd.dof.use_dof = True
    cd.dof.focus_distance = 5.4
    cd.dof.aperture_fstop = 11.0

    cam = bpy.data.objects.new("CamWidePOV", cd)
    bpy.context.collection.objects.link(cam)
    cam.location = (0.14, -4.15, 0.84)
    direction = Vector((0.08, 3.5, 2.48)) - cam.location
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = cam

def main():
    clear_scene()
    setup_render(1080, 1920)
    build_sky_backdrop_plane()
    build_terrain_and_water()
    build_exact_braided_dead_tree(x=-0.92, y=0.85)
    build_one_point_perspective_battlefield()
    build_soldier_card(x=1.35, y=1.05)
    build_lights_and_camera()

    os.makedirs(os.path.dirname(OUT_RAW), exist_ok=True)
    bpy.ops.render.render(write_still=True)
    print("BLENDER_V11_CLOSE_OK:", OUT_RAW)

if __name__ == "__main__":
    main()

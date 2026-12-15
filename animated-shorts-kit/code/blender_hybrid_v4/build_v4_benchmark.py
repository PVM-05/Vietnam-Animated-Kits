r"""Build & Render 3 Native 1080x1920 Hybrid 3D (V4) Benchmark Shots in Blender 5.3 EEVEE.
Proves the massive visual leap from V3 (flat 2D cards + straight stick limbs) to V4 (Ricks Clips
true Hybrid 3D: 3D spherical head + 3D bean torso + 3D glossy sculpted helmets + 3D curved Bezier
rubber-hose limbs + Inverted-Hull warm plum-espresso ink + pinched-corner pillow sandbags +
Split-Complementary warm sunlight & vivid indigo-blue shadows + luminous painterly skies).

Outputs:
  e:\Animation\animated-shorts-kit\code\out\v4_benchmark\v4_bench_01_chop.jpg
  e:\Animation\animated-shorts-kit\code\out\v4_benchmark\v4_bench_02_binos.jpg
  e:\Animation\animated-shorts-kit\code\out\v4_benchmark\v4_bench_03_finale.jpg
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler

V4_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4"
V2_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact"
OUT_DIR = r"e:\Animation\animated-shorts-kit\code\out\v4_benchmark"
TEX_DIR = os.path.join(V4_DIR, "textures")

for p in (V4_DIR, V2_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

os.makedirs(OUT_DIR, exist_ok=True)

import v4_hybrid_rig as rig
import v2_assets as a


# ==================== SHARED SCENE & SHADER HELPERS ====================

def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE'
    sc.eevee.taa_render_samples = 32
    sc.eevee.use_shadows = True
    sc.eevee.shadow_resolution_scale = 1.0
    sc.eevee.shadow_ray_count = 2
    sc.eevee.shadow_step_count = 8
    # Enable Blender 5.3 EEVEE Raytracing & Fast GI for deep grounded contact shadows & rich bounce!
    sc.eevee.use_raytracing = True
    sc.eevee.use_fast_gi = True
    sc.eevee.fast_gi_distance = 1.4
    sc.render.resolution_x = 1080
    sc.render.resolution_y = 1920
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'JPEG'
    sc.render.image_settings.quality = 95

    # WinkLore-proven Khronos PBR Neutral tone mapping -> pure L* 98 white faces, electric cobalt sky,
    # saturated golden sunlight AND deep crisp shadows (ZERO AgX grey washout!)
    for vt in ('Khronos PBR Neutral', 'Standard'):
        try:
            sc.view_settings.view_transform = vt
            break
        except Exception:
            pass
    sc.view_settings.look = 'None'
    sc.view_settings.exposure = 0.0
    sc.view_settings.gamma = 1.0
    return sc


def set_world_color(col_rgb, strength=0.65):
    w = bpy.data.worlds.new("V4_World")
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (*col_rgb, 1.0)
    bg.inputs["Strength"].default_value = strength
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    return w


def add_sun(name, rot_deg, energy, col_rgb, angle_deg=2.4, cast_shadow=True):
    ld = bpy.data.lights.new(name, 'SUN')
    ld.energy = energy
    ld.color = col_rgb
    ld.angle = math.radians(angle_deg)
    ld.use_shadow = cast_shadow
    lo = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(lo)
    lo.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')
    return lo


def make_sky_backdrop(name, tex_file, loc, width=110.0, height=62.0, strength=1.02, z_shift=0.0):
    """Luminous unlit painterly sky plane behind the horizon (zero cast shadow, vivid Ricks sky!)."""
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(loc[0], loc[1], loc[2] + z_shift))
    p = bpy.context.active_object
    p.name = name
    p.scale = (width, height, 1.0)
    p.rotation_euler = Euler((math.pi / 2, 0.0, 0.0), 'XYZ')
    p.visible_shadow = False

    m = bpy.data.materials.new(f"Mat_{name}")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = strength
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(TEX_DIR, tex_file), check_existing=True)
    tex.extension = 'EXTEND'
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    p.data.materials.append(m)
    return p


def make_camera(name, loc, target, lens=34.0, roll_deg=0.0):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_start = 0.05
    cd.clip_end = 350.0
    co = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(co)
    co.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    co.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    if abs(roll_deg) > 1e-4:
        co.rotation_euler.rotate_axis('Z', math.radians(roll_deg))
    bpy.context.scene.camera = co
    return co


def make_burlap_sandbag_mat(name="V4_BurlapBag", col_lit=(0.86, 0.75, 0.50), col_ao=(0.46, 0.39, 0.28)):
    """Woven matte burlap pillow sandbag shader that pops bright warm gold in sun and cool slate-indigo in shade!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.90
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.12

    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 18.0
    n.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = 0.45
    ao_r = nt.nodes.new("ShaderNodeValToRGB")
    ao_r.color_ramp.elements[0].position = 0.18
    ao_r.color_ramp.elements[1].position = 0.88
    nt.links.new(ao.outputs["AO"], ao_r.inputs["Fac"])

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (*col_ao, 1.0)
    mix.inputs["B"].default_value = (*col_lit, 1.0)
    nt.links.new(ao_r.outputs["Color"], mix.inputs["Factor"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.18
    nt.links.new(n.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_high_relief_bark_mat(name="V4_HighReliefBark", col_ridge=(0.56, 0.39, 0.21), col_crack=(0.045, 0.028, 0.022)):
    """Pure vertical braided wood-grain & AO shader (ZERO spotted Voronoi!) designed to pair with
    144-segment sculpted 3D vertical bark flutes under raking golden directional sunlight!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.88
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.18

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    # Strongly stretched vertically so grain lines run CONTINUOUSLY up the trunk (ZERO pebble spots!)
    mp.inputs["Scale"].default_value = (18.0, 18.0, 0.55)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    n_grain = nt.nodes.new("ShaderNodeTexNoise")
    n_grain.inputs["Scale"].default_value = 2.8
    n_grain.inputs["Detail"].default_value = 8.0
    n_grain.inputs["Roughness"].default_value = 0.65
    nt.links.new(mp.outputs["Vector"], n_grain.inputs["Vector"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 16
    ao.inputs["Distance"].default_value = 0.28
    ao_r = nt.nodes.new("ShaderNodeValToRGB")
    ao_r.color_ramp.elements[0].position = 0.32
    ao_r.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    ao_r.color_ramp.elements[1].position = 0.86
    ao_r.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(ao.outputs["AO"], ao_r.inputs["Fac"])

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (*col_crack, 1.0)
    mix.inputs["B"].default_value = (*col_ridge, 1.0)
    nt.links.new(ao_r.outputs["Color"], mix.inputs["Factor"])

    # Subtle vertical wood-fiber variation on top of crisp 3D sculpted flutes
    mix_g = nt.nodes.new("ShaderNodeMix")
    mix_g.data_type = 'RGBA'
    mix_g.blend_type = 'MULTIPLY'
    mix_g.inputs["Factor"].default_value = 0.30
    nt.links.new(mix.outputs["Result"], mix_g.inputs["A"])
    nt.links.new(n_grain.outputs["Fac"], mix_g.inputs["B"])

    b = nt.nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = 0.55
    nt.links.new(n_grain.outputs["Fac"], b.inputs["Height"])
    nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(mix_g.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_v4_braided_tree(name, bark_mat, loc=(0, 0, 0), height=4.70, v_notch=True):
    """REAL 144-segment x 92-ring high-relief sculpted 3D braided bark tree trunk!
    Sharp vertical braided ridges + deep narrow shadow valleys + flared roots + clean diagonal V-notch!"""
    bm = bmesh.new()
    segs_a, segs_z = 144, 92
    verts = []
    for iz in range(segs_z + 1):
        v = iz / segs_z
        z = v * height
        t = z / height
        r_base = 0.52 - 0.10 * t
        if t < 0.16:
            r_base += 0.34 * ((1.0 - t / 0.16) ** 1.80)
        elif t > 0.78:
            r_base += 0.24 * (((t - 0.78) / 0.22) ** 1.45)

        row = []
        for ia in range(segs_a):
            th = ia / segs_a * math.tau
            # Crisp sharp-ridged braided vertical bark flutes (abs(sin) creates narrow deep V-grooves & wide golden crests!)
            twist1 = th * 18.0 + math.sin(t * 7.2 + th * 2.0) * 1.65
            twist2 = th * 34.0 - math.sin(t * 9.5 - th * 3.0) * 1.15
            flute1 = 0.068 * (1.0 - abs(math.sin(twist1))) ** 0.75
            flute2 = 0.036 * (1.0 - abs(math.sin(twist2))) ** 0.85
            root_flute = (0.085 * (1.0 - abs(math.sin(th * 11.0)))) * max(0.0, 1.0 - t * 4.5)
            r = r_base + flute1 + flute2 + root_flute

            # Deep diagonal V-notch chop cavity on right side (near th=0, z ~ 0.76..1.24)
            if v_notch and 0.74 < z < 1.26 and abs(math.atan2(math.sin(th), math.cos(th))) < 1.25:
                ang_f = max(0.0, math.cos(th * 1.1))
                cut_f = max(0.0, (z - 0.74) / 0.22) if z < 0.96 else max(0.0, (1.26 - z) / 0.30)
                r -= 0.44 * ang_f * cut_f

            z_cur = z
            if v > 0.91:
                jag = (v - 0.91) / 0.09
                z_cur += jag * (0.24 * abs(math.sin(th * 5.0 + 0.6)) + 0.14 * math.sin(th * 11.0))
            row.append(bm.verts.new((r * math.cos(th), r * math.sin(th), z_cur)))
        verts.append(row)

    for iz in range(segs_z):
        for ia in range(segs_a):
            ia2 = (ia + 1) % segs_a
            bm.faces.new((verts[iz][ia], verts[iz][ia2], verts[iz + 1][ia2], verts[iz + 1][ia]))
    bm.faces.new(verts[-1])
    bm.faces.new(list(reversed(verts[0])))

    # 7 tapered splintered branch stubs crowning top of trunk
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
        res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=10, radius1=r1, radius2=r2, depth=h)
        for v in res['verts']:
            v.co = (rm @ v.co) + Vector((sx, sy, height + h * 0.26))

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


def make_v4_wet_mud_mat(name="V4_WetTerracottaMud", fg_col=(0.34, 0.13, 0.05), bg_col=(0.11, 0.11, 0.14)):
    """Glossy-wet sculpted terracotta battlefield mud catching golden grazing sheen & sky reflections!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.48
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.24
        bsdf.inputs["Coat Roughness"].default_value = 0.28

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom.outputs["Position"], sep.inputs["Vector"])

    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 2.0
    mr.inputs["From Max"].default_value = 7.8
    mr.clamp = True
    nt.links.new(sep.outputs["Y"], mr.inputs["Value"])

    mix1 = nt.nodes.new("ShaderNodeMix")
    mix1.data_type = 'RGBA'
    mix1.inputs["A"].default_value = (*fg_col, 1.0)
    mix1.inputs["B"].default_value = (*bg_col, 1.0)
    nt.links.new(mr.outputs["Result"], mix1.inputs["Factor"])

    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 2.2
    n.inputs["Detail"].default_value = 6.0
    nt.links.new(geom.outputs["Position"], n.inputs["Vector"])

    # Modulate roughness between wet glossy patches (0.34) and damp clay (0.62)
    r_mr = nt.nodes.new("ShaderNodeMapRange")
    r_mr.inputs["From Min"].default_value = 0.25
    r_mr.inputs["From Max"].default_value = 0.75
    r_mr.inputs["To Min"].default_value = 0.34
    r_mr.inputs["To Max"].default_value = 0.62
    r_mr.clamp = True
    nt.links.new(n.outputs["Fac"], r_mr.inputs["Value"])
    nt.links.new(r_mr.outputs["Result"], bsdf.inputs["Roughness"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 12
    ao.inputs["Distance"].default_value = 1.4
    mix_ao = nt.nodes.new("ShaderNodeMix")
    mix_ao.data_type = 'RGBA'
    mix_ao.blend_type = 'MULTIPLY'
    mix_ao.inputs["Factor"].default_value = 0.65
    nt.links.new(mix1.outputs["Result"], mix_ao.inputs["A"])
    nt.links.new(ao.outputs["AO"], mix_ao.inputs["B"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.16
    nt.links.new(n.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(mix_ao.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_cartoon_steam_puff(name, loc, scale=1.0):
    """Fluffy matte white cartoon cloud puff for General's angry ears (act6_finale_f1985.png!)."""
    bm = bmesh.new()
    lobes = [
        ((0.0, 0.0, 0.0), 0.14),
        ((-0.11, 0.01, -0.02), 0.10),
        ((0.11, 0.01, -0.01), 0.105),
        ((0.03, -0.02, 0.07), 0.095),
        ((-0.05, -0.01, 0.06), 0.085),
    ]
    for c, rad in lobes:
        r = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=rad)
        for v in r['verts']:
            v.co = Vector((v.co.x * 1.15 + c[0], v.co.y * 0.72 + c[1], v.co.z * 0.85 + c[2]))
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.scale = (scale, scale, scale)
    obj.visible_shadow = False
    for p in obj.data.polygons:
        p.use_smooth = True

    mat_name = "V4_EarSteamWhite"
    if mat_name not in bpy.data.materials:
        m = bpy.data.materials.new(mat_name)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
        bsdf.inputs["Base Color"].default_value = (0.96, 0.96, 0.98, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.95
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (0.96, 0.96, 0.98, 1.0)
            bsdf.inputs["Emission Strength"].default_value = 0.38
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    obj.data.materials.append(bpy.data.materials[mat_name])
    return obj


def make_4pt_star_glint(name, loc, size=0.65):
    """Crisp 4-point glowing white-gold sniper lens glint star (act6_finale_f1985.png!)."""
    glint_m = a.make_emis_mat("V4_StarGlint", (1.0, 0.98, 0.84), strength=9.5)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    # Core hot bright dot
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=size * 0.14, location=(0, 0, 0))
    c = bpy.context.active_object
    c.parent = root
    c.visible_shadow = False
    c.data.materials.append(glint_m)
    # 4 crisp tapered starburst rays (horizontal + vertical + subtle diagonals)
    for ang, ln, rad in [(0.0, size * 1.85, size * 0.045),
                         (math.pi / 2, size * 1.65, size * 0.042),
                         (math.pi / 4, size * 0.95, size * 0.026),
                         (-math.pi / 4, size * 0.95, size * 0.026)]:
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=rad, radius2=0.002, depth=ln * 0.5, location=(0, 0, 0))
        sp1 = bpy.context.active_object
        sp1.parent = root
        sp1.visible_shadow = False
        sp1.rotation_euler = Euler((0, ang, 0), 'XYZ')
        sp1.location = (math.sin(ang) * ln * 0.25, 0, math.cos(ang) * ln * 0.25)
        sp1.data.materials.append(glint_m)

        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=rad, radius2=0.002, depth=ln * 0.5, location=(0, 0, 0))
        sp2 = bpy.context.active_object
        sp2.parent = root
        sp2.visible_shadow = False
        sp2.rotation_euler = Euler((0, ang + math.pi, 0), 'XYZ')
        sp2.location = (-math.sin(ang) * ln * 0.25, 0, -math.cos(ang) * ln * 0.25)
        sp2.data.materials.append(glint_m)
    return root


def make_splintered_bg_tree(name, loc, height=4.4, radius=0.22, lean_y=0.0, bark_mat=None, pale_mat=None):
    """Jagged WW1 artillery-shattered dead tree with pale splintered crown spikes (act4_sunrise_binos!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0.0, lean_y, 0.0), 'XYZ')
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=radius * 1.25, radius2=radius * 0.72,
                                    depth=height, location=(0, 0, height * 0.5))
    tr = bpy.context.active_object
    tr.parent = root
    for p in tr.data.polygons:
        p.use_smooth = True
    tr.data.materials.append(bark_mat)
    # 5 sharp pale-wood artillery splinters shooting up from shattered crown!
    rng = random.Random(hash(name) & 0xFFFF)
    for k in range(5):
        ang = k / 5.0 * math.tau + rng.uniform(-0.2, 0.2)
        ox = radius * 0.45 * math.cos(ang)
        oy = radius * 0.45 * math.sin(ang)
        sh = rng.uniform(0.45, 0.95)
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=radius * 0.24, radius2=0.01,
                                        depth=sh, location=(ox, oy, height + sh * 0.35))
        sp = bpy.context.active_object
        sp.parent = root
        sp.rotation_euler = Euler((rng.uniform(-0.18, 0.18), rng.uniform(-0.18, 0.18), ang), 'XYZ')
        sp.data.materials.append(pale_mat)
    # 2 broken diagonal branch stubs
    for sx, sz, tilt in [(-0.26, height * 0.70, 0.65), (0.28, height * 0.62, -0.58)]:
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=radius * 0.32, radius2=0.025,
                                        depth=0.95, location=(sx, 0, sz))
        br = bpy.context.active_object
        br.parent = root
        br.rotation_euler = Euler((0, tilt, 0), 'XYZ')
        br.data.materials.append(bark_mat)
    return root


# ==================== BENCHMARK 1: CHOPPING DEAD TREE (ACT 1) ====================

def render_bench_01_chop():
    sc = reset_scene()
    # TRUE 6:1 Cinema Split-Complementary Day Lighting: deep indigo ambient + blazing low raking golden key!
    set_world_color((0.08, 0.14, 0.38), strength=0.24)
    add_sun("SunKeyDay", rot_deg=(64, 16, -62), energy=6.4, col_rgb=(1.0, 0.80, 0.46), angle_deg=1.4, cast_shadow=True)
    add_sun("SunFillIndigo", rot_deg=(42, -18, 128), energy=0.28, col_rgb=(0.24, 0.40, 0.96), cast_shadow=False)
    add_sun("SunRimWarm", rot_deg=(58, 8, 145), energy=1.35, col_rgb=(1.0, 0.62, 0.30), cast_shadow=False)

    # Crisp high-contrast painterly cobalt-and-cream sky (clean 1.05 under Neutral tone map!)
    make_sky_backdrop("SkyDay", "v4_sky_day.png", loc=(0.0, 56.0, 17.5), width=130.0, height=96.0, strength=1.08)

    # Shared V4.5 cinema materials
    bark_mat = make_high_relief_bark_mat()
    mud_mat = make_v4_wet_mud_mat()
    water_mat = a.make_water_mat()
    dark_wood = a.make_matte_mat("V4_DarkWood", (0.24, 0.16, 0.11), (0.09, 0.06, 0.04))
    pine_wood = a.make_matte_mat("V4_PineWood", (0.86, 0.65, 0.34), (0.42, 0.28, 0.13))
    crate_mat = a.make_matte_mat("V4_CrateWood", (0.76, 0.48, 0.18), (0.34, 0.20, 0.07))
    bag_mat = make_burlap_sandbag_mat()
    steel_mat = a.make_metal_mat("V4_Steel", (0.24, 0.28, 0.34), 0.72, 0.32)
    smoke_mat = a.make_smoke_mat("V4_SmokePlume", (0.78, 0.74, 0.76))
    ember_mat = a.make_emis_mat("V4_Ember", (1.0, 0.45, 0.12), 4.0)

    # 1. Smooth Sculpted 4-Zone Terracotta Battlefield Terrain + Crater Puddles
    bm = bmesh.new()
    nx, ny = 76, 86
    grid = []
    for iy in range(ny + 1):
        y = -8.0 + iy * (42.0 / ny)
        row = []
        for ix in range(nx + 1):
            x = -15.0 + ix * (30.0 / nx)
            row.append(bm.verts.new((x, y, a.mud_height(x, y))))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    tm = bpy.data.meshes.new("V4_MudTerrainMesh")
    bm.to_mesh(tm)
    bm.free()
    to = bpy.data.objects.new("V4_MudTerrain", tm)
    bpy.context.collection.objects.link(to)
    for p in to.data.polygons:
        p.use_smooth = True
    to.data.materials.append(mud_mat)

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 4.5, a.WATER_Z))
    wp = bpy.context.active_object
    wp.scale = (24.0, 22.0, 1.0)
    wp.data.materials.append(water_mat)

    # Rich WW1 battlefield props (biplane tail, crow on helmet post, barrels, crates, X-barricades, bombed town, smoke, tiny blimp!)
    a.make_battlefield_props(bark_mat, dark_wood, pine_wood, crate_mat, bag_mat, steel_mat, smoke_mat, ember_mat)
    # Reposition TownSmoke_Main neatly between tree & soldier (NOT sitting behind soldier's head!)
    if "TownSmoke_Main" in bpy.data.objects:
        sm_o = bpy.data.objects["TownSmoke_Main"]
        sm_o.location = (0.75, 34.0, 0.2)
        sm_o.scale = (0.62, 0.62, 0.85)
    if "TownSmoke_Right" in bpy.data.objects:
        bpy.data.objects["TownSmoke_Right"].location = (9.5, 32.0, 0.2)
    # Hide night duckboard & cutaway foreground bags (used only in night/cutaway shots, not Act 1!)
    for hide_nm in ("NightDuckboard", "CutawayFGBags"):
        if hide_nm in bpy.data.objects:
            bpy.data.objects[hide_nm].location = (0.0, 0.0, -40.0)

    # 2. Hero REAL 144-Segment 3D Braided Sculpted Dead Tree with DEEP V-NOTCH CHOP CUT!
    tree_loc = (-0.82, 0.85, a.mud_height(-0.82, 0.85) - 0.06)
    make_v4_braided_tree("V4_HeroTree", bark_mat, loc=tree_loc, height=4.70, v_notch=True)

    # Freshly-cut pale inner wood cross-section visible right inside the diagonal V-notch!
    pale_cut_mat = a.make_matte_mat("V4_FreshCutWood", (0.78, 0.64, 0.44), (0.38, 0.28, 0.18), rough=0.82)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.48, depth=0.04,
                                        location=(tree_loc[0] + 0.06, tree_loc[1] - 0.06, tree_loc[2] + 0.86))
    cut_bot = bpy.context.active_object
    cut_bot.scale = (1.15, 0.85, 1.0)
    cut_bot.data.materials.append(pale_cut_mat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.46, depth=0.04,
                                        location=(tree_loc[0] + 0.04, tree_loc[1] - 0.06, tree_loc[2] + 1.06))
    cut_top = bpy.context.active_object
    cut_top.rotation_euler = Euler((0.0, -0.34, 0.0), 'XYZ')
    cut_top.scale = (1.10, 0.85, 1.0)
    cut_top.data.materials.append(pale_cut_mat)

    # 3. HYBRID 3D BRITISH BRODIE SOLDIER CHOPPING WITH FULL BODY WEIGHT & CURVED BEZIER LIMBS!
    sx, sy = 1.12, 0.56
    sz = a.mud_height(sx, sy)
    # Bracing wide stance curved legs + both curved arms reaching smoothly forward-left to grip long axe handle!
    ch = rig.build_hybrid_character(
        "BritishChopper",
        loc=(sx, sy, sz),
        uniform_png="uni_british.png",
        face_png="face_angry.png",
        helmet_style="brodie",
        scale=1.02,
        hip_lean_y=-0.16,
        head_tilt_y=-0.06,
        helmet_tilt_y=-0.12,
        gaze_yaw=-0.16,  # Eyes & gritted teeth look slightly LEFT right at the tree cut!
        rim_col=(1.0, 0.72, 0.34),
        sun_dir=(-0.78, -0.38, 0.50),
        arm_l_pts=((-0.18, -0.05, 0.50), (-0.30, -0.14, 0.44), (-0.36, -0.18, 0.44)),
        arm_r_pts=((0.16, -0.06, 0.50), (-0.02, -0.16, 0.47), (-0.18, -0.18, 0.47)),
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.28, -0.02, -0.30), (-0.28, 0.0, -0.74), (-0.39, -0.02, -0.74)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.30, -0.02, -0.32), (0.50, 0.0, -0.74), (0.61, -0.02, -0.74)),
    )

    # Real 3D Long-Handled Woodcutter Axe held in BOTH curved Bezier hands -> blade EMBEDDED IN THE TREE V-NOTCH!
    axe_root = bpy.data.objects.new("V4_HeroAxe3D", None)
    bpy.context.collection.objects.link(axe_root)
    axe_root.parent = ch["hip"]
    axe_root.location = (-0.20, -0.19, 0.47)
    axe_root.rotation_euler = Euler((0.0, -0.22, -0.12), 'XYZ')
    # Smooth bright golden-pine axe handle extending LEFT straight into the V-notch
    axe_wood = a.make_matte_mat("V4_AxeGoldPine", (0.94, 0.70, 0.28), (0.58, 0.38, 0.14), rough=0.72)
    for nd in axe_wood.node_tree.nodes:
        if nd.type == 'BSDF_PRINCIPLED' and "Emission Color" in nd.inputs:
            nd.inputs["Emission Color"].default_value = (0.94, 0.70, 0.28, 1.0)
            nd.inputs["Emission Strength"].default_value = 0.22
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.038, depth=1.64, location=(-0.74, 0, 0))
    hdl = bpy.context.active_object
    hdl.parent = axe_root
    hdl.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
    for p in hdl.data.polygons:
        p.use_smooth = True
    hdl.data.materials.append(axe_wood)
    rig.add_solidify_ink(hdl, thickness=0.008)
    # Chunky dark forged-steel axe head embedded deep into the bark V-notch!
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-1.48, 0, -0.08))
    bld = bpy.context.active_object
    bld.parent = axe_root
    bld.scale = (0.28, 0.08, 0.36)
    bld.data.materials.append(steel_mat)
    rig.add_solidify_ink(bld, thickness=0.010)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.14, radius2=0.01, depth=0.16, location=(-1.48, 0, -0.28))
    edg = bpy.context.active_object
    edg.parent = axe_root
    edg.rotation_euler = Euler((math.pi, 0, math.pi / 4), 'XYZ')
    edg.scale = (1.1, 0.25, 1.0)
    edg.data.materials.append(a.make_metal_mat("V4_AxeEdge", (0.85, 0.88, 0.94), 0.90, 0.20))

    # Flying 3D square wood chips bursting right out of the V-notch impact!
    rng = random.Random(1916)
    chip_dark = a.make_matte_mat("V4_ChipBark", (0.22, 0.14, 0.08), (0.08, 0.05, 0.03))
    for ci in range(14):
        cx = tree_loc[0] + 0.42 + rng.uniform(0.0, 0.85)
        cy = tree_loc[1] - 0.18 + rng.uniform(-0.18, 0.18)
        cz = tree_loc[2] + 0.85 + rng.uniform(-0.12, 0.72)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(cx, cy, cz))
        cp = bpy.context.active_object
        cp.scale = (rng.uniform(0.06, 0.14), rng.uniform(0.03, 0.07), rng.uniform(0.05, 0.12))
        cp.rotation_euler = Euler((rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), 'XYZ')
        cp.data.materials.append(pale_cut_mat if ci % 2 == 0 else chip_dark)

    # Subtle translucent soft curved chop-arc smear trailing behind the axe swing (NO hard neon lines!)
    smear_m = bpy.data.materials.new("V4_ChopArcSoft")
    smear_m.use_nodes = True
    snt = smear_m.node_tree
    snt.nodes.clear()
    sout = snt.nodes.new("ShaderNodeOutputMaterial")
    sbsdf = snt.nodes.new("ShaderNodeBsdfPrincipled")
    sbsdf.inputs["Base Color"].default_value = (1.0, 0.99, 0.97, 1.0)
    sbsdf.inputs["Alpha"].default_value = 0.34
    if "Emission Color" in sbsdf.inputs:
        sbsdf.inputs["Emission Color"].default_value = (1.0, 0.99, 0.97, 1.0)
        sbsdf.inputs["Emission Strength"].default_value = 0.65
    snt.links.new(sbsdf.outputs["BSDF"], sout.inputs["Surface"])
    for si, (off_z, thick) in enumerate([(0.0, 0.016), (0.07, 0.009)]):
        cd = bpy.data.curves.new(f"ChopArc_{si}", 'CURVE')
        cd.dimensions = '3D'
        cd.bevel_depth = thick
        sp = cd.splines.new('NURBS')
        arc_pts = [
            Vector((tree_loc[0] + 0.45, tree_loc[1] - 0.25, tree_loc[2] + 1.05 + off_z)),
            Vector((tree_loc[0] + 0.92, tree_loc[1] - 0.22, tree_loc[2] + 1.56 + off_z)),
            Vector((tree_loc[0] + 1.12, tree_loc[1] - 0.18, tree_loc[2] + 2.02 + off_z)),
        ]
        sp.points.add(len(arc_pts) - 1)
        for idx, pt in enumerate(arc_pts):
            sp.points[idx].co = (pt.x, pt.y, pt.z, 1.0)
        sp.use_endpoint_u = True
        sp.order_u = 3
        ao_c = bpy.data.objects.new(f"ChopArcObj_{si}", cd)
        bpy.context.collection.objects.link(ao_c)
        ao_c.visible_shadow = False
        ao_c.data.materials.append(smear_m)

    # Exact low heroic angle matching act1_chop_f0008.png (BOTH bracing legs cleanly inside frame!)
    make_camera("Cam_Bench01", loc=(0.28, -4.85, 1.26), target=(0.06, 0.85, 1.82), lens=29.5)

    out_path = os.path.join(OUT_DIR, "v4_bench_01_chop.jpg")
    sc.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print("RENDERED:", out_path)


# ==================== BENCHMARK 2: 3 GERMAN SOLDIERS + 3D BINOCULARS (ACT 4) ====================

def render_bench_02_binos():
    sc = reset_scene()
    # TRUE 6:1 Cinema Sunrise Backlit Lighting -> DEEP dramatic cobalt-indigo shadows (#181a2c) vs blazing gold sandbags!
    set_world_color((0.05, 0.09, 0.34), strength=0.20)
    add_sun("SunSunriseKey", rot_deg=(70, -10, 46), energy=6.2, col_rgb=(1.0, 0.82, 0.50), angle_deg=1.1, cast_shadow=True)
    add_sun("SunIndigoFill", rot_deg=(42, 16, -135), energy=0.26, col_rgb=(0.16, 0.28, 0.92), cast_shadow=False)
    add_sun("SunPeachRim", rot_deg=(65, -20, 118), energy=1.65, col_rgb=(1.0, 0.52, 0.38), cast_shadow=False)

    # Clean royal-cobalt sky + single luminous white horizontal cloud ribbon (EXACT match to Act 4 Ref!)
    make_sky_backdrop("SkyBinos", "v4_sky_clear_day.png", loc=(0.0, 58.0, 21.0), width=130.0, height=84.0, strength=1.08)

    bag_mat = make_burlap_sandbag_mat("V4_BinosBurlap", col_lit=(0.78, 0.66, 0.38), col_ao=(0.24, 0.24, 0.28))
    trench_mud = make_v4_wet_mud_mat("V4_TrenchFloor", fg_col=(0.40, 0.22, 0.12), bg_col=(0.24, 0.16, 0.14))
    dust_hill = a.make_matte_mat("V4_DustyHills", (0.58, 0.54, 0.50), (0.30, 0.32, 0.44), rough=0.92, bump_scale=2.8, bump_str=0.12)
    bark_grey = make_high_relief_bark_mat("V4_DeadTreeBark", col_ridge=(0.46, 0.38, 0.32), col_crack=(0.12, 0.11, 0.15))
    pale_splinter = a.make_matte_mat("V4_PaleSplinter", (0.94, 0.90, 0.82), (0.62, 0.58, 0.52), rough=0.85)
    dark_wood = a.make_matte_mat("V4_PostWood", (0.36, 0.22, 0.12), (0.12, 0.08, 0.07))
    bino_rim = a.make_matte_mat("V4_BinoDarkRim", (0.20, 0.22, 0.26), (0.08, 0.09, 0.12), rough=0.45, spec=0.35)
    steel_mat = a.make_metal_mat("V4_BinoSteel", (0.20, 0.22, 0.26), 0.55, 0.38)

    # 1. Foreground Trench Floor + Dusty No Man's Land Terrain behind Parapet
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -2.5, 0.0))
    fg = bpy.context.active_object
    fg.scale = (18.0, 10.0, 1.0)
    fg.data.materials.append(trench_mud)

    bm_bg = bmesh.new()
    nx, ny = 40, 30
    grid = []
    for iy in range(ny + 1):
        y = 1.2 + iy * (34.0 / ny)
        row = []
        for ix in range(nx + 1):
            x = -22.0 + ix * (44.0 / nx)
            z = 0.72 + 0.06 * y + 0.28 * math.sin(x * 0.38) * math.cos(y * 0.22)
            row.append(bm_bg.verts.new((x, y, z)))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm_bg.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    m_bg = bpy.data.meshes.new("V4_BinosNoMansLand")
    bm_bg.to_mesh(m_bg)
    bm_bg.free()
    o_bg = bpy.data.objects.new("V4_BinosNoMansLand", m_bg)
    bpy.context.collection.objects.link(o_bg)
    for p in o_bg.data.polygons:
        p.use_smooth = True
    o_bg.data.materials.append(dust_hill)

    # 2. REAL BEVELED PINCHED-CORNER PILLOW SANDBAG PARAPET WALL (foreground & midground!)
    rig.make_pillow_sandbag_wall("V4_FrontParapet", loc=(0.0, 0.0, 0.02),
                                 cols_range=range(-6, 7), rows_count=5, bag_mat=bag_mat,
                                 step_x=0.58, step_z=0.195, jitter_seed=1917)
    # Midground white/grey opposing sandbag line behind the soldiers!
    far_bag_mat = make_burlap_sandbag_mat("V4_FarBagsWhite", col_lit=(0.86, 0.88, 0.92), col_ao=(0.48, 0.54, 0.66))
    rig.make_pillow_sandbag_wall("V4_RearParapet", loc=(0.0, 4.8, 0.82),
                                 cols_range=range(-12, 13), rows_count=3, bag_mat=far_bag_mat,
                                 step_x=0.62, step_z=0.20, jitter_seed=2026)

    # NATURAL 3D TREE & TRENCH POST SHADOW CASTERS (visible_camera=False) -> organic irregular sunlit gaps
    # & jagged tree/beam shadows slashing naturally across the warm golden sandbags & trench floor (NO blocky rectangle!)
    shadow_caster_m = a.make_matte_mat("V4_ShadowPost", (0.28, 0.18, 0.10), (0.10, 0.06, 0.04))
    # Jagged branching off-camera dead tree trunk + cross-timber + vertical fence stakes casting natural dappled shadows!
    sh_tree = make_splintered_bg_tree("OffcamShadowTree", loc=(2.55, -1.85, -0.2), height=2.9, radius=0.22,
                                      lean_y=-0.38, bark_mat=shadow_caster_m, pale_mat=shadow_caster_m)
    for ch_o in [sh_tree] + list(sh_tree.children):
        ch_o.visible_camera = False
    for px, py, pz, sx, sy, sz, ry in [
        (1.35, -1.65, 0.68, 2.80, 0.10, 0.14, 0.04),   # thin horizontal trench rail casting narrow stripe across mid sandbags
        (0.75, -1.55, 0.55, 0.12, 0.12, 1.85, 0.08),   # vertical wooden picket casting organic shadow stripe
        (-0.35, -1.55, 0.52, 0.11, 0.11, 1.75, -0.06), # second vertical picket casting sunlit break!
        (2.10, -1.95, 0.25, 1.60, 1.20, 0.72, 0.0),    # low trench wall edge casting diagonal foreground floor shadow
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(px, py, pz))
        sc_o = bpy.context.active_object
        sc_o.scale = (sx, sy, sz)
        sc_o.rotation_euler = Euler((0, ry, 0), 'XYZ')
        sc_o.visible_camera = False
        sc_o.data.materials.append(shadow_caster_m)

    # Wooden corner revetment posts framing left & right of trench parapet
    for wx in (-1.38, 1.38):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(wx, 0.45, 0.85))
        po = bpy.context.active_object
        po.scale = (0.16, 0.16, 1.75)
        po.data.materials.append(dark_wood)

    # Delicate thin foreground barbed-wire filaments & tiny yellow grass tufts (NO chunky hula-hoop toruses!)
    wire_m = rig.get_limb_ink_mat()
    for wi, (x0, x1, z_base) in enumerate([(-1.2, -0.3, 0.45), (-0.4, 0.5, 0.38), (0.3, 1.2, 0.42)]):
        cd = bpy.data.curves.new(f"FgWire_{wi}", 'CURVE')
        cd.dimensions = '3D'
        cd.bevel_depth = 0.004
        sp = cd.splines.new('NURBS')
        wpts = [
            Vector((x0, -0.45, 0.02)),
            Vector((x0 + 0.18, -0.52, z_base)),
            Vector(((x0 + x1) * 0.5, -0.48, z_base + 0.16)),
            Vector((x1, -0.54, 0.02)),
        ]
        sp.points.add(len(wpts) - 1)
        for idx, pt in enumerate(wpts):
            sp.points[idx].co = (pt.x, pt.y, pt.z, 1.0)
        sp.use_endpoint_u = True
        sp.order_u = 3
        wo = bpy.data.objects.new(f"FgWireObj_{wi}", cd)
        bpy.context.collection.objects.link(wo)
        wo.data.materials.append(wire_m)
    grass_m = a.make_matte_mat("V4_GrassTuft", (0.86, 0.78, 0.40), (0.45, 0.40, 0.18))
    for gx, gy in [(-0.88, -1.25), (-0.78, -1.32), (-0.70, -1.22)]:
        for ang in (-0.35, 0.0, 0.32):
            bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.015, radius2=0.002, depth=0.24, location=(gx, gy, 0.11))
            gr = bpy.context.active_object
            gr.rotation_euler = Euler((0, ang, 0), 'XYZ')
            gr.data.materials.append(grass_m)

    # 3. THREE HYBRID 3D GERMAN STAHLHELM SOLDIERS PEEKING OVER THE PINCHED-CORNER SANDBAGS!
    # Clean spacing (-0.94, 0.0, +0.94) so flared 3D Stahlhelm skirts NEVER clip into each other!
    rig.build_hybrid_character(
        "GermanLeft",
        loc=(-0.94, 0.48, 0.08),
        uniform_png="uni_german.png",
        face_png="face_shock_wide.png",
        helmet_style="stahlhelm",
        scale=1.00,
        hip_lean_y=0.04,
        rim_col=(1.0, 0.56, 0.44),
        sun_dir=(0.82, -0.32, 0.46),
        show_legs=False,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.30, -0.06, 0.32), (-0.28, -0.08, 0.16)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.30, -0.10, 0.30), (0.42, -0.14, 0.38)),
    )

    # Center German Soldier — HOLDING REAL 3D CHARCOAL FIELD BINOCULARS WITH BOTH CURVED BEZIER ARMS!!
    ger_mid = rig.build_hybrid_character(
        "GermanCenterBinos",
        loc=(0.0, 0.44, -0.06),
        uniform_png="uni_german.png",
        face_png="face_focus_bino.png",
        helmet_style="stahlhelm",
        scale=1.00,
        rim_col=(1.0, 0.56, 0.44),
        sun_dir=(0.82, -0.32, 0.46),
        show_legs=False,
        arm_l_pts=((-0.19, -0.04, 0.46), (-0.28, -0.20, 0.64), (-0.20, -0.32, 0.92)),
        arm_r_pts=((0.19, -0.04, 0.46), (0.28, -0.20, 0.64), (0.20, -0.32, 0.92)),
    )
    # Compact matte charcoal 3D twin-barrel field binoculars sitting cleanly right over eyes (mouth & face stay readable!)
    bino_obj = a.make_3d_front_binoculars(ger_mid["head"], loc=(0.0, -0.19, 0.03), brass_mat=bino_rim, steel_mat=steel_mat)
    bino_obj.scale = (0.82, 0.85, 0.82)

    # Right German Soldier (crouched lower peeking wide-eyed over parapet!)
    rig.build_hybrid_character(
        "GermanRight",
        loc=(0.94, 0.50, -0.20),
        uniform_png="uni_german.png",
        face_png="face_shock_wide.png",
        helmet_style="stahlhelm",
        scale=0.98,
        hip_lean_y=-0.04,
        rim_col=(1.0, 0.56, 0.44),
        sun_dir=(0.82, -0.32, 0.46),
        show_legs=False,
        arm_l_pts=((-0.18, -0.02, 0.48), (-0.32, -0.08, 0.30), (-0.36, -0.10, 0.24)),
        arm_r_pts=((0.18, -0.02, 0.48), (0.34, -0.08, 0.30), (0.38, -0.10, 0.26)),
    )

    # 4. Background Splintered Dead Trees + Fence Posts + Smooth White Observation Kite Balloon!
    bg_trees = [
        ("BgTreeL1", (-2.6, 9.5, 1.0), 4.6, 0.24, 0.08),
        ("BgTreeL2", (-4.4, 15.0, 1.3), 3.9, 0.20, -0.06),
        ("BgTreeMid", (-0.9, 22.0, 1.8), 4.5, 0.16, -0.08),
        ("BgTreeR1", (3.1, 10.2, 1.1), 5.6, 0.26, -0.08),
        ("BgTreeR2", (1.6, 17.5, 1.5), 3.3, 0.16, 0.05),
        ("BgTreeFarR", (3.8, 5.2, 0.9), 6.2, 0.34, 0.02),
    ]
    for nm, loc_t, ht, rd, ly in bg_trees:
        make_splintered_bg_tree(nm, loc_t, height=ht, radius=rd, lean_y=ly, bark_mat=bark_grey, pale_mat=pale_splinter)

    # Wire-fence posts & horizontal barbed wire spanning midground behind soldiers
    f_pts = [(-3.2, 7.2, 2.75), (-1.4, 7.2, 2.75), (1.4, 7.2, 2.75), (3.4, 7.2, 2.75)]
    for idx, (fx, fy, fz) in enumerate(f_pts):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.045, depth=2.3, location=(fx, fy, fz - 1.0))
        bpy.context.active_object.data.materials.append(dark_wood)
        if idx > 0:
            p0, p1 = Vector(f_pts[idx - 1]), Vector((fx, fy, fz))
            for wz in (-0.15, -0.55):
                cd = bpy.data.curves.new(f"BinoWire_{idx}_{wz}", 'CURVE')
                cd.dimensions = '3D'
                cd.bevel_depth = 0.010
                sp = cd.splines.new('POLY')
                sp.points.add(6)
                for si in range(7):
                    u = si / 6.0
                    pt = p0.lerp(p1, u)
                    pt.z += wz - 0.14 * math.sin(u * math.pi)
                    sp.points[si].co = (pt.x, pt.y, pt.z, 1.0)
                wo = bpy.data.objects.new(f"BinoWireObj_{idx}_{wz}", cd)
                bpy.context.collection.objects.link(wo)
                wo.data.materials.append(wire_m)

    # Smooth Bulbous White WW1 Observation Kite Balloon floating dead-center in sky (act4_sunrise_binos!)
    bln_m = a.make_matte_mat("V4_WhiteBalloon", (0.96, 0.96, 0.97), (0.70, 0.74, 0.84), rough=0.72, spec=0.18)
    bln_root = bpy.data.objects.new("ObsBalloon", None)
    bpy.context.collection.objects.link(bln_root)
    bln_root.location = (0.45, 31.0, 10.6)
    bln_root.scale = (0.72, 0.72, 0.72)
    bln_root.rotation_euler = Euler((0.08, 0.12, -0.45), 'XYZ')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=18, radius=1.55, location=(0, 0, 0))
    bh = bpy.context.active_object
    bh.parent = bln_root
    bh.scale = (1.32, 0.92, 0.94)
    for p in bh.data.polygons:
        p.use_smooth = True
    bh.data.materials.append(bln_m)
    # 3 Rear kite stabilizer lobes
    for fl in [(1.55, 0.0, -0.68), (1.55, 0.62, 0.0), (1.55, -0.62, 0.0)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.58, location=fl)
        fn = bpy.context.active_object
        fn.parent = bln_root
        fn.scale = (1.25, 0.65, 0.65)
        for p in fn.data.polygons:
            p.use_smooth = True
        fn.data.materials.append(bln_m)

    # Eye-level portrait framing right over the sandbag parapet matching act4_sunrise_binos_f0732.png!
    make_camera("Cam_Bench02", loc=(0.0, -4.15, 1.48), target=(0.0, 0.60, 1.42), lens=37.0)

    out_path = os.path.join(OUT_DIR, "v4_bench_02_binos.jpg")
    sc.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print("RENDERED:", out_path)


# ==================== BENCHMARK 3: FURIOUS PICKELHAUBE GENERAL + GLINT FINALE (ACT 6) ====================

def render_bench_03_finale():
    sc = reset_scene()
    # TRUE 6:1 Cinema Golden Sunset: blazing amber-gold sunset key + deep rich slate-indigo shadow crevices!
    set_world_color((0.07, 0.11, 0.34), strength=0.22)
    add_sun("SunSunsetKey", rot_deg=(66, 18, -48), energy=6.2, col_rgb=(1.0, 0.74, 0.38), angle_deg=1.4, cast_shadow=True)
    add_sun("SunSunsetIndigoFill", rot_deg=(42, -16, 138), energy=0.28, col_rgb=(0.20, 0.32, 0.88), cast_shadow=False)
    add_sun("SunSunsetRim", rot_deg=(62, 12, 135), energy=1.55, col_rgb=(1.0, 0.56, 0.24), cast_shadow=False)

    # Luminous golden-peach & dusty-violet sunset sky completely seamless behind horizon (clean under Neutral!)
    make_sky_backdrop("SkySunset", "v4_sky_sunset.png", loc=(0.0, 56.0, 13.5), width=130.0, height=88.0, strength=1.08)

    bag_mat = make_burlap_sandbag_mat("V4_SunsetBags", col_lit=(0.82, 0.68, 0.44), col_ao=(0.18, 0.22, 0.38))
    mud_mat = make_v4_wet_mud_mat("V4_SunsetMud", fg_col=(0.38, 0.17, 0.08), bg_col=(0.24, 0.13, 0.08))
    dugout_mat = a.make_matte_mat("V4_DugoutOrange", (0.86, 0.36, 0.08), (0.38, 0.15, 0.06), rough=0.80)
    dark_wood = a.make_matte_mat("V4_SunsetWood", (0.28, 0.18, 0.10), (0.11, 0.08, 0.07))
    farm_mat = a.make_matte_mat("V4_Farmland", (0.84, 0.72, 0.46), (0.52, 0.46, 0.38), rough=0.95)
    barn_mat = a.make_matte_mat("V4_BarnRed", (0.68, 0.26, 0.18), (0.28, 0.12, 0.12))
    bark_mat = make_high_relief_bark_mat()

    # 1. Foreground Warm Mud Ground + Distant Rolling Sunlit Farmland Hills (tilted UP toward sun -> ZERO dark bar!)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 8.0, 0.0))
    gr = bpy.context.active_object
    gr.scale = (44.0, 36.0, 1.0)
    gr.data.materials.append(mud_mat)

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 34.0, 1.35))
    fm = bpy.context.active_object
    fm.scale = (74.0, 26.0, 1.0)
    fm.rotation_euler = Euler((0.05, 0.0, 0.0), 'XYZ')
    fm.data.materials.append(farm_mat)

    # Distant red-roofed European barn on far right horizon (act6_finale_f1985!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(8.5, 29.0, 2.25))
    bn = bpy.context.active_object
    bn.scale = (2.8, 1.6, 1.35)
    bn.data.materials.append(barn_mat)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=2.1, radius2=0.05, depth=1.0, location=(8.5, 29.0, 3.35))
    br = bpy.context.active_object
    br.rotation_euler = Euler((0, 0, math.pi / 4), 'XYZ')
    br.scale = (1.1, 0.7, 1.0)
    br.data.materials.append(barn_mat)

    # 2. TIERED BEVELED PINCHED-CORNER PILLOW SANDBAG TRENCH WALLS BEHIND THE GENERAL!
    # Lower forward row + main 4-row trench parapet catching warm golden tops & vivid slate-blue shadows!
    rig.make_pillow_sandbag_wall("V4_FinaleBagsLow", loc=(0.0, 0.95, 0.0),
                                 cols_range=range(-6, 7), rows_count=2, bag_mat=bag_mat,
                                 step_x=0.60, step_z=0.20, jitter_seed=1918)
    rig.make_pillow_sandbag_wall("V4_FinaleBagsMain", loc=(0.0, 1.95, 0.16),
                                 cols_range=range(-8, 9), rows_count=4, bag_mat=bag_mat,
                                 step_x=0.58, step_z=0.195, jitter_seed=1954)
    # Opposing far sandbag trench line stretching along distant No Man's Land horizon!
    rig.make_pillow_sandbag_wall("V4_FinaleBagsFar", loc=(0.0, 17.8, 0.08),
                                 cols_range=range(-20, 21), rows_count=2, bag_mat=bag_mat,
                                 step_x=0.68, step_z=0.22, jitter_seed=1914)

    # Bright warm terracotta-orange curved dugout roof mound peeking behind sandbags on right!
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=16, radius=1.0, location=(1.85, 4.4, 0.35))
    dug = bpy.context.active_object
    dug.scale = (2.35, 1.45, 1.25)
    for p in dug.data.polygons:
        p.use_smooth = True
    dug.data.materials.append(dugout_mat)

    # Wooden X-barricades scattered across No Man's Land behind the parapet
    fbm = bmesh.new()
    for bx in range(-7, 8):
        px = bx * 1.15
        py = 8.4 + (bx % 2) * 1.4
        for tilt in (0.56, -0.56):
            r = bmesh.ops.create_cube(fbm, size=1.0)
            rm = Euler((0, tilt, 0.12), 'XYZ').to_matrix()
            for v in r['verts']:
                v.co = (rm @ Vector((v.co.x * 0.06, v.co.y * 0.06, v.co.z * 1.18))) + Vector((px, py, 0.55))
    fm_x = bpy.data.meshes.new("V4_FinaleBarricades")
    fbm.to_mesh(fm_x)
    fbm.free()
    fo_x = bpy.data.objects.new("V4_FinaleBarricades", fm_x)
    bpy.context.collection.objects.link(fo_x)
    fo_x.data.materials.append(dark_wood)

    # 3. THE PUNCHLINE: DISTANT FAKE DEAD TREE CLEARLY VISIBLE OVER GENERAL'S RIGHT SHOULDER + 4-PT STAR GLINT!!
    ft_loc = (2.25, 13.0, 0.0)
    make_v4_braided_tree("V4_FinaleFakeTree", bark_mat, loc=ft_loc, height=4.95, v_notch=False)
    make_4pt_star_glint("V4_SniperGlintStar", loc=(ft_loc[0] - 0.14, ft_loc[1] - 0.62, 4.02), size=0.80)

    # 4. HERO HYBRID 3D FURIOUS PICKELHAUBE GENERAL (3D GLOSSY SPIKED HELMET + 25-BEAD BRASS CHINSTRAP + BEZIER ARMS!)
    gen = rig.build_hybrid_character(
        "GermanGeneralFinale",
        loc=(-0.08, 0.0, 0.0),
        uniform_png="uni_general.png",
        face_png="face_general_furious.png",
        helmet_style="pickelhaube",
        scale=1.04,
        hip_lean_y=0.02,
        head_tilt_x=-0.03,
        rim_col=(1.0, 0.68, 0.32),
        sun_dir=(-0.74, -0.36, 0.56),
        # Left arm (-X on screen) raised high in smooth angry curve waving clenched fist;
        # Right arm (+X on screen) gracefully bent akimbo resting on hip!
        arm_l_pts=((-0.20, -0.02, 0.50), (-0.54, -0.06, 0.52), (-0.76, -0.08, 0.86)),
        arm_r_pts=((0.20, -0.02, 0.50), (0.48, -0.05, 0.34), (0.20, -0.04, 0.16)),
        leg_l_pts=((-0.10, 0.0, 0.08), (-0.17, -0.02, -0.34), (-0.18, 0.0, -0.73), (-0.27, -0.02, -0.74)),
        leg_r_pts=((0.10, 0.0, 0.08), (0.17, -0.02, -0.34), (0.18, 0.0, -0.73), (0.09, -0.02, -0.74)),
    )

    # 4 Compact Soft White Cartoon Ear Steam Puffs neatly beside General's temples (never hiding Fake Tree!)
    make_cartoon_steam_puff("SteamL1", loc=(-0.58, -0.04, 1.78), scale=0.58)
    make_cartoon_steam_puff("SteamL2", loc=(-0.64, -0.02, 1.98), scale=0.72)
    make_cartoon_steam_puff("SteamR1", loc=(0.44, -0.04, 1.76), scale=0.54)
    make_cartoon_steam_puff("SteamR2", loc=(0.50, -0.02, 1.96), scale=0.68)

    # Heroic full-body portrait framing showing General + pinched-corner sandbags + glinting Fake Tree over shoulder!
    make_camera("Cam_Bench03", loc=(-0.05, -4.35, 1.48), target=(0.06, 1.0, 1.38), lens=35.0)

    out_path = os.path.join(OUT_DIR, "v4_bench_03_finale.jpg")
    sc.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print("RENDERED:", out_path)


def main():
    render_bench_01_chop()
    render_bench_02_binos()
    render_bench_03_finale()
    print("ALL_V4_BENCHMARKS_DONE")


if __name__ == "__main__":
    main()

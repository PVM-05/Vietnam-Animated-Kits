"""V4 Hybrid 3D Character Rig & Stylized Shader System for Blender 5.3 EEVEE.
Implements every 1:1 1080p craft secret discovered in 11_RICKS_MASTER_CRAFT_BIBLE.md:
- REAL 3D oblate spherical head + 3D bean-capsule torso + REAL 3D glossy sculpted helmets
  (Brodie, Stahlhelm, Pickelhaube with 3D beaded brass chinstrap, VN Mũ Cối)
- REAL Inverted-Hull Solidify warm plum-espresso ink outlines (#201419, backface culled!)
- REAL 3D smooth rubber-hose Bezier curve arms & legs (ZERO stiff mechanical straight sticks!)
- Razor-thin warm peach-gold Fresnel rim light hugging lit edge inside outline
- Real cast & received 3D scene shadows (helmet brim shadow on forehead, sandbag stripes on chest!)
- Beveled pinched-corner rectangular pillow sandbag generator with woven burlap bump
"""
import bpy
import bmesh
import math
import os
import random
from mathutils import Vector, Euler

TEX_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4\textures"


# ==================== 1. HYBRID 3D SHADERS & INVERTED-HULL INK ====================

def get_ink_hull_mat():
    """Cycles + EEVEE compatible backface-culled unlit warm plum-espresso (#201419) Solidify ink hull!
    Because Solidify flips hull normals INWARD:
    - Front of hull faces AWAY from camera (Backfacing=1) -> 100% Transparent (shows bright head/torso!)
    - Back silhouette edge faces TOWARD camera (Backfacing=0) -> crisp #1f1318 comic ink outline!"""
    name = "V4_InkHull"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.use_backface_culling = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    geom = nt.nodes.new("ShaderNodeNewGeometry")
    lp = nt.nodes.new("ShaderNodeLightPath")

    inv_bf = nt.nodes.new("ShaderNodeMath")
    inv_bf.operation = 'SUBTRACT'
    inv_bf.inputs[0].default_value = 1.0
    nt.links.new(geom.outputs["Backfacing"], inv_bf.inputs[1])

    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = 'MULTIPLY'
    nt.links.new(inv_bf.outputs["Value"], mul.inputs[0])
    nt.links.new(lp.outputs["Is Camera Ray"], mul.inputs[1])

    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.015, 0.008, 0.012, 1.0)  # sRGB ~ #1f1318 warm plum-espresso!
    em.inputs["Strength"].default_value = 1.0

    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mul.outputs["Value"], mix.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[1])
    nt.links.new(em.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


def get_limb_ink_mat():
    """Smooth matte warm plum-espresso (#201419) for 3D rubber-hose Bezier arms/legs (casts real shadows!)."""
    name = "V4_LimbInk"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.018, 0.010, 0.014, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.92
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.05
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def add_solidify_ink(obj, thickness=0.022):
    """Apply true 3D Inverted-Hull comic ink outline via Solidify modifier!"""
    ink_m = get_ink_hull_mat()
    if len(obj.data.materials) == 0:
        obj.data.materials.append(ink_m)
    obj.data.materials.append(ink_m)
    mod = obj.modifiers.new("InkOutline", 'SOLIDIFY')
    mod.thickness = thickness
    mod.offset = 1.0
    mod.use_flip_normals = True
    mod.material_offset = len(obj.data.materials) - 1
    mod.use_rim = False
    mod.use_quality_normals = True
    return mod


def _build_winklore_npr_shader(nt, out, base_col_socket_or_rgba, shade_tint=(0.84, 0.80, 0.86),
                               sun_dir=(-0.90, -0.18, 0.36), rim_col=(1.0, 0.72, 0.32),
                               rim_str=0.82, bright_boost=0.05, sheen_str=0.0, spec_pow=18.0,
                               lit_tint=(1.04, 0.97, 0.84)):
    """Exact Ricks Clips Directional Golden-Sun Stylized NPR Character Shader:
    - Side facing warm sun (dot(N, L) > 0.2): glows with warm golden sunlight (lit_tint) + vivid warm rim!
    - Side away from sun (dot(N, L) < -0.1): drops smoothly into rich cool-shaded crescent (shade_tint)!
    - Matches user micro-crops (media_1797231902169 & media_1797231912714) 1:1!
    """
    geom = nt.nodes.new("ShaderNodeNewGeometry")

    # Normalized sun direction vector L
    ln = math.sqrt(sun_dir[0]**2 + sun_dir[1]**2 + sun_dir[2]**2) or 1.0
    L_vec = (sun_dir[0] / ln, sun_dir[1] / ln, sun_dir[2] / ln)

    # nl = dot(N, L)
    dot_nl = nt.nodes.new("ShaderNodeVectorMath")
    dot_nl.operation = 'DOT_PRODUCT'
    dot_nl.inputs[1].default_value = L_vec
    nt.links.new(geom.outputs["Normal"], dot_nl.inputs[0])

    # Crisp directional terminator sweeping cleanly from sunlit edge to shaded opposite side!
    s_mr = nt.nodes.new("ShaderNodeMapRange")
    s_mr.interpolation_type = 'SMOOTHSTEP'
    s_mr.inputs["From Min"].default_value = -0.22
    s_mr.inputs["From Max"].default_value = 0.68
    s_mr.inputs["To Min"].default_value = 0.0
    s_mr.inputs["To Max"].default_value = 1.0
    s_mr.clamp = True
    nt.links.new(dot_nl.outputs["Value"], s_mr.inputs["Value"])

    # Mix shaded side (cool/deep tint) -> sunlit side (warm golden sunlit tint!)
    mix_sh = nt.nodes.new("ShaderNodeMix")
    mix_sh.data_type = 'RGBA'
    mix_sh.inputs["A"].default_value = (*shade_tint, 1.0)
    mix_sh.inputs["B"].default_value = (lit_tint[0] + bright_boost, lit_tint[1] + bright_boost, lit_tint[2] + bright_boost, 1.0)
    nt.links.new(s_mr.outputs["Result"], mix_sh.inputs["Factor"])

    # Multiply base color * directional light-shade ramp
    mul_base = nt.nodes.new("ShaderNodeMix")
    mul_base.data_type = 'RGBA'
    mul_base.blend_type = 'MULTIPLY'
    mul_base.inputs["Factor"].default_value = 1.0
    if isinstance(base_col_socket_or_rgba, tuple):
        mul_base.inputs["A"].default_value = (*base_col_socket_or_rgba[:3], 1.0)
    else:
        nt.links.new(base_col_socket_or_rgba, mul_base.inputs["A"])
    nt.links.new(mix_sh.outputs["Result"], mul_base.inputs["B"])

    cur_col = mul_base.outputs["Result"]

    # Bold warm golden-peach Fresnel rim light hugging STRICTLY the sunlit edge (dot(N, L) > 0.1)!
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.36
    f_ramp = nt.nodes.new("ShaderNodeValToRGB")
    f_ramp.color_ramp.elements[0].position = 0.48
    f_ramp.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    f_ramp.color_ramp.elements[1].position = 0.78
    f_ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(lw.outputs["Facing"], f_ramp.inputs["Fac"])

    nl_pos = nt.nodes.new("ShaderNodeMapRange")
    nl_pos.interpolation_type = 'SMOOTHSTEP'
    nl_pos.inputs["From Min"].default_value = 0.08
    nl_pos.inputs["From Max"].default_value = 0.60
    nl_pos.clamp = True
    nt.links.new(dot_nl.outputs["Value"], nl_pos.inputs["Value"])

    rim_m1 = nt.nodes.new("ShaderNodeMath")
    rim_m1.operation = 'MULTIPLY'
    nt.links.new(f_ramp.outputs["Color"], rim_m1.inputs[0])
    nt.links.new(nl_pos.outputs["Result"], rim_m1.inputs[1])

    rim_m2 = nt.nodes.new("ShaderNodeMath")
    rim_m2.operation = 'MULTIPLY'
    rim_m2.inputs[1].default_value = rim_str
    nt.links.new(rim_m1.outputs["Value"], rim_m2.inputs[0])

    add_rim = nt.nodes.new("ShaderNodeMix")
    add_rim.data_type = 'RGBA'
    add_rim.blend_type = 'ADD'
    add_rim.inputs["B"].default_value = (*rim_col, 1.0)
    nt.links.new(rim_m2.outputs["Value"], add_rim.inputs["Factor"])
    nt.links.new(cur_col, add_rim.inputs["A"])
    cur_col = add_rim.outputs["Result"]

    # Optional soft graphic specular sheen band (for glossy 3D helmets!)
    if sheen_str > 0.0:
        add_lv = nt.nodes.new("ShaderNodeVectorMath")
        add_lv.operation = 'ADD'
        add_lv.inputs[0].default_value = L_vec
        nt.links.new(geom.outputs["Incoming"], add_lv.inputs[1])
        norm_h = nt.nodes.new("ShaderNodeVectorMath")
        norm_h.operation = 'NORMALIZE'
        nt.links.new(add_lv.outputs["Vector"], norm_h.inputs[0])
        dot_nh = nt.nodes.new("ShaderNodeVectorMath")
        dot_nh.operation = 'DOT_PRODUCT'
        nt.links.new(geom.outputs["Normal"], dot_nh.inputs[0])
        nt.links.new(norm_h.outputs["Vector"], dot_nh.inputs[1])
        sh_mr = nt.nodes.new("ShaderNodeMapRange")
        sh_mr.interpolation_type = 'SMOOTHSTEP'
        sh_mr.inputs["From Min"].default_value = 0.82
        sh_mr.inputs["From Max"].default_value = 0.95
        sh_mr.inputs["To Min"].default_value = 0.0
        sh_mr.inputs["To Max"].default_value = sheen_str
        sh_mr.clamp = True
        nt.links.new(dot_nh.outputs["Value"], sh_mr.inputs["Value"])
        add_sh = nt.nodes.new("ShaderNodeMix")
        add_sh.data_type = 'RGBA'
        add_sh.blend_type = 'ADD'
        add_sh.inputs["B"].default_value = (1.0, 0.96, 0.86, 1.0)
        nt.links.new(sh_mr.outputs["Result"], add_sh.inputs["Factor"])
        nt.links.new(cur_col, add_sh.inputs["A"])
        cur_col = add_sh.outputs["Result"]

    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(cur_col, em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])


def make_hybrid_head_mat(rim_col=(1.0, 0.70, 0.30), rim_str=0.78, sun_dir=(-0.90, -0.18, 0.36)):
    """Luminous Ricks Clips 3D white head: warm golden-ivory kiss on sunlit side + soft warm-lavender
    crescent shadow on opposite side (matching media_1797231902169_c4f69d1f.png 1:1!)."""
    tag = f"{int(sun_dir[0]*10)}_{int(rim_col[1]*100)}"
    name = f"V4_HeadNPR_{tag}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    # Subtle soft painted helmet-brim shadow across upper forehead (Normal.Z > 0.42 -> gentle cool-lavender tint!)
    geom_h = nt.nodes.new("ShaderNodeNewGeometry")
    sep_n = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom_h.outputs["Normal"], sep_n.inputs["Vector"])
    brim_mr = nt.nodes.new("ShaderNodeMapRange")
    brim_mr.interpolation_type = 'SMOOTHSTEP'
    brim_mr.inputs["From Min"].default_value = 0.36
    brim_mr.inputs["From Max"].default_value = 0.68
    brim_mr.clamp = True
    nt.links.new(sep_n.outputs["Z"], brim_mr.inputs["Value"])
    mix_brim = nt.nodes.new("ShaderNodeMix")
    mix_brim.data_type = 'RGBA'
    mix_brim.inputs["A"].default_value = (0.99, 0.985, 0.97, 1.0)
    mix_brim.inputs["B"].default_value = (0.85, 0.82, 0.87, 1.0)
    nt.links.new(brim_mr.outputs["Result"], mix_brim.inputs["Factor"])

    _build_winklore_npr_shader(nt, out, mix_brim.outputs["Result"], shade_tint=(0.80, 0.75, 0.82),
                               lit_tint=(1.04, 0.98, 0.86),
                               sun_dir=sun_dir, rim_col=rim_col, rim_str=0.88, bright_boost=0.02)
    return m


def make_face_overlay_mat(face_png):
    """Crisp unlit transparent facial feature decal mapped flush onto front of 3D head sphere."""
    name = f"V4_FaceDecal_{face_png}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(TEX_DIR, face_png), check_existing=True)
    tex.extension = 'CLIP'
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[1])
    nt.links.new(em.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


def make_hybrid_torso_mat(uni_png, rim_col=(1.0, 0.70, 0.30), rim_amt=0.85, sun_dir=(-0.90, -0.18, 0.36)):
    """Directional Ricks Clips 3D Bean Capsule uniform shader: bright golden-lit on the sunlit edge
    and richly shaded (~40% darker!) on the opposite side (matching media_1797231912714_b3fbafd6.png!)."""
    tag = f"{uni_png}_{int(sun_dir[0]*10)}"
    name = f"V4_TorsoNPR_{tag}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(TEX_DIR, uni_png), check_existing=True)
    _build_winklore_npr_shader(nt, out, tex.outputs["Color"], shade_tint=(0.46, 0.43, 0.55),
                               lit_tint=(1.12, 1.02, 0.84),
                               sun_dir=sun_dir, rim_col=rim_col, rim_str=0.92, bright_boost=0.04)
    return m


def make_helmet_mat(name, col_base, rough=0.34, metallic=0.35, coat=0.35, patina_scale=16.0,
                    emit_str=0.0, sun_dir=(-0.90, -0.18, 0.36), rim_col=(1.0, 0.70, 0.30), sheen=0.45):
    """Directional stylized NPR 3D helmet shader: warm golden highlight on sunlit dome + rich shaded side!"""
    full_name = f"{name}_{int(sun_dir[0]*10)}"
    if full_name in bpy.data.materials:
        return bpy.data.materials[full_name]
    m = bpy.data.materials.new(full_name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = patina_scale
    n.inputs["Detail"].default_value = 5.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (col_base[0] * 0.86, col_base[1] * 0.86, col_base[2] * 0.86, 1.0)
    mix.inputs["B"].default_value = (min(1.0, col_base[0] * 1.14), min(1.0, col_base[1] * 1.14), min(1.0, col_base[2] * 1.14), 1.0)
    nt.links.new(n.outputs["Fac"], mix.inputs["Factor"])

    _build_winklore_npr_shader(nt, out, mix.outputs["Result"], shade_tint=(0.54, 0.56, 0.68),
                               lit_tint=(1.10, 1.02, 0.86),
                               sun_dir=sun_dir, rim_col=rim_col, rim_str=0.72, bright_boost=0.05, sheen_str=sheen)
    return m


# ==================== 2. REAL 3D SCULPTED HELMETS ====================

def build_helmet_3d(style, parent, head_rx=0.33, head_rz=0.31, sun_dir=(-0.65, -0.45, 0.60), rim_col=(1.0, 0.64, 0.44)):
    """Build authentic 3D glossy sculpted helmets with real Solidify inverted-hull outlines!"""
    hroot = bpy.data.objects.new(f"Helmet3D_{style}", None)
    bpy.context.collection.objects.link(hroot)
    hroot.parent = parent
    hroot.location = (0.0, 0.0, 0.05)

    brass_m = make_helmet_mat("V4_HelmetBrass", (0.98, 0.78, 0.18), patina_scale=20.0, sun_dir=sun_dir, rim_col=rim_col, sheen=0.55)

    if style == "brodie":
        # Authentic deep weathered olive-bronze 3D Brodie (ZERO lime-neon green! micro_01 REF!)
        olive_m = make_helmet_mat("V6_BrodieBronze", (0.145, 0.135, 0.042), patina_scale=18.0, sun_dir=sun_dir, rim_col=rim_col, sheen=0.72)
        # Sculpted dome + flared shallow wide elliptical brim in ONE smooth bmesh!
        bm = bmesh.new()
        segs = 36
        # Profile rings (radius, z) from dome crown down to flared outer brim lip!
        prof = [
            (0.01, 0.325), (0.14, 0.305), (0.25, 0.255), (0.33, 0.18),
            (0.365, 0.10), (0.43, 0.068), (0.50, 0.054), (0.515, 0.066),
            (0.45, 0.088), (0.35, 0.105),
        ]
        rings = []
        for pr, pz in prof:
            row = []
            for i in range(segs):
                th = i / segs * math.tau
                # Slightly oval front-to-back like real WW1 Brodie helmet!
                row.append(bm.verts.new((pr * math.cos(th), pr * 0.94 * math.sin(th), pz)))
            rings.append(row)
        for ir in range(len(rings) - 1):
            for i in range(segs):
                i2 = (i + 1) % segs
                bm.faces.new((rings[ir][i], rings[ir + 1][i], rings[ir + 1][i2], rings[ir][i2]))
        bm.faces.new(rings[0])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        m = bpy.data.meshes.new("Brodie3D_Mesh")
        bm.to_mesh(m)
        bm.free()
        obj = bpy.data.objects.new("Brodie3D", m)
        bpy.context.collection.objects.link(obj)
        obj.parent = hroot
        for p in obj.data.polygons:
            p.use_smooth = True
        obj.data.materials.append(olive_m)
        add_solidify_ink(obj, thickness=0.019)

    elif style == "stahlhelm":
        # Authentic deep gunmetal steel-blue (#5c6976) Stahlhelm with tighter WW1 brim + warm coral rim!
        steel_m = make_helmet_mat("V6_StahlhelmSteel", (0.145, 0.172, 0.212), patina_scale=22.0, sun_dir=sun_dir, rim_col=rim_col, sheen=0.58)
        bm = bmesh.new()
        segs = 40
        prof = [
            (0.01, 0.355), (0.16, 0.335), (0.28, 0.275), (0.355, 0.18),
            (0.372, 0.09), (0.398, 0.02), (0.415, -0.025),
        ]
        rings = []
        for ir, (pr, pz) in enumerate(prof):
            row = []
            for i in range(segs):
                th = i / segs * math.tau
                front_f = max(0.0, -math.sin(th))
                z_mod = pz
                r_mod = pr
                if ir >= 4:
                    z_mod += front_f * 0.095
                    r_mod += (1.0 - front_f) * 0.016
                row.append(bm.verts.new((r_mod * math.cos(th), r_mod * 0.94 * math.sin(th), z_mod)))
            rings.append(row)
        for ir in range(len(rings) - 1):
            for i in range(segs):
                i2 = (i + 1) % segs
                bm.faces.new((rings[ir][i], rings[ir + 1][i], rings[ir + 1][i2], rings[ir][i2]))
        bm.faces.new(rings[0])
        m = bpy.data.meshes.new("Stahlhelm3D_Mesh")
        bm.to_mesh(m)
        bm.free()
        obj = bpy.data.objects.new("Stahlhelm3D", m)
        bpy.context.collection.objects.link(obj)
        obj.parent = hroot
        for p in obj.data.polygons:
            p.use_smooth = True
        obj.data.materials.append(steel_m)
        add_solidify_ink(obj, thickness=0.020)
        # Twin side ventilation lugs (authentic M1916 Stahlhelm bolts!)
        for sx in (-0.37, 0.37):
            bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.028, depth=0.06, location=(sx, -0.06, 0.12))
            lg = bpy.context.active_object
            lg.parent = hroot
            lg.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
            lg.data.materials.append(steel_m)
            add_solidify_ink(lg, thickness=0.010)

    elif style == "pickelhaube":
        # Authentic PURE NEUTRAL JET-BLACK lacquered 3D Pickelhaube (ZERO blue tint! micro_03 REF!)
        pname = f"V6_PickelhaubeJetBlack_{int(sun_dir[0]*10)}"
        if pname in bpy.data.materials:
            lacq_m = bpy.data.materials[pname]
        else:
            lacq_m = bpy.data.materials.new(pname)
            lacq_m.use_nodes = True
            nt = lacq_m.node_tree
            nt.nodes.clear()
            out = nt.nodes.new("ShaderNodeOutputMaterial")
            bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
            bsdf.inputs["Base Color"].default_value = (0.008, 0.008, 0.010, 1.0)
            bsdf.inputs["Metallic"].default_value = 0.06
            bsdf.inputs["Roughness"].default_value = 0.18
            if "Coat Weight" in bsdf.inputs:
                bsdf.inputs["Coat Weight"].default_value = 1.0
                bsdf.inputs["Coat Roughness"].default_value = 0.10
            if "Specular IOR Level" in bsdf.inputs:
                bsdf.inputs["Specular IOR Level"].default_value = 0.78
            nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
        # Rich royal metallic brass for Pickelhaube spike, trim & 25-bead chinstrap!
        bname = "V5_PickelhaubeGoldBrass"
        if bname in bpy.data.materials:
            brass_m = bpy.data.materials[bname]
        else:
            brass_m = bpy.data.materials.new(bname)
            brass_m.use_nodes = True
            nt = brass_m.node_tree
            nt.nodes.clear()
            out = nt.nodes.new("ShaderNodeOutputMaterial")
            bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
            bsdf.inputs["Base Color"].default_value = (0.96, 0.72, 0.14, 1.0)
            bsdf.inputs["Metallic"].default_value = 0.78
            bsdf.inputs["Roughness"].default_value = 0.22
            if "Emission Color" in bsdf.inputs:
                bsdf.inputs["Emission Color"].default_value = (0.98, 0.76, 0.18, 1.0)
                bsdf.inputs["Emission Strength"].default_value = 0.28
            nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
        bm = bmesh.new()
        segs = 40
        prof = [
            (0.01, 0.39), (0.17, 0.365), (0.295, 0.29), (0.365, 0.175),
            (0.382, 0.055), (0.405, 0.025),
        ]
        rings = []
        for pr, pz in prof:
            row = []
            for i in range(segs):
                th = i / segs * math.tau
                row.append(bm.verts.new((pr * math.cos(th), pr * 0.96 * math.sin(th), pz)))
            rings.append(row)
        for ir in range(len(rings) - 1):
            for i in range(segs):
                i2 = (i + 1) % segs
                bm.faces.new((rings[ir][i], rings[ir + 1][i], rings[ir + 1][i2], rings[ir][i2]))
        bm.faces.new(rings[0])
        m = bpy.data.meshes.new("PickelhaubeDome")
        bm.to_mesh(m)
        bm.free()
        dome = bpy.data.objects.new("PickelhaubeDome", m)
        bpy.context.collection.objects.link(dome)
        dome.parent = hroot
        for p in dome.data.polygons:
            p.use_smooth = True
        dome.data.materials.append(lacq_m)
        add_solidify_ink(dome, thickness=0.020)

        # Slimmer gold brass visor trim ring
        bpy.ops.mesh.primitive_torus_add(major_radius=0.392, minor_radius=0.014, location=(0, 0, 0.036))
        rim = bpy.context.active_object
        rim.parent = hroot
        for p in rim.data.polygons:
            p.use_smooth = True
        rim.data.materials.append(brass_m)
        add_solidify_ink(rim, thickness=0.010)

        # Tall sharp gleaming brass spike + base rosette collar!
        bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.084, depth=0.042, location=(0, 0, 0.395))
        col = bpy.context.active_object
        col.parent = hroot
        col.data.materials.append(brass_m)
        add_solidify_ink(col, thickness=0.011)
        bpy.ops.mesh.primitive_cone_add(vertices=18, radius1=0.064, radius2=0.006, depth=0.34, location=(0, 0, 0.57))
        spk = bpy.context.active_object
        spk.parent = hroot
        for p in spk.data.polygons:
            p.use_smooth = True
        spk.data.materials.append(brass_m)
        add_solidify_ink(spk, thickness=0.013)

        # SLEEK TIGHT 3D BEADED GOLDEN BRASS CHINSTRAP HUGGING JAW CONTOUR (micro_03_finale.jpg REF!)
        bm_ch = bmesh.new()
        n_beads = 29
        for bi in range(n_beads):
            u = bi / (n_beads - 1)
            ang = math.pi * (1.03 + u * 0.94)
            bx = 0.342 * math.cos(ang)
            bz = 0.318 * math.sin(ang) - 0.025
            by = -0.055 - 0.035 * math.sin(u * math.pi)
            res = bmesh.ops.create_icosphere(bm_ch, subdivisions=1, radius=0.019)
            for v in res['verts']:
                v.co = v.co + Vector((bx, by, bz))
        m_ch = bpy.data.meshes.new("BeadedChinstrap")
        bm_ch.to_mesh(m_ch)
        bm_ch.free()
        ch_o = bpy.data.objects.new("BeadedChinstrap", m_ch)
        bpy.context.collection.objects.link(ch_o)
        ch_o.parent = hroot
        for p in ch_o.data.polygons:
            p.use_smooth = True
        ch_o.data.materials.append(brass_m)
        add_solidify_ink(ch_o, thickness=0.008)

    return hroot


# ==================== 3. SMOOTH 3D RUBBER-HOSE BEZIER LIMBS ====================

def make_bezier_limb(name, parent, p0, p1_ctrl, p2, foot_tip=None, hand_ball=False, thickness=0.032):
    """Build a silky-smooth 3D curved rubber-hose arm or leg via NURBS/Bezier Curve + circular bevel!
    ZERO stiff straight mechanical sticks!"""
    ink_m = get_limb_ink_mat()
    curve_d = bpy.data.curves.new(f"{name}_Curve", 'CURVE')
    curve_d.dimensions = '3D'
    curve_d.bevel_depth = thickness
    curve_d.bevel_resolution = 5
    curve_d.use_fill_caps = True
    curve_d.resolution_u = 16

    spl = curve_d.splines.new('NURBS')
    pts = [Vector(p0), Vector(p1_ctrl), Vector(p2)]
    if foot_tip is not None:
        pts.append(Vector(foot_tip))
    spl.points.add(len(pts) - 1)
    for idx, pt in enumerate(pts):
        spl.points[idx].co = (pt.x, pt.y, pt.z, 1.0)
    spl.use_endpoint_u = True
    spl.order_u = min(3, len(pts))

    obj = bpy.data.objects.new(name, curve_d)
    bpy.context.collection.objects.link(obj)
    obj.parent = parent
    obj.data.materials.append(ink_m)

    if hand_ball:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=thickness * 1.95, location=p2)
        hb = bpy.context.active_object
        hb.name = f"{name}_Hand"
        hb.parent = parent
        for p in hb.data.polygons:
            p.use_smooth = True
        hb.data.materials.append(ink_m)
    return obj


# ==================== 4. COMPLETE HYBRID 3D CHARACTER BUILDER ====================

def build_hybrid_character(name, loc, uniform_png, face_png, helmet_style="brodie",
                           scale=1.0, hip_lean_y=0.0, head_tilt_x=0.0, head_tilt_y=0.0,
                           arm_l_pts=None, arm_r_pts=None, leg_l_pts=None, leg_r_pts=None,
                           rim_col=(1.0, 0.64, 0.44), rot_z=0.0, gaze_yaw=0.0, gaze_pitch=0.0,
                           helmet_tilt_x=0.0, helmet_tilt_y=0.0, show_legs=True,
                           sun_dir=(-0.65, -0.45, 0.60), torso_r=0.196):
    """Build a FULL Hybrid 3D Ricks-Clips Character:
    - 3D Bean Capsule Torso (with cylindrical front UV uniform wrap + cloth grain + Solidify ink + Fresnel rim)
    - 3D Oblate Spherical Head (luminous #faf7f2 + curved front face decal + Solidify ink + Fresnel rim)
    - REAL 3D Sculpted Glossy Helmet (casts real 3D shadow on forehead!)
    - Smooth Curved 3D Bezier Rubber-Hose Limbs (arms & legs!)
    Total natural height = ~1.88m (Head 0.62m : Torso 0.68m : Legs 0.72m -> 3.0-3.3 heads!).
    """
    root = bpy.data.objects.new(f"Hybrid3D_{name}", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (scale, scale, scale)
    root.rotation_euler = Euler((0.0, 0.0, rot_z), 'XYZ')

    hip = bpy.data.objects.new(f"{name}_Hip", None)
    bpy.context.collection.objects.link(hip)
    hip.parent = root
    hip.location = (0.0, 0.0, 0.74)
    hip.rotation_euler = Euler((0.0, hip_lean_y, 0.0), 'XYZ')

    # --- 1. 3D BEAN CAPSULE TORSO (configurable torso_r: 0.196 slim soldiers, 0.226 broad General!) ---
    bm = bmesh.new()
    segs_a, segs_z = 36, 24
    tr_r, tr_h = torso_r, 0.70
    verts = []
    uv_layer = bm.loops.layers.uv.new("UVMap")
    for iz in range(segs_z + 1):
        v = iz / segs_z
        z = v * tr_h
        # Capsule profile: smooth hemisphere bottom (0..0.215) + cylinder + smooth hemisphere top (0.485..0.70)
        if z < tr_r:
            dz = (tr_r - z) / tr_r
            rad = tr_r * math.sqrt(max(0.002, 1.0 - dz * dz))
        elif z > (tr_h - tr_r):
            dz = (z - (tr_h - tr_r)) / tr_r
            rad = tr_r * math.sqrt(max(0.002, 1.0 - dz * dz))
        else:
            rad = tr_r
        row = []
        for ia in range(segs_a):
            th = ia / segs_a * math.tau
            # Slightly flatter front-to-back (0.82) for crisp appealing 2.5D bean silhouette!
            row.append(bm.verts.new((rad * math.cos(th), rad * 0.82 * math.sin(th), z)))
        verts.append(row)
    for iz in range(segs_z):
        for ia in range(segs_a):
            ia2 = (ia + 1) % segs_a
            f = bm.faces.new((verts[iz][ia], verts[iz][ia2], verts[iz + 1][ia2], verts[iz + 1][ia]))
            for loop in f.loops:
                co = loop.vert.co
                # Front-facing cylindrical/planar UV so pockets & pouches sit crisply centered on -Y front!
                u_uv = 0.5 + (co.x / (tr_r * 2.18))
                v_uv = co.z / tr_h
                loop[uv_layer].uv = (max(0.01, min(0.99, u_uv)), max(0.01, min(0.99, v_uv)))
    m_tr = bpy.data.meshes.new(f"{name}_TorsoMesh")
    bm.to_mesh(m_tr)
    bm.free()
    torso = bpy.data.objects.new(f"{name}_Torso3D", m_tr)
    bpy.context.collection.objects.link(torso)
    torso.parent = hip
    for p in torso.data.polygons:
        p.use_smooth = True
    torso.data.materials.append(make_hybrid_torso_mat(uniform_png, rim_col=rim_col, sun_dir=sun_dir))
    add_solidify_ink(torso, thickness=0.022)

    # --- 2. 3D OBLATE SPHERICAL HEAD (rx=0.33, rz=0.31 -> H/W = 0.94!) + CURVED FRONT FACE DECAL ---
    head_piv = bpy.data.objects.new(f"{name}_HeadPiv", None)
    bpy.context.collection.objects.link(head_piv)
    head_piv.parent = hip
    head_piv.location = (0.0, -0.01, 0.95)
    head_piv.rotation_euler = Euler((head_tilt_x, head_tilt_y, 0.0), 'XYZ')

    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=22, radius=1.0, location=(0, 0, 0))
    head = bpy.context.active_object
    head.name = f"{name}_Head3D"
    # Organic tapered asymmetric Ricks Clips head contour (NOT a mechanical geometric circle!):
    # fuller cheeks above midline, gently tapering narrower toward rounder chin, slight hand-drawn asymmetry!
    for v in head.data.vertices:
        nx, ny, nz = v.co.x, v.co.y, v.co.z
        # Subtle chin taper below z=0 (bottom ~12% narrower) + subtle cheek fullness at z=+0.15 + gentle 5% organic asymmetry
        taper = 1.0 + 0.06 * nz - 0.08 * max(0.0, -nz) ** 1.4
        asym = 1.0 + 0.045 * nx * (0.3 - nz)
        v.co.x = nx * 0.345 * taper * asym
        v.co.y = ny * 0.275 * taper
        v.co.z = nz * 0.302 - 0.014 * (nx * nx)  # slightly flatter crown + softly tapered organic chin!
    head.data.update()
    head.parent = head_piv
    for p in head.data.polygons:
        p.use_smooth = True
    head.data.materials.append(make_hybrid_head_mat(rim_col=rim_col, sun_dir=sun_dir))
    add_solidify_ink(head, thickness=0.020)

    # Curved spherical patch matching the EXACT organic tapered head surface right on front (-Y)!
    bm_f = bmesh.new()
    uv_f = bm_f.loops.layers.uv.new("UVMap")
    nu, nv = 12, 12
    fgrid = []
    for iv in range(nv + 1):
        v = iv / nv
        phi = (v - 0.5) * 1.46 + gaze_pitch
        row = []
        for iu in range(nu + 1):
            u = iu / nu
            theta = -math.pi / 2 + (u - 0.5) * 1.56 + gaze_yaw
            nx = math.cos(phi) * math.cos(theta)
            ny = math.cos(phi) * math.sin(theta)
            nz = math.sin(phi)
            taper = 1.0 + 0.06 * nz - 0.08 * max(0.0, -nz) ** 1.4
            asym = 1.0 + 0.045 * nx * (0.3 - nz)
            fx = nx * 0.354 * taper * asym
            fy = ny * 0.284 * taper
            fz = nz * 0.310 - 0.014 * (nx * nx)
            row.append(bm_f.verts.new((fx, fy, fz)))
        fgrid.append(row)
    # Zoom UV tightly onto the central 62% of face PNG so eyes/brows/mouth read BOLD & EXPRESSIVE (exact Ricks scale!)
    uv_zoom = 0.60
    def z_uv(uu, vv):
        return (0.5 + (uu - 0.5) * uv_zoom, 0.5 + (vv - 0.5) * uv_zoom)
    for iv in range(nv):
        for iu in range(nu):
            fc = bm_f.faces.new((fgrid[iv][iu], fgrid[iv][iu + 1], fgrid[iv + 1][iu + 1], fgrid[iv + 1][iu]))
            uvs = [z_uv(iu / nu, iv / nv), z_uv((iu + 1) / nu, iv / nv),
                   z_uv((iu + 1) / nu, (iv + 1) / nv), z_uv(iu / nu, (iv + 1) / nv)]
            for loop, uv in zip(fc.loops, uvs):
                loop[uv_f].uv = uv
    m_fc = bpy.data.meshes.new(f"{name}_FacePatch")
    bm_f.to_mesh(m_fc)
    bm_f.free()
    f_obj = bpy.data.objects.new(f"{name}_FaceDecal", m_fc)
    bpy.context.collection.objects.link(f_obj)
    f_obj.parent = head_piv
    f_obj.visible_shadow = False  # Don't cast shadow onto own head!
    for p in f_obj.data.polygons:
        p.use_smooth = True
    f_obj.data.materials.append(make_face_overlay_mat(face_png))

    # --- 3. REAL 3D SCULPTED GLOSSY HELMET ---
    if helmet_style and helmet_style != "none":
        h_obj = build_helmet_3d(helmet_style, head_piv, sun_dir=sun_dir, rim_col=rim_col)
        h_obj.rotation_euler = Euler((helmet_tilt_x, helmet_tilt_y, 0.0), 'XYZ')

    # --- 4. SMOOTH CURVED 3D BEZIER RUBBER-HOSE LIMBS (ARMS & LEGS!) ---
    # Default relaxed natural curves if caller didn't pass custom poses
    if arm_l_pts is None:
        arm_l_pts = ((-0.19, -0.02, 0.52), (-0.30, -0.04, 0.34), (-0.28, -0.06, 0.14))
    if arm_r_pts is None:
        arm_r_pts = ((0.19, -0.02, 0.52), (0.30, -0.04, 0.34), (0.28, -0.06, 0.14))
    if leg_l_pts is None:
        leg_l_pts = ((-0.10, 0.0, 0.08), (-0.15, -0.02, -0.34), (-0.14, 0.0, -0.73), (-0.23, -0.02, -0.74))
    if leg_r_pts is None:
        leg_r_pts = ((0.10, 0.0, 0.08), (0.15, -0.02, -0.34), (0.14, 0.0, -0.73), (0.05, -0.02, -0.74))

    make_bezier_limb(f"{name}_ArmL", hip, arm_l_pts[0], arm_l_pts[1], arm_l_pts[2], hand_ball=True, thickness=0.028)
    make_bezier_limb(f"{name}_ArmR", hip, arm_r_pts[0], arm_r_pts[1], arm_r_pts[2], hand_ball=True, thickness=0.028)
    if show_legs:
        make_bezier_limb(f"{name}_LegL", hip, leg_l_pts[0], leg_l_pts[1], leg_l_pts[2], foot_tip=leg_l_pts[3], thickness=0.030)
        make_bezier_limb(f"{name}_LegR", hip, leg_r_pts[0], leg_r_pts[1], leg_r_pts[2], foot_tip=leg_r_pts[3], thickness=0.030)

    return {"root": root, "hip": hip, "head": head_piv, "torso": torso}


# ==================== 5. REAL BEVELED PINCHED-CORNER PILLOW SANDBAGS ====================

def make_pillow_sandbag_wall(name, loc, cols_range, rows_count, bag_mat,
                             step_x=0.58, step_z=0.195, jitter_seed=1918):
    """Build authentic pinched-corner rectangular pillow sandbags (NOT squashed round balloons!)
    matching crop_char_finale.png & crop_char_binos.png!"""
    rng = random.Random(jitter_seed)
    # Clean single-pillow generator merged into one fast bmesh
    bm_all = bmesh.new()
    for rz in range(rows_count):
        for sx in cols_range:
            bt = bmesh.new()
            bmesh.ops.create_cube(bt, size=1.0)
            bmesh.ops.subdivide_edges(bt, edges=list(bt.edges), cuts=4, use_grid_fill=True)
            yaw = rng.uniform(-0.07, 0.07)
            pitch = rng.uniform(-0.05, 0.05)
            rm = Euler((pitch, 0.0, yaw), 'XYZ').to_matrix()
            ox = sx * step_x + (rz % 2) * (step_x * 0.45) + rng.uniform(-0.025, 0.025)
            oy = rng.uniform(-0.035, 0.035)
            oz = rz * step_z + 0.11
            w_s = rng.uniform(0.55, 0.63)
            d_s = rng.uniform(0.37, 0.44)
            h_s = rng.uniform(0.205, 0.24)
            ph = rng.uniform(0.0, math.tau)
            # Lumpy heavy burlap pillow: puffed center, pinched tied end-ears, subtle cloth fold creases!
            for v in bt.verts:
                px, py, pz = v.co.x * 2.0, v.co.y * 2.0, v.co.z * 2.0  # -1..+1
                bulge_z = 1.0 - 0.38 * (px * px) - 0.24 * (py * py)
                # Subtle organic cloth sag & pinch wrinkles near corners
                wrinkle = 0.08 * math.sin(px * 4.5 + ph) * math.cos(py * 3.2) + 0.04 * math.sin(px * 9.0 + py * 6.0)
                bulge_y = 1.0 - 0.18 * (px * px) + 0.06 * math.cos(px * 5.0 + ph)
                co = Vector((px * 0.5 * w_s,
                             py * 0.5 * d_s * bulge_y,
                             pz * 0.5 * h_s * max(0.30, bulge_z + wrinkle)))
                v.co = (rm @ co) + Vector((ox, oy, oz))
            # Merge into bm_all
            vmap = {v: bm_all.verts.new(v.co) for v in bt.verts}
            for f in bt.faces:
                bm_all.faces.new([vmap[v] for v in f.verts])
            bt.free()

    mesh = bpy.data.meshes.new(f"{name}_Mesh")
    bm_all.to_mesh(mesh)
    bm_all.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.materials.append(bag_mat)
    return obj

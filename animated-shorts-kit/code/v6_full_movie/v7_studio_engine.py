"""V7 STUDIO CINEMA ENGINE for Blender 5.3 Cycles RTX OPTIX.
Solves ALL 5 root gaps discovered in Forensic Craft Audit (Section 11 of 11_RICKS_MASTER_CRAFT_BIBLE.md):
1. REAL CC0 Studio 3D Assets Loader (20 Poly Haven 1k GLTF studio models: cannon_01, wooden_military_crate,
   ammo_box, Lantern_01, caged_hanging_light, vintage_binocular, bolt_action_rifle_7_62, wooden_table_02,
   WoodenChair_01, bar_chair_round_01, Shelf_01, russian_food_cans_01, stationery_supplies, wooden_ladder...)
   with automatic flush-to-floor pivot normalization and dimension scaling!
2. REAL-LIT HYBRID Principled BSDF Characters (NO unlit Emission=1.0 sticker glow!):
   - Faces, uniforms, helmets & face decals physically RECEIVE real 3D lanterns, bunker bulbs, moonlight,
     golden sun & cast helmet-brim shadows, while keeping crisp warm ambient lift (~10-18%)!
   - Uniforms feature REAL woven linen normal bump + embossed pouch/seam micro-bump!
3. WORLD-SPACE GRIP IK SOLVER (`attach_arm_to_world`) + AUTOMATED MESH CLIPPING AUDITOR (`audit_clipping`):
   - Arms sweep cleanly OUTSIDE torso radius directly onto exact 3D prop grip points (ZERO clipping!).
4. REAL CYCLES OPTICAL DEPTH OF FIELD (`enable_camera_dof`) + VOLUMETRIC MIST (`add_volumetric_mist`) + MOTION BLUR!
5. HERO BEVELED/RIVETED ARCHITECTURE (beveled riveted periscope, riveted steel tree interior, Voronoi bunker)!
"""
import bpy
import bmesh
import math
import os
import sys
import random
from mathutils import Vector, Euler, Matrix
from bpy_extras.object_utils import world_to_camera_view

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
HYBRID_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4"
EXACT_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact"
for p in (MOVIE_DIR, HYBRID_DIR, EXACT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import v6_core as v6
import v4_hybrid_rig as rig
import v2_assets as a

ASSETS_3D_DIR = os.path.join(MOVIE_DIR, "assets_3d")
V6_TEX_DIR = os.path.join(MOVIE_DIR, "textures")
CC0_TEX_DIR = os.path.join(HYBRID_DIR, "assets_cc0")
rig.TEX_DIR = V6_TEX_DIR


# ==================== 1. STUDIO CC0 3D MODEL LOADER (FLUSH PIVOT + NORMALIZED SCALE) ====================

def load_v7_asset(asset_id, name=None, loc=(0, 0, 0), rot_deg=(0, 0, 0),
                  target_height=None, target_max_dim=None, scale_mult=1.0,
                  darken_mult=1.0, rough_add=0.0):
    """Import a real CC0 Poly Haven GLTF 3D model, center its XY & set bottom Z=0.0 flush,
    normalize to target_height or target_max_dim, and position cleanly in world space!"""
    adir = os.path.join(ASSETS_3D_DIR, asset_id)
    gltf_path = None
    if os.path.isdir(adir):
        for fn in os.listdir(adir):
            if fn.endswith(".gltf") or fn.endswith(".glb"):
                gltf_path = os.path.join(adir, fn)
                break
    if not gltf_path:
        print(f"V7_ASSET_MISSING: {asset_id}")
        return None

    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=gltf_path)
    added = [o for o in bpy.data.objects if o not in before]
    if not added:
        return None

    # Compute exact world bounding box across all imported mesh children
    bpy.context.view_layer.update()
    min_v = Vector((1e9, 1e9, 1e9))
    max_v = Vector((-1e9, -1e9, -1e9))
    meshes = [o for o in added if o.type == 'MESH']
    for mo in meshes:
        for corner in mo.bound_box:
            wc = mo.matrix_world @ Vector(corner)
            min_v.x = min(min_v.x, wc.x); max_v.x = max(max_v.x, wc.x)
            min_v.y = min(min_v.y, wc.y); max_v.y = max(max_v.y, wc.y)
            min_v.z = min(min_v.z, wc.z); max_v.z = max(max_v.z, wc.z)

    size = max_v - min_v
    center_xy = Vector(((min_v.x + max_v.x) * 0.5, (min_v.y + max_v.y) * 0.5, min_v.z))

    # Create clean pivot parent at floor center!
    root = bpy.data.objects.new(name or f"V7_{asset_id}", None)
    bpy.context.collection.objects.link(root)

    # Create offset sub-parent to shift geometry so bottom sits at local (0,0,0)
    offset_p = bpy.data.objects.new(f"{root.name}_Off", None)
    bpy.context.collection.objects.link(offset_p)
    offset_p.parent = root
    offset_p.location = -center_xy

    for o in added:
        if o.parent is None:
            o.parent = offset_p

    # Normalize scale cleanly
    s = 1.0
    if target_height is not None and size.z > 1e-4:
        s = target_height / size.z
    elif target_max_dim is not None and max(size.x, size.y, size.z) > 1e-4:
        s = target_max_dim / max(size.x, size.y, size.z)
    s *= scale_mult

    root.location = Vector(loc)
    root.rotation_euler = Euler(tuple(math.radians(v) for v in rot_deg), 'XYZ')
    root.scale = (s, s, s)

    # Optional roughness / brightness harmonization for Ricks Clips visual cohesion
    if abs(darken_mult - 1.0) > 1e-3 or abs(rough_add) > 1e-3:
        seen_m = set()
        for mo in meshes:
            for slot in mo.material_slots:
                m = slot.material
                if m and m.use_nodes and m not in seen_m:
                    seen_m.add(m)
                    for nd in m.node_tree.nodes:
                        if nd.type == 'BSDF_PRINCIPLED':
                            if abs(rough_add) > 1e-3 and not nd.inputs["Roughness"].is_linked:
                                nd.inputs["Roughness"].default_value = max(0.05, min(1.0, nd.inputs["Roughness"].default_value + rough_add))
                            if abs(darken_mult - 1.0) > 1e-3 and nd.inputs["Base Color"].is_linked:
                                src = nd.inputs["Base Color"].links[0].from_socket
                                hsv = m.node_tree.nodes.new("ShaderNodeHueSaturation")
                                hsv.inputs["Value"].default_value = darken_mult
                                m.node_tree.links.new(src, hsv.inputs["Color"])
                                m.node_tree.links.new(hsv.outputs["Color"], nd.inputs["Base Color"])
    bpy.context.view_layer.update()
    return root


def load_v7_clean_poles(name="V9_CC0UtilityPoles", loc=(0, 0, 0), rot_deg=(0, 0, 0), target_height=5.0, darken_mult=0.55):
    """Load `modular_electricity_poles` keeping ONLY the 3 assembled wooden utility poles (`preset_01/02/03`)
    and deleting all floating spare crossarm/insulator showcase parts!"""
    root = load_v7_asset("modular_electricity_poles", name, loc=loc, rot_deg=rot_deg, target_height=target_height, darken_mult=darken_mult)
    if root is None:
        return None
    def _walk(o):
        res = [o]
        for c in list(o.children):
            res.extend(_walk(c))
        return res
    for o in _walk(root):
        if o.type == 'MESH' and not o.name.startswith("preset_"):
            bpy.data.objects.remove(o, do_unlink=True)
    return root


# ==================== 2. REAL-LIT HYBRID PRINCIPLED BSDF CHARACTER SHADERS (NO UNLIT EMISSION!) ====================

def _make_v7_reallit_head_mat(ambient_floor=(0.16, 0.16, 0.18), rim_col=(1.0, 0.72, 0.36), rim_str=0.14):
    """REAL-LIT Ricks Clips 3D White Head:
    - Uses true Cycles Principled BSDF (receives REAL 3D lanterns, bunker bulbs, moonlight, cast helmet shadows!)
    - Tiny scene-tinted ambient floor (14-20%) keeps whites appealing without EVER glowing unnaturally in the dark!"""
    tag = f"{int(ambient_floor[0]*100)}_{int(ambient_floor[2]*100)}"
    name = f"V7_RealLitHead_{tag}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.985, 0.975, 0.96, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.86
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.10
    if "Subsurface Weight" in bsdf.inputs:
        bsdf.inputs["Subsurface Weight"].default_value = 0.08
    if "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*ambient_floor, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 1.0

    # Gentle Fresnel warm rim accent (subtle, reacts with real lighting!)
    if rim_str > 0.0:
        lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.25
        rmp = nt.nodes.new("ShaderNodeValToRGB")
        rmp.color_ramp.elements[0].position = 0.62; rmp.color_ramp.elements[0].color = (0, 0, 0, 1)
        rmp.color_ramp.elements[1].position = 0.90; rmp.color_ramp.elements[1].color = (rim_str, rim_str, rim_str, 1)
        nt.links.new(lw.outputs["Facing"], rmp.inputs["Fac"])
        em_r = nt.nodes.new("ShaderNodeEmission")
        em_r.inputs["Color"].default_value = (*rim_col, 1.0)
        nt.links.new(rmp.outputs["Color"], em_r.inputs["Strength"])
        add_s = nt.nodes.new("ShaderNodeAddShader")
        nt.links.new(bsdf.outputs["BSDF"], add_s.inputs[0])
        nt.links.new(em_r.outputs["Emission"], add_s.inputs[1])
        nt.links.new(add_s.outputs["Shader"], out.inputs["Surface"])
    else:
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def _make_v7_reallit_face_mat(face_png, ambient_floor=(0.14, 0.14, 0.16)):
    """REAL-LIT Transparent Face Overlay: white eyes & teeth physically react to lanterns/moonlight/shadows!"""
    tag = f"{face_png}_{int(ambient_floor[0]*100)}_{int(ambient_floor[2]*100)}"
    name = f"V7_RealLitFace_{tag}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(os.path.join(V6_TEX_DIR, face_png), check_existing=True)
    tx.extension = 'CLIP'

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.92
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.02
    if "Emission Color" in bsdf.inputs:
        # Multiply texture * ambient floor so dark ink lines stay pure dark while white eyes get gentle scene floor!
        mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
        mul.inputs["Factor"].default_value = 1.0
        nt.links.new(tx.outputs["Color"], mul.inputs["A"])
        mul.inputs["B"].default_value = (*ambient_floor, 1.0)
        nt.links.new(mul.outputs["Result"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 1.0

    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(tx.outputs["Alpha"], mix.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[1])
    nt.links.new(bsdf.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


def _make_v7_reallit_torso_mat(uni_png, ambient_floor=(0.08, 0.08, 0.10)):
    """REAL-LIT Woven-Fabric 3D Uniform Shader:
    - True Cycles Principled BSDF receiving 100% real scene lights & cast shadows!
    - Real Poly Haven `rough_linen` fabric normal map + embossed pocket/belt micro-bump! (NOT flat PNG sticker!)"""
    tag = f"{uni_png}_{int(ambient_floor[0]*100)}_{int(ambient_floor[2]*100)}"
    name = f"V7_RealLitTorso_{tag}"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(os.path.join(V6_TEX_DIR, uni_png), check_existing=True)

    # Real woven wool/linen cloth texture + bump so uniform feels like 3D sculpted fabric!
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (7.5, 7.5, 7.5)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    t_nor = nt.nodes.new("ShaderNodeTexImage")
    t_nor.image = bpy.data.images.load(os.path.join(CC0_TEX_DIR, "rough_linen_nor_gl_1k.jpg"), check_existing=True)
    try: t_nor.image.colorspace_settings.name = 'Non-Color'
    except Exception: pass
    nt.links.new(mp.outputs["Vector"], t_nor.inputs["Vector"])

    nmap = nt.nodes.new("ShaderNodeNormalMap"); nmap.inputs["Strength"].default_value = 0.24
    nt.links.new(t_nor.outputs["Color"], nmap.inputs["Color"])

    # Subtle height emboss from pockets/belt/buttons so they catch real specular edges!
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.14; bmp.inputs["Distance"].default_value = 0.008
    nt.links.new(tx.outputs["Color"], bmp.inputs["Height"])
    nt.links.new(nmap.outputs["Normal"], bmp.inputs["Normal"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.80
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.16
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    if "Emission Color" in bsdf.inputs:
        mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
        mul.inputs["Factor"].default_value = 1.0
        nt.links.new(tx.outputs["Color"], mul.inputs["A"])
        mul.inputs["B"].default_value = (*ambient_floor, 1.0)
        nt.links.new(mul.outputs["Result"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 1.0

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def _make_v7_reallit_helmet_mat(name, col_rgb, metallic=0.35, rough=0.32, coat=0.45):
    """REAL-LIT Painted Metallic 3D Helmet BSDF (catches real sky, lantern & bunker bulb highlights + casts real brim shadow!)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 24.0; n.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = (col_rgb[0] * 0.86, col_rgb[1] * 0.86, col_rgb[2] * 0.86, 1.0)
    mix.inputs["B"].default_value = (min(1.0, col_rgb[0] * 1.15), min(1.0, col_rgb[1] * 1.15), min(1.0, col_rgb[2] * 1.15), 1.0)
    nt.links.new(n.outputs["Fac"], mix.inputs["Factor"])
    nt.links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])

    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = rough
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = 0.16
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.04
    nt.links.new(n.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


# ==================== 3. V7 REAL-LIT CHARACTER + WORLD-SPACE GRIP IK SOLVER ====================

def build_v7_char(name, loc, uniform_png, face_png, helmet_style="brodie",
                  scale=1.0, hip_lean_y=0.0, head_tilt_x=0.0, head_tilt_y=0.0,
                  arm_l_world=None, arm_r_world=None, arm_l_pts=None, arm_r_pts=None,
                  leg_l_pts=None, leg_r_pts=None, rot_z=0.0, gaze_yaw=0.0, gaze_pitch=0.0,
                  helmet_tilt_x=0.0, helmet_tilt_y=0.0, show_legs=True, torso_r=0.196,
                  ambient_floor=(0.14, 0.14, 0.16), rim_col=(1.0, 0.72, 0.36), rim_str=0.10,
                  elbow_out_l=0.18, elbow_out_r=0.18, extra_faces=None):
    """Build a TRUE REAL-LIT V7 Hybrid-3D Ricks-Clips Character:
    - Sleek 2.5D bean capsule torso w/ crisp hand-drawn uniform ink art + woven cloth micro-bump,
      clean luminous white oval head, glossy stylized 3D helmets, and expressive rubber-hose limbs!
    - Supports WORLD-SPACE GRIP IK (`arm_l_world`, `arm_r_world`) with ZERO clipping!"""
    ch = v6.build_v6_char(
        name=name, loc=loc, uniform_png=uniform_png, face_png=face_png, helmet_style=helmet_style,
        scale=scale, hip_lean_y=hip_lean_y, head_tilt_x=head_tilt_x, head_tilt_y=head_tilt_y,
        arm_l_pts=arm_l_pts, arm_r_pts=arm_r_pts, leg_l_pts=leg_l_pts, leg_r_pts=leg_r_pts,
        rot_z=rot_z, gaze_yaw=gaze_yaw, gaze_pitch=gaze_pitch,
        helmet_tilt_x=helmet_tilt_x, helmet_tilt_y=helmet_tilt_y, show_legs=show_legs,
        torso_r=torso_r, extra_faces=extra_faces,
    )

    # 1. Upgrade Head, Face, Torso & Helmet materials to REAL-LIT Cycles Principled BSDF!
    head_m = _make_v7_reallit_head_mat(ambient_floor=ambient_floor, rim_col=rim_col, rim_str=rim_str)
    torso_m = _make_v7_reallit_torso_mat(uniform_png, ambient_floor=(ambient_floor[0]*0.65, ambient_floor[1]*0.65, ambient_floor[2]*0.65))
    brodie_m = _make_v7_reallit_helmet_mat("V7_BrodieRealLit", (0.20, 0.21, 0.08), metallic=0.32, rough=0.34, coat=0.45)
    stahl_m = _make_v7_reallit_helmet_mat("V7_StahlhelmRealLit", (0.18, 0.21, 0.26), metallic=0.42, rough=0.30, coat=0.42)
    kepi_c = _make_v7_reallit_helmet_mat("V7_KepiClothRealLit", (0.26, 0.30, 0.36), metallic=0.05, rough=0.72, coat=0.05)

    if ch["torso"].data.materials:
        ch["torso"].data.materials[0] = torso_m
    for o in ch["head"].children:
        if o.name.endswith("_Head3D") and o.data.materials:
            o.data.materials[0] = head_m
        elif o.name.endswith("_FaceDecal") or "_Face_" in o.name:
            f_png = face_png
            for k_png, f_obj in ch.get("faces", {}).items():
                if f_obj == o:
                    f_png = k_png
                    break
            o.data.materials.clear()
            o.data.materials.append(_make_v7_reallit_face_mat(f_png, ambient_floor=ambient_floor))
    if "helmet" in ch and ch["helmet"]:
        for ho in ch["helmet"].children_recursive:
            if ho.type == 'MESH' and ho.data.materials:
                if "Brodie" in ho.name:
                    ho.data.materials[0] = brodie_m
                elif "Stahlhelm" in ho.name:
                    ho.data.materials[0] = stahl_m
                elif helmet_style == "kepi" and "Crown" not in ho.name and ho.data.materials[0].name.startswith("V6_KepiCloth"):
                    ho.data.materials[0] = kepi_c

    # 2. WORLD-SPACE GRIP IK: Rebuild Left / Right Arm cleanly targeting exact 3D world grip with ZERO torso clipping!
    bpy.context.view_layer.update()
    inv_hip = ch["hip"].matrix_world.inverted()
    for side, world_tgt, e_out in [("ArmL", arm_l_world, elbow_out_l), ("ArmR", arm_r_world, elbow_out_r)]:
        if world_tgt is None:
            continue
        for old in list(ch["hip"].children):
            if old.name.startswith(f"{name}_{side}"):
                bpy.data.objects.remove(old, do_unlink=True)
        sgn = -1.0 if side == "ArmL" else 1.0
        p0 = Vector((sgn * (torso_r * 0.96), -0.02, 0.50))
        p2 = inv_hip @ Vector(world_tgt)
        mid = (p0 + p2) * 0.5
        mid.x += sgn * e_out
        mid.y = min(mid.y, -torso_r - 0.08)
        mid.z -= 0.08
        rig.make_bezier_limb(f"{name}_{side}", ch["hip"], p0, mid, p2, hand_ball=True, thickness=0.028)

    bpy.context.view_layer.update()
    return ch


def get_world_aabb(root_obj):
    """Return exact (min_v, max_v, size) world-space bounding box across root_obj and all MESH descendants."""
    bpy.context.view_layer.update()
    meshes = [o for o in ([root_obj] + list(root_obj.children_recursive)) if o.type == 'MESH']
    if not meshes:
        p = root_obj.matrix_world.translation.copy()
        return p, p, Vector((0, 0, 0))
    min_v = Vector((1e9, 1e9, 1e9))
    max_v = Vector((-1e9, -1e9, -1e9))
    for mo in meshes:
        for c in mo.bound_box:
            wc = mo.matrix_world @ Vector(c)
            min_v.x = min(min_v.x, wc.x); max_v.x = max(max_v.x, wc.x)
            min_v.y = min(min_v.y, wc.y); max_v.y = max(max_v.y, wc.y)
            min_v.z = min(min_v.z, wc.z); max_v.z = max(max_v.z, wc.z)
    return min_v, max_v, max_v - min_v


def audit_scene_clipping(char_list, obstacle_names):
    """Gate P3-Clip (Automated Zero-Clipping Auditor):
    Detects if any character torso penetrates solid scene props (>3.5cm), strictly ignoring
    the character's own child meshes and volumetric mist boxes!"""
    bpy.context.view_layer.update()
    def world_aabb(obj):
        pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
        return Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))), \
               Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))

    # Collect every object belonging to any character hierarchy so a character NEVER self-matches!
    all_char_objs = set()
    for ch in char_list:
        all_char_objs.add(ch["root"])
        for c in ch["root"].children_recursive:
            all_char_objs.add(c)

    obs_objs = []
    for o in bpy.data.objects:
        if o.type != 'MESH' or o in all_char_objs or o.hide_viewport or o.hide_render:
            continue
        if any(sk in o.name for sk in ("Mist", "Cloud", "Halo", "Vol", "Smoke", "Fire", "Plume", "Pop", "Eject", "Jet", "Spark")):
            continue
        if any(k in o.name for k in obstacle_names):
            obs_objs.append((o, *world_aabb(o)))

    warnings = []
    deps = bpy.context.evaluated_depsgraph_get()
    for ch in char_list:
        t_obj = ch["torso"]
        t_min, t_max = world_aabb(t_obj)
        t_center = (t_min + t_max) * 0.5
        t_rad_xy = max(0.08, min(t_max.x - t_min.x, t_max.y - t_min.y) * 0.44)
        # Shrink torso AABB by 3cm ink outline margin
        t_min_s = t_min + Vector((0.03, 0.03, 0.03)); t_max_s = t_max - Vector((0.03, 0.03, 0.03))
        for obs, o_min, o_max in obs_objs:
            ox = min(t_max_s.x, o_max.x) - max(t_min_s.x, o_min.x)
            oy = min(t_max_s.y, o_max.y) - max(t_min_s.y, o_min.y)
            oz = min(t_max_s.z, o_max.z) - max(t_min_s.z, o_min.z)
            if not (ox > 0.035 and oy > 0.035 and oz > 0.035):
                continue
            # True surface-distance verification (correctly handles hollow concave shells like SteelWall & flared trunks!)
            ev_obs = obs.evaluated_get(deps)
            inv_m = ev_obs.matrix_world.inverted()
            # Sample 3 vertical core spine points along the torso against actual evaluated surface geometry
            min_clear = 1e9
            for z_f in (0.25, 0.50, 0.78):
                pt_w = Vector((t_center.x, t_center.y, t_min.z + (t_max.z - t_min.z) * z_f))
                hit, loc_l, _, _ = ev_obs.closest_point_on_mesh(inv_m @ pt_w)
                if hit:
                    d_w = (ev_obs.matrix_world @ loc_l - pt_w).length
                    min_clear = min(min_clear, d_w)
            # Only flag real penetration when the obstacle surface physically enters inside the torso radius!
            if min_clear < t_rad_xy - 0.025:
                warnings.append(
                    f"CLIPPING: {t_obj.name} <-> {obs.name} (surface_dist={min_clear:.2f}m < torso_r={t_rad_xy:.2f}m)"
                )
    if not warnings:
        print("GATE_P3_CLIP: PASS (0 torso/prop intersections!)")
    else:
        for w in warnings:
            print("GATE_P3_CLIP_FAIL:", w)
    return warnings


def audit_floating_and_grounding(surface_z, prop_roots, surface_bounds_xy=None, max_gap=0.030, label="Surface"):
    """Gate P1 (Grounding & Surface-Bounds Auditor):
    Checks EVERY MESH descendant of prop_roots (catching floating sub-meshes like stationery pens!):
    - Fails if ANY prop root (or disconnected sub-mesh) floats > max_gap above surface_z!
    - Fails if surface_bounds_xy=(xmin, xmax, ymin, ymax) is given and ANY prop overhangs past the edge!"""
    bpy.context.view_layer.update()
    warnings = []
    for root in prop_roots:
        if root is None:
            continue
        r_min, r_max, _ = get_world_aabb(root)
        gap = r_min.z - surface_z
        if gap > max_gap:
            warnings.append(f"FLOATING_ROOT: {root.name} min_z={r_min.z:.3f} > surface_z={surface_z:.3f} (+{gap:.3f}m)")
        if surface_bounds_xy is not None:
            xmin, xmax, ymin, ymax = surface_bounds_xy
            tol = 0.015
            if r_min.x < xmin - tol or r_max.x > xmax + tol or r_min.y < ymin - tol or r_max.y > ymax + tol:
                warnings.append(
                    f"OVERHANG: {root.name} XY=[{r_min.x:.2f}..{r_max.x:.2f}, {r_min.y:.2f}..{r_max.y:.2f}] "
                    f"exceeds bounds [{xmin:.2f}..{xmax:.2f}, {ymin:.2f}..{ymax:.2f}]"
                )
        # Physical connected-support check across child sub-meshes:
        # Catches disconnected levitating sub-meshes (like floating pens in stationery_supplies) while
        # correctly passing structurally attached assemblies (cannon barrels on wheels, crate lids on crates)!
        child_meshes = [o for o in root.children_recursive if o.type == 'MESH']
        if len(child_meshes) > 1:
            boxes = [(mo, *get_world_aabb(mo)[:2]) for mo in child_meshes]
            supported = set()
            for idx, (mo, bmin, bmax) in enumerate(boxes):
                if bmin.z <= surface_z + max_gap + 0.02:
                    supported.add(idx)
            # Propagate structural support through touching / intersecting sibling AABBs
            changed = True
            pad_c = 0.035
            while changed:
                changed = False
                for i, (_, mn_i, mx_i) in enumerate(boxes):
                    if i in supported:
                        continue
                    for j in list(supported):
                        _, mn_j, mx_j = boxes[j]
                        if (mn_i.x <= mx_j.x + pad_c and mx_i.x >= mn_j.x - pad_c and
                            mn_i.y <= mx_j.y + pad_c and mx_i.y >= mn_j.y - pad_c and
                            mn_i.z <= mx_j.z + pad_c and mx_i.z >= mn_j.z - pad_c):
                            supported.add(i)
                            changed = True
                            break
            for i, (mo, bmin, _) in enumerate(boxes):
                if i not in supported:
                    warnings.append(f"FLOATING_DISCONNECTED_SUBMESH: {mo.name} (in {root.name}) min_z={bmin.z:.3f} (+{bmin.z-surface_z:.3f}m)")
    if not warnings:
        print(f"GATE_P1_GROUND[{label}]: PASS ({len(prop_roots)} props flush & within bounds!)")
    else:
        for w in warnings:
            print(f"GATE_P1_GROUND_FAIL[{label}]:", w)
    return warnings


def audit_character_anatomy(char_list, cam):
    """Gate P2 (Anatomy Completeness Auditor):
    Projects each character's sub-hip leg zone into camera NDC; FAILS if show_legs=False
    (missing LegL/LegR) while the space below the character's hip is visible in the frame!"""
    bpy.context.view_layer.update()
    sc = bpy.context.scene
    warnings = []
    for ch in char_list:
        has_legs = any("Leg" in o.name for o in ch["hip"].children) or any("Leg" in o.name for o in ch["root"].children)
        if has_legs:
            continue
        hip_w = ch["hip"].matrix_world.translation
        knee_w = hip_w + Vector((0.0, 0.0, -0.42))
        ndc = world_to_camera_view(sc, cam, knee_w)
        if ndc.z > 0.1 and -0.05 <= ndc.x <= 1.05 and 0.0 <= ndc.y <= 0.98:
            warnings.append(f"MISSING_LEGS: {ch['root'].name} has show_legs=False while knee is visible in frame (NDC={ndc.x:.2f},{ndc.y:.2f})!")
    if not warnings:
        print(f"GATE_P2_ANATOMY: PASS ({len(char_list)} chars anatomically complete in frame!)")
    else:
        for w in warnings:
            print("GATE_P2_ANATOMY_FAIL:", w)
    return warnings


def audit_prop_orientation(obj, expected_forward_xy, local_forward=(1.0, 0.0, 0.0), min_dot=0.70, label=None):
    """Gate P3-Orient (Directional Prop Facing Auditor):
    Verifies cannons/vehicles/mirrors point toward expected_forward_xy (prevents 180-deg reversed cannons!)."""
    bpy.context.view_layer.update()
    nm = label or obj.name
    w_dir = (obj.matrix_world.to_3x3() @ Vector(local_forward))
    w_xy = Vector((w_dir.x, w_dir.y)).normalized()
    e_xy = Vector((expected_forward_xy[0], expected_forward_xy[1])).normalized()
    dp = w_xy.dot(e_xy)
    if dp < min_dot:
        msg = f"WRONG_ORIENTATION: {nm} world_fwd_xy=({w_xy.x:.2f},{w_xy.y:.2f}) vs expected=({e_xy.x:.2f},{e_xy.y:.2f}) dot={dp:.2f} < {min_dot}"
        print("GATE_P3_ORIENT_FAIL:", msg)
        return [msg]
    print(f"GATE_P3_ORIENT[{nm}]: PASS (dot={dp:.2f}, fwd_xy=({w_xy.x:.2f},{w_xy.y:.2f}))")
    return []


# ==================== 4. REAL CYCLES OPTICAL DOF + VOLUMETRIC MIST + MOTION BLUR ====================

def enable_camera_dof(cam, focus_world_pt, fstop=2.8, blades=6):
    """Enable genuine Cycles optical bokeh Depth-of-Field locked onto the hero character/subject!"""
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (Vector(focus_world_pt) - cam.location).length
    cam.data.dof.aperture_fstop = fstop
    cam.data.dof.aperture_blades = blades
    return cam


def add_volumetric_mist(name="V7_NightMist", loc=(0, 6.0, 2.2), scale=(22.0, 18.0, 4.8),
                        density=0.024, col=(0.56, 0.64, 0.80), anisotropy=0.55):
    """Localized Cycles Principled Volume mist box -> creates REAL glowing light halos around lanterns & moon!"""
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    box = bpy.context.active_object; box.name = name; box.scale = scale
    m = bpy.data.materials.new(f"{name}_VolMat")
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*col, 1.0)
    vol.inputs["Density"].default_value = density
    vol.inputs["Anisotropy"].default_value = anisotropy
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
    box.data.materials.append(m)
    return box


# ==================== 5. HERO BEVELED / RIVETED ARCHITECTURAL STUDIO PROPS ====================

def make_v7_periscope_studio(name="V7_StudioPeriscope", loc=(-0.12, 0.55, 1.38),
                             rot_z=-0.30, mirror_pitch=0.04):
    """High-craft beveled sheet-metal WW1 trench periscope with bolted flanges, weathered patina,
    riveted dark bezel, overhanging visor hood, and TRUE Cycles optical mirror! (f0805 REF!)"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = Euler((0.0, 0.0, rot_z), 'XYZ')

    # Clean painted military pale blue-grey steel with subtle rust patina (matching f0805 REF!)
    body_m = bpy.data.materials.new(f"{name}_PatinaSteel")
    body_m.use_nodes = True; nt = body_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 5.5; n1.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])
    rmp = nt.nodes.new("ShaderNodeValToRGB")
    rmp.color_ramp.elements[0].position = 0.24; rmp.color_ramp.elements[0].color = (0.38, 0.22, 0.14, 1.0)
    em = rmp.color_ramp.elements.new(0.36); em.color = (0.58, 0.68, 0.76, 1.0)
    rmp.color_ramp.elements[-1].position = 0.78; rmp.color_ramp.elements[-1].color = (0.72, 0.80, 0.86, 1.0)
    nt.links.new(n1.outputs["Fac"], rmp.inputs["Fac"])
    nt.links.new(rmp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Metallic"].default_value = 0.40; bsdf.inputs["Roughness"].default_value = 0.34
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.04
    nt.links.new(n1.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    trim_m = _make_v7_reallit_helmet_mat(f"{name}_DarkBezel", (0.16, 0.15, 0.12), metallic=0.62, rough=0.38, coat=0.22)
    bolt_m = _make_v7_reallit_helmet_mat(f"{name}_BoltSteel", (0.36, 0.40, 0.44), metallic=0.85, rough=0.28, coat=0.20)

    mir_m = bpy.data.materials.new(f"{name}_OpticalMirror")
    mir_m.use_nodes = True; nt = mir_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.99, 0.995, 1.0, 1.0)
    bsdf.inputs["Metallic"].default_value = 1.0; bsdf.inputs["Roughness"].default_value = 0.004
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    def beveled_box(nm, pl, ps, mat, rot=(0, 0, 0), bev=0.016):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        o = bpy.context.active_object; o.name = f"{name}_{nm}"; o.parent = root
        o.scale = ps; o.rotation_euler = Euler(rot, 'XYZ')
        bm_o = o.modifiers.new("Bevel", 'BEVEL'); bm_o.width = bev; bm_o.segments = 3
        for p in o.data.polygons: p.use_smooth = True
        o.data.materials.append(mat)
        return o

    # Tapered beveled lower shaft + main angled box (cleanly BEHIND mirror plane y=-0.16!) + rain visor hood + recessed 4-piece beveled bezel!
    beveled_box("Shaft", (0.0, 0.28, -0.78), (0.86, 0.54, 1.38), body_m, bev=0.018)
    beveled_box("Head",  (0.0, 0.34, 0.26),  (0.98, 0.72, 0.94), body_m, rot=(-0.10, 0, 0), bev=0.020)
    beveled_box("Hood",  (0.0, -0.14, 0.76), (1.08, 1.30, 0.055), trim_m, rot=(-0.05, 0, 0), bev=0.010)

    # 4 crisp mitered dark bezel rails around the recessed mirror (gives real 3D recessed glass depth!)
    beveled_box("BezelTop", (0.0, -0.13, 0.68),  (1.00, 0.14, 0.09), trim_m, rot=(-0.10, 0, 0), bev=0.010)
    beveled_box("BezelBot", (0.0, -0.19, -0.14), (1.00, 0.14, 0.10), trim_m, rot=(-0.10, 0, 0), bev=0.010)
    beveled_box("BezelL",   (-0.46, -0.16, 0.27),(0.09, 0.14, 0.88), trim_m, rot=(-0.10, 0, 0), bev=0.010)
    beveled_box("BezelR",   (0.46, -0.16, 0.27), (0.09, 0.14, 0.88), trim_m, rot=(-0.10, 0, 0), bev=0.010)

    # Physical 3D hex rivets along side steel plates!
    for rz in (-0.35, 0.05, 0.45):
        for sx in (-0.49, 0.49):
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.022, depth=0.03, location=(sx, 0.16, rz))
            rv = bpy.context.active_object; rv.parent = root; rv.rotation_euler = Euler((0, math.pi / 2, 0), 'XYZ')
            rv.data.materials.append(bolt_m)

    # True Cycles Optical Mirror seated cleanly IN FRONT of Head box (`y=-0.165`) inside dark bezel!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -0.165, 0.27))
    mir = bpy.context.active_object; mir.name = f"{name}_Mirror"; mir.parent = root
    mir.scale = (0.84, 0.76, 1.0)
    mir.rotation_euler = Euler((math.pi / 2 + mirror_pitch, 0, 0), 'XYZ')
    mir.data.materials.append(mir_m)
    return root, mir


def make_v7_wall_seat_bracket(name="V7_WallSeat", loc=(0.24, 0.02, 0.56), wall_y=0.76):
    """Authentic wall-mounted red-brown curved leather perch seat on a bolted black-steel A-frame bracket
    anchored flush into the riveted steel tree wall (EXACT f1835 REF — ZERO floating bar stool!)."""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = loc

    leather_m = _make_v7_reallit_helmet_mat(f"{name}_Leather", (0.58, 0.22, 0.14), metallic=0.08, rough=0.38, coat=0.32)
    steel_m = _make_v7_reallit_helmet_mat(f"{name}_BlackSteel", (0.07, 0.07, 0.08), metallic=0.82, rough=0.34, coat=0.15)
    bolt_m = _make_v7_reallit_helmet_mat(f"{name}_Bolt", (0.42, 0.44, 0.48), metallic=0.90, rough=0.24, coat=0.20)

    # Ergonomic rounded leather saddle cushion (flush under spotter hip!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.22, depth=0.075, location=(0.0, 0.0, 0.0))
    pad = bpy.context.active_object; pad.name = f"{name}_Cushion"; pad.parent = root
    pad.scale = (1.18, 0.92, 1.0)
    bv = pad.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.024; bv.segments = 3
    for p in pad.data.polygons: p.use_smooth = True
    pad.data.materials.append(leather_m)

    # Under-seat vertical central support post
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.032, depth=0.34, location=(0.0, 0.0, -0.19))
    pst = bpy.context.active_object; pst.name = f"{name}_Post"; pst.parent = root
    pst.data.materials.append(steel_m)

    # Wall anchor plate bolted directly onto the curved steel cylinder wall behind seat!
    dy_wall = max(0.32, wall_y - loc[1])
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, dy_wall - 0.02, -0.14))
    wp = bpy.context.active_object; wp.name = f"{name}_WallPlate"; wp.parent = root
    wp.scale = (0.20, 0.04, 0.44); wp.data.materials.append(steel_m)

    # Horizontal top arm + angled diagonal strut forming rigid triangular A-frame wall mount!
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.024, depth=dy_wall, location=(0.0, dy_wall * 0.5, -0.05))
    h_arm = bpy.context.active_object; h_arm.name = f"{name}_TopArm"; h_arm.parent = root
    h_arm.rotation_euler = Euler((math.pi / 2, 0.0, 0.0), 'XYZ'); h_arm.data.materials.append(steel_m)

    strut_len = math.hypot(dy_wall, 0.28)
    strut_ang = math.atan2(0.28, dy_wall)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.022, depth=strut_len, location=(0.0, dy_wall * 0.5, -0.19))
    diag = bpy.context.active_object; diag.name = f"{name}_DiagStrut"; diag.parent = root
    diag.rotation_euler = Euler((math.pi / 2 - strut_ang, 0.0, 0.0), 'XYZ'); diag.data.materials.append(steel_m)

    # Side triangular braces visible from front camera (exact f1835 silhouette!)
    for sx in (-0.16, 0.04):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, 0.08, -0.14))
        sb = bpy.context.active_object; sb.name = f"{name}_BracketBar"; sb.parent = root
        sb.scale = (0.032, 0.035, 0.30); sb.data.materials.append(steel_m)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.06, 0.08, -0.18))
    d2 = bpy.context.active_object; d2.name = f"{name}_CrossBrace"; d2.parent = root
    d2.scale = (0.28, 0.030, 0.030); d2.rotation_euler = Euler((0.0, -0.78, 0.0), 'XYZ'); d2.data.materials.append(steel_m)

    for bz in (-0.02, -0.26):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.014, location=(-0.16, 0.05, bz))
        b = bpy.context.active_object; b.parent = root; b.data.materials.append(bolt_m)
    return root


def make_v7_bunker_studio(name="V7_StudioBunker", loc=(0, 0, 0)):
    """Studio-grade Underground Bunker (V7.2 Physically Grounded Edition):
    - Exact measured `wooden_table_02` tabletop footprint -> parchment map strictly INSIDE wooden edges!
    - ZERO floating `stationery_supplies`! Replaced with flush wooden pointer sticks, brass-capped glass inkwell,
      sculpted helmeted miniature toy soldiers on circular pedestals & mini braided tree on green pedestal!
    - Painted colorful tin canisters + ammo crate + spare Stahlhelm resting flush on back wall shelf!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root); root.location = loc

    wood_wall = v6.make_pbr_planks_mat(f"{name}_WallPlanks", tint=(0.54, 0.36, 0.20))
    corr_m = _make_v7_reallit_helmet_mat(f"{name}_GalvCorr", (0.52, 0.56, 0.62), metallic=0.82, rough=0.30, coat=0.18)
    earth_top = v6.make_hazed_matte(f"{name}_EarthTop", (0.64, 0.50, 0.28), rough=0.92, haze_amt=0.0)
    earth_mid = v6.make_hazed_matte(f"{name}_EarthMid", (0.74, 0.64, 0.42), rough=0.92, haze_amt=0.0)
    paper_m = a.make_matte_mat(f"{name}_Paper", (0.94, 0.92, 0.86), (0.66, 0.62, 0.54), rough=0.88)

    map_m = bpy.data.materials.new(f"{name}_WarMap")
    map_m.use_nodes = True; nt = map_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(os.path.join(V6_TEX_DIR, "war_map.png"), check_existing=True)
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"]); bsdf.inputs["Roughness"].default_value = 0.84
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Room side walls, floor & heavy timber beams + REAL INDIVIDUAL BEVELED BACK PLANK WALL (V8 Dense Craft!)
    import v8_density_dressing as v8
    v8.make_beveled_plank_wall(f"{name}_BeveledBackWall", loc=(0, 2.16, 1.48), width=7.2, height=3.1,
                               num_planks=14, wood_mat=wood_wall).parent = root
    dark_beam = v6.make_pbr_planks_mat(f"{name}_DarkBeams", tint=(0.32, 0.20, 0.11))
    for nm_p, pl, ps, mat_p in [
        ("LeftWall", (-3.4, 0, 1.48), (0.16, 4.8, 3.1), wood_wall),
        ("RightWall", (3.4, 0, 1.48), (0.16, 4.8, 3.1), wood_wall),
        ("Floor", (0, 0, -0.05), (7.4, 4.8, 0.14), wood_wall),
        ("FrontBeamTop", (0, -2.15, 2.95), (7.4, 0.26, 0.24), dark_beam),
        ("RearBeamTop", (0, 2.02, 2.74), (7.2, 0.22, 0.24), dark_beam),
        ("MidCrossBeam", (0, 0.30, 2.78), (7.2, 0.18, 0.16), dark_beam),
        ("FrontBeamBot", (0, -2.15, -0.14), (7.4, 0.26, 0.20), dark_beam),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        o = bpy.context.active_object; o.name = f"{name}_{nm_p}"; o.parent = root; o.scale = ps; o.data.materials.append(mat_p)

    # Diagonal ceiling conduit / radio wire visible upper-right (matching f1058 REF!)
    cd_w = bpy.data.curves.new(f"{name}_CeilWire", 'CURVE'); cd_w.dimensions = '3D'; cd_w.bevel_depth = 0.008
    sp_w = cd_w.splines.new('POLY'); sp_w.points.add(1)
    sp_w.points[0].co = (0.35, 1.85, 2.52, 1.0); sp_w.points[1].co = (1.65, 1.85, 2.18, 1.0)
    ow_c = bpy.data.objects.new(f"{name}_CeilWireObj", cd_w); bpy.context.collection.objects.link(ow_c)
    ow_c.parent = root; ow_c.data.materials.append(v6.get_limb_ink_mat())

    # Sharp metallic corrugated iron ceiling with warm rust streaks catching bright Edison specular ribs!
    bm_c = bmesh.new(); nx, ny = 84, 8; grid = []
    for iy in range(ny + 1):
        y = -2.1 + iy * (4.4 / ny); row = []
        for ix in range(nx + 1):
            x = -3.4 + ix * (6.8 / nx)
            row.append(bm_c.verts.new((x, y, 2.86 + 0.055 * math.sin(x * 18.0))))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm_c.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    mc = bpy.data.meshes.new(f"{name}_CorrMesh"); bm_c.to_mesh(mc); bm_c.free()
    oc = bpy.data.objects.new(f"{name}_Corrugated", mc); bpy.context.collection.objects.link(oc); oc.parent = root
    for p in oc.data.polygons: p.use_smooth = True
    oc.data.materials.append(corr_m)

    # Stratified Geological Earth Cutaway (V8.4: multi-band organic strata + 34 embedded rocks & roots!)
    earth_dark = v6.make_hazed_matte(f"{name}_EarthDark", (0.36, 0.24, 0.14), rough=0.95, haze_amt=0.0)
    peb_m = v6.make_hazed_matte(f"{name}_EarthRock", (0.28, 0.24, 0.20), rough=0.88, haze_amt=0.0)
    root_m = v6.make_hazed_matte(f"{name}_EarthRoot", (0.22, 0.14, 0.08), rough=0.90, haze_amt=0.0)
    for pl, ps, mat in [
        ((0, -2.1, 4.10), (9.2, 0.55, 2.20), earth_mid),
        ((0, -2.1, 5.75), (9.2, 0.55, 1.35), earth_top),
        ((0, -2.1, 6.70), (9.2, 0.55, 0.72), earth_dark),
        ((0, -2.1, -1.65), (9.2, 0.55, 2.85), earth_mid),
        ((0, -2.1, -3.15), (9.2, 0.55, 1.10), earth_dark),
    ]:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=pl)
        eo = bpy.context.active_object; eo.parent = root; eo.scale = ps; eo.data.materials.append(mat)
    rng_e = random.Random(1917)
    for ri in range(34):
        px = rng_e.uniform(-3.8, 3.8)
        pz = rng_e.choice([rng_e.uniform(3.25, 6.55), rng_e.uniform(-2.75, -0.35)])
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rng_e.uniform(0.06, 0.17), location=(px, -2.35, pz))
        pb = bpy.context.active_object; pb.parent = root; pb.scale = (rng_e.uniform(1.1, 1.7), 0.42, rng_e.uniform(0.55, 0.85))
        pb.rotation_euler = Euler((rng_e.uniform(0, 2), rng_e.uniform(0, 2), rng_e.uniform(0, 2)), 'XYZ')
        for p in pb.data.polygons: p.use_smooth = True
        pb.data.materials.append(peb_m)
    # Organic subterranean roots threading down upper cutaway soil
    for rrx in (-2.4, -0.85, 0.72, 2.35):
        cd_r = bpy.data.curves.new(f"{name}_SubRoot_{rrx}", 'CURVE'); cd_r.dimensions = '3D'; cd_r.bevel_depth = 0.022
        sp_r = cd_r.splines.new('POLY'); sp_r.points.add(4)
        for k in range(5):
            sp_r.points[k].co = (rrx + 0.14 * math.sin(k * 1.4), -2.36, 6.45 - k * 0.52, 1.0)
        ro_r = bpy.data.objects.new(f"{name}_SubRootObj_{rrx}", cd_r); bpy.context.collection.objects.link(ro_r)
        ro_r.parent = root; ro_r.data.materials.append(root_m)

    # REAL CC0 Poly Haven Studio Table + Exact Measured Tabletop Bounds (ZERO overhang!)
    tbl = load_v7_asset("wooden_table_02", f"{name}_StudioTable", loc=(0.0, 0.05, 0.02), rot_deg=(0, 0, 0), target_height=0.82)
    if tbl:
        tbl.parent = root
        tbl.scale.x *= 1.85
        tbl.scale.y *= 1.18
    bpy.context.view_layer.update()
    t_min, t_max, t_sz = get_world_aabb(tbl)
    tz = t_max.z
    table_bounds_xy = (t_min.x, t_max.x, t_min.y, t_max.y)
    t_cx = (t_min.x + t_max.x) * 0.5
    t_cy = (t_min.y + t_max.y) * 0.5

    # Bunker side furniture & stacked floor supply crates (dense lived-in corners!)
    bunker_bg_clutter = []
    for ch_nm, cx, rz in [("ChairL", -1.95, 90), ("ChairR", 1.95, -90)]:
        co = load_v7_asset("WoodenChair_01", f"{name}_{ch_nm}", loc=(cx, 0.15, 0.02), rot_deg=(0, 0, rz), target_height=0.92)
        if co: co.parent = root; bunker_bg_clutter.append(co)
    cr_l = load_v7_asset("wooden_military_crate", f"{name}_CornerCrateL", loc=(-2.05, 1.55, 0.02), rot_deg=(0, 0, 12), target_height=0.52)
    if cr_l: cr_l.parent = root; bunker_bg_clutter.append(cr_l)
    cr_r = load_v7_asset("ammo_box", f"{name}_CornerAmmoR", loc=(1.88, 1.58, 0.02), rot_deg=(0, 0, -18), target_height=0.40)
    if cr_r: cr_r.parent = root; bunker_bg_clutter.append(cr_r)

    # Back Wall Wooden Plank Shelf + Brackets + Packed Clutter (4 Tin Canisters, Tan Crate, Spare Stahlhelm, Bottle, Map Roll!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.10, 1.94, 1.90))
    sh_plank = bpy.context.active_object; sh_plank.name = f"{name}_BackShelfPlank"; sh_plank.parent = root
    sh_plank.scale = (3.85, 0.34, 0.068); sh_plank.data.materials.append(wood_wall)
    bunker_bg_clutter.append(sh_plank)
    for bkx in (-1.45, -0.10, 1.25):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(bkx, 1.98, 1.78))
        bk_b = bpy.context.active_object; bk_b.parent = root; bk_b.scale = (0.06, 0.24, 0.20); bk_b.data.materials.append(dark_beam)
    shelf_z = 1.934
    for ci, (cx, col_c) in enumerate([(-1.54, (0.28, 0.56, 0.30)), (-1.38, (0.76, 0.22, 0.20)),
                                      (-1.22, (0.24, 0.44, 0.72)), (-1.06, (0.82, 0.70, 0.24))]):
        bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.056, depth=0.17, location=(cx, 1.94, shelf_z + 0.085))
        cn = bpy.context.active_object; cn.name = f"{name}_ShelfCan_{ci}"; cn.parent = root
        cn.data.materials.append(_make_v7_reallit_helmet_mat(f"{name}_CanM_{ci}", col_c, metallic=0.25, rough=0.42, coat=0.25))
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.54, 1.94, shelf_z + 0.13))
    sbx = bpy.context.active_object; sbx.name = f"{name}_ShelfBox"; sbx.parent = root
    sbx.scale = (0.50, 0.28, 0.26); sbx.data.materials.append(a.make_matte_mat(f"{name}_TanBox", (0.78, 0.72, 0.48), (0.50, 0.44, 0.28)))
    # Spare Stahlhelm dome + rolled tactical paper tube + glass green bottle on shelf!
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.17, location=(0.24, 1.92, shelf_z + 0.04))
    sh_h = bpy.context.active_object; sh_h.name = f"{name}_ShelfHelmet"; sh_h.parent = root
    sh_h.scale = (1.15, 1.0, 0.85)
    for p in sh_h.data.polygons: p.use_smooth = True
    sh_h.data.materials.append(_make_v7_reallit_helmet_mat(f"{name}_ShelfStahl", (0.22, 0.28, 0.36), metallic=0.45, rough=0.32, coat=0.35))
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.042, depth=0.42, location=(0.86, 1.92, shelf_z + 0.042))
    rl_m = bpy.context.active_object; rl_m.parent = root; rl_m.rotation_euler = Euler((0, math.pi / 2, 0.15), 'XYZ'); rl_m.data.materials.append(paper_m)
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.045, depth=0.24, location=(1.32, 1.92, shelf_z + 0.12))
    btl = bpy.context.active_object; btl.parent = root
    btl.data.materials.append(_make_v7_reallit_helmet_mat(f"{name}_BottleG", (0.14, 0.34, 0.16), metallic=0.12, rough=0.15, coat=0.85))
    bunker_bg_clutter.extend([sbx, sh_h, rl_m, btl])

    # 6 HIGH-RES PRINTED TACTICAL INTEL MEMOS, TREE SCHEMATICS & FRONT CHARTS PINNED ON BACK WALL! (EXACT f1058 REF!)
    p_memo, p_schem, p_chart = v8.ensure_bunker_wall_papers()
    paper_mats = []
    for pi, ppath in enumerate((p_memo, p_schem, p_chart)):
        pm = bpy.data.materials.new(f"{name}_WallDoc_{pi}")
        pm.use_nodes = True; nt_p = pm.node_tree; nt_p.nodes.clear()
        o_p = nt_p.nodes.new("ShaderNodeOutputMaterial"); b_p = nt_p.nodes.new("ShaderNodeBsdfPrincipled")
        t_p = nt_p.nodes.new("ShaderNodeTexImage"); t_p.image = bpy.data.images.load(ppath, check_existing=True)
        nt_p.links.new(t_p.outputs["Color"], b_p.inputs["Base Color"]); b_p.inputs["Roughness"].default_value = 0.88
        nt_p.links.new(b_p.outputs["BSDF"], o_p.inputs["Surface"])
        paper_mats.append(pm)
    pin_m = _make_v7_reallit_helmet_mat(f"{name}_RedPin", (0.85, 0.18, 0.16), metallic=0.2, rough=0.35, coat=0.4)
    doc_specs = [
        (-1.46, 1.56, 0.44, 0.44, 0.04, 1),   # Tree schematic upper-left
        (-1.52, 1.06, 0.46, 0.52, -0.03, 2),  # Frontline chart lower-left
        (-0.82, 1.50, 0.44, 0.54, 0.02, 0),   # Typed intel memo center-left
        (-0.22, 1.32, 0.46, 0.52, -0.02, 2),  # Sector chart behind General
        (0.46,  1.48, 0.42, 0.52, 0.03, 0),   # Typed intel memo right-center
        (1.36,  1.42, 0.44, 0.46, -0.04, 1),  # Tree schematic far-right
    ]
    for di, (px_p, pz_p, sx_p, sz_p, rz_p, mi_p) in enumerate(doc_specs):
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(px_p, 2.09 - (di % 2) * 0.008, pz_p))
        pp = bpy.context.active_object; pp.name = f"{name}_PinnedDoc_{di}"; pp.parent = root
        pp.scale = (sx_p, sz_p, 1.0); pp.rotation_euler = Euler((math.pi / 2, rz_p, 0), 'XYZ')
        pp.data.materials.append(paper_mats[mi_p])
        # Tiny red thumbtack pin at top center
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.014, location=(px_p, 2.075, pz_p + sz_p * 0.44))
        pk = bpy.context.active_object; pk.parent = root; pk.data.materials.append(pin_m)
        bunker_bg_clutter.append(pp)

    # TABLETOP PROPS (ALL STRICTLY GROUNDED AT z=tz AND CLAMPED INSIDE table_bounds_xy!)
    table_props = []

    # 1. Parchment Tactical War Map strictly INSIDE wooden tabletop (leaves wooden margins on ALL 4 sides!)
    map_w = min(1.58, t_sz.x * 0.72)
    map_d = min(0.84, t_sz.y * 0.78)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(t_cx, t_cy - 0.02, tz + 0.004))
    mp = bpy.context.active_object; mp.name = f"{name}_WarMap"; mp.parent = root
    mp.scale = (map_w, map_d, 1.0); mp.data.materials.append(map_m)
    table_props.append(mp)

    # 2. Grounded Miniature Braided Tree on Green-Rimmed Circular Pedestal Base (EXACT f1058 REF!)
    mini_root = bpy.data.objects.new(f"{name}_MiniTree", None); bpy.context.collection.objects.link(mini_root)
    mini_root.parent = root; mini_root.location = (t_cx, t_cy + 0.04, tz)
    ped_m = _make_v7_reallit_helmet_mat(f"{name}_GreenPed", (0.20, 0.38, 0.16), metallic=0.15, rough=0.42, coat=0.20)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.075, depth=0.024, location=(0, 0, 0.012))
    ped = bpy.context.active_object; ped.parent = mini_root; ped.data.materials.append(ped_m)
    mini_t = v6.make_v5_braided_tree(f"{name}_MiniTreeTrunk", v6.make_pbr_bark_mat(f"{name}_MiniBark"), loc=(0, 0, 0.020), height=1.2, v_notch=False)
    mini_t.parent = mini_root; mini_t.scale = (0.11, 0.11, 0.16)
    table_props.append(mini_root)

    # 3. THREE Squads of 3 Sculpted Helmeted Miniature Toy Soldiers (9 total!) + Red/Blue Tactical Blocks + Command Flags!
    toy_m = _make_v7_reallit_helmet_mat(f"{name}_ToyArmy", (0.34, 0.40, 0.26), metallic=0.22, rough=0.45, coat=0.18)
    toy_h = _make_v7_reallit_helmet_mat(f"{name}_ToyHelm", (0.24, 0.29, 0.20), metallic=0.35, rough=0.36, coat=0.25)
    flag_m = a.make_matte_mat(f"{name}_RedFlag", (0.82, 0.18, 0.16), (0.4, 0.08, 0.08))
    blue_blk = a.make_matte_mat(f"{name}_BlueBlock", (0.22, 0.36, 0.72), (0.12, 0.18, 0.40))
    for sq_i, (sq_x, sq_y) in enumerate([(-0.46, t_cy - 0.10), (0.34, t_cy - 0.08), (-0.28, t_cy + 0.16)]):
        sq_root = bpy.data.objects.new(f"{name}_ToySquad_{sq_i}", None); bpy.context.collection.objects.link(sq_root)
        sq_root.parent = root; sq_root.location = (sq_x, sq_y, tz)
        for mi in range(3):
            ox = mi * 0.056
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.021, depth=0.010, location=(ox, 0, 0.005))
            bs = bpy.context.active_object; bs.parent = sq_root; bs.data.materials.append(toy_h)
            bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.015, radius2=0.011, depth=0.070, location=(ox, 0, 0.045))
            tb = bpy.context.active_object; tb.parent = sq_root; tb.data.materials.append(toy_m)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8, radius=0.014, location=(ox, 0, 0.089))
            th = bpy.context.active_object; th.parent = sq_root; th.data.materials.append(toy_m)
            bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.022, radius2=0.011, depth=0.013, location=(ox, 0, 0.101))
            tm = bpy.context.active_object; tm.parent = sq_root; tm.data.materials.append(toy_h)
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.0032, depth=0.090, location=(ox + 0.011, -0.008, 0.070))
            rf = bpy.context.active_object; rf.parent = sq_root; rf.rotation_euler = Euler((0, -0.32, 0), 'XYZ')
            rf.data.materials.append(v6.get_limb_ink_mat())
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.0038, depth=0.125, location=(-0.052, 0.036, 0.062))
        fp = bpy.context.active_object; fp.parent = sq_root; fp.data.materials.append(v6.get_limb_ink_mat())
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.024, 0.036, 0.106))
        fl = bpy.context.active_object; fl.parent = sq_root; fl.scale = (0.052, 0.005, 0.034); fl.data.materials.append(flag_m)
        table_props.append(sq_root)

    # Tiny red & blue wooden tactical unit blocks sitting flush on map!
    for bi, (bx, by, bmat) in enumerate([(-0.28, t_cy - 0.14, blue_blk), (0.28, t_cy - 0.18, flag_m), (0.16, t_cy + 0.16, flag_m)]):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(bx, by, tz + 0.012))
        blk = bpy.context.active_object; blk.name = f"{name}_TacBlock_{bi}"; blk.parent = root
        blk.scale = (0.048, 0.030, 0.022); blk.rotation_euler = Euler((0, 0, 0.18 * (bi - 1)), 'XYZ')
        blk.data.materials.append(bmat)
        table_props.append(blk)

    # 4. Two Grounded Beveled Wooden Tactical Pointer Rulers lying 100% FLUSH on map (ZERO floating pencils!)
    ruler_m = a.make_matte_mat(f"{name}_RulerWood", (0.76, 0.58, 0.34), (0.46, 0.34, 0.18), rough=0.62)
    for ri, (rx, ry, rlen, rrot) in enumerate([(-0.56, t_cy - 0.18, 0.34, 0.16), (0.34, t_cy - 0.25, 0.56, -0.06)]):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(rx, ry, tz + 0.011))
        rl = bpy.context.active_object; rl.name = f"{name}_MapRuler_{ri}"; rl.parent = root
        rl.scale = (rlen, 0.024, 0.012); rl.rotation_euler = Euler((0, 0, rrot), 'XYZ')
        rl.data.materials.append(ruler_m)
        table_props.append(rl)

    # 5. Dark Blue Glass Inkwell sitting FLUSH on bare wooden plank to the right of the map! (EXACT f1058 REF!)
    ink_root = bpy.data.objects.new(f"{name}_Inkwell", None); bpy.context.collection.objects.link(ink_root)
    ink_root.parent = root; ink_root.location = (min(t_max.x - 0.14, 0.90), t_cy + 0.16, tz)
    ink_m = _make_v7_reallit_helmet_mat(f"{name}_BlueGlass", (0.08, 0.14, 0.34), metallic=0.15, rough=0.16, coat=0.85)
    cap_m = _make_v7_reallit_helmet_mat(f"{name}_InkCap", (0.14, 0.16, 0.20), metallic=0.75, rough=0.30, coat=0.30)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.052, depth=0.072, location=(0, 0, 0.036))
    ib = bpy.context.active_object; ib.parent = ink_root; ib.data.materials.append(ink_m)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.028, depth=0.032, location=(0, 0, 0.084))
    ic = bpy.context.active_object; ic.parent = ink_root; ic.data.materials.append(cap_m)
    table_props.append(ink_root)

    # REAL CC0 Poly Haven `caged_hanging_light` hanging cleanly upright on animatable pendulum pivot! (EXACT f1058 REF!)
    lamp_piv = bpy.data.objects.new(f"{name}_LampPivot", None); bpy.context.collection.objects.link(lamp_piv)
    lamp_piv.parent = root; lamp_piv.location = (-0.10, -0.05, 2.84)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.010, depth=0.62, location=(0, 0, -0.31))
    cord = bpy.context.active_object; cord.parent = lamp_piv; cord.data.materials.append(v6.get_limb_ink_mat())
    cage = load_v7_asset("caged_hanging_light", f"{name}_CageLamp", loc=(0, 0, -0.78), rot_deg=(0, 90, 0), target_max_dim=0.28)
    if cage:
        cage.parent = lamp_piv
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=0.052, location=(0, 0, -0.68))
    flm = bpy.context.active_object; flm.parent = lamp_piv; flm.visible_shadow = False
    flm.data.materials.append(a.make_emis_mat(f"{name}_Filament", (1.0, 0.95, 0.80), strength=32.0))
    pt = v6.add_point_light(f"{name}_WarmBulb", (0, 0, -0.74), energy=220.0, col_rgb=(1.0, 0.84, 0.56), radius=0.14)
    pt.parent = lamp_piv

    return {
        "root": root, "lamp_pivot": lamp_piv, "table_top_z": tz,
        "table_bounds_xy": table_bounds_xy, "table_props": table_props, "table_obj": tbl,
        "bg_clutter": bunker_bg_clutter,
    }

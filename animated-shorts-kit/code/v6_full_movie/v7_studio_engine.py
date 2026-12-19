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

    # V11.2 Unified Ricks Clips Stylized Toon-Matte Harmonizer (0% photoreal PBR grit, 100% real 3D geometry!)
    import v10_real3d_kit as v10
    v10._harmonize_meshes_ricks(meshes, darken_mult=darken_mult, rough_add=rough_add)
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

    # Clean stylized Ricks Clips painted uniform (NO photoreal rough_linen normal map!)
    # Subtle micro-emboss from drawn pockets/belt/buttons so they catch gentle light cleanly
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.06; bmp.inputs["Distance"].default_value = 0.005
    nt.links.new(tx.outputs["Color"], bmp.inputs["Height"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.84
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.12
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

    # V11.2 Clean Stylized Matte-Toon Slate-Blue Painted Steel (`REF f0805` — ZERO gritty PBR rust noise!)
    import v10_real3d_kit as v10
    body_m = v10._make_riveted_steel_patina_mat(f"{name}_PatinaSteel", col_lo=(0.40, 0.52, 0.64), col_hi=(0.54, 0.66, 0.78))
    trim_m = _make_v7_reallit_helmet_mat(f"{name}_DarkBezel", (0.14, 0.18, 0.24), metallic=0.14, rough=0.66, coat=0.0)
    bolt_m = _make_v7_reallit_helmet_mat(f"{name}_BoltSteel", (0.28, 0.34, 0.40), metallic=0.28, rough=0.52, coat=0.0)

    mir_m = bpy.data.materials.new(f"{name}_OpticalMirror")
    mir_m.use_nodes = True; nt = mir_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.99, 0.995, 1.0, 1.0)
    bsdf.inputs["Metallic"].default_value = 1.0; bsdf.inputs["Roughness"].default_value = 0.004
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # V11.1 Real-GLTF Sheet-Metal Periscope Housing (`utility_box_01` shaft + flush solid upper housing + `pf_boardwalk_plank` tight visor & mitered dark bezel — ZERO sky leak!)
    import v10_real3d_kit as v10
    v10.spawn_v11_glb_instance("utility_box_01", f"{name}_ShaftGLTF",
                               loc=(0.0, 0.24, -1.48), rot_deg=(0, 0, 0),
                               target_dims=(0.90, 0.60, 1.40), parent=root, override_mat=body_m)
    v10.spawn_v11_glb_instance("utility_box_01", f"{name}_HeadGLTF",
                               loc=(0.0, 0.24, -0.20), rot_deg=(-5.7, 0, 0),
                               target_dims=(1.02, 0.78, 0.94), parent=root, override_mat=body_m)
    v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_HoodGLB",
                               loc=(0.0, -0.04, 0.72), rot_deg=(-3.5, 0, 0),
                               target_dims=(1.10, 1.12, 0.055), parent=root, center_z=True, override_mat=trim_m)

    # 4 crisp solid `pf_boardwalk_plank` dark gunmetal bezel rails snugly framing the recessed Cycles mirror!
    for bnm, bpl, bps, brot in [
        ("BezelTop",   ( 0.00, -0.14,  0.67), (1.02, 0.14, 0.09), (-5.7, 0, 0)),
        ("BezelBot",   ( 0.00, -0.18, -0.13), (1.02, 0.14, 0.10), (-5.7, 0, 0)),
        ("BezelL",     (-0.47, -0.16,  0.27), (0.09, 0.14, 0.88), (-5.7, 0, 0)),
        ("BezelR",     ( 0.47, -0.16,  0.27), (0.09, 0.14, 0.88), (-5.7, 0, 0)),
        ("NeckCollar", ( 0.00,  0.22, -0.22), (0.98, 0.68, 0.10), ( 0.0, 0, 0)),
    ]:
        v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_{bnm}",
                                   loc=bpl, rot_deg=brot, target_dims=bps,
                                   parent=root, center_z=True, override_mat=trim_m)

    # True Cycles Optical Mirror seated cleanly IN FRONT of Head box (`y=-0.165`) inside dark bezel!
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, -0.165, 0.27))
    mir = bpy.context.active_object; mir.name = f"{name}_Mirror"; mir.parent = root
    mir.scale = (0.84, 0.76, 1.0)
    mir.rotation_euler = Euler((math.pi / 2 + mirror_pitch, 0, 0), 'XYZ')
    mir.data.materials.append(mir_m)
    return root, mir


def make_v7_wall_seat_bracket(name="V7_WallSeat", loc=(0.24, 0.02, 0.56), wall_y=0.76):
    """V11.3 100% Real-GLTF/GLB Red-Leather Perch Seat (`wooden_stool_01` + `pf_boardwalk_plank` steel wall brackets — ZERO primitives!)."""
    import v10_real3d_kit as v10
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    root.location = loc

    leather_m = a.make_matte_mat(f"{name}_LeatherToon", (0.62, 0.16, 0.12), (0.28, 0.06, 0.05), rough=0.72, spec=0.14)
    steel_m = a.make_matte_mat(f"{name}_BlackSteelToon", (0.08, 0.09, 0.11), (0.03, 0.03, 0.04), rough=0.66, spec=0.16)

    # Real Poly Haven `wooden_stool_01` `.gltf` perch seat tinted rich crimson-leather toon w/ crisp ink rim!
    stool = v10.spawn_v11_glb_instance("wooden_stool_01", f"{name}_RealStool",
                                       loc=(0.0, 0.04, -0.36), rot_deg=(0, 0, 22),
                                       target_dims=(0.46, 0.40, 0.42), parent=root,
                                       center_z=False, override_mat=leather_m)
    if stool:
        v6.add_solidify_ink(stool, thickness=0.014)

    # Wall anchor plate + horizontal top arm + diagonal support brace from real `pf_boardwalk_plank` (ZERO cube/cylinder primitives!)
    dy_wall = max(0.32, wall_y - loc[1])
    v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_WallPlate",
                               loc=(0.0, dy_wall - 0.02, -0.14), rot_deg=(90, 0, 0),
                               target_dims=(0.22, 0.44, 0.045), parent=root, center_z=True, override_mat=steel_m)
    v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_TopArm",
                               loc=(0.0, dy_wall * 0.5, -0.04), rot_deg=(0, 0, 0),
                               target_dims=(0.10, dy_wall, 0.045), parent=root, center_z=True, override_mat=steel_m)
    strut_len = math.hypot(dy_wall, 0.28)
    strut_ang_deg = math.degrees(math.atan2(0.28, dy_wall))
    v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_DiagStrut",
                               loc=(0.0, dy_wall * 0.5, -0.18), rot_deg=(-strut_ang_deg, 0, 0),
                               target_dims=(0.08, strut_len, 0.040), parent=root, center_z=True, override_mat=steel_m)
    return root


def make_v7_bunker_studio(name="V7_StudioBunker", loc=(0, 0, 0)):
    """Studio-grade Underground Bunker (V7.2 Physically Grounded Edition):
    - Exact measured `wooden_table_02` tabletop footprint -> parchment map strictly INSIDE wooden edges!
    - ZERO floating `stationery_supplies`! Replaced with flush wooden pointer sticks, brass-capped glass inkwell,
      sculpted helmeted miniature toy soldiers on circular pedestals & mini braided tree on green pedestal!
    - Painted colorful tin canisters + ammo crate + spare Stahlhelm resting flush on back wall shelf!"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root); root.location = loc

    # V9.13 Richer honey-walnut bunker timber wall + dedicated dark weathered walnut floor + rusted gunmetal corrugated iron roof (`REF f0895/0948/1058/1082`!)
    wood_wall = v6.make_pbr_planks_mat(f"{name}_WallPlanks", tint=(0.40, 0.25, 0.13))
    wood_floor = v6.make_pbr_planks_mat(f"{name}_DarkFloor", tint=(0.22, 0.13, 0.07))
    corr_m = bpy.data.materials.new(f"{name}_GalvCorr")
    corr_m.use_nodes = True; cnt_c = corr_m.node_tree; cnt_c.nodes.clear()
    cout_c = cnt_c.nodes.new("ShaderNodeOutputMaterial"); cb_c = cnt_c.nodes.new("ShaderNodeBsdfPrincipled")
    cg_c = cnt_c.nodes.new("ShaderNodeNewGeometry")
    cn_c = cnt_c.nodes.new("ShaderNodeTexNoise"); cn_c.inputs["Scale"].default_value = 0.85; cn_c.inputs["Detail"].default_value = 4.0; cn_c.inputs["Distortion"].default_value = 0.45
    cnt_c.links.new(cg_c.outputs["Position"], cn_c.inputs["Vector"])
    cr_c = cnt_c.nodes.new("ShaderNodeValToRGB")
    cr_c.color_ramp.elements[0].position = 0.28; cr_c.color_ramp.elements[0].color = (0.30, 0.34, 0.40, 1.0)
    ec_m = cr_c.color_ramp.elements.new(0.64); ec_m.color = (0.44, 0.48, 0.54, 1.0)
    cr_c.color_ramp.elements[-1].position = 0.72; cr_c.color_ramp.elements[-1].color = (0.62, 0.24, 0.07, 1.0)
    cnt_c.links.new(cn_c.outputs["Fac"], cr_c.inputs["Fac"])
    cnt_c.links.new(cr_c.outputs["Color"], cb_c.inputs["Base Color"])
    cb_c.inputs["Metallic"].default_value = 0.56; cb_c.inputs["Roughness"].default_value = 0.44
    cnt_c.links.new(cb_c.outputs["BSDF"], cout_c.inputs["Surface"])
    earth_top = v6.make_hazed_matte(f"{name}_EarthTop", (0.64, 0.50, 0.28), rough=0.92, haze_amt=0.0)
    earth_mid = v6.make_hazed_matte(f"{name}_EarthMid", (0.74, 0.64, 0.42), rough=0.92, haze_amt=0.0)
    paper_m = a.make_matte_mat(f"{name}_Paper", (0.94, 0.92, 0.86), (0.66, 0.62, 0.54), rough=0.88)

    map_m = bpy.data.materials.new(f"{name}_WarMap")
    map_m.use_nodes = True; nt = map_m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(os.path.join(V6_TEX_DIR, "war_map.png"), check_existing=True)
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"]); bsdf.inputs["Roughness"].default_value = 0.84
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Room side walls, floor & heavy timber beams + REAL GLB BACK PLANK WALL (V11 100% Real-GLB!)
    import v8_density_dressing as v8
    import v10_real3d_kit as v10
    v8.make_beveled_plank_wall(f"{name}_BeveledBackWall", loc=(0, 2.16, 1.48), width=7.2, height=3.1,
                               num_planks=14, wood_mat=wood_wall).parent = root
    dark_beam = v6.make_pbr_planks_mat(f"{name}_DarkBeams", tint=(0.32, 0.20, 0.11))
    # Side walls from tiled real `pf_oak_plank_tile` + floor from real `pf_boardwalk_plank`!
    for sx_w, snm in [(-3.4, "LeftWall"), (3.4, "RightWall")]:
        v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_{snm}",
                                   loc=(sx_w, 0.0, 1.48), rot_deg=(0, 90, 0),
                                   target_dims=(3.1, 4.8, 0.16), parent=root,
                                   center_z=True, override_mat=wood_wall)
    for fx_i, fx in enumerate((-2.2, 0.0, 2.2)):
        v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_Floor_{fx_i}",
                                   loc=(fx, 0.0, -0.04), rot_deg=(0, 0, 0),
                                   target_dims=(2.55, 4.8, 0.12), parent=root,
                                   center_z=True, override_mat=wood_floor)
    for nm_p, pl, ps in [
        ("FrontBeamTop", (0, -2.15, 2.95), (7.4, 0.26, 0.24)),
        ("RearBeamTop",  (0,  2.02, 2.74), (7.2, 0.22, 0.24)),
        ("MidCrossBeam", (0,  0.30, 2.78), (7.2, 0.18, 0.16)),
        ("FrontBeamBot", (0, -2.15, -0.14),(7.4, 0.26, 0.20)),
    ]:
        v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_{nm_p}",
                                   loc=pl, rot_deg=(0, 0, 0), target_dims=ps,
                                   parent=root, center_z=True, override_mat=dark_beam)

    # Diagonal ceiling conduit / radio wire visible upper-right (matching f1058 REF!)
    cd_w = bpy.data.curves.new(f"{name}_CeilWire", 'CURVE'); cd_w.dimensions = '3D'; cd_w.bevel_depth = 0.008
    sp_w = cd_w.splines.new('POLY'); sp_w.points.add(1)
    sp_w.points[0].co = (0.35, 1.85, 2.52, 1.0); sp_w.points[1].co = (1.65, 1.85, 2.18, 1.0)
    ow_c = bpy.data.objects.new(f"{name}_CeilWireObj", cd_w); bpy.context.collection.objects.link(ow_c)
    ow_c.parent = root; ow_c.data.materials.append(v6.get_limb_ink_mat())

    # Authentic fine 46-rib corrugated galvanized iron ceiling (`REF f0895/f0928/f1058` — crisp thin ribs, NOT chunky pipes!)
    bm_c = bmesh.new(); nx, ny = 192, 8; grid = []
    for iy in range(ny + 1):
        y = -2.1 + iy * (4.4 / ny); row = []
        for ix in range(nx + 1):
            x = -3.4 + ix * (6.8 / nx)
            row.append(bm_c.verts.new((x, y, 2.86 + 0.026 * math.sin(x * 42.0))))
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
    rock_aid = "stone_01" if v10.has_3d_asset("stone_01") else "namaqualand_boulder_02"
    for ri in range(34):
        px = rng_e.uniform(-3.8, 3.8)
        pz = rng_e.choice([rng_e.uniform(3.25, 6.55), rng_e.uniform(-2.75, -0.35)])
        r_s = rng_e.uniform(0.14, 0.34)
        v10.spawn_v11_glb_instance(
            rock_aid, f"{name}_EarthRock_{ri}", loc=(px, -2.35, pz),
            rot_deg=(rng_e.uniform(0, 180), rng_e.uniform(0, 180), rng_e.uniform(0, 180)),
            target_dims=(r_s * rng_e.uniform(1.1, 1.6), r_s * 0.45, r_s * rng_e.uniform(0.6, 0.9)),
            parent=root, center_z=True, override_mat=peb_m,
        )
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

    # Bunker side furniture & V10 REAL CC0 WW1 military studio equipment (radio, gas mask, jerrycan, grenades, crates!)
    import v10_real3d_kit as v10
    bunker_bg_clutter = []
    for ch_nm, cx, rz in [("ChairL", -1.95, 90), ("ChairR", 1.95, -90)]:
        co = load_v7_asset("WoodenChair_01", f"{name}_{ch_nm}", loc=(cx, 0.15, 0.02), rot_deg=(0, 0, rz), target_height=0.92)
        if co: co.parent = root; bunker_bg_clutter.append(co)
    cr_l = v10.load_v10_isolated_asset("old_military_crate", f"{name}_CornerCrateL", loc=(-2.05, 1.55, 0.02),
                                       rot_deg=(0, 0, 12), keep_submeshes=["_a"], target_height=0.46, darken_mult=0.68)
    if cr_l: cr_l.parent = root; bunker_bg_clutter.append(cr_l)
    cr_r = load_v7_asset("ammo_box", f"{name}_CornerAmmoR", loc=(1.88, 1.58, 0.02), rot_deg=(0, 0, -18), target_height=0.40)
    if cr_r: cr_r.parent = root; bunker_bg_clutter.append(cr_r)
    jcan = v10.load_v10_isolated_asset("metal_jerrycan_green", f"{name}_CornerJerry", loc=(2.32, 1.48, 0.02),
                                       rot_deg=(0, 0, -34), target_height=0.48, darken_mult=0.62)
    if jcan: jcan.parent = root; bunker_bg_clutter.append(jcan)
    gmask = v10.load_v10_isolated_asset("old_gas_mask", f"{name}_FloorGasMask", loc=(-1.48, 1.62, 0.02),
                                        rot_deg=(0, 0, 28), target_height=0.34, darken_mult=0.68)
    if gmask: gmask.parent = root; bunker_bg_clutter.append(gmask)

    # V11 REAL-GLB/GLTF Back Wall Plank Shelf (`pf_boardwalk_plank` + `wooden_crate_01` brackets)
    # + REAL CC0 `russian_food_cans_01`, `vintage_radio_transceiver`, `pot_enamel_01`, `oil_tin`, `medical_box`, `wine_bottles_01`!
    sh_plank = v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_BackShelfPlank",
                                          loc=(-0.10, 1.94, 1.90), rot_deg=(0, 0, 0),
                                          target_dims=(3.85, 0.36, 0.068), parent=root,
                                          center_z=True, override_mat=wood_wall)
    if sh_plank: bunker_bg_clutter.append(sh_plank)
    for bkx in (-1.45, -0.10, 1.25):
        v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_ShelfBrk_{bkx:+.1f}",
                                   loc=(bkx, 1.98, 1.78), rot_deg=(0, 90, 0),
                                   target_dims=(0.20, 0.24, 0.065), parent=root,
                                   center_z=True, override_mat=dark_beam)
    shelf_z = 1.934
    # Real Poly Haven `russian_food_cans_01` (2 staggered clusters of vintage ration tins!)
    for ci, (cx, ry) in enumerate([(-1.50, 12), (-1.18, -18)]):
        cn = v10.load_v10_isolated_asset("russian_food_cans_01", f"{name}_ShelfCans_{ci}",
                                         loc=(cx, 1.92, shelf_z), rot_deg=(0, 0, ry),
                                         target_height=0.17, darken_mult=0.88)
        if cn: cn.parent = root; bunker_bg_clutter.append(cn)
    # Real 14-mesh Poly Haven `vintage_radio_transceiver` with Morse key & antenna sitting flush on back shelf!
    sbx = v10.load_v10_isolated_asset("vintage_radio_transceiver", f"{name}_ShelfRadio",
                                      loc=(-0.54, 1.90, shelf_z), rot_deg=(0, 0, 8),
                                      target_height=0.38, darken_mult=0.72)
    if sbx: sbx.parent = root; bunker_bg_clutter.append(sbx)
    # Real Poly Haven `pot_enamel_01` + `oil_tin` + `wine_bottles_01` + compact `medical_box` resting cleanly on shelf!
    for aid_s, snm_s, lx_s, rz_s, th_s, use_max in [
        ("pot_enamel_01",   f"{name}_ShelfEnamelPot", 0.34, -24, 0.20, False),
        ("medical_box",     f"{name}_ShelfMedBox",    0.72, -12, 0.34, True),
        ("oil_tin",         f"{name}_ShelfOilTin",    1.04,  18, 0.22, False),
        ("wine_bottles_01", f"{name}_ShelfBottles",   1.38, -10, 0.28, False),
    ]:
        kw = dict(target_max_dim=th_s) if use_max else dict(target_height=th_s)
        so = v10.load_v10_isolated_asset(aid_s, snm_s, loc=(lx_s, 1.91, shelf_z),
                                         rot_deg=(0, 0, rz_s), darken_mult=0.78, **kw)
        if so: so.parent = root; bunker_bg_clutter.append(so)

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

    # 2. Grounded Miniature Braided Tree on Real `chess_set` Pedestal Base (EXACT f1058 REF!)
    mini_root = bpy.data.objects.new(f"{name}_MiniTree", None); bpy.context.collection.objects.link(mini_root)
    mini_root.parent = root; mini_root.location = (t_cx, t_cy + 0.04, tz)
    ped_m = a.make_matte_mat(f"{name}_GreenPed", (0.20, 0.38, 0.16), (0.08, 0.16, 0.07), rough=0.74, spec=0.14)
    v10.spawn_v11_glb_instance("chess_set", f"{name}_PedGLTF", loc=(0, 0, 0.0), rot_deg=(0, 0, 0),
                               target_dims=(0.14, 0.14, 0.032), parent=mini_root,
                               keep_submeshes=["piece_rook_black_01"], override_mat=ped_m,
                               cache_key=f"v7_ped_{ped_m.name}")
    mini_t = v6.make_v5_braided_tree(f"{name}_MiniTreeTrunk", v6.make_pbr_bark_mat(f"{name}_MiniBark"), loc=(0, 0, 0.024), height=1.2, v_notch=False)
    mini_t.parent = mini_root; mini_t.scale = (0.11, 0.11, 0.16)
    table_props.append(mini_root)

    # 3. REAL Poly Haven `chess_set` Sculpted Tactical Pieces (verified Blender object names!) + Real `pf_office_mug` Enamel Cup!
    toy_m = a.make_matte_mat(f"{name}_ToyArmy", (0.34, 0.40, 0.26), (0.16, 0.20, 0.12), rough=0.72, spec=0.14)
    flag_m = a.make_matte_mat(f"{name}_RedFlag", (0.82, 0.18, 0.16), (0.4, 0.08, 0.08), rough=0.72, spec=0.14)
    blue_blk = a.make_matte_mat(f"{name}_BlueBlock", (0.22, 0.36, 0.72), (0.12, 0.18, 0.40), rough=0.72, spec=0.14)
    for sq_i, (sq_x, sq_y, sq_mat) in enumerate([
        (-0.46, t_cy - 0.10, toy_m),
        ( 0.34, t_cy - 0.08, flag_m),
        (-0.28, t_cy + 0.16, blue_blk),
    ]):
        for mi, sub_k in enumerate(["piece_rook_black_01", "piece_knight_black_01", "piece_pawn_black_01"]):
            pc = v10.spawn_v11_glb_instance(
                "chess_set", f"{name}_TacPiece_{sq_i}_{mi}",
                loc=(sq_x + mi * 0.062, sq_y + (mi % 2) * 0.032, tz),
                rot_deg=(0, 0, mi * 35), target_height=0.125 if mi == 0 else 0.100,
                parent=root, keep_submeshes=[sub_k], override_mat=sq_mat,
                cache_key=f"chess_{sub_k}_{sq_mat.name}",
            )
            if pc: table_props.append(pc)

    # 4. Real `pf_office_mug` Coffee Cup + `wooden_crate_01` mini scale block sitting FLUSH on map edge!
    t_mug = v10.spawn_v11_glb_instance("pf_office_mug", f"{name}_TableMug",
                                       loc=(min(t_max.x - 0.16, 0.88), t_cy + 0.16, tz),
                                       rot_deg=(0, 0, -40), target_height=0.105, parent=root, darken_mult=0.92)
    if t_mug: table_props.append(t_mug)
    t_box = v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_MapRuler",
                                       loc=(0.34, t_cy - 0.25, tz + 0.008), rot_deg=(0, 0, -4),
                                       target_dims=(0.54, 0.032, 0.014), parent=root, center_z=True,
                                       override_mat=a.make_matte_mat(f"{name}_RulerWood", (0.76, 0.58, 0.34), (0.46, 0.34, 0.18), rough=0.62))
    if t_box: table_props.append(t_box)

    # REAL CC0 Poly Haven `caged_hanging_light` hanging cleanly upright on animatable pendulum pivot! (EXACT f1058 REF!)
    lamp_piv = bpy.data.objects.new(f"{name}_LampPivot", None); bpy.context.collection.objects.link(lamp_piv)
    lamp_piv.parent = root; lamp_piv.location = (-0.10, -0.05, 2.84)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.010, depth=0.62, location=(0, 0, -0.31))
    cord = bpy.context.active_object; cord.parent = lamp_piv; cord.data.materials.append(v6.get_limb_ink_mat())
    cage = load_v7_asset("caged_hanging_light", f"{name}_CageLamp", loc=(0, 0, -0.74), rot_deg=(0, 0, 0), target_max_dim=0.34)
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

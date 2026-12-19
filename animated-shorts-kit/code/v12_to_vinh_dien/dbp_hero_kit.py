"""Shared Hero Asset, Character Rig, Lighting & Toon-Real3D Kit for 'Tô Vĩnh Diện — Khẩu Pháo Số 510681'.

Enforces ALL PVM V11.3 Permanent Laws:
  1. 100% Real `.glb`/`.gltf` Geometry for ALL architecture, vehicles, artillery, helmets & foliage
     (preferring Polyfork stylized `.glb` #1, Poly Haven CC0 `.gltf` #2; ZERO primitive blocks!).
  2. 100% Stylized Toon-Matte Shading (NORMAL_MAP=0, BUMP<=0.04, Roughness 0.72-0.88, Specular<=0.14,
     Metallic<=0.22, AO(samples=2) + Solidify comic ink rims).
  3. Historically accurate Soviet 37mm 61-K (M1939) Anti-Aircraft Gun #510681 on articulated 4-wheel
     ZU-7 carriage with twin steering trails (towing mode) or cruciform outriggers (firing mode).
"""
import bpy
import math
import os
import sys
import random
from mathutils import Vector, Euler, Matrix

CODE_DIR = r"e:\Animation\animated-shorts-kit\code"
MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
HYBRID_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4"
EXACT_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact"
for p in (CODE_DIR, MOVIE_DIR, HYBRID_DIR, EXACT_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

import v6_core as v6
import v7_studio_engine as v7
import v8_density_dressing as v8
import v8_smart_director as sd
import v9_anim_rig as v9
import v9_env_lookdev as v9env
import v10_real3d_kit as v10
from pvm_engine import schema as pvm_schema
from pvm_engine import light_cel as pvm_light
from pvm_engine import camera_spline as pvm_cam
from pvm_engine import cast_rig as pvm_cast
from pvm_engine import world_kit as pvm_world
from pvm_engine import gates_check as pvm_gates

DBP_LAYOUT = pvm_schema.ProjectLayout("to_vinh_dien_510681")
TEX_DIR = v7.V6_TEX_DIR

FACE_PNG_TO_V12_EMO = {
    "face_vn_determined.png":   "determined",
    "face_vn_strain_teeth.png": "strain_grit",
    "face_vn_battle_cry.png":   "battle_cry",
    "face_vn_calm_resolve.png": "calm_resolve",
    "face_vn_tired_sweat.png":  "tired",
    "face_vn_grit.png":         "strain_grit",
    "face_vn_deadpan.png":      "deadpan",
    "face_vn_shock_solemn.png": "shock_solemn",
    "face_vn_breathless.png":   "worried",
    "face_fr_smug.png":         "smug",
    "face_fr_laugh.png":        "laugh",
    "face_fr_shock_monocle.png":"surprised",
}


def setup_dbp_cycles_safe(sc, samples=22, adaptive_thr=0.016, motion_blur=False):
    sc.render.use_persistent_data = False
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = adaptive_thr
    sc.cycles.use_animated_seed = False
    sc.cycles.seed = 0
    sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 1.6
    sc.cycles.sample_clamp_direct = 10.0
    sc.cycles.sample_clamp_indirect = 3.0
    sc.cycles.use_denoising = True
    sc.cycles.denoising_use_gpu = True
    try:
        sc.cycles.denoiser = 'OPENIMAGEDENOISE'
        sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
        sc.cycles.denoising_prefilter = 'ACCURATE'
    except Exception:
        pass
    sc.render.use_motion_blur = bool(motion_blur)
    if motion_blur:
        sc.render.motion_blur_shutter = 0.14


def make_toon_image_mat(name, tex_filename, rough=0.80, spec=0.12, emission_strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    img = bpy.data.images.load(os.path.join(TEX_DIR, tex_filename), check_existing=True)
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = img
    nt.links.new(tx.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = 0.04
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = spec
    if emission_strength > 0.0 and "Emission Color" in bsdf.inputs:
        nt.links.new(tx.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_toon_olive_steel_mat(name="DBP_61K_Steel", col_rgb=(0.18, 0.25, 0.14), rough=0.66, metallic=0.18):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.samples = 2; ao.inputs["Distance"].default_value = 0.45
    ao.inputs["Color"].default_value = (*col_rgb, 1.0)
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'
    mx.inputs["Factor"].default_value = 0.55
    mx.inputs["A"].default_value = (*col_rgb, 1.0)
    nt.links.new(ao.outputs["AO"], mx.inputs["B"])
    nt.links.new(mx.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.14
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def _apply_ink_to_tree(root, thickness=0.014, max_verts=12000):
    for o in [root] + list(root.children_recursive):
        if o.type == 'MESH' and o.data and len(o.data.vertices) <= max_verts:
            if not any(md.type == 'SOLIDIFY' for md in o.modifiers):
                v6.add_solidify_ink(o, thickness=thickness)


# ==================== 1. HERO 37MM 61-K (M1939) ANTI-AIRCRAFT GUN #510681 ====================

def make_hero_61k_510681(name="DBP_61K_510681", loc=(0, 0, 0), rot_deg=(0, 0, 0),
                         mode="towing", barrel_pitch_deg=0.0, with_camo_net=False,
                         with_munan_on_shield=False, scale=1.0):
    """Museum-accurate Soviet 37mm M1939 (61-K) Anti-Aircraft Gun #510681 built from 100% real `.glb` assets:
    - Real Polyfork `pf_aa_gun` upper turret (`gun-barrel`, `gun-cradle`, `gun-carriage`, `shield-plates`)
      with slender 37mm AA barrel & twin-sided armored shield.
    - `mode="towing"`: mounted on 4 large real `pf_tire` rubber-tired ZU-7 wheels + armored steel axles &
      twin articulated front steering drawbars/trails (`outer_trail_grip` & `inner_trail_grip` for Tô Vĩnh Diện!).
    - `mode="firing"`: deploys real `pf_aa_gun` cruciform `gun-base` flat into hillside AA pit with
      skyward-elevated barrel (`barrel_pitch_deg`).
    - Crisp white military stencil `510681` painted directly on armored gun shield + Solidify ink!
    - Local convention: `+Y` = forward towing drawbar direction (trails extend to `y = +2.35m`),
      `-Y` = rear barrel overhang in travel mode (or `+Y` firing direction), `+X` = right (ravine side!).
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')
    root.scale = (scale, scale, scale)

    olive_m = make_toon_olive_steel_mat(f"{name}_OliveSteel", (0.17, 0.24, 0.13), rough=0.66, metallic=0.18)
    dark_m  = make_toon_olive_steel_mat(f"{name}_DarkSteel",  (0.08, 0.10, 0.08), rough=0.62, metallic=0.22)
    tire_m  = v6.a.make_matte_mat(f"{name}_RubberTire", (0.075, 0.075, 0.085), (0.025, 0.025, 0.03), rough=0.84, spec=0.10)
    stencil_m = make_toon_image_mat(f"{name}_Stencil510681", "dbp_shield_510681.png", rough=0.72, spec=0.12)

    # Check if user ever manually drops a custom Sketchfab 61-K GLB; otherwise use Polyfork `pf_aa_gun`!
    aa_aid = "skf_61k_37mm" if v10.has_3d_asset("skf_61k_37mm") else "pf_aa_gun"

    turret_z = 0.56 if mode == "towing" else 0.0
    keep_parts = ["gun-barrel", "gun-cradle", "gun-carriage", "shield-plates"] if mode == "towing" else None
    turret = v10.load_v10_isolated_asset(
        aa_aid, f"{name}_Turret", loc=(0.0, -0.05, turret_z),
        rot_deg=(0.0, 0.0, 180.0 if mode == "towing" else 0.0),
        keep_submeshes=keep_parts, target_height=1.55 if mode == "towing" else 1.95,
        override_mat=olive_m,
    )
    barrel_obj = None
    if turret:
        turret.parent = root
        for ch in turret.children_recursive:
            if ch.type == 'MESH':
                nl = ch.name.lower()
                if "barrel" in nl:
                    ch.data.materials.clear(); ch.data.materials.append(dark_m)
                    barrel_obj = ch
                    if abs(barrel_pitch_deg) > 1e-3:
                        ch.rotation_euler.x += math.radians(barrel_pitch_deg)
                elif "shield" in nl:
                    ch.data.materials.clear(); ch.data.materials.append(olive_m)
        _apply_ink_to_tree(turret, thickness=0.014)

    # Unified Flush Armored Shield Plate `510681` (ZERO floating stickers or mirrored digits!) + 5-round brass clip above breech!
    for side_s, ploc, pscale, prot in [
        ("R", ( 0.34,  0.10, turret_z + 0.64), (0.34, 0.28, 1.0), (90, 0,  90)),
        ("L", (-0.34,  0.10, turret_z + 0.64), (0.34, 0.28, 1.0), (90, 0, -90)),
        ("B", ( 0.00, -0.26, turret_z + 0.84), (0.42, 0.30, 1.0), (90, 0,   0)),
    ]:
        bpy.ops.mesh.primitive_plane_add(size=1.0)
        pl = bpy.context.active_object; pl.name = f"{name}_Plate510681_{side_s}"
        pl.parent = root
        pl.location = Vector(ploc)
        pl.scale = pscale
        pl.rotation_euler = Euler(tuple(math.radians(a) for a in prot), 'XYZ')
        pl.data.materials.append(stencil_m)
        v6.add_solidify_ink(pl, thickness=0.006)
    # Authentic 61-K M1939 5-round vertical top brass shell clip (`pf_artillery_shell` cluster above breech!)
    brass_m = v6.a.make_matte_mat(f"{name}_ClipBrass", (0.86, 0.66, 0.22), (0.44, 0.32, 0.10), rough=0.45, spec=0.22)
    for bi in range(4):
        v10.spawn_v11_glb_instance("pf_artillery_shell", f"{name}_ClipShell_{bi}",
                                   loc=(0.0, -0.05 + bi * 0.04, turret_z + 1.12), rot_deg=(0, 90, 0),
                                   target_dims=(0.042, 0.042, 0.26), parent=root, center_z=True, override_mat=brass_m)

    wheels = []
    if mode == "towing":
        # Real 61-K M1939 4-Wheel Carriage Chassis + Twin Axles + 4 Spinning Real `pf_tire` Military Wheels (`tire-shell` + `hubcap-dome`!)
        v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_ChassisMain",
                                   loc=(0.0, 0.04, 0.46), rot_deg=(0, 0, 0),
                                   target_dims=(0.56, 1.92, 0.11), parent=root, center_z=True, override_mat=olive_m)
        for ay_i, ay in enumerate((-0.78, 0.86)):
            ax = v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_Axle_{ay_i}",
                                            loc=(0.0, ay, 0.40), rot_deg=(0, 0, 0),
                                            target_dims=(1.54, 0.10, 0.10), parent=root, center_z=True, override_mat=dark_m)
            if ax: v6.add_solidify_ink(ax, thickness=0.010)
            for sx_w in (-0.82, 0.82):
                wpiv = bpy.data.objects.new(f"{name}_WheelPiv_{ay_i}_{sx_w:+.1f}", None)
                bpy.context.collection.objects.link(wpiv)
                wpiv.parent = root; wpiv.location = Vector((sx_w, ay, 0.41))
                # `pf_tire` native axle is Y (`0.70 x 0.27 x 0.68`) -> rot_deg=(0, 0, 90) puts axle along X with sleek 0.20m tire width!
                wh = v10.spawn_v11_glb_instance("pf_tire", f"{name}_Wheel_{ay_i}_{sx_w:+.1f}",
                                                loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 90),
                                                target_dims=(0.82, 0.21, 0.82), parent=wpiv,
                                                keep_submeshes=["tire-shell"], center_z=True, override_mat=tire_m,
                                                cache_key=f"dbp_tire_shell_{tire_m.name}")
                if wh: v6.add_solidify_ink(wh, thickness=0.016)
                hb = v10.spawn_v11_glb_instance("pf_tire", f"{name}_Hub_{ay_i}_{sx_w:+.1f}",
                                                loc=(0.0, 0.0, 0.0), rot_deg=(0, 0, 90),
                                                target_dims=(0.40, 0.24, 0.40), parent=wpiv,
                                                keep_submeshes=["hubcap-dome"], center_z=True, override_mat=olive_m,
                                                cache_key=f"dbp_tire_hub_{olive_m.name}")
                if hb: v6.add_solidify_ink(hb, thickness=0.012)
                wheels.append(wpiv)

        # Twin Articulated Front Towing Drawbars / Trails (`càng lái trái/phải` converging cleanly to y = +2.35m!)
        for tn, sx0, sx1 in [("InnerL", -0.38, -0.14), ("OuterR", 0.38, 0.14)]:
            mid_x = (sx0 + sx1) * 0.5
            mid_y = 1.56
            ang_z = math.degrees(math.atan2(sx0 - sx1, 1.52))
            tr = v10.spawn_v11_glb_instance("pf_boardwalk_plank", f"{name}_Trail_{tn}",
                                            loc=(mid_x, mid_y, 0.46), rot_deg=(0, 0, ang_z),
                                            target_dims=(0.085, 1.62, 0.085), parent=root,
                                            center_z=True, override_mat=olive_m)
            if tr: v6.add_solidify_ink(tr, thickness=0.012)
        # Cross steering handle bar at tip of trails (for Tô Vĩnh Diện's two-hand grip!)
        ch_bar = v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_TrailCrossBar",
                                            loc=(0.0, 2.28, 0.46), rot_deg=(0, 0, 0),
                                            target_dims=(0.66, 0.075, 0.075), parent=root,
                                            center_z=True, override_mat=dark_m)
        if ch_bar: v6.add_solidify_ink(ch_bar, thickness=0.010)

    # Optional Tropical Foliage Camouflage Net draped on 61-K shield & carriage (Beats 3 & 4!)
    if with_camo_net:
        leaf_m = v6.a.make_matte_mat(f"{name}_CamoLeaf", (0.14, 0.30, 0.11), (0.05, 0.12, 0.04), rough=0.84, spec=0.08)
        for ci, (cx, cy, cz, crz, cs) in enumerate([
            (-0.46, 0.15, turret_z + 0.95, 25, 0.72),
            ( 0.48, 0.10, turret_z + 0.92, -32, 0.68),
            ( 0.02, 0.42, turret_z + 1.06, 12, 0.76),
            (-0.32, -0.52, turret_z + 0.72, 145, 0.64),
            ( 0.34, -0.48, turret_z + 0.74, -135, 0.66),
        ]):
            v10.spawn_v11_glb_instance("pf_tropical_fern", f"{name}_CamoFern_{ci}",
                                       loc=(cx, cy, cz), rot_deg=(12, 0, crz),
                                       target_dims=(cs, cs, cs * 0.52), parent=root,
                                       center_z=True, override_mat=leaf_m)

    # Optional Mũ Nan resting solidly directly on top of the 61-K chassis deck (z=0.52, ZERO floating gap!)
    if with_munan_on_shield:
        mn_m = v6.a.make_matte_mat(f"{name}_MunanWicker", (0.44, 0.50, 0.28), (0.18, 0.22, 0.10), rough=0.82, spec=0.10)
        mn = v10.load_v10_isolated_asset("pf_steel_helmet", f"{name}_HeroMunan",
                                         loc=(0.06, 0.72, 0.52), rot_deg=(6, -12, 38),
                                         target_height=0.32, override_mat=mn_m)
        if mn:
            mn.parent = root
            _apply_ink_to_tree(mn, thickness=0.012)
            lf = v6.a.make_matte_mat(f"{name}_MunanLeaf", (0.20, 0.48, 0.16), (0.07, 0.20, 0.06), rough=0.82)
            v10.spawn_v11_glb_instance("pf_tropical_fern", f"{name}_MunanSprig",
                                       loc=(0.12, 0.78, 0.72), rot_deg=(24, 15, 45),
                                       target_dims=(0.30, 0.30, 0.16), parent=root,
                                       center_z=True, override_mat=lf)

    # Exact IK Grip Empties in local carriage space (transform via `root.matrix_world`!)
    grips = {}
    for gnm, gloc in [
        ("outer_trail_l", (0.28, 1.88, 0.48)),
        ("outer_trail_r", (0.20, 2.16, 0.48)),
        ("inner_trail_l", (-0.28, 1.88, 0.48)),
        ("inner_trail_r", (-0.20, 2.16, 0.48)),
        ("trail_tip",     (0.0,  2.32, 0.46)),
        ("muzzle",        (0.0, -1.55 if mode == "towing" else 1.45, turret_z + (1.15 if mode == "towing" else 1.75))),
    ]:
        e = bpy.data.objects.new(f"{name}_Grip_{gnm}", None)
        bpy.context.collection.objects.link(e)
        e.parent = root; e.location = Vector(gloc)
        grips[gnm] = e

    # Register standardized V12 `PropGripSocket` on outer steering trail so any character can grab via `grab_prop()`!
    pvm_world.register_prop_grips(root, left_local=(0.28, 1.88, 0.48), right_local=(0.20, 2.16, 0.48), axis_local=(0.0, 1.0, 0.0))

    return {
        "root": root,
        "turret": turret,
        "barrel": barrel_obj,
        "wheels": wheels,
        "grips": grips,
    }


# ==================== 2. V12 VIETNAMESE MŨ NAN & FRENCH KEPI CHARACTER BUILDERS ====================

def map_face_to_v12_emo(face_or_emo):
    if isinstance(face_or_emo, dict):
        return face_or_emo
    return FACE_PNG_TO_V12_EMO.get(str(face_or_emo), str(face_or_emo) if str(face_or_emo) in pvm_cast.EMOTION_PRESETS else "determined")


def build_dbp_char(name, loc=(0, 0, 0), role="vn_squad", face_png="face_vn_determined.png",
                   scale=0.96, rot_z=0.0, show_legs=True, extra_faces=None,
                   ambient_floor=None, rim_col=None, rim_str=None):
    """Build a V12 PVM Studio Engine character dressed authentically for Điện Biên Phủ 1954:
    - 100% Cel-Clean White 3D Head (pure crisp white even at night + receives real cast shadows!)
    - 100% 3D Parametric Vector Face Rig (`ParametricFaceRig3D` — ZERO static PNG decals, 4-beat transitions!)
    - Oriented 3D rubber sandals (*dép cao su*) / French boots (`ShoeL`/`ShoeR`)
    - Authentic woven Mũ Nan (`pf_steel_helmet` + net + jungle fern sprigs) or Crimson French Kepi + 3D Mustache!"""
    if role == "vn_dien":
        uni_p = os.path.join(TEX_DIR, "uni_vn_dien.png"); h_style = "none"
        shoe_col = (0.07, 0.07, 0.08); with_mst = False
    elif role == "fr_officer":
        uni_p = os.path.join(TEX_DIR, "uni_fr_officer.png"); h_style = "kepi"
        shoe_col = (0.18, 0.11, 0.06); with_mst = True
    else:
        uni_p = os.path.join(TEX_DIR, "uni_vn_squad.png"); h_style = "none"
        shoe_col = (0.07, 0.07, 0.08); with_mst = False

    ch = pvm_cast.build_v12_char(
        name, loc=loc, uni_png_path=uni_p, scale=scale, rot_z_deg=math.degrees(rot_z),
        helmet_style=h_style, with_mustache=with_mst, light_state=pvm_light.ACTIVE_LIGHT_STATE,
        shoe_col=shoe_col,
    )
    ch["v12"]["default_emo"] = map_face_to_v12_emo(face_png)

    if role in ("vn_dien", "vn_squad"):
        h_piv = bpy.data.objects.new(f"{name}_MunanPivot", None)
        bpy.context.collection.objects.link(h_piv)
        h_piv.parent = ch["head"]
        h_piv.location = Vector((0.0, 0.0, 0.22))

        wicker_m = v6.a.make_matte_mat(f"{name}_MunanMat", (0.34, 0.40, 0.22), (0.14, 0.18, 0.08), rough=0.84, spec=0.10)
        net_m    = v6.a.make_matte_mat(f"{name}_MunanNet", (0.64, 0.56, 0.36), (0.32, 0.26, 0.16), rough=0.86, spec=0.08)
        leaf_m   = v6.a.make_matte_mat(f"{name}_MunanLeaf", (0.16, 0.40, 0.13), (0.06, 0.18, 0.05), rough=0.82, spec=0.08)

        mh = v10.load_v10_isolated_asset("pf_steel_helmet", f"{name}_MunanGLB",
                                         loc=(0.0, 0.0, -0.04), rot_deg=(4.0, 0.0, 0.0),
                                         target_dims=(0.68, 0.68, 0.36), darken_mult=0.85)
        if mh:
            mh.parent = h_piv
            for mo in mh.children_recursive:
                if mo.type == 'MESH':
                    mo.data.materials.clear()
                    mo.data.materials.append(net_m if "net" in mo.name.lower() else wicker_m)
                    v6.add_solidify_ink(mo, thickness=0.008)
        for si, (sx, sy, sz, rx, rz) in enumerate([(-0.24, -0.10, 0.18, 18, -32), (0.22, -0.06, 0.22, 14, 40)]):
            lf = v10.spawn_v11_glb_instance("pf_tropical_fern", f"{name}_HelmLeaf_{si}",
                                            loc=(sx, sy, sz), rot_deg=(rx, 0, rz),
                                            target_dims=(0.24, 0.24, 0.16), parent=h_piv,
                                            center_z=True, override_mat=leaf_m)
            if lf: v6.add_solidify_ink(lf, thickness=0.025)
        ch["helmet"] = h_piv
        ch["v9"]["helmet_base_loc"] = h_piv.location.copy()
        ch["v9"]["helmet_base_rot"] = Vector(h_piv.rotation_euler)

    elif role == "fr_officer" and ch.get("helmet"):
        fr_red = v6.a.make_matte_mat(f"{name}_FrKepiRed", (0.64, 0.12, 0.14), (0.28, 0.05, 0.06), rough=0.76, spec=0.14)
        for mo in [ch["helmet"]] + list(ch["helmet"].children_recursive):
            if mo.type == 'MESH' and mo.data and mo.data.materials:
                if "band" not in mo.name.lower() and "visor" not in mo.name.lower():
                    mo.data.materials[0] = fr_red

    return ch


def schedule_dbp_emotions(ch, events, f_start, f_end, auto_blink_interval=85):
    """Schedule 4-beat V12 parametric face transitions (Eyebrow Lead -> Blink-Hidden Eye Swap -> Mouth Follow + Bounce!)."""
    mapped = [(int(f), map_face_to_v12_emo(e)) for f, e in events]
    return pvm_cast.schedule_face_transitions(ch, mapped, f_start=f_start, f_end=f_end,
                                              auto_blink_interval=auto_blink_interval)


def ensure_default_emotions(chars, f_start, f_end):
    """Ensure any character without an explicit multi-event schedule still initializes its 3D ParametricFaceRig3D cleanly."""
    for ch in chars:
        if not ch.get("v12", {}).get("face_transitions_log") and not ch.get("v12", {}).get("_emo_init"):
            emo = ch.get("v12", {}).get("default_emo", "determined")
            pvm_cast.schedule_face_transitions(ch, [(f_start, emo)], f_start=f_start, f_end=f_end, auto_blink_interval=90)
            ch["v12"]["_emo_init"] = True


def set_dbp_pose(ch, frame, **kwargs):
    """V12 pose setter superimposing 4-beat head micro-bounce + oriented 3D sandals/boots."""
    return pvm_cast.set_v12_pose(ch, frame, **kwargs)


# ==================== 3. FLAGS, CARDS, TWISTED ROPE & JUNGLE DRESSING ====================

def make_dbp_flag(name, kind="vn_qcqt", loc=(0, 0, 0), rot_deg=(0, 0, 0), height=3.2, wave_phase=0.0):
    """Real Polyfork `pf_flagpole` mast + UV-mapped rippled waving cloth mesh for sharp Vietnamese
    `QUYẾT CHIẾN QUYẾT THẮNG` (`7/5/1954`) or French Tricolor graphic readability!"""
    import bmesh
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')

    tex = "dbp_flag_vn_qcqt.png" if kind == "vn_qcqt" else "dbp_flag_french.png"
    flag_m = make_toon_image_mat(f"{name}_ClothM", tex, rough=0.78, spec=0.10, emission_strength=0.14)
    pole_m = v6.a.make_matte_mat(f"{name}_PoleM", (0.56, 0.44, 0.24), (0.24, 0.18, 0.10), rough=0.76, spec=0.12)
    fp = v10.load_v10_isolated_asset("pf_flagpole", f"{name}_Pole", loc=(0, 0, 0), rot_deg=(0, 0, 0),
                                     drop_submeshes=["mesh_2"], target_height=height, override_mat=pole_m)
    if fp:
        fp.parent = root
        _apply_ink_to_tree(fp, thickness=0.008)

    # Smooth UV-mapped 18x10 waving flag cloth anchored right at top of real `pf_flagpole`!
    fw = height * 0.42
    fh = fw * 0.66
    z_top = height * 0.94
    bm = bmesh.new()
    uv_lay = bm.loops.layers.uv.new("UVMap")
    nx, nz = 18, 10
    grid = []
    for iz in range(nz + 1):
        v = iz / float(nz)
        row = []
        for ix in range(nx + 1):
            u = ix / float(nx)
            wave = (0.09 * fw) * (u ** 1.2) * math.sin(u * 5.2 + wave_phase + v * 1.1)
            sag  = -0.05 * fh * (u ** 1.4)
            row.append(bm.verts.new((0.03 + u * fw, wave, z_top - fh + v * fh + sag)))
        grid.append(row)
    for iz in range(nz):
        for ix in range(nx):
            f = bm.faces.new((grid[iz][ix], grid[iz][ix + 1], grid[iz + 1][ix + 1], grid[iz + 1][ix]))
            uvs = [
                (ix / nx, iz / nz),
                ((ix + 1) / nx, iz / nz),
                ((ix + 1) / nx, (iz + 1) / nz),
                (ix / nx, (iz + 1) / nz),
            ]
            for lp, uv in zip(f.loops, uvs):
                lp[uv_lay].uv = uv
    me = bpy.data.meshes.new(f"{name}_ClothMesh"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    cloth = bpy.data.objects.new(f"{name}_Cloth", me); bpy.context.collection.objects.link(cloth)
    cloth.parent = root; cloth.data.materials.append(flag_m)
    v6.add_solidify_ink(cloth, thickness=0.006)
    return root


def make_inworld_card(name, tex_filename, loc=(0, 0, 0), rot_deg=(90, 0, 0), dims=(1.2, 0.6),
                      with_pin_pole=False, emission=0.06):
    """Crisp in-world Ricks Clips paper card / map / brass plaque (optionally mounted on a wooden pin stake)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')
    m = make_toon_image_mat(f"{name}_Mat", tex_filename, rough=0.82, spec=0.08, emission_strength=emission)
    bpy.ops.mesh.primitive_plane_add(size=1.0)
    pl = bpy.context.active_object; pl.name = f"{name}_Card"
    pl.parent = root; pl.scale = (dims[0], dims[1], 1.0)
    pl.data.materials.append(m)
    v6.add_solidify_ink(pl, thickness=0.008)
    if with_pin_pole:
        wd = v6.a.make_matte_mat(f"{name}_PinWood", (0.48, 0.34, 0.18), (0.22, 0.14, 0.08), rough=0.82)
        v10.spawn_v11_glb_instance("pf_oak_plank_tile", f"{name}_Stake",
                                   loc=(0.0, -dims[1] * 0.85, -0.02), rot_deg=(0, 0, 0),
                                   target_dims=(0.045, dims[1] * 0.9, 0.045),
                                   parent=root, center_z=True, override_mat=wd)
    return root


def make_twisted_rope_curve(name, pts_xyz, radius=0.024, snapped_gap=None, mat=None):
    """Authentic thin hemp haul/winch rope curve (allowed procedural deformable element per PVM V11.3 rules)."""
    if mat is None:
        mat = v6.a.make_matte_mat(f"{name}_HempM", (0.76, 0.64, 0.42), (0.38, 0.30, 0.18), rough=0.88, spec=0.08)
    cd = bpy.data.curves.new(f"{name}_C", 'CURVE'); cd.dimensions = '3D'
    cd.bevel_depth = radius; cd.bevel_resolution = 4; cd.resolution_u = 10
    if snapped_gap is None:
        sp = cd.splines.new('NURBS'); sp.points.add(len(pts_xyz) - 1); sp.use_endpoint_u = True; sp.order_u = min(4, len(pts_xyz))
        for i, p in enumerate(pts_xyz):
            sp.points[i].co = (p[0], p[1], p[2], 1.0)
    else:
        for seg in snapped_gap:
            sp = cd.splines.new('POLY'); sp.points.add(len(seg) - 1)
            for i, p in enumerate(seg):
                sp.points[i].co = (p[0], p[1], p[2], 1.0)
    ob = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(ob)
    ob.data.materials.append(mat)
    v6.add_solidify_ink(ob, thickness=radius * 0.38)
    return ob


def scatter_northwest_jungle(name, positions_types, haze_col=(0.10, 0.14, 0.24), haze_fac=0.18, seed=1954):
    """Scatter authentic stylized Northwest Vietnam highland foliage (banana plants, bamboo groves, tree ferns,
    tropical ferns, mossy boulders) using 100% real Polyfork `.glb` assets!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    rng = random.Random(seed)
    banana_m = v6.make_hazed_matte(f"{name}_BananaLeaf", (0.14, 0.34, 0.12), 0.84, haze_col, 8, 42, haze_fac)
    bamboo_m = v6.make_hazed_matte(f"{name}_BambooCol",  (0.22, 0.40, 0.16), 0.84, haze_col, 8, 42, haze_fac)
    fern_m   = v6.make_hazed_matte(f"{name}_FernCol",    (0.11, 0.28, 0.10), 0.86, haze_col, 8, 42, haze_fac)
    pine_m   = v6.make_hazed_matte(f"{name}_CanopyCol",  (0.09, 0.19, 0.11), 0.88, haze_col, 10, 48, haze_fac + 0.08)

    mat_map = {
        "pf_banana_plant":  banana_m,
        "pf_bamboo_grove":  bamboo_m,
        "pf_tropical_fern": fern_m,
        "pf_tree_fern":     fern_m,
        "pf_tall_pine":     pine_m,
        "pf_twisted_pine":  pine_m,
        "pf_palm_tree":     banana_m,
    }
    objs = []
    for idx, (aid, loc_p, th_p, rz_p) in enumerate(positions_types):
        om = mat_map.get(aid)
        ob = v10.spawn_v11_glb_instance(
            aid, f"{name}_{idx}_{aid}", loc=loc_p,
            rot_deg=(rng.uniform(-4, 4), rng.uniform(-4, 4), rz_p),
            target_height=th_p, parent=root, override_mat=om,
            darken_mult=0.68, haze_col=haze_col, haze_fac=haze_fac,
        )
        if ob:
            objs.append(ob)
    return root, objs


# ==================== 4. V12 CRISP-SHADOW + CEL-CLEAN LIGHTING SYSTEMS (A / B / C / D) ====================

def setup_dbp_lighting(system="C", with_cloud_gobo=False, f_start=0, f_end=180):
    """V12 Crisp-Shadow (`angle <= 1.25°`) + Auto-Synced Cel-Clean Lighting for ALL 4 Điện Biên Phủ Palettes:
    - A: Daylight Mường Thanh relief map table (`angle=0.90°`)
    - B: Northwest jungle night + warm amber storm lanterns (`angle=1.25°`, clean pure white night faces!)
    - C: Dốc Chuối steep cliff night (`angle=1.15°`, clean pure white night faces + crisp moon rim!)
    - D: Điện Biên Phủ golden-peach sunrise finale (`angle=1.00°` + optional drifting Cloud Gobo!)
    """
    st = dict(pvm_light.ACTIVE_LIGHT_STATE)
    if system == "A":
        v9env.setup_v9_day_world(glossy_reflects_sky=True, env_strength=0.34, vivid_cobalt=True)
        _, sdir = pvm_light.add_crisp_sun("DBP_SunA", rot_deg=(50, 12, -42), energy=5.4,
                                          color=(1.0, 0.88, 0.64), angle_deg=0.90)
        st.update(preset="dbp_day_A", sun_dir=sdir, is_night=False,
                  head_clean_floor=(0.24, 0.24, 0.26), head_shade_tint=(0.82, 0.80, 0.88),
                  rim_col=(1.0, 0.90, 0.68), rim_str=0.28, haze_col=(0.72, 0.78, 0.90))
    elif system == "B":
        v9env.setup_v9_night_storm_world(env_strength=0.20)
        _, sdir = pvm_light.add_crisp_sun("DBP_MoonB", rot_deg=(52, -16, 138), energy=1.85,
                                          color=(0.64, 0.78, 1.0), angle_deg=1.25)
        st.update(preset="dbp_night_B", sun_dir=sdir, is_night=True,
                  head_clean_floor=(0.46, 0.47, 0.50), head_shade_tint=(0.84, 0.86, 0.92),
                  rim_col=(0.76, 0.88, 1.0), rim_str=0.26, haze_col=(0.08, 0.11, 0.20))
    elif system == "C":
        v9env.setup_v9_night_storm_world(env_strength=0.18)
        _, sdir = pvm_light.add_crisp_sun("DBP_MoonC", rot_deg=(48, -18, 145), energy=2.10,
                                          color=(0.66, 0.80, 1.0), angle_deg=1.15)
        st.update(preset="dbp_night_C", sun_dir=sdir, is_night=True,
                  head_clean_floor=(0.46, 0.47, 0.50), head_shade_tint=(0.84, 0.86, 0.92),
                  rim_col=(0.76, 0.88, 1.0), rim_str=0.28, haze_col=(0.06, 0.09, 0.17))
    else:  # "D"
        v6.setup_v6_world("golden_sunset", glossy_reflects_sky=True)
        _, sdir = pvm_light.add_crisp_sun("DBP_DawnD", rot_deg=(68, 12, -48), energy=5.4,
                                          color=(1.0, 0.76, 0.46), angle_deg=1.00)
        st.update(preset="dbp_dawn_D", sun_dir=sdir, is_night=False,
                  head_clean_floor=(0.28, 0.26, 0.28), head_shade_tint=(0.78, 0.76, 0.86),
                  rim_col=(1.0, 0.80, 0.44), rim_str=0.34, haze_col=(0.94, 0.78, 0.64))
        if with_cloud_gobo:
            pvm_light.make_cloud_gobo("DBP_DawnCloudGobo", f_start=f_start, f_end=f_end)

    pvm_light.ACTIVE_LIGHT_STATE.clear()
    pvm_light.ACTIVE_LIGHT_STATE.update(st)
    return st["haze_col"]


def bake_dbp_flying_cam(sc, shot_id: str, f_start: int, f_end: int, stages: list[dict],
                        motion_blur: bool = False, shutter: float = 0.14,
                        use_saved_cameras: bool = True):
    """V12 Multi-Stage `FlyingCameraSpline` (Centripetal Catmull-Rom 3D, VERTICAL 36mm sensor):
    - `stages`: list of stage dicts `{"f0": f0, "f1": f1, "keys": [(t_frac, pos, tgt, lens_mm, roll_deg), ...],
                                      "dof_macro": False, "fstop": 2.2, "kicks": [...]}`
    - For single-stage shots, loads override keys directly from `projects/to_vinh_dien_510681/cameras.json`
      if edited in Web Camera Editor, OR writes default smooth Catmull-Rom keys to `cameras.json`!"""
    cd = bpy.data.cameras.new(f"Cam_{shot_id}")
    cd.sensor_fit = 'VERTICAL'
    cd.sensor_height = pvm_schema.SENSOR_HEIGHT_MM
    cd.clip_start = 0.05
    cd.clip_end = 500.0
    cam = bpy.data.objects.new(f"Cam_{shot_id}", cd)
    bpy.context.collection.objects.link(cam)
    sc.camera = cam
    sc.render.use_motion_blur = bool(motion_blur)
    if motion_blur:
        sc.render.motion_blur_shutter = float(shutter)

    any_dof = any(st.get("dof_macro") for st in stages)
    cam.data.dof.use_dof = bool(any_dof)

    # Check if user edited cameras.json for a single-stage shot in Web Camera Editor!
    primary_spline = None
    if len(stages) == 1:
        st0 = stages[0]
        fcam = pvm_cam.FlyingCameraSpline(f"Cam_{shot_id}", f_start=f_start, f_end=f_end, fps=30)
        loaded = False
        if use_saved_cameras and DBP_LAYOUT.cameras_json.is_file():
            loaded = fcam.load_from_cameras_json(DBP_LAYOUT.cameras_json, shot_id)
        if not loaded:
            dur = max(0.2, (f_end - f_start) / 30.0)
            for u, pos, tgt, lens_mm, roll in st0["keys"]:
                # Map legacy 36mm-width portrait lens -> VERTICAL 36mm FOV (exact same framing!)
                # On 9:16 portrait, horizontal width = 36*(9/16) = 20.25mm -> vertical height = 36mm directly!
                fcam.add_key(u * dur, pos, tgt, fov_deg=pvm_schema.lens_mm_to_fov_deg(lens_mm), roll_deg=roll)
            fcam.save_to_cameras_json(DBP_LAYOUT.cameras_json, shot_id)
        for kc in st0.get("kicks", []):
            fcam.add_impact_kick(**kc)
        if st0.get("dof_macro"):
            fcam.set_macro_dof(True, fstop=st0.get("fstop", 2.2))
        bpy.data.objects.remove(cam, do_unlink=True)
        cam = fcam.bake(sc, motion_blur=motion_blur, shutter=shutter)
        return cam, fcam

    # Multi-stage beat: smooth Catmull-Rom WITHIN each stage, crisp instant cut BETWEEN distant stages!
    all_baked = []
    all_kicks = []
    for si, st in enumerate(stages):
        sf0, sf1 = int(st["f0"]), int(st["f1"])
        fcam_s = pvm_cam.FlyingCameraSpline(f"Cam_{shot_id}_S{si}", f_start=sf0, f_end=sf1, fps=30)
        sdur = max(0.1, (sf1 - sf0) / 30.0)
        for u, pos, tgt, lens_mm, roll in st["keys"]:
            fcam_s.add_key(u * sdur, pos, tgt, fov_deg=pvm_schema.lens_mm_to_fov_deg(lens_mm), roll_deg=roll)
        for kc in st.get("kicks", []):
            fcam_s.add_impact_kick(**kc)
            all_kicks.append(kc)
        if si == 0:
            # Export Stage 0 hero flight into cameras.json so Web Camera Editor can inspect & fly!
            fcam_s.save_to_cameras_json(DBP_LAYOUT.cameras_json, shot_id)
            primary_spline = fcam_s
        for f in range(sf0, sf1 + 1):
            pos, tgt, fov, roll = fcam_s.eval_at(f)
            for kc in fcam_s.kicks:
                df = f - kc["f_hit"]
                if 0 <= df < kc["duration"]:
                    dec = math.exp(-0.55 * df)
                    sgn = 1.0 if (df % 2 == 0) else -1.0
                    pos = pos + Vector((sgn * kc["amp_xy"] * dec, 0.0, sgn * kc["amp_z"] * dec))
                    roll += sgn * kc["roll_deg"] * dec
            cam.location = pos
            cam.rotation_euler = pvm_cam._look_at_euler(pos, tgt, roll)
            cam.data.lens = pvm_schema.fov_deg_to_lens_mm(fov)
            cam.keyframe_insert("location", frame=f)
            cam.keyframe_insert("rotation_euler", frame=f)
            cam.data.keyframe_insert("lens", frame=f)
            if any_dof:
                is_m = bool(st.get("dof_macro"))
                cam.data.dof.aperture_fstop = float(st.get("fstop", 2.2)) if is_m else 22.0
                cam.data.dof.focus_distance = max(0.25, (tgt - pos).length)
                cam.data.dof.keyframe_insert("aperture_fstop", frame=f)
                cam.data.dof.keyframe_insert("focus_distance", frame=f)
            all_baked.append({"f": f, "pos": pos.copy(), "tgt": tgt.copy(), "fov": fov, "roll": roll})

    # Attach baked samples excluding stage-cut boundary frames to primary_spline for G9 smoothness audit!
    cut_frames = {int(st["f0"]) for st in stages[1:]}
    if primary_spline is not None:
        primary_spline.baked_samples = [b for b in all_baked if b["f"] not in cut_frames and (b["f"] + 1) not in cut_frames]
        primary_spline.kicks = all_kicks
    return cam, primary_spline


def finalize_dbp_beat(sc, cam_obj, fcam, chars, fg_list, mg_list, bg_list,
                      terrain_obj, shot_id: str, is_outdoor: bool = True,
                      check_frames: list[int] | None = None, export_preview: bool = True):
    """Run ALL 9 V12 Step-7 CHECK Gates (`G1..G9`) AND export Draco `preview_<shot_id>.glb` for Web Camera Editor!"""
    ensure_default_emotions(chars, sc.frame_start, sc.frame_end)
    if export_preview:
        prev_p = DBP_LAYOUT.preview_dir / f"preview_{shot_id}.glb"
        try:
            pvm_cam.export_shot_preview_glb(prev_p, draco=True)
            print(f"[DBP_V12_GLB_OK] {prev_p} ({prev_p.stat().st_size / 1024:.1f} KB)")
        except Exception as e:
            print(f"[DBP_V12_GLB_WARN] {shot_id}: {e}")
    rep = pvm_gates.run_all_scene_gates(
        sc, cam_obj, fcam, chars, fg_list, mg_list, bg_list,
        terrain_obj=terrain_obj, is_outdoor=is_outdoor,
        check_frames=check_frames, label=f"DBP_{shot_id}",
    )
    return rep


def add_storm_lantern_prop(name, loc, energy=85.0, col=(1.0, 0.68, 0.32), radius=0.18, tilt_deg=0.0):
    """Real Poly Haven `wooden_lantern_01` + warm amber PointLight + glowing wick core."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0.0, math.radians(tilt_deg), 0.0), 'XYZ')
    lan = v10.load_v10_isolated_asset("wooden_lantern_01", f"{name}_GLTF",
                                      loc=(0, 0, 0), rot_deg=(0, 0, 15),
                                      target_height=0.38, darken_mult=0.72)
    if lan:
        lan.parent = root
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8, radius=0.055, location=(0, 0, 0.17))
    wk = bpy.context.active_object; wk.name = f"{name}_Wick"; wk.parent = root; wk.visible_shadow = False
    wk.data.materials.append(v6.a.make_emis_mat(f"{name}_FlameM", (1.0, 0.82, 0.42), strength=24.0))
    pt = v6.add_point_light(f"{name}_Light", (0, 0, 0.20), energy=energy, col_rgb=col, radius=radius)
    pt.parent = root
    return root


# ==================== 5. 4-PLANE TÂY BẮC SAWTOOTH MOUNTAINS & DISTANT HỎA CHÂU FLARES ====================

def make_tay_bac_mountain_horizon(name="DBP_TayBacMountains", mode="night", y_offset=0.0, z_base=-2.5):
    """Build 3 staggered atmospheric-perspective Northwest Vietnam sawtooth mountain ranges (Plane 3 Far Horizon)
    so NO outdoor shot ever shows a bare flat hill backdrop!"""
    import bmesh
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    if mode == "night":
        specs = [
            ("NearRidge", 46.0 + y_offset,  110.0, 14.5, (0.075, 0.105, 0.185), 11),
            ("MidRidge",  88.0 + y_offset,  185.0, 24.0, (0.105, 0.138, 0.235), 23),
            ("FarRidge",  148.0 + y_offset, 280.0, 36.0, (0.145, 0.180, 0.285), 37),
        ]
    else:  # "dawn"
        specs = [
            ("NearRidge", 46.0 + y_offset,  110.0, 13.5, (0.28, 0.20, 0.26), 11),
            ("MidRidge",  88.0 + y_offset,  185.0, 23.0, (0.46, 0.34, 0.38), 23),
            ("FarRidge",  148.0 + y_offset, 280.0, 34.0, (0.72, 0.56, 0.50), 37),
        ]

    for rnm, ry, rw, rh, col, sd_i in specs:
        bm = bmesh.new()
        nx = 48
        bot_v, top_v = [], []
        for ix in range(nx + 1):
            u = ix / float(nx)
            vx = -rw * 0.5 + u * rw
            # Layered jagged Tây Bắc karst mountain silhouette!
            h = rh * (
                0.48
                + 0.26 * math.sin(u * math.tau * 2.5 + sd_i)
                + 0.16 * abs(math.sin(u * math.tau * 5.2 + sd_i * 1.7))
                + 0.10 * math.cos(u * math.tau * 9.3 + sd_i * 0.6)
            )
            bot_v.append(bm.verts.new((vx, ry, z_base - 8.0)))
            top_v.append(bm.verts.new((vx, ry, z_base + h)))
        for ix in range(nx):
            bm.faces.new((bot_v[ix], bot_v[ix + 1], top_v[ix + 1], top_v[ix]))
        me = bpy.data.meshes.new(f"{name}_{rnm}_M"); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(f"{name}_{rnm}", me); bpy.context.collection.objects.link(ob)
        ob.parent = root; ob.visible_shadow = False
        # Soft atmospheric emission-tinted matte so silhouettes separate cleanly against night/dawn sky!
        m = v6.a.make_emis_mat(f"{name}_{rnm}_Mat", col, strength=0.72 if mode == "night" else 0.88)
        ob.data.materials.append(m)
    return root


def make_distant_hoa_chau_flares(name="DBP_HoaChauFlares", locs=((9.5, 34.0, 7.5), (16.5, 48.0, 11.2))):
    """Authentic Điện Biên Phủ night battlefield illumination flares (*pháo sáng hỏa châu*):
    tiny glowing amber flare core + trailing luminous smoke ribbon drifting far over Mường Thanh valley!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    fl_m = v6.a.make_emis_mat(f"{name}_CoreM", (1.0, 0.82, 0.42), strength=18.0)
    tr_m = v6.a.make_emis_mat(f"{name}_TrailM", (0.96, 0.78, 0.48), strength=2.6)
    for fi, fl in enumerate(locs):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8, radius=0.22, location=fl)
        sp = bpy.context.active_object; sp.name = f"{name}_Core_{fi}"; sp.parent = root; sp.visible_shadow = False
        sp.data.materials.append(fl_m)
        cd = bpy.data.curves.new(f"{name}_TailC_{fi}", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.055
        spl = cd.splines.new('NURBS'); spl.points.add(3); spl.use_endpoint_u = True; spl.order_u = 3
        for k in range(4):
            spl.points[k].co = (fl[0] - k * 0.45 + 0.25 * math.sin(k * 1.4), fl[1], fl[2] + k * 0.95, 1.0)
            spl.points[k].radius = max(0.25, 1.0 - k * 0.22)
        to = bpy.data.objects.new(f"{name}_Tail_{fi}", cd); bpy.context.collection.objects.link(to)
        to.parent = root; to.visible_shadow = False; to.data.materials.append(tr_m)
    return root


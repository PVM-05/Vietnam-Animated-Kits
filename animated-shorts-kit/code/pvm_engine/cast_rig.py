"""PVM V13 Cast Engine: 29-Expression ParametricFaceRig3D + Continuous Eye Morph + Head Squash & Bounce +
Highlighted Hats/Hair + 11-Joint 3D Skeleton & Grip System.

Matches 1:1 EVERY character & expression requirement:
  1. 29 Full Reference Expressions (`EMOTION_PRESETS`) + Infinite Arbitrary Emotion Blending
     (`blend_emotions({"surprised": 0.55, "worried": 0.45}, custom={...})`)!
     - Independent L/R eyebrows (`brow_y_l/r`, `brow_tilt_l/r`) for `one_brow_up`, `skeptical`, `wink`
     - Independent L/R eye shapes: `pill`, `wide`, `squint`, `angry_v`, `happy_arc`, `asleep`, `terror_glow`
     - 7 expressive 3D mouth modes: `line`, `open_d` (with red tongue!), `grit`, `o_mouth`, `wavy`, `grin_teeth`, `tongue_out`
     - 6 comic overlays: red anger `vein`, blue `sweat`, rosy `blush`, radiating `panic` lines,
       purple `flush` (`RageFlush` shader animation!), and temple `steam` clouds!
  2. Smooth 11-Frame Expression Transitions (`f0..f10`, ZERO 1-frame snap!):
     - Continuous eye expansion/shrink for `pill <-> wide` transitions (`f0..f10` with `f8` overshoot!)
     - Blink-hidden invisible swap for discrete eye geometry changes (`pill -> angry_v`, `happy_arc`, etc.)
     - Eyebrows lead -> eyes morph/blink -> mouth follows -> volume-preserving HEAD SQUASH & BOUNCE!
  3. Head-Tracked Highlighted Accessories (`hard_hat`, `cap_striped`, `hair_spiky`, `brodie`, `pith`, `kepi`):
     - Parented to `ch["head"]` so they tilt, lean, rotate, and squash/bounce with the head + own highlights!
  4. Unified 11-Joint 3D Skeleton (`v9_anim_rig`) + Oriented 3D Shoes + `grab_prop()` for Real 3D Objects!
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector, Euler

ENGINE_DIR = Path(__file__).resolve().parent
CODE_DIR = ENGINE_DIR.parent
MOVIE_DIR = CODE_DIR / "v6_full_movie"
HYBRID_DIR = CODE_DIR / "blender_hybrid_v4"
EXACT_DIR = CODE_DIR / "blender_rics_exact"
for _p in (str(MOVIE_DIR), str(HYBRID_DIR), str(EXACT_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import v6_core as v6
import v7_studio_engine as v7
import v9_anim_rig as v9
import v4_hybrid_rig as rig
from . import light_cel as lcel
from .world_kit import get_prop_grips


# ==================== 1. FULL 29-EXPRESSION LIBRARY + INFINITE BLENDING ====================

def _e(brow_y=0.0, brow_y_l=None, brow_y_r=None, brow_tilt_l=0.0, brow_tilt_r=0.0,
       eye="pill", eye_l=None, eye_r=None, mouth="line", mouth_curve=0.0, mouth_open=0.0,
       mouth_asym=0.0, vein=0.0, sweat=0.0, blush=0.0, panic=0.0, flush=0.0, steam=0.0) -> dict:
    return {
        "brow_y_l": float(brow_y if brow_y_l is None else brow_y_l),
        "brow_y_r": float(brow_y if brow_y_r is None else brow_y_r),
        "brow_tilt_l": float(brow_tilt_l),
        "brow_tilt_r": float(brow_tilt_r),
        "eye_l": str(eye if eye_l is None else eye_l),
        "eye_r": str(eye if eye_r is None else eye_r),
        "mouth_mode": str(mouth),
        "mouth_curve": float(mouth_curve),
        "mouth_open": float(mouth_open),
        "mouth_asym": float(mouth_asym),
        "vein": float(vein),
        "sweat": float(sweat),
        "blush": float(blush),
        "panic": float(panic),
        "flush": float(flush),
        "steam": float(steam),
    }


EMOTION_PRESETS: dict[str, dict] = {
    # --- ROW 1 ---
    "neutral":             _e( 0.000, brow_tilt_l= 0.00, brow_tilt_r= 0.00, eye="pill",       mouth="line",       mouth_curve= 0.00),
    "soft_smile":          _e( 0.006, brow_tilt_l= 0.10, brow_tilt_r=-0.10, eye="pill",       mouth="line",       mouth_curve= 0.65),
    "talking":             _e( 0.008, brow_tilt_l= 0.08, brow_tilt_r=-0.08, eye="pill",       mouth="open_d",     mouth_open= 0.62),
    "bored":               _e(-0.010, brow_tilt_l= 0.00, brow_tilt_r= 0.00, eye="squint",     mouth="line",       mouth_curve= 0.00),
    "deadpan_stare":       _e( 0.004, brow_tilt_l= 0.00, brow_tilt_r= 0.00, eye="wide",       mouth="line",       mouth_curve= 0.00),
    "skeptical":           _e(-0.008, brow_y_l=-0.010, brow_y_r=0.004, brow_tilt_l=-0.26, brow_tilt_r=0.14, eye="squint", mouth="line", mouth_curve=-0.38),
    # --- ROW 2 ---
    "smug":                _e(-0.004, brow_y_l=-0.006, brow_y_r=0.006, brow_tilt_l=-0.10, brow_tilt_r=0.12, eye="squint", mouth="line", mouth_curve=0.42, mouth_asym=0.65),
    "sly_grin":            _e(-0.006, brow_tilt_l=-0.22, brow_tilt_r= 0.22, eye="squint",     mouth="line",       mouth_curve= 0.72),
    "grumpy":              _e(-0.014, brow_tilt_l=-0.34, brow_tilt_r= 0.34, eye="squint",     mouth="line",       mouth_curve=-0.62),
    "annoyed":             _e(-0.012, brow_tilt_l=-0.30, brow_tilt_r= 0.30, eye="squint",     mouth="line",       mouth_curve=-0.42, mouth_asym=-0.55),
    "angry":               _e(-0.016, brow_tilt_l=-0.46, brow_tilt_r= 0.46, eye="squint",     mouth="grit",       mouth_open= 0.62, vein=1.0),
    "shouting":            _e(-0.016, brow_tilt_l=-0.44, brow_tilt_r= 0.44, eye="squint",     mouth="open_d",     mouth_open= 0.92),
    # --- ROW 3 ---
    "rage_flush":          _e(-0.018, brow_tilt_l=-0.52, brow_tilt_r= 0.52, eye="squint",     mouth="grit",       mouth_open= 0.66, flush=1.0, steam=1.0),
    "worried":             _e( 0.012, brow_tilt_l= 0.36, brow_tilt_r=-0.36, eye="wide",       mouth="wavy",       mouth_open= 0.50),
    "nervous_sweat":       _e( 0.012, brow_tilt_l= 0.28, brow_tilt_r=-0.28, eye="wide",       mouth="line",       mouth_curve=-0.40, mouth_asym=-0.35, sweat=1.0),
    "caught_forced_smile": _e( 0.014, brow_tilt_l= 0.24, brow_tilt_r=-0.24, eye="wide",       mouth="grit",       mouth_open= 0.48, sweat=1.0),
    "surprised":           _e( 0.022, brow_tilt_l= 0.16, brow_tilt_r=-0.16, eye="wide",       mouth="o_mouth",    mouth_open= 0.55),
    "shock":               _e( 0.026, brow_tilt_l= 0.22, brow_tilt_r=-0.22, eye="wide",       mouth="open_d",     mouth_open= 0.85),
    # --- ROW 4 ---
    "scream":              _e( 0.024, brow_tilt_l= 0.32, brow_tilt_r=-0.32, eye="wide",       mouth="open_d",     mouth_open= 1.00, panic=1.0),
    "terror_glow":         _e( 0.016, brow_tilt_l= 0.34, brow_tilt_r=-0.34, eye="terror_glow",mouth="grit",       mouth_open= 0.54, sweat=1.0, panic=1.0),
    "pain_squeezed":       _e(-0.008, brow_tilt_l=-0.28, brow_tilt_r= 0.28, eye="angry_v",    mouth="grit",       mouth_open= 0.62, sweat=1.0, panic=1.0),
    "stunned":             _e( 0.010, brow_tilt_l= 0.00, brow_tilt_r= 0.00, eye="wide",       mouth="o_mouth",    mouth_open= 0.22),
    "thrilled_grin":       _e( 0.018, brow_tilt_l= 0.18, brow_tilt_r=-0.18, eye="wide",       mouth="grin_teeth", mouth_open= 0.90),
    "happy":               _e( 0.016, brow_tilt_l= 0.14, brow_tilt_r=-0.14, eye="happy_arc",  mouth="open_d",     mouth_open= 0.72, blush=1.0),
    # --- ROW 5 ---
    "goofy":               _e( 0.016, brow_tilt_l= 0.12, brow_tilt_r=-0.12, eye="wide",       mouth="tongue_out", mouth_open= 0.85),
    "sad":                 _e( 0.010, brow_tilt_l= 0.40, brow_tilt_r=-0.40, eye="pill",       mouth="line",       mouth_curve=-0.72),
    "asleep":              _e( 0.004, brow_tilt_l= 0.04, brow_tilt_r=-0.04, eye="asleep",     mouth="line",       mouth_curve= 0.00),
    "one_brow_up":         _e( 0.000, brow_y_l= 0.022, brow_y_r=-0.006, brow_tilt_l=0.14, brow_tilt_r=-0.06, eye="squint", mouth="line", mouth_curve=0.45, mouth_asym=0.55),
    "wink":                _e( 0.006, brow_y_l= 0.002, brow_y_r= 0.016, brow_tilt_l=0.00, brow_tilt_r=-0.10, eye_l="asleep", eye_r="pill", mouth="line", mouth_curve=0.68, mouth_asym=0.35),
    # --- BACKWARD-COMPATIBLE V12 ALIASES (keeps v12_to_vinh_dien 100% intact!) ---
    "determined":          _e(-0.012, brow_tilt_l=-0.30, brow_tilt_r= 0.30, eye="squint",     mouth="line",       mouth_curve=-0.16),
    "strain_grit":         _e(-0.014, brow_tilt_l=-0.36, brow_tilt_r= 0.36, eye="angry_v",    mouth="grit",       mouth_open= 0.56, sweat=1.0),
    "battle_cry":          _e(-0.016, brow_tilt_l=-0.44, brow_tilt_r= 0.44, eye="wide",       mouth="open_d",     mouth_open= 1.00),
    "shock_solemn":        _e( 0.018, brow_tilt_l= 0.28, brow_tilt_r=-0.28, eye="wide",       mouth="o_mouth",    mouth_open= 0.62),
    "deadpan":             _e(-0.006, brow_tilt_l= 0.00, brow_tilt_r= 0.00, eye="squint",     mouth="line",       mouth_curve= 0.00),
    "laugh":               _e( 0.016, brow_tilt_l= 0.16, brow_tilt_r=-0.16, eye="happy_arc",  mouth="open_d",     mouth_open= 0.85, blush=0.8),
    "tired":               _e(-0.008, brow_tilt_l= 0.26, brow_tilt_r=-0.26, eye="squint",     mouth="line",       mouth_curve=-0.34, sweat=1.0),
    "calm_resolve":        _e(-0.010, brow_tilt_l=-0.22, brow_tilt_r= 0.22, eye="pill",       mouth="line",       mouth_curve=-0.08),
}


def blend_emotions(weights: dict[str, float], custom: dict | None = None) -> dict:
    """Blend arbitrary emotion weights (e.g. `{'surprised': 0.6, 'worried': 0.4}`) AND optional
    direct parametric overrides (`custom={'brow_y_l': 0.024, 'sweat': 1.0, 'mouth_mode': 'wavy'}`)
    to synthesize INFINITE novel expressions beyond the 29 references!"""
    norm_w = {k: max(0.0, float(v)) for k, v in weights.items() if k in EMOTION_PRESETS}
    total = sum(norm_w.values()) or 1.0
    norm = {k: v / total for k, v in norm_w.items()}
    if not norm:
        out = dict(EMOTION_PRESETS["neutral"])
    else:
        out = {}
        num_keys = ("brow_y_l", "brow_y_r", "brow_tilt_l", "brow_tilt_r",
                    "mouth_curve", "mouth_open", "mouth_asym",
                    "vein", "sweat", "blush", "panic", "flush", "steam")
        for nk in num_keys:
            out[nk] = sum(EMOTION_PRESETS[ek][nk] * ew for ek, ew in norm.items())
        dom = max(norm.items(), key=lambda kv: kv[1])[0]
        out["eye_l"] = EMOTION_PRESETS[dom]["eye_l"]
        out["eye_r"] = EMOTION_PRESETS[dom]["eye_r"]
        out["mouth_mode"] = EMOTION_PRESETS[dom]["mouth_mode"]
    if custom:
        for k, v in custom.items():
            if k == "eye_shape":
                out["eye_l"] = str(v); out["eye_r"] = str(v)
            elif k == "brow_y":
                out["brow_y_l"] = float(v); out["brow_y_r"] = float(v)
            else:
                out[k] = v
    return out


# ==================== 2. PARAMETRIC 3D VECTOR FACE RIG (V13) ====================

def _face_mat(name: str, col_rgb: tuple, emission: float = 0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    if emission >= 0.85:
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*col_rgb, 1.0)
        em.inputs["Strength"].default_value = emission
        nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
        return m
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*col_rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.92
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.03
    if emission > 0.0 and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*col_rgb, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def _make_curve_bar(name: str, pts_xyz: list[tuple], radius: float, mat, parent, cyclic=False):
    cd = bpy.data.curves.new(f"{name}_C", 'CURVE')
    cd.dimensions = '3D'
    cd.bevel_depth = radius
    cd.bevel_resolution = 3
    cd.use_fill_caps = True
    sp = cd.splines.new('POLY')
    sp.points.add(len(pts_xyz) - 1)
    for i, p in enumerate(pts_xyz):
        sp.points[i].co = (p[0], p[1], p[2], 1.0)
    sp.use_cyclic_u = bool(cyclic)
    o = bpy.data.objects.new(name, cd)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    o.visible_shadow = False
    o.data.materials.append(mat)
    return o


def _head_front_y(x: float, z: float, rx=0.330, ry=0.278, rz=0.302, lift=0.016) -> float:
    """Exact front surface Y coordinate on `v4_hybrid_rig` tapered oblate 3D head."""
    nz = max(-1.0, min(1.0, z / rz))
    taper = 1.0 + 0.06 * nz - 0.08 * (max(0.0, -nz) ** 1.4)
    q = max(0.05, 1.0 - (x / (rx * taper)) ** 2 - (z / rz) ** 2)
    return -(ry * taper * math.sqrt(q) + lift)


def _make_filled_disc_mesh(name: str, pts_2d: list[tuple[float, float]], y_off: float, mat, parent):
    """Build a crisp flat front-facing vector polygon (for D-mouth, tongue, grins, rosy cheeks)."""
    bm = bmesh.new()
    verts = [bm.verts.new((px, y_off, pz)) for px, pz in pts_2d]
    bm.faces.new(verts)
    me = bpy.data.meshes.new(f"{name}_M")
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.parent = parent
    o.visible_shadow = False
    o.data.materials.append(mat)
    return o


def attach_parametric_face_rig(head_obj, name_prefix="Char", with_mustache=False,
                               head_mat=None) -> dict:
    """Attach V13 Full 29-Expression 3D Parametric Vector Face Rig directly onto `head_obj`."""
    ink_m    = _face_mat("V13_FaceInk",    (0.015, 0.012, 0.018), emission=0.04)
    white_m  = _face_mat("V13_FaceWhite",  (0.995, 0.995, 1.000), emission=0.95)
    mouth_m  = _face_mat("V13_FaceMouth",  (0.075, 0.018, 0.028), emission=0.06)
    tongue_m = _face_mat("V13_FaceTongue", (0.860, 0.260, 0.340), emission=0.35)
    vein_m   = _face_mat("V13_FaceVein",   (0.920, 0.140, 0.140), emission=0.65)
    sweat_m  = _face_mat("V13_FaceSweat",  (0.460, 0.800, 1.000), emission=0.70)
    blush_m  = _face_mat("V13_FaceBlush",  (0.980, 0.620, 0.700), emission=0.80)
    terror_m = _face_mat("V13_FaceTerror", (1.000, 0.920, 0.340), emission=1.15)
    steam_m  = _face_mat("V13_FaceSteam",  (0.980, 0.990, 1.000), emission=0.88)

    froot = bpy.data.objects.new(f"{name_prefix}_ParamFace", None)
    bpy.context.collection.objects.link(froot)
    froot.parent = head_obj
    froot.location = (0.0, 0.0, 0.0)

    # 1. Eyebrows L / R (sleek tapered bars, independent height & tilt!)
    brows = {}
    for side, sx in [("L", -0.078), ("R", 0.078)]:
        bp = bpy.data.objects.new(f"{name_prefix}_BrowPiv{side}", None)
        bpy.context.collection.objects.link(bp)
        bp.parent = froot
        by = _head_front_y(sx, 0.088, lift=0.018)
        bp.location = (sx, by, 0.088)
        _make_curve_bar(f"{name_prefix}_BrowBar{side}",
                        [(-0.036, 0.003, -0.002), (0.0, -0.002, 0.004), (0.036, 0.003, -0.002)],
                        radius=0.0105, mat=ink_m, parent=bp)
        brows[side] = bp

    # 2. Eyes L / R (independent L/R shapes + continuous `wide` expansion scale!)
    eye_shapes_side: dict[str, dict[str, object]] = {"L": {}, "R": {}}
    wide_pupils: dict[str, object] = {}
    lids = []
    for side, sx in [("L", -0.070), ("R", 0.070)]:
        ep = bpy.data.objects.new(f"{name_prefix}_EyePiv{side}", None)
        bpy.context.collection.objects.link(ep)
        ep.parent = froot
        ey = _head_front_y(sx, 0.020, lift=0.016)
        ep.location = (sx, ey, 0.020)

        # (a) PILL eye (sleek vertical oval — Image 1 Neutral / Soft smile / Talking!)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.021, location=(0, 0, 0))
        epill = bpy.context.active_object; epill.name = f"{name_prefix}_EyePill{side}"
        epill.parent = ep; epill.scale = (0.78, 0.32, 1.38); epill.visible_shadow = False
        epill.data.materials.append(ink_m)
        eye_shapes_side[side]["pill"] = epill

        # (b) WIDE ring eye (clean crisp white circle + thin crisp ink outline + pinpoint center pupil!)
        ew_grp = bpy.data.objects.new(f"{name_prefix}_EyeWide{side}", None)
        bpy.context.collection.objects.link(ew_grp); ew_grp.parent = ep
        n_ring = 20
        scl_pts = [(0.048 * math.cos(i * math.tau / n_ring), 0.049 * math.sin(i * math.tau / n_ring)) for i in range(n_ring)]
        _make_filled_disc_mesh(f"{name_prefix}_EyeWideScl{side}", scl_pts, 0.001, white_m, ew_grp)
        ring_pts = [(0.048 * math.cos(i * math.tau / n_ring), -0.002, 0.049 * math.sin(i * math.tau / n_ring)) for i in range(n_ring)]
        _make_curve_bar(f"{name_prefix}_EyeWideRing{side}", ring_pts, radius=0.0052, mat=ink_m, parent=ew_grp, cyclic=True)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.0115, location=(0, -0.006, 0))
        pup = bpy.context.active_object; pup.parent = ew_grp; pup.scale = (1.0, 0.30, 1.0)
        pup.visible_shadow = False; pup.data.materials.append(ink_m)
        eye_shapes_side[side]["wide"] = ew_grp
        wide_pupils[side] = pup

        # (c) TERROR_GLOW eye (glowing bright YELLOW sclera + crisp ink ring + tiny scared pupil!)
        et_grp = bpy.data.objects.new(f"{name_prefix}_EyeTerror{side}", None)
        bpy.context.collection.objects.link(et_grp); et_grp.parent = ep
        _make_filled_disc_mesh(f"{name_prefix}_EyeTerrorScl{side}", scl_pts, 0.001, terror_m, et_grp)
        _make_curve_bar(f"{name_prefix}_EyeTerrorRing{side}", ring_pts, radius=0.0055, mat=ink_m, parent=et_grp, cyclic=True)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.0095, location=(0, -0.006, 0))
        tpup = bpy.context.active_object; tpup.parent = et_grp; tpup.scale = (1.0, 0.30, 1.0)
        tpup.visible_shadow = False; tpup.data.materials.append(ink_m)
        eye_shapes_side[side]["terror_glow"] = et_grp

        # (d) SQUINT eye (sleek half-lidded horizontal top bar + semi-circle pupil!)
        eq_grp = bpy.data.objects.new(f"{name_prefix}_EyeSquint{side}", None)
        bpy.context.collection.objects.link(eq_grp); eq_grp.parent = ep
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.018, location=(0, 0.0, -0.007))
        epq = bpy.context.active_object; epq.parent = eq_grp; epq.scale = (1.05, 0.32, 0.72)
        epq.visible_shadow = False; epq.data.materials.append(ink_m)
        _make_curve_bar(f"{name_prefix}_EyeSquintLid{side}", [(-0.032, -0.004, 0.006), (0.032, -0.004, 0.006)],
                        radius=0.0072, mat=ink_m, parent=eq_grp)
        eye_shapes_side[side]["squint"] = eq_grp

        # (e) ANGRY_V (`> <` squeezed shut pain/strain eye!)
        sgn = 1.0 if side == "L" else -1.0
        av = _make_curve_bar(f"{name_prefix}_EyeAngryV{side}",
                             [(-0.030 * sgn, -0.003, 0.022), (0.026 * sgn, -0.005, 0.0), (-0.030 * sgn, -0.003, -0.022)],
                             radius=0.0082, mat=ink_m, parent=ep)
        eye_shapes_side[side]["angry_v"] = av

        # (f) HAPPY_ARC (`^ ^` cheerful curved arch!)
        ha = _make_curve_bar(f"{name_prefix}_EyeHappy{side}",
                             [(-0.030, -0.002, -0.010), (-0.014, -0.005, 0.012), (0.0, -0.006, 0.019),
                              ( 0.014, -0.005,  0.012), ( 0.030, -0.002, -0.010)],
                             radius=0.0078, mat=ink_m, parent=ep)
        eye_shapes_side[side]["happy_arc"] = ha

        # (g) ASLEEP / WINK closed flat curve (`-`)
        asl = _make_curve_bar(f"{name_prefix}_EyeAsleep{side}",
                              [(-0.030, -0.004, 0.001), (0.0, -0.005, -0.004), (0.030, -0.004, 0.001)],
                              radius=0.0075, mat=ink_m, parent=ep)
        eye_shapes_side[side]["asleep"] = asl

        # (h) BLINK EYELID SHUTTER
        lid = _make_curve_bar(f"{name_prefix}_BlinkLid{side}",
                              [(-0.034, -0.005, 0.002), (0.0, -0.006, -0.006), (0.034, -0.005, 0.002)],
                              radius=0.0080, mat=ink_m, parent=ep)
        lids.append(lid)

    # 3. 7 Expressive 3D Mouth Modes!
    mp = bpy.data.objects.new(f"{name_prefix}_MouthPiv", None)
    bpy.context.collection.objects.link(mp); mp.parent = froot
    my = _head_front_y(0.0, -0.088, lift=0.017)
    mp.location = (0.0, my, -0.088)

    # (1) LINE (5-pt flexible arc: straight, soft smile, big smile, sad frown, cocked asymmetric smirk!)
    m_line = _make_curve_bar(f"{name_prefix}_MouthLine",
                             [(-0.044, 0.004, 0.0), (-0.022, 0.000, 0.0), (0.0, -0.002, 0.0),
                              ( 0.022, 0.000, 0.0), ( 0.044, 0.004, 0.0)],
                             radius=0.0082, mat=ink_m, parent=mp)

    # (2) OPEN_D (Classic Ricks D-mouth with dark interior + pink/red lower tongue + crisp rim!)
    m_open_d = bpy.data.objects.new(f"{name_prefix}_MouthOpenD", None)
    bpy.context.collection.objects.link(m_open_d); m_open_d.parent = mp
    d_pts = [(-0.048, 0.016), (0.048, 0.016)]
    for k in range(1, 12):
        ang = -math.pi * (k / 12.0)
        d_pts.append((0.048 * math.cos(ang), 0.016 + 0.068 * math.sin(ang)))
    _make_filled_disc_mesh(f"{name_prefix}_OpenDBg", d_pts, 0.002, mouth_m, m_open_d)
    t_pts = []
    for k in range(13):
        ang = math.pi * (k / 12.0)
        t_pts.append((0.032 * math.cos(ang), -0.046 + 0.022 * math.sin(ang)))
    t_pts.append((0.024, -0.048)); t_pts.append((-0.024, -0.048))
    _make_filled_disc_mesh(f"{name_prefix}_OpenDTongue", t_pts, -0.001, tongue_m, m_open_d)
    d_rim = [(px, -0.003, pz) for px, pz in d_pts]
    _make_curve_bar(f"{name_prefix}_OpenDRim", d_rim, radius=0.0055, mat=ink_m, parent=m_open_d, cyclic=True)

    # (3) GRIT (Rounded clenched white teeth grid!)
    m_grit = bpy.data.objects.new(f"{name_prefix}_MouthGrit", None)
    bpy.context.collection.objects.link(m_grit); m_grit.parent = mp
    g_pts = [(-0.052, -0.022), (0.052, -0.022), (0.056, 0.0), (0.052, 0.022),
             (-0.052, 0.022), (-0.056, 0.0)]
    _make_filled_disc_mesh(f"{name_prefix}_GritBg", g_pts, 0.002, white_m, m_grit)
    _make_curve_bar(f"{name_prefix}_GritRim", [(px, -0.003, pz) for px, pz in g_pts], 0.0055, ink_m, m_grit, cyclic=True)
    _make_curve_bar(f"{name_prefix}_GritMid", [(-0.054, -0.004, 0.0), (0.054, -0.004, 0.0)], 0.0038, ink_m, m_grit)
    for tx in (-0.028, 0.0, 0.028):
        _make_curve_bar(f"{name_prefix}_GritV_{tx:+.2f}", [(tx, -0.004, -0.021), (tx, -0.004, 0.021)], 0.0034, ink_m, m_grit)

    # (4) O_MOUTH (Clean round `'o'` for Surprised & tiny dot for Stunned!)
    m_o = bpy.data.objects.new(f"{name_prefix}_MouthO", None)
    bpy.context.collection.objects.link(m_o); m_o.parent = mp
    o_pts = [(0.032 * math.cos(i * math.tau / 16), 0.036 * math.sin(i * math.tau / 16)) for i in range(16)]
    _make_filled_disc_mesh(f"{name_prefix}_OBg", o_pts, 0.001, mouth_m, m_o)
    _make_curve_bar(f"{name_prefix}_ORim", [(px, -0.003, pz) for px, pz in o_pts], 0.0055, ink_m, m_o, cyclic=True)

    # (5) WAVY (Squiggly nervous worry mouth!)
    wavy_pts = [(-0.044, 0.003, -0.005), (-0.026, 0.000, 0.009), (-0.008, -0.002, -0.007),
                ( 0.010, -0.002, 0.009), ( 0.028, 0.000, -0.007), ( 0.044, 0.003, 0.006)]
    m_wavy = _make_curve_bar(f"{name_prefix}_MouthWavy", wavy_pts, radius=0.0065, mat=ink_m, parent=mp)

    # (6) GRIN_TEETH (Wide beaming curved white toothed grin — `Thrilled grin`!)
    m_grin = bpy.data.objects.new(f"{name_prefix}_MouthGrin", None)
    bpy.context.collection.objects.link(m_grin); m_grin.parent = mp
    gr_pts = [(-0.068, 0.018), (0.0, 0.010), (0.068, 0.018)]
    for k in range(1, 12):
        ang = -math.pi * (k / 12.0)
        gr_pts.append((0.068 * math.cos(ang), 0.018 + 0.062 * math.sin(ang)))
    _make_filled_disc_mesh(f"{name_prefix}_GrinBg", gr_pts, 0.002, white_m, m_grin)
    _make_curve_bar(f"{name_prefix}_GrinRim", [(px, -0.003, pz) for px, pz in gr_pts], 0.0052, ink_m, m_grin, cyclic=True)
    _make_curve_bar(f"{name_prefix}_GrinMid", [(-0.056, -0.004, -0.012), (0.0, -0.004, -0.018), (0.056, -0.004, -0.012)], 0.0036, ink_m, m_grin)
    for tx in (-0.036, -0.012, 0.012, 0.036):
        _make_curve_bar(f"{name_prefix}_GrinV_{tx:+.2f}", [(tx, -0.004, 0.012), (tx, -0.004, -0.036)], 0.0032, ink_m, m_grin)

    # (7) TONGUE_OUT (`Goofy` sticking-out tongue!)
    m_tongue = bpy.data.objects.new(f"{name_prefix}_MouthTongueOut", None)
    bpy.context.collection.objects.link(m_tongue); m_tongue.parent = mp
    _make_curve_bar(f"{name_prefix}_TongueSmile",
                    [(-0.042, 0.002, 0.008), (0.0, -0.002, -0.002), (0.042, 0.002, 0.008)], 0.0072, ink_m, m_tongue)
    tg_pts = [(-0.022, 0.0), (0.022, 0.0)]
    for k in range(1, 10):
        ang = -math.pi * (k / 10.0)
        tg_pts.append((0.022 * math.cos(ang), 0.0 + 0.048 * math.sin(ang)))
    _make_filled_disc_mesh(f"{name_prefix}_TonguePink", tg_pts, -0.001, tongue_m, m_tongue)
    _make_curve_bar(f"{name_prefix}_TongueRim", [(px, -0.004, pz) for px, pz in tg_pts], 0.0045, ink_m, m_tongue, cyclic=True)
    _make_curve_bar(f"{name_prefix}_TongueCrease", [(0.0, -0.005, -0.004), (0.0, -0.005, -0.032)], 0.0032, ink_m, m_tongue)

    # 4. 6 Comic Micro-Overlays!
    # (a) Red Anger Vein `#`
    vein = bpy.data.objects.new(f"{name_prefix}_AngerVein", None)
    bpy.context.collection.objects.link(vein); vein.parent = froot
    vein.location = (0.155, _head_front_y(0.155, 0.110, lift=0.018), 0.110)
    _make_curve_bar(f"{name_prefix}_V1", [(-0.022, 0, 0.008), (-0.005, 0, 0.005), (-0.008, 0, 0.022)], 0.0055, vein_m, vein)
    _make_curve_bar(f"{name_prefix}_V2", [( 0.022, 0,-0.008), ( 0.005, 0,-0.005), ( 0.008, 0,-0.022)], 0.0055, vein_m, vein)
    _make_curve_bar(f"{name_prefix}_V3", [( 0.008, 0, 0.022), ( 0.005, 0, 0.005), ( 0.022, 0, 0.008)], 0.0055, vein_m, vein)
    _make_curve_bar(f"{name_prefix}_V4", [(-0.008, 0,-0.022), (-0.005, 0,-0.005), (-0.022, 0,-0.008)], 0.0055, vein_m, vein)

    # (b) Blue Sweat Drop
    sweat = bpy.data.objects.new(f"{name_prefix}_SweatDrop", None)
    bpy.context.collection.objects.link(sweat); sweat.parent = froot
    sweat.location = (0.175, _head_front_y(0.175, 0.055, lift=0.018), 0.055)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.017, location=(0, 0, 0))
    sw = bpy.context.active_object; sw.parent = sweat; sw.scale = (0.76, 0.42, 1.40)
    sw.visible_shadow = False; sw.data.materials.append(sweat_m)

    # (c) Rosy Pink Cheek Blushes (`Happy`!)
    blush = bpy.data.objects.new(f"{name_prefix}_Blush", None)
    bpy.context.collection.objects.link(blush); blush.parent = froot
    bl_pts = [(0.036 * math.cos(i * math.tau / 14), 0.020 * math.sin(i * math.tau / 14)) for i in range(14)]
    for side, bx in (("L", -0.140), ("R", 0.140)):
        bp_o = bpy.data.objects.new(f"{name_prefix}_Blush{side}", None)
        bpy.context.collection.objects.link(bp_o); bp_o.parent = blush
        bp_o.location = (bx, _head_front_y(bx, -0.048, lift=0.016), -0.048)
        _make_filled_disc_mesh(f"{name_prefix}_BlushDisc{side}", bl_pts, 0.0, blush_m, bp_o)

    # (d) Radiating Panic Droplets / Lines (`Scream`, `Terror`, `Pain`!)
    panic = bpy.data.objects.new(f"{name_prefix}_PanicFX", None)
    bpy.context.collection.objects.link(panic); panic.parent = froot
    for idx, ang_deg in enumerate((25, 55, 125, 155)):
        ang = math.radians(ang_deg)
        r0, r1 = 0.355, 0.425
        _make_curve_bar(f"{name_prefix}_Panic_{idx}",
                        [(r0 * math.cos(ang), -0.04, r0 * math.sin(ang)),
                         (r1 * math.cos(ang), -0.04, r1 * math.sin(ang))],
                        radius=0.008, mat=sweat_m, parent=panic)

    # (e) Rage Steam Puff Clouds (`Rage (flush rises)`!)
    steam = bpy.data.objects.new(f"{name_prefix}_RageSteam", None)
    bpy.context.collection.objects.link(steam); steam.parent = froot
    for side, sx in (("L", -0.39), ("R", 0.39)):
        for pi, (ox, oz, rad) in enumerate(((0.0, 0.19, 0.068), (0.055 * (1 if sx > 0 else -1), 0.23, 0.056),
                                            (0.095 * (1 if sx > 0 else -1), 0.20, 0.046))):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=rad,
                                                 location=(sx + ox, -0.02, oz))
            st_o = bpy.context.active_object
            st_o.name = f"{name_prefix}_Steam_{side}_{pi}"
            st_o.parent = steam
            st_o.visible_shadow = False
            st_o.data.materials.append(steam_m)
            v6.add_solidify_ink(st_o, thickness=0.008)

    if with_mustache:
        msty = _head_front_y(0.0, -0.032, lift=0.019)
        _make_curve_bar(f"{name_prefix}_Mustache",
                        [(-0.072, msty + 0.009, -0.026), (-0.034, msty, -0.020), (0.0, msty - 0.003, -0.032),
                         ( 0.034, msty, -0.020), ( 0.072, msty + 0.009, -0.026)],
                        radius=0.0115, mat=ink_m, parent=froot)

    rage_node = None
    if head_mat and head_mat.use_nodes:
        rage_node = head_mat.node_tree.nodes.get("RageFlush")

    return {
        "root": froot,
        "brows": brows,
        "eye_shapes_side": eye_shapes_side,
        "wide_pupils": wide_pupils,
        "lids": lids,
        "mouth_piv": mp,
        "mouth_modes": {
            "line": m_line, "open_d": m_open_d, "open": m_open_d,
            "grit": m_grit, "o_mouth": m_o, "wavy": m_wavy,
            "grin_teeth": m_grin, "tongue_out": m_tongue,
        },
        "vein": vein, "sweat": sweat, "blush": blush,
        "panic": panic, "steam": steam, "rage_node": rage_node,
    }


def _set_vis_f(obj, frame: int, visible: bool):
    v6.key_vis_tree(obj, frame, visible)


def _eval_face_state(face_rig: dict, frame: int, st: dict, blink: float = 0.0,
                     wide_scale: float = 1.0):
    """Apply continuous emotion state `st` + `blink` + continuous `wide_scale` onto V13 Face Rig."""
    is_blink = (blink >= 0.55)
    # 1. Eyebrows L/R (independent height & tilt!)
    for side, sx, yk, tk in [("L", -0.078, "brow_y_l", "brow_tilt_l"),
                             ("R",  0.078, "brow_y_r", "brow_tilt_r")]:
        bp = face_rig["brows"][side]
        if face_rig.get("reference_style"):
            sx *= 1.30
        bz = 0.088 + float(st[yk]) * 1.25
        if face_rig.get("role"):
            bz += .030
        by = _head_front_y(sx, bz, lift=0.018)
        bp.location = Vector((sx, by, bz))
        bp.rotation_euler = Euler((0.0, -float(st[tk]), 0.0), 'XYZ')
        bp.keyframe_insert("location", frame=frame)
        bp.keyframe_insert("rotation_euler", frame=frame)

    # 2. Eyes L/R (supports independent wink + smooth `pill <-> wide` expansion!)
    for side, ek_name in (("L", "eye_l"), ("R", "eye_r")):
        act = st[ek_name]
        if act == "dot":
            act = "pill"
        for ek, o in face_rig["eye_shapes_side"][side].items():
            show = (not is_blink) and (ek == act)
            _set_vis_f(o, frame, show)
            if show and ek == "wide":
                sc_w = max(0.32, float(wide_scale))
                o.scale = (sc_w, 1.0, sc_w)
                o.keyframe_insert("scale", frame=frame)
                # Pupil gently shrinks to crisp dot as eye expands!
                pup = face_rig["wide_pupils"][side]
                p_sc = 1.65 - 0.65 * min(1.0, sc_w)
                pup.scale = (p_sc, 0.30, p_sc)
                pup.keyframe_insert("scale", frame=frame)
    for lid in face_rig["lids"]:
        _set_vis_f(lid, frame, is_blink)

    # 3. 7 Mouth modes
    active_mm = st["mouth_mode"]
    if active_mm == "open":
        active_mm = "open_d"
    seen_objs = set()
    for mk, mo in face_rig["mouth_modes"].items():
        if mo in seen_objs:
            continue
        seen_objs.add(mo)
        _set_vis_f(mo, frame, mk == active_mm or (active_mm == "open_d" and mk == "open"))

    if active_mm == "line":
        ml = face_rig["mouth_modes"]["line"]
        c = float(st["mouth_curve"])
        asym = float(st.get("mouth_asym", 0.0))
        pts = ml.data.splines[0].points
        pts[0].co = (-0.042, 0.003, 0.015 * c - 0.010 * asym, 1.0)
        pts[1].co = (-0.021, 0.000, 0.002 * c - 0.004 * asym, 1.0)
        pts[2].co = ( 0.000,-0.002,-0.009 * c,               1.0)
        pts[3].co = ( 0.021, 0.000, 0.002 * c + 0.005 * asym, 1.0)
        pts[4].co = ( 0.042, 0.003, 0.015 * c + 0.014 * asym, 1.0)
        for pt in pts:
            pt.keyframe_insert("co", frame=frame)
    elif active_mm in ("open_d", "o_mouth", "grit", "grin_teeth", "tongue_out"):
        mo = face_rig["mouth_modes"][active_mm]
        op = max(0.18, float(st["mouth_open"]))
        if active_mm == "o_mouth":
            s = 0.28 + 0.85 * op
            mo.scale = (s, 1.0, s)
        elif active_mm == "open_d":
            mo.scale = (0.78 + 0.34 * op, 1.0, 0.52 + 0.62 * op)
        elif active_mm == "grit":
            mo.scale = (0.86 + 0.24 * op, 1.0, 0.72 + 0.42 * op)
        else:
            mo.scale = (0.85 + 0.22 * op, 1.0, 0.85 + 0.22 * op)
        mo.keyframe_insert("scale", frame=frame)

    # 4. 6 Comic Micro-Overlays + Live Purple RageFlush!
    _set_vis_f(face_rig["vein"],  frame, float(st.get("vein",  0.0)) >= 0.45)
    _set_vis_f(face_rig["sweat"], frame, float(st.get("sweat", 0.0)) >= 0.45)
    _set_vis_f(face_rig["blush"], frame, float(st.get("blush", 0.0)) >= 0.45)
    _set_vis_f(face_rig["panic"], frame, float(st.get("panic", 0.0)) >= 0.45)
    _set_vis_f(face_rig["steam"], frame, float(st.get("steam", 0.0)) >= 0.45)
    rn = face_rig.get("rage_node")
    if rn is not None:
        rn.outputs[0].default_value = max(0.0, min(1.0, float(st.get("flush", 0.0))))
        rn.outputs[0].keyframe_insert("default_value", frame=frame)


def schedule_face_transitions(ch: dict, events: list[tuple[int, str | dict]],
                              f_start: int, f_end: int,
                              auto_blink_interval: int = 85, blink_frames=(), swap: str = "snap") -> list[dict]:
    """swap="snap" (default): the drawn face changes in one frame and holds, as measured in ten Ricks shorts.
    The head squash and bounce still sells the change. swap="ease" keeps the older 11-frame morph below.

    Bake V13 11-Frame Smooth Ricks Transitions (`f0..f10`, ZERO 1-frame snap!):
      - `pill <-> wide`: CONTINUOUS eye ring expansion (`f1..f8` + overshoot -> `f10` settle, Image 4!)
      - Other shape swaps: Eyebrow Lead (`f0..f3`) -> Blink hides swap (`f3..f4`) -> Mouth follows (`f5..f9`)
      - EVERY transition generates natural volume-preserving HEAD SQUASH & STRETCH + BOUNCE (`f1..f10`, Image 5!)
    """
    face_rig = ch["v12"]["face_rig"]
    resolved = []
    for ef, emo in sorted(events, key=lambda x: x[0]):
        st = dict(EMOTION_PRESETS[emo]) if isinstance(emo, str) else blend_emotions(emo)
        resolved.append((int(ef), st, emo if isinstance(emo, str) else "blend"))
    if not resolved:
        resolved = [(f_start, dict(EMOTION_PRESETS["neutral"]), "neutral")]

    trans_log = []
    head_bounce = ch["v12"].setdefault("head_bounce", {})

    idle_blinks = set(blink_frames)
    if auto_blink_interval > 0:
        bf = f_start + 38
        while bf < f_end - 6:
            if not any(abs(bf - ef) <= 12 for ef, _, _ in resolved):
                idle_blinks.add(bf); idle_blinks.add(bf + 1)
            bf += auto_blink_interval

    for idx in range(1, len(resolved)):
        ft = resolved[idx][0]
        st_a = resolved[idx - 1][1]
        st_b = resolved[idx][1]
        morph_pair = {st_a["eye_l"], st_b["eye_l"]} == {"pill", "wide"} and st_a["eye_l"] == st_a["eye_r"] and st_b["eye_l"] == st_b["eye_r"]
        trans_log.append({
            "swap": swap, "frame": ft, "from": resolved[idx - 1][2], "to": resolved[idx][2],
            "brow_lead_frames": 3, "blink_hidden_swap": (not morph_pair),
            "continuous_eye_morph": morph_pair, "mouth_lag_frames": 5, "head_bounce": True,
            "head_squash_stretch": True,
        })
        # Volume-preserving Head Squash & Stretch + Vertical Bounce across f1..f10 (Image 5!)
        for df in range(1, 11):
            f_b = ft + df
            if df <= 3:
                # Anticipation gentle squash before pop
                u = df / 3.0
                sz = 1.0 - 0.075 * math.sin(u * math.pi)
                dz = -0.012 * math.sin(u * math.pi)
                dpitch = 0.025 * math.sin(u * math.pi)
            else:
                # Damped elastic bounce + stretch overshoot peaking around f6..f8 -> settle f10!
                t = (df - 3.0) / 7.0
                env = math.exp(-2.6 * t)
                wave = math.sin(t * math.pi * 1.45)
                sz = 1.0 + 0.085 * env * wave
                dz = 0.026 * env * wave
                dpitch = -0.055 * env * wave
            sx = 1.0 / math.sqrt(max(0.75, sz))  # True volume preservation!
            head_bounce[f_b] = (dz, dpitch, (sx, sx, sz))

    ch["v12"]["face_transitions_log"] = trans_log

    for f in range(f_start, f_end + 1):
        cur_idx = 0
        for idx, (ef, _, _) in enumerate(resolved):
            if ef <= f:
                cur_idx = idx
            else:
                break
        st_b = resolved[cur_idx][1]
        blink = 1.0 if f in idle_blinks else 0.0

        if cur_idx > 0 and swap != "snap":
            ft = resolved[cur_idx][0]
            st_a = resolved[cur_idx - 1][1]
            df = f - ft
            if 0 <= df <= 10:
                u_brow = v9.ease_out_cubic(v9.clamp01(df / 4.0))
                u_mouth = v9.smootherstep(v9.clamp01((df - 5.0) / 4.5))
                u_fx = v9.smootherstep(v9.clamp01((df - 3.0) / 5.0))

                morph_pill_to_wide = (st_a["eye_l"] == "pill" and st_b["eye_l"] == "wide" and st_a["eye_r"] == "pill" and st_b["eye_r"] == "wide")
                morph_wide_to_pill = (st_a["eye_l"] == "wide" and st_b["eye_l"] == "pill" and st_a["eye_r"] == "wide" and st_b["eye_r"] == "pill")
                wide_sc = 1.0

                if morph_pill_to_wide:
                    # Exact Image 4 (f0..f10) continuous expanding circular eye with overshoot at f8!
                    if df == 0:
                        el, er = "pill", "pill"
                    else:
                        el, er = "wide", "wide"
                        u_e = v9.clamp01(df / 8.0)
                        wide_sc = 0.36 + 0.72 * v9.ease_out_back(u_e, overshoot=0.65) if df <= 8 else (1.08 - 0.08 * ((df - 8) / 2.0))
                elif morph_wide_to_pill:
                    if df >= 9:
                        el, er = "pill", "pill"
                    else:
                        el, er = "wide", "wide"
                        wide_sc = 1.0 - 0.62 * v9.smootherstep(df / 9.0)
                else:
                    if st_a["eye_l"] != st_b["eye_l"] or st_a["eye_r"] != st_b["eye_r"]:
                        if df in (3, 4):
                            blink = 1.0
                    el = st_a["eye_l"] if df < 4 else st_b["eye_l"]
                    er = st_a["eye_r"] if df < 4 else st_b["eye_r"]

                m_mode = st_a["mouth_mode"] if df < 6 else st_b["mouth_mode"]
                st_cur = {
                    "brow_y_l":    st_a["brow_y_l"]    + (st_b["brow_y_l"]    - st_a["brow_y_l"])    * u_brow,
                    "brow_y_r":    st_a["brow_y_r"]    + (st_b["brow_y_r"]    - st_a["brow_y_r"])    * u_brow,
                    "brow_tilt_l": st_a["brow_tilt_l"] + (st_b["brow_tilt_l"] - st_a["brow_tilt_l"]) * u_brow,
                    "brow_tilt_r": st_a["brow_tilt_r"] + (st_b["brow_tilt_r"] - st_a["brow_tilt_r"]) * u_brow,
                    "eye_l":       el, "eye_r": er,
                    "mouth_mode":  m_mode,
                    "mouth_curve": st_a["mouth_curve"] + (st_b["mouth_curve"] - st_a["mouth_curve"]) * u_mouth,
                    "mouth_open":  st_a["mouth_open"]  + (st_b["mouth_open"]  - st_a["mouth_open"])  * u_mouth,
                    "mouth_asym":  st_a["mouth_asym"]  + (st_b["mouth_asym"]  - st_a["mouth_asym"])  * u_mouth,
                    "vein":        st_a["vein"]  if df < 6 else st_b["vein"],
                    "sweat":       st_a["sweat"] if df < 5 else st_b["sweat"],
                    "blush":       st_a["blush"] if df < 5 else st_b["blush"],
                    "panic":       st_a["panic"] if df < 5 else st_b["panic"],
                    "steam":       st_a["steam"] if df < 6 else st_b["steam"],
                    "flush":       st_a["flush"] + (st_b["flush"] - st_a["flush"]) * u_fx,
                }
                _eval_face_state(face_rig, f, st_cur, blink=blink, wide_scale=wide_sc)
                continue

        _eval_face_state(face_rig, f, st_b, blink=blink, wide_scale=1.0)

    return trans_log


# ==================== 3. HEAD-TRACKED HIGHLIGHTED HATS & HAIR ====================

def attach_hat_or_hair(head_obj, name_prefix: str, style: str, light_state=None):
    """Build custom stylized 3D hats/hair parented to `head_obj` so they tilt, rotate,
    squash & bounce with every head frame AND catch their own sunlit highlights!"""
    if style not in ("hard_hat", "cap_striped", "hair_spiky", "pith_vn"):
        return None
    root = bpy.data.objects.new(f"{name_prefix}_Hat_{style}", None)
    bpy.context.collection.objects.link(root)
    root.parent = head_obj
    root.location = (0.0, 0.0, 0.0)

    if style == "hard_hat":
        # Iconic shiny Orange Construction Hard Hat (Image 14 spec!)
        m_hat = lcel.make_hat_highlight_mat(f"{name_prefix}_HardHatM", (0.96, 0.44, 0.06), state=light_state, rough=0.22, spec_strength=0.68)
        m_riv = lcel.make_hat_highlight_mat(f"{name_prefix}_HardHatRiv", (0.20, 0.56, 0.88), state=light_state, rough=0.28, spec_strength=0.50)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=0.355, location=(0.0, 0.02, 0.07))
        dome = bpy.context.active_object; dome.name = f"{name_prefix}_HHDome"
        dome.parent = root; dome.scale = (1.02, 0.96, 0.92)
        bpy.ops.object.mode_set(mode='EDIT')
        bm = bmesh.from_edit_mesh(dome.data)
        for v in list(bm.verts):
            if v.co.z < -0.02:
                bm.verts.remove(v)
        bmesh.update_edit_mesh(dome.data)
        bpy.ops.object.mode_set(mode='OBJECT')
        for p in dome.data.polygons: p.use_smooth = True
        dome.data.materials.append(m_hat)
        v6.add_solidify_ink(dome, thickness=0.015)

        # Front sun visor brim + stiffening top center ridge + side bolt accent
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.385, depth=0.036, location=(0.0, -0.06, 0.06))
        brim = bpy.context.active_object; brim.name = f"{name_prefix}_HHBrim"
        brim.parent = root; brim.scale = (1.02, 1.18, 1.0); brim.rotation_euler = Euler((math.radians(-10), 0, 0), 'XYZ')
        for p in brim.data.polygons: p.use_smooth = True
        brim.data.materials.append(m_hat)
        v6.add_solidify_ink(brim, thickness=0.013)

        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.34))
        rib = bpy.context.active_object; rib.name = f"{name_prefix}_HHRib"
        rib.parent = root; rib.scale = (0.085, 0.52, 0.07)
        rib.data.materials.append(m_hat)
        v6.add_solidify_ink(rib, thickness=0.010)

        for sx in (-0.28, 0.28):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.028, location=(sx, -0.15, 0.16))
            rv = bpy.context.active_object; rv.parent = root; rv.data.materials.append(m_riv)
            v6.add_solidify_ink(rv, thickness=0.008)

    elif style == "cap_striped":
        # Red-and-white classic cap + fluffy brown side hair tufts sitting cleanly ABOVE eyebrows (Image 6 & 10 spec!)
        m_red  = lcel.make_hat_highlight_mat(f"{name_prefix}_CapRed",   (0.76, 0.14, 0.12), state=light_state, rough=0.34, spec_strength=0.45)
        m_wht  = lcel.make_hat_highlight_mat(f"{name_prefix}_CapWhite", (0.94, 0.92, 0.88), state=light_state, rough=0.38, spec_strength=0.35)
        m_hair = lcel.make_hat_highlight_mat(f"{name_prefix}_HairBrn",  (0.24, 0.12, 0.06), state=light_state, rough=0.55, spec_strength=0.22)

        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=0.340, location=(0.0, 0.03, 0.21))
        cap = bpy.context.active_object; cap.name = f"{name_prefix}_CapDome"
        cap.parent = root; cap.scale = (1.01, 0.96, 0.62)
        bpy.ops.object.mode_set(mode='EDIT')
        bm_c = bmesh.from_edit_mesh(cap.data)
        for v in list(bm_c.verts):
            if v.co.z < -0.02:
                bm_c.verts.remove(v)
        bmesh.update_edit_mesh(cap.data)
        bpy.ops.object.mode_set(mode='OBJECT')
        for p in cap.data.polygons: p.use_smooth = True
        cap.data.materials.append(m_red)
        v6.add_solidify_ink(cap, thickness=0.014)

        # Flush curved white center stripe hugging OUTSIDE red cap dome cleanly (ZERO Z-fighting!)
        bm_p = bmesh.new()
        n_s = 14
        r_dom = 0.346
        for i in range(n_s + 1):
            ang = math.radians(4.0 + 148.0 * (i / float(n_s)))
            y_c = 0.03 - r_dom * math.cos(ang) * 0.975
            z_c = 0.21 + r_dom * math.sin(ang) * 0.635
            # Slight dome-hugging curvature across stripe width (-0.11, 0, +0.11)
            r_side = r_dom - 0.008
            y_s = 0.03 - r_side * math.cos(ang) * 0.975
            z_s = 0.21 + r_side * math.sin(ang) * 0.635
            bm_p.verts.new((-0.105, y_s, z_s))
            bm_p.verts.new(( 0.000, y_c, z_c))
            bm_p.verts.new(( 0.105, y_s, z_s))
        bm_p.verts.ensure_lookup_table()
        for i in range(n_s):
            a = 3 * i
            bm_p.faces.new((bm_p.verts[a],     bm_p.verts[a + 1], bm_p.verts[a + 4], bm_p.verts[a + 3]))
            bm_p.faces.new((bm_p.verts[a + 1], bm_p.verts[a + 2], bm_p.verts[a + 5], bm_p.verts[a + 4]))
        me_p = bpy.data.meshes.new(f"{name_prefix}_CapPanelM"); bm_p.to_mesh(me_p); bm_p.free()
        panel = bpy.data.objects.new(f"{name_prefix}_CapPanel", me_p)
        bpy.context.collection.objects.link(panel); panel.parent = root
        for p in panel.data.polygons: p.use_smooth = True
        panel.data.materials.append(m_wht)

        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.365, depth=0.032, location=(0.0, -0.05, 0.205))
        visor = bpy.context.active_object; visor.name = f"{name_prefix}_CapVisor"
        visor.parent = root; visor.scale = (1.02, 1.14, 1.0); visor.rotation_euler = Euler((math.radians(6), 0, 0), 'XYZ')
        for p in visor.data.polygons: p.use_smooth = True
        visor.data.materials.append(m_red)
        v6.add_solidify_ink(visor, thickness=0.012)

        # Fluffy side hair tufts peeking cleanly out from temples beneath cap rim!
        for sx in (-1.0, 1.0):
            for ox, oz, rot_y in ((0.31, 0.13, -0.55), (0.31, 0.04, -0.95)):
                bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.068, depth=0.13,
                                                location=(sx * ox, 0.00, oz),
                                                rotation=(0.0, sx * rot_y, 0.0))
                tf = bpy.context.active_object; tf.parent = root; tf.data.materials.append(m_hair)
                v6.add_solidify_ink(tf, thickness=0.010)

    elif style == "hair_spiky":
        m_hair = lcel.make_hat_highlight_mat(f"{name_prefix}_SpikyHair", (0.20, 0.11, 0.06), state=light_state, rough=0.45, spec_strength=0.32)
        for idx, (ax, az, ry) in enumerate(((-0.18, 0.26, -0.5), (-0.06, 0.31, -0.18), (0.06, 0.31, 0.18), (0.18, 0.26, 0.5))):
            bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.11, depth=0.22,
                                            location=(ax, 0.02, az), rotation=(0.15, ry, 0.0))
            sp = bpy.context.active_object; sp.parent = root; sp.data.materials.append(m_hair)
            v6.add_solidify_ink(sp, thickness=0.012)

    elif style == "pith_vn":
        # Authentic Viet Minh Pith Helmet (Mũ cối bọc lưới ngụy trang + sao vàng nền đỏ)
        # Sits cleanly ABOVE eyebrows (`z=0.205`) so all 29 expressions remain 100% readable!
        m_olive = lcel.make_hat_highlight_mat(f"{name_prefix}_PithOlive", (0.20, 0.27, 0.13), state=light_state, rough=0.44, spec_strength=0.34)
        m_net   = lcel.make_hat_highlight_mat(f"{name_prefix}_PithNet",   (0.10, 0.13, 0.07), state=light_state, rough=0.72, spec_strength=0.12)
        m_leaf  = lcel.make_hat_highlight_mat(f"{name_prefix}_PithLeaf",  (0.16, 0.34, 0.10), state=light_state, rough=0.52, spec_strength=0.22)
        m_red   = lcel.make_hat_highlight_mat(f"{name_prefix}_StarRed",   (0.76, 0.10, 0.08), state=light_state, rough=0.32, spec_strength=0.36)
        m_gold  = lcel.make_hat_highlight_mat(f"{name_prefix}_StarGold",  (0.98, 0.80, 0.14), state=light_state, rough=0.24, spec_strength=0.65)

        # 1. Rounded pith helmet dome sitting cleanly just above brow line
        bpy.ops.mesh.primitive_uv_sphere_add(segments=26, ring_count=14, radius=0.352, location=(0.0, 0.015, 0.165))
        dome = bpy.context.active_object; dome.name = f"{name_prefix}_PithDome"
        dome.parent = root; dome.scale = (1.03, 1.08, 0.68)
        bpy.ops.object.mode_set(mode='EDIT')
        bm_d = bmesh.from_edit_mesh(dome.data)
        for v in list(bm_d.verts):
            if v.co.z < -0.02:
                bm_d.verts.remove(v)
        bmesh.update_edit_mesh(dome.data)
        bpy.ops.object.mode_set(mode='OBJECT')
        for p in dome.data.polygons: p.use_smooth = True
        dome.data.materials.append(m_olive)
        v6.add_solidify_ink(dome, thickness=0.015)

        # 2. Classic flared pith sun brim wrapping 360° smoothly
        bpy.ops.mesh.primitive_cylinder_add(vertices=28, radius=0.440, depth=0.030, location=(0.0, 0.010, 0.160))
        brim = bpy.context.active_object; brim.name = f"{name_prefix}_PithBrim"
        brim.parent = root; brim.scale = (1.00, 1.12, 1.0)
        brim.rotation_euler = Euler((math.radians(5.0), 0.0, 0.0), 'XYZ')
        for p in brim.data.polygons: p.use_smooth = True
        brim.data.materials.append(m_olive)
        v6.add_solidify_ink(brim, thickness=0.014)

        # 3. Raised camouflage net straps & crown band (offset +0.008m outside dome -> ZERO Z-fighting!)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.360, minor_radius=0.012, major_segments=26, minor_segments=8,
                                         location=(0.0, 0.015, 0.188))
        band = bpy.context.active_object; band.name = f"{name_prefix}_PithBand"
        band.parent = root; band.scale = (1.03, 1.08, 1.0)
        for p in band.data.polygons: p.use_smooth = True
        band.data.materials.append(m_net)

        for ang_z in (-52.0, 0.0, 52.0):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.358, minor_radius=0.007, major_segments=22, minor_segments=6,
                                             location=(0.0, 0.015, 0.165))
            arc = bpy.context.active_object; arc.name = f"{name_prefix}_NetArc_{int(ang_z)}"
            arc.parent = root
            arc.rotation_euler = Euler((math.radians(90.0), 0.0, math.radians(ang_z)), 'XYZ')
            arc.scale = (1.04, 0.69, 1.08)
            bpy.ops.object.mode_set(mode='EDIT')
            bm_a = bmesh.from_edit_mesh(arc.data)
            for v in list(bm_a.verts):
                if v.co.y < -0.02:
                    bm_a.verts.remove(v)
            bmesh.update_edit_mesh(arc.data)
            bpy.ops.object.mode_set(mode='OBJECT')
            arc.data.materials.append(m_net)

        # 4. Small highland camouflage leaves tucked cleanly into right helmet net band
        for lx, ly, lz, lrot in ((0.31, -0.14, 0.25, (0.25, -0.55, -0.45)), (0.34, 0.04, 0.22, (-0.15, -0.75, 0.20))):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.068, location=(lx, ly, lz))
            lf = bpy.context.active_object; lf.parent = root
            lf.scale = (0.22, 1.25, 0.62); lf.rotation_euler = Euler(lrot, 'XYZ')
            for p in lf.data.polygons: p.use_smooth = True
            lf.data.materials.append(m_leaf)
            v6.add_solidify_ink(lf, thickness=0.008)

        # 5. Iconic Crimson Circle + 5-Pointed Gold Star Badge centered on front dome (`-Y`)!
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.064, depth=0.018, location=(0.0, -0.354, 0.258))
        badge = bpy.context.active_object; badge.name = f"{name_prefix}_StarBadge"
        badge.parent = root; badge.rotation_euler = Euler((math.radians(74.0), 0.0, 0.0), 'XYZ')
        badge.data.materials.append(m_red)
        v6.add_solidify_ink(badge, thickness=0.007)

        bm_st = bmesh.new()
        vc = bm_st.verts.new((0.0, 0.0, 0.006))
        ring = []
        for k in range(10):
            a = math.radians(90.0 + k * 36.0)
            rr = 0.048 if (k % 2 == 0) else 0.020
            ring.append(bm_st.verts.new((rr * math.cos(a), rr * math.sin(a), 0.003)))
        for k in range(10):
            bm_st.faces.new((vc, ring[k], ring[(k + 1) % 10]))
        me_st = bpy.data.meshes.new(f"{name_prefix}_GoldStarM"); bm_st.to_mesh(me_st); bm_st.free()
        star = bpy.data.objects.new(f"{name_prefix}_GoldStar", me_st)
        bpy.context.collection.objects.link(star); star.parent = badge
        star.location = (0.0, 0.0, 0.009)
        star.data.materials.append(m_gold)

    return root


# ==================== 4. UNIFIED 11-JOINT V13.1 CHARACTER (TRUE 360° WRAP + CLEAN SINGLE FEET) ====================

def _apply_360_cylindrical_uv(torso_obj, tr_h: float = 0.70):
    """Replace planar front-only torso UV with a TRUE SEAMLESS 360° CYLINDRICAL UV MAP:
    - `u = 0.50` = FRONT (`-Y`), `u = 0.25/0.75` = SIDES (`±X`), `u = 0.00/1.00` = BACK (`+Y`)!
    - Fixes back-wrap seam cleanly so ZERO triangles stretch across the seam when rotating 360°!"""
    me = torso_obj.data
    if not me.uv_layers:
        me.uv_layers.new(name="UVMap")
    uv_layer = me.uv_layers.active.data
    for poly in me.polygons:
        raw_us = []
        vs = []
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            th = math.atan2(co.x, -co.y)  # 0 at front (-Y), +/-pi at back (+Y)
            u = 0.5 + th / math.tau
            raw_us.append(u)
            vs.append(max(0.005, min(0.995, co.z / tr_h)))
        # Fix wrap-around seam at the back (`u` jumping between ~0.02 and ~0.98)
        if max(raw_us) - min(raw_us) > 0.5:
            raw_us = [u + 1.0 if u < 0.5 else u for u in raw_us]
        for li, u, v in zip(poly.loop_indices, raw_us, vs):
            uv_layer[li].uv = (u, v)


def _make_shoe_mesh(name: str, mat, parent, side_sgn: float):
    """Sleek smooth-shaded rounded cartoon shoe/boot capsule projecting cleanly forward along -Y (ZERO low-poly facets!)."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.056, location=(0, 0, 0))
    sh = bpy.context.active_object
    sh.name = name
    sh.parent = parent
    sh.scale = (0.86, 1.85, 0.60)
    sh.location = (0.0, -0.042, 0.030)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for p in sh.data.polygons:
        p.use_smooth = True
    sh.data.materials.append(mat)
    v6.add_solidify_ink(sh, thickness=0.009)
    return sh


def build_v12_char(name: str, loc=(0, 0, 0), uni_png_path: str | Path = "",
                   scale: float = 0.96, rot_z_deg: float = 0.0,
                   helmet_style: str = "brodie", helmet_col=(0.24, 0.34, 0.20),
                   with_mustache: bool = False, light_state: dict | None = None,
                   shoe_col=(0.06, 0.05, 0.06), unique_head_mat: bool = False,
                   use_360_uv: bool | None = None, reference_style=False) -> dict:
    """Build a complete V13.1 Ricks-Clips 360° 3D Character:
    - True 360° cylindrical wrapped clothing UV (stripes, tie, buttons & back straps rotate seamlessly 360°!)
    - Single clean rounded cartoon shoe per leg (ZERO double-foot sideways stick-toe!)
    - Crisp 2-Tone Cel-Clean White 3D Head + 29-Expression ParametricFaceRig3D + Head Squash & Bounce
    - Head-Tracked Highlighted Hats/Hair + 11-Joint Analytical 3D Skeleton (`v9_anim_rig`)!"""
    uni_candidate = Path(uni_png_path).name if uni_png_path else "uni_vn_dien.png"
    uni_fn = uni_candidate if (MOVIE_DIR / "textures" / uni_candidate).is_file() else "uni_vn_dien.png"
    custom_hat = helmet_style in ("hard_hat", "cap_striped", "hair_spiky", "pith_vn")
    v9_helm = "none" if custom_hat else helmet_style

    # ZERO sideways stick-toes (`toe_dir=(0,0,0)`) so each leg ends cleanly inside its single sleek 3D shoe!
    ch = v9.build_v9_char(
        name, loc=loc, uniform_png=uni_fn, face_png="face_vn_determined.png",
        helmet_style=v9_helm, scale=scale, rot_z=math.radians(rot_z_deg),
        torso_r=.227 if reference_style else .196,
        show_legs=True, extra_faces=[],
        foot_l_default=(-0.15, 0.0, 0.015), foot_r_default=(0.15, 0.0, 0.015),
        toe_dir_l=(0.0, 0.0, 0.0), toe_dir_r=(0.0, 0.0, 0.0),
    )

    # Apply true 360° cylindrical UV automatically for V13 wrapped textures (or when `use_360_uv=True`)!
    auto_360 = (use_360_uv is True) or (use_360_uv is None and "v13_" in uni_candidate.lower())
    if auto_360:
        _apply_360_cylindrical_uv(ch["torso"], tr_h=0.70)

    # Upgrade `_Head3D` to V13 Crisp 2-Tone Cel-Clean White Head & hide ALL legacy static PNG face decals!
    head_m = lcel.make_cel_clean_head_mat(f"{name}_HeadCel", state=light_state, unique=unique_head_mat)
    head_mesh = None
    for o in list(ch["head"].children):
        if o.name.endswith("_Head3D") and o.data and o.data.materials:
            o.data.materials[0] = head_m
            head_mesh = o
        elif "_Face" in o.name:
            o.hide_viewport = True
            o.hide_render = True
    for fobj in ch.get("faces", {}).values():
        fobj.hide_viewport = True
        fobj.hide_render = True

    if uni_png_path and Path(uni_png_path).is_file():
        torso_m = lcel.make_cel_clean_torso_mat(str(uni_png_path), name=f"{name}_TorsoCel", state=light_state)
        ch["torso"].data.materials[0] = torso_m

    if custom_hat:
        hat_o = attach_hat_or_hair(ch["head"], name, helmet_style, light_state=light_state)
        ch["helmet"] = hat_o
        ch["v9"]["helmet_base_loc"] = hat_o.location.copy()
        ch["v9"]["helmet_base_rot"] = Vector(hat_o.rotation_euler)

    face_rig = attach_parametric_face_rig(ch["head"], name_prefix=name,
                                          with_mustache=with_mustache, head_mat=head_m)
    if reference_style:
        face_rig["reference_style"] = True
        for side, x in (("L", -.097), ("R", .097)):
            eye = face_rig["eye_shapes_side"][side]["pill"].parent
            eye.location = (x, _head_front_y(x, .020, lift=.020), .020)
            eye.scale = (1.34, 1., 1.22)
            face_rig["brows"][side].scale = (1.35, 1., 1.08)
        face_rig["mouth_piv"].scale.x *= 1.22
    if head_mesh is not None:
        ch["head_mesh"] = head_mesh

    shoe_m = lcel.make_hat_highlight_mat(f"{name}_ShoeM", shoe_col, state=light_state, rough=0.45, spec_strength=0.22)
    shoe_l = _make_shoe_mesh(f"{name}_ShoeL", shoe_m, ch["root"], -1.0)
    shoe_r = _make_shoe_mesh(f"{name}_ShoeR", shoe_m, ch["root"],  1.0)

    ch["v12"] = {
        "face_rig": face_rig,
        "face_transitions_log": [],
        "head_bounce": {},
        "shoe_l": shoe_l,
        "shoe_r": shoe_r,
    }
    return ch


def set_v12_pose(ch: dict, frame: int, **kwargs):
    """Wrapper around `v9.set_v9_pose` that superimposes V13 Volume-Preserving HEAD SQUASH & STRETCH
    + natural micro-bounce AND keeps single sleek 3D `ShoeL`/`ShoeR` cleanly planted & oriented on each ankle!"""
    hb = ch.get("v12", {}).get("head_bounce", {}).get(frame)
    if hb is not None:
        dz, dpitch = hb[0], hb[1]
        hsc = hb[2] if len(hb) > 2 else (1.0, 1.0, 1.0)
        hof = kwargs.get("head_offset", (0.0, 0.0, 0.0))
        kwargs["head_offset"] = (hof[0], hof[1], hof[2] + dz)
        hr = kwargs.get("head_rot", (0.0, 0.0, 0.0))
        kwargs["head_rot"] = (hr[0] + dpitch, hr[1], hr[2])
        hs = kwargs.get("head_scale", (1.0, 1.0, 1.0))
        kwargs["head_scale"] = (hs[0] * hsc[0], hs[1] * hsc[1], hs[2] * hsc[2])

    if ch.get("reference_role") and "shoe_pitch_l" in kwargs:
        for side, sign in (("l",-1), ("r",1)):
            key = f"hand_{side}_local"
            if key in kwargs and kwargs[key] is not None and not kwargs.get(f"hand_{side}_world"):
                x,y,z = kwargs[key]
                kwargs[key] = (x+.05*sign, y, z-.095)
                kwargs[f"elbow_pole_{side}"] = Vector((sign, .08, .0))
                kwargs["arm_seg_len"] = .375
            key = f"foot_{side}_local"
            if key in kwargs and kwargs[key] is not None and "sole_turn_"+side not in kwargs:
                x,y,z = kwargs[key]
                raised = max(0., min(1., (z-.015)/.15))
                kwargs[key] = (x+(.027-.015*raised)*sign, y, z)
                kwargs[f"knee_pole_{side}"] = Vector(((.12+.75*raised)*sign, -1., .18))
    sole_turn={s:kwargs.pop("sole_turn_"+s,None) for s in ("l","r")}
    shoe_pitch_l = kwargs.pop("shoe_pitch_l", 0.0)
    shoe_pitch_r = kwargs.pop("shoe_pitch_r", 0.0)

    v9.set_v9_pose(ch, frame, **kwargs)

    v12 = ch.get("v12")
    if v12:
        v9d = ch.get("v9", {})
        fl_def = tuple(v9d.get("foot_l_default", (-0.15, 0.0, 0.015)))
        fr_def = tuple(v9d.get("foot_r_default", ( 0.15, 0.0, 0.015)))
        fl = kwargs.get("foot_l_local", fl_def)
        fr = kwargs.get("foot_r_local", fr_def)
        for sk, pt, spitch, syaw in (("shoe_l", fl, shoe_pitch_l, 0.10), ("shoe_r", fr, shoe_pitch_r, -0.10)):
            so = v12.get(sk)
            if so is not None:
                so.location = Vector((pt[0], pt[1], max(0.0, pt[2] - 0.010)))
                syaw+=sole_turn[sk[-1]] or 0
                so.rotation_euler = Euler((spitch, 0.0, syaw), 'XYZ')
                if ch.get('fit_sole'):
                    # The shoe origin is not the sole. Account for the actual toe pitch and scale.
                    row=so.rotation_euler.to_matrix()[2]
                    base=min(sum(row[i]*so.scale[i]*v.co[i] for i in range(3)) for v in so.data.vertices)
                    so.location.z=max(0.,pt[2]-.015)-base
                so.keyframe_insert("location", frame=frame)
                so.keyframe_insert("rotation_euler", frame=frame)


def grab_prop(prop_obj, hand: str = "both") -> dict:
    """Read standardized `PropGripSocket` world transforms from ANY 3D prop and return `set_v12_pose` kwargs!"""
    g = get_prop_grips(prop_obj)
    out = {}
    if hand in ("both", "left") and "left" in g:
        out["hand_l_world"] = g["left"]
    if hand in ("both", "right") and "right" in g:
        out["hand_r_world"] = g["right"]
    elif hand == "both" and "left" in g and "right" not in g:
        out["hand_r_world"] = g["left"] + Vector((0.06, 0.0, 0.0))
    return out


# ==================== 5. REUSABLE 3D SKELETON POSE LIBRARY (V13.1 ANATOMICAL) ====================

def pose_stand_idle(phase_rad: float = 0.0, lean: float = 0.0) -> dict:
    """Natural relaxed grounded standing stance (hip-width feet, relaxed arms, gentle breathing)."""
    br = 0.012 * math.sin(phase_rad)
    return {
        "hip_offset": (0.0, 0.0, br),
        "hip_rot": (lean, 0.0, 0.0),
        "head_rot": (-lean * 0.4, 0.03 * math.sin(phase_rad * 0.7), 0.0),
        "hand_l_local": (-0.25, -0.04, 0.74 + br),
        "hand_r_local": ( 0.25, -0.04, 0.74 + br),
        "elbow_pole_l": Vector((-0.85, 0.35, 0.05)),
        "elbow_pole_r": Vector(( 0.85, 0.35, 0.05)),
        "foot_l_local": (-0.15, 0.0, 0.015),
        "foot_r_local": ( 0.15, 0.0, 0.015),
        "knee_pole_l": Vector((-0.10, -1.0, 0.10)),
        "knee_pole_r": Vector(( 0.10, -1.0, 0.10)),
    }


def pose_walk(phase_rad: float, stride=0.22, lift=0.12, forward_sign=1.0, swing_arms=True) -> dict:
    """TRUE 3D FORWARD WALK CYCLE along local -Y (NEVER crosses legs into an 'X'!):
    - Feet stay cleanly separated at hip width (`x = ±0.15`) and stride forward/back along `-Y / +Y`!
    - Knees bend forward naturally; opposite arms swing naturally along `-Y / +Y`!"""
    s1 = math.sin(phase_rad)
    c1 = math.cos(phase_rad)
    s2 = math.sin(phase_rad + math.pi)
    c2 = math.cos(phase_rad + math.pi)

    fl_y = -forward_sign * stride * c1
    fl_z = 0.015 + max(0.0, s1) * lift
    fr_y = -forward_sign * stride * c2
    fr_z = 0.015 + max(0.0, s2) * lift

    bob = abs(math.sin(phase_rad)) * 0.038
    lean_fwd = 0.09 + 0.025 * math.sin(phase_rad * 2.0)
    out = {
        "hip_offset": (0.0, 0.0, bob - 0.015),
        "hip_rot": (lean_fwd, 0.0, 0.06 * c1),
        "head_rot": (-lean_fwd * 0.45, 0.0, -0.04 * c1),
        "foot_l_local": (-0.15, fl_y, fl_z),
        "foot_r_local": ( 0.15, fr_y, fr_z),
        "knee_pole_l": Vector((-0.10, -1.0, 0.18)),
        "knee_pole_r": Vector(( 0.10, -1.0, 0.18)),
        "shoe_pitch_l": -0.22 * max(0.0, s1),
        "shoe_pitch_r": -0.22 * max(0.0, s2),
    }
    if swing_arms:
        out["hand_l_local"] = (-0.25,  forward_sign * 0.18 * c1, 0.72 + 0.04 * abs(c1))
        out["hand_r_local"] = ( 0.25,  forward_sign * 0.18 * c2, 0.72 + 0.04 * abs(c2))
        out["elbow_pole_l"] = Vector((-0.55, 0.85, 0.12))
        out["elbow_pole_r"] = Vector(( 0.55, 0.85, 0.12))
    return out


def pose_walk_reference(phase_rad, stride=0.20, lift=0.15, swing_arms=True):
    """Forward walk calibrated to sheets_office/layers/walk.py. Zero starts left toe-off."""
    if stride <= 0 or lift < 0:
        raise ValueError("Expected positive stride and nonnegative lift")
    p = pose_walk(phase_rad, stride, lift, swing_arms=swing_arms)
    s = math.sin(phase_rad)
    # Stance cancels constant root travel. Swing matches stance velocity at both ends.
    for side, angle, x in (("l", phase_rad, -.15), ("r", phase_rad + math.pi, .15)):
        u = (angle % math.tau) / math.pi
        travel = 2*u - 3 if u >= 1 else 1 + 2*u - 4*u*u*(3 - 2*u)
        p[f"foot_{side}_local"] = (x, stride * travel, .015 + lift * max(0, math.sin(angle))**1.65)
        p[f"shoe_pitch_{side}"] = -.25 * max(0, math.sin(angle))**2 * math.cos(angle)
        if swing_arms:
            p[f"hand_{side}_local"] = (
                math.copysign(.28, x) - .038*s, -.195*travel,
                .72 + .078*max(0, -math.sin(angle)))
    lean = p["hip_rot"][0]
    tilt = math.radians(2.2)*s
    p["hip_offset"] = (-.021*s, 0, .032*s*s - .016)
    p["hip_rot"] = (lean, tilt, -.082*math.cos(phase_rad))
    # Head is parented to hip. Express the delayed tilt in parent space.
    head = math.radians(2.2*math.sin(phase_rad - .5) - 1.5*s)
    p["head_rot"] = (-lean*.45, head - tilt, .04*math.cos(phase_rad))
    return p


def walk_reference(ch, first, last, origin, yaw=0., cycle_frames=24, stride=.20,
                   lift=.15, swing_arms=True):
    """Bake straight travel on level ground. Yaw in radians, origin in world units."""
    if cycle_frames < 8 or last < first:
        raise ValueError("Invalid walk frame range or cycle")
    root = ch["root"]
    if root.parent or max(root.scale) - min(root.scale) > 1e-5:
        raise ValueError("Use an unparented, uniformly scaled rig")
    forward = Vector((math.sin(yaw), -math.cos(yaw), 0))
    for frame in range(first, last+1):
        cycles = (frame-first)/cycle_frames
        loc = Vector(origin) + forward*(cycles*4*stride*root.scale.x)
        pose = pose_walk_reference(math.tau*cycles, stride, lift, swing_arms)
        set_v12_pose(ch, frame, root_loc=loc, root_rot_z=yaw,
                     expected_ground_z=origin[2], **pose)


def pose_kneel_work(lean_fwd: float = 0.36, work_bob: float = 0.0) -> dict:
    """TRUE ANATOMICAL 1-KNEE KNEELING WORK POSE (ZERO J-hook back leg!):
    - Front (left) foot planted flat forward (`y=-0.24`), knee bent cleanly forward ~90°
    - Back (right) knee bends DOWN toward ground (`knee_pole_r` downward) & back toe rests cleanly behind (`y=+0.34`)!"""
    return {
        "hip_offset": (0.0, 0.0, -0.24 + work_bob),
        "hip_rot": (lean_fwd, 0.0, 0.0),
        "head_rot": (-lean_fwd * 0.55, 0.0, 0.0),
        "foot_l_local": (-0.16, -0.24, 0.015),
        "foot_r_local": ( 0.16,  0.34, 0.025),
        "knee_pole_l": Vector((-0.18, -1.0,  0.25)),
        "knee_pole_r": Vector(( 0.14, -0.35, -0.95)),  # Downward kneeling knee!
        "shoe_pitch_r": 0.65,                          # Back boot toe flexed cleanly on asphalt!
        "elbow_pole_l": Vector((-0.80, 0.30, 0.35)),
        "elbow_pole_r": Vector(( 0.80, 0.30, 0.35)),
    }


def pose_sit_vehicle(seat_drop: float = -0.18, wheel_bob: float = 0.0) -> dict:
    return {
        "hip_offset": (0.0, 0.04, seat_drop + wheel_bob),
        "hip_rot": (-0.08, 0.0, 0.0),
        "head_rot": (0.06, 0.0, 0.0),
        "foot_l_local": (-0.14, -0.34, 0.04),
        "foot_r_local": ( 0.14, -0.32, 0.04),
        "knee_pole_l": Vector((-0.12, -1.0, 0.35)),
        "knee_pole_r": Vector(( 0.12, -1.0, 0.35)),
        "elbow_pole_l": Vector((-0.55, 0.18, 0.12)),
        "elbow_pole_r": Vector(( 0.55, 0.18, 0.12)),
    }


def pose_crouch_pick(depth: float = 0.20, reach_z: float = 0.30) -> dict:
    return {
        "hip_offset": (0.0, 0.04, -depth),
        "hip_rot": (0.42, 0.0, 0.0),
        "head_rot": (-0.22, 0.0, 0.0),
        "hand_l_local": (-0.18, -0.32, reach_z),
        "hand_r_local": ( 0.18, -0.32, reach_z),
        "foot_l_local": (-0.16, -0.06, 0.015),
        "foot_r_local": ( 0.16,  0.06, 0.015),
        "knee_pole_l": Vector((-0.18, -1.0, 0.20)),
        "knee_pole_r": Vector(( 0.18, -1.0, 0.20)),
    }


def pose_brace_push(torque: float = 1.0) -> dict:
    return {
        "hip_offset": (0.0, -0.04 * torque, -0.14 * torque),
        "hip_rot": (0.28 * torque, 0.14 * torque, 0.0),
        "head_rot": (-0.14 * torque, 0.0, 0.16 * torque),
        "foot_l_local": (-0.18, -0.34, 0.08 * torque),
        "foot_r_local": ( 0.20,  0.24, 0.015),
        "knee_pole_l": Vector((-0.18, -1.0, 0.22)),
        "knee_pole_r": Vector(( 0.18, -0.8, 0.15)),
    }


def pose_carry_two_hand(bob: float = 0.0) -> dict:
    return {
        "hip_offset": (0.0, 0.0, -0.05 + bob),
        "hip_rot": (-0.08, 0.0, 0.0),
        "head_rot": (0.05, 0.0, 0.0),
        "foot_l_local": (-0.15, -0.08, 0.015),
        "foot_r_local": ( 0.15,  0.08, 0.015),
        "knee_pole_l": Vector((-0.12, -1.0, 0.15)),
        "knee_pole_r": Vector(( 0.12, -1.0, 0.15)),
    }

"""PVM V13 Scratch-Built 3D World, Rich Procedural Textures & Articulated Multi-Part Props.

Built 100% from code (multi-part `bmesh` geometry + rich layered procedural shaders + `PropGripSocket`):
  - ZERO flat untextured primitive cubes/planes!
  - Every prop is built PART BY PART so every part can move independently (spinning saw blade,
    recessed carved road grooves, bending guardrails, swaying power lines, flickering sparks & dust!).
  - Rich procedural textures: cracked speckled asphalt, weathered road markings, golden horizon wheat fields,
    dense 3D grass verges, brushed galvanized steel, weathered timber grain, and crisp wrapped clothing textures!
"""
from __future__ import annotations

import math
import random
from pathlib import Path
import bpy
import bmesh
from mathutils import Vector, Euler

from . import light_cel as lcel
from .world_kit import register_prop_grips


# ==================== 1. RICH PROCEDURAL 3D TEXTURE MATERIALS ====================

def make_asphalt_road_mat(name="V13_AsphaltRoad", road_width=5.8,
                          haze_col=(0.76, 0.84, 0.94), is_night=False):
    """Rich weathered asphalt road with granite stone aggregate, fine Voronoi tarmac cracks,
    micro-bump gravel texture, and weathered painted white edge stripes + double yellow center lines!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    # Note: use WORLD Position coordinates for asphalt so cutout groove slabs match surrounding road with 0% visible seam!
    tc = nt.nodes.new("ShaderNodeTexCoord")
    geom_p = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom_p.outputs["Position"], sep.inputs["Vector"])

    # Aggregate gravel speckle (high-freq noise)
    n_grit = nt.nodes.new("ShaderNodeTexNoise")
    n_grit.inputs["Scale"].default_value = 42.0
    n_grit.inputs["Detail"].default_value = 8.0
    n_grit.inputs["Roughness"].default_value = 0.72
    nt.links.new(geom_p.outputs["Position"], n_grit.inputs["Vector"])

    # Macro tonal patches / tire wear tracks
    n_macro = nt.nodes.new("ShaderNodeTexNoise")
    n_macro.inputs["Scale"].default_value = 1.8
    n_macro.inputs["Detail"].default_value = 4.0
    nt.links.new(geom_p.outputs["Position"], n_macro.inputs["Vector"])

    # Organic distorted Voronoi asphalt hairline cracks (subtle real tarmac cracks, NOT regular cobbles!)
    n_warp = nt.nodes.new("ShaderNodeTexNoise")
    n_warp.inputs["Scale"].default_value = 4.5; n_warp.inputs["Detail"].default_value = 5.0
    nt.links.new(geom_p.outputs["Position"], n_warp.inputs["Vector"])
    mix_v = nt.nodes.new("ShaderNodeMix"); mix_v.data_type = 'VECTOR'
    mix_v.inputs["Factor"].default_value = 0.14
    nt.links.new(geom_p.outputs["Position"], mix_v.inputs["A"])
    nt.links.new(n_warp.outputs["Color"], mix_v.inputs["B"])

    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = 'DISTANCE_TO_EDGE'
    vor.inputs["Scale"].default_value = 1.65
    nt.links.new(mix_v.outputs["Result"], vor.inputs["Vector"])
    crack_mr = nt.nodes.new("ShaderNodeMapRange")
    crack_mr.inputs["From Min"].default_value = 0.0; crack_mr.inputs["From Max"].default_value = 0.018
    crack_mr.inputs["To Min"].default_value = 0.72; crack_mr.inputs["To Max"].default_value = 1.0
    crack_mr.clamp = True
    nt.links.new(vor.outputs["Distance"], crack_mr.inputs["Value"])

    # Base asphalt gray variation
    asph_base = (0.14, 0.145, 0.16) if not is_night else (0.045, 0.050, 0.065)
    asph_lit  = (0.24, 0.245, 0.26) if not is_night else (0.095, 0.105, 0.130)
    mix_a = nt.nodes.new("ShaderNodeMix"); mix_a.data_type = 'RGBA'
    mix_a.inputs["A"].default_value = (*asph_base, 1.0)
    mix_a.inputs["B"].default_value = (*asph_lit, 1.0)
    nt.links.new(n_grit.outputs["Fac"], mix_a.inputs["Factor"])

    # Multiply fine cracks into asphalt
    mul_cr = nt.nodes.new("ShaderNodeMix"); mul_cr.data_type = 'RGBA'; mul_cr.blend_type = 'MULTIPLY'
    mul_cr.inputs["Factor"].default_value = 0.85
    nt.links.new(mix_a.outputs["Result"], mul_cr.inputs["A"])
    nt.links.new(crack_mr.outputs["Result"], mul_cr.inputs["B"])

    # Paint stripes along X (Object X in [-road_width/2 .. +road_width/2]):
    # White edge stripes at |x| in [half_w - 0.42 .. half_w - 0.26]
    abs_x = nt.nodes.new("ShaderNodeMath"); abs_x.operation = 'ABSOLUTE'
    nt.links.new(sep.outputs["X"], abs_x.inputs[0])

    hw = road_width * 0.5
    e_in = nt.nodes.new("ShaderNodeMapRange")
    e_in.inputs["From Min"].default_value = hw - 0.42; e_in.inputs["From Max"].default_value = hw - 0.40; e_in.clamp = True
    nt.links.new(abs_x.outputs["Value"], e_in.inputs["Value"])
    e_out = nt.nodes.new("ShaderNodeMapRange")
    e_out.inputs["From Min"].default_value = hw - 0.24; e_out.inputs["From Max"].default_value = hw - 0.22
    e_out.inputs["To Min"].default_value = 1.0; e_out.inputs["To Max"].default_value = 0.0; e_out.clamp = True
    nt.links.new(abs_x.outputs["Value"], e_out.inputs["Value"])
    w_mask = nt.nodes.new("ShaderNodeMath"); w_mask.operation = 'MULTIPLY'
    nt.links.new(e_in.outputs["Result"], w_mask.inputs[0]); nt.links.new(e_out.outputs["Result"], w_mask.inputs[1])

    # Weathering chips inside white paint stripe
    chip_mr = nt.nodes.new("ShaderNodeMapRange")
    chip_mr.inputs["From Min"].default_value = 0.30; chip_mr.inputs["From Max"].default_value = 0.65; chip_mr.clamp = True
    nt.links.new(n_grit.outputs["Fac"], chip_mr.inputs["Value"])
    w_weath = nt.nodes.new("ShaderNodeMath"); w_weath.operation = 'MULTIPLY'
    nt.links.new(w_mask.outputs["Value"], w_weath.inputs[0]); nt.links.new(chip_mr.outputs["Result"], w_weath.inputs[1])

    mix_w = nt.nodes.new("ShaderNodeMix"); mix_w.data_type = 'RGBA'
    nt.links.new(w_weath.outputs["Value"], mix_w.inputs["Factor"])
    nt.links.new(mul_cr.outputs["Result"], mix_w.inputs["A"])
    mix_w.inputs["B"].default_value = (0.88, 0.87, 0.84, 1.0)

    # Double yellow center lines at |x| in [0.05 .. 0.14]
    y_in = nt.nodes.new("ShaderNodeMapRange")
    y_in.inputs["From Min"].default_value = 0.04; y_in.inputs["From Max"].default_value = 0.055; y_in.clamp = True
    nt.links.new(abs_x.outputs["Value"], y_in.inputs["Value"])
    y_out = nt.nodes.new("ShaderNodeMapRange")
    y_out.inputs["From Min"].default_value = 0.135; y_out.inputs["From Max"].default_value = 0.15
    y_out.inputs["To Min"].default_value = 1.0; y_out.inputs["To Max"].default_value = 0.0; y_out.clamp = True
    nt.links.new(abs_x.outputs["Value"], y_out.inputs["Value"])
    y_mask = nt.nodes.new("ShaderNodeMath"); y_mask.operation = 'MULTIPLY'
    nt.links.new(y_in.outputs["Result"], y_mask.inputs[0]); nt.links.new(y_out.outputs["Result"], y_mask.inputs[1])

    mix_y = nt.nodes.new("ShaderNodeMix"); mix_y.data_type = 'RGBA'
    nt.links.new(y_mask.outputs["Value"], mix_y.inputs["Factor"])
    nt.links.new(mix_w.outputs["Result"], mix_y.inputs["A"])
    mix_y.inputs["B"].default_value = (0.86, 0.66, 0.12, 1.0)

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mix_y.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.84
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.22

    # Crisp gravel + crack bump
    b_mix = nt.nodes.new("ShaderNodeMath"); b_mix.operation = 'MULTIPLY'
    nt.links.new(n_grit.outputs["Fac"], b_mix.inputs[0]); nt.links.new(crack_mr.outputs["Result"], b_mix.inputs[1])
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.34
    bmp.inputs["Distance"].default_value = 0.014
    nt.links.new(b_mix.outputs["Value"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    # Gentle distance aerial perspective haze toward horizon
    cam_d = nt.nodes.new("ShaderNodeCameraData")
    h_mr = nt.nodes.new("ShaderNodeMapRange")
    h_mr.inputs["From Min"].default_value = 32.0; h_mr.inputs["From Max"].default_value = 165.0
    h_mr.inputs["To Min"].default_value = 0.0; h_mr.inputs["To Max"].default_value = 0.72; h_mr.clamp = True
    nt.links.new(cam_d.outputs["View Z Depth"], h_mr.inputs["Value"])
    h_em = nt.nodes.new("ShaderNodeEmission")
    h_em.inputs["Color"].default_value = (*haze_col, 1.0)
    h_em.inputs["Strength"].default_value = 0.92 if not is_night else 0.16
    mx_h = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(h_mr.outputs["Result"], mx_h.inputs["Fac"])
    nt.links.new(bsdf.outputs["BSDF"], mx_h.inputs[1])
    nt.links.new(h_em.outputs["Emission"], mx_h.inputs[2])
    nt.links.new(mx_h.outputs["Shader"], out.inputs["Surface"])
    return m


def make_textured_terrain_mat(name: str, col_a: tuple, col_b: tuple, scale=18.0,
                              bump_str=0.28, rough=0.88, haze_col=(0.76, 0.84, 0.94),
                              is_night=False):
    """Rich multi-scale procedural textured ground/wheat-field/gravel material with distance horizon haze."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = scale
    n1.inputs["Detail"].default_value = 7.0
    n1.inputs["Roughness"].default_value = 0.68
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])

    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = scale * 0.12
    n2.inputs["Detail"].default_value = 3.0
    nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])

    mx_n = nt.nodes.new("ShaderNodeMath"); mx_n.operation = 'MULTIPLY'
    nt.links.new(n1.outputs["Fac"], mx_n.inputs[0]); nt.links.new(n2.outputs["Fac"], mx_n.inputs[1])

    mix_c = nt.nodes.new("ShaderNodeMix"); mix_c.data_type = 'RGBA'
    mix_c.inputs["A"].default_value = (*col_a, 1.0)
    mix_c.inputs["B"].default_value = (*col_b, 1.0)
    nt.links.new(mx_n.outputs["Value"], mix_c.inputs["Factor"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mix_c.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.12

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = bump_str
    bmp.inputs["Distance"].default_value = 0.02
    nt.links.new(n1.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    cam_d = nt.nodes.new("ShaderNodeCameraData")
    h_mr = nt.nodes.new("ShaderNodeMapRange")
    h_mr.inputs["From Min"].default_value = 28.0; h_mr.inputs["From Max"].default_value = 155.0
    h_mr.inputs["To Min"].default_value = 0.0; h_mr.inputs["To Max"].default_value = 0.78; h_mr.clamp = True
    nt.links.new(cam_d.outputs["View Z Depth"], h_mr.inputs["Value"])
    h_em = nt.nodes.new("ShaderNodeEmission")
    h_em.inputs["Color"].default_value = (*haze_col, 1.0)
    h_em.inputs["Strength"].default_value = 0.94 if not is_night else 0.16
    mx_h = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(h_mr.outputs["Result"], mx_h.inputs["Fac"])
    nt.links.new(bsdf.outputs["BSDF"], mx_h.inputs[1])
    nt.links.new(h_em.outputs["Emission"], mx_h.inputs[2])
    nt.links.new(mx_h.outputs["Shader"], out.inputs["Surface"])
    return m


def make_metal_mat(name: str, base_rgb=(0.62, 0.65, 0.68), metallic=0.82, rough=0.30, scratch_scale=28.0):
    """Brushed/galvanized metallic shader with subtle wear scratches and crisp sunlight glints."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scratch_scale; n.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])

    mix_c = nt.nodes.new("ShaderNodeMix"); mix_c.data_type = 'RGBA'
    mix_c.inputs["A"].default_value = tuple(c * 0.76 for c in base_rgb) + (1.0,)
    mix_c.inputs["B"].default_value = tuple(min(1.0, c * 1.12) for c in base_rgb) + (1.0,)
    nt.links.new(n.outputs["Fac"], mix_c.inputs["Factor"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mix_c.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = rough
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.12; bmp.inputs["Distance"].default_value = 0.004
    nt.links.new(n.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_wood_mat(name="V13_WeatheredWood", col_a=(0.24, 0.16, 0.09), col_b=(0.38, 0.27, 0.16)):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.5, 1.5, 8.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    w = nt.nodes.new("ShaderNodeTexWave")
    w.inputs["Scale"].default_value = 5.5; w.inputs["Distortion"].default_value = 4.0; w.inputs["Detail"].default_value = 3.0
    nt.links.new(mp.outputs["Vector"], w.inputs["Vector"])
    mix_c = nt.nodes.new("ShaderNodeMix"); mix_c.data_type = 'RGBA'
    mix_c.inputs["A"].default_value = (*col_a, 1.0); mix_c.inputs["B"].default_value = (*col_b, 1.0)
    nt.links.new(w.outputs["Fac"], mix_c.inputs["Factor"])
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mix_c.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.86
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.24; bmp.inputs["Distance"].default_value = 0.01
    nt.links.new(w.outputs["Fac"], bmp.inputs["Height"]); nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


# ==================== 2. NATIVE BLENDER WRAPPED CLOTHING TEXTURE GENERATOR ====================

def generate_wrapped_clothing_png(style: str, out_path: str | Path, w=1024, h=512, tailored=False) -> Path:
    """Generate crisp TRUE 360° CYLINDRICAL wrapped torso uniform PNGs natively inside Blender:
      - `u = 0.50` = FRONT (`0°`), `u = 0.25 / 0.75` = LEFT/RIGHT SIDES (`±90°`), `u = 0.00 / 1.00` = BACK (`180°`)!
      - `plaid_vest_tie`: Front V-neck white shirt + red necktie + 3 buttons; sides wrap tartan plaid smoothly;
        back has clean solid dark-green waistcoat back + metallic waist cinch buckle (NO mirrored tie on back!).
      - `hivis_worker`: Front dark zipper + 2 horizontal reflective bands + 2 vertical front chest reflective straps;
        back has classic safety X-cross reflective straps + horizontal bands (NO mirrored zipper on back!).
    """
    out_p = Path(out_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    img = bpy.data.images.new(f"V13_Cloth360_{style}", width=w, height=h, alpha=False)
    px = [0.0] * (w * h * 4)

    for y in range(h):
        v = y / float(h)  # 0=bottom, 1=top
        for x in range(w):
            u = x / float(w)  # 0.5=front, 0.25/0.75=sides, 0.0/1.0=back
            du = u - 0.5      # front distance in [-0.5 .. +0.5]
            # Distance from exact BACK center (u=0 or u=1) in [0 .. 0.5]
            db = min(u, 1.0 - u)

            if style == "plaid_vest_tie":
                # Front & side tartan plaid wrap (|du| < 0.27); back solid classic vest lining with waist cinch!
                gx = (x % 32)
                gy = (y % 32)
                if abs(du) < 0.28:
                    r, g, b = 0.14, 0.34, 0.22
                    if gx < 10 or gy < 10:
                        r, g, b = 0.08, 0.20, 0.14
                    if (12 <= gx <= 15) or (12 <= gy <= 15):
                        r, g, b = 0.24, 0.48, 0.34
                    if gx == 22 or gy == 22:
                        r, g, b = 0.44, 0.62, 0.48
                else:
                    # Clean back of vest (dark forest satin lining + subtle side seam)
                    r, g, b = 0.09, 0.20, 0.14
                    if abs(abs(du) - 0.28) < 0.004:
                        r, g, b = 0.04, 0.08, 0.06
                    # Back waist cinch strap & silver buckle at v in [0.27 .. 0.34]
                    if 0.27 <= v <= 0.34 and db < 0.14:
                        r, g, b = 0.06, 0.14, 0.10
                        if db < 0.022 and (0.28 <= v <= 0.33):
                            r, g, b = 0.72, 0.74, 0.76  # Silver back buckle!

                # FRONT ONLY (|du| < 0.12): White V-neck shirt + Red Tie + 3 Cream Buttons!
                if abs(du) < 0.12:
                    if v > 0.62:
                        v_half = 0.068 * ((v - 0.62) / 0.38)
                        if abs(du) < v_half:
                            r, g, b = 0.94, 0.94, 0.92  # White shirt
                            if abs(du) < 0.018 * (1.0 - 0.25 * (1.0 - v)):
                                r, g, b = 0.74, 0.14, 0.12  # Red necktie!
                            elif abs(abs(du) - v_half) < 0.005:
                                r, g, b = 0.06, 0.06, 0.06  # Crisp lapel ink line
                    elif abs(du) < 0.0035:
                        r, g, b = 0.05, 0.08, 0.06
                    for bv in (0.52, 0.38, 0.24):
                        if ((du - 0.013) ** 2 + ((v - bv) * 0.5) ** 2) < (0.009 ** 2):
                            r, g, b = 0.92, 0.90, 0.78
                # Subtle side welt pockets at 45° front-left & front-right!
                if (0.07 <= abs(du) <= 0.14) and (0.24 <= v <= 0.265):
                    r, g, b = 0.05, 0.09, 0.06

            else:  # hivis_worker (360° safety vest!)
                r, g, b = 0.76, 0.92, 0.14
                # Horizontal reflective silver bands wrapping all 360° cleanly around torso!
                if (0.24 <= v <= 0.34) or (0.48 <= v <= 0.58):
                    r, g, b = 0.88, 0.92, 0.94
                    if (0.24 <= v <= 0.252) or (0.328 <= v <= 0.34) or (0.48 <= v <= 0.492) or (0.568 <= v <= 0.58):
                        r, g, b = 0.35, 0.40, 0.38
                # FRONT vertical reflective shoulder straps + center dark zipper (`|du| < 0.14`)
                if abs(du) < 0.16:
                    if v > 0.58 and (0.042 <= abs(du) <= 0.082):
                        r, g, b = 0.88, 0.92, 0.94
                    if abs(du) < 0.005:
                        r, g, b = 0.09, 0.11, 0.10
                # BACK classic safety X-cross reflective stripes (`db < 0.16`, v > 0.58)!
                if db < 0.16 and v > 0.58:
                    nv = (v - 0.58) / 0.34  # 0..1
                    x_diag = abs(db - abs(nv - 0.5) * 0.18)
                    if x_diag < 0.024:
                        r, g, b = 0.88, 0.92, 0.94
                # Dark collar trim at very top (all 360°)
                if v > 0.92:
                    r, g, b = 0.14, 0.16, 0.15

            if style in ('field_olive','field_khaki'):
                r,g,b=(.32,.40,.21) if style=='field_olive' else (.55,.51,.30)
                d=abs(du)
                if d<.005 or .91<v<.95:r,g,b=.13,.16,.08
                if .023<d<.117 and .42<v<.65:
                    if min(d-.023,.117-d)<.005 or min(v-.42,.65-v)<.009 or abs(v-.586)<.009:r,g,b=.12,.14,.07
                if d<.023 and min(abs(v-z) for z in (.31,.48,.65,.81))<.015:r,g,b=.79,.68,.39
                if .14<v<.235 or abs(du-.23*(v-.44))<.022:r,g,b=.22,.13,.071
                if d<.04 and .158<v<.218:r,g,b=.66,.52,.23
                if .75<v<.96 and abs(d-(v-.75)*.34)<.015:r,g,b=.18,.22,.09
            elif tailored:
                # Piped edges, hem, pocket flaps and a cloth fold either side of the zip.
                dist=abs(du)
                shadow=1-.17*max(0,1-abs(dist-.088-.019*math.sin(8*v))/.022)
                r,g,b=r*shadow,g*shadow,b*shadow
                if .143<dist<.152 or .135<v<.147:r,g,b=.09,.08,.082
                if .023<dist<.111 and .182<v<.403:
                    r,g,b=(.51,.55,.08) if style=="hivis_worker" else (.09,.21,.16)
                    if min(dist-.023,.111-dist)<.004 or v<.196 or .32<v<.336 or v>.39:r,g,b=.071,.064,.061
                    if ((dist-.067)*6)**2+(v-.358)**2<.0005:r,g,b=.87,.78,.51
                    if .201<v<.206 and x%8<4:r,g,b=.94,.86,.51
                if style=="hivis_worker" and dist<.009 and .16<v<.87:
                    r,g,b=(.25,.22,.16) if y%9<4 else (.063,.055,.048)
                if .108<dist<.116 and .52<v<.81:r,g,b=.17,.16,.15
            idx = (y * w + x) * 4
            px[idx] = r; px[idx + 1] = g; px[idx + 2] = b; px[idx + 3] = 1.0

    img.pixels.foreach_set(px)
    img.filepath_raw = str(out_p)
    img.file_format = 'PNG'
    img.save()
    return out_p


# ==================== 3. ARTICULATED MULTI-PART 3D HERO PROPS (FROM SCRATCH!) ====================

def build_concrete_saw_3d(name="V13_ConcreteSaw", loc=(0, 0, 0), rot_deg=(0, 0, 0),
                          f_start=0, f_end=45, light_state=None, spin_deg_per_frame=38.0) -> dict:
    """Multi-part Articulated 3D Orange Concrete Road Saw built 100% from scratch (Image 9 & 14 spec!):
    - Bevelled orange motor housing + cooling louvers + white air-filter cap + black starter cap
    - Black arched tubular wrap-around front handle (`Grip_LEFT`) + rear trigger grip (`Grip_RIGHT`)
    - Orange curved safety blade guard + metallic blade boom
    - Independently SPINNING 3D Diamond Steel Saw Blade with 18 real notched gullet teeth & arbor bolt!
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), 'XYZ')

    m_org  = lcel.make_hat_highlight_mat(f"{name}_Orange", (0.98, 0.40, 0.06), state=light_state, rough=0.26, spec_strength=0.60)
    m_wht  = lcel.make_hat_highlight_mat(f"{name}_White",  (0.92, 0.93, 0.95), state=light_state, rough=0.35, spec_strength=0.40)
    m_blk  = lcel.make_hat_highlight_mat(f"{name}_Black",  (0.08, 0.08, 0.09), state=light_state, rough=0.42, spec_strength=0.35)
    m_stl  = make_metal_mat(f"{name}_BladeSteel", (0.64, 0.67, 0.70), metallic=0.88, rough=0.22)
    m_dark = make_metal_mat(f"{name}_DarkSteel",  (0.24, 0.26, 0.28), metallic=0.80, rough=0.38)

    def _add_bevel_box(bname, bloc, bscale, mat, bevel_w=0.015, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=bloc, rotation=rot)
        o = bpy.context.active_object; o.name = bname; o.parent = root
        o.scale = bscale
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bv = o.modifiers.new("Bevel", 'BEVEL'); bv.width = bevel_w; bv.segments = 2
        for p in o.data.polygons: p.use_smooth = True
        o.data.materials.append(mat)
        return o

    # 1. Main engine body (local +X = front blade direction, -X = rear trigger handle!)
    _add_bevel_box(f"{name}_MotorBody", (-0.06, 0.0, 0.16), (0.34, 0.16, 0.20), m_org, bevel_w=0.032)
    _add_bevel_box(f"{name}_TopCover",  (-0.04, 0.0, 0.255),(0.22, 0.14, 0.06), m_wht, bevel_w=0.020)
    # Cooling vent louvers on side of engine
    for vi in range(5):
        _add_bevel_box(f"{name}_Vent_{vi}", (-0.11 + vi * 0.032, -0.082, 0.17), (0.012, 0.012, 0.08), m_blk, bevel_w=0.002)
    # Belt drive arm connecting engine to spinning blade arbor
    _add_bevel_box(f"{name}_DriveArm",  (0.16, -0.02, 0.12), (0.28, 0.055, 0.09), m_dark, bevel_w=0.012)
    # Rear trigger handle frame (`Grip_RIGHT`!)
    _add_bevel_box(f"{name}_RearTop",   (-0.29, 0.0, 0.23), (0.16, 0.045, 0.038), m_org, bevel_w=0.010)
    _add_bevel_box(f"{name}_RearBack",  (-0.36, 0.0, 0.15), (0.04, 0.045, 0.17),  m_org, bevel_w=0.010)
    _add_bevel_box(f"{name}_RearBot",   (-0.29, 0.0, 0.08), (0.16, 0.045, 0.032), m_blk, bevel_w=0.008)

    # 2. Black Tubular Arch Top Wrap Handle (`Grip_LEFT`!)
    cd = bpy.data.curves.new(f"{name}_ArchHandleC", 'CURVE')
    cd.dimensions = '3D'; cd.bevel_depth = 0.018; cd.bevel_resolution = 4; cd.use_fill_caps = True
    sp = cd.splines.new('POLY')
    arch_pts = [(0.04, -0.08, 0.09), (0.07, -0.10, 0.24), (0.04, -0.06, 0.35),
                (-0.02, 0.0, 0.375), (-0.04, 0.08, 0.32), (-0.04, 0.09, 0.10)]
    sp.points.add(len(arch_pts) - 1)
    for i, pt in enumerate(arch_pts):
        sp.points[i].co = (pt[0], pt[1], pt[2], 1.0)
    arch_o = bpy.data.objects.new(f"{name}_ArchHandle", cd)
    bpy.context.collection.objects.link(arch_o); arch_o.parent = root; arch_o.data.materials.append(m_blk)

    # 3. Curved Orange Half-Guard shielding upper-rear half of spinning blade
    bm_g = bmesh.new()
    n_arc = 16
    r_in, r_out, hy = 0.168, 0.205, 0.032
    rings = []
    for i in range(n_arc + 1):
        ang = math.radians(-15.0 + 190.0 * (i / float(n_arc)))
        cx, cz = 0.26 + r_in * math.cos(ang), 0.14 + r_in * math.sin(ang)
        ox, oz = 0.26 + r_out * math.cos(ang), 0.14 + r_out * math.sin(ang)
        rings.append((
            bm_g.verts.new((cx, -hy, cz)), bm_g.verts.new((ox, -hy, oz)),
            bm_g.verts.new((ox,  hy, oz)), bm_g.verts.new((cx,  hy, cz)),
        ))
    for i in range(n_arc):
        a, b = rings[i], rings[i + 1]
        for k in range(4):
            kn = (k + 1) % 4
            bm_g.faces.new((a[k], a[kn], b[kn], b[k]))
    bm_g.faces.new(rings[0]); bm_g.faces.new(list(reversed(rings[-1])))
    me_g = bpy.data.meshes.new(f"{name}_GuardM"); bm_g.to_mesh(me_g); bm_g.free()
    guard = bpy.data.objects.new(f"{name}_BladeGuard", me_g)
    bpy.context.collection.objects.link(guard); guard.parent = root
    for p in guard.data.polygons: p.use_smooth = True
    guard.data.materials.append(m_org)

    # 4. Independently SPINNING 3D Diamond Saw Blade with 18 Real Notched Teeth + Center Bolt!
    blade_piv = bpy.data.objects.new(f"{name}_BladePivot", None)
    bpy.context.collection.objects.link(blade_piv); blade_piv.parent = root
    blade_piv.location = (0.26, 0.0, 0.14)

    bm_b = bmesh.new()
    n_teeth = 18
    r_outer, r_notch, half_t = 0.172, 0.148, 0.0045
    front_ring, back_ring = [], []
    for i in range(n_teeth * 2):
        ang = i * math.tau / (n_teeth * 2)
        rad = r_outer if (i % 2 == 0) else r_notch
        px, pz = rad * math.cos(ang), rad * math.sin(ang)
        front_ring.append(bm_b.verts.new((px, -half_t, pz)))
        back_ring.append(bm_b.verts.new((px,  half_t, pz)))
    bm_b.faces.new(front_ring)
    bm_b.faces.new(list(reversed(back_ring)))
    nt2 = len(front_ring)
    for i in range(nt2):
        inext = (i + 1) % nt2
        bm_b.faces.new((front_ring[i], front_ring[inext], back_ring[inext], back_ring[i]))
    me_b = bpy.data.meshes.new(f"{name}_BladeM"); bm_b.to_mesh(me_b); bm_b.free()
    blade = bpy.data.objects.new(f"{name}_DiamondBlade", me_b)
    bpy.context.collection.objects.link(blade); blade.parent = blade_piv
    blade.data.materials.append(m_stl)

    # Arbor flange disc + hex center nut on blade!
    bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.056, depth=0.022, location=(0, 0, 0),
                                        rotation=(math.radians(90), 0, 0))
    flange = bpy.context.active_object; flange.parent = blade_piv; flange.data.materials.append(m_stl)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.022, depth=0.032, location=(0, 0, 0),
                                        rotation=(math.radians(90), 0, 0))
    nut = bpy.context.active_object; nut.parent = blade_piv; nut.data.materials.append(m_dark)

    # Animate continuous high-speed blade spin around local Y!
    for f in range(f_start, f_end + 1):
        blade_piv.rotation_euler = Euler((0.0, math.radians((f - f_start) * spin_deg_per_frame), 0.0), 'XYZ')
        blade_piv.keyframe_insert("rotation_euler", frame=f)

    # Register standardized `PropGripSocket`s so BOTH character hands clamp right onto the real handles!
    grips = register_prop_grips(root, left_local=(0.01, -0.02, 0.36), right_local=(-0.29, 0.0, 0.23))
    blade_tip = bpy.data.objects.new(f"{name}_BladeTip", None)
    bpy.context.collection.objects.link(blade_tip); blade_tip.parent = root
    blade_tip.location = (0.26, 0.0, -0.03)
    return {"root": root, "blade_pivot": blade_piv, "grips": grips, "blade_tip": blade_tip}


def build_cartoon_bomb_3d(name="V13_Bomb", loc=(0, 0, 0), radius=0.22, f_start=0, f_end=45) -> dict:
    """Scratched cast-iron cartoon bomb with brass riveted collar & curved braided fuse (Image 10/11!)."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root); root.location = Vector(loc)

    m_iron  = make_metal_mat(f"{name}_Iron",  (0.08, 0.09, 0.12), metallic=0.65, rough=0.36, scratch_scale=22.0)
    m_brass = make_metal_mat(f"{name}_Brass", (0.76, 0.56, 0.18), metallic=0.88, rough=0.26)
    m_rope  = make_wood_mat(f"{name}_Fuse",   (0.58, 0.46, 0.28), (0.74, 0.62, 0.42))

    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=radius, location=(0, 0, radius))
    sph = bpy.context.active_object; sph.name = f"{name}_Body"; sph.parent = root
    for p in sph.data.polygons: p.use_smooth = True
    sph.data.materials.append(m_iron)

    bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=radius * 0.34, depth=radius * 0.22,
                                        location=(0, 0, radius * 2.02))
    col = bpy.context.active_object; col.name = f"{name}_Collar"; col.parent = root
    for p in col.data.polygons: p.use_smooth = True
    col.data.materials.append(m_brass)

    cd = bpy.data.curves.new(f"{name}_FuseC", 'CURVE')
    cd.dimensions = '3D'; cd.bevel_depth = 0.015; cd.bevel_resolution = 4; cd.use_fill_caps = True
    sp = cd.splines.new('NURBS')
    fpts = [(0.0, 0.0, radius * 2.08), (0.02, -0.02, radius * 2.45),
            (0.08, -0.04, radius * 2.68), (0.14, -0.03, radius * 2.60)]
    sp.points.add(len(fpts) - 1)
    for i, pt in enumerate(fpts):
        sp.points[i].co = (pt[0], pt[1], pt[2], 1.0)
    sp.use_endpoint_u = True
    fuse = bpy.data.objects.new(f"{name}_Fuse", cd)
    bpy.context.collection.objects.link(fuse); fuse.parent = root; fuse.data.materials.append(m_rope)
    return {"root": root, "fuse_tip": Vector(loc) + Vector(fpts[-1])}


# ==================== 4. REAL 3D CARVED RUMBLE GROOVES + ENDLESS HIGHWAY WORLD ====================

def build_carved_road_grooves(name="V13_CarvedGrooves", groove_x=-1.85, y_start=-0.8,
                              spacing=0.30, n_grooves=10, groove_w=0.66, groove_len=0.14,
                              depth=0.065, f_start=0, f_end=35, haze_col=(0.76, 0.84, 0.94)) -> bpy.types.Object:
    """Build TRUE 3D RECESSED CARVED RUMBLE GROOVES sunk INTO a flush asphalt channel strip (Image 12 & 14!):
    - Creates real sunken rectangular cavities (`Z = -depth` below the road surface!) surrounded by
      bevelled chipped concrete walls & flush uncut asphalt bridges between slots — ZERO raised bumps!
    - Each groove starts covered by a flush uncut asphalt cap that disappears right as the saw passes!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    m_top_asph = make_asphalt_road_mat(f"{name}_SlabAsph", road_width=5.8, haze_col=haze_col, is_night=False)
    m_cut_wall = make_textured_terrain_mat(f"{name}_CutConcrete", (0.28, 0.29, 0.32), (0.48, 0.50, 0.54),
                                           scale=42.0, bump_str=0.48, rough=0.88, haze_col=haze_col)
    m_cut_bot  = make_textured_terrain_mat(f"{name}_CutFloor",    (0.11, 0.12, 0.14), (0.20, 0.22, 0.25),
                                           scale=52.0, bump_str=0.52, rough=0.92, haze_col=haze_col)

    hw, hl = groove_w * 0.5, groove_len * 0.5
    pad_x = 0.22
    y_min = y_start - spacing * 0.65
    y_max = y_start + (n_grooves - 1) * spacing + spacing * 0.65
    z_surf = 0.0002  # Perfectly flush with road surface at Z=0.0 (ZERO rim shadow seam!)
    z_bot = -depth

    # Build continuous grooved asphalt slab in bmesh with REAL recessed vertical cavities!
    bm = bmesh.new()
    # Left & Right flush asphalt shoulders bordering the groove column
    for sx0, sx1 in ((groove_x - hw - pad_x, groove_x - hw), (groove_x + hw, groove_x + hw + pad_x)):
        f_sh = bm.faces.new((
            bm.verts.new((sx0, y_min, z_surf)), bm.verts.new((sx1, y_min, z_surf)),
            bm.verts.new((sx1, y_max, z_surf)), bm.verts.new((sx0, y_max, z_surf)),
        ))
        f_sh.material_index = 0

    prev_y = y_min
    rng = random.Random(314)
    for i in range(n_grooves):
        gy = y_start + i * spacing
        y0 = gy - hl
        y1 = gy + hl
        # Flush uncut asphalt bridge BEFORE this groove slot!
        if y0 > prev_y:
            f_br = bm.faces.new((
                bm.verts.new((groove_x - hw, prev_y, z_surf)), bm.verts.new((groove_x + hw, prev_y, z_surf)),
                bm.verts.new((groove_x + hw, y0,     z_surf)), bm.verts.new((groove_x - hw, y0,     z_surf)),
            ))
            f_br.material_index = 0

        # Real SUNKEN recessed cavity (chipped bevel rim -> vertical inner walls -> recessed stone floor!)
        bev = 0.014
        top_r = [
            bm.verts.new((groove_x - hw, y0, z_surf)),
            bm.verts.new((groove_x + hw, y0, z_surf)),
            bm.verts.new((groove_x + hw, y1, z_surf)),
            bm.verts.new((groove_x - hw, y1, z_surf)),
        ]
        mid_r = [
            bm.verts.new((groove_x - hw + bev + rng.uniform(-0.004, 0.004), y0 + bev, z_surf - 0.012)),
            bm.verts.new((groove_x + hw - bev + rng.uniform(-0.004, 0.004), y0 + bev, z_surf - 0.012)),
            bm.verts.new((groove_x + hw - bev + rng.uniform(-0.004, 0.004), y1 - bev, z_surf - 0.012)),
            bm.verts.new((groove_x - hw + bev + rng.uniform(-0.004, 0.004), y1 - bev, z_surf - 0.012)),
        ]
        bot_r = [
            bm.verts.new((groove_x - hw + bev * 1.5, y0 + bev * 1.4, z_bot)),
            bm.verts.new((groove_x + hw - bev * 1.5, y0 + bev * 1.4, z_bot)),
            bm.verts.new((groove_x + hw - bev * 1.5, y1 - bev * 1.4, z_bot)),
            bm.verts.new((groove_x - hw + bev * 1.5, y1 - bev * 1.4, z_bot)),
        ]
        for k in range(4):
            kn = (k + 1) % 4
            fw1 = bm.faces.new((top_r[k], top_r[kn], mid_r[kn], mid_r[k])); fw1.material_index = 1
            fw2 = bm.faces.new((mid_r[k], mid_r[kn], bot_r[kn], bot_r[k])); fw2.material_index = 1
        fb = bm.faces.new((bot_r[0], bot_r[1], bot_r[2], bot_r[3])); fb.material_index = 2
        prev_y = y1

    if y_max > prev_y:
        f_end_br = bm.faces.new((
            bm.verts.new((groove_x - hw, prev_y, z_surf)), bm.verts.new((groove_x + hw, prev_y, z_surf)),
            bm.verts.new((groove_x + hw, y_max,  z_surf)), bm.verts.new((groove_x - hw, y_max,  z_surf)),
        ))
        f_end_br.material_index = 0

    me = bpy.data.meshes.new(f"{name}_SlabMesh"); bm.to_mesh(me); bm.free()
    slab = bpy.data.objects.new(f"{name}_GrooveSlab", me)
    bpy.context.collection.objects.link(slab); slab.parent = root
    slab.data.materials.append(m_top_asph)
    slab.data.materials.append(m_cut_wall)
    slab.data.materials.append(m_cut_bot)

    # Progressive uncut flush cover caps that vanish slot-by-slot as the saw advances!
    span = max(1, f_end - f_start)
    for i in range(n_grooves):
        gy = y_start + i * spacing
        u = i / float(max(1, n_grooves - 1))
        f_cut = f_start + int(round(u * span))
        if f_cut <= f_start:
            continue
        bm_c = bmesh.new()
        bm_c.faces.new((
            bm_c.verts.new((groove_x - hw - 0.002, gy - hl - 0.002, z_surf + 0.001)),
            bm_c.verts.new((groove_x + hw + 0.002, gy - hl - 0.002, z_surf + 0.001)),
            bm_c.verts.new((groove_x + hw + 0.002, gy + hl + 0.002, z_surf + 0.001)),
            bm_c.verts.new((groove_x - hw - 0.002, gy + hl + 0.002, z_surf + 0.001)),
        ))
        me_c = bpy.data.meshes.new(f"{name}_CapM_{i:02d}"); bm_c.to_mesh(me_c); bm_c.free()
        cap = bpy.data.objects.new(f"{name}_Cap_{i:02d}", me_c)
        bpy.context.collection.objects.link(cap); cap.parent = root; cap.data.materials.append(m_top_asph)
        cap.hide_viewport = False; cap.hide_render = False
        cap.keyframe_insert("hide_viewport", frame=max(0, f_start))
        cap.keyframe_insert("hide_render",   frame=max(0, f_start))
        cap.hide_viewport = True; cap.hide_render = True
        cap.keyframe_insert("hide_viewport", frame=f_cut)
        cap.keyframe_insert("hide_render",   frame=f_cut)
    return root


def build_highway_world_3d(name="V13_HighwayWorld", road_len=210.0, road_w=5.8,
                           haze_col=(0.76, 0.84, 0.94), is_night=False,
                           groove_cutout_xy: tuple[float, float, float, float] | None = None) -> dict:
    """Build a complete 100% From-Scratch 3D Highway World stretching to the horizon (Images 12, 13, 14!):
    - Cracked speckled asphalt highway with white edge lines & double yellow center lines
      (supports clean `groove_cutout_xy=(x0, x1, y0, y1)` opening so real sunken 3D grooves sit flush!)
    - Steel W-beam guardrails on weathered wooden posts with mounting bolts
    - Dense 3D grass tufts along both verges + golden wheat fields extending left & right to horizon
    - Wooden utility poles with crossarms + sagging catenary power wires receding to infinity
    - Fluffy layered 3D sunlit clouds across the sky!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    # 1. Asphalt Road Surface (with optional recessed cutout opening for real 3D carved rumble grooves!)
    m_road = make_asphalt_road_mat(f"{name}_Asphalt", road_width=road_w, haze_col=haze_col, is_night=is_night)
    bm_r = bmesh.new()
    hw = road_w * 0.5
    def _quad(ax0, ax1, ay0, ay1):
        bm_r.faces.new((
            bm_r.verts.new((ax0, ay0, 0.0)), bm_r.verts.new((ax1, ay0, 0.0)),
            bm_r.verts.new((ax1, ay1, 0.0)), bm_r.verts.new((ax0, ay1, 0.0)),
        ))
    if groove_cutout_xy is not None:
        cx0, cx1, cy0, cy1 = groove_cutout_xy
        _quad(-hw, hw, -16.0, cy0)
        _quad(-hw, hw, cy1, road_len)
        _quad(-hw, cx0, cy0, cy1)
        _quad(cx1, hw, cy0, cy1)
    else:
        _quad(-hw, hw, -16.0, road_len)
    me_r = bpy.data.meshes.new(f"{name}_RoadM"); bm_r.to_mesh(me_r); bm_r.free()
    road = bpy.data.objects.new(f"{name}_Road", me_r)
    bpy.context.collection.objects.link(road); road.parent = root; road.data.materials.append(m_road)

    # 2. Lush Green Grass Shoulder Strips + Endless Golden Wheat Fields stretching to horizon!
    m_grass = make_textured_terrain_mat(f"{name}_GrassVerge", (0.14, 0.28, 0.08), (0.28, 0.46, 0.14),
                                        scale=22.0, bump_str=0.35, haze_col=haze_col, is_night=is_night)
    m_wheat = make_textured_terrain_mat(f"{name}_WheatField", (0.58, 0.42, 0.14), (0.86, 0.68, 0.26),
                                        scale=14.0, bump_str=0.30, haze_col=haze_col, is_night=is_night)

    for sgn, tag in ((-1.0, "L"), (1.0, "R")):
        # 3.6m grass shoulder right beside asphalt
        bm_v = bmesh.new()
        x0, x1 = sgn * hw, sgn * (hw + 3.6)
        verts = [bm_v.verts.new((min(x0, x1), -16.0, -0.015)), bm_v.verts.new((max(x0, x1), -16.0, -0.015)),
                 bm_v.verts.new((max(x0, x1), road_len, -0.015)), bm_v.verts.new((min(x0, x1), road_len, -0.015))]
        bm_v.faces.new(verts)
        me_v = bpy.data.meshes.new(f"{name}_Verge_{tag}"); bm_v.to_mesh(me_v); bm_v.free()
        vo = bpy.data.objects.new(f"{name}_Verge_{tag}", me_v)
        bpy.context.collection.objects.link(vo); vo.parent = root; vo.data.materials.append(m_grass)

        # Vast 140m wide golden wheat field stretching to horizon!
        bm_f = bmesh.new()
        fx0, fx1 = sgn * (hw + 3.6), sgn * 150.0
        fverts = [bm_f.verts.new((min(fx0, fx1), -16.0, -0.02)), bm_f.verts.new((max(fx0, fx1), -16.0, -0.02)),
                  bm_f.verts.new((max(fx0, fx1), road_len + 40.0, -0.02)), bm_f.verts.new((min(fx0, fx1), road_len + 40.0, -0.02))]
        bm_f.faces.new(fverts)
        me_f = bpy.data.meshes.new(f"{name}_Field_{tag}"); bm_f.to_mesh(me_f); bm_f.free()
        fo = bpy.data.objects.new(f"{name}_Field_{tag}", me_f)
        bpy.context.collection.objects.link(fo); fo.parent = root; fo.data.materials.append(m_wheat)

    # 3. Real 3D Grass Blade Clusters along both road edges (super fast merged bmesh — zero lag, huge visual richness!)
    bm_gb = bmesh.new()
    rng = random.Random(77)
    for sgn in (-1.0, 1.0):
        for i in range(420):
            gy = rng.uniform(-5.0, 48.0)
            gx = sgn * (hw + rng.uniform(0.10, 3.2))
            bh = rng.uniform(0.18, 0.42)
            bw = rng.uniform(0.022, 0.042)
            ang = rng.uniform(0, math.tau)
            lean_x = rng.uniform(-0.08, 0.08)
            lean_y = rng.uniform(-0.08, 0.08)
            dx, dy = math.cos(ang) * bw, math.sin(ang) * bw
            v0 = bm_gb.verts.new((gx - dx, gy - dy, -0.01))
            v1 = bm_gb.verts.new((gx + dx, gy + dy, -0.01))
            v2 = bm_gb.verts.new((gx + lean_x, gy + lean_y, bh))
            bm_gb.faces.new((v0, v1, v2))
    me_gb = bpy.data.meshes.new(f"{name}_GrassBladesM"); bm_gb.to_mesh(me_gb); bm_gb.free()
    gb_obj = bpy.data.objects.new(f"{name}_GrassBlades", me_gb)
    bpy.context.collection.objects.link(gb_obj); gb_obj.parent = root; gb_obj.data.materials.append(m_grass)

    # 4. Galvanized Steel W-Beam Guardrails + Timber Posts + Bolts on both shoulders!
    m_rail = make_metal_mat(f"{name}_GuardrailSteel", (0.68, 0.72, 0.75), metallic=0.82, rough=0.32)
    m_post = make_wood_mat(f"{name}_GuardrailPost")
    rail_objs = []
    # W-beam cross-section profile (5 points creating real corrugated highway rail catching crisp highlights!)
    w_prof = [(0.0, 0.56), (0.045, 0.63), (0.012, 0.71), (0.045, 0.79), (0.0, 0.86)]
    for sgn, tag in ((-1.0, "L"), (1.0, "R")):
        rx = sgn * (hw + 0.34)
        # Corrugated steel rail beam
        bm_w = bmesh.new()
        ys = [-10.0, 0.0, 8.0, 20.0, 45.0, 95.0, 175.0]
        rings = []
        for y in ys:
            ring = [bm_w.verts.new((rx - sgn * ox, y, oz)) for ox, oz in w_prof]
            rings.append(ring)
        for j in range(len(rings) - 1):
            for k in range(len(w_prof) - 1):
                bm_w.faces.new((rings[j][k], rings[j][k + 1], rings[j + 1][k + 1], rings[j + 1][k]))
        me_w = bpy.data.meshes.new(f"{name}_Rail_{tag}"); bm_w.to_mesh(me_w); bm_w.free()
        ro = bpy.data.objects.new(f"{name}_Rail_{tag}", me_w)
        bpy.context.collection.objects.link(ro); ro.parent = root
        for p in ro.data.polygons: p.use_smooth = True
        ro.data.materials.append(m_rail)
        rail_objs.append(ro)

        # Support posts every 2.8m (merged into 1 clean bmesh per side for blazing speed!)
        bm_p = bmesh.new()
        for py in [y for y in range(-8, 120, 3)]:
            bmesh.ops.create_cube(bm_p, size=1.0,
                                  matrix=Euler((0, 0, 0)).to_matrix().to_4x4())
            # Shift last 8 verts to post position
            for v in bm_p.verts[-8:]:
                v.co.x = v.co.x * 0.11 + rx + sgn * 0.08
                v.co.y = v.co.y * 0.11 + py
                v.co.z = v.co.z * 0.90 + 0.44
        me_p = bpy.data.meshes.new(f"{name}_Posts_{tag}"); bm_p.to_mesh(me_p); bm_p.free()
        po = bpy.data.objects.new(f"{name}_Posts_{tag}", me_p)
        bpy.context.collection.objects.link(po); po.parent = root; po.data.materials.append(m_post)

    # 5. Wooden Utility Poles with Crossarms & Sagging Catenary Power Lines receding to horizon (Image 13!)
    m_wire = lcel.make_hat_highlight_mat(f"{name}_Wire", (0.06, 0.06, 0.07), rough=0.5, spec_strength=0.1)
    pole_x = -(hw + 4.2)
    pole_ys = [y for y in range(-4, 156, 16)]
    bm_up = bmesh.new()
    for py in pole_ys:
        # Vertical pole
        res = bmesh.ops.create_cone(bm_up, cap_ends=True, cap_tris=False, segments=8,
                                    radius1=0.13, radius2=0.09, depth=6.2)
        for v in res["verts"]:
            v.co += Vector((pole_x, py, 3.05))
        # Horizontal crossarm
        res2 = bmesh.ops.create_cube(bm_up, size=1.0)
        for v in res2["verts"]:
            v.co.x = v.co.x * 1.85 + pole_x
            v.co.y = v.co.y * 0.10 + py
            v.co.z = v.co.z * 0.11 + 5.65
    me_up = bpy.data.meshes.new(f"{name}_UtilityPolesM"); bm_up.to_mesh(me_up); bm_up.free()
    up_o = bpy.data.objects.new(f"{name}_UtilityPoles", me_up)
    bpy.context.collection.objects.link(up_o); up_o.parent = root; up_o.data.materials.append(m_post)

    # 2 sagging power lines across all poles
    for wx_off in (-0.78, 0.78):
        cd_w = bpy.data.curves.new(f"{name}_PowerLine_{wx_off:+.1f}", 'CURVE')
        cd_w.dimensions = '3D'; cd_w.bevel_depth = 0.012; cd_w.bevel_resolution = 2
        sp = cd_w.splines.new('POLY')
        wpts = []
        for idx in range(len(pole_ys) - 1):
            y0, y1 = pole_ys[idx], pole_ys[idx + 1]
            for s in range(5):
                u = s / 5.0
                wy = y0 + (y1 - y0) * u
                sag = 0.58 * 4.0 * u * (1.0 - u)
                wpts.append((pole_x + wx_off, wy, 5.72 - sag))
        wpts.append((pole_x + wx_off, pole_ys[-1], 5.72))
        sp.points.add(len(wpts) - 1)
        for i, pt in enumerate(wpts):
            sp.points[i].co = (pt[0], pt[1], pt[2], 1.0)
        wo = bpy.data.objects.new(f"{name}_Wire_{wx_off:+.1f}", cd_w)
        bpy.context.collection.objects.link(wo); wo.parent = root; wo.data.materials.append(m_wire)

    # 6. Fluffy Layered 3D Sunlit Clouds in Sky (only in daytime/sunset!)
    if not is_night:
        m_cld = lcel.make_hat_highlight_mat(f"{name}_Cloud", (0.98, 0.98, 1.0), rough=0.95, spec_strength=0.05)
        for ci, (cx, cy, cz, cs) in enumerate(((-22, 85, 24, 5.5), (18, 95, 28, 6.2), (-6, 130, 32, 7.5), (34, 115, 22, 5.0))):
            cgrp = bpy.data.objects.new(f"{name}_Cloud_{ci}", None)
            bpy.context.collection.objects.link(cgrp); cgrp.parent = root; cgrp.location = (cx, cy, cz)
            for ox, oz, rr in ((-1.1, -0.1, 0.8), (-0.4, 0.35, 1.05), (0.4, 0.25, 0.95), (1.15, -0.15, 0.72)):
                bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=rr * cs,
                                                     location=(ox * cs, 0.0, oz * cs))
                puff = bpy.context.active_object; puff.parent = cgrp; puff.scale = (1.15, 0.65, 0.62)
                for p in puff.data.polygons: p.use_smooth = True
                puff.visible_shadow = False
                puff.data.materials.append(m_cld)

    return {"root": root, "road": road, "rails": rail_objs, "poles": up_o, "grass": gb_obj}


# ==================== 5. ARTICULATED 3D SEDAN CAR & 3D MUSICAL NOTES FX ====================

def build_car_3d(name="V13_Car", loc=(0, 0, 0), rot_z_deg=0.0,
                 body_col=(0.16, 0.42, 0.78), light_state=None,
                 with_headlights=False) -> dict:
    """Multi-part Articulated 3D Car built 100% from scratch (Image 12 `CARS` spec!):
    - Local +Y = forward driving direction, Z = 0 = road contact plane!
    - Sculpted bevelled metallic lower chassis, sloped upper cabin greenhouse, glossy dark-tinted windows,
      chrome bumpers, front grille, side mirrors, glass headlights & red taillights, interior seats
    - 4 independently rotatable 3D wheels (rubber tires + silver alloy rims + spokes) -> ZERO tire sliding!
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)
    root.rotation_euler = Euler((0.0, 0.0, math.radians(rot_z_deg)), 'XYZ')

    body_piv = bpy.data.objects.new(f"{name}_BodyPiv", None)
    bpy.context.collection.objects.link(body_piv); body_piv.parent = root

    m_body  = lcel.make_hat_highlight_mat(f"{name}_Paint", body_col, state=light_state, rough=0.18, spec_strength=0.72)
    m_glass = lcel.make_hat_highlight_mat(f"{name}_Glass", (0.14, 0.22, 0.32), state=light_state, rough=0.08, spec_strength=0.85)
    m_chr   = make_metal_mat(f"{name}_Chrome", (0.82, 0.85, 0.88), metallic=0.92, rough=0.16)
    m_tire  = lcel.make_hat_highlight_mat(f"{name}_Tire",  (0.06, 0.06, 0.07), state=light_state, rough=0.72, spec_strength=0.14)
    m_hl    = make_metal_mat(f"{name}_Headlight", (1.0, 0.96, 0.84), metallic=0.15, rough=0.10)
    m_tl    = lcel.make_hat_highlight_mat(f"{name}_Taillight", (0.90, 0.10, 0.08), state=light_state, rough=0.18, spec_strength=0.65)
    m_dark  = lcel.make_hat_highlight_mat(f"{name}_Grille", (0.08, 0.09, 0.11), state=light_state, rough=0.45, spec_strength=0.25)

    def _box(bname, bloc, bsc, mat, bw=0.04, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=bloc, rotation=rot)
        o = bpy.context.active_object; o.name = bname; o.parent = body_piv
        o.scale = bsc
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bv = o.modifiers.new("Bevel", 'BEVEL'); bv.width = bw; bv.segments = 2
        for p in o.data.polygons: p.use_smooth = True
        o.data.materials.append(mat)
        return o

    # Lower body + tapered hood/trunk + cabin greenhouse
    _box(f"{name}_LowerBody", (0.0,  0.00, 0.62), (1.76, 3.85, 0.62), m_body, bw=0.09)
    _box(f"{name}_Cabin",     (0.0, -0.18, 1.14), (1.52, 1.95, 0.56), m_body, bw=0.08)
    # Tinted front windshield, rear window & side window bands
    _box(f"{name}_Windshield",(0.0,  0.72, 1.14), (1.38, 0.14, 0.44), m_glass, bw=0.02, rot=(math.radians(-24), 0, 0))
    _box(f"{name}_RearGlass", (0.0, -1.08, 1.14), (1.36, 0.14, 0.42), m_glass, bw=0.02, rot=(math.radians(22), 0, 0))
    _box(f"{name}_SideGlass", (0.0, -0.18, 1.15), (1.55, 1.56, 0.38), m_glass, bw=0.02)
    # Bumpers, front grille, side mirrors, headlights (+Y) & taillights (-Y)
    _box(f"{name}_BumpF",  (0.0,  1.95, 0.38), (1.80, 0.16, 0.16), m_chr,  bw=0.03)
    _box(f"{name}_BumpR",  (0.0, -1.95, 0.38), (1.80, 0.16, 0.16), m_chr,  bw=0.03)
    _box(f"{name}_Grille", (0.0,  1.93, 0.62), (0.86, 0.06, 0.24), m_dark, bw=0.015)
    for sx in (-1.0, 1.0):
        _box(f"{name}_Mirror_{sx:+.0f}", (sx * 0.94, 0.52, 0.96), (0.18, 0.12, 0.10), m_body, bw=0.02)
        _box(f"{name}_HL_{sx:+.0f}",     (sx * 0.64, 1.93, 0.64), (0.28, 0.08, 0.16), m_hl,   bw=0.02)
        _box(f"{name}_TL_{sx:+.0f}",     (sx * 0.64,-1.93, 0.66), (0.30, 0.08, 0.15), m_tl,   bw=0.02)

    # 4 Independently Spinning 3D Wheels (`wheel_r = 0.33m`, flush at Z = 0.0!)
    wheel_r = 0.33
    wheels = []
    for wname, wx, wy in (("FL", -0.84, 1.22), ("FR", 0.84, 1.22), ("RL", -0.84, -1.18), ("RR", 0.84, -1.18)):
        wp = bpy.data.objects.new(f"{name}_Wheel_{wname}", None)
        bpy.context.collection.objects.link(wp); wp.parent = root
        wp.location = (wx, wy, wheel_r)
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=wheel_r, depth=0.24, location=(0, 0, 0),
                                            rotation=(0, math.radians(90), 0))
        tire = bpy.context.active_object; tire.parent = wp
        bv = tire.modifiers.new("Bevel", 'BEVEL'); bv.width = 0.04; bv.segments = 2
        for p in tire.data.polygons: p.use_smooth = True
        tire.data.materials.append(m_tire)

        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=wheel_r * 0.58, depth=0.255, location=(0, 0, 0),
                                            rotation=(0, math.radians(90), 0))
        rim = bpy.context.active_object; rim.parent = wp; rim.data.materials.append(m_chr)
        # 2 cross spokes so wheel rotation reads visibly crisp!
        for ang_d in (0, 90):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0), rotation=(math.radians(ang_d), 0, 0))
            sp = bpy.context.active_object; sp.parent = wp; sp.scale = (0.27, 0.045, wheel_r * 1.05)
            sp.data.materials.append(m_dark)
        wheels.append(wp)

    if with_headlights:
        lcel.add_vehicle_headlights(f"{name}_HLBeam", body_piv,
                                    left_local=(-0.64, 1.96, 0.64), right_local=(0.64, 1.96, 0.64),
                                    energy=4500.0, spot_deg=46.0)

    return {"root": root, "body": body_piv, "wheels": wheels, "wheel_r": wheel_r}


def build_musical_notes_burst(name="V13_MusicNotes", origin_fn=None, f_start=0, f_end=90,
                              n_notes=10, seed=99) -> bpy.types.Object:
    """Colorful 3D cartoon musical notes (`♪`) floating up from the singing rumble strip grooves
    as the car rolls across them — pure diegetic cartoon payoff (ZERO text cards!)."""
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    palette = [
        (1.00, 0.80, 0.14),  # Ricks Gold
        (0.24, 0.78, 1.00),  # Sky Cyan
        (1.00, 0.36, 0.56),  # Coral Pink
        (0.32, 0.94, 0.52),  # Mint Green
    ]
    mats = []
    for ci, rgb in enumerate(palette):
        m = bpy.data.materials.new(f"{name}_NoteM_{ci}")
        m.use_nodes = True
        nt = m.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*rgb, 1.0)
        em.inputs["Strength"].default_value = 1.45
        nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
        mats.append(m)

    import v6_core as v6
    span = max(1, f_end - f_start)
    for i in range(n_notes):
        npiv = bpy.data.objects.new(f"{name}_N_{i:02d}", None)
        bpy.context.collection.objects.link(npiv); npiv.parent = root
        mat = mats[i % len(mats)]

        # Bold readable 3D cartoon eighth note (`♪`, 2x hero visibility!)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=8, radius=0.145, location=(0, 0, 0))
        nh = bpy.context.active_object; nh.parent = npiv; nh.scale = (1.34, 0.45, 0.96)
        nh.rotation_euler = (0, math.radians(18), 0); nh.visible_shadow = False
        nh.data.materials.append(mat); v6.add_solidify_ink(nh, thickness=0.018)
        # Stem
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.032, depth=0.56, location=(0.155, 0, 0.27))
        st = bpy.context.active_object; st.parent = npiv; st.visible_shadow = False
        st.data.materials.append(mat); v6.add_solidify_ink(st, thickness=0.012)
        # Flag curved sweep
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.27, 0, 0.47), rotation=(0, math.radians(28), 0))
        fl = bpy.context.active_object; fl.parent = npiv; fl.scale = (0.26, 0.055, 0.115); fl.visible_shadow = False
        fl.data.materials.append(mat); v6.add_solidify_ink(fl, thickness=0.012)

        f_spawn = f_start + int(round((i / float(max(1, n_notes))) * (span * 0.72)))
        life = 46
        ox_drift = rng.uniform(0.15, 1.35)
        oy_drift = rng.uniform(-0.25, 0.45)
        h_rise   = rng.uniform(1.35, 2.25)
        wob_ph   = rng.uniform(0.0, math.tau)
        spawn_pos = Vector(origin_fn(f_spawn)) if callable(origin_fn) else Vector((0, 0, 0.45))

        for f in range(f_start, f_end + 1):
            df = f - f_spawn
            if df < 0 or df > life:
                npiv.scale = (0.001, 0.001, 0.001)
                npiv.location = spawn_pos
            else:
                u = df / float(life)
                pop = min(1.0, df / 5.0) * (1.0 - max(0.0, (u - 0.75) / 0.25))
                sc = max(0.001, pop * (0.95 + 0.14 * math.sin(df * 0.50)))
                npiv.scale = (sc, sc, sc)
                npiv.location = spawn_pos + Vector((
                    ox_drift * u + 0.16 * math.sin(df * 0.26 + wob_ph),
                    oy_drift * u,
                    0.35 + h_rise * (1.0 - (1.0 - u) ** 2),
                ))
                npiv.rotation_euler = Euler((0.0, math.radians(14 * math.sin(df * 0.3 + wob_ph)), math.radians(18 * math.sin(df * 0.15))), 'XYZ')
            npiv.keyframe_insert("location", frame=f)
            npiv.keyframe_insert("rotation_euler", frame=f)
            npiv.keyframe_insert("scale", frame=f)
    return root

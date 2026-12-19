"""PVM Studio Engine V13.1 — Bespoke Story-Adaptive 3D World for 'Anh hùng Tô Vĩnh Diện — Đêm Dốc Chuối'.

Built 100% from scratch in code (multi-part articulated `bmesh` geometry + World `Position` shaders +
true 360° wrapped cylindrical Vietnamese soldier uniforms + `PropGripSocket` + World-Reactive Story FX):
  1. `SLOPE_DEG = 15.0°` Dốc Chuối Highland Mud Road (`road_z(y) = y * tan(15°)`):
     - Wet Northwest red-brown laterite earth (World `Position` shader -> ZERO cutout seams!)
     - Left craggy stratified rocky mountain cliff (`vách núi`) with moss ledges & protruding wedge buttress
     - Right misty abyss (`vực sâu`), wild banana palms (`chuối rừng`), bamboo groves & layered moonlit mountains
     - Corduroy timber logs, uphill capstan stake, AND the HERO flaring-root tree stump (`gốc cây`)!
  2. Articulated Soviet 37mm 61-K (M1939) AA Cannon `#510681` (built part-by-part from scratch):
     - Long slender 37mm AA barrel (`2.45m`) + conical flash hider + recoil recuperator + top clip feed + handwheels
     - Curved olive armored gun shield with TWO REAL CUT-THROUGH gunner sight openings + stenciled `510681`
     - Heavy twin stabilizer trails (`càng trong` & `càng ngoài`) with ground spades + `PropGripSocket`s
     - Large treaded artillery wheels (`R = 0.54m`) spinning mathematically `-dist / R` (ZERO wheel slide!)
  3. True 360° Cylindrical Vietnamese Soldier Uniforms (`1024x512` Áo Trần Thủ front + Ba lô con cóc back!)
  4. World-Reactive Story FX:
     - Vibrating braided hemp winch rope snapping cleanly at `f_snap` into two whipping recoiling halves + fiber burst!
     - Progressive recessed wet mud wheel ruts revealed behind the sliding 61-K wheels!
     - Detailed glowing wartime Storm Oil Lantern (`đèn bão`) with warm amber flickering `PointLight`!
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

try:
    import bpy
    import bmesh
    from mathutils import Vector, Euler
except ImportError:
    bpy = None
    bmesh = None
    Vector = None
    Euler = None

CODE_DIR = Path(__file__).resolve().parent.parent
MOVIE_DIR = CODE_DIR / "v6_full_movie"
for _p in (str(CODE_DIR), str(MOVIE_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

if bpy is not None:
    import v6_core as v6
    from pvm_engine import light_cel as lcel
    from pvm_engine import scratch_world as sw
    from pvm_engine.world_kit import register_prop_grips

# ==================== SHARED DỐC CHUỐI GEOMETRY CONSTANTS ====================

SLOPE_DEG = 15.0
SLOPE_RAD = math.radians(SLOPE_DEG)
SLOPE_TAN = math.tan(SLOPE_RAD)
ROAD_W = 4.6
WHEEL_R = 0.54
WHEEL_TRACK_HALF = 0.82

# Hero anchor coordinates (identical across Beat 1, 2, 3 for seamless cross-dissolves!)
CAPSTAN_XY = (0.0, 6.40)
STUMP_XY = (1.58, -1.05)


def road_z(y: float) -> float:
    """Exact inclined elevation of the 15° Dốc Chuối mud road at longitudinal coordinate `y` (+Y = uphill)."""
    return float(y) * SLOPE_TAN


def road_pt(x: float, y: float, dz: float = 0.0) -> Vector:
    return Vector((float(x), float(y), road_z(y) + float(dz)))


# ==================== 1. TRUE 360° CYLINDRICAL VIETNAMESE SOLDIER UNIFORMS ====================

def generate_vn_soldier_360_png(variant: str, out_path: str | Path) -> Path:
    """Generate crisp `1024x512` true 360° cylindrical wrapped Vietnamese soldier uniform texture:
      - `u = 0.50` (`x = 512`): FRONT (`-Y`) — quilted Áo Trần Thủ, chest pockets, leather belt & brass buckle!
      - `u = 0.25 / 0.75` (`x = 256 / 768`): SIDES — wrapped seams, belt & hip canteen pouch!
      - `u = 0.00 / 1.00` (`x = 0 / 1024`): BACK (`+Y`) — clean quilted back + Ba lô con cóc & shoulder straps!
    """
    out_p = Path(out_path)
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        if out_p.is_file() and out_p.stat().st_size > 1000:
            return out_p
        raise

    W, H = 1024, 512
    ink = (22, 20, 18, 255)
    is_dien = (variant == "dien")

    # Olive-drab quilted Áo Trần Thủ base palette (Tô Vĩnh Diện slightly richer squad-leader olive + warm scarf!)
    base_col = (84, 102, 56, 255) if is_dien else (96, 110, 66, 255)
    shade_col = (64, 78, 42, 255) if is_dien else (74, 86, 50, 255)
    hi_col = (106, 126, 72, 255) if is_dien else (116, 132, 80, 255)
    belt_col = (72, 46, 26, 255) if is_dien else (64, 56, 36, 255)
    strap_col = (88, 60, 34, 255) if is_dien else (78, 70, 44, 255)
    pack_col = (68, 80, 46, 255) if is_dien else (82, 92, 56, 255)
    roll_col = (126, 118, 92, 255)

    img = Image.new("RGBA", (W, H), base_col)
    dr = ImageDraw.Draw(img)

    # 1. Quilted Áo Trần Thủ vertical padded channels across full 360° circumference
    step_x = 48
    for x in range(0, W, step_x):
        dr.rectangle([x, 0, x + 12, H], fill=hi_col)
        dr.rectangle([x + step_x - 10, 0, x + step_x, H], fill=shade_col)
        dr.line([(x, 0), (x, H)], fill=(42, 50, 28, 255), width=3)

    # Subtle quilted horizontal/diamond baffle stitching
    for y in (92, 186, 276, 412):
        dr.line([(0, y), (W, y)], fill=(46, 54, 30, 255), width=2)

    # Subtle lower hem shading
    dr.rectangle([0, 456, W, H], fill=shade_col)
    dr.line([(0, 456), (W, 456)], fill=ink, width=4)

    # 2. FRONT (`x = 290..734`, centered at `x = 512`)
    # Center button placket
    dr.rectangle([498, 55, 526, 456], fill=shade_col, outline=ink, width=4)
    for by in (110, 178, 246, 396):
        dr.ellipse([506, by - 7, 518, by + 7], fill=(52, 42, 28, 255), outline=ink, width=2)

    # Collar / warm winter highland scarf (Đêm 28 Tết lạnh buốt!)
    if is_dien:
        dr.polygon([(405, 0), (619, 0), (586, 78), (512, 96), (438, 78)], fill=(112, 98, 72, 255), outline=ink)
        dr.line([(405, 0), (438, 78), (512, 96), (586, 78), (619, 0)], fill=ink, width=5)
        dr.line([(455, 34), (568, 34)], fill=(84, 72, 52, 255), width=3)
    else:
        dr.polygon([(430, 0), (594, 0), (562, 66), (512, 82), (462, 66)], fill=shade_col, outline=ink)
        dr.line([(430, 0), (462, 66), (512, 82), (562, 66), (594, 0)], fill=ink, width=5)

    # Two front buttoned chest pockets (ONLY on front `x=365..475` and `x=549..659`)
    for px0, px1 in ((362, 474), (550, 662)):
        dr.rectangle([px0, 128, px1, 242], fill=hi_col, outline=ink, width=5)
        dr.polygon([(px0, 128), (px1, 128), (px1, 160), ((px0 + px1) // 2, 176), (px0, 160)],
                   fill=base_col, outline=ink)
        dr.line([(px0, 128), (px1, 128), (px1, 160), ((px0 + px1) // 2, 176), (px0, 160), (px0, 128)],
                fill=ink, width=4)
        bx = (px0 + px1) // 2
        dr.ellipse([bx - 6, 152, bx + 6, 164], fill=(58, 46, 26, 255), outline=ink, width=2)

    # Diagonal leather Sam-Browne / canteen strap across front (`x=360, y=0 -> x=685, y=330`)
    dr.polygon([(348, 0), (386, 0), (692, 318), (654, 318)], fill=strap_col, outline=ink)
    dr.line([(348, 0), (654, 318)], fill=ink, width=4)
    dr.line([(386, 0), (692, 318)], fill=ink, width=4)

    # 3. Full 360° Waist Belt + Brass Star Buckle on front + Hip Canteen Pouch on left side (`x=230..290`)
    dr.rectangle([0, 312, W, 366], fill=belt_col)
    dr.line([(0, 312), (W, 312)], fill=ink, width=5)
    dr.line([(0, 366), (W, 366)], fill=ink, width=5)

    # Front brass buckle (strictly at `x=482..542`)
    dr.rectangle([482, 304, 542, 374], fill=(214, 174, 54, 255), outline=ink, width=5)
    dr.rectangle([498, 320, 526, 358], fill=belt_col, outline=ink, width=4)

    # Side ammo pouch & canteen strap at `x = 225..295` and `x = 735..805`
    for hx0 in (226, 742):
        dr.rectangle([hx0, 304, hx0 + 58, 386], fill=(82, 74, 48, 255), outline=ink, width=5)
        dr.line([(hx0, 336), (hx0 + 58, 336)], fill=ink, width=4)

    # 4. BACK (`u = 0.0 / 1.0`, wraps cleanly across `x = 0` and `x = 1024`!)
    # Twin shoulder straps wrapping over back shoulders (`x = 115..148` and `x = 876..909`)
    for sx0, sx1 in ((108, 142), (882, 916)):
        dr.rectangle([sx0, 0, sx1, 312], fill=strap_col, outline=ink, width=4)

    # Wartime canvas Backpack (`Ba lô con cóc`) + rolled blanket on top, split symmetrically across seam `x=0 / x=1024`!
    for bx0, bx1 in ((0, 126), (W - 126, W)):
        # Rolled blanket/canvas bedroll on top of pack
        dr.rectangle([bx0, 44, bx1, 102], fill=roll_col, outline=ink, width=5)
        # Main ba lô body
        dr.rectangle([bx0, 102, bx1, 316], fill=pack_col, outline=ink, width=5)
        # Top rain flap of ba lô
        dr.rectangle([bx0, 102, bx1, 178], fill=(80, 94, 54, 255), outline=ink, width=4)
        # Vertical cinch strap
        cx = 64 if bx0 == 0 else (W - 64)
        dr.rectangle([cx - 12, 44, cx + 12, 312], fill=strap_col, outline=ink, width=3)
        dr.rectangle([cx - 14, 170, cx + 14, 194], fill=(190, 158, 56, 255), outline=ink, width=3)

    # Subtle lower comic cloth fold lines (front & sides)
    for fx, fy in ((412, 405), (610, 412), (318, 252), (710, 260)):
        dr.arc([fx - 26, fy - 12, fx + 26, fy + 12], start=190, end=350, fill=ink, width=3)

    out_p = Path(out_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(out_p))
    return out_p


def generate_61k_shield_png(out_path: str | Path) -> Path:
    """High-res olive-drab riveted Soviet steel gun-shield texture with authentic diegetic white stencil `510681`."""
    out_p = Path(out_path)
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        if out_p.is_file() and out_p.stat().st_size > 1000:
            return out_p
        raise

    W, H = 1024, 768
    img = Image.new("RGBA", (W, H), (62, 76, 44, 255))
    dr = ImageDraw.Draw(img)
    rng = random.Random(510681)

    # Brushed weathered steel streaks & mud splatter near bottom edge
    for _ in range(360):
        x0 = rng.randint(0, W - 40)
        y0 = rng.randint(0, H - 10)
        w0 = rng.randint(18, 95)
        col = (72, 88, 52, 90) if rng.random() > 0.45 else (46, 56, 32, 100)
        dr.line([(x0, y0), (x0 + w0, y0 + rng.randint(-3, 3))], fill=col, width=rng.randint(1, 3))

    # Lower wet highland mud splatter
    for _ in range(190):
        mx = rng.randint(0, W)
        my = rng.randint(int(H * 0.62), H)
        mr = rng.randint(4, 22)
        dr.ellipse([mx - mr, my - mr // 2, mx + mr, my + mr // 2], fill=(56, 38, 24, 150))

    # Armored border seam & perimeter bolts/rivets
    dr.rectangle([16, 16, W - 16, H - 16], outline=(30, 36, 20, 255), width=8)
    for rx in range(52, W - 40, 74):
        for ry in (36, H - 36):
            dr.ellipse([rx - 8, ry - 8, rx + 8, ry + 8], fill=(42, 52, 30, 255), outline=(22, 26, 16, 255), width=3)
    for ry in range(100, H - 80, 82):
        for rx in (36, W - 36):
            dr.ellipse([rx - 8, ry - 8, rx + 8, ry + 8], fill=(42, 52, 30, 255), outline=(22, 26, 16, 255), width=3)

    # Diegetic white military stencil `510681` painted clearly on right lower armor plate (`u=0.69..0.95, v=0.35..0.52`),
    # completely unobstructed by center breech/pedestal or right brass handwheel!
    font = None
    for fpath in (
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\seguisb.ttf",
        r"C:\Windows\Fonts\consolab.ttf",
    ):
        if Path(fpath).is_file():
            try:
                font = ImageFont.truetype(fpath, 76)
                break
            except Exception:
                pass
    if font is None:
        font = ImageFont.load_default()

    txt = "510681"
    bb = dr.textbbox((0, 0), txt, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx, ty = int(W * 0.70), int(H * 0.43)
    # Subtle faded dark backing + crisp off-white military stencil paint
    dr.text((tx + 3, ty + 3), txt, fill=(26, 32, 18, 210), font=font)
    dr.text((tx, ty), txt, fill=(238, 232, 208, 240), font=font)

    # Tiny authentic paint-chip scratches across stencil
    for _ in range(28):
        sx = rng.randint(tx, tx + tw)
        sy = rng.randint(ty, ty + th)
        dr.line([(sx, sy), (sx + rng.randint(4, 14), sy + rng.randint(-3, 3))], fill=(62, 76, 44, 180), width=2)

    out_p = Path(out_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(out_p))
    return out_p


# ==================== 2. BESPOKE PROCEDURAL MATERIALS (WORLD POSITION SEAMLESS!) ====================

def make_wet_mud_road_mat(name="DBP_WetMudRoad", haze_col=(0.08, 0.13, 0.22)):
    """Wet Dien Bien Phu laterite highland mud road using WORLD `Position` coordinates
    (guarantees 0% visible seams where recessed mud wheel ruts meet the road surface!)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    n_mud = nt.nodes.new("ShaderNodeTexNoise")
    n_mud.inputs["Scale"].default_value = 3.2
    n_mud.inputs["Detail"].default_value = 7.0
    n_mud.inputs["Roughness"].default_value = 0.68
    nt.links.new(geom.outputs["Position"], n_mud.inputs["Vector"])

    n_peb = nt.nodes.new("ShaderNodeTexNoise")
    n_peb.inputs["Scale"].default_value = 26.0
    n_peb.inputs["Detail"].default_value = 6.0
    n_peb.inputs["Roughness"].default_value = 0.72
    nt.links.new(geom.outputs["Position"], n_peb.inputs["Vector"])

    n_wet = nt.nodes.new("ShaderNodeTexNoise")
    n_wet.inputs["Scale"].default_value = 1.4
    n_wet.inputs["Detail"].default_value = 4.0
    nt.links.new(geom.outputs["Position"], n_wet.inputs["Vector"])

    # Warm red-brown Northwest laterite highland earth + damp dark mud patches
    mix_c = nt.nodes.new("ShaderNodeMix"); mix_c.data_type = 'RGBA'
    mix_c.inputs["A"].default_value = (0.11, 0.068, 0.042, 1.0)
    mix_c.inputs["B"].default_value = (0.24, 0.145, 0.086, 1.0)
    nt.links.new(n_mud.outputs["Fac"], mix_c.inputs["Factor"])

    # Pebble highlights mixed cleanly
    mix_p = nt.nodes.new("ShaderNodeMix"); mix_p.data_type = 'RGBA'
    mix_p.inputs["B"].default_value = (0.30, 0.21, 0.14, 1.0)
    p_mr = nt.nodes.new("ShaderNodeMapRange")
    p_mr.inputs["From Min"].default_value = 0.58; p_mr.inputs["From Max"].default_value = 0.78; p_mr.clamp = True
    nt.links.new(n_peb.outputs["Fac"], p_mr.inputs["Value"])
    nt.links.new(p_mr.outputs["Result"], mix_p.inputs["Factor"])
    nt.links.new(mix_c.outputs["Result"], mix_p.inputs["A"])

    # Wet sheen roughness variation (0.34 in damp puddles/ruts -> 0.86 on packed clay)
    r_mr = nt.nodes.new("ShaderNodeMapRange")
    r_mr.inputs["From Min"].default_value = 0.35; r_mr.inputs["From Max"].default_value = 0.70
    r_mr.inputs["To Min"].default_value = 0.34; r_mr.inputs["To Max"].default_value = 0.86; r_mr.clamp = True
    nt.links.new(n_wet.outputs["Fac"], r_mr.inputs["Value"])

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mix_p.outputs["Result"], bsdf.inputs["Base Color"])
    nt.links.new(r_mr.outputs["Result"], bsdf.inputs["Roughness"])
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.42

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.38
    bmp.inputs["Distance"].default_value = 0.025
    nt.links.new(n_peb.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    # Soft midnight mountain mist haze toward distant horizon
    cam_d = nt.nodes.new("ShaderNodeCameraData")
    h_mr = nt.nodes.new("ShaderNodeMapRange")
    h_mr.inputs["From Min"].default_value = 14.0; h_mr.inputs["From Max"].default_value = 72.0
    h_mr.inputs["To Min"].default_value = 0.0; h_mr.inputs["To Max"].default_value = 0.76; h_mr.clamp = True
    nt.links.new(cam_d.outputs["View Z Depth"], h_mr.inputs["Value"])
    h_em = nt.nodes.new("ShaderNodeEmission")
    h_em.inputs["Color"].default_value = (*haze_col, 1.0)
    h_em.inputs["Strength"].default_value = 0.24
    mx_h = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(h_mr.outputs["Result"], mx_h.inputs["Fac"])
    nt.links.new(bsdf.outputs["BSDF"], mx_h.inputs[1])
    nt.links.new(h_em.outputs["Emission"], mx_h.inputs[2])
    nt.links.new(mx_h.outputs["Shader"], out.inputs["Surface"])
    return m


def make_cliff_rock_mat(name="DBP_CliffRock", haze_col=(0.08, 0.13, 0.22)):
    """Stratified craggy Northwest mountain limestone/slate cliff with damp moss patches on upward ledges."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    geom = nt.nodes.new("ShaderNodeNewGeometry")
    sep_n = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geom.outputs["Normal"], sep_n.inputs["Vector"])

    n_rock = nt.nodes.new("ShaderNodeTexNoise")
    n_rock.inputs["Scale"].default_value = 2.4; n_rock.inputs["Detail"].default_value = 8.0
    n_rock.inputs["Roughness"].default_value = 0.74
    nt.links.new(geom.outputs["Position"], n_rock.inputs["Vector"])

    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = 'DISTANCE_TO_EDGE'
    vor.inputs["Scale"].default_value = 1.8
    nt.links.new(geom.outputs["Position"], vor.inputs["Vector"])

    mix_r = nt.nodes.new("ShaderNodeMix"); mix_r.data_type = 'RGBA'
    mix_r.inputs["A"].default_value = (0.10, 0.11, 0.125, 1.0)
    mix_r.inputs["B"].default_value = (0.22, 0.21, 0.195, 1.0)
    nt.links.new(n_rock.outputs["Fac"], mix_r.inputs["Factor"])

    # Upward-facing moss ledges (`Normal.Z > 0.55`)
    moss_mr = nt.nodes.new("ShaderNodeMapRange")
    moss_mr.inputs["From Min"].default_value = 0.50; moss_mr.inputs["From Max"].default_value = 0.80; moss_mr.clamp = True
    nt.links.new(sep_n.outputs["Z"], moss_mr.inputs["Value"])
    mix_m = nt.nodes.new("ShaderNodeMix"); mix_m.data_type = 'RGBA'
    nt.links.new(moss_mr.outputs["Result"], mix_m.inputs["Factor"])
    nt.links.new(mix_r.outputs["Result"], mix_m.inputs["A"])
    mix_m.inputs["B"].default_value = (0.10, 0.18, 0.08, 1.0)

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mix_m.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.82
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.25

    b_mul = nt.nodes.new("ShaderNodeMath"); b_mul.operation = 'MULTIPLY'
    nt.links.new(n_rock.outputs["Fac"], b_mul.inputs[0]); nt.links.new(vor.outputs["Distance"], b_mul.inputs[1])
    bmp = nt.nodes.new("ShaderNodeBump"); bmp.inputs["Strength"].default_value = 0.55; bmp.inputs["Distance"].default_value = 0.05
    nt.links.new(b_mul.outputs["Value"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    cam_d = nt.nodes.new("ShaderNodeCameraData")
    h_mr = nt.nodes.new("ShaderNodeMapRange")
    h_mr.inputs["From Min"].default_value = 16.0; h_mr.inputs["From Max"].default_value = 78.0
    h_mr.inputs["To Min"].default_value = 0.0; h_mr.inputs["To Max"].default_value = 0.78; h_mr.clamp = True
    nt.links.new(cam_d.outputs["View Z Depth"], h_mr.inputs["Value"])
    h_em = nt.nodes.new("ShaderNodeEmission")
    h_em.inputs["Color"].default_value = (*haze_col, 1.0); h_em.inputs["Strength"].default_value = 0.24
    mx_h = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(h_mr.outputs["Result"], mx_h.inputs["Fac"])
    nt.links.new(bsdf.outputs["BSDF"], mx_h.inputs[1]); nt.links.new(h_em.outputs["Emission"], mx_h.inputs[2])
    nt.links.new(mx_h.outputs["Shader"], out.inputs["Surface"])
    return m


def make_shield_stencil_mat(name: str, png_path: str | Path):
    """Olive Soviet armored steel shader mapped with the diegetic `510681` stenciled PNG."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(str(png_path), check_existing=True)
    img.reload()
    tex.image = img
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Metallic"].default_value = 0.45
    bsdf.inputs["Roughness"].default_value = 0.44
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return m


def make_mist_sheet_mat(name="DBP_ValleyMist", col_rgb=(0.30, 0.40, 0.58), opacity=0.22):
    """Fast translucent highland valley mist (Transparent + Diffuse/Emission, ZERO volumetric noise!)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 2.6; n.inputs["Detail"].default_value = 3.5
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.38; mr.inputs["From Max"].default_value = 0.78
    mr.inputs["To Min"].default_value = 0.0; mr.inputs["To Max"].default_value = float(opacity); mr.clamp = True
    nt.links.new(n.outputs["Fac"], mr.inputs["Value"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*col_rgb, 1.0); em.inputs["Strength"].default_value = 0.55
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mx.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mx.inputs[1]); nt.links.new(em.outputs["Emission"], mx.inputs[2])
    nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])
    return m


# ==================== 3. DỐC CHUỐI 3D WORLD FROM SCRATCH ====================

def _build_wild_banana_palm(name: str, loc, parent, mat_stem, mat_leaf, scale=1.0, seed=1):
    """Sculpted Northwest wild banana plant (`cây chuối rừng`) giving Dốc Chuối its unmistakable silhouette!"""
    rng = random.Random(seed)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root); root.parent = parent
    root.location = Vector(loc)
    root.scale = (scale, scale, scale)

    # Slightly curving fibrous pseudostem
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.11, depth=1.85, location=(0, 0, 0.90))
    st = bpy.context.active_object; st.name = f"{name}_Stem"; st.parent = root
    st.rotation_euler = Euler((rng.uniform(-0.08, 0.08), rng.uniform(0.05, 0.16), 0), 'XYZ')
    for p in st.data.polygons: p.use_smooth = True
    st.data.materials.append(mat_stem)

    # 6 broad arching tropical banana fronds radiating from crown
    n_fronds = 6
    for i in range(n_fronds):
        ang = (i / float(n_fronds)) * math.tau + rng.uniform(-0.22, 0.22)
        pitch = rng.uniform(0.42, 0.95)
        bm = bmesh.new()
        seg = 7
        flen = rng.uniform(1.55, 2.25)
        fw = rng.uniform(0.28, 0.38)
        rows = []
        for s in range(seg + 1):
            u = s / float(seg)
            yy = u * flen
            zz = math.sin(u * math.pi * 0.72) * 0.36 - (u ** 2.2) * 0.62
            w_u = fw * math.sin(max(0.08, u) * math.pi * 0.92)
            v0 = bm.verts.new((-w_u, yy, zz - 0.03))
            v1 = bm.verts.new((0.0, yy, zz + 0.02))
            v2 = bm.verts.new((w_u, yy, zz - 0.03))
            rows.append((v0, v1, v2))
        for s in range(seg):
            a, b = rows[s], rows[s + 1]
            bm.faces.new((a[0], a[1], b[1], b[0]))
            bm.faces.new((a[1], a[2], b[2], b[1]))
        me = bpy.data.meshes.new(f"{name}_LeafM_{i}"); bm.to_mesh(me); bm.free()
        lf = bpy.data.objects.new(f"{name}_Leaf_{i}", me)
        bpy.context.collection.objects.link(lf); lf.parent = root
        lf.location = (0.0, 0.0, 1.72)
        lf.rotation_euler = Euler((pitch - 0.45, 0.0, ang), 'XYZ')
        for p in lf.data.polygons: p.use_smooth = True
        lf.data.materials.append(mat_leaf)
    return root


def _build_hero_tree_stump(name: str, loc, parent, mat_bark, mat_cut):
    """HERO flaring-root hardwood tree stump (`gốc cây`) firmly rooted at outer roadside for Tô Vĩnh Diện's boot brace!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root); root.parent = parent
    root.location = Vector(loc)

    # Flared gnarled stump trunk via bmesh rings (wider flare at base, beveled rough top)
    bm = bmesh.new()
    n_seg = 16
    z_rings = [(-0.22, 0.40), (0.02, 0.33), (0.22, 0.27), (0.44, 0.25)]
    rings = []
    for ri, (zz, rr) in enumerate(z_rings):
        ring = []
        for si in range(n_seg):
            a = (si / float(n_seg)) * math.tau
            flute = 1.0 + (0.18 if ri <= 1 else 0.06) * math.cos(a * 5.0 + 0.4)
            rx = rr * flute * math.cos(a)
            ry = rr * flute * math.sin(a)
            # Slight authentic chop slope on top face
            zt = zz + (0.04 * math.cos(a) if ri == len(z_rings) - 1 else 0.0)
            ring.append(bm.verts.new((rx, ry, zt)))
        rings.append(ring)
    for ri in range(len(rings) - 1):
        for si in range(n_seg):
            sn = (si + 1) % n_seg
            bm.faces.new((rings[ri][si], rings[ri][sn], rings[ri + 1][sn], rings[ri + 1][si]))
    me = bpy.data.meshes.new(f"{name}_TrunkM"); bm.to_mesh(me); bm.free()
    trunk = bpy.data.objects.new(f"{name}_Trunk", me)
    bpy.context.collection.objects.link(trunk); trunk.parent = root
    for p in trunk.data.polygons: p.use_smooth = True
    trunk.data.materials.append(mat_bark)
    v6.add_solidify_ink(trunk, thickness=0.014)

    # Freshly weathered sapwood cut cap on top
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.235, depth=0.03, location=(0.0, 0.0, 0.435))
    cap = bpy.context.active_object; cap.name = f"{name}_CutTop"; cap.parent = root
    cap.rotation_euler = Euler((0.0, -0.15, 0.0), 'XYZ')
    cap.data.materials.append(mat_cut)

    # 5 thick gnarled surface roots gripping the 15° mud slope around the base
    for ri in range(5):
        ang = ri * (math.tau / 5.0) + 0.25
        rx, ry = math.cos(ang), math.sin(ang)
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.11, radius2=0.03, depth=0.68,
                                        location=(rx * 0.42, ry * 0.42, 0.02 + ry * 0.42 * SLOPE_TAN))
        rt = bpy.context.active_object; rt.name = f"{name}_Root_{ri}"; rt.parent = root
        rt.rotation_euler = Euler((0.0, math.radians(74.0), ang), 'XYZ')
        for p in rt.data.polygons: p.use_smooth = True
        rt.data.materials.append(mat_bark)
        v6.add_solidify_ink(rt, thickness=0.010)
    return root


def build_doc_chuoi_world_3d(name="DBP_DocChuoi", light_state: dict | None = None) -> dict:
    """Build the complete moonlit 15° inclined Dốc Chuối mountain pass world from scratch."""
    haze = (light_state or {}).get("haze_col", (0.08, 0.13, 0.22))
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    mat_mud = make_wet_mud_road_mat(f"{name}_Mud", haze_col=haze)
    mat_cliff = make_cliff_rock_mat(f"{name}_Cliff", haze_col=haze)
    mat_wood = sw.make_wood_mat(f"{name}_Timber", col_a=(0.15, 0.10, 0.06), col_b=(0.26, 0.18, 0.11))
    mat_bark = sw.make_wood_mat(f"{name}_Bark", col_a=(0.12, 0.08, 0.05), col_b=(0.20, 0.13, 0.08))
    mat_cut = sw.make_wood_mat(f"{name}_Sapwood", col_a=(0.38, 0.28, 0.17), col_b=(0.54, 0.41, 0.26))
    mat_leaf = sw.make_textured_terrain_mat(f"{name}_BananaLeaf", (0.07, 0.16, 0.05), (0.14, 0.26, 0.08),
                                            scale=8.0, bump_str=0.22, rough=0.58, haze_col=haze, is_night=True)
    mat_stem = sw.make_textured_terrain_mat(f"{name}_BambooStem", (0.10, 0.18, 0.07), (0.19, 0.28, 0.11),
                                            scale=12.0, bump_str=0.18, rough=0.64, haze_col=haze, is_night=True)
    mat_ridge = sw.make_textured_terrain_mat(f"{name}_FarRidge", (0.05, 0.08, 0.14), (0.08, 0.12, 0.20),
                                             scale=1.5, bump_str=0.12, rough=0.92, haze_col=haze, is_night=True)
    mat_mist = make_mist_sheet_mat(f"{name}_Mist", col_rgb=(0.26, 0.36, 0.54), opacity=0.20)

    # 1. Inclined 15° Wet Mud Pass (`y = -18 .. +38`, `x = -2.4 .. +2.4`) with organic camber & shoulder drop!
    bm = bmesh.new()
    nx, ny = 14, 48
    x_min, x_max = -2.55, 2.55
    y_min, y_max = -18.0, 38.0
    grid = []
    for iy in range(ny + 1):
        vy = y_min + (y_max - y_min) * (iy / float(ny))
        row = []
        for ix in range(nx + 1):
            vx = x_min + (x_max - x_min) * (ix / float(nx))
            # Subtle center crown + gentle tire depression hints + right cliff edge slope
            edge_drop = -0.22 * max(0.0, (vx - 2.05) / 0.50) ** 2
            micro = 0.016 * math.sin(vx * 2.9 + vy * 0.7) * math.cos(vy * 1.1)
            vz = road_z(vy) + edge_drop + micro
            row.append(bm.verts.new((vx, vy, vz)))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    me_rd = bpy.data.meshes.new(f"{name}_RoadM"); bm.to_mesh(me_rd); bm.free()
    road = bpy.data.objects.new(f"{name}_Road", me_rd)
    bpy.context.collection.objects.link(road); road.parent = root
    for p in road.data.polygons: p.use_smooth = True
    road.data.materials.append(mat_mud)

    # 2. Towering Left Craggy Mountain Cliff Wall (`vách núi`, `x = -2.35 .. -11.5`, rising `+11m` above slope!)
    rng = random.Random(1954)
    bm_c = bmesh.new()
    c_ny, c_nz = 42, 12
    c_grid = []
    for iy in range(c_ny + 1):
        vy = -18.0 + 58.0 * (iy / float(c_ny))
        rz = road_z(vy)
        row = []
        for iz in range(c_nz + 1):
            uz = iz / float(c_nz)
            vz = rz - 0.35 + uz * 11.5
            # Craggy cliff profile leaning slightly outward at base with layered rock ledges
            base_x = -2.30 - (uz ** 1.35) * 4.8
            crag = 0.42 * math.sin(vy * 0.85 + uz * 5.2) + 0.24 * math.cos(vy * 2.1 - uz * 8.0)
            # Prominent solid rocky wedge buttress around `y = -2.2..+0.6` where the 61-K trail rams into cliff!
            buttress = 0.38 * math.exp(-((vy + 0.85) / 1.8) ** 2) * max(0.0, 1.0 - uz * 2.2)
            vx = min(-2.02, base_x + crag + buttress)
            row.append(bm_c.verts.new((vx, vy, vz)))
        c_grid.append(row)
    for iy in range(c_ny):
        for iz in range(c_nz):
            bm_c.faces.new((c_grid[iy][iz], c_grid[iy + 1][iz], c_grid[iy + 1][iz + 1], c_grid[iy][iz + 1]))
    me_c = bpy.data.meshes.new(f"{name}_CliffM"); bm_c.to_mesh(me_c); bm_c.free()
    cliff = bpy.data.objects.new(f"{name}_CliffWall", me_c)
    bpy.context.collection.objects.link(cliff); cliff.parent = root
    for p in cliff.data.polygons: p.use_smooth = False  # Crisp faceted highland rock strata!
    cliff.data.materials.append(mat_cliff)

    # Sculpted roadside cliff boulders anchored firmly along the left wall edge (`x = -2.25..-1.92`)
    boulders = []
    for bi, (bx, by, br) in enumerate((
        (-2.12, -3.4, 0.52), (-2.05, -1.65, 0.48), (-2.10, 0.35, 0.56),
        (-2.18, 2.8, 0.62), (-2.15, 6.1, 0.58), (-2.22, 10.4, 0.78),
    )):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=br, location=(bx, by, road_z(by) + br * 0.32))
        rk = bpy.context.active_object; rk.name = f"{name}_Boulder_{bi:02d}"; rk.parent = root
        rk.scale = (1.15, 1.45, 0.78)
        rk.rotation_euler = Euler((rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), rng.uniform(0, 3.1)), 'XYZ')
        rk.data.materials.append(mat_cliff)
        boulders.append(rk)

    # 3. Right Abyss Drop-Off Wall (`vực sâu`, `x = +2.35 .. +14.0`, plunging `-14m` down!)
    bm_a = bmesh.new()
    a_ny, a_nd = 36, 8
    a_grid = []
    for iy in range(a_ny + 1):
        vy = -18.0 + 58.0 * (iy / float(a_ny))
        rz = road_z(vy)
        row = []
        for idp in range(a_nd + 1):
            ud = idp / float(a_nd)
            vx = 2.28 + ud * 11.5
            vz = rz - 0.16 - (ud ** 1.15) * 14.5 + 0.35 * math.sin(vy * 0.7 + ud * 4.0)
            row.append(bm_a.verts.new((vx, vy, vz)))
        a_grid.append(row)
    for iy in range(a_ny):
        for idp in range(a_nd):
            bm_a.faces.new((a_grid[iy][idp], a_grid[iy][idp + 1], a_grid[iy + 1][idp + 1], a_grid[iy + 1][idp]))
    me_a = bpy.data.meshes.new(f"{name}_AbyssM"); bm_a.to_mesh(me_a); bm_a.free()
    abyss = bpy.data.objects.new(f"{name}_AbyssDrop", me_a)
    bpy.context.collection.objects.link(abyss); abyss.parent = root
    for p in abyss.data.polygons: p.use_smooth = True
    abyss.data.materials.append(mat_cliff)

    # 4. Corduroy Timber Traction Logs pressed partially into the wet mud road
    logs = []
    for li, ly in enumerate((-5.8, -3.2, 1.35, 3.9, 7.6, 11.4)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.062, depth=3.65,
                                            location=(0.0, ly, road_z(ly) - 0.025))
        lg = bpy.context.active_object; lg.name = f"{name}_Log_{li:02d}"; lg.parent = root
        lg.rotation_euler = Euler((0.0, math.radians(90.0), rng.uniform(-0.04, 0.04)), 'XYZ')
        lg.data.materials.append(mat_wood)
        logs.append(lg)

    # 5. HERO Tree Stump (`gốc cây`) firmly rooted at outer roadside (`STUMP_XY`)!
    stump = _build_hero_tree_stump(
        f"{name}_HeroStump",
        loc=road_pt(STUMP_XY[0], STUMP_XY[1], -0.02),
        parent=root, mat_bark=mat_bark, mat_cut=mat_cut,
    )

    # 6. Uphill Winch Capstan Timber Stake (`cọc tời gỗ`) + coiled rope wraps
    cap_loc = road_pt(CAPSTAN_XY[0], CAPSTAN_XY[1], 0.0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.14, depth=1.35,
                                        location=(cap_loc.x, cap_loc.y, cap_loc.z + 0.52))
    capstan = bpy.data.objects.new(f"{name}_CapstanRoot", None)
    bpy.context.collection.objects.link(capstan); capstan.parent = root
    capstan.location = cap_loc
    stake = bpy.context.active_object; stake.name = f"{name}_CapstanStake"; stake.parent = capstan
    stake.location = (0.0, 0.0, 0.52)
    stake.rotation_euler = Euler((math.radians(-10.0), 0.0, 0.0), 'XYZ')
    stake.data.materials.append(mat_wood)
    v6.add_solidify_ink(stake, thickness=0.012)

    mat_rope = sw.make_wood_mat(f"{name}_RopeWrap", col_a=(0.48, 0.36, 0.18), col_b=(0.68, 0.54, 0.30))
    for wi in range(4):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.16, minor_radius=0.026, major_segments=16, minor_segments=6,
                                         location=(0.0, -0.02, 0.34 + wi * 0.055))
        wr = bpy.context.active_object; wr.parent = capstan; wr.data.materials.append(mat_rope)

    # 7. Wild Banana Palms (`chuối rừng`) & Bamboo Groves framing the Abyss & Upper Cliff!
    # Placed cleanly outside the right roadside camera corridor (`x >= 3.85` on abyss drop or uphill `y >= 1.8`)
    bananas = []
    for bi, (bx, by, bsc) in enumerate((
        (3.95, -6.5, 1.05), (4.10, 1.8, 1.15), (3.45, 6.2, 1.12),
        (3.75, 11.6, 1.25), (-4.2, 7.2, 1.15), (-4.6, 15.5, 1.30),
    )):
        bz = road_z(by) - (1.55 if bx > 2.2 else -2.8)
        bananas.append(_build_wild_banana_palm(f"{name}_Banana_{bi:02d}", (bx, by, bz), root, mat_stem, mat_leaf, scale=bsc, seed=30 + bi))

    # Slender bamboo culms along the abyss edge & cliff crest
    bamboos = []
    for bi in range(18):
        side = 1.0 if bi % 3 != 0 else -1.0
        by = -6.0 + bi * 2.2 + rng.uniform(-0.5, 0.5)
        bx = (2.85 + rng.uniform(0.2, 1.2)) if side > 0 else (-3.6 - rng.uniform(0.2, 1.8))
        bz = road_z(by) + (-1.1 if side > 0 else 2.2)
        bh = rng.uniform(4.2, 7.0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=7, radius=0.042, depth=bh, location=(bx, by, bz + bh * 0.45))
        bm_obj = bpy.context.active_object; bm_obj.name = f"{name}_Bamboo_{bi:02d}"; bm_obj.parent = root
        bm_obj.rotation_euler = Euler((rng.uniform(-0.14, 0.14), side * rng.uniform(-0.22, -0.05), 0), 'XYZ')
        bm_obj.data.materials.append(mat_stem)
        bamboos.append(bm_obj)

    # 8. Layered Distant Northwest Mountain Ridge Silhouettes stretching to the moonlit horizon!
    ridges = []
    for ri, (ry, rz_base, r_h, r_w, r_x) in enumerate((
        (46.0, 4.0, 14.0, 75.0, 8.0),
        (78.0, 2.0, 24.0, 125.0, -6.0),
        (118.0, 0.0, 34.0, 185.0, 14.0),
    )):
        bm_m = bmesh.new()
        seg = 22
        bot_v, top_v = [], []
        for s in range(seg + 1):
            u = s / float(seg)
            mx = r_x + (u - 0.5) * r_w
            pk = r_h * (0.45 + 0.55 * abs(math.sin(u * math.pi * (2.6 + ri * 0.7) + ri * 1.4)))
            bot_v.append(bm_m.verts.new((mx, ry, rz_base - 12.0)))
            top_v.append(bm_m.verts.new((mx, ry, rz_base + pk)))
        for s in range(seg):
            bm_m.faces.new((bot_v[s], bot_v[s + 1], top_v[s + 1], top_v[s]))
        me_m = bpy.data.meshes.new(f"{name}_RidgeM_{ri}"); bm_m.to_mesh(me_m); bm_m.free()
        ridge = bpy.data.objects.new(f"{name}_Ridge_{ri}", me_m)
        bpy.context.collection.objects.link(ridge); ridge.parent = root
        ridge.data.materials.append(mat_ridge)
        ridges.append(ridge)

    # 9. Translucent Valley Mist Drifting Over the Right Abyss (`ZERO volumetric noise!`)
    for mi, (mx, my, mz, mw, mh) in enumerate((
        (8.5, 4.0, -1.2, 16.0, 18.0),
        (12.0, 18.0, 2.2, 24.0, 26.0),
        (6.0, 34.0, 7.5, 32.0, 24.0),
    )):
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(mx, my, mz))
        ms = bpy.context.active_object; ms.name = f"{name}_Mist_{mi}"; ms.parent = root
        ms.scale = (mw, mh, 1.0)
        ms.visible_shadow = False
        ms.data.materials.append(mat_mist)

    return {
        "root": root,
        "road": road,
        "cliff": cliff,
        "abyss": abyss,
        "stump": stump,
        "capstan": capstan,
        "boulders": boulders,
        "logs": logs,
        "bananas": bananas,
        "bamboos": bamboos,
        "ridges": ridges,
        "stump_pos": road_pt(STUMP_XY[0], STUMP_XY[1], 0.22),
        "capstan_pos": road_pt(CAPSTAN_XY[0], CAPSTAN_XY[1], 0.44),
    }


# ==================== 4. ARTICULATED SOVIET 37mm 61-K (M1939) AA CANNON `#510681` ====================

def build_61k_cannon_3d(name="DBP_Cannon61K", shield_png_path: str | Path = "",
                        light_state: dict | None = None) -> dict:
    """Articulated Soviet 37mm 61-K (M1939) AA Cannon `#510681` built part-by-part from scratch:
      - Local `+Y` = UPHILL / muzzle & tow eye; Local `-Y` = DOWNHILL / twin steel trails (`càng pháo`)!
      - Large treaded artillery wheels (`R = 0.54m`) spinning independently via `wheel_l`, `wheel_r`!
      - Curved armored gun shield with TWO REAL CUT-THROUGH gunner sight openings + stenciled `510681`!
      - Long slender 37mm AA barrel (`2.45m`) + conical flash hider + recoil cylinder + top clip feed + handwheels!
      - Registered `PropGripSocket`s on OUTER (`+X`) and INNER (`-X`) stabilizer trails!
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)

    m_olive = sw.make_metal_mat(f"{name}_OliveSteel", base_rgb=(0.22, 0.28, 0.16), metallic=0.45, rough=0.46)
    m_dark  = sw.make_metal_mat(f"{name}_Gunmetal",   base_rgb=(0.14, 0.16, 0.15), metallic=0.72, rough=0.34)
    m_brass = sw.make_metal_mat(f"{name}_Brass",      base_rgb=(0.68, 0.54, 0.22), metallic=0.82, rough=0.30)
    m_tire  = lcel.make_hat_highlight_mat(f"{name}_TireRubber", (0.055, 0.055, 0.06), state=light_state, rough=0.78, spec_strength=0.16)
    m_shield = make_shield_stencil_mat(f"{name}_Shield510681", shield_png_path) if (shield_png_path and Path(shield_png_path).is_file()) else m_olive

    # 1. Main Axle Beam & Riveted Lower Carriage Frame (`z = 0.54m` = wheel center height)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.075, depth=1.74, location=(0.0, 0.12, WHEEL_R))
    axle = bpy.context.active_object; axle.name = f"{name}_Axle"; axle.parent = root
    axle.rotation_euler = Euler((0.0, math.radians(90.0), 0.0), 'XYZ')
    axle.data.materials.append(m_dark)
    v6.add_solidify_ink(axle, thickness=0.011)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.12, 0.62))
    turntable = bpy.context.active_object; turntable.name = f"{name}_CarriageBase"; turntable.parent = root
    turntable.scale = (0.78, 0.86, 0.26)
    turntable.data.materials.append(m_olive)
    v6.add_solidify_ink(turntable, thickness=0.012)

    # Pedestal ring for rotating upper 37mm AA mount
    bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.34, depth=0.32, location=(0.0, 0.10, 0.86))
    ped = bpy.context.active_object; ped.name = f"{name}_Pedestal"; ped.parent = root
    ped.data.materials.append(m_olive)
    v6.add_solidify_ink(ped, thickness=0.011)

    # Front Tow Bar + Heavy Tow Ring (`+Y`, where winch rope connects!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.82, 0.52))
    tbar = bpy.context.active_object; tbar.name = f"{name}_TowBar"; tbar.parent = root
    tbar.scale = (0.14, 0.88, 0.10)
    tbar.data.materials.append(m_olive)
    v6.add_solidify_ink(tbar, thickness=0.010)

    bpy.ops.mesh.primitive_torus_add(major_radius=0.095, minor_radius=0.026, major_segments=16, minor_segments=8,
                                     location=(0.0, 1.26, 0.52))
    tring = bpy.context.active_object; tring.name = f"{name}_TowRing"; tring.parent = root
    tring.data.materials.append(m_dark)

    tow_eye = bpy.data.objects.new(f"{name}_TowEyeSocket", None)
    bpy.context.collection.objects.link(tow_eye); tow_eye.parent = root
    tow_eye.location = (0.0, 1.28, 0.52)

    # 2. TWO LARGE ARTICULATED ARTILLERY WHEELS (`R = 0.54m`, rotating mathematically `-dist / R`!)
    wheels = {}
    for wkey, sx in (("wheel_l", -WHEEL_TRACK_HALF), ("wheel_r", WHEEL_TRACK_HALF)):
        wpiv = bpy.data.objects.new(f"{name}_{wkey}", None)
        bpy.context.collection.objects.link(wpiv); wpiv.parent = root
        wpiv.location = (sx, 0.12, WHEEL_R)

        # Heavy treaded dark rubber tire
        bpy.ops.mesh.primitive_torus_add(major_radius=WHEEL_R - 0.11, minor_radius=0.115,
                                         major_segments=28, minor_segments=12, location=(0, 0, 0))
        tire = bpy.context.active_object; tire.name = f"{name}_{wkey}_Tire"; tire.parent = wpiv
        tire.rotation_euler = Euler((0.0, math.radians(90.0), 0.0), 'XYZ')
        tire.scale = (1.0, 1.0, 0.92)
        for p in tire.data.polygons: p.use_smooth = True
        tire.data.materials.append(m_tire)
        v6.add_solidify_ink(tire, thickness=0.012)

        # Stamped olive steel wheel disc + 8 spokes/lugs (so rotation is VISIBLY UNMISTAKABLE!)
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.34, depth=0.12, location=(0, 0, 0))
        disc = bpy.context.active_object; disc.name = f"{name}_{wkey}_Disc"; disc.parent = wpiv
        disc.rotation_euler = Euler((0.0, math.radians(90.0), 0.0), 'XYZ')
        disc.data.materials.append(m_olive)

        bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.11, depth=0.22, location=(0, 0, 0))
        hub = bpy.context.active_object; hub.name = f"{name}_{wkey}_Hub"; hub.parent = wpiv
        hub.rotation_euler = Euler((0.0, math.radians(90.0), 0.0), 'XYZ')
        hub.data.materials.append(m_dark)
        v6.add_solidify_ink(hub, thickness=0.009)

        # 6 raised steel wheel ribs + lugs so viewers immediately SEE wheel spin at 30fps!
        for k in range(6):
            ka = k * (math.tau / 6.0)
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.05 * (1 if sx > 0 else -1), 0.21 * math.cos(ka), 0.21 * math.sin(ka)))
            rib = bpy.context.active_object; rib.parent = wpiv
            rib.scale = (0.045, 0.16, 0.036)
            rib.rotation_euler = Euler((ka, 0.0, 0.0), 'XYZ')
            rib.data.materials.append(m_dark)

        wheels[wkey] = wpiv

    # 3. TWO HEAVY STEEL STABILIZER TRAILS (`hai càng pháo`: inner `-X`, outer `+X`) + Spades + Grip Bars!
    trails = {}
    for tkey, sx in (("inner", -1.0), ("outer", 1.0)):
        # Main splayed tubular box trail running from carriage (`(±0.28, -0.25, 0.62)`) -> rear (`(±0.66, -2.08, 0.30)`)
        p0 = Vector((sx * 0.28, -0.22, 0.60))
        p1 = Vector((sx * 0.66, -2.10, 0.34))
        dv = p1 - p0
        mid = (p0 + p1) * 0.5
        q = dv.to_track_quat('Y', 'Z')
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=mid)
        tr = bpy.context.active_object; tr.name = f"{name}_Trail_{tkey}"; tr.parent = root
        tr.scale = (0.115, dv.length, 0.125)
        tr.rotation_euler = q.to_euler('XYZ')
        tr.data.materials.append(m_olive)
        v6.add_solidify_ink(tr, thickness=0.011)

        # Heavy ground spade blade (`lưỡi cày chèn đất`) at rear tip of trail
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=p1 + Vector((0.0, -0.08, -0.14)))
        sp = bpy.context.active_object; sp.name = f"{name}_Spade_{tkey}"; sp.parent = root
        sp.scale = (0.28, 0.10, 0.34)
        sp.rotation_euler = Euler((math.radians(22.0), 0.0, sx * math.radians(14.0)), 'XYZ')
        sp.data.materials.append(m_dark)
        v6.add_solidify_ink(sp, thickness=0.010)

        # Raised ergonomic steel hand-grip rail along top/side of rear trail (`y = -1.55..-1.98`)
        g_mid = p0.lerp(p1, 0.80) + Vector((sx * 0.075, 0.0, 0.085))
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.024, depth=0.52, location=g_mid)
        gr = bpy.context.active_object; gr.name = f"{name}_TrailGripBar_{tkey}"; gr.parent = root
        gr.rotation_euler = (dv.to_track_quat('Z', 'X')).to_euler('XYZ')
        gr.data.materials.append(m_dark)
        trails[tkey] = tr

    # Cross brace linking left & right trails near middle
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.036, depth=0.92, location=(0.0, -1.12, 0.48))
    xbr = bpy.context.active_object; xbr.name = f"{name}_TrailCross"; xbr.parent = root
    xbr.rotation_euler = Euler((0.0, math.radians(90.0), 0.0), 'XYZ')
    xbr.data.materials.append(m_dark)

    # Dedicated PropGripSocket Empties on OUTER trail (Tô Vĩnh Diện) & INNER trail (Comrade)
    outer_grip_root = bpy.data.objects.new(f"{name}_OuterTrailGrip", None)
    bpy.context.collection.objects.link(outer_grip_root); outer_grip_root.parent = root
    register_prop_grips(
        outer_grip_root,
        left_local=(0.68, -1.52, 0.50),
        right_local=(0.72, -1.94, 0.44),
        axis_local=(0.0, -1.0, 0.0),
    )
    inner_grip_root = bpy.data.objects.new(f"{name}_InnerTrailGrip", None)
    bpy.context.collection.objects.link(inner_grip_root); inner_grip_root.parent = root
    register_prop_grips(
        inner_grip_root,
        left_local=(-0.72, -1.94, 0.44),
        right_local=(-0.68, -1.52, 0.50),
        axis_local=(0.0, 1.0, 0.0),
    )

    left_spade_socket = bpy.data.objects.new(f"{name}_LeftSpadeTip", None)
    bpy.context.collection.objects.link(left_spade_socket); left_spade_socket.parent = root
    left_spade_socket.location = (-0.68, -2.18, 0.14)

    # 4. CURVED ARMORED GUN SHIELD WITH TWO REAL CUT-THROUGH GUNNER SIGHT WINDOWS + STENCILED `510681`!
    # Built as clean UV-mapped 3D armor plates forming a crisp shield with TWO genuine open rectangular windows
    # (`x in [-0.46..-0.18]` and `x in [+0.18..+0.46]`, `z in [1.34..1.58]`) so moonlight/sky shines right through!
    sh_root = bpy.data.objects.new(f"{name}_ShieldGroup", None)
    bpy.context.collection.objects.link(sh_root); sh_root.parent = root
    sh_root.location = (0.0, 0.34, 0.72)
    sh_root.rotation_euler = Euler((math.radians(-14.0), 0.0, 0.0), 'XYZ')

    # Main lower armor plate (carries UV-mapped `510681` stencil!) + center/side pillars + top header framing the 2 sight windows!
    bm_s = bmesh.new()
    uv_lay = bm_s.loops.layers.uv.new("UVMap")
    sh_w, sh_h = 1.32, 1.04

    def _add_plate_quad(x0, x1, z0, z1, thick=0.045):
        # Slight armor curve along X
        def _cy(x): return -0.10 * ((x / (sh_w * 0.5)) ** 2)
        f0 = bm_s.verts.new((x0, _cy(x0), z0))
        f1 = bm_s.verts.new((x1, _cy(x1), z0))
        f2 = bm_s.verts.new((x1, _cy(x1), z1))
        f3 = bm_s.verts.new((x0, _cy(x0), z1))
        b0 = bm_s.verts.new((x0, _cy(x0) - thick, z0))
        b1 = bm_s.verts.new((x1, _cy(x1) - thick, z0))
        b2 = bm_s.verts.new((x1, _cy(x1) - thick, z1))
        b3 = bm_s.verts.new((x0, _cy(x0) - thick, z1))
        faces = [
            bm_s.faces.new((f0, f1, f2, f3)),  # Front face (+Y)
            bm_s.faces.new((b1, b0, b3, b2)),  # Back face (-Y, visible to camera looking uphill -> gets crisp 510681!)
            bm_s.faces.new((f3, f2, b2, b3)),  # Top
            bm_s.faces.new((b0, b1, f1, f0)),  # Bottom
            bm_s.faces.new((b0, f0, f3, b3)),  # Left
            bm_s.faces.new((f1, b1, b2, f2)),  # Right
        ]
        for fc in faces:
            for lp in fc.loops:
                co = lp.vert.co
                u = (co.x / sh_w) + 0.5
                v = co.z / sh_h
                lp[uv_lay].uv = (max(0.01, min(0.99, u)), max(0.01, min(0.99, v)))

    # Lower full-width armor apron (`z = 0.00 .. 0.62`, houses crisp `510681` stencil!)
    _add_plate_quad(-0.66, 0.66, 0.00, 0.62)
    # Three vertical armor pillars framing TWO real cut-through sight windows (`x = -0.46..-0.18` & `+0.18..+0.46`, `z = 0.62..0.86`)
    _add_plate_quad(-0.66, -0.46, 0.62, 0.86)
    _add_plate_quad(-0.18,  0.18, 0.62, 0.86)
    _add_plate_quad( 0.46,  0.66, 0.62, 0.86)
    # Upper armor header above the two sight windows (`z = 0.86 .. 1.04`)
    _add_plate_quad(-0.66, 0.66, 0.86, 1.04)

    bmesh.ops.remove_doubles(bm_s, verts=bm_s.verts, dist=0.001)
    me_s = bpy.data.meshes.new(f"{name}_ShieldM"); bm_s.to_mesh(me_s); bm_s.free()
    shield = bpy.data.objects.new(f"{name}_Shield", me_s)
    bpy.context.collection.objects.link(shield); shield.parent = sh_root
    shield.data.materials.append(m_shield)
    v6.add_solidify_ink(shield, thickness=0.012)

    # 5. LONG SLENDER 37mm AA BARREL (`2.45m`!), CONICAL FLASH HIDER, RECOIL CYLINDER, CLIP FEED & HANDWHEELS!
    gun_piv = bpy.data.objects.new(f"{name}_GunElevationPivot", None)
    bpy.context.collection.objects.link(gun_piv); gun_piv.parent = root
    gun_piv.location = (0.0, 0.14, 1.18)
    gun_piv.rotation_euler = Euler((math.radians(22.0), 0.0, 0.0), 'XYZ')  # Iconic 37mm AA upward silhouette!

    # Breech & Receiver Block
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.10, 0.0))
    breech = bpy.context.active_object; breech.name = f"{name}_Breech"; breech.parent = gun_piv
    breech.scale = (0.20, 0.68, 0.24)
    breech.data.materials.append(m_dark)
    v6.add_solidify_ink(breech, thickness=0.010)

    # Signature Top Vertical 5-Round 37mm Clip Feed Hopper (classic 61-K visual identifier!)
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.02, 0.24))
    hopper = bpy.context.active_object; hopper.name = f"{name}_ClipHopper"; hopper.parent = gun_piv
    hopper.scale = (0.11, 0.22, 0.28)
    hopper.data.materials.append(m_olive)
    v6.add_solidify_ink(hopper, thickness=0.009)

    # Under-Barrel Cylindrical Recoil Recuperator
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.068, depth=0.92, location=(0.0, 0.56, -0.10))
    rec = bpy.context.active_object; rec.name = f"{name}_Recuperator"; rec.parent = gun_piv
    rec.rotation_euler = Euler((math.radians(90.0), 0.0, 0.0), 'XYZ')
    rec.data.materials.append(m_olive)
    v6.add_solidify_ink(rec, thickness=0.009)

    # Long Slender Tapering 37mm AA Barrel (`length = 2.45m`, tapers `0.050 -> 0.028m`!)
    bpy.ops.mesh.primitive_cone_add(vertices=18, radius1=0.050, radius2=0.028, depth=2.45, location=(0.0, 1.42, 0.02))
    barrel = bpy.context.active_object; barrel.name = f"{name}_Barrel37mm"; barrel.parent = gun_piv
    barrel.rotation_euler = Euler((math.radians(-90.0), 0.0, 0.0), 'XYZ')
    for p in barrel.data.polygons: p.use_smooth = True
    barrel.data.materials.append(m_dark)
    v6.add_solidify_ink(barrel, thickness=0.009)

    # Signature Flared Conical Flash Hider (`loa che lửa` at muzzle tip!)
    bpy.ops.mesh.primitive_cone_add(vertices=18, radius1=0.028, radius2=0.068, depth=0.22, location=(0.0, 2.74, 0.02))
    flash = bpy.context.active_object; flash.name = f"{name}_FlashHider"; flash.parent = gun_piv
    flash.rotation_euler = Euler((math.radians(-90.0), 0.0, 0.0), 'XYZ')
    for p in flash.data.polygons: p.use_smooth = True
    flash.data.materials.append(m_dark)
    v6.add_solidify_ink(flash, thickness=0.008)

    # Dual Brass Elevation & Traverse Handwheels on both sides of carriage
    for sx in (-0.42, 0.42):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.11, minor_radius=0.016, major_segments=16, minor_segments=6,
                                         location=(sx, -0.08, 1.06))
        hw = bpy.context.active_object; hw.parent = root
        hw.rotation_euler = Euler((0.0, math.radians(90.0), 0.0), 'XYZ')
        hw.data.materials.append(m_brass)

    # Twin Side Gunner Seats mounted cleanly inside carriage
    for sx in (-0.48, 0.48):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.12, depth=0.04, location=(sx, -0.30, 0.84))
        st = bpy.context.active_object; st.parent = root
        st.data.materials.append(m_dark)

    return {
        "root": root,
        "wheel_l": wheels["wheel_l"],
        "wheel_r": wheels["wheel_r"],
        "gun_piv": gun_piv,
        "outer_grip": outer_grip_root,
        "inner_grip": inner_grip_root,
        "tow_eye": tow_eye,
        "left_spade": left_spade_socket,
    }


def pose_61k_cannon(cannon: dict, frame: int, cx: float, cy: float, yaw_deg: float,
                    wheel_travel_m: float, jolt_z: float = 0.0):
    """Keyframe the 61-K cannon on the 15° Dốc Chuối slope with exact mathematical wheel spin (`-travel / R`)!"""
    root = cannon["root"]
    root.location = Vector((cx, cy, road_z(cy) + jolt_z))
    # Pitch matches 15° slope projected onto yaw direction so BOTH wheels & trails stay grounded cleanly!
    yaw_r = math.radians(yaw_deg)
    pitch_x = SLOPE_RAD * math.cos(yaw_r)
    roll_y = -SLOPE_RAD * math.sin(yaw_r)
    root.rotation_euler = Euler((pitch_x, roll_y, yaw_r), 'XYZ')
    root.keyframe_insert("location", frame=frame)
    root.keyframe_insert("rotation_euler", frame=frame)

    w_rot = -float(wheel_travel_m) / WHEEL_R
    for wk in ("wheel_l", "wheel_r"):
        w = cannon[wk]
        w.rotation_euler = Euler((w_rot, 0.0, 0.0), 'XYZ')
        w.keyframe_insert("rotation_euler", frame=frame)


# ==================== 5. WORLD-REACTIVE STORY FX (SNAPPING ROPE, RUTS, STORM LANTERN) ====================

def build_snapping_winch_rope(name: str, capstan_pos: Vector, tow_pos_fn,
                              f_start: int, f_end: int, f_snap: int) -> dict:
    """Real 3D braided hemp winch rope spanning capstan -> 61-K tow ring:
      - `f < f_snap`: Taut straining vibrating cable + glowing frayed tension fibers right at break midpoint!
      - `f >= f_snap`: Splits cleanly into TWO recoiling animated whipping rope halves + 16 flying hemp shards!
    """
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    m_rope = sw.make_wood_mat(f"{name}_HempM", col_a=(0.54, 0.40, 0.20), col_b=(0.76, 0.60, 0.34))
    m_fray = v6.a.make_emis_mat(f"{name}_SnapFlash", (1.0, 0.86, 0.48), strength=8.0)

    def _make_seg(sname, r=0.028):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=r, depth=1.0, location=(0, 0, 0))
        o = bpy.context.active_object; o.name = sname; o.parent = root
        o.data.materials.append(m_rope)
        v6.add_solidify_ink(o, thickness=0.008)
        return o

    rope_upper = _make_seg(f"{name}_Upper", r=0.030)
    rope_lower = _make_seg(f"{name}_Lower", r=0.030)

    # Flying snapped hemp fiber strands bursting outward at `f_snap`!
    rng = random.Random(160)
    fibers = []
    for fi in range(14):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=capstan_pos)
        fb = bpy.context.active_object; fb.name = f"{name}_Fiber_{fi:02d}"; fb.parent = root
        fb.scale = (0.012, 0.16, 0.012)
        fb.data.materials.append(m_fray if fi < 5 else m_rope)
        vel = Vector((rng.uniform(-2.6, 2.6), rng.uniform(-2.2, 2.4), rng.uniform(1.0, 3.8)))
        fibers.append((fb, vel, Euler((rng.uniform(0, 6), rng.uniform(0, 6), rng.uniform(0, 6)), 'XYZ')))

    # Snap point position recorded at f_snap
    p_tow_snap = Vector(tow_pos_fn(f_snap))
    p_mid_snap = capstan_pos.lerp(p_tow_snap, 0.56)

    for f in range(f_start, f_end + 1):
        p_tow = Vector(tow_pos_fn(f))
        p_mid = capstan_pos.lerp(p_tow, 0.56)

        if f < f_snap:
            # Increasing micro-vibration as tension hits breaking point (`f_snap - 35 .. f_snap`)
            ten = max(0.0, (f - (f_snap - 38)) / 38.0)
            vib = Vector((0.022 * ten * math.sin(f * 3.1), 0.0, 0.018 * ten * math.cos(f * 2.7)))
            pm = p_mid + vib
            for seg, pa, pb in ((rope_upper, capstan_pos, pm), (rope_lower, pm, p_tow)):
                dv = pb - pa
                seg.location = (pa + pb) * 0.5
                seg.rotation_euler = dv.to_track_quat('Z', 'X').to_euler('XYZ')
                seg.scale = (1.0, 1.0, max(0.05, dv.length))
                seg.keyframe_insert("location", frame=f)
                seg.keyframe_insert("rotation_euler", frame=f)
                seg.keyframe_insert("scale", frame=f)
        else:
            # Violent elastic recoil whipping BOTH halves apart!
            dt = (f - f_snap) / 30.0
            u_whip = min(1.0, dt / 0.42)
            # Upper half recoils uphill & lashes sideways
            up_tip = p_mid_snap.lerp(capstan_pos + Vector((-0.65, -0.85, 0.35)), u_whip)
            up_tip.z += 0.55 * math.sin(u_whip * math.pi)
            dv_u = up_tip - capstan_pos
            rope_upper.location = (capstan_pos + up_tip) * 0.5
            rope_upper.rotation_euler = dv_u.to_track_quat('Z', 'X').to_euler('XYZ')
            rope_upper.scale = (1.0, 1.0, max(0.08, dv_u.length * 0.85))
            rope_upper.keyframe_insert("location", frame=f)
            rope_upper.keyframe_insert("rotation_euler", frame=f)
            rope_upper.keyframe_insert("scale", frame=f)

            # Lower half whips downhill & slaps down onto the mud beside the cannon
            lo_tip = p_mid_snap.lerp(p_tow + Vector((0.55, 0.65, -0.36)), u_whip)
            lo_tip.z = max(road_z(lo_tip.y) + 0.04, lo_tip.z + 0.42 * math.sin(u_whip * math.pi))
            dv_l = lo_tip - p_tow
            rope_lower.location = (p_tow + lo_tip) * 0.5
            rope_lower.rotation_euler = dv_l.to_track_quat('Z', 'X').to_euler('XYZ')
            rope_lower.scale = (1.0, 1.0, max(0.08, dv_l.length * 0.85))
            rope_lower.keyframe_insert("location", frame=f)
            rope_lower.keyframe_insert("rotation_euler", frame=f)
            rope_lower.keyframe_insert("scale", frame=f)

        # Flying fibers visible ONLY right at & after `f_snap` (`0..18f` burst!)
        for fb, vel, r0 in fibers:
            if f_snap <= f <= f_snap + 18:
                t = (f - f_snap) / 30.0
                fb.location = p_mid_snap + vel * t + Vector((0.0, 0.0, -4.9 * t * t))
                fb.rotation_euler = Euler((r0.x + t * 14.0, r0.y + t * 11.0, r0.z), 'XYZ')
                sc_fade = max(0.01, 1.0 - (f - f_snap) / 18.0)
                fb.scale = (0.014 * sc_fade, 0.20 * sc_fade, 0.014 * sc_fade)
                fb.hide_render = False; fb.hide_viewport = False
            else:
                fb.location = p_mid_snap
                fb.hide_render = True; fb.hide_viewport = True
            fb.keyframe_insert("location", frame=f)
            fb.keyframe_insert("rotation_euler", frame=f)
            fb.keyframe_insert("scale", frame=f)
            fb.keyframe_insert("hide_render", frame=f)
            fb.keyframe_insert("hide_viewport", frame=f)

    return {"root": root, "snap_pos": p_mid_snap}


def build_progressive_mud_ruts(name: str, y_top: float, y_bot: float,
                               f_start: int, f_end: int, cannon_y_fn,
                               n_segs: int = 16) -> bpy.types.Object:
    """Two deep recessed glossy dark wet mud wheel ruts (`x = ±WHEEL_TRACK_HALF`) revealed
    progressively behind the descending 61-K artillery wheels!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    m_rut = v6.a.make_matte_mat(f"{name}_WetRutM", (0.048, 0.030, 0.018), (0.022, 0.014, 0.008), rough=0.26, spec=0.48)

    seg_len = abs(y_top - y_bot) / float(n_segs)
    for side_tag, sx in (("L", -WHEEL_TRACK_HALF), ("R", WHEEL_TRACK_HALF)):
        for i in range(n_segs):
            # Ordered from top (y_top) downward to y_bot so ruts reveal cleanly as cannon slides down!
            yc = y_top - (i + 0.5) * seg_len
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx, yc, road_z(yc) + 0.008))
            rb = bpy.context.active_object; rb.name = f"{name}_{side_tag}_{i:02d}"; rb.parent = root
            rb.scale = (0.26, seg_len * 1.06, 0.022)
            rb.rotation_euler = Euler((SLOPE_RAD, 0.0, 0.0), 'XYZ')
            rb.data.materials.append(m_rut)

            # Find first frame when wheel axle (`cy + 0.12`) passes below `yc`!
            f_rev = f_end + 10
            for ff in range(f_start, f_end + 1):
                if cannon_y_fn(ff) + 0.12 <= yc:
                    f_rev = ff
                    break
            if f_rev <= f_start:
                v6.key_vis_tree(rb, f_start, True)
            elif f_rev <= f_end:
                v6.key_vis_tree(rb, f_start, False)
                v6.key_vis_tree(rb, f_rev, True)
            else:
                v6.key_vis_tree(rb, f_start, False)
    return root


def build_storm_lantern_3d(name="DBP_StormLantern", loc=(0, 0, 0),
                           f_start=0, f_end=200, energy_base=145.0,
                           with_pole: bool = True) -> dict:
    """Authentic wartime Storm Oil Lantern (`đèn bão`) with brass base, glowing amber glass globe,
    protective wire cage, vented tin cap, flickering warm `PointLight`, and optional roadside bamboo pole!"""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = Vector(loc)

    m_tin   = sw.make_metal_mat(f"{name}_Tin",   base_rgb=(0.24, 0.25, 0.22), metallic=0.68, rough=0.38)
    m_brass = sw.make_metal_mat(f"{name}_Brass", base_rgb=(0.66, 0.50, 0.20), metallic=0.80, rough=0.28)
    m_glass = v6.a.make_emis_mat(f"{name}_Glow", (1.0, 0.68, 0.24), strength=14.0)

    lantern = bpy.data.objects.new(f"{name}_Body", None)
    bpy.context.collection.objects.link(lantern); lantern.parent = root
    lantern.location = (0.0, 0.0, 1.38 if with_pole else 0.0)

    if with_pole:
        m_bam = sw.make_wood_mat(f"{name}_Pole", col_a=(0.14, 0.18, 0.08), col_b=(0.24, 0.28, 0.12))
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.032, depth=1.82, location=(0.0, 0.0, 0.88))
        pl = bpy.context.active_object; pl.parent = root; pl.data.materials.append(m_bam)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.022, depth=0.45, location=(-0.18, 0.0, 1.66))
        arm = bpy.context.active_object; arm.parent = root
        arm.rotation_euler = Euler((0.0, math.radians(78.0), 0.0), 'XYZ')
        arm.data.materials.append(m_bam)
        lantern.location = (-0.34, 0.0, 1.40)

    # Brass oil reservoir base
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.105, depth=0.085, location=(0, 0, -0.14))
    bs = bpy.context.active_object; bs.parent = lantern; bs.data.materials.append(m_brass)
    v6.add_solidify_ink(bs, thickness=0.008)

    # Glowing amber glass hurricane globe
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.088, location=(0, 0, 0.0))
    gl = bpy.context.active_object; gl.parent = lantern; gl.scale = (1.0, 1.0, 1.35)
    gl.visible_shadow = False
    gl.data.materials.append(m_glass)

    # Vented tin hood cap + bail handle
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.115, radius2=0.045, depth=0.10, location=(0, 0, 0.15))
    hd = bpy.context.active_object; hd.parent = lantern; hd.data.materials.append(m_tin)
    v6.add_solidify_ink(hd, thickness=0.008)

    bpy.ops.mesh.primitive_torus_add(major_radius=0.095, minor_radius=0.009, major_segments=16, minor_segments=6,
                                     location=(0, 0, 0.21))
    bail = bpy.context.active_object; bail.parent = lantern
    bail.rotation_euler = Euler((math.radians(90.0), 0.0, 0.0), 'XYZ')
    bail.data.materials.append(m_tin)

    # PropGripSocket right on the top bail handle (for comrade holding lantern in Beat 3!)
    register_prop_grips(lantern, left_local=(0.0, 0.0, 0.29), right_local=None)

    # Warm amber flickering PointLight parented inside globe!
    ld = bpy.data.lights.new(f"{name}_Light", type='POINT')
    ld.color = (1.0, 0.62, 0.24)
    ld.energy = float(energy_base)
    ld.shadow_soft_size = 0.16
    lt = bpy.data.objects.new(f"{name}_Light", ld)
    bpy.context.collection.objects.link(lt); lt.parent = lantern
    lt.location = (0.0, 0.0, 0.02)

    for f in range(f_start, f_end + 1):
        flk = 1.0 + 0.11 * math.sin(f * 0.85) + 0.06 * math.cos(f * 2.15)
        ld.energy = float(energy_base) * flk
        ld.keyframe_insert("energy", frame=f)
        if with_pole:
            lantern.rotation_euler = Euler((0.06 * math.sin(f * 0.09), 0.08 * math.cos(f * 0.07), 0.0), 'XYZ')
            lantern.keyframe_insert("rotation_euler", frame=f)

    return {"root": root, "lantern": lantern, "light": lt}

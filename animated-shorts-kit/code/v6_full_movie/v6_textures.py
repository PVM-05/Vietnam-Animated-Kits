"""V6 Full-Movie Texture & Expression Generator (All 20 Scenes / 6 Acts).
Generates crisp 1024x1024 transparent face overlays (18 expressions + bandage sniper hero + dummy),
bold 18-22px interior-ink uniform wraps (British, German, General, Officer Kepi), and 3D map/paper decals.
Output: e:\\Animation\\animated-shorts-kit\\code\\v6_full_movie\\textures\\
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFilter

TEX_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\textures"
os.makedirs(TEX_DIR, exist_ok=True)

INK = (32, 20, 25, 255)      # Warm plum-espresso #201419
WHITE = (252, 249, 244, 255)
SWEAT = (152, 218, 252, 255)


def save_tex(im, name, size=None):
    if size:
        im = im.resize(size, Image.Resampling.LANCZOS)
    im.save(os.path.join(TEX_DIR, name))


def _draw_sweat(d, sx, sy, scale=1.0):
    s = scale
    d.polygon([(sx, sy - 68 * s), (sx - 38 * s, sy + 18 * s), (sx + 38 * s, sy + 18 * s)], fill=SWEAT, outline=INK)
    d.ellipse([sx - 38 * s, sy - 10 * s, sx + 38 * s, sy + 62 * s], fill=SWEAT, outline=INK, width=int(14 * s))
    d.polygon([(sx, sy - 54 * s), (sx - 28 * s, sy + 16 * s), (sx + 28 * s, sy + 16 * s)], fill=SWEAT)
    d.ellipse([sx - 18 * s, sy + 10 * s, sx - 2 * s, sy + 32 * s], fill=(235, 248, 255, 255))


def _draw_clenched_teeth(d, cx, cy, w=88, h=48):
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], radius=26, fill=WHITE, outline=INK, width=16)
    d.line([(cx - w + 6, cy), (cx + w - 6, cy)], fill=INK, width=11)
    for frac in (-0.48, 0.0, 0.48):
        tx = int(cx + w * frac)
        d.line([(tx, cy - h + 4), (tx, cy + h - 4)], fill=INK, width=10)


def _draw_mustache(d, cx, cy, outer_rx=232, outer_ry=178, inner_rx=142, inner_ry=112, y_off=205):
    m_outer, m_inner = [], []
    for k in range(25):
        u = k / 24.0
        ang = math.pi * (1.03 + u * 0.94)
        m_outer.append((cx + outer_rx * math.cos(ang), cy + y_off + outer_ry * math.sin(ang)))
    for k in range(24, -1, -1):
        u = k / 24.0
        ang = math.pi * (1.06 + u * 0.88)
        m_inner.append((cx + inner_rx * math.cos(ang), cy + y_off + 10 + inner_ry * math.sin(ang)))
    d.polygon(m_outer + m_inner, fill=(58, 56, 66, 255), outline=INK)
    d.line(m_outer + [m_inner[0]], fill=INK, width=20, joint="curve")
    d.line(m_inner + [m_outer[0]], fill=INK, width=18, joint="curve")
    m_hi = [(cx + (outer_rx - 42) * math.cos(math.pi * (1.14 + (k / 16.0) * 0.72)),
             cy + y_off - 3 + (outer_ry - 32) * math.sin(math.pi * (1.14 + (k / 16.0) * 0.72))) for k in range(17)]
    d.line(m_hi, fill=(116, 118, 128, 255), width=14, joint="curve")


def make_face_tex(name, expr):
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = 512, 520
    ey = cy - 42

    if expr == "angry":
        d.polygon([(cx - 165, ey - 78), (cx - 42, ey - 42), (cx - 52, ey - 10), (cx - 175, ey - 46)], fill=INK)
        d.polygon([(cx + 165, ey - 78), (cx + 42, ey - 42), (cx + 52, ey - 10), (cx + 175, ey - 46)], fill=INK)
        d.line([(cx - 135, ey + 18), (cx - 46, ey + 4)], fill=INK, width=22)
        d.line([(cx + 46, ey + 4), (cx + 135, ey + 18)], fill=INK, width=22)
        d.pieslice([cx - 118, ey - 16, cx - 56, ey + 46], 0, 180, fill=INK)
        d.pieslice([cx + 56, ey - 16, cx + 118, ey + 46], 0, 180, fill=INK)
        _draw_clenched_teeth(d, cx, cy + 100)

    elif expr == "shock_wide":
        d.polygon([(cx - 210, ey - 102), (cx - 48, ey - 134), (cx - 56, ey - 104), (cx - 216, ey - 72)], fill=INK)
        d.polygon([(cx + 210, ey - 102), (cx + 48, ey - 134), (cx + 56, ey - 104), (cx + 216, ey - 72)], fill=INK)
        for ox in (-112, 112):
            d.ellipse([cx + ox - 84, ey - 68, cx + ox + 84, ey + 100], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 16, ey - 2, cx + ox + 16, ey + 30], fill=INK)
        d.arc([cx - 58, cy + 108, cx + 58, cy + 174], 195, 345, fill=INK, width=22)

    elif expr == "shock_sweat_teeth":
        # Left scout in Dummy scene (f0348) + terrified sweat soldier in Plunger scene (f1012)
        for ox in (-112, 112):
            d.ellipse([cx + ox - 82, ey - 64, cx + ox + 82, ey + 100], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 18, ey - 2, cx + ox + 18, ey + 34], fill=INK)
        _draw_clenched_teeth(d, cx, cy + 128, w=74, h=42)
        _draw_sweat(d, cx + 225, ey - 65, scale=1.05)

    elif expr == "shock_sweat_open":
        # German Stahlhelm soldier sweating nervously as British plunger approaches (f1012!)
        for ox in (-104, 104):
            d.ellipse([cx + ox - 82, ey - 58, cx + ox + 82, ey + 106], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox + 12, ey + 4, cx + ox + 46, ey + 38], fill=INK)
        d.ellipse([cx - 32, cy + 110, cx + 32, cy + 148], fill=INK)
        _draw_sweat(d, cx + 228, ey + 40, scale=1.15)

    elif expr == "squint_grin":
        # Mischievous relaxed squint grin holding dummy head (f0348) / leaning smugly on axe!
        d.line([(cx - 165, ey - 10), (cx - 56, ey - 10)], fill=INK, width=24)
        d.line([(cx + 56, ey - 10), (cx + 165, ey - 10)], fill=INK, width=24)
        d.chord([cx - 108, cy + 52, cx + 108, cy + 156], 0, 180, fill=INK)
        d.chord([cx - 88, cy + 72, cx + 88, cy + 132], 0, 180, fill=WHITE)

    elif expr == "smug":
        d.polygon([(cx - 165, ey - 62), (cx - 48, ey - 42), (cx - 54, ey - 14), (cx - 172, ey - 32)], fill=INK)
        d.polygon([(cx + 165, ey - 72), (cx + 48, ey - 46), (cx + 54, ey - 18), (cx + 172, ey - 42)], fill=INK)
        d.line([(cx - 142, ey + 10), (cx - 46, ey + 4)], fill=INK, width=20)
        d.line([(cx + 46, ey + 4), (cx + 142, ey + 10)], fill=INK, width=20)
        d.pieslice([cx - 118, ey - 14, cx - 50, ey + 46], 0, 180, fill=INK)
        d.pieslice([cx + 50, ey - 14, cx + 118, ey + 46], 0, 180, fill=INK)
        d.arc([cx - 88, cy + 32, cx + 88, cy + 136], 15, 165, fill=INK, width=22)

    elif expr == "sly_side_smirk":
        # Inside hollow tree seat (f1835 REF!): sly side-eye smirk straight into camera!
        d.polygon([(cx - 185, ey - 88), (cx - 55, ey - 78), (cx - 60, ey - 48), (cx - 190, ey - 58)], fill=INK)
        d.polygon([(cx + 195, ey - 98), (cx + 45, ey - 54), (cx + 55, ey - 24), (cx + 205, ey - 66)], fill=INK)
        d.line([(cx - 150, ey + 8), (cx - 46, ey + 2)], fill=INK, width=24)
        d.line([(cx + 42, ey - 4), (cx + 158, ey + 6)], fill=INK, width=24)
        d.pieslice([cx - 122, ey - 16, cx - 50, ey + 52], 0, 180, fill=INK)
        d.pieslice([cx + 56, ey - 18, cx + 132, ey + 50], 0, 180, fill=INK)
        d.arc([cx - 82, cy + 48, cx + 92, cy + 156], 20, 155, fill=INK, width=24)

    elif expr == "eyes_shut_clench":
        # Night artillery firing cannon (f0420!) + Kepi officer when General slams table (f1058!)
        d.arc([cx - 162, ey - 32, cx - 42, ey + 46], 10, 170, fill=INK, width=22)
        d.arc([cx + 42, ey - 32, cx + 162, ey + 46], 10, 170, fill=INK, width=22)
        d.line([(cx - 155, ey - 54), (cx - 52, ey - 72)], fill=INK, width=20)
        d.line([(cx + 52, ey - 72), (cx + 155, ey - 54)], fill=INK, width=20)
        _draw_clenched_teeth(d, cx, cy + 104, w=78, h=46)
        _draw_sweat(d, cx + 215, ey - 25, scale=0.95)

    elif expr == "eyes_shut_tense":
        # Mini-cannon gag bracing for blast (f0475) + cringe (f1765)
        d.line([(cx - 155, ey - 30), (cx - 54, ey + 10), (cx - 155, ey + 48)], fill=INK, width=22, joint="curve")
        d.line([(cx + 155, ey - 30), (cx + 54, ey + 10), (cx + 155, ey + 48)], fill=INK, width=22, joint="curve")
        d.arc([cx - 54, cy + 92, cx + 54, cy + 148], 195, 345, fill=INK, width=22)

    elif expr == "peek_one_eye":
        # Mini-cannon gag f0486: peeks ONE cheerful eye open while other eye stays shut!
        d.ellipse([cx - 172, ey - 52, cx - 32, ey + 88], fill=WHITE, outline=INK, width=22)
        d.ellipse([cx - 118, ey + 2, cx - 82, ey + 38], fill=INK)
        d.line([(cx + 46, ey + 16), (cx + 164, ey + 16)], fill=INK, width=24)
        d.arc([cx - 72, cy + 68, cx + 72, cy + 146], 15, 165, fill=INK, width=22)

    elif expr == "happy_proud":
        # Mini-cannon f0490 / lantern soldier grinning brightly!
        d.arc([cx - 165, ey - 34, cx - 45, ey + 46], 190, 350, fill=INK, width=24)
        d.arc([cx + 45, ey - 34, cx + 165, ey + 46], 190, 350, fill=INK, width=24)
        d.chord([cx - 118, cy + 48, cx + 118, cy + 178], 0, 180, fill=WHITE, outline=INK, width=20)

    elif expr == "lantern_eager":
        # Night saw left soldier holding lantern (f0528 REF!): huge wide eyes + eager toothy smile!
        for ox in (-104, 104):
            d.ellipse([cx + ox - 76, ey - 62, cx + ox + 76, ey + 90], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 20, ey - 6, cx + ox + 20, ey + 34], fill=INK)
        d.chord([cx - 108, cy + 64, cx + 108, cy + 166], 0, 180, fill=WHITE, outline=INK, width=18)
        d.line([(cx - 98, cy + 114), (cx + 98, cy + 114)], fill=INK, width=10)

    elif expr == "tired_sigh":
        # Inside cramped tree seat f1790: heavy droopy eyelids + sighing small mouth
        d.line([(cx - 155, ey - 28), (cx - 48, ey - 48)], fill=INK, width=20)
        d.line([(cx + 48, ey - 48), (cx + 155, ey - 28)], fill=INK, width=20)
        d.line([(cx - 142, ey + 6), (cx - 48, ey + 14)], fill=INK, width=22)
        d.line([(cx + 48, ey + 14), (cx + 142, ey + 6)], fill=INK, width=22)
        d.pieslice([cx - 118, ey - 8, cx - 58, ey + 44], 0, 180, fill=INK)
        d.pieslice([cx + 58, ey - 8, cx + 118, ey + 44], 0, 180, fill=INK)
        d.line([(cx - 46, cy + 106), (cx + 46, cy + 98)], fill=INK, width=20)

    elif expr == "focus_bino":
        d.arc([cx - 48, cy + 68, cx + 48, cy + 124], 195, 345, fill=INK, width=18)

    elif expr == "officer_deadpan":
        # Bunker war-map officers (f0925 REF!): serious furrowed flat lids + short flat frown
        d.polygon([(cx - 165, ey - 58), (cx - 42, ey - 42), (cx - 48, ey - 16), (cx - 170, ey - 32)], fill=INK)
        d.polygon([(cx + 165, ey - 58), (cx + 42, ey - 42), (cx + 48, ey - 16), (cx + 170, ey - 32)], fill=INK)
        d.line([(cx - 142, ey + 8), (cx - 48, ey + 8)], fill=INK, width=22)
        d.line([(cx + 48, ey + 8), (cx + 142, ey + 8)], fill=INK, width=22)
        d.pieslice([cx - 114, ey - 10, cx - 60, ey + 42], 0, 180, fill=INK)
        d.pieslice([cx + 60, ey - 10, cx + 114, ey + 42], 0, 180, fill=INK)
        d.line([(cx - 44, cy + 92), (cx + 44, cy + 92)], fill=INK, width=18)

    elif expr == "general_furious":
        d.polygon([(cx - 195, ey - 92), (cx - 32, ey - 24), (cx - 46, ey + 12), (cx - 208, ey - 52)], fill=INK)
        d.polygon([(cx + 195, ey - 92), (cx + 32, ey - 24), (cx + 46, ey + 12), (cx + 208, ey - 52)], fill=INK)
        d.ellipse([cx - 126, ey - 4, cx - 54, ey + 68], fill=INK)
        d.ellipse([cx + 54, ey - 4, cx + 126, ey + 68], fill=INK)
        d.ellipse([cx - 118, cy + 56, cx + 118, cy + 206], fill=(92, 28, 34, 255), outline=INK, width=20)
        d.chord([cx - 78, cy + 130, cx + 78, cy + 198], 180, 360, fill=(158, 56, 62, 255))
        _draw_mustache(d, cx, cy)

    elif expr == "general_slam_teeth":
        # Table-slam f1058 REF!: furious clenched white teeth visible right under horseshoe mustache!
        d.polygon([(cx - 195, ey - 92), (cx - 32, ey - 24), (cx - 46, ey + 12), (cx - 208, ey - 52)], fill=INK)
        d.polygon([(cx + 195, ey - 92), (cx + 32, ey - 24), (cx + 46, ey + 12), (cx + 208, ey - 52)], fill=INK)
        d.ellipse([cx - 126, ey - 4, cx - 54, ey + 68], fill=INK)
        d.ellipse([cx + 54, ey - 4, cx + 126, ey + 68], fill=INK)
        _draw_clenched_teeth(d, cx, cy + 148, w=96, h=48)
        _draw_mustache(d, cx, cy, y_off=190)

    elif expr == "dummy_smile":
        # Painted crude happy decoy head on stick (f0348 REF!)
        d.arc([cx - 160, ey - 108, cx - 40, ey - 32], 195, 345, fill=INK, width=20)
        d.arc([cx + 40, ey - 108, cx + 160, ey - 32], 195, 345, fill=INK, width=20)
        d.ellipse([cx - 132, ey - 16, cx - 64, ey + 52], fill=INK)
        d.ellipse([cx + 64, ey - 16, cx + 132, ey + 52], fill=INK)
        d.ellipse([cx - 118, ey - 4, cx - 98, ey + 16], fill=WHITE)
        d.ellipse([cx + 78, ey - 4, cx + 98, ey + 16], fill=WHITE)
        d.chord([cx - 175, cy + 28, cx + 175, cy + 168], 5, 175, fill=WHITE, outline=INK, width=18)
        for tx in range(cx - 130, cx + 135, 34):
            d.line([(tx, cy + 92), (tx, cy + 158)], fill=INK, width=10)

    elif expr == "bandage_sniper_face":
        # HERO Bandage Sniper Extreme Close-Up (f1260 REF!): white wrapped bandage bands + dark oval eye cutout
        # + intense sharp eyes with GLOWING CYAN IRIS & 4-point white anime sparkle!
        im = Image.new("RGBA", (1024, 1024), (242, 245, 250, 255))
        d = ImageDraw.Draw(im)
        # Diagonal bandage wrap seam lines
        for by in range(80, 980, 95):
            d.line([(0, by), (1024, by + 58)], fill=(195, 204, 218, 255), width=16)
            d.line([(0, by + 10), (1024, by + 68)], fill=(160, 172, 192, 255), width=6)
        # Dark slate oval eye-window cutout
        d.rounded_rectangle([140, 285, 885, 650], radius=165, fill=(78, 92, 114, 255), outline=INK, width=28)
        # Left sharp glowing cyan eye (hero focal!)
        d.polygon([(210, 415), (470, 455), (460, 495), (200, 452)], fill=INK)  # Fierce brow
        d.ellipse([245, 470, 465, 575], fill=(240, 252, 255, 255), outline=INK, width=18)
        d.ellipse([295, 474, 425, 574], fill=(42, 218, 255, 255))
        d.ellipse([334, 502, 386, 550], fill=(10, 46, 84, 255))
        # Right shadowed intense eye
        d.polygon([(555, 455), (815, 420), (822, 460), (562, 495)], fill=INK)
        d.ellipse([560, 480, 775, 580], fill=(116, 134, 152, 255), outline=INK, width=18)
        d.ellipse([615, 486, 725, 578], fill=(32, 68, 86, 255))
        d.ellipse([650, 512, 690, 552], fill=(12, 24, 34, 255))
        # Glowing 4-point white anime star glint right over left cyan eye!
        gx, gy = 355, 505
        d.polygon([(gx, gy - 115), (gx + 24, gy - 24), (gx + 115, gy), (gx + 24, gy + 24),
                   (gx, gy + 115), (gx - 24, gy + 24), (gx - 115, gy), (gx - 24, gy - 24)],
                  fill=(255, 255, 255, 255))

    save_tex(im, name, (1024, 1024))


def add_mottled_cloth_grain(im, base_rgb, amount=14, seed=42):
    rng = random.Random(seed)
    ov = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for _ in range(900):
        x, y = rng.randint(0, 255), rng.randint(0, 255)
        r = rng.randint(4, 18)
        delta = rng.randint(-amount, amount)
        c = tuple(max(0, min(255, base_rgb[k] + delta)) for k in range(3)) + (42,)
        od.ellipse([x - r, y - r, x + r, y + r], fill=c)
    ov = ov.filter(ImageFilter.GaussianBlur(3)).resize(im.size, Image.Resampling.BILINEAR)
    return Image.alpha_composite(im, ov)


def make_uniform_tex(name, style="british"):
    W, H = 1024, 1024
    if style == "british":
        base, pock, pouch, buck = (206, 168, 52), (182, 144, 42), (168, 130, 38), (232, 204, 96)
    elif style == "british_olive":
        # Slightly olive-khaki variant for Dummy scene left soldier (f0348!)
        base, pock, pouch, buck = (128, 142, 62), (108, 122, 50), (96, 104, 46), (218, 198, 92)
    elif style == "german":
        base, pock, pouch, buck = (112, 126, 136), (96, 108, 118), (62, 68, 76), (188, 198, 206)
    elif style == "officer_kepi":
        # Bunker German Officer coat with red vertical trim & brass belt (f0925 & f1058 REF!)
        base, pock, pouch, buck = (106, 120, 134), (88, 102, 114), (92, 72, 48), (232, 194, 56)
    else:  # general
        base, pock, pouch, buck = (78, 98, 116), (64, 82, 98), (52, 58, 68), (242, 198, 48)

    im = Image.new("RGBA", (W, H), base + (255,))
    im = add_mottled_cloth_grain(im, base, amount=18, seed=hash(name) & 0xFFFF)
    d = ImageDraw.Draw(im)
    cx = 512

    if style == "general":
        d.polygon([(cx - 315, 0), (cx + 315, 0), (cx + 165, 210), (cx + 10, 415), (cx - 165, 210)],
                  fill=(184, 28, 36, 255), outline=INK)
        d.line([(cx - 315, 0), (cx - 165, 210), (cx + 10, 415), (cx + 165, 210), (cx + 315, 0)], fill=INK, width=22, joint="curve")
        d.line([(cx + 68, 355), (cx + 68, 975)], fill=(176, 30, 38, 255), width=22)
        d.line([(cx + 82, 355), (cx + 82, 975)], fill=INK, width=12)
        d.rectangle([0, 562, W, 658], fill=pouch + (255,), outline=INK, width=18)
        d.rectangle([cx - 52, 548, cx + 52, 668], fill=buck + (255,), outline=INK, width=18)
        d.rectangle([cx - 24, 574, cx + 24, 642], fill=pouch + (255,), outline=INK, width=12)
        for by in (368, 472, 732, 834):
            for bx in (cx - 108, cx + 108):
                d.ellipse([bx - 32, by - 32, bx + 32, by + 32], fill=buck + (255,), outline=INK, width=15)
                d.ellipse([bx - 14, by - 16, bx - 2, by - 4], fill=(255, 248, 204, 255))
        for px0, px1 in [(cx - 226, cx - 108), (cx + 108, cx + 226)]:
            d.rectangle([px0, 712, px1, 836], fill=pock + (255,), outline=INK, width=16)
            d.line([(px0, 750), (px1, 750)], fill=INK, width=14)
    elif style == "officer_kepi":
        # Red center coat edge + single brass button line + brown leather belt + gold buckle!
        d.line([(cx + 14, 20), (cx + 14, 985)], fill=(176, 36, 44, 255), width=20)
        d.line([(cx + 28, 20), (cx + 28, 985)], fill=INK, width=12)
        for by in (170, 320, 460, 730, 860):
            d.ellipse([cx - 22, by - 22, cx + 22, by + 22], fill=buck + (255,), outline=INK, width=13)
        d.rectangle([0, 540, W, 636], fill=pouch + (255,), outline=INK, width=18)
        d.rectangle([cx - 48, 530, cx + 48, 646], fill=buck + (255,), outline=INK, width=16)
        d.rectangle([cx - 22, 558, cx + 22, 620], fill=pouch + (255,), outline=INK, width=10)
    else:
        d.line([(cx, 30), (cx, 990)], fill=INK, width=16)
        for by in (250, 392, 785):
            d.ellipse([cx - 22, by - 22, cx + 22, by + 22], fill=pock + (255,), outline=INK, width=13)
        for px0, px1 in [(cx - 210, cx - 44), (cx + 44, cx + 210)]:
            d.rectangle([px0, 138, px1, 324], fill=pock + (255,), outline=INK, width=18)
            d.polygon([(px0, 138), (px1, 138), (px1, 198), ((px0 + px1) // 2, 228), (px0, 198)],
                      fill=pock + (255,), outline=INK)
            d.line([(px0, 198), ((px0 + px1) // 2, 228), (px1, 198)], fill=INK, width=16)
            d.ellipse([((px0 + px1) // 2) - 14, 182, ((px0 + px1) // 2) + 14, 210], fill=buck + (255,), outline=INK, width=10)
            d.rectangle([px0, 682, px1, 856], fill=pock + (255,), outline=INK, width=18)
            d.line([(px0, 734), (px1, 734)], fill=INK, width=16)
            d.ellipse([((px0 + px1) // 2) - 14, 758, ((px0 + px1) // 2) + 14, 786], fill=buck + (255,), outline=INK, width=10)
        d.rectangle([0, 488, W, 616], fill=pouch + (255,), outline=INK, width=18)
        for ox in (-254, -180, -106, 46, 120, 194):
            d.rectangle([cx + ox, 468, cx + ox + 64, 634], fill=pouch + (255,), outline=INK, width=17)
            d.line([(cx + ox, 526), (cx + ox + 64, 526)], fill=INK, width=14)
            d.ellipse([cx + ox + 21, 496, cx + ox + 43, 518], fill=buck + (255,), outline=INK, width=10)
        d.rectangle([cx - 44, 492, cx + 44, 610], fill=buck + (255,), outline=INK, width=18)
        d.rectangle([cx - 20, 518, cx + 20, 586], fill=pouch + (255,), outline=INK, width=12)

    save_tex(im, name, (1024, 1024))


def make_war_map_tex():
    """Crisp parchment WW1 tactical trench war map for underground bunker table (f0925 & f1058 REF!)."""
    im = Image.new("RGB", (1024, 1024), (242, 232, 206))
    d = ImageDraw.Draw(im)
    # Subtle grid lines
    for g in range(64, 1024, 128):
        d.line([(g, 32), (g, 992)], fill=(212, 198, 170), width=3)
        d.line([(32, g), (992, g)], fill=(212, 198, 170), width=3)
    d.rectangle([36, 36, 988, 988], outline=(112, 86, 58), width=8)
    # Red & blue zig-zag trench front lines!
    pts_b = [(310 + int(24 * math.sin(i * 0.9)), 80 + i * 76) for i in range(12)]
    pts_r = [(710 + int(24 * math.cos(i * 0.85)), 80 + i * 76) for i in range(12)]
    d.line(pts_b, fill=(58, 98, 172), width=10, joint="curve")
    d.line(pts_r, fill=(186, 48, 44), width=10, joint="curve")
    # Center target circle around the tree!
    d.ellipse([462, 462, 562, 562], outline=(186, 48, 44), width=7)
    # Compass rose bottom-right
    rx, ry = 855, 855
    d.ellipse([rx - 62, ry - 62, rx + 62, ry + 62], outline=(94, 72, 48), width=5)
    d.polygon([(rx, ry - 68), (rx + 14, ry), (rx, ry + 68), (rx - 14, ry)], fill=(94, 72, 48))
    d.polygon([(rx - 68, ry), (rx, ry + 14), (rx + 68, ry), (rx, ry - 14)], fill=(142, 112, 78))
    save_tex(im, "war_map.png")


def main():
    exprs = [
        "angry", "shock_wide", "shock_sweat_teeth", "shock_sweat_open",
        "squint_grin", "smug", "sly_side_smirk", "eyes_shut_clench",
        "eyes_shut_tense", "peek_one_eye", "happy_proud", "lantern_eager",
        "tired_sigh", "focus_bino", "officer_deadpan", "general_furious",
        "general_slam_teeth", "dummy_smile", "bandage_sniper_face",
    ]
    for ex in exprs:
        make_face_tex(f"face_{ex}.png", ex)

    for st in ("british", "british_olive", "german", "officer_kepi", "general"):
        make_uniform_tex(f"uni_{st}.png", st)

    make_war_map_tex()
    print("V6_MOVIE_TEXTURES_OK:", len(os.listdir(TEX_DIR)), "files")


if __name__ == "__main__":
    main()

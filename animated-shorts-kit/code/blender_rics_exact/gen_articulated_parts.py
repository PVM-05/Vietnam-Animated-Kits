"""Generate V2 modular high-res 2D Ricks-Clips character parts (separate torso, articulated legs,
expressive heads, visor-cap officers, bareheaded interior scout, fluttering-scarf sniper,
red-collar general, and animated steam puffs) so Blender can animate REAL body leans, striding
walks, sitting side-profile poses, and exact 3D tool grip contact.
Output: e:\\Animation\\animated-shorts-kit\\code\\blender_rics_exact\\parts\\*.png
"""
import os
import math
from PIL import Image, ImageDraw

OUT_DIR = r"e:\Animation\animated-shorts-kit\code\blender_rics_exact\parts"
os.makedirs(OUT_DIR, exist_ok=True)

INK = (20, 14, 24, 255)
WHITE = (252, 249, 244, 255)
SHADE_L = (234, 229, 224, 255)
SWEAT_C = (165, 225, 255, 255)


def new_cv(w=512, h=512):
    im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def save_cv(im, name, w=512, h=512):
    out = im.resize((w, h), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, name))


def draw_brodie_helmet(d, cx, cy, R, rim_tilt=0.0):
    col = (122, 134, 62, 255)
    dark = (88, 98, 44, 255)
    hi = (176, 186, 102, 255)
    dome = [cx - R * 0.90, cy - R * 1.18, cx + R * 0.90, cy + R * 0.25]
    d.pieslice(dome, 180, 360, fill=col, outline=INK, width=14)
    d.arc([cx - R * 0.72, cy - R * 1.04, cx + R * 0.45, cy - R * 0.08], 195, 265, fill=hi, width=12)
    brim = [cx - R * 1.38, cy - R * 0.56 + rim_tilt, cx + R * 1.38, cy - R * 0.22 - rim_tilt]
    d.ellipse(brim, fill=dark, outline=INK, width=14)
    d.line([(cx - R * 1.30, cy - R * 0.39), (cx + R * 1.30, cy - R * 0.39)], fill=col, width=7)


def draw_stahlhelm(d, cx, cy, R):
    col = (116, 130, 136, 255)
    dark = (76, 88, 94, 255)
    hi = (164, 178, 186, 255)
    d.pieslice([cx - R * 1.02, cy - R * 1.16, cx + R * 1.02, cy + R * 0.28], 180, 360, fill=col, outline=INK, width=14)
    d.polygon([
        (cx - R * 1.02, cy - R * 0.44),
        (cx - R * 1.24, cy - R * 0.14),
        (cx - R * 0.92, cy - R * 0.14),
        (cx - R * 0.84, cy - R * 0.38),
    ], fill=dark, outline=INK)
    d.polygon([
        (cx + R * 1.02, cy - R * 0.44),
        (cx + R * 1.24, cy - R * 0.14),
        (cx + R * 0.92, cy - R * 0.14),
        (cx + R * 0.84, cy - R * 0.38),
    ], fill=dark, outline=INK)
    d.line([(cx - R * 1.24, cy - R * 0.14), (cx - R * 1.02, cy - R * 0.44)], fill=INK, width=12)
    d.line([(cx + R * 1.24, cy - R * 0.14), (cx + R * 1.02, cy - R * 0.44)], fill=INK, width=12)
    d.line([(cx - R * 1.16, cy - R * 0.28), (cx + R * 1.16, cy - R * 0.28)], fill=INK, width=12)
    d.arc([cx - R * 0.80, cy - R * 1.00, cx + R * 0.30, cy - R * 0.08], 200, 265, fill=hi, width=10)
    d.ellipse([cx + R * 0.36, cy - R * 0.48, cx + R * 0.54, cy - R * 0.30], fill=dark, outline=INK, width=8)


def draw_visor_cap(d, cx, cy, R):
    """WW1 German Officer peaked cap (Schirmmütze) matching r09_bunker_map.jpg!"""
    top_c = (128, 138, 144, 255)
    band_c = (176, 56, 56, 255)
    visor_c = (38, 42, 48, 255)
    # Crown
    d.rounded_rectangle([cx - R * 1.02, cy - R * 1.08, cx + R * 1.02, cy - R * 0.46], radius=40, fill=top_c, outline=INK, width=13)
    # Red hat band
    d.rectangle([cx - R * 0.92, cy - R * 0.62, cx + R * 0.92, cy - R * 0.38], fill=band_c, outline=INK, width=11)
    # Small cockade dot
    d.ellipse([cx - 16, cy - R * 0.56, cx + 16, cy - R * 0.42], fill=(238, 232, 210, 255), outline=INK, width=6)
    # Black visor peak
    d.chord([cx - R * 1.08, cy - R * 0.48, cx + R * 1.08, cy - R * 0.16], 180, 360, fill=visor_c, outline=INK, width=12)


def draw_pickelhaube(d, cx, cy, R):
    col = (44, 52, 62, 255)
    gold = (224, 184, 56, 255)
    hi = (104, 118, 134, 255)
    # Glossy helmet dome
    d.pieslice([cx - R * 0.98, cy - R * 1.14, cx + R * 0.98, cy + R * 0.24], 180, 360, fill=col, outline=INK, width=14)
    d.arc([cx - R * 0.78, cy - R * 0.96, cx + R * 0.20, cy - R * 0.05], 200, 265, fill=hi, width=12)
    # Gold brim trim
    d.rectangle([cx - R * 1.08, cy - R * 0.48, cx + R * 1.08, cy - R * 0.32], fill=gold, outline=INK, width=11)
    # Tall sharp brass spike
    d.polygon([(cx - 46, cy - R * 1.08), (cx + 46, cy - R * 1.08), (cx, cy - R * 2.08)], fill=gold, outline=INK)
    d.line([(cx - 46, cy - R * 1.08), (cx, cy - R * 2.08), (cx + 46, cy - R * 1.08)], fill=INK, width=13)
    d.ellipse([cx - 56, cy - R * 1.18, cx + 56, cy - R * 0.94], fill=gold, outline=INK, width=11)


def draw_head_base(d, cx, cy, R, fill=WHITE, shade=SHADE_L):
    d.ellipse([cx - R, cy - R * 0.94, cx + R, cy + R * 0.94], fill=fill, outline=INK, width=16)
    d.arc([cx - R + 10, cy - R * 0.94 + 10, cx + R - 10, cy + R * 0.94 - 10], 25, 115, fill=shade, width=18)


def draw_face(d, cx, cy, expr, sweat=False, look_x=0):
    ex = cx + look_x
    ey = cy - 22
    if expr == "angry":
        d.line([(ex - 86, ey - 32), (ex - 20, ey - 10)], fill=INK, width=16)
        d.line([(ex + 86, ey - 32), (ex + 20, ey - 10)], fill=INK, width=16)
        d.ellipse([ex - 58, ey - 6, ex - 24, ey + 24], fill=INK)
        d.ellipse([ex + 24, ey - 6, ex + 58, ey + 24], fill=INK)
        d.rounded_rectangle([ex - 56, cy + 44, ex + 56, cy + 94], radius=16, fill=WHITE, outline=INK, width=11)
        d.line([(ex - 50, cy + 69), (ex + 50, cy + 69)], fill=INK, width=8)
        for tx in (-26, 0, 26):
            d.line([(ex + tx, cy + 46), (ex + tx, cy + 92)], fill=INK, width=7)
    elif expr == "squint_strain":
        # Eyes squeezed shut + clenched teeth (cannon firing & heavy sawing in r06/r07!)
        d.line([(ex - 78, ey - 24), (ex - 20, ey - 16)], fill=INK, width=14)
        d.line([(ex + 20, ey - 16), (ex + 78, ey - 24)], fill=INK, width=14)
        d.arc([ex - 72, ey - 8, ex - 22, ey + 22], 0, 180, fill=INK, width=13)
        d.arc([ex + 22, ey - 8, ex + 72, ey + 22], 0, 180, fill=INK, width=13)
        d.rounded_rectangle([ex - 52, cy + 40, ex + 52, cy + 88], radius=14, fill=WHITE, outline=INK, width=11)
        d.line([(ex - 46, cy + 64), (ex + 46, cy + 64)], fill=INK, width=7)
        for tx in (-22, 0, 22):
            d.line([(ex + tx, cy + 42), (ex + tx, cy + 86)], fill=INK, width=7)
    elif expr == "deadpan":
        d.line([(ex - 78, ey - 22), (ex - 20, ey - 22)], fill=INK, width=14)
        d.line([(ex + 20, ey - 22), (ex + 78, ey - 22)], fill=INK, width=14)
        d.pieslice([ex - 64, ey - 4, ex - 26, ey + 28], 0, 180, fill=INK)
        d.pieslice([ex + 26, ey - 4, ex + 64, ey + 28], 0, 180, fill=INK)
        d.line([(ex - 28, cy + 62), (ex + 28, cy + 56)], fill=INK, width=12)
    elif expr == "smug":
        d.line([(ex - 80, ey - 22), (ex - 22, ey - 16)], fill=INK, width=13)
        d.line([(ex + 22, ey - 26), (ex + 80, ey - 14)], fill=INK, width=13)
        d.pieslice([ex - 64, ey - 4, ex - 24, ey + 28], 0, 180, fill=INK)
        d.pieslice([ex + 24, ey - 4, ex + 64, ey + 28], 0, 180, fill=INK)
        d.arc([ex - 54, cy + 22, ex + 54, cy + 86], 15, 165, fill=INK, width=13)
    elif expr == "grin":
        # Mischievous toothy grin (r05 British soldier raising dummy head!)
        d.line([(ex - 76, ey - 22), (ex - 20, ey - 18)], fill=INK, width=13)
        d.line([(ex + 20, ey - 22), (ex + 76, ey - 18)], fill=INK, width=13)
        d.pieslice([ex - 60, ey - 4, ex - 24, ey + 26], 0, 180, fill=INK)
        d.pieslice([ex + 24, ey - 4, ex + 60, ey + 26], 0, 180, fill=INK)
        d.chord([ex - 62, cy + 28, ex + 62, cy + 92], 0, 180, fill=WHITE, outline=INK, width=11)
    elif expr == "shock":
        for ox in (-44, 44):
            d.ellipse([ex + ox - 32, ey - 26, ex + ox + 32, ey + 36], fill=WHITE, outline=INK, width=11)
            d.ellipse([ex + ox - 10, ey - 4, ex + ox + 10, ey + 16], fill=INK)
        d.ellipse([ex - 24, cy + 44, ex + 24, cy + 88], fill=INK)
    elif expr == "nervous":
        # Wide worried eyes + small frown + big sweat drop (r07, r09, r10!)
        for ox in (-42, 42):
            d.ellipse([ex + ox - 30, ey - 24, ex + ox + 30, ey + 34], fill=WHITE, outline=INK, width=11)
            d.ellipse([ex + ox - 9, ey - 4, ex + ox + 9, ey + 14], fill=INK)
        d.arc([ex - 36, cy + 56, ex + 36, cy + 96], 200, 340, fill=INK, width=11)
        sweat = True
    elif expr == "happy_beam":
        # Big beaming happy closed-eye smile (16s British commander sitting on ammo crate!)
        d.arc([ex - 76, ey - 24, ex - 22, ey + 18], 190, 350, fill=INK, width=13)
        d.arc([ex + 22, ey - 24, ex + 76, ey + 18], 190, 350, fill=INK, width=13)
        d.chord([ex - 68, cy + 20, ex + 68, cy + 98], 0, 180, fill=WHITE, outline=INK, width=12)
    elif expr == "focus_stare":
        # Clean intense squinting eyes (for looking through REAL 3D binoculars in 24s — ZERO painted 2D squares!)
        d.line([(ex - 82, ey - 28), (ex - 18, ey - 14)], fill=INK, width=14)
        d.line([(ex + 18, ey - 14), (ex + 82, ey - 28)], fill=INK, width=14)
        d.ellipse([ex - 54, ey - 6, ex - 22, ey + 24], fill=INK)
        d.ellipse([ex + 22, ey - 6, ex + 54, ey + 24], fill=INK)
        d.arc([ex - 32, cy + 54, ex + 32, cy + 92], 200, 340, fill=INK, width=11)
    elif expr == "bino_eyes":
        # Middle German soldier looking through binoculars up to his eyes (r08!)
        d.rounded_rectangle([ex - 96, ey - 32, ex - 10, ey + 40], radius=24, fill=(72, 76, 82, 255), outline=INK, width=12)
        d.rounded_rectangle([ex + 10, ey - 32, ex + 96, ey + 40], radius=24, fill=(72, 76, 82, 255), outline=INK, width=12)
        d.rectangle([ex - 16, ey - 6, ex + 16, ey + 12], fill=(120, 128, 138, 255), outline=INK, width=8)
        d.ellipse([ex - 78, ey - 14, ex - 28, ey + 24], fill=(104, 114, 124, 255))
        d.ellipse([ex + 28, ey - 14, ex + 78, ey + 24], fill=(104, 114, 124, 255))
        d.arc([ex - 34, cy + 54, ex + 34, cy + 92], 200, 340, fill=INK, width=11)
    elif expr == "ko":
        for ox in (-46, 46):
            d.line([(ex + ox - 24, ey - 20), (ex + ox + 24, ey + 24)], fill=INK, width=13)
            d.line([(ex + ox - 24, ey + 24), (ex + ox + 24, ey - 20)], fill=INK, width=13)
        d.arc([ex - 44, cy + 56, ex + 44, cy + 98], 195, 345, fill=INK, width=12)
    elif expr == "general_furious":
        d.line([(ex - 88, ey - 40), (ex - 16, ey - 8)], fill=INK, width=18)
        d.line([(ex + 88, ey - 40), (ex + 16, ey - 8)], fill=INK, width=18)
        d.ellipse([ex - 54, ey - 2, ex - 22, ey + 28], fill=INK)
        d.ellipse([ex + 22, ey - 2, ex + 54, ey + 28], fill=INK)
        # Bushy handlebar mustache + yelling open mouth!
        d.chord([ex - 88, cy + 20, ex + 88, cy + 96], 185, 355, fill=(58, 56, 62, 255), outline=INK, width=11)
        d.ellipse([ex - 44, cy + 58, ex + 44, cy + 102], fill=(92, 34, 38, 255), outline=INK, width=10)
    elif expr == "general_stern":
        d.line([(ex - 84, ey - 34), (ex - 18, ey - 10)], fill=INK, width=16)
        d.line([(ex + 84, ey - 34), (ex + 18, ey - 10)], fill=INK, width=16)
        d.ellipse([ex - 54, ey - 2, ex - 22, ey + 26], fill=INK)
        d.ellipse([ex + 22, ey - 2, ex + 54, ey + 26], fill=INK)
        d.chord([ex - 82, cy + 20, ex + 82, cy + 86], 185, 355, fill=(52, 50, 56, 255), outline=INK, width=10)
        d.rounded_rectangle([ex - 50, cy + 58, ex + 50, cy + 96], radius=12, fill=WHITE, outline=INK, width=10)
        d.line([(ex - 44, cy + 77), (ex + 44, cy + 77)], fill=INK, width=7)
    elif expr == "dummy":
        d.ellipse([ex - 52, ey - 10, ex - 26, ey + 18], fill=INK)
        d.ellipse([ex + 26, ey - 10, ex + 52, ey + 18], fill=INK)
        d.arc([ex - 72, ey - 46, ex - 18, ey - 12], 200, 340, fill=INK, width=10)
        d.arc([ex + 18, ey - 46, ex + 72, ey - 12], 200, 340, fill=INK, width=10)
        # Wide goofy painted wooden teeth grin (r05!)
        d.chord([ex - 78, cy + 24, ex + 78, cy + 96], 0, 180, fill=WHITE, outline=INK, width=11)
        for tx in (-48, -24, 0, 24, 48):
            d.line([(ex + tx, cy + 56), (ex + tx, cy + 90)], fill=INK, width=7)

    if sweat:
        sx = cx + 128 if look_x <= 0 else cx - 128
        sy = cy - 62
        d.polygon([(sx, sy - 46), (sx - 26, sy + 14), (sx + 26, sy + 14)], fill=SWEAT_C, outline=INK)
        d.ellipse([sx - 26, sy - 6, sx + 26, sy + 42], fill=SWEAT_C, outline=INK, width=10)
        d.polygon([(sx, sy - 38), (sx - 20, sy + 12), (sx + 20, sy + 12)], fill=SWEAT_C)


def draw_torso_only(name, uniform="british"):
    """Draw ONLY the bean torso (NO baked legs or arms!) so Blender pivots legs & arms independently!"""
    im, d = new_cv(512, 512)
    cx = 512
    tx0, ty0, tx1, ty1 = cx - 140, 160, cx + 140, 820
    if uniform == "british":
        base = (196, 166, 74, 255)
        shade = (158, 130, 52, 255)
        pouch = (162, 134, 54, 255)
        pock = (176, 148, 64, 255)
        buckle = (218, 194, 108, 255)
    elif uniform == "british_green":
        base = (128, 148, 72, 255)
        shade = (96, 114, 50, 255)
        pouch = (106, 122, 58, 255)
        pock = (114, 132, 64, 255)
        buckle = (196, 174, 92, 255)
    elif uniform == "german":
        base = (128, 142, 148, 255)
        shade = (92, 104, 110, 255)
        pouch = (74, 78, 84, 255)
        pock = (108, 120, 128, 255)
        buckle = (198, 206, 212, 255)
    elif uniform == "general":
        base = (104, 124, 136, 255)
        shade = (72, 88, 100, 255)
        pouch = (62, 50, 40, 255)
        pock = (88, 106, 118, 255)
        buckle = (232, 194, 68, 255)
    elif uniform == "sniper":
        base = (242, 240, 236, 255)
        shade = (206, 204, 202, 255)
        pouch = (138, 104, 66, 255)
        pock = (146, 108, 72, 255)
        buckle = (206, 186, 134, 255)

    d.rounded_rectangle([tx0, ty0, tx1, ty1], radius=136, fill=base, outline=INK, width=22)
    # Right side cel shadow
    d.pieslice([tx0, ty0, tx1, ty1], 295, 65, fill=shade)
    d.rounded_rectangle([tx0, ty0, tx1, ty1], radius=136, fill=None, outline=INK, width=22)

    if uniform == "general":
        # Red imperial collar scarf + double gold buttons matching r17c_end2.jpg!
        d.polygon([(cx - 88, ty0 + 14), (cx + 88, ty0 + 14), (cx, ty0 + 205)], fill=(182, 42, 46, 255), outline=INK)
        d.line([(cx - 88, ty0 + 14), (cx, ty0 + 205), (cx + 88, ty0 + 14)], fill=INK, width=12)
        for gy in (ty0 + 235, ty0 + 320):
            for gx in (cx - 56, cx + 56):
                d.ellipse([gx - 18, gy - 18, gx + 18, gy + 18], fill=buckle, outline=INK, width=9)
    else:
        d.line([(cx, ty0 + 24), (cx, ty1 - 24)], fill=INK, width=9)
        for px0, px1 in [(cx - 108, cx - 22), (cx + 22, cx + 108)]:
            d.rectangle([px0, ty0 + 70, px1, ty0 + 195], fill=pock, outline=INK, width=10)
            d.line([(px0, ty0 + 106), (px1, ty0 + 106)], fill=INK, width=9)
            d.rectangle([px0, ty0 + 440, px1, ty0 + 565], fill=pock, outline=INK, width=10)
            d.line([(px0, ty0 + 478), (px1, ty0 + 478)], fill=INK, width=9)
        for by in (ty0 + 150, ty0 + 255, ty0 + 530):
            d.ellipse([cx - 10, by - 10, cx + 10, by + 10], fill=INK)

    # Belt & ammo pouches
    belt_y0, belt_y1 = ty0 + 325, ty0 + 412
    d.rectangle([tx0 + 12, belt_y0, tx1 - 12, belt_y1], fill=pouch, outline=INK, width=12)
    for ox in (-118, -72, 34, 80):
        d.rectangle([cx + ox, belt_y0 - 16, cx + ox + 40, belt_y1 + 14], fill=pouch, outline=INK, width=10)
    d.rectangle([cx - 26, belt_y0 - 8, cx + 26, belt_y1 + 8], fill=buckle, outline=INK, width=10)
    save_cv(im, name, 512, 512)


def draw_leg_part(name, bent=False):
    """Single crisp black stick leg starting at very top edge (y=10) so zero gap below torso!"""
    im, d = new_cv(256, 512)
    cx = 256
    if not bent:
        d.line([(cx, 10), (cx, 940)], fill=INK, width=34)
        d.line([(cx, 940), (cx - 95, 965)], fill=INK, width=32)
    else:
        # Bent bracing / sitting / marching leg!
        d.line([(cx, 10), (cx - 115, 470), (cx - 42, 935)], fill=INK, width=34)
        d.line([(cx - 42, 935), (cx - 142, 960)], fill=INK, width=32)
    save_cv(im, name, 256, 512)


def draw_arm_part(name, style="straight"):
    """Single crisp black stick arm with round cartoon hand dot pivoting at center (256,256)."""
    im, d = new_cv(512, 512)
    cx, cy = 512, 512
    if style == "straight":
        d.line([(cx, cy), (cx - 320, cy)], fill=INK, width=32)
        d.ellipse([cx - 355, cy - 35, cx - 285, cy + 35], fill=INK)
    elif style == "reach_up":
        d.line([(cx, cy), (cx - 170, cy - 120), (cx - 290, cy - 290)], fill=INK, width=32)
        d.ellipse([cx - 325, cy - 325, cx - 255, cy - 255], fill=INK)
    elif style == "curved_bino":
        # Both arms curving gracefully forward to hold binoculars (r16_inside_seat.jpg!)
        d.line([(cx, cy + 30), (cx - 180, cy + 25), (cx - 340, cy - 110)], fill=INK, width=30)
        d.ellipse([cx - 375, cy - 145, cx - 305, cy - 75], fill=INK)
    elif style == "hip":
        d.line([(cx, cy), (cx + 120, cy + 120), (cx + 25, cy + 260)], fill=INK, width=32)
        d.ellipse([cx - 5, cy + 230, cx + 55, cy + 290], fill=INK)
    save_cv(im, name, 512, 512)


def draw_head_part(name, helmet, expr, sweat=False, look_x=0):
    im, d = new_cv(512, 512)
    cx, cy, R = 512, 580, 224
    if helmet == "sniper_hood":
        # White draped hood + fluttering scarf ribbon + glowing cyan anime eye (r12_sniper_aim.jpg!)
        # Fluttering tail ribbon on left
        d.polygon([(cx - 165, cy + 40), (cx - 390, cy + 250), (cx - 310, cy + 285), (cx - 115, cy + 120)],
                  fill=WHITE, outline=INK)
        d.line([(cx - 165, cy + 40), (cx - 390, cy + 250), (cx - 310, cy + 285), (cx - 115, cy + 120)],
               fill=INK, width=14)
        # Smooth pointed white hood silhouette (no overlapping double border!)
        d.ellipse([cx - 252, cy - 295, cx + 252, cy + 225], fill=WHITE, outline=INK, width=16)
        # Dark eye shadow mask
        d.rounded_rectangle([cx - 185, cy - 115, cx + 185, cy + 35], radius=60, fill=(68, 86, 114, 255), outline=INK, width=14)
        # Left eye: GLOWING CYAN ANIME STAR GLINT!
        d.ellipse([cx - 135, cy - 72, cx - 28, cy + 8], fill=(120, 238, 255, 255), outline=INK, width=9)
        d.polygon([
            (cx - 82, cy - 102), (cx - 64, cy - 48), (cx - 12, cy - 32),
            (cx - 64, cy - 16), (cx - 82, cy + 38), (cx - 100, cy - 16),
            (cx - 152, cy - 32), (cx - 100, cy - 48),
        ], fill=(240, 255, 255, 255))
        # Right eye: shadowed calm sniper eye
        d.ellipse([cx + 28, cy - 66, cx + 132, cy + 8], fill=(92, 112, 138, 255), outline=INK, width=9)
        d.ellipse([cx + 64, cy - 46, cx + 98, cy - 14], fill=INK)
        # Angled confident brows
        d.line([(cx - 148, cy - 92), (cx - 18, cy - 68)], fill=INK, width=14)
        d.line([(cx + 18, cy - 68), (cx + 148, cy - 92)], fill=INK, width=14)
        # White bandage cloth face mask across lower half
        d.rounded_rectangle([cx - 245, cy + 12, cx + 245, cy + 198], radius=48, fill=WHITE, outline=INK, width=15)
        for my in (cy + 62, cy + 114, cy + 158):
            d.line([(cx - 228, my), (cx + 228, my)], fill=(208, 206, 204, 255), width=8)
        save_cv(im, name, 512, 512)
        return

    fill_c = (232, 208, 162, 255) if expr == "dummy" else WHITE
    draw_head_base(d, cx, cy, R, fill=fill_c)
    draw_face(d, cx, cy, expr, sweat=sweat, look_x=look_x)
    if helmet == "brodie":
        draw_brodie_helmet(d, cx, cy, R)
    elif helmet == "stahlhelm":
        draw_stahlhelm(d, cx, cy, R)
    elif helmet == "visor":
        draw_visor_cap(d, cx, cy, R)
    elif helmet == "pickelhaube":
        draw_pickelhaube(d, cx, cy, R)
    elif helmet == "none":
        pass
    save_cv(im, name, 512, 512)


def draw_steam_puff(name):
    """Fluffy cartoon white steam puff cloud for furious Pickelhaube General's ears (r17c!)."""
    im, d = new_cv(256, 256)
    cx, cy = 256, 256
    c = (248, 250, 255, 240)
    sh = (212, 218, 228, 240)
    for ox, oy, r in [(-70, 15, 76), (0, -20, 96), (78, 12, 74), (10, 42, 78)]:
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], fill=sh)
    for ox, oy, r in [(-68, 4, 70), (0, -28, 88), (74, 2, 68), (8, 26, 70)]:
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], fill=c)
    save_cv(im, name, 256, 256)


def main():
    # Modular Torsos (NO baked limbs — limbs articulate smoothly in 3D!)
    draw_torso_only("torso_british.png", "british")
    draw_torso_only("torso_british_green.png", "british_green")
    draw_torso_only("torso_german.png", "german")
    draw_torso_only("torso_general.png", "general")
    draw_torso_only("torso_sniper.png", "sniper")

    # Modular Legs & Arms
    draw_leg_part("leg_straight.png", bent=False)
    draw_leg_part("leg_bent.png", bent=True)
    draw_arm_part("arm_straight.png", "straight")
    draw_arm_part("arm_reach_up.png", "reach_up")
    draw_arm_part("arm_curved_bino.png", "curved_bino")
    draw_arm_part("arm_hip.png", "hip")

    # Expressive Modular Heads
    draw_head_part("head_brodie_angry.png", "brodie", "angry", look_x=-14)
    draw_head_part("head_brodie_squint.png", "brodie", "squint_strain", sweat=True)
    draw_head_part("head_brodie_nervous.png", "brodie", "nervous", sweat=True)
    draw_head_part("head_brodie_deadpan.png", "brodie", "deadpan")
    draw_head_part("head_brodie_smug.png", "brodie", "smug")
    draw_head_part("head_brodie_grin.png", "brodie", "grin")
    draw_head_part("head_brodie_happy.png", "brodie", "happy_beam")
    draw_head_part("head_brodie_shock.png", "brodie", "shock")
    draw_head_part("head_bare_sweat.png", "none", "deadpan", sweat=True, look_x=-24)
    draw_head_part("head_bare_smug.png", "none", "smug", sweat=False, look_x=-24)
    draw_head_part("head_dummy.png", "brodie", "dummy")

    draw_head_part("head_german_deadpan.png", "stahlhelm", "deadpan")
    draw_head_part("head_german_focus.png", "stahlhelm", "focus_stare")
    draw_head_part("head_german_bino.png", "stahlhelm", "bino_eyes")
    draw_head_part("head_german_shock.png", "stahlhelm", "shock")
    draw_head_part("head_german_nervous.png", "stahlhelm", "nervous", sweat=True)
    draw_head_part("head_german_ko.png", "stahlhelm", "ko")
    draw_head_part("head_visor_nervous.png", "visor", "nervous", sweat=True)
    draw_head_part("head_visor_deadpan.png", "visor", "deadpan")

    draw_head_part("head_general_stern.png", "pickelhaube", "general_stern")
    draw_head_part("head_general_furious.png", "pickelhaube", "general_furious")
    draw_head_part("head_sniper_glow.png", "sniper_hood", "deadpan")

    draw_steam_puff("steam_puff.png")
    print("V2_ARTICULATED_PARTS_OK:", len(os.listdir(OUT_DIR)), "files")


if __name__ == "__main__":
    main()

"""Generate the full cast of 2x-supersampled (1200x1800) Ricks-Clips 2D WW1 character sprites
for the Blender 5.3 EEVEE Fake Tree short:
1. brodie_angry_tool.png   - British Brodie scout, wide A-frame stance, angry gritting teeth, holding upright saw/rod
2. brodie_deadpan.png      - British Brodie scout, classic Ricks deadpan lidded eyes & subtle smirk
3. brodie_smug_radio.png   - British Brodie scout inside hollow tree, smug grin holding radio/binoculars
4. brodie_sneak.png        - British Brodie scout at night holding glowing warm lantern
5. officer_yell.png        - WW1 Officer in peaked cap + moustache + glasses, pointing & yelling angrily
6. german_sentry_bino.png  - German Stahlhelm sentry holding binoculars up to eyes, confused/deadpan
"""
import os
from PIL import Image, ImageDraw

OUT_DIR = r"e:\Animation\animated-shorts-kit\code\blender_bench\sprites"

def draw_thick_line(d, p0, p1, width, fill):
    d.line([p0, p1], fill=fill, width=width)
    r = width // 2
    for x, y in (p0, p1):
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

def draw_quad_bezier(d, p0, p1, p2, width, fill, steps=32):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        mt = 1 - t
        pts.append((mt * mt * p0[0] + 2 * mt * t * p1[0] + t * t * p2[0],
                    mt * mt * p0[1] + 2 * mt * t * p1[1] + t * t * p2[1]))
    for i in range(len(pts) - 1):
        draw_thick_line(d, pts[i], pts[i + 1], width, fill)

def draw_tunic(img, d, S, cx, ty, tw, th, palette="khaki", ink=(35, 23, 24, 255)):
    W, H = img.size
    box = [cx - tw // 2, ty - th // 2, cx + tw // 2, ty + th // 2]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(layer)

    if palette == "khaki":
        c0, c1, c2, c3 = (248, 228, 152), (216, 180, 90), (182, 142, 58), (120, 90, 36)
        belt_c, pouch_c, buckle_c = (139, 109, 52, 255), (168, 132, 62, 255), (232, 199, 110, 255)
    elif palette == "officer":
        c0, c1, c2, c3 = (158, 166, 136), (112, 122, 94), (88, 96, 74), (58, 64, 48)
        belt_c, pouch_c, buckle_c = (78, 56, 36, 255), (96, 70, 44, 255), (222, 188, 94, 255)
    else:  # german grey-olive
        c0, c1, c2, c3 = (162, 174, 174), (114, 126, 126), (88, 98, 100), (54, 62, 64)
        belt_c, pouch_c, buckle_c = (46, 42, 40, 255), (62, 56, 52, 255), (196, 198, 204, 255)

    xl, xr = box[0], box[2]
    for x in range(xl, xr + 1):
        u = (x - xl) / max(1, xr - xl)
        if u < 0.14:
            k = u / 0.14
            col = tuple(int(c0[i] * (1 - k) + c1[i] * k) for i in range(3)) + (255,)
        elif u < 0.68:
            k = (u - 0.14) / 0.54
            col = tuple(int(c1[i] * (1 - k) + c2[i] * k) for i in range(3)) + (255,)
        else:
            k = (u - 0.68) / 0.32
            col = tuple(int(c2[i] * (1 - k) + c3[i] * k) for i in range(3)) + (255,)
        td.line([(x, box[1]), (x, box[3])], fill=col)

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle(box, radius=114 * S, fill=255)
    img.paste(layer, (0, 0), mask)

    pl_x = cx - 6 * S
    d.line([(pl_x, box[1] + 10 * S), (pl_x, box[3] - 10 * S)], fill=(45, 34, 28, 210), width=5 * S)
    for by in [ty - 130 * S, ty - 82 * S, ty - 34 * S, ty + 14 * S, ty + 114 * S, ty + 152 * S]:
        d.ellipse([pl_x - 6 * S, by - 6 * S, pl_x + 6 * S, by + 6 * S], fill=ink)

    def pocket(px, py, pw, ph):
        d.rounded_rectangle([px, py, px + pw, py + ph], radius=5 * S, fill=(0, 0, 0, 38), outline=ink, width=5 * S)
        fy = py + int(ph * 0.34)
        d.line([(px, fy), (px + pw, fy)], fill=ink, width=5 * S)
        bx, by = px + pw // 2, py + int(ph * 0.21)
        d.ellipse([bx - 4 * S, by - 4 * S, bx + 4 * S, by + 4 * S], fill=ink)

    pocket(cx - 100 * S, ty - 106 * S, 70 * S, 68 * S)
    pocket(cx + 18 * S, ty - 106 * S, 70 * S, 68 * S)
    pocket(cx - 96 * S, ty + 92 * S, 72 * S, 72 * S)
    pocket(cx + 16 * S, ty + 92 * S, 72 * S, 72 * S)

    belt_y = ty + 28 * S
    d.rectangle([box[0] + 6 * S, belt_y, box[2] - 6 * S, belt_y + 44 * S], fill=belt_c, outline=ink, width=5 * S)
    for px in [cx - 116 * S, cx - 68 * S, cx + 20 * S, cx + 68 * S]:
        d.rounded_rectangle([px, belt_y - 12 * S, px + 40 * S, belt_y + 52 * S],
                            radius=4 * S, fill=pouch_c, outline=ink, width=5 * S)
        d.line([(px, belt_y + 14 * S), (px + 40 * S, belt_y + 14 * S)], fill=ink, width=5 * S)
        d.ellipse([px + 16 * S, belt_y + 22 * S, px + 24 * S, belt_y + 30 * S], fill=ink)
    d.rectangle([cx - 24 * S, belt_y - 2 * S, cx + 12 * S, belt_y + 44 * S], fill=buckle_c, outline=ink, width=5 * S)
    d.rectangle([cx - 13 * S, belt_y + 10 * S, cx + 2 * S, belt_y + 32 * S], outline=ink, width=5 * S)

    d.rounded_rectangle(box, radius=114 * S, outline=ink, width=15 * S)

def draw_head_and_hat(img, S, cx, hy, hat="brodie", expr="deadpan", tilt_deg=8.0,
                      glasses=False, mustache=False, ink=(35, 23, 24, 255)):
    H_SZ = 860 * S
    hc = Image.new("RGBA", (H_SZ, H_SZ), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hc)
    hcx, hcy = H_SZ // 2, int(H_SZ * 0.56)
    rx, ry = 184 * S, 170 * S

    # Head base + bright white face core
    hd.ellipse([hcx - rx, hcy - ry, hcx + rx, hcy + ry], fill=(242, 228, 214, 255))
    hd.ellipse([hcx - rx + 4 * S, hcy - ry + 4 * S, hcx + rx - 22 * S, hcy + ry - 18 * S], fill=(255, 253, 248, 255))
    hd.ellipse([hcx - rx, hcy - ry, hcx + rx, hcy + ry], outline=ink, width=16 * S)

    fx, fy = hcx - 14 * S, hcy + 6 * S
    if expr == "angry":
        draw_thick_line(hd, (fx - 76 * S, fy - 48 * S), (fx - 18 * S, fy - 24 * S), 15 * S, ink)
        draw_thick_line(hd, (fx + 60 * S, fy - 52 * S), (fx + 6 * S, fy - 24 * S), 15 * S, ink)
        hd.ellipse([fx - 57 * S, fy - 23 * S, fx - 31 * S, fy - 1 * S], fill=ink)
        hd.ellipse([fx + 19 * S, fy - 25 * S, fx + 45 * S, fy - 3 * S], fill=ink)
        mx, my, mw, mh = fx - 5 * S, fy + 48 * S, 92 * S, 44 * S
        hd.rounded_rectangle([mx - mw // 2, my - mh // 2, mx + mw // 2, my + mh // 2],
                             radius=15 * S, fill=(255, 255, 255, 255), outline=ink, width=9 * S)
        hd.line([(mx - mw // 2 + 5 * S, my), (mx + mw // 2 - 5 * S, my)], fill=ink, width=5 * S)
        for dx in (-22 * S, 0, 22 * S):
            hd.line([(mx + dx, my - mh // 2 + 4 * S), (mx + dx, my + mh // 2 - 4 * S)], fill=ink, width=5 * S)
    elif expr == "yell":
        draw_thick_line(hd, (fx - 74 * S, fy - 54 * S), (fx - 16 * S, fy - 24 * S), 16 * S, ink)
        draw_thick_line(hd, (fx + 64 * S, fy - 54 * S), (fx + 8 * S, fy - 24 * S), 16 * S, ink)
        hd.ellipse([fx - 56 * S, fy - 20 * S, fx - 30 * S, fy + 4 * S], fill=ink)
        hd.ellipse([fx + 20 * S, fy - 20 * S, fx + 46 * S, fy + 4 * S], fill=ink)
        mx, my, mw, mh = fx - 4 * S, fy + 62 * S, 96 * S, 64 * S
        hd.rounded_rectangle([mx - mw // 2, my - mh // 2, mx + mw // 2, my + mh // 2],
                             radius=24 * S, fill=(255, 255, 255, 255), outline=ink, width=9 * S)
        hd.line([(mx - mw // 2 + 6 * S, my), (mx + mw // 2 - 6 * S, my)], fill=ink, width=5 * S)
        for dx in (-22 * S, 0, 22 * S):
            hd.line([(mx + dx, my - mh // 2 + 4 * S), (mx + dx, my + mh // 2 - 4 * S)], fill=ink, width=5 * S)
    elif expr == "smug":
        draw_thick_line(hd, (fx - 70 * S, fy - 36 * S), (fx - 20 * S, fy - 38 * S), 13 * S, ink)
        draw_thick_line(hd, (fx + 14 * S, fy - 42 * S), (fx + 64 * S, fy - 30 * S), 13 * S, ink)
        # Half-lidded smug eyes
        hd.pieslice([fx - 60 * S, fy - 26 * S, fx - 26 * S, fy + 8 * S], 0, 180, fill=ink)
        hd.pieslice([fx + 18 * S, fy - 26 * S, fx + 52 * S, fy + 8 * S], 0, 180, fill=ink)
        draw_thick_line(hd, (fx - 64 * S, fy - 9 * S), (fx - 22 * S, fy - 9 * S), 8 * S, ink)
        draw_thick_line(hd, (fx + 14 * S, fy - 9 * S), (fx + 56 * S, fy - 9 * S), 8 * S, ink)
        draw_quad_bezier(hd, (fx - 34 * S, fy + 50 * S), (fx + 6 * S, fy + 68 * S), (fx + 44 * S, fy + 38 * S), 10 * S, ink)
    else:  # deadpan / confused
        draw_thick_line(hd, (fx - 70 * S, fy - 36 * S), (fx - 18 * S, fy - 34 * S), 13 * S, ink)
        draw_thick_line(hd, (fx + 14 * S, fy - 34 * S), (fx + 66 * S, fy - 38 * S), 13 * S, ink)
        hd.pieslice([fx - 60 * S, fy - 24 * S, fx - 26 * S, fy + 10 * S], 0, 180, fill=ink)
        hd.pieslice([fx + 18 * S, fy - 24 * S, fx + 52 * S, fy + 10 * S], 0, 180, fill=ink)
        draw_thick_line(hd, (fx - 64 * S, fy - 7 * S), (fx - 22 * S, fy - 7 * S), 8 * S, ink)
        draw_thick_line(hd, (fx + 14 * S, fy - 7 * S), (fx + 56 * S, fy - 7 * S), 8 * S, ink)
        draw_thick_line(hd, (fx - 26 * S, fy + 48 * S), (fx + 22 * S, fy + 44 * S), 10 * S, ink)

    if glasses:
        hd.ellipse([fx - 74 * S, fy - 32 * S, fx - 12 * S, fy + 24 * S], outline=ink, width=8 * S)
        hd.ellipse([fx + 4 * S, fy - 32 * S, fx + 66 * S, fy + 24 * S], outline=ink, width=8 * S)
        draw_thick_line(hd, (fx - 12 * S, fy - 6 * S), (fx + 4 * S, fy - 6 * S), 7 * S, ink)
    if mustache:
        hd.pieslice([fx - 54 * S, fy + 12 * S, fx + 44 * S, fy + 58 * S], 180, 360, fill=ink)

    # Hats
    by0 = hcy - 106 * S
    if hat == "brodie":
        hd.ellipse([hcx - 252 * S, by0 - 22 * S, hcx + 252 * S, by0 + 58 * S], fill=(63, 61, 33, 255), outline=ink, width=13 * S)
        dome = Image.new("RGBA", (H_SZ, H_SZ), (0, 0, 0, 0))
        dd = ImageDraw.Draw(dome)
        for x in range(hcx - 175 * S, hcx + 175 * S + 1):
            u = (x - (hcx - 175 * S)) / (350 * S)
            dd.line([(x, by0 - 135 * S), (x, by0 + 10 * S)],
                    fill=(int(218 * (1 - u) + 64 * u), int(210 * (1 - u) + 62 * u), int(124 * (1 - u) + 34 * u), 255))
        dm = Image.new("L", (H_SZ, H_SZ), 0)
        ImageDraw.Draw(dm).pieslice([hcx - 172 * S, by0 - 130 * S, hcx + 172 * S, by0 + 130 * S], 180, 360, fill=255)
        hc.paste(dome, (0, 0), dm)
        hd.arc([hcx - 172 * S, by0 - 130 * S, hcx + 172 * S, by0 + 130 * S], 180, 360, fill=ink, width=14 * S)
        hd.ellipse([hcx - 254 * S, by0 - 24 * S, hcx + 254 * S, by0 + 44 * S], fill=(138, 134, 62, 255), outline=ink, width=13 * S)
        draw_quad_bezier(hd, (hcx - 138 * S, by0 - 34 * S), (hcx - 108 * S, by0 - 106 * S),
                         (hcx - 20 * S, by0 - 114 * S), 10 * S, (255, 250, 206, 225))
    elif hat == "officer_cap":
        # Peaked military officer cap
        hd.polygon([(hcx - 200 * S, by0 + 10 * S), (hcx - 220 * S, by0 - 70 * S),
                    (hcx + 210 * S, by0 - 80 * S), (hcx + 185 * S, by0 + 10 * S)],
                   fill=(96, 106, 82, 255), outline=ink)
        draw_thick_line(hd, (hcx - 200 * S, by0 + 10 * S), (hcx - 220 * S, by0 - 70 * S), 13 * S, ink)
        draw_thick_line(hd, (hcx - 220 * S, by0 - 70 * S), (hcx + 210 * S, by0 - 80 * S), 13 * S, ink)
        draw_thick_line(hd, (hcx + 210 * S, by0 - 80 * S), (hcx + 185 * S, by0 + 10 * S), 13 * S, ink)
        # Visor brim
        hd.ellipse([hcx - 235 * S, by0 - 10 * S, hcx + 165 * S, by0 + 42 * S], fill=(42, 40, 36, 255), outline=ink, width=12 * S)
        # Gold cap badge
        hd.ellipse([hcx - 24 * S, by0 - 44 * S, hcx + 16 * S, by0 - 12 * S], fill=(232, 198, 92, 255), outline=ink, width=6 * S)
    else:  # German Stahlhelm steel helmet
        hd.pieslice([hcx - 196 * S, by0 - 135 * S, hcx + 196 * S, by0 + 160 * S], 180, 360, fill=(104, 114, 114, 255))
        # Flared neck guard
        hd.polygon([(hcx - 216 * S, by0 + 42 * S), (hcx - 190 * S, by0 - 10 * S),
                    (hcx + 190 * S, by0 - 10 * S), (hcx + 225 * S, by0 + 58 * S),
                    (hcx + 140 * S, by0 + 20 * S), (hcx - 140 * S, by0 + 18 * S)],
                   fill=(96, 106, 106, 255), outline=ink)
        hd.arc([hcx - 196 * S, by0 - 135 * S, hcx + 196 * S, by0 + 160 * S], 180, 360, fill=ink, width=14 * S)
        draw_thick_line(hd, (hcx - 216 * S, by0 + 42 * S), (hcx + 225 * S, by0 + 58 * S), 12 * S, ink)
        # Helmet rivet
        hd.ellipse([hcx + 95 * S, by0 - 26 * S, hcx + 125 * S, by0 + 4 * S], fill=(64, 72, 72, 255), outline=ink, width=6 * S)

    hc_rot = hc.rotate(tilt_deg, resample=Image.Resampling.BICUBIC, expand=False)
    img.alpha_composite(hc_rot, (cx - hcx, hy - hcy))

def make_sprite(filename, builder):
    S = 2
    img = Image.new("RGBA", (1200 * S, 1800 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    builder(img, d, S)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    img.resize((1200, 1800), Image.Resampling.LANCZOS).save(path)
    print("SPRITE_OK:", filename)

def build_brodie_angry_tool(img, d, S):
    INK = (35, 23, 24, 255)
    cx = 560 * S
    # Wide A-frame straight legs
    draw_thick_line(d, (cx - 38 * S, 1090 * S), (cx - 260 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx - 260 * S, 1660 * S), (cx - 302 * S, 1674 * S), 18 * S, INK)
    draw_thick_line(d, (cx + 55 * S, 1090 * S), (cx + 280 * S, 1666 * S), 19 * S, INK)
    draw_thick_line(d, (cx + 280 * S, 1666 * S), (cx + 322 * S, 1658 * S), 18 * S, INK)
    # Upright wooden tool
    tx = cx + 190 * S
    d.polygon([(tx, 235 * S), (tx - 22 * S, 344 * S), (tx + 22 * S, 344 * S)], fill=(44, 38, 36, 255), outline=INK)
    d.rounded_rectangle([tx - 15 * S, 342 * S, tx + 15 * S, 805 * S], radius=8 * S, fill=(214, 170, 92, 255), outline=INK, width=9 * S)
    d.rounded_rectangle([tx - 19 * S, 766 * S, tx + 19 * S, 814 * S], radius=10 * S, fill=(60, 40, 32, 255), outline=INK, width=8 * S)
    draw_tunic(img, d, S, cx + 8 * S, 900 * S, 270 * S, 422 * S, "khaki", INK)
    draw_quad_bezier(d, (cx + 104 * S, 785 * S), (cx + 182 * S, 838 * S), (tx, 742 * S), 20 * S, INK)
    d.ellipse([tx - 22 * S, 720 * S, tx + 22 * S, 764 * S], fill=INK)
    draw_quad_bezier(d, (cx + 44 * S, 734 * S), (cx + 132 * S, 666 * S), (tx, 606 * S), 20 * S, INK)
    d.ellipse([tx - 22 * S, 584 * S, tx + 22 * S, 628 * S], fill=INK)
    draw_head_and_hat(img, S, cx - 22 * S, 574 * S, "brodie", "angry", 10.5, False, False, INK)

def build_brodie_deadpan(img, d, S):
    INK = (35, 23, 24, 255)
    cx = 600 * S
    draw_thick_line(d, (cx - 58 * S, 1090 * S), (cx - 115 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx - 115 * S, 1660 * S), (cx - 165 * S, 1666 * S), 18 * S, INK)
    draw_thick_line(d, (cx + 58 * S, 1090 * S), (cx + 115 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx + 115 * S, 1660 * S), (cx + 165 * S, 1666 * S), 18 * S, INK)
    draw_tunic(img, d, S, cx, 900 * S, 268 * S, 420 * S, "khaki", INK)
    # Relaxed hanging straight-ish arms
    draw_thick_line(d, (cx - 125 * S, 775 * S), (cx - 185 * S, 1085 * S), 19 * S, INK)
    d.ellipse([cx - 205 * S, 1065 * S, cx - 165 * S, 1105 * S], fill=INK)
    draw_thick_line(d, (cx + 125 * S, 775 * S), (cx + 185 * S, 1085 * S), 19 * S, INK)
    d.ellipse([cx + 165 * S, 1065 * S, cx + 205 * S, 1105 * S], fill=INK)
    draw_head_and_hat(img, S, cx, 576 * S, "brodie", "deadpan", 4.0, False, False, INK)

def build_brodie_smug_radio(img, d, S):
    INK = (35, 23, 24, 255)
    cx = 600 * S
    draw_thick_line(d, (cx - 55 * S, 1090 * S), (cx - 95 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx - 95 * S, 1660 * S), (cx - 145 * S, 1664 * S), 18 * S, INK)
    draw_thick_line(d, (cx + 55 * S, 1090 * S), (cx + 95 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx + 95 * S, 1660 * S), (cx + 145 * S, 1664 * S), 18 * S, INK)
    draw_tunic(img, d, S, cx, 900 * S, 268 * S, 420 * S, "khaki", INK)
    # Left arm on hip, right arm holding vintage radio handset up near ear!
    draw_quad_bezier(d, (cx - 120 * S, 780 * S), (cx - 220 * S, 920 * S), (cx - 120 * S, 1020 * S), 19 * S, INK)
    draw_quad_bezier(d, (cx + 120 * S, 780 * S), (cx + 235 * S, 760 * S), (cx + 185 * S, 620 * S), 19 * S, INK)
    # Handset
    d.rounded_rectangle([cx + 150 * S, 555 * S, cx + 215 * S, 675 * S], radius=18 * S, fill=(52, 48, 46, 255), outline=INK, width=9 * S)
    draw_head_and_hat(img, S, cx, 574 * S, "brodie", "smug", -5.0, False, False, INK)

def build_brodie_sneak(img, d, S):
    INK = (35, 23, 24, 255)
    cx = 580 * S
    # Striding sneak stance
    draw_thick_line(d, (cx - 35 * S, 1090 * S), (cx - 210 * S, 1655 * S), 19 * S, INK)
    draw_thick_line(d, (cx - 210 * S, 1655 * S), (cx - 265 * S, 1660 * S), 18 * S, INK)
    draw_thick_line(d, (cx + 45 * S, 1090 * S), (cx + 220 * S, 1655 * S), 19 * S, INK)
    draw_thick_line(d, (cx + 220 * S, 1655 * S), (cx + 275 * S, 1652 * S), 18 * S, INK)
    draw_tunic(img, d, S, cx, 900 * S, 268 * S, 420 * S, "khaki", INK)
    # Right arm holding glowing warm lantern out in front
    draw_quad_bezier(d, (cx + 115 * S, 790 * S), (cx + 220 * S, 860 * S), (cx + 280 * S, 760 * S), 19 * S, INK)
    lx, ly = cx + 280 * S, 835 * S
    # Lantern glow halo
    d.ellipse([lx - 78 * S, ly - 78 * S, lx + 78 * S, ly + 78 * S], fill=(255, 200, 88, 120))
    d.rounded_rectangle([lx - 38 * S, ly - 52 * S, lx + 38 * S, ly + 52 * S], radius=16 * S, fill=(255, 230, 128, 255), outline=INK, width=9 * S)
    d.rectangle([lx - 46 * S, ly - 64 * S, lx + 46 * S, ly - 44 * S], fill=(64, 52, 42, 255), outline=INK, width=8 * S)
    d.rectangle([lx - 46 * S, ly + 44 * S, lx + 46 * S, ly + 64 * S], fill=(64, 52, 42, 255), outline=INK, width=8 * S)
    draw_head_and_hat(img, S, cx - 10 * S, 574 * S, "brodie", "deadpan", -6.0, False, False, INK)

def build_officer_yell(img, d, S):
    INK = (35, 23, 24, 255)
    cx = 520 * S
    draw_thick_line(d, (cx - 58 * S, 1090 * S), (cx - 125 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx - 125 * S, 1660 * S), (cx - 175 * S, 1664 * S), 18 * S, INK)
    draw_thick_line(d, (cx + 58 * S, 1090 * S), (cx + 125 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx + 125 * S, 1660 * S), (cx + 175 * S, 1664 * S), 18 * S, INK)
    draw_tunic(img, d, S, cx, 900 * S, 300 * S, 425 * S, "officer", INK)
    # Left arm on hip, right arm pointing straight out accusingly!
    draw_quad_bezier(d, (cx - 135 * S, 780 * S), (cx - 245 * S, 910 * S), (cx - 135 * S, 1020 * S), 20 * S, INK)
    draw_thick_line(d, (cx + 130 * S, 810 * S), (cx + 420 * S, 800 * S), 20 * S, INK)
    d.ellipse([cx + 402 * S, 780 * S, cx + 442 * S, 820 * S], fill=INK)
    draw_head_and_hat(img, S, cx + 10 * S, 574 * S, "officer_cap", "yell", -6.0, True, True, INK)

def build_german_sentry_bino(img, d, S):
    INK = (35, 23, 24, 255)
    cx = 600 * S
    draw_thick_line(d, (cx - 60 * S, 1090 * S), (cx - 125 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx - 125 * S, 1660 * S), (cx - 175 * S, 1664 * S), 18 * S, INK)
    draw_thick_line(d, (cx + 60 * S, 1090 * S), (cx + 125 * S, 1660 * S), 19 * S, INK)
    draw_thick_line(d, (cx + 125 * S, 1660 * S), (cx + 175 * S, 1664 * S), 18 * S, INK)
    draw_tunic(img, d, S, cx, 900 * S, 290 * S, 424 * S, "german", INK)
    # Both arms raised holding binoculars up to eyes!
    draw_quad_bezier(d, (cx - 130 * S, 790 * S), (cx - 220 * S, 720 * S), (cx - 110 * S, 595 * S), 19 * S, INK)
    draw_quad_bezier(d, (cx + 130 * S, 790 * S), (cx + 220 * S, 720 * S), (cx + 90 * S, 595 * S), 19 * S, INK)
    draw_head_and_hat(img, S, cx, 576 * S, "stahlhelm", "deadpan", 4.0, False, True, INK)
    # Binoculars across eyes!
    d.ellipse([cx - 108 * S, 540 * S, cx - 18 * S, 622 * S], fill=(44, 46, 50, 255), outline=INK, width=10 * S)
    d.ellipse([cx - 88 * S, 558 * S, cx - 38 * S, 604 * S], fill=(128, 178, 218, 255), outline=INK, width=6 * S)
    d.ellipse([cx + 4 * S, 540 * S, cx + 94 * S, 622 * S], fill=(44, 46, 50, 255), outline=INK, width=10 * S)
    d.ellipse([cx + 24 * S, 558 * S, cx + 74 * S, 604 * S], fill=(128, 178, 218, 255), outline=INK, width=6 * S)

def main():
    make_sprite("brodie_angry_tool.png", build_brodie_angry_tool)
    make_sprite("brodie_deadpan.png", build_brodie_deadpan)
    make_sprite("brodie_smug_radio.png", build_brodie_smug_radio)
    make_sprite("brodie_sneak.png", build_brodie_sneak)
    make_sprite("officer_yell.png", build_officer_yell)
    make_sprite("german_sentry_bino.png", build_german_sentry_bino)
    print("ALL_6_SPRITES_OK")

if __name__ == "__main__":
    main()

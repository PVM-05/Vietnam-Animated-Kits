"""Generate a crisp 1200x1800 (2x supersampled from 2400x3600) RGBA Ricks-Clips-style
WW1 British Brodie Soldier card matching the exact pose, proportions, expression & tunic details.
"""
import math
import os
from PIL import Image, ImageDraw

OUT_PATH = r"e:\Animation\animated-shorts-kit\code\blender_bench\soldier_brodie.png"

def draw_thick_line(draw, p0, p1, width, fill):
    draw.line([p0, p1], fill=fill, width=width)
    r = width // 2
    for x, y in (p0, p1):
        draw.ellipse([x - r, y - r, x + r, y + r], fill=fill)

def draw_quad_bezier(draw, p0, p1, p2, width, fill, steps=36):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        mt = 1 - t
        x = mt * mt * p0[0] + 2 * mt * t * p1[0] + t * t * p2[0]
        y = mt * mt * p0[1] + 2 * mt * t * p1[1] + t * t * p2[1]
        pts.append((x, y))
    for i in range(len(pts) - 1):
        draw_thick_line(draw, pts[i], pts[i + 1], width, fill)

def main():
    S = 2  # 2x supersampling for razor-sharp anti-aliased vector ink
    W, H = 1200 * S, 1800 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    INK = (35, 23, 24, 255)
    cx = 560 * S

    # ---- 1. WIDE STRAIGHT A-FRAME STICK LEGS (pure Ricks Clips — dead straight!) ----
    hip_y = 1090 * S
    foot_y = 1660 * S
    draw_thick_line(d, (cx - 38 * S, hip_y), (cx - 260 * S, foot_y), 19 * S, INK)
    draw_thick_line(d, (cx - 260 * S, foot_y), (cx - 302 * S, foot_y + 14 * S), 18 * S, INK)
    draw_thick_line(d, (cx + 55 * S, hip_y), (cx + 280 * S, foot_y + 6 * S), 19 * S, INK)
    draw_thick_line(d, (cx + 280 * S, foot_y + 6 * S), (cx + 322 * S, foot_y - 2 * S), 18 * S, INK)

    # ---- 2. UPRIGHT WOODEN-HANDLED POINTED BLADE / BAYONET TOOL ON VIEWER'S RIGHT ----
    tool_x = cx + 190 * S
    # Pointed dark steel tip above helmet
    tip_poly = [(tool_x, 235 * S), (tool_x - 22 * S, 344 * S), (tool_x + 22 * S, 344 * S)]
    d.polygon(tip_poly, fill=(44, 38, 36, 255), outline=INK)
    # Highlight left bevel of blade tip
    d.polygon([(tool_x - 2 * S, 252 * S), (tool_x - 16 * S, 340 * S), (tool_x - 4 * S, 340 * S)],
              fill=(152, 144, 136, 255))
    draw_thick_line(d, tip_poly[0], tip_poly[1], 8 * S, INK)
    draw_thick_line(d, tip_poly[1], tip_poly[2], 8 * S, INK)
    draw_thick_line(d, tip_poly[2], tip_poly[0], 8 * S, INK)

    # Wooden shaft (sunlit left -> warm tan -> shaded right)
    sx0, sy0, sx1, sy1 = tool_x - 15 * S, 342 * S, tool_x + 15 * S, 805 * S
    d.rounded_rectangle([sx0, sy0, sx1, sy1], radius=8 * S, fill=(214, 170, 92, 255), outline=INK, width=9 * S)
    # Bright sunlit highlight strip on left edge of shaft
    d.rectangle([sx0 + 6 * S, sy0 + 8 * S, sx0 + 13 * S, sy1 - 24 * S], fill=(252, 232, 166, 255))
    # Dark grip collar at bottom
    d.rounded_rectangle([tool_x - 19 * S, 766 * S, tool_x + 19 * S, 814 * S],
                        radius=10 * S, fill=(60, 40, 32, 255), outline=INK, width=8 * S)

    # ---- 3. KHAKI-TAN BRITISH WW1 TUNIC TORSO ----
    tx, ty = cx + 8 * S, 900 * S
    tw, th = 270 * S, 422 * S
    box = [tx - tw // 2, ty - th // 2, tx + tw // 2, ty + th // 2]

    # Paint torso gradient onto a masked layer so left rim is bright sunlit cream-gold and right side is shaded olive
    torso_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(torso_layer)
    x_left, x_right = box[0], box[2]
    for x in range(x_left, x_right + 1):
        u = (x - x_left) / max(1, (x_right - x_left))
        if u < 0.14:
            k = u / 0.14
            r = int(248 * (1 - k) + 216 * k)
            g = int(228 * (1 - k) + 180 * k)
            b = int(152 * (1 - k) + 90 * k)
        elif u < 0.68:
            k = (u - 0.14) / 0.54
            r = int(216 * (1 - k) + 182 * k)
            g = int(180 * (1 - k) + 142 * k)
            b = int(90 * (1 - k) + 58 * k)
        else:
            k = (u - 0.68) / 0.32
            r = int(182 * (1 - k) + 120 * k)
            g = int(142 * (1 - k) + 90 * k)
            b = int(58 * (1 - k) + 36 * k)
        td.line([(x, box[1]), (x, box[3])], fill=(r, g, b, 255))

    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle(box, radius=116 * S, fill=255)
    img.paste(torso_layer, (0, 0), mask)

    # Center button placket & buttons
    placket_x = tx - 6 * S
    d.line([(placket_x, box[1] + 10 * S), (placket_x, box[3] - 10 * S)], fill=(50, 36, 26, 220), width=5 * S)
    for by in [ty - 134 * S, ty - 84 * S, ty - 34 * S, ty + 14 * S, ty + 114 * S, ty + 154 * S]:
        r = 6 * S
        d.ellipse([placket_x - r, by - r, placket_x + r, by + r], fill=INK)

    # 4 Pockets (2 chest, 2 lower hip)
    def pocket(px, py, pw, ph):
        d.rounded_rectangle([px, py, px + pw, py + ph], radius=5 * S,
                            fill=(158, 120, 48, 120), outline=INK, width=5 * S)
        fy = py + int(ph * 0.34)
        d.line([(px, fy), (px + pw, fy)], fill=INK, width=5 * S)
        bx, by = px + pw // 2, py + int(ph * 0.21)
        br = 4 * S
        d.ellipse([bx - br, by - br, bx + br, by + br], fill=INK)

    pocket(tx - 102 * S, ty - 108 * S, 72 * S, 70 * S)
    pocket(tx + 18 * S, ty - 108 * S, 72 * S, 70 * S)
    pocket(tx - 98 * S, ty + 94 * S, 74 * S, 74 * S)
    pocket(tx + 16 * S, ty + 94 * S, 74 * S, 74 * S)

    # Webbing belt + 4 rectangular ammo pouches + brass buckle
    belt_y = ty + 28 * S
    d.rectangle([box[0] + 6 * S, belt_y, box[2] - 6 * S, belt_y + 44 * S],
                fill=(139, 109, 52, 255), outline=INK, width=5 * S)
    for px in [tx - 118 * S, tx - 70 * S, tx + 20 * S, tx + 68 * S]:
        d.rounded_rectangle([px, belt_y - 12 * S, px + 41 * S, belt_y + 52 * S],
                            radius=4 * S, fill=(168, 132, 62, 255), outline=INK, width=5 * S)
        d.line([(px, belt_y + 14 * S), (px + 41 * S, belt_y + 14 * S)], fill=INK, width=5 * S)
        bx, by = px + 20 * S, belt_y + 26 * S
        d.ellipse([bx - 4 * S, by - 4 * S, bx + 4 * S, by + 4 * S], fill=INK)

    # Brass center buckle
    d.rectangle([tx - 24 * S, belt_y - 2 * S, tx + 12 * S, belt_y + 44 * S],
                fill=(232, 199, 110, 255), outline=INK, width=5 * S)
    d.rectangle([tx - 13 * S, belt_y + 10 * S, tx + 2 * S, belt_y + 32 * S],
                outline=INK, width=5 * S)

    # Bright warm left rim highlight curve inside torso
    draw_thick_line(d, (box[0] + 16 * S, ty - 120 * S), (box[0] + 16 * S, ty + 120 * S),
                    10 * S, (255, 248, 210, 180))

    # Outer thick torso ink outline
    d.rounded_rectangle(box, radius=116 * S, outline=INK, width=15 * S)

    # ---- 4. ARMS GRIPPING THE UPRIGHT TOOL ----
    # Right arm curling up to lower grip
    draw_quad_bezier(d, (tx + 96 * S, ty - 115 * S), (tx + 174 * S, ty - 62 * S), (tool_x, 742 * S), 20 * S, INK)
    d.ellipse([tool_x - 22 * S, 742 * S - 22 * S, tool_x + 22 * S, 742 * S + 22 * S], fill=INK)
    # Left arm crossing up to upper grip
    draw_quad_bezier(d, (tx + 36 * S, ty - 166 * S), (tx + 124 * S, ty - 234 * S), (tool_x, 606 * S), 20 * S, INK)
    d.ellipse([tool_x - 22 * S, 606 * S - 22 * S, tool_x + 22 * S, 606 * S + 22 * S], fill=INK)

    # ---- 5. TILTED WHITE HEAD + ANGRY GRITTING FACE + BRITISH BRODIE HELMET ----
    # Draw head+helmet upright on a dedicated canvas, then rotate -10.5 deg cleanly!
    H_SZ = 840 * S
    hc = Image.new("RGBA", (H_SZ, H_SZ), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hc)
    hcx, hcy = H_SZ // 2, int(H_SZ * 0.56)
    rx, ry = 184 * S, 170 * S

    # Head base fill with soft bottom-right warm-tan crescent shadow
    hd.ellipse([hcx - rx, hcy - ry, hcx + rx, hcy + ry], fill=(242, 228, 214, 255))
    # Bright sunlit white face core shifted slightly upper-left
    hd.ellipse([hcx - rx + 4 * S, hcy - ry + 4 * S, hcx + rx - 22 * S, hcy + ry - 18 * S],
               fill=(255, 253, 248, 255))
    # Thick head outline
    hd.ellipse([hcx - rx, hcy - ry, hcx + rx, hcy + ry], outline=INK, width=16 * S)

    # Angry Face (shifted slightly left-center looking toward tree)
    fx, fy = hcx - 16 * S, hcy + 6 * S
    # Heavy angry V-eyebrows
    draw_thick_line(hd, (fx - 76 * S, fy - 48 * S), (fx - 18 * S, fy - 24 * S), 15 * S, INK)
    draw_thick_line(hd, (fx + 60 * S, fy - 52 * S), (fx + 6 * S, fy - 24 * S), 15 * S, INK)
    # Small squinted eyes under brows
    hd.ellipse([fx - 57 * S, fy - 23 * S, fx - 31 * S, fy - 1 * S], fill=INK)
    hd.ellipse([fx + 19 * S, fy - 25 * S, fx + 45 * S, fy - 3 * S], fill=INK)
    draw_thick_line(hd, (fx - 60 * S, fy - 20 * S), (fx - 26 * S, fy - 14 * S), 8 * S, INK)
    draw_thick_line(hd, (fx + 14 * S, fy - 15 * S), (fx + 50 * S, fy - 22 * S), 8 * S, INK)

    # Clenched gritting teeth mouth!
    mx, my = fx - 5 * S, fy + 48 * S
    mw, mh = 92 * S, 44 * S
    hd.rounded_rectangle([mx - mw // 2, my - mh // 2, mx + mw // 2, my + mh // 2],
                         radius=15 * S, fill=(255, 255, 255, 255), outline=INK, width=9 * S)
    hd.line([(mx - mw // 2 + 5 * S, my), (mx + mw // 2 - 5 * S, my)], fill=INK, width=5 * S)
    for dx in (-22 * S, 0, 22 * S):
        hd.line([(mx + dx, my - mh // 2 + 4 * S), (mx + dx, my + mh // 2 - 4 * S)], fill=INK, width=5 * S)

    # British Brodie Helmet (wide flat saucer brim + shallow dome, olive-khaki + bright sunlit left highlight)
    by0 = hcy - 106 * S
    # Underside brim shadow ellipse
    hd.ellipse([hcx - 252 * S, by0 - 22 * S, hcx + 252 * S, by0 + 58 * S],
               fill=(63, 61, 33, 255), outline=INK, width=13 * S)
    # Dome crown (arched olive-khaki with sunlit left gradient)
    dome_layer = Image.new("RGBA", (H_SZ, H_SZ), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dome_layer)
    for x in range(hcx - 175 * S, hcx + 175 * S + 1):
        u = (x - (hcx - 175 * S)) / (350 * S)
        r = int(218 * (1 - u) + 64 * u)
        g = int(210 * (1 - u) + 62 * u)
        b = int(124 * (1 - u) + 34 * u)
        dd.line([(x, by0 - 135 * S), (x, by0 + 10 * S)], fill=(r, g, b, 255))
    dmask = Image.new("L", (H_SZ, H_SZ), 0)
    dmd = ImageDraw.Draw(dmask)
    dmd.pieslice([hcx - 172 * S, by0 - 130 * S, hcx + 172 * S, by0 + 130 * S], 180, 360, fill=255)
    hc.paste(dome_layer, (0, 0), dmask)
    hd.arc([hcx - 172 * S, by0 - 130 * S, hcx + 172 * S, by0 + 130 * S], 180, 360, fill=INK, width=14 * S)

    # Wide flared saucer brim
    brim_layer = Image.new("RGBA", (H_SZ, H_SZ), (0, 0, 0, 0))
    bd = ImageDraw.Draw(brim_layer)
    for x in range(hcx - 256 * S, hcx + 256 * S + 1):
        u = (x - (hcx - 256 * S)) / (512 * S)
        r = int(226 * (1 - u) + 60 * u)
        g = int(216 * (1 - u) + 59 * u)
        b = int(128 * (1 - u) + 33 * u)
        bd.line([(x, by0 - 30 * S), (x, by0 + 50 * S)], fill=(r, g, b, 255))
    bmask = Image.new("L", (H_SZ, H_SZ), 0)
    bmd = ImageDraw.Draw(bmask)
    bmd.ellipse([hcx - 254 * S, by0 - 24 * S, hcx + 254 * S, by0 + 44 * S], fill=255)
    hc.paste(brim_layer, (0, 0), bmask)
    hd.ellipse([hcx - 254 * S, by0 - 24 * S, hcx + 254 * S, by0 + 44 * S], outline=INK, width=13 * S)

    # Sunlit highlight arc on top-left of helmet dome
    draw_quad_bezier(hd, (hcx - 138 * S, by0 - 34 * S), (hcx - 108 * S, by0 - 106 * S),
                     (hcx - 20 * S, by0 - 114 * S), 10 * S, (255, 250, 206, 225))

    # Rotate head + helmet +10.5 deg CCW (tilted slightly back-left like ref!)
    hc_rot = hc.rotate(10.5, resample=Image.Resampling.BICUBIC, expand=False)
    paste_x = (cx - 22 * S) - hcx
    paste_y = (574 * S) - hcy
    img.alpha_composite(hc_rot, (paste_x, paste_y))

    # Downsample 2x with LANCZOS for silky-smooth anti-aliasing
    final = img.resize((1200, 1800), Image.Resampling.LANCZOS)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    final.save(OUT_PATH)
    print("SAVED_SOLDIER_CARD:", OUT_PATH, final.size)

if __name__ == "__main__":
    main()

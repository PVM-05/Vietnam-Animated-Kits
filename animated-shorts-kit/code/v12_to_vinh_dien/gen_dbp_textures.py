"""Generate all custom Ricks-grade PNG textures for 'Tô Vĩnh Diện — Khẩu Pháo Số 510681':
- 3 authentic 1954 uniforms (Tô Vĩnh Diện áo trấn thủ, squad olive tunic, French Indochina officer)
- 12 crisp 1024x1024 RGBA expressions (strict respect law: ZERO comedy on Tô Vĩnh Diện!)
- 7 in-world graphic props (61-K #510681 shield stencil, QUYẾT CHIẾN QUYẾT THẮNG flag,
  French tricolor, INFRANCHISSABLE pin card, KÉO PHÁO RA order note, Mường Thanh topo map,
  and National Treasure brass plaque).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

TEX_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie\textures"
OUT_CONTACT = r"C:\Users\ADMIN\.gemini\antigravity\brain\8c3050a8-bfa8-42d2-b8e9-a64df75d29e1\scratch\dbp_textures_sheet.jpg"
os.makedirs(TEX_DIR, exist_ok=True)
os.makedirs(os.path.dirname(OUT_CONTACT), exist_ok=True)

INK = (26, 18, 18, 255)
WHITE = (255, 255, 255, 255)
GOLD = (245, 206, 66, 255)
RED = (196, 28, 28, 255)
BLUE = (32, 68, 152, 255)
SWEAT = (135, 208, 250, 255)


def load_vn_font(size, bold=True):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\tahomabd.ttf" if bold else r"C:\Windows\Fonts\tahoma.ttf",
    ]
    for p in candidates:
        if os.path.isfile(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def save_tex(im, name):
    p = os.path.join(TEX_DIR, name)
    im.save(p)
    return p


# ==================== 1. UNIFORMS (1024x1024 RGBA) ====================

def gen_uniforms():
    # A. Tô Vĩnh Diện — Faded Olive-Moss 1954 Áo Trấn Thủ (quilted diamond stitch + cloth belt + diagonal rope strap!)
    im = Image.new("RGBA", (1024, 1024), (94, 108, 66, 255))
    dr = ImageDraw.Draw(im)
    # Subtle painterly quilted diamond stitching of historical Vietnamese áo trấn thủ!
    stitch = (68, 80, 48, 255)
    for k in range(-1024, 2048, 118):
        dr.line([(k, 120), (k + 760, 880)], fill=stitch, width=7)
        dr.line([(k + 760, 120), (k, 880)], fill=stitch, width=7)
    # Center front placket & buttons
    dr.rectangle([498, 60, 526, 980], fill=INK)
    for by in (210, 340, 740, 860):
        dr.ellipse([488, by - 22, 536, by + 22], fill=(64, 72, 46, 255), outline=INK, width=10)
    # Two clean chest pockets
    for px in (270, 580):
        dr.rectangle([px, 165, px + 174, 340], fill=(82, 96, 56, 255), outline=INK, width=14)
        dr.polygon([(px, 165), (px + 174, 165), (px + 174, 224), (px + 87, 252), (px, 224)],
                   fill=(74, 88, 50, 255), outline=INK)
        dr.line([(px, 224), (px + 87, 252), (px + 174, 224)], fill=INK, width=12)
        dr.ellipse([px + 75, 210, px + 99, 234], fill=GOLD, outline=INK, width=6)
    # Diagonal hemp haul-rope strap slung across chest (hero visual signature!)
    dr.polygon([(180, 70), (268, 70), (840, 920), (748, 920)], fill=(192, 162, 108, 255), outline=INK)
    dr.line([(180, 70), (748, 920)], fill=INK, width=14)
    dr.line([(268, 70), (840, 920)], fill=INK, width=14)
    for t in range(10):
        u = t / 10.0
        x0 = int(180 + u * 568); y0 = int(70 + u * 850)
        dr.line([(x0 + 6, y0 + 22), (x0 + 86, y0 - 10)], fill=(122, 96, 54, 255), width=8)
    # Canvas web belt + simple brass pin buckle
    dr.rectangle([0, 468, 1024, 598], fill=(86, 74, 48, 255), outline=INK, width=16)
    dr.rectangle([456, 456, 568, 610], fill=(196, 162, 72, 255), outline=INK, width=14)
    dr.rectangle([484, 488, 540, 578], fill=(74, 62, 40, 255), outline=INK, width=10)
    save_tex(im, "uni_vn_dien.png")

    # B. Squadmate 1954 Olive-Moss Vietnamese Tunic (distinct from Diện's quilted vest & strap)
    im2 = Image.new("RGBA", (1024, 1024), (104, 118, 74, 255))
    dr2 = ImageDraw.Draw(im2)
    dr2.rectangle([500, 60, 524, 980], fill=INK)
    for by in (240, 370, 750):
        dr2.ellipse([490, by - 20, 534, by + 20], fill=(74, 84, 52, 255), outline=INK, width=10)
    for px in (270, 580):
        dr2.rectangle([px, 165, px + 174, 336], fill=(92, 106, 64, 255), outline=INK, width=14)
        dr2.line([(px, 224), (px + 87, 252), (px + 174, 224)], fill=INK, width=12)
        dr2.ellipse([px + 75, 210, px + 99, 234], fill=GOLD, outline=INK, width=6)
    dr2.rectangle([0, 474, 1024, 592], fill=(76, 64, 44, 255), outline=INK, width=16)
    dr2.rectangle([460, 462, 564, 604], fill=(184, 152, 68, 255), outline=INK, width=14)
    dr2.rectangle([488, 494, 536, 572], fill=(64, 54, 36, 255), outline=INK, width=10)
    for px in (280, 570):
        dr2.rectangle([px, 668, px + 174, 840], fill=(92, 106, 64, 255), outline=INK, width=14)
        dr2.line([(px, 712), (px + 174, 712)], fill=INK, width=12)
    save_tex(im2, "uni_vn_squad.png")

    # C. French Indochina Officer — Light Sand-Khaki Uniform + Red Collar + Sam Browne Cross-Belt + Gold Buttons!
    im3 = Image.new("RGBA", (1024, 1024), (206, 184, 134, 255))
    dr3 = ImageDraw.Draw(im3)
    # Crimson French officer collar lapels
    dr3.polygon([(350, 40), (512, 175), (674, 40)], fill=(154, 34, 38, 255), outline=INK)
    dr3.line([(350, 40), (512, 175), (674, 40)], fill=INK, width=14)
    # Center placket & gold buttons
    dr3.rectangle([500, 170, 524, 980], fill=INK)
    for by in (245, 345, 445, 725, 835):
        dr3.ellipse([488, by - 20, 536, by + 20], fill=GOLD, outline=INK, width=9)
    # Pleated chest & hip pockets
    for px in (250, 600):
        dr3.rectangle([px, 195, px + 174, 365], fill=(192, 168, 118, 255), outline=INK, width=13)
        dr3.line([(px, 248), (px + 87, 272), (px + 174, 248)], fill=INK, width=11)
        dr3.ellipse([px + 75, 232, px + 99, 256], fill=GOLD, outline=INK, width=6)
        dr3.rectangle([px, 668, px + 174, 855], fill=(192, 168, 118, 255), outline=INK, width=13)
        dr3.line([(px, 718), (px + 174, 718)], fill=INK, width=11)
    # Sam Browne brown leather cross-belt + waist belt
    dr3.polygon([(690, 50), (775, 50), (310, 520), (225, 520)], fill=(96, 52, 28, 255), outline=INK)
    dr3.line([(690, 50), (225, 520)], fill=INK, width=13)
    dr3.line([(775, 50), (310, 520)], fill=INK, width=13)
    dr3.rectangle([0, 478, 1024, 594], fill=(96, 52, 28, 255), outline=INK, width=16)
    dr3.rectangle([454, 466, 570, 606], fill=GOLD, outline=INK, width=14)
    dr3.rectangle([484, 496, 540, 576], fill=(82, 44, 24, 255), outline=INK, width=10)
    save_tex(im3, "uni_fr_officer.png")


# ==================== 2. 12 RICKS-GRADE EXPRESSIONS (1024x1024 RGBA) ====================

def _new_face():
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def _thick_arc(dr, pts, w=22, col=INK):
    for i in range(len(pts) - 1):
        dr.line([pts[i], pts[i + 1]], fill=col, width=w)
    r = w // 2
    for x, y in pts:
        dr.ellipse([x - r, y - r, x + r, y + r], fill=col)


def _mustache_french(dr, cy=585, droop=False):
    """Curled handlebar French officer mustache (upturned when smug/laughing, drooped when shocked!)."""
    if not droop:
        pts_l = [(512, cy), (455, cy - 10), (395, cy + 8), (345, cy - 6), (325, cy - 30)]
        pts_r = [(512, cy), (569, cy - 10), (629, cy + 8), (679, cy - 6), (699, cy - 30)]
    else:
        pts_l = [(512, cy - 8), (455, cy + 6), (395, cy + 32), (348, cy + 56)]
        pts_r = [(512, cy - 8), (569, cy + 6), (629, cy + 32), (676, cy + 56)]
    _thick_arc(dr, pts_l, w=24, col=INK)
    _thick_arc(dr, pts_r, w=24, col=INK)


def _monocle_ring(dr, cx=608, cy=488, r=58):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 242, 255, 65), outline=(212, 168, 48, 255), width=14)
    dr.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], outline=INK, width=5)
    # Chain trailing down right cheek
    _thick_arc(dr, [(cx + r, cy + 10), (cx + r + 26, cy + 72), (cx + r + 18, cy + 148)], w=8, col=(198, 152, 42, 255))


def gen_faces():
    # 1. face_vn_determined — Tô Vĩnh Diện default heroic focus
    im, dr = _new_face()
    _thick_arc(dr, [(348, 412), (456, 434)], w=28)
    _thick_arc(dr, [(676, 412), (568, 434)], w=28)
    dr.ellipse([388, 464, 446, 524], fill=INK)
    dr.ellipse([578, 464, 636, 524], fill=INK)
    dr.ellipse([402, 476, 418, 492], fill=WHITE)
    dr.ellipse([592, 476, 608, 492], fill=WHITE)
    _thick_arc(dr, [(446, 608), (512, 602), (578, 608)], w=20)
    save_tex(im, "face_vn_determined.png")

    # 2. face_vn_strain_teeth — Tô Vĩnh Diện gritting teeth hauling/bracing (serious, NO comedy!)
    im, dr = _new_face()
    _thick_arc(dr, [(338, 404), (458, 440)], w=32)
    _thick_arc(dr, [(686, 404), (566, 440)], w=32)
    # Intense narrowed eyes
    dr.ellipse([382, 468, 450, 514], fill=INK)
    dr.ellipse([574, 468, 642, 514], fill=INK)
    dr.rectangle([376, 454, 458, 480], fill=(0, 0, 0, 0))
    dr.rectangle([566, 454, 648, 480], fill=(0, 0, 0, 0))
    _thick_arc(dr, [(374, 474), (454, 484)], w=18)
    _thick_arc(dr, [(650, 474), (570, 484)], w=18)
    # Clenched teeth
    dr.rounded_rectangle([418, 568, 606, 648], radius=24, fill=WHITE, outline=INK, width=18)
    dr.line([(422, 608), (602, 608)], fill=INK, width=12)
    for tx in (465, 512, 559):
        dr.line([(tx, 574), (tx, 642)], fill=INK, width=10)
    save_tex(im, "face_vn_strain_teeth.png")

    # 3. face_vn_battle_cry — Heroic shout ("Thà hy sinh, quyết bảo vệ pháo!")
    im, dr = _new_face()
    _thick_arc(dr, [(334, 396), (458, 434)], w=32)
    _thick_arc(dr, [(690, 396), (566, 434)], w=32)
    dr.ellipse([384, 460, 446, 526], fill=INK)
    dr.ellipse([578, 460, 640, 526], fill=INK)
    dr.ellipse([398, 474, 414, 490], fill=WHITE)
    dr.ellipse([592, 474, 608, 490], fill=WHITE)
    # Wide determined shouting mouth
    dr.rounded_rectangle([418, 560, 606, 682], radius=34, fill=(72, 24, 24, 255), outline=INK, width=18)
    dr.rectangle([432, 570, 592, 602], fill=WHITE, outline=INK, width=10)
    save_tex(im, "face_vn_battle_cry.png")

    # 4. face_vn_calm_resolve — Quiet serene courage bracing foot on tree stump
    im, dr = _new_face()
    _thick_arc(dr, [(356, 424), (452, 428)], w=22)
    _thick_arc(dr, [(668, 424), (572, 428)], w=22)
    dr.ellipse([390, 468, 444, 522], fill=INK)
    dr.ellipse([580, 468, 634, 522], fill=INK)
    dr.ellipse([404, 480, 418, 494], fill=WHITE)
    dr.ellipse([594, 480, 608, 494], fill=WHITE)
    _thick_arc(dr, [(462, 606), (512, 614), (562, 606)], w=18)
    save_tex(im, "face_vn_calm_resolve.png")

    # 5. face_vn_tired_sweat — Exhausted squadmate dragging rope at night
    im, dr = _new_face()
    _thick_arc(dr, [(352, 436), (448, 414)], w=22)
    _thick_arc(dr, [(672, 436), (576, 414)], w=22)
    dr.ellipse([388, 474, 442, 522], fill=INK)
    dr.ellipse([582, 474, 636, 522], fill=INK)
    _thick_arc(dr, [(378, 478), (450, 478)], w=18)
    _thick_arc(dr, [(574, 478), (646, 478)], w=18)
    dr.ellipse([468, 588, 556, 636], fill=(64, 24, 24, 255), outline=INK, width=16)
    # Small sweat droplet on temple
    dr.polygon([(706, 430), (682, 482), (730, 482)], fill=SWEAT, outline=INK)
    dr.ellipse([682, 462, 730, 506], fill=SWEAT, outline=INK, width=10)
    save_tex(im, "face_vn_tired_sweat.png")

    # 6. face_vn_grit — Squadmate gritting & pulling hard
    im, dr = _new_face()
    _thick_arc(dr, [(346, 414), (452, 438)], w=26)
    _thick_arc(dr, [(678, 414), (572, 438)], w=26)
    _thick_arc(dr, [(380, 472), (446, 496), (380, 518)], w=20)
    _thick_arc(dr, [(644, 472), (578, 496), (644, 518)], w=20)
    dr.rounded_rectangle([428, 574, 596, 642], radius=22, fill=WHITE, outline=INK, width=16)
    dr.line([(432, 608), (592, 608)], fill=INK, width=10)
    save_tex(im, "face_vn_grit.png")

    # 7. face_vn_deadpan — Beat 4B "Kéo ra!" deadpan pause ONLY
    im, dr = _new_face()
    _thick_arc(dr, [(362, 444), (454, 444)], w=22)
    _thick_arc(dr, [(570, 444), (662, 444)], w=22)
    dr.ellipse([392, 474, 436, 516], fill=INK)
    dr.ellipse([588, 474, 632, 516], fill=INK)
    _thick_arc(dr, [(376, 478), (450, 478)], w=18)
    _thick_arc(dr, [(574, 478), (648, 478)], w=18)
    _thick_arc(dr, [(444, 606), (580, 606)], w=20)
    save_tex(im, "face_vn_deadpan.png")

    # 8. face_vn_shock_solemn — Squadmates watching rope snap (serious dread!)
    im, dr = _new_face()
    _thick_arc(dr, [(348, 418), (452, 392)], w=24)
    _thick_arc(dr, [(676, 418), (572, 392)], w=24)
    dr.ellipse([368, 448, 464, 544], fill=WHITE, outline=INK, width=16)
    dr.ellipse([560, 448, 656, 544], fill=WHITE, outline=INK, width=16)
    dr.ellipse([402, 482, 432, 512], fill=INK)
    dr.ellipse([592, 482, 622, 512], fill=INK)
    dr.rounded_rectangle([452, 588, 572, 646], radius=24, fill=(64, 24, 24, 255), outline=INK, width=16)
    save_tex(im, "face_vn_shock_solemn.png")

    # 9. face_vn_breathless — Courier delivering "Kéo pháo ra" dispatch
    im, dr = _new_face()
    _thick_arc(dr, [(352, 424), (448, 398)], w=22)
    _thick_arc(dr, [(672, 424), (576, 398)], w=22)
    dr.ellipse([388, 466, 442, 520], fill=INK)
    dr.ellipse([582, 466, 636, 520], fill=INK)
    dr.ellipse([462, 582, 562, 652], fill=(72, 26, 26, 255), outline=INK, width=16)
    dr.ellipse([690, 456, 728, 498], fill=SWEAT, outline=INK, width=9)
    save_tex(im, "face_vn_breathless.png")

    # 10. face_fr_smug — French officer smug grin + curled mustache + monocle
    im, dr = _new_face()
    _thick_arc(dr, [(352, 428), (456, 436)], w=24)
    _thick_arc(dr, [(566, 420), (676, 404)], w=24)
    dr.ellipse([388, 468, 444, 514], fill=INK)
    dr.ellipse([582, 468, 638, 514], fill=INK)
    _thick_arc(dr, [(374, 474), (454, 476)], w=18)
    _thick_arc(dr, [(568, 474), (648, 472)], w=18)
    _monocle_ring(dr, 610, 492, 58)
    _mustache_french(dr, cy=578, droop=False)
    _thick_arc(dr, [(462, 622), (528, 636), (588, 612)], w=18)
    save_tex(im, "face_fr_smug.png")

    # 11. face_fr_laugh — French officer laughing mockingly at the mountains
    im, dr = _new_face()
    _thick_arc(dr, [(348, 406), (454, 414)], w=24)
    _thick_arc(dr, [(570, 414), (676, 406)], w=24)
    _thick_arc(dr, [(376, 494), (416, 460), (456, 494)], w=20)
    _thick_arc(dr, [(568, 494), (608, 460), (648, 494)], w=20)
    _monocle_ring(dr, 608, 488, 58)
    dr.rounded_rectangle([438, 594, 586, 686], radius=36, fill=(78, 22, 24, 255), outline=INK, width=16)
    dr.rectangle([454, 602, 570, 628], fill=WHITE, outline=INK, width=8)
    _mustache_french(dr, cy=576, droop=False)
    save_tex(im, "face_fr_laugh.png")

    # 12. face_fr_shock_monocle — Beat 8C French officer stunned (monocle dropped off!)
    im, dr = _new_face()
    _thick_arc(dr, [(346, 396), (454, 376)], w=24)
    _thick_arc(dr, [(570, 376), (678, 396)], w=24)
    dr.ellipse([362, 434, 466, 538], fill=WHITE, outline=INK, width=16)
    dr.ellipse([558, 434, 662, 538], fill=WHITE, outline=INK, width=16)
    dr.ellipse([402, 474, 428, 500], fill=INK)
    dr.ellipse([596, 474, 622, 500], fill=INK)
    _mustache_french(dr, cy=586, droop=True)
    dr.ellipse([478, 618, 546, 682], fill=(74, 22, 24, 255), outline=INK, width=16)
    save_tex(im, "face_fr_shock_monocle.png")


# ==================== 3. IN-WORLD STORY PROPS & STENCILS ====================

def _draw_star(dr, cx, cy, r_out, r_in, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    dr.polygon(pts, fill=fill)


def gen_inworld_graphics():
    # 1. 61-K Armored Shield Plate with crisp white stencil `510681`
    im = Image.new("RGBA", (1024, 1024), (66, 84, 52, 255))
    dr = ImageDraw.Draw(im)
    dr.rectangle([18, 18, 1006, 1006], outline=(38, 50, 30, 255), width=22)
    # Rivet dots around perimeter
    for k in range(80, 960, 140):
        for rx, ry in [(k, 56), (k, 968), (56, k), (968, k)]:
            dr.ellipse([rx - 14, ry - 14, rx + 14, ry + 14], fill=(44, 56, 36, 255), outline=INK, width=4)
    # Crisp military stencil `510681`
    f_big = load_vn_font(196, bold=True)
    f_sm = load_vn_font(62, bold=True)
    txt = "510681"
    bb = dr.textbbox((0, 0), txt, font=f_big)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    dr.text(((1024 - tw) // 2 + 4, 390 + 4), txt, font=f_big, fill=(24, 30, 18, 220))
    dr.text(((1024 - tw) // 2, 390), txt, font=f_big, fill=(242, 240, 228, 255))
    sub = "37MM · 61-K · C827"
    bb2 = dr.textbbox((0, 0), sub, font=f_sm)
    dr.text(((1024 - (bb2[2] - bb2[0])) // 2, 625), sub, font=f_sm, fill=(228, 224, 200, 235))
    save_tex(im, "dbp_shield_510681.png")

    # 2. Vietnamese Flag — "QUYẾT CHIẾN QUYẾT THẮNG" (`7/5/1954` De Castries Bunker)
    im = Image.new("RGBA", (1024, 680), (198, 24, 26, 255))
    dr = ImageDraw.Draw(im)
    _draw_star(dr, 512, 355, 165, 66, (250, 214, 48, 255))
    f_fl = load_vn_font(86, bold=True)
    for y_t, line in [(56, "QUYẾT CHIẾN"), (532, "QUYẾT THẮNG")]:
        bb = dr.textbbox((0, 0), line, font=f_fl)
        dr.text(((1024 - (bb[2] - bb[0])) // 2 + 3, y_t + 3), line, font=f_fl, fill=(112, 12, 12, 255))
        dr.text(((1024 - (bb[2] - bb[0])) // 2, y_t), line, font=f_fl, fill=(252, 218, 54, 255))
    save_tex(im, "dbp_flag_vn_qcqt.png")

    # 3. French Tricolor Flag
    im = Image.new("RGBA", (900, 600), WHITE)
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, 300, 600], fill=(28, 64, 148, 255))
    dr.rectangle([600, 0, 900, 600], fill=(196, 36, 42, 255))
    save_tex(im, "dbp_flag_french.png")

    # 4. French Mountain Card — "INFRANCHISSABLE"
    im = Image.new("RGBA", (1024, 512), (242, 234, 214, 255))
    dr = ImageDraw.Draw(im)
    dr.rectangle([22, 22, 1002, 490], outline=(168, 32, 32, 255), width=14)
    f1 = load_vn_font(96, bold=True)
    f2 = load_vn_font(54, bold=True)
    t1 = "INFRANCHISSABLE"
    b1 = dr.textbbox((0, 0), t1, font=f1)
    dr.text(((1024 - (b1[2] - b1[0])) // 2, 145), t1, font=f1, fill=(176, 26, 26, 255))
    t2 = "(BẤT KHẢ XÂM PHẠM)"
    b2 = dr.textbbox((0, 0), t2, font=f2)
    dr.text(((1024 - (b2[2] - b2[0])) // 2, 298), t2, font=f2, fill=(58, 46, 38, 255))
    save_tex(im, "dbp_card_infranchissable.png")

    # 5. Dispatch Order Note — "KÉO PHÁO RA!"
    im = Image.new("RGBA", (768, 1024), (238, 226, 196, 255))
    dr = ImageDraw.Draw(im)
    dr.rectangle([26, 26, 742, 998], outline=(82, 66, 48, 255), width=10)
    for ly in range(210, 920, 82):
        dr.line([(68, ly), (700, ly)], fill=(198, 186, 160, 255), width=4)
    f_hd = load_vn_font(62, bold=True)
    f_ord = load_vn_font(104, bold=True)
    f_sub = load_vn_font(44, bold=False)
    for y_t, txt, fn, col in [
        (82,  "MẬT LỆNH KHẨN", f_hd, (164, 28, 28, 255)),
        (330, "KÉO PHÁO",      f_ord, (44, 34, 96, 255)),
        (465, "RA NGAY!",      f_ord, (176, 24, 24, 255)),
        (685, "Đánh chắc · Tiến chắc", f_sub, (54, 48, 42, 255)),
        (775, "26/01/1954",    f_sub, (84, 72, 58, 255)),
    ]:
        bb = dr.textbbox((0, 0), txt, font=fn)
        dr.text(((768 - (bb[2] - bb[0])) // 2, y_t), txt, font=fn, fill=col)
    save_tex(im, "dbp_note_keo_phao_ra.png")

    # 6. Mường Thanh Valley Topographic War Map
    im = Image.new("RGBA", (1024, 1024), (232, 222, 194, 255))
    dr = ImageDraw.Draw(im)
    for g in range(64, 1024, 96):
        dr.line([(g, 24), (g, 1000)], fill=(196, 186, 158, 255), width=3)
        dr.line([(24, g), (1000, g)], fill=(196, 186, 158, 255), width=3)
    # Oval valley contours
    for r_i, (rx, ry) in enumerate([(440, 390), (370, 320), (300, 250), (220, 175), (145, 110)]):
        col = (146, 116, 78, 255) if r_i < 3 else (112, 134, 88, 255)
        dr.ellipse([512 - rx, 512 - ry, 512 + rx, 512 + ry], outline=col, width=7)
    # Sinuous Nậm Rốm River (blue ribbon)
    riv = [(460, 40), (495, 220), (545, 420), (505, 620), (470, 810), (520, 985)]
    _thick_arc(dr, riv, w=26, col=(68, 128, 184, 255))
    # Strongpoint circles (A1, Him Lam, Đờ Cát)
    for sx, sy in [(512, 512), (610, 470), (430, 560), (580, 370), (455, 395)]:
        dr.ellipse([sx - 24, sy - 24, sx + 24, sy + 24], outline=(188, 36, 32, 255), width=8)
    dr.rectangle([20, 20, 1004, 1004], outline=(94, 78, 56, 255), width=14)
    f_mp = load_vn_font(54, bold=True)
    dr.text((54, 48), "ĐIỆN BIÊN PHỦ · 1954", font=f_mp, fill=(68, 54, 40, 255))
    save_tex(im, "dbp_map_dien_bien.png")

    # 7. Museum Brass Plaque — National Treasure #510681
    im = Image.new("RGBA", (1024, 384), (42, 32, 20, 255))
    dr = ImageDraw.Draw(im)
    dr.rectangle([16, 16, 1008, 368], outline=(218, 176, 72, 255), width=12)
    f_p1 = load_vn_font(44, bold=True)
    f_p2 = load_vn_font(76, bold=True)
    t1 = "PHÁO CAO XẠ 37MM 61-K · SỐ 510681"
    t2 = "BẢO VẬT QUỐC GIA"
    b1 = dr.textbbox((0, 0), t1, font=f_p1)
    b2 = dr.textbbox((0, 0), t2, font=f_p2)
    dr.text(((1024 - (b1[2] - b1[0])) // 2, 92), t1, font=f_p1, fill=(244, 230, 182, 255))
    dr.text(((1024 - (b2[2] - b2[0])) // 2, 198), t2, font=f_p2, fill=(252, 212, 72, 255))
    save_tex(im, "dbp_plaque_510681.png")

    # 8. Serious Cracked & Edge-Charred `INFRANCHISSABLE` Card for S20 (ZERO comedy, 100% readable text!)
    im = Image.new("RGBA", (1024, 512), (226, 214, 192, 255))
    soot = Image.new("RGBA", (1024, 512), (0, 0, 0, 0))
    drs = ImageDraw.Draw(soot)
    # Soft corner soot smudges ONLY at outer corners, properly alpha-composited + blurred!
    for cx, cy, rr in [(995, 25, 130), (30, 495, 135), (980, 490, 95)]:
        drs.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(64, 48, 36, 135))
    soot = soot.filter(ImageFilter.GaussianBlur(radius=34))
    im = Image.alpha_composite(im, soot)
    dr = ImageDraw.Draw(im)
    dr.rectangle([22, 22, 1002, 490], outline=(148, 26, 26, 255), width=14)
    f1 = load_vn_font(96, bold=True)
    f2 = load_vn_font(54, bold=True)
    t1 = "INFRANCHISSABLE"
    b1 = dr.textbbox((0, 0), t1, font=f1)
    dr.text(((1024 - (b1[2] - b1[0])) // 2, 145), t1, font=f1, fill=(166, 24, 24, 255))
    t2 = "(BẤT KHẢ XÂM PHẠM)"
    b2 = dr.textbbox((0, 0), t2, font=f2)
    dr.text(((1024 - (b2[2] - b2[0])) // 2, 298), t2, font=f2, fill=(52, 42, 34, 255))
    # Crisp jagged battle-crack slashing cleanly between letters without obscuring text!
    crack = [(536, 10), (508, 114), (542, 210), (496, 308), (528, 408), (492, 504)]
    _thick_arc(dr, crack, w=11, col=(34, 24, 20, 255))
    save_tex(im, "dbp_card_infranchissable_cracked.png")

    # 9. In-World Typewriter Historical Date Card — `ĐÊM 1/2/1954 · DỐC CHUỐI` (for S11)
    im = Image.new("RGBA", (1024, 320), (242, 235, 218, 255))
    dr = ImageDraw.Draw(im)
    dr.rectangle([16, 16, 1008, 304], outline=(46, 38, 32, 255), width=12)
    f_d1 = load_vn_font(64, bold=True)
    f_d2 = load_vn_font(42, bold=True)
    s1 = "ĐÊM 1/2/1954 · DỐC CHUỐI"
    s2 = "TÔ VĨNH DIỆN · C827 · PHÁO 37MM #510681"
    bb1 = dr.textbbox((0, 0), s1, font=f_d1)
    bb2 = dr.textbbox((0, 0), s2, font=f_d2)
    dr.text(((1024 - (bb1[2] - bb1[0])) // 2, 62), s1, font=f_d1, fill=(162, 26, 26, 255))
    dr.text(((1024 - (bb2[2] - bb2[0])) // 2, 178), s2, font=f_d2, fill=(38, 32, 28, 255))
    save_tex(im, "dbp_card_doc_chuoi.png")


def build_contact_sheet():
    names = [
        "face_vn_determined.png", "face_vn_strain_teeth.png", "face_vn_battle_cry.png", "face_vn_calm_resolve.png",
        "face_vn_tired_sweat.png", "face_vn_grit.png", "face_vn_deadpan.png", "face_vn_shock_solemn.png",
        "face_vn_breathless.png", "face_fr_smug.png", "face_fr_laugh.png", "face_fr_shock_monocle.png",
        "uni_vn_dien.png", "uni_vn_squad.png", "uni_fr_officer.png", "dbp_shield_510681.png",
        "dbp_flag_vn_qcqt.png", "dbp_card_infranchissable.png", "dbp_note_keo_phao_ra.png", "dbp_plaque_510681.png",
    ]
    cols, rows = 5, 4
    cw, ch = 260, 260
    sheet = Image.new("RGB", (cols * cw, rows * ch), (238, 240, 244))
    dr = ImageDraw.Draw(sheet)
    fn = load_vn_font(16, bold=True)
    for i, nm in enumerate(names):
        r, c = divmod(i, cols)
        im = Image.open(os.path.join(TEX_DIR, nm)).convert("RGBA")
        im.thumbnail((cw - 16, ch - 36))
        bg = Image.new("RGB", (cw, ch), (242, 244, 248))
        bg.paste(im, ((cw - im.width) // 2, (ch - 26 - im.height) // 2 + 24), im)
        sheet.paste(bg, (c * cw, r * ch))
        dr.rectangle([c * cw, r * ch, (c + 1) * cw - 1, (r + 1) * ch - 1], outline=(160, 165, 175), width=2)
        dr.text((c * cw + 8, r * ch + 4), nm.replace(".png", ""), font=fn, fill=(24, 28, 36))
    sheet.save(OUT_CONTACT, quality=92)
    print("DBP_TEXTURES_OK:", len(names), "->", OUT_CONTACT)


if __name__ == "__main__":
    gen_uniforms()
    gen_faces()
    gen_inworld_graphics()
    build_contact_sheet()

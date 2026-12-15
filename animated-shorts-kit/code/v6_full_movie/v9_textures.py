"""V9 Micro-Acting & 2-Frame Blink Expression Generator (1024x1024 transparent PNGs).
Extends `v6_textures.py` with crisp Ricks-Clips micro-acting expressions:
- 2-frame blinks (`face_blink.png`, `face_smug_blink.png`, `face_deadpan_blink.png`, `face_angry_blink.png`)
- Exertion squeezed-shut chop (`face_angry_exert.png`)
- Dust shockwave flinch (`face_flinch_squint.png`)
- Wide upward gaze at blimp hook (`face_look_up_wide.png`)
- Shot 2 German trench turn-taking acting (`face_chat_left.png`, `face_skeptical_listen.png`,
  `face_chat_right.png`, `face_comedic_ooo.png`)
- Reusable side-glances (`face_look_left.png`, `face_look_right.png`)
"""
import os
import sys
from PIL import Image, ImageDraw

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
if MOVIE_DIR not in sys.path:
    sys.path.insert(0, MOVIE_DIR)

import v6_textures as v6t

TEX_DIR = v6t.TEX_DIR
INK = v6t.INK
WHITE = v6t.WHITE


def make_v9_face(filename, expr):
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = 512, 520
    ey = cy - 42

    if expr == "blink":
        # Classic clean 2-frame horizontal eye-blink + neutral calm mouth
        d.line([(cx - 154, ey + 14), (cx - 52, ey + 14)], fill=INK, width=22)
        d.line([(cx + 52, ey + 14), (cx + 154, ey + 14)], fill=INK, width=22)
        d.arc([cx - 64, cy + 56, cx + 64, cy + 126], 20, 160, fill=INK, width=20)

    elif expr == "smug_blink":
        # 2-frame blink preserving smug brow & smirk!
        d.polygon([(cx - 165, ey - 58), (cx - 48, ey - 40), (cx - 54, ey - 14), (cx - 172, ey - 30)], fill=INK)
        d.polygon([(cx + 165, ey - 68), (cx + 48, ey - 44), (cx + 54, ey - 18), (cx + 172, ey - 40)], fill=INK)
        d.line([(cx - 150, ey + 16), (cx - 48, ey + 16)], fill=INK, width=22)
        d.line([(cx + 48, ey + 16), (cx + 150, ey + 16)], fill=INK, width=22)
        d.arc([cx - 86, cy + 34, cx + 86, cy + 134], 15, 165, fill=INK, width=22)

    elif expr == "deadpan_blink":
        # Clean 2-frame blink for deadpan soldiers (Shot 2, Bunker, Patrol!)
        d.line([(cx - 152, ey + 12), (cx - 50, ey + 12)], fill=INK, width=22)
        d.line([(cx + 50, ey + 12), (cx + 152, ey + 12)], fill=INK, width=22)
        d.line([(cx - 44, cy + 92), (cx + 44, cy + 92)], fill=INK, width=18)

    elif expr == "angry_blink":
        d.polygon([(cx - 165, ey - 76), (cx - 42, ey - 40), (cx - 52, ey - 8), (cx - 175, ey - 44)], fill=INK)
        d.polygon([(cx + 165, ey - 76), (cx + 42, ey - 40), (cx + 52, ey - 8), (cx + 175, ey - 44)], fill=INK)
        d.line([(cx - 146, ey + 18), (cx - 48, ey + 14)], fill=INK, width=24)
        d.line([(cx + 48, ey + 14), (cx + 146, ey + 18)], fill=INK, width=24)
        v6t._draw_clenched_teeth(d, cx, cy + 100)

    elif expr == "angry_exert":
        # Exact Chop #2 f0024-f0033 REF: furious angled V-brows + tightly squeezed horizontal eyes + compact clenched teeth!
        d.polygon([(cx - 176, ey - 86), (cx - 38, ey - 42), (cx - 48, ey - 10), (cx - 186, ey - 54)], fill=INK)
        d.polygon([(cx + 176, ey - 86), (cx + 38, ey - 42), (cx + 48, ey - 10), (cx + 186, ey - 54)], fill=INK)
        d.line([(cx - 148, ey + 20), (cx - 46, ey + 20)], fill=INK, width=24)
        d.line([(cx + 46, ey + 20), (cx + 148, ey + 20)], fill=INK, width=24)
        v6t._draw_clenched_teeth(d, cx, cy + 106, w=72, h=42)

    elif expr == "flinch_squint":
        # Exact f0070-f0077 REF: dust impact wince (> < eyes + tense mouth)!
        d.line([(cx - 158, ey - 28), (cx - 56, ey + 10), (cx - 158, ey + 46)], fill=INK, width=22, joint="curve")
        d.line([(cx + 158, ey - 28), (cx + 56, ey + 10), (cx + 158, ey + 46)], fill=INK, width=22, joint="curve")
        v6t._draw_clenched_teeth(d, cx, cy + 108, w=66, h=36)

    elif expr == "look_up_wide":
        # Exact f0078-f0081 REF: wide round OO eyes with pupils looking UP toward retracting blimp hook!
        for ox in (-106, 106):
            d.ellipse([cx + ox - 74, ey - 58, cx + ox + 74, ey + 90], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 18, ey - 38, cx + ox + 18, ey - 2], fill=INK)  # Pupils shifted UP!
        d.ellipse([cx - 26, cy + 104, cx + 26, cy + 144], fill=INK)

    elif expr == "chat_left":
        # Exact Shot 2 Left German Soldier f0176-f0208: relaxed half-lidded eyes + casual open smiling mouth!
        d.line([(cx - 148, ey - 6), (cx - 46, ey - 4)], fill=INK, width=22)
        d.line([(cx + 46, ey - 4), (cx + 148, ey - 6)], fill=INK, width=22)
        d.pieslice([cx - 110, ey - 24, cx - 44, ey + 40], 0, 180, fill=INK)
        d.pieslice([cx + 68, ey - 24, cx + 134, ey + 40], 0, 180, fill=INK)  # Slight gaze right toward buddy
        d.chord([cx - 76, cy + 54, cx + 76, cy + 148], 0, 180, fill=INK)
        d.chord([cx - 56, cy + 64, cx + 56, cy + 114], 0, 180, fill=WHITE)

    elif expr == "skeptical_listen":
        # Exact Shot 2 Right German Soldier listening f0176-f0209: half-lidded eyes glancing left + slanted frown `/`!
        d.line([(cx - 148, ey + 0), (cx - 46, ey + 4)], fill=INK, width=22)
        d.line([(cx + 46, ey + 4), (cx + 148, ey + 0)], fill=INK, width=22)
        d.pieslice([cx - 134, ey - 16, cx - 68, ey + 46], 0, 180, fill=INK)  # Glancing left toward buddy
        d.pieslice([cx + 44, ey - 16, cx + 110, ey + 46], 0, 180, fill=INK)
        d.line([(cx - 44, cy + 110), (cx + 44, cy + 84)], fill=INK, width=20)

    elif expr == "chat_right":
        # Exact Shot 2 Right German Soldier gesturing f0212-f0225: half-lidded eyes + cheerful talking toothy grin!
        d.line([(cx - 146, ey - 8), (cx - 46, ey - 6)], fill=INK, width=22)
        d.line([(cx + 46, ey - 6), (cx + 146, ey - 8)], fill=INK, width=22)
        d.pieslice([cx - 122, ey - 24, cx - 56, ey + 40], 0, 180, fill=INK)
        d.pieslice([cx + 56, ey - 24, cx + 122, ey + 40], 0, 180, fill=INK)
        d.chord([cx - 94, cy + 48, cx + 94, cy + 152], 0, 180, fill=WHITE, outline=INK, width=20)

    elif expr == "comedic_ooo":
        # Exact Shot 2 f0226-f0228 REF: sudden 3-frame pop WIDE OPEN round OO eyes + tiny dot pupils + tiny 'o' mouth!
        for ox in (-104, 104):
            d.ellipse([cx + ox - 82, ey - 64, cx + ox + 82, ey + 100], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 14, ey + 4, cx + ox + 14, ey + 32], fill=INK)
        d.ellipse([cx - 28, cy + 104, cx + 28, cy + 150], fill=INK)

    elif expr == "look_left":
        d.line([(cx - 148, ey + 4), (cx - 46, ey + 4)], fill=INK, width=22)
        d.line([(cx + 46, ey + 4), (cx + 148, ey + 4)], fill=INK, width=22)
        d.pieslice([cx - 142, ey - 14, cx - 78, ey + 46], 0, 180, fill=INK)
        d.pieslice([cx + 42, ey - 14, cx + 106, ey + 46], 0, 180, fill=INK)
        d.line([(cx - 42, cy + 96), (cx + 42, cy + 96)], fill=INK, width=18)

    elif expr == "look_right":
        d.line([(cx - 148, ey + 4), (cx - 46, ey + 4)], fill=INK, width=22)
        d.line([(cx + 46, ey + 4), (cx + 148, ey + 4)], fill=INK, width=22)
        d.pieslice([cx - 106, ey - 14, cx - 42, ey + 46], 0, 180, fill=INK)
        d.pieslice([cx + 78, ey - 14, cx + 142, ey + 46], 0, 180, fill=INK)
        d.line([(cx - 42, cy + 96), (cx + 42, cy + 96)], fill=INK, width=18)

    # ---- ACT 2 MICRO-ACTING EXPRESSIONS (Shot 3 Dummy Sniper + Shot 4A/4B Cannons & Tiny Gag!) ----
    elif expr in ("worried_wavy", "worried_sweat"):
        # Exact f0335 REF: skeptical flat half-lidded eyes + cute wavy frown `~` (+ optional anime sweat drop @ f0342!)
        d.line([(cx - 156, ey + 0), (cx - 46, ey + 4)], fill=INK, width=22)
        d.line([(cx + 46, ey + 4), (cx + 156, ey + 0)], fill=INK, width=22)
        d.pieslice([cx - 122, ey - 18, cx - 54, ey + 46], 0, 180, fill=INK)
        d.pieslice([cx + 54, ey - 18, cx + 122, ey + 46], 0, 180, fill=INK)
        _draw_wavy_frown(d, cx, cy + 104)
        if expr == "worried_sweat":
            _draw_sweat_drop(d, cx + 215, ey - 85)

    elif expr in ("worried_blink", "worried_sweat_blink"):
        # Synchronized 2-frame blink f0315-f0316 / nervous blink f0343-f0344!
        d.line([(cx - 154, ey + 14), (cx - 48, ey + 14)], fill=INK, width=22)
        d.line([(cx + 48, ey + 14), (cx + 154, ey + 14)], fill=INK, width=22)
        _draw_wavy_frown(d, cx, cy + 104)
        if expr == "worried_sweat_blink":
            _draw_sweat_drop(d, cx + 215, ey - 85)

    elif expr == "wince_sweat_teeth":
        # Exact f0351 REF: squinting almond eyes + compact clenched teeth grid + blue sweat drop!
        for ox in (-104, 104):
            d.ellipse([cx + ox - 74, ey - 16, cx + ox + 74, ey + 44], fill=WHITE, outline=INK, width=20)
            d.ellipse([cx + ox - 18, ey - 2, cx + ox + 18, ey + 32], fill=INK)
        v6t._draw_clenched_teeth(d, cx, cy + 114, w=78, h=46)
        _draw_sweat_drop(d, cx + 215, ey - 85)

    elif expr == "shut_sweat_teeth":
        # Exact f0354 REF: squeezed shut horizontal eyes (— —) + clenched teeth grid + blue sweat drop!
        d.line([(cx - 152, ey + 16), (cx - 46, ey + 18)], fill=INK, width=24)
        d.line([(cx + 46, ey + 18), (cx + 152, ey + 16)], fill=INK, width=24)
        v6t._draw_clenched_teeth(d, cx, cy + 114, w=78, h=46)
        _draw_sweat_drop(d, cx + 215, ey - 85)

    elif expr == "doubletake_sweat":
        # Exact f0370 REF: Right Scout shocked double-take (wide OO eyes + wavy frown + blue sweat drop!)
        for ox in (-104, 104):
            d.ellipse([cx + ox - 76, ey - 58, cx + ox + 76, ey + 92], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 16, ey + 2, cx + ox + 16, ey + 34], fill=INK)
        _draw_wavy_frown(d, cx, cy + 120)
        _draw_sweat_drop(d, cx + 215, ey - 85)

    elif expr == "dummy_cracked":
        # Exact f0351 REF: goofy painted dummy smile + jagged thick black spiderweb fracture lines!
        d.arc([cx - 160, ey - 108, cx - 40, ey - 32], 195, 345, fill=INK, width=20)
        d.arc([cx + 40, ey - 108, cx + 160, ey - 32], 195, 345, fill=INK, width=20)
        d.ellipse([cx - 132, ey - 16, cx - 64, ey + 52], fill=INK)
        d.ellipse([cx + 64, ey - 16, cx + 132, ey + 52], fill=INK)
        d.ellipse([cx - 118, ey - 4, cx - 98, ey + 16], fill=WHITE)
        d.ellipse([cx + 78, ey - 4, cx + 98, ey + 16], fill=WHITE)
        d.chord([cx - 175, cy + 28, cx + 175, cy + 168], 5, 175, fill=WHITE, outline=INK, width=18)
        for tx in range(cx - 130, cx + 135, 34):
            d.line([(tx, cy + 92), (tx, cy + 158)], fill=INK, width=10)
        # Jagged radiating impact fracture spiderweb centered on left cheek/eye
        fx, fy = cx - 35, cy + 18
        cracks = [
            [(fx, fy), (fx - 95, fy - 42), (fx - 210, fy - 18)],
            [(fx, fy), (fx - 125, fy + 52), (fx - 225, fy + 125)],
            [(fx, fy), (fx - 18, fy - 110), (fx + 22, fy - 210)],
            [(fx, fy), (fx + 108, fy - 46), (fx + 205, fy - 12)],
            [(fx, fy), (fx + 78, fy + 85), (fx + 145, fy + 180)],
            [(fx, fy), (fx - 45, fy + 115), (fx - 88, fy + 215)],
        ]
        for pts in cracks:
            d.line(pts, fill=INK, width=14, joint="curve")

    elif expr == "shut_wavy":
        # Gunner #5 f0481-f0483: eyes still shut while relaxing teeth into wavy frown `~`!
        d.line([(cx - 150, ey + 16), (cx - 46, ey + 16)], fill=INK, width=22)
        d.line([(cx + 46, ey + 16), (cx + 150, ey + 16)], fill=INK, width=22)
        _draw_wavy_frown(d, cx, cy + 108)

    elif expr == "peek_one_eye_wavy":
        # Exact f0484 REF: iconic ONE-EYED PEEK (left-screen eye wide open O with dot pupil, right-screen eye shut —, wavy frown ~)
        d.arc([cx - 166, ey - 102, cx - 38, ey - 46], 200, 340, fill=INK, width=20)
        d.line([(cx + 48, ey - 54), (cx + 158, ey - 60)], fill=INK, width=20)
        d.ellipse([cx - 166, ey - 44, cx - 38, ey + 84], fill=WHITE, outline=INK, width=22)
        d.ellipse([cx - 116, ey + 6, cx - 88, ey + 34], fill=INK)
        d.line([(cx + 48, ey + 20), (cx + 156, ey + 20)], fill=INK, width=24)
        _draw_wavy_frown(d, cx, cy + 118)

    elif expr == "peek_one_eye_grin":
        # Exact f0485-f0487 REF: keeps one-eyed peek O — while curling into delighted mischievous grin!
        d.arc([cx - 166, ey - 106, cx - 38, ey - 50], 200, 340, fill=INK, width=20)
        d.line([(cx + 48, ey - 58), (cx + 158, ey - 64)], fill=INK, width=20)
        d.ellipse([cx - 166, ey - 44, cx - 38, ey + 84], fill=WHITE, outline=INK, width=22)
        d.ellipse([cx - 116, ey + 6, cx - 88, ey + 34], fill=INK)
        d.line([(cx + 48, ey + 20), (cx + 156, ey + 20)], fill=INK, width=24)
        d.chord([cx - 108, cy + 56, cx + 108, cy + 164], 0, 180, fill=WHITE, outline=INK, width=20)

    elif expr == "happy_proud_v9":
        # Exact f0489 REF: cheerful raised brows + joyous upward crescents (^ ^) + beaming open toothy grin!
        d.arc([cx - 168, ey - 104, cx - 44, ey - 48], 200, 340, fill=INK, width=20)
        d.arc([cx + 44, ey - 104, cx + 168, ey - 48], 200, 340, fill=INK, width=20)
        d.arc([cx - 164, ey - 22, cx - 42, ey + 56], 195, 345, fill=INK, width=24)
        d.arc([cx + 42, ey - 22, cx + 164, ey + 56], 195, 345, fill=INK, width=24)
        d.chord([cx - 122, cy + 54, cx + 122, cy + 178], 0, 180, fill=WHITE, outline=INK, width=20)

    elif expr == "brace_clench_clean":
        # Exact f0349 Right Scout / f0414 Gunners / f0476 Hero #5: ZERO sweat drop!
        # Furrowed V-brows + squeezed shut horizontal eyes + compact clenched teeth grid!
        d.line([(cx - 158, ey - 58), (cx - 46, ey - 32)], fill=INK, width=22)
        d.line([(cx + 158, ey - 58), (cx + 46, ey - 32)], fill=INK, width=22)
        d.line([(cx - 150, ey + 18), (cx - 46, ey + 20)], fill=INK, width=24)
        d.line([(cx + 46, ey + 20), (cx + 150, ey + 18)], fill=INK, width=24)
        v6t._draw_clenched_teeth(d, cx, cy + 114, w=76, h=46)

    elif expr == "smug_grin_v9":
        # Exact f0335 Right Scout: cocky half-lidded eyes with pupils + wide toothy grin!
        d.line([(cx - 154, ey - 4), (cx - 44, ey - 2)], fill=INK, width=22)
        d.line([(cx + 44, ey - 2), (cx + 154, ey - 4)], fill=INK, width=22)
        d.pieslice([cx - 122, ey - 22, cx - 54, ey + 44], 0, 180, fill=INK)
        d.pieslice([cx + 54, ey - 22, cx + 122, ey + 44], 0, 180, fill=INK)
        d.chord([cx - 102, cy + 52, cx + 102, cy + 158], 0, 180, fill=INK)
        d.chord([cx - 82, cy + 62, cx + 82, cy + 112], 0, 180, fill=WHITE)

    elif expr == "painter_smug":
        # Exact f0626 Bark Painter: raised left brow + cool half-lidded eyes glancing right + cute open smirk!
        d.line([(cx - 158, ey - 84), (cx - 56, ey - 58)], fill=INK, width=24)
        d.line([(cx + 52, ey - 52), (cx + 154, ey - 58)], fill=INK, width=24)
        d.line([(cx - 156, ey - 6), (cx - 44, ey + 4)], fill=INK, width=22)
        d.line([(cx + 44, ey + 4), (cx + 156, ey - 6)], fill=INK, width=22)
        d.pieslice([cx - 114, ey - 20, cx - 48, ey + 48], 0, 180, fill=INK)
        d.pieslice([cx + 68, ey - 20, cx + 134, ey + 48], 0, 180, fill=INK)
        d.chord([cx - 56, cy + 58, cx + 56, cy + 148], 10, 185, fill=INK)

    elif expr == "look_up_wavy":
        # Exact f0558/f0582: wide round OO eyes with pupils looking UP at descending hollow tree + wavy mouth `~`!
        for ox in (-96, 96):
            d.ellipse([cx + ox - 74, ey - 64, cx + ox + 74, ey + 84], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 16, ey - 32, cx + ox + 16, ey + 0], fill=INK)
        _draw_wavy_frown(d, cx, cy + 112, w=72)

    elif expr == "general_grim":
        # Exact f0930/f0948 Bunker War-Map General: grim dark eyes peeking under Pickelhaube visor + thick drooping charcoal mustache!
        d.ellipse([cx - 118, ey - 14, cx - 56, ey + 48], fill=INK)
        d.ellipse([cx + 56, ey - 14, cx + 118, ey + 48], fill=INK)
        # Drooping horseshoe walrus mustache (`f0948` iconic silhouette!)
        must_pts = [
            (cx - 188, cy + 178), (cx - 156, cy + 88), (cx - 66, cy + 48), (cx, cy + 44),
            (cx + 66, cy + 48), (cx + 156, cy + 88), (cx + 188, cy + 178),
            (cx + 132, cy + 172), (cx + 92, cy + 108), (cx, cy + 92),
            (cx - 92, cy + 108), (cx - 132, cy + 172),
        ]
        d.polygon(must_pts, fill=(92, 92, 98, 255), outline=INK)
        d.line(must_pts + [must_pts[0]], fill=INK, width=18, joint="curve")
        # Grim downturned frown peeking right under mustache center
        d.arc([cx - 56, cy + 106, cx + 56, cy + 162], 200, 340, fill=INK, width=18)

    elif expr == "dead_xx":
        # Exact f1025/f1029 Act 5A knocked-out German: crisp cartoon X X eyes + slack wavy frown!
        for ox in (-96, 96):
            d.line([(cx + ox - 56, ey - 46), (cx + ox + 56, ey + 46)], fill=INK, width=26)
            d.line([(cx + ox + 56, ey - 46), (cx + ox - 56, ey + 46)], fill=INK, width=26)
        _draw_wavy_frown(d, cx, cy + 114, w=76)

    v6t.save_tex(im, filename, (1024, 1024))


def _draw_wavy_frown(d, cx, cy, w=86):
    """Crisp Ricks Clips wavy squiggle frown `~` matching f0335 & f0484."""
    pts = [
        (cx - w, cy + 18),
        (cx - w * 0.55, cy - 10),
        (cx - w * 0.20, cy - 16),
        (cx, cy - 4),
        (cx + w * 0.22, cy + 10),
        (cx + w * 0.58, cy + 6),
        (cx + w, cy - 14),
    ]
    d.line(pts, fill=INK, width=22, joint="curve")


def _draw_sweat_drop(d, sx, sy):
    """Classic Ricks Clips pale-cyan anime sweat drop with white specular highlight (f0342..f0370!)."""
    drop_col = (146, 224, 255, 255)
    # Teardrop silhouette
    d.polygon([(sx, sy - 66), (sx + 46, sy + 20), (sx - 46, sy + 20)], fill=drop_col)
    d.ellipse([sx - 46, sy - 14, sx + 46, sy + 72], fill=drop_col)
    # Crisp dark ink outline around teardrop
    d.line([(sx, sy - 68), (sx + 46, sy + 18)], fill=INK, width=14)
    d.line([(sx, sy - 68), (sx - 46, sy + 18)], fill=INK, width=14)
    d.arc([sx - 46, sy - 14, sx + 46, sy + 72], -12, 192, fill=INK, width=14)
    # Crisp white highlight oval
    d.ellipse([sx - 24, sy + 4, sx - 6, sy + 36], fill=WHITE)


def generate_all():
    specs = [
        ("face_blink.png", "blink"),
        ("face_smug_blink.png", "smug_blink"),
        ("face_deadpan_blink.png", "deadpan_blink"),
        ("face_angry_blink.png", "angry_blink"),
        ("face_angry_exert.png", "angry_exert"),
        ("face_flinch_squint.png", "flinch_squint"),
        ("face_look_up_wide.png", "look_up_wide"),
        ("face_chat_left.png", "chat_left"),
        ("face_skeptical_listen.png", "skeptical_listen"),
        ("face_chat_right.png", "chat_right"),
        ("face_comedic_ooo.png", "comedic_ooo"),
        ("face_look_left.png", "look_left"),
        ("face_look_right.png", "look_right"),
        # Act 2 micro-acting faces
        ("face_worried_wavy.png", "worried_wavy"),
        ("face_worried_blink.png", "worried_blink"),
        ("face_worried_sweat.png", "worried_sweat"),
        ("face_worried_sweat_blink.png", "worried_sweat_blink"),
        ("face_wince_sweat_teeth.png", "wince_sweat_teeth"),
        ("face_shut_sweat_teeth.png", "shut_sweat_teeth"),
        ("face_doubletake_sweat.png", "doubletake_sweat"),
        ("face_dummy_cracked.png", "dummy_cracked"),
        ("face_shut_wavy.png", "shut_wavy"),
        ("face_peek_one_eye_wavy.png", "peek_one_eye_wavy"),
        ("face_peek_one_eye_grin.png", "peek_one_eye_grin"),
        ("face_happy_proud_v9.png", "happy_proud_v9"),
        ("face_brace_clench_clean.png", "brace_clench_clean"),
        ("face_smug_grin_v9.png", "smug_grin_v9"),
        ("face_painter_smug.png", "painter_smug"),
        ("face_look_up_wavy.png", "look_up_wavy"),
        ("face_general_grim.png", "general_grim"),
        ("face_dead_xx.png", "dead_xx"),
    ]
    for fn, ex in specs:
        make_v9_face(fn, ex)
    print(f"V9_TEXTURES_OK: generated {len(specs)} micro-acting faces in {TEX_DIR}")


if __name__ == "__main__":
    generate_all()

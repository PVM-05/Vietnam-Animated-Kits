"""V4 Hybrid 3D Texture Generator:
1. Transparent high-res (1024x1024) crisp facial expressions (NO head outline baked in — Blender 3D Solidify generates real 3D outline!).
2. Subtle mottled-cloth cylindrical uniform textures (khaki, feldgrau, imperial general, VN bo doi) with crisp 3px internal details.
3. Two luminous 2048x2048 painterly Ricks-Clips sky backdrops (bright cobalt day + warm golden sunset) — replacing old dull grey skies!
Output: e:\\Animation\\animated-shorts-kit\\code\\blender_hybrid_v4\\textures\\
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFilter

TEX_DIR = r"e:\Animation\animated-shorts-kit\code\blender_hybrid_v4\textures"
os.makedirs(TEX_DIR, exist_ok=True)

INK = (32, 20, 25, 255)      # Warm espresso-plum #201419 (never dead jet black!)
WHITE = (252, 249, 244, 255)
SWEAT = (168, 226, 255, 255)


def save_tex(im, name, size=None):
    if size:
        im = im.resize(size, Image.Resampling.LANCZOS)
    im.save(os.path.join(TEX_DIR, name))


# ==================== 1. TRANSPARENT FACE OVERLAYS (MAPPED ON 3D SPHERE HEAD!) ====================

def make_face_tex(name, expr, sweat=False):
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = 512, 520
    ey = cy - 42

    if expr == "angry":
        # Thick angled brows + half-lidded intense eyes + rounded rectangular clenched teeth (crop_char_chop.png!)
        d.polygon([(cx - 165, ey - 78), (cx - 42, ey - 42), (cx - 52, ey - 10), (cx - 175, ey - 46)], fill=INK)
        d.polygon([(cx + 165, ey - 78), (cx + 42, ey - 42), (cx + 52, ey - 10), (cx + 175, ey - 46)], fill=INK)
        # Half-lidded glaring eyes right under brows
        d.line([(cx - 135, ey + 18), (cx - 46, ey + 4)], fill=INK, width=22)
        d.line([(cx + 46, ey + 4), (cx + 135, ey + 18)], fill=INK, width=22)
        d.pieslice([cx - 118, ey - 16, cx - 56, ey + 46], 0, 180, fill=INK)
        d.pieslice([cx + 56, ey - 16, cx + 118, ey + 46], 0, 180, fill=INK)
        # Clenched teeth box
        d.rounded_rectangle([cx - 88, cy + 52, cx + 88, cy + 148], radius=28, fill=WHITE, outline=INK, width=16)
        d.line([(cx - 82, cy + 100), (cx + 82, cy + 100)], fill=INK, width=11)
        for tx in (-42, 0, 42):
            d.line([(cx + tx, cy + 56), (cx + tx, cy + 144)], fill=INK, width=10)

    elif expr == "shock_wide":
        # BOLD 1.6x bigger panicked circular eyes + expressive angled worried/shocked brows (micro_02_binos.jpg REF!)
        d.polygon([(cx - 210, ey - 102), (cx - 48, ey - 134), (cx - 56, ey - 104), (cx - 216, ey - 72)], fill=INK)
        d.polygon([(cx + 210, ey - 102), (cx + 48, ey - 134), (cx + 56, ey - 104), (cx + 216, ey - 72)], fill=INK)
        for ox in (-112, 112):
            d.ellipse([cx + ox - 84, ey - 68, cx + ox + 84, ey + 100], fill=WHITE, outline=INK, width=22)
            d.ellipse([cx + ox - 16, ey - 2, cx + ox + 16, ey + 30], fill=INK)
        d.arc([cx - 58, cy + 108, cx + 58, cy + 174], 195, 345, fill=INK, width=22)

    elif expr == "focus_bino":
        # Clean determined expression behind REAL 3D binoculars (small tense frown visible beneath lenses!)
        d.arc([cx - 48, cy + 68, cx + 48, cy + 124], 195, 345, fill=INK, width=18)

    elif expr == "general_furious":
        # Furious thick V-brows touching eyes + WIDE drooping horseshoe grey walrus mustache + roaring mouth (micro_03_finale.jpg REF!)
        d.polygon([(cx - 195, ey - 92), (cx - 32, ey - 24), (cx - 46, ey + 12), (cx - 208, ey - 52)], fill=INK)
        d.polygon([(cx + 195, ey - 92), (cx + 32, ey - 24), (cx + 46, ey + 12), (cx + 208, ey - 52)], fill=INK)
        d.ellipse([cx - 126, ey - 4, cx - 54, ey + 68], fill=INK)
        d.ellipse([cx + 54, ey - 4, cx + 126, ey + 68], fill=INK)
        # Wide open roaring dark crimson mouth framed cleanly under the horseshoe mustache
        d.ellipse([cx - 118, cy + 56, cx + 118, cy + 206], fill=(92, 28, 34, 255), outline=INK, width=20)
        d.chord([cx - 78, cy + 130, cx + 78, cy + 198], 180, 360, fill=(158, 56, 62, 255))
        # Iconic WIDE drooping horseshoe dark-charcoal walrus mustache (micro_03_finale.jpg REF!)
        m_outer = []
        m_inner = []
        for k in range(25):
            u = k / 24.0
            ang = math.pi * (1.03 + u * 0.94)
            m_outer.append((cx + 232 * math.cos(ang), cy + 205 + 178 * math.sin(ang)))
        for k in range(24, -1, -1):
            u = k / 24.0
            ang = math.pi * (1.06 + u * 0.88)
            m_inner.append((cx + 142 * math.cos(ang), cy + 215 + 112 * math.sin(ang)))
        d.polygon(m_outer + m_inner, fill=(58, 56, 66, 255), outline=INK)
        d.line(m_outer + [m_inner[0]], fill=INK, width=20, joint="curve")
        d.line(m_inner + [m_outer[0]], fill=INK, width=18, joint="curve")
        # Subtle steel-grey highlight rim along upper mustache crest
        m_hi = [(cx + 190 * math.cos(math.pi * (1.14 + (k / 16.0) * 0.72)),
                 cy + 202 + 146 * math.sin(math.pi * (1.14 + (k / 16.0) * 0.72))) for k in range(17)]
        d.line(m_hi, fill=(116, 118, 128, 255), width=14, joint="curve")

    elif expr == "smug":
        d.line([(cx - 150, ey - 50), (cx - 48, ey - 36)], fill=INK, width=20)
        d.line([(cx + 48, ey - 60), (cx + 150, ey - 32)], fill=INK, width=20)
        d.pieslice([cx - 120, ey - 14, cx - 50, ey + 44], 0, 180, fill=INK)
        d.pieslice([cx + 50, ey - 14, cx + 120, ey + 44], 0, 180, fill=INK)
        d.arc([cx - 88, cy + 32, cx + 88, cy + 132], 15, 165, fill=INK, width=18)

    if sweat:
        sx, sy = cx - 220, cy - 115
        d.polygon([(sx, sy - 68), (sx - 40, sy + 20), (sx + 40, sy + 20)], fill=SWEAT, outline=INK)
        d.ellipse([sx - 40, sy - 10, sx + 40, sy + 64], fill=SWEAT, outline=INK, width=14)
        d.polygon([(sx, sy - 56), (sx - 30, sy + 18), (sx + 30, sy + 18)], fill=SWEAT)

    save_tex(im, name, (1024, 1024))


# ==================== 2. MOTTLED CLOTH UNIFORM WRAPS (FOR 3D BEAN CAPSULE TORSO!) ====================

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
    """Front-mapped 1024x1024 uniform wrap with subtle cloth grain & crisp 3px internal details."""
    W, H = 1024, 1024
    if style == "british":
        base = (206, 168, 52)
        pock = (182, 144, 42)
        pouch = (168, 130, 38)
        buck = (232, 204, 96)
    elif style == "german":
        base = (112, 126, 136)
        pock = (96, 108, 118)
        pouch = (62, 68, 76)
        buck = (188, 198, 206)
    elif style == "general":
        base = (78, 98, 116)
        pock = (64, 82, 98)
        pouch = (52, 58, 68)
        buck = (242, 198, 48)
    else:  # vietnam_bo_doi
        base = (108, 128, 68)
        pock = (90, 108, 56)
        pouch = (84, 68, 42)
        buck = (218, 184, 70)

    im = Image.new("RGBA", (W, H), base + (255,))
    im = add_mottled_cloth_grain(im, base, amount=18, seed=hash(name) & 0xFFFF)
    d = ImageDraw.Draw(im)

    # BOLD 18-22px interior marker ink lines matching Solidify outer silhouette (micro_01 & micro_03 REF!)
    cx = 512
    if style == "general":
        # Big Bold Crimson Imperial Bandana Scarf draping wide across chest + 8 Gold Buttons + Red Coat Trim!
        d.polygon([(cx - 315, 0), (cx + 315, 0), (cx + 165, 210), (cx + 10, 415), (cx - 165, 210)],
                  fill=(184, 28, 36, 255), outline=INK)
        d.line([(cx - 315, 0), (cx - 165, 210), (cx + 10, 415), (cx + 165, 210), (cx + 315, 0)], fill=INK, width=22, joint="curve")
        # Bold vertical red coat edge line
        d.line([(cx + 68, 355), (cx + 68, 975)], fill=(176, 30, 38, 255), width=22)
        d.line([(cx + 82, 355), (cx + 82, 975)], fill=INK, width=12)
        # Bold slate-grey belt with gold buckle
        d.rectangle([0, 562, W, 658], fill=pouch + (255,), outline=INK, width=18)
        d.rectangle([cx - 52, 548, cx + 52, 668], fill=buck + (255,), outline=INK, width=18)
        d.rectangle([cx - 24, 574, cx + 24, 642], fill=pouch + (255,), outline=INK, width=12)
        # 8 Large Gleaming Double-Breasted Gold Brass Buttons!
        for by in (368, 472, 732, 834):
            for bx in (cx - 108, cx + 108):
                d.ellipse([bx - 32, by - 32, bx + 32, by + 32], fill=buck + (255,), outline=INK, width=15)
                d.ellipse([bx - 14, by - 16, bx - 2, by - 4], fill=(255, 248, 204, 255))
        # Bold side hip pockets
        for px0, px1 in [(cx - 226, cx - 108), (cx + 108, cx + 226)]:
            d.rectangle([px0, 712, px1, 836], fill=pock + (255,), outline=INK, width=16)
            d.line([(px0, 750), (px1, 750)], fill=INK, width=14)
    else:
        # Bold center placket line + large buttons
        d.line([(cx, 30), (cx, 990)], fill=INK, width=16)
        for by in (250, 392, 785):
            d.ellipse([cx - 22, by - 22, cx + 22, by + 22], fill=pock + (255,), outline=INK, width=13)
        # Bold upper chest pockets with buttoned flaps
        for px0, px1 in [(cx - 210, cx - 44), (cx + 44, cx + 210)]:
            d.rectangle([px0, 138, px1, 324], fill=pock + (255,), outline=INK, width=18)
            d.polygon([(px0, 138), (px1, 138), (px1, 198), ((px0 + px1) // 2, 228), (px0, 198)],
                      fill=pock + (255,), outline=INK)
            d.line([(px0, 198), ((px0 + px1) // 2, 228), (px1, 198)], fill=INK, width=16)
            d.ellipse([((px0 + px1) // 2) - 14, 182, ((px0 + px1) // 2) + 14, 210], fill=buck + (255,), outline=INK, width=10)
            # Bold lower hip pockets
            d.rectangle([px0, 682, px1, 856], fill=pock + (255,), outline=INK, width=18)
            d.line([(px0, 734), (px1, 734)], fill=INK, width=16)
            d.ellipse([((px0 + px1) // 2) - 14, 758, ((px0 + px1) // 2) + 14, 786], fill=buck + (255,), outline=INK, width=10)
        # Bold full-wrap belt + 6 chunky ammo pouches (EXACT match to micro_01_chop.jpg REF!)
        d.rectangle([0, 488, W, 616], fill=pouch + (255,), outline=INK, width=18)
        for ox in (-254, -180, -106, 46, 120, 194):
            d.rectangle([cx + ox, 468, cx + ox + 64, 634], fill=pouch + (255,), outline=INK, width=17)
            d.line([(cx + ox, 526), (cx + ox + 64, 526)], fill=INK, width=14)
            d.ellipse([cx + ox + 21, 496, cx + ox + 43, 518], fill=buck + (255,), outline=INK, width=10)
        # Bold central belt buckle
        d.rectangle([cx - 44, 492, cx + 44, 610], fill=buck + (255,), outline=INK, width=18)
        d.rectangle([cx - 20, 518, cx + 20, 586], fill=pouch + (255,), outline=INK, width=12)

    save_tex(im, name, (1024, 1024))


# ==================== 3. LUMINOUS PAINTERLY RICKS-CLIPS SKIES (2048x2048!) ====================

def make_painterly_sky(name, mode="day"):
    """Crisp high-contrast painterly stylized sky (2048x1536) — sharp billowing cumulus silhouettes,
    intense electric cobalt sky pockets, rich slate-lavender cloud bellies, glowing luminous horizon
    (ZERO blurry fog!)."""
    import numpy as np

    W, H = 2048, 1536

    def smooth_noise(gh, gw, seed_offset=0):
        r = np.random.default_rng((1916 if mode == "day" else 1918) + seed_offset)
        grid = r.random((gh, gw), dtype=np.float32)
        im_n = Image.fromarray((grid * 255).astype(np.uint8), mode="L").resize((W, H), Image.Resampling.BICUBIC)
        return np.asarray(im_n, dtype=np.float32) / 255.0

    y = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    x = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]

    # Crisp multi-octave cumulus + foreshortened perspective cloud ribbons near horizon!
    n1 = smooth_noise(6, 9, 11)
    n2 = smooth_noise(14, 20, 23)
    n3 = smooth_noise(32, 46, 37)
    n4 = smooth_noise(72, 96, 53)
    band_n = smooth_noise(36, 10, 71)
    band_n2 = smooth_noise(84, 22, 89)

    fbm_high = 0.44 * n1 + 0.30 * n2 + 0.17 * n3 + 0.09 * n4
    fbm_low = 0.52 * band_n + 0.32 * band_n2 + 0.16 * n3
    w_low = np.clip((y - 0.34) / 0.34, 0.0, 1.0)
    cloud_raw = fbm_high * (1.0 - 0.72 * w_low) + fbm_low * (0.72 * w_low)

    # Open vivid electric-cobalt sky windows in upper-right & upper-left (exact Ricks Clips r01 framing!)
    pocket1 = np.exp(-(((x - 0.78) / 0.15) ** 2 + ((y - 0.15) / 0.17) ** 2))
    pocket2 = np.exp(-(((x - 0.94) / 0.11) ** 2 + ((y - 0.36) / 0.11) ** 2))
    pocket3 = np.exp(-(((x - 0.14) / 0.15) ** 2 + ((y - 0.11) / 0.12) ** 2))
    cloud_field = cloud_raw - 0.40 * pocket1 - 0.28 * pocket2 - 0.22 * pocket3

    # CRISP painterly cloud edge (tighter transition 0.12 instead of blurry 0.24!)
    cloud_alpha = np.clip((cloud_field - 0.32) / 0.12, 0.0, 1.0)
    cloud_alpha = cloud_alpha * cloud_alpha * (3.0 - 2.0 * cloud_alpha)
    hor_fade = np.clip((0.70 - y) / 0.07, 0.0, 1.0)
    cloud_alpha *= hor_fade

    # Strong painterly lighting contrast inside clouds: bright sunlit white crests + deep slate-lavender bellies!
    pad_cf = np.pad(cloud_field, ((36, 0), (26, 0)), mode='edge')
    shift_y = pad_cf[:-36, 26:]
    shift_x = pad_cf[36:, :-26]
    lit_raw = 0.52 + (cloud_field - (0.68 * shift_y + 0.32 * shift_x)) * 4.4 + (0.48 - cloud_field) * 0.55
    lit_grad = np.clip(lit_raw, 0.0, 1.0)
    # Slightly posterized painterly S-curve for rich graphic Ricks Clips cloud shading!
    lit_grad = lit_grad * lit_grad * (3.0 - 2.0 * lit_grad)

    if mode == "day":
        top_c = np.array([18, 114, 238], dtype=np.float32)    # Electric deep cobalt blue (#1272ee)
        mid_c = np.array([124, 178, 242], dtype=np.float32)   # Bright airy cornflower
        hor_c = np.array([252, 249, 244], dtype=np.float32)   # Luminous warm-white horizon
        cld_hi = np.array([253, 253, 252], dtype=np.float32)  # Pure bright white cloud tops
        cld_sh = np.array([120, 126, 166], dtype=np.float32)  # Airy soft lavender-indigo cloud belly!
    elif mode == "clear_band":
        # Exact Act 4 Sunrise sky (media_1797228758704_ab3e1342.jpg): deep royal cobalt top + ONE luminous white horizon cloud ribbon!
        top_c = np.array([14, 82, 214], dtype=np.float32)
        mid_c = np.array([42, 120, 234], dtype=np.float32)
        hor_c = np.array([248, 248, 252], dtype=np.float32)
        cld_hi = np.array([254, 253, 250], dtype=np.float32)
        cld_sh = np.array([218, 224, 242], dtype=np.float32)
        # Single dramatic bright white horizontal cloud bank sitting between y=0.38..0.60
        band_y = np.exp(-(((y - 0.50 + 0.04 * (n1 - 0.5)) / 0.085) ** 2))
        cloud_alpha = np.clip((band_y + 0.25 * (n2 - 0.5) - 0.22) / 0.24, 0.0, 1.0)
        lit_grad = np.clip(0.75 + 0.35 * (0.50 - y) * 4.0, 0.0, 1.0)
    else:  # golden sunset (act6_finale_f1985.png!)
        top_c = np.array([104, 126, 194], dtype=np.float32)   # Luminous periwinkle-violet zenith
        mid_c = np.array([244, 204, 166], dtype=np.float32)   # Warm golden-apricot mid
        hor_c = np.array([255, 228, 162], dtype=np.float32)   # Glowing golden sunset horizon
        cld_hi = np.array([255, 248, 226], dtype=np.float32)  # Bright golden-cream cloud crests
        cld_sh = np.array([150, 140, 178], dtype=np.float32)  # Soft lavender undersides

    v_grad = np.clip(y / 0.70, 0.0, 1.0)
    t1 = np.clip(v_grad / 0.50, 0.0, 1.0)[..., None]
    t2 = np.clip((v_grad - 0.50) / 0.50, 0.0, 1.0)[..., None]
    sky_rgb = np.where(v_grad[..., None] < 0.50,
                       top_c * (1.0 - t1) + mid_c * t1,
                       mid_c * (1.0 - t2) + hor_c * t2)

    cld_rgb = cld_sh * (1.0 - lit_grad[..., None]) + cld_hi * lit_grad[..., None]
    a3 = cloud_alpha[..., None]
    final_rgb = sky_rgb * (1.0 - a3) + cld_rgb * a3
    out = Image.fromarray(np.clip(final_rgb, 0, 255).astype(np.uint8), mode="RGB")
    save_tex(out, name)


def main():
    make_face_tex("face_angry.png", "angry")
    make_face_tex("face_shock_wide.png", "shock_wide")
    make_face_tex("face_focus_bino.png", "focus_bino")
    make_face_tex("face_general_furious.png", "general_furious")
    make_face_tex("face_smug.png", "smug")

    make_uniform_tex("uni_british.png", "british")
    make_uniform_tex("uni_german.png", "german")
    make_uniform_tex("uni_general.png", "general")
    make_uniform_tex("uni_vn_bo_doi.png", "vietnam_bo_doi")

    make_painterly_sky("v4_sky_day.png", "day")
    make_painterly_sky("v4_sky_clear_day.png", "clear_band")
    make_painterly_sky("v4_sky_sunset.png", "sunset")
    print("V4_TEXTURES_OK:", len(os.listdir(TEX_DIR)), "files")


if __name__ == "__main__":
    main()

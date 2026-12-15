"""V6 Full-Movie 20-Scene Cinema Post-Processor, Per-Scene dRGB Auditor & 4x5 Side-by-Side Sheet Builder.
Processes all 20 raw Cycles RTX 1080x1920 keyframes with regime-matched post-grade,
measures exact pixel-delta dRGB + luma parity vs the 20 original 1080p study frames,
and outputs 4 high-res REF-vs-V6 inspection sheets (5 scenes per sheet) in E:\\remotion-tmp\\study_tree\\v6_all20_audit\\.
"""
import os
import sys
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAW_DIR = r"E:\remotion-tmp\v6_movie_raw"
OUT_DIR = r"e:\Animation\animated-shorts-kit\code\out\v6_movie_keyframes"
REF_DIR = r"E:\remotion-tmp\study_tree\v6_all18_ref"
AUDIT_DIR = r"E:\remotion-tmp\study_tree\v6_all20_audit"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(AUDIT_DIR, exist_ok=True)

POST_PRESETS = {
    "day":     dict(shadow_lift_rgb=(0.062, 0.068, 0.118), bloom_thr=0.93, bloom_amt=0.22, warm_hi=(1.02, 1.00, 0.97), vignette=0.16),
    "sunrise": dict(shadow_lift_rgb=(0.088, 0.078, 0.148), bloom_thr=0.92, bloom_amt=0.24, warm_hi=(1.03, 1.01, 0.96), vignette=0.20),
    "sunset":  dict(shadow_lift_rgb=(0.075, 0.082, 0.138), bloom_thr=0.88, bloom_amt=0.34, warm_hi=(1.04, 1.01, 0.95), vignette=0.20),
    "night":   dict(shadow_lift_rgb=(0.045, 0.058, 0.115), bloom_thr=0.84, bloom_amt=0.40, warm_hi=(1.03, 1.00, 0.96), vignette=0.24),
    "bunker":  dict(shadow_lift_rgb=(0.068, 0.042, 0.032), bloom_thr=0.88, bloom_amt=0.32, warm_hi=(1.04, 1.00, 0.92), vignette=0.22),
}

SCENES = [
    ("01_chop",             8,    "day",     "Act 1: Axe Chop Impact"),
    ("02_blimp_drop",       60,   "day",     "Act 1: Blimp Drops Fake Tree"),
    ("03_smug_crane",       100,  "day",     "Act 1: Smug Lean & Pivot"),
    ("04_dummy_shot",       348,  "day",     "Act 2: Dummy Head Decoy"),
    ("05_night_cannons",    420,  "night",   "Act 2: Moonlit Night Cannons"),
    ("06_mini_cannon",      486,  "night",   "Act 2: Mini-Cannon 1-Eye Peek"),
    ("07_night_saw",        528,  "night",   "Act 3: Full-Moon Lantern Saw"),
    ("08_paint_crack",      620,  "night",   "Act 3: Painting Bark Crack"),
    ("09_sunrise_binos",    732,  "sunrise", "Act 4: Sunrise Binos + Tree Shadow"),
    ("10_periscope_mirror", 805,  "day",     "Act 4: Periscope Optical Mirror"),
    ("11_bunker_cutaway",   925,  "bunker",  "Act 4: Underground Bunker Cutaway"),
    ("12_plunger_gag",      1012, "day",     "Act 5: Toilet Plunger Gag"),
    ("13_table_slam",       1058, "bunker",  "Act 5: Table Slam + Flying Kepi"),
    ("14_patrol_check",     1170, "day",     "Act 5: Patrol Zero Footprints"),
    ("15_sniper_fire",      1260, "day",     "Act 5: Bandage Sniper Hero CU"),
    ("16_bullet_time",      1292, "sunset",  "Act 5: 3D Brass Bullet-Time"),
    ("17_bark_burst",       1326, "sunset",  "Act 5: 20-Round Bark Explosion"),
    ("18_peel_armor",       1550, "sunset",  "Act 6: 4-Panel Armored Peel"),
    ("19_tunnel_seat",      1835, "sunset",  "Act 6: Cramped Seat Sly Smirk"),
    ("20_sunset_finale",    1985, "sunset",  "Act 6: Furious Pickelhaube Finale"),
]


def load_font(sz=22):
    for fp in (r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"):
        if os.path.exists(fp):
            return ImageFont.truetype(fp, sz)
    return ImageFont.load_default()


def measure_pair(ref_im, cur_im):
    ra = np.asarray(ref_im.resize((270, 480)), dtype=np.float32)
    ca = np.asarray(cur_im.resize((270, 480)), dtype=np.float32)
    rm = ra.mean(axis=(0, 1))
    cm = ca.mean(axis=(0, 1))
    drgb = float(np.linalg.norm(rm - cm))
    # 3x3 spatial grid mean delta (captures composition + lighting zone placement!)
    grid_ds = []
    for gy in range(3):
        for gx in range(3):
            y0, y1 = gy * 160, (gy + 1) * 160
            x0, x1 = gx * 90, (gx + 1) * 90
            grid_ds.append(float(np.linalg.norm(ra[y0:y1, x0:x1].mean(axis=(0, 1)) - ca[y0:y1, x0:x1].mean(axis=(0, 1)))))
    rl = float((0.2126 * ra[..., 0] + 0.7152 * ra[..., 1] + 0.0722 * ra[..., 2]).mean() / 255.0)
    cl = float((0.2126 * ca[..., 0] + 0.7152 * ca[..., 1] + 0.0722 * ca[..., 2]).mean() / 255.0)
    return {
        "global_drgb": round(drgb, 1),
        "grid3x3_drgb": round(float(np.mean(grid_ds)), 1),
        "ref_luma": round(rl, 3),
        "cur_luma": round(cl, 3),
        "ref_rgb": [round(float(x), 1) for x in rm],
        "cur_rgb": [round(float(x), 1) for x in cm],
    }


def postprocess_v6_cinema(raw_png_path, out_jpg_path, shadow_lift_rgb=(0.075, 0.082, 0.138),
                          bloom_thr=0.92, bloom_amt=0.28, warm_hi=(1.03, 1.01, 0.96), vignette=0.22):
    im = Image.open(raw_png_path).convert("RGB")
    arr = np.asarray(im, dtype=np.float32) / 255.0
    hi_mask = np.clip((arr - bloom_thr) / (1.0 - bloom_thr + 1e-4), 0.0, 1.0)
    hi_im = Image.fromarray((hi_mask * 255).astype(np.uint8), mode="RGB")
    b1 = np.asarray(hi_im.filter(ImageFilter.GaussianBlur(10)), dtype=np.float32) / 255.0
    b2 = np.asarray(hi_im.filter(ImageFilter.GaussianBlur(32)), dtype=np.float32) / 255.0
    arr = np.clip(arr + (0.55 * b1 + 0.45 * b2) * bloom_amt, 0.0, 1.0)
    luma = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
    sh_w = np.clip((luma - 0.025) / 0.06, 0.0, 1.0) * np.clip((0.30 - luma) / 0.22, 0.0, 1.0)
    lift = np.array(shadow_lift_rgb, dtype=np.float32)[None, None, :]
    arr = np.clip(arr + lift * sh_w[..., None] * 0.55, 0.0, 1.0)
    hi_w = np.clip((luma - 0.50) / 0.45, 0.0, 1.0)[..., None]
    warm = np.array(warm_hi, dtype=np.float32)[None, None, :]
    arr = np.clip(arr * (1.0 - hi_w + hi_w * warm), 0.0, 1.0)
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = ((xx / W - 0.5) * 2.0) ** 2 * 0.75 + ((yy / H - 0.46) * 2.0) ** 2 * 0.85
    vig = 1.0 - vignette * np.clip((r2 - 0.55) / 1.15, 0.0, 1.0) ** 1.4
    arr = np.clip(arr * vig[..., None], 0.0, 1.0)
    Image.fromarray((arr * 255.0).astype(np.uint8), mode="RGB").save(out_jpg_path, quality=94)


def main():
    results = []
    # 1. Post-process every available raw keyframe
    for tag, fno, preset, title in SCENES:
        raw_p = os.path.join(RAW_DIR, f"raw_{tag}.png")
        out_p = os.path.join(OUT_DIR, f"{tag}.jpg")
        ref_p = os.path.join(REF_DIR, f"ref_{tag}_f{fno:04d}.jpg")
        if os.path.exists(raw_p):
            postprocess_v6_cinema(raw_p, out_p, **POST_PRESETS[preset])
        if os.path.exists(out_p) and os.path.exists(ref_p):
            rim = Image.open(ref_p).convert("RGB")
            cim = Image.open(out_p).convert("RGB")
            m = measure_pair(rim, cim)
            m.update({"tag": tag, "frame": fno, "preset": preset, "title": title})
            results.append(m)
        else:
            print(f"MISSING_PAIR: {tag} raw={os.path.exists(raw_p)} ref={os.path.exists(ref_p)}")

    # 2. Build 4 clean high-res comparison sheets (5 scenes per sheet, 2 rows: TOP=REF 1080p, BOT=V6 Cycles RTX)
    f_hdr = load_font(20)
    f_sub = load_font(16)
    cw, ch = 360, 640
    pad, hdr = 14, 48
    for si in range(4):
        chunk = SCENES[si * 5:(si + 1) * 5]
        W = len(chunk) * (cw + pad) + pad
        H = 2 * (ch + hdr) + pad * 3
        canvas = Image.new("RGB", (W, H), (14, 15, 22))
        dr = ImageDraw.Draw(canvas)
        for ci, (tag, fno, preset, title) in enumerate(chunk):
            x = pad + ci * (cw + pad)
            ref_p = os.path.join(REF_DIR, f"ref_{tag}_f{fno:04d}.jpg")
            out_p = os.path.join(OUT_DIR, f"{tag}.jpg")
            res = next((r for r in results if r["tag"] == tag), None)
            # Top row: REF 1080p
            dr.text((x + 4, pad + 6), f"REF f{fno:04d} | {title[:26]}", fill=(120, 190, 255), font=f_sub)
            if os.path.exists(ref_p):
                im_r = Image.open(ref_p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
                canvas.paste(im_r, (x, pad + hdr))
            # Bottom row: V6 Cycles RTX + dRGB badge
            y2 = pad * 2 + hdr + ch
            if res:
                gd = res["global_drgb"]
                c_col = (110, 245, 130) if gd < 30 else ((255, 215, 95) if gd < 50 else (255, 110, 110))
                lbl = f"V6 {tag[:12]} | dRGB={gd:.1f} g3={res['grid3x3_drgb']:.0f}"
            else:
                c_col = (255, 100, 100); lbl = f"V6 {tag} (MISSING)"
            dr.text((x + 4, y2 + 6), lbl, fill=c_col, font=f_sub)
            if os.path.exists(out_p):
                im_c = Image.open(out_p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
                canvas.paste(im_c, (x, y2 + hdr))
        sp = os.path.join(AUDIT_DIR, f"V6_SHEET_{si + 1}_scenes_{si * 5 + 1:02d}_to_{(si + 1) * 5:02d}.jpg")
        canvas.save(sp, quality=92)
        print("SHEET_OK:", sp)

    # 3. Save JSON scorecard & print worst 5
    mean_g = round(float(np.mean([r["global_drgb"] for r in results])), 1) if results else 999.0
    mean_3 = round(float(np.mean([r["grid3x3_drgb"] for r in results])), 1) if results else 999.0
    worst = sorted(results, key=lambda r: -r["grid3x3_drgb"])[:6]
    sc_out = {"count": len(results), "mean_global_drgb": mean_g, "mean_grid3x3_drgb": mean_3,
              "worst_6": worst, "all_20": results}
    with open(os.path.join(AUDIT_DIR, "V6_ALL20_SCORECARD.json"), "w", encoding="utf-8") as f:
        json.dump(sc_out, f, indent=2)
    print(f"V6_ALL20_DONE: count={len(results)}/20 mean_global_dRGB={mean_g} mean_grid3x3_dRGB={mean_3}")
    for w in worst:
        print(f"  WORST: {w['tag']:20s} global_dRGB={w['global_drgb']:5.1f} grid3x3={w['grid3x3_drgb']:5.1f} refL={w['ref_luma']:.2f} curL={w['cur_luma']:.2f}")


if __name__ == "__main__":
    main()

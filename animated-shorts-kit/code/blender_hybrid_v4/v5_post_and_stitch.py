r"""V6 Studio Cinema Post-Processing + Automated 12-Region 1:1 Pixel-Delta Verifier & 3-Way Stitcher.
Runs right after Blender Cycles RTX OptiX saves 16-bit raw_01..03.png.
"""
import os
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = r"e:\Animation\animated-shorts-kit\code\out\v5_cycles_benchmark"
FORENSIC_DIR = r"E:\remotion-tmp\study_tree\forensic_v6"
os.makedirs(FORENSIC_DIR, exist_ok=True)


def postprocess_v5_cinema(raw_png_path, out_jpg_path, shadow_lift_rgb=(0.075, 0.085, 0.145),
                          bloom_thr=0.90, bloom_amt=0.28, warm_hi=(1.03, 1.01, 0.96), vignette=0.22):
    im = Image.open(raw_png_path).convert("RGB")
    arr = np.asarray(im, dtype=np.float32) / 255.0

    # 1. Dual-radius optical Glare/Bloom on highlights > bloom_thr
    hi_mask = np.clip((arr - bloom_thr) / (1.0 - bloom_thr + 1e-4), 0.0, 1.0)
    hi_im = Image.fromarray((hi_mask * 255).astype(np.uint8), mode="RGB")
    b1 = np.asarray(hi_im.filter(ImageFilter.GaussianBlur(10)), dtype=np.float32) / 255.0
    b2 = np.asarray(hi_im.filter(ImageFilter.GaussianBlur(34)), dtype=np.float32) / 255.0
    arr = np.clip(arr + (0.55 * b1 + 0.45 * b2) * bloom_amt, 0.0, 1.0)

    # 2. Split-Tone Cool Slate-Indigo Shadow Lift (preserves pure ink lines <0.025)
    luma = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
    sh_w = np.clip((luma - 0.025) / 0.055, 0.0, 1.0) * np.clip((0.32 - luma) / 0.24, 0.0, 1.0)
    lift = np.array(shadow_lift_rgb, dtype=np.float32)[None, None, :]
    arr = np.clip(arr + lift * sh_w[..., None] * 0.60, 0.0, 1.0)

    # 3. Warm golden highlight balance
    hi_w = np.clip((luma - 0.52) / 0.45, 0.0, 1.0)[..., None]
    warm = np.array(warm_hi, dtype=np.float32)[None, None, :]
    arr = np.clip(arr * (1.0 - hi_w + hi_w * warm), 0.0, 1.0)

    # 4. Soft cinematic corner vignette
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx / W - 0.5) * 2.0
    ny = (yy / H - 0.46) * 2.0
    r2 = nx * nx * 0.72 + ny * ny * 0.85
    vig = 1.0 - vignette * np.clip((r2 - 0.52) / 1.15, 0.0, 1.0) ** 1.35
    arr = np.clip(arr * vig[..., None], 0.0, 1.0)

    Image.fromarray((arr * 255.0).astype(np.uint8), mode="RGB").save(out_jpg_path, quality=95)
    print("POST_OK:", out_jpg_path)


def run_micro_audit(name, ref_p, v_p, boxes, font):
    r_im = Image.open(ref_p).convert("RGB")
    v_im = Image.open(v_p).convert("RGB")
    pad, hdr = 12, 34
    cw = max(b[3] for b in boxes)
    ch = max(b[4] for b in boxes)
    out = Image.new("RGB", (pad * 3 + cw * 2, pad + len(boxes) * (ch + hdr + pad)), (20, 20, 26))
    dr = ImageDraw.Draw(out)
    deltas = []
    for i, (lbl, x0, y0, w, h) in enumerate(boxes):
        yy = pad + i * (ch + hdr + pad)
        rc = r_im.crop((x0, y0, x0 + w, y0 + h))
        vc = v_im.crop((x0, y0, x0 + w, y0 + h))
        ra = np.asarray(rc, dtype=np.float32)
        va = np.asarray(vc, dtype=np.float32)
        rm, vm = ra.mean(axis=(0, 1)), va.mean(axis=(0, 1))
        drgb = float(np.linalg.norm(rm - vm))
        rstd, vstd = float(ra.std()), float(va.std())
        deltas.append({"region": lbl, "ref_rgb": [round(float(x), 1) for x in rm],
                       "cur_rgb": [round(float(x), 1) for x in vm], "delta_rgb": round(drgb, 1),
                       "ref_std": round(rstd, 1), "cur_std": round(vstd, 1)})
        dr.text((pad, yy + 4), f"REF {lbl} ({rm[0]:.0f},{rm[1]:.0f},{rm[2]:.0f}) s={rstd:.0f}", fill=(140, 210, 255), font=font)
        col_d = (130, 255, 160) if drgb < 35 else ((255, 220, 110) if drgb < 60 else (255, 110, 110))
        dr.text((pad * 2 + cw, yy + 4), f"V6 {lbl} ({vm[0]:.0f},{vm[1]:.0f},{vm[2]:.0f}) dRGB={drgb:.1f}", fill=col_d, font=font)
        out.paste(rc, (pad, yy + hdr))
        out.paste(vc, (pad * 2 + cw, yy + hdr))
    op = os.path.join(FORENSIC_DIR, name)
    out.save(op, quality=94)
    return deltas


def main():
    postprocess_v5_cinema(
        os.path.join(OUT_DIR, "raw_01.png"),
        os.path.join(OUT_DIR, "v5_bench_01_chop.jpg"),
        shadow_lift_rgb=(0.07, 0.08, 0.145), bloom_amt=0.22, vignette=0.20,
    )
    postprocess_v5_cinema(
        os.path.join(OUT_DIR, "raw_02.png"),
        os.path.join(OUT_DIR, "v5_bench_02_binos.jpg"),
        shadow_lift_rgb=(0.065, 0.075, 0.145), bloom_amt=0.18, vignette=0.18,
    )
    postprocess_v5_cinema(
        os.path.join(OUT_DIR, "raw_03.png"),
        os.path.join(OUT_DIR, "v5_bench_03_finale.jpg"),
        shadow_lift_rgb=(0.07, 0.08, 0.15), bloom_amt=0.38, warm_hi=(1.04, 1.01, 0.94), vignette=0.22,
    )

    font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 21)
    rows = [
        ("ACT 1: CHOPPING DEAD TREE",
         r"E:\remotion-tmp\study_tree\craft_crops_1080p\act1_chop_f0008.png",
         r"e:\Animation\animated-shorts-kit\code\out\v4_benchmark\v4_bench_01_chop.jpg",
         os.path.join(OUT_DIR, "v5_bench_01_chop.jpg")),
        ("ACT 4: 3 GERMAN SOLDIERS + 3D BINOCULARS",
         r"E:\remotion-tmp\study_tree\craft_crops_1080p\act4_sunrise_binos_f0732.png",
         r"e:\Animation\animated-shorts-kit\code\out\v4_benchmark\v4_bench_02_binos.jpg",
         os.path.join(OUT_DIR, "v5_bench_02_binos.jpg")),
        ("ACT 6: FURIOUS GENERAL + GLINT FINALE",
         r"E:\remotion-tmp\study_tree\craft_crops_1080p\act6_finale_f1985.png",
         r"e:\Animation\animated-shorts-kit\code\out\v4_benchmark\v4_bench_03_finale.jpg",
         os.path.join(OUT_DIR, "v5_bench_03_finale.jpg")),
    ]
    tw, th = 540, 960
    pad, hdr = 18, 54
    W = pad * 4 + tw * 3
    H = pad * 4 + (th + hdr) * 3
    out = Image.new("RGB", (W, H), (20, 18, 26))
    dr = ImageDraw.Draw(out)
    cols_lbl = ["REF 1080p (Study Only)", "OLD V4.6 (EEVEE)", "NEW V6 (Cycles RTX + Forensic Patches)"]
    cols_col = [(140, 200, 255), (255, 175, 120), (130, 255, 160)]
    for r_idx, (_, p_ref, p_v4, p_v6) in enumerate(rows):
        y0 = pad + r_idx * (th + hdr + pad)
        for c_idx, (p, clbl, ccol) in enumerate(zip([p_ref, p_v4, p_v6], cols_lbl, cols_col)):
            x0 = pad + c_idx * (tw + pad)
            dr.text((x0 + 6, y0 + 14), clbl, fill=ccol, font=font)
            im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
            out.paste(im, (x0, y0 + hdr))
    out_p = r"E:\remotion-tmp\study_tree\V5_CYCLES_3WAY.jpg"
    out.save(out_p, quality=93)
    print("V6_3WAY_OK:", out_p)

    # Automated 12-Region 1:1 Pixel Delta Audit!
    all_d = {}
    all_d["shot1"] = run_micro_audit("micro_01_chop.jpg", rows[0][1], rows[0][3],
        [("SKY_CLOUDS", 520, 40, 520, 420), ("BARK_LIGHT", 80, 460, 440, 420),
         ("CHAR_HEAD_TORSO", 580, 820, 420, 420), ("GROUND_SHADOW", 120, 1380, 620, 380)], font)
    all_d["shot2"] = run_micro_audit("micro_02_binos.jpg", rows[1][1], rows[1][3],
        [("SKY_BALLOON", 180, 120, 720, 420), ("SOLDIERS_RIM", 40, 640, 980, 460),
         ("SANDBAG_SHADOW", 40, 1080, 980, 440), ("TRENCH_FLOOR", 40, 1480, 980, 400)], font)
    all_d["shot3"] = run_micro_audit("micro_03_finale.jpg", rows[2][1], rows[2][3],
        [("SUNSET_SKY_TREE", 320, 220, 740, 480), ("GENERAL_HELMET", 240, 520, 560, 520),
         ("SANDBAGS_BG", 40, 1020, 980, 420), ("MUD_LEGS", 160, 1420, 740, 420)], font)
    flat = [x for arr in all_d.values() for x in arr]
    mean_d = round(float(np.mean([x["delta_rgb"] for x in flat])), 1)
    worst = sorted(flat, key=lambda x: -x["delta_rgb"])[:4]
    with open(os.path.join(FORENSIC_DIR, "V6_DELTA_SCORECARD.json"), "w") as fp:
        json.dump({"mean_delta_rgb": mean_d, "worst_4": worst, "details": all_d}, fp, indent=2)
    print(f"V6_AUDIT_MEAN_dRGB: {mean_d}")
    for w_item in worst:
        print("  WORST_DELTA:", w_item["region"], "dRGB=", w_item["delta_rgb"], "REF=", w_item["ref_rgb"], "CUR=", w_item["cur_rgb"])


if __name__ == "__main__":
    main()

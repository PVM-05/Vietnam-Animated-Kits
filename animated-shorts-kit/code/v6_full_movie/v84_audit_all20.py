"""V8.4 Full-Movie 20-Scene Studio Cinema Post-Processor, Per-Scene dRGB Auditor & 3-Way (REF | V6 | V8.4) Sheet Builder.
Processes all 20 raw Zero-Grain Cycles RTX OIDN 1080x1920 keyframes with regime-matched post-grade,
compares V6 vs V8.4 global_drgb + grid3x3_drgb against all 20 original 1080p study frames,
and outputs 4 high-res 3-row REF | V6 | V8.4 comparison sheets in E:\\remotion-tmp\\study_tree\\v84_all20_audit\\.
"""
import os
import sys
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\v6_full_movie")
from v6_audit_all20 import SCENES, POST_PRESETS, load_font, measure_pair, postprocess_v6_cinema

RAW_DIR = r"E:\remotion-tmp\v84_movie_raw"
OUT_DIR = r"e:\Animation\animated-shorts-kit\code\out\v84_movie_keyframes"
V6_DIR = r"e:\Animation\animated-shorts-kit\code\out\v6_movie_keyframes"
REF_DIR = r"E:\remotion-tmp\study_tree\v6_all18_ref"
AUDIT_DIR = r"E:\remotion-tmp\study_tree\v84_all20_audit"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(AUDIT_DIR, exist_ok=True)


def main():
    results = []
    for tag, fno, preset, title in SCENES:
        raw_p = os.path.join(RAW_DIR, f"raw_{tag}.png")
        out_p = os.path.join(OUT_DIR, f"{tag}.jpg")
        v6_p = os.path.join(V6_DIR, f"{tag}.jpg")
        ref_p = os.path.join(REF_DIR, f"ref_{tag}_f{fno:04d}.jpg")
        if os.path.exists(raw_p):
            postprocess_v6_cinema(raw_p, out_p, **POST_PRESETS[preset])
        if os.path.exists(out_p) and os.path.exists(ref_p):
            rim = Image.open(ref_p).convert("RGB")
            cim = Image.open(out_p).convert("RGB")
            m = measure_pair(rim, cim)
            if os.path.exists(v6_p):
                mv6 = measure_pair(rim, Image.open(v6_p).convert("RGB"))
                m["v6_drgb"] = mv6["global_drgb"]
                m["v6_g3"] = mv6["grid3x3_drgb"]
            else:
                m["v6_drgb"] = 0.0
                m["v6_g3"] = 0.0
            m.update({"tag": tag, "frame": fno, "preset": preset, "title": title})
            results.append(m)
        else:
            print(f"MISSING_PAIR: {tag} raw={os.path.exists(raw_p)} ref={os.path.exists(ref_p)}")

    # Build 4 clean 3-row high-res comparison sheets: ROW 1 = REF 1080p, ROW 2 = V6 Baseline, ROW 3 = V8.4 Studio Cinema!
    f_sub = load_font(16)
    cw, ch = 360, 640
    pad, hdr = 14, 44
    for si in range(4):
        chunk = SCENES[si * 5:(si + 1) * 5]
        W = len(chunk) * (cw + pad) + pad
        H = 3 * (ch + hdr) + pad * 4
        canvas = Image.new("RGB", (W, H), (14, 15, 22))
        dr = ImageDraw.Draw(canvas)
        for ci, (tag, fno, preset, title) in enumerate(chunk):
            x = pad + ci * (cw + pad)
            ref_p = os.path.join(REF_DIR, f"ref_{tag}_f{fno:04d}.jpg")
            v6_p = os.path.join(V6_DIR, f"{tag}.jpg")
            out_p = os.path.join(OUT_DIR, f"{tag}.jpg")
            res = next((r for r in results if r["tag"] == tag), None)

            # Row 1: REF 1080p
            y1 = pad
            dr.text((x + 4, y1 + 8), f"REF f{fno:04d} | {title[:26]}", fill=(120, 190, 255), font=f_sub)
            if os.path.exists(ref_p):
                canvas.paste(Image.open(ref_p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS), (x, y1 + hdr))

            # Row 2: V6 Baseline
            y2 = pad * 2 + hdr + ch
            v6_lbl = f"V6 {tag[:12]} | d={res['v6_drgb']:.1f} g3={res['v6_g3']:.0f}" if res else f"V6 {tag[:14]}"
            dr.text((x + 4, y2 + 8), v6_lbl, fill=(220, 175, 110), font=f_sub)
            if os.path.exists(v6_p):
                canvas.paste(Image.open(v6_p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS), (x, y2 + hdr))

            # Row 3: V8.4 Studio Cinema
            y3 = pad * 3 + 2 * (hdr + ch)
            if res:
                gd = res["global_drgb"]
                c_col = (110, 245, 130) if gd < 30 else ((255, 215, 95) if gd < 50 else (255, 110, 110))
                lbl = f"V8.4 {tag[:10]} | d={gd:.1f} g3={res['grid3x3_drgb']:.0f}"
            else:
                c_col = (255, 100, 100); lbl = f"V8.4 {tag} (MISSING)"
            dr.text((x + 4, y3 + 8), lbl, fill=c_col, font=f_sub)
            if os.path.exists(out_p):
                canvas.paste(Image.open(out_p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS), (x, y3 + hdr))

        sp = os.path.join(AUDIT_DIR, f"V84_SHEET_{si + 1}_scenes_{si * 5 + 1:02d}_to_{(si + 1) * 5:02d}.jpg")
        canvas.save(sp, quality=92)
        print("V84_SHEET_OK:", sp)

    mean_g = round(float(np.mean([r["global_drgb"] for r in results])), 1) if results else 999.0
    mean_3 = round(float(np.mean([r["grid3x3_drgb"] for r in results])), 1) if results else 999.0
    v6_mg = round(float(np.mean([r["v6_drgb"] for r in results])), 1) if results else 999.0
    v6_m3 = round(float(np.mean([r["v6_g3"] for r in results])), 1) if results else 999.0
    worst = sorted(results, key=lambda r: -r["grid3x3_drgb"])[:6]
    sc_out = {"count": len(results), "v6_mean_drgb": v6_mg, "v84_mean_drgb": mean_g,
              "v6_mean_grid3x3": v6_m3, "v84_mean_grid3x3": mean_3, "worst_6": worst, "all_20": results}
    with open(os.path.join(AUDIT_DIR, "V84_ALL20_SCORECARD.json"), "w", encoding="utf-8") as f:
        json.dump(sc_out, f, indent=2)
    print(f"V84_ALL20_DONE: count={len(results)}/20 V6_mean_dRGB={v6_mg}->V8.4={mean_g} | V6_g3={v6_m3}->V8.4={mean_3}")
    for w in worst:
        print(f"  WORST: {w['tag']:20s} V6_g3={w['v6_g3']:5.1f} -> V8.4_g3={w['grid3x3_drgb']:5.1f} (dRGB={w['global_drgb']:4.1f})")


if __name__ == "__main__":
    main()

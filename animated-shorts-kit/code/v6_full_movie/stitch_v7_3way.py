"""Post-process the 5 V8.0 Dense Set-Dressing renders & build a crisp 3-Row A/B/C Comparison Sheet:
Row 1 = REF 1080p | Row 2 = OLD V7.3 (Sparse BG) | Row 3 = NEW V8.0 DENSE (Full 3-Layer Set Dressing + GATE_P4_DENSITY)!
"""
import os
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\v6_full_movie")
import v6_audit_all20 as aud

RAW_V7 = r"E:\remotion-tmp\v7_showcase_raw"
OUT_V8 = r"e:\Animation\animated-shorts-kit\code\out\v7_studio_showcase"
V73_DIR = r"e:\Animation\animated-shorts-kit\code\out\v73_baseline"
REF_DIR = r"E:\remotion-tmp\study_tree\v6_all18_ref"
SHEET_OUT = r"E:\remotion-tmp\study_tree\v6_all20_audit\V8_DENSE_VS_V73_VS_REF.jpg"
os.makedirs(OUT_V8, exist_ok=True)

ITEMS = [
    ("05_night_cannons",    420,  "night",  "05: Night Cannons (2nd Gun+Clods+Trenches)"),
    ("07_night_saw",        528,  "night",  "07: Night Saw (Craters+Wires+Telegraph)"),
    ("10_periscope_mirror", 805,  "day",    "10: Periscope (Cathedral+30 Stakes+Rivets)"),
    ("13_table_slam",       1058, "bunker", "13: Bunker (Planks+6 Memos+9 Soldiers)"),
    ("19_tunnel_seat",      1835, "sunset", "19: Tree Seat (Rivets+Exterior Battlefield)"),
]


def main():
    f_sub = aud.load_font(16)
    cw, ch = 360, 640
    pad, hdr = 14, 42
    W = len(ITEMS) * (cw + pad) + pad
    H = 3 * (ch + hdr) + pad * 4
    canvas = Image.new("RGB", (W, H), (12, 13, 20))
    dr = ImageDraw.Draw(canvas)

    for ci, (tag, fno, preset, title) in enumerate(ITEMS):
        x = pad + ci * (cw + pad)
        raw_p = os.path.join(RAW_V7, f"raw_v7_{tag}.png")
        v8_p = os.path.join(OUT_V8, f"v7_{tag}.jpg")
        v73_p = os.path.join(V73_DIR, f"v7_{tag}.jpg")
        ref_p = os.path.join(REF_DIR, f"ref_{tag}_f{fno:04d}.jpg")

        if os.path.exists(raw_p):
            aud.postprocess_v6_cinema(raw_p, v8_p, **aud.POST_PRESETS[preset])

        rim = Image.open(ref_p).convert("RGB")
        v73m = Image.open(v73_p).convert("RGB")
        v8m = Image.open(v8_p).convert("RGB")
        m73 = aud.measure_pair(rim, v73m)
        m8 = aud.measure_pair(rim, v8m)
        print(f"COMPARE {tag:20s}: V7.3 dRGB={m73['global_drgb']:4.1f} (g3={m73['grid3x3_drgb']:4.1f})  -->  V8.0 dRGB={m8['global_drgb']:4.1f} (g3={m8['grid3x3_drgb']:4.1f})")

        rows = [
            (f"REF f{fno:04d} | {title[:26]}", (120, 195, 255), rim),
            (f"OLD V7.3 | dRGB={m73['global_drgb']:.1f} g3={m73['grid3x3_drgb']:.0f}", (255, 195, 100), v73m),
            (f"NEW V8.0 DENSE | dRGB={m8['global_drgb']:.1f} g3={m8['grid3x3_drgb']:.0f}", (110, 250, 145), v8m),
        ]
        for ri, (lbl, col, im) in enumerate(rows):
            y = pad + ri * (ch + hdr + pad)
            dr.text((x + 4, y + 6), lbl, fill=col, font=f_sub)
            canvas.paste(im.resize((cw, ch), Image.Resampling.LANCZOS), (x, y + hdr))

    canvas.save(SHEET_OUT, quality=94)
    print("V8_3WAY_SHEET_OK:", SHEET_OUT)


if __name__ == "__main__":
    main()

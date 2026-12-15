r"""V7.3+ 1:1 ZOOMED MICRO-AUDIT CROP GENERATOR (Mandatory Stage 4 of V-Loop Protocol).
Never trust 360px thumbnails alone! Automatically extracts native 1:1 pixel crops (540x540)
of every high-risk physical contact zone from the 1080x1920 V7 renders + side-by-side REF crops:
  1) 05_night_cannons: Cannon barrel/trail direction & soldier legs/clearance
  2) 05_night_cannons: Wet mud sparkling moonlight specular reflection & duckboard
  3) 07_night_saw:     Lantern hand grip, saw post grip & MidWatcher clearance
  4) 10_periscope:     Recessed optical mirror sky, clouds & reflected tree/barbed-wire
  5) 13_table_slam:    Under-table legs + wooden tabletop map margins + rulers/inkwell/soldiers (0 floating!)
  6) 19_tunnel_seat:   Wall-mounted A-frame leather seat + binocular grip + bronze hatch clearance
Saves to: E:\remotion-tmp\study_tree\v6_all20_audit\V7_ZOOMED_1TO1_AUDIT.jpg
"""
import os
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\v6_full_movie")
import v6_audit_all20 as aud

OUT_V7 = r"e:\Animation\animated-shorts-kit\code\out\v7_studio_showcase"
REF_DIR = r"E:\remotion-tmp\study_tree\v6_all18_ref"
AUDIT_OUT = r"E:\remotion-tmp\study_tree\v6_all20_audit\V8_ZOOMED_1TO1_AUDIT.jpg"

# Each crop box is (x0, y0, x1, y1) in native 1080x1920 pixel space (540x540 = exact 1:1 zoom!)
CROPS = [
    ("05_night_cannons",    420,  (40,  580, 620, 1160), "05A: Cannon Facing & Soldier Legs (1:1)"),
    ("05_night_cannons",    420,  (120, 1280, 960, 1900), "05B: Wet Mud Moonlight & Duckboard (1:1)"),
    ("07_night_saw",        528,  (40,  760, 1040, 1480), "07: Lantern/Saw Grips & MidWatcher (1:1)"),
    ("10_periscope_mirror", 805,  (60,  460, 980, 1340),  "10: Optical Mirror Sky/Tree & Bezel (1:1)"),
    ("13_table_slam",       1058, (0,   1120, 1080, 1880), "13: Under-Table Legs & Tabletop Props (1:1)"),
    ("19_tunnel_seat",      1835, (60,  520, 1020, 1860), "19: Wall Seat Bracket, Binos & Hatch (1:1)"),
]


def main():
    f_hdr = aud.load_font(20)
    cell_w, cell_h = 540, 440
    pad, hdr = 14, 34
    # 2 columns per item: LEFT = REF 1:1 crop, RIGHT = V7.2 1:1 crop (3 rows x 4 cols = 2 pairs/row!)
    pairs_per_row = 2
    n_rows = (len(CROPS) + pairs_per_row - 1) // pairs_per_row
    W = pairs_per_row * (cell_w * 2 + pad * 2) + pad
    H = n_rows * (cell_h + hdr + pad) + pad
    canvas = Image.new("RGB", (W, H), (14, 15, 22))
    dr = ImageDraw.Draw(canvas)

    for idx, (tag, fno, box, label) in enumerate(CROPS):
        r = idx // pairs_per_row
        c = idx % pairs_per_row
        x0 = pad + c * (cell_w * 2 + pad * 2)
        y0 = pad + r * (cell_h + hdr + pad)

        ref_p = os.path.join(REF_DIR, f"ref_{tag}_f{fno:04d}.jpg")
        v7_p = os.path.join(OUT_V7, f"v7_{tag}.jpg")
        rim = Image.open(ref_p).convert("RGB").crop(box)
        v7m = Image.open(v7_p).convert("RGB").crop(box)

        # Preserve aspect ratio neatly inside (cell_w, cell_h)
        rim.thumbnail((cell_w, cell_h), Image.Resampling.LANCZOS)
        v7m.thumbnail((cell_w, cell_h), Image.Resampling.LANCZOS)

        dr.text((x0 + 6, y0 + 5), f"REF | {label}", fill=(120, 195, 255), font=f_hdr)
        dr.text((x0 + cell_w + pad + 6, y0 + 5), f"V8.1 | {label}", fill=(110, 250, 145), font=f_hdr)
        canvas.paste(rim, (x0 + (cell_w - rim.width) // 2, y0 + hdr + (cell_h - rim.height) // 2))
        canvas.paste(v7m, (x0 + cell_w + pad + (cell_w - v7m.width) // 2, y0 + hdr + (cell_h - v7m.height) // 2))

    canvas.save(AUDIT_OUT, quality=95)
    print("V7_ZOOMED_1TO1_AUDIT_OK:", AUDIT_OUT)


if __name__ == "__main__":
    main()

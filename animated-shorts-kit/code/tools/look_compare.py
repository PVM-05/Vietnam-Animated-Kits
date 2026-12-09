"""Quantitative Look-Dev Comparator: measure Ricks Clips targets vs our Blender renders.

Usage:
  python tools/look_compare.py <ricks_ref.jpg> <our_render.jpg> [out_side_by_side.jpg]
  python tools/look_compare.py --measure <image.jpg>

Measures the 6 Ricks Clips look-dev metrics:
  1. Median luminance (0..1)        — Ricks target: ~0.57 (bright, never crushed)
  2. Shadow floor RGB (5th pct)     — Ricks target: warm lifted ~(35, 19, 20)
  3. Pure-black pixels % (<12/255)  — Ricks target: ~0%
  4. Mean HSV saturation (0..1)     — Ricks target: ~0.35 - 0.55 (rich, not muddy)
  5. Distinct hue families (count)  — Ricks target: >= 4
  6. Ink edge density %             — Ricks target: ~4% - 14% crisp dark edges
"""
import sys, os
import cv2
import numpy as np
from PIL import Image, ImageDraw

def analyze(path: str) -> dict:
    bgr = cv2.imread(path)
    if bgr is None:
        raise FileNotFoundError(path)
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)

    med_luma = float(np.median(gray))
    mean_luma = float(np.mean(gray))
    pure_black_pct = float(np.mean(gray < (12.0 / 255.0)) * 100.0)

    # Shadow floor: 5th percentile RGB among darkest 10% pixels
    flat = rgb.reshape(-1, 3)
    lum = (0.299 * flat[:, 0] + 0.587 * flat[:, 1] + 0.114 * flat[:, 2])
    dark_mask = lum <= np.percentile(lum, 10)
    dark_rgb = np.median(flat[dark_mask], axis=0) if np.any(dark_mask) else np.array([0, 0, 0])

    sat_mean = float(np.mean(hsv[:, :, 1]) / 255.0)
    # Distinct hue families (12 buckets of 15 deg in OpenCV 0..179, only counting saturated pixels S>=45, V>=45)
    sat_mask = (hsv[:, :, 1] >= 45) & (hsv[:, :, 2] >= 45)
    hue_fams = 0
    if np.any(sat_mask):
        hues = hsv[:, :, 0][sat_mask]
        hist, _ = np.histogram(hues, bins=12, range=(0, 180))
        hue_fams = int(np.sum(hist > (len(hues) * 0.03)))

    # Dark ink edge density (pixels that are dark AND near a strong gradient)
    edges = cv2.Canny(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY), 60, 150)
    dark_ink = (gray < 0.22) & (cv2.dilate(edges, np.ones((3, 3), np.uint8)) > 0)
    ink_pct = float(np.mean(dark_ink) * 100.0)

    return {
        "file": os.path.basename(path),
        "med_luma": round(med_luma, 3),
        "mean_luma": round(mean_luma, 3),
        "shadow_rgb": [int(round(x)) for x in dark_rgb],
        "pure_black_pct": round(pure_black_pct, 2),
        "sat_mean": round(sat_mean, 3),
        "hue_families": hue_fams,
        "ink_edge_pct": round(ink_pct, 2),
    }

def fmt_report(m: dict) -> str:
    return (
        f"  Luma median : {m['med_luma']:.3f}  (target ~0.57)\n"
        f"  Shadow RGB  : {m['shadow_rgb']}  (target warm ~[35,19,20])\n"
        f"  Pure black %: {m['pure_black_pct']:.2f}%  (target ~0%)\n"
        f"  Saturation  : {m['sat_mean']:.3f}  (target 0.35-0.55)\n"
        f"  Hue families: {m['hue_families']}      (target >= 4)\n"
        f"  Ink edges % : {m['ink_edge_pct']:.2f}%  (target 4-14%)"
    )

def make_compare(ref_p: str, our_p: str, out_p: str, mr: dict, mo: dict):
    H = 960
    im_r = Image.open(ref_p).convert("RGB")
    im_o = Image.open(our_p).convert("RGB")
    im_r = im_r.resize((int(im_r.width * H / im_r.height), H), Image.LANCZOS)
    im_o = im_o.resize((int(im_o.width * H / im_o.height), H), Image.LANCZOS)
    canvas = Image.new("RGB", (im_r.width + im_o.width + 20, H + 150), (18, 16, 20))
    canvas.paste(im_r, (0, 0))
    canvas.paste(im_o, (im_r.width + 20, 0))
    d = ImageDraw.Draw(canvas)
    d.text((14, H + 10), f"RICKS REF: {mr['file']}\n" + fmt_report(mr), fill=(255, 232, 160))
    d.text((im_r.width + 34, H + 10), f"OUR RENDER: {mo['file']}\n" + fmt_report(mo), fill=(160, 238, 255))
    canvas.save(out_p, quality=92)
    print("Saved side-by-side comparison ->", out_p)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python tools/look_compare.py --measure <img>  OR  <ricks_ref> <our_render> [out.jpg]")
        sys.exit(1)
    if sys.argv[1] == "--measure":
        m = analyze(sys.argv[2])
        print(f"=== {m['file']} ===")
        print(fmt_report(m))
    else:
        mr = analyze(sys.argv[1])
        mo = analyze(sys.argv[2])
        print(f"=== RICKS REF: {mr['file']} ===\n" + fmt_report(mr))
        print(f"=== OUR RENDER: {mo['file']} ===\n" + fmt_report(mo))
        if len(sys.argv) >= 4:
            make_compare(sys.argv[1], sys.argv[2], sys.argv[3], mr, mo)

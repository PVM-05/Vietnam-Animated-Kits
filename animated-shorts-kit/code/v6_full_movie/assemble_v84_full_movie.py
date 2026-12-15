"""V8.4 Full-Movie 30fps Cinema Assembler (f0000..f1999, 66.67s @ 30fps):
- Reads all 2,000 zero-grain raw PNG frames from `E:\\remotion-tmp\\v84_full_frames_raw\\raw_f_XXXX.png`
- Applies exact per-scene regime cinema post-grade (`day`, `night`, `sunrise`, `bunker`, `sunset`) with ZERO film grain!
- Renders genuine smooth 6-8 frame Cross-Dissolves across all 9 scene joins (leaving the iconic hard cut at f1268 Bullet-Time!)
- Parses exact frame-accurate 1-2 word captions from `FRAME_BY_FRAME_2000_BLUEPRINT.md` (positioned at 70.5% height, crisp 3px outline, hard swap!)
- Muxes full synced audio track into final H.264 30fps MP4 (`code/out/v84_strangest_tree_full_30fps.mp4`)
- Exports a 60-frame 1fps full-movie QA contact sheet (`E:\\remotion-tmp\\study_tree\\v84_all20_audit\\V84_FULL_MOVIE_1FPS_QA.jpg`)!
"""
import os
import re
import sys
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\v6_full_movie")
from v6_audit_all20 import POST_PRESETS, postprocess_v6_cinema

RAW_DIR = r"E:\remotion-tmp\v84_full_frames_raw"
GRADED_DIR = r"E:\remotion-tmp\v84_full_frames_graded"
BLUEPRINT_MD = r"E:\remotion-tmp\study_tree\FRAME_BY_FRAME_2000_BLUEPRINT.md"
REF_AUDIO = r"E:\remotion-tmp\study_tree\ref_audio.wav"
OUT_MP4 = r"e:\Animation\animated-shorts-kit\code\out\v84_strangest_tree_full_30fps.mp4"
QA_SHEET = r"E:\remotion-tmp\study_tree\v84_all20_audit\V84_FULL_MOVIE_1FPS_QA.jpg"
os.makedirs(GRADED_DIR, exist_ok=True)
os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)
os.makedirs(os.path.dirname(QA_SHEET), exist_ok=True)

# Exact scene post-grade preset windows (f0000..f1999)
REGIME_WINDOWS = [
    (0,    299,  "day"),
    (300,  373,  "day"),
    (374,  499,  "night"),
    (500,  699,  "night"),
    (700,  789,  "sunrise"),
    (790,  834,  "day"),
    (835,  954,  "bunker"),
    (955,  1039, "day"),
    (1040, 1114, "bunker"),
    (1115, 1224, "day"),
    (1225, 1267, "day"),
    (1268, 1312, "sunset"),
    (1313, 1494, "sunset"),
    (1495, 1739, "sunset"),
    (1740, 1858, "sunset"),
    (1859, 1999, "sunset"),
]

# Authentic Ricks Clips Cross-Dissolve Join Boundaries (center_frame, half_width_frames)
# Note: f1268 Sniper -> Bullet-Time is intentionally a crisp HARD CUT (matching Ricks Clips!)
DISSOLVE_JOINS = [
    (300,  4),   # Act 1 -> Act 2A Dummy (8f dissolve)
    (374,  3),   # Act 2A -> Act 2B Night Cannons (6f dissolve)
    (500,  4),   # Act 2B -> Act 3 Night Saw (8f dissolve)
    (700,  4),   # Act 3 -> Act 4A Sunrise Binos (8f dissolve)
    (790,  3),   # Act 4A -> Act 4B Periscope Mirror (6f dissolve)
    (835,  3),   # Act 4B -> Act 4C Bunker Cutaway (6f dissolve)
    (955,  4),   # Act 4C -> Act 5A Plunger Gag (8f dissolve)
    (1040, 3),   # Act 5A -> Act 5B Table Slam (6f dissolve)
    (1115, 3),   # Act 5B -> Act 5C Patrol Check (6f dissolve)
    (1225, 3),   # Act 5C -> Act 5D Sniper Hero (6f dissolve)
    (1313, 3),   # Act 5E -> Act 5F Bark Burst (6f dissolve)
    (1495, 3),   # Act 5F -> Act 6A Peel Armor (6f dissolve)
    (1740, 3),   # Act 6A -> Act 6B Tunnel Seat (6f dissolve)
    (1859, 4),   # Act 6B -> Act 6C Sunset Finale (8f dissolve)
]


def get_preset(fno):
    for f0, f1, pr in REGIME_WINDOWS:
        if f0 <= fno <= f1:
            return pr
    return "day"


def parse_captions_from_blueprint():
    """Extract frame-accurate 1-2 word captions across all 2,000 frames from the local study blueprint."""
    cap_map = {}
    if not os.path.exists(BLUEPRINT_MD):
        return cap_map
    txt = open(BLUEPRINT_MD, "r", encoding="utf-8", errors="ignore").read()
    # Pattern A: | `f0000`–`f0008` | `He cut` |
    for m in re.finditer(r"`f(\d{4})`[\u2013\-]`f(\d{4})`\s*\|\s*`([^`]+)`", txt):
        f0, f1, word = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        if 0 <= f0 <= f1 <= 2005 and len(word) <= 28:
            for f in range(f0, f1 + 1):
                cap_map[f] = word
    # Pattern B: | `f1500..f1507` | 8 | `bark.` |  or | `f0500..f0510` | `word` |
    for m in re.finditer(r"`f(\d{4})(?:\.\.|[\u2013\-])f(\d{4})`\s*\|\s*(?:\d+\s*\|\s*)?`([^`]+)`", txt):
        f0, f1, word = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        if 0 <= f0 <= f1 <= 2005 and len(word) <= 28 and not word.isdigit():
            for f in range(f0, f1 + 1):
                cap_map.setdefault(f, word)
    # Pattern C (Slice 2): `word` (`[f0508..f0521]`) or `word` (`[f0756]`)
    for m in re.finditer(r"`([^`]+)`\s*\(`\[f(\d{4})(?:\.\.f(\d{4}))?\]`\)", txt):
        word = m.group(1).strip()
        f0 = int(m.group(2))
        f1 = int(m.group(3)) if m.group(3) else f0
        if 0 <= f0 <= f1 <= 2005 and len(word) <= 28:
            for f in range(f0, f1 + 1):
                cap_map.setdefault(f, word)
    # Pattern D (Slice 3 sub-ranges): "word" (`f1032`–`f1033`) or "word" (`f1032..f1033`)
    for m in re.finditer(r"\"([^\"]+)\"\s*\(`f(\d{4})`?(?:[\u2013\-]|\.\.)`?f(\d{4})`?\)", txt):
        word = m.group(1).strip()
        f0, f1 = int(m.group(2)), int(m.group(3))
        if 0 <= f0 <= f1 <= 2005 and len(word) <= 28:
            for f in range(f0, f1 + 1):
                cap_map.setdefault(f, word)
    # Pattern E (Slice 3 headers): #### `[f1007..f1010]` — Caption: `"waiting"`
    for m in re.finditer(r"`\[f(\d{4})\.\.f(\d{4})\]`\s*[\u2014\-]+\s*Caption:\s*`?\"([^\"]+)\"`?", txt):
        f0, f1, word = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        if 0 <= f0 <= f1 <= 2005 and len(word) <= 28:
            for f in range(f0, f1 + 1):
                cap_map.setdefault(f, word)
    return cap_map


def load_caption_font(img_w):
    sz = max(24, int(round(img_w * 0.064)))
    for fp in (r"C:\Windows\Fonts\impact.ttf", r"C:\Windows\Fonts\ariblk.ttf", r"C:\Windows\Fonts\segoeuib.ttf"):
        if os.path.exists(fp):
            return ImageFont.truetype(fp, sz)
    return ImageFont.load_default()


def draw_ricks_caption(im, text, font):
    if not text:
        return im
    dr = ImageDraw.Draw(im)
    W, H = im.size
    stroke = max(2, int(round(W * 0.0055)))   # Crisp ~3px at 540w / ~6px at 1080w (C-32!)
    bbox = dr.textbbox((0, 0), text, font=font, stroke_width=stroke)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (W - tw) // 2
    y = int(H * 0.705) - th // 2              # Exact Ricks 70-71% vertical anchor (C-33!)
    dr.text((x, y), text, font=font, fill=(255, 255, 255), stroke_width=stroke, stroke_fill=(12, 10, 14))
    return im


def main():
    f_start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    f_end = int(sys.argv[2]) if len(sys.argv) > 2 else 1999

    caps = parse_captions_from_blueprint()
    print(f"V84_CAPTIONS_LOADED: {len(caps)}/2000 frames covered!")

    # Step 1: Post-process all raw frames in range into clean graded PNGs (in-memory dissolve pass next!)
    tmp_graded = {}
    missing = []
    for fno in range(f_start, f_end + 1):
        raw_p = os.path.join(RAW_DIR, f"raw_f_{fno:04d}.png")
        if not os.path.exists(raw_p):
            # Also check cannon sequence direct filename pattern if copied
            alt_p = os.path.join(RAW_DIR, f"f_{fno:04d}.png")
            raw_p = alt_p if os.path.exists(alt_p) else raw_p
        if not os.path.exists(raw_p):
            missing.append(fno)
            continue
        mid_p = os.path.join(GRADED_DIR, f"mid_{fno:04d}.jpg")
        postprocess_v6_cinema(raw_p, mid_p, **POST_PRESETS[get_preset(fno)])
        tmp_graded[fno] = mid_p

    if missing:
        print(f"V84_WARNING: {len(missing)} missing raw frames (first 10: {missing[:10]})")

    if not tmp_graded:
        print("ERROR: No raw frames found to assemble!")
        sys.exit(1)

    sample_im = Image.open(next(iter(tmp_graded.values()))).convert("RGB")
    W, H = sample_im.size
    font = load_caption_font(W)

    # Precompute dissolve lookup: frame -> (out_frame_a, in_frame_b, alpha_b)
    dissolve_map = {}
    for join_f, hw in DISSOLVE_JOINS:
        for k in range(-hw, hw):
            f_cur = join_f + k
            if f_cur in tmp_graded:
                a_f = max(f_start, join_f - hw - 1)
                b_f = min(f_end, join_f + hw)
                if a_f in tmp_graded and b_f in tmp_graded:
                    alpha = (k + hw + 0.5) / float(2 * hw)
                    dissolve_map[f_cur] = (a_f, b_f, alpha)

    # Step 2: Apply smooth cross-dissolves + burn crisp hard-swap Ricks captions -> sequential seq_XXXX.png!
    seq_idx = 0
    qa_frames = []
    for fno in range(f_start, f_end + 1):
        if fno not in tmp_graded:
            continue
        if fno in dissolve_map:
            af, bf, alpha = dissolve_map[fno]
            im_a = np.asarray(Image.open(tmp_graded[af]).convert("RGB"), dtype=np.float32)
            im_b = np.asarray(Image.open(tmp_graded[bf]).convert("RGB"), dtype=np.float32)
            blended = np.clip(im_a * (1.0 - alpha) + im_b * alpha, 0, 255).astype(np.uint8)
            im = Image.fromarray(blended, mode="RGB")
        else:
            im = Image.open(tmp_graded[fno]).convert("RGB")

        im = draw_ricks_caption(im, caps.get(fno, ""), font)
        seq_p = os.path.join(GRADED_DIR, f"seq_{seq_idx:04d}.png")
        im.save(seq_p)
        if fno % 30 == 0 or fno == f_end:
            qa_frames.append((fno, im.copy()))
        seq_idx += 1

    # Step 3: Encode silky 30fps H.264 MP4 + mux audio track!
    cmd = ["ffmpeg", "-y", "-framerate", "30", "-i", os.path.join(GRADED_DIR, "seq_%04d.png")]
    if os.path.exists(REF_AUDIO):
        t0 = f_start / 30.0
        dur = seq_idx / 30.0
        cmd += ["-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", REF_AUDIO,
                "-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT_MP4]
    subprocess.run(cmd, check=True)
    print(f"V84_FULL_MP4_OK: {OUT_MP4} ({seq_idx} frames @ 30fps = {seq_idx/30.0:.2f}s)")

    # Step 4: Build 1fps full-movie QA contact sheet (up to 68 tiles, 10 cols x 7 rows)
    if qa_frames:
        cols = 10
        rows = (len(qa_frames) + cols - 1) // cols
        tw, th = 180, 320
        sheet = Image.new("RGB", (cols * tw, rows * (th + 20)), (14, 15, 22))
        dr = ImageDraw.Draw(sheet)
        for idx, (fno, qim) in enumerate(qa_frames):
            r, c = idx // cols, idx % cols
            x, y = c * tw, r * (th + 20)
            dr.text((x + 4, y + 3), f"f{fno:04d} ({fno/30.0:.1f}s)", fill=(160, 225, 255))
            sheet.paste(qim.resize((tw, th), Image.Resampling.LANCZOS), (x, y + 20))
        sheet.save(QA_SHEET, quality=92)
        print("V84_QA_SHEET_OK:", QA_SHEET)


if __name__ == "__main__":
    main()

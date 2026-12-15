"""V9 Act 1 30fps Cinema Assembler + Live-Motion Side-by-Side Comparison Builder (f0000..f0299, 10.0s @ 30fps):
- Applies Zero-Grain `day` cinema post-grade to all 300 HD raw PNG frames (`720x1280`)
- Burns exact frame-accurate Ricks Clips captions (70.5% vertical anchor, crisp outline, hard swap)
- Muxes synced audio track (0.0s..10.0s from `ref_audio.wav`) into `code/out/v9_act1_30fps.mp4`
- Generates a synced 30fps side-by-side comparison video `code/out/v9_vs_v84_act1_compare_30fps.mp4` (V8.4 Left vs V9 Right!)
- Exports a 10fps (every 3 frames = 100 tiles) full QA contact sheet for visual verification!
"""
import os
import sys
import subprocess
from PIL import Image, ImageDraw, ImageFont

MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
if MOVIE_DIR not in sys.path:
    sys.path.insert(0, MOVIE_DIR)

from v6_audit_all20 import POST_PRESETS, postprocess_v6_cinema
from assemble_v84_full_movie import parse_captions_from_blueprint, load_caption_font, draw_ricks_caption

RAW_DIR = r"E:\remotion-tmp\v9_act1_full_raw"
GRADED_DIR = r"E:\remotion-tmp\v9_act1_full_graded"
CMP_DIR = r"E:\remotion-tmp\v9_act1_cmp_frames"
V84_GRADED_DIR = r"E:\remotion-tmp\v84_full_frames_graded"
REF_AUDIO = r"E:\remotion-tmp\study_tree\ref_audio.wav"

OUT_MP4 = r"e:\Animation\animated-shorts-kit\code\out\v9_act1_30fps.mp4"
OUT_CMP_MP4 = r"e:\Animation\animated-shorts-kit\code\out\v9_vs_v84_act1_compare_30fps.mp4"
QA_SHEET = r"E:\remotion-tmp\study_tree\v9_act1_audit\V9_ACT1_10FPS_FINAL_QA.jpg"

for d in (GRADED_DIR, CMP_DIR, os.path.dirname(OUT_MP4), os.path.dirname(QA_SHEET)):
    os.makedirs(d, exist_ok=True)


def main():
    caps = parse_captions_from_blueprint()
    print(f"V9_ACT1_CAPTIONS: {sum(1 for f in range(300) if f in caps)}/300 frames covered")

    # 1. Post-grade + crisp captions for all 300 frames
    font = None
    lbl_font = None
    qa_tiles = []
    for f in range(300):
        raw_p = os.path.join(RAW_DIR, f"raw_f_{f:04d}.png")
        if not os.path.exists(raw_p):
            raise FileNotFoundError(f"Missing raw frame: {raw_p}")
        mid_p = os.path.join(GRADED_DIR, f"mid_{f:04d}.jpg")
        postprocess_v6_cinema(raw_p, mid_p, **POST_PRESETS["day"])

        im = Image.open(mid_p).convert("RGB")
        W, H = im.size
        if font is None:
            font = load_caption_font(W)
            for fp in (r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"):
                if os.path.exists(fp):
                    lbl_font = ImageFont.truetype(fp, 24)
                    break
            if lbl_font is None:
                lbl_font = ImageFont.load_default()

        im = draw_ricks_caption(im, caps.get(f, ""), font)
        seq_p = os.path.join(GRADED_DIR, f"seq_{f:04d}.png")
        im.save(seq_p)

        if f % 3 == 0:
            qa_tiles.append((f, im.copy()))

        # Side-by-side comparison frame (V8.4 Left vs V9 Right @ 540x960 each = 1080x960)
        cw, ch = 540, 960
        cmp_im = Image.new("RGB", (cw * 2, ch), (14, 15, 22))
        v84_p = os.path.join(V84_GRADED_DIR, f"seq_{f:04d}.png")
        if os.path.exists(v84_p):
            im84 = Image.open(v84_p).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
            cmp_im.paste(im84, (0, 0))
        cmp_im.paste(im.resize((cw, ch), Image.Resampling.LANCZOS), (cw, 0))
        dr = ImageDraw.Draw(cmp_im)
        dr.rectangle([10, 10, 230, 48], fill=(20, 18, 26))
        dr.text((20, 15), f"V8.4  f{f:04d}", fill=(255, 130, 130), font=lbl_font)
        dr.rectangle([cw + 10, 10, cw + 295, 48], fill=(20, 18, 26))
        dr.text((cw + 20, 15), f"V9 RIG  f{f:04d}", fill=(130, 255, 175), font=lbl_font)
        cmp_im.save(os.path.join(CMP_DIR, f"cmp_{f:04d}.png"))

    # 2. Encode V9 Act 1 30fps HD MP4 + synced audio!
    def encode_mp4(img_pat, out_path):
        cmd = ["ffmpeg", "-y", "-framerate", "30", "-i", img_pat]
        if os.path.exists(REF_AUDIO):
            cmd += ["-ss", "0.000", "-t", "10.000", "-i", REF_AUDIO,
                    "-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "192k", "-shortest"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_path]
        subprocess.run(cmd, check=True)
        print("MP4_OK:", out_path)

    encode_mp4(os.path.join(GRADED_DIR, "seq_%04d.png"), OUT_MP4)
    encode_mp4(os.path.join(CMP_DIR, "cmp_%04d.png"), OUT_CMP_MP4)

    # 3. Export 10fps (100-tile) final QA sheet
    cols = 10
    rows = (len(qa_tiles) + cols - 1) // cols
    tw, th = 180, 320
    sh = Image.new("RGB", (cols * tw, rows * (th + 18)), (14, 15, 22))
    dr = ImageDraw.Draw(sh)
    for idx, (fno, qim) in enumerate(qa_tiles):
        r, c = idx // cols, idx % cols
        dr.text((c * tw + 4, r * (th + 18) + 2), f"f{fno:04d} ({fno/30:.2f}s)", fill=(140, 255, 180))
        sh.paste(qim.resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * (th + 18) + 18))
    sh.save(QA_SHEET, quality=90)
    print("V9_ACT1_10FPS_QA_OK:", QA_SHEET)


if __name__ == "__main__":
    main()

"""Assemble V8.2 5-Gunner 4.23s Cannon Preview (127 frames @ 30fps):
  1. Applies V8 night cinema grade to all 127 frames (`f0374..f0500`)
  2. Burns crisp Ricks-style 1-2 word synced narrator captions at 70.5% frame height (ZERO lip-sync!)
  3. Synthesizes realistic layered artillery SFX:
     - Stormy night wind ambience
     - 4 thunderous booming WW1 cannon blasts (f376, f393, f414, f433) + brass shell clink
     - 1 comical tiny toy "pffft" squeak-pop at f476!
  4. Muxes H.264 30fps MP4 (`code/out/v82_cannon_4s_preview.mp4`)
  5. Exports 10fps contact sheet (`V82_CANNON_10FPS_CHECK.jpg`) for frame-by-frame visual sign-off!
"""
import math
import os
import sys
import wave
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, r"e:\Animation\animated-shorts-kit\code\v6_full_movie")
import v6_audit_all20 as aud

F_START, F_END = 374, 500
FPS = 30
RAW_DIR = r"E:\remotion-tmp\v82_cannon_full_raw"
GRADED_DIR = r"E:\remotion-tmp\v82_cannon_full_graded"
OUT_MP4 = r"e:\Animation\animated-shorts-kit\code\out\v83_cannon_4s_grainfree.mp4"
OUT_WAV = r"E:\remotion-tmp\v82_cannon_sfx.wav"
OUT_SHEET = r"E:\remotion-tmp\study_tree\forensic_cannon_exact\V83_CANNON_10FPS_CHECK.jpg"
os.makedirs(GRADED_DIR, exist_ok=True)
os.makedirs(os.path.dirname(OUT_MP4), exist_ok=True)

# Ricks 1-2 word synced narrator caption chunks (exact match to CANNON_10FPS_FULL.jpg timing!)
CAPTION_SPANS = [
    (374, 382, "So one"),
    (383, 392, "night,"),
    (393, 400, "while"),
    (401, 406, "his"),
    (407, 412, "side"),
    (413, 424, "fires"),
    (425, 436, "every"),
    (437, 444, "cannon"),
    (445, 451, "they've"),
    (452, 462, "got to"),
    (463, 471, "cover"),
    (472, 487, "the noise."),
    (488, 496, "He and"),
    (497, 500, "his men"),
]


def get_caption(f):
    for a, b, txt in CAPTION_SPANS:
        if a <= f <= b:
            return txt
    return ""


def load_bold_font(sz=34):
    for p in (
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\impact.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
    ):
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, sz)
            except Exception:
                pass
    return ImageFont.load_default()


def synth_cannon_sfx(wav_path):
    """Synthesize punchy night wind + 4 booming artillery blasts + brass shell clinks + 1 tiny toy pop!"""
    sr = 44100
    n_frames = F_END - F_START + 1
    dur = n_frames / float(FPS)
    n_s = int(sr * dur)
    rng = np.random.default_rng(1917)

    # Low stormy night wind rumble bed (band-smoothed noise)
    raw_n = rng.standard_normal(n_s)
    k_wind = np.ones(160) / 160.0
    wind = np.convolve(raw_n, k_wind, mode="same") * 0.22
    audio = wind.copy()

    def add_boom(frame_idx, gain=0.92):
        i0 = int(((frame_idx - F_START) / float(FPS)) * sr)
        blen = int(sr * 1.15)
        t = np.arange(blen) / float(sr)
        # Sub-bass cannon thump sweeping 72Hz -> 32Hz + sharp crack + warm rolling rumble tail
        freq = 32.0 + 42.0 * np.exp(-t * 14.0)
        sub = np.sin(2.0 * np.pi * np.cumsum(freq) / sr) * np.exp(-t * 5.2) * 0.85
        crack = rng.standard_normal(blen) * np.exp(-t * 36.0) * 0.72
        rumble_raw = rng.standard_normal(blen) * np.exp(-t * 2.8)
        rumble = np.convolve(rumble_raw, np.ones(55) / 55.0, mode="same") * 1.35
        sig = np.tanh((sub + crack + rumble) * 1.6) * gain
        end = min(n_s, i0 + blen)
        if i0 < n_s:
            audio[i0:end] += sig[:end - i0]

        # Metallic brass shell casing clink ~12 frames later!
        ic = i0 + int((12.0 / float(FPS)) * sr)
        clen = int(sr * 0.14)
        tc = np.arange(clen) / float(sr)
        clink = (np.sin(2 * np.pi * 2420 * tc) + 0.6 * np.sin(2 * np.pi * 3890 * tc)) * np.exp(-tc * 34.0) * 0.12
        cend = min(n_s, ic + clen)
        if ic < n_s:
            audio[ic:cend] += clink[:cend - ic]

    def add_tiny_pop(frame_idx):
        """Hilarious tiny muffled toy cannon 'pffft!' at f476 (10x quieter & higher pitched than big guns!)."""
        i0 = int(((frame_idx - F_START) / float(FPS)) * sr)
        plen = int(sr * 0.12)
        t = np.arange(plen) / float(sr)
        pop_tone = np.sin(2 * np.pi * (460.0 - 240.0 * t) * t) * np.exp(-t * 48.0) * 0.24
        puff = rng.standard_normal(plen) * np.exp(-t * 42.0) * 0.14
        sig = pop_tone + puff
        end = min(n_s, i0 + plen)
        if i0 < n_s:
            audio[i0:end] += sig[:end - i0]

    for ff in (376, 393, 414, 433):
        add_boom(ff, gain=0.88)
    add_tiny_pop(476)

    # Soft limiter & normalize cleanly to -14 LUFS-equivalent peak (~0.88)
    audio = np.tanh(audio * 1.15)
    audio = audio / max(1e-5, np.max(np.abs(audio))) * 0.88
    pcm = (audio * 32767.0).astype(np.int16)
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print("V82_SFX_OK:", wav_path)


def main():
    font = load_bold_font(34)
    graded_paths = []
    for idx, f in enumerate(range(F_START, F_END + 1)):
        raw_p = os.path.join(RAW_DIR, f"f_{f:04d}.png")
        out_p = os.path.join(GRADED_DIR, f"seq_{idx:04d}.png")
        aud.postprocess_v6_cinema(raw_p, out_p, **aud.POST_PRESETS["night"])

        txt = get_caption(f)
        if txt:
            im = Image.open(out_p).convert("RGB")
            dr = ImageDraw.Draw(im)
            W, H = im.size
            bb = dr.textbbox((0, 0), txt, font=font, stroke_width=4)
            tw, th = bb[2] - bb[0], bb[3] - bb[1]
            tx = (W - tw) // 2
            ty = int(H * 0.705 - th // 2)
            dr.text((tx, ty), txt, font=font, fill=(255, 255, 255), stroke_width=4, stroke_fill=(12, 10, 14))
            im.save(out_p)
        graded_paths.append((f, out_p))

    synth_cannon_sfx(OUT_WAV)

    # Encode crisp 30fps H.264 MP4 with synced SFX!
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-framerate", str(FPS),
        "-i", os.path.join(GRADED_DIR, "seq_%04d.png"),
        "-i", OUT_WAV,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        OUT_MP4,
    ], check=True)
    print("V83_MP4_OK:", OUT_MP4)
    import shutil
    shutil.copyfile(OUT_MP4, r"e:\Animation\animated-shorts-kit\code\out\v82_cannon_4s_preview.mp4")

    # Build 10fps (every 3 frames) verification contact sheet matching CANNON_10FPS_FULL.jpg layout!
    sampled = [(f, p) for f, p in graded_paths if (f - F_START) % 3 == 0]
    cw, ch = 270, 480
    cols = 7
    rows = (len(sampled) + cols - 1) // cols
    pad, hdr = 8, 26
    canvas = Image.new("RGB", (cols * (cw + pad) + pad, rows * (ch + hdr + pad) + pad), (12, 13, 18))
    dr = ImageDraw.Draw(canvas)
    for i, (f, p) in enumerate(sampled):
        im = Image.open(p).resize((cw, ch), Image.Resampling.LANCZOS)
        r, c = i // cols, i % cols
        x, y = pad + c * (cw + pad), pad + r * (ch + hdr + pad)
        dr.text((x + 4, y + 4), f"V8.3 f{f:04d}", fill=(110, 250, 150))
        canvas.paste(im, (x, y + hdr))
    canvas.save(OUT_SHEET, quality=92)
    print("V82_10FPS_SHEET_OK:", OUT_SHEET)


if __name__ == "__main__":
    main()

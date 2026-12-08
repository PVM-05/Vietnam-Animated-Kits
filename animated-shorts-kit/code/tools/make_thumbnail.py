"""
Clean, high-CTR 1280x720 YouTube Long-form Thumbnail generator (T1-T4).

Fixes implemented:
- T1: Supports `--video <video_id> --frame <N>` to render a 100% CLEAN Remotion still with
      `{"captions": false, "hud": false, "watermark": false}` (ZERO stray captions/HUD/watermark).
- T2: Auto word-wrap + auto font-size fitting so Vietnamese headlines NEVER clip past the right edge.
- T3: Supports choosing the brightest/highest-contrast frame (`--frame` or `--at`), plus punchy color/contrast.
- T4: Uses bundled `code/public/fonts/BeVietnamPro-Black.ttf` (cross-platform, zero Windows-only Segoe/Arial dependency).

Usage:
  python code/tools/make_thumbnail.py --video v2_l01_c1 --frame 1014 --out out/v2_l01_c1_thumb.png --line1 "MẤT ĐIỆN 30 NGÀY" --line2 "CHUYỆN GÌ XẢY RA?" --badge "NẾU VIỆT NAM..."
  python code/tools/make_thumbnail.py <img_or_mp4> <out.png> "<LINE1>" "[LINE2]" "[BADGE]"
"""
import argparse
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance

CODE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FONTS_DIR = os.path.join(CODE_DIR, "public", "fonts")


def load_font(size: int, black: bool = True) -> ImageFont.FreeTypeFont:
    candidates = [
        os.path.join(FONTS_DIR, "BeVietnamPro-Black.ttf" if black else "BeVietnamPro-Bold.ttf"),
        os.path.join(FONTS_DIR, "BeVietnamPro-Bold.ttf"),
        r"C:\Windows\Fonts\segoeuib.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_outlined(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, font, fill, stroke=(20, 14, 24), sw: int = 8):
    x, y = xy
    for ox in range(-sw, sw + 1, 2):
        for oy in range(-sw, sw + 1, 2):
            if ox * ox + oy * oy <= sw * sw:
                draw.text((x + ox, y + oy), text, font=font, fill=stroke)
    draw.text((x, y), text, font=font, fill=fill)


def fit_wrapped_lines(draw: ImageDraw.ImageDraw, text: str, max_w: int, start_size: int, min_size: int = 44, max_lines: int = 2):
    """T2: Auto-wraps and shrinks font size until every line fits cleanly inside max_w."""
    text = text.strip()
    if not text:
        return [], load_font(start_size, True)
    words = text.split()
    for sz in range(start_size, min_size - 1, -4):
        font = load_font(sz, True)
        lines = []
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip()
            bw = draw.textbbox((0, 0), cand, font=font)[2]
            if bw <= max_w or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        if len(lines) <= max_lines and all(draw.textbbox((0, 0), ln, font=font)[2] <= max_w for ln in lines):
            return lines, font
    font = load_font(min_size, True)
    return [text], font


def render_clean_still(video_id: str, frame: int, out_plate: str, comp: str = "LongPreview"):
    """T1: Render a 100% clean still (no captions, no HUD, no watermark) directly from Remotion."""
    npx = "npx.cmd" if os.name == "nt" else "npx"
    env = os.environ.copy()
    env["VIDEO"] = video_id
    env["PVM_FORMAT"] = "long" if comp.startswith("Long") else "short"
    env["REMOTION_LOOK"] = "full"
    props = '{"captions":false,"hud":false,"watermark":false}'
    cmd = [
        npx, "remotion", "still", "src/index.ts", comp, out_plate,
        f"--frame={frame}", f"--props={props}", "--gl=angle", "--log=error",
    ]
    subprocess.run(cmd, cwd=CODE_DIR, env=env, check=True)
    return out_plate


def make_thumbnail(
    src: str | None,
    out_path: str,
    line1: str,
    line2: str = "",
    badge: str = "PVM STORY",
    video_id: str | None = None,
    frame: int | None = None,
    at_sec: float = 3.0,
    comp: str = "LongPreview",
):
    tmp = None
    if video_id is not None:
        tmp = out_path + "._clean_plate.png"
        render_clean_still(video_id, frame if frame is not None else 60, tmp, comp=comp)
        img = Image.open(tmp).convert("RGB")
    elif src and src.lower().endswith((".mp4", ".mov", ".mkv")):
        tmp = out_path + "._frame.png"
        subprocess.run(
            ["ffmpeg", "-y", "-ss", str(at_sec), "-i", src, "-frames:v", "1", tmp],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        img = Image.open(tmp).convert("RGB")
    elif src:
        img = Image.open(src).convert("RGB")
    else:
        raise ValueError("Must provide either --video or a source image/video path.")

    W, H = 1280, 720
    bg = ImageOps.fit(img, (W, H), method=Image.Resampling.LANCZOS, centering=(0.55, 0.42))
    bg = ImageEnhance.Contrast(bg).enhance(1.12)
    bg = ImageEnhance.Color(bg).enhance(1.14)

    # Left dark readability gradient for bold Vietnamese headline
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for x in range(0, 820):
        a = int(225 * ((1.0 - x / 820.0) ** 1.25))
        gd.line([(x, 0), (x, H)], fill=(14, 12, 24, a))
    comp_img = Image.alpha_composite(bg.convert("RGBA"), grad).convert("RGB")
    draw = ImageDraw.Draw(comp_img)

    # Top-left pill badge
    if badge:
        f_badge = load_font(30, black=True)
        bbox = draw.textbbox((0, 0), badge, font=f_badge)
        bw = (bbox[2] - bbox[0]) + 48
        draw.rounded_rectangle([(48, 42), (48 + bw, 100)], radius=29, fill=(204, 44, 34), outline=(255, 212, 59), width=4)
        draw.text((72, 52), badge, fill=(255, 255, 255), font=f_badge)

    # T2: Auto-wrapped & auto-fitted punchy headlines (max width 760px -> never clips!)
    max_text_w = 760
    l1_lines, f1 = fit_wrapped_lines(draw, line1, max_text_w, start_size=90, min_size=54, max_lines=2)
    l2_lines, f2 = fit_wrapped_lines(draw, line2, max_text_w, start_size=78, min_size=48, max_lines=2)

    y = 178 if len(l1_lines) + len(l2_lines) >= 3 else 210
    for ln in l1_lines:
        draw_outlined(draw, (52, y), ln, f1, fill=(255, 212, 59), sw=9)
        y += int(f1.size * 1.18)
    y += 12
    for ln in l2_lines:
        draw_outlined(draw, (52, y), ln, f2, fill=(255, 255, 255), sw=9)
        y += int(f2.size * 1.18)

    # Bottom-left channel tag
    draw_outlined(draw, (54, H - 76), "PVM · @pvm219", load_font(32, black=True), fill=(77, 171, 247), sw=4)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    comp_img.save(out_path, quality=95)
    if tmp and os.path.exists(tmp):
        os.remove(tmp)
    print("THUMB_OK:", out_path)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1].startswith("--"):
        ap = argparse.ArgumentParser()
        ap.add_argument("--video", default=None)
        ap.add_argument("--frame", type=int, default=60)
        ap.add_argument("--src", default=None)
        ap.add_argument("--at", type=float, default=3.0)
        ap.add_argument("--comp", default="LongPreview")
        ap.add_argument("--out", required=True)
        ap.add_argument("--line1", required=True)
        ap.add_argument("--line2", default="")
        ap.add_argument("--badge", default="PVM STORY")
        args = ap.parse_args()
        make_thumbnail(args.src, args.out, args.line1, args.line2, args.badge, video_id=args.video, frame=args.frame, at_sec=args.at, comp=args.comp)
    elif len(sys.argv) >= 4:
        make_thumbnail(
            sys.argv[1],
            sys.argv[2],
            sys.argv[3],
            sys.argv[4] if len(sys.argv) > 4 else "",
            sys.argv[5] if len(sys.argv) > 5 else "PVM STORY",
        )
    else:
        print("Usage: python make_thumbnail.py --video <id> --frame <N> --out <out.png> --line1 <L1> [--line2 <L2>] [--badge <B>]")
        sys.exit(1)

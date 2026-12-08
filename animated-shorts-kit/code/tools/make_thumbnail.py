"""
Auto-generates high-CTR 1280x720 YouTube Long-form Thumbnails from any rendered 3D frame or video.

Usage:
  E:\\Ommivoice\\.venv\\Scripts\\python.exe code\\tools\\make_thumbnail.py <video_or_img> <out.png> "<LINE1>" "<LINE2>" [badge]
"""
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance


def load_font(size, bold=True):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_outlined(draw, xy, text, font, fill, stroke=(20, 14, 24), sw=8):
    x, y = xy
    for ox in range(-sw, sw + 1, 2):
        for oy in range(-sw, sw + 1, 2):
            if ox * ox + oy * oy <= sw * sw:
                draw.text((x + ox, y + oy), text, font=font, fill=stroke)
    draw.text((x, y), text, font=font, fill=fill)


def make_thumbnail(src: str, out_path: str, line1: str, line2: str = "", badge: str = "PVM STORY"):
    tmp = None
    if src.lower().endswith((".mp4", ".mov", ".mkv")):
        tmp = out_path + "._frame.png"
        subprocess.run(
            ["ffmpeg", "-y", "-ss", "3.0", "-i", src, "-frames:v", "1", tmp],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        img = Image.open(tmp).convert("RGB")
    else:
        img = Image.open(src).convert("RGB")

    W, H = 1280, 720
    bg = ImageOps.fit(img, (W, H), method=Image.Resampling.LANCZOS, centering=(0.5, 0.35))
    bg = ImageEnhance.Contrast(bg).enhance(1.12)
    bg = ImageEnhance.Color(bg).enhance(1.15)

    # Left dark readability gradient for bold Vietnamese headline
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for x in range(0, 780):
        a = int(215 * ((1.0 - x / 780.0) ** 1.35))
        gd.line([(x, 0), (x, H)], fill=(16, 12, 22, a))
    comp = Image.alpha_composite(bg.convert("RGBA"), grad).convert("RGB")
    draw = ImageDraw.Draw(comp)

    # Top-left pill badge
    f_badge = load_font(28, True)
    bw = draw.textbbox((0, 0), badge, font=f_badge)[2] + 44
    draw.rounded_rectangle([(48, 44), (48 + bw, 98)], radius=27, fill=(196, 46, 36), outline=(255, 212, 59), width=3)
    draw.text((70, 53), badge, fill=(255, 255, 255), font=f_badge)

    # Big punchy 2-line headline
    f1 = load_font(86, True)
    f2 = load_font(78, True)
    draw_outlined(draw, (52, 210), line1, f1, fill=(255, 212, 59), sw=9)
    if line2:
        draw_outlined(draw, (52, 326), line2, f2, fill=(255, 255, 255), sw=9)

    # Subtle bottom-left channel tag
    draw_outlined(draw, (54, H - 78), "PVM · @pvm219", load_font(30, True), fill=(77, 171, 247), sw=4)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    comp.save(out_path, quality=95)
    if tmp and os.path.exists(tmp):
        os.remove(tmp)
    print("THUMB_OK:", out_path)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python make_thumbnail.py <video_or_img> <out.png> <LINE1> [LINE2] [BADGE]")
        sys.exit(1)
    make_thumbnail(
        sys.argv[1],
        sys.argv[2],
        sys.argv[3],
        sys.argv[4] if len(sys.argv) > 4 else "",
        sys.argv[5] if len(sys.argv) > 5 else "PVM STORY",
    )

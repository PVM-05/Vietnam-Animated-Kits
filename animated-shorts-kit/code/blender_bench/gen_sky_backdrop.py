"""Generate the exact high-res 1620x2880 painterly sky & cloud backdrop matching Ricks Clips'
dramatic cobalt upper-right sky, crisp white cloud banks, deep lavender-slate cloud bellies,
and warm sunlit horizon haze (with soft drifting smoke wisps).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter

OUT_SKY = r"e:\Animation\animated-shorts-kit\code\blender_bench\ricks_sky_backdrop.png"

def hash2(x, y):
    s = math.sin(x * 127.1 + y * 311.7) * 43758.5453123
    return s - math.floor(s)

def smooth_noise(x, y):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    ux = fx * fx * (3.0 - 2.0 * fx)
    uy = fy * fy * (3.0 - 2.0 * fy)
    a = hash2(ix, iy)
    b = hash2(ix + 1, iy)
    c = hash2(ix, iy + 1)
    d = hash2(ix + 1, iy + 1)
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy

def fbm(x, y, octaves=4):
    v, amp, freq = 0.0, 0.5, 1.0
    for _ in range(octaves):
        v += amp * smooth_noise(x * freq, y * freq)
        freq *= 2.04
        amp *= 0.5
    return v

def clamp01(v):
    return 0.0 if v < 0.0 else (1.0 if v > 1.0 else v)

def smoothstep(e0, e1, x):
    t = clamp01((x - e0) / (e1 - e0))
    return t * t * (3.0 - 2.0 * t)

def main():
    # Render at 540x960 then upscale smoothly with LANCZOS + subtle painterly blur for silky studio clouds!
    W, H = 540, 960
    img = Image.new("RGB", (W, H))
    px = img.load()

    for py in range(H):
        v = py / H  # 0 = top, 1 = bottom
        # Sky occupies top 66% of frame
        sky_v = clamp01(v / 0.66)
        persp_y = (sky_v ** 1.75) * 5.2

        for pxi in range(W):
            u = pxi / W

            # Vivid cobalt-cerulean sky base (matches upper-right blue patch in ref!)
            sr = 18.0 + (sky_v ** 1.3) * 195.0
            sg = 118.0 + (sky_v ** 1.1) * 112.0
            sb = 242.0 + (sky_v ** 1.5) * 8.0

            # Domain-warped sweeping painterly cloud field
            wx = fbm(u * 2.5 + 1.4, persp_y * 1.2 + 2.3, 3) * 1.25
            wy = fbm(u * 2.5 + 6.1, persp_y * 1.2 + 8.7, 3) * 0.72
            n_main = fbm(u * 2.3 + wx, persp_y * 1.55 + wy, 4)
            n_det = fbm(u * 5.8 - wx * 0.5, persp_y * 3.4 + wy * 0.5, 3)
            cloud = n_main * 0.78 + n_det * 0.22

            # Exact composition holes matching ref:
            # 1) Vivid cobalt-blue opening upper-right (u ~ 0.87, v ~ 0.14)
            hole1 = math.exp(-(((u - 0.87) ** 2) / 0.017 + ((v - 0.14) ** 2) / 0.014))
            # 2) Secondary bright blue peek far-right middle (u ~ 0.99, v ~ 0.36)
            hole2 = math.exp(-(((u - 0.99) ** 2) / 0.008 + ((v - 0.36) ** 2) / 0.006))
            # 3) Heavy dramatic sweeping cloud cover across center, left, and lower sky
            lower_boost = smoothstep(0.22, 0.56, v) * 0.48
            left_boost = (1.0 - u) * 0.22

            c_val = cloud + lower_boost + left_boost - hole1 * 0.78 - hole2 * 0.58
            cov = smoothstep(0.42, 0.58, c_val)  # crisp painterly cloud silhouette!

            # Cloud internal 2-tone shading: bright pure white sunlit rims (#fafaff) vs rich lavender-slate undersides (#5c648e)
            n_up = fbm(u * 2.3 + wx - 0.14, persp_y * 1.55 + wy - 0.24, 4)
            belly = smoothstep(0.36, 0.62, n_main - (n_up - 0.5) * 0.55 + smoothstep(0.18, 0.54, v) * 0.22)
            band = smoothstep(0.46, 0.70, fbm(u * 3.0 + 3.2, persp_y * 3.1 + 1.2, 3))
            shade = clamp01(belly * 0.52 + band * 0.60)

            # Extra bright pure white rim right around the upper-right blue sky opening!
            rim_white = math.exp(-(((u - 0.72) ** 2) / 0.045 + ((v - 0.24) ** 2) / 0.032))
            shade = clamp01(shade * (1.0 - rim_white * 0.72))

            cr = 250.0 * (1.0 - shade) + 86.0 * shade
            cg = 250.0 * (1.0 - shade) + 94.0 * shade
            cb = 255.0 * (1.0 - shade) + 138.0 * shade

            r = sr * (1.0 - cov) + cr * cov
            g = sg * (1.0 - cov) + cg * cov
            b = sb * (1.0 - cov) + cb * cov

            # Warm golden-cream horizon glow right at v = 0.54..0.67
            hz = smoothstep(0.52, 0.65, v) * 0.62
            r = r * (1.0 - hz) + 244.0 * hz
            g = g * (1.0 - hz) + 234.0 * hz
            b = b * (1.0 - hz) + 224.0 * hz

            px[pxi, py] = (
                int(clamp01(r / 255.0) * 255),
                int(clamp01(g / 255.0) * 255),
                int(clamp01(b / 255.0) * 255),
            )

    # Upscale cleanly + paint soft atmospheric rising smoke plumes (far-left diagonal + right-center behind spire!)
    img = img.resize((1080, 1920), Image.Resampling.LANCZOS)
    img = img.filter(ImageFilter.GaussianBlur(radius=1.5))

    smoke = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    sd = ImageDraw.Draw(smoke)

    # 1) Far-left diagonal warm-brown battlefield smoke drifting up-left from wreckage
    for cx, cy, rx, ry, a in [
        (45, 1140, 68, 42, 130),
        (95, 1085, 86, 52, 125),
        (160, 1030, 105, 60, 105),
        (225, 975, 118, 66, 75),
    ]:
        sd.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(138, 116, 114, a))

    # 2) Right-center vertical billowing smoke column rising behind ruined church spire (left of soldier)
    for cx, cy, rx, ry, a in [
        (760, 1185, 36, 46, 165),
        (765, 1125, 48, 56, 155),
        (774, 1055, 62, 68, 135),
        (788, 975, 76, 80, 95),
    ]:
        sd.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(154, 138, 134, a))

    smoke = smoke.filter(ImageFilter.GaussianBlur(radius=24))
    out = img.convert("RGBA")
    out.alpha_composite(smoke)
    os.makedirs(os.path.dirname(OUT_SKY), exist_ok=True)
    out.convert("RGB").save(OUT_SKY)
    print("SAVED_SKY_BACKDROP:", OUT_SKY, out.size)

if __name__ == "__main__":
    main()

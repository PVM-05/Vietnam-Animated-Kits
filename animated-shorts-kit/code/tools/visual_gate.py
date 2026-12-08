"""Automated Visual Gate (P1.4):
1. Reads SHOT_START + OLD_TOTAL from src/videos/<video>/timeline.ts and format from beats.json.
2. Renders 1 mid-beat muted still per beat using Remotion Preview/LongPreview.
3. Builds a contact sheet (`out/<video>_visual_gate/contact_sheet.png`).
4. Runs `tools/check_env_metrics.py` on every rendered still (fails exit code 1 if any beat > 15% blank patch).
"""
import json
import math
import os
import re
import subprocess
import sys
from PIL import Image

CODE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def parse_shots(video_id: str):
    tl_path = os.path.join(CODE_DIR, "src", "videos", video_id, "timeline.ts")
    txt = open(tl_path, encoding="utf-8").read()
    m_start = re.search(r"SHOT_START[^=]*=\s*(\{[^}]+\})", txt)
    m_tot = re.search(r"OLD_TOTAL\s*=\s*(\d+)", txt)
    total = int(m_tot.group(1)) if m_tot else 300
    if not m_start:
        return [("mid", max(1, total // 2))]
    # Parse JS object literal keys/values
    pairs = re.findall(r'["\']?([a-zA-Z0-9_]+)["\']?\s*:\s*(\d+)', m_start.group(1))
    shots = [(k, int(v)) for k, v in pairs]
    shots.sort(key=lambda x: x[1])
    out = []
    for i, (name, st) in enumerate(shots):
        en = shots[i + 1][1] if i + 1 < len(shots) else total
        mid = min(max(0, total - 2), st + max(1, (en - st) // 2))
        out.append((name, mid))
    return out

def detect_format(video_id: str) -> str:
    bp = os.path.join(CODE_DIR, "src", "videos", video_id, "beats.json")
    if os.path.exists(bp):
        try:
            data = json.load(open(bp, encoding="utf-8"))
            if data.get("format") in ("short", "long"):
                return data["format"]
        except Exception:
            pass
    return os.environ.get("PVM_FORMAT", "short")

def make_contact_sheet(img_paths, out_path):
    imgs = [Image.open(p).convert("RGB") for p in img_paths if os.path.exists(p)]
    if not imgs:
        return
    cols = min(3, len(imgs))
    rows = math.ceil(len(imgs) / cols)
    tw, th = 480, int(480 * imgs[0].height / imgs[0].width)
    sheet = Image.new("RGB", (cols * tw, rows * th), (18, 20, 28))
    for i, im in enumerate(imgs):
        r, c = divmod(i, cols)
        sheet.paste(im.resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
    sheet.save(out_path)
    print(f"[visual_gate] Contact sheet saved: {out_path}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python tools/visual_gate.py <video_id>")
        sys.exit(1)
    vid = sys.argv[1]
    fmt = detect_format(vid)
    comp = "LongPreview" if fmt == "long" else "Preview"
    out_dir = os.path.join(CODE_DIR, "out", f"{vid}_visual_gate")
    os.makedirs(out_dir, exist_ok=True)
    shots = parse_shots(vid)
    print(f"[visual_gate] Video={vid} | Format={fmt} ({comp}) | Beats={len(shots)}")

    env = os.environ.copy()
    env["VIDEO"] = vid
    env["REMOTION_LOOK"] = "full"
    env["PVM_FORMAT"] = fmt
    npx = "npx.cmd" if os.name == "nt" else "npx"

    rendered = []
    for name, fr in shots:
        out_png = os.path.join(out_dir, f"{name}_f{fr}.png")
        cmd = [npx, "remotion", "still", comp, out_png, f"--frame={fr}", '--props={"captions":false,"voice":false}']
        r = subprocess.run(cmd, cwd=CODE_DIR, env=env)
        if r.returncode != 0 or not os.path.exists(out_png):
            print(f"[visual_gate] ERROR rendering {name} (frame {fr})")
            sys.exit(1)
        rendered.append(out_png)

    make_contact_sheet(rendered, os.path.join(out_dir, "contact_sheet.png"))
    metrics_script = os.path.join(CODE_DIR, "tools", "check_env_metrics.py")
    r = subprocess.run([sys.executable, metrics_script, *rendered], cwd=CODE_DIR)
    if r.returncode != 0:
        print("[visual_gate] FAIL: one or more beats exceeded 15% flat blank patch limit!")
        sys.exit(1)
    print(f"[visual_gate] PASS: all {len(rendered)} beats passed <=15% flat-area check!")

if __name__ == "__main__":
    main()

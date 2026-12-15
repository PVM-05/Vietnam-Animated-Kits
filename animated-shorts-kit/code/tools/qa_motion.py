"""PVM Motion & Pacing QA Gate (adapted from @caesarscales ricksclips-style study of 19 Ricks Clips videos).

Measures a rendered MP4 (both 9:16 Short and 16:9 Long-form) frame-by-frame using dense optical flow:
- Masks out the PVM subtitle band so caption pop-ins never fake motion.
- Separates global camera movement (affine RANSAC fit) from local in-scene motion (characters, traffic, FX, sky).
- Measures dead-frame stretches, moving area %, composition-change cadence, and hard cuts.

Usage:
  python code/tools/qa_motion.py code/out/v2_s01_bystander_full.mp4
  python code/tools/qa_motion.py code/out/v2_l01_c1_full.mp4 --mode long --json
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import numpy as np

try:
    import cv2
except ImportError:
    print("ERROR: opencv-python (cv2) is required. Run: pip install opencv-python-headless", file=sys.stderr)
    sys.exit(2)


def probe_video(path: str) -> tuple[int, int, float]:
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate",
        "-of", "json", path,
    ]
    out = subprocess.check_output(cmd, text=True)
    s = json.loads(out)["streams"][0]
    w, h = int(s["width"]), int(s["height"])
    num, den = s.get("r_frame_rate", "30/1").split("/")
    fps = float(num) / max(float(den), 1.0)
    return w, h, fps


def analyze_motion(path: str, mode: str = "auto", style: str = "oct") -> dict:
    vw, vh, fps = probe_video(path)
    is_long = (mode == "long") or (mode == "auto" and vw > vh)
    W, H = (320, 180) if is_long else (180, 320)

    p = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"],
        stdout=subprocess.PIPE,
    )
    assert p.stdout is not None
    ys, xs = np.mgrid[4:H - 4:6, 4:W - 4:6]
    pts = np.stack([xs.ravel(), ys.ravel()], 1).astype(np.float32)

    # Mask PVM caption band so subtitle changes do not count as visual motion
    cap = np.zeros((H, W), bool)
    if is_long:
        cap[int(0.76 * H):int(0.96 * H), :] = True
    else:
        cap[int(0.62 * H):int(0.86 * H), :] = True

    glob_mag_list, scale_list, rot_list, mov_frac_list = [], [], [], []
    prev = None
    while True:
        buf = p.stdout.read(W * H)
        if len(buf) < W * H:
            break
        frame = np.frombuffer(buf, np.uint8).reshape(H, W)
        if prev is None:
            prev = frame
            continue
        flow = cv2.calcOpticalFlowFarneback(prev, frame, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        fv = flow[ys, xs].reshape(-1, 2)
        keep = ~cap[ys, xs].ravel()
        A, _ = cv2.estimateAffinePartial2D(
            pts[keep], pts[keep] + fv[keep], method=cv2.RANSAC, ransacReprojThreshold=0.8
        )
        if A is None:
            A = np.array([[1, 0, 0], [0, 1, 0]], np.float32)
        sc = float(np.hypot(A[0, 0], A[1, 0]))
        rot = float(np.degrees(np.arctan2(A[1, 0], A[0, 0])))
        gx = A[0, 0] * np.arange(W)[None, :] + A[0, 1] * np.arange(H)[:, None] + A[0, 2] - np.arange(W)[None, :]
        gy = A[1, 0] * np.arange(W)[None, :] + A[1, 1] * np.arange(H)[:, None] + A[1, 2] - np.arange(H)[:, None]
        res = np.hypot(flow[..., 0] - gx, flow[..., 1] - gy)
        mov = (res > 0.5) & ~cap

        glob_mag_list.append(float(np.mean(np.hypot(gx, gy))))
        scale_list.append(sc)
        rot_list.append(rot)
        mov_frac_list.append(float(mov.sum() / (~cap).sum()))
        prev = frame
    p.wait()

    n = len(glob_mag_list)
    if n < 10:
        raise RuntimeError(f"Video too short for motion QA ({n} frames)")

    glob_mag = np.array(glob_mag_list, np.float32)
    scale = np.array(scale_list, np.float32)
    rot = np.array(rot_list, np.float32)
    loc = np.array(mov_frac_list, np.float32)

    cam = np.maximum(glob_mag, np.abs(scale - 1.0) * 90.0)
    dead = (cam <= 0.08) & (loc <= 0.01)
    longest_dead = 0
    run = 0
    for d in dead:
        run = run + 1 if d else 0
        if run > longest_dead:
            longest_dead = run

    # Composition-change detection (histogram delta over 8 frames)
    sw, sh = (64, 36) if is_long else (36, 64)
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={sw}:{sh}:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
        capture_output=True,
        check=True,
    ).stdout
    V = np.frombuffer(raw, np.uint8).reshape(-1, sh, sw, 3).astype(np.float32)
    hist = np.array([
        np.concatenate([np.histogram(fr[..., c], 16, (0, 256))[0] for c in range(3)]) / fr[..., 0].size
        for fr in V
    ])
    d1 = np.abs(hist[1:] - hist[:-1]).sum(1)
    d8 = np.abs(hist[8:] - hist[:-8]).sum(1)
    events: list[str] = []
    i = 0
    while i < len(d8):
        if d8[i] > 0.9:
            j = i
            while j < len(d8) and d8[j] > 0.9:
                j += 1
            seg = d1[i:j + 8]
            events.append("cut" if seg.max() / max(float(seg.sum()), 1e-6) > 0.5 else "soft")
            i = j + 8
        else:
            i += 1

    dur = n / fps
    metrics = {
        "anything_moving_pct": round(float(100.0 * np.mean((cam > 0.08) | (loc > 0.01))), 2),
        "local_moving_pct": round(float(100.0 * np.mean(loc > 0.01)), 2),
        "dead_frames_pct": round(float(100.0 * np.mean(dead)), 2),
        "longest_dead_s": round(float(longest_dead / fps), 2),
        "avg_moving_area_pct": round(float(100.0 * loc.mean()), 2),
        "comp_change_every_s": round(float(dur / max(len(events), 1)), 2),
        "hard_cuts": int(events.count("cut")),
        "camera_roll_pct": round(float(100.0 * np.mean(np.abs(rot) > 0.03)), 2),
        "pull_back_pct": round(float(100.0 * np.mean(scale < 0.9992)), 2),
    }

    if is_long:
        targets = [
            ("anything_moving_pct", ">=", 88.0),
            ("local_moving_pct", ">=", 75.0),
            ("dead_frames_pct", "<=", 10.0),
            ("longest_dead_s", "<=", 1.2),
            ("avg_moving_area_pct", ">=", 18.0),
            ("comp_change_every_s", "<=", 6.0),
        ]
    else:
        max_hard_cuts = 7 if style == "nov" else 2
        targets = [
            ("anything_moving_pct", ">=", 95.0),
            ("local_moving_pct", ">=", 91.0),
            ("dead_frames_pct", "<=", 4.5),
            ("longest_dead_s", "<=", 0.7),
            ("avg_moving_area_pct", ">=", 30.0),
            ("comp_change_every_s", "<=", 4.5),  # aligned to 03_CAMERA_GRAMMAR.md (~4.2s shot + continuous camera moves)
            ("hard_cuts", "<=", max_hard_cuts),  # C-30: enforce hard cut cap (Oct default <=2, Nov-Dec <=7)
        ]

    checks = []
    fails = 0
    for key, op, tgt in targets:
        val = metrics[key]
        ok = (val >= tgt) if op == ">=" else (val <= tgt)
        if not ok:
            fails += 1
        checks.append({"metric": key, "value": val, "op": op, "target": tgt, "pass": ok})

    return {
        "video": os.path.abspath(path),
        "resolution": f"{vw}x{vh}",
        "fps": round(fps, 2),
        "duration_s": round(dur, 2),
        "mode": "long" if is_long else "short",
        "metrics": metrics,
        "checks": checks,
        "fails": fails,
        "result": "PASS" if fails == 0 else "FAIL",
    }


def main():
    ap = argparse.ArgumentParser(description="PVM Motion & Pacing QA Gate")
    ap.add_argument("video", help="Path to rendered MP4")
    ap.add_argument("--mode", choices=["auto", "short", "long"], default="auto")
    ap.add_argument("--style", choices=["oct", "nov"], default="oct", help="Short cutting style: oct (<=2 hard cuts, default) or nov (<=7)")
    ap.add_argument("--json", action="store_true", help="Output JSON report")
    args = ap.parse_args()

    report = analyze_motion(args.video, args.mode, args.style)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"=== PVM QA MOTION ({report['mode'].upper()} · {report['resolution']} · {report['duration_s']}s) ===")
        for c in report["checks"]:
            tag = "PASS" if c["pass"] else "FAIL"
            print(f"  {tag:4s}  {c['metric']:24s} {c['value']:7.2f}   (target {c['op']} {c['target']})")
        print(f"\nRESULT: {report['result']}" + ("" if report["fails"] == 0 else f" ({report['fails']} fail(s) — add story actions, reactors, sky/traffic life, or parallax)"))
    sys.exit(0 if report["fails"] == 0 else 1)


if __name__ == "__main__":
    main()

"""Extract 30fps per-frame speech lip-sync envelope from voice.wav for Blender 2D character cards.

Usage:
  python code/tools/voice_lipsync.py <voice.wav> <out_lipsync.json> [--fps 30]

Output JSON:
  {"fps": 30, "frames": 1270, "levels": [0, 0, 1, 2, 1, 0, ...]}
  levels: 0 = closed (silence), 1 = half-open (normal speech), 2 = wide-open (loud syllable)
"""
import argparse, json, os, wave
import numpy as np

def extract_lipsync(wav_path: str, fps: int = 30) -> dict:
    with wave.open(wav_path, 'rb') as wf:
        ch = wf.getnchannels()
        sw = wf.getsampwidth()
        sr = wf.getframerate()
        raw = wf.readframes(wf.getnframes())
    dtype = np.int16 if sw == 2 else np.int32 if sw == 4 else np.uint8
    data = np.frombuffer(raw, dtype=dtype).astype(np.float32)
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    max_v = float(np.max(np.abs(data))) or 1.0
    data /= max_v

    hop = sr / float(fps)
    n_frames = int(np.ceil(len(data) / hop))
    rms = np.zeros(n_frames, dtype=np.float32)
    for i in range(n_frames):
        a = int(i * hop)
        b = min(len(data), int((i + 1) * hop))
        seg = data[a:b]
        rms[i] = float(np.sqrt(np.mean(seg * seg))) if len(seg) else 0.0

    # Smooth slightly and classify using adaptive thresholds (ignores room floor, catches crisp syllables)
    p95 = float(np.percentile(rms, 95)) or 0.1
    norm = np.clip(rms / p95, 0.0, 1.5)
    levels = []
    for v in norm:
        if v < 0.12:
            levels.append(0)
        elif v < 0.48:
            levels.append(1)
        else:
            levels.append(2)
    return {"fps": fps, "frames": n_frames, "levels": levels}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("wav")
    ap.add_argument("out_json")
    ap.add_argument("--fps", type=int, default=30)
    args = ap.parse_args()
    res = extract_lipsync(args.wav, args.fps)
    os.makedirs(os.path.dirname(os.path.abspath(args.out_json)), exist_ok=True)
    with open(args.out_json, "w", encoding="utf-8") as f:
        json.dump(res, f)
    active = sum(1 for x in res["levels"] if x > 0)
    print(f"Lip-sync extracted: {res['frames']} frames ({active} speaking frames) -> {args.out_json}")

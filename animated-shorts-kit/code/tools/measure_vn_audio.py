import glob, json, os, re, subprocess

BASE = r"e:\Animation\animated-shorts-kit\code"
OUT = os.path.join(BASE, "out", "audio_compare")
os.makedirs(OUT, exist_ok=True)

# 1. Measure real Vietnamese reading speed (syllables/words per sec) across existing timelines
print("=== VIETNAMESE SPEECH RATE MEASUREMENT ===")
rates = []
for p in sorted(glob.glob(os.path.join(BASE, "src", "videos", "*", "timeline.ts"))):
    vid = os.path.basename(os.path.dirname(p))
    if vid.startswith("_template") or vid.startswith("01_"):
        continue
    txt = open(p, encoding="utf-8", errors="ignore").read()
    m = re.search(r"export const WORDS[^=]*=\s*(\[[\s\S]*?\]);", txt)
    if not m:
        continue
    try:
        words = json.loads(m.group(1))
    except Exception:
        continue
    # Only Vietnamese timelines
    if not any(re.search(r"[^\x00-\x7F]", w[0]) for w in words):
        continue
    if len(words) < 20:
        continue
    total_dur = float(words[-1][2]) - float(words[0][1])
    spoken_dur = sum(max(0.0, float(w[2]) - float(w[1])) for w in words)
    gross_wps = len(words) / total_dur if total_dur > 0 else 0
    spoken_wps = len(words) / spoken_dur if spoken_dur > 0 else 0
    rates.append((vid, len(words), total_dur, gross_wps, spoken_wps))
    print(f"  {vid:22s}: {len(words):4d} từ | {total_dur:6.2f}s | tổng={gross_wps:.2f} từ/s | khi đọc={spoken_wps:.2f} từ/s")

if rates:
    avg_gross = sum(r[3] for r in rates) / len(rates)
    avg_spoken = sum(r[4] for r in rates) / len(rates)
    print(f"  --> TRUNG BÌNH ({len(rates)} video VN): tổng = {avg_gross:.2f} từ/s (~{avg_gross*60:.0f} từ/phút), khi đang đọc = {avg_spoken:.2f} từ/s")

# 2. Generate two 12s BGM ducking comparison samples (-15 dB vs -21 dB)
voice_file = os.path.join(BASE, "public", "06_bach_thai_buoi", "voice.wav")
bgm_file = os.path.join(BASE, "public", "bgm", "epic_history.wav")

if os.path.exists(voice_file) and os.path.exists(bgm_file):
    print(f"\n=== GENERATING BGM COMPARISON SAMPLES ===")
    print(f"  Voice: {os.path.basename(voice_file)}")
    print(f"  BGM  : {os.path.basename(bgm_file)}")
    for db in (-15, -21):
        out_mp3 = os.path.join(OUT, f"bgm_minus{abs(db)}dB.mp3")
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-t", "12", "-i", voice_file,
            "-stream_loop", "-1", "-t", "12", "-i", bgm_file,
            "-filter_complex", f"[1:a]volume={db}dB[bg];[0:a][bg]amix=inputs=2:duration=first:normalize=0[m];[m]loudnorm=I=-14:TP=-1.5:LRA=11[out]",
            "-map", "[out]", "-b:a", "192k", out_mp3,
        ]
        subprocess.run(cmd, check=True)
        print(f"  Created: {out_mp3}")
else:
    print(f"\n  Skipped BGM sample generation (voice={voice_file}, bgm_exists={os.path.exists(bgm_file)})")

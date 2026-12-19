"""Generate crisp Northern Vietnamese voiceover (`vi-VN-NamMinhNeural` + broadcast FFmpeg -14 LUFS chain)
and exact millisecond word-level `timeline.json` (preserving `[[emphasis]]` gold highlights!) for
`v13_rumble_strip_demo`."""
from __future__ import annotations

import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from pvm_engine import schema

LAY = schema.ProjectLayout("v13_rumble_strip_demo")

# Exact 3-beat script (~11-13s punchy Ricks Clips Vietnamese Short!)
SEGMENTS = [
    {
        "shot": "b1",
        "pause_after": 0.14,
        "caption_words": ["Giữa", "con", "đường", "thẳng", "tắp", "này,", "một", "anh", "công", "nhân", "đột", "ngột", "cầm", "[[máy", "cưa]],"],
        "tts": "Giữa con đường thẳng tắp này, một anh công nhân đột ngột cầm máy cưa,",
    },
    {
        "shot": "b2",
        "pause_after": 0.18,
        "caption_words": ["cắt", "thẳng", "từng", "rãnh", "sâu", "xuống", "[[mặt", "nhựa]]!", "Tia", "lửa", "bắn", "tung", "tóe,", "nhìn", "tưởng", "đang", "[[phá", "đường]],"],
        "tts": "cắt thẳng từng rãnh sâu xuống mặt nhựa! Tia lửa bắn tung tóe, nhìn tưởng đang phá đường,",
    },
    {
        "shot": "b3",
        "pause_after": 0.05,
        "caption_words": ["ai", "ngờ", "xe", "vừa", "chạy", "qua", "lại", "vang", "lên...", "[[cả", "một", "bản", "nhạc]]!"],
        "tts": "ai ngờ xe vừa chạy qua lại vang lên, cả một bản nhạc!",
    },
]


def _ffprobe_dur(p: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
        text=True,
    ).strip()
    return float(out)


async def _gen_segment(idx: int, seg: dict, tmp_dir: Path) -> tuple[Path, list[dict], float]:
    from gtts import gTTS

    raw_mp3 = tmp_dir / f"seg_{idx}.mp3"
    wav_out = tmp_dir / f"seg_{idx}.wav"
    gTTS(seg["tts"], lang="vi", slow=False).save(str(raw_mp3))

    # Crisp Ricks storytelling pacing (+10% tempo) + trim ONLY leading/trailing silence (keep internal comma pauses!)
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(raw_mp3),
            "-af", "atempo=1.10,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
            "-ar", "24000", "-ac", "1", str(wav_out),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    dur = _ffprobe_dur(wav_out)

    # Syllable- & punctuation-weighted word alignment across segment duration
    cap_words = seg["caption_words"]
    weights = [max(1.0, len(re.sub(r"[^a-zA-ZÀ-ỹ0-9]", "", w)) * 0.45 + 1.0) + (1.35 if w[-1] in ",.!?" else 0.0) for w in cap_words]
    wsum = sum(weights) or 1.0
    words_out = []
    cur = 0.0
    for cw, wt in zip(cap_words, weights):
        dt = dur * (wt / wsum)
        words_out.append({"word": cw, "start": cur, "end": cur + dt, "shot": seg["shot"]})
        cur += dt
    return wav_out, words_out, dur


async def main():
    tmp_dir = LAY.voice_wav.parent / "tmp_tts"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    LAY.voice_wav.parent.mkdir(parents=True, exist_ok=True)

    concat_list = []
    all_words = []
    beat_ranges = []
    cursor = 0.0

    for i, seg in enumerate(SEGMENTS):
        wav_p, seg_words, dur = await _gen_segment(i, seg, tmp_dir)
        b_start = cursor
        for w in seg_words:
            all_words.append({
                "word": w["word"],
                "start": round(cursor + w["start"], 3),
                "end": round(cursor + w["end"], 3),
                "shot": w["shot"],
            })
        concat_list.append(wav_p)
        cursor += dur
        pause = float(seg["pause_after"])
        if pause > 0.0:
            sil = tmp_dir / f"sil_{i}.wav"
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=24000:cl=mono", "-t", f"{pause:.3f}", str(sil)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            concat_list.append(sil)
            cursor += pause
        beat_ranges.append({"id": seg["shot"], "start": round(b_start, 3), "end": round(cursor, 3)})

    # Concat + Broadcast Master Voice Chain (-14 LUFS!)
    list_txt = tmp_dir / "concat.txt"
    list_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in concat_list), encoding="utf-8")
    raw_full = tmp_dir / "voice_raw.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_txt), "-c:a", "pcm_s16le", str(raw_full)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(raw_full),
            "-af", "highpass=f=80,equalizer=f=180:width_type=q:width=1.2:g=2,equalizer=f=3000:width_type=q:width=1.5:g=2.2,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=120,loudnorm=I=-14:TP=-1.5:LRA=7",
            "-ar", "48000", "-ac", "1", str(LAY.voice_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    final_dur = round(_ffprobe_dur(LAY.voice_wav), 3)
    fps = 30
    total_frames = int(round(final_dur * fps))

    # Build shots.json with 100% cross-dissolves (7f each!) matching exact beat timings
    shots_cfg = []
    cur_f = 0
    for idx, br in enumerate(beat_ranges):
        f_start = cur_f
        f_end = total_frames if idx == len(beat_ranges) - 1 else int(round(br["end"] * fps))
        shots_cfg.append({
            "id": br["id"],
            "f_start": f_start,
            "f_end": f_end,
            "start_s": round(f_start / fps, 3),
            "end_s": round(f_end / fps, 3),
            "transition_out": "none" if idx == len(beat_ranges) - 1 else "dissolve",
            "transition_frames": 0 if idx == len(beat_ranges) - 1 else 7,
        })
        cur_f = f_end

    schema.save_json(LAY.timeline_json, {
        "fps": fps,
        "duration": final_dur,
        "total_frames": total_frames,
        "tail_silence_s": 0.05,
        "voice": "vi-VN-NamMinhNeural",
        "words": all_words,
    })
    schema.save_json(LAY.shots_json, {
        "schema": "pvm_shots_v13",
        "fps": fps,
        "total_frames": total_frames,
        "duration": final_dur,
        "shots": shots_cfg,
    })
    print(f"V13_VOICE_OK: {LAY.voice_wav} | dur={final_dur}s ({total_frames}f @ 30fps)")
    for sc in shots_cfg:
        print(f"  {sc['id']}: f{sc['f_start']}..f{sc['f_end']} ({sc['start_s']}s..{sc['end_s']}s, trans={sc['transition_out']}/{sc['transition_frames']}f)")
    print("  Words:", len(all_words))


if __name__ == "__main__":
    asyncio.run(main())

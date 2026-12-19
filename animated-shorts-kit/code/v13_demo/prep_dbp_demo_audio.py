"""Prepare authentic Northern Vietnamese OmniVoice climax slice, timeline, shots, audio mix & Hard-Swap captions
for `v13_to_vinh_dien_demo` (Anh hùng Tô Vĩnh Diện · Đêm 1/2/1954 · Dốc Chuối · Pháo cao xạ 37mm 61-K #510681).

Exact climax slice from existing broadcast OmniVoice master (`projects/to_vinh_dien_510681/out/voice.wav`):
  - Slice window: `24.650s -> 46.150s` (`21.500s` = `645 frames @ 30fps`)
  - Beat 1 (`b1`, f0..f185 + 6f dissolve): Dốc Chuối haul + cable snap at `[[phựt!]]` (f160)
  - Beat 2 (`b2`, f185..f405 + 6f dissolve): Cannon rolls back + "Thà hy sinh, quyết bảo vệ pháo!" + outer trail & tree stump brace
  - Beat 3 (`b3`, f405..f645): Driving outer trail into left cliff -> cannon halts (`f492`) + BGM silence -> "Pháo có việc gì không?"
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from pvm_engine import audio_engine, schema

SRC_PROJ = schema.ProjectLayout("to_vinh_dien_510681")
DST_PROJ = schema.ProjectLayout("v13_to_vinh_dien_demo")

SLICE_T0 = 24.650
SLICE_T1 = 46.150
FPS = 30
DUR_S = round(SLICE_T1 - SLICE_T0, 3)   # 21.500s
TOTAL_FRAMES = int(round(DUR_S * FPS))  # 645f


def main():
    src_wav = SRC_PROJ.voice_wav
    src_tl = SRC_PROJ.timeline_json
    if not src_wav.is_file() or not src_tl.is_file():
        raise FileNotFoundError(f"Missing source voice/timeline in {SRC_PROJ.root}")

    DST_PROJ.out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Slice exact broadcast voice segment cleanly with 25ms edge fades (ZERO clicks!)
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{SLICE_T0:.3f}", "-to", f"{SLICE_T1:.3f}",
        "-i", str(src_wav),
        "-af", f"aresample=48000,aformat=channel_layouts=stereo,afade=t=in:st=0:d=0.025,afade=t=out:st={DUR_S-0.04:.3f}:d=0.04",
        "-c:a", "pcm_s16le", str(DST_PROJ.voice_wav),
    ]
    subprocess.run(cmd, check=True)
    real_dur = audio_engine.probe_duration(DST_PROJ.voice_wav)
    print(f"[AUDIO] Sliced voice.wav -> {DST_PROJ.voice_wav} ({real_dur:.3f}s)")

    # 2. Shift exact word timestamps from source timeline.json
    raw_tl = schema.load_json(src_tl, {})
    words = []
    for w in raw_tl.get("words", []):
        ws, we = float(w["start"]), float(w["end"])
        if ws >= SLICE_T0 - 0.02 and we <= SLICE_T1 + 0.02:
            words.append({
                "word": w["word"],
                "start": round(max(0.0, ws - SLICE_T0), 3),
                "end": round(min(DUR_S, we - SLICE_T0), 3),
            })

    # Verify key timing landmarks!
    def _find_word_frame(substr: str) -> int:
        for w in words:
            if substr.lower() in w["word"].lower():
                return int(round(w["start"] * FPS))
        return -1

    f_phut = _find_word_frame("phựt")
    f_tha = _find_word_frame("Thà")
    f_dap = _find_word_frame("đạp")
    f_khung = _find_word_frame("khựng")
    f_phao_cuoi = -1
    for w in reversed(words):
        if "pháo" in w["word"].lower():
            f_phao_cuoi = int(round(w["start"] * FPS))
            break
    print(f"[TIMING] words={len(words)} | phựt!=f{f_phut} | Thà=f{f_tha} | đạp=f{f_dap} | khựng=f{f_khung} | Pháo(cuối)=f{f_phao_cuoi}")

    timeline = {
        "fps": FPS,
        "total_frames": TOTAL_FRAMES,
        "duration": DUR_S,
        "source_slice": [SLICE_T0, SLICE_T1],
        "landmarks": {
            "f_phut": f_phut,
            "f_tha_hy_sinh": f_tha,
            "f_dap_goc_cay": f_dap,
            "f_khung_lai": f_khung,
            "f_phao_co_viec_gi_khong": f_phao_cuoi,
        },
        "shot_starts": {"b1": 0, "b2": 185, "b3": 405},
        "words": words,
    }
    schema.save_json(DST_PROJ.timeline_json, timeline)

    # 3. Story metadata (strictly historical 61-K #510681, zero comedy, zero gore)
    story = {
        "title": "Anh hùng Tô Vĩnh Diện — Đêm Dốc Chuối (V13.1 Demo)",
        "historical_locks": {
            "cannon": "Pháo cao xạ 37mm 61-K (M1939), số hiệu 510681, Đại đội 827, Tiểu đoàn 394, Trung đoàn 367",
            "date_place": "Đêm 1/2/1954 (28 tháng Chạp), Dốc Chuối, Điện Biên Phủ",
            "action": "Chuyển sang càng pháo phía ngoài, đạp chân vào gốc cây, đẩy càng pháo đâm vào vách núi hãm pháo",
            "quotes": ["Thà hy sinh, quyết bảo vệ pháo!", "Pháo có việc gì không?"],
            "tone": "Heroic, solemn, respectful — ZERO comedy, ZERO gore/crush collision, ZERO floating billboards",
        },
        "narration": " ".join(w["word"] for w in words),
    }
    schema.save_json(DST_PROJ.story_json, story)

    # 4. Shots plan (3 seamless beats with 6f Ricks cross-dissolves -> 100% dissolve ratio!)
    shots = {
        "fps": FPS,
        "total_frames": TOTAL_FRAMES,
        "duration": DUR_S,
        "shots": [
            {
                "id": "b1",
                "title": "Đêm Dốc Chuối & Dây Tời Đứt (Phựt!)",
                "f_start": 0,
                "f_end": 185,
                "transition_out": "dissolve",
                "transition_frames": 6,
                "lighting_preset": "night_lantern_drama",
            },
            {
                "id": "b2",
                "title": "Pháo Trôi Dốc — Thà Hy Sinh Quyết Bảo Vệ Pháo — Đạp Gốc Cây",
                "f_start": 185,
                "f_end": 405,
                "transition_out": "dissolve",
                "transition_frames": 6,
                "lighting_preset": "night_lantern_drama",
            },
            {
                "id": "b3",
                "title": "Đẩy Càng Đâm Vách Núi — Pháo Khựng Lại — Pháo Có Việc Gì Không?",
                "f_start": 405,
                "f_end": TOTAL_FRAMES,
                "transition_out": "none",
                "transition_frames": 0,
                "lighting_preset": "night_lantern_drama",
            },
        ],
    }
    schema.save_json(DST_PROJ.shots_json, shots)

    # 5. Audio mix config: Heroic orchestral BGM with COMPLETE SILENCE WINDOW starting at halt/sacrifice (16.40s -> end)!
    audio_cfg = {
        "bgm_track": "bgm-five-armies.mp3",
        "bgm_volume_db": -16.5,
        "silence_windows": [[16.45, 22.50]],
        "ambience": "night_wind.wav",
        "ambience_db": -22.0,
        "cues": [
            {"frame": 12, "sfx": "distant_explosion.wav", "volume_db": -17.0, "desc": "Distant Dien Bien Phu artillery rumble"},
            {"frame": f_phut, "sfx": "rope_snap.wav", "volume_db": -3.5, "desc": "Braided hemp winch cable SNAPS at phựt!"},
            {"frame": f_phut + 4, "sfx": "shock.wav", "volume_db": -11.0, "desc": "Sudden jolt as cable parts"},
            {"frame": 212, "sfx": "whoosh.wav", "volume_db": -10.5, "desc": "2.1-ton 61-K cannon surging backward down slope"},
            {"frame": f_dap, "sfx": "heavy_impact.wav", "volume_db": -13.0, "desc": "Boot slamming firmly into rugged tree stump"},
            {"frame": f_khung - 2, "sfx": "heavy_impact.wav", "volume_db": -4.0, "desc": "Outer trail wedges deep into left rocky cliff — cannon halts!"},
        ],
    }
    schema.save_json(DST_PROJ.audio_json, audio_cfg)

    # 6. Build Hard-Swap captions.ass + broadcast -14 LUFS master_mix.wav
    master_wav = DST_PROJ.out_dir / "master_mix.wav"
    audio_engine.generate_ricks_hardswap_ass(DST_PROJ.timeline_json, DST_PROJ.captions_ass, y_pct=0.705, fontsize=86, group_max_words=2)
    audio_engine.mix_audio_master(DST_PROJ.voice_wav, audio_cfg, master_wav, duration=DUR_S, fps=FPS)
    print(f"[OK] Generated captions.ass -> {DST_PROJ.captions_ass}")
    print(f"[OK] Generated master_mix.wav -> {master_wav} ({audio_engine.probe_duration(master_wav):.3f}s)")


if __name__ == "__main__":
    main()

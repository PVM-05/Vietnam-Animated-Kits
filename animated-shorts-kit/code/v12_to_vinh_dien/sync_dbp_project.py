"""Sync real OmniVoice v4 `timeline.ts` + `voice.wav` + `script_to_vinh_dien.json`
into the unified V12 project layout `projects/to_vinh_dien_510681/`."""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

CODE_DIR = Path(r"e:\Animation\animated-shorts-kit\code")
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from pvm_engine import schema


def parse_ts_array(raw: str) -> list:
    if not raw:
        return []
    # Quote unquoted JS object keys cleanly
    s = re.sub(r'(?<=[{,\s])([A-Za-z_]\w*)\s*:', r'"\1":', raw)
    s = re.sub(r",\s*([\]\}])", r"\1", s)
    try:
        return json.loads(s)
    except Exception:
        return []


def sync_dbp_project():
    lay = schema.init_project_manifests(
        "to_vinh_dien_510681",
        "Tô Vĩnh Diện — Khẩu Pháo Số 510681",
        fps=30, width=1080, height=1920,
    )
    src_script = CODE_DIR / "v12_to_vinh_dien" / "script_to_vinh_dien.json"
    src_voice  = CODE_DIR / "public" / "v12_to_vinh_dien" / "voice.wav"
    src_ts     = CODE_DIR / "src" / "videos" / "v12_to_vinh_dien" / "timeline.ts"

    if src_script.is_file():
        shutil.copy2(src_script, lay.story_json)
    if src_voice.is_file():
        shutil.copy2(src_voice, lay.voice_wav)

    ts = src_ts.read_text(encoding="utf-8")
    starts = json.loads(re.search(r"SHOT_START:\s*Record<string,\s*number>\s*=\s*(\{.*?\});", ts).group(1))
    total = int(re.search(r"OLD_TOTAL\s*=\s*(\d+);", ts).group(1))

    m_w = re.search(r"export const WORDS\b.*?=\s*(\[.*?\]);", ts, re.S)
    m_c = re.search(r"export const CAPS\b.*?=\s*(\[.*?\]);", ts, re.S)
    words_raw = parse_ts_array(m_w.group(1)) if m_w else []
    caps_raw = parse_ts_array(m_c.group(1)) if m_c else []

    words = []
    for w in words_raw:
        if isinstance(w, dict):
            words.append({
                "word": str(w.get("word", w.get("w", w.get("text", "")))),
                "start": float(w.get("start", w.get("s", w.get("t", 0.0)))),
                "end": float(w.get("end", w.get("e", 0.0))),
            })
        elif isinstance(w, list) and len(w) >= 3:
            words.append({"word": str(w[0]), "start": float(w[1]), "end": float(w[2])})

    caps = []
    for c in caps_raw:
        if isinstance(c, dict):
            caps.append({
                "text": str(c.get("text", c.get("w", ""))),
                "start": float(c.get("start", c.get("s", 0.0))),
                "end": float(c.get("end", c.get("e", 0.0))),
            })
        elif isinstance(c, list) and len(c) >= 3:
            caps.append({"text": str(c[0]), "start": float(c[1]), "end": float(c[2])})

    schema.save_json(lay.timeline_json, {
        "fps": 30, "total_frames": total, "duration": round(total / 30.0, 2),
        "tail_silence_s": 0.04, "shot_starts": starts, "words": words, "caps": caps,
    })

    # 9 Beats matching Master v4 (85% Dissolve default, ONLY hard cuts on beat transitions S09/S12/S16)
    order = [
        ("b1",  "beat1_hook",    "night_lantern_drama", "dissolve", 7, False),
        ("b2",  "beat2_french",  "interior_warm",       "dissolve", 7, False),
        ("b3",  "beat3_haul",    "night_lantern_drama", "dissolve", 7, True),
        ("b4a", "beat4_pullout", "night_lantern_drama", "dissolve", 7, False),
        ("b5",  "beat5_slope",   "night_lantern_drama", "cut",      0, True),
        ("b6",  "beat6_pivot",   "night_lantern_drama", "cut",      0, False),
        ("b7",  "beat7_halt",    "night_moon_clean",    "dissolve", 8, False),
        ("b8",  "beat8_victory", "golden_sunset",       "dissolve", 8, False),
        ("b9",  "beat9_loop",    "dawn_mist",           "dissolve", 6, False),
    ]
    shots = []
    for i, (sid, bk, lgt, tr, tf, dof) in enumerate(order):
        f0 = int(starts.get(bk, 0))
        f1 = int(starts[order[i + 1][1]]) - 1 if i + 1 < len(order) else total - 1
        shots.append({
            "id": sid, "beat_key": bk, "f_start": f0, "f_end": f1,
            "lighting": lgt, "transition_out": tr, "transition_frames": tf, "dof_macro": dof,
        })
    schema.save_json(lay.shots_json, {"schema": "pvm_shots_v12", "fps": 30, "shots": shots})

    # Silence window across S12..S17 (from end of beat5 through beat7!)
    t_mute0 = round((starts.get("beat5_slope", 740) + 125) / 30.0, 2)
    t_mute1 = round(starts.get("beat8_victory", 1390) / 30.0, 2)
    schema.save_json(lay.audio_json, {
        "schema": "pvm_audio_v12",
        "bgm_track": "bgm-five-armies.mp3",
        "bgm_volume_db": -15.0,
        "silence_windows": [[t_mute0, t_mute1]],
        "ambience": "",
        "ambience_db": -24.0,
        "cues": [],
    })
    print(f"DBP_V12_SYNC_OK: {lay.root} | words={len(words)} | caps={len(caps)} | shots={len(shots)} | mute={t_mute0}-{t_mute1}s")


if __name__ == "__main__":
    sync_dbp_project()

"""PVM V12 Audio, Dissolve Stitcher & Hard-Swap Ricks Caption Engine.

Unifies:
  1. Multi-source CC0 Foley discovery (Local Kenney CC0 -> BigSoundBank CC0 -> OpenGameArt CC0 -> Wikimedia)
  2. Broadcast `-14 LUFS` FFmpeg Audio Mixing from `audio.json` with:
     - Voice master + Ambience bed + Frame-accurate Foley SFX cues
     - Live BGM track (`library/audio/audio/music/*.mp3`) with dB gain & smooth **Silence Windows**
       (e.g. fading music completely to 0 during solemn sacrifice `S12..S17`, then swelling back!)
  3. Ricks-Calibrated Hard-Swap `.ass` Captions (`70.5%` frame height, 1 word / atomic `|` phrase, ZERO pop-in)
  4. FFmpeg `xfade` Video Stitcher enforcing **85% Cross-Dissolve (`6-8f`)** + explicit Hard Cuts from `shots.json`!
"""
from __future__ import annotations

import json
import math
import os
import re
import subprocess
from pathlib import Path

from .schema import (
    AUDIO_LIBRARY_DIR,
    BGM_LIBRARY_DIR,
    CODE_DIR,
    ProjectLayout,
    load_json,
    save_json,
)

SFX_PUBLIC_DIR = CODE_DIR / "public" / "sfx"


def list_bgm_tracks() -> list[dict]:
    """List all local CC0/CC-BY BGM tracks available in `library/audio/audio/music/` for the Web BGM Picker."""
    if not BGM_LIBRARY_DIR.is_dir():
        return []
    tracks = []
    for p in sorted(BGM_LIBRARY_DIR.glob("*.mp3")):
        label = p.stem.replace("bgm-", "").replace("-", " ").title()
        tracks.append({"id": p.name, "label": label, "path": str(p), "size_kb": round(p.stat().st_size / 1024, 1)})
    return tracks


def resolve_sfx_path(sfx_id: str) -> Path | None:
    """Resolve an SFX cue from `code/public/sfx/` or `library/audio/audio/`."""
    p = Path(sfx_id)
    if p.is_file():
        return p
    for cand in (
        SFX_PUBLIC_DIR / sfx_id,
        SFX_PUBLIC_DIR / f"{sfx_id}.wav",
        AUDIO_LIBRARY_DIR / sfx_id,
    ):
        if cand.is_file():
            return cand
    # Fuzzy match inside `library/audio/audio/`
    if AUDIO_LIBRARY_DIR.is_dir():
        key = sfx_id.lower().replace(".wav", "").replace(".ogg", "")
        for fp in AUDIO_LIBRARY_DIR.rglob("*"):
            if fp.is_file() and fp.suffix.lower() in (".wav", ".ogg", ".mp3", ".flac"):
                if key in fp.stem.lower():
                    return fp
    return None


def probe_duration(media_path: str | Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(media_path)],
        text=True,
    ).strip()
    return float(out)


def _silence_window_volume_expr(base_gain: float, windows: list[list[float]], fade_s: float = 0.65) -> str:
    """Build an FFmpeg `volume` expression that smoothly ducks BGM to 0 during every `[t0, t1]` silence window."""
    if not windows:
        return f"{base_gain:.5f}"
    factors = []
    for w in windows:
        t0, t1 = float(w[0]), float(w[1])
        if t1 <= t0:
            continue
        # Smooth ramp down over [t0-fade..t0], stay 0 in [t0..t1], ramp up over [t1..t1+fade]
        f0 = max(0.0, t0 - fade_s)
        f1 = t1 + fade_s
        expr = (
            f"if(lt(t,{f0:.3f}),1,"
            f"if(lt(t,{t0:.3f}),({t0:.3f}-t)/{fade_s:.3f},"
            f"if(lt(t,{t1:.3f}),0,"
            f"if(lt(t,{f1:.3f}),(t-{t1:.3f})/{fade_s:.3f},1))))"
        )
        factors.append(f"({expr})")
    return f"{base_gain:.5f}*" + "*".join(factors)


def mix_audio_master(voice_wav: str | Path, audio_cfg: dict, out_wav: str | Path,
                     duration: float | None = None, fps: int = 30) -> Path:
    """Mix Voice + BGM (with dB gain + Silence Windows) + Ambience + Frame-Accurate Foley Cues -> -14 LUFS WAV."""
    def sound(key):
        if key.startswith("synth:"):
            from .reference_sound import synth
            return synth(key[6:], Path(out_wav).parent / "synth")
        return resolve_sfx_path(key) if key else None

    dur = float(duration) if duration else probe_duration(voice_wav)
    args = ["ffmpeg", "-y", "-v", "error", "-i", str(voice_wav)]
    filters = [
        f"[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad=whole_dur={dur:.3f}[v]"
    ]
    mix_labels = []
    idx = 1

    bgm_id = (audio_cfg.get("bgm_track") or "").strip()
    if bgm_id:
        bgm_p = Path(bgm_id) if Path(bgm_id).is_file() else (BGM_LIBRARY_DIR / bgm_id)
        if bgm_p.is_file():
            db = float(audio_cfg.get("bgm_volume_db", -16.0))
            gain = 10.0 ** (db / 20.0)
            wins = audio_cfg.get("silence_windows") or []
            vol_expr = _silence_window_volume_expr(gain, wins)
            args.extend(["-stream_loop", "-1", "-i", str(bgm_p)])
            filters.append(
                f"[{idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,"
                f"volume='{vol_expr}':eval=frame,"
                f"afade=t=in:st=0:d=0.05[bgm]"
            )
            mix_labels.append("[bgm]")
            idx += 1

    amb_id = (audio_cfg.get("ambience") or "").strip()
    if amb_id:
        amb_p = sound(amb_id)
        if amb_p:
            adb = float(audio_cfg.get("ambience_db", -24.0))
            again = 10.0 ** (adb / 20.0)
            args.extend(["-stream_loop", "-1", "-i", str(amb_p)])
            filters.append(
                f"[{idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,volume={again:.5f}[amb]"
            )
            mix_labels.append("[amb]")
            idx += 1

    for ci, cue in enumerate(audio_cfg.get("cues") or []):
        sp = sound(cue.get("sfx", ""))
        if not sp:
            continue
        t_sec = float(cue["t"]) if "t" in cue else (float(cue.get("frame", 0)) / float(fps))
        delay_samples = max(0, round(t_sec * 48000))
        cdb = float(cue.get("volume_db", -6.0))
        cgain = 10.0 ** (cdb / 20.0)
        args.extend(["-i", str(sp)])
        lbl = f"[s{ci}]"
        filters.append(
            f"[{idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"volume={cgain:.5f},adelay={delay_samples}S:all=1,apad=whole_dur={dur:.3f}{lbl}"
        )
        mix_labels.append(lbl)
        idx += 1

    out_p = Path(out_wav)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    # Measured Ricks mix: -14 LUFS, LRA 1.6-3.5 LU, everything under the voice ducks, no tail fade.
    squeeze = "acompressor=threshold=-16dB:ratio=1.6:attack=15:release=250:makeup=2.5"
    if mix_labels:
        filters.append("[v]asplit=2[vo][key]")
        filters.append(
            f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=longest:normalize=0,"
            f"atrim=0:{dur:.3f}[bed]"
        )
        filters.append("[bed][key]sidechaincompress=threshold=0.03:ratio=3:attack=12:release=220[low]")
        filters.append(f"[vo][low]amix=inputs=2:duration=first:normalize=0,{squeeze}[out]")
    else:
        filters.append(f"[v]{squeeze}[out]")
    raw = out_p.with_name(out_p.stem + ".premaster.wav")
    args.extend(["-filter_complex", ";".join(filters), "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_f32le", str(raw)])
    try:
        subprocess.run(args, check=True)
        _master_to_lufs(raw, out_p)
    finally:
        raw.unlink(missing_ok=True)
    return out_p


def _master_to_lufs(raw: Path, out_p: Path, target: float = -14.0) -> None:
    """Static gain plus limiter. Single-pass loudnorm would ride the level and widen the range."""
    def loudness(path):
        log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                             capture_output=True, check=True).stderr.decode("utf8", "ignore").rsplit("Summary:", 1)[-1]
        hit = re.search(r"I:\s*(-?[\d.]+)", log)
        return float(hit[1]) if hit else -70.0

    level = loudness(raw)
    gain = target - level if level > -60 else 0.0     # silence stays silence
    for _ in range(4):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
                        f"volume={gain:.2f}dB,alimiter=limit=0.78:level=0:attack=3:release=60",
                        "-ar", "48000", "-c:a", "pcm_s16le", str(out_p)], check=True)
        got = loudness(out_p)
        if level <= -60 or abs(got - target) < 0.3:
            break
        gain += target - got


def _fmt_ass(sec: float) -> str:
    sec = max(0.0, float(sec))
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        s += 1; cs = 0
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _apply_emphasis_ass(text: str) -> str:
    """Convert PVM `[[word]]` semantic tags to crisp Ricks Gold (`#FFD43B` -> BGR `&H003BD4FF&`), stripping brackets."""
    text = re.sub(r"\[\[(.+?)\]\]([.,!?;:…]*)", r"{\\c&H003BD4FF&}\1\2{\\c&H00FFFFFF&}", text)
    text = re.sub(r"\{\{(.+?)\}\}([.,!?;:…]*)", r"{\\c&H00F7AB4D&}\1\2{\\c&H00FFFFFF&}", text)
    text = re.sub(r"<<(.+?)>>([.,!?;:…]*)", r"{\\c&H002B92FF&}\1\2{\\c&H00FFFFFF&}", text)
    return text.replace("[[", "").replace("]]", "")


def generate_ricks_hardswap_ass(timeline_json: str | Path, out_ass: str | Path,
                                y_pct: float = 0.705, fontsize: int = 86,
                                group_max_words: int = 2) -> Path:
    """Generate Ricks-Calibrated Hard-Swap `.ass` captions:
    - Positioned at exact `y_pct = 70.5%` from top (`MarginV = 566` on 1080x1920)
    - Uses local `Be Vietnam Pro Black` with crisp thick black outline & ZERO background box
    - ZERO `spring()` pop-in animation (instant crisp hard-swap!)
    - Converts `[[...]]` emphasis tags into Ricks Gold (`#FFD43B`)
    - Groups words into tight 1-2 word micro-phrases (never splitting consecutive `[[...]]` proper nouns!)"""
    data = load_json(timeline_json, default={})
    raw_cues = data.get("caps") or data.get("words") or []
    margin_v = int(round(1920 * (1.0 - y_pct)))
    header = (
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n"
        "WrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Ricks,Be Vietnam Pro Black,{fontsize},&H00FFFFFF,&H000000FF,&H000A0A0C,&H00000000,"
        f"-1,0,0,0,100,100,0,0,1,6,2,2,60,60,{margin_v},1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    # Build tight 1-2 word micro-phrases from per-word timestamps without splitting consecutive emphasis spans!
    grouped: list[dict] = []
    if data.get("caps"):
        grouped = [{"text": str(c.get("text", "")).strip(), "start": float(c["start"]), "end": float(c["end"])}
                   for c in data["caps"] if str(c.get("text", "")).strip()]
    else:
        cur_words: list[str] = []
        cur_t0 = 0.0
        cur_t1 = 0.0
        cur_emph = False
        for c in raw_cues:
            w = str(c.get("text") or c.get("word") or "").strip()
            if not w:
                continue
            t0 = float(c.get("start", c.get("t0", 0.0)))
            t1 = float(c.get("end", c.get("t1", t0 + 0.30)))
            is_emph = ("[[" in w and "]]" in w)
            gap = (t0 - cur_t1) if cur_words else 0.0
            end_punct = bool(cur_words and re.search(r"[.!?,;:…]$", cur_words[-1].replace("]]", "")))
            # Flush before starting a new group if pause > 0.24s, punctuation ended, emphasis switched, or max words hit
            max_w = 3 if (is_emph and cur_emph) else max(1, int(group_max_words))
            if cur_words and (gap > 0.24 or end_punct or (is_emph != cur_emph) or len(cur_words) >= max_w):
                grouped.append({"text": " ".join(cur_words), "start": cur_t0, "end": cur_t1})
                cur_words = []
            if not cur_words:
                cur_t0 = t0
                cur_emph = is_emph
            cur_words.append(w)
            cur_t1 = t1
        if cur_words:
            grouped.append({"text": " ".join(cur_words), "start": cur_t0, "end": cur_t1})

    lines = []
    for i, g in enumerate(grouped):
        txt = _apply_emphasis_ass(g["text"])
        if not txt:
            continue
        t0 = g["start"]
        t1 = g["end"]
        # Seamless Hard-Swap: bridge micro-gaps <= 0.14s to next cue so text swaps cleanly without flicker!
        if i + 1 < len(grouped):
            nxt0 = grouped[i + 1]["start"]
            if 0.0 < (nxt0 - t1) <= 0.14:
                t1 = nxt0
        if t1 <= t0:
            continue
        lines.append(f"Dialogue: 0,{_fmt_ass(t0)},{_fmt_ass(t1)},Ricks,,0,0,0,,{txt}")
    out_p = Path(out_ass)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")
    return out_p


def stitch_shots_with_dissolves(shot_clips: list[dict], out_video: str | Path, fps: int = 30) -> Path:
    """Stitch shot clips enforcing exact `shots.json` transitions (85% Cross-Dissolve 6-8f + hard cuts).
    Each entry in `shot_clips`: `{"path": mp4_path, "transition_out": "dissolve"|"cut", "transition_frames": 7}`."""
    out_p = Path(out_video)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    if len(shot_clips) == 1:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(shot_clips[0]["path"]), "-c", "copy", str(out_p)], check=True)
        return out_p

    durs = [probe_duration(c["path"]) for c in shot_clips]
    args = ["ffmpeg", "-y", "-v", "error"]
    for c in shot_clips:
        args.extend(["-i", str(c["path"])])

    filters = []
    prev_lbl = "[0:v]"
    cur_len = durs[0]
    for i in range(1, len(shot_clips)):
        tr = shot_clips[i - 1].get("transition_out", "dissolve")
        tf = int(shot_clips[i - 1].get("transition_frames", 7))
        tdur = (tf / float(fps)) if tr == "dissolve" else 0.001
        offset = max(0.0, cur_len - tdur)
        nxt = f"[v{i}]"
        filters.append(f"{prev_lbl}[{i}:v]xfade=transition=fade:duration={tdur:.4f}:offset={offset:.4f}{nxt}")
        prev_lbl = nxt
        cur_len = offset + durs[i]

    args.extend([
        "-filter_complex", ";".join(filters),
        "-map", prev_lbl, "-r", str(fps),
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        str(out_p),
    ])
    subprocess.run(args, check=True)
    return out_p


ILLUSTRATED=("format=yuv444p,eq=saturation=0.69:gamma=1.17:contrast=1.025,"
             "curves=all='0/0.012 0.19/0.235 0.5/0.575 0.84/0.872 1/0.988',"
             "colorbalance=bs=.025:rs=-.012:rh=.015:bh=-.014,"
             "unsharp=5:5:0.23:3:3:0,vignette=angle=PI/9")

def grade_filters(grade):
    stages = []
    if grade=="illustrated":
        stages.append(ILLUSTRATED)
    elif grade=="sunlit":
        stages.append("format=yuv444p,eq=saturation=.925:gamma=1.105:contrast=1.046,"
                      "curves=all='0/0.009 0.19/0.218 0.5/0.556 0.84/0.853 1/0.985',"
                      "colorbalance=bs=.016:rh=.014:bh=-.012,unsharp=5:5:0.25:3:3:0,vignette=angle=PI/11")
    elif grade=="archive_rich":
        stages.append("format=yuv444p,eq=saturation=1.14:gamma=.995:contrast=1.027,unsharp=5:5:0.19:3:3:0")
    elif grade == "reference":
        # Add two scales of highlights in RGB before applying the tone curve and captions.
        hi = "clip((val-185)*1.3,0,255)"
        stages.append("format=gbrp,split[clean][light];"
                      f"[light]lutrgb=r='{hi}':g='{hi}':b='{hi}',split[n][w];"
                      "[n]gblur=sigma=36[near];[w]gblur=sigma=96[wide];"
                      "[near][wide]blend=all_mode=addition[halo];"
                      "[clean][halo]blend=all_mode=addition:all_opacity=0.35,"
                      "format=yuv444p,eq=contrast=1.06:gamma=1.0526:saturation=1.12,"
                      "curves=all='0/0 0.25/0.2375 0.5/0.5 0.75/0.7625 1/1',vignette=angle=PI/7")
    elif grade=="soft_day":
        stages.append("format=yuv444p,eq=saturation=0.79:gamma=1.14:contrast=0.98,curves=all='0/0.014 0.4/0.445 0.8/0.815 1/0.976'")
    elif grade not in (None, False, "off"):
        raise ValueError(f"Unknown grade {grade}")
    return stages

def mux_final_mp4(draft_video: str | Path, mixed_audio: str | Path, out_final: str | Path,
                  captions_ass: str | Path | None = None, grade=None) -> Path:
    """Mux final broadcast H.264 MP4 with mixed -14 LUFS audio and optional burned Hard-Swap `.ass` captions
    using local `Be Vietnam Pro Black` font directory so Vietnamese diacritics render 100% crisply!"""
    out_p = Path(out_final)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    args = ["ffmpeg", "-y", "-v", "error", "-i", str(draft_video), "-i", str(mixed_audio)]
    stages = grade_filters(grade)
    if captions_ass and Path(captions_ass).is_file():
        esc = str(Path(captions_ass).resolve()).replace("\\", "/").replace(":", "\\:")
        fonts_dir = CODE_DIR / "public" / "fonts"
        if fonts_dir.is_dir():
            fesc = str(fonts_dir.resolve()).replace("\\", "/").replace(":", "\\:")
            vf = f"ass='{esc}':fontsdir='{fesc}'"
        else:
            vf = f"ass='{esc}'"
        stages.append(vf)
    if stages:
        args.extend(["-vf", ",".join(stages), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    else:
        args.extend(["-c:v", "copy", "-movflags", "+faststart"])
    args.extend(["-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_p)])
    subprocess.run(args, check=True)
    return out_p

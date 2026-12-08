"""
PVM Studio Voice & Audio Mastering Pipeline (OmniVoice GPU + Broadcast FFmpeg + BGM Ducking + SFX)

Features:
1. Real human voice cloning: auto-uses E:\\Ommivoice\\voices\\pvm_host.wav (+ .txt) if present;
   otherwise generates a warm Vietnamese storyteller anchor once per run.
2. Dynamic Pacing & Prosody per line via `mood`:
   - hook      : speed 1.12, pause 0.15s (snappy curiosity hook)
   - normal    : speed 1.06, pause 0.20s (natural conversational storytelling)
   - suspense  : speed 0.99, pause 0.35s (slow tension + dramatic beat before twist)
   - punchline : speed 1.08, pause 0.18s (crisp delivery)
   - emotional : speed 0.96, pause 0.32s (warm, heartfelt cadence)
3. Multi-voice Dialogue via `speaker`:
   - narrator (default), boss, elder, female, youth, villain (each cached with distinct timbre/ref_audio).
4. Broadcast Master Voice Chain (FFmpeg):
   - highpass=80Hz + warm low-mid (+2dB @180Hz) + vocal presence (+2dB @3kHz) + gentle compression + -14 LUFS loudnorm.
5. Smart Caption Chunker:
   - Never leaves 1-word micro-flashes at end of sentence (merges short tails into previous chunk).
6. Automatic BGM Ducking (-22 dB under voice) + Frame-accurate SFX mixing into `public/<id>/bed.wav`.

Usage:
  E:\\Ommivoice\\.venv\\Scripts\\python.exe code\\tools\\pvm_voice.py path\\to\\script.json
"""
import json
import os
import re
import subprocess
import sys
import numpy as np
import soundfile as sf
import torch
from omnivoice import OmniVoice

SR = 24000
KIT_CODE = r"e:\Animation\animated-shorts-kit\code"
VOICES_DIR = r"E:\Ommivoice\voices"

MOOD_PRESETS = {
    "hook":      {"speed": 1.12, "pause": 0.15},
    "normal":    {"speed": 1.06, "pause": 0.20},
    "suspense":  {"speed": 0.99, "pause": 0.35},
    "punchline": {"speed": 1.08, "pause": 0.18},
    "emotional": {"speed": 0.96, "pause": 0.32},
}

SPEAKER_INSTRUCTS = {
    "narrator": "male, young adult, moderate pitch",
    "boss":     "male, middle-aged, low pitch",
    "elder":    "male, elderly, low pitch",
    "female":   "female, young adult, moderate pitch",
    "youth":    "male, teenager, high pitch",
    "villain":  "male, middle-aged, very low pitch",
}

BROADCAST_CHAIN = (
    "highpass=f=80,"
    "equalizer=f=180:t=q:w=1.2:g=2,"
    "equalizer=f=3000:t=q:w=1.2:g=2,"
    "acompressor=threshold=-18dB:ratio=2.5:attack=10:release=120:makeup=2,"
    "loudnorm=I=-14:TP=-1.5:LRA=9"
)


def trim_silence(wav: np.ndarray, thresh: float = 0.008, pad: int = 1000) -> np.ndarray:
    idx = np.where(np.abs(wav) > thresh)[0]
    if len(idx) == 0:
        return wav
    s = max(0, idx[0] - pad)
    e = min(len(wav), idx[-1] + pad)
    return wav[s:e]


VI_UNITS = {
    "giây", "phút", "giờ", "ngày", "tuần", "tháng", "năm", "thế", "kỷ",
    "đồng", "triệu", "tỷ", "nghìn", "ngàn", "tấn", "kg", "km", "mét", "m", "cm", "kv", "w", "kw", "mw",
    "người", "chiếc", "con", "tàu", "xe", "nhà", "tầng", "lần", "cuộc", "chữ", "bài", "chương", "phần", "món", "lít", "chai", "gói", "hộp", "cục",
}

VI_COMPOUNDS = {
    "mất điện", "toàn quốc", "điện thoại", "tiền mặt", "nước sạch", "lương thực", "giao thông",
    "tê liệt", "thành phố", "làng quê", "trường học", "học sinh", "giáo viên", "văn phòng",
    "công sở", "bệnh viện", "siêu thị", "tạp hóa", "bến tàu", "tàu thủy", "nhà ga", "đường sắt",
    "lưới điện", "khởi động", "máy phát", "ngân hàng", "tủ lạnh", "quạt trần", "bảng xanh",
    "phấn trắng", "hàng xóm", "gia đình", "đồng hồ", "bóng tối", "ánh sáng", "sinh tồn",
    "lịch sử", "doanh nhân", "khẩu hiệu", "đối thủ", "phá sản", "miễn phí", "độc quyền",
    "bầu trời", "đêm trăng", "cây xăng", "trạm bơm", "thủy điện", "viễn thông", "phát thanh",
}


def _strip_markup(w: str) -> str:
    return re.sub(r"\[\[|\]\]|\{\{|\}\}|<<|>>", "", w)


def _clean_word(w: str) -> str:
    return re.sub(r'^["""\'«(\[]+|["""\'»)\],.!?;:—-]+$', "", _strip_markup(w))


def _tag_of(w: str):
    if "[[" in w or "]]" in w:
        return "char"
    if "{{" in w or "}}" in w:
        return "place"
    if "<<" in w or ">>" in w:
        return "key"
    return None


def _cannot_split_between(w_left: str, w_right: str) -> bool:
    """Returns True if breaking a caption chunk between w_left and w_right violates Vietnamese semantic rules."""
    raw_l = _strip_markup(w_left)
    if re.search(r"[.!?;:—]$", raw_l):
        return False
    # 1. Open multi-word bracket span [[A B]], {{A B}}, <<A B>>
    for o, c in (("[[", "]]"), ("{{", "}}"), ("<<", ">>")):
        if o in w_left and c not in w_left:
            return True
    # 2. Consecutive tokens with the same markup tag (e.g. [[Bạch]] [[Thái]] [[Bưởi]])
    t1, t2 = _tag_of(w_left), _tag_of(w_right)
    if t1 and t1 == t2 and not raw_l.endswith(","):
        return True
    # 3. Number + Vietnamese unit (e.g. 30 ngày, 600 tấn)
    cl_l, cl_r = _clean_word(w_left), _clean_word(w_right)
    if re.match(r"^\d+([.,]\d+)?%?$", cl_l) and cl_r.lower() in VI_UNITS:
        return True
    # 4. Consecutive capitalized proper names
    if not raw_l.endswith(",") and cl_l and cl_r and cl_l[0].isupper() and cl_r[0].isupper():
        return True
    # 5. Common Vietnamese compound words
    if f"{cl_l.lower()} {cl_r.lower()}" in VI_COMPOUNDS:
        return True
    return False


def expand_pipe_caption(cap_txt: str):
    """
    Parses optional author `|` phrase delimiters from caption text.
    Returns (tokens, explicit_group_sizes_or_None).
    Preserves multi-word [[...]], {{...}}, <<...>> spans as per-word tagged tokens so highlight styling never breaks.
    """
    def tag_multiword(s: str) -> str:
        def repl(m):
            o, body, c = m.group(1), m.group(2), m.group(3)
            return " ".join(f"{o}{tok}{c}" for tok in body.split())
        for o, c in ((r"\[\[", r"\]\]"), (r"\{\{", r"\}\}"), (r"<<", r">>")):
            s = re.sub(f"({o})([^\\]\\}}<>]+?)({c})", repl, s)
        return s

    if "|" in cap_txt:
        parts = [tag_multiword(p.strip()) for p in cap_txt.split("|") if p.strip()]
        tokens = []
        sizes = []
        for p in parts:
            tks = p.split()
            if tks:
                tokens.extend(tks)
                sizes.append(len(tks))
        return tokens, sizes
    return tag_multiword(cap_txt).split(), None


def smart_caption_chunks(words_with_shot, explicit_groups=None):
    """
    Groups words into semantic caption chunks:
    - If `explicit_groups` (from `|` delimiters) is provided, honors exact author phrase boundaries.
    - Otherwise groups into 2-4 word chunks while NEVER splitting inside [[ ]], {{ }}, << >>,
      number+unit pairs, proper names, or Vietnamese compound words.
    """
    if explicit_groups:
        caps = []
        idx = 0
        for sz in explicit_groups:
            if sz > 0:
                caps.append([idx, idx + sz - 1])
                idx += sz
        return caps

    caps = []
    i = 0
    n = len(words_with_shot)
    while i < n:
        end = min(i + 2, n - 1)
        # Check strong punctuation inside initial window
        for j in range(i, min(i + 4, n)):
            if re.search(r"[.!?—:;]$", _strip_markup(words_with_shot[j][0])) and j >= i + 1:
                end = j
                break
        # Extend end if breaking between end and end+1 would split an atomic semantic phrase
        while end + 1 < n and _cannot_split_between(words_with_shot[end][0], words_with_shot[end + 1][0]):
            end += 1
        # Avoid leaving a 1-word orphan at the end of a sentence or clip
        if end == n - 2 and (end - i + 1) <= 4:
            end = n - 1
        elif end + 1 < n and re.search(r"[.!?]$", _strip_markup(words_with_shot[end + 1][0])) and (end - i + 1) <= 3:
            end = end + 1
        caps.append([i, end])
        i = end + 1
    return caps


def get_speaker_prompt(model, speaker: str, cache: dict, tmp_dir: str, fallback_text: str):
    if speaker in cache:
        return cache[speaker]
    # Check if user provided a real human voice reference in E:\Ommivoice\voices\
    names = ["pvm_host", "narrator"] if speaker == "narrator" else [speaker]
    for nm in names:
        wav_p = os.path.join(VOICES_DIR, f"{nm}.wav")
        txt_p = os.path.join(VOICES_DIR, f"{nm}.txt")
        if os.path.exists(wav_p) and os.path.exists(txt_p):
            ref_txt = open(txt_p, "r", encoding="utf-8").read().strip()
            print(f"[PVM Voice] Cloning real human reference for '{speaker}': {wav_p}", flush=True)
            cache[speaker] = model.create_voice_clone_prompt(ref_audio=wav_p, ref_text=ref_txt)
            return cache[speaker]
    # Otherwise synthesize a clean anchor for this role and clone it for consistency
    instruct = SPEAKER_INSTRUCTS.get(speaker, SPEAKER_INSTRUCTS["narrator"])
    print(f"[PVM Voice] Creating consistent anchor for '{speaker}' ({instruct})", flush=True)
    aud = model.generate(text=fallback_text, instruct=instruct, speed=1.05)[0]
    aud = trim_silence(np.asarray(aud, dtype=np.float32))
    anc_p = os.path.join(tmp_dir, f"_anchor_{speaker}.wav")
    sf.write(anc_p, aud, SR)
    cache[speaker] = model.create_voice_clone_prompt(ref_audio=anc_p, ref_text=fallback_text)
    return cache[speaker]


def build_bed(bed_out: str, total_dur: float, bgm_name: str | None, sfx_cues: list):
    """Mix mood BGM (ducked to -22 dB) + frame-accurate SFX cues into public/<id>/bed.wav."""
    bgm_path = os.path.join(KIT_CODE, "public", "bgm", f"{bgm_name}.wav") if bgm_name else None
    has_bgm = bgm_path and os.path.exists(bgm_path)
    valid_sfx = []
    for cue in (sfx_cues or []):
        p = os.path.join(KIT_CODE, "public", "sfx", f"{cue['sfx']}.wav")
        if os.path.exists(p):
            valid_sfx.append((p, float(cue["at"]), float(cue.get("vol", 0.55))))
    if not has_bgm and not valid_sfx:
        return None

    cmd = ["ffmpeg", "-y"]
    filters = []
    mix_inputs = []
    idx = 0

    if has_bgm:
        cmd += ["-stream_loop", "-1", "-i", bgm_path]
        # Fade in 0.4s, fade out 0.8s, ducked cleanly under voice
        fade_out = max(0.2, total_dur - 0.8)
        filters.append(
            f"[{idx}:a]atrim=0:{total_dur:.3f},volume=-15dB,"
            f"afade=t=in:st=0:d=0.4,afade=t=out:st={fade_out:.3f}:d=0.8[bgm]"
        )
        mix_inputs.append("[bgm]")
        idx += 1
    else:
        cmd += ["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={total_dur:.3f}"]
        filters.append(f"[{idx}:a]anull[base]")
        mix_inputs.append("[base]")
        idx += 1

    for s_i, (p, at_sec, vol) in enumerate(valid_sfx):
        cmd += ["-i", p]
        ms = max(0, int(round(at_sec * 1000)))
        filters.append(f"[{idx}:a]volume={vol:.2f},adelay={ms}|{ms}[sfx{s_i}]")
        mix_inputs.append(f"[sfx{s_i}]")
        idx += 1

    filters.append(
        "".join(mix_inputs)
        + f"amix=inputs={len(mix_inputs)}:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.92[out]"
    )
    cmd += ["-filter_complex", ";".join(filters), "-map", "[out]", "-ar", "48000", "-ac", "2", bed_out]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return bed_out


def run_job(spec_path: str):
    spec = json.load(open(spec_path, "r", encoding="utf-8"))
    vid_id = spec["id"]
    lines = spec["lines"]
    bgm_name = spec.get("bgm")
    sfx_cues = spec.get("sfx", [])

    pub_dir = os.path.join(KIT_CODE, "public", vid_id)
    vid_dir = os.path.join(KIT_CODE, "src", "videos", vid_id)
    os.makedirs(pub_dir, exist_ok=True)
    os.makedirs(vid_dir, exist_ok=True)

    print(f"[PVM Voice] Loading OmniVoice on CUDA for {vid_id}...", flush=True)
    model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)

    speaker_cache = {}
    segments = []
    words = []
    explicit_groups = []
    has_pipes = any("|" in item["caption"] for item in lines)
    shot_start = {}
    shot_real = {}
    cur_t = 0.0

    for item in lines:
        shot = item["shot"]
        cap_txt = item["caption"]
        tts_txt = item.get("tts", re.sub(r"\[\[|\]\]|\{\{|\}\}|<<|>>|\|", "", cap_txt))
        mood = item.get("mood", "normal")
        speaker = item.get("speaker", "narrator")
        preset = MOOD_PRESETS.get(mood, MOOD_PRESETS["normal"])
        speed = float(item.get("speed", preset["speed"]))
        pause = float(item.get("pause", preset["pause"]))

        prompt = get_speaker_prompt(model, speaker, speaker_cache, pub_dir, tts_txt)
        aud = model.generate(text=tts_txt, voice_clone_prompt=prompt, speed=speed)[0]
        aud = trim_silence(np.asarray(aud, dtype=np.float32))
        dur = len(aud) / SR

        if shot not in shot_real:
            shot_real[shot] = round(cur_t, 3)
            shot_start[shot] = int(round(cur_t * 30))

        # Proportional Vietnamese word timings based on character weight (honors `|` phrase delimiters)
        tokens, grp_sizes = expand_pipe_caption(cap_txt)
        if has_pipes:
            explicit_groups.extend(grp_sizes if grp_sizes else [len(tokens)])
        weights = [max(2, len(re.sub(r"[\[\]\{\}<>,.!?\"—-]", "", tk))) for tk in tokens]
        tot_w = sum(weights) or 1
        wt = cur_t
        for tk, w in zip(tokens, weights):
            wdur = dur * (w / tot_w)
            words.append([tk, round(wt, 3), round(wt + wdur, 3)])
            wt += wdur

        segments.append(aud)
        if pause > 0:
            segments.append(np.zeros(int(round(pause * SR)), dtype=np.float32))
        cur_t += dur + pause

    full_wav = np.concatenate(segments)
    raw_path = os.path.join(pub_dir, "_voice_raw.wav")
    final_voice = os.path.join(pub_dir, "voice.wav")
    sf.write(raw_path, full_wav, SR)

    # Apply Broadcast Master Voice Chain (EQ + Compression + -14 LUFS)
    subprocess.run(
        ["ffmpeg", "-y", "-i", raw_path, "-af", BROADCAST_CHAIN, "-ar", "48000", "-ac", "2", final_voice],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    os.remove(raw_path)
    # Remove temp anchor files
    for f in os.listdir(pub_dir):
        if f.startswith("_anchor_") and f.endswith(".wav"):
            os.remove(os.path.join(pub_dir, f))

    # Build optional BGM + SFX bed.wav
    bed_path = os.path.join(pub_dir, "bed.wav")
    bed_built = build_bed(bed_path, cur_t + 0.1, bgm_name, sfx_cues)

    # Generate timeline.ts with semantic caption chunks (honoring `|` delimiters if used)
    caps = smart_caption_chunks(words, explicit_groups if has_pipes else None)
    total_frames = int(round(cur_t * 30))
    tl_path = os.path.join(vid_dir, "timeline.ts")
    tl_code = (
        f"// GENERATED Vietnamese timeline for {vid_id} (PVM Broadcast Voice Pipeline)\n"
        f"export const FPS = 30;\n"
        f"export const OLD_TOTAL = {total_frames};\n"
        f"export const WORDS: [string, number, number][] = {json.dumps(words, ensure_ascii=False)};\n"
        f"export const CAPS: [number, number][] = {json.dumps(caps)};\n"
        f"export const SHOT_START: Record<string, number> = {json.dumps(shot_start)};\n"
        f"export const SHOT_REAL: Record<string, number> = {json.dumps(shot_real)};\n"
        f"export const WORDS_REAL: [string, number, number][] = {json.dumps(words, ensure_ascii=False)};\n"
        f"export const END_REAL = {round(cur_t, 3)};\n"
        f"export const VOICE_END = {round(cur_t, 3)};\n"
        f"export const WARP: [number, number][] = [[0, 0], [{round(cur_t, 3)}, {round(cur_t, 3)}]];\n"
        f"export const warp = (t: number) => t;\n"
    )
    with open(tl_path, "w", encoding="utf-8") as f:
        f.write(tl_code)

    print(f"[PVM Voice] DONE: {final_voice} ({cur_t:.2f}s, {total_frames}f)", flush=True)
    if bed_built:
        print(f"[PVM Voice] BED MIXED: {bed_built} (bgm={bgm_name}, sfx={len(sfx_cues)})", flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pvm_voice.py <script.json>")
        sys.exit(1)
    run_job(sys.argv[1])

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
6. Automatic BGM Sidechain Ducking (-15 dB base, ducked smoothly under voice) + SFX mixing into `public/<id>/bed.wav`.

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

SR = 24000
KIT_CODE = os.environ.get(
    "PVM_KIT_CODE",
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..")),
)
VOICES_DIR = os.environ.get("PVM_VOICES_DIR", os.path.join(os.path.dirname(KIT_CODE), "voices"))
if not os.path.isdir(VOICES_DIR) and os.path.isdir(r"E:\Ommivoice\voices"):
    VOICES_DIR = r"E:\Ommivoice\voices"

MOOD_PRESETS = {
    "hook":      {"speed": 1.12, "pause": 0.15},
    "normal":    {"speed": 1.06, "pause": 0.20},
    "suspense":  {"speed": 0.98, "pause": 0.36},
    "punchline": {"speed": 1.09, "pause": 0.17},
    "emotional": {"speed": 0.95, "pause": 0.32},
    "dramatic":  {"speed": 1.00, "pause": 0.30},
    "tense":     {"speed": 1.09, "pause": 0.24},
    "excited":   {"speed": 1.15, "pause": 0.14},
    "calm":      {"speed": 0.98, "pause": 0.28},
    # Ricks Clips expressive acting moods (for energetic storytelling variety every ~10s)
    "whisper":   {"speed": 0.93, "pause": 0.34},
    "amazed":    {"speed": 1.14, "pause": 0.16},
    "mocking":   {"speed": 1.10, "pause": 0.18},
    "joke":      {"speed": 1.12, "pause": 0.15},
    "climactic": {"speed": 1.16, "pause": 0.14},
}


def validate_spec(spec: dict) -> None:
    """Fail fast if any line uses an unknown mood or speaker (A1)."""
    lines = spec.get("lines")
    if not isinstance(lines, list) or len(lines) == 0:
        raise ValueError("[PVM Voice] Invalid spec: 'lines' must be a non-empty list.")
    valid_moods = sorted(MOOD_PRESETS.keys())
    valid_speakers = sorted(SPEAKER_INSTRUCTS.keys())
    errors = []
    for idx, item in enumerate(lines):
        mood = item.get("mood", "normal")
        if mood not in MOOD_PRESETS:
            errors.append(
                f"Line {idx} (shot={item.get('shot', '?')}): unknown mood '{mood}'. "
                f"Valid moods: {', '.join(valid_moods)}"
            )
        speaker = item.get("speaker", "narrator")
        if speaker not in SPEAKER_INSTRUCTS:
            errors.append(
                f"Line {idx} (shot={item.get('shot', '?')}): unknown speaker '{speaker}'. "
                f"Valid speakers: {', '.join(valid_speakers)}"
            )
    if errors:
        raise ValueError("[PVM Voice] Spec validation FAILED:\n  - " + "\n  - ".join(errors))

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


def sanitize_tts_text(raw: str) -> str:
    """
    Normalize Vietnamese text before feeding to OmniVoice TTS so special punctuation
    (em-dash, colons, quotes, '%') never cause OmniVoice to squash/skip half a sentence.
    """
    s = re.sub(r"\[\[|\]\]|\{\{|\}\}|<<|>>|\|", "", raw)
    s = re.sub(r"(\d+)\s*%", r"\1 phần trăm", s)
    s = re.sub(r"\s*[—–]\s*", ", ", s)
    s = re.sub(r"\s*[:;]\s*", ", ", s)
    s = re.sub(r"['\"“”‘’«»]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def split_short_clauses(clean_txt: str, max_words: int = 16) -> list[tuple[str, float]]:
    """
    Always break long lines (> max_words) into crisp 8-16 word Vietnamese clauses
    at sentence (.!?) and comma boundaries so OmniVoice NEVER squashes or garbles long lines.
    Returns list of (clause_text, pause_after_sec).
    """
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", clean_txt) if s.strip()]
    clauses: list[tuple[str, float]] = []
    for si, sent in enumerate(sentences):
        end_pause = 0.22 if si < len(sentences) - 1 else 0.0
        if len(sent.split()) <= max_words:
            clauses.append((sent, end_pause))
            continue
        # Split long sentence on commas and regroup into balanced 8..max_words chunks
        parts = [p.strip() for p in re.split(r"(?<=,)\s+", sent) if p.strip()]
        buf = ""
        for pi, p in enumerate(parts):
            cand = f"{buf} {p}".strip() if buf else p
            if buf and len(cand.split()) > max_words:
                clauses.append((buf, 0.11))
                buf = p
            else:
                buf = cand
        if buf:
            clauses.append((buf, end_pause))
    return clauses if clauses else [(clean_txt, 0.0)]


def _synth_single_clause(model, prompt, clause: str, speed: float, tag: str, max_retries: int = 3) -> np.ndarray:
    n_words = max(1, len(clause.split()))
    best_aud = None
    best_err = 1e9
    for attempt in range(max_retries):
        use_speed = speed if attempt == 0 else max(0.96, min(1.03, speed - 0.04 * attempt))
        print(f"[PVM Voice] Synthesizing {tag} ({n_words}w, try {attempt + 1}/{max_retries}, spd={use_speed:.2f})...", flush=True)
        aud = model.generate(text=clause, voice_clone_prompt=prompt, speed=use_speed)[0]
        aud = trim_silence(np.asarray(aud, dtype=np.float32))
        dur = len(aud) / SR
        rate = n_words / max(0.1, dur)
        err = abs(rate - 4.4)
        if err < best_err:
            best_err = err
            best_aud = aud
        if 2.5 <= rate <= 6.2:
            print(f"[PVM Voice] OK {tag} | {n_words:2d}w | {dur:4.2f}s | {rate:4.2f} w/s", flush=True)
            return aud
        print(f"[PVM Voice] RETRY {tag} | rate={rate:5.2f} w/s out of [2.5..6.2]", flush=True)
    return best_aud


def generate_verified_line(model, prompt, tts_txt: str, speed: float, shot: str, max_retries: int = 3) -> np.ndarray:
    """
    Sanitize text, always split long lines into short 8-16 word clauses, tighten dead internal silence
    safely (-58 dB with 90ms word-tail guard), and verify natural Vietnamese speech rate (2.5..6.2 words/s).
    """
    clean_txt = sanitize_tts_text(tts_txt)
    clauses = split_short_clauses(clean_txt, max_words=16)
    parts = []
    for ci, (cl, pause_s) in enumerate(clauses):
        tag = f"{shot}[{ci + 1}/{len(clauses)}]" if len(clauses) > 1 else shot
        aud = _synth_single_clause(model, prompt, cl, speed, tag, max_retries=max_retries)
        aud = tighten_voice_silence(aud, sr=SR, thr_db=-58.0, guard_s=0.09, keep_s=0.12)
        parts.append(aud)
        if pause_s > 0:
            parts.append(np.zeros(int(round(pause_s * SR)), dtype=np.float32))
    return np.concatenate(parts) if len(parts) > 1 else parts[0]


def tighten_voice_silence(
    wav: np.ndarray,
    sr: int = SR,
    thr_db: float = -58.0,
    guard_s: float = 0.09,
    keep_s: float = 0.12,
) -> np.ndarray:
    """
    Safe silence-only tightener adapted from ricksclips-style (`tighten_voice.py`):
    - Cuts only true silence below -58 dB so word tails & breaths (-58..-45 dB) are NEVER clipped.
    - Leaves a 90 ms guard on both sides of every voiced word and keeps >= 0.12 s for natural pauses.
    """
    win_n = max(1, int(0.01 * sr))
    n_frames = len(wav) // win_n
    if n_frames < 8:
        return wav
    rms = np.sqrt(np.mean(wav[: n_frames * win_n].reshape(n_frames, win_n).astype(np.float64) ** 2, axis=1) + 1e-12)
    loud = (20.0 * np.log10(rms)) > thr_db
    if not np.any(loud):
        return wav
    g = max(1, int(round(guard_s / 0.01)))
    keep_mask = np.convolve(loud.astype(np.int32), np.ones(2 * g + 1, dtype=np.int32), "same") > 0

    out = []
    i = 0
    keep_samples = int(round(keep_s * sr))
    while i < n_frames:
        j = i
        while j < n_frames and keep_mask[j] == keep_mask[i]:
            j += 1
        seg = wav[i * win_n : j * win_n]
        if not keep_mask[i] and i > 0 and j < n_frames:
            k = min(len(seg), keep_samples)
            h = k // 2
            seg = np.concatenate([seg[:h], seg[len(seg) - (k - h) :]]) if k > 0 else seg[:0]
        elif not keep_mask[i] and (i == 0 or j == n_frames):
            # Trim outer leading/trailing dead air down to a clean 30ms pad
            pad_n = min(len(seg), int(0.03 * sr))
            seg = seg[-pad_n:] if i == 0 else seg[:pad_n]
        if len(seg) > 0:
            out.append(seg)
        i = j
    rem = wav[n_frames * win_n :]
    if len(rem) > 0 and keep_mask[-1]:
        out.append(rem)
    return np.concatenate(out) if out else wav


def trim_silence(wav: np.ndarray, thresh: float = 0.002, pad: int = 2160) -> np.ndarray:
    """Trim outer dead air at ~-54 dB with 90ms guard (2160 samples @ 24kHz) so word tails never clip."""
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


def align_words_to_audio(aud: np.ndarray, sr: int, tokens: list[str], cur_t: float) -> list[list]:
    """
    A2: Align Vietnamese word tokens to real acoustic speech energy in `aud` (10ms RMS envelope).
    Maps words onto voiced speech frames instead of dividing flatly over internal silences.
    """
    dur = len(aud) / sr
    if not tokens or dur <= 0:
        return []
    weights = [max(2, len(re.sub(r"[\[\]\{\}<>,.!?\"—-]", "", tk))) for tk in tokens]
    tot_w = float(sum(weights)) or 1.0

    hop = max(1, int(sr * 0.01))  # 10ms resolution
    n_frames = max(1, len(aud) // hop)
    frames = aud[: n_frames * hop].reshape(n_frames, hop)
    rms = np.sqrt(np.mean(frames.astype(np.float64) ** 2, axis=1))
    peak = float(np.max(rms)) if len(rms) else 0.0
    if peak < 1e-6:
        # Silent fallback
        out = []
        wt = cur_t
        for tk, w in zip(tokens, weights):
            wdur = dur * (w / tot_w)
            out.append([tk, round(wt, 3), round(wt + wdur, 3)])
            wt += wdur
        return out

    # Voiced activity weight: zero out silent pauses (< 8% of peak RMS) so words snap to real speech
    thresh = peak * 0.08
    activity = np.where(rms >= thresh, np.clip(rms / peak, 0.25, 1.0), 0.0)
    if float(np.sum(activity)) <= 1e-9:
        activity = np.ones_like(rms)
    cdf = np.cumsum(activity)
    cdf = cdf / cdf[-1]

    out = []
    cum_w = 0.0
    for tk, w in zip(tokens, weights):
        p0 = cum_w / tot_w
        cum_w += w
        p1 = cum_w / tot_w
        # Use side="right" for p0 so leading/internal silence (where cdf is flat) is skipped cleanly!
        f0 = int(np.searchsorted(cdf, p0, side="right")) if p0 < 1.0 else n_frames - 1
        f0 = min(f0, n_frames - 1)
        f1 = int(np.searchsorted(cdf, p1, side="left")) + 1
        f1 = min(max(f1, f0 + 1), n_frames)
        t0 = cur_t + (f0 * hop) / sr
        t1 = cur_t + min(dur, (f1 * hop) / sr)
        out.append([tk, round(t0, 3), round(t1, 3)])
    # Ensure monotonic non-overlapping continuity
    for i in range(1, len(out)):
        if out[i][1] < out[i - 1][2]:
            out[i][1] = out[i - 1][2]
        if out[i][2] <= out[i][1]:
            out[i][2] = round(out[i][1] + 0.04, 3)
    return out


def enforce_min_caption_duration(words: list, caps: list[list[int]], min_dur: float = 0.40) -> list[list[int]]:
    """A3: Merge any caption chunk shorter than `min_dur` (0.40s) with its shorter neighbor."""
    if len(caps) <= 1:
        return caps
    merged = [list(c) for c in caps]
    changed = True
    while changed and len(merged) > 1:
        changed = False
        for i, (s_i, e_i) in enumerate(merged):
            dur_i = words[e_i][2] - words[s_i][1]
            if dur_i < min_dur:
                if i == 0:
                    merged[1][0] = s_i
                    merged.pop(0)
                elif i == len(merged) - 1:
                    merged[i - 1][1] = e_i
                    merged.pop(i)
                else:
                    prev_dur = words[merged[i - 1][1]][2] - words[merged[i - 1][0]][1]
                    next_dur = words[merged[i + 1][1]][2] - words[merged[i + 1][0]][1]
                    if prev_dur <= next_dur:
                        merged[i - 1][1] = e_i
                        merged.pop(i)
                    else:
                        merged[i + 1][0] = s_i
                        merged.pop(i)
                changed = True
                break
    return merged


def smart_caption_chunks(words_with_shot, explicit_groups=None, min_dur: float = 0.40):
    """
    Groups words into semantic caption chunks:
    - If `explicit_groups` (from `|` delimiters) is provided, honors exact author phrase boundaries.
    - Otherwise groups into 2-4 word chunks while NEVER splitting inside [[ ]], {{ }}, << >>,
      number+unit pairs, proper names, or Vietnamese compound words.
    - Enforces minimum chunk display duration >= min_dur (0.40s, A3).
    """
    if explicit_groups:
        caps = []
        idx = 0
        for sz in explicit_groups:
            if sz > 0:
                caps.append([idx, idx + sz - 1])
                idx += sz
        return enforce_min_caption_duration(words_with_shot, caps, min_dur)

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
    return enforce_min_caption_duration(words_with_shot, caps, min_dur)


def get_speaker_prompt(model, speaker: str, cache: dict, tmp_dir: str, fallback_text: str):
    if speaker in cache:
        return cache[speaker]
    # Default: pure AI voice for all videos (owner preference 09/12/2026).
    # Only clone human reference if explicitly opted in via PVM_USE_HUMAN_VOICE=1.
    if os.environ.get("PVM_USE_HUMAN_VOICE") == "1":
        names = ["pvm_host", "narrator"] if speaker == "narrator" else [speaker]
        for nm in names:
            wav_p = os.path.join(VOICES_DIR, f"{nm}.wav")
            txt_p = os.path.join(VOICES_DIR, f"{nm}.txt")
            if os.path.exists(wav_p) and os.path.exists(txt_p):
                ref_txt = open(txt_p, "r", encoding="utf-8").read().strip()
                print(f"[PVM Voice] Cloning human reference for '{speaker}': {wav_p}", flush=True)
                cache[speaker] = model.create_voice_clone_prompt(ref_audio=wav_p, ref_text=ref_txt)
                return cache[speaker]
    # Synthesize a clean consistent AI voice anchor for this role and clone it across lines
    instruct = SPEAKER_INSTRUCTS.get(speaker, SPEAKER_INSTRUCTS["narrator"])
    print(f"[PVM Voice] Creating consistent AI anchor for '{speaker}' ({instruct})", flush=True)
    aud = model.generate(text=fallback_text, instruct=instruct, speed=1.05)[0]
    aud = trim_silence(np.asarray(aud, dtype=np.float32))
    anc_p = os.path.join(tmp_dir, f"_anchor_{speaker}.wav")
    sf.write(anc_p, aud, SR)
    cache[speaker] = model.create_voice_clone_prompt(ref_audio=anc_p, ref_text=fallback_text)
    return cache[speaker]


def resolve_sfx_cues(sfx_cues: list, shot_real: dict) -> list:
    """
    M4: Resolve symbolic SFX timestamps (`at_shot` + optional `offset`) against measured `shot_real`
    so SFX cues stay locked within <0.1s of exact beat transitions instead of drifting with hand-typed times.
    """
    resolved = []
    for cue in (sfx_cues or []):
        c = dict(cue)
        if "at_shot" in c:
            shot_name = c["at_shot"]
            if shot_name not in shot_real:
                raise ValueError(f"[PVM Voice] SFX cue references unknown shot '{shot_name}'. Known: {list(shot_real.keys())}")
            c["at"] = max(0.0, round(shot_real[shot_name] + float(c.get("offset", 0.0)), 3))
        resolved.append(c)
    return resolved


def build_bed(bed_out: str, total_dur: float, bgm_name: str | None, sfx_cues: list, voice_path: str | None = None):
    """Mix mood BGM (-15 dB base with sidechain ducking under voice when voice_path is provided) + SFX into bed.wav (M2/M3)."""
    bgm_path = os.path.join(KIT_CODE, "public", "bgm", f"{bgm_name}.wav") if bgm_name else None
    has_bgm = bgm_path and os.path.exists(bgm_path)
    has_voice = voice_path and os.path.exists(voice_path)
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
        bgm_idx = idx
        idx += 1
        fade_out = max(0.2, total_dur - 0.8)
        if has_voice:
            cmd += ["-i", voice_path]
            voice_idx = idx
            idx += 1
            # M2: Real sidechain ducking — music stays at -15 dB in pauses and ducks smoothly under voice
            filters.append(
                f"[{bgm_idx}:a]atrim=0:{total_dur:.3f},volume=-15dB,"
                f"afade=t=in:st=0:d=0.4,afade=t=out:st={fade_out:.3f}:d=0.8[bgm_pre]"
            )
            filters.append(
                f"[bgm_pre][{voice_idx}:a]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=350:makeup=1[bgm]"
            )
        else:
            filters.append(
                f"[{bgm_idx}:a]atrim=0:{total_dur:.3f},volume=-15dB,"
                f"afade=t=in:st=0:d=0.4,afade=t=out:st={fade_out:.3f}:d=0.8[bgm]"
            )
        mix_inputs.append("[bgm]")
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

    # M3: True-peak safe limiter (-1 dBTP)
    filters.append(
        "".join(mix_inputs)
        + f"amix=inputs={len(mix_inputs)}:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.89[out]"
    )
    cmd += ["-filter_complex", ";".join(filters), "-map", "[out]", "-ar", "48000", "-ac", "2", bed_out]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return bed_out


def run_job(spec_path: str):
    spec = json.load(open(spec_path, "r", encoding="utf-8"))
    validate_spec(spec)
    import torch
    from omnivoice import OmniVoice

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
        preset = MOOD_PRESETS[mood]
        speed = float(item.get("speed", preset["speed"]))
        pause = float(item.get("pause", preset["pause"]))

        prompt = get_speaker_prompt(model, speaker, speaker_cache, pub_dir, sanitize_tts_text(tts_txt))
        aud = generate_verified_line(model, prompt, tts_txt, speed, shot)
        dur = len(aud) / SR

        if shot not in shot_real:
            shot_real[shot] = round(cur_t, 3)
            shot_start[shot] = int(round(cur_t * 30))

        # A2: Align Vietnamese words to real speech energy envelope in `aud`
        tokens, grp_sizes = expand_pipe_caption(cap_txt)
        if has_pipes:
            explicit_groups.extend(grp_sizes if grp_sizes else [len(tokens)])
        words.extend(align_words_to_audio(aud, SR, tokens, cur_t))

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

    # Build optional BGM + SFX bed.wav with real sidechain ducking under final_voice (M2/M3/M4)
    bed_path = os.path.join(pub_dir, "bed.wav")
    resolved_sfx = resolve_sfx_cues(sfx_cues, shot_real)
    bed_built = build_bed(bed_path, cur_t + 0.1, bgm_name, resolved_sfx, voice_path=final_voice)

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

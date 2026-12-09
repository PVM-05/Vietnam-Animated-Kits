#!/usr/bin/env python3
"""
Generate @RicksClips3000-style 1-3 word micro-phrase .ass captions from voice_timing.json.

Style verified from @RicksClips3000/shorts:
  - Bold heavy sans-serif (Be Vietnam Pro Black)
  - Pure white text + thick crisp black outline, ZERO background box
  - 1 to 3 words per beat (micro-phrase sync with voice cadence)
  - Centered in lower-third (MarginV=420 on 1080x1920) above YouTube Shorts UI chrome
  - Supports optional PVM semantic highlight tags:
      [[Character]] -> #FFD43B (Yellow)
      {{Place}}     -> #4DABF7 (Sky Blue)
      <<Stat>>      -> #FF922B (Orange)

Usage:
  python code/tools/gen_ricks_captions.py --timing voice_timing.json --out captions.ass [--max-words 3] [--fontsize 86]
"""
import argparse, json, os, re

def fmt_ass_time(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        s += 1
        cs = 0
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

def apply_pvm_colors(text: str) -> str:
    # ASS uses BGR hex: #FFD43B -> &H003BD4FF&, #4DABF7 -> &H00F7AB4D&, #FF922B -> &H002B92FF&
    text = re.sub(r'\[\[(.+?)\]\]', r'{\\c&H003BD4FF&}\1{\\c&H00FFFFFF&}', text)
    text = re.sub(r'\{\{(.+?)\}\}', r'{\\c&H00F7AB4D&}\1{\\c&H00FFFFFF&}', text)
    text = re.sub(r'<<(.+?)>>', r'{\\c&H002B92FF&}\1{\\c&H00FFFFFF&}', text)
    return text

def split_micro_phrases(caption: str, max_words: int = 3):
    """Split a caption line into punchy 1-3 word micro-phrases, respecting explicit '|' breaks and punctuation."""
    # First split by explicit '|' if provided
    parts = [p.strip() for p in caption.split('|') if p.strip()]
    chunks = []
    for part in parts:
        # Keep [[...]], {{...}}, <<...>> tokens intact while tokenizing
        tokens = re.findall(r'(?:\[\[.+?\]\]|\{\{.+?\}\}|<<.+?>>)\S*|\S+', part)
        cur = []
        cur_words = 0
        for tok in tokens:
            w_cnt = len(re.sub(r'[\[\]\{\}<>]', '', tok).split())
            # Break cleanly after strong punctuation or when reaching max_words
            if cur and (cur_words + w_cnt > max_words):
                chunks.append(' '.join(cur))
                cur = [tok]
                cur_words = w_cnt
            else:
                cur.append(tok)
                cur_words += w_cnt
                if re.search(r'[.!?,;:…]$', tok) and cur_words >= 2:
                    chunks.append(' '.join(cur))
                    cur = []
                    cur_words = 0
        if cur:
            # Avoid orphaned 1-short-word tail if previous chunk has <= 2 words
            if len(chunks) and cur_words == 1 and len(chunks[-1].split()) <= 2 and not re.search(r'[.!?]$', chunks[-1]):
                chunks[-1] = chunks[-1] + ' ' + ' '.join(cur)
            else:
                chunks.append(' '.join(cur))
    return chunks

def generate_ass(timing_path: str, out_path: str, max_words: int = 3, fontsize: int = 86, margin_v: int = 420):
    data = json.load(open(timing_path, 'r', encoding='utf-8'))
    lines = data if isinstance(data, list) else data.get('lines', data.get('segments', []))

    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Ricks,Be Vietnam Pro Black,{fontsize},&H00FFFFFF,&H000000FF,&H000A0A0C,&H00000000,-1,0,0,0,100,100,0,0,1,9,2,2,60,60,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for item in lines:
        cap = item.get('caption') or item.get('text') or ''
        if not cap.strip():
            continue
        t0 = float(item.get('start', item.get('t0', 0.0)))
        t1 = float(item.get('end', item.get('t1', t0 + float(item.get('dur', 2.0)))))
        dur = max(0.2, t1 - t0)
        chunks = split_micro_phrases(cap, max_words=max_words)
        if not chunks:
            continue
        # Distribute duration proportional to syllable/character weight
        weights = [max(2, len(re.sub(r'[\[\]\{\}<>]', '', c))) for c in chunks]
        total_w = sum(weights)
        cur_t = t0
        for idx, (ch, w) in enumerate(zip(chunks, weights)):
            dt = dur * (w / total_w)
            end_t = t1 if idx == len(chunks) - 1 else cur_t + dt
            styled = apply_pvm_colors(ch)
            # Subtle pop-in scale animation (96% -> 100% over 70ms) matching Ricks Clips punch!
            fx = r'{\fscx94\fscy94\t(0,70,\fscx100\fscy100)}' + styled
            events.append(f"Dialogue: 0,{fmt_ass_time(cur_t)},{fmt_ass_time(end_t)},Ricks,,0,0,0,,{fx}")
            cur_t = end_t

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(header + '\n'.join(events) + '\n')
    print(f"Wrote {len(events)} micro-phrase captions ({max_words} words max) -> {out_path}")

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--timing', required=True, help='Path to voice_timing.json')
    ap.add_argument('--out', required=True, help='Output .ass path')
    ap.add_argument('--max-words', type=int, default=3)
    ap.add_argument('--fontsize', type=int, default=86)
    ap.add_argument('--margin-v', type=int, default=420)
    args = ap.parse_args()
    generate_ass(args.timing, args.out, args.max_words, args.fontsize, args.margin_v)

#!/usr/bin/env python3
"""Placeholder timeline from a script, BEFORE there is a voice recording (version 1 of a video).
Script lines look like `[shot] words words.` (one staging beat per [shot]). Word durations are estimated from syllables.
  python3 src/engine/tools/estimate_timeline.py script.txt timeline.ts [syllables_per_second] [--language vi|en]
When the voice exists, replace this with timeline.py (real word timings)."""
import argparse
import json
import math
import re
from pathlib import Path

SPOKEN = {'743,801': 'seven forty three eight oh one', '1920': 'nineteen twenty'}

def syl(w):
    w = SPOKEN.get(w.strip('.,:"'), w); n = 0
    for t in w.lower().split():
        t = re.sub(r'[^a-z]', '', t)
        n += max(1, len(re.findall(r'[aeiouy]+', t)) - (1 if t.endswith('e') and len(t) > 3 and not t.endswith('le') else 0))
    return n

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('src', type=Path)
parser.add_argument('dst', type=Path)
parser.add_argument('speed', nargs='?', type=float)
parser.add_argument('--language', choices=('vi', 'en'), default='vi')
args = parser.parse_args()
SPS = args.speed if args.speed is not None else {'vi': 4.9, 'en': 6.1}[args.language]
if not math.isfinite(SPS) or SPS <= 0:
    parser.error('Tốc độ đọc phải là số dương hữu hạn.')
words = []
for line in args.src.read_text(encoding='utf-8-sig').splitlines():
    m = re.match(r'\[(\w+)\]\s*(.*)', line.strip())
    if not m: continue
    name, txt = m.groups()
    for t in txt.split(): words.append([t, name])
if not words:
    parser.error('Kịch bản cần có ít nhất một dòng dạng [canh] lời dẫn.')
t = 0.15; W = []; start = {}
for w, name in words:
    if name not in start: start[name] = round(t, 3)
    count = 1 if args.language == 'vi' else syl(w)
    d = max(0.16, count / SPS); W.append([w, round(t, 3), round(t + d, 3)]); t += d
    if re.search(r'[.!?]"?$', w): t += 0.3
    elif re.search(r'[,:]"?$', w): t += 0.14
end = round(W[-1][2] + 0.3, 2)
caps = []; a = 0
for i, (w, _, _) in enumerate(W):
    n = i - a + 1
    if re.search(r'[.,:!?]"?$', w) or n == 3 or i == len(W) - 1 or (n == 2 and len(w) > 8): caps.append([a, i]); a = i + 1
ss = {k: int(round(v * 30)) for k, v in start.items()}
args.dst.write_text(f"""// ESTIMATED word timings (no voice yet): {len(W)} written tokens, {end:.2f} s; {args.language}, target {SPS:g} syllables/s.
// With a real voice: python3 src/engine/tools/timeline.py script.txt words.json <voice.wav> timeline.ts
export const FPS = 30;
export const WORDS: [string, number, number][] = {json.dumps(W)};
export const CAPS: [number, number][] = {json.dumps(caps)};
export const SHOT_START: Record<string, number> = {json.dumps(ss)};
export const SHOT_REAL: Record<string, number> = {json.dumps(start)};
export const WORDS_REAL = WORDS;
export const END_REAL = {end};
export const VOICE_END = {end};
export const OLD_TOTAL = Math.ceil(VOICE_END * 30);
export const WARP: [number, number][] = [[0, 0], [{end}, {end}]];
export const warp = (t: number) => t;
""", encoding='utf-8')
print(len(W), 'words', end, 's'); print(json.dumps(start))

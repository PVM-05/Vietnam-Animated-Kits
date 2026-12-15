"""Mux rendered Blender 5.3 EEVEE frame sequence (E:\\remotion-tmp\\blender_short_v1_frames\\f_0000.jpg..)
with crisp Vietnamese 1-2 word Ricks-Clips ASS captions + synced voice.wav & bed.wav (-14 LUFS)
into e:\\Animation\\animated-shorts-kit\\code\\out\\ricks_blender_fake_tree_v1.mp4.
"""
import json
import os
import re
import subprocess

TIMELINE_TS = r"e:\Animation\animated-shorts-kit\code\src\videos\07_fake_tree_benchmark\timeline.ts"
VOICE_WAV = r"e:\Animation\animated-shorts-kit\code\public\s06_fake_tree\voice.wav"
BED_WAV = r"e:\Animation\animated-shorts-kit\code\public\s06_fake_tree\bed.wav"
FRAMES_DIR = r"E:\remotion-tmp\blender_short_v1_frames"
ASS_OUT = r"E:\remotion-tmp\ricks_blender_fake_tree_v1.ass"
MP4_OUT = r"e:\Animation\animated-shorts-kit\code\out\ricks_blender_fake_tree_v1.mp4"

def fmt_ass(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def build_ass():
    txt = open(TIMELINE_TS, "r", encoding="utf-8").read()
    wm = re.search(r"export const WORDS:.*?=\s*(\[.*?\]);", txt)
    cm = re.search(r"export const CAPS:.*?=\s*(\[.*?\]);", txt)
    words = json.loads(wm.group(1))
    caps = json.loads(cm.group(1))

    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Ricks,Arial Black,84,&H00FFFFFF,&H000000FF,&H000C0A0B,&H80000000,-1,0,0,0,100,100,0,0,1,7,2,2,40,40,520,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    for i0, i1 in caps:
        chunk = " ".join(words[k][0] for k in range(i0, i1 + 1))
        t0 = words[i0][1]
        t1 = words[i1][2]
        if t1 <= t0:
            t1 = t0 + 0.12
        lines.append(f"Dialogue: 0,{fmt_ass(t0)},{fmt_ass(t1)},Ricks,,0,0,0,,{chunk}\n")

    os.makedirs(os.path.dirname(ASS_OUT), exist_ok=True)
    open(ASS_OUT, "w", encoding="utf-8").write("".join(lines))
    print("ASS_OK:", ASS_OUT, "chunks:", len(caps))

def mux():
    build_ass()
    ass_esc = ASS_OUT.replace("\\", "/").replace(":", "\\:")
    cmd = [
        "ffmpeg", "-y",
        "-framerate", "30",
        "-start_number", "0",
        "-i", os.path.join(FRAMES_DIR, "f_%04d.jpg"),
        "-i", VOICE_WAV,
        "-i", BED_WAV,
        "-filter_complex",
        f"[0:v]ass='{ass_esc}'[v];"
        f"[1:a]volume=1.0[va];"
        f"[2:a]volume=-15dB[ba];"
        f"[va][ba]amix=inputs=2:duration=first:dropout_transition=2,loudnorm=I=-14:TP=-1.5:LRA=3[a]",
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-shortest", MP4_OUT,
    ]
    subprocess.run(cmd, check=True)
    print("MUX_MP4_OK:", MP4_OUT)

if __name__ == "__main__":
    mux()

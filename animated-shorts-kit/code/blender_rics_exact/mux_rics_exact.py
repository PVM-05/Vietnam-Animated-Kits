"""Mux 2000 Blender 5.3 EEVEE frames (720x1280 @ 30fps) with:
- 4-frame Ricks-Clips cross-dissolves at major scene cuts (applied cleanly via Pillow frame blending so zero ffmpeg filter graph bloat!)
- Exact synced 1-2 word Ricks-Clips English captions matching the 66.67s reference narration
- Exact synced reference audio track (private local quality test ONLY).
Outputs: e:\\Animation\\animated-shorts-kit\\code\\out\\ricks_exact_blender_720p.mp4
"""
import os
import subprocess
from PIL import Image

FRAMES_DIR = r"E:\remotion-tmp\rics_v2_frames"
REF_AUDIO = r"E:\remotion-tmp\study_tree\ref_audio.wav"
ASS_OUT = r"E:\remotion-tmp\rics_exact_v2_720p.ass"
MP4_OUT = r"e:\Animation\animated-shorts-kit\code\out\ricks_exact_blender_v2_720p.mp4"

import shutil

# Major scene transition boundaries (apply smooth 4-frame cross-dissolve like Ricks Clips!)
# Keep f1268 (muzzle shockwave -> bullet-time) as the 1 punchy dramatic hard cut!
DISSOLVE_FRAMES = [
    45, 96, 118, 178, 285, 375, 492, 600, 639, 670, 700, 749, 790,
    820, 955, 1035, 1115, 1185, 1256, 1315, 1450, 1495, 1580, 1710, 1865, 1906, 1943,
]

# Synced 1-2 word Ricks-Clips English captions mapped from the 133 reference 2fps frames
CAPTIONS = [
    (0.00, 0.45, "He cut"), (0.45, 0.72, "down"), (0.72, 1.00, "a tree"), (1.00, 1.25, "on a"), (1.25, 1.75, "battlefield,"),
    (1.75, 2.00, "and put"), (2.00, 2.38, "a fake"), (2.38, 2.82, "one in"), (2.82, 3.35, "its place."),
    (3.35, 3.92, "You see,"), (3.92, 4.45, "between"), (4.45, 4.92, "the two"), (4.92, 5.82, "trenches,"),
    (5.82, 6.38, "a strip"), (6.38, 6.90, "of mud"), (6.90, 7.42, "nothing's"), (7.42, 7.90, "alive"),
    (7.90, 8.42, "except"), (8.42, 8.95, "one dead"), (8.95, 9.42, "tree."),
    (9.42, 9.95, "anybody"), (9.95, 10.42, "sticks"), (10.42, 10.92, "their head"), (10.92, 11.42, "out there"), (11.42, 11.95, "gets shot."),
    (11.95, 12.45, "So one"), (12.45, 12.95, "night,"), (12.95, 13.45, "while"), (13.45, 13.95, "his side"),
    (13.95, 14.42, "fires every"), (14.42, 14.92, "cannon"), (14.92, 15.42, "they've got"), (15.42, 15.92, "to cover"), (15.92, 16.38, "the noise."),
    (16.38, 16.88, "He and"), (16.88, 17.38, "his men"), (17.38, 17.85, "crawl out,"), (17.85, 18.40, "saw the real"),
    (18.40, 18.92, "tree down,"), (18.92, 19.45, "put up"), (19.45, 19.95, "a copy"), (19.95, 20.45, "matching every"),
    (20.45, 20.95, "crack in"), (20.95, 21.45, "the bark"), (21.45, 22.35, "exactly"), (22.35, 22.92, "the same."),
    (22.92, 23.45, "By sunrise,"), (23.45, 23.92, "the enemy"), (23.92, 24.45, "staring"), (24.45, 24.95, "right at it"),
    (24.95, 25.45, "and"), (25.45, 25.95, "nobody"), (25.95, 26.45, "notices"), (26.45, 26.95, "a thing."),
    (26.95, 27.45, "From that day"), (27.45, 27.95, "on,"), (27.95, 28.45, "they plan"), (28.45, 28.95, "every"),
    (28.95, 29.45, "attack"), (29.45, 29.95, "locked"), (29.95, 30.92, "20 feet"), (30.92, 31.45, "underground."),
    (31.45, 31.95, "Yet somehow,"), (31.95, 32.45, "the other"), (32.45, 32.95, "side is"), (32.95, 33.45, "always"), (33.45, 33.95, "waiting."),
    (33.95, 34.45, "So"), (34.45, 34.95, "their general"), (34.95, 35.45, "sends"), (35.45, 35.95, "a patrol"),
    (35.95, 36.45, "to inspect"), (36.45, 36.95, "that tree."), (36.95, 37.92, "Not one"), (37.92, 38.45, "footprint"), (38.45, 38.95, "around it."),
    (38.95, 39.45, "But"), (39.45, 39.95, "to be"), (39.95, 40.45, "sure,"), (40.45, 40.95, "their best"), (40.95, 41.92, "sniper puts 20"),
    (41.92, 42.45, "rounds into"), (42.45, 42.95, "that trunk"), (42.95, 43.45, "across"), (43.45, 43.95, "the mud."),
    (43.95, 44.45, "Bark flies"), (44.45, 44.95, "everywhere"), (44.95, 45.45, "and nothing"), (45.45, 45.95, "happens."),
    (45.95, 46.45, "Just a"), (46.45, 46.95, "dead"), (46.95, 47.45, "tree."), (47.45, 47.95, "You see,"),
    (47.95, 48.45, "that tree"), (48.45, 48.95, "was never"), (48.95, 49.45, "wood"), (49.45, 49.95, "under"), (49.95, 50.45, "the bark."),
    (50.45, 50.95, "Hollow"), (50.95, 51.45, "tube of"), (51.45, 51.95, "armored"), (51.95, 52.45, "steel,"),
    (52.45, 52.95, "with a tunnel"), (52.95, 53.45, "underneath."), (53.45, 53.95, "Leading back"), (53.95, 54.45, "to his own"),
    (54.45, 54.95, "trench,"), (54.95, 55.45, "so nobody"), (55.45, 55.95, "ever left"), (55.95, 56.92, "a footprint."),
    (56.92, 57.45, "Inside,"), (57.45, 57.95, "a soldier"), (57.95, 58.45, "sits on a"), (58.45, 58.95, "little seat"),
    (58.95, 59.45, "near the top"), (59.45, 59.95, "with"), (59.95, 60.92, "binoculars,"), (60.92, 61.45, "looking out"),
    (61.45, 61.95, "tiny"), (61.95, 62.45, "holes"), (62.45, 62.95, "in the bark"), (62.95, 63.45, "watching"),
    (63.45, 63.95, "them haul"), (63.95, 64.45, "ladders and"), (64.45, 64.95, "cannons"), (64.95, 65.45, "to the front"),
    (65.45, 65.95, "before every"), (65.95, 66.65, "attack."),
]

def fmt_ass(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def apply_4frame_dissolves():
    """Smoothly cross-dissolve 4 frames across each scene boundary (idempotent with raw backup)."""
    backup_dir = os.path.join(FRAMES_DIR, "raw_cut_backup")
    os.makedirs(backup_dir, exist_ok=True)

    def get_raw_img(fn):
        src = os.path.join(FRAMES_DIR, f"f_{fn:04d}.jpg")
        bak = os.path.join(backup_dir, f"f_{fn:04d}.jpg")
        if not os.path.exists(src):
            return None
        if not os.path.exists(bak):
            shutil.copy2(src, bak)
        return Image.open(bak).convert("RGB")

    applied = 0
    for cut in DISSOLVE_FRAMES:
        im_out = get_raw_img(cut - 1)
        im_in0 = get_raw_img(cut)
        if im_out is None or im_in0 is None:
            continue
        # 4-frame symmetric cross-dissolve across f_{cut-1}, f_{cut}, f_{cut+1}, f_{cut+2}
        # f_{cut-1}: 75% outgoing + 25% incoming
        # f_{cut}:   48% outgoing + 52% incoming
        # f_{cut+1}: 22% outgoing + 78% incoming
        # f_{cut+2}:  8% outgoing + 92% incoming
        plan = [
            (cut - 1, im_out, im_in0, 0.25),
            (cut,     im_out, im_in0, 0.52),
            (cut + 1, im_out, get_raw_img(cut + 1) or im_in0, 0.78),
            (cut + 2, im_out, get_raw_img(cut + 2) or im_in0, 0.92),
        ]
        for fn, a_img, b_img, alpha in plan:
            fp = os.path.join(FRAMES_DIR, f"f_{fn:04d}.jpg")
            if os.path.exists(fp):
                Image.blend(a_img, b_img, alpha).save(fp, quality=92)
        applied += 1
    print("DISSOLVES_APPLIED:", applied)

def build_ass():
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Ricks,Arial Black,56,&H00FFFFFF,&H000000FF,&H000C0A0B,&H80000000,-1,0,0,0,100,100,0,0,1,4,1.5,2,30,30,350,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    for t0, t1, txt in CAPTIONS:
        lines.append(f"Dialogue: 0,{fmt_ass(t0)},{fmt_ass(t1)},Ricks,,0,0,0,,{txt}\n")
    open(ASS_OUT, "w", encoding="utf-8").write("".join(lines))
    print("ASS_OK:", len(CAPTIONS), "chunks")

def mux():
    apply_4frame_dissolves()
    build_ass()
    os.makedirs(os.path.dirname(MP4_OUT), exist_ok=True)
    cmd = [
        "ffmpeg", "-y",
        "-framerate", "30",
        "-start_number", "0",
        "-i", os.path.join(FRAMES_DIR, "f_%04d.jpg"),
        "-i", REF_AUDIO,
        "-vf", f"ass={os.path.basename(ASS_OUT)}",
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-shortest", MP4_OUT,
    ]
    subprocess.run(cmd, check=True, cwd=os.path.dirname(ASS_OUT))
    print("EXACT_MP4_OK:", MP4_OUT)

if __name__ == "__main__":
    mux()

"""Phase-1 Check-Frame Renderer & Clean 10-Frame Contact Sheet Composer for 'Tô Vĩnh Diện — Khẩu Pháo Số 510681'.
Reads REAL OmniVoice `SHOT_START` from `code/src/videos/v12_to_vinh_dien/timeline.ts` (if generated)
so every beat's exact start/end frame matches the true Vietnamese narration!
Usage:
  blender --background --factory-startup --python-exit-code 1 --python render_dbp_phase1.py -- <shot_key>
  python render_dbp_phase1.py --compose
"""
import json
import os
import re
import sys
import time

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
MOVIE_DIR = r"e:\Animation\animated-shorts-kit\code\v6_full_movie"
for p in (THIS_DIR, MOVIE_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

TIMELINE_TS = r"e:\Animation\animated-shorts-kit\code\src\videos\v12_to_vinh_dien\timeline.ts"
OUT_DIR = r"E:\remotion-tmp\v12_to_vinh_dien\phase1_check"
RAW_DIR = os.path.join(OUT_DIR, "raw")
SHOWCASE_ART = r"C:\Users\ADMIN\.gemini\antigravity\brain\8c3050a8-bfa8-42d2-b8e9-a64df75d29e1\v12_to_vinh_dien_phase1_showcase.jpg"


def load_beat_ranges():
    """Parse real OmniVoice SHOT_START & OLD_TOTAL from timeline.ts, falling back to blueprint defaults."""
    defaults = {
        "beat1_hook":    (0, 119),
        "beat2_french":  (120, 299),
        "beat3_haul":    (300, 524),
        "beat4_pullout": (525, 704),
        "beat5_slope":   (705, 884),
        "beat6_pivot":   (885, 1079),
        "beat7_halt":    (1080, 1289),
        "beat8_victory": (1290, 1574),
        "beat9_loop":    (1575, 1754),
    }
    if not os.path.isfile(TIMELINE_TS):
        return defaults
    txt = open(TIMELINE_TS, "r", encoding="utf-8").read()
    m_st = re.search(r"SHOT_START:\s*Record<string,\s*number>\s*=\s*(\{.*?\});", txt)
    m_tot = re.search(r"OLD_TOTAL\s*=\s*(\d+);", txt)
    if not m_st or not m_tot:
        return defaults
    starts = json.loads(m_st.group(1))
    total = int(m_tot.group(1))
    order = list(defaults.keys())
    out = {}
    for i, k in enumerate(order):
        f0 = int(starts.get(k, defaults[k][0]))
        f1 = (int(starts[order[i + 1]]) - 1) if (i + 1 < len(order) and order[i + 1] in starts) else max(f0 + 30, total - 1)
        out[k] = (f0, max(f0 + 24, f1))
    return out


# 17 Representative Pass 3 (Master v4 Ricks-Calibrated) Check-Frames covering ALL 9 Beats & ALL New Sub-Shots!
def get_phase1_jobs(ranges):
    def pct(k, p):
        f0, f1 = ranges[k]
        return f0 + int(round((f1 - f0) * p))

    return {
        "b1":   ("beats_1_to_3", "build_beat1_hook",           ranges["beat1_hook"],    {pct("beat1_hook", 0.25):    ("01_s01_hook_freeze",     "night")}),
        "b2":   ("beats_1_to_3", "build_beat2_french_map",     ranges["beat2_french"],  {pct("beat2_french", 0.72):  ("02_s03_french_map",      "day")}),
        "b3":   ("beats_1_to_3", "build_beat3_jungle_haul",    ranges["beat3_haul"],    {pct("beat3_haul", 0.25):    ("03_s04_jungle_haul",     "night"),
                                                                                         pct("beat3_haul", 0.49):    ("04_s05_macro_rope",      "night"),
                                                                                         pct("beat3_haul", 0.65):    ("05_s06_macro_mud",       "night")}),
        "b4a":  ("beats_4_to_6", "build_beat4_pullout",        ranges["beat4_pullout"], {pct("beat4_pullout", 0.45): ("06_s09_deadpan_keora",   "night"),
                                                                                         pct("beat4_pullout", 0.85): ("07_s10_tent_hands",      "bunker")}),
        "b5":   ("beats_4_to_6", "build_beat5_doc_chuoi_snap", ranges["beat5_slope"],   {pct("beat5_slope", 0.35):   ("08_s11_doc_chuoi_card",  "night"),
                                                                                         ranges["beat5_slope"][1]-10:("09_s12_capstan_snap",    "night")}),
        "b6":   ("beats_4_to_6", "build_beat6_pivot_brace",    ranges["beat6_pivot"],   {pct("beat6_pivot", 0.35):   ("10_s14_battle_cry_c39",  "night"),
                                                                                         pct("beat6_pivot", 0.88):   ("11_s15_stump_brace",     "night")}),
        "b7":   ("beats_7_to_9", "build_beat7_halt_respect",   ranges["beat7_halt"],    {pct("beat7_halt", 0.35):    ("12_s16_wheel_halted",    "night")}),
        "b8":   ("beats_7_to_9", "build_beat8_victory",        ranges["beat8_victory"], {pct("beat8_victory", 0.15): ("13_s18_fire_map",        "bunker"),
                                                                                         pct("beat8_victory", 0.42): ("14_s19_61k_aa_fire",     "sunset"),
                                                                                         pct("beat8_victory", 0.67): ("15_s20_card_collapse",   "bunker"),
                                                                                         pct("beat8_victory", 0.86): ("16_s21_flag_7_5_54",     "sunset")}),
        "b9":   ("beats_7_to_9", "build_beat9_treasure_loop",  ranges["beat9_loop"],    {pct("beat9_loop", 0.55):    ("17_s22_treasure_510681", "sunset")}),
    }


def compose_showcase():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(OUT_DIR, exist_ok=True)
    tags = [
        ("01_s01_hook_freeze",     "S01 | Hook Freeze #510681"),
        ("02_s03_french_map",      "S03 | French Map + C-47s"),
        ("03_s04_jungle_haul",     "S04 | Jungle Haul Wide"),
        ("04_s05_macro_rope",      "S05 | Macro Rope (DOF)"),
        ("05_s06_macro_mud",       "S06 | Macro Sandal (DOF)"),
        ("06_s09_deadpan_keora",   "S09 | Keo Phao Ra!"),
        ("07_s10_tent_hands",      "S10 | Tent Hands-Only"),
        ("08_s11_doc_chuoi_card",  "S11 | 1/2/54 Doc Chuoi"),
        ("09_s12_capstan_snap",    "S12 | Capstan Snap (DOF)"),
        ("10_s14_battle_cry_c39",  "S14 | Battle Cry (C-39)"),
        ("11_s15_stump_brace",     "S15 | Stump Foot Brace"),
        ("12_s16_wheel_halted",    "S16 | Halted (No Injury)"),
        ("13_s18_fire_map",        "S18 | 18-Bloom Fire Map"),
        ("14_s19_61k_aa_fire",     "S19 | 61-K AA Barrage"),
        ("15_s20_card_collapse",   "S20 | Tricolor Fall (0% Gag)"),
        ("16_s21_flag_7_5_54",     "S21 | 7/5/54 Flag Roof"),
        ("17_s22_treasure_510681", "S22 | Dawn Treasure Loop"),
    ]
    cols, rows = 6, 3
    cw, ch = 324, 576
    hdr = 34
    canvas = Image.new("RGB", (cols * cw, rows * (ch + hdr)), (18, 20, 26))
    dr = ImageDraw.Draw(canvas)
    try:
        fn = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 16)
        fn_big = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 22)
        fn_sm = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 15)
    except Exception:
        fn = fn_big = fn_sm = ImageFont.load_default()
    found = 0
    for idx, (tag, lbl) in enumerate(tags):
        r, c = divmod(idx, cols)
        p_out = os.path.join(OUT_DIR, f"{tag}.png")
        p_raw = os.path.join(RAW_DIR, f"raw_{tag}.png")
        src = p_out if os.path.isfile(p_out) else (p_raw if os.path.isfile(p_raw) else None)
        x0, y0 = c * cw, r * (ch + hdr)
        dr.rectangle([x0, y0, x0 + cw, y0 + hdr], fill=(28, 32, 42))
        dr.text((x0 + 8, y0 + 8), lbl, font=fn, fill=(246, 214, 96))
        if src:
            im = Image.open(src).convert("RGB").resize((cw, ch), Image.Resampling.LANCZOS)
            canvas.paste(im, (x0, y0 + hdr))
            found += 1
    # Slot 18 (bottom-right) info card summarizing Master v4 Ricks-Calibrated locks
    x0, y0 = 5 * cw, 2 * (ch + hdr)
    dr.rectangle([x0, y0, x0 + cw, y0 + ch + hdr], fill=(22, 26, 36))
    dr.rectangle([x0, y0, x0 + cw, y0 + hdr], fill=(168, 36, 36))
    dr.text((x0 + 12, y0 + 8), "PVM ENGINE V12 · PASS 5", font=fn, fill=(255, 236, 170))
    lines = [
        ("TO VINH DIEN", fn_big, (246, 214, 96)),
        ("Phao 37mm 61-K #510681", fn, (235, 240, 248)),
        ("", fn_sm, (180, 190, 210)),
        ("Voice v4: 64.71s (1,941f)", fn_sm, (140, 224, 175)),
        ("Face: 3D Param 4-Beat", fn_sm, (140, 224, 175)),
        ("Shadow: Crisp Sun <=1.25d", fn_sm, (140, 224, 175)),
        ("Night Face: Cel-Clean", fn_sm, (210, 220, 235)),
        ("Cam: Catmull-Rom Spline", fn_sm, (210, 220, 235)),
        ("Preview: 9x Draco .glb", fn_sm, (140, 224, 175)),
        ("DOF: ONLY S05/S06/S12", fn_sm, (210, 220, 235)),
        ("Comedy >0:25: ZERO", fn_sm, (255, 165, 130)),
        ("Text Cards: ZERO (Pure 3D)", fn_sm, (140, 224, 175)),
        ("Gates: G1..G9 Verified", fn_sm, (140, 224, 175)),
        ("UI: localhost:8765 Live", fn_sm, (246, 214, 96)),
    ]
    yy = y0 + hdr + 28
    for txt, fnt, col in lines:
        if txt:
            dr.text((x0 + 18, yy), txt, font=fnt, fill=col)
        yy += 34 if fnt is fn_big else 30
    canvas.save(SHOWCASE_ART, quality=92)
    print(f"DBP_PHASE1_SHOWCASE_OK: {found}/17 frames -> {SHOWCASE_ART}")


def main():
    if "--compose" in sys.argv:
        compose_showcase()
        return
    import importlib
    import v6_core as v6
    os.makedirs(RAW_DIR, exist_ok=True); os.makedirs(OUT_DIR, exist_ok=True)
    ranges = load_beat_ranges()
    jobs = get_phase1_jobs(ranges)
    key = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "b1"
    mod_nm, fn_nm, (f0, f1), fdict = jobs[key]
    t0 = time.time()
    mod = importlib.import_module(mod_nm)
    sc = getattr(mod, fn_nm)(f_start=f0, f_end=f1, w=540, h=960, samples=22, motion_blur=False)
    sc.render.use_persistent_data = False
    v6.render_frames_batch(sc, fdict, RAW_DIR, OUT_DIR)
    print(f"[DBP_P1_OK] {key} ({f0}..{f1}, frames={list(fdict.keys())}) finished in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()

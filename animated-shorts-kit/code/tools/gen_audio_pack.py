"""
Generates 100% copyright-free studio BGM beds (5 storytelling moods) & 7 crisp SFX
into code/public/bgm/ and code/public/sfx/.
M1 fix: Equal-power circular overlapping chord crossfades (ZERO >3 dB dips every 4s) + gentle stereo width.
"""
import os
import numpy as np
import soundfile as sf

SR = 48000
BASE = os.environ.get(
    "PVM_PUBLIC_DIR",
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "public")),
)
BGM_DIR = os.path.join(BASE, "bgm")
SFX_DIR = os.path.join(BASE, "sfx")
os.makedirs(BGM_DIR, exist_ok=True)
os.makedirs(SFX_DIR, exist_ok=True)


def save_stereo(path, sig):
    arr = np.asarray(sig, dtype=np.float32)
    if arr.ndim == 1:
        arr = np.stack([arr, arr], axis=-1)
    peak = float(np.max(np.abs(arr))) + 1e-9
    if peak > 0.88:
        arr = arr * (0.88 / peak)
    sf.write(path, arr, SR, subtype="PCM_16")


def synth_pad_loop(chords, dur_per_chord=4.0, bpm=90, pulse=True, bright=0.4, sub=0.35):
    """
    Seamless stereo pad loop with equal-power circular overlapping crossfades (M1).
    Each chord extends by `xf_sec` beyond its slot and crossfades with sin/cos into the next chord
    (wrapping modulo `n` at the loop boundary so there is NEVER a dip at 0s, 4s, 8s, 12s, or 16s).
    """
    total_dur = len(chords) * dur_per_chord
    n = int(round(total_dur * SR))
    xf_sec = 0.85
    xf_n = int(round(xf_sec * SR))
    slot_n = int(round(dur_per_chord * SR))
    ext_n = slot_n + xf_n

    out_l = np.zeros(n, dtype=np.float64)
    out_r = np.zeros(n, dtype=np.float64)

    # Equal-power fade-in (sin) and fade-out (cos) over xf_n samples
    fade_in = np.sin(0.5 * np.pi * np.linspace(0.0, 1.0, xf_n, endpoint=False))
    fade_out = np.cos(0.5 * np.pi * np.linspace(0.0, 1.0, xf_n, endpoint=False))
    env = np.ones(ext_n, dtype=np.float64)
    env[:xf_n] = fade_in
    env[-xf_n:] = fade_out

    lt = np.linspace(0.0, ext_n / SR, ext_n, endpoint=False)
    for ci, freqs in enumerate(chords):
        s = ci * slot_n
        sig_l = np.zeros(ext_n, dtype=np.float64)
        sig_r = np.zeros(ext_n, dtype=np.float64)
        for fi, f in enumerate(freqs):
            # Subtle stereo detune & phase spread for warm non-mono width
            detune = 1.0022 if (fi % 2 == 0) else 0.9978
            sig_l += 0.22 * np.sin(2 * np.pi * f * lt)
            sig_r += 0.22 * np.sin(2 * np.pi * (f * detune) * lt + 0.35)
            sig_l += (0.08 * bright) * np.sin(2 * np.pi * f * 2 * lt + 0.4)
            sig_r += (0.08 * bright) * np.sin(2 * np.pi * (f * 2 * detune) * lt + 0.9)
            sig_l += (0.04 * bright) * np.sin(2 * np.pi * (f * 1.003) * lt)
            sig_r += (0.04 * bright) * np.sin(2 * np.pi * (f * 0.997) * lt + 0.5)
        # Warm centered bass root
        bass = sub * np.sin(2 * np.pi * (freqs[0] * 0.5) * lt)
        sig_l = (sig_l + bass) * env
        sig_r = (sig_r + bass) * env

        # Circular wrap-around addition so loop boundary (t=0 / t=total_dur) is 100% seamless
        idx = (s + np.arange(ext_n)) % n
        out_l[idx] += sig_l
        out_r[idx] += sig_r

    # Subtle musical pulse / soft pluck for forward storytelling momentum
    if pulse:
        beat = 60.0 / bpm
        for b in range(int(total_dur / beat)):
            bs = int(b * beat * SR)
            blen = min(int(0.35 * SR), n - bs)
            bt = np.linspace(0, blen / SR, blen, endpoint=False)
            ci = min(int((b * beat) / dur_per_chord), len(chords) - 1)
            note = chords[ci][b % len(chords[ci])] * 2.0
            pluck = 0.12 * np.sin(2 * np.pi * note * bt) * np.exp(-bt * 9.0)
            pan_l = 0.85 if (b % 2 == 0) else 1.15
            pan_r = 1.15 if (b % 2 == 0) else 0.85
            out_l[bs:bs + blen] += pluck * pan_l
            out_r[bs:bs + blen] += pluck * pan_r

    return np.stack([out_l, out_r], axis=-1)


# 1. Generate 5 Mood BGM Beds (16s seamless loops)
# Epic History (D minor -> Bb -> F -> C, noble & inspiring)
save_stereo(
    os.path.join(BGM_DIR, "epic_history.wav"),
    synth_pad_loop([[146.8, 220.0, 293.7, 349.2], [116.5, 174.6, 233.1, 293.7], [174.6, 220.0, 261.6, 349.2], [130.8, 196.0, 261.6, 329.6]], 4.0, bpm=96, pulse=True, bright=0.55, sub=0.4),
)
# Mystery Dark (C minor / diminished eerie sustained drone)
save_stereo(
    os.path.join(BGM_DIR, "mystery_dark.wav"),
    synth_pad_loop([[130.8, 155.6, 196.0, 246.9], [123.5, 155.6, 185.0, 246.9], [116.5, 146.8, 174.6, 233.1], [130.8, 155.6, 196.0, 233.1]], 4.0, bpm=72, pulse=False, bright=0.25, sub=0.45),
)
# Warm Life / School / Office (C major -> G -> Am -> F, light cheerful pluck)
save_stereo(
    os.path.join(BGM_DIR, "warm_life.wav"),
    synth_pad_loop([[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]], 4.0, bpm=108, pulse=True, bright=0.65, sub=0.25),
)
# Deep Psychology / Emotional (A minor -> Fmaj7 -> C -> G, reflective & warm)
save_stereo(
    os.path.join(BGM_DIR, "deep_psych.wav"),
    synth_pad_loop([[220.0, 261.6, 329.6], [174.6, 220.0, 261.6, 329.6], [130.8, 196.0, 261.6, 329.6], [196.0, 246.9, 293.7, 392.0]], 4.0, bpm=82, pulse=True, bright=0.35, sub=0.32),
)
# Tense Survival / "What If..." (E minor driving pulse)
save_stereo(
    os.path.join(BGM_DIR, "tense_survival.wav"),
    synth_pad_loop([[164.8, 196.0, 246.9], [146.8, 196.0, 246.9], [130.8, 164.8, 196.0], [123.5, 164.8, 246.9]], 4.0, bpm=118, pulse=True, bright=0.5, sub=0.48),
)

# 2. Generate 7 Crisp Studio SFX
rng = np.random.default_rng(42)

# whoosh.wav (0.35s smooth filtered air sweep)
t = np.linspace(0, 0.35, int(0.35 * SR), endpoint=False)
noise = rng.normal(0, 1, len(t))
env = np.sin(np.pi * t / 0.35) ** 1.8
# simple lowpass moving average for airy whoosh
whoosh = np.convolve(noise * env, np.ones(18) / 18, mode="same") + 0.15 * np.sin(2 * np.pi * (180 + 420 * t) * t) * env
save_stereo(os.path.join(SFX_DIR, "whoosh.wav"), whoosh)

# pop.wav (0.12s cartoon bubble/emote pop)
t = np.linspace(0, 0.12, int(0.12 * SR), endpoint=False)
freq = 280 * np.exp(t * 14)
pop = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 32)
save_stereo(os.path.join(SFX_DIR, "pop.wav"), pop)

# ding.wav (0.6s bright idea lightbulb chime)
t = np.linspace(0, 0.6, int(0.6 * SR), endpoint=False)
ding = (0.6 * np.sin(2 * np.pi * 1318.5 * t) + 0.35 * np.sin(2 * np.pi * 2637.0 * t) + 0.15 * np.sin(2 * np.pi * 3951.1 * t)) * np.exp(-t * 6.5)
save_stereo(os.path.join(SFX_DIR, "ding.wav"), ding)

# boom.wav (0.7s cinematic impact sub drop)
t = np.linspace(0, 0.7, int(0.7 * SR), endpoint=False)
bf = 110 * np.exp(-t * 4.5) + 36
boom = np.sin(2 * np.pi * np.cumsum(bf) / SR) * np.exp(-t * 4.2) + 0.2 * rng.normal(0, 1, len(t)) * np.exp(-t * 18)
save_stereo(os.path.join(SFX_DIR, "boom.wav"), boom)

# shock.wav (0.45s dramatic dissonant sting)
t = np.linspace(0, 0.45, int(0.45 * SR), endpoint=False)
shock = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 466.2 * t) + 0.7 * np.sin(2 * np.pi * 880 * t)) * np.exp(-t * 6.0)
save_stereo(os.path.join(SFX_DIR, "shock.wav"), shock)

# bell.wav (0.8s Vietnamese school/door bell)
t = np.linspace(0, 0.8, int(0.8 * SR), endpoint=False)
bell = (0.5 * np.sin(2 * np.pi * 880 * t) + 0.3 * np.sin(2 * np.pi * 1760 * t) + 0.2 * np.sin(2 * np.pi * 2420 * t)) * np.exp(-t * 4.5)
save_stereo(os.path.join(SFX_DIR, "bell.wav"), bell)

# ship_horn.wav (1.1s deep vintage river steamship horn)
t = np.linspace(0, 1.1, int(1.1 * SR), endpoint=False)
env = np.minimum(t / 0.12, 1.0) * np.minimum((1.1 - t) / 0.25, 1.0)
horn = (0.55 * np.sin(2 * np.pi * 130.8 * t) + 0.35 * np.sin(2 * np.pi * 196.0 * t) + 0.2 * np.sin(2 * np.pi * 261.6 * t)) * env
save_stereo(os.path.join(SFX_DIR, "ship_horn.wav"), horn)

print("AUDIO_PACK_OK: 5 BGM + 7 SFX generated!")

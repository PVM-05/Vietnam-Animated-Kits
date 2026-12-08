# Story Formula — PVM Animated Storytelling (Short & Long-form)
(From measuring several top story-short channels: 16–35 M views per short. Rules, not copies.)

## Hook (first 1.7–5 s)
- ONE sentence, no intro, no year, no "once upon a time".
- Built on a contradiction. Three types:
  - Strange action by "He/She": *"He paid strangers to push empty carts around his store."*
  - Paradox fact: *"X is illegal here, yet there is one on every street."*
  - Conditional promise: *"If you do X, you might Y."*
- Strange-action + underdog hooks performed best.

## Story arc
1. Someone does something that looks stupid.
2. People laugh at him — short quoted lines ("You're ruining my store!").
3. It gets worse.
4. He was right all along — the turn ("You see, …").
5. The people who laughed pay for it (karma) or are left speechless.

## Details
- Small exact numbers, not statistics: "every 12 feet", "three years", "until six o'clock".
- Grow things in threes: "One dropped. Then another. Then all eight."
- Show the result FIRST, then the reason, in 1–3 sentences with an everyday analogy.

## Ending
- Last line = twist, punchline or callback. End 0.1–0.5 s after the last word. No goodbye, no "subscribe".

## Pace & length (Measured Vietnamese Standard — 16 real OmniVoice VN videos)
- **Short (`1080×1920`):** `~4.9` âm tiết/giây (`~295` âm tiết/phút → Short 45–60s ≈ `220–290` âm tiết), nghỉ ngắn giữa câu (`0.15–0.25s`).
- **Long-form (`1920×1080`):** `~4.4` âm tiết/giây (`~265` âm tiết/phút → mỗi chương 40–90s ≈ `175–400` âm tiết); tổng trung bình chung **`4.54` âm tiết/giây**.
- 3rd person for historical tales; 2nd person ("Hãy tưởng tượng bạn…") for explainers/survival.

## Captions
- 1–3 words at a time, word-synced, bold white with dark outline, centred at ~70 % of frame height, ~3 % of frame height.
- Extra text lives INSIDE the world: newspaper headline, a sign on a door, a label on a jar.

## Picture
- 3D toon world + flat 2D characters; simple characters, detailed hero object.
- Something moves in ~90 % of frames; scene change every 1–3.5 s (cuts or travelling camera).

## Sound (Single Locked PVM Standard)
- **`-14 LUFS`** master. One narrator (hoặc phân vai qua `speaker`). Nhạc nền chạy liên tục ở mức **`-15 dB`** dưới giọng đọc (khóa trong `code/tools/pvm_voice.py`); SFX đặt gọn dưới giọng đọc.


---

## PVM v2 Upgrade Addendum — Long-form & 10-Niche Storytelling

### 1. Long-form Chapter Structure (`1920×1080`, `PVM_FORMAT=long`)
- **First 15 seconds:** Open directly on the highest-stakes visual/question — never spend 15s on generic channel intro.
- **Chapters (40–90s each):** Every chapter has (a) an opening question, (b) concrete visual progression (`event`, `place`, `quantity`, `abstract`), (c) a clear chapter payoff, and (d) a cliffhanger/bridge question leading to the next chapter.
- **Pacing Rule:** Mix wide establishing shots, prop close-ups, 3D explainers (`MapRoute3D`, `CompareScale3D`, `GrowingStack3D`), and dialogue/reaction — never hold one shot type for more than **30 seconds**.
- **Native 16:9 Blocking:** Compose horizontally for `1920×1080`; never crop from a `9:16` Short.

### 2. Per-Niche Beat Mix Guidance
- **History / Real People:** Use `history_year` HUD, `MapRoute3D` for routes/battles, `Crowd` for troops/passengers, period-accurate coded sets, and zero modern `BrandMark3D` on historical landmarks.
- **Survival / "What If":** Use `survival_clock` HUD, `VehicleStream3D` / `GrowingStack3D` for cascading shortages, and `time_skip` transitions between days.
- **Psychology / Life / Office / School:** Use `life_clock` HUD, `CompareScale3D` or `CutawayBox3D` for abstract concepts, `pvm_host` for framing, and expressive actions (`work`, `exchange`, `despair`, `celebrate`).
- **Mystery / Folklore:** Use `mystery_case` HUD, `night` lighting, `flashback` transitions, and strict `forbidden` lists in `beats.json` so reveals never spoil early (`S5_SPOILER`).

### 3. Semantic Captions
- Insert `|` in scripts at natural Vietnamese meaning-group breaks so `pvm_voice.py` never splits compounds, proper names, numbers+units, or `[[ ]]/{{ }}/<< >>` tags (`S6_CAPTION`).

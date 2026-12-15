# RicksClips3000 — Tổng hợp toàn bộ

> Gộp ngày 13/12/2026 thành một file duy nhất: **PHẦN A** là bản tổng hợp (link, skill, bảng số chuẩn, 59 xung đột + đáp án chốt, bài học, việc còn mở); **PHẦN B** là nguyên văn 6 tài liệu gốc. Tổng cộng ~2.900 dòng. Nguồn: vòng lặp kiểm tra 18 pass (11–12/12/2026), nghiên cứu full kênh @RicksClips3000, repo Vietnam-Animated-Kits HEAD `428067e`.

**Mục lục**

- **PHẦN A — Bản tổng hợp** (link, skill, 59 xung đột, bài học) — từ `Ricks_Tong_Hop_Link_Skill_XungDot.md`, 313 dòng
- **PHẦN B1 — Nguyên văn `CHECKLIST_FULL_RICKS_VN.md`** — checklist đầy đủ 1533 dòng, bằng chứng `file:dòng` cho 59 xung đột
- **PHẦN B2 — Nguyên văn `antigravity-ricks-consolidation-checklist.md`** — checklist củng cố cho Antigravity v2, 263 dòng
- **PHẦN B3 — Nguyên văn `FULL_STUDY.md`** — nghiên cứu full kênh 241 video, 209 dòng
- **PHẦN B4 — Nguyên văn `CONFLICTS.md`** — audit xung đột pass 1–2, 276 dòng
- **PHẦN B5 — Nguyên văn `Mromidev-Ref-Hoc-Tom-Tat.md`** — tóm tắt học từ mromidev, 163 dòng
- **PHẦN B6 — Nguyên văn `report.md`** — đo thử Beerwerd checker trên shot parallax 10s, 108 dòng

---

# PHẦN A — BẢN TỔNG HỢP (link, skill, 59 xung đột, bài học)

> Nguồn: `~/workspace/your_files/Ricks_Tong_Hop_Link_Skill_XungDot.md` (313 dòng)

# Tổng hợp RicksClips3000 — Link, Skill, 59 xung đột và bài học

> Cập nhật: 13/12/2026. Nguồn: vòng lặp kiểm tra 18 pass (11–12/12/2026), nghiên cứu full kênh @RicksClips3000 (241 video, 152 Shorts, 15 video nghiên cứu sâu), đối chiếu repo Vietnam-Animated-Kits ở HEAD `428067e`. Danh sách xung đột đã chốt: **59 xung đột (C-1 → C-59)** — pass 17 và 18 liên tiếp không tìm ra xung đột mới. Checklist chi tiết 1533 dòng: `~/workspace/ricks-full-checklist/CHECKLIST_FULL_RICKS_VN.md`.

---

## 1. Link và skill đã tổng hợp

### 1.1. Kênh gốc tham chiếu

- **[@RicksClips3000](https://www.youtube.com/@RicksClips3000)** — kênh chuẩn. 241 video (152 Shorts + 89 long-form cũ); 35 video animated đúng format Ricks (07/10–07/12/2026), 1080×1920, 30fps, thời lượng trung vị ~60,2s. Tổng view 152 Shorts đo đủ: **492.124.974**; animated 35/35 ≈ 334M view; subs 239K; 15/35 video >10M view. Toàn bộ số đo trong tài liệu này đều từ kênh này.

### 1.2. Repo của bạn + skill trong repo

- **[PVM-05/Vietnam-Animated-Kits](https://github.com/PVM-05/Vietnam-Animated-Kits)** — repo chính (tạo 08/12/2026, HEAD quan sát `428067e`, ~1.190 file). Skill + workflow làm video giống nhất với @RicksClips3000 nhưng **chủ đề Việt Nam, tiếng Việt, người Việt**. Engine Remotion/Three.js (`code/src/engine/`), 19 nhân vật Việt đã implement (tổng 40 nhân vật), kits Việt (`vn_props.tsx` 14 món, `vn_architecture.tsx`, `vietnam_modern`, `vietnam_early_20c`), video 01–06 trong repo.
- **Skill chính:** `animated-shorts-kit/SKILL.md` — chỉ 39 dòng, không có `skill.yaml`/root README/`.agents/skills/` nên Antigravity không tự discover (xung đột C-15). Huấn luyện hiện qua 5 file `.agents/rules/pvm-*.md`. Repo chứa 7 báo cáo mromidev nguyên văn ở `reference/kit-reports/` nhưng SKILL.md không trỏ tới chúng.
- **Skill thứ hai:** `rick-style-short/` (SKILL.md + START_HERE.md + CREDITS.md + 2 PDF) — 24fps, thế giới PBR real-lit, Windows + Claude desktop. Cô lập hoàn toàn hai chiều với skill chính (C-14), đề xuất quarantine làm legacy.
- **Thư mục checker trong repo:** `code/tools/ricks-clips-checker/` đang trống ở HEAD đã kiểm tra (không submodule, không `.gitmodules`) — vị trí cài ngoài repo chưa xác minh.

### 1.3. Nguồn gốc của repo (file bạn gửi)

- **`finn-x-blender-mcp.md`** (~1MB, 15.388 dòng) — Ricks studio của Finn, là nguồn gốc của repo: phần S, F01–F08 (camera/shape/light đo được), L01–L03, C, code K01–K58; engine Remotion/Three.js, 20 nhân vật gốc, grocery/downtown kits, Lite/Full light tiers. Đã chảy vào repo thành `references/01–06+08`, `library/`, `code/src/engine/`. **Chưa trích thành file riêng:** `07_BASIC_LIGHT.md`, phương pháp R (reference-frame-first + shot brief + test frame), G01, G10/G11, W01–W04/W06–W09 (format khác theo thiết kế).
- **`blender-3d-prompts.pdf`** (48 trang, 45 prompt) — cùng thư viện với phần G02–G09 của file finn.

### 1.4. Repo ngoài đã đọc toàn bộ

- **[mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts)** — MIT, 6.685 star, cập nhật 10/12/2026. Three.js trong Remotion, 1080×1920, render cuối 1440×2560, chứng minh trên short cầu Broughton 67s. Đã đọc toàn bộ: SKILL.md 166 dòng, STYLE_BIBLE, CONTEXT, 7 báo cáo (characters/depth/grade/lighting/motion/outlines/textures), 38 frame, 20 contact sheet. **Phần đáng lấy nhất mà repo bạn thiếu:** bridge template có look value thành code, vòng look-match, sandbox/merge/verifier, QA scripts, audio synthesis bằng code. Frame/sheet của họ là study-only — **không copy vào repo public**.
- **[berlified/video-skills](https://github.com/berlified/video-skills)** — MIT, 11 file Markdown/692 dòng. 3 skill video dọc 9:16: Illustrated Survival Story, Minimalist White Fitness, Cinematic Dark 3D Science. Chỉ là tài liệu lập kế hoạch (không số đo, không code/template). Style 3 PBR xung đột look phẳng Ricks. Lấy được: bảng beat, ngữ pháp bản đồ/diagram, thẻ cảnh báo của style 1; beat sheet và quality gates.
- **[Beerwerd/ricks-clips-checker](https://github.com/Beerwerd/ricks-clips-checker)** — QA sau render: đo video hoàn chỉnh so với 10 video Ricks (13.852 frame, 164 shot, 154 join), 24 chỉ số + 183 pattern (30 đo được, 153 chấm bằng mắt, 11 bằng tai). **Caption không được checker kiểm tra.** Không có LICENSE — kiểm tra trước khi copy code vào repo public, an toàn hơn gắn submodule/skill. Việt hoá cần thiết: `transcribe.py` ghim `language='en'` phải đổi `vi`; ngưỡng wpm tiếng Anh không áp cho tiếng Việt; truyền `--shots` từ timeline Remotion.

### 1.5. Tài liệu đã tổng hợp (trong workspace)

- `~/workspace/ricks-full-checklist/CHECKLIST_FULL_RICKS_VN.md` — 1533 dòng: bảng số chuẩn, công thức kịch bản/camera/nhân vật/thế giới/caption, 59 xung đột + đáp án chốt (§11–§30).
- `~/workspace/antigravity-ricks-consolidation-checklist.md` — checklist củng cố cho Antigravity bản v2, 263 dòng, Phụ lục A tóm tắt C-25→C-59, sẵn sàng forward.
- `~/workspace/ricks-channel-study/FULL_STUDY.md` — nghiên cứu full kênh, 209 dòng (+ dữ liệu: inventory, metrics, transitions, deep_A/B/C, 152 video 360p, frames/sheets).
- `~/workspace/ricks-conflict-audit/CONFLICTS.md` — audit xung đột pass 1–2.
- `~/workspace/your_files/Mromidev-Ref-Hoc-Tom-Tat.md` — tóm tắt học từ mromidev.
- `~/workspace/ricks-checker-test/gauge-test-shot/report.md` — đo thử checker trên shot parallax 10s: 11/20 chỉ số trong khoảng, 4/13 pattern đo được đạt.

---

## 2. Bảng số chuẩn (thước đo cho mọi video VN)

| Hạng mục | Số chuẩn |
|---|---|
| Thời lượng | Mục tiêu **56–66s**; thực tế 31–78s, trung vị **60s** (35 animated short) |
| Số shot / video | Oct ~15–17; Nov–Dec **19–26** |
| Độ dài shot trung bình (ASL) | Oct ~3,3–4,3s; **Nov–Dec ~2,3–3,2s**; video 1 set có long take 6–15s |
| Hard cut / video | Oct **0–2** (thường 0–1); Nov–Dec **1–7** (trung bình ~4–5); cụm nhanh nhất 3 cut/2,1s |
| Tỉ lệ dissolve | **65–100%** số join, thường ~80–90% (detector tổng hợp 87,9% trên 35 video) |
| Độ dài dissolve | Nhanh **3–6 frame (~0,1–0,2s)** là chuẩn; dài **15–30 frame (~0,5–1s)** chỉ thấy ở video Oct |
| Camera di chuyển | **~91–97%** thời gian giữa–cuối kỷ nguyên; video Oct đầu chỉ ~65–80% |
| Nhân vật | Cao **2,4–3,8 đầu** (tâm ~3,0–3,3); đầu H/W **0,82–1,0** (thường ~0,9–0,93); đầu rộng medium-wide **15–19%** khung, medium gần/2-shot **21–39%**, close-up **30–47%** |
| Caption | **1 từ/lần hiện** là chuẩn (65–75%); 2 từ 15–30%; 3 từ hiếm; không bao giờ 4+; tâm chữ cố định **70–71%** chiều cao khung |
| Âm lượng | **−14,05 → −14,11 LUFS** integrated, LRA 1,5–2,4 |
| FPS / khung hình | **1080×1920, 30fps** (cả 35 animated short) |
| Tốc độ đọc | Tiếng Anh 3,32/3,63 từ/giây (Beerwerd 3,3–3,9 đúng); **tiếng Việt ~4,9 âm tiết/giây** |

---

## 3. 59 xung đột và đáp án chốt

Mỗi xung đột đều có bằng chứng `file:dòng` hoặc số đo từ video thật (chi tiết đầy đủ trong checklist 1533 dòng, §11–§30). Các đáp án là kết luận dựa trên bằng chứng, **chưa phải quyết định đã phê duyệt để sửa repo** — Phase 0 (mục 5) vẫn chờ bạn chốt.

### 3.1. Engine / look / skill (10)

- **C-4 (CRITICAL)** — PBR vẫn được lệnh bởi rule ưu tiên cao nhất (`pvm-style.md:5`), playbook §3-OLD + dòng 146, và code mặc định `PBR_MODE=True`, dù playbook đã cấm PBR. **Đáp án: look phẳng thắng tuyệt đối** (15/15 video sâu đều flat colour + ink). Quarantine PBR.
- **C-5 (HIGH)** — Playbook:136 "100% Blender EEVEE" xung đột engine Remotion và rule hai engine. **Đáp án: bác "100% Blender"** — Remotion/Three.js là route chính cho Short dọc, Blender chỉ shot hero.
- **C-6 (HIGH)** — GTAO chưa ghi rõ theo mode trong docs. **Đáp án: theo mode** — toon `use_gtao=False`, PBR `True`; AO post-chain Three.js bật nhưng skip mặt trắng (cơ chế khác `use_gtao`). Code đã chia đúng (`a_lib.py:78,86`, `scene_director.py:230`, `toon_world.py:347`).
- **C-7 (MEDIUM)** — Lệnh cấm viền SOLIDIFY xung đột ink hình học của Ricks (74% cạnh có viền). **Đáp án: viền mực thắng cho route toon** (~3px ở 1080p); lệnh cấm chỉ đúng route PBR.
- **C-14 (HIGH)** — Skill Ricks thứ hai `rick-style-short/` không được nhắc tới và cô lập hoàn toàn cả hai chiều (grep + pdftotext đều 0 tham chiếu lẫn nhau). **Đáp án: quarantine làm legacy** — số đo của nó (dissolve 27%, 24fps, PBR) đều bị dữ liệu mới bác.
- **C-15 (HIGH)** — SKILL.md chỉ 39 dòng, Quick Reference Map thiếu tài liệu quan trọng, không có `.agents/skills/` nên Antigravity không tự discover. **Đáp án: sửa SKILL.md + tạo `.agents/skills/`**, trỏ tới kit-reports/04/08/10/learnings/checker.
- **C-40 (LOW)** — Bloom threshold mặc định 0,92 < 1,0, radius 0,75 > 0,6, intensity 0,33; mặt trắng 0,93–0,97 có thể bloom nhẹ. **Đáp án: threshold 1,0, radius 0,6, intensity 0,5, levels 6**, chỉ nguồn phát sáng thật.
- **C-41 (LOW)** — Grain bật 0,035 trong khi đáp án chốt là grain tắt. **Đáp án: tắt grain.**
- **C-42 (MEDIUM)** — Grade ngày đang chạy gần như identity ở midtone; curve fitted trong `ink.ts:561` khớp số đo Ricks nhưng không file nào import; tổng cộng 3 curve grade ngày (1 live + 2 chết). Still render luma median 0,527 vs mục tiêu 0,577. **Đáp án: dùng curve fitted.**
- **C-53 (MEDIUM)** — Halo phát sáng sau lưng mọi nhân vật, luôn bật, không có knob tắt (`Video.tsx:113,122`, opacity 0,16 ngày/0,22 golden/0,24 đêm). Ricks không có halo: nền phẳng ±3 luma cạnh đầu hoàng đế; dải trời Railroads sáng nhất *giữa* hai đầu, hõm trên đầu boss — ngược mẫu halo. **Đáp án: bỏ halo**, tách lớp bằng haze + foreground prop + blob shadow.

### 3.2. Camera / framing / chuyển cảnh (20)

- **C-1 (CRITICAL)** — Playbook:20 ghi "14–18 shot cắt gắt", trong khi playbook:133–135 + F03 + Beerwerd cho thấy hard cut hiếm, dissolve là mặc định. Không video Ricks nào có 14–18 hard cut (cao nhất 7). **Đáp án: F03 + Beerwerd thắng, playbook:20 sai.**
- **C-2 (HIGH)** — "Cắt nhịp 2–4s/shot" không thể đúng cùng ASL 4,2s (trung bình không vượt max). **Đáp án: phe ASL thắng** (Oct ~4s, Nov–Dec ~3s). Lưu ý "đổi chủ thể ≤2,5s trong shot" không mâu thuẫn — đó là nhịp đổi chủ thể, không phải độ dài shot.
- **C-3 (HIGH)** — Dissolve F03 ~87% vs `rick-style-short` 27%. **Đáp án: phe F03 thắng** — đo được 65–100%, thường ~80–90%; số 27% đếm theo "framing", không so được.
- **C-10 (HIGH/BLOCKING)** — Remotion **không có dissolve**: `Transitions.tsx` chỉ `wipe | time_skip | flashback`. Dissolve thật chỉ ở Blender `encode_shots_with_dissolve`, mặc định 4 frame. v2 có TRANSITIONS wipe/time_skip nhưng 0 dissolve ở đâu cả. **Đáp án: implement dissolve thật cho Remotion — việc chặn đường số một.**
- **C-13 (LOW/[CHƯA XN] VĨNH VIỄN)** — Đỉnh vận tốc camera 40% (`ricks_ease_40`) vs glide đối xứng 50%. Đo video thật (89 move, 4 video): đỉnh biến thiên thật theo move, median ~50,9%, 40% nằm ở ~phân vị 25%. Estimator phân biệt sạch 40% vs 50% trên move tổng hợp nên đây không phải nhiễu đo. **Đáp án: lựa chọn là quyết định Phase 0, không đo thêm được.**
- **C-17 (HIGH)** — F03 "~1 hard cut/video, ASL 4,2s" đã cũ với video Nov–Dec (4–7 hard cut, ASL 2,3–3,2s). **Đáp án sửa: nhịp Oct làm mặc định, nhịp nhanh chỉ ở cao trào — chờ bạn chốt Q1.**
- **C-18 (HIGH)** — Dissolve có **hai họ**: nhanh 3–6 frame (chuẩn) và dài 15–30 frame ~0,5–1s (chỉ video Oct: WbRd ~6/13, PLe ~5/8). Repo chỉ ghi họ nhanh. **Đáp án: bổ sung họ dài vào spec.**
- **C-19 (MEDIUM)** — "Camera di chuyển 77%" thấp hơn thực tế. **Đáp án: 91–97%** giữa–cuối kỷ nguyên; video Oct đầu 65–80% (CJ ~90% là ngoại lệ).
- **C-20 (MEDIUM)** — "DOF ~1/3 thời lượng" sai nếu hiểu DOF = blur ống kính. Blur thật chỉ ~10–25%, chủ yếu close-up/macro, có video ~0%; deep focus 139/164 shot. **Đáp án: chiều sâu bằng haze + foreground prop.**
- **C-22 (MEDIUM)** — Mỗi video Ricks có 1 "chiêu" transition riêng (wipe sáng, zoom-through mắt, morph list→wheel, lighting dissolve, overlay/double-exposure, phone UI, infographic toàn màn hình, dashcam, map-overlay, tunnel-vision) — repo không dạy chiêu nào. **Đáp án: bổ sung vào spec, 1 chiêu/video, không lặp công thức.**
- **C-24 (LOW)** — Wipe tồn tại trong Ricks (dải sáng quét 3 frame, WbRd @1,0s) dù Beerwerd nói không có; wipe panel đen của repo khác loại.
- **C-25 (HIGH)** — Số cut máy sai **cả hai chiều**, không phải trần trên: fRiuA máy 4 < mắt 6; Mine Salting máy 12 < Beerwerd 15; R-mWV máy 8 > mắt 1; Railroads máy 1 > mắt 0. **Đáp án: số cut tuyệt đối chỉ lấy từ mắt kiểm chứng (tile/strip 10fps); tỉ lệ dissolve ổn định hơn.**
- **C-26 (MEDIUM)** — FULL_STUDY §4.2 gán nhầm số đầu 24–26% của medium shot sang close-up. **Đáp án: close-up đo được 30–47%.**
- **C-27 (MEDIUM, chờ bạn chốt)** — Đề xuất nhịp cắt mặc định mâu thuẫn giữa FULL_STUDY (Oct làm mặc định) và đáp án C-17 ban đầu (Nov–Dec là chuẩn). **Đáp án trong checklist đã sửa theo hướng Oct, ghi rõ chờ bạn chốt Q1.**
- **C-29 (HIGH)** — Bảng SINGLE trong `camera.ts` đặt khung quá chặt (số cũ tưởng MS mặt 46%; render thật MS mặt ~37% với boater, 46% là hộp mũ solver fit). `SINGLE_HW` trong `check_framing.ts` là bản sao bảng cũ → cổng SIZE báo sai shot đúng chuẩn và bỏ qua mặt MCU quá to của C-39. **Đáp án chốt theo mặt render: MS ~0,17; MCU ~0,3; CU ~0,4; ECU ~0,6–0,8.**
- **C-30 (HIGH)** — Cổng hard cut không được enforce ở đâu: `qa_motion.py` đo `hard_cuts` nhưng không đặt ngưỡng; `check/*.ts` grep hard cut/dissolve/ASL = 0; video 20 hard cut vẫn pass. Gap họ C-30: SIGN check chết (`SIGNS = []`), scanner `check_assets.ts` không quét `sub`/`dispTop`/`dispSub`/`dispTag`. **Đáp án: thêm gate hard cut + dissolve share.**
- **C-31 (MEDIUM)** — DOF cInf sai và bật mọi shot: MS hiệu dụng 8,0 vs chốt 12–14; FS 5,6 vs 8; WS 3,3 vs 5. Không video nào set `dof:` nên LensBlur bật mọi shot. **Đáp án: sửa bảng DOF, mặc định `dof: 0` cho FS/WS/EWS.**
- **C-36 (HIGH)** — Cùng một size, mặt render to nhỏ khác nhau tùy mũ vì solver fit hộp mũ, không fit mặt (`HAT_W`: fedora 1,4; boater 1,32; cloche 1,2; cap 1,15; 1,08 là sàn không mũ). Chênh MS toàn cast 13,9 điểm (37,3–51,2%). **Đáp án: solver fit theo chiều rộng vẽ tối đa `rx×F` từng nhân vật.**
- **C-38 (HIGH)** — Cả 4 video Việt nối mọi shot bằng hard cut vì không định nghĩa `TRANSITIONS`: 8/7/5/5 hard cut, tốc độ cắt 9–12/phút, gấp ~2 lần video Ricks cắt nhanh nhất. Mở rộng sang video 02, l01, s03–s06. **Đáp án: thêm transitions/dissolve cho video 02–06.**
- **C-43 (HIGH)** — Solver không tính `SHAPES.w/jaw`: cùng size vẫn render mặt to nhỏ khác nhau theo nhân vật dù không đội mũ (sep to hơn hung ~8%). Phần dư ~+5% của công thức giải quyết dứt điểm: cơ chế là `cameraLivingOffset` (`Video.tsx:36-43`, `fovScale = 0,965` zoom-in 3,6% + `dx` âm) mà solver/probe không tính tới; còn lại 2–3px là viền mực ăn vào mặt trắng. **Đáp án: solver fit theo `rx×F` từng nhân vật** (fit theo mặt `wHalf = rx` là chưa đủ).

### 3.3. Nhân vật / mặt (6)

- **C-21 (MEDIUM)** — Luật đầu H/W 0,97–1,08 (F04) sai. **Đáp án: đo được 0,82–1,0, thường ~0,9–0,93.**
- **C-34 (LOW)** — Ink nhân vật 2,8% head width, dày hơn số đo. Ink hình học qua InkPass đúng; chỉ ink trên texture nhân vật dày.
- **C-39 (HIGH)** — Lạm dụng MCU 50–92% keys; render thật video 05 mặt sep MCU **71,9%/73,5%** (blob chuẩn hoá), gấp ~2,4 lần đáp án MCU ~30%, vượt trần close-up 47% khoảng 24 điểm. Mở rộng sang video 02; **không** mở rộng sang l01/v2 (MS 48% là đa số, MCU chỉ 16% — kết quả âm có ích). **Đáp án: giảm MCU, đưa mặt render về khoảng đáp án.**
- **C-54 (MEDIUM)** — Mắt 'wide'/'dot' có chấm catchlight trắng (`charparts.ts:686-687`, cả Lite và Full), ngược luật "không catchlight". Phạm vi 7/16 expression. Highlight mắt duy nhất của Ricks là sniper uvpU0 (hero moment, mặt shaded). **Đáp án: bỏ catchlight.**
- **C-55 (LOW)** — Cel band trên mặt làm vành mặt tối hơn rim Ricks ~2 lần (đo −2,2 đến −4,3 L* vs Ricks −0,5 đến −1,7 L*); luật repo "gradient bên ~14%" tự thân đã cao hơn số đo ~7 lần. Chỉ Lite (Full tắt qua `FACE_DYN`). **Đáp án: bỏ/giảm cel band mặt, sửa luật gradient.**
- **C-56 (LOW)** — Miệng flap 10Hz khi nói (`viseme()` đổi M/A/E/O mỗi 3 frame), ngược luật "không đổi miệng theo lời thoại". **Xác nhận bằng số đo 30fps trên 2 video độc lập** (Railroads 210 frame + Ancient Jar 80 frame thoại liên tục: miệng đứng yên, chỉ đổi khi swap cả mặt). Mở rộng: playbook:123 kê `lipsync.json`, `references/09:54` dùng `lipAt()`, `chars_full/` cũng có viseme. **Đáp án: bỏ viseme flap ở Lite + Full, gỡ đơn kê lipsync.**

### 3.4. Caption / giọng / kịch bản (17)

- **C-8 (MEDIUM)** — Thời lượng 45–60s xung đột vùng vàng. **Đáp án: mục tiêu 56–66s**, chấp nhận format ngắn 31–54s và dài 68–78s. Vùng vàng đúng là 24/35, không phải 26/35.
- **C-9 (MEDIUM)** — Một giọng kể duy nhất xung đột "phân vai qua speaker". **Đáp án: một giọng thắng**; phân vai chỉ là tính năng engine.
- **C-11 (MEDIUM)** — Kit chính 30fps vs skill thứ hai/s06 24fps. **Đáp án: 30fps thắng** (cả 35 animated short đều 30,0fps).
- **C-12 (LOW)** — BGM −15 dB cố định vs −15/−20 dB. **Đáp án: chốt −15 dB, cho phép −20 dB khi không lời.** (aud.json: bed 14,4–23,5 dB dưới giọng, median 19,8 — repo −15 dB + ducking nằm trong dải; −15 dB là gain lên file nguồn, không phải tỉ lệ mix cuối.)
- **C-16 (LOW)** — Tốc độ đọc "3,2–3,5 từ/giây" xung đột đơn vị với "~4,9 âm tiết/giây". **Đáp án: chốt đơn vị âm tiết/giây cho tiếng Việt.**
- **C-28 (MEDIUM)** — Bảng duration playbook đếm sai: bucket 40–48s ghi 6, thực tế 5; vùng vàng ghi 26/35, thực tế 24/35; 3 video không rơi vào bucket nào; tổng bucket chỉ 32/35; "14/16 siêu hit" chỉ liệt kê 13 giá trị (thực tế 15/35 >10M, 13/15 trong 55–67s). Phần tổng view đã đóng khi đo đủ 152/152 video: 492.124.974, playbook tự nhận 489,7M là đúng (+0,5%).
- **C-32 (MEDIUM)** — Viền caption dày gấp 2–4 lần: `WebkitTextStroke: 11px` (`Video.tsx:187`), ASS `Outline=9`. **Đáp án: ~2–3px** (stroke in-engine ~5px).
- **C-33 (MEDIUM)** — ASS `MarginV=420` (`gen_ricks_captions.py:9`) đặt tâm caption ~75,9% chiều cao, lệch đáp án 70–71%. **Đáp án: MarginV ~520.** Caption in-engine 70,3% đã đúng.
- **C-35** — Quy tắc "dài >70s → tụt view" bị dữ liệu bác: "Every Memory Has a Price" 78s có 652.851 view; cặp video 67s chênh nhau 31,5 lần view. Nguyên nhân thật: video hư cấu duy nhất trong 35 + kết buồn duy nhất + tiêu đề trừu tượng duy nhất; engagement cao (like 3,64%, comment gấp 4–5 lần hit) chứng tỏ lỗi reach, không phải khán giả từ chối. **Đáp án: hư cấu không phải công thức — không bắt chước.**
- **C-37 (MEDIUM)** — `05_sep_nho_5_phut` dài 24,45s, dưới sàn 31s của Ricks; tốc độ đọc 5,27 âm tiết/giây, nhanh nhất trong 4 video Việt. Cấu trúc hoàn chỉnh nên là độ dài tác giả đặt, không phải video cắt dở.
- **C-44 (MEDIUM)** — Video 02 đọc **4,33 từ/giây** (189 từ/43,64s), vượt F02 (3,3–3,8), Beerwerd (3,3–3,9) và mọi video Ricks đã đo (3,32/3,63; _sUAX 4,01 vẫn dưới). **Đáp án: đưa về 3,3–3,8.**
- **C-45 (HIGH)** — Caption chunk 3–4 từ là **đa số ở cả 5 video repo** (02: 80% chunk 3 từ; 03–06: chunk 4 từ 24–44 lần/video), ngược phân phối Ricks (1 từ 65–75%, không bao giờ 4+). Cơ chế 2 lớp: timeline 03–06 stale (chunker hiện tại chỉ cho tối đa 3 từ) + thuật toán pack-to-max nhồi tới trần. Mở rộng: l01 bản b chunk 4 từ 85–94% (max 5), v2 chunk tới 14 từ, s03–s06 tới 12 từ. **Đáp án: 1 từ là mặc định, sửa chunker + sinh lại timeline.**
- **C-46 (MEDIUM)** — Lệnh cấm "giải thích sách giáo khoa <40s" (`playbook:31`, `learnings.md:54`) dựa trên chẩn đoán sai: CJ (31s) và _sUAX (35s) đều đúng công thức Ricks (hook + ẩn dụ + payoff). **Đáp án: bỏ cấm tuyệt đối.**
- **C-47 (LOW)** — Quy tắc "câu 8–16 từ" (`pvm-production.md` bước 4) quá hẹp: câu Ricks median ~10, range 3–24; chỉ 39,5% (scripts.txt, 263 câu) đến 58% nằm trong 8–16. Câu ngắn 3–7 từ là hook/punchline, câu dài 17–24 từ là setup.
- **C-48 (MEDIUM)** — `pvm-publishing.md:3` cấm tuyệt đối mẫu tiêu đề "Khoa học đằng sau...", trong khi chính Ricks có "The Science Behind Slot Machines" (31s, 172.579 view) và video đó theo đúng công thức Ricks.
- **C-50 (LOW)** — `gen_ricks_captions.py:107-108` gắn pop-in scale 94→100% trong 70ms cho mọi chunk caption ASS, ngược đáp án "hard swap tức thì" và ngược đường caption in-engine. Comment ghi 96% nhưng code ghi 94%. **Đáp án: bỏ pop-in.**
- **C-51 (LOW)** — `estimate_timeline.py:18` mặc định 6,1 âm tiết/giây, nhanh hơn giọng Việt đã chốt (~4,9) khoảng 24% → timeline ước lượng ngắn hơn giọng thật ~20%. **Đáp án: đổi về ~4,9.**

### 3.5. Thế giới / set / cổng kiểm tra (6)

- **C-23 (MEDIUM)** — Workflow repo nhấn mạnh tái dùng kits grocery/downtown; Ricks dựng **set custom từng video** (grocery/downtown chuẩn xuất hiện 0 lần trong 15 video sâu). Tái dùng chỉ trong cùng video, hoặc gag prop xuyên video. **Đáp án: kits Việt làm nguyên liệu, dựng set custom cho từng video.**
- **C-49 (MEDIUM)** — `pvm-environment-quality.md:8` đòi "~1/3 cảnh bật DOF thật + ~20% khung có vật tiền cảnh mờ" — đúng con số "~1/3" mà C-20 đã kết luận là sai.
- **C-52 (HIGH)** — `story_thresholds.ts` S4 yêu cầu ≥3 bối cảnh/Short (HARD gate), trong khi Ricks có video 1 set (CJ, PL). Cả 5 video 02–06 đều thiếu trường `location` trong `stage()` → mọi frame thành `'unknown'` → gate báo "Chỉ có 1 bối cảnh" với mọi video. Chỉ template + v2 có `location`. **Đáp án: thêm trường `location`, cho phép 1–2 set.**
- **C-57 (MEDIUM)** — Whitelist S7 chỉ cho 3 overlay (`['Caption', 'StoryHUD', 'Watermark']`), cấm dashcam (e9No "● REC..."), map-overlay (uvpU0), tunnel-vision oval (aD73) mà Ricks dùng; S7_OVERLAY vào HARD → chặn render. Whitelist nhắc lại ở `references/06_CHECKS.md:35` và `pvm-style.md:9`. **Đáp án: mở whitelist thêm overlay diegetic hoặc hạ thành cảnh báo.**
- **C-58 (MEDIUM)** — Cap S4 repeat 0,25 bị video Ricks thật vượt: combo dominant của CJ = 29–35%; take mở đầu PL ~11–12s = 28–31%. **Đáp án: nâng cap lên ~0,40 hoặc miễn trừ take dài >25% thời lượng.**
- **C-59 (MEDIUM)** — S2 floor 12% chiều cao bị quả cầu đồng Ancient Jar vượt: max **~8,4%** ngay cả ở close-up, shot thường 3–7%; maxima detector kể cả false positive cũng chỉ 10,6%. Bình đồng 30–96% qua S2 dễ dàng — lỗi chỉ ở prop nhỏ. **Đáp án: hạ floor về ~0,05 hoặc miễn trừ prop "vật nhỏ".**

### 3.6. Những chỗ code đã đúng (không xung đột)

GTAO theo mode đúng; camera ease `ricks_ease_40` đỉnh ~42%; âm thanh enforce bằng code (loudnorm `I=-14`, BGM −15 dB); caption in-engine ở 70,3% đúng đáp án 70–71%; tỉ lệ nhân vật cơ bản trong khoảng chốt (chân ~0,78 đầu, đầu H/W 0,885–1,007, toàn thân ~2,66 đầu); post chain AO → Bloom → Ink → LensBlur → Tone → Colour → Grade → Noise → SMAA khớp finn K30 và mromidev; faceLight Lite no-op là mặc định đúng; tốc độ đọc 4 video Việt 4,60–5,27 âm tiết/giây quanh chuẩn ~4,9; `check_env_metrics.py` trên 12 frame Ricks thật 12/12 PASS; `qa_motion.py` trên CJ thật PASS 6/6; S1 (prop nhỏ hiện 77–100% trong beat), S6 (caption-overlap), jitter reference, flat-field macro/ground/cookie (±1–2 luma), pool gain 0,08 — tất cả nhất quán với Ricks, không phải xung đột.

---

## 4. Học được — công thức Ricks

### 4.1. Cách dựng / look nền

- Nhân vật là **card 2D billboard frontal tuyệt đối** trong thế giới 3D low-poly phẳng vẽ tay. **0 shot sau lưng/nghiêng thật** trong 15 video nghiên cứu sâu (~850 giây) — kể cả đi bộ, đối mặt nhau, ngồi, ngủ gật, bị hất văng, mặt luôn frontal, cả 2 mắt thấy rõ. Góc 3/4/profile chỉ là billboard vẽ nghiêng sẵn, không phải xoay mô hình 3D. Bằng chứng card 2D: nhân vật bị prop 3D che (nòng pháo, khung máy in, lan can), đứng trên sàn 3D có phối cảnh + blob shadow.
- Look này gần nhánh **Three.js/Remotion**, không gần Blender PBR: không texture ảnh chụp, không HDRI, không model high-poly, không metallic. **Engine thật không chứng minh được từ pixel** — video chứng minh cách dựng/look, không chứng minh tuyệt đối engine. Blender chỉ phù hợp nếu dùng như renderer toon theo cùng look phẳng.
- Mảng màu phẳng + ink screen-space ~3px ở 1080p (74% cạnh hình học có viền); mặt trắng phẳng (core/rim lệch ±0,5 L*, falloff một phía ~4–5 L* chỉ ở ~1/4 mặt); không halo/glow sau lưng nhân vật; chiều sâu bằng foreground prop + phối cảnh sàn + haze + blob shadow; DOF thật ít.

### 4.2. Kịch bản — công thức kể chuyện

- **Hook 1 câu, 1,7–5 giây**, là nghịch lý / hành động trông ngu ngốc / sự thật ngược đời. Không intro, không nêu năm, không "ngày xửa ngày xưa". 3 loại hook: (a) hành động lạ, (b) sự thật nghịch lý, (c) lời hứa có điều kiện.
- **Leo thang 3–6 beat:** làm điều trông ngu → bị cười → tệ hơn → hoá ra đúng → kẻ cười trả giá.
- **Beat "Wait, …?"** rồi **pivot "You see, …"** — tiếng Việt dịch thành **"Chuyện là…" / "Hoá ra…"**. Pivot chỉ 1 lần/video, ở khoảng **55–75% thời lượng**.
- **Payoff mỉa mai 1–2 câu cuối**, dừng 0,1–0,5 giây sau từ cuối và hết video ngay ở frame cuối. Không fade, không end card, không CTA, không intro/logo/outro. Mở đầu mọi thứ cùng lúc ở frame đầu (nhân vật + set + caption + giọng).
- **Chuyện phải là thật (ít biết).** Video hư cấu duy nhất trong 35 ("Every Memory Has a Price", 78s, kết buồn, tiêu đề trừu tượng) flop vì lỗi reach — hư cấu không phải công thức, không bắt chước.
- Số liệu nhỏ, chính xác, tăng theo nhóm 3 ("grow in threes"). Không bịa số liệu.
- **Một narrator duy nhất** từ đầu đến cuối.
- Độ dài: mục tiêu **56–66s ≈ 190–225 từ tiếng Việt**, ~4,9 âm tiết/giây. Chấp nhận format ngắn 31–54s (1 set + long take) và dài 68–78s khi truyện cần. Không dịch script Ricks rồi đọc lại — lấy công thức kể, viết chuyện mới về người Việt.
- Chủ đề Việt: lịch sử Việt (mode `CINEMATIC_HISTORY` — lệch có chủ đích: dư âm 1,5–2s + fade chậm, chỉ áp mode lịch sử), chuyện kỳ lạ có thật về người Việt, khoa học thường thức qua bối cảnh Việt, đời thường Việt (chợ, ngõ, quán trà đá, trường học, công sở).
- Mỗi video **1 set chính + 1–2 set phụ**, set chính lặp lại đầu/cuối (bookend); **1 gag prop xuyên video** (được phép tái dùng qua nhiều video, vd biển "DAYS SINCE LAST CRASH"); **1 shot infographic/diagram toàn màn hình** 4–6s khi cần giải thích cơ chế; nội dung màn hình trong set đổi được ngay trong shot.

### 4.3. Camera

- **Push-in là move mặc định (53%)** — chậm, đều, đáp đúng danh từ/động từ quan trọng. **Pull-back reveal 22%**, **tilt/crane 13%**, **pan/truck/arc 12%**. Arc/tracking dài chỉ khi có xe/hành động di chuyển. Whip/dolly nhanh có motion blur chỉ 1–2 lần/video ở cao trào.
- Trong mỗi shot ~4s, camera lướt từ chủ thể này sang chủ thể khác mỗi ~2,2s (đổi chủ thể trong shot, không phải cắt shot).
- **Camera di chuyển 91–97% thời gian** (Oct đầu 65–80%); hold dài nhất chỉ 2–3s; hai mức tốc độ: creep chậm đều là nền, burst nhanh chỉ ở cao trào. Push-in nền ~0,14%/frame.
- Độ lớn vận tốc là đặc tính từng video: Railroads median **37,7 %width/s** (moving 77%, khớp F03), Ancient Jar median **13,8 %width/s** (moving 59%) — chênh ~2,7 lần. Vị trí đỉnh vận tốc biến thiên thật theo move, median ~50% (C-13, [CHƯA XN] vĩnh viễn).
- **Dissolve là mặc định: 65–100% số join, thường ~80–90%.** Họ nhanh 3–6 frame là chuẩn; họ dài 15–30 frame chỉ video Oct. **Hard cut: Oct 0–2, Nov–Dec 1–7** — dùng cho nhảy thời gian/không gian đột ngột, cụm cắt nhanh ở cao trào, nhảy thời gian trong cùng set. Không fade đen/trắng, không title/end card.
- **Mỗi video 1 "chiêu" transition riêng**, không lặp công thức: wipe sáng, zoom-through mắt, morph list→wheel, lighting dissolve ngày→đêm→ngày, overlay/double-exposure, phone UI, infographic toàn màn hình, dashcam overlay, map-overlay, tunnel-vision oval.
- ASL: Oct ~3,3–4,3s; Nov–Dec ~2,3–3,2s. Video 1 set được phép long take 6–15s. Quy luật: **số set càng ít → shot càng dài**.
- Staging: nhân vật chính cao 2,6–4,7 đầu trong khung, đầu là bề mặt sáng nhất; deep focus 139/164 shot; foreground prop ~1/3 shot MS/CU; prop cầm tay ~1 đầu.

### 4.4. Nhân vật

- Cao **2,4–3,8 đầu, tâm ~3,0–3,3** (3,5 của mromidev là trần, không phải mức thường). Đầu H/W **0,82–1,0** (thường ~0,9–0,93). Đầu rộng medium-wide 15–19% khung; medium gần/2-shot 21–39%; close-up 30–47%; extreme close-up 50–83% hoặc crop nửa mặt.
- Thân 1,3–1,9 đầu + chân ~0,8 đầu (repo) — cùng tổng với mromidev nhưng dáng khác (thân dài hơn, chân ngắn hơn). Chân là nét đơn co giãn theo tư thế; đo tỉ lệ chỉ trên frame full-body đứng thẳng. Đầu egg có hàm, superellipse 2,0–2,8, tilt 3–8°, mũ lệch 5–15°.
- Mặt **trắng sáng `#fdf9f6`**, luôn sáng nhất khung (V median ~0,97 mọi điều kiện sáng), viền mực nâu-đen ~3–4px medium, ~5–8px close-up. Mắt = 2 chấm tròn đen (hoặc nửa mí), cách nhau ~0,26W. **Không blush, không catchlight.** Miệng = đường cong/nét ngang nhỏ, rộng 10–15% HW, **đứng yên khi nói** (đo 30fps). Mũi không vẽ. Tay/chân nét đơn, bàn tay chấm/blob, không ngón tay. Lông mày 2 gạch wedge dày.
- **Costume = identity (luật tuyệt đối):** đổi mũ/áo là đổi người. Mặt các nhân vật gần như cùng một khuôn — chỉ tóc/mũ/áo phân biệt. Không hai nhân vật cùng costume trong một video. Mũ là marker phe/nhân vật mạnh nhất. Màu mặt cũng làm identity (mặt tím = phản diện). Đám đông = nhiều billboard nhỏ lặp lại.
- **Biểu cảm swap cả mặt** (mắt + mày + miệng) giữa 2 frame, không morph, **không lip-sync**. Có thể đổi chỉ mắt. Hiệu ứng vẽ tay đi kèm: giọt mồ hôi, khói bốc đầu, mắt đỏ phát sáng. Chớp mắt hiếm (4 frame half/shut/shut/half, cách 0,5–2,3s).
- Ngoại lệ có chủ đích chỉ ở hero moment 1 shot/video: mặt tím phản diện, mắt đỏ phát sáng, mặt shaded chi tiết có mống mắt + highlight (sniper), miệng há to có răng khi hét. Nhân vật nữ: marker = tóc + áo, không vẽ khác khuôn mặt.
- **Dàn cast Việt đã có:** 19 ID trong `charparts.ts` (`buoi`, `sonha`, `phap`, `tho_vn`, `bac_tu`, `co_lan`, `ba_nam`, `ong_bay`, `teo`, `bi`, `mai`, `hung`, `lan_anh`, `sep`, `shipper`, `co_giao`, `chu_bv`, `tho_xe`, `pvm_host`), tổng 40 nhân vật — kiểm chứng thay vì tạo mới. Mỗi nhân vật Việt cần 1 costume signature không trùng ai. Không tải nhân vật 3D có sẵn; chỉ prop Polyfork/CC0/CC BY, không NC, không push `.glb`.

### 4.5. Thế giới & bối cảnh

- Set 3D low-poly phẳng có phối cảnh thật, mảng màu phẳng + đường vẽ 3–5px ở 1080p, không texture ảnh/normal/displacement/grain. Trộn 2D + 3D low-poly trong cùng video được phép (ruồi game 3D, xe 3D) — nhưng người chính luôn là billboard 2D.
- **Set custom theo từng video** — grocery/downtown chuẩn xuất hiện 0 lần trong 15 video sâu; hai kit đó chỉ là bối cảnh của video cụ thể. Tái dùng chỉ trong cùng video hoặc gag prop xuyên video.
- Kits Việt đã có (`vn_props.tsx` 14 món, `vn_architecture.tsx`, `vietnam_modern`, `vietnam_early_20c`) dùng làm **nguyên liệu**, không bê nguyên 1 kit làm set cho mọi video. Bối cảnh Việt: đường phố đủ bó vỉa/vạch kẻ/quán trà đá/cột điện/xe di chuyển; phòng 3,6–3,8m; cửa hàng hốc sâu thật; biển hiệu đúng ngôn ngữ & thời đại.
- **Chữ trong set (diegetic text) là một lớp kể chuyện riêng** — phải đọc được, là manh mối (biển "EVERMORE live forever*", "DAYS SINCE LAST CRASH 7 → 0", báo "The Red Mesa Herald"...), đổi được ngay trong shot. Overlay diegetic found-footage được phép: dashcam "● REC...", tunnel-vision, phone UI đọc được. Split-screen chỉ 1 lần — dùng tiết kiệm.
- Trời gradient 4 stop theo độ cao (ngày `#3e7fd2` → `#b8d0ec`; hoàng hôn `#ffc47c` → `#8a6f8a`); mây vệt/blob/puff phẳng 2–3 ellipse; đêm gradient tím + trăng đĩa tròn + sao. Không mây 3D thể tích, không skybox ảnh thật.
- **Haze là công cụ tách lớp chính** (vật xa nhạt dần, mất bão hoà; fog 25→420m ngày, 20→360m hoàng hôn). **Luôn có 1 lớp tiền cảnh** — thường là prop kể chuyện. **DOF blur thật chỉ close-up/macro, ~10–25% thời lượng.** Nước gradient theo độ sâu; mưa vạch trắng nghiêng vẽ tay.
- Đèn là prop kể chuyện (bóng đèn treo + chùm sáng nón, neon đỏ casino, lửa trại hắt cam...). Tối + spotlight tách lớp thay DOF. Vignette nhẹ được phép ở set tối.

### 4.6. Ánh sáng

- **Two-tone lighting:** bóng ngày cùng bề mặt Y ~0,49–0,52, giữ màu (không xám); bóng hoàng hôn Y 0,15–0,27, tím-xanh; tỉ lệ lit/shadow ~3,5:1; shadow L* 42–55; **bỏ đen thuần** (vùng tối có màu L* 16–22).
- Mặt nhân vật V median ~0,97 mọi điều kiện sáng, `toneMapped: false` → mặt trắng mọi sáng. Mặt phẳng là đúng (core/rim ±0,5 L*); cằm falloff 0–14% tuỳ điều kiện. Full tier `fChinK` sai ~17 L* — không dùng nguyên trạng.
- Bóng nhân vật = blob mềm dưới chân, **không phải lúc nào cũng có** (37/60 shot không bóng mặt đất). Không bóng cứng chi tiết.
- **Không SSAO.** GTAO theo mode (C-6). Specular chỉ trên kim loại. Ánh sáng vẽ tay được phép (tia nắng xiên, chùm sáng nón) — không cần volumetric thật.
- Hai tier F08: **Lite** (premium light + colour, AO tắt trên mặt) và **Full** (Lite + face shading theo sun mỗi frame + brush line weight + wedge brows + kính đen).

### 4.7. Chuyển động

- Nhân vật animate **on ones**, landing 0–3 frame trước từ thoại. Mặt đổi bằng swap 1 frame. Đi bộ: bob 3–7% chiều cao, lean 1–7°, bước 9–12 frame, chân bám đất, mặt vẫn frontal. Chớp mắt hiếm.
- Camera: hold thật <0,3px/frame ~10%, drift 24%, move 65% (ngưỡng mromidev); move ~6 lần/10s; glide tổng ~23 frame; whip 45–93px/frame kèm motion blur mạnh; impact kick 6–7 frame đổi dấu mỗi frame.
- Hiệu ứng ~3/4 shot, nhỏ (nửa dưới 2% khung). Không grain/lens artefact/shake. Nhân vật nhỏ vẫn bám đất bằng blob shadow hoặc phối cảnh sàn.

### 4.8. Caption + giọng Việt

- **Caption suốt video, ~1 caption/giây. 1 từ chiếm 65–75%**, 2 từ 15–30%, 3 từ hiếm, không bao giờ 4+, không bao giờ 2 dòng.
- Trắng đậm, sans-serif, viền đen ~2–3px + bóng đổ nhẹ, căn giữa, 1 dòng. Font Việt chốt: **Be Vietnam Pro Black 900**. **Tâm chữ cố định 70–71% chiều cao khung mọi video** (đo ~900 frame, median 0,706; repo `Video.tsx` "centre 70%" là đúng; ASS MarginV đúng ~520).
- Caption đổi từ **tức thì (hard swap)**, theo từ ±125ms; sau pause caption đi trước giọng ~90ms. Một typography, một vị trí cố định cả video.
- Ngắt cụm theo `|` — không tách từ ghép/tên riêng/số + đơn vị. Tô màu: nhân vật `#FFD43B`, địa danh `#4DABF7`, số liệu `#FF922B`. Beerwerd không check caption — caption Việt check bằng `gen_ricks_captions.py` + mắt.
- **Giọng chuẩn Bắc, một narrator duy nhất** (khác series dub Cheems đa giọng — không áp luật Cheems vào đây). Tốc độ **~4,9 âm tiết/giây**; tốc độ tiếng Anh 3,3–3,9 từ/giây không quy đổi trực tiếp. Giọng bắt đầu frame 1–4. TTS OmniVoice, chuẩn hoá tiếng Việt trước TTS, chia câu ≤16 từ, cắt lặng −58dB đệm 90ms. **Không speed-up, không pitch-shift** — lệch nhịp thì sửa text.
- Câu chốt cuối video: "kể cho tôi và mọi người nghe ở bình luận nhé" (chống reup + kêu gọi bình luận). Host voice `pvm_host` — không dùng đường dẫn Windows tuyệt đối `E:\Ommivoice\voices\pvm_host.wav`.
- Tiêu đề: 4–8 từ tiếng Việt, dưới 55–65 ký tự, không emoji, không in hoa toàn bộ, không `#shorts` trên tiêu đề.

### 4.9. Âm thanh

- **Master −14 LUFS** (đo −14,05→−14,11 cả kỷ nguyên), LRA hẹp 1,5–2,4. Mix mono trung tâm, một narrator, pause <0,5s, từ phủ 86–91% thời lượng.
- **BGM −15 dB dưới giọng** (khóa trong `pvm_voice.py`), cho phép −20 dB đoạn không lời. Số stem-level từ aud.json (19 video): bed 14,4–23,5 dB dưới giọng, median 19,8 — repo nằm trong dải. SFX đúng điểm, median ~−12 dB dưới giọng. Nhạc nền chạy liên tục.
- Không dùng AI generator cho âm thanh/hình ảnh (finn W05: Playwright + FFmpeg + faster-whisper + Pixabay/Mixkit).
- F0 narrator tiếng Anh median ~195–216Hz chỉ tham khảo, không áp cho giọng Việt.

### 4.10. Hậu kỳ

- **Post chain:** AO → Bloom → Ink → LensBlur → Tone → Colour → Grade → Noise → SMAA (finn K30, khớp mromidev). MSAA 4, grain tắt.
- **Ink:** ~3px ở 1080p, gần đen `#0b0a0c`, gần như không đổi theo khoảng cách, 74% cạnh hình học có viền. Layer NOINK cho billboard nhân vật, sky, mây, khói. Ink nhân vật plum `#241726`.
- **Grade ngày (mromidev đo):** median Y' 0,436 → 0,577; p99 0,78 → 0,89; colourfulness 66 → 86; bóng nhẹ hơn, xanh-tím, lit/shadow ~3,5:1.
- Không grain, không lens artefact, không shake. Palette: ink `#241726`, faces `#fdf9f6`, warm oranges/reds, teals/blues, creams, browns; complementary warm vs teal, không crushed black.
- **Chống reup 3 lớp:** watermark `PVM · @pvm219` + BrandMark3D trên đạo cụ hiện đại + OmniVoice −14 LUFS, cắt lặng −58dB, đệm 90ms, câu chốt bình luận.
- Thumbnail: không frame grab tối thô; text đậm + badge + branding.

### 4.11. Vòng kiểm chứng sau render

- Chạy Beerwerd checker: `measure.py <video> --out gauge-<tên> --shots <shot-starts-từ-timeline-Remotion>` rồi `compare.py`. **Luôn truyền `--shots`** — không để detector tự đoán. Việt hoá transcribe sang `vi`; ngưỡng wpm Anh không áp cho tiếng Việt.
- **Chấm bằng mắt bắt buộc** (`judged.md`, mỗi pattern một dòng), đặt stills cạnh frame gốc Ricks cùng loại shot để so.
- **Cấm lừa số đo:** "A bland build once passed 92% of the measured checks and still looked like another channel" — số đo không thấy nét vẽ/outline/shading/bối cảnh. **Mắt người mới là quyết định cuối.** Chỉ sửa 3 khác biệt lớn nhất mỗi vòng, render lại, đo lại, ghi bảng before/after.
- Gates trước render: `npm run gates` phải pass, không render khi gates fail.
- Vòng đo đầu tiên: video `03_piggly_wiggly_vi` — render trên máy bạn, đo, chấm, sửa 3 khác biệt lớn nhất, đo lại. **Chưa có video Việt hoàn chỉnh nào đi qua vòng render → đo → sửa này.**
- Đo thử đã có (shot parallax 10s): 11/20 chỉ số trong khoảng, 4/13 pattern đạt; tương phản 133 vs 165–201 (hình phẳng quá), tốc độ camera 3,9 vs 12,0–41,4 %/giây (push-in quá chậm), mở đầu camera ~đứng yên (Ricks mở đầu đã chạy), bóng bị nâng 67 vs 2–39 (đen thành xám).

### 4.12. Phân phối (số liệu kênh)

- Kênh 241 video: 152 Shorts + 89 long-form cũ. Shorts gồm 7 movie-clip, 101 meme-clip ngắn, **35 animated đúng format Ricks** (07/10–07/12/2026). Hiatus 67 ngày tháng 9/2026 và 2 tuần 23/11–05/12/2026.
- Tổng view 152/152 Shorts: **492.124.974** (playbook tự nhận 489,7M là đúng, +0,5%). Animated 35/35 = 331.159.608 (trung bình 9,46M); video cũ 117/117 = 160.965.366 (trung bình 1,38M). Subs 239K (khớp claim 236K). Chỉ **15/35 video >10M** (không phải 16/35); 13/15 siêu hit trong 55–67s (không phải 14/16).
- Nhịp cắt thay đổi theo thời gian: Oct 0–1 hard cut, ASL 4,2s; Nov–Dec cắt nặng 4–7, ASL 2,3–3,2s — nhưng không đồng đều (video 06/12 chỉ 1 hard cut, dissolve 91%).
- Chi tiết mới ở Dec: mặt shaded chi tiết hơn, nhân vật nữ rõ đầu tiên, phone UI đọc được, overlay chuyển cảnh.
- Tốc độ đọc tiếng Anh đo độc lập bằng faster-whisper: Railroads 216 từ, 3,309 từ/giây; Ancient Jar 235 từ, 3,627 từ/giây; CJ 3,65; _sUAX 4,01; t3OX 3,78. Beerwerd 3,3–3,9 là đúng.

### 4.13. Phương pháp đo rút ra (bài học)

- **Số cut máy sai cả hai chiều** — ffmpeg scene detection thổi phồng khi có whip/tilt nhanh và caption đổi chữ; detector frame-diff bỏ sót cut thật. Mọi hard cut phải kiểm chứng bằng tile/strip 10fps. Đếm shot từ frame 1fps cũng sai (dissolve dài 1s trông như hard cut ở 1fps).
- **Đo mặt bằng blob thr>200** là phương pháp chuẩn hoá (scanline max-run không ổn định theo pose; blob kiểm chứng độc lập khớp chính xác 100%).
- **Vận tốc camera bằng optical flow LK + RANSAC** đo được độ lớn, nhưng vị trí đỉnh biến thiên thật theo move — không ép thành hằng số.
- **Vị trí caption bằng detector chuyên biệt** (pixel trắng + pixel tối kề trong ±3px) trên ~900 frame cho median 0,706 cố định — ước lượng bằng mắt trên thumbnail/contact sheet nhỏ đo sai cả ba nguồn deep_A/B/C.
- **Miệng Ricks đo ở 30fps** (không phải 1fps): đứng yên khi nói, chỉ đổi khi swap cả mặt.
- **Transcript bằng faster-whisper** để đo tốc độ đọc thật thay vì tin số tự nhận.
- Cơ chế code phải mở ra xem, không tin docstring: `cameraLivingOffset` zoom-in 3,6% mà solver không thấy; docstring `motion_helpers.ts:42` sai 2/3 con số; 3 curve grade ngày chỉ 1 live; timeline stale sinh bởi chunker bản cũ; gates đo mà không đặt ngưỡng thì không enforce gì cả.

---

## 5. Còn mở

### 5.1. Phase 0 — 4 quyết định chờ bạn chốt (Antigravity không được tự quyết)

- **Q1 — Nhịp cắt mặc định (C-17/C-27):** nhịp Oct làm mặc định (0–1 hard cut, ASL ~4,2s, nhịp nhanh chỉ ở cao trào) hay nhịp Nov–Dec làm chuẩn hiện tại (4–7 hard cut, ASL 2,3–3,2s)? Đề xuất trong checklist: **nhịp Oct làm mặc định**.
- **Q2 — GTAO (C-6):** theo mode (toon `False`, PBR `True`; AO post-chain bật + skip mặt trắng).
- **Q3 — PBR (C-4):** quarantine PBR, Blender chỉ shot hero.
- **Q4 — Skill thứ hai `rick-style-short/` (C-14):** quarantine/legacy.

### 5.2. Mục chưa xác minh được ([CHƯA XN])

- **Vị trí đỉnh vận tốc camera (C-13):** [CHƯA XN] vĩnh viễn — đỉnh biến thiên thật theo move, median ~50%; lựa chọn là quyết định Phase 0.
- **Engine thật của Ricks:** không đo/chứng minh được từ pixel bằng phương pháp hiện tại.
- **Tỉ lệ BGM/lời:** còn mở một nửa. Phía Ricks đã có số stem-level từ aud.json (bed 14,4–23,5 dB dưới giọng, median 19,8; caveat: aud.json không có phương pháp/script sinh ra nó). Còn cần đo tỉ lệ bed-under-voice trên 1 mix VN render thật để đóng hẳn; `public/bgm/` và `public/sfx/` không có trong repo nên phía repo chưa đo được.
- **Vị trí cài checker Beerwerd ngoài repo:** chưa xác minh (thư mục trong repo trống ở HEAD `428067e`).
- **Demucs tách stem:** cài thất bại (hết chỗ /tmp) — thử lại với `TMPDIR=~/workspace` cần phê duyệt riêng.

### 5.3. Việc chưa làm trong repo (cần quyết định/implement, chưa thực hiện)

1. Implement dissolve thật cho Remotion (C-10, BLOCKING).
2. Enforce cổng hard cut trong `qa_motion.py` và/hoặc `gates.ts` (C-30).
3. Sửa solver framing: fit theo `rx×F` từng nhân vật, tính cả mũ (C-36) và w/jaw (C-43); sửa bảng SINGLE (C-29) và `SINGLE_HW` trong `check_framing.ts`.
4. Sửa caption ASS: MarginV 420 → ~520 (C-33), Outline 9 → 2–3 (C-32), stroke in-engine 11px → ~5px, bỏ pop-in (C-50), thêm gate kiểm tra chunk.
5. Sửa chunker pack-to-max và sinh lại timeline stale 03–06 (C-45); chunk mục tiêu 1 từ đa số.
6. Sửa bảng DOF, mặc định `dof: 0` cho FS/WS/EWS (C-31); sửa luật DOF ~1/3 trong `pvm-environment-quality.md:8` (C-49).
7. Sửa bloom threshold/radius/intensity (C-40), tắt grain (C-41), dùng curve grade fitted (C-42).
8. Bỏ halo (C-53); bỏ catchlight Lite + Full (C-54); bỏ/giảm cel band mặt + sửa luật gradient 14% (C-55); bỏ viseme flap Lite + Full và gỡ đơn kê lipsync playbook:123 + 09:54 (C-56).
9. Sửa 4 video Việt: thêm transitions/dissolve (C-38), giảm MCU (C-39), xem lại độ dài video 05 (C-37), sửa tốc độ đọc video 02 (C-44).
10. Sửa cổng câu chuyện: S4 ≥3 bối cảnh + thêm trường `location` (C-52); mở whitelist overlay S7 (C-57); nâng cap S4 repeat 0,25 → ~0,40 (C-58); hạ floor S2 0,12 → ~0,05 (C-59); `beats.json` cho video 02–06.
11. Sửa docs/rules: cấm tiêu đề "Khoa học đằng sau..." (C-48), cấm "sách giáo khoa <40s" (C-46), quy tắc câu 8–16 từ (C-47), `estimate_timeline.py` SPS 6,1 → ~4,9 (C-51).
12. Sửa SKILL.md/discovery (C-15), trích 07/R/G01/G10/G11, nối checker + Việt hoá checker.
13. Quyết định quarantine PBR (Q3) và skill thứ hai (Q4).

---

## 6. File tham chiếu chi tiết

| File | Nội dung |
|---|---|
| `~/workspace/ricks-full-checklist/CHECKLIST_FULL_RICKS_VN.md` | Checklist đầy đủ 1533 dòng — số chuẩn, công thức, 59 xung đột + bằng chứng file:dòng (§11–§30) |
| `~/workspace/antigravity-ricks-consolidation-checklist.md` | Checklist củng cố cho Antigravity v2, 263 dòng — Phase 0–4 + Phụ lục A (C-25→C-59) |
| `~/workspace/ricks-channel-study/FULL_STUDY.md` | Nghiên cứu full kênh 241 video, 209 dòng |
| `~/workspace/ricks-channel-study/` | Dữ liệu: inventory/metrics/transitions CSV, deep_A/B/C, 152 video 360p, frames/sheets, pass6–pass17 |
| `~/workspace/ricks-conflict-audit/CONFLICTS.md` | Audit xung đột pass 1–2 |
| `~/workspace/your_files/Mromidev-Ref-Hoc-Tom-Tat.md` | Tóm tắt học từ mromidev |
| `~/workspace/ricks-checker-test/gauge-test-shot/report.md` | Đo thử Beerwerd checker trên shot parallax 10s |
| `~/workspace/user/files/finn-x-blender-mcp.md` | Nguồn gốc repo (Finn Ricks studio) |
| `~/workspace/user/files/blender-3d-prompts.pdf` | Thư viện prompt Blender (G02–G09) |


---

# PHẦN B1 — NGUYÊN VĂN: CHECKLIST_FULL_RICKS_VN.md

> Nguồn: `~/workspace/ricks-full-checklist/CHECKLIST_FULL_RICKS_VN.md` (1533 dòng)

# CHECKLIST FULL — Làm video giống Ricks Clips nhất, chủ đề Việt Nam

**Ngày viết:** 12/12/2026 — pass 2 của goal "Tự động xem Ricks Clips và kiểm tra xung đột skill" (`goal_0ee7526117ea`).
**Pass 3 (12/12/2026):** đã đối chiếu với `FULL_STUDY.md` (file tổng hợp cuối, về 12/12/2026) — xem §15. Tìm thêm **3 xung đột mới (C-25 → C-27)** + sửa 4 con số + **giải quyết dứt điểm vị trí dọc caption** (đo lại trực tiếp trên ~900 frame). Quy tắc dừng **CHƯA đạt** (pass 2 tìm 8 mới, pass 3 tìm 3 mới) — cần pass 4 sau khi xử lý C-25→C-27.
**Pass 4 (12/12/2026):** xử lý các mục [CHƯA XN] còn lại ở §13 — xem §16. Tìm thêm **1 xung đột mới (C-28: bảng duration playbook đếm sai)** + **giải quyết dứt điểm chiều ngược C-14** (0 kết quả cả hai chiều) + ghi rõ phương pháp đo tốc độ đọc Anh và vận tốc camera cho lần sau. Quy tắc dừng **VẪN CHƯA đạt** (pass 4 tìm 1 mới) — cần pass 5 và pass 6 đều bằng 0 mới đủ hai lượt liên tiếp.
**Pass 5 (12/12/2026):** hướng MỚI — kiểm tra CODE repo có thực hiện đúng các đáp án đã chốt không (đọc code, không đoán từ tên file) — xem §17. Tìm thêm **6 xung đột mới (C-29 → C-34: bảng SINGLE đặt đầu quá to, cổng hard cut không được enforce, DOF cInf sai + bật mọi shot, viền caption dày 2–4 lần, ASS MarginV=420 đặt caption thấp hơn đáp án chốt, ink nhân vật 2,8% dày hơn số đo)** + **giải quyết dứt điểm mục kiểm chứng mở của C-6 (AO post-chain CÓ skip mặt trắng trong code)** + rà lại C-25/C-26/C-27 đều còn đứng. Quy tắc dừng **VẪN CHƯA đạt — bộ đếm reset** (pass 5 tìm 6 mới) — cần pass 6 và pass 7 đều bằng 0 mới đủ hai lượt liên tiếp.
**Pass 6 (12/12/2026):** kiểm chứng các claim pass 5 bằng bằng chứng thực (render still thật, đo view YouTube trực tiếp, transcribe Whisper thật) + xử lý các [CHƯA XN] còn đo được — xem §18. Tìm thêm **2 xung đột mới (C-35: quy tắc "dài >70s → tụt view" bị dữ liệu bác; C-36: cùng một size, mặt render ra to nhỏ khác nhau tùy mũ nhân vật)** + **SỬA C-29** (render thật cho thấy mặt MS chỉ ~37%, không phải 46% — 46% là hộp mũ, không phải mặt) + **giải quyết dứt điểm 2 mục [CHƯA XN] lớn (tốc độ đọc tiếng Anh 3,32/3,63 từ/giây — Beerwerd ĐÚNG; số view/sub playbook — đo trực tiếp 138/152 video)** + rà lại C-30/C-31/C-32/C-33/C-34 đều còn đứng (chỉ sửa 1 trích dẫn dòng: cổng hard cut ở `pvm-production.md:10`, không phải `:6`). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm reset** (pass 6 tìm 2 mới) — cần **pass 7 = 0 VÀ pass 8 = 0** mới đủ hai lượt liên tiếp.
**Pass 7 (12/12/2026):** spot-check pass 6 + rà lại C-35/C-36 + 2 hướng mới (video Việt trong repo vs đáp án chốt; post chain + grade + faceLight) + lấp 14 video thiếu view — xem §19. Tìm thêm **6 xung đột mới (C-37: video 05 quá ngắn 24,45s; C-38: 4 video Việt nối mọi shot bằng hard cut, tốc độ cắt 9–12/phút; C-39: lạm dụng MCU, mặt render 47–67% vượt trần close-up 47%; C-40: bloom threshold 0,92 < 1,0; C-41: grain bật 0,035 trong khi đáp án chốt "grain tắt"; C-42: grade ngày live gần như identity ở midtone, curve fitted khớp số đo Ricks thì nằm chết trong code)** + **sửa giải thích k-factor ở §18.1 và bảng C-36 ở §18.5** (pass 6 dùng k≈1,06 sai số học/cơ chế; k đúng ≈1,106 — kết luận C-29/C-36 không đổi, giá trị tuyệt đối dịch lên ~+2 điểm) + **đóng dứt điểm phần tổng view của C-28 (152/152 video = 492.124.974, playbook 489,7M ĐÃ XÁC NHẬN)**. Quy tắc dừng **VẪN CHƯA đạt — bộ đếm reset** (pass 7 tìm 6 mới) — cần **pass 8 = 0 VÀ pass 9 = 0** mới đủ hai lượt liên tiếp.
**Pass 8 (12/12/2026):** đo luma mặt Ricks + vận tốc camera bằng optical flow + kiểm tra C-36/C-38 + render thật video 05 — xem §20. Tìm thêm **1 xung đột mới (C-43: solver không tính SHAPES w/jaw — mặt render to hơn công thức C-29/C-39 tới ~7 điểm, cùng size vẫn khác nhau theo nhân vật dù không đội mũ)** + **đóng dứt điểm mục mở §19.5 (mặt Ricks phẳng là đúng — Lite đúng mặc định)** + **giải quyết một nửa [CHƯA XN] vận tốc camera (độ lớn đo được; vị trí đỉnh vẫn chưa ngã ngũ)** + xác nhận C-36/C-38 vẫn chưa sửa (repo HEAD không đổi) + kiểm chứng C-39 bằng render thật (mặt 70,6–72,4%, tệ hơn ước tính pass 7). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm reset** (pass 8 tìm 1 mới) — cần **pass 9 = 0 VÀ pass 10 = 0** mới đủ hai lượt liên tiếp.
**Pass 9 (12/12/2026):** rà lại đáp án dùng công thức thiếu w/jaw (C-29/C-36/C-39) + đo vận tốc camera thêm 2 video + xác nhận C-37/C-40/C-41/C-42 + rà nốt [CHƯA XN] (t3OX, âm thanh, engine) + kiểm chứng công thức C-43 bằng 2 still hung mới — xem §21. Tìm thêm **0 xung đột mới** + **sửa bảng C-36** (chênh MS 10,8 → 13,9 điểm; đáp án "fit theo mặt" chưa đủ — phải fit theo chiều rộng vẽ tối đa rx×F) + **sửa ước tính C-39 tăng** (MCU 05 sep cuối key 72,4% đúng bằng render thật) + **giải quyết nguyên nhân low view t3OX** (hư cấu + kết buồn + tiêu đề trừu tượng; lỗi reach, không phải từ chối) + **chuẩn hoá phương pháp đo mặt: blob thr>200** (số pass 8 70,6/72,4% thực chất là scanline; blob cho 71,9/73,5%) + công thức C-43 vẫn thiếu hệ thống ~+5% (4/4 still, 2 nhân vật) — phần dư chưa rõ nguyên nhân, giả thuyết tilt đã bị bác. Quy tắc dừng **CHƯA đạt — bộ đếm BẮT ĐẦU** (pass 9 = 0, lượt 0 đầu tiên) — cần **pass 10 = 0** nữa mới đủ hai lượt liên tiếp.
**Pass 10 (12/12/2026):** lượt xác nhận — quét tổng thể theo hướng chưa làm (đọc kỹ từng dòng `pvm-production.md`/`pvm-style.md`, W01–W09, kiểm tra đầy đủ video 02 + rà lại 03/04/06) + thử ngã ngũ các [CHƯA XN] còn lại bằng estimator mới — xem §22. Tìm thêm **4 xung đột mới (C-44: video 02 đọc 4,33 từ/giây vượt F02; C-45: caption chunk 3–4 từ là đa số, ngược phân phối Ricks; C-46: lệnh cấm "giải thích sách giáo khoa <40s" dựa trên chẩn đoán sai về CJ/_sUAX; C-47: quy tắc "câu 8–16 từ" quá hẹp so với câu Ricks 3–24 từ)** + **sửa claim pass 7 §19.4** ("caption chunk max 3" là SAI — CAPS [0,3] = 4 từ) + **mở rộng C-38/C-39/C-31 sang video 02** + **C-13 chốt [CHƯA XN] VĨNH VIỄN** (đỉnh vận tốc biến thiên thật theo move, median ~50%, IQR 40–60% — không phải nhiễu estimator) + **loại trừ bloom/grain/lens blur khỏi phần dư C-43** (render tắt từng cái một, blob không đổi) + **xác minh độc lập số blob pass 9 (khớp chính xác 100%)** + Demucs cài thất bại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm RESET** (pass 10 tìm 4 mới) — cần **pass 11 = 0 VÀ pass 12 = 0** mới đủ hai lượt liên tiếp.
**Pass 11 (12/12/2026):** đọc kỹ `check/*.ts`, `qa_*.py`, `Video.tsx` toàn bộ, `captions.ts`, `timeline.py`, `gen_ricks_captions.py`, `estimate_timeline.py`, `pvm-content-safety/publishing/environment-quality.md` + thí nghiệm nhắm trúng phần dư C-43 + transcribe lại CJ/_sUAX — xem §23. Tìm thêm **5 xung đột mới (C-48: Title Test cấm "Khoa học đằng sau..." trong khi chính Ricks dùng tiêu đề đó; C-49: env-quality đòi DOF ~1/3 cảnh, đúng lỗi C-20 đã giết; C-50: ASS caption pop-in 94→100%/70ms ngược hard-swap; C-51: estimate_timeline SPS mặc định 6,1 vs giọng Việt 4,9 âm tiết/giây; C-52: S4 yêu cầu ≥3 bối cảnh trong khi Ricks có video 1 set và Stage không có trường location — gate đo ra 'unknown')** + **GIẢI QUYẾT DỨT ĐIỂM phần dư C-43 (~+5%)** (cơ chế: `cameraLivingOffset` — fovScale 0,965 + dx — mà solver không tính tới; docstring "≤2% FOV creep / ≤1,6cm sway" sai: thực tế 3,5% / 2,0cm) + rà lại C-44→C-47 đều còn đứng (transcribe lại CJ/_sUAX bằng faster-whisper: 3,65 / 4,01 từ/giây; câu gộp 5 video 47/86 = 55% trong 8–16 từ) + kiểm chứng `check_env_metrics` và `qa_motion` trên video Ricks thật (12/12 frame PASS; CJ PASS 6/6 — không xung đột) + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm RESET** (pass 11 tìm 5 mới) — cần **pass 12 = 0 VÀ pass 13 = 0** mới đủ hai lượt liên tiếp.
**Pass 12 (12/12/2026):** thí nghiệm halo (đo profile luma/B-R trên frame Ricks thật + still repo f270 + tính vignette) + rà lại C-48→C-52 (chạy lại probe `checkStory` thật trên video 05) + kiểm chứng cách giải phần dư C-43 của pass 11 bằng đại số độc lập + đọc nốt `tools/` (sbs/sheet/stills), `look.ts`, `premium.ts`, `faceLight.ts` (Lite + Full) — xem §24. Tìm thêm **1 xung đột mới (C-53: halo phát sáng sau lưng mọi nhân vật, luôn bật, không có trong Ricks — nền Ricks phẳng ±3 điểm cạnh đầu, không có glow)** + **mở rộng C-52 sang video 02** (cả 5 video 02–06 đều thiếu trường `location`; chỉ template + v2 có) + **kiểm chứng cách giải C-43: ĐÚNG** (dx/dy/roll/fovScale tính lại khớp từng số; docstring sai 2/3 nhưng kết luận giữ gates vẫn đúng) + **đo thêm cằm mặt Ricks (0–14% falloff) — Full tier sai cằm ~17 L*, ghi chú sửa đánh giá Full, không đếm thành C mới** + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm RESET** (pass 12 tìm 1 mới) — cần **pass 13 = 0 VÀ pass 14 = 0** mới đủ hai lượt liên tiếp.
**Pass 13 (12/12/2026):** đo flat-field (macro/ground/cookie) + pool gain 0,08 bằng render A/B tắt từng knob + rà lại C-53 độc lập + đọc nốt `chars/rig.tsx`, `chars/charparts.ts`, `timeline.ts` 03/04/06 — xem §25. Tìm thêm **3 xung đột mới (C-54: mắt 'wide'/'dot' có chấm catchlight trắng, ngược luật "không catchlight"; C-55: cel band trên mặt làm vành mặt tối hơn rim Ricks ~2 lần; C-56: miệng flap 10Hz khi nói, ngược luật "không đổi miệng theo lời thoại")** + **đóng dứt điểm 2 [CHƯA XN] của pass 12 — cả hai đều KHÔNG phải xung đột** (flat-field macro/ground/cookie chỉ ±1–2 luma; pool gain 0,08 cho dome +2–4 luma trên tường, nhỏ hơn biến thiên tự thân tường Ricks) + **C-53 còn đứng** (đo lại profile khớp pass 12 chính xác) + **blush đã loại** (code vẽ nhưng alphaTest giết, đo a* +0,0) + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm RESET** (pass 13 tìm 3 mới) — cần **pass 14 = 0 VÀ pass 15 = 0** mới đủ hai lượt liên tiếp.
**Pass 14 (12/12/2026):** đo miệng Ricks ở 30fps (2 mẫu, 210 frame) để kiểm chứng C-56 + rà lại C-54/C-55 độc lập + đọc nốt `look/look.ts`, `look/premium.ts`, `check/check_framing.ts`, `check/gates.ts`, `camera.ts` SINGLE, `02/timeline.ts` — xem §26. Tìm thêm **0 xung đột mới** + **C-56 XÁC NHẬN BẰNG SỐ ĐO** (miệng Ricks đứng yên trong lúc nói, chỉ đổi khi swap cả mặt — từ "luật-vs-code" thành "số đo-vs-code") + C-54/C-55 còn đứng (đo lại cel band khớp pass 13; xem lại crop mắt catchlight) + ghi nhận 2 gap không thành C mới (SIGN gate chết vì SIGNS rỗng; jitter reference 0,15–0,8px không có nguồn trong repo → [CHƯA XN] mới) + định lượng thêm cho C-29 (cổng SIZE sẽ báo sai shot MCU/CU đúng chuẩn và bỏ qua mặt MCU quá to của C-39 — đã ghi nhận ở pass 11, không đếm mới) + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **CHƯA đạt — bộ đếm BẮT ĐẦU** (pass 14 = 0, lượt 0 đầu tiên) — cần **pass 15 = 0** nữa mới đủ hai lượt liên tiếp.
**Pass 15 (12/12/2026):** lượt xác nhận cuối — đọc kỹ `check_logic.ts`, `check_assets.ts`, `check_story.ts` (rà lại sau C-54→C-56), `core/staging.ts`, `core/clock.ts` + đo jitter bằng đúng metric `check_framing.jitter()` trên 2 shot sạch + đo lại miệng Ricks trên Ancient Jar + đo S4 repeat-ratio trên CJ 1fps — xem §27. Tìm thêm **2 xung đột mới (C-57: whitelist S7 chỉ cho Caption/StoryHUD/Watermark, cấm dashcam/map-overlay/tunnel-vision mà Ricks dùng; C-58: cap S4 repeat 0,25 bị video Ricks thật vượt — combo dominant của CJ 29–35%)** + **GIẢI QUYẾT [CHƯA XN] jitter** (nguồn số tìm thấy ở finn K08; đo trên 2 shot sạch đều trong dải tham chiếu: jitter 0,21–0,53px, accel 0,34–1,07) + **C-56 xác nhận độc lập lần 2 trên Ancient Jar** (miệng đứng yên 80 frame thoại liên tục, chỉ scale theo push-in) + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm RESET** (pass 15 tìm 2 mới) — cần **pass 16 = 0 VÀ pass 17 = 0** mới đủ hai lượt liên tiếp.
**Pass 16 (12/12/2026):** rà lại C-57/C-58 độc lập + đo S6 caption-overlap trên video Ricks thật + đo S2 với prop nhỏ nhất (quả cầu đồng Ancient Jar) + đọc nốt `core/motion_helpers.ts`, `tools/` còn lại — xem §28. Tìm thêm **1 xung đột mới (C-59: S2 floor 12% chiều cao bị quả cầu đồng vượt — max ~8,4% ngay cả close-up)** + **GIẢI QUYẾT [CHƯA XN] S6** (nhất quán với Ricks ở tỉ lệ điển hình — không phải xung đột, biên mỏng: max cửa sổ 5s đúng 60%, không vượt) + **C-57/C-58 còn đứng** (CJ đếm lại khớp 100%; PL xác nhận ví dụ thứ hai: take mở đầu ~11–12s = 28–31%) + **mở rộng C-56 sang route Blender** (playbook:123 + 09:54 kê lip-sync; tool dormant) + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **VẪN CHƯA đạt — bộ đếm RESET** (pass 16 tìm 1 mới) — cần **pass 17 = 0 VÀ pass 18 = 0** mới đủ hai lượt liên tiếp.
**Pass 17 (12/12/2026):** rà lại C-59 độc lập + đo S1 với prop nhỏ nhất (quả cầu đồng Ancient Jar, 5 beat, 110 khung @10fps, transcript word-level) + đọc nốt code còn lại (stickman_rig.mjs, chars_full/, tools/ còn lại, .agents/rules/) — xem §29. Tìm thêm **0 xung đột mới** + **GIẢI QUYẾT [CHƯA XN] S1** (nhất quán với Ricks — bóng hiện 77–100% trong mọi beat bóng, trên floor 60%) + **C-59 còn đứng** (spot-check khớp pass 16: bóng max 8,4–8,6% < 12%) + mở rộng C-54/C-56 sang tier Full, C-55 chỉ Lite (không đếm mới) + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời vẫn mở). Quy tắc dừng **CHƯA đạt — bộ đếm BẮT ĐẦU** (pass 17 = 0, lượt 0 đầu tiên) — cần **pass 18 = 0** nữa mới đủ hai lượt liên tiếp.
**Pass 18 (12/12/2026):** lượt xác nhận cuối — quét lại toàn bộ checklist + repo theo hướng chưa làm (liệt kê 1.191 file, đọc nốt file chưa từng mở: `CATALOG.md`, `library/CHARACTERS.md`/`ENVIRONMENTS.md`, `sets/pudding_guy.md`, `references/golden/` + 8 still Ricks, `reference/celyxi/sheet0.jpg`, dữ liệu nghiên cứu cũ của repo `reference/ricks-study/data/` — stats/trans/aud/sfx_desc/pass2.json, scripts.txt — + toàn bộ timeline l01/v2/s03–s06) + spot-check 6 đáp án đã chốt + rà lại S1/B4 bằng mắt trên `pass17/sheet_b3.png` — xem §30. Tìm thêm **0 xung đột mới** + **GIẢI QUYẾT MỘT PHẦN [CHƯA XN] tỉ lệ BGM/lời** (aud.json: bed 14,4–23,5 dB dưới giọng, median 19,8, n=19 — repo −15 dB + ducking nằm trong dải, không thành xung đột; phương pháp aud.json chưa có tài liệu, phía repo chưa đo được vì `public/bgm/` không có trong repo) + **mở rộng phạm vi C-45** (l01 bản b: chunk 4 từ 85–94%, max 5; v2 tới 14 từ; s03–s06 tới 12 từ) + **mở rộng C-38/C-31** (l01/s03–s06 toàn hard cut, 0 `TRANSITIONS`, 0 `dof:`; v2 có `TRANSITIONS` wipe/time_skip, 0 dissolve, đã wire vào `Video.tsx:286`) + **C-47 càng vững** (scripts.txt 19 script/263 câu: chỉ 39,5% trong 8–16 từ) + Demucs KHÔNG thử lại ([CHƯA XN] BGM/lời còn một nửa mở — cần đo trên mix VN render thật). Quy tắc dừng **ĐÃ ĐẠT — DANH SÁCH CHỐT** (pass 17 = 0 VÀ pass 18 = 0, hai lượt liên tiếp không tìm ra xung đột mới). Danh sách cuối **59 xung đột (C-1 → C-59)**.
**Repo đích:** `PVM-05/Vietnam-Animated-Kits`, HEAD `428067e` (11/12/2026).
**Nguồn viết checklist này:** file thô nghiên cứu kênh (chưa có `FULL_STUDY.md` tổng hợp cuối):
- `~/workspace/ricks-channel-study/deep_A.md` — 5 video đầu kỷ nguyên animated (07–17/10/2026), đo 30fps + kiểm chứng strip 10fps.
- `~/workspace/ricks-channel-study/deep_B.md` — 5 video giữa kỷ nguyên (19/10–08/11/2026).
- `~/workspace/ricks-channel-study/deep_C.md` — 5 video cuối kỷ nguyên (15/11–07/12/2026), có đo LUFS.
- `~/workspace/ricks-channel-study/metrics.csv` — đo nhanh 152 video đã tải (thời lượng, fps, mean diff, still share, luma).
- `~/workspace/ricks-channel-study/transitions.csv` — đếm chuyển cảnh bằng detector trên 35 animated short.
- `~/workspace/ricks-channel-study/inventory.csv` + `inventory_shorts.csv` — toàn bộ kênh: 35 animated short (07/10–07/12/2026), còn lại là meme clip / movie clip / longform cũ.
- `~/workspace/ricks-channel-study/FULL_STUDY.md` — file tổng hợp cuối của nghiên cứu kênh (về 12/12/2026; pass 3 đối chiếu ở §15).
- `~/workspace/ricks-conflict-audit/CONFLICTS.md` — audit 16 xung đột (C-1 → C-16) + 8 thiếu sót (M-1 → M-8).
- `~/workspace/antigravity-ricks-consolidation-checklist.md` — checklist củng cố Phase 0–4 (checklist này KHÔNG viết lại phần đó, chỉ bổ sung và sửa những chỗ dữ liệu mới làm thay đổi kết luận).

**Quy ước nguồn trong checklist này (đọc kỹ trước khi dùng):**
- **[ĐO]** — số đo trực tiếp từ video Ricks thật (deep_A/B/C, metrics.csv, transitions.csv). Đây là chuẩn cao nhất.
- **[REPO]** — quy tắc đã có trong repo / tài liệu finn / mromidev / Beerwerd. Chỉ dùng khi đã đối chiếu với [ĐO].
- **[CHƯA XN]** — chưa xác minh được từ file thô hiện có. Không được coi là luật; cần đo thêm.
- **[VN]** — quy tắc Việt hoá (do repo đặt ra, không phải của Ricks gốc).

**Nguyên tắc nền (không đổi):** nhân vật là **billboard 2D frontal trong thế giới 3D low-poly phẳng vẽ tay**. Không PBR, không HDRI, không texture ảnh chụp, không model high-poly, không nhân vật 3D thật. Engine thật của Ricks **không chứng minh được từ pixel** — chỉ chứng minh được cách dựng/look; repo dùng Remotion/Three.js làm route chính vì mromidev đã chứng minh look này làm được trọn vẹn bằng Three.js/Remotion.

---

## 0. Bảng số chuẩn tổng hợp (dùng làm thước đo cho mọi video VN)

| Hạng mục | Số chuẩn | Nguồn |
|---|---|---|
| Thời lượng | Mục tiêu **56–66s**; thực tế 31–78s, trung vị **60s** (35 animated short) | [ĐO] inventory_shorts.csv |
| Số shot / video | Oct ~15–17; Nov–Dec **19–26** | [ĐO] deep_A/B/C |
| Độ dài shot trung bình (ASL) | Oct ~3,3–4,3s; **Nov–Dec ~2,3–3,2s**; video 1 set có long take 6–15s | [ĐO] deep_A/B/C |
| Hard cut / video | Oct **0–2** (thường 0–1); Nov–Dec **1–7** (trung bình ~4–5); cụm nhanh nhất 3 cut/2,1s | [ĐO] deep_A/B/C (kiểm chứng tile) |
| Tỉ lệ dissolve | **65–100%** số lần đổi cảnh, thường ~80–90% (detector: trung bình ~0,90) | [ĐO] deep_A/B/C + transitions.csv |
| Độ dài dissolve | Nhanh **3–6 frame (~0,1–0,2s)** là chuẩn; dài **15–30 frame (~0,5–1s)** chỉ thấy ở video Oct | [ĐO] deep_A/B/C |
| Camera di chuyển | **~91–97%** thời gian ở video giữa–cuối kỷ nguyên; **video Oct đầu chỉ ~65–80%** (WbRd 70–75%, eSR 75–80%, PL 65–70%, PLe 65–70%; CJ ~90% là ngoại lệ) — xem §15 pass 3. Still 3–9% (10fps); `still_share_2` = 0,0 ở 30/35 video (5 video còn lại 0,8–1,3%) | [ĐO] deep_A/B/C + metrics.csv |
| Nhân vật (mid-shot) | Đầu rộng **15–19%** khung (medium-wide); medium gần / 2-shot **~21–39%**; close-up **30–47%**; cao **2,4–3,8 đầu**, thường ~3,0–3,3 (đầu 2,4 là Railroads f0047, chân bị foreground che — khoảng sạch khi đứng thẳng ~2,5–3,8); đầu H/W **0,82–1,0** (thường ~0,9–0,93) | [ĐO] deep_A/B/C (sửa pass 3 — xem §15) |
| Caption | **1 từ/lần hiện** là chuẩn (1,22–1,35 từ/mẫu 1fps); 2 từ 15–30%; 3 từ hiếm; ~1 caption/giây | [ĐO] deep_A/B/C |
| Âm lượng | **−14,05 → −14,11 LUFS** integrated, LRA 1,5–2,4 | [ĐO] deep_C (5 video, ffmpeg loudnorm) |
| Độ sáng | Luma trung bình 61,2–154,7, độ lệch chuẩn **45,1–71,8** (cao nhất DEe0 71,8; thấp nhất R-mWV 45,1) | [ĐO] metrics.csv (sửa pass 3 — xem §15) |
| FPS / khung hình | **1080×1920, 30fps** (cả 35 animated short) | [ĐO] inventory + metrics.csv |
| Chuyển động khung hình | mean diff 2fps **22–42** (video càng nhanh càng cao; CJ 10,21 median diff 30fps là cao nhất nhóm Oct) | [ĐO] metrics.csv + deep_A |

---

## 1. Kịch bản — công thức kể chuyện

### 1.1. Công thức arc (bất biến cả 15 video đã nghiên cứu sâu)
- [ ] **Hook 1 câu, 1,7–5 giây, là nghịch lý / hành động trông ngu ngốc / sự thật ngược đời.** Không intro, không nêu năm, không "ngày xửa ngày xưa". [REPO: F02]
- [ ] **3 loại hook:** (a) hành động lạ, (b) sự thật nghịch lý, (c) lời hứa có điều kiện. [REPO: F02]
- [ ] **Leo thang 3–6 beat:** làm điều trông ngu → bị cười → tệ hơn → hoá ra đúng → kẻ cười trả giá. [REPO: F02]
- [ ] **Beat "Wait, …?"** (ngạc nhiên) rồi **pivot "You see, …"** — [VN] dịch pivot thành **"Chuyện là…" / "Hoá ra…"**. Pivot chỉ xuất hiện **1 lần/video**, ở khoảng **55–75% thời lượng** (phần trả lời bắt đầu ở đó). [ĐO: Beerwerd profile; REPO: F02]
- [ ] **Payoff mỉa mai 1–2 câu cuối**, rồi **dừng 0,1–0,5 giây sau từ cuối** và hết video ngay ở frame cuối (không fade, không end card, không CTA). [ĐO: Beerwerd P142; REPO: F02]
- [ ] **Chuyện PHẢI là thật (ít biết).** Ricks có đúng 1 video hư cấu trong 35 animated — "Every Memory Has a Price" (t3OX, 26/10/2026, 78s) — và nó flop (652.851 view, thấp thứ 3 kỷ nguyên animated sau CJ 173K và uvpU0 356K); transcript xác nhận truyện hư cấu + kết buồn, phá cả trụ chuyện thật lẫn payoff mỉa mai (xem §21.4). Hư cấu không phải công thức — không bắt chước. [ĐO: transcript faster-whisper + inventory_shorts.csv]
- [ ] **Số liệu nhỏ, chính xác, tăng theo nhóm 3** ("grow in threes"). Không bịa số liệu. [REPO: F02 + quality gates berlified]
- [ ] **Không intro/logo/outro/CTA.** Mở đầu mọi thứ cùng lúc ở frame đầu (nhân vật + set + caption + giọng cùng xuất hiện). [ĐO: Beerwerd P141]
- [ ] **Một narrator duy nhất từ đầu đến cuối** (xem C-9). [ĐO: Ricks gốc; REPO: F02/mromidev]

### 1.2. Độ dài kịch bản [VN]
- [ ] Video chuẩn **56–66 giây ≈ 190–225 từ tiếng Việt**, tốc độ đọc **~4,9 âm tiết/giây** (đơn vị chốt — xem C-16). [REPO: playbook:20 + 02:28]
- [ ] Chấp nhận format ngắn **31–54 giây** khi chỉ có 1 set + long take (kiểu CJ 31s, PL 39s, PLe 45s) và format dài **68–78 giây** khi truyện cần (t3OXkhlI6NQ 78s). Không ép mọi video vào 56–66s. [ĐO: inventory_shorts.csv — 11/35 video nằm ngoài 55–67s]
- [ ] **Không dịch script Ricks rồi đọc lại.** Lấy công thức kể, viết chuyện mới về người Việt / lịch sử Việt / đời thường Việt. [VN]

### 1.3. Chủ đề Việt Nam [VN]
- [ ] Ưu tiên: lịch sử Việt (mode `CINEMATIC_HISTORY`), chuyện kỳ lạ có thật về người Việt, khoa học thường thức qua bối cảnh Việt, đời thường Việt (chợ, ngõ, quán trà đá, trường học, công sở).
- [ ] Mode `CINEMATIC_HISTORY`: dùng lời thề/khẩu lệnh có thật, kết **dư âm 1,5–2 giây + fade chậm, không cắt giật**. Đây là **lệch có chủ đích** khỏi chuẩn Ricks (Ricks kết ngay ở từ cuối, không fade) — chỉ áp cho mode lịch sử, không áp cho mode `WITTY_RICKS`. [VN — ghi rõ trong kịch bản khi dùng]
- [ ] Mỗi video có **1 set chính + 1–2 set phụ**; set chính lặp lại ở đầu và cuối (bookend, kiểu booth NY/Tokyo, sân rèn, phòng lab). [ĐO: deep_A/B/C]
- [ ] **1 gag prop / prop kể chuyện xuyên video** (kiểu lọ não, biển "DAYS SINCE LAST CRASH", vô-lăng có đinh). Prop này **được phép tái dùng qua nhiều video** (biển DAYS SINCE LAST CRASH xuất hiện ở aD73 15/11 rồi lại ở fRiuA 07/12, đổi màu đỏ → xanh lá). [ĐO: deep_C fRiuA §f]
- [ ] Có **1 shot infographic/diagram toàn màn hình** khi cần giải thích cơ chế: lưới số, bản đồ, blueprint, bảng liệt kê — camera push chậm trên graphic 2D phẳng, không nhân vật, dài 4–6 giây. [ĐO: deep_B DEe0 (lưới số 6s, bản đồ 4s); deep_A PLe blueprint, WbRd blueprint]
- [ ] Nội dung màn hình trong set **được phép đổi ngay trong shot** (không cần cắt): màn hình GO → NO GO, biển số nhảy, đồng hồ ngày tháng nhảy 2026 → 2644. [ĐO: deep_C NpRAk; deep_B eSR; deep_C fRiuA biển số 0→1→15→30]
- [ ] Bảng beat kiểu berlified style 1 (chỉ lấy cấu trúc, không lấy số đo vì nguồn này không có số đo): hook → context → risk/warning → explanation bằng bản đồ → demonstration → consequence → summary → tease PART 2; thẻ cảnh báo đỏ/trắng cho đoạn nguy hiểm. [REPO: consolidation 1.6]

---

## 2. Camera — loại move, tốc độ, hold, chuyển cảnh

### 2.1. Loại move (thứ tự ưu tiên theo tần suất đo được)
- [ ] **Push-in là move mặc định** (53% số move). Push-in chậm, đều, đáp đúng danh từ/động từ quan trọng trong lời thoại. [ĐO: F03; REPO: playbook:135]
- [ ] **Pull-back reveal** 22% (lộ set rộng, lộ đám đông, lộ 2 phe). [ĐO: F03]
- [ ] **Tilt / crane** 13%, **pan / truck / arc** 12%. Arc/tracking dài chỉ dùng khi có xe / hành động di chuyển (tracking quanh xe e9No, dolly dọc ray 7xS). [ĐO: F03 + deep_B e9No + deep_C]
- [ ] **Whip / dolly nhanh có motion blur** chỉ dùng 1–2 lần/video ở cao trào (whip tilt-down 7xS f0009–f0010; dolly sa mạc f0048–f0052; push-in 0,6s vào mắt sniper uvpU0 f0041–f0042). Không whip bừa. [ĐO: deep_B 7xS; deep_C uvpU0]
- [ ] **Trong mỗi shot ~4 giây, camera lướt từ chủ thể này sang chủ thể khác mỗi ~2,2 giây** (đổi chủ thể trong shot, không phải cắt shot). [ĐO: F03; REPO: playbook:135]
- [ ] **Đường cong tốc độ: đỉnh vận tốc ở ~40% move** (`ricks_ease_40`), khởi động mềm ~0,3s, đáp êm. (Xem C-13: phương án thay thế glide đối xứng đỉnh 50% được chấp nhận nhưng không phải chuẩn chính.) [REPO: F03]

### 2.2. Tốc độ + hold
- [ ] **Camera di chuyển ~91–97% thời gian ở video giữa–cuối kỷ nguyên (batch B/C). Video Oct đầu chậm hơn rõ: ~65–80%** (WbRd 70–75%, eSR 75–80%, PL 65–70%, PLe 65–70%; CJ ~90% là ngoại lệ — video 1 set nhưng cắt nhanh). Camera gần như không bao giờ đứng yên hẳn: still (diff < 2 ở 10fps) chỉ **3,3–8,6%** ở batch C; `still_share_2` = **0,0** ở 30/35 video (5 video còn lại 0,8–1,3%: LC8h, PLe, QlDP, VKsa, t3OX). Hold tuyệt đối chỉ vài frame (aD73 strip 22,7s: 5 frame đứng yên). [ĐO: deep_A/B/C + metrics.csv; sửa pass 3 theo FULL_STUDY §4.4] — **xem C-19: con số 77% trong F03/playbook là sai lệch do ngưỡng đo khác nhau, không được dùng làm "camera đứng yên 23%".**
- [ ] **Hold dài nhất chỉ ~2–3 giây** (trong xe e9No f0051–f0053; văn phòng 0m6G f0028–f0029). Không hold quá 3 giây trừ khi đổi biểu cảm là nội dung chính của shot. [ĐO: deep_B]
- [ ] **Hai mức tốc độ rõ rệt:** creep chậm đều là nền; burst nhanh chỉ ở cao trào. Không làm mọi move cùng một tốc độ. [ĐO: deep_B 7xS; deep_C]
- [ ] **Push-in nền ~0,14%/frame** (mromidev motion.md). [REPO]

### 2.3. Chuyển cảnh — phần quan trọng nhất, đã đo lại toàn bộ
- [ ] **Dissolve là mặc định: 65–100% số lần đổi cảnh, thường ~80–90%.** Detector trên 35 video: tổng 479 dissolve / 66 cut → tỉ lệ tổng hợp **87,9%**, trung bình mỗi video ~0,90 (thấp nhất TRUkQ1wbV2E 0,61 — video ngoại lệ nhiều cut nhất; cao nhất nhiều video 1,0). [ĐO: transitions.csv + deep_A/B/C] — **Lưu ý pass 3 (C-25): số cut của detector KHÔNG phải giới hạn trên — máy vừa thổi phồng vừa bỏ sót; tỉ lệ dissolve thì ổn định hơn số cut tuyệt đối.**
- [ ] **Dissolve nhanh 3–6 frame (~0,1–0,2s) là chuẩn.** Đã kiểm chứng trực quan nhiều điểm (aD73 ~9,4s: 3 frame; R-mWVMM ~18,1s: 3 frame; DEe0 2 điểm: 3–6 frame). [ĐO: deep_C + deep_B]
- [ ] **Dissolve dài 15–30 frame (~0,5–1s) là họ thứ hai — chỉ thấy ở video Oct** (WbRd ~6/13 dissolve, PLe ~5/8, eSR nhiều). Không tạo spike ở 30fps (diff/frame chỉ 2–8) nên detector và scene detection đều bỏ qua. **Repo hiện chỉ ghi họ nhanh — phải bổ sung họ dài vào spec (xem C-18).** [ĐO: deep_A §6.1]
- [ ] **Hard cut: Oct 0–2/video (thường 0–1); Nov–Dec 1–7/video (trung bình ~4–5).** Cụ thể đã kiểm chứng: WbRd 2, eSR 0, PL 1, CJ 1, PLe 1, lnY 0, 0m6G 0, DEe0 0, 7xS 0, e9No 5, aD73 7, R-mWV ~3, NpRAk 6–7, uvpU 1, fRiu 6. **Không bao giờ 14–18 hard cut** (xem C-1). **Quy tắc F03 "~1 hard cut/video" chỉ còn đúng cho video Oct — video Nov–Dec đã cắt nhanh hơn (xem C-17).**
- [ ] **Hard cut dùng cho:** nhảy thời gian/không gian đột ngột (ngày→đêm, xe→nhà→văn phòng→hồ bơi ở e9No: 5 cut), cụm cắt nhanh ở cao trào (fRiuA: 3 cut trong 2,1s), nhảy thời gian trong cùng set (R-mWV 12,43s: đội trưởng đứng → nằm ngủ, cùng lều). [ĐO: deep_B e9No; deep_C R-mWV + fRiuA]
- [ ] **Không fade đen/trắng, không title/end card.** Kết bằng từ caption cuối ở frame cuối. [ĐO: Beerwerd]
- [ ] **Mỗi video có 1 "chiêu" transition riêng** (không lặp công thức): wipe (WbRd @1,0s), zoom-through mắt (PL @28,6s), morph list → wheel (CJ @25,6s), lighting dissolve ngày→đêm→ngày trong shot (PLe @20–21s), effect swap / glass-head (PL), overlay/double-exposure dissolve (uvpU0 map f0038; fRiuA ghost tài xế f0041). **Repo hiện không dạy chiêu nào ngoài dissolve/cut — phải bổ sung (xem C-22).** [ĐO: deep_A §6.1 + §6.6; deep_C]
- [ ] **Cảnh báo đếm:** **ffmpeg scene detection THỔI PHỒNG hard cut** khi có whip/tilt nhanh (7xS 44,03s là tilt, không phải cut; e9No 3,3s là arc, không phải cut; caption đổi chữ cũng trigger scdet). **Đồng thời detector frame-diff cũng BỎ SÓT cut thật** (fRiuA máy 4 < mắt 6; Mine Salting máy 12 < Beerwerd 15) — xem C-25. Mọi hard cut phải kiểm chứng bằng tile/strip 10fps, không tin scene detection hay detector. Dissolve 3 frame thì scdet 0,4 bỏ qua. **Đếm shot từ frame 1fps cũng sai** (dissolve dài 1s trông như hard cut ở 1fps). [ĐO: deep_B §9; deep_C phương pháp; pass 3 C-25]
- [ ] **ASL:** Oct ~3,3–4,3s; **Nov–Dec ~2,3–3,2s**. Video 1 set được phép long take 6–15s (PL take mở đầu 12s; CJ ~3 long take, ASL 10–15s). Quy luật: **số set càng ít → shot càng dài**. [ĐO: deep_A §6.2; deep_C]
- [ ] **Cổng kiểm:** Blender gate ≤ 2 hard cuts chỉ còn đúng cho video Oct-style; với video Nov–Dec-style, cổng phải là **≤ 7 hard cuts, dissolve ≥ 65%**. Sửa `pvm-production.md:10` + `qa_motion.py` theo nhịp video mới, không giữ cổng cũ cho mọi video. [REPO + ĐO]

### 2.4. Khung hình / staging
- [ ] Nhân vật chính đứng cao **2,6–4,7 đầu** trong khung (Beerwerd P177); đầu là bề mặt sáng nhất, rộng ~1/5 khung ở mid-shot. [ĐO: Beerwerd; deep_C: đầu 15–19%]
- [ ] **Deep focus 139/164 shot** — mọi lớp đều nét, không lạm dụng DOF (xem §5). [ĐO: Beerwerd]
- [ ] **Foreground prop ~1/3 shot MS/CU** (xem §4). [ĐO: mromidev depth]
- [ ] Prop cầm tay ~1 đầu (median 0,94 đầu). [ĐO: Beerwerd P176]

---

## 3. Nhân vật — tỉ lệ, mặt, tay chân, costume, biểu cảm

### 3.1. Quy tắc cứng nhất: BILLBOARD FRONTAL TUYỆT ĐỐI
- [ ] **Không một shot sau lưng / nghiêng thật nào.** Trong 15 video nghiên cứu sâu (~850 giây), **0 shot sau lưng**. Kể cả đi bộ, đối mặt nhau, ngồi, ngủ gật, bị hất văng — mặt luôn frontal, cả 2 mắt thấy rõ. Hai vua đối mặt nhau qua chiến trường vẫn quay mặt ra camera, không quay sang nhau. [ĐO: deep_A §6.3; deep_B finding 4; deep_C §6.1.1]
- [ ] Góc 3/4 / profile chỉ là **billboard vẽ nghiêng sẵn**, không phải xoay mô hình 3D. [ĐO: deep_B 7xS f0001; deep_C]
- [ ] Nhân vật là **card 2D dán trong set 3D** — bằng chứng: nhân vật bị prop 3D che (nòng pháo, khung máy in, lan can), đứng trên sàn 3D có phối cảnh + blob shadow. [ĐO: deep_B lnY/DEe0; deep_C fRiuA]

### 3.2. Tỉ lệ (đo trên frame 360×640, mid-shot)
- [ ] Đầu rộng **15–19%** khung hình (55–70px/360px) ở medium-wide (nhân vật ~30% chiều cao khung). **Medium gần / 2-shot (nhân vật chiếm ~43–57% chiều cao khung): đầu ~21–39%** (75–140px: 7xS f0001 21% khom người, f0033 36%, f0047 39%, sếp 25%). Close-up **30–47%**; extreme close-up 50–83% hoặc crop nửa mặt. [ĐO: deep_C §6.4; deep_B] — **xem C-26: FULL_STUDY §4.2 ghi "close-up tới 24–26%" là SAI (đó là số medium của deep_B:465, gán nhầm sang close-up); close-up đo được tới 47%.**
- [ ] Cao toàn thân **2,4–3,8 đầu, thường ~3,0–3,3 đầu**. Cao nhất: PLe 3,5–3,8 (vua + vương miện); thấp nhất: **Railroads 2,4–2,6 (f0047 — chân bị ray vàng foreground che + góc máy thấp, không phải tỉ lệ thật)**; e9No 2,5–2,6 (chân co trong gag va chạm), WbRd 2,6–3,0 (medium shot). Khoảng sạch khi đứng thẳng, chân thấy rõ: ~2,5–3,8 đầu. **3,5 đầu của mromidev là mức trần, không phải mức thường gặp.** [ĐO: deep_A/B/C; sửa pass 3 theo deep_B f0047]
- [ ] Đầu H/W **0,82–1,0** (thường ~0,9–0,93). Không phải hằng số 0,93: Edison 0,82–0,84, DEe0 0,89, eSR f0015 0,93, CJ 0,95, glass mode 0,96. [ĐO: deep_A §6.3; deep_B; deep_C] — **xem C-21: luật F04 (0,97–1,08) sai.**
- [ ] **Phân bổ thân/chân (quy tắc repo, đã xác minh không mâu thuẫn — xem N-1 trong CONFLICTS.md):** thân 1,3–1,9 đầu + chân ~0,8 đầu + đầu 1 = toàn thân 3,1–3,7 đầu, khớp mromidev 3,3–3,7 và Beerwerd 2,6–4,7. **Khác biệt thật cần nhớ:** thân repo dài hơn mromidev (1,3–1,9 so với 1,1), chân ngắn hơn (0,8 so với 1,4) — cùng tổng nhưng dáng khác. [REPO: 04_SHAPE_GUIDE + kit-reports/characters.md]
- [ ] Chân là **nét đơn co giãn theo tư thế** — tỉ lệ đầu/thân dao động theo tư thế là bình thường, không phải lỗi rig. Đo tỉ lệ chỉ trên frame full-body đứng thẳng. [ĐO: deep_B finding 3]
- [ ] Đầu egg có hàm, không tròn hoàn toàn; superellipse 2,0–2,8; tilt đầu 3–8°; mũ lệch 5–15°. [REPO: F04]

### 3.3. Mặt, mắt, miệng, tay, chân
- [ ] Mặt **trắng sáng** `#fdf9f6`, luôn là bề mặt sáng nhất khung (V median ~0,97 mọi điều kiện sáng), viền mực nâu-đen **~3–4px ở medium, ~5–8px ở close-up** (tỉ lệ theo nhân vật, không cố định 3px). [ĐO: deep_A/B/C; REPO: F04 + lighting.md]
- [ ] Mắt = **2 chấm tròn đen** (hoặc nửa mí khi cười/khó chịu); mắt cách nhau ~0,26W; shock eyes 0,21–0,24W gần chạm nhau. **Không blush, không catchlight.** [ĐO: deep_A/B/C; REPO: characters.md]
- [ ] Miệng = **đường cong / nụ cười răng / nét ngang nhỏ**, rộng 10–15% HW, lệch tâm nhẹ. Mũi: không vẽ (chỉ khi nghiêng nhẹ mới có gạch nhỏ). [ĐO: deep_A; REPO: F04]
- [ ] Tay = **nét đơn mảnh** (~5% HW), khuỷu gập góc, bàn tay = chấm/blob nhỏ (~12% HW). Chân = **nét đơn**, bàn chân = gạch nhỏ hoặc chấm. Không ngón tay, không giày chi tiết. [ĐO: deep_A/B/C; REPO: characters.md]
- [ ] Lông mày = **2 gạch wedge dày** (6–7% HW), nặng ở đầu trong. [REPO: F04]
- [ ] **Ngoại lệ có chủ đích (chỉ dùng ở hero moment, 1 shot/video):** mặt tím làm identity phản diện (7xS); mắt đỏ phát sáng khi giận (aD73 sheriff); mặt shaded chi tiết, mắt xanh có mống mắt + highlight (uvpU0 sniper f0041–f0042); miệng há to có răng khi hét (NpRAk chỉ huy f0029). Ngoài hero moment, mặt luôn trắng phẳng. [ĐO: deep_B 7xS; deep_C aD73/uvpU0/NpRAk]
- [ ] **Nhân vật nữ:** lần đầu xuất hiện rõ ở video mới nhất fRiuA f0029 (tóc bob nâu + áo đỏ). Marker nữ = tóc + áo, không cần vẽ khác khuôn mặt. [ĐO: deep_C fRiuA]

### 3.4. Costume = identity (luật tuyệt đối)
- [ ] **Đổi mũ/áo là đổi người.** Mặt các nhân vật gần như cùng một khuôn (tròn trắng, chấm mắt) — chỉ tóc/mũ/áo phân biệt. Không có hai nhân vật cùng costume trong một video. [ĐO: deep_A/B/C — mọi video]
- [ ] Mũ là marker phe/nhân vật mạnh nhất: mũ Brodie (Anh) vs Pickelhaube (Đức) vs mũ trắng sniper (uvpU0); khăn đỏ chấm trắng + áo sọc đỏ (cướp biển); mũ campaign + kính râm + ria mép (sheriff). [ĐO: deep_B lnY; deep_C uvpU0]
- [ ] **Màu mặt cũng có thể làm identity/cảm xúc:** mặt tím = phản diện (7xS). [ĐO: deep_B]
- [ ] Đám đông = **nhiều billboard nhỏ lặp lại**, mặt chấm đơn giản, áo nhiều màu. Không vẽ từng người. [ĐO: deep_C fRiuA f0028/f0032; deep_A PLe quân tí hon]

### 3.5. Biểu cảm — swap cả mặt, không lip-sync, không morph
- [ ] Biểu cảm đổi bằng **swap toàn bộ mặt (mắt + mày + miệng) giữa 2 frame**, không morph trung gian, **không lip-sync**. Đã chứng minh bằng cặp frame cùng shot, camera gần như đứng yên: eSR @12,3s (cau có → há miệng → cười toe trong ~0,5s); 0m6G f0028→f0029 (cười toe → mặt đơ); DEe0 f0016→f0017 (mắt tròn → nheo nghi ngờ, miệng giữ nguyên); e9No f0051→f0053 (mắt trợn tròn). [ĐO: deep_A §6.3; deep_B finding 4]
- [ ] Có thể đổi **chỉ mắt** (tròn → nheo → trợn) trong khi miệng giữ nguyên — nhưng không bao giờ đổi miệng theo lời thoại. [ĐO: deep_B DEe0/0m6G]
- [ ] Hiệu ứng vẽ tay đi kèm cảm xúc: giọt mồ hôi, khói bốc trên đầu khi giận, mắt đỏ phát sáng. [ĐO: deep_B 7xS; deep_C aD73]
- [ ] **Chớp mắt hiếm** (chỉ thấy rõ ở PL f0001→f0004). Nếu làm chớp mắt: 4 frame half/shut/shut/half, cách nhau 0,5–2,3 giây. Không chớp liên tục. [ĐO: deep_A PL; REPO: motion.md]

### 3.6. Dàn cast Việt — ĐÃ CÓ, kiểm chứng thay vì tạo mới [VN]
- [ ] **19 ID Việt đã implement** trong `code/src/engine/chars/charparts.ts` (Who type :29-30, LOOKS :80-83, SHAPES :129-131), tổng 40 nhân vật: `buoi`, `sonha`, `phap`, `tho_vn`, `bac_tu`, `co_lan`, `ba_nam`, `ong_bay`, `teo`, `bi`, `mai`, `hung`, `lan_anh`, `sep`, `shipper`, `co_giao`, `chu_bv`, `tho_xe`, `pvm_host`. [REPO: CONFLICTS.md N-3 — đã xác minh]
- [ ] Kiểm chứng từng nhân vật render đúng luật L01 (đầu trắng `#fdf9f6`, ink `#241726`, thân 1,5–2 đầu, tay chân stick) bằng `npm run still` + contact sheet; kiểm tra video 04–06 có thực sự dùng các nhân vật này không. Chỉ tạo thêm khi liệt kê được nhân vật/bối cảnh còn thiếu cho video cụ thể. [REPO: consolidation Phase 4]
- [ ] Mỗi nhân vật Việt cần **1 costume signature không trùng ai** (mũ cối / áo bà ba / khăn đóng / áo dài / đồng phục shipper / áo blouse...), theo đúng luật costume = identity ở §3.4. [VN]
- [ ] **Không tải nhân vật 3D có sẵn**; chỉ dùng prop Polyfork/CC0/CC BY, không NC, không push `.glb`. [REPO]

---

## 4. Thế giới & bối cảnh — billboard 2D trong 3D low-poly phẳng

### 4.1. Cấu trúc thế giới
- [ ] Set là **3D low-poly phẳng có phối cảnh thật** (sàn, tường, cầu, nhà, đường ray) — nhân vật 2D dán lên. Không texture ảnh, không normal/displacement, không grain. [ĐO: deep_A §6.4; REPO: textures.md]
- [ ] **Mảng màu phẳng + đường vẽ 3–5px ở 1080p.** Gỗ nắng L* ~72–80, khe ~4% pitch, ΔL* 40–48; đá trung tính L* 60–73; sắt không dưới L* 19, vẽ như matcap dải sáng. [REPO: textures.md]
- [ ] **Trộn 2D + 3D low-poly trong cùng video là được phép** (ruồi game 3D trong eSR f0031–f0036; xe 3D low-poly trong e9No) — nhưng sinh vật/người chính luôn là billboard 2D. [ĐO: deep_A eSR; deep_B e9No]
- [ ] **Không có nhân vật 3D thật, không xoay lưng/nghiêng thật** (xem §3.1). [ĐO]

### 4.2. Set — custom theo từng video, không dùng lại set của video khác
- [ ] **Mỗi video dựng set custom riêng.** Trong 15 video nghiên cứu sâu: tàu cướp biển, văn phòng Nhật, cửa hàng vé số, sa mạc đường ray, cao tốc ngoại ô, đường quê + cây, trại samurai đêm, tàu vũ trụ, chiến trường WWI, downtown... **grocery/downtown chuẩn của finn gần như không xuất hiện** (chỉ fRiuA dùng downtown). [ĐO: deep_A/B/C] — **xem C-23: workflow repo nhấn mạnh tái dùng kits grocery/downtown là sai hướng.**
- [ ] **Tái dùng chỉ xảy ra trong cùng một video** (1 văn phòng nhiều góc máy: 0m6G, DEe0, e9No) hoặc **tái dùng gag prop qua nhiều video** (biển DAYS SINCE LAST CRASH). Không tái dùng nguyên set qua nhiều video. [ĐO: deep_B finding 6; deep_C]
- [ ] Set neo lặp lại trong video (booth NY/Tokyo; phòng lab; sân rèn; chiến trường 2 đường mòn). [ĐO: deep_A]
- [ ] **Kits Việt đã có [VN]:** `vn_props.tsx` 14 món (TubeHouseVN, MovingTrafficVN, TraDaStallVN, CeilingLampVN, WallACUnit, StandingFanVN, CoffeeTableVN, WindowWithCurtainsVN, WallDecorVN, WaterJugStackVN, RoadMarkingsVN, OverheadWiresVN, VendorCartVN, GroceryShelvesVN); `vn_architecture.tsx` (AlleyGapVN, SchoolGateWallVN, TreeVN bàng/phượng/tre); `vietnam_modern`, `vietnam_early_20c`. Dùng kits này làm **nguyên liệu**, dựng set custom cho từng video — không bê nguyên 1 kit làm set cho mọi video. [REPO: CONFLICTS.md N-3]
- [ ] **Bối cảnh Việt [VN]:** đường phố đủ bó vỉa/vạch kẻ/quán trà đá/cột điện/xe di chuyển; phòng 3,6–3,8m; cửa hàng hốc sâu thật. Biển hiệu đúng ngôn ngữ & thời đại bối cảnh; cấm lọt biển tiếng Việt vào cảnh nước ngoài và ngược lại. [REPO: pvm-style:7]

### 4.3. Prop & chữ trong thế giới (diegetic text)
- [ ] Prop có **chi tiết chọn lọc**: máy slot (CJ) và lọ não (eSR) chi tiết nhất; cây/mây là khối tròn phẳng đơn giản nhất. Chi tiết tập trung vào prop kể chuyện, không rải đều. [ĐO: deep_A §6.4]
- [ ] **Chữ trong set là một lớp kể chuyện riêng** — phải đọc được, là manh mối: biển "EVERMORE live forever* (*The procedure is 100% fatal)", "YEARS AT WAR 099 → 100" rồi "DAYS OF PEACE 001", "TELEPORTS TODAY 1.204.558.0", vé "Vault BUSTER" $1/$5/$20/$100/$500 + mã vạch + serial, biển "DAYS SINCE LAST CRASH 7 → 0", báo "The Red Mesa Herald / THE CLICKETY CLACK LINE!", "SPEED LIMIT 25". [ĐO: deep_A/B/C]
- [ ] **Chữ trong set đổi được ngay trong shot** (biển số nhảy, đồng hồ nhảy ngày) — không cần cắt shot để đổi chữ. [ĐO: deep_A PLe; deep_B eSR; deep_C fRiuA]
- [ ] **Overlay diegetic kiểu found-footage** được phép ở video phù hợp: dashcam "● REC 11/07/2026 06:41:53 AM / 41 MPH / FRONT 1080P" (e9No f0057–f0062, kết video bằng góc dashcam); POV đêm + tunnel-vision oval (aD73 f0044); **phone UI đọc được** (điện thoại hiện 5:47 + tin nhắn, fRiuA f0055–f0056 — shot type mới ở video Dec). [ĐO: deep_B e9No; deep_C aD73/fRiuA; phone UI bổ sung pass 3 theo FULL_STUDY §4.3]
- [ ] **Split-screen** chỉ thấy 1 lần (WbRd f0030 NY ngày | Tokyo đêm) — dùng tiết kiệm, không phải công thức thường xuyên. [ĐO: deep_A]

### 4.4. Trời, mây, sương — chiều sâu bằng haze, KHÔNG phải DOF
- [ ] Trời: **gradient 4 stop theo độ cao** (ngày `#3e7fd2` → `#b8d0ec`; hoàng hôn `#ffc47c` → `#8a6f8a`); mây = **vệt/blob/puff phẳng 2–3 ellipse**, mặt dưới lavender 3 tông; đêm: gradient tím + trăng đĩa tròn phẳng + sao. **Không mây 3D thể tích, không skybox ảnh thật.** [ĐO: deep_A/B/C; REPO: textures.md + SKILL.md look bridge]
- [ ] **Haze khí quyển là công cụ tách lớp chính:** vật xa nhạt dần, mất bão hoà (núi xa nhạt xanh, toà nhà xa mờ). Fog màu chân trời tuyến tính 25→420m ngày, 20→360m hoàng hôn. [ĐO: deep_A §6.4; REPO: depth.md]
- [ ] **Foreground: LUÔN có 1 lớp tiền cảnh.** Cỏ/mép dưới khung, bao cát, lan can, khung cửa, đầu nhân vật tiền cảnh bị crop, nòng pháo, khung máy in, taplo/vô lăng, tờ $100 + nút SPIN, bánh xe đỏ/xanh. Foreground thường là **prop kể chuyện**, không phải cành cây che khung. [ĐO: deep_C §6.4; deep_A/B]
- [ ] **DOF blur ống kính thật: CHỈ ở close-up/macro, ~10–25% thời lượng, có video ~0%.** Ví dụ: eSR f0005 (bụi cây sau lọ não mờ), WbRd f0051 (tháp Tokyo sau mờ), CJ f0012/f0015 (máy slot sau mờ + ghế foreground mờ, ~20–25%). Còn lại mọi lớp đều nét. [ĐO: deep_A §6.4; deep_B finding 5; deep_C §6.1.6] — **xem C-20: "DOF ~1/3 thời lượng" trong spec cũ là sai nếu hiểu DOF = blur ống kính.**
- [ ] DOF nếu dùng: cInf ~12–14px CU/MS/insert, 8px FS, 5px WS, foreground 15–24px; bloom threshold 1,0, levels 6, radius 0,6, intensity 0,5, **chỉ nguồn phát sáng thật**. [REPO: depth.md]
- [ ] Nước: gradient theo độ sâu, crest thưa ngang 1,5–5% xa và 0–0,9% gần. Biển xanh phẳng có gợn sóng trắng vẽ tay. Mưa = vạch trắng nghiêng vẽ tay. [REPO: textures.md; ĐO: deep_B lnY/e9No]

### 4.5. Ánh sáng trong set
- [ ] Đèn là prop kể chuyện: bóng đèn treo + chùm sáng nón ấm (PL), đèn neon đỏ (casino CJ), đèn panel trần (văn phòng Nhật), lửa trại hắt cam lên mặt đất (R-mWV), đèn dây hồ bơi đêm (e9No). [ĐO: deep_A/B/C]
- [ ] Tối + spotlight tách lớp thay cho DOF (PL: phòng tối + spotlight; hành lang server tối + đèn neon). [ĐO: deep_A PL; deep_B eSR]
- [ ] Vignette tối 4 góc nhẹ được phép ở set tối (PL). [ĐO: deep_A PL]

---

## 5. Ánh sáng — two-tone, bóng sáng có màu, mặt trắng, GTAO theo mode

- [ ] **Two-tone lighting (luật nền):** bóng ngày cùng bề mặt Y ~0,49–0,52, giữ màu (không xám); bóng hoàng hôn Y 0,15–0,27, kênh B gấp 1,35–3,04 lần lit (tím-xanh); tỉ lệ lit/shadow ~3,5:1; shadow L* 42–55; **bỏ đen thuần** (vùng tối có màu L* 16–22). [REPO: lighting.md + grade.md]
- [ ] Nắng ngày az 75/el 48; hoàng hôn backlight az 15/el 9. Sky ngày `#3e7fd2` → `#b8d0ec`; golden az 6/el 7, sky `#ffc47c` → `#8a6f8a`. [REPO: SKILL.md look bridge]
- [ ] **Mặt nhân vật V median ~0,97 trong mọi điều kiện sáng**, gradient bên ~14%; mặt nhận 20% scene tint, `toneMapped: false` → mặt trắng mọi sáng. [REPO: lighting.md + F04]
- [ ] **Bóng nhân vật = blob mềm** (ellipse mềm dưới chân, Y 0,52–0,74 ngày; bóng người dài mềm lúc hoàng hôn). Blob shadow có nhưng **không phải lúc nào cũng có** (37/60 shot không có bóng mặt đất — Beerwerd P178). Không vẽ bóng cứng chi tiết. [ĐO: deep_A §6.3; deep_C; REPO: Beerwerd P178]
- [ ] **KHÔNG SSAO.** "The reference has no screen-space-AO look. Contact is the ink line plus cast or blob shadows." / "Do not add SSAO." [REPO: lighting.md]
- [ ] **GTAO theo mode (đáp án chốt C-6):** route toon (chuẩn Ricks) `use_gtao=False` — bóng sáng ~50%, có màu, không xám bẩn; route PBR (đã quarantine) `use_gtao=True`. Code đã chia đúng (`a_lib.py:86` `('use_gtao', PBR_MODE)`; `scene_director.py:230`; `toon_world.py:347`; `s03 scene.py:69`). Tài liệu phải ghi rõ điều kiện mode, không ghi một giá trị duy nhất. [REPO: CONFLICTS.md C-6]
- [ ] **AO trong chuỗi post Three.js/Remotion là cơ chế KHÁC `use_gtao`:** bật nhưng **SKIP trên mặt trắng** (F08: AO làm mặt tím trong đám đông → skip mặt trắng; `08_PREMIUM_LIGHT.md:35-36`). Không gộp hai loại AO thành một. [REPO: CONFLICTS.md C-6]
- [ ] Specular chỉ trên kim loại. [REPO: lighting.md]
- [ ] **Ánh sáng vẽ tay được phép:** tia nắng vàng xiên chéo trên tường gạch (0m6G f0013), chùm sáng nón từ bóng đèn (PL). Không cần volumetric thật. [ĐO: deep_B 0m6G; deep_A PL]
- [ ] Nắng xiên ~40° lên, warm key + cool fill, không crush black, mặt trắng đọc được (F07 basic light). [REPO: F07 — cần trích thành `07_BASIC_LIGHT.md`, xem M-1]
- [ ] Hai tier F08: **Lite** (premium light + colour: bóng phủ toàn khung, không milky glow, màu không cháy nắng, sunset giàu, AO tắt trên mặt) và **Full** (Lite + face shading theo sun mỗi frame + brush line weight + wedge brows + kính đen). [REPO: F08]

---

## 6. Chuyển động — nhân vật on ones, chớp mắt, đi bộ

- [ ] **Nhân vật animate on ones** (mỗi frame một pose mới khi chuyển động), landing 0–3 frame trước từ thoại. [ĐO: Beerwerd P076; REPO: motion.md]
- [ ] **Mặt đổi bằng swap 1 frame** (xem §3.5). Không morph miệng theo lời. [ĐO: Beerwerd P077; deep_A/B/C]
- [ ] **Đi bộ:** bob 3–7% chiều cao, lean 1–7°, bước 9–12 frame, chân đứng bám đất. Khi đi bộ, chân bước ngang nhưng **mặt vẫn frontal** (f0005–f0006 WbRd). [REPO: motion.md; ĐO: deep_A]
- [ ] **Chớp mắt:** 0,5–2,3 giây/lần, 4 frame half/shut/shut/half. Hiếm trong Ricks (chỉ thấy rõ ở PL) — không chớp liên tục. [REPO: motion.md; ĐO: deep_A]
- [ ] **Camera hold thật < 0,3 px/frame ~10%, drift 24%, move 65%** (mromidev motion — theo ngưỡng đo của họ); move ~6 lần/10 giây; đỉnh median 13,7 px/frame ở 720×1280; attack/release ~10 frame; glide tổng ~23 frame đối xứng; push-in median 0,14%/frame. [REPO: motion.md]
- [ ] **Whip 45–93 px/frame luôn kèm motion blur mạnh; impact kick 6–7 frame đổi dấu mỗi frame.** [REPO: motion.md]
- [ ] **Hiệu ứng ~3/4 shot, nhỏ** (nửa dưới 2% khung). Không grain / lens artefact / shake. [ĐO: Beerwerd P119–P123]
- [ ] Nhân vật nhỏ trong khung vẫn phải bám đất bằng blob shadow hoặc phối cảnh sàn — không "bay" lơ lửng. [ĐO: deep_B]

---

## 7. Caption + giọng Việt

### 7.1. Caption — bắt buộc có, 1 từ là chuẩn
- [ ] **Caption có suốt video, ~1 caption/giây.** 1 từ chiếm **65–75%** số lần hiện; 2 từ 15–30% (thường ở cuối cụm/câu); 3 từ hiếm (1–2 lần/video hoặc không có); không bao giờ 4+ từ, không bao giờ 2 dòng. [ĐO: deep_A §6.5 (1 từ 65–75%); deep_C (1,22–1,35 từ/mẫu 1fps cả 5 video)]
- [ ] Kiểu chữ: **trắng đậm, sans-serif, viền đen ~2–3px + bóng đổ nhẹ**, căn giữa, 1 dòng. [VN] Font chốt: **Be Vietnam Pro Black 900**; `MarginV=420`. [ĐO: deep_A/B/C; REPO: playbook:158]
- [ ] **Vị trí dọc: ĐÃ CHỐT (pass 3, 12/12/2026) — tâm chữ ở ~70–71% chiều cao khung (y ≈ 450/640), CỐ ĐỊNH ở mọi video.** Đo lại trực tiếp trên toàn bộ frame 1fps của 15 video nghiên cứu sâu (~900 frame) bằng detector chuyên biệt (pixel trắng có pixel tối kề trong ±3px = chữ có viền đen): median mỗi video đều = **0,706**, p10–p90 chỉ 0,703–0,707 — caption không di chuyển theo video hay theo thời kỳ. Kiểm chứng bằng textmap ASCII trên 2 frame (WbRd f0030 "sure", 7xS f0020 "my railroad."): chữ caption nằm ở y 440–470. **Repo `Video.tsx:169` "centre 70% height" là ĐÚNG — giữ nguyên.** Các số deep_A (60–65%), deep_B (87–94%), deep_C (82–88%) đều đo sai (ước lượng bằng mắt trên thumbnail/contact sheet nhỏ, và/hoặc nhầm chữ diegetic trên biển hiệu với caption — vd biển "REAL ME ID #0001" ở y ~0,77–0,83 trong WbRd f0030). [ĐO: pass 3 — xem §15]
- [ ] Caption đổi từ **tức thì** (hard swap, không fade), theo từ **±125ms**; sau pause, caption đi trước giọng ~90ms. [ĐO: Beerwerd P134/P171]
- [ ] **Một typography, một vị trí cố định** cho caption cả video. Prop text (biển, bảng, poster) là lớp chữ khác — chữ trong world, không theo style caption. [ĐO: Beerwerd; deep_A §6.5]
- [ ] **Ngắt cụm theo `|` — không tách từ ghép / tên riêng / số + đơn vị.** Validator ngữ nghĩa tiếng Việt: `code/src/engine/core/captions.ts` + check S6 CAPTION trong `check_story.ts`. [REPO: CONFLICTS.md]
- [ ] Tô màu: `[[Nhân Vật]]` #FFD43B, `{{Địa Danh}}` #4DABF7, `<<Số Liệu>>` #FF922B. [REPO: pvm-style]
- [ ] Beerwerd **KHÔNG check caption** (9 pattern caption bị bỏ qua) — caption tiếng Việt check bằng `gen_ricks_captions.py` + kiểm tra bằng mắt. [REPO: consolidation 1.5]

### 7.2. Giọng đọc tiếng Việt [VN]
- [ ] **Giọng chuẩn Bắc** (giọng chuẩn Bắc là quy tắc chung của user cho mọi dub tiếng Việt). [VN]
- [ ] **Một narrator duy nhất** (xem C-9). Narrator là giọng riêng, khác mọi nhân vật; nhân vật không có giọng riêng trong video Ricks-style (khác với series dub Cheems đa giọng — không áp luật Cheems vào đây).
- [ ] **Tốc độ đọc chốt: ~4,9 âm tiết/giây** (đơn vị âm tiết/giây — xem C-16). Tốc độ tiếng Anh của Ricks (3,3–3,9 từ/giây, Beerwerd) **không quy đổi trực tiếp** sang tiếng Việt.
- [ ] Giọng bắt đầu **frame 1–4** (không intro nhạc chờ). [REPO: STYLE_BIBLE]
- [ ] **-14 LUFS** master (xem §8). TTS: OmniVoice; chuẩn hoá tiếng Việt trước TTS; chia câu ≤ 16 từ; cắt lặng -58 dB, đệm 90ms. [REPO: `pvm_voice.py`, learnings.md]
- [ ] **Không speed-up, không pitch-shift** — lệch nhịp thì sửa text SRT, không sửa audio. (Luật chung của user cho dub tiếng Việt.) [VN]
- [ ] Câu chốt cuối video: **"kể cho tôi và mọi người nghe ở bình luận nhé"** (lớp chống reup + kêu gọi bình luận). [REPO: pvm-style]
- [ ] Host voice: `pvm_host` — **không dùng đường dẫn Windows tuyệt đối** `E:\Ommivoice\voices\pvm_host.wav` (chỉ chạy trên 1 máy — xem M-5); voice nối bằng quy ước tên file trong `set.tsx` → `AUDIO.voice`. [REPO: CONFLICTS.md M-5]
- [ ] Tiêu đề video: **4–8 từ tiếng Việt, dưới 55–65 ký tự**, không emoji, không in hoa toàn bộ, không `#shorts` trên tiêu đề. [REPO: playbook]

---

## 8. Âm thanh — LUFS -14, BGM, SFX

- [ ] **Master -14 LUFS, LRA hẹp ~1,5–2,4.** Đã đo: cả 5 video deep_C đều **-14,05 → -14,11 LUFS**, LRA 1,5–2,4 — chuẩn loudness không đổi cả kỷ nguyên. [ĐO: deep_C; REPO: Beerwerd -14,0 → -15,6]
- [ ] **Mix mono trung tâm, một narrator.** Không dramatic pause trước reveal; pause < 0,5s; từ phủ 86–91% thời lượng. [ĐO: Beerwerd profile]
- [ ] **BGM: -15 dB dưới giọng** (khóa trong `pvm_voice.py`). Cho phép -20 dB ở đoạn không lời / ambient. (Xem C-12: sửa `pvm-production.md:8` "~-15/-20 dB" thành "-15 dB, cho phép -20 dB khi không lời".) [REPO: 02:41 + learnings.md:10]
- [ ] Nhạc nền chạy liên tục; SFX đúng điểm (tiếng máy, tiếng va chạm, tiếng đám đông). Music +3 dB / SFX -6 dB là mức trong skill mromidev — **không lẫn với mức BGM -15 dB dưới giọng của repo** (hai thang đo khác nhau: mức mix nội bộ vs mức dưới giọng). [REPO: SKILL.md mromidev vs 02:41]
- [ ] **Không dùng AI image/video/3D generator cho âm thanh/hình ảnh** (finn W05: Playwright + FFmpeg + faster-whisper + Pixabay/Mixkit cho SFX/nhạc). [REPO: W05]
- [ ] F0 narrator tiếng Anh median ~195–216 Hz (Beerwerd) — **chỉ tham khảo, không áp cho giọng Việt** (giọng Việt chuẩn Bắc + OmniVoice có F0 riêng; không ép F0 Anh vào giọng Việt). [ĐO: Beerwerd]

---

## 9. Hậu kỳ — post chain, ink, grade

- [ ] **Post chain (thứ tự đúng):** bloom → ink → DOF + tone (mromidev outlines); finn K30: **AO > bloom > ink > lens > tone > colour > grade > grain**. MSAA 4, grain tắt. [REPO: outlines.md + C/K30]
- [ ] **Ink:** ~3px ở 1080p, gần đen `#0b0a0c`, gần như không đổi theo khoảng cách; **74% cạnh hình học có viền** (36/49 scan); đường vẽ trong texture mỏng/nhạt hơn ink hình học. Layer NOINK cho billboard nhân vật, sky, mây, khói. [REPO: outlines.md] — **xem C-7: lệnh "CẤM viền đen SOLIDIFY" chỉ đúng cho route PBR, route toon phải có ink.**
- [ ] Ink nhân vật: plum `#241726`, dày ~5% W, thick/thin ~2,9–3,5; Freestyle Crease Ink `#0b0a0c` + Inverted-Hull (`INKX=3.4` ở toon mode; `INKX=0.0` ở PBR mode — `a_lib.py:30`). [REPO: characters.md + outlines.md + a_lib.py:30]
- [ ] **Grade (mromidev đo):** ngày median Y' 0,436 → 0,577; p99 0,78 → 0,89; colourfulness 66 → 86; lit C* p90 37 → 53; bóng nhẹ hơn, xanh-tím, lit/shadow ~3,5:1, shadow L* 42–55. [REPO: grade.md]
- [ ] **Không grain, không lens artefact, không shake.** [ĐO: Beerwerd P119–P123]
- [ ] Palette base: ink `#241726`, faces `#fdf9f6`, warm oranges/reds, teals/blues, creams, browns; complementary warm vs teal, medium brightness, không crushed black. [REPO: L03]
- [ ] **Chống reup 3 lớp [VN]:** watermark `PVM · @pvm219` + BrandMark3D trên đạo cụ hiện đại + OmniVoice -14 LUFS, cắt lặng -58 dB, đệm 90ms, câu chốt bình luận. [REPO: pvm-style]
- [ ] Thumbnail: không dùng frame grab tối thô; có text đậm + badge + branding (bài học từ flop analysis Cheems — áp dụng chung cho mọi video). [VN]

---

## 10. Vòng kiểm chứng sau render — Beerwerd checker + mắt người

- [ ] **Cài checker đúng chỗ:** `animated-shorts-kit/code/tools/ricks-clips-checker/` hiện **TRỐNG** (xem M-4) — user nói đã cài nhưng clone GitHub HEAD 428067e không có. Kiểm chứng lại; nếu trống thì cài lại từ `Beerwerd/ricks-clips-checker` HEAD `aecb50e`. **Kiểm tra LICENSE trước khi copy code vào repo public** (repo checker không có file LICENSE — an toàn nhất gắn dạng submodule/skill thay vì copy). [REPO: CONFLICTS.md M-4/M-9]
- [ ] **Chạy đo:** `python3 scripts/measure.py <video.mp4> --out gauge-<tên> --shots <danh-sách-shot-starts-từ-timeline-Remotion>` rồi `python3 scripts/compare.py gauge-<tên>`. **Luôn truyền `--shots`** — không để detector tự đoán (nó gộp dissolve dài, tách whip nhanh, và thổi phồng hard cut — xem §2.3). [REPO: consolidation 1.5 + 3.2]
- [ ] **Việt hoá transcribe:** `scripts/transcribe.py` hiện ghim `language='en'` — thêm tham số `--language`, truyền `vi` cho video Việt. Ngưỡng tốc độ lời tiếng Anh (201–235 từ/phút) **KHÔNG áp dụng** cho tiếng Việt — dùng ~4,9 âm tiết/giây. [REPO: consolidation 1.5]
- [ ] **Chấm bằng mắt (bắt buộc):** theo `to_judge.md`, viết `judged.md` — mỗi pattern một dòng `P0xx | yes/no | thấy gì, ở shot mấy`. Chấm các pattern look chính: nhân vật P061–P075, bối cảnh P066–P072, post P119–P123. Đặt stills cạnh frame gốc Ricks cùng loại shot để so. [REPO: consolidation 3.3]
- [ ] **Cấm lừa số đo.** Beerwerd cảnh báo: "A bland build once passed 92% of the measured checks and still looked like another channel" — số đo không thấy nét vẽ/outline/shading/bối cảnh. **Mắt người (judged.md + so side-by-side) mới là quyết định cuối.** Chỉ sửa 3 khác biệt lớn nhất mỗi vòng, render lại, đo lại, ghi bảng before/after. [REPO: consolidation 3.4]
- [ ] **Gates trước render (đã có trong repo):** `npm run gates` phải pass (logic/framing/story — `code/src/engine/check/`); không render khi gates fail. `06_CHECKS.md:31-32` (S3_STATIC ≤ 2,5s Short; S4_REPEAT ≤ 25%, ≥ 3 locs). [REPO]
- [ ] **Vòng đo đầu tiên:** video `03_piggly_wiggly_vi` (video tiếng Việt đầu tiên) — render trên máy user (không render cloud), đo, chấm, sửa 3 khác biệt lớn nhất, đo lại. [REPO: consolidation Phase 3]
- [ ] **Kết quả đo thử đã có (tham khảo):** shot parallax 10s test: 11/20 chỉ số trong khoảng, 4/13 pattern đo được đạt; phát hiện thật: tương phản 133 vs 165–201 (hình phẳng quá), tốc độ camera 3,9 vs 12,0–41,4 %/giây (push-in quá chậm), mở đầu camera 0,06 %/giây vs 9–156 (Ricks mở đầu đã chạy), bóng bị nâng 67 vs 2–39 (đen thành xám). [ĐO: test run 11/12/2026, `~/workspace/ricks-checker-test/gauge-test-shot/report.md`]

---

## 11. Đáp án CHỐT cho 16 xung đột (C-1 → C-16)

Mỗi xung đột dưới đây đều có phe thắng + bằng chứng. Chi tiết đầy đủ xem `~/workspace/ricks-conflict-audit/CONFLICTS.md`; ở đây chỉ ghi đáp án chốt và bằng chứng mới nhất (kể cả dữ liệu deep_A/B/C làm thay đổi kết luận cũ — xem thêm §12).

| # | Xung đột | ĐÁP ÁN CHỐT |
|---|---|---|
| C-1 | "14–18 shot cắt gắt" vs "~1 hard cut" | **Phe F03 + Beerwerd thắng. Playbook:20 SAI.** Sửa dòng 20 theo số F03. Nhưng xem C-17: bản thân F03 cũng đã cũ với video Nov–Dec. |
| C-2 | Nhịp cắt "2–4s/shot" vs ASL 4,2s | **Phe ASL thắng.** "2–4s/shot" không thể đúng về số học (trung bình không vượt max). ASL thực tế: Oct ~4s, Nov–Dec ~3s. |
| C-3 | Tỉ lệ dissolve F03 ~87% vs rick-style-short 27% | **Phe F03 thắng.** Dissolve đo được 65–100%, thường ~80–90%. Con số 27% đếm theo "framing", mẫu không rõ — không so được. |
| C-4 | PBR vs look phẳng | **Phe look phẳng thắng, TUYỆT ĐỐI.** 15/15 video nghiên cứu sâu đều flat colour + ink, không PBR/HDRI/high-poly. Quarantine PBR. |
| C-5 | "100% Blender EEVEE" vs 2 engine | **Bác "100% Blender".** Giữ 2 engine có vai trò rõ: Remotion/Three.js = route chính Short dọc; Blender = shot hero (G01/PDF). |
| C-6 | GTAO False vs bật | **Theo mode: toon False, PBR True.** AO post-chain Three.js bật + skip mặt trắng (cơ chế khác `use_gtao`). |
| C-7 | "CẤM viền SOLIDIFY" vs "74% cạnh có viền" | **Phe viền mực thắng cho route toon.** Lệnh cấm chỉ đúng cho route PBR; toon phải có ink ~3px. |
| C-8 | Thời lượng 45–60s vs 56–66s | **Phe 56–66s thắng làm MỤC TIÊU**, nhưng 11/35 video nằm ngoài vùng vàng — thêm format ngắn 31–54s và dài 68–78s. |
| C-9 | 1 giọng vs "hoặc phân vai" | **Phe 1 giọng thắng** cho chuẩn Ricks. "Phân vai qua speaker" là tính năng engine, không phải chuẩn. |
| C-10 | Dissolve: có ở Blender, không ở Remotion | **Thiếu sót tính năng, mức BLOCKING.** Dissolve chiếm 65–100% chuyển cảnh mà Remotion không có → không làm được video Ricks. Implement ngay. |
| C-11 | FPS 30 vs 24 | **Phe 30fps thắng.** Cả 35 animated short đều 30fps. 24fps chỉ ở skill riêng + s06. |
| C-12 | BGM -15 dB vs -15/-20 dB | **Chốt -15 dB** (khóa trong `pvm_voice.py`); cho phép -20 dB ở đoạn không lời. Sửa `pvm-production.md:8`. |
| C-13 | Đỉnh vận tốc 40% vs 50% | **Chốt 40% (`ricks_ease_40`, F03).** 50% là phương án thay thế chấp nhận được; chênh 10 điểm, cùng phủ nhận "burst". |
| C-14 | Hai skill Ricks không trỏ nhau | **Quarantine `rick-style-short/` làm legacy.** Số đo của nó (dissolve 27%, 24fps, PBR) đều bị dữ liệu mới bác. |
| C-15 | SKILL.md mỏng, không discoverable | **Sửa SKILL.md + tạo `.agents/skills/`.** Mở rộng 39 dòng → trỏ kit-reports/04/08/10/learnings.md/checker. |
| C-16 | Tốc độ đọc từ/giây vs âm tiết/giây | **Chốt đơn vị âm tiết/giây: ~4,9 âm tiết/giây.** Không quy đổi từ/giây Anh sang tiếng Việt. |

### Chi tiết từng đáp án (bằng chứng)

**C-1 — CHỐT: F03 + Beerwerd thắng; playbook:20 sai.**
Bằng chứng: playbook tự mâu thuẫn trong cùng file — `:20` "14–18 shot cắt gắt 2,5–4s/shot" vs `:133-134` "CHỈ ~1–2 hard cut" + "cross-dissolve 3–6 frame là mặc định". F03 đo 3 video (hard cut 1/1/1, dissolve 17/11/11, ASL 4,2s); Beerwerd đo độc lập 10 video (dissolve 113/154 ≈ 73%, hard cut trung vị ~1). Dữ liệu mới (deep_A/B/C): 15 video kiểm chứng bằng tile — hard cut cao nhất 7/video (aD73), thấp nhất 0 (eSR, lnY, 0m6G, DEe0, 7xS). **Không video nào có 14–18 hard cut.** Hành động: sửa playbook:20; cổng `≤ 2 hard cuts` chỉ giữ cho video Oct-style (xem C-17).

**C-2 — CHỐT: phe ASL thắng.**
Bằng chứng: về số học, nếu mọi shot đều 2–4s thì trung bình không thể là 4,2s. Dữ liệu mới: ASL Oct 3,3–4,3s; Nov–Dec 2,3–3,2s; long take 6–15s (PL 6,5s; CJ 10–15s). Lưu ý: "đổi góc máy ≤ 2,5s" (`pvm-production.md:5`) KHÔNG mâu thuẫn với ASL — đó là nhịp đổi chủ thể *trong* shot (~2,2s), không phải độ dài shot. Hành động: sửa `pvm-style.md:5` + playbook:20; giữ quy tắc đổi chủ thể ≤ 2,5s.

**C-3 — CHỐT: phe F03 thắng; 27% của rick-style-short không so được.**
Bằng chứng: F03 13 dissolve/~15 edits ≈ 87% (3 video deep-study); Beerwerd 113/154 ≈ 73% (10 video); deep_A/B/C: dissolve 65–100% (aD73 ~73%, fRiuA ~65%, uvpU0 ~91%, eSR ~100%, lnY ~100%); transitions.csv detector: trung bình ~0,90 trên 35 video. Rick-style-short đếm theo đơn vị "framings" trên 31 shorts không nêu rõ mẫu — không phải cùng đại lượng. Hành động: lấy F03 làm chuẩn; ghi chú phương pháp khác của rick-style-short (cùng với quyết định quarantine ở C-14).

**C-4 — CHỐT: look phẳng thắng tuyệt đối; quarantine PBR.**
Bằng chứng mới mạnh nhất: **15/15 video nghiên cứu sâu đều là mảng màu phẳng vẽ tay + ink** — kể cả prop chi tiết nhất (máy slot CJ, vỏ cây uvpU0, lọ não eSR) vẫn là flat colour, không PBR. Sniper uvpU0 có shading nhưng vẫn là flat colour, không phải PBR. Ngược lại, lệnh PBR vẫn sống ở rule ưu tiên cao nhất (`pvm-style.md:5`, thắng playbook §3 nhờ `SKILL.md:7` "PVM rules ALWAYS win"), code mặc định `PBR_MODE=True` (`a_lib.py:29`), playbook §3-OLD:83-102 + :146, project Cycles PBR s06. Hành động: theo consolidation Q3 — cất PBR sang một bên, không xoá; gỡ claim PBR khỏi playbook + SKILL.md; Blender chỉ làm shot hero (G01/PDF).

**C-5 — CHỐT: bác "100% Blender EEVEE"; giữ 2 engine có vai trò rõ.**
Bằng chứng: playbook:136 ra lệnh bỏ nhánh Remotion, trong khi `SKILL.md:9` (Blender + Remotion), `pvm-production.md:8` ("hoặc REMOTION_LOOK=full") và toàn bộ `code/src/engine/` + 20+ video trong `code/src/videos/` tồn tại song song. Finn — nguồn của studio — bản thân là Remotion/Three.js; mromidev đã chứng minh look làm được trọn vẹn bằng Three.js/Remotion. Đây là quyết định kiến trúc, không phải số đo. Hành động: **Remotion/Three.js = route chính cho Short dọc 1080×1920** (sau khi implement dissolve — xem C-10); **Blender = shot hero** theo G01/PDF (X-ray, quả cầu, bàn chiến sự, bản đồ, báo chí, terrain flyover). Ghi rõ vai trò vào SKILL.md + playbook:136.

**C-6 — CHỐT: theo mode — toon `False`, PBR `True`; AO post-chain bật + skip mặt trắng.**
Bằng chứng: code đã chia đúng (`a_lib.py:86` `('use_gtao', PBR_MODE)`; `scene_director.py:230` False; `toon_world.py:347` False; `s03 scene.py:69` "NO SSAO… shadows stay bright (~50%)"). Mromidev lighting.md: "Do not add SSAO" — dữ liệu mới củng cố: **không thấy SSAO ở video Ricks nào** (deep_A/B/C: bóng = blob + ink). AO post-chain Three.js là cơ chế khác: `08_PREMIUM_LIGHT.md:35-36` "AO skips paper-white faces". Hành động: ghi luật theo mode vào `SKILL.md` + `pvm-style.md` (mỗi file thêm một câu điều kiện mode); kiểm tra code post-chain có skip AO trên mặt trắng không, nếu chưa thì ghi thành bug follow-up.

**C-7 — CHỐT: viền mực thắng cho route toon; lệnh cấm chỉ đúng cho route PBR.**
Bằng chứng: mromidev đo **74% cạnh hình học có viền** `#0b0a0c` ~3px; `09:50` Freestyle Crease Ink + Inverted-Hull (`INKX=3.4`); `a_lib.py:30` toon có ink, PBR ink = 0. Dữ liệu mới: nhân vật và set trong cả 15 video đều có viền mực ~3–4px (medium) đến 5–8px (close-up). Lệnh cấm ở `pvm-style.md:5` nằm trong bullet PBR nên chỉ đúng cho route PBR. Hành động: thêm điều kiện mode vào `pvm-style.md:5` ("CẤM viền SOLIDIFY — chỉ áp cho route PBR; route toon dùng Freestyle Crease Ink + Inverted-Hull").

**C-8 — CHỐT: 56–66s làm mục tiêu; thêm format ngắn và dài.**
Bằng chứng: playbook:17 vùng vàng 55–67s (**24/35 video** — đếm lại bằng script pass 4, xem C-28; playbook ghi 26 là sai); quy tắc PVM 56–66s (playbook:20, pvm-style:5, learnings:54). Dữ liệu mới (inventory_shorts.csv): **11/35 video nằm ngoài 55–67s** — ngắn: CJ 31s, _sUAX 35s, PL 39s, hdhg 40s, jpFJ 41s, PLe 45s, eQR3 45s, TgyH 47s, WbRd 54s; dài: uRkL 68s, t3OX 78s. Video ngắn gắn với format 1 set + long take; video dài nhất (78s) là truyện bi kịch. `02:28` "45–60s" vừa hẹp ở đầu trên vừa lệch khỏi vùng vàng. Hành động: giữ 56–66s làm mục tiêu; ghi rõ "chấp nhận 31–54s (1 set + long take) và 68–78s (truyện dài)"; sửa `02:28`.

**C-9 — CHỐT: 1 giọng duy nhất cho chuẩn Ricks.**
Bằng chứng: Ricks gốc = 1 narrator (F02, mromidev STYLE_BIBLE: một narrator ổn định); playbook:160 "DUY NHẤT 1 giọng… KHÔNG đổi sang giọng AI thứ 2". `02:41` "hoặc phân vai qua speaker" là tính năng engine, không phải chuẩn Ricks. Dữ liệu mới không thay đổi kết luận này (15 video đều 1 narrator). Hành động: sửa `02:41` thành "One narrator. Tính năng phân vai qua `speaker` chỉ dùng cho format ngoài Ricks (ví dụ series dub đa giọng), không dùng cho video Ricks-style."

**C-10 — CHỐT: thiếu sót tính năng, mức BLOCKING — implement dissolve cho Remotion.**
Bằng chứng: `Transitions.tsx:10-13` chỉ có `wipe | time_skip | flashback`; grep `dissolve|xfade|crossfade` trong `code/src/` không trúng chuyển cảnh thật; dissolve thật chỉ có ở Blender (`scene_director.py:553-581`, mặc định 4f). Dữ liệu mới làm mức độ nặng hơn: dissolve chiếm **65–100%** chuyển cảnh — nghĩa là **mọi video Remotion hiện tại đều nối shot sai chuẩn Ricks** (hard cut hoặc wipe phủ tối thay vì dissolve). Hành động: implement cross-dissolve 3–6 frame cho Remotion (consolidation 1.8); kiểm chứng bằng render test 2 scene + `transitions.csv` của checker; nếu việc lớn thì báo thành task riêng kèm ước lượng — không tự mở rộng scope.

**C-11 — CHỐT: 30fps thắng.**
Bằng chứng mới quyết định: **metrics.csv — cả 35 animated short đều fps = 30.0**; inventory res 1080×1920. 24fps chỉ ở `rick-style-short/SKILL.md:3,38` (skill Blender Cycles riêng) và `s06 render_s06.py:8` (cinema benchmark). Hành động: ghi rõ "30fps cho mọi video Ricks-style; 24fps chỉ dùng cho project cinema/benchmark riêng (s06) và skill legacy (rick-style-short)".

**C-12 — CHỐT: -15 dB.**
Bằng chứng: `02:41` + `learnings.md:10` "-15 dB (đã khóa…)"; `pvm-production.md:8` "~-15/-20 dB" là khoảng cho phép, không phải giá trị khác. Chênh lệch nhỏ. Hành động: sửa `pvm-production.md:8` thành "BGM -15 dB dưới giọng (cho phép -20 dB ở đoạn không lời / ambient)".

**C-13 — CHỐT: đỉnh vận tốc 40% (`ricks_ease_40`, F03).**
Bằng chứng: playbook:135 (F03) đỉnh 40% vs playbook:77 (mromidev motion.md) glide đối xứng đỉnh 50%. Cả hai cùng phủ nhận "ease-out burst" (STYLE_BIBLE cũ sai). Dữ liệu mới không đo được vị trí đỉnh (cần tracking vận tốc từng move) — không ngã ngũ thêm được. Chênh 10 điểm là khác biệt đo lường nhỏ. Hành động: chốt 40% khi implement; ghi chú 50% là phương án thay thế chấp nhận được.

**C-14 — CHỐT: quarantine `rick-style-short/` làm legacy.**
Bằng chứng: skill thứ hai tồn tại ở root repo (SKILL.md + START_HERE.md + 2 PDF) mà không file nào của skill chính nhắc tới (grep 0 kết quả); nó dùng 24fps, thế giới Poly-Haven-textured real-lit (= PBR), Windows + Claude desktop. Dữ liệu mới bác cả 3 điểm khác biệt của nó: dissolve 27% (đo được 65–100%), 24fps (đo được 30fps), PBR (đo được flat). Hành động: theo consolidation Q4 — đánh dấu legacy, không xoá; kiểm tra chiều ngược (rick-style-short có trỏ về animated-shorts-kit không — **đã kiểm tra ở pass 4, xem §16: 0 kết quả cả hai chiều, cô lập hoàn toàn**).

**C-15 — CHỐT: sửa SKILL.md + tạo `.agents/skills/`.**
Bằng chứng: `SKILL.md` 39 dòng; Quick Reference Map thiếu kit-reports/, 04, 08, 10, learnings.md, checker; không có `.agents/skills/` (chỉ 5 file rules); rule "PVM rules ALWAYS win" (`SKILL.md:7` + `pvm-production.md:2`) khuếch đại lệnh PBR ở `pvm-style.md:5` (xem C-4). Hành động: theo consolidation 1.1 — mở rộng SKILL.md, copy y hệt sang `.agents/skills/animated-shorts-kit/SKILL.md`, ghi rõ look chuẩn + caption VN bắt buộc + giọng chuẩn Bắc.

**C-16 — CHỐT: đơn vị âm tiết/giây, ~4,9 âm tiết/giây.**
Bằng chứng: playbook:20 "3,2–3,5 từ/giây" vs `02:28` "~4,9 âm tiết/giây" — khác đơn vị, không có chỗ quy đổi. Với tiếng Việt (~1–1,5 âm tiết/từ) hai con số nằm cùng khoảng nên đây là thiếu quy đổi, chưa chắc mâu thuẫn số học. Tốc độ tiếng Anh của Ricks (3,3–3,9 từ/giây, Beerwerd) không quy đổi trực tiếp sang tiếng Việt. Hành động: chốt **âm tiết/giây** làm đơn vị duy nhất cho video Việt (~4,9); ghi rõ không dùng từ/giây cho tiếng Việt.

---

## 12. Xung đột MỚI tìm thêm được (C-17 → C-24)

Đây là kết quả chính của pass 2: đối chiếu deep_A/B/C + metrics/transitions với repo, tìm ra những chỗ lệch **chưa có trong CONFLICTS.md**.

### C-17 — F03 "~1 hard cut/video, ASL 4,2s" đã CŨ với video Nov–Dec 2026 (HIGH)
- **Vấn đề:** đáp án chốt của C-1 (theo F03) chỉ còn đúng cho video tháng 10. Kênh đã cắt nhanh hơn từ tháng 11.
- **Bằng chứng [ĐO]:**
  - Oct (deep_A + deep_B đầu): WbRd 2, eSR 0, PL 1, CJ 1, PLe 1, lnY 0, 0m6G 0, DEe0 0, 7xS 0 — trung bình **0,6 hard cut/video**, ASL 3,3–4,3s (trừ PL 6,5s, CJ 10–15s).
  - Nov–Dec (deep_B cuối + deep_C): e9No (08/11) **5**, aD73 (15/11) **7**, R-mWV (17/11) **~3**, NpRAk (22/11) **6–7**, uvpU (06/12) **1**, fRiuA (07/12) **6** — trung bình **~4–5 hard cut/video**, ASL **2,3–3,2s**.
  - transitions.csv (detector — **xem C-25: KHÔNG phải giới hạn trên**): aD73 10, NpRAk 8, R-mWV 8, e9No 7, TRUkQ1wbV2E 12 (Mine Salting — ngoại lệ Beerwerd đã ghi: 15 cut).
  - deep_C §6.2.7 kết luận thẳng: "F03/Beerwerd không còn mô tả đúng nhịp cắt của video Nov–Dec 2026."
- **Hệ quả:** đề xuất Q1 trong checklist củng cố ("theo finn F03 + Beerwerd: ~1 hard cut, ASL 4,2s") **cần sửa** trước khi đưa cho Antigravity — nếu không, video VN sẽ cắt chậm hơn Ricks hiện tại.
- **Đáp án chốt (sửa pass 3 — xem C-27):** **lấy chuẩn Oct làm mặc định: 0–2 hard cut, ASL ~4s; nhịp nhanh chỉ dùng ở cao trào** (cụm cắt nhanh như fRiuA 3 cut/2,1s). Nhịp Nov–Dec (1–7 hard cut, ASL ~3s) KHÔNG phải chuẩn thống nhất — video Dec mới thứ hai (Strangest Tree 06/12) vẫn chỉ 1 cut, dissolve 91%. Không bao giờ 14–18 hard cut (C-1 vẫn đúng ở điểm này). **Thay đổi default này chờ user chốt (Q1 Phase 0)** vì nó đổi lựa chọn sáng tạo, không chỉ đổi số đo.

### C-18 — Dissolve có HAI họ; repo chỉ ghi họ nhanh (HIGH)
- **Vấn đề:** repo chỉ quy định dissolve nhanh 3–6 frame (playbook:134; `scene_director.py` mặc định 4f). Họ dissolve dài không có trong spec.
- **Bằng chứng [ĐO]:** deep_A §6.1 — dissolve dài **~15–30 frame (~0,5–1s)**, không tạo spike ở 30fps (diff/frame chỉ 2–8), chiếm **~1/2 số dissolve** ở video Oct (WbRd ~6/13, PLe ~5/8, eSR nhiều). deep_B và deep_C **không tìm thấy** dissolve dài ở batch của họ (deep_B: "Không có dissolve dài 1–2s nào trong batch"; deep_C đo trực tiếp ~3 frame) — họ dài có thể đã bị bỏ dần khi nhịp cắt nhanh lên.
- **Đáp án chốt:** bổ sung họ dài 15–30f vào spec chuyển cảnh; dùng cho video Oct-style chậm; mặc định vẫn là họ nhanh 3–6f. `encode_shots_with_dissolve` cần tham số chọn họ dissolve, không chỉ mặc định 4f. **Lưu ý phương pháp:** dissolve dài không đo được bằng scene detection hay frame 1fps — phải đo diff 30fps.

### C-19 — "Camera di chuyển 77%" understates thực tế (MEDIUM)
- **Vấn đề:** F03/playbook:135 ghi camera di chuyển ~77% thời gian. Số đo mới cao hơn nhiều.
- **Bằng chứng [ĐO]:** deep_C — camera nghỉ (still < 2 ở 10fps) chỉ **3,3–8,6%** → di chuyển **~91–97%**; deep_B — `still_share_2` = **0,0** ở cả 5 video, di chuyển ~90–95%; metrics.csv — `still_share_2` = **0,0** ở gần như mọi animated short (kể cả video chậm nhất PL).
- **Giải thích công bằng:** hai con số dùng ngưỡng khác nhau — F03 đếm "moving > 10%/giây" (73–83%), deep studies đếm "gần như không đứng yên" (diff < 2). Không phải F03 đo sai, mà **quy tắc viết trong repo sẽ bị đọc sai**: "di chuyển 77%" bị hiểu thành "đứng yên 23%", trong khi thời gian đứng yên thật chỉ 3–9%.
- **Đáp án chốt:** sửa quy tắc thành "**camera gần như không bao giờ đứng yên (nghỉ 3–9%); move rõ (>10%/giây) ~77% thời gian, còn lại là drift/creep chậm**". Giữ cả hai số kèm ngưỡng đo.

### C-20 — "DOF ~1/3 thời lượng" sai nếu hiểu DOF = blur ống kính (MEDIUM)
- **Vấn đề:** spec look thừa hưởng từ mromidev depth.md ("DOF ~1/3 thời lượng") và chuỗi post có bước DOF — nhưng blur ống kính thật gần như không tồn tại trong video Ricks.
- **Bằng chứng [ĐO]:** deep_A §6.4 — "DOF blur ống kính thật chỉ ~10–25% thời lượng, tập trung ở close-up/macro"; deep_B finding 5 — "Chỉ 1 ví dụ DOF rõ trong cả batch: 0m6G f0004"; deep_C §6.1.6 — "không có shallow DOF thật ở video nào". Chiều sâu thật được tạo bằng **haze khí quyển + tỉ lệ + foreground prop**.
- **Đáp án chốt:** DOF blur chỉ dùng ở close-up/macro (~10–25% thời lượng, có video 0%); **mặc định tách lớp bằng haze + foreground prop**, không bật DOF toàn video. Sửa spec look: ghi rõ "DOF ~1/3" của mromidev chỉ đúng nếu tính cả haze — nếu chỉ tính blur thì sai.

### C-21 — Luật đầu H/W 0,97–1,08 (F04) sai so với số đo (MEDIUM)
- **Vấn đề:** F04 trong file finn (repo root) quy định đầu H/W 0,97–1,08 — nhưng số đo thực tế thấp hơn và dao động rộng hơn.
- **Bằng chứng [ĐO]:** deep_A §6.3 — H/W đo được **0,82–1,0** (Edison 0,82–0,84; eSR f0015 0,93; CJ 0,95; PLe 0,93); deep_B — 0,89–0,93; deep_C — ~0,9–1,0. Mromidev characters.md: **0,93**. F04's 0,97–1,08 loại trừ cả số mromidev lẫn phần lớn số đo thực tế.
- **Đáp án chốt:** chấp nhận khoảng **H/W 0,82–1,0, thường ~0,9–0,93**; bác luật F04 0,97–1,08. (Audit N-1 đã xác minh tỉ lệ toàn thân không mâu thuẫn — xung đột này chỉ nằm ở H/W đầu, là điểm audit chưa kiểm tra.)

### C-22 — Mỗi video có 1 "chiêu" transition riêng — repo không dạy chiêu nào (MEDIUM)
- **Vấn đề:** repo chỉ dạy dissolve/cut (+ wipe/time_skip/flashback trong Transitions.tsx). Thực tế mỗi video Ricks có 1 transition signature không lặp lại.
- **Bằng chứng [ĐO]:** deep_A §6.1 — "Mỗi video có 1 'chiêu' transition riêng": wipe (WbRd @1,0s, strip đã xem), zoom-through mắt (PL @28,6s), morph list → wheel (CJ @25,6s), lighting dissolve ngày→đêm→ngày trong shot (PLe @20–21s), effect swap/glass-head (PL), popup Error trong shot (eSR); deep_C — overlay/double-exposure dissolve (uvpU0 map f0038, fRiuA ghost tài xế f0041).
- **Đáp án chốt:** bổ sung vào `03_CAMERA_GRAMMAR.md` một mục "signature transition": **mỗi video phải có 1 chiêu chuyển cảnh riêng, không lặp công thức video trước**. Danh sách chiêu đã thấy (kèm video mẫu) làm menu chọn — không copy shot cụ thể của Ricks, chỉ dùng loại kỹ thuật.

### C-23 — Workflow repo nhấn mạnh tái dùng kits grocery/downtown; Ricks dựng set custom từng video (MEDIUM)
- **Vấn đề:** studio finn (S) dạy "tái dùng cast 20 nhân vật + kits sẵn" với 2 kits chính grocery + downtown (L03). Thực tế Ricks gần như không dùng 2 set này.
- **Bằng chứng [ĐO]:** deep_B finding 6 — "Set custom theo từng video, không thấy grocery/downtown trong batch này"; deep_A/B/C — 15 video, grocery/downtown chuẩn xuất hiện **0 lần** (chỉ fRiuA dùng downtown kiểu thành phố custom, không phải kit finn); tái dùng chỉ trong cùng video (1 văn phòng nhiều góc) hoặc tái dùng gag prop qua video.
- **Đáp án chốt:** **kits là nguyên liệu, không phải set mặc định.** Mỗi video VN dựng set custom từ kits Việt (vn_props/vn_architecture) + prop custom; không dùng nguyên 1 kit làm set cho mọi video (video sẽ giống nhau và không giống Ricks). Giữ grocery/downtown trong repo làm 2 kit mẫu, không phải kit mặc định.

### C-24 — Wipe tồn tại trong Ricks (1 lần, video đầu tiên) nhưng Beerwerd nói không có; wipe của repo khác loại (LOW)
- **Vấn đề:** Beerwerd profile ghi "không wipe hình học" — nhưng video đầu tiên của kênh có wipe. Wipe trong `Transitions.tsx` của repo là panel đen trượt ngang — không giống wipe của Ricks.
- **Bằng chứng [ĐO]:** deep_A WbRd @1,0s — wipe đã kiểm chứng bằng strip: **dải sáng dọc quét trái→phải, 3 frame (48,4 / 44,2 / 26,7)**, NY ngày → Tokyo đêm. Đây là wipe duy nhất trong 15 video nghiên cứu sâu (4 video sau không wipe).
- **Đáp án chốt:** wipe là chiêu hiếm (1/15 video), dạng **dải sáng quét**, không phải panel đen. Sửa `Transitions.tsx`: wipe hiện tại (panel đen `#241726` trượt ngang) không khớp Ricks — hoặc bỏ wipe khỏi mặc định, hoặc đổi thành light-band sweep và chỉ dùng tối đa 1 lần/video.

---

## 13. Những gì CHƯA XÁC MINH ĐƯỢC (không được coi là luật)

- [x] **Vị trí dọc của caption: ĐÃ GIẢI QUYẾT (pass 3, 12/12/2026) — xem §7.1 và §15.** Tâm chữ ~70–71% chiều cao, cố định mọi video; repo 70% đúng; deep_A/B/C đều đo sai. Không còn là [CHƯA XN].
- [x] **Số liệu playbook tự nhận — ĐÃ ĐO TRỰC TIẾP 138/152 video (pass 6, 12/12/2026, xem §18.2):** "152 video · 35/35 Animated Shorts · 489,7 triệu views · 236K subs · ~334 triệu views · TB ~9,54M/video" (playbook:1-9). Inventory xác nhận **35 animated short 07/10–07/12/2026** (đúng số lượng + khoảng ngày). **Đếm lại bằng script từ inventory_shorts.csv (pass 4):** 31–35s = 2 ✓, 40–48s = **5 (playbook ghi 6 — SAI)**, 55–67s = **24 (playbook ghi 26 — SAI)**, >70s = 1 ✓; 3 video không rơi vào bucket nào (39s PL, 54s WbRd, 68s uRkL). **Đo trực tiếp bằng yt-dlp 12/12/2026 (pass 6):** tổng 466.469.050 trên 138/152 video (14 video thiếu do bot check — ZDy, uRkL + 12 video cũ — cần TB 1,66M/video mới chạm 489,7M: **khả thi nhưng CHƯA XÁC NHẬN nghiêm ngặt**); animated 326.145.027 trên 33/35 (TB 9,88M — **~334M ĐÚNG**); subs **239.000** (236K ĐÚNG); TB bucket 10,7M/9,1M/256K/649K đều ĐÚNG; 16/35 >10M: đo 15/33 — **CHƯA XÁC NHẬN** (cần 2 video thiếu); TB kỷ nguyên cũ ~100K–300K **SAI** (đo mean 1.336.419, median 479.229) — đây là lời giải cho mâu thuẫn số học của C-28. Bảng đầy đủ: `~/workspace/ricks-channel-study/views_check.csv` + `views_check_rest.csv`.
- [x] **Claim "Every Memory Has a Price (78s) tụt view mạnh — dài quá ngưỡng"** (playbook:18-19): số view đã đo (652.851 — playbook ghi 649K, ĐÚNG), nhưng nguyên nhân "dài quá ngưỡng" **bị dữ liệu bác → thành xung đột mới C-35 (pass 6, xem §18.5)**. Nguyên nhân thật **ĐÃ GIẢI QUYẾT (pass 9, xem §21.4)**: truyện HƯ CẤU + kết BUỒN (transcript faster-whisper xác nhận) phá công thức chuyện thật + payoff mỉa mai; tiêu đề trừu tượng duy nhất trong 35 animated; engagement cao (like 3,64%, comment 0,042%) chứng tỏ lỗi reach, không phải từ chối. Cơ chế phân phối (impressions vs CTR) vẫn cần dữ liệu YouTube Studio — không đo được từ ngoài.
- [x] **Tốc độ đọc tiếng Anh 3,3–3,9 từ/giây** (Beerwerd): **ĐÃ ĐO ĐỘC LẬP (pass 6, 12/12/2026, xem §18.3) — Beerwerd ĐÚNG.** faster-whisper 1.2.1 (base, int8, CPU, beam 5), model tải bằng curl (tải qua Python bị kẹt; cần `av==18.0.0` vì av 19 không tương thích). Railroads: 217 từ / 65,3s lời = **3,32 từ/giây** (199,4 từ/phút); Ancient Jar: 235 từ / 64,8s = **3,63 từ/giây** (217,6 từ/phút). Cả hai trong dải Beerwerd 3,3–3,9 từ/giây (201–235 từ/phút). Transcript tại `~/workspace/ricks-channel-study/pass6/transcript_{railroads,ancient_jar}_base.json/.txt`. **Nhắc lại: số này chỉ áp cho Ricks tiếng Anh; video Việt dùng ~4,9 âm tiết/giây (xem C-16, §7.2).**
- [ ] **Vận tốc camera chi tiết** (đỉnh %/giây, attack/release từng move): **vẫn [CHƯA XN] sau pass 4.** Đã kiểm tra: grep `px/frame|%/giây|%/frame|vận tốc|ease|attack|glide` trong deep_A/B/C chỉ trúng **1 dòng duy nhất là false positive** (deep_C:172 — mẫu caption "they attack", không phải số đo) → **deep studies không có bất kỳ số đo vận tốc trực tiếp nào**. `metrics.csv` chỉ có proxy: `mean_diff` (2fps, 160×90) của 15 video mẫu = **22,49–42,23** (thấp nhất R-mWV 22,49; cao nhất fRiuA 42,23) — nhưng mean_diff đo **tổng thay đổi khung hình** (camera + nhân vật + caption + nội dung trong shot đổi), **không tách được vận tốc camera**, không cho đỉnh %/giây hay vị trí đỉnh ease. Số đo vận tốc duy nhất đang có trong tay là **dải tham chiếu của Beerwerd** (10 video, từ report đo thử `gauge-test-shot/report.md`): tốc độ mở đầu 9–156 %width/s; zoom/push-in rate trung vị mỗi shot 5,15–15,93 %/s (median 9,66) — đây là dải tham chiếu, không phải đỉnh từng move. F03 (đỉnh ~40%) và mromidev (glide đối xứng ~23f, đỉnh 50%; push-in 0,14%/frame) vẫn là claim nguồn thứ cấp, chưa đo lại. C-13 vì vậy chưa ngã ngũ thêm được. **Phương pháp đo cho lần sau:** optical flow (LK + RANSAC như pipeline F03) trên video 30fps, tracking vận tốc từng move → vẽ đường cong vận tốc → đọc vị trí đỉnh (% move) và đỉnh %/giây; tách riêng push-in/pull-back/tilt/pan. [CHƯA XN]
- [x] **Vận tốc camera — ĐỘ LỚN ĐÃ ĐO (pass 8, 12/12/2026), VỊ TRÍ ĐỈNH VẪN [CHƯA XN] — xem §20.2.** Optical flow LK + RANSAC trên video 360p 30fps: Railroads vận tốc median **37,7 %/s** (moving >10 %/s 77% — khớp đúng F03; mở đầu 68,9 %/s; push-in median 15,59 %/s — đều trong dải Beerwerd); Ancient Jar median **13,8 %/s** (moving 59%; mở đầu 10,5 %/s; push-in 8,82 %/s — đều trong dải Beerwerd). Vị trí đỉnh vận tốc trong move: median **38%** (Railroads) vs **48%** (Ancient Jar), phân tán rộng — không phân biệt được 40% với 50%; C-13 giữ nguyên [CHƯA XN]. **Pass 9 (12/12/2026):** thêm 2 video (Tree 25 move median 56%, Spike 22 move median 51%) — pooled 4 video, 89 move: median **50,9%**, mean 52,3%, p25 31,2%, p75 68,4%, std 25,8%; histogram gần phẳng, 10/89 move đỉnh ở 90–100% (nhiễu argmax) — median ~51% KHÔNG phải bằng chứng cho 50%; C-13 **vẫn [CHƯA XN]** (xem §21.2).
- [ ] **Engine thật của Ricks (Blender hay Three.js):** không chứng minh được từ pixel ở mức stylized này. Chỉ chứng minh được cách dựng/look (card 2D, thế giới phẳng, ink ~3px, blob shadow, texture vẽ tay, DOF chọn lọc). Mọi câu nói "Ricks dùng X" phải kèm giới hạn này. [CHƯA XN — và không đo được bằng phương pháp hiện tại]
- [ ] **Âm thanh chi tiết ngoài LUFS:** SFX, nhạc nền cụ thể, F0 giọng Việt — chưa đo trong pass này (deep studies không đo audio trừ LUFS ở deep_C). **Pass 9 đo thêm trên t3OX (xem §21.4):** loudnorm −14,05 LUFS / LRA 1,90 / TP −1,94 (video thứ 3 xác nhận −14); nền BGM ≈ −25dB (bracketing silencedetect — sàn mix −30→−25dB), tức ~8dB dưới giọng, so với luật repo BGM −15dB — **chưa gọi là xung đột** (đo gián tiếp, chỉ 3 khoảng lặng ngắn, không có đoạn BGM thuần). Tỉ lệ BGM/lời chính xác vẫn [CHƯA XN] — cần tách stem (Demucs). **Pass 18 GIẢI QUYẾT MỘT PHẦN (xem §30.4):** `aud.json` (nghiên cứu Nov 8 của chính repo, 19 video) cho bed **14,4–23,5 dB dưới giọng, median 19,8, TB 19,0**; repo −15 dB + ducking nằm trong dải → không thành xung đột; nhưng aud.json không có phương pháp/script sinh ra nó, và `public/bgm/` không có trong repo nên phía repo chưa đo được — **còn mở một nửa: cần đo tỉ lệ bed-under-voice trên 1 mix VN render thật để đóng hẳn.** Demucs vẫn chưa thử lại (chờ phê duyệt user).
- [x] **Camera jitter / độ mượt (tham chiếu 0,15–0,8px, accel 0,3–1,5): ĐÃ GIẢI QUYẾT (pass 15, 12/12/2026 — xem §27.2).** Nguồn số tìm thấy: finn K08 header (`finn-x-blender-mcp.md:8416`, cũng là nguồn của `camera.ts` repo): "Handheld noise ~0 (reference measured 0.15-0.8 px rms @1080)" — số không phải do repo bịa, mà từ finn; `tools/refjit.py` vẫn không tồn tại trong repo (chỉ là tên gọi metric trong comment `check_framing.ts:145-146`). Đo độc lập bằng đúng metric của `check_framing.jitter()` (LK + RANSAC partial-affine từng cặp frame, motion điểm giữa khung, cumulative vs fit bậc 2 cục bộ 11 frame, residual RMS, ×3 từ 360p lên 1080p; split-half kiểm soát nhiễu estimator): Railroads engineer 43,5–47s (pull-back chậm): jitter **0,453/0,531px**, accel **1,003/1,070 px/f²**; Ancient Jar 24–27,5s (push-in chậm): jitter **0,206/0,206px**, accel **0,360/0,341 px/f²** — cả hai đều trong dải tham chiếu (0,15–0,8 / 0,3–1,5); split-half khớp ≤0,08px (tín hiệu thật, không phải nhiễu). Đo toàn video (jitter median ~11px) và shot nhanh boss 15–18,5s (2,6–4,2px, split-half lệch 1,64px) đều bị nhiễm dissolve/chuyển động nhanh/face-swap — KHÔNG dùng làm bằng chứng bác; tham chiếu ghi rõ "clean shots" nên chỉ áp cho shot sạch/chậm. Kết luận: tham chiếu NHẤT QUÁN với số đo — không phải xung đột. Script: `~/workspace/ricks-channel-study/pass15/jitter_measure.py`.
- [x] **S6 caption-overlap (>60% beat với tâm vật trong band [0,64, 0,77]): ĐÃ GIẢI QUYẾT (pass 16, 12/12/2026 — xem §28.2).** Nhất quán với Ricks ở tỉ lệ nhân vật điển hình — không phải xung đột, nhưng biên mỏng: tâm mặt 0/78 frame trong band (3 video, 1fps); tâm bbox nhân vật (ước lượng hình học ~3,15 đầu, kẹp khung) trong band 26–31% frame, max cửa sổ 5s liên tiếp = 60% (CJ, RR) — đúng bằng ngưỡng, KHÔNG vượt (>60% mới flag); chuỗi in-band liên tục dài nhất sau khi loại 3 false positive (f013 tờ 100 đô, f014 panel máy, f028 dial) là 3s (CJ f015–f017, RR f018–f020). Lưu ý: ở tỉ lệ cực đoan 3,8 đầu, CJ có cửa sổ 10s đạt 9/10 — S6 sẽ flag nếu nhân vật cao + khung thấp; kiểm tra lại nếu đổi tỉ lệ nhân vật. Script: `pass16/s6_measure.py`, `s6_measure2.py`.
- [x] **Chiều ngược của C-14: ĐÃ GIẢI QUYẾT (pass 4, 12/12/2026) — xem §16.** Grep toàn bộ `rick-style-short/` (mọi file, mọi đuôi: md/txt/json/py/ps1) tìm `animated-shorts-kit|vietnam-animated|animated shorts kit` = **0 kết quả**; `pdftotext` cả 2 PDF rồi grep = **0 kết quả**; `CREDITS.md` chỉ ghi Poly Haven / Quaternius / Freesound ("Not affiliated with or endorsed by Anthropic or Rick's Clips"); `START_HERE.md` mô tả skill độc lập (Windows + Claude desktop + Blender 5.3, cài bằng unzip + mở tab Code), không nhắc tới skill chính. **Kết luận: hai skill không trỏ nhau cả hai chiều — cô lập hoàn toàn.** Xóa khỏi danh sách [CHƯA XN].

---

## 14. Quy trình làm 1 video Việt (tóm tắt thực hành, theo thứ tự)

1. **Chọn chuyện + fact-check** (chuyện thật ít biết về người Việt / lịch sử Việt; số liệu nhỏ chính xác; không bịa). [§1]
2. **Viết kịch bản theo arc §1** (hook → 3–6 beat → pivot "Chuyện là…" → payoff; 190–225 từ; 56–66s mục tiêu). [§1 + §7.2]
3. **Shot brief theo phương pháp R** (duyệt frame mẫu trước → viết shot brief → dựng theo frame đó → chứng minh bằng 1 frame test → mới render full). [REPO: consolidation 1.3 — file `00_METHOD.md` cần trích]
4. **Dựng set custom** từ kits Việt + prop custom; 1 set chính + 1–2 set phụ; foreground luôn có; biển hiệu đúng ngôn ngữ/thời đại. [§4]
5. **Cast nhân vật Việt** từ 19 ID đã có (costume = identity, không trùng nhau); mặt swap, không lip-sync; frontal tuyệt đối. [§3]
6. **Camera theo §2:** push-in mặc định, đổi chủ thể mỗi ~2,2s trong shot, camera gần như không nghỉ; **chuyển cảnh dissolve 3–6f là mặc định** (Remotion phải có dissolve thật — xem C-10); chọn **1 chiêu signature transition** cho video này. [§2]
7. **Caption 1–3 từ + giọng chuẩn Bắc ~4,9 âm tiết/giây + BGM -15 dB + master -14 LUFS.** [§7 + §8]
8. **Gates trước render:** `npm run gates` pass → `npm run still` kiểm tra frame → render full trên máy user. [§10]
9. **Đo bằng checker Beerwerd** (`--shots` từ timeline, transcribe `vi`) → `judged.md` chấm bằng mắt → sửa 3 khác biệt lớn nhất → đo lại. **Mắt người quyết định cuối, không phải số đo.** [§10]
10. **Publish:** tiêu đề 4–8 từ < 55–65 ký tự; thumbnail text đậm + badge + branding; câu chốt bình luận; không intro/outro/CTA trong video. [§1 + §9]

---

## 15. Đối chiếu pass 3 với FULL_STUDY.md (12/12/2026)

Pass 3 đối chiếu toàn bộ checklist này với `~/workspace/ricks-channel-study/FULL_STUDY.md` (209 dòng, về 12/12/2026) + kiểm chứng lại các con số gốc (`transitions.csv`, `metrics.csv`, `inventory_shorts.csv`, `deep_A/B/C.md`, `transitions.py`). Kết quả: **3 xung đột mới (C-25 → C-27)** + 4 con số đã sửa trong các mục cũ + **1 mục [CHƯA XN] lớn đã giải quyết (vị trí caption)**.

### 15.1. Xung đột mới

### C-25 — "Số cut máy là trần trên" SAI: máy đếm cut sai cả hai chiều (HIGH)
- **Vấn đề:** checklist (§2.3, C-17) và FULL_STUDY (§3, §8) đều ghi số cut của detector là "giới hạn trên / trần trên" của hard cut thật — với lý do máy nhầm whip thành cut nên chỉ có thể đếm thừa, không đếm thiếu. **Sai.**
- **Bằng chứng [ĐO]:**
  - fRiuA: `transitions.csv` máy = **4 cut** < mắt kiểm chứng = **6 cut** (deep_C: cụm 3 cut/2,1s ở 26,97→27,93→29,1s).
  - Mine Salting (TRUkQ1wbV2E): máy = **12** < Beerwerd (mắt) = **15 cut**.
  - R-mWV: máy = **8** > mắt = **1 (+2 nghi)** (deep_C).
  - Railroads: máy = **1** > mắt = **0** (false positive ở 44,03s, tilt liên tục).
  - Hai phương pháp máy khác nhau cũng vênh nhau: R-mWV `transitions.py` (ngưỡng thích ứng med+5*mad) = 8, deep_C (spike >45 cố định) = 1; fRiuA 4 vs 6.
- **Đáp án chốt:** số cut máy là **ước lượng sai cả hai chiều**, không phải giới hạn trên. Chỉ dùng máy để ước tỉ lệ dissolve (tổng hợp 87,9%, trung bình mỗi video 0,90 — ổn định hơn); **số cut tuyệt đối chỉ lấy từ mắt** (tile/strip 10fps). Đã sửa §2.3 (bỏ cụm "giới hạn trên", thêm cảnh báo bỏ sót) và C-17.

### C-26 — FULL_STUDY §4.2 gán nhầm số đầu 24–26% sang close-up (MEDIUM)
- **Vấn đề:** FULL_STUDY §4.2 ghi "close-up tới 24–26%". Số 24–26% thực ra là số **medium shot** trong tóm tắt của deep_B:465 — FULL_STUDY gán nhầm sang close-up.
- **Bằng chứng [ĐO]:** close-up đo được tới **33–47%**: deep_B 0m6G f0004 38%, f0055 47%; 7xS f0033 36%, f0047 39%; deep_A Edison f0004 47%. Checklist §3.2 "close-up 30–47%" là đúng và được giữ.
- **Đáp án chốt:** close-up = **30–47%** (checklist đúng, FULL_STUDY sai); bổ sung dải còn thiếu vào §3.2: **medium gần / 2-shot ~21–39%** (7xS f0001 21% khom người, f0033 36%, f0047 39%, sếp 25%) — dải này nối khoảng trống giữa medium-wide 15–19% và close-up 30–47%.

### C-27 — Đề xuất nhịp cắt mặc định: FULL_STUDY vs C-17 mâu thuẫn nhau (MEDIUM — chờ user chốt)
- **Vấn đề:** FULL_STUDY §7.3 đề xuất "lấy chuẩn Oct làm mặc định, dùng nhịp nhanh chỉ ở cao trào"; đáp án C-17 trong checklist (pass 2) gọi nhịp Nov–Dec là "chuẩn hiện tại" (1–7 hard cut, ASL ~3s). Hai đề xuất mâu thuẫn nhau ở **default**.
- **Bằng chứng [ĐO]:** nhịp Nov–Dec KHÔNG đồng đều — video Dec mới thứ hai (Strangest Tree 06/12) vẫn chỉ 1 cut, dissolve 91%, giữ phong cách cũ nhất; trong khi fRiuA (07/12) có 6 cut. "Nhịp Nov–Dec" không phải một chuẩn thống nhất mà là trung bình của hai thái cực.
- **Đáp án đề xuất (chờ user chốt — Q1 Phase 0):** theo FULL_STUDY — **Oct làm mặc định (0–2 cut, ASL ~4s), nhịp nhanh chỉ ở cao trào**. Đã sửa đáp án C-17 theo hướng này và ghi rõ chờ user chốt, vì đây là lựa chọn sáng tạo, không chỉ đổi số đo.

### 15.2. Các con số đã sửa trong checklist (pass 3)
1. **Chiều cao nhân vật (§0, §3.2): 2,5–3,8 → 2,4–3,8 đầu.** Đầu 2,4 là Railroads f0047 (deep_B) — nhưng chân bị ray vàng foreground che + góc máy thấp nên khoảng sạch khi đứng thẳng vẫn ~2,5–3,8.
2. **Độ lệch chuẩn luma (§0): 45–69 → 45,1–71,8.** Tính lại từ `metrics.csv` (35 animated): cao nhất DEe0 71,8; thấp nhất R-mWV 45,1. Số 69 cũ đọc sai max.
3. **Camera di chuyển (§0, §2.2): thêm phân tầng theo thời kỳ.** Blanket "91–97%" chỉ đúng video giữa–cuối kỷ nguyên; video Oct đầu chỉ **65–80%** (deep_A: WbRd 70–75%, eSR 75–80%, PL 65–70%, PLe 65–70%; CJ ~90% là ngoại lệ).
4. **Vị trí dọc caption (§7.1, §13): [CHƯA XN] → ĐÃ CHỐT ~70–71% cố định** (xem §15.3).
5. **Bổ sung (§3.2, §4.3):** dải đầu medium gần / 2-shot ~21–39% (xem C-26); shot type phone UI đọc được (fRiuA f0055) vào §4.3.

### 15.3. Vị trí dọc caption — ĐÃ GIẢI QUYẾT (đo lại trực tiếp, pass 3)
- **Phương pháp:** detector chuyên biệt cho chữ có viền — pixel trắng (R,G,B > 200) có pixel tối (< 70) kề trong ±3px cùng hàng — chạy trên toàn bộ frame 1fps của 15 video nghiên cứu sâu (~900 frame, 360×640). Detector trắng thuần (bản đầu) bị lừa bởi biển hiệu/vỉa hè nên đã bỏ; detector chữ-viền mới này được kiểm chứng bằng textmap ASCII trên 2 frame (WbRd f0030 "sure", 7xS f0020 "my railroad."): chữ caption nằm ở y 440–470, đúng vị trí detector báo.
- **Kết quả:** median mỗi video đều = **0,706** (y ≈ 452/640), p10–p90 chỉ 0,703–0,707 — caption **cố định ở ~70–71% chiều cao, không đổi theo video hay thời kỳ**. Chữ chiếm dải y ~440–470 (69–73%), tâm ~71%, căn giữa ngang.
- **Kết luận:** repo `Video.tsx:169` "centre 70% height" là **ĐÚNG — giữ nguyên, không sửa**. Ba số deep_A (60–65%), deep_B (87–94%), deep_C (82–88%) **đều đo sai** — ước lượng bằng mắt trên thumbnail/contact sheet nhỏ, và/hoặc nhầm chữ diegetic trên biển hiệu với caption (vd biển "REAL ME ID #0001" ở y ~0,77–0,83 trong WbRd f0030). Mục này xóa khỏi §13 [CHƯA XN].

### 15.4. Những chỗ FULL_STUDY viết chưa chính xác (ghi nhận, không phải lỗi checklist)
- FULL_STUDY §2: "`still_share_2` = 0,0 ở cả 35 video" — thực tế **5 video có 0,008–0,013** (LC8h, PLe, QlDP, VKsa, t3OX). Checklist đã viết đúng ("gần như mọi video") nên không cần sửa.
- FULL_STUDY §2: "25/35 video ở 55–68s" (theo `inventory_shorts.csv`, duration nguyên giây) vs `metrics.csv` đếm được 24/35 — hòa giải được: video uRkL là 68,0s trong inventory nhưng **68,13s đo thực**, nên rơi ngoài ngưỡng ≤68s khi dùng số đo thực. Playbook "26/35" vẫn sai. Checklist §13 giữ nguyên (24/35 trong 55–67s theo inventory).
- Tổng hard cut mắt: checklist cộng lại A 5 + B 5 + C ~23–24 ≈ 33–34; FULL_STUDY ghi "~30 (A ~5, B 5, C ~21)" — chênh ~2–3 ở batch C, trong sai số "~" của ước lượng, không phải xung đột.

### 15.5. Những chỗ đã đối chiếu và KHỚP (không cần sửa)
- Nhân vật 2,4–3,8 đầu, tâm 3,0–3,3; đầu H/W 0,82–1,0 tâm ~0,93; đầu medium-wide 15–19% (~55px/360px); 0 shot sau lưng; biểu cảm swap cả mặt, không lip-sync.
- Dissolve là join mặc định (máy 87,9% tổng hợp, mắt ~78–88%; Oct ~90–100%, Nov–Dec ~65–91%); dissolve nhanh 3–6f + họ dài 0,5–1s ở video Oct.
- LUFS −14,05→−14,11 (khớp Beerwerd gần tuyệt đối); caption 1 từ mặc định, ~1 từ/giây; thời lượng chuẩn hoá 55–68s từ 19/10; Railroads 0 hard cut thật.
- Set custom từng video (grocery/downtown 0 lần trong mẫu 15); DOF blur thật chỉ ~10–25%; shot type mới (infographic, dashcam overlay, map-overlay dissolve, phone UI); 3 kỷ nguyên kênh + hiatus 67 ngày + 2 tuần không đăng 23/11–05/12.
- Chưa đo được từ/giây lời kể và F0 — vẫn [CHƯA XN] (cần transcript/whisper), giữ nguyên ở §13.

### 15.6. Kết luận quy tắc dừng
- Pass 2 tìm **8 xung đột mới** (C-17→C-24). Pass 3 tìm **3 xung đột mới** (C-25→C-27).
- **Quy tắc dừng CHƯA đạt** (cần hai lượt liên tiếp không còn xung đột mới). Cần **pass 4** sau khi xử lý C-25→C-27 — tập trung vào các mục [CHƯA XN] còn lại ở §13 (số view playbook, tốc độ đọc Anh, vận tốc camera chi tiết, chiều ngược C-14) và kiểm chứng lại các đáp án đã sửa ở pass 3.

## 16. Pass 4 — xử lý các mục [CHƯA XN] còn lại (12/12/2026)

Pass 4 rà lại toàn bộ §13 bằng file thô hiện có (inventory/inventory_shorts/metrics/transitions/FULL_STUDY/deep_A/B/C + grep trực tiếp trong clone repo). Kết quả: **1 xung đột mới (C-28)** + **1 mục [CHƯA XN] đã giải quyết dứt điểm (chiều ngược C-14)** + 2 mục ghi rõ phương pháp đo cho lần sau (tốc độ đọc Anh, vận tốc camera) + 3 mục vẫn [CHƯA XN] vì thiếu dữ liệu hoặc không đo được bằng phương pháp hiện tại.

### 16.1. Xung đột mới

### C-28 — Bảng duration của playbook đếm sai + các số view tự nhận không khớp nhau (MEDIUM)
- **Vấn đề:** playbook:17 tự nhận "Dữ liệu kiểm chứng 100% toàn kênh" nhưng bảng duration đếm sai 2 bucket và bỏ sót 3 video; các số view trong cùng file không khớp nhau về số học; và playbook:6 khẳng định đã "thống kê view/like/comment/thời lượng của toàn bộ 152 video" + có "100% transcript của cả 35/35 video" — trong khi không file nào trong repo hay thư mục nghiên cứu chứa dữ liệu view/like/comment hay transcript Ricks.
- **Bằng chứng [ĐO] (đếm bằng script từ `inventory_shorts.csv`, 35 animated short):**

  | Bucket playbook:17 | Playbook ghi | Đếm thật | Kết luận |
  |---|---|---|---|
  | 31–35s | 2 | 2 (31, 35) | ✓ đúng |
  | 40–48s | 6 | **5** (40, 41, 45, 45, 47) | ✗ sai |
  | 55–67s (VÙNG VÀNG) | **26** | **24** | ✗ sai |
  | >70s | 1 | 1 (78) | ✓ đúng |
  | **Tổng các bucket** | 35 | **32** | 3 video không rơi vào bucket nào: **39s (PL), 54s (WbRd), 68s (uRkL)** |

  - Đếm chi tiết vùng vàng 56–66s (quy tắc PVM): **21/35**; 55–68s: 25/35 (khớp FULL_STUDY §2 "25/35"); trung vị 60,0s.
  - Nội bộ playbook:17 cũng vênh: "14/16 siêu hit >10M" nhưng chỉ liệt kê **13 giá trị** (36,2M · 33,5M · 19,5M · 17,7M · 15,0M · 14,3M · 13,9M · 12,9M · 12,0M · 11,4M · 11,1M · 10,3M · 10,2M).
  - Số học tổng view không khớp: playbook:3 ghi tổng **489,7M**; playbook:4–5 ghi animated ~334M + 117 clip cũ "trung bình ~100K–300K" → tổng suy ra chỉ **345,7–369,1M**, **thiếu 120,6–144,0M** không giải thích được. (Lưu ý: phép tính này dùng chính các số playbook tự nhận; vì số gốc chưa kiểm chứng được nên đây là bằng chứng nội bộ mâu thuẫn, không phải số đo độc lập.)
  - Mô tả kỷ nguyên cũ "117 clip cắt phim 6–31s" (playbook:4) cũng không khớp inventory: 7 movie clip dài **71–109s** và 9 short thiếu meta do bot-check.
- **Hệ quả:** kết luận vùng vàng (55–67s là bucket đông nhất, 24/35) **vẫn đúng về định tính** — sai số đếm không đổi đáp án C-8 — nhưng dòng "kiểm chứng 100%" ở playbook:3 **không còn đứng được**; mọi số view trong playbook (489,7M / ~334M / TB 10,7M / 9,1M / 256K / 649K / 16/35 >10M) phải coi là **chưa kiểm chứng** cho tới khi đối chiếu trực tiếp YouTube. Claim "Every Memory Has a Price (78s) tụt view mạnh" (playbook:18-19) cũng vẫn [CHƯA XN] vì cùng lý do.
- **Đáp án chốt:** sửa playbook:17 thành 40–48s = 5, 55–67s = 24, bổ sung bucket cho 39s/54s/68s (hoặc ghi rõ 3 video ngoài bucket); gỡ hoặc hạ cấp dòng "kiểm chứng 100%" ở playbook:3; mọi số view giữ nguyên trạng thái [CHƯA XN] cho tới khi có dữ liệu view thật.

### 16.2. Các mục [CHƯA XN] đã xử lý ở pass 4
1. **Chiều ngược C-14 — ĐÃ GIẢI QUYẾT.** Hai skill không trỏ nhau cả hai chiều (grep toàn bộ file + cả 2 PDF = 0 kết quả; xem §13 đã cập nhật). Không phải xung đột mới — đây là phần kiểm tra còn thiếu của C-14, nay đã đóng.
2. **Số liệu playbook — GIẢI QUYẾT MỘT NỬA.** Phần đếm duration đã xác minh → thành C-28 (sai). Phần view/sub (489,7M, ~334M, 236K subs, các TB) vẫn [CHƯA XN] vì inventory không có cột view/sub — cần đối chiếu YouTube trực tiếp, không làm được từ file thô.
3. **Tốc độ đọc tiếng Anh — VẪN [CHƯA XN], đã có phương pháp đo.** Không có transcript Ricks nào trong file thô; transcript duy nhất trong repo không phải video Ricks; Whisper chưa cài. Phương pháp đã ghi ở §13 (whisper base → đếm từ / giây có lời). Số 3,3–3,9 từ/giây hiện chỉ dựa vào Beerwerd (nguồn thứ cấp).
4. **Vận tốc camera chi tiết — VẪN [CHƯA XN], đã có proxy + phương pháp đo.** Deep studies không chứa số đo vận tốc trực tiếp nào (grep chỉ trúng 1 false positive); mean_diff 22,49–42,23 chỉ là proxy thay đổi khung hình; dải tham chiếu Beerwerd (mở đầu 9–156 %width/s; zoom/push-in 5,15–15,93 %/s) là số đo vận tốc duy nhất đang có. Phương pháp đo lại đã ghi ở §13 (optical flow LK + RANSAC như F03). C-13 không thay đổi.
5. **Engine thật của Ricks — VẪN [CHƯA XN], không đo được bằng phương pháp hiện tại.** Không có thêm dữ liệu mới ở pass 4.
6. **Âm thanh chi tiết ngoài LUFS (SFX, BGM, F0 giọng Việt) — VẪN [CHƯA XN].** FULL_STUDY §4.5 xác nhận chỉ LUFS được đo (batch C); không có dữ liệu audio khác trong file thô.
7. **Claim "Every Memory Has a Price tụt view mạnh" — VẪN [CHƯA XN]** (cùng lý do thiếu dữ liệu view như mục 2).

### 16.3. Kết luận quy tắc dừng
- Pass 2 tìm **8 xung đột mới** (C-17→C-24). Pass 3 tìm **3 mới** (C-25→C-27). Pass 4 tìm **1 mới** (C-28).
- **Quy tắc dừng CHƯA đạt.** Pass 4 ≠ 0 nên bộ đếm "hai lượt liên tiếp bằng 0" chưa bắt đầu: cần **pass 5 = 0 VÀ pass 6 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. **Không tự chốt danh sách ở pass 4.**
- Pass 5 nên tập trung: (a) đối chiếu YouTube trực tiếp để kiểm chứng các số view/sub của playbook (cần truy cập kênh, không làm được từ file thô); (b) cài whisper + transcribe 1–2 video mẫu để đo tốc độ đọc Anh; (c) rà lại các đáp án đã sửa ở pass 3 (C-17, C-25→C-27) xem có chỗ nào dữ liệu mới làm lung lay không; (d) kiểm tra code repo có implement đúng các đáp án đã chốt không (dissolve Remotion, cổng hard cut, GTAO theo mode) — hướng kiểm tra chưa làm ở các pass trước.

---

## 17. Pass 5 — kiểm tra CODE có thực hiện đúng đáp án đã chốt không (12/12/2026)

Hướng mới, chưa làm ở các pass trước: đọc code trong `~/workspace/vak-check` (HEAD 428067e) và đối chiếu từng đáp án đã chốt (C-1→C-28) với code thực tế. Phương pháp: đọc file code (không đoán từ tên file), tính số hiệu dụng (cInf sau scale, tâm caption sau transform, tỉ lệ nhân vật từ hằng số SK), grep kiểm tra enforcement (gate/threshold) có tồn tại không. Kết quả: **6 xung đột mới (C-29 → C-34)** + 1 mục kiểm chứng mở từ C-6 nay đã có đáp án (AO skip mặt trắng: CÓ trong code) + rà lại C-25/C-26/C-27 đều còn đứng.

### 17.1. Xung đột mới

### C-29 — Bảng SINGLE trong camera.ts đặt đầu quá to so với số đo Ricks (HIGH)
- **Vấn đề:** `camera.ts` — bảng `SINGLE` (head width = tỉ lệ chiều rộng khung): ECU 1,0 / CU 0,8 / MCU 0,6 / MS 0,46. Solver `rectFor` + `solveFit` ép đúng đầu nhân vật vào đúng tỉ lệ này (MS: đầu rộng 46% khung).
- **Bằng chứng [CODE vs ĐO]:** đáp án chốt §3.2: medium-wide 15–19%, medium-near/2-shot 21–39%, close-up 30–47%, extreme close-up 50–83%. Code MS (46%) = close-up của Ricks; code MCU (60%) = extreme close-up; code CU (80%) = sát trần extreme close-up; ECU (100%) = đầu rộng hơn cả khung. Thang size của code chặt hơn Ricks ~1 nấc ở mọi rung.
- **Mức độ ảnh hưởng:** video trong repo dùng MCU 74 lần, MS 59 lần, FS 59 lần, WS 42 lần (grep `code/src/videos/`; không video nào dùng CU/ECU/EWS) — đa số shot gần đều bị framed chặt hơn Ricks.
- **Phụ:** rect FS/WS cũng chặt: FS single `[-0.8, 0.8, -0.8, 0.7]` → toàn thân chiếm ~75% chiều cao khung (tính từ solver: box cao 1,342m ép vào rect cao 1,5 NDC; đầu ~51% chiều rộng khung), trong khi full-body lớn nhất của Ricks chỉ ~57% chiều cao khung (medium-near, đầu 21–39%); WS single `[-0.5, 0.5, -0.62, 0.1]` → đầu ~25% chiều rộng khung, to hơn cả medium-wide của Ricks (15–19%). EWS (`[-0.3, 0.3, -0.5, -0.1]` → đầu ~14%) thì hợp lý.
- **Đáp án chốt:** sửa bảng SINGLE + rect FS/WS theo số đo §3.2 (MS ~0,17; MCU ~0,3; CU ~0,4; ECU ~0,6–0,8) hoặc đổi tên size cho đúng với những gì code đang render (MS hiện tại thực chất là CU). Kiểm chứng bằng still render sau khi sửa (`npm run still`).
- **SỬA pass 6 (12/12/2026 — có bằng chứng render thật, xem §18.1):** kết luận "MS: đầu rộng 46% khung" là **SAI về mặt render**. 46% là chiều rộng **hộp mũ** mà solver fit vào rect, không phải mặt vẽ ra. Still render thật (`01_example`, frame 60, MS youngman đội boater): mặt đo được **36,9–38,0%** chiều rộng khung (3 phương pháp đo độc lập khớp nhau), đúng dự đoán từ công thức 46% × k(≈1,06) / HAT_W(boater 1,32) ≈ 36,8%. Nguyên nhân: `charPts` đặt `cheekL/cheekR` ở `wHalf = rx × max(1,08, HAT_W[hat])` (`camera.ts:54`), còn rig vẽ mặt bằng `SK.RX` không phóng đại (`rig.tsx:464`). **Đáp án chốt MỚI cho bảng SINGLE (tính theo MẶT render ra, sau khi sửa C-36 để solver fit theo mặt):** MS ~0,17; MCU ~0,3; CU ~0,4; ECU ~0,6–0,8. Nếu chỉ sửa số trong bảng mà KHÔNG sửa solver (vẫn fit hộp mũ), phải chia số bảng cho hệ số mũ (1,08–1,4) — cách này vẫn để lại C-36, nên **sửa solver mới là đáp án đúng**. MS render ra hiện tại (~37% với boater, ~45% với nhân vật không mũ) nằm ở ranh giới medium-near/close-up — **không còn là vi phạm rõ ràng như pass 5 viết**; MCU/CU/ECU vẫn quá chặt (xem C-36). FS/WS phụ (đầu ~51% / ~25%) vẫn đứng — tính lại có hệ số mũ cho thấy y-fit vẫn là ràng buộc chính, số không đổi.

### C-30 — Cổng hard cut không được enforce ở đâu (HIGH)
- **Vấn đề:** `pvm-production.md:6` ra lệnh "Cổng kiểm cứng... qa_motion.py PASS (Short: ≥95% động, ≤0.7s im, ≤2 hard cuts)". Nhưng `qa_motion.py` đo `hard_cuts` (metrics) mà KHÔNG đặt ngưỡng nào cho nó — targets list chỉ có anything_moving/local_moving/dead_frames/longest_dead/avg_moving_area/comp_change_every_s. `check/*.ts` cũng không đếm hard cut/ASL/dissolve (grep `hard.cut|hardcut|dissolve|CUTS` = 0 kết quả). `camera.ts` có export `CUTS` (take starts) nhưng không code nào giới hạn số lượng.
- **Hệ quả:** video có 20 hard cut vẫn pass mọi cổng. Cũng không có phân biệt Oct (≤2) vs Nov–Dec (≤7) như §2.3 đã chốt.
- **Đáp án chốt:** thêm ngưỡng `hard_cuts` vào `qa_motion.py` (≤2 cho Oct-style, ≤7 cho Nov–Dec-style — cần cờ chọn style hoặc đọc từ beats/timeline), và/hoặc đếm `CUTS` từ timeline trong `gates.ts`. Đây là xung đột theo tiền lệ C-10 (luật đã chốt nhưng engine không thực thi được).

### C-31 — DOF cInf thực tế thấp hơn số chốt + bật mọi shot (MEDIUM)
- **Vấn đề:** bảng DOF trong `camera.ts`: `{ECU: 30, CU: 28, MCU: 22, MS: 17, FS: 12, WS: 7, EWS: 3}` nhân với `LOOK_DOF.cInfScale = 0.47` (`look.ts`) → hiệu dụng: CU **13,2** ✓ (chốt 12–14), MS **8,0** ✗ (chốt 12–14), FS **5,6** ✗ (chốt 8), WS **3,3** ✗ (chốt 5). `depth.md:264` chốt: "C∞ 12-14 px (CU/MS/inserts), 8 (FS when used), 5 (WS when used)". Tỉ lệ bảng cũng sai cấu trúc: MS/CU = 17/28 = 0,61 trong khi chốt MS ≈ CU.
- **Phụ:** không video nào set `dof:` override (grep `code/src/videos/` = 0 kết quả) nên LensBlur bật mọi shot kể cả WS/FS — trái C-20 (DOF blur chỉ close-up/macro ~10–25% thời lượng, có video 0%; mặc định tách lớp bằng haze + foreground prop).
- **Đáp án chốt:** sửa bảng DOF (MS 17→~27, FS 12→~17, WS 7→~11 để hiệu dụng sau scale 0,47 khớp 12–14/8/5) hoặc sửa `cInfScale`; thêm cơ chế tắt DOF ở shot rộng (mặc định `dof: 0` cho FS/WS/EWS).

### C-32 — Viền caption trong code dày gấp 2–4 lần số đo (MEDIUM)
- **Vấn đề:** đáp án chốt §7.1: viền đen caption **~2–3px**. Code: `Video.tsx` Caption dùng `WebkitTextStroke: 11px` (với `paintOrder: 'stroke fill'` thì viền nhìn thấy ≈ 5,5px, cộng thêm `textShadow` 4px); `gen_ricks_captions.py` style ASS dùng `Outline=9` (9px ở PlayRes 1080×1920).
- **Hệ quả:** cả hai đường caption đều dày hơn số đo (5,5px và 9px vs 2–3px) và không khớp nhau.
- **Đáp án chốt:** `Video.tsx`: stroke 11px → ~5px (nhìn thấy ~2,5px); ASS `Outline` 9 → 2–3. Kiểm chứng bằng still so với frame Ricks cùng cỡ chữ.

### C-33 — ASS MarginV=420 đặt caption thấp hơn đáp án chốt pass 3 (MEDIUM)
- **Vấn đề:** `gen_ricks_captions.py` (default `--margin-v 420`, `fontsize 86`, `Alignment=2` bottom-center) → đáy chữ ở y = 1920−420 = 1500 (78,1%), tâm chữ ≈ 1457/1920 ≈ **75,9%** chiều cao. Đáp án chốt pass 3 (§15.3): tâm chữ **~70–71%** cố định, `Video.tsx` in-engine 70,3% là ĐÚNG.
- **Hệ quả:** hai đường caption trong repo không khớp vị trí (Remotion in-engine 70,3% vs ASS ~76%), lệch ~5% chiều cao (~100px). Checklist §7.1 vẫn ghi "MarginV=420" (thừa hưởng từ playbook:158, chưa đo) — mâu thuẫn nội bộ với đáp án pass 3.
- **Đáp án chốt:** sửa default `--margin-v` 420 → **~520** (tâm 70,6% với fontsize 86: đáy chữ 1399 → MarginV = 1920−1399 = 521); sửa luôn §7.1 (bỏ "MarginV=420", ghi "tâm chữ 70–71%, MarginV≈520 với fontsize 86"). Lưu ý: đường ASS hiện chỉ s06 dùng (`render_s06.py:653` là nơi duy nhất gọi `encode_shots_with_dissolve` với `ass_path`) — nhưng `gen_ricks_captions.py` là tool caption chuẩn của repo nên default sai vẫn ảnh hưởng mọi video dùng nó.

### C-34 — Ink nhân vật 2,8% head width, dày hơn số đo (LOW)
- **Vấn đề:** `charparts.ts`: `OUT = 0.0135` m, comment "~2.8% of head width (reference 2.5-3.2%)", `INK = '#241726'`. Số đo (§3.3): medium 3–4px ở đầu 15–19% khung (162–205px) → 1,5–2,5% head width; close-up 5–8px ở đầu 30–47% (324–508px) → 1,0–2,5%. Code 2,8% → medium ~4,5–5,7px (vs 3–4), close-up ~9–14px (vs 5–8).
- **Lưu ý phân biệt:** ink hình học qua InkPass post-process thì ĐÚNG (`ink.ts:35`: widthNear 3,8 → widthFar 2,9px, "~3 px" — khớp outlines.md). Chỉ ink vẽ trên texture nhân vật (Canvas2D `OUT`) là dày hơn.
- **Đáp án chốt:** giảm `OUT` 0,0135 → ~0,011 (2,1% head width) hoặc đo lại trên still render rồi chỉnh.

### 17.2. Rà lại pass 3 (C-25/C-26/C-27) — cả 3 còn đứng
- **C-25 ✓:** `transitions.csv` khớp đúng các con số checklist ghi: fRiuA máy 4 (< mắt 6), TRUkQ1wbV2E máy 12 (< Beerwerd 15), R-mWV máy 8 (> mắt 1). Số cut máy sai cả hai chiều — còn đứng.
- **C-26 ✓:** `deep_B:465-471` ghi rõ "đầu rộng ở medium shot ≈ 24–26% khung hình (close-up 33–47%)" — 24–26% là số medium; `FULL_STUDY:114` ghi "close-up tới 24–26%" — gán nhầm, còn đứng.
- **C-27 ✓:** `FULL_STUDY:194` đề xuất "lấy chuẩn Oct làm mặc định, dùng nhịp nhanh chỉ ở cao trào"; C-17 (pass 2) gọi nhịp Nov–Dec là chuẩn hiện tại — mâu thuẫn ở default còn đứng, chờ user chốt Q1 Phase 0.

### 17.3. Đã kiểm chứng và KHÔNG xung đột (code làm đúng đáp án chốt)
- **(c) GTAO theo mode — ĐÚNG, và mục kiểm chứng mở của C-6 nay ĐÃ CÓ ĐÁP ÁN.** `a_lib.py:86` `('use_gtao', PBR_MODE)`; `scene_director.py:230` False; `toon_world.py:347` False; `s03 scene.py:69` "NO SSAO… shadows stay bright (~50%)". **AO post-chain Three.js CÓ skip mặt trắng** (`premium.ts` COMP_FRAG, comment "v15: no AO on paper-white faces", ngưỡng mxc 0,72–0,85 + độ bão hoà thấp) và AO đang bật (`LOOK_PREM.ao.strength = 1.0`, `Video.tsx` `fx.ao.enabledAO = XV('ao', ...) > 0`). Hành động trong C-6 ("kiểm tra code post-chain có skip AO trên mặt trắng không") nay đóng lại: CÓ.
- **(f) Camera ease — ĐÚNG.** `camera.ts` `easeF('ref', u)` = smootherstep(u^0.8), đỉnh vận tốc ở u ≈ 0,42 (comment trong code ghi đúng "~42% (reference median 40%)") — implement `ricks_ease_40` cho travel giữa các key (`solvedAt`). Ease mặc định trong setup (`s.ease` không set → smootherstep, đỉnh 50%) là phương án thay thế chấp nhận được theo C-13.
- **(g) Âm thanh — ĐÚNG, enforce bằng code.** `pvm_voice.py:98` `loudnorm=I=-14:TP=-1.5:LRA=9` (master -14 LUFS trên voice chain); `pvm_voice.py:530,538` BGM `volume=-15dB` + sidechain ducking; cắt lặng -58 dB đệm 90ms (`:169-177,187-201`). Không chỉ ghi trong docs.
- **(d) Caption in-engine — ĐÚNG vị trí.** `Video.tsx` Caption: `top: height * 0.703` + `translateY(-50%)` → tâm chữ 70,3% ✓ đáp án pass 3 (70–71%). `story_thresholds.ts` `captionBandY: [0.64, 0.77]` bao đúng vị trí này. `gen_ricks_captions.py` chia tối đa 3 từ/chunk ✓. Font Be Vietnam Pro 900 cho tiếng Việt ✓; màu `[[...]]` #FFD43B / `{{...}}` #4DABF7 / `<<...>>` #FF922B ✓.
- **(e) Nhân vật — ĐÚNG trong khoảng.** Từ hằng số SK (`charparts.ts`): chân (T+S+FH = 0,395m) / đầu (2×RY = 0,504m) = **0,78 đầu** ✓ (~0,8); đầu H/W = 2×RY/2×RX = 0,977, với SHAPES w/h → khoảng **0,885–1,007** ✓ (chốt 0,82–1,0; vượt 0,007 ở trần là không đáng kể); toàn thân (FH+T+S+NECK+HC+RY = 1,342m) = **2,66 đầu** (2,84 với mũ fedora) — trong khoảng chốt 2,4–3,8 nhưng ở đầu thấp (thường 3,0–3,3), ghi nhận không phải xung đột (audit N-1 đã chấp nhận); màu mặt `#fdf9f6` ✓, ink `#241726` ✓.
- **(a) Dissolve — VẪN CHƯA LÀM (C-10 cũ, không phải xung đột mới).** `Transitions.tsx` vẫn chỉ `wipe | time_skip | flashback`, không dissolve; grep `dissolve|xfade|crossfade` trong `code/src/` chỉ trúng 1 comment trong `ink.ts:596` (blend preset, không phải chuyển cảnh). Blender `encode_shots_with_dissolve` mặc định 4f ✓ nhưng chỉ `render_s06.py:653` gọi (project PBR s06, không phải video Ricks-style). Wipe vẫn là panel đen `#241726` trượt ngang (C-24: Ricks wipe là dải sáng quét — vẫn chưa sửa).

### 17.4. Việc chưa làm (không phải xung đột) — 5 việc quan trọng nhất
1. **Implement dissolve cho Remotion (C-10, BLOCKING):** `Transitions.tsx` thêm kind `dissolve` 3–6f (mặc định 4f như Blender), kiểm chứng bằng render test 2 scene.
2. **Enforce cổng hard cut (C-30):** thêm ngưỡng `hard_cuts` vào `qa_motion.py` (≤2 Oct-style / ≤7 Nov–Dec-style) và/hoặc đếm `CUTS` trong `gates.ts`; hiện video 20 hard cut vẫn pass.
3. **Sửa bảng SINGLE + rect FS/WS (C-29)** theo §3.2, rồi render still kiểm chứng.
4. **Sửa caption:** ASS MarginV 420→~520 + Outline 9→2–3; `Video.tsx` stroke 11px→~5px; thêm gate S6 kiểm tra chunk ≤3 từ (hiện S6 chỉ check tách nghĩa + che vật chính; luật 1–3 từ chỉ được enforce ở `gen_ricks_captions.py` cho đường ASS, không cho CAPS in-engine).
5. **Sửa bảng DOF (C-31):** MS 17→~27, FS 12→~17, WS 7→~11 (hoặc sửa `cInfScale`); mặc định `dof: 0` cho FS/WS/EWS theo C-20.

### 17.5. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. **Pass 5: 6 mới (C-29→C-34).**
- **Quy tắc dừng CHƯA đạt — bộ đếm reset.** Cần **pass 6 = 0 VÀ pass 7 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Không tự chốt ở pass 5.
- Pass 6 nên tập trung: (a) kiểm chứng C-29 bằng still render thật (`npm run still` 1 video MS/MCU) thay vì chỉ đọc solver; (b) đối chiếu YouTube trực tiếp các số view/sub playbook (mục [CHƯA XN] lớn nhất còn lại); (c) cài whisper + transcribe 1–2 video mẫu để đo tốc độ đọc Anh; (d) rà lại các đáp án đã sửa ở pass 3–5 xem có chỗ nào lung lay không.

## 18. Pass 6 — kiểm chứng claim pass 5 bằng bằng chứng thực + xử lý [CHƯA XN] (12/12/2026)

Pass 6 làm 4 việc theo thứ tự (a)→(d). Kết quả: **2 xung đột mới (C-35, C-36)** + **SỬA C-29** (có bằng chứng render thật) + **giải quyết dứt điểm 2 mục [CHƯA XN] lớn** (tốc độ đọc tiếng Anh; số view/sub playbook) + rà lại C-30/C-31/C-32/C-33/C-34 đều còn đứng (1 trích dẫn dòng được sửa: cổng hard cut ở `pvm-production.md:10`, không phải `:6`).

### 18.1. (a) Kiểm chứng C-29 bằng still render thật — THÀNH CÔNG, và C-29 phải sửa

**Quá trình render (ghi lại để lần sau không mất công):**
- `npm install` trong `code/` xong (285 packages). `npm run still` (mặc định frame 60, composition `Preview` 540×960) fail 2 lần: Remotion tải chromium-headless-shell từ `remotion.media`, server không gửi data trong 20s (timeout cứng của downloader).
- Tải zip bằng curl: 102MB trong 49s (~2MB/s) → đặt tay vào cache `code/node_modules/.remotion/chrome-headless-shell/158.0.8127.2-remotion-v3/` — **chú ý hậu tố `-remotion-v3`** (lần đầu đặt nhầm tên thư mục `158.0.8127.2` nên `getRevisionInfo().local` vẫn `false`; phải dời nội dung lên một cấp). Chrome hệ thống `/opt/meta-chromium/chrome` không dùng được (báo lỗi "Hatch WebGL domain policy is required for browser startup").
- Render thành công: `01_example` frame 60 (2,0s — take `intro`, key MS single youngman, đã settle sau arc move kết thúc 1,3s), 724KB → `~/workspace/ricks-channel-study/pass6/still_01example_f60_MS.png`. Có 3 model `.glb` 404 (trash-can, vending-machine, park-bench) nhưng render vẫn xong, nhân vật đầy đủ. Môi trường: RAM 7,8GB (lúc render chỉ trống ~425MB), vẫn render được 1 still.

**Số đo trên still (540×960, 3 phương pháp độc lập khớp nhau):**
- Blob trắng lớn nhất (mặt `#fdf9f6`): x 172–370 → **199px = 36,9%** chiều rộng khung.
- Viền ink ở y=220 / y=260: 201–204px → **37,2–37,8%**.
- White-run ngang ở y=250 / y=270: 195–205px → **36,1–38,0%**.
- H/W mặt ≈ 1,0 (đỉnh ~y135 dưới vành mũ, cằm ~y340, rộng ~204px) — trong khoảng chốt 0,82–1,0.
- **Kết luận đo:** mặt MS render ra = **~37%** chiều rộng khung, không phải 46% như pass 5 viết.

**Giải thích bằng code (đọc `charPts`, `camera.ts:41-71`):** `cheekL/cheekR` đặt ở `wHalf = rx × max(1,08, HAT_W[hat])` (`camera.ts:54`); `HAT_W = {fedora: 1,4, boater: 1,32, cloche: 1,2, cap: 1,15}` (`camera.ts:25`); youngman đội boater (`charparts.ts:46`). Rig vẽ mặt bằng `SK.RX` không phóng đại (`rig.tsx:464`). Dự đoán: mặt = 46% × k / 1,32, với k = (1 + min(0,2, (push−1)×2,5)×e) × ks, ks ∈ [0,94, 1,0] (= 1,0 khi lt ≥ 0,45s). Tại frame 60 (push 1,05, e = smoothstep(0,75) = 0,844): k ≈ 1,106 → dự đoán **38,5%** vs đo 36,9–38,0% (chênh ~1 điểm, giải thích được bằng head tilt −0,2 rad, cos ≈ 0,98). **C-29 sửa theo hướng này (xem mục sửa trong §17.1).** [Sửa pass 7: pass 6 ghi "k≈1,06 (push 1,05 × settle 0,94)" — sai số học (1,05×0,94 = 0,987) và sai cơ chế (settle ks là hệ số nhân riêng, = 1,0 sau 0,45s, không nhân với push); bảng mũ ở §18.5 dùng k=1,05 chứ không phải 1,06 (lệch nội bộ ~0,3 điểm). Kết luận C-29 (mặt ~37%, không phải 46%) KHÔNG đổi; giá trị tuyệt đối dịch lên ~+1–2 điểm với k đúng.]

### 18.2. (b) Đối chiếu YouTube trực tiếp số view/sub playbook — ĐO ĐƯỢC 138/152 video

**Phương pháp:** yt-dlp 2026.12.06 (venv nghiên cứu kênh), `--skip-download --print view_count/like_count/duration/upload_date/comment_count`, đo ngày 12/12/2026. Lần 1 dùng `player_client=android`: **35/35 fail** (bot check "Sign in to confirm you're not a bot" + "Requested format is not available"). Lần 2 dùng client web mặc định (không extractor-args): **33/35 animated OK**. Sub kênh lấy qua `channel_follower_count` trên metadata video: **239.000** (playbook ghi 236K — khớp trong sai số tăng sub). Bảng đầy đủ: `~/workspace/ricks-channel-study/views_check.csv` (35 animated) + `views_check_rest.csv` (117 video còn lại). Script: `get_views.py` / `get_views2.py` / `get_views_rest.py` trong `~/workspace/ricks-channel-study/`.

**Kết quả đo (12/12/2026):**
- **Animated 33/35:** tổng **326.145.027**; mean 9.883.183; median 9.763.392; >10M: **15/33**; >1M: 29/33. Hai video thiếu do bot check: ZDy3xXA2iHk (Town Built Around a Button, 66s), uRkLhDrKQeU (This Tree Hates You, 68s).
- **Kỷ nguyên cũ 105/117** (93 meme + 6 movie + 6 unknown-meta): tổng **140.324.023**; mean **1.336.419**; median 479.229; max 15.893.005; min 29.138; >1M: 38; >300K: 63.
- **Tổng 138/152 video: 466.469.050.** Thiếu 23.230.950 so với 489,7M → 14 video còn lại cần trung bình **1.659.354** mỗi video mới chạm 489,7M.

**Đối chiếu từng claim playbook (playbook:3-6, :12-19):**
| Claim playbook | Đo được 12/12/2026 | Kết luận |
|---|---|---|
| Tổng 489,7M trên 152 video | 466,47M trên 138/152; 14 video thiếu cần TB 1,66M | **KHẢ THI nhưng CHƯA XÁC NHẬN** — cần 14 video còn lại; ước lượng ZDy + uRkL + 11 meme + 1 movie ≈ 12–25M, bao quanh mức thiếu 23,2M |
| Animated ~334M, TB ~9,54M/video | 326,15M trên 33/35; TB 9,88M | **ĐÚNG** (2 video thiếu nhiều khả năng đưa tổng về ~331–341M) |
| 236K subs | 239.000 | **ĐÚNG** (tăng ~3K kể từ khi playbook viết) |
| 16/35 video >10M | 15/33 đo được | **CHƯA XÁC NHẬN** — cần 2 video thiếu (ZDy có thể >10M, uRkL khó) |
| TB 55–67s: 10,7M | 11.114.493 (n=23, thiếu ZDy 66s) | **ĐÚNG** (trong sai số tăng view) |
| TB 40–48s: 9,1M, 6 video | 9.000.736 (n=**5**) | **TB ĐÚNG, số lượng SAI** (C-28 đã ghi) |
| TB 31–35s: 256K | 257.954 (n=2) | **ĐÚNG GẦN TUYỆT ĐỐI** |
| TB >70s: 649K | 652.851 (n=1, t3OX) | **ĐÚNG** |
| Slot Machines 170K / Painkillers 342K | 172.579 / 343.329 | **ĐÚNG** |
| Japan Gambling Window 16,7M / Spear vs Shield 9,8M | 16.790.731 / 9.763.392 | **ĐÚNG** |
| Hypnagogia 16,9M (vd bucket 40–48s) | 16.950.933 = PL-Yro2meY4 "Your Brain's Secret Idea Zone" (**39s**) | **Số ĐÚNG, bucket SAI** — video 39s bị xếp nhầm vào bucket 40–48s (deep_A:246-287 xác nhận đoạn hypnagogia f0023–f0028 thuộc video PL). Đây là lời giải cho số "6" của C-28: 5 video đúng + PL 39s |
| 13 giá trị "siêu hit" liệt kê (36,2M…10,2M) | Top-13 đo được: 36,25M; 33,85M; 19,52M; 17,85M; 16,95M; 16,79M; 15,20M; 14,35M; 14,00M; 13,04M; 11,99M; 11,44M; 11,24M | **ĐÚNG** (playbook ghi tròn, view tăng nhẹ kể từ khi viết) |
| "14/16 siêu hit >10M nằm trong 57–67s" | 13/15 đo được nằm trong 55–67s (ngoài bucket: PL 39s 16,95M, eQR3 45s 16,79M) | **CHƯA XÁC NHẬN** — nếu ZDy (66s) >10M thì thành 14/16 |
| Kỷ nguyên cũ TB ~100K–300K | Mean **1.336.419**, median 479.229; 38/105 video >1M | **SAI** — thấp hơn thực tế ~4–13 lần. Đây là lời giải cho mâu thuẫn số học của C-28: playbook đánh giá thấp kỷ nguyên cũ nên các phần không cộng ra 489,7M |
| "117 clip 6–31s" | 7 movie clip dài 71–109s (6 đo được + 1 fail PY3K4ePzby0 95s) | **SAI** (pass 4 đã ghi) |
| "100% transcript của cả 35/35 video" | Không có transcript Ricks nào trong repo hay thư mục nghiên cứu (pass 4 đã ghi); transcript đo được ở §18.3 là do pass 6 tự transcribe, không phải của playbook | **SAI** — playbook không có transcript |

**Kết luận (b):** hầu hết số view playbook tự nhận là **ĐÚNG hoặc gần đúng** (chỉ sai ở đếm bucket + TB kỷ nguyên cũ + claim transcript). C-28 giữ nguyên về đếm duration, nhưng phần "số view không khớp nhau" nay đã có lời giải: tổng 489,7M khả thi, mâu thuẫn nội bộ đến từ TB kỷ nguyên cũ bị đánh giá thấp. Claim "Every Memory Has a Price tụt view" xem C-35.

### 18.3. (c) Đo tốc độ đọc tiếng Anh — ĐO ĐƯỢC, Beerwerd ĐÚNG

**Quá trình (ghi lại để lần sau không mất công):**
- Cài `faster-whisper 1.2.1` vào venv nghiên cứu kênh: thành công (kèm ctranslate2 4.9.2, onnxruntime, av 19.0.2).
- Lần chạy đầu: tải model qua Python (`huggingface_hub`) bị kẹt — chỉ đọc được ~16MB trong ~25 phút qua proxy, process chết, không có file transcript, không có HF cache.
- Tải model bằng curl: ~600KB/s, xong trong 28s (`model.bin` 145MB + config/vocabulary/tokenizer) → `~/workspace/ricks-channel-study/pass6/fw-base/`.
- Lỗi tiếp: `av 19.0.2` không nhận kwarg `metadata_errors` của faster-whisper 1.2.1 → hạ `av` xuống **18.0.0** (14.4.0 không có wheel, build source lỗi) thì chạy được.
- Chạy: `WhisperModel(<local dir>, device="cpu", compute_type="int8")`, beam 5, `language="en"`, trên file mp4 360p đã tải. Script: `~/workspace/ricks-channel-study/transcribe_pass6b.py`.

**Kết quả (model faster-whisper base, int8, CPU):**
| Video | Từ | Giây có lời | Từ/giây | Từ/phút | Phủ lời | Ngôn ngữ |
|---|---|---|---|---|---|---|
| Railroads (7xS87iActkU, 65,2s) | 217 | 65,3s | **3,32** | 199,4 | ~100% | en, p=1,0 |
| Ancient Jar (VS1Z_Q-Klt8, 64,9s) | 235 | 64,8s | **3,63** | 217,6 | ~100% | en, p=1,0 |

- Cả hai nằm trong dải Beerwerd **3,3–3,9 từ/giây** (Railroads 3,32 ở sát sàn; Ancient Jar 3,63 ở giữa dải). Từ/phút: 199,4 và 217,6 so với dải Beerwerd 201–235 — Railroads thấp hơn sàn 201 một chút (0,8%), nhưng từ/giây vẫn trong dải. Transcript kiểm chứng bằng mắt: đúng nội dung video (Railroads: khe hở mỗi 39 feet, hai công ty đua nhau; Ancient Jar: quả cầu đồng trong miệng rồng, hoàng đế). Giọng bắt đầu 0,0s cả hai video (khớp STYLE_BIBLE frame 1–4). Transcript lưu tại `~/workspace/ricks-channel-study/pass6/transcript_railroads_base.json/.txt` và `transcript_ancient_jar_base.json/.txt`.
- **Mục [CHƯA XN] "tốc độ đọc tiếng Anh" nay GIẢI QUYẾT: Beerwerd ĐÚNG.** Lưu ý phương pháp: "giây có lời" = tổng độ dài các segment Whisper (bao gồm pause nhỏ trong segment), cùng quy ước với `transcribe.py` của Beerwerd — số này KHÔNG áp cho video Việt (xem C-16, §7.2: tiếng Việt dùng ~4,9 âm tiết/giây).

### 18.4. (d) Rà lại độc lập C-30/C-32/C-33 (+ C-31/C-34 kiểm tra thêm) — tất cả còn đứng

- **C-30 ✓ đứng.** `qa_motion.py:147` đo `"hard_cuts": int(events.count("cut"))` nhưng targets list (Short :163-170, Long :154-161) chỉ có anything_moving_pct / local_moving_pct / dead_frames_pct / longest_dead_s / avg_moving_area_pct / comp_change_every_s — **không có ngưỡng nào cho `hard_cuts`**. `check/*.ts` grep `hard.cut|hardcut|dissolve|CUTS` = **0 kết quả**. `camera.ts:194` export `CUTS` nhưng **không code nào dùng để gate** (grep toàn `code/src/` = 0). **1 trích dẫn được sửa:** cổng "≤ 2 hard cuts" nằm ở `pvm-production.md:10` (file rules ở repo root `.agents/rules/`, không phải trong `animated-shorts-kit/`), **không phải `:6` như pass 5 ghi** — nội dung cổng khớp nguyên văn pass 5 trích ("`Short`: `≥ 95%` động, `≤ 0.7s` im, `≤ 2` hard cuts").
- **C-32 ✓ đứng.** `Video.tsx:187` `WebkitTextStroke: ${11 * k}px #000`, `paintOrder: 'stroke fill'`, `textShadow: 0 ${4 * k}px 0 rgba(0,0,0,.5)`; k = `width/1080` (`:181`) → k=1 ở 1080×1920. `gen_ricks_captions.py:83` ASS `Outline=9`, fontsize 86. Cả hai đường caption đều dày hơn số đo 2–3px.
- **C-33 ✓ đứng.** `gen_ricks_captions.py:70,123` default `--margin-v 420`; `Alignment=2`; PlayResY 1920 → đáy chữ y=1500 (78,1%), tâm ≈1457/1920 ≈ **75,9%** (pass 5 tính đúng). §7.1 checklist vẫn ghi "MarginV=420" — mâu thuẫn nội bộ với đáp án pass 3, chờ sửa (xem §17.4 mục 4).
- **C-31 ✓ đứng (kiểm tra thêm).** DOF table `camera.ts:189` `{ECU: 30, CU: 28, MCU: 22, MS: 17, FS: 12, WS: 7, EWS: 3}`; `LOOK_DOF.cInfScale = 0.47` (`look.ts:203`, V5 = 0,6); `Video.tsx:148` áp scale. Hiệu dụng: CU **13,2** ✓, MS **8,0** ✗, FS **5,6** ✗, WS **3,3** ✗ — khớp pass 5. Không video nào set `dof:` (grep 0).
- **C-34 ✓ đứng (kiểm tra thêm).** `charparts.ts:23` `OUT = 0.0135` "~2.8% of head width (reference 2.5-3.2%)" ✓.
- **Số lượng size dùng trong video ✓ khớp pass 5:** FS 59, MCU 74, MS 59, WS 42 (grep `takes.ts` toàn `code/src/videos/`); không video nào dùng CU/ECU/EWS; không `dof:` override nào.

### 18.5. Xung đột mới

### C-35 — Quy tắc "dài >70s → tụt view" bị dữ liệu đo được bác (MEDIUM)
- **Vấn đề:** playbook:19 ghi "`Every Memory Has a Price` (78s) tụt view mạnh — dài quá ngưỡng giữ chân Shorts + kịch bản bi kịch hư cấu". Số view thì đúng (đo 652.851, playbook ghi 649K), nhưng nguyên nhân "dài quá ngưỡng" không đứng được.
- **Bằng chứng [ĐO] (12/12/2026, 33 animated short):** video thấp view nhất kênh không phải t3OX mà là **uvpU0 (Strangest Tree, 67s — nằm TRONG vùng vàng) chỉ 356.306 view**, thấp hơn cả t3OX 652.851. CJ (31s) 172.579 và _sUAX (35s) 343.329 cũng thấp. Ngược lại **PL (39s) 16.950.933 là hit top-3**. View thấp xuất hiện ở mọi độ dài (31s, 35s, 67s, 78s); view cao xuất hiện ở video ngắn (39s). Với n=1 ở bucket >70s, không thể kết luận thời lượng là nguyên nhân.
- **Đáp án chốt:** giữ số 649K→653K; **gỡ quy tắc "dài >70s → tụt view"** khỏi playbook. Low view của t3OX có thể do "kịch bản bi kịch hư cấu" (lý do thứ hai playbook tự nêu) hoặc yếu tố khác (chủ đề, thumbnail, thời điểm đăng) — chưa đo được, ghi [CHƯA XN] về nguyên nhân. Không dùng độ dài làm biến dự báo view.

### C-36 — Cùng một size, mặt render ra to nhỏ khác nhau tùy mũ nhân vật (HIGH)
- **Vấn đề:** solver fit theo **hộp mũ**, không fit theo mặt. `charPts` đặt `cheekL/cheekR` ở `wHalf = rx × max(1,08, HAT_W[hat])` (`camera.ts:54`); `HAT_W = {fedora: 1,4, boater: 1,32, cloche: 1,2, cap: 1,15}` (`camera.ts:25`). Rig vẽ mặt bằng `SK.RX` không phóng đại (`rig.tsx:464`).
- **Bằng chứng [CODE + ĐO]:** still render thật (§18.1): MS youngman (boater) mặt = 36,9–38,0%, đúng dự đoán 46% × k(≈1,106) / 1,32 ≈ 38,5% (chênh ~1 điểm do head tilt). Cùng công thức, mặt render ra theo mũ (k≈1,106, push 1,05 đã settle): **MS:** fedora ~36,3% / boater ~38,5% / cloche ~42,4% / cap ~44,2% / không mũ ~47,1% (chênh **~10,8 điểm %** cho cùng một size); **MCU (60%):** 47,4–61,4%; **CU (80%):** 63,2–81,9%; **ECU (100%):** 79,0–102,4% (không mũ tràn khung). [Sửa pass 7: pass 6 dùng k≈1,06 sai (xem §18.1); giá trị tuyệt đối dịch lên ~+2 điểm, chênh lệch ~10 điểm % không đổi.]
- **Hệ quả:** hai nhân vật cùng đứng MS trong cùng một video sẽ có đầu to nhỏ khác nhau rõ rệt chỉ vì khác mũ — Ricks không có hiện tượng này (đầu cùng size thì cùng tỉ lệ khung bất kể mũ; mũ to như mũ sheriff/campaign hat không làm mặt nhỏ lại). Đây cũng là lý do số đo C-29 phải sửa (xem §18.1).
- **Đáp án chốt:** solver phải fit theo **MẶT** (`wHalf = rx`, hoặc tối đa ×1,08), không fit theo hộp mũ; mũ được phép tràn ra ngoài rect (mũ là phụ kiện, không phải thước đo khung hình). Sau khi sửa, render still kiểm chứng mặt MS đồng đều ~17% cho cả 4 loại mũ + không mũ. (Đây là lỗi thiết kế riêng của repo — không liên quan số đo Ricks.)

### 18.6. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. **Pass 6: 2 mới (C-35, C-36).**
- **Quy tắc dừng CHƯA đạt — bộ đếm reset.** Cần **pass 7 = 0 VÀ pass 8 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Không tự chốt ở pass 6.
- Pass 7 nên tập trung: (a) đo nốt 14 video còn thiếu (ZDy, uRkL + 12 video cũ — thử lại sau một thời gian để tránh bot check, hoặc đo bằng client khác) để chốt tổng 489,7M và 16/35 >10M; (b) kiểm tra CODE có thực hiện đúng đáp án C-35/C-36 không (solver fit theo mặt? playbook đã gỡ quy tắc dài→tụt view chưa?); (c) đo vận tốc camera chi tiết bằng optical flow (mục [CHƯA XN] lớn nhất còn lại — xem §13); (d) rà lại các đáp án đã sửa ở pass 6 (C-29, C-28) xem có chỗ nào lung lay không.

## 19. Pass 7 — spot-check pass 6 + 2 hướng mới + lấp 14 video thiếu view (12/12/2026)

Pass 7 làm 6 việc (a)→(f). Kết quả: **6 xung đột mới (C-37→C-42)** + **sửa giải thích k-factor ở §18.1 và bảng C-36 ở §18.5** + **đóng dứt điểm phần tổng view của C-28** + rà lại C-35/C-36 đều còn đứng (càng vững hơn) + xác minh post chain không xung đột + faceLight Full là implement thật.

### 19.1. (a) Spot-check pass 6 — views khớp toàn bộ; transcript Railroads lệch 1 từ; k-factor sai, kết luận không đổi

**views_check.csv — KHỚP TOÀN BỘ (tính lại độc lập bằng Python):**
- Animated 33 video: tổng **326.145.027**, mean 9.883.183, median 9.763.392, >10M: 15, >1M: 29. ✓ khớp §18.2.
- Kỷ nguyên cũ 105 video: tổng **140.324.023**, mean **1.336.419**, median 479.229, >1M: 38, >300K: 63. ✓ khớp §18.2.
- Tổng 138 video: **466.469.050**. ✓ khớp. Bucket mean khớp: 31–35s 257.954 (n=2); 40–48s 9.000.736 (n=5); 55–67s 11.114.493 (n=23); >70s 652.851 (n=1).
- **Lưu ý (không phải xung đột):** subs 239.000 **không kiểm chứng lại được từ CSV** — số này lấy từ trường `channel_follower_count` trong metadata video (§18.2), không có trong file CSV. Claim "subs ĐÚNG" của pass 6 dựa vào metadata đó, không dựa vào bảng CSV.

**Transcript — Railroads SAI 1 từ, Ancient Jar khớp:**
- Railroads: JSON có **216 từ, không phải 217** như §18.3 ghi (`wc -w` trên txt cũng 216). Tổng độ dài segment 65,28s → **3,309 từ/giây, 198,5 từ/phút** (pass 6 ghi 3,32 / 199,4).
- Ancient Jar: **235 từ, 64,80s → 3,627 từ/giây, 217,6 từ/phút** ✓ khớp §18.3.
- **Kết luận "Beerwerd ĐÚNG" vẫn đứng:** từ/giây cả hai đều trong dải 3,3–3,9 (Railroads 3,309 sát sàn); Railroads thấp hơn sàn từ/phút 201 của Beerwerd **1,2%** (pass 6 ghi 0,8% — cũng lệch nhẹ).

**Still render đo lại — KHỚP trong sai số ngưỡng:**
- Mặt youngman màu thực tế **(243,238,239)**, không phải #fdf9f6 (tone-mapped). White-run (ngưỡng min-channel >230): y=220: 191px (35,4%), y=240: 196px (**36,3%**), y=250: 192px, y=260: 188px, y=270: 180px. Blob mặt (connected component): x172–370 rộng **199px = 36,9%**, y185–323 cao 139px, **H/W = 0,698**. Số pass 6 (36,9–38,0%) khớp — blob 199px khớp đúng; row-wise max chỉ 36,3%.

**Phép tính C-29 của pass 6 — SAI phần giải thích, ĐÚNG phần kết luận (đã sửa ở §18.1):**
- Công thức "k ≈ 1,06 (push 1,05 × settle 0,94)" sai số học (1,05×0,94 = 0,987) và sai cơ chế. Code thật (`camera.ts` frameAt): `k = (1 + min(0,2, (push−1)×2,5)×e) × ks`, settle `ks = 1 − 0,06×(1−easeOut(lt/0,45))` ∈ [0,94, 1,0], = 1,0 khi lt ≥ 0,45s.
- Với frame 60 (rt=2,0s, take intro MS key2 ts=0,5, te=1,3, t1=2,5): u=0,75, e=smoothstep(0,75)=0,844, push 1,05 → **k ≈ 1,106** (không phải 1,06); dự đoán mặt = 46%×1,106/1,32 = **38,5%** vs đo trắng 36,9% / kèm ink ~37,5%. Chênh ~1 điểm được giải thích bởi head tilt (youngman SHAPES tilt −0,2 rad, cos ≈ 0,98). Bảng mũ pass 6 thực ra dùng k=1,05 chứ không phải 1,06 (lệch nội bộ ~0,3 điểm).
- **C-29 sửa vẫn đứng** (mặt ~37%, không phải 46%); **C-36 vẫn đứng** (chênh ~10 điểm); chỉ giá trị tuyệt đối dịch lên ~+1–2 điểm với k đúng (bảng C-36 đã sửa ở §18.5).

### 19.2. (b) Rà lại độc lập C-35 — C-35 CÀNG ĐỨNG VỮNG

- Cặp cùng thời lượng 67s: uvpU0 356.306 view vs i4hYq1oSXTg 11.236.360 (**31,5 lần**) — thời lượng không giải thích được gì.
- Bảng theo ngày đăng: t3OX (26/10) 652.851, kẹp giữa DEe0 (25/10) 6,89M và LC8h (27/10) 10,27M → loại trừ giả thuyết "đăng sớm". Video Dec mới nhất có view thấp nhất toàn kênh (uvpU0 356K, fRiuA 1,12M) gợi ý hiệu ứng recency, nhưng không giải thích t3OX (đã 47 ngày tuổi khi đo 12/12).
- Ngắn nhất: CJ 31s 172.579 (thấp nhất) vs PL 39s 16,95M (top-3). Bucket >70s chỉ có n=1 đo được → quy tắc "dài → tụt view" không có cơ sở thống kê.
- Bổ sung từ (f): uRkL 68s = 1.088.933 view (cao hơn t3OX 67%); bucket 68–78s mean nay 870.892 (n=2) vs playbook 649K (n=1, chỉ t3OX).
- Nguyên nhân thật low view t3OX vẫn **[CHƯA XN]** (ứng viên: kịch bản bi kịch hư cấu — lý do thứ hai playbook tự nêu; chủ đề/thumbnail — chưa đo được).

### 19.3. (c) Rà lại độc lập C-36 — CƠ CHẾ XÁC NHẬN, + 1 mục loại trừ

- `HAT_W = {fedora: 1,4, boater: 1,32, cloche: 1,2, cap: 1,15}` (`camera.ts:25`) ✓; `wHalf = rx × max(1,08, HAT_W[hat])` (`camera.ts:54`) ✓; rig vẽ mặt bằng `rx = SK.RX * hk` (`rig.tsx:464`) — không phóng đại ✓.
- **Sửa cách ghi:** 1,08 là **sàn cho nhân vật không mũ**, không phải một loại mũ — cách ghi "1,08–1,4" của pass 6 gộp nhầm.
- `wide` (sep 1,18, phap 1,16, tho_vn/bac_tu 1,1) chỉ làm rộng **thân** (`charparts.ts:381`: `wd = (L.wide ?? 1) * 0,84`, "bodies 16% narrower"), không ảnh hưởng mặt → không làm thay đổi ước tính C-36/C-39.
- **Kiểm tra phụ — mặt H/W: KHÔNG xung đột.** Mặt trắng nhìn thấy của still repo H/W 0,70; mặt boss Ricks (rail_f47, mũ bowler) đo cùng phương pháp = 0,73; mặt engineer Ricks bị cắt ở mép khung (0,64, không tin cậy); hood sniper tree_f41 = 0,83 (là mũ trùm, không phải mặt). Deep studies đo chiều cao đầu **gồm cả mũ** ("H/W ≈ 1,08 do mũ"). Kết luận: repo khớp Ricks theo phép đo này — ghi nhận là mục đã kiểm chứng và loại trừ, pass 8 khỏi làm lại.

### 19.4. (d) Video Việt trong repo vs đáp án đã chốt — 3 xung đột mới (C-37→C-39)

Đọc `timeline.ts` + `takes.ts` + `set.tsx` của cả 4 video (HEAD 428067e). Bảng tổng hợp (mặt render tính theo công thức C-29/C-36: mặt = size% × k / HAT_W, k ≈ 1,1 trung bình trên key đã settle, tới 1,2 cuối key):

| Video | Dài | Takes/keys | Hard cut | CAPS | Từ (tok/s) | ASL | Cắt/phút |
|---|---|---|---|---|---|---|---|
| 03_piggly_wiggly_vi | 44,23s | 9 / 19 (FS 4, MS 4, MCU 10, WS 1) | 8 | 64, max 3 | 210 (4,76) | 4,9s | 10,9 |
| 04_nguyen_son_ha | 45,63s | 8 / 15 (FS 3, MS 3, MCU 8, WS 1) | 7 | 61, max 3 | 209 (4,60) | 5,7s | 9,2 |
| 05_sep_nho_5_phut | **24,45s** | 6 / 12 (**MCU 11**, MS 1) | 5 | 39, max 3 | 128 (5,27) | 4,1s | 12,3 |
| 06_bach_thai_buoi | 32,67s | 6 / 12 (FS 4, MS 1, MCU 6, WS 1) | 5 | 49, max 3 | 162 (4,98) | 5,4s | 9,2 |

- **Không video Việt nào định nghĩa TRANSITIONS trong `set.tsx`** (chỉ `_template_long`, `_template_short`, `v2_*` có) → `<Transitions cues={undefined}>` trả null → **mọi điểm nối take đều là hard cut** (hệ quả C-10). 06 có KICKS ×3 + FLASH ×1 — không có số đo Ricks tương đương trong checklist, ghi là mục mở (không phải xung đột). WHIPS tất cả [].
- **Không video nào set `dof:`** (C-31 tái xác nhận cho video Việt).
- **Caption chunk ≤3 từ: ĐÚNG ở cả 4 video** (max 3, CAPS liên tục và phủ đủ 0..n−1: 03 (0,3)→(206,209); 04 (0,3)→(205,208); 05 (0,3)→(127,127); 06 (0,3)→(161,161)). Tốc độ đọc 4,60–5,27 âm tiết/giây quanh chuẩn ~4,9 (05 nhanh nhất 5,27 — phù hợp với video bị nén ngắn).
- **Thời lượng:** 03/04 trong format ngắn chấp nhận 31–54s ✓; 06 ở 32,67s ✓ (sát sàn); **05 ở 24,45s THẤP HƠN sàn 31s** (video Ricks ngắn nhất là CJ 31s) → **C-37**. Cấu trúc 05 hoàn chỉnh (hook→punch, 6 takes, CAPS phủ đủ 128 từ) — đây là độ dài do tác giả đặt, không phải video bị cắt dở.
- **Tốc độ cắt:** 9–12/phút ở cả 4 video, gấp ~2 lần video Ricks cắt nhanh nhất (fRiuA 6/phút); 03 có 8 hard cut — vượt cả cổng Nov–Dec ≤7 (`pvm-production.md:10`); 04 có 7 (= cổng); 05/06 có 5 (trong cổng Nov–Dec nhưng vượt xa cổng Oct ≤2, trong khi ASL 4–6s của chúng gần nhịp Oct hơn) → **C-38**.
- **Lạm dụng MCU:** MCU chiếm đa số keys (03: 53%, 04: 53%, 05: 92%, 06: 50%). Mặt render: 03 fedora ~47% / cloche ~55% / boater ~50% (k≈1,1), cuối key tới 51–60%; 04 sonha (không mũ) ×7/8 MCU → ~61% (k≈1,1), cuối key ~67%; 05 toàn cast không mũ → ~61%, cuối key ~67%; 06 toàn fedora → ~47%, cuối key ~51%. Tất cả đều ở/trên trần close-up Ricks 47% (và xa trên đáp án MCU sửa ~30% ở C-29) → **C-39**. 05 tệ nhất cả 3 mặt: ngắn nhất, cắt nhanh nhất, MCU nhiều nhất.

### 19.5. (e) Post chain + grade + faceLight — post chain KHÔNG xung đột; 3 xung đột mới (C-40→C-42)

**Post chain — KHÔNG xung đột.** `Video.tsx` EffectComposer: AO → Bloom → Ink → LensBlur (pre+main) → Tone → Colour → Grade → Noise → SMAA, multisampling={8}. Khớp **đúng thứ tự finn K30** (AO > bloom > ink > lens > tone > colour > grade > grain) và khớp mromidev bloom → ink → DOF + tone (AO thêm vào là thiết kế premium của finn). Caption in-engine: top 70,3% ✓; stroke 11px ✓ (C-32 tái xác nhận). `LOOK_PREM` ao strength 1,0 mặc định (nhánh non-V4) + AO skip mặt trắng trong `premium.ts` ✓ (C-6 tái xác nhận). `LOOK_DOF` cInfScale 0,47 ✓ (C-31). `LOOK_BLACK` [10/255, 9/255, 20/255] lifted blue-violet ✓. `V4`/`V5` mặc định đều false (`look.ts`: `V4 = X('v4')`, `V5 = V4 || X('v5')`) nên các nhánh mặc định dưới đây là nhánh đang chạy thật.

- **C-40 — bloom threshold 0,92 < 1,0 (LOW).** `LOOK_BLOOM` mặc định (non-V4) = {intensity 0,33, threshold 0,92, smoothing 0,25, radius 0,75} (`look.ts`) vs mromidev: threshold 1,0, intensity 0,5, radius 0,6, levels 6 (levels 6 ✓ trong `Video.tsx`). Mặt trắng ~0,93–0,97 vượt ngưỡng 0,92 → mặt bloom nhẹ; comment trong code tự nhận đã cải thiện 0,82→0,92 ("bloom only on real highlights") nhưng vẫn chưa tới 1,0. Still §18.1 không thấy halo rõ trên mặt → tác động thị giác nhỏ, nhưng là lệch khỏi số đo.
- **C-41 — grain BẬT 0,035 trong khi đáp án chốt "grain tắt" (LOW).** `LOOK_NOISE = 0,035` (`look.ts`) → `NoiseEffect` overlay trong `Video.tsx` (`n.blendMode.opacity.value = LOOK_NOISE`). Đáp án chốt: mromidev "grain tắt", checklist §9 "Không grain", Beerwerd P119–P123 "không grain/lens artefact/shake". 3,5% là nhẹ nhưng grain đang bật trên mọi frame. (Lưu ý riêng, không phải xung đột: multisampling={8} vs mromidev MSAA 4 — hướng mịn hơn, không phải lỗi look.)
- **C-42 — grade ngày live gần như identity ở midtone; curve fitted khớp số đo Ricks thì nằm chết trong code (MEDIUM).** `LOOK_GRADE.day` (live, `look.ts`, non-V5) ky = [0,0, 0,1, 0,25, 0,5, 0,76, 0,905, 0,985] tại KX = [0, 0,1, 0,25, 0,5, 0,75, 0,9, 1] (`ink.ts:539`) → ánh xạ input 0,436 → ~0,436 (identity), 0,78 → ~0,789. Trong khi `GRADE_DAY` trong `ink.ts:561` (ghi "fitted by scripts/fit2.py") ky = [0,0345, 0,1828, 0,3812, 0,6605, 0,8814, 0,9631, 1] → 0,436 → ~0,589 và 0,78 → ~0,898, khớp gần đúng số đo mromidev (ngày median Y' 0,436→0,577; p99 0,78→0,89). `ink.ts` GRADE_DAY/GRADE_GOLDEN **không file nào import**; `Video.tsx:132` local `GRADE = GRADE_DAY` cũng **không dùng** (chỉ `GRADE_NIGHT` local được dùng làm blend target ở `:149`; GradeEffect dựng ở `:140` với `LOOK_GRADE.day`). Đo trên still render thật (§18.1): luma median **0,527** vs mục tiêu 0,577 (thấp 0,05), p99 0,941 vs 0,89; colourfulness **86,9** vs ~86 ✓ (saturation đúng — chỉ thiếu lift luma). Tint shadow live cũng yếu hơn fitted (tintS Cr +0,01 vs +0,041) — cùng nguyên nhân.
- **faceLight — KHÔNG xung đột.** Mặc định `REMOTION_LOOK=lite` (`remotion.config.ts:11`) → `setFaceLight` lite là no-op → mặt phẳng, đúng Ricks (mặt V~0,97 phẳng). Tier Full (`chars_full/faceLight.ts`, 164 dòng) là implement thật, không phải stub: `FACE_LIGHT` presets theo từng Tod từ Lab targets Ricks (day core L* 98–100 → rim L* 89–92), `setFaceLight` cập nhật uniforms theo hướng sun + lamp mỗi frame, analytic brim shadow, chin falloff.
- **Mở (không phải xung đột, giao pass 8):** `agents/face/REPORT.md` (nguồn của tier Full) khẳng định mặt Ricks là "softly lit BALL" có rim falloff (core L* 98–100 → rim L* 89–92), mâu thuẫn với đáp án đã chốt "mặt phẳng" (§5). Cần đo trực tiếp profile luma mặt Ricks (core vs rim) mới quyết được Lite hay Full đúng — pass 7 không phán.

### 19.6. (f) Lấp 14 video thiếu view — THÀNH CÔNG 14/14 (1 lần thử duy nhất)

Phương pháp: yt-dlp 2026.12.06 trong venv nghiên cứu kênh, client web mặc định (cách pass 6 đã thành công), `--skip-download --print`, **không gặp bot check**. Kết quả (12/12/2026):

| Video | Dài | Ngày đăng | Views |
|---|---|---|---|
| ZDy3xXA2iHk (Town Built Around a Button) | 66s | 28/10/2026 | **3.925.648** |
| uRkLhDrKQeU (This Tree Hates You) | 68s | 10/10/2026 | **1.088.933** |
| JcDHP4uQTbg | 15s | — | 60.567 |
| 29uKrdHEg6U | 31s | — | 4.309.837 |
| _oSXoga2fTg | 6s | — | 159.620 |
| XqrXvghnB0w | 9s | — | 1.720.416 |
| lePrVTXEoEQ | 11s | — | 4.928.151 |
| qnuZCBeuOOA | 7s | — | 288.736 |
| 3MsfcdxjwOw | 18s | — | 43.925 |
| hsfpXz1EgUc | 16s | — | 491.519 |
| C9dwuxurTtw | 11s | — | 147.083 |
| Ta_XWO7d0ec | 9s | — | 7.056.943 |
| rcx8y85OriY | 10s | — | 1.408.588 |
| PY3K4ePzby0 (movie clip) | 95s | — | 25.958 |

**Tổng mới 152/152 video = 492.124.974:** animated 35/35 = **331.159.608** (mean 9.461.703); kỷ nguyên cũ 117/117 = **160.965.366** (mean 1.375.772). Playbook 489,7M **ĐÃ XÁC NHẬN** (đo cao hơn 2,4M, +0,5%, phù hợp view tăng kể từ khi playbook viết). **Phần tổng view của C-28 nay ĐÓNG.**
- **16/35 >10M BỊ BÁC:** vẫn **15/35** (ZDy 3,93M và uRkL 1,09M đều <10M).
- **"14/16 siêu hit trong 55–67s" BỊ BÁC:** thực tế **13/15** (ngoài bucket: PL 39s 16,95M, eQR3 45s 16,79M).
- Animated ~334M: đo 331,16M (thấp hơn 0,85% — coi là ĐÚNG trong sai số làm tròn/tăng view). TB 55–67s với ZDy: 10.814.958 (n=24) vs playbook 10,7M ✓.
- 12 video cũ thiếu trước đây trung bình 1.720.112 mỗi video — cao hơn mean 105 video đã đo (1,34M), giải thích vì sao tổng vượt 489,7M. 7 movie clip 71–109s đã đủ số → claim "117 clip 6–31s" của playbook vẫn sai (đã ghi ở C-28).

### 19.7. Xung đột mới

### C-37 — Video 05_sep_nho_5_phut dài 24,45s, dưới sàn 31s của Ricks (MEDIUM)
- **Vấn đề:** `05_sep_nho_5_phut/timeline.ts` END_REAL = **24,45s**. Video Ricks ngắn nhất là CJ 31s; format ngắn chấp nhận 31–54s (§0); thời lượng mục tiêu 56–66s. 05 thấp hơn sàn 31s tới 6,5s (~21%).
- **Bằng chứng [CODE]:** 6 takes, 128 từ, tốc độ đọc 5,27 âm tiết/giây (nhanh nhất trong 4 video Việt, trên chuẩn ~4,9) — kịch bản bị nén. Cấu trúc hoàn chỉnh (hook→punch, CAPS phủ đủ 128 từ) nên đây là độ dài do tác giả đặt, không phải video cắt dở.
- **Đáp án chốt:** video Việt ngắn nhất cũng phải ≥31s; 05 cần kéo dài (thêm shot/beat) hoặc gộp thành format khác, không giữ 24,45s làm video độc lập.

### C-38 — 4 video Việt nối mọi shot bằng hard cut; tốc độ cắt 9–12/phút, gấp ~2 lần Ricks nhanh nhất (HIGH)
- **Vấn đề:** không video Việt nào định nghĩa TRANSITIONS trong `set.tsx` (grep `TRANSITIONS` chỉ ra `_template_long`, `_template_short`, `v2_*`) → mọi điểm nối take đều là hard cut (hệ quả C-10: Remotion thiếu dissolve). Số hard cut: 03: 8, 04: 7, 05: 5, 06: 5. Tốc độ cắt: 10,9 / 9,2 / 12,3 / 9,2/phút.
- **Bằng chứng [ĐO + CODE]:** Ricks cắt nhanh nhất là fRiuA 6/phút (FULL_STUDY); cổng hard cut `pvm-production.md:10` là ≤2 (Oct-style) / ≤7 (Nov–Dec-style). 03 (8) vượt cả cổng Nov–Dec; 04 (7) bằng cổng; 05/06 (5) vượt xa cổng Oct trong khi ASL 4–6s của chúng gần nhịp Oct hơn là nhịp Nov–Dec (2,3–3,2s).
- **Đáp án chốt:** video Việt cần dissolve (sau khi C-10 được giải quyết) hoặc giảm hard cut về ≤2 (nhịp Oct, khớp ASL của chúng) — không giữ 5–8 hard cut/video ở nhịp cắt này.

### C-39 — Lạm dụng MCU: mặt render 47–67%, vượt trần close-up Ricks 47% (HIGH)
- **Vấn đề:** MCU chiếm 50–92% keys ở cả 4 video Việt (03: 10/19, 04: 8/15, 05: 11/12, 06: 6/12), trong khi đáp án MCU sửa ở C-29 là mặt ~30% và trần close-up Ricks là 47%.
- **Bằng chứng [CODE]:** mặt render = 60% × k / HAT_W (`camera.ts:54`, `takes.ts` từng video, `charparts.ts` mũ từng nhân vật). 03: fedora ~47% / cloche ~55% / boater ~50% (k≈1,1), cuối key 51–60%. 04: sonha không mũ ×7/8 MCU → ~61%, cuối key ~67%. 05: toàn cast không mũ (hung/sep/lan_anh) → ~61%, cuối key ~67%. 06: toàn fedora → ~47%, cuối key ~51%. Ngay cả trường hợp tốt nhất (06, fedora) cũng chỉ vừa chạm trần 47% ở giữa key và vượt ở cuối key.
- **Đáp án chốt:** giảm tỉ trọng MCU, dùng MS (mặt ~37% sau C-29 sửa) làm framing gần mặc định; MCU chỉ dùng cho beat nhấn, và sau khi sửa C-36 (fit theo mặt) thì kiểm chứng lại bằng still render.
- **SỬA pass 8 (12/12/2026 — có bằng chứng render thật, xem §20.4):** ước tính "~61%, cuối key ~67%" là **THẤP**. Render thật video 05: f135 **70,6%**, f330 **72,4%** chiều rộng khung. Kết luận C-39 không đổi (lạm dụng MCU, vượt trần close-up 47%) — mức độ vi phạm lớn hơn. Nguyên nhân sai số: công thức pass 7 thiếu hệ số SHAPES w/jaw (xem C-43).

### C-40 — Bloom threshold 0,92 < 1,0, radius 0,75 > 0,6 (LOW)
- **Vấn đề:** `LOOK_BLOOM` mặc định (non-V4, `look.ts`) = {intensity 0,33, threshold 0,92, smoothing 0,25, radius 0,75} vs mromidev (depth.md, §9): threshold 1,0, intensity 0,5, radius 0,6, levels 6 ("chỉ nguồn phát sáng thật" mới bloom).
- **Bằng chứng [CODE]:** `V4`/`V5` mặc định false nên nhánh này đang chạy thật. Mặt trắng ~0,93–0,97 vượt ngưỡng 0,92 → mặt bloom nhẹ; radius 0,75 rộng hơn 0,6. Still §18.1 không thấy halo rõ → tác động nhỏ.
- **Đáp án chốt:** threshold → 1,0, radius → 0,6 (intensity 0,33 giữ nguyên hoặc về 0,5 sau khi đo lại trên still).

### C-41 — Grain bật 0,035 trong khi đáp án chốt "grain tắt" (LOW)
- **Vấn đề:** `LOOK_NOISE = 0,035` (`look.ts`) → `NoiseEffect` overlay trong `Video.tsx` (`n.blendMode.opacity.value = LOOK_NOISE`).
- **Bằng chứng [CODE + REPO]:** đáp án chốt "grain tắt" (mromidev SKILL.md look bridge, checklist §9, Beerwerd P119–P123 "không grain/lens artefact/shake"). Grain đang bật 3,5% trên mọi frame.
- **Đáp án chốt:** `LOOK_NOISE = 0` (tắt NoiseEffect) cho route Ricks; chỉ bật lại nếu có số đo Ricks cho thấy grain thật.

### C-42 — Grade ngày live gần như identity ở midtone; curve fitted khớp số đo Ricks thì nằm chết trong code (MEDIUM)
- **Vấn đề:** `LOOK_GRADE.day` (live, `look.ts`) ky = [0,0, 0,1, 0,25, 0,5, 0,76, 0,905, 0,985] → 0,436→~0,436, 0,78→~0,789. `GRADE_DAY` (`ink.ts:561`, "fitted by scripts/fit2.py") ky = [0,0345, 0,1828, 0,3812, 0,6605, 0,8814, 0,9631, 1] → 0,436→~0,589, 0,78→~0,898, khớp số đo mromidev (ngày median Y' 0,436→0,577; p99 0,78→0,89).
- **Bằng chứng [CODE + ĐO]:** `ink.ts` GRADE_DAY/GRADE_GOLDEN không file nào import; `Video.tsx:132` local `GRADE` không dùng (chỉ `GRADE_NIGHT` dùng ở `:149`; GradeEffect dựng ở `:140` với `LOOK_GRADE.day`). Still render thật: luma median 0,527 vs mục tiêu 0,577; colourfulness 86,9 vs ~86 ✓ (saturation đúng, chỉ thiếu lift luma). Tint shadow live yếu hơn fitted (tintS Cr +0,01 vs +0,041).
- **Đáp án chốt:** đưa curve fitted (`ink.ts` GRADE_DAY) vào làm grade live (hoặc chứng minh `LOOK_GRADE.day` đã tương đương sau tone mapping bằng still đo lại), rồi đo lại luma median trên still ngày.

### 19.8. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. **Pass 7: 6 mới (C-37→C-42).**
- **Quy tắc dừng CHƯA đạt — bộ đếm reset.** Cần **pass 8 = 0 VÀ pass 9 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Không tự chốt ở pass 7.
- Pass 8 nên tập trung: (a) đo profile luma mặt Ricks (core vs rim) để quyết Lite vs Full (§19.5 mục mở); (b) đo vận tốc camera chi tiết bằng optical flow (mục [CHƯA XN] lớn nhất còn lại — xem §13); (c) kiểm tra code đã sửa C-36 (fit theo mặt) và C-38 (dissolve) chưa; (d) rà lại các đáp án đã sửa ở pass 7 (C-29 k-factor, C-36, C-28 tổng view) xem có chỗ nào lung lay không; (e) kiểm chứng C-39 bằng still render thật 1 video Việt (05, MCU nhiều nhất).

## Ghi chú nguồn & việc còn lại

- **Checklist này viết từ file thô** `deep_A.md` + `deep_B.md` + `deep_C.md` + `metrics.csv` + `transitions.csv` + `inventory.csv` + `inventory_shorts.csv` + `CONFLICTS.md` + checklist củng cố + **`FULL_STUDY.md` (đối chiếu pass 3, 12/12/2026 — xem §15).**
- **Đối chiếu pass 4 đã xong (12/12/2026):** rà các mục [CHƯA XN] còn lại ở §13 bằng file thô + grep trực tiếp — kết quả ở §16 (C-28 + chiều ngược C-14 đã giải quyết + phương pháp đo cho tốc độ đọc Anh và vận tốc camera). Các mục [CHƯA XN] còn lại sau pass 4: số view/sub playbook, tốc độ đọc Anh, vận tốc camera chi tiết, engine thật, âm thanh chi tiết ngoài LUFS, claim "Every Memory Has a Price tụt view" — xem §13 và §16.2. Quy tắc dừng **chưa đạt** (pass 4 tìm 1 mới) — cần pass 5 và pass 6 đều bằng 0.
- **Pass 5 đã xong (12/12/2026):** kiểm tra code có thực hiện đúng đáp án đã chốt không — kết quả ở §17 (6 xung đột mới C-29→C-34; C-6 đóng mục kiểm chứng AO skip mặt trắng; C-25/C-26/C-27 rà lại đều còn đứng). Quy tắc dừng **chưa đạt — bộ đếm reset** (pass 5 tìm 6 mới) — cần pass 6 và pass 7 đều bằng 0.
- **Không copy** script, nhân vật, shot của Ricks; không copy frame/sheet mromidev vào repo public. Checklist này chỉ rút quy tắc dựng chung + số đo.
- **3 quyết định Phase 0 vẫn chờ user chốt** (Q1 camera — nay đã có dữ liệu mới ở C-17, cần chốt lại; Q2 GTAO theo mode; Q3 quarantine PBR; Q4 quarantine skill thứ hai) — xem `~/workspace/antigravity-ricks-consolidation-checklist.md`. Checklist full này không thay thế các quyết định đó; nó cho Antigravity số đo để thực hiện sau khi user chốt.

## 20. Pass 8 — đo luma mặt, vận tốc camera, kiểm tra C-36/C-38, render thật 05 (12/12/2026)

Pass 8 làm 5 việc (a)→(e). Kết quả: **1 xung đột mới (C-43: solver không tính SHAPES w/jaw — mặt render to hơn công thức C-29/C-39 tới ~7 điểm)** + **đóng dứt điểm mục mở §19.5 (mặt Ricks phẳng là đáp án đúng — Lite đúng mặc định)** + **giải quyết một nửa mục [CHƯA XN] vận tốc camera (độ lớn đo được; vị trí đỉnh vẫn chưa ngã ngũ)** + xác nhận C-36/C-38 vẫn chưa sửa (repo HEAD không đổi) + kiểm chứng C-39 bằng render thật (mặt 70,6–72,4%, tệ hơn ước tính pass 7).

### 20.1. (a) Đo profile luma mặt Ricks (core vs rim) — MẶT PHẲNG LÀ ĐÚNG, đóng mục mở §19.5

- **Phương pháp:** PIL/numpy, chuyển sRGB→CIELAB (D65), đo L\*/a\*/b\* dọc scanline ngang qua 1/3 giữa mặt, lấy median qua các hàng; 4 mặt hợp lệ (3 video, 3 điều kiện sáng), frame 360p đã tải. Script: `/tmp/pass8/face_luma.py`. Lưu ý: bản v1 có bug tọa độ (cx tương đối dùng như tuyệt đối — mọi mặt đều ra một cột) — đã sửa ở v2 và đo lại toàn bộ; số v1 bỏ hết.
- **Kết quả:**
  - Railroads f0047 BOSS (hoàng hôn): core L\* ~97,4, rim 97,0–97,6 → **phẳng (±0,5)**, trung tính (a\* ~+1–2, b\* ~+1). Điểm u=+0,2 bị gậy của boss che (L\* 55,8) — đã loại khỏi core.
  - Railroads f0047 ENGINEER (hoàng hôn): core 97,7, rim 96,0–97,0 → **phẳng (±1–2)**.
  - Ancient Jar f34 EMPEROR (đêm, trăng): core 89,0, rim 87,5–88,2 → **phẳng (±1–1,5)**, toàn mặt nhuộm lilac đều (a\* ~+15, b\* ~-13) — khớp claim đêm của REPORT.md ("lilac L\* ~84-90 a\* +17..22"; a\* đo được +14,3–17,2).
  - WbRd f0030 SOLDIER (ngày, chiến hào): core 96,9, rim trái 96,1 (phẳng), rim phải 91,9–93,3 ở u=+0,6–0,75 với tông lạnh (a\* -5..-7, b\* -9) → **falloff một phía ~4–5 L\*** (điểm u=+0,9 là viền mực, bỏ).
- **Kết luận: mặt Ricks phẳng là đáp án đúng cho mặc định — Lite (faceLight no-op) ĐÚNG.** Falloff mềm một phía ~4–5 L\* chỉ xuất hiện ở ~1/4 mặt đo được (ngày, phía khuất sáng), đúng với luật §5 đã có ("gradient bên ~14%" ≈ L\* 98→93). Claim REPORT.md (core 98–100 → rim 89–92, tức falloff 6–11 L\*) KHÔNG tái hiện được trên mẫu này — ở mức cao nhất, không phải mức thường gặp. Target rim của tier Full (89–90) chỉ lệch ~2–3 L\* so với rim đo được (92–93) — không phải xung đột. **Mục mở §19.5 nay ĐÓNG, không phải xung đột mới.**
- **Lưu ý nguồn:** file `agents/face/REPORT.md` **KHÔNG có trong clone repo ở HEAD 428067e** (không có thư mục `agents/`); claim "softly lit BALL" chỉ còn lưu dưới dạng trích dẫn trong `finn-x-blender-mcp.md:10776` (K14) và comment trong `chars_full/faceLight.ts`. Nguồn đo gốc không kiểm chứng được trong repo.

### 20.2. (b) Đo vận tốc camera bằng optical flow — ĐỘ LỚN ĐO ĐƯỢC, VỊ TRÍ ĐỈNH CHƯA NGÃ NGŨ

- **Phương pháp:** OpenCV 5.1.0 (cài vào venv nghiên cứu kênh), goodFeaturesToTrack + LK pyramid, affine toàn cục bằng estimateAffinePartial2D (RANSAC); vận tốc từ translation (%width/s), push-in từ scale (%/s); loại ±0,3s quanh cut (detector frame-diff) và mask dải caption. Script: `/tmp/pass8/cam_velocity.py`. Video 360p 30fps.
- **Kết quả:**
  - Railroads: vận tốc median **37,7 %/s** (p25 10,6 / p75 97,9 / p90 194,7 / max 667 — max là whip); moving (>10 %/s) **77% — KHỚP ĐÚNG F03 (73–83%, mean 77%)**; near-still (<2 %/s) 3% — khớp deep_C (3,3–8,6%). Mở đầu 0–0,5s median 68,9 %/s — trong dải Beerwerd 9–156. Push-in median 15,59 %/s — trong dải Beerwerd 5,15–15,93 (sát trần). 17 move ≥0,5s (15,7/phút); đỉnh vận tốc mỗi move median 195,3 %/s; vị trí đỉnh median **38%** (mean 49%, p25 31% / p75 66%).
  - Ancient Jar: vận tốc median **13,8 %/s** (p90 60,4 / max 504); moving 59%; near-still 13%. Mở đầu 10,5 %/s — trong dải Beerwerd (sát sàn). Push-in median 8,82 %/s — trong dải Beerwerd, gần median 9,66. 25 move (23,1/phút); đỉnh mỗi move median 87,9 %/s; vị trí đỉnh median **48%** (mean 55%, p25 36% / p75 78%).
- **Kết luận: độ lớn vận tốc nay ĐÃ ĐO ĐƯỢC và khớp dải Beerwerd/F03** (mở đầu, push-in, moving share). Hai video chênh nhau ~2,7× về vận tốc median (Railroads nhanh, Ancient Jar chậm) — pace là đặc tính từng video, không phải hằng số kênh. **Vị trí đỉnh vẫn [CHƯA XN]:** median 38% (Railroads, ủng hộ ricks_ease_40) vs 48% (Ancient Jar, ủng hộ glide đối xứng 50%), phân tán rộng (p75 tới 66–78%), n nhỏ (17/25 move) và estimator nhiễu (argmax trên chuỗi vận tốc từng frame) — không phân biệt được 40% với 50% bằng phép đo này. C-13 giữ nguyên. §13 cập nhật: vận tốc camera — độ lớn đã đo, vị trí đỉnh vẫn [CHƯA XN].
- **Lưu ý (không phải xung đột):** Ancient Jar moving 59% thấp hơn dải F03 73–83% — ghi nhận là quan sát; F03 không công bố số từng video và phương pháp/ngưỡng khác nhau, trong khi Railroads khớp đúng 77% cho thấy phương pháp đã hiệu chuẩn. Không gọi là xung đột.

### 20.3. (c) Kiểm tra C-36/C-38 đã sửa chưa — CHƯA SỬA GÌ, repo không đổi

- `camera.ts` (đường dẫn thật `code/src/engine/camera/camera.ts`): `HAT_W` (dòng 25) và `wHalf = rx * Math.max(1.08, hat ? HAT_W[hat] : 1)` (dòng 54) **không đổi** — solver vẫn fit hộp mũ. **C-36 vẫn mở.**
- `Transitions.tsx:11` vẫn chỉ `wipe | time_skip | flashback` — **không có dissolve. C-10/C-38 vẫn mở.**
- Không video Việt nào trong 4 video có `TRANSITIONS` trong `set.tsx` (grep 0 kết quả) — mọi điểm nối vẫn là hard cut. **C-38 vẫn mở.**
- `git ls-remote` (chỉ đọc): remote HEAD vẫn `428067e5301f03d3a921ab3094de75cf49f1b810` — **không có commit mới kể từ 11/12**. Mọi kết luận pass 8 đều đối chiếu đúng HEAD này.

### 20.4. (d) Kiểm chứng C-39 bằng still render thật video 05 — XÁC NHẬN, VÀ TỆ HƠN ƯỚC TÍNH

- **Render:** `VIDEO=05_sep_nho_5_phut remotion still Preview` frame 135 (4,5s, hook key 2, sep MCU đơn, arc đã settle) và frame 330 (11,0s, esc1 key 1, sep MCU đơn) — 540×960, thành công cả hai (cảnh báo 404 `.glb` như pass 6, không ảnh hưởng). File: `/tmp/pass8/still_05_f135.png`, `/tmp/pass8/still_05_f330.png`.
- **Đo (white blob mặt, không tính viền mực):** f135 **70,6%** chiều rộng khung (381px/540); f330 **72,4%** (391px/540). H/W mặt 0,71–0,72 (khớp §19.3: still repo 0,70, boss Ricks 0,73).
- **Đối chiếu:** đáp án MCU sửa ~30% (C-29) và trần close-up 47% — mặt render **gấp ~2,4 lần đáp án MCU và vượt trần close-up tới ~24 điểm**. **C-39 XÁC NHẬN bằng render thật, và tệ hơn ước tính code-only của pass 7 (61–67%) tới ~5–9 điểm.**
- **Giải thích phần chênh (xem C-43):** công thức pass 7 (mặt = size% × k / HAT_W) giả định mặt vẽ ra = 2×rx, nhưng `headPts` vẽ đầu rộng hơn ở hàm (`x *= rx*S.w*(1+S.jaw*y)`) — với sep (w 1,06, jaw 0,14) mặt vẽ tối đa ≈ rx×1,08 ≈ đúng hộp solver, nên mặt ≈ size% × k ≈ 69–70% (khớp đo 70,6–72,4% trong ~2 điểm, phần dư có thể do viền mực/settle).

### 20.5. (e) Rà nốt các [CHƯA XN] còn lại trong §13

- Vận tốc camera: độ lớn ĐÃ ĐO (xem §20.2); vị trí đỉnh vẫn [CHƯA XN].
- Engine thật: vẫn [CHƯA XN] — không đo được bằng phương pháp hiện tại, không có dữ liệu mới.
- Âm thanh chi tiết ngoài LUFS: vẫn [CHƯA XN] — không có dữ liệu mới.
- Nguyên nhân thật low view t3OX: vẫn [CHƯA XN] — không có dữ liệu mới.

### 20.6. Xung đột mới

### C-43 — Solver không tính SHAPES w/jaw: mặt render to hơn công thức C-29/C-39, cùng size vẫn khác nhau theo nhân vật dù không đội mũ (HIGH)

- **Vấn đề:** solver fit theo điểm má `cheekL/cheekR` ở `±wHalf = ±rx×1,08` (`camera.ts:54`), nhưng đầu vẽ ra rộng nhất ở `rx×S.w×M` với M = max superellipse × (1+jaw×y) (`headPts`, `charparts.ts:154-163`: `x *= rx * S.w * (1 + S.jaw * y)`). Với sep (w 1,06, jaw 0,14, sq 2,42): mặt vẽ tối đa ≈ rx×1,08 ≈ bằng hộp solver → mặt render ≈ size% × k (không chia 1,08). Với hung (w 1,0, jaw -0,02): mặt vẽ tối đa ≈ rx×1,0 → mặt render ≈ size% × k / 1,08. Cùng một size MCU, cùng k, sep render to hơn hung ~8% chỉ vì khác SHAPES.
- **Bằng chứng [CODE + ĐO]:** render thật 05 (§20.4): sep MCU 70,6% (f135) và 72,4% (f330); công thức pass 7 dự đoán 60%×k/1,08 ≈ 64% (k≈1,15) — lệch ~7 điểm. Công thức sửa (mặt ≈ size% × k × (w×M/1,08)) dự đoán 69,0%/70,3% — khớp đo trong ~2 điểm.
- **Hệ quả:** (1) ước tính C-39 cho 05 (61–67%) bị đánh giá thấp — số thật 70,6–72,4% (xem §20.4). (2) Bảng SINGLE sửa ở C-29 (MS ~0,17, MCU ~0,3...) được tính bằng công thức thiếu w/jaw — với nhân vật w>1/jaw>0, bảng đó vẫn cho mặt to hơn đáp án; muốn đúng phải fit theo **chiều rộng vẽ tối đa của đầu** (rx×w×M), không chỉ rx. (3) Đây là cơ chế KHÁC C-36 (mũ): C-36 là hộp mũ, C-43 là hình dạng đầu — C-43 ảnh hưởng cả nhân vật không mũ.
- **Đáp án chốt:** sửa solver fit theo chiều rộng vẽ tối đa của đầu (tính từ `headPts`: rx×w×M theo từng nhân vật), hoặc tối thiểu ghi rõ hệ số hiệu chỉnh theo nhân vật vào bảng SINGLE; sau khi sửa, render still kiểm chứng lại mặt MS/MCU trên cả nhân vật w cao (sep) và w=1 (hung).

### 20.7. Sửa C-39 (pass 7) theo render thật

- C-39 §19.7 ghi 05 "toàn cast không mũ → ~61%, cuối key ~67%" — **SỬA thành 70,6–72,4% đo được trên render thật** (f135 70,6%, f330 72,4%). Kết luận C-39 (lạm dụng MCU, vượt trần close-up 47%) không đổi — mức độ vi phạm lớn hơn. Nguyên nhân sai số: công thức pass 7 thiếu hệ số w/jaw (xem C-43).

### 20.8. Kết luận quy tắc dừng

- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. **Pass 8: 1 mới (C-43).**
- **Quy tắc dừng CHƯA đạt — bộ đếm reset.** Pass 8 ≠ 0 nên cần **pass 9 = 0 VÀ pass 10 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Không tự chốt ở pass 8.
- Pass 9 nên tập trung: (a) rà lại toàn bộ đáp án đã sửa bằng công thức thiếu w/jaw (C-29, C-36, C-39) xem còn chỗ nào lung lay; (b) kiểm tra các nhân vật Việt khác (w/jaw từng nhân vật trong SHAPES) để biết C-43 ảnh hưởng rộng tới đâu; (c) đo vận tốc camera thêm 1–2 video nữa (1 video Oct chậm + 1 video Dec nhanh) để xem vị trí đỉnh 40% vs 50% có ngã ngũ không; (d) xác nhận nhanh C-37/C-40/C-41/C-42 đã sửa chưa (repo HEAD không đổi ở pass 8 nên nhiều khả năng vẫn mở).

---

## 21. Pass 9 — rà lại công thức w/jaw, vận tốc camera thêm 2 video, xác nhận C-37/C-40/C-41/C-42, rà nốt [CHƯA XN], kiểm chứng C-43 (12/12/2026)

Pass 9 làm 5 việc (a)→(e). Kết quả: **0 xung đột mới (C-44+ = không có)** — mọi phát hiện là hiệu chỉnh số của các xung đột đã có (C-29 không đổi, C-36 sửa bảng, C-39 tăng ước tính, C-43 thêm phần dư hệ thống) hoặc giải quyết [CHƯA XN] (t3OX). Quy tắc dừng: **bộ đếm BẮT ĐẦU (pass 9 = 0, lượt 0 đầu tiên) — cần pass 10 = 0 nữa mới chốt.**

### 21.1. (a) Rà lại C-29/C-36/C-39 bằng công thức có w/jaw — BẢNG SINGLE KHÔNG ĐỔI, BẢNG C-36 SỬA, ƯỚC TÍNH C-39 TĂNG

**Công thức (tính lại chính xác từ code, không ước lượng):** mặt render (mép ngoài đường vẽ) = size% × k × F / B, với F = chiều rộng vẽ tối đa của đầu (đơn vị rx, tính bằng cách chạy lại đúng `headPts` trong `charparts.ts:153-163` — superellipse + jaw + shear, 7200 điểm), B = max(1,08, HAT_W[mũ]) là hộp solver (`camera.ts:54`). Mặt trắng đo được (bên trong viền mực) = size% × k × (F − 0,0262) / B (viền mực OUT=0,0135m, nửa viền = 0,0262 rx; `inkS` vẽ trên cùng, lineWidth = OUT — `charparts.ts:288`). k = hệ số push/settle (`camera.ts` frameAt): k = (1 + min(0,2, (push−1)×2,5)×e) × ks, ks ∈ [0,94, 1,0]; k ≈ 1,106 khi push 1,05 đã settle. Script: `/tmp/pass9/headwidth.py`, `/tmp/pass9/part_a.py`.

**Bảng w/jaw + F của cả 19 nhân vật Việt (`charparts.ts:113-131`):**

| Nhân vật | w | jaw | sq | sk | F | F/1,08 | Mũ | B | F/B |
|---|---|---|---|---|---|---|---|---|---|
| sep | 1,06 | 0,14 | 2,42 | 0,02 | 1,0859 | 1,0055 | — | 1,08 | 1,0055 |
| phap | 1,05 | 0,14 | 2,40 | 0,02 | 1,0752 | 0,9955 | fedora | 1,40 | 0,7680 |
| tho_xe | 1,05 | 0,14 | 2,45 | -0,02 | 1,0767 | 0,9970 | cap | 1,15 | 0,9363 |
| tho_vn | 1,04 | 0,12 | 2,38 | -0,02 | 1,0595 | 0,9810 | cap | 1,15 | 0,9213 |
| bac_tu | 1,04 | 0,10 | 2,35 | 0,02 | 1,0543 | 0,9762 | cap | 1,15 | 0,9168 |
| chu_bv | 1,04 | 0,10 | 2,35 | 0,00 | 1,0507 | 0,9728 | cap | 1,15 | 0,9136 |
| ba_nam | 1,02 | 0,12 | 2,05 | -0,02 | 1,0308 | 0,9545 | — | 1,08 | 0,9545 |
| shipper | 1,02 | 0,06 | 2,25 | 0,02 | 1,0259 | 0,9499 | cap | 1,15 | 0,8920 |
| buoi | 1,02 | 0,06 | 2,25 | 0,02 | 1,0259 | 0,9499 | fedora | 1,40 | 0,7328 |
| teo | 1,02 | 0,04 | 2,00 | 0,03 | 1,0224 | 0,9467 | — | 1,08 | 0,9467 |
| ong_bay | 1,01 | 0,08 | 2,10 | -0,03 | 1,0176 | 0,9422 | — | 1,08 | 0,9422 |
| co_giao | 1,01 | 0,04 | 2,08 | -0,02 | 1,0123 | 0,9373 | — | 1,08 | 0,9373 |
| co_lan | 1,01 | 0,02 | 2,10 | -0,02 | 1,0111 | 0,9362 | boater | 1,32 | 0,7660 |
| bi | 1,01 | -0,02 | 2,00 | -0,02 | 1,0108 | 0,9359 | — | 1,08 | 0,9359 |
| mai | 1,00 | -0,05 | 2,02 | -0,02 | 1,0026 | 0,9283 | — | 1,08 | 0,9283 |
| lan_anh | 1,00 | -0,04 | 2,05 | -0,02 | 1,0021 | 0,9279 | — | 1,08 | 0,9279 |
| sonha | 1,00 | -0,02 | 2,18 | 0,02 | 1,0014 | 0,9272 | — | 1,08 | 0,9272 |
| hung | 1,00 | -0,02 | 2,18 | 0,02 | 1,0014 | 0,9272 | — | 1,08 | 0,9272 |
| pvm_host | 0,99 | -0,04 | 2,12 | -0,02 | 0,9926 | 0,9190 | boater | 1,32 | 0,7519 |

**Dải ảnh hưởng của C-43:** F chạy 0,9926–1,0859, chênh **9,4% tương đối** giữa hai đầu. Lệch nhiều nhất: **sep** (F=1,0859 — cùng size hatless render to hơn hung tới **8,4%**); tiếp theo phap/tho_xe (F≈1,076). Gần như không lệch: **hung/sonha** (F=1,0014 — đúng giả định F=1,0 của pass 7 tới 0,1%), mai (1,0026), lan_anh (1,0021). Số pass 8 "sep w×M ≈ 1,08" nay tính chính xác là **1,0859** (lệch +0,5% — không đổi kết luận).

**C-29 — BẢNG SINGLE KHÔNG ĐỔI.** Kiểm tra cả hai cách sửa solver:
- (i) Solver sửa theo chiều rộng vẽ tối đa (rx×F): mặt render = size% × k, không phụ thuộc nhân vật. MS 0,17×1,106 = 18,8% ✓ (Ricks 15–19%); MCU 0,30×1,106 = 33,2% ✓ (21–39%); CU 0,40×1,106 = 44,2% ✓ (30–47%); ECU 0,60×1,106 = 66,4% ✓ (50–83%); chỉ ECU 0,80×1,106 = 88,5% vượt trần extreme 83% — ghi chú: **cắt ECU hi về ~0,75** (0,75×1,106 = 83,0%) thì vừa khít.
- (ii) Solver chỉ sửa theo rx (wHalf = rx, đúng như đáp án C-36 đã viết): mặt render = size% × k × F/1,08, dao động theo nhân vật (F/1,08 = 0,9190–1,0055). MS 17,3–18,9% ✓; MCU 30,5–33,4% ✓; CU 40,7–44,5% ✓; ECU lo 61,0–66,7% ✓; ECU hi 81,3–89,0% (vượt trần ở đầu trên). **Kết luận: bảng SINGLE (MS ~0,17; MCU ~0,3; CU ~0,4; ECU ~0,6–0,8) giữ nguyên** — độ lệch w/jaw (±5% tương đối) nằm gọn trong dải Ricks ở mọi size trừ đầu trên của ECU.

**C-36 — BẢNG SỬA (không phải xung đột mới, là hiệu chỉnh số như pass 7 đã làm với k-factor).** Mặt MS (46%, k=1,106, đã settle) tính lại với F:
- fedora: phap 39,1% / goldman 37,9% / banker 37,8% / buoi 37,3% (cũ: 36,3% cho mọi fedora — phap cao hơn cũ 2,8 điểm).
- boater: co_lan 39,0% / youngman 38,7% / pvm_host 38,3% (cũ: 38,5% — gần như không đổi).
- cloche: shopper 43,3% / woman 42,5% (cũ: 42,4% — gần như không đổi).
- cap: tho_xe 47,6% / mechanic 47,6% / tho_vn 46,9% / bac_tu 46,6% / chu_bv 46,5% / shipper 45,4% (cũ: 44,2% — cao hơn cũ tới 3,4 điểm).
- không mũ: sep 51,2% / grandma 48,7% / ba_nam 48,6% / teo 48,2% / ong_bay 47,9% / co_giao 47,7% / bi 47,6% / youngwoman 47,3% / mai 47,2% / lan_anh 47,2% / sonha 47,2% / hung 47,2% (cũ: 47,1% — sep cao hơn cũ 4,1 điểm).
- **Chênh lệch MS toàn cast nay 37,3–51,2% = 13,9 điểm (cũ 36,3–47,1% = 10,8 điểm).** Kết luận C-36 không đổi mà còn vững hơn: cùng size vẫn khác nhau theo nhân vật, nay thêm cả chiều w/jaw.
- **SỬA ĐÁP ÁN C-36/C-43:** đáp án "solver fit theo MẶT (wHalf = rx)" là CHƯA ĐỦ — sau khi sửa kiểu đó, hai nhân vật không mũ (sep F=1,0859 vs hung F=1,0014) vẫn chênh nhau 8,4%. **Phải fit theo chiều rộng vẽ tối đa rx×F theo từng nhân vật** (hoặc tối thiểu ghi hệ số hiệu chỉnh F/1,08 vào bảng SINGLE).

**C-39 — ƯỚC TÍNH TĂNG, KẾT LUẬN KHÔNG ĐỔI (còn nặng hơn).** Mặt MCU (60%) tính lại với F, k=1,10 giữa key / k=1,20 cuối key:
- 03: fedora (goldman/banker) 49,0–49,2% / 53,5–53,6% (cũ ~47%); cloche (woman/shopper) 55,2–56,2% / 60,2–61,3% (cũ ~55%); hatless (grandma/youngwoman) 61,4–63,2% / 66,9–68,9% (cũ ~61%).
- 04: sonha 61,2% / 66,8% (cũ ~61%); phap fedora 50,7% / 55,3% (cũ ~47%).
- 05: sep 66,4% / 72,4% (cũ ~61%); hung/lan_anh 61,2% / 66,8% (cũ ~61%). **Số 05 sep cuối key 72,4% trùng đúng số đo render thật f330 (scanline; blob 73,5% — xem §21.5)** — công thức có F dự đoán đúng.
- 06: fedora (phap/buoi) 48,4–50,7% / 52,8–55,3% (cũ ~47%); cap (tho_vn/bac_tu) 60,5–60,8% / 66,0–66,3%; boater (co_lan) 50,6% / 55,2%.
- **Kết luận C-39 không đổi:** mọi MCU đều ở/trên trần close-up 47% (trừ fedora giữa key ~48–51% vẫn vượt trần); 05 tệ nhất như cũ. Ghi chú: pass 7 viết "06: toàn fedora" là chưa đầy đủ — 06 có tho_vn/bac_tu (cap) và co_lan (boater) trong takes; nếu các key MCU của 06 chỉ dùng phap/buoi thì ước tính cũ đúng, nếu có cap thì mặt lên tới ~61% giữa key. (Chưa xác minh key-by-key — giao Antigravity kiểm tra khi sửa C-39.)

### 21.2. (b) Vận tốc camera thêm 2 video — VẪN [CHƯA XN], n=89, median pooled 50,9% NHƯNG KHÔNG TIN ĐƯỢC

- Phương pháp: chạy lại script pass 8 (`/tmp/pass9/cam_velocity.py`, copy từ pass 8, chỉ đổi dict VIDEOS), venv nghiên cứu kênh, OpenCV LK + RANSAC, video 360p 30fps. Script pass 8 được chạy lại cả 4 video với dump CSV từng move để cộng dồn thật — **số pass 8 tái hiện chính xác 100%** (Railroads 38/49/31/66, n=17; Ancient Jar 48/55/36/78, n=25), nên pooled dưới đây tính từ 89 move thật, không phải ước lượng từ summary. Output thô: `/tmp/pass9/velocity_uvpU_fRiu.txt`; dữ liệu từng move: `/tmp/pass9/peak_positions.csv`.
- Video mới: Strangest Tree (uvpU0esVoKc, 66,7s, 1 hard cut): 25 move, vị trí đỉnh median **56%**, mean 53%, p25 32%, p75 69%; vận tốc median 20,2 %/s; moving 66%; mở đầu 0–0,5s median 3,6 %/s. The Spike Effect (fRiuArwaa5E, 60,2s, 6 hard cut): 22 move, vị trí đỉnh median **51%**, mean 51%, p25 32%, p75 66%; vận tốc median 19,9 %/s; moving 65%; mở đầu 18,6 %/s.
- **Pooled 4 video, 89 move: median 50,9%, mean 52,3%, p25 31,2%, p75 68,4%, std 25,8%; p10 22,1%, p90 90,6%; <40%: 31 move, 40–50%: 11, ≥50%: 47; gần 40% (35–45%): 8 move, gần 50% (45–55%): 21 move.**
- **Kết luận: VẪN [CHƯA XN].** Median pooled 50,9% trông gần 50% hơn 40%, nhưng KHÔNG phải bằng chứng cho 50%: IQR 37 điểm % (31–68%), std 25,8% — gấp ~4 lần khoảng cách 40%→50% cần phân biệt; histogram gần phẳng; **10/89 move (11%) có đỉnh ở 90–100%** — đỉnh ease thật không thể nằm ở cuối move, đây là dấu hiệu argmax trên chuỗi vận tốc từng frame bị nhiễu chi phối (đúng như pass 8 nghi ngờ); nhiễu argmax có xu hướng kéo median về ~50% bất kể đỉnh thật ở đâu. Đuôi vận tốc bất thường (Tree max 1354 %/s, p90 214 %/s — vượt xa dải F03/Beerwerd 12–41,4 %/s) cho thấy estimator bị ô nhiễm (chuyển động nhân vật trong khung / whip-pan).
- **Hướng tiếp theo (chưa làm):** cần estimator khác thay vì argmax từng frame — fit đường cong ease (smootherstep/ease-out) lên chuỗi vận tốc đã làm mượt mạnh theo từng move, hoặc kiểm chứng trên move tổng hợp có đỉnh biết trước (ground truth) để đo độ chệch của estimator trước khi tin bất kỳ con số vị trí đỉnh nào. C-13 giữ nguyên.
- Quan sát (không phải xung đột, theo tiền lệ pass 8 với Ancient Jar 59%): moving share Tree/Spike 65–66% thấp hơn dải F03 73–83% — phương pháp/ngưỡng khác nhau (LK flow 360p, ngưỡng >10%/s), không gọi là xung đột. Hai video mới tự mâu thuẫn nhau về "tốc độ mở đầu" (Tree 3,6 %/s gần như đứng yên vs Spike 18,6 %/s) — càng củng cố đọc nhiễu estimator. Detector báo 30 "cut" ở Tree trong khi video chỉ có 1 hard cut thật — detector bắt cả dissolve/pop (đã loại ±0,3s quanh các điểm đó, valid frames vẫn 91%).

### 21.3. (c) Xác nhận C-37/C-40/C-41/C-42 — TẤT CẢ VẪN MỞ (repo HEAD không đổi)

- `git ls-remote` (chỉ đọc): remote HEAD vẫn `428067e5301f03d3a921ab3094de75cf49f1b810` — không có commit mới kể từ 11/12. Mọi kết luận pass 9 đều đối chiếu đúng HEAD này.
- **C-37 vẫn mở:** `05_sep_nho_5_phut/timeline.ts:9` END_REAL = **24,45s** (không đổi).
- **C-40 vẫn mở:** `engine/look/look.ts:200` LOOK_BLOOM nhánh live (non-V4, V4/V5 mặc định false) = {intensity 0,33, threshold **0,92**, smoothing 0,25, radius **0,75**} — threshold < 1,0, radius > 0,6 (không đổi).
- **C-41 vẫn mở:** `engine/look/look.ts:201` LOOK_NOISE = **0,035**; `engine/render/Video.tsx` vẫn `n.blendMode.opacity.value = LOOK_NOISE` (không đổi).
- **C-42 vẫn mở:** `engine/look/look.ts:186` LOOK_GRADE.day (live, non-V5) ky = [0,0, 0,1, 0,25, 0,5, 0,76, 0,905, 0,985] (không đổi); `engine/look/ink.ts:561` GRADE_DAY (fitted, ky = [0,0345, 0,1828, 0,3812, 0,6605, 0,8814, 0,9631, 1]) **vẫn không file nào import** (grep toàn `engine/` + `videos/` chỉ trúng định nghĩa trong ink.ts và một GRADE_DAY local khác trong Video.tsx:130 — xem ghi chú). `Video.tsx:132` local `GRADE` vẫn không dùng; GradeEffect vẫn dựng với `LOOK_GRADE.day` (`Video.tsx:140`).
- Ghi chú (không phải xung đột mới — đã biết từ pass 7): `Video.tsx:130` có một curve GRADE_DAY local THỨ BA (ky = [0,02, 0,11, 0,25, 0,52, 0,8, 0,94, 1], cũng gần identity: 0,436→~0,45) cũng không được dùng. Vậy repo có 3 curve grade ngày (1 live + 2 chết). C-42 giữ nguyên.
- **C-10/C-38 vẫn mở (kiểm tra thêm):** `Transitions.tsx:11` vẫn chỉ `wipe | time_skip | flashback`; `05/set.tsx` vẫn không có TRANSITIONS (grep 0 kết quả).

### 21.4. (d) Rà nốt [CHƯA XN] — t3OX GIẢI QUYẾT (có giới hạn); ÂM THANH đo thêm được; ENGINE vẫn không đo được

**Nguyên nhân thật low view t3OX — GIẢI QUYẾT (với giới hạn ghi rõ).** Đã transcribe t3OX bằng faster-whisper base int8 CPU beam 5 (như pass 6; model `pass6/fw-base/`; script `/tmp/pass9/transcribe_t3ox.py`; transcript `/tmp/pass9/transcript_t3ox_base.json/.txt`): **294 từ / 77,8s lời = 3,78 từ/giây (226,7 từ/phút), phủ lời 100%, lang en p=1,0** — tốc độ đọc trong dải Beerwerd 3,3–3,9 (đầu nhanh), bình thường.
- Nội dung transcript: Jerry bán ký ức vui cho cửa hàng để trả tiền nhà; em trai ốm; bán dần cả mùa hè bắt ếch, sinh nhật, rồi cả năm; cuối cùng em khỏi bệnh nhưng Jerry không còn nhận ra em ("he has no idea who this kid is"). **Đây là truyện HƯ CẤU + kết BUỒN — xác nhận trực tiếp lý do thứ hai playbook tự nêu ("kịch bản bi kịch hư cấu").** Trong 35 animated short, đây là video hư cấu duy nhất (các video còn lại đều là chuyện thật ít biết) và là video duy nhất kết buồn thay vì payoff mỉa mai/witty — phá cả hai trụ cột của công thức (§1: chuyện thật + payoff mỉa mai 1–2 câu cuối). Pivot "You see," vẫn có ("You see, memories are money here") nên cấu trúc arc còn, chỉ nội dung và cảm xúc kết là lệch.
- Tiêu đề "Every Memory Has a Price" là **tiêu đề trừu tượng duy nhất trong 35 animated** (không vật thể cụ thể, không How/Why, không nghịch lý) — tất cả 34 tiêu đề còn lại đều cụ thể ("Why Perfect Railroads Don't Work", "How One Cart Stopped an Entire Army"...).
- Engagement nói đây là lỗi REACH, không phải lỗi từ chối: like rate **3,64%** (23.761/652.851 — CAO NHẤT trong nhóm lân cận: DEe0 2,71%, LC8h 3,17%, i4hY 1,59%, uvpU0 1,26%); comment rate **0,042%** (275/652.851 — gấp ~4–5 lần các hit 0,008–0,010%). Người xem được tới video thì thích và bình luận nhiều hơn cả hit — video không được đẩy tới người xem.
- Loại trừ thêm: thời lượng 78s đã bị bác (C-35); thứ Hai đăng không phải nguyên nhân (video thứ Hai khác "Levels of Pirate Cannonballs" 19/10 đạt 10,29M; thứ Hai chỉ có n=3, mean 4,02M thấp nhất nhưng mẫu quá nhỏ); mean_diff 29,3 trong dải bình thường (25,4–36,8); tốc độ đọc bình thường; LUFS bình thường (xem dưới).
- Quan sát phụ (không kết luận): mean_luma **91,8 — tối nhất** trong nhóm lân cận (106–122); still_share 1,3%/3,9% cao nhất nhóm nhưng trị tuyệt đối nhỏ.
- **Giới hạn còn lại:** cơ chế chính xác (thuật toán không đẩy vs người xem không click thumbnail/tiêu đề) vẫn cần dữ liệu YouTube Studio (impressions/CTR) — không đo được từ ngoài. Mục [CHƯA XN] này nay ĐÓNG ở mức "nguyên nhân đã xác định" (phá công thức: hư cấu + kết buồn + tiêu đề trừu tượng → reach thấp), chỉ còn cơ chế phân phối là chưa đo được.
- **Bổ sung vào §1:** Ricks có đúng 1 video hư cấu trong 35 animated (t3OX) và nó flop (653K, thấp thứ 3 kỷ nguyên animated sau CJ 173K và uvpU0 356K) — hư cấu không phải công thức, không bắt chước.

**Âm thanh ngoài LUFS — ĐO THÊM ĐƯỢC (1 video mẫu t3OX), tỉ lệ BGM/lời chính xác vẫn [CHƯA XN].**
- ffmpeg loudnorm trên `videos/t3OXkhlI6NQ.mp4` (opus 48kHz stereo): input_i **−14,05 LUFS**, input_tp **−1,94**, input_lra **1,90** — video thứ 3 xác nhận −14 LUFS (sau 5 video deep_C ở −14,05→−14,11); mean_volume −16,8 dB, max_volume −1,9 dB.
- silencedetect bracketing (d=0,1s): **0 khoảng lặng ≥0,1s dưới −45dB và dưới −35dB** — mix không bao giờ lặng; dưới −30dB chỉ có 1 khoảng 0,11s ở đúng đuôi video (77,7s, lúc nhạc tắt); dưới −25dB chỉ 3 khoảng (~0,10–0,16s); dưới −20dB mới có khoảng lặng giữa từ. Suy ra **nền BGM ≈ −25dB** (sàn mix trong thân video nằm giữa −30 và −25dB), tức BGM thấp hơn mức trung bình của giọng ~8dB — so với luật repo BGM −15dB dưới giọng (`pvm_voice.py`).
- **KHÔNG gọi là xung đột mới:** phép đo này gián tiếp (chỉ 3 khoảng lặng ngắn, không có đoạn nào chỉ có BGM thuần để đo trực tiếp; sàn −25dB có thể gồm cả room tone/reverb của giọng). Muốn chốt tỉ lệ BGM/lời cần tách stem (Demucs) — chưa làm ở pass này. Ghi rõ phương pháp để pass sau làm.
- Engine thật: vẫn [CHƯA XN] — không đo được bằng phương pháp hiện tại, không có dữ liệu mới.

### 21.5. (e) Kiểm chứng công thức sửa của C-43 bằng 2 still hung mới — CÔNG THỨC THIẾU HỆ THỐNG ~+5%, KHÔNG PHẢI ĐẶC THÙ SEP; GIẢ THUYẾT TILT BỊ BÁC; CHUẨN HOÁ PHƯƠNG PHÁP ĐO MẶT THÀNH BLOB

**Render:** 2 still video 05 bằng Remotion (`Preview`, 540×960, repo HEAD 428067e, chromium-headless-shell có sẵn — không phải tải lại; lỗi 404 GLB nền không ảnh hưởng nhân vật). Cả 2 frame đều có mặt hung rõ, không che khuất — đo hợp lệ. File: `~/workspace/ricks-channel-study/pass9/still_05_f270.png` (f270, 9,0s, take 'five' key 2, hung MCU đơn, push 1,08, arc settle 8,648s) và `~/workspace/ricks-channel-study/pass9/still_05_f450.png` (f450, 15,0s, take 'esc2' key 2, hung MCU đơn, push 1,1, arc settle 14,546s).

**Bảng chính — phương pháp BLOB (connected component trắng lớn nhất, min-channel >200, không tính viền mực):**

| Frame | Nhân vật / size | Đo được (blob) | Dự đoán F (outline) | Chênh | Dự đoán trắng (whiteF) | Chênh trắng–trắng |
|---|---|---|---|---|---|---|
| f270 | hung / MCU đơn | **65,93%** (356px, x106–461, y138–440, H/W 0,85) | 64,3% (k=1,157) | **+1,63 pp / +2,5%** | 62,7% | **+3,23 pp / +5,2%** |
| f450 | hung / MCU đơn | **63,70%** (344px, x109–452, y149–439, H/W 0,85) | 62,2% (k=1,119) | **+1,50 pp / +2,4%** | 60,6% | **+3,10 pp / +5,1%** |
| f135 (pass 8, đo lại cùng phương pháp) | sep / MCU đơn | **71,85%** (388px) | 69,5% (k=1,152) | +2,35 pp | 67,8% | +4,05 pp |
| f330 (pass 8, đo lại cùng phương pháp) | sep / MCU đơn | **73,52%** (397px) | 71,2% (k=1,180) | +2,32 pp | 69,5% | +4,02 pp |

- **Kết luận: CÓ — lệch hệ thống còn xuất hiện trên hung.** Cả 2 frame hung đều đo cao hơn dự đoán ~+1,5 pp (+2,4–2,5% tương đối), gần như đúng bằng mức pass 8 báo cáo trên sep (+1,1–1,5 pp theo cách so cũ). Cùng dấu, cùng độ lớn, 2/2 frame — đây là bằng chứng lệch hệ thống (không phải sai số ngẫu nhiên từng frame), và không phải đặc thù riêng của sep. **Công thức C-43 dự đoán thấp bề rộng mặt render một cách hệ thống trên cả hai nhân vật: +1,50–2,35 pp theo cách so pass 8 (trắng đo vs outline dự đoán), ~+3,1–4,1 pp (~+5% tương đối) theo cách so đúng về vật lý (trắng đo vs trắng dự đoán).**
- **KHÔNG phải xung đột mới:** công thức là công cụ đo của người kiểm tra, không phải claim của repo — vấn đề repo (solver bỏ w/jaw) đã là C-43. Đây là **hiệu chỉnh C-43**: công thức sửa vẫn thiếu ~+5% hệ thống; muốn dùng để dự đoán phải nhân thêm hệ số ~1,05, hoặc xác định được nguyên nhân phần dư. **Giả thuyết "head tilt" của pass 8 BỊ BÁC hoàn toàn:** sep SHAPES tilt = 0,0, still thẳng đầu, và roll trong mặt phẳng chỉ làm mặt HẸP lại chứ không rộng ra — nay hung (cũng thẳng, không tilt) cho cùng mức lệch, nên tilt không thể là nguyên nhân. Ứng viên còn lại chưa kiểm chứng: bloom (C-40) + lens blur làm trắng lan ra ngoài viền mực; smoothed-sample widening.
- **Chuẩn hoá phương pháp đo mặt (quyết định cho mọi pass sau): BLOB là phương pháp chuẩn.** Số pass 8 báo cáo (70,6% / 72,4%) **không tái hiện được bằng blob** — chúng khớp phương pháp **scanline max-run** ở >200 (f135 đúng 70,6%; f330 72,0% so với 72,4% báo cáo, lệch 0,4 pp). Nghĩa là pass 8 thực chất đo bằng scanline, không phải blob. Scanline **không ổn định giữa các pose**: trên hung nó cho f270 64,3% (Δ 0,0) và f450 chỉ 58,9% (Δ −3,3 pp), vì mặt f450 nghiêng + hàng pixel bị kính/mũi cắt đoạn nên run chứa cột giữa bị ngắn đi; per-row span (trung gian) cho hung −0,97/−0,72 pp. Chỉ blob mới nhất quán giữa các pose (ổn định trên plateau ngưỡng 190–220, dao động ≤0,6 pp cho cả 4 still). **Từ nay mọi số đo mặt dùng blob thr>200; số pass 8 §20.4/§20.7 đọc lại thành: sep MCU 71,9% (f135) / 73,5% (f330) theo blob — C-39 còn tệ hơn §20.7 ghi ~1,3 điểm.** Ngưỡng >230 KHÔNG dùng được cho f450 (nội thất mặt min-channel chỉ ~229, median 229; pixel tâm RGB 247,236,229 — mặt ám ấm; ở >230 blob mặt vỡ vụn); f270 nội thất ~239, ở >230 chỉ đo 61,30% (−3,0 pp) vì cắt mất vành shading ở rìa mặt (min-channel 222–226, rộng ~10–25 px mỗi bên — phù hợp phát hiện "one-sided falloff ~4–5 L*" của pass 8).
- F đã xác nhận lại bằng `headwidth.py` của pass 9(a): hung F=1,0014, sep F=1,0859 — khớp giả định.
- Script + output: `/tmp/pass9/measure_05_f270_f450.py`, `/tmp/pass9/measure_05_f270_f450_output.txt`, `/tmp/pass9/threshold_calibration.py/.txt`, `/tmp/pass9/rowspan_analysis.py/.txt`, `/tmp/pass9/face_pixel_probe.txt`, `/tmp/pass9/scanline_f270_f450.txt`, `/tmp/pass9/scanline_sep.txt`, `/tmp/pass9/measure_sep_recheck.txt`. Đo độc lập lại bằng `/tmp/pass9/measure_face.py` + `/tmp/pass9/scanline.py` cho kết quả khớp (blob f135 71,9%, f330 73,5%; scanline max-run f135 70,6%, f330 72,0%).

### 21.6. Kết luận quy tắc dừng

- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). **Pass 9: 0 mới.**
- **Quy tắc dừng CHƯA đạt — bộ đếm BẮT ĐẦU (pass 9 = 0, lượt 0 đầu tiên).** Cần **pass 10 = 0** nữa (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Không tự chốt ở pass 9.
- Pass 10 nên tập trung: (a) quét lại toàn bộ repo + checklist một lượt tổng thể (không theo hướng đã làm ở pass 5–9) để tìm xung đột còn sót — đặc biệt các file chưa từng đọc kỹ (workflows W01–W09 còn thiếu, `pvm-production.md`, `pvm-style.md`, các video 02/03/04/06 còn lại); (b) thử estimator mới cho vị trí đỉnh vận tốc (fit ease curve đã làm mượt, hoặc ground-truth tổng hợp) — nếu vẫn không phân biệt được 40% vs 50% thì ghi [CHƯA XN] vĩnh viễn kèm lý do; (c) tách stem Demucs trên 1 video mẫu để chốt tỉ lệ BGM/lời; (d) xác định nguyên nhân phần dư ~+5% của công thức C-43 (tắt bloom/grain từng cái một rồi render lại still 05, hoặc đo trực tiếp độ lan trắng qua viền mực).

---

## §22. Pass 10 (12/12/2026) — lượt xác nhận: 4 xung đột mới (C-44 → C-47), bộ đếm RESET

Pass 10 là lượt xác nhận theo quy tắc dừng (pass 9 = 0). Nhiệm vụ: (a) quét tổng thể repo + checklist theo hướng chưa làm; (b) vị trí đỉnh vận tốc — estimator mới, nếu không được thì chốt [CHƯA XN] vĩnh viễn; (c) tách stem Demucs trên 1 video mẫu để chốt tỉ lệ BGM/lời; (d) xác định nguyên nhân phần dư ~+5% của công thức C-43; (e) kiểm chứng độc lập 1 số blob pass 9. **Kết quả: 4 xung đột mới → quy tắc dừng KHÔNG đạt, bộ đếm reset; cần pass 11 = 0 VÀ pass 12 = 0.**

### 22.1. Xung đột mới

**C-44 [MEDIUM] — Video 02 đọc 4,33 từ/giây, vượt cả F02 lẫn mọi video Ricks đã đo.** [ĐO + REPO]
- Bằng chứng: `02_piggly_wiggly/timeline.ts` — WORDS 189 từ, END_REAL 43,64s → **189/43,64 = 4,33 từ/giây**; không có khoảng lặng nào >0,5s (max gap 0,38s). F02 trong repo: 3,3–3,8 từ/giây; Beerwerd: 3,3–3,9. Ricks đo trực tiếp (faster-whisper, pass 6): Railroads 3,32; Ancient Jar 3,63.
- 4,33 cao hơn trần F02 (3,8) tới 14% và cao hơn mọi video Ricks đã đo. Video 02 là video tiếng Anh gốc của chính studio (không phải bản Việt) mà còn đọc nhanh hơn cả luật của mình — nhịp đọc này không khớp "giọng kể chậm rãi" của Ricks.
- Lưu ý: không so được với video Việt bằng cùng đơn vị — §7.2 dùng âm tiết/giây (~4,9) cho tiếng Việt; C-44 chỉ áp cho video tiếng Anh 02 vs luật tiếng Anh F02.
- Hướng sửa: giảm nhịp đọc 02 (và kiểm tra nhịp đọc các video Việt bằng đơn vị âm tiết/giây theo §7.2) về trong khoảng 3,3–3,8 từ/giây (Anh) trước khi render.

**C-45 [HIGH] — Caption chunk 3–4 từ là ĐA SỐ ở cả 5 video repo, ngược hoàn toàn phân phối Ricks (1 từ là chuẩn).** [ĐO + CODE]
- Bằng chứng (đếm trực tiếp CAPS trong `timeline.ts` của từng video; CAPS là cặp [a,b] BAO GỒM cả hai đầu — [0,3] = 4 từ):

| Video | Số chunk | 1 từ | 2 từ | 3 từ | 4 từ |
|---|---|---|---|---|---|
| 02_piggly_wiggly | 70 | 7 (10%) | 7 (10%) | **56 (80%)** | 0 |
| 03_piggly_wiggly_vi | 64 | 9 (14%) | 5 (8%) | 9 (14%) | **41 (64%)** |
| 04_nguyen_son_ha | 61 | 7 (11%) | 4 (7%) | 6 (10%) | **44 (72%)** |
| 05_sep_nho_5_phut | 39 | 3 (8%) | 7 (18%) | 5 (13%) | **24 (62%)** |
| 06_bach_thai_buoi | 49 | 6 (12%) | 7 (14%) | 2 (4%) | **34 (69%)** |

- Ricks đo được (§7.1): 1 từ 65–75%, 2 từ 15–30%, 3 từ hiếm (1–2/video), **không bao giờ 4+ từ**. Repo đảo ngược hoàn toàn: video Việt hiện 4 từ 62–72% số lần hiện chữ; video 02 hiện 3 từ 80%.
- Ví dụ đã nối từ WORDS để xác minh: 03 CAPS [0,3] = "Ông ta sa thải" (4 từ), [7,10] = "rồi ép khách đi", [11,14] = "vào mê cung một"; 05 [0,3] = "Đúng <<5>> <<Giờ>> chiều", [8,11] = "[[Sếp]] [[Hoàng]] mỉm cười"; 02 [0,2] = "He fired his" (3 từ).
- Render: `Video.tsx:177,179` nối `WORDS[a..b]` và hiện NGUYÊN chunk cùng lúc (`WORDS.slice(a, b+1).map(w=>w[0]).join(' ')`) — comment ở `:169` ghi "captions (matched to Ricks Clips: 1-3 words...)" nhưng dữ liệu thực có 4 từ. Checklist §7.1 đã ghi "không bao giờ 4+ từ" — chính video repo vi phạm luật của checklist.
- Cơ chế (2 lớp):
  - (a) **File timeline stale:** `timeline.py` hiện tại chia tối đa 3 từ (vòng lặp `while j+1<len(W) and j-i<2 ...` — tối đa [i,i+2]) và docstring cũng ghi "1-3 words", nhưng các timeline 03–06 chứa chunk 4 từ → chúng được sinh bởi bản chunker cũ hơn (giới hạn 4) và chưa từng regenerate. Sửa bằng regenerate timeline, không cần sửa chunker.
  - (b) **Thuật toán pack-to-max sai hướng:** chunker chỉ ngắt sớm khi gặp dấu câu hoặc khoảng lặng >0,25s, còn lại nhồi tới tối đa — vì lời thoại liên tục, hầu hết chunk đều chạm trần. Ricks thì hiện 1 từ/lần ngay cả giữa câu. Ngay cả khi trần là 3, video 02 vẫn 80% chunk 3 từ (ngược Ricks). Muốn khớp Ricks phải đổi luật chia (mặc định 1 từ, 2 từ ở ranh giới cụm từ), không chỉ hạ trần.
- **SỬA CLAIM PASS 7:** §19.4 ghi "Caption chunk ≤3 từ: ĐÚNG ở cả 4 video (max 3...)" là **SAI** — pass 7 đọc nhầm khoảng bao gồm [a,b] thành số từ (ghi "(0,3)→(206,209)" mà vẫn kết luận max 3; [0,3] là 4 từ). Mọi kết luận pass 7 dựa trên "max 3" đều phải đọc lại theo bảng trên.

**C-46 [MEDIUM] — Lệnh cấm "giải thích sách giáo khoa <40s" dựa trên chẩn đoán sai: CJ và _sUAX KHÔNG phải kiểu sách giáo khoa.** [ĐO + REPO]
- Repo: `learnings.md:54` ("video <36s kiểu giải thích sách giáo khoa flop ở 170K–342K views") + `playbook:31` ("CẤM TUYỆT ĐỐI — Video giải thích kiến thức kiểu sách giáo khoa (Flop 100×)").
- Bằng chứng (transcribe faster-whisper base, pass 10 — toàn văn, không tóm tắt):
  - **CJwgTrfrHL0** "The Science Behind Slot Machines" (31s, 172.579 view, 112 từ, 3,62 từ/giây): *"You just watched two jackpot symbols land, and the third one stopped one click short. So, you move to the machine next door, and the exact same thing happens. Your buddy leans over and says, bro, it's just warming up. So, you put in another hundred. But it's starting to feel like the machine is teasing you on purpose. So, let's crack it open. Inside is a list of every place that last reel can stop. The jackpot is on that list once. One click short is on there over and over. So every time you spin, the machine is way more likely to stop one click short than on the jackpot."* — hook ngôi thứ hai, tình huống quen thuộc, thoại nhân vật ("buddy"), leo thang, câu dẫn vào phần giải thích ("let's crack it open"), payoff bằng diagram. Đây là đúng công thức Ricks, không phải giảng bài khô.
  - **_sUAXTvJquk** "How Painkillers Actually Work" (35s, 343.329 view, 137 từ, 3,98 từ/giây): *"How do painkillers know where the pain is? You swallow one for a headache, and then what? Does it pull out a little map? ... Well, picture your body as a house with thousands of rooms and a smoke alarm in every single one. ... It kicks the front door in and rips the batteries out of every single alarm in the house."* — hook bằng câu hỏi, ẩn dụ sinh động (ngôi nhà + chuông báo khói), payoff dí dỏm. Cũng đúng công thức Ricks.
- Kết luận: cả hai video đều theo công thức Ricks chuẩn; nhãn "sách giáo khoa" là chẩn đoán sai (cùng họ với C-35 — gán nhầm nguyên nhân flop). Lệnh cấm tuyệt đối ở playbook:31 dựa trên chẩn đoán này nên phải xem lại. Nguyên nhân flop thật của 2 video này vẫn [CHƯA XN] — deep_A đã ghi CJ lệch cấu trúc nhiều nhất nhóm (3 long take, ASL 10–15s, 1 hard cut, morph transition, camera nhanh nhất nhóm), nhưng chưa đủ bằng chứng để kết luận đó là nguyên nhân flop; không được thay một chẩn đoán vội bằng một chẩn đoán vội khác.

**C-47 [LOW] — Quy tắc "câu 8–16 từ" quá hẹp: câu Ricks trải 3–24 từ, chỉ 58% nằm trong khoảng.** [ĐO + REPO]
- Repo: `pvm-production.md` bước 4 (giọng/AI voice): "Câu 8–16 từ".
- Bằng chứng (câu tách từ transcript faster-whisper, 3 video): Railroads 19 câu, median 9, mean 11,4, range 3–24, trong 8–16 chỉ 8/19; Ancient Jar 21 câu, median 10, mean 11,2, range 5–21, trong 8–16 chỉ 11/21; t3OX 26 câu, median 10, mean 11,3, range 6–19, trong 8–16 chỉ 19/26. Gộp: **38/66 = 58%** trong khoảng.
- Trung tâm khớp (median ~10) nhưng đuôi vi phạm nhiều: câu ngắn 3–7 từ là hook/punchline ("Does it pull out a little map?"), câu dài 17–24 từ là câu dẫn/setup. Viết thành luật cứng sẽ cấm chính câu hook của Ricks.
- Hướng sửa: viết lại thành hướng dẫn ("câu thường 8–16 từ; cho phép câu ngắn 3–7 từ làm hook/punchline và câu dài tới ~24 từ khi cần dẫn dắt"), không giữ dạng luật cứng.

### 22.2. Mở rộng các xung đột cũ sang video 02 + sửa claim pass 7

- **C-38 mở rộng sang video 02 (không phải xung đột mới, là mở rộng phạm vi):** 02 không có TRANSITIONS trong `set.tsx` → 8 hard cut trong 43,64s = **11,0 cut/phút** (cùng mẫu với 03–06). C-38 nay bao phủ cả 5 video 02–06 (02 là bản tiếng Anh gốc, không phải video Việt). Không video nào trong 5 video dùng dissolve.
- **C-39 mở rộng sang video 02:** 02 có 19 key (FS 4, MS 4, MCU 10, WS 1) → **MCU 53%** số key. Mặt render ước tính theo công thức F (k≈1,1): goldman fedora MCU ~49%, woman/shopper cloche ~55–56%, youngman boater ~50% — đều vượt trần close-up 47% của §3. Cùng mẫu lạm dụng MCU như 03–06.
- **C-31 tái xác nhận trên 02:** không video nào trong 5 video set `dof:` (02 cũng vậy).
- **Video 02 — các mục khác (không phát hiện thêm):** END_REAL 43,64s (nằm trong format ngắn 31–54s, KHÔNG phải C-37); CAPS 70 chunk, phủ liên tục 0–188; KICKS/WHIPS/FLASHES đều []; video 01_example không có lời (WORDS 0, END_REAL 5,0s — comp test câm), không so được tốc độ đọc.
- **Rà lại 03/04/06:** pass 7 đã kiểm tra caption chunk (sai — xem C-45), dof (0), SINGLE, thời lượng, hard cut — pass 10 không phát hiện thêm gì mới ở 3 video này ngoài C-45.

### 22.3. Quét tổng thể (a): pvm-production.md, pvm-style.md, W01–W09

- **Đọc kỹ từng dòng `.agents/rules/pvm-production.md` (8 bước + long-form) và `pvm-style.md`.** Phần lớn đã nằm trong C-1→C-43: PBR/GTAO/SOLIDIFY ở `pvm-style.md:5` = C-4/C-6/C-7; "cắt nhịp 2–4s/shot" = C-2; BGM "~-15/-20 dB" = C-12; cổng hard cut ở `pvm-production.md:10` = C-30 (trích dẫn đúng ở :10, pass 5 đã sửa). Điểm mới từ lần đọc kỹ này: C-47 (quy tắc câu 8–16 từ, bước 4) và C-44 (qua kiểm tra video 02). Không tìm thêm mâu thuẫn nội bộ nào khác trong hai file này.
- **Đọc `finn-x-blender-mcp.md` phần W01–W09** (dòng 2478–2785): W01 infographics show, W02 Kurzgesagt, W03 map explainer, W04 Minecraft, W06 Roblox 1-shot, W07 Roblox 2D what-if, W08 Roblox 3D, W09 stickman — tất cả là format khác, mâu thuẫn với luật Ricks **theo thiết kế**, không phải xung đột Ricks mới (vd W01 "hard cut on every sentence" + cấm burned-in subtitles; W02 grain 6% + caption pill ở 62%; W04/W06/W08 caption outline 12–13px + cắt 0,5–2,5s + 210 wpm; W09 CTA "COMMENT BELOW"/"FOLLOW FOR DAY 2" trong khi Ricks cấm CTA; W06/W08 caption tâm ở 64% vs Ricks chốt 70–71%). Ghi chú phạm vi: nếu trích W-workflows vào repo phải ghi nhãn format khác Ricks, không được trộn luật. W05 là workflow Ricks gốc (1080×1920, 30fps, 55–75s, 1 giọng, caption 1–2 từ, MeshToonMaterial ramp 4 bước 168/206/236/255, ink #2a2230 shell 3,5cm) — đã là nguồn của studio S/F01–F08, không mâu thuẫn mới thấy được (55–75s bao phủ vùng vàng 56–66s; caption 1–2 từ nằm trong lõi phân phối đã đo).

### 22.4. Vị trí đỉnh vận tốc (b): C-13 chốt [CHƯA XN] VĨNH VIỄN — đỉnh biến thiên thật theo move, không phải nhiễu estimator

- Dữ liệu: dump lại toàn bộ chuỗi vận tốc 4 video bằng đúng phương pháp pass 8 (LK+RANSAC, ngưỡng cut, loại ±0,3s quanh cut) — số move tái hiện chính xác: Railroads 17, Ancient Jar 25, Tree 25, Spike 22 = **89 move**. Script: `/tmp/pass10/vel_dump.py` → `vel_<id>.npz`; fit: `/tmp/pass10/vel_fit.py`.
- Estimator mới E1 (làm mượt moving-average rồi tìm đỉnh): MA9 median 49,2% IQR [35,64] std 20,2pp; MA15 median 51,5% IQR [38,59] std 18,1pp; MA21 median 49,5% IQR [41,66] std 23,4pp.
- Estimator mới E2 (fit ease tham số v(u) ∝ u^a(1−u)^b, grid a,b ∈ [0,5, 6], đỉnh = a/(a+b)): **median 50,0%, mean 49,5%, IQR [40,60], std 18,5pp**. Median theo từng video đều 50% (Railroads IQR [29,60], Ancient Jar [33,56], Tree [50,60], Spike [40,56]).
- Kiểm chứng tổng hợp (ground truth): sinh move có đỉnh biết trước 40% và 50%, cộng nhiễu lấy lại từ residual thật (sigma robust 4,27 %/s), chạy cùng estimator — TRUE 40% → E1 median 42,5% IQR [39,45], E2 median 37,5% IQR [33,40]; TRUE 50% → E1 median 50,0% IQR [48,53], E2 median 50,0% IQR [50,50]. **Hai estimator phân biệt 40% vs 50% sạch trên dữ liệu tổng hợp (IQR không chồng lấn). Estimator KHÔNG phải giới hạn.**
- Nhưng move thật fit mô hình ease kém hơn tổng hợp 1,7 lần (RMSE median 0,0057 vs 0,0034) — move thật không phải đường ease đơn sạch; chúng có cấu trúc thêm (nhiều pha, chỉnh giữa chừng). Độ rộng phân phối thật (IQR 20 điểm, std ~18pp) lớn gấp ~3 lần độ rộng do nhiễu đo (std ~5–7pp trên tổng hợp).
- **Kết luận: C-13 [CHƯA XN] VĨNH VIỄN — với lý do MẠNH HƠN dự kiến: không phải estimator quá nhiễu, mà đỉnh vận tốc của Ricks vốn không phải một hằng số — nó biến thiên thật theo từng move (IQR 40–60%). Không có "một vị trí đỉnh đúng" để tìm. Median gộp robust ~50% (3 estimator, 4 video đều cho ~50%), nên 40% nằm ở biên dưới (phân vị ~25%), không phải giá trị trung tâm — mặc định 40% trong repo là lựa chọn kỹ thuật chấp nhận được (nằm trong khoảng bình thường) nhưng không phải giá trị trung tâm; 50% được dữ liệu ủng hộ ngang bằng hoặc hơn ở vai trò giá trị trung tâm. Việc chọn 40% hay 50% làm mặc định vẫn là quyết định Phase 0 (Q1), không phải kết luận đo được.**

### 22.5. Tách stem Demucs (c): cài thất bại — [CHƯA XN] BGM/lời vẫn mở

- `pip install demucs` trong venv nghiên cứu kênh: `ERROR: Could not install packages due to an OSError: [Errno 28] No space left on device` — **/tmp là tmpfs chỉ 512MB**; pip build trong /tmp và wheel torch (~800MB+) không vừa. /home/hatch còn 143G trống; torch CHƯA có trong venv (không phải do Demucs nặng). Đã dùng 1 lần cài duy nhất theo giới hạn của nhiệm vụ — không thử lại. Ghi chú: thử lại với `TMPDIR=~/workspace` có thể được, nhưng cần phê duyệt riêng (ngoài giới hạn 1 lần cài của pass này).
- Không có số đo BGM/lời trực tiếp mới. Ước tính gián tiếp từ pass 9 (silencedetect) vẫn đứng: BGM ≈ −25dB, ~8dB dưới giọng. [CHƯA XN] tỉ lệ BGM/lời chính xác vẫn mở.

### 22.6. Phần dư ~+5% của công thức C-43 (d): bloom/grain/lens BỊ LOẠI — còn lại là hiệu ứng phía render chưa rõ cơ chế, [CHƯA XN] thu hẹp

- **Override có sẵn, không sửa code:** `Video.tsx:159` — `if (X('nograde'))... if (X('nolens')) fx.lens.cInf = 0; if (X('nonoise')) fx.noise.blendMode.opacity.value = 0; if (X('nobloom')) fx.bloom.intensity = 0;` và `X('noink')` gỡ InkPass (`Video.tsx:163`); `look.ts:11-13` định nghĩa `X(k)`/`XV(k, def)` đọc `getInputProps().exp`. Gọi qua `remotion still ... --props='{"exp":"nobloom"}'`.
- **Thí nghiệm loại trừ (render lại still 05 f270, từng cái một):** baseline 65,93% (356px, x106–461); `nobloom` → **65,93%** (356px, x106–461, area 59430); `nonoise` → **65,93%** (area 59466); `nolens` → **65,93%** (area 59463). Bbox giống hệt nhau; diện tích chỉ lệch <40px/59462 (nhiễu nội thất). **Bloom, grain và lens blur KHÔNG phải nguyên nhân phần dư — cả ba ứng viên hàng đầu của pass 9 đều bị loại bằng thực nghiệm có đối chứng.**
- **headK bị loại:** hung/sep không có headK (hk=1); solver ĐÃ tính headK (`camera.ts:42,50`: `rx = SK.RX * hk`, `wHalf = rx * ...`) và rig vẽ bằng `rx = SK.RX * hk` (`rig.tsx:464`) — nhất quán; chỉ kid mới có headK 1,1–1,12 và solver đã tính đúng cho chúng.
- **k đã xác minh đúng:** tính lại từ dữ liệu take (f270: take 'five' key 2, ts=7,898s, te=8,648s, t1=9,469s → u=0,701, e=smootherstep=0,785, ks=1,0 → **k=1,157** khớp pass 9; f450: **k=1,119** khớp). Probe ground-truth chạy trực tiếp code repo bằng tsx (`/tmp/pass10/cam_probe.ts`, gọi `camAt`/`charPts`/`computePose` thật): cheek span/2 = **0,6933** (f270) vs công thức 0,6942 (lệch 0,1pp); outline vẽ ra = **64,36%** (f270) / **62,27%** (f450) — **khớp chính xác công thức F**. Công thức là mô hình trung thực của solver + rig.
- **Tilt đã xác minh bị loại (đo trực tiếp, không suy luận):** probe cho ha = −4,01° (f270), −3,84° (f450) — tilt ~4° đã nằm trong phép chiếu trên và chỉ đóng góp <0,3pp. Kết luận pass 9 (tilt không giải thích được phần dư) được XÁC NHẬN bằng đo trực tiếp.
- **Còn lại:** trắng render (65,93%) vẫn rộng hơn outline chiếu ra (64,36%) **1,57pp**, tập trung ở phía phải (+13px so với outline chiếu, cạnh trái khớp). Cơ chế CHƯA xác định. [CHƯA XN] thu hẹp: không phải post-chain, không phải solver, không phải pose, không phải F/ink/k. Ứng viên còn lại chưa kiểm chứng: raster hoá texture (alphaTest/alphaToCoverage ở mép), đóng góp của mặt phẳng features/acc (kính), hoặc chênh lệch camera guess của solver vs camera render thật. Cần một pass sau với thí nghiệm nhắm trúng (vd render head texture thay bằng outline phẳng, hoặc chiếu mặt phẳng features).
- Hệ số hiệu chỉnh thực nghiệm ~×1,05 của C-43 vẫn đứng như một con số đo được (chưa giải thích được cơ chế).

### 22.7. Kiểm chứng độc lập số blob pass 9 (e): KHỚP CHÍNH XÁC 100%

- Đo lại bằng OpenCV `connectedComponentsWithStats` (connectivity=4) — implementation khác hẳn code BFS thuần Python của pass 9: **f270 thr>200: x106–461, w=356px = 65,93%, area 59462 — khớp chính xác; f450 thr>200: x109–452, w=344px = 63,70%, area 60886 — khớp chính xác; thr>230 f270: 331px = 61,30% — khớp pass 9.** Số blob pass 9 đã được xác minh độc lập.

### 22.8. Kết luận quy tắc dừng

- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. **Pass 10: 4 mới (C-44 → C-47).**
- **Quy tắc dừng KHÔNG đạt — bộ đếm RESET (pass 10 tìm 4 mới).** Cần **pass 11 = 0 VÀ pass 12 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Danh sách CHƯA chốt.
- Pass 11 nên tập trung: (a) kiểm tra các file/code chưa từng đọc kỹ còn lại (vd `check/*.ts`, `qa_*.py`, `gen_ricks_captions.py` đầy đủ, `code/src/engine/render/Video.tsx` toàn bộ, các video 03/04/06 ở mức frame); (b) thí nghiệm nhắm trúng cho phần dư C-43 (§22.6); (c) thử lại Demucs với TMPDIR=~/workspace nếu được phê duyệt; (d) rà lại C-44→C-47 sau khi Antigravity/user xử lý (repo HEAD vẫn 428067e, chưa sửa gì).

## 23. Pass 11 (12/12/2026): đọc kỹ check/*.ts + qa_*.py + Video.tsx + rules pvm-*.md; giải quyết phần dư C-43; rà lại C-44→C-47

- **Phạm vi đọc kỹ (a)+(d):** `check_framing.ts` (190 dòng), `gates.ts` (119), `check_story.ts` (500), `story_thresholds.ts` (38), `check_logic.ts` (45), `check_assets.ts` (93), `captions.ts` (109), `Video.tsx` (298, toàn bộ), `gen_ricks_captions.py` (125), `qa_motion.py` (213), `timeline.py` (52), `estimate_timeline.py` (51), `check_env_metrics.py` (66), `look_compare.py` (102), `visual_gate.py` (98), `test_story_gates.ts` (296), `beats_types.ts` (57), `pvm-content-safety.md`, `pvm-publishing.md`, `pvm-environment-quality.md`. Probe ground-truth chạy code repo thật bằng tsx (`/tmp/pass11/probe_outline.ts`, `probe_drift.ts`, `probe_living.ts`, `probe_s4.ts`; tsconfig `/tmp/pass10/tsconfig.json`, `NODE_PATH` tới `code/node_modules`).
- **Kết quả: 5 xung đột mới (C-48 → C-52)** + **GIẢI QUYẾT DỨT ĐIỂM phần dư C-43** + rà lại C-44→C-47 đều còn đứng + 2 quy tắc trên video Ricks thật đều PASS (không xung đột) + Demucs KHÔNG thử lại.

### 23.1. Xung đột MỚI (C-48 → C-52)

### C-48 — Title Test cấm kiểu "Khoa học đằng sau..." trong khi chính Ricks dùng tiêu đề đó (MEDIUM)
- **Vấn đề:** `pvm-publishing.md:3` — "Title Test: ... (cấm kiểu bài giảng *\"Khoa học đằng sau...\"*)". Luật này cấm hẳn mẫu tiêu đề "Khoa học đằng sau X" vì cho là kiểu bài giảng.
- **Bằng chứng:** `inventory.csv` — video Ricks `CJwgTrfrHL0` có tiêu đề đúng mẫu đó: **"The Science Behind Slot Machines"** (15/10/2026, 31s, animated_short). C-46 đã xác lập video này theo đúng công thức Ricks (hook cảnh cụ thể + "let's crack it open", không phải bài giảng sách giáo khoa) và đạt 172.579 view — không phải flop. Mẫu tiêu đề bị cấm chính là mẫu Ricks dùng thành công.
- **Đáp án chốt:** bỏ lệnh cấm tuyệt đối với mẫu "Khoa học đằng sau..."; chỉ cấm khi nội dung thật sự là bài giảng khô (không hook, không cảnh cụ thể, không cú lật) — phân biệt tiêu đề với cách kể, theo C-46.

### C-49 — env-quality đòi "DOF ~1/3 cảnh" — đúng lỗi C-20 đã giết, nay tái xuất ở file rules (MEDIUM)
- **Vấn đề:** `pvm-environment-quality.md:8` — "**`~20%` khung có vật tiền cảnh mờ sát ống kính**; **`~1/3` cảnh bật DOF thật** (`f/2.2` cận, `f/4.5` toàn)".
- **Bằng chứng:** đáp án chốt C-20 — DOF blur ống kính thật chỉ ~10–25% thời lượng, tập trung ở close-up/macro, có video ~0%; deep focus là mặc định (139/164 shot). "1/3 cảnh bật DOF" (≈33%) gấp ~2 lần số đo (~15% shot không deep-focus); "f/4.5 toàn" (bật DOF cả shot toàn) trái "chỉ close-up/macro"; "20% khung có vật tiền cảnh mờ" cũng trái deep-focus mặc định. Đây đúng là con số "~1/3 thời lượng" của mromidev mà C-20 đã kết luận là SAI nếu hiểu DOF = blur ống kính — nay nó quay lại trong file rules mà người làm video tuân theo.
- **Đáp án chốt:** sửa dòng 8 theo C-20 — DOF thật chỉ close-up/macro (~10–25% thời lượng, có video 0%); mặc định tách lớp bằng haze + foreground prop nét, không bật DOF toàn video; bỏ "f/4.5 toàn" và "20% khung tiền cảnh mờ".

### C-50 — ASS caption có pop-in scale 94→100%/70ms mỗi chunk, ngược đáp án "hard swap" + ngược đường in-engine (LOW)
- **Vấn đề:** `gen_ricks_captions.py:107-108` — comment "Subtle pop-in scale animation (96% -> 100% over 70ms) matching Ricks Clips punch!" và code `fx = r'{\fscx94\fscy94\t(0,70,\fscx100\fscy100)}' + styled`, áp cho **mọi** Dialogue event (vòng lặp chia chunk ở `:100-106`, một event mỗi micro-phrase).
- **Bằng chứng:** đáp án chốt (đo trên frame Ricks) — caption đổi từ tức thì (hard swap, không fade, không animation). Đường caption in-engine (`Video.tsx`, caption render theo từ) là hard swap — hai đường caption trong cùng repo không khớp nhau. (Ngoài ra comment ghi 96% nhưng code ghi 94% — comment sai code.)
- **Đáp án chốt:** bỏ `fx` pop-in khỏi ASS (caption đổi từ tức thì như đường in-engine); nếu giữ animation vì lý do khác thì phải ghi rõ đó là lựa chọn sáng tạo, không phải "matching Ricks".

### C-51 — estimate_timeline.py mặc định 6,1 âm tiết/giây, nhanh hơn giọng Việt đã chốt ~20% (LOW)
- **Vấn đề:** `src/engine/tools/estimate_timeline.py:18` — `SPS = float(sys.argv[3]) if len(sys.argv) > 3 else 6.1`. Hàm `syl()` đếm nhóm nguyên âm kiểu tiếng Anh (aeiouy + quy tắc silent-e); không có tham số ngôn ngữ, không ghi chú 6,1 là cho tiếng nào.
- **Bằng chứng:** đáp án chốt — giọng Việt chuẩn Bắc **~4,9 âm tiết/giây** (đơn vị chốt, không quy đổi từ/giây Anh). Mặc định 6,1 nhanh hơn 4,9 khoảng 24% → timeline ước lượng cho kịch bản Việt sẽ ngắn hơn giọng thật ~20% (vd video 05 đã ngắn 24,45s — C-37 — ước lượng còn ngắn hơn nữa). Đây là tool placeholder (trước khi có voice, thay bằng `timeline.py` khi có voice thật) nên ảnh hưởng thấp, nhưng con số mặc định sai với đáp án chốt.
- **Đáp án chốt:** đổi mặc định thành 4,9 cho kịch bản Việt (hoặc thêm tham số ngôn ngữ: `vi` = 4,9, `en` = 6,1) và ghi chú nguồn số.

### C-52 — S4 yêu cầu ≥3 bối cảnh cho Short, trong khi Ricks có video 1 set và Stage không có trường location (HIGH)
- **Vấn đề:** `story_thresholds.ts:23,33` — `minLocationsShort: 3`; `check_story.ts:486` — `minLocs = format === 'short' ? cfg.minLocationsShort : ...`; `S4_REPEAT` nằm trong danh sách HARD gate (`gates.ts:26-29`).
- **Bằng chứng 1 (luật trái đáp án chốt):** đáp án chốt — video Ricks dùng **1 set chính + 1–2 set phụ** (cho phép 2 bối cảnh); CJ và PL là video **1 set** thành công. Luật ≥3 bối cảnh sẽ FAIL một video 1-set kiểu Ricks đúng chuẩn.
- **Bằng chứng 2 (gate đo sai — thực nghiệm có đối chứng):** `gates.ts:88` lấy location từ `st.location`, nhưng `stage()` của cả 4 video Việt (03/04/05/06) **không có trường `location`** trong kiểu `Stage` (05 `stage.ts:9-18` — chỉ có people/carts/extra/cars/meters/things/clock/nStoryCars; grep `location` trong 4 file `stage.ts` = 0 kết quả) → `resolveFrameLocation(undefined)` = `'unknown'` (`check_story.ts:36-38`) cho mọi frame. Probe chạy `checkStory` thật trên video 05 (245 frame mẫu, `OLD_TOTAL` 734): **distinct locations = ["unknown"]**, checkStory trả 2 lỗi S4_REPEAT — "Chỉ có 1 bối cảnh khác nhau (yêu cầu tối thiểu 3 cho định dạng short)" và "Tổ hợp bố cục 'unknown|hung,sep|MS' lặp chiếm 64% thời lượng (tối đa 25%)". (Tỉ lệ 64% có phóng đại do probe đặt shotSize 'MS' cố định; lỗi "1 bối cảnh" là thật, không phụ thuộc probe.)
- **Đáp án chốt:** hạ `minLocationsShort` về 1 (1 set là hợp lệ theo Ricks; 2–3 set là tốt, không phải bắt buộc); đồng thời bổ sung trường `location` vào `Stage` của từng video (hoặc lấy location từ set/staging thật) để gate đo bối cảnh thật thay vì 'unknown'. Tới lúc đó S4 về số bối cảnh không có ý nghĩa đo được.

### 23.2. Phần dư ~+5% của C-43: GIẢI QUYẾT DỨT ĐIỂM — cơ chế là cameraLivingOffset mà solver không tính tới

- **Phát hiện:** `Video.tsx:36-43` (`Rig`) — sau `applyCam(persp, c)` còn cộng thêm `cameraLivingOffset(f)`: `persp.position.x += off.dx; persp.position.y += off.dy; persp.rotation.z += off.rollRad; persp.fov *= off.fovScale`. Probe pass 9/10 chỉ dùng `camAt` (không có living offset) nên chiếu sai so với render thật. `motion_helpers.ts:44-54` — `dx = sin(t*1.15)*0.015 + cos(t*2.3)*0.005`, `dy = sin(t*0.85+1.2)*0.011`, `rollRad = sin(t*0.65+0.4)*0.0085`, `fovScale = max(0.965, 1 - localF*0.00022)` (localF = f, vì Rig gọi không truyền shotStartF).
- **Thí nghiệm quyết định (probe `/tmp/pass11/probe_living.ts` — chiếu cùng outline với và không có living offset, so với blob trắng đã đo):**
  - f270 (rt=9,0): living offset `dx=-0,0134m, dy=+0,0060m, roll=-0,016°, fovScale=0,9650` (camAt fov=40,00). Outline KHÔNG offset: x[100,2, 447,8], w=347,5px (64,36%). Outline CÓ offset: **x[103,0, 463,8], w=360,8px (66,82%)**. Trắng đo được: x[106, 461], w=356px (65,93%). → Trắng nằm trong outline-có-offset đúng **3,0px (trái) / 2,8px (phải)**.
  - f450 (rt=15,0): living offset `dx=-0,0200m, dy=+0,0108m, roll=-0,323°, fovScale=0,9650`. Outline KHÔNG offset: x[100,9, 437,2], w=336,3px (62,27%). Outline CÓ offset: **x[106,6, 455,1], w=348,4px (64,52%)**. Trắng đo được: x[109, 452], w=344px (63,70%). → Trắng nằm trong outline-có-offset đúng **2,4px (trái) / 3,1px (phải)**.
  - Phần còn lại 2–3px mỗi phía chính là **viền mực ăn vào mặt trắng** theo đúng mô hình `inkRibbon` (`charparts.ts:219-240`): phía trái (shadow, f≈1,23, w≈0,0179m) ăn ~4,4px; phía phải (lit, f≈0,77, w≈0,0112m) ăn ~2,8px. Kiểm chứng độc lập theo chiều dọc: f270 outline-có-offset đáy y=446,0 vs trắng đáy 440 → trắng thụt 6px ở cằm; mô hình ink ở đáy (shadow, f≈1,52, w≈0,0222m, ăn 0,36w≈5,5px) dự đoán ~5,5px. **Khớp.**
- **Phân rã phần dư:** ~+3,6% từ fovScale 0,965 (zoom-in — thành phần chính) + dx âm (camera dịch trái → ảnh dịch phải, bất đối xứng: mép phải +16,0px, mép trái +2,8px ở f270) + ink ribbon ăn ~1% ngược lại. Hệ số hiệu chỉnh thực nghiệm ~×1,05 của pass 9/10 nay đã có cơ chế: 1,036 (zoom) × dịch chuyển ≈ 1,05.
- **Các ứng viên còn lại đều bị loại bằng đo trực tiếp:** (1) mặt phẳng features/acc (kính) — f270 `turn=0` nhưng f450 `turn=0,55` mà độ dịch trắng gần như nhau (~+12px vs ~+13px) → không scale theo turn, không phải features; (2) lệch frame — probe drift rt 8,8–9,2: headC x tối đa 275,4, không rt nào cho 283,5 (tâm blob); (3) headK — hung không có headK (hk=1), solver và rig nhất quán; (4) cheek span — cheekR 460,7 ≈ mép phải blob 461 chỉ là trùng hợp (cheek tính theo `wHalf = rx*max(1,08, ...)` rộng hơn outline vẽ, không phải outline).
- **Hệ quả thật cho repo (không chỉ là sai số đo):** solver (`camera.ts`) căn khung bằng `camAt` thuần, nhưng render cộng thêm living offset → khung hình render ra **chật hơn ~3,6% và lệch** so với ý đồ solver. Docstring `motion_helpers.ts:42` nói "Safe amplitude (<= 1.6 cm sway, <= 0.55 deg roll, <= 2% FOV creep) preserves all framing gates" là **SAI 2/3**: dx cực đại 0,020m = **2,0cm** (>1,6cm); fovScale chạm sàn 0,965 từ localF≈159 frame (~5,3s) → creep **3,5%** (>2%) trong phần lớn mọi shot; chỉ roll đúng (tối đa 0,487° ≤0,55°). (Không ghi thành C mới: đây là lời giải cho [CHƯA XN] của C-43, không phải mâu thuẫn mới với đáp án Ricks; độ lệch 3,6% nằm trong dung sai SIZE 0,72×–1,5× của `check_framing.ts` nên không làm fail gate nào — nhưng Antigravity nên cho solver biết living offset hoặc trừ nó khỏi khung hình.)
- **Trạng thái C-43:** phần dư [CHƯA XN] **ĐÃ GIẢI QUYẾT** — công thức F + living offset + ink ribbon khớp trắng render trong ~3px ở cả 4 phía, cả 2 frame. Hệ số ×1,05 không còn là con số bí ẩn.

### 23.3. Rà lại độc lập C-44 → C-47: cả bốn còn đứng

- **C-44 ✓ đứng.** Đếm lại bằng script từ `02/timeline.ts`: **189 từ, END_REAL 43,64s → 4,33 từ/giây** — khớp pass 10. Vượt F02 (3,3–3,8) và vượt video Ricks nhanh nhất đã đo (_sUAX 4,01, xem dưới).
- **C-45 ✓ đứng.** Đếm lại CAPS chunk trong 03–06 bằng script (khoảng [a,b] bao gồm cả hai đầu): 02 {1 từ:7, 2:7, 3:56} (70 chunk); 03 {1:9, 2:5, 3:9, 4:41} (64); 04 {1:7, 2:4, 3:6, 4:44} (61); 05 {1:3, 2:7, 3:5, 4:24} (39); 06 {1:6, 2:7, 3:2, 4:34} (49). Chunk 3–4 từ là đa số ở cả 5 video, ngược phân phối Ricks (1 từ 65–75%). CAPS phủ liên tục không gap ở cả 5 video. Ghi chú làm tròn: tốc độ đọc tính lại là 03: **4,75** (pass 7 ghi 4,76), 04: **4,58** (ghi 4,60), 05: **5,23** (ghi 5,27), 06: **4,96** (ghi 4,98) từ/giây — lệch 0,01–0,04, không đổi kết luận.
- **C-46 ✓ đứng (transcribe lại độc lập).** faster-whisper base (`pass6/fw-base/`, venv `ricks-channel-study/venv`, `word_timestamps=True`), script `/tmp/pass11/transcribe2.py`, output `/tmp/pass11/transcript_{CJwgTrfrHL0,_sUAXTvJquk}.json`: CJ **112 từ**, span (từ đầu→từ cuối) 30,72s → **3,65 từ/giây** (pass 10: 3,62 theo độ dài video 31s — khớp); _sUAX **137 từ**, span 34,18s → **4,01 từ/giây** (pass 10: 3,98 — khớp). Nội dung khớp trích dẫn pass 10 từng ý (CJ: jackpot/buddy/"it's just warming up"/"let's crack it open"; _sUAX: painkillers/house/smoke alarms/"kicks the front door in"). Lưu ý phương pháp: mẫu số đúng là **span** (từ đầu→từ cuối), không phải tổng độ dài segment — tổng segment cho 4,05/4,27 vì loại khoảng lặng giữa segment (Whisper tách segment, không có gap >0,5s nào giữa các từ nhưng các khoảng nhỏ cộng lại ~3s). Ghi chú thêm: _sUAX 4,01 **vượt nhẹ trần Beerwerd 3,3–3,9** — khoảng Ricks tự thân mở rộng tới ~4,0 (n=4 đã đo: 3,32; 3,63; 3,65; 4,01); C-44 vẫn đứng vì 02 ở 4,33 vẫn trên video Ricks nhanh nhất đã đo.
- **C-47 ✓ đứng (và mạnh thêm).** Độ dài câu từ transcript mới: CJ 10 câu [15,14,11,6,13,5,12,7,9,20], trong 8–16: **6/10**, median 12, khoảng 5–20; _sUAX 10 câu [8,9,7,20,14,19,17,5,18,20], trong 8–16: **3/10**, median 17, khoảng 5–20. Gộp 5 video: **47/86 câu = 55%** trong 8–16 (pass 10: 58% trên 3 video). Quy tắc "câu 8–16 từ" vẫn quá hẹp; _sUAX có median 17 (trên trần 16) và ba câu 20 từ.

### 23.4. (a)+(d) Đã đọc kỹ — KHÔNG xung đột (ghi nhận để khỏi rà lại)

- **`check_env_metrics.py` trên frame Ricks thật — PASS, không xung đột.** Trích 12 frame từ 4 video Ricks (CJ, PL, WbRd, 7xS; frame 60/300/900, 540×960), chạy `check_env_metrics.py`: **12/12 PASS**, largest flat patch 0,0–13,9% (giới hạn ≤15%), non-sky flat 7,9–45,4%. Gần giới hạn nhất là WbRd f60 (13,9%) — luật "không mảng trống >15%" đứng được trên frame Ricks thật (mảng phẳng của Ricks bị nét vẽ cắt nhỏ, không thành mảng liền >15%).
- **`qa_motion.py` trên video Ricks thật CJ — PASS, không xung đột.** `qa_motion.py CJwgTrfrHL0.mp4`: **PASS 6/6** (anything_moving 99,68% ≥95; local_moving 97,09% ≥91; dead_frames 0,32% ≤4,5; longest_dead 0,03s ≤0,7; avg_moving_area 30,36% ≥30; **comp_change_every_s 2,38 ≤4,5**). Lo ngại "long take 6–15s làm fail cổng comp_change" bị loại — bố cục đổi qua camera move trong shot, không chỉ qua cắt cảnh. (Ghi chú biên: env-quality:9 ghi "đổi bố cục mỗi ≤2,2s" trong khi CJ đo 2,38s — lệch 0,18s trên 1 video, trong nhiễu đo, không ghi thành xung đột.)
- **`pvm-environment-quality.md:9` "tối đa ≤ 2 hard cuts/video" — KHÔNG mới.** Đây là lần xuất hiện thứ ba của cùng cổng Oct-only đã ghi ở C-17/C-30 (sau `pvm-production.md:10` và `qa_motion.py`) — cùng một mâu thuẫn, không phải xung đột mới. Tương tự `check_framing.ts` có bản sao bảng SINGLE_HW `{ECU: 1.0, CU: 0.8, MCU: 0.6, MS: 0.46}` giống hệt `camera.ts` (cùng sai số C-29 ở file thứ hai — ghi nhận, không đếm mới).
- **`pvm-content-safety.md` — không xung đột.** 10 ngách nội dung + ranh giới chính trị/lịch sử VN là quy tắc biên tập riêng của kênh user; ngách (9) "Sự thật kỳ lạ & kiến thức/phát minh" cho phép video kiến thức — ủng hộ hướng C-46.
- **`look_compare.py` / `visual_gate.py` — không xung đột trực tiếp.** Targets look_compare (luma median ~0,57; shadow RGB ~(35,19,20); pure black ~0%; sat 0,35–0,55; hue families ≥4; ink edges 4–14%) khớp đáp án chốt; visual_gate render `REMOTION_LOOK=full` (Full chỉ lệch rim ~2–3 L* nên không phải xung đột).
- **`test_story_gates.ts` củng cố C-45:** test "GOOD" dùng BASE_CAPS [[0,3],[4,7],[8,10]] (chunk 4 từ) — cùng mẫu chunk 3–4 từ đã ghi ở C-45.
- **`check_logic.ts` có `&& false` làm điều kiện loại trừ `bldg` thành dead code** — bug nội bộ checker, không phải xung đột Ricks (ghi nhận cho Antigravity).
- **Halo sau lưng nhân vật — ỨNG VIÊN CHƯA XÁC MINH, không ghi thành C.** `Video.tsx:122` (mesh halo scale [1,7, 2,3]m sau lưng mọi nhân vật, renderOrder −1) + `look.ts:129` (LOOK_HALO opacity 0,16 day / 0,22 golden, màu `#e6f0ff`/`#ffd7a8`) + `Video.tsx:113` (opacity +0,1k theo mood). Không có số đo Ricks nào ủng hộ glow quanh nhân vật (tách lớp bằng haze + blob shadow, xem C-20/C-23). Nhưng hiệu ứng **không đo được từ 1 still** (nền sau nhân vật có cấu trúc mạnh — kệ/TV/tường — lấn át brightening ~5–10% của halo; profile luminance ngang/dọc không cho gradient sạch). Cần render A/B (tắt halo) mới kết luận được — để pass 12.

### 23.5. (e) Demucs — KHÔNG thử lại; tỉ lệ BGM/lời vẫn [CHƯA XN]

- Theo đúng giới hạn nhiệm vụ: không thử lại Demucs (cần phê duyệt riêng của user). Tỉ lệ BGM/lời chính xác **vẫn [CHƯA XN]**; ước tính gián tiếp pass 9 (BGM ≈ −25dB, ~8dB dưới giọng) vẫn đứng.

### 23.6. Kết luận quy tắc dừng

- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). **Pass 11: 5 mới (C-48 → C-52).**
- **Quy tắc dừng KHÔNG đạt — bộ đếm RESET (pass 11 tìm 5 mới).** Cần **pass 12 = 0 VÀ pass 13 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Danh sách CHƯA chốt.
- Pass 12 nên tập trung: (a) thí nghiệm A/B halo (render still tắt halo so với baseline — cần cơ chế override, hiện chưa có knob env cho halo); (b) rà lại C-48→C-52 sau khi Antigravity/user xử lý (repo HEAD vẫn 428067e, chưa sửa gì); (c) thử lại Demucs với TMPDIR=~/workspace nếu được phê duyệt; (d) kiểm chứng S4 sau khi Stage có trường location (đo lại số bối cảnh thật của 03–06).

---

## 24. Pass 12 (12/12/2026): thí nghiệm halo + rà lại C-48→C-52 + kiểm chứng cách giải C-43 + đọc nốt tools/look/premium/faceLight

- **Phạm vi đọc kỹ (d):** `look/look.ts` (toàn bộ), `look/premium.ts` (toàn bộ, patchToon + AOPass + ColourEffect), `chars/faceLight.ts` (Lite), `chars_full/faceLight.ts` (Full), `render/Video.tsx` (đã đọc pass 11, đọc lại phần FX/Post/halo), `engine/tools/sbs.py`, `sheet.py`, `stills.mjs`, `engine/fx/StoryHUD.tsx`, `engine/check/check_framing.ts` (dòng SIZE), `engine/camera/camera.ts` (toàn bộ, cho (c)).
- **Kết quả: 1 xung đột mới (C-53: halo sau lưng nhân vật)** + **rà lại C-48→C-52 đều còn đứng** (chạy lại probe `checkStory` thật trên video 05, kết quả khớp pass 11) + **kiểm chứng cách giải phần dư C-43 của pass 11 bằng đại số độc lập — ĐÚNG** (dx/dy/roll/fovScale tính lại khớp từng số; docstring `motion_helpers.ts:42` sai 2/3 nhưng kết luận "giữ được framing gates" vẫn đúng nhờ dung sai SIZE 0,72×–1,5×) + **đo thêm cằm mặt Ricks (chin falloff 0–14%) — Full tier sai cằm ~17 L*, ghi chú sửa đánh giá Full (không đếm thành C mới, xem §24.5)** + Demucs KHÔNG thử lại.

### 24.1. Xung đột MỚI (C-53)

### C-53 — Halo phát sáng sau lưng mọi nhân vật, luôn bật, không có trong Ricks (MEDIUM)
- **Vấn đề:** repo vẽ một mặt phẳng phát sáng (additive radial glow) sau lưng **mọi** nhân vật trong **mọi** shot, không có công tắc tắt; Ricks không có hiệu ứng này — nền cạnh nhân vật phẳng, tách lớp bằng haze + foreground prop + blob shadow (C-20/C-23).
- **Bằng chứng 1 [CODE] — halo luôn bật, không knob:** `Video.tsx:113` — `mats.halo.opacity = H.opacity + 0.1 * k`; `Video.tsx:122` — mesh halo `scale=[1.7, 2.3, 1]` đặt 0,12m sau lưng từng người (`position=[p.p[0] - sin(ry)*0.12, 0.95, p.p[2] - cos(ry)*0.12]`, `renderOrder={-1}`), material additive (`addMat('#ffffff', 0.2, glowTex)`, texture radial gradient tâm 1,0 → 0,45 ở bán kính 0,35 → 0 ở rìa). `look.ts:129,211,226` — `LOOK_HALO`: day `{color '#e6f0ff', opacity 0.16}`, golden `{'#ffd7a8', 0.22}`, workshop `{'#ffe2b8', 0.16}`, indoor = day, night `{'#88a8ff', 0.24}`. Grep toàn `engine/`: **không có `X('nohalo')`** — không render A/B tắt halo được qua `--props` như pass 10 đã làm với bloom/grain/lens (không sửa code thì không tắt được).
- **Bằng chứng 2 [ĐO] — nền Ricks phẳng cạnh nhân vật, không có glow:** 
  - **Ancient Jar (đêm, nền bình trơn — phép đo sạch nhất):** frame `/tmp/aj_f34.jpg` (hoàng đế, mặt x15–155/y310–470): dải ngang y=340–460 ngay phải đầu — luma **80,9 → 79,7 → 79,1 → 77,5** (x165→225), **phẳng trong ±3 điểm trên 60px**; B-R **72–81 phẳng**. Halo kiểu repo (đêm opacity 0,24, màu `#88a8ff`) sẽ cộng ~+25–35 điểm luma + B-R tăng ~+20 ngay sát đầu, giảm dần ra xa — **không thấy**. Dải dọc x=180–220, y=300–500 cũng phẳng ~75–83.
  - **Railroads f0047 (2-shot, dải trời y=20–50):** luma 56,0 (trái) → **96,9 (x120–150, GIỮA hai đầu)** → 64,5 (x240–270, trên đầu boss) → 70,5 (phải). Đỉnh sáng nằm **giữa** hai đầu (trời hoàng hôn vẽ sẵn), có **hõm** trên đầu boss — ngược hẳn mẫu halo (phải có 2 dome trên mỗi đầu, hõm ở giữa). 
  - Grep `halo|glow|aura` trong `deep_A/B/C.md` + `FULL_STUDY.md`: **0 kết quả** — không nghiên cứu sâu nào ghi nhận glow quanh nhân vật.
- **Bằng chứng 3 [ĐO] — still repo f270 cho thấy dome nền, nhưng dome đó KHÔNG phải (chỉ) halo:** dải pegboard y=15–50: luma 92,5 (trái) → **151,8 (tâm, x270–300)** → 106,6 (phải); dải gỗ y=620–700: 13,2 (trái) → **36,4 (sát thân)** → 13,8 (phải). Nhưng tính vignette theo đúng công thức `ink.ts:481-486` (`c *= 1 - 0.32*smoothstep(0.42, 1.0, r)`, `LOOK_GRADE.day vig [0.32, 0.42]`): ở dải pegboard vignette chỉ giải thích tỉ lệ tâm/rìa **1,27**, đo được **1,42–1,64**; ở dải gỗ vignette giải thích **1,19**, đo được **2,76**. Phần dư là **ánh sáng ấm của set** (B-R ấm nhất ở tâm: pegboard −186, gỗ −15/−19 sát thân so với +6 ở rìa — dấu màu NGƯỢC với halo xanh `#e6f0ff`). Kết luận: dome nền trong still repo chủ yếu là set + vignette, halo chỉ đóng góp vi phân ~2 điểm (dải trên) đến ~7 điểm (dải thân) — **không tách được halo khỏi still đơn**, nhưng halo CHẮC CHẮN đang render (code) và cộng ~+15–30 điểm tuyệt đối quanh nhân vật trước post. Đây là hiệu ứng bịa thêm, không phải lựa chọn sáng tạo đã đo.
- **Đáp án chốt:** bỏ halo khỏi `FX` (hoặc đặt `LOOK_HALO.*.opacity = 0` mặc định); tách lớp nhân vật bằng haze + foreground prop + blob shadow như đáp án chốt C-20/C-23. Nếu giữ glow vì lý do khác thì phải ghi rõ đó là lựa chọn sáng tạo, không phải "matching Ricks".
- **Ghi chú mức độ:** tác động mắt thấy khiêm tốn ở cảnh ngày (bị ánh sáng set lấn át, dấu màu ngược) và rõ nhất ở cảnh đêm (opacity 0,24 trên nền tối) — nên xếp MEDIUM, không phải HIGH.

### 24.2. (b) Rà lại độc lập C-48 → C-52: cả năm còn đứng

- **C-48 ✓ đứng.** `pvm-publishing.md:3` — Title Test cấm kiểu *"Khoa học đằng sau..."*; `inventory.csv` — Ricks `CJwgTrfrHL0` có tiêu đề đúng mẫu đó: **"The Science Behind Slot Machines"** (15/10/2026, 31s, 172.579 view). C-46 đã xác lập video này đúng công thức Ricks.
- **C-49 ✓ đứng.** `pvm-environment-quality.md:8` — "**`~20%` khung có vật tiền cảnh mờ**; **`~1/3` cảnh bật DOF thật** (`f/2.2` cận, `f/4.5` toàn)" — đúng con số C-20 đã kết luận sai (DOF thật chỉ 10–25%, close-up/macro, deep focus mặc định).
- **C-50 ✓ đứng.** `gen_ricks_captions.py:107-108` — comment "96% -> 100% over 70ms" nhưng code `{\fscx94\fscy94\t(0,70,\fscx100\fscy100)}` (94%, không phải 96%), áp cho **mọi** chunk ASS — ngược đáp án "hard swap" + ngược đường in-engine. (Header file còn ghi `MarginV=420` + `Outline=9` mặc định — đã là C-33/C-32, không đếm lại.)
- **C-51 ✓ đứng.** `estimate_timeline.py:18` — `SPS = ... else 6.1`; hàm `syl()` đếm nhóm nguyên âm kiểu tiếng Anh (aeiouy + silent-e), không tham số ngôn ngữ — nhanh hơn giọng Việt chốt ~4,9 âm tiết/giây ~24%.
- **C-52 ✓ đứng — chạy lại probe `checkStory` thật (độc lập, khớp 100% pass 11).** Script `/tmp/pass11/probe_s4.ts` chạy lại bằng `tsx` trong `code/node_modules/.bin`: video 05 `TOTAL=734, sampled=245, distinct locations=["unknown"]`, `stage().location === undefined`; `checkStory` trả 8 issues, trong đó **2× S4_REPEAT** — *"Chỉ có 1 bối cảnh khác nhau (yêu cầu tối thiểu 3 cho định dạng short)"* và *"Tổ hợp bố cục 'unknown|hung,sep|MS' lặp chiếm 64% thời lượng (tối đa 25%)"*. Cơ chế đã đọc lại: `gates.ts:88` lấy `resolveFrameLocation(st.location)`; `check_story.ts:36-38` trả `'unknown'` khi thiếu; `story_thresholds.ts:23` `minLocationsShort: 3`.
  - **Mở rộng phạm vi (không phải xung đột mới):** grep `location` trong `stage.ts` của 02/03/04/05/06 = **0 kết quả** — C-52 bao phủ cả 5 video sản xuất, không riêng 4 video Việt (pass 11 ghi "cả 4 video Việt"). Ngược lại, `location` **CÓ** trong `_template_long/stage.ts` (`'avenue'/'map_room'/'warehouse'/'station_yard'`), `_template_short/stage.ts` (`'street'/'office'`) và các video `v2_*` — template đã đúng, chỉ video sản xuất 02–06 thiếu trường. `05/stage.ts:9-18` — kiểu `Stage` chỉ có people/carts/extra/cars/meters/things/clock/nStoryCars.
  - Các issue khác trong probe (`S6_CAPTION`, `S8_NO_BEAT`, `S3_STATIC`) là **artefact của probe** (đặt `shotSize='MS'` cố định cho mọi frame, `beatsFile: null`, `cam: null`) — không đếm thành xung đột mới. (Tỉ lệ 64% đã được pass 11 ghi chú là phóng đại do `shotSize` cố định; lỗi "1 bối cảnh" là thật, không phụ thuộc probe.)

### 24.3. (c) Kiểm chứng cách giải phần dư C-43 của pass 11 — ĐÚNG (đại số độc lập)

- **Solver thật sự bỏ qua living offset [CODE]:** `camera.ts` — `camAt()` chỉ dùng `solvedAt()` (solver), `applyCam()` chỉ áp `Cam`; không chỗ nào trong `camera.ts` nhắc `cameraLivingOffset`. `Video.tsx:36-43` (`Rig`) — `applyCam(persp, c)` xong mới cộng thêm `off = cameraLivingOffset(f)`: `position.x += off.dx`, `position.y += off.dy`, `rotation.z += off.rollRad`, `fov *= off.fovScale`. Probe pass 9/10 chỉ dùng `camAt` nên chiếu sai so với render thật — đúng như pass 11 kết luận.
- **Số living offset tính lại bằng tay, khớp từng số pass 11:** f270 (t=9,0s): `dx = sin(10,35)·0,015 + cos(20,7)·0,005 = −0,0133` (pass 11: −0,0134); `dy = sin(8,85)·0,011 = +0,0060` (khớp); `rollRad = sin(6,25)·0,0085 = −0,016°` (khớp); `fovScale = max(0,965, 1−270·0,00022) = 0,9650` (khớp — đã chạm sàn).
- **Docstring `motion_helpers.ts:42` sai 2/3 — đã xác minh bằng đại số, KHÔNG thành xung đột mới:** "Safe amplitude (<= 1.6 cm sway, <= 0.55 deg roll, <= 2% FOV creep)". Thực tế: `dx` cực đại = 0,015+0,005 = **0,020m = 2,0cm > 1,6cm** ✗; `rollRad` cực đại = 0,0085 rad = **0,487° ≤ 0,55°** ✓; `fovScale` sàn 0,965 → creep **3,5% > 2%** ✗. Thêm chi tiết: `Rig` gọi `cameraLivingOffset(f)` không truyền `shotStartF` nên `localF = f` (frame tuyệt đối) — `fovScale` chạm sàn 0,965 từ frame ~159 (~5,3s) và ở đó suốt phần còn lại của video. Nhưng kết luận "preserves all framing gates" vẫn ĐÚNG về hiệu lực: `check_framing.ts:80-81` cổng SIZE chỉ fail khi đầu < 0,72× hoặc > 1,5× target — lệch 3,6% nằm sâu trong dung sai. Đây là lỗi docstring, không phải mâu thuẫn mới với đáp án Ricks (đồng ý với cách xử lý của pass 11).
- **Trạng thái C-43:** phần dư **ĐÃ GIẢI QUYẾT** (pass 11) và **đã kiểm chứng độc lập** (pass 12) — công thức F + living offset + ink ribbon khớp trắng render trong ~3px ở cả 4 phía, cả 2 frame.

### 24.4. (d) Đọc nốt code — KHÔNG xung đột mới (ghi nhận để khỏi rà lại)

- **`sbs.py` / `sheet.py` / `stills.mjs` — không xung đột.** Toàn công cụ QA/render, không chứa claim về Ricks. (`sheet.py`: ngưỡng CUT change >18 và >3× trung vị lân cận, POP, FREEZE >1s — là detector, không phải luật.)
- **`look.ts` — không xung đột mới ngoài C-53.** `LOOK_BLOOM` 0,92 (C-40), `LOOK_NOISE` 0,035 (C-41), `LOOK_DOF.cInfScale` 0,47 (C-31), `LOOK_GRADE.day` ky midtone 0,5 = identity (C-42), `LOOK_CHAR_TINT` day `#fffdf9` (mặt trắng — khớp pass 8), `LOOK_BLACK` (10,9,20)/255. `X('pbr')` trong `lookToon` chỉ là cờ thí nghiệm (mặc định toon; PBR mặc định đã là C-4, không đếm lại).
- **`premium.ts` — không xung đột mới, nhưng 3 mục CHƯA ĐỦ BẰNG CHỨNG để kết luận (để pass 13):**
  - **Light pool (`LOOK_PREM.pool`, gain 0,08, radius 0,45 screen heights; `Video.tsx` set mỗi frame; `premium.ts` COMP_FRAG `col *= (1−pool.y)+(pool.x+pool.y)·e`):** sáng +8% quanh vị trí subject trên màn hình, luôn bật. Chưa đo đối chiếu được: dải bình AJ phẳng ±3 điểm trong khi pool dự đoán +~6 điểm ở 60–120px từ đầu — chênh lệch nằm trong nhiễu đo, **không đủ phân biệt** → [CHƯA XN], không đếm thành C. (Cùng họ với C-53 nhưng bằng chứng yếu hơn hẳn.)
  - **Macro albedo variation (`LOOK_PREM.macro` 0,1; `macroGround` 1,6) + ground darkening (0,2, fade 0,7m) + sun cookie (0,3):** phá "mảng màu phẳng" theo nguyên tắc, nhưng Ricks vẽ tay cũng có biến thiên vẽ — chưa có số đo biến thiên mặt phẳng của tường Ricks vs tường repo để so → [CHƯA XN], cần đo flat-field ở pass 13.
  - **Gloss specular/fresnel (`patchToon`, `premGloss`):** chết — grep `lookToon(..., N)` với N>0 và `gloss:` = 0 kết quả, không material nào dùng gloss > 0.
- **`chars/faceLight.ts` (Lite) — đúng mặc định.** `setFaceLight` là no-op; `sunOffset` khớp `chars_full`.
- **`chars_full/faceLight.ts` (Full) — đo thêm cằm, Full sai cằm nhiều hơn pass 8 kết luận (xem §24.5).**
- **`Video.tsx` — các mục khác không xung đột:** watermark `PVM · @pvm219` là chống reup theo quy tắc kênh (không phải claim Ricks); `StoryHUD` (Survival Clock / History Year Stamp / Mystery Dossier / Life Clock, góc trên-phải) cùng họ với phone UI / dashcam overlay của Ricks — và **không video 02–06 nào set `HUD`** (grep `HUD` trong `set.tsx` 02/05 = 0) nên hiện dormant; `SHOW_GROCERY_FX` (lamp glow/shaft) cũng **không video nào bật** (chỉ `Video.tsx:124-125` nhắc tới) nên không render; `flashAt`/whip-blur là kỹ thuật chuyển cảnh, không có số đo trái.
- **`story_thresholds.ts` — các ngưỡng còn lại không xung đột:** `captionBandY` short [0,64, 0,77] chứa tâm caption chốt 0,70–0,71; `s2MinHeightRatio` 0,12; `s3MaxStaticSec` 2,5s (CJ đo comp_change 2,38s — trong ngưỡng, khớp pass 11); `s4MaxRepeatRatio` 0,25; `s9MinShapeDiffs` 2. **[SỬA pass 15–16: `s4MaxRepeatRatio` 0,25 → xung đột C-58 (xem §27.1); `s2MinHeightRatio` 0,12 → xung đột C-59 (xem §28.1).]**

### 24.5. Đo thêm: cằm mặt Ricks (chin falloff) — Full tier sai cằm ~17 L* (ghi chú, KHÔNG đếm thành C mới)

- **Phương pháp:** luma mặt trắng theo dải dọc (y-frac 0,0→1,0), 2 mặt Ricks đã dùng ở pass 8. Script `/tmp/pass12/chin_profile.py`.
- **Kết quả:** Railroads boss (ngày): luma 246,9 (đỉnh) → 248,3 (giữa) → **238,4 (đáy, −3,7%)** — gần như phẳng. Ancient Jar emperor (đêm): 224,0 → 222,6 → 219,7 → **201,6 (0,7–0,8)** → **192,0 (0,8–0,9, −14%)** — có falloff cằm ~14% ở đêm, ~0–4% ở ngày.
- **Đối chiếu Full tier:** `chars_full/faceLight.ts` — `fChinK` 0,75–0,8, công thức `fLit = min(..., 1 − fChinK·(1 − smoothstep(−1,0; −0,05; fn.y)))` cho hệ số **0,43×** ở fn.y=−0,7 (đáy cằm), tức L* ~61 so với đo được ~78 — **lệch ~17 L***, lớn gấp nhiều lần sai số rim mà pass 8 đã kết luận (~2–3 L*). **Đánh giá Full tier ở §20/§5 cần sửa:** rim gần đúng nhưng cằm sai nặng — Full tier không dùng được nguyên trạng nếu render `REMOTION_LOOK=full`.
- **Vì sao KHÔNG đếm thành C mới:** Full là tier opt-in (chỉ bật bằng `REMOTION_LOOK=full`; mặc định Lite đã chốt đúng), và đây cùng họ "mô hình mặt Full" mà pass 8 đã xử lý (rim) — không phải mâu thuẫn mới với đáp án Ricks. Ghi chú để Antigravity không dùng Full nguyên trạng.

### 24.6. (e) Demucs — KHÔNG thử lại; tỉ lệ BGM/lời vẫn [CHƯA XN]

- Theo đúng giới hạn nhiệm vụ: không thử lại Demucs (cần phê duyệt riêng của user; pass 10 ghi thử lại với `TMPDIR=~/workspace` có thể được). Tỉ lệ BGM/lời chính xác **vẫn [CHƯA XN]**; ước tính gián tiếp pass 9 (BGM ≈ −25dB, ~8dB dưới giọng) vẫn đứng.

### 24.7. Kết luận quy tắc dừng

- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). Pass 11: 5 mới (C-48 → C-52). **Pass 12: 1 mới (C-53).**
- **Quy tắc dừng KHÔNG đạt — bộ đếm RESET (pass 12 tìm 1 mới).** Cần **pass 13 = 0 VÀ pass 14 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Danh sách CHƯA chốt.
- Pass 13 nên tập trung: (a) đo flat-field (macro/ground/cookie) trên tường phẳng repo vs tường Ricks; (b) đo pool gain 0,08 đối chiếu trên nền phẳng (AJ jar cho thấy phẳng ±3, pool dự đoán +6 — cần đo chính xác hơn hoặc render A/B bằng cách tạm tắt pool qua `XV('pool', 0)`); (c) rà lại C-53 sau khi xử lý (repo HEAD vẫn 428067e, chưa sửa gì); (d) thử lại Demucs với TMPDIR=~/workspace nếu được phê duyệt.

---

## 25. Pass 13 (12/12/2026): đo flat-field + pool A/B + rà lại C-53 + đọc nốt rig/charparts/timeline 03/04/06

- **Kết quả: 3 xung đột mới (C-54: catchlight trong mắt; C-55: cel band trên mặt; C-56: miệng flap khi nói)** + **đóng dứt điểm 2 mục [CHƯA XN] của pass 12 — cả hai đều KHÔNG phải xung đột** (flat-field macro/ground/cookie; pool gain 0,08) + **C-53 còn đứng** (đo lại khớp pass 12) + **blush đã loại** (không render) + Demucs KHÔNG thử lại.
- **Ghi chú đường dẫn:** các file engine thật nằm trong thư mục con — `code/src/engine/render/Video.tsx`, `code/src/engine/look/look.ts`, `code/src/engine/chars/charparts.ts`, `code/src/engine/chars/rig.tsx`, `code/src/engine/chars/faceLight.ts` (và bản Full ở `chars_full/`). Các trích dẫn cũ trong checklist viết gọn `engine/Video.tsx`, `engine/look.ts`... là viết tắt — **số dòng vẫn khớp** (halo `Video.tsx:113,122` đã xác minh lại ở đường dẫn thật).

### 25.1. Xung đột MỚI (C-54 → C-56)

### C-54 — Mắt 'wide'/'dot' có chấm catchlight trắng, ngược luật "không catchlight" (MEDIUM)
- **Đáp án chốt bị vi phạm:** checklist §3.3: "Mắt = 2 chấm tròn đen... **Không blush, không catchlight.**" [ĐO: deep_A/B/C; REPO: characters.md]
- **Bằng chứng code:** `chars/charparts.ts:686-687` (`eyesTex`): mắt 'dot' vẽ `g.arc(x - 0.006, -0.01, 0.0055, 0, 7)` fill `'#fff'` trong con ngươi; mắt 'wide' vẽ `g.arc(x + px - 0.004, -0.001, 0.004, 0, 7)` fill `'#fff'` — chấm trắng đục ở góc trên-trái con ngươi, cả hai mắt.
- **Bằng chứng render:** crop mắt phóng 6× trên still video 05 f270 (`/tmp/pass13/eye_left.png`, `/tmp/pass13/eye_right.png`) cho thấy **rõ chấm trắng ở góc trên-trái con ngươi cả hai mắt** (mắt 'wide' của hung).
- **Phạm vi:** EXPR dùng 'wide': `fake, surprised, worried, grin, shock`; dùng 'dot': `sad, rage` → **7/16 expression**. Riêng `05/stage.ts` có **13 lần gán expression thuộc nhóm này** (`surprised` 2, `grin` 5, `worried` 1, `shock` 2, `sad` 2, `rage` 1) — tức catchlight xuất hiện ở hầu hết các beat cảm xúc, không phải trường hợp hiếm. Mắt mặc định 'lid' (neutral) và 'happy' không có catchlight.
- **Đối chứng Ricks:** deep_A/B/C + FULL_STUDY không ghi catchlight ở bất kỳ mặt thường nào. **Ngoại lệ duy nhất có highlight trong mắt là uvpU0 sniper f0041–f0042** (deep_C:271-272: "mắt xanh chi tiết (mống mắt + highlight + lông mi)") — và đó là **hero moment có chủ đích với mặt KHÔNG trắng phẳng** (da xám-xanh có shading, chỉ hở mắt + trán), đã ghi ở checklist §3.3 dòng ngoại lệ. Repo dùng catchlight **thường xuyên, trên mặt trắng phẳng** — ngược cả luật chung lẫn tính chất ngoại lệ của Ricks.
- **Hành động:** bỏ chấm `'#fff'` trong `eyesTex` 'wide'/'dot' (giữ nguyên hình dạng mắt); chỉ dùng highlight mắt ở hero moment có chủ đích, kèm mặt shaded như uvpU0.

### C-55 — Cel band trên mặt làm vành mặt tối hơn rim Ricks ~2 lần (LOW)
- **Đáp án chốt bị vi phạm:** mặt Ricks phẳng (pass 8, §20): core L* ~97,4, rim (u=±0,9, dải tương đương 12–30px trong vành) **−0,5 đến −1,7 L***; mặt luôn trắng phẳng ngoài hero moment (§3.3).
- **Bằng chứng code:** `chars/charparts.ts:589` (`headTex`): `celBand(g, P, 0.03, -0.035, '#ebe7ee')` — comment ghi "FACES: barely-there cel band (RC faces stay white)" nhưng thực tế band multiply này tối vành mặt. Định nghĩa `celBand` ở `:292`.
- **Bằng chứng đo (script `/tmp/pass13/face_measure.py`, dải 12–30px trong vành so với core):** f270 hung (core L* 94,9): trái **−3,4**, phải **−2,2**; f450 sep (core L* 94,1): trái **−2,9**, phải **−0,8**. Dải 30–50px chỉ −0,3 đến −0,5 (tắt dần vào trong) — đúng chữ ký cel band. **Vành trái repo (−2,9 đến −3,4) vượt rim tệ nhất của Ricks (−1,7) khoảng 2 lần**; vành phải (−0,8 đến −2,2) phần lớn trùng khoảng Ricks. (Dải đáy f270 30–50px −7,9 và dải phải f450 30–50px −26,0 là artefact — vành chữ nhật vượt khỏi đường cong cằm/chạm kính — đã loại.)
- **Lưu ý mâu thuẫn nội bộ checklist:** §5 dòng 206 ghi luật repo "Mặt nhân vật V median ~0,97..., **gradient bên ~14%**" [REPO: lighting.md + F04] — cel band này là cách repo thực hiện một phần luật 14% đó. Nhưng số đo Ricks của pass 8 (rim −0,5 đến −1,7 L*, tức ~2%) cho thấy **luật 14% tự thân đã cao hơn thực tế ~7 lần**. Cách sửa đúng: hoặc bỏ/nhạt cel band mặt về mức rim Ricks, hoặc sửa dòng 206 theo số đo pass 8 — không để cả hai cùng tồn tại.
- **Vì sao LOW:** độ lớn nhỏ (−0,8 đến −3,4 L*, ~3% luma), chỉ ở vành, mặt vẫn đọc là trắng phẳng ở mắt thường; nhưng có hệ thống (2/2 mặt đo được) và đi ngược đáp án "mặt phẳng" đã chốt.

### C-56 — Miệng flap 10Hz khi nói, ngược luật "không đổi miệng theo lời thoại" (LOW)
- **Đáp án chốt bị vi phạm:** checklist §3.5: "Biểu cảm đổi bằng swap toàn bộ mặt..., **không lip-sync**" và "không bao giờ đổi miệng theo lời thoại" [ĐO: deep_B DEe0/0m6G].
- **Bằng chứng code:** `chars/rig.tsx:353-366` — `viseme(f, s)` đổi M/A/E/O theo frame hash, **mỗi 3 frame (10Hz)**; `if (c.talk) { p.vis = viseme(f, s); p.hd += 0.03*sin(...); ... }` — miệng flap + đầu gật ±0,03m + mày nhích trong suốt lúc nói. `chars/charparts.ts:719,739,746` (`mouthTex`): `talkOpen = v !== 'M'`, miệng mở khi viseme khác M (tức ~75% số frame lúc nói). `talk: true` ở 3/6 shot video 05 (`05/stage.ts:93,118,148`) + có điều kiện ở `:45` — flap xảy ra trong hầu hết shot có thoại.
- **Cảnh báo về độ mạnh bằng chứng:** đây là xung đột **luật-vs-code, không phải số đo-vs-code**. Bằng chứng Ricks phía sau luật §3.5 là gián tiếp: deep studies lấy mẫu 1 frame/giây nên **không thể đo được miệng flap** (flap 10Hz gần như không bao giờ lọt vào mẫu 1fps); luật dựa trên quan sát đổi biểu cảm (DEe0: mắt đổi, miệng giữ nguyên) chứ không phải đo trực tiếp "miệng trong lúc nói". Viseme của repo cũng **không phải lip-sync theo âm vị** (đổi theo hash frame, không theo audio) nên không vi phạm chữ "không lip-sync" theo nghĩa hẹp — nó vi phạm phần "không đổi miệng theo lời thoại".
- **Hành động / kiểm chứng cho pass 14:** đo trực tiếp trạng thái miệng Ricks qua các frame liên tiếp trong một shot có thoại dài (video 30fps gốc, không phải contact sheet 1fps): nếu miệng Ricks đứng yên trong lúc nói → C-56 chắc chắn, sửa bằng cách bỏ viseme flap (giữ miệng theo EXPR, chỉ swap khi đổi biểu cảm); nếu miệng Ricks cũng mở/đóng khi nói → rút lại C-56.

### 25.2. (a) Flat-field — macro/ground/cookie KHÔNG phá mảng phẳng ([CHƯA XN] pass 12 ĐÃ ĐÓNG)
- **Phương pháp:** render 3 still video 05 f270 (540×960, `VIDEO=05_sep_nho_5_phut npx remotion still ... --frame=270`): base; `nomgc` (`--props='{"exp":"macro=0+ground=0+cookie=0"}'`); `nopool` (`--props='{"exp":"pool=0"}'`). Log `/tmp/pass13/render.log`. Render xác định: base pass 13 vs still pass 9 cùng frame chênh mean|d| = 0,159px, max 3 — đo lại được. Script đo `/tmp/pass13/ab_diff.py`, `/tmp/pass13/face_measure.py`.
- **Kết quả (diff base − nomgc, luma):** dải tường pegboard y15–50: mean **−0,01**, std 0,60, p1 −1,4 / p99 +1,1, min −2,4 / max +2,1. Dải gỗ y620–700: mean **−0,89**, std 1,28, p1 −4,3. Toàn khung: mean −0,56, std 1,25, p1 −5,0. **Macro + ground + cookie chỉ đóng góp ~±1–2 luma trên tường phẳng — trong khoảng tường Ricks phẳng ±3.**
- **Vì sao số code trông lớn (±10–30%) mà đo nhỏ:** tile noise 9m/34m lớn hơn nhiều so với tường thấy trong một shot nên chỉ đọc như gradient chậm; ground chỉ cắn gần sàn (fade 0,7m).
- **Kết luận:** KHÔNG phải xung đột. [CHƯA XN] §24.4 về macro/ground/cookie đóng lại.

### 25.3. (b) Pool gain 0,08 — KHÔNG phải xung đột ([CHƯA XN] pass 12 ĐÃ ĐÓNG)
- **Knob override CÓ:** `render/Video.tsx:152,155` — `XV('pool', 0.08)`, `XV('edge', 0.0)`, `XV('poolr', 0.45)`; `LOOK_PREM` pool {gain 0,08, edge 0,0, radius 0,45}. Đã render A/B tắt pool (`pool=0`) để đo gain thật. Script `/tmp/pass13/pool_ricks.py`.
- **Kết quả (diff base − nopool, luma, theo r_uv từ tâm subject ~(274,305)):** toàn pixel: r 0–0,10 **+9,06**; 0,10–0,20 +4,43; 0,20–0,30 +2,29; 0,30–0,45 +1,89; 0,45–0,60 +1,03; 0,60–0,90 +0,76; toàn khung mean +2,57, max +45,7 tại (340,321) — nghi tương tác bloom (pool đẩy pixel sáng qua ngưỡng bloom). Chỉ tính pixel nền (loại blob mặt trắng + body + caption): r 0–0,10 **+21,13** (median +21,86, n=9513); 0,10–0,20 +5,60; 0,20–0,30 +1,87; 0,30–0,45 +1,65.
- **Giải thích số nền +21,13 ở r<0,1:** pixel nền gần tâm subject chủ yếu là **mặt phẳng halo** (sáng, luma cao) — pool nhân ×1,08 lên pixel sáng cho +~20; đó là **tương tác pool×halo (C-53)**, không phải pool trên tường. Trên tường thật, dome pool chỉ còn **~+2–4 luma** (r 0,10–0,45).
- **Đối chứng Ricks — tường AJ KHÔNG sạch trên diện rộng:** frame AJ `/tmp/aj_f34.jpg` (360×640); dải tường y340–460 (x160–360, median): 81,9 / 79,7 / 78,5 / **55,6 / 38,5 / 46,5** / 75,9 / 73,7 / 79,9 / 73,4 — vùng tối x220–280 là cấu trúc (bóng/prop tối), không dùng làm chuẩn phẳng diện rộng được. Dải đối chứng phía trên y100–200: 92,5 → 81,4 giảm dần trái sang phải (**gradient vẽ ~11 luma/200px**). Chuẩn phẳng ±3 của pass 12 chỉ có giá trị trên dải hẹp 60px x165–225 ngay sát đầu.
- **Kết luận:** dome pool trên tường (~2–3 luma từ r 0,15 → 0,4) **nhỏ hơn biến thiên tự thân của tường Ricks** (phẳng ±3–4 ở dải ngoài; gradient vẽ ~11 luma/200px). KHÔNG đủ bằng chứng để gọi pool là xung đột. [CHƯA XN] §24.4 về pool đóng lại. Ghi chú: pool khuếch đại halo (C-53) thêm ~8% gần subject — tương tác bậc hai, không đếm thành C riêng. Hạn chế đo: các vành nền r≥0,45 trả n=0 (mask nền loại quá tay) — giá trị toàn-pixel ở vành đó (n=82196) mới đáng tin.

### 25.4. (c) Rà lại C-53 độc lập — CÒN ĐỨNG
- Chạy lại `/tmp/pass12/halo_profile.py` bằng venv python — **số khớp pass 12 chính xác từng giá trị**: trời Railroads f0047 dải y20–50: 56,0 → **96,9 (giữa hai đầu)** → 64,5 (trên đầu boss); pegboard repo f270: 92,5 → **151,8 (tâm)** → 106,6; gỗ y620–700: 13,2 → 36,4 (sát thân).
- Đọc lại `render/Video.tsx:113,122` + `LOOK_HALO` (`look/look.ts:129`: day `#e6f0ff`/0,16, golden 0,22, workshop 0,16, night `#88a8ff`/0,24) — khớp mô tả C-53. Không có `X('nohalo')` nên vẫn không A/B tắt được qua `--props`.
- **C-53 còn đứng, chưa sửa** (repo HEAD vẫn 428067e).

### 25.5. (d) Đọc nốt code — 3 mới (xem §25.1) + các mục đã loại / không xung đột
- **`chars/rig.tsx` (đọc toàn bộ):** `blinkAt` (:74-76) chớp mỗi 78–142 frame (2,6–4,7s), 4-frame half/shut/shut/half — **không đếm thành xung đột**: tốc độ chớp Ricks chưa đo được (deep studies lấy mẫu 1fps không thấy được chớp 4 frame; "chớp hiếm, chỉ thấy rõ ở PL" là quan sát, không phải số đo). Gaze: `turn` trượt features 10–20% HW + head roll (rig.tsx:26) — đúng kỹ thuật "billboard 3/4 vẽ sẵn" của checklist §3.1, không xung đột; `look` ±0,35 khớp claim finn "7/10 mặt nhìn lệch ống kính". `applyGrip`/`applyCarry` (cầm prop) không có luật Ricks nào cấm.
- **`chars/charparts.ts` (đọc toàn bộ, 798 dòng):** `eyesTex` → C-54; `headTex` celBand → C-55; cel band trên **thân** (`:504,514,575,620,638,649,788`, SHADE `#cfc3d6`) là shading two-tone của thân — nhất quán với luật two-tone, không đếm riêng. **`accTex` vẽ blush `rgba(232,110,100,.14)` nhưng KHÔNG render:** material mặt có `alphaTest: 0.5` (rig.tsx `mat()`) nên alpha 0,14 bị loại hoàn toàn — đo trên f270: a* tại vị trí blush (±0,128m, +0,058m so với tâm đầu) = 1,0, dA = **+0,0** so với core — không có màu hồng đo được. **Blush đã loại, không phải xung đột** (bài học pass 5: đo render thật, không kết luận từ code). Cùng cơ chế loại cả fill trắng 0,12 trong tròng kính. Chấm trắng `:461` nằm trong `bodyTex` (thân, không phải mắt); ellipse trắng `:796` là highlight của `sweatTex` (giọt mồ hôi — prop cảm xúc, không có luật Ricks nào về highlight giọt mồ hôi) — đều không đếm.
- **Timeline 03/04/06 (đọc bằng cat, khớp pass 11):** 03 END_REAL 44,23s, 210 từ, 64 CAPS, 9 shot; 04 END_REAL 45,63s, 209 từ, 61 CAPS, 8 shot; 06 END_REAL 32,67s, 162 từ, 49 CAPS, 6 shot; tốc độ đọc 4,75/4,58/4,96 từ/giây. 06 dài 32,67s, trên sàn 31s (C-37 chỉ áp cho 05). **Không video nào set `dof:`** (grep takes 02–06 = 0) → C-31 còn đứng. Framing keys: 03 MCU 10/19, 04 MCU 8/15, 06 MCU 6/12 → C-39 còn đứng. `05/stage.ts` (Stage type :9, `stage(f)` :20) không có trường `location` → C-52 còn đứng.
- **`.agents/rules/`:** cả 5 file đã đọc kỹ ở pass 10–11, không còn file chưa đọc.
- **Quan sát chưa đếm thành C:** mặt repo core L* 94,9 (f270) vs Ricks 97,4 — tối hơn ~2,5 L* toàn cục, do tone mapping NEUTRAL nén highlight + grade (họ C-42), không tách thành C riêng.

### 25.6. (e) Demucs — KHÔNG thử lại; tỉ lệ BGM/lời vẫn [CHƯA XN]
- Theo đúng giới hạn nhiệm vụ: không thử lại Demucs (cần phê duyệt riêng của user; options widget đã gửi sau pass 10, user chưa trả lời). Tỉ lệ BGM/lời chính xác **vẫn [CHƯA XN]**; ước tính gián tiếp pass 9 (BGM ≈ −25dB, ~8dB dưới giọng) vẫn đứng.

### 25.7. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). Pass 11: 5 mới (C-48 → C-52). Pass 12: 1 mới (C-53). **Pass 13: 3 mới (C-54 → C-56).**
- **Quy tắc dừng KHÔNG đạt — bộ đếm RESET (pass 13 tìm 3 mới).** Cần **pass 14 = 0 VÀ pass 15 = 0** (hai lượt liên tiếp không tìm ra xung đột mới) mới được chốt danh sách. Danh sách CHƯA chốt.
- Pass 14 nên tập trung: (a) kiểm chứng phía Ricks của C-56 (trạng thái miệng qua các frame liên tiếp trong shot có thoại dài, video 30fps gốc); (b) rà lại C-54/C-55 sau khi xử lý (nếu repo đã sửa); (c) các [CHƯA XN] còn lại: tỉ lệ BGM/lời (cần phê duyệt Demucs), C-13 vị trí đỉnh vận tốc ([CHƯA XN] vĩnh viễn), engine thật của Ricks ([CHƯA XN] vĩnh viễn).

---

## 26. Pass 14 (12/12/2026): đo miệng Ricks 30fps (kiểm chứng C-56) + rà lại C-54/C-55 + đọc nốt look/premium/check_framing/gates

- **Kết quả: 0 xung đột mới (C-57+ = không có)** + **C-56 XÁC NHẬN BẰNG SỐ ĐO** (từ "luật-vs-code" thành "số đo-vs-code") + C-54/C-55 còn đứng + ghi nhận 2 gap không thành C mới + 1 [CHƯA XN] mới (jitter reference) + Demucs KHÔNG thử lại.
- Bằng chứng lưu bền vững: `~/workspace/ricks-channel-study/pass14/` (README.md, mouth_measure.py, mouth_measure2.py, mouth_15s.json, mouth_44s_v2.json, face_crops.png, sheet_15s.png, sheet_44s.png, four_frames.png, frames/ 10 frame gốc then chốt).

### 26.1. (a) Đo miệng Ricks qua các frame liên tiếp — C-56 XÁC NHẬN, giữ nguyên
- **Phương pháp:** video Railroads `7xS87iActkU.mp4` (360×640, 30fps, lời thoại liên tục 100% theo transcript faster-whisper pass 6). Trích 2 cửa sổ 3,5s @30fps (105 frame/cửa sổ) bằng ffmpeg. Script `mouth_measure2.py` (venv `ricks-channel-study/venv`, OpenCV 5.1.0): mỗi frame, tìm blob mặt = white (min-channel>205) | purple (R 90–215, G<140, B>R+10) **CHỨA ink mắt+miệng** (≥60 px tối trong bbox — loại trời/mây, là lỗi của bản v1); band miệng = 60–92% chiều cao mặt, 22–78% chiều rộng; ink tối max-channel<110; CC lớn nhất trong band = miệng → chiều cao (px), diện tích, chiều cao/chiều cao mặt.
- **Mẫu 1 — 15,0–18,5s, sếp (105 frame, tracking coherent f0051–105 = 55 frame):**
  - f0051–55 (5f): mặt trắng, miệng cau nhỏ, mh **2–3px** (rel 0,02–0,03).
  - f0056–59 (4f): **swap cả mặt** (mày + miệng cùng đổi trong 1 frame) → miệng sóng, mh 9–10px.
  - f0060–68 (9f): **swap** → răng nghiến, mh 11–13px.
  - f0069–93 (25f): mặt tím + răng, mh 13→22px — trôi chậm theo push-in (+0,36px/frame), không dao động.
  - f0094–95 (2f): **swap** → miệng vạch phẳng, mh 5px (f0095 là frame dissolve giữa 2 biểu cảm).
  - f0096–105 (10f): **swap** → oval mở, mh 12–23px (biến thiên do CC merge với viền cằm khi mặt di chuyển; crop f0096/f0100/f0105 cho thấy cùng một oval — xem `face_crops.png`).
  - Miệng chỉ đổi tại 4 lần swap (f0055→56, f0059→60, f0093→94, f0094→96), mỗi lần mắt+mày+miệng cùng đổi trong 1 frame. **Không có dao động chu kỳ ~3 frame ở bất kỳ plateau nào.**
- **Mẫu 2 — 43,5–47,0s, kỹ sư trong 2-shot (105 frame, tracking coherent f0029–105 = 77 frame = 2,57s thoại liên tục):** mh **3–4px KHÔNG ĐỔI** (rel 0,028–0,057), face bbox trôi mượt theo pull-back (x 0→1, y 258→171, w 105→156). Một flap 10Hz sẽ tạo ~25 chu kỳ mở/đóng trong mẫu này — **hoàn toàn vắng mặt**.
- **Tổng:** 210 frame @30fps, 132 frame tracking coherent, 0 frame cho thấy flap. Hạn chế: v1 (f0001–50 mẫu 1) tracking lỗi do trời/mây — đã loại, không dùng; f0096–105 mh biến thiên 12–23px là nhiễu CC-merge, đã kiểm chứng bằng mắt (cùng oval).
- **Kết luận:** C-56 giữ nguyên và mạnh lên: miệng Ricks **không flap theo lời thoại**; miệng chỉ đổi khi swap toàn bộ mặt. Cơ chế repo (`rig.tsx:353-366` viseme đổi mỗi 3 frame + `charparts.ts:739,746` talkOpen mở miệng ~75% frame lúc nói) vẫn ngược số đo. Cảnh báo "luật-vs-code" ở §25.1 nay bãi bỏ — C-56 là **số đo-vs-code**.

### 26.2. (b) Rà lại C-54/C-55 độc lập — cả hai còn đứng
- **C-54 ✓:** code `charparts.ts:686-687` khớp đúng từng số (dot: chấm `#fff` r=0,0055 tại (x−0,006, −0,01); wide: chấm `#fff` r=0,004 tại (x+px−0,004, −0,001)). Xem lại crop mắt pass 13 (`/tmp/pass13/eye_left.png`, mắt 'wide' phóng 6×): **rõ chấm trắng ở góc trên-trái con ngươi**.
- **C-55 ✓:** code `charparts.ts:589` `celBand(g, P, 0.03, -0.035, '#ebe7ee')` khớp. Chạy lại `/tmp/pass13/face_measure.py` trên still f270 (pass 9): core L* 94,9; vành 5–25px trong mép: trái **−4,3** / phải **−2,7** L* (pass 13 dải 12–30px: −3,4/−2,2 — cùng hướng, cùng độ lớn) vs rim Ricks −0,5 đến −1,7 L*. Blush dA=+0,0 cả hai bên (đã loại, khớp pass 13).

### 26.3. (c) Đọc nốt code — không xung đột mới
- **Phạm vi đọc kỹ:** `look/look.ts` (266 dòng, toàn bộ), `look/premium.ts` (patchToon + AOPass + ColourEffect, toàn bộ), `check/check_framing.ts` (190 dòng, toàn bộ), `check/gates.ts` (119 dòng, toàn bộ), `camera.ts` SINGLE (:121), `02/timeline.ts` (0 `dof`, 0 `TRANSITIONS`, END_REAL 43,64 — khớp pass 10).
- **Mọi giá trị đã map về xung đột cũ, không mới:** BLOOM 0,92 (C-40), NOISE 0,035 (C-41), DOF cInfScale 0,47 (C-31), GRADE day ky midtone = identity (C-42), HALO day 0,16/golden 0,22/night 0,24 (C-53), `X('pbr')` cờ thí nghiệm (C-4), macro 0,1/ground 0,2/cookie 0,3/pool 0,08 (pass 13 đóng: không xung đột), AO skip mặt trắng trong COMP_FRAG (C-6 đóng), gloss specular chết (pass 12 — không material nào dùng gloss>0), fg mặc định 0 = tắt (`Video.tsx:155` `XV('fg', 0)`), CAPT band NDC (−0,47,−0,34) = 67–73,5% chiều cao, chứa tâm chốt 70–71% → nhất quán. `PVM_STRICT_STORY=0` tắt story gates (chỉ legacy, có cảnh báo) — cơ chế waiver, không phải xung đột.
- **Ghi nhận KHÔNG thành C mới (theo quy ước pass 11):**
  - `SINGLE_HW` trong `check_framing.ts` là bản sao bảng C-29 — **đã ghi nhận ở pass 11 §23, không đếm mới**. Định lượng thêm ở pass 14: cổng SIZE đo w = hat-box (cheekL/R đặt ở ±wHalf) so với target cũ → **sẽ báo sai shot MCU đúng chuẩn** (mặt 0,30 < 0,6×0,72=0,432) **và CU đúng chuẩn** (0,40 < 0,8×0,72=0,576), đồng thời **bỏ qua mặt MCU quá to của C-39** (0,5–0,72 nằm trong [0,432, 0,9]). Củng cố C-29, không phải C mới.
  - SIGN check chết: `check_framing.ts:40` `SIGNS: [V3, string][] = []` (comment liệt kê back-wall ads / HELP WANTED / backbar nhưng list rỗng) → vòng lặp :115 không bao giờ chạy. Gap họ C-30, không thành C mới (không có đáp án chốt nào về độ sắc biển hiệu bị vi phạm; tiền đề "biển sắc là xấu" còn cần xem lại với đáp án deep-focus C-20).
  - Jitter reference **không có nguồn trong repo** → **[CHƯA XN] MỚI** (xem §13): `camera.ts` header + `check_framing.ts` jitter() ghi "reference clean shots: jitter 0.15–0.8 px, accel 0.3–1.5" nhưng `refjit.py` không tồn tại trong repo (grep chỉ trúng chính `check_framing.ts`). Chưa xác minh được với video Ricks; đo bằng optical flow sẽ bị nhiễu estimator át (pass 10). Không đếm thành C (không có bằng chứng số là sai — camera render vốn mượt).
  - `tgt = SINGLE_HW[s.size] * (... ? 1 : 1)` (check_framing.ts) là dead code (luôn ×1) — cosmetic.
  - check_framing không thấy cameraLivingOffset (chỉ camAt+applyCam) — đã ghi nhận ở pass 11 (lệch 3,6% trong dung sai SIZE 0,72×–1,5×).

### 26.4. (d) Demucs — KHÔNG thử lại; tỉ lệ BGM/lời vẫn [CHƯA XN]
- Theo đúng giới hạn nhiệm vụ: không thử lại Demucs (cần phê duyệt riêng của user; options widget đã gửi sau pass 10, user chưa trả lời). Tỉ lệ BGM/lời chính xác **vẫn [CHƯA XN]**; ước tính gián tiếp pass 9 (BGM ≈ −25dB, ~8dB dưới giọng) vẫn đứng.

### 26.5. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). Pass 11: 5 mới (C-48 → C-52). Pass 12: 1 mới (C-53). Pass 13: 3 mới (C-54 → C-56). **Pass 14: 0 mới.**
- **Quy tắc dừng CHƯA đạt — bộ đếm BẮT ĐẦU (pass 14 = 0, lượt 0 đầu tiên).** Cần **pass 15 = 0** nữa mới đủ hai lượt liên tiếp để chốt danh sách. Danh sách CHƯA chốt (56 xung đột C-1 → C-56).
- Pass 15 nên tập trung: (a) lượt xác nhận cuối — quét lại toàn bộ checklist + repo theo hướng chưa làm (đặc biệt các file chưa đọc kỹ còn lại: `check_logic.ts`, `check_assets.ts`, `check_story.ts` đã đọc pass 11 nhưng rà lại sau các sửa đổi đáp án C-54→C-56; `core/staging.ts`, `core/clock.ts`); (b) thử ngã ngũ [CHƯA XN] jitter bằng phép đo mới nếu có cách tránh nhiễu estimator (vd đo trên video 1080p gốc thay vì 360p, hoặc đo residual của camera path từ feature tracks dài); (c) thử lại Demucs với TMPDIR nếu được phê duyệt.

---

## 27. Pass 15 (12/12/2026): lượt xác nhận cuối — 2 xung đột mới (C-57 → C-58), bộ đếm RESET

- **Kết quả: 2 xung đột mới (C-57: whitelist overlay S7 cấm thiết bị kể chuyện của Ricks; C-58: cap S4 repeat 0,25 bị video Ricks thật vượt)** + **GIẢI QUYẾT [CHƯA XN] jitter** (nhất quán với tham chiếu, không phải xung đột) + **C-56 xác nhận độc lập lần 2 trên Ancient Jar** + rà lại C-54/C-55 (còn đứng — đối chiếu code, không đo lại số) + Demucs KHÔNG thử lại.

### 27.1. Xung đột MỚI (C-57 → C-58)

### C-57 — Whitelist S7 chỉ cho 3 overlay, cấm dashcam / map-overlay / tunnel-vision mà Ricks dùng (MEDIUM)
- **Bằng chứng [CODE + ĐO]:** `core/captions.ts:6` `ALLOWED_OVERLAYS = ['Caption', 'StoryHUD', 'Watermark']`; `check_story.ts:167-178` flag mọi overlay khác thành S7_OVERLAY; `gates.ts` đưa S7_OVERLAY vào HARD → video dùng overlay ngoài whitelist FAIL gates, chặn render. Ricks dùng (đo trong deep studies): (1) **dashcam overlay** — deep_B:393-396, 491-494: e9No f0057–f0062 "● REC 11/07/2026 06:41:53 AM / ..." + MPH + FRONT 1080P, "overlay diegetic kiểu found-footage"; (2) **map-overlay** — deep_C:258-259: uvpU0 f0038 "bản đồ mờ + đường đỏ chồng lên cảnh chiến trường (dissolve/overlay chuyển cảnh)"; (3) **tunnel-vision oval** — deep_C:116: "POV đêm + tunnel-vision oval (f0044) — hiệu ứng overlay kể chuyện". Cả ba đều là lớp phủ screen-space (HUD/text/overlay trên cảnh), không phải prop 3D trong set — khai báo tên 'Dashcam'/'MapOverlay'/'TunnelVision' trong `stage().overlays` sẽ bị flag. Test `test_story_gates.ts:172` xác nhận ý đồ whitelist (mong đợi 'TopLeftBadge' bị flag). Lưu ý phân biệt: phone UI (deep_C:332 "in-world phone UI") và infographic toàn màn hình (deep_B:220,251) là prop/shot trong set, KHÔNG tính là overlay — không dùng làm bằng chứng. Đáp án chốt: mở whitelist thêm các overlay diegetic của Ricks (Dashcam, MapOverlay, TunnelVision...) hoặc hạ S7-overlay thành cảnh báo với overlay diegetic; StoryHUD chỉ chứa thông tin thời gian/tiến trình nên không thay thế được map/tunnel-vision.

### C-58 — Cap S4 repeat 0,25 bị video Ricks thật vượt: combo dominant của CJ 29–35% (MEDIUM)
- **Bằng chứng [ĐO + CODE]:** `story_thresholds.ts` short `s4MaxRepeatRatio: 0,25`; `check_story.ts` S4: combo = `location|cast|shotSize`, flag khi share > 0,25 (frames mẫu mỗi 3 frame thật). Đo CJ (CJwgTrfrHL0, 30,9s, 1 set — C-52 đã xác lập) ở 1fps, 31 frame, detect mặt bằng blob trắng/tím chứa ink (phương pháp pass 14, script `pass15/cj_s4.py`): combo (1 mặt, CU 30–47% chiều rộng) = **11/31 = 35%**; share lớn nhất trong bất kỳ dải rộng 10 điểm nào = **9/31 = 29%** (dải 30–40%). Kiểm chứng bằng mắt trên contact sheet (`pass15/cj_sheet.png`): 11 frame đều là main một mình close-up trong casino (f002, f004, f006–f008, f014–f017, f031); đếm chặt nhất (loại f010 — thực tế 2 người, detector sót mặt buddy — và f014 — mặt nửa khung ở mép) vẫn còn **9/31 = 29% > 25%**. Cơ chế: S4 đếm theo take — take mở đầu của CJ dài ~18s/31s = 58% (f001–f018 sàn casino), cast chính một mình + 1 size label → combo ≈ 35%. Ví dụ thứ hai không cần đo mới: PL (39,1s) có shot mở đầu 1 take liên tục ~12s (deep_A:301) = **31% > 25%**. Đáp án chốt: cap 0,25 quá chặt với cấu trúc long-take của Ricks — nâng lên ~0,40 hoặc miễn trừ khi video có take dài >25% thời lượng; S4-repeat nên đo theo shot (số lần lặp bố cục) thay vì share frame.

### 27.2. (b) Jitter — GIẢI QUYẾT, nhất quán với tham chiếu (không phải xung đột)
- Nguồn số tìm thấy: finn K08 header (`finn-x-blender-mcp.md:8416`, nguồn của `camera.ts` repo): "Handheld noise ~0 (reference measured 0.15-0.8 px rms @1080)". `tools/refjit.py` vẫn không tồn tại — chỉ là tên gọi metric trong comment `check_framing.ts:145-146`, không phải file bị thiếu trong pipeline.
- Phương pháp: đúng metric `check_framing.jitter()` — LK + RANSAC partial-affine từng cặp frame (mask caption band, loại ±0,3s quanh cut), motion của điểm giữa khung qua affine, cumulative vs fit bậc 2 cục bộ 11 frame, residual RMS, ×3 từ 360p lên 1080p; split-half (2 nửa feature rời nhau) kiểm soát nhiễu estimator. Script `~/workspace/ricks-channel-study/pass15/jitter_measure.py` (+ JSON kết quả cùng thư mục).
- Kết quả 2 shot sạch: Railroads engineer 43,5–47s (pull-back chậm, 3,5s): jitter **0,453/0,531px**, accel **1,003/1,070 px/f²**, speed 2,35 px/f; Ancient Jar 24–27,5s (push-in chậm, 3,5s): jitter **0,206/0,206px**, accel **0,360/0,341 px/f²**, speed 1,16 px/f — cả hai trong dải tham chiếu (0,15–0,8 / 0,3–1,5); split-half khớp ≤0,08px (tín hiệu thật, không phải nhiễu).
- Đo toàn video Railroads: jitter median 11,5/10,7px, accel ~19 — KHÔNG dùng được (nhiễm dissolve: Railroads 0 hard cut nhưng dissolve khắp video; chuyển động nhanh; face swap) — ghi rõ để pass sau không trích sai. Shot nhanh boss 15–18,5s: jitter 2,6–4,2px nhưng split-half lệch 1,64px → nhiễu estimator át, không kết luận được; tham chiếu ghi "clean shots" nên ngoài phạm vi.
- Kết luận: tham chiếu jitter/accel NHẤT QUÁN với số đo trên shot sạch — đóng [CHƯA XN] §13, không thành xung đột.

### 27.3. (c) Đo lại miệng Ricks trên Ancient Jar — C-56 XÁC NHẬN độc lập lần 2
- Cửa sổ 24–27,5s (emperor, push-in chậm, thoại liên tục 100%): 105 frame @30fps, script pass 14 `mouth_measure2.py` (không sửa). Face track coherent f0006–f0085 = 80 frame (2,67s): bbox trôi mượt (x 148→~102, w 82→~110 theo push-in); mouth_h: plateau **10–13px** (f0006–f0028, 23 frame), sau đó drift chậm **14→22px** (f0029–f0085) đúng tỉ lệ face scale-up; tỉ lệ mouth_h/face_h ~0,18–0,20 không đổi. KHÔNG có dao động chu kỳ ~3 frame (flap 10Hz sẽ tạo ~26 chu kỳ trong mẫu này). 5 frame đầu + đuôi là shot khác (không face / face khác, loại). Cửa sổ 8–11,5s thử trước không có mặt nào (0/105 frame) nên bỏ, không dùng.
- Kết luận: C-56 xác nhận trên video thứ hai, nhân vật thứ hai (emperor, đêm/lilac), ánh sáng khác — từ "luật-vs-code" (pass 13) → "số đo-vs-code" (pass 14) → nay có 2 video độc lập. File: `pass15/mouth_aj_24s.json`.

### 27.4. (a) Đọc kỹ check_logic / check_assets / check_story / staging / clock — 2 mới (xem §27.1), còn lại không xung đột
- `check_logic.ts` (toàn bộ): PP/PCAR/CC/PS/PM/PT/PC/CK — ngưỡng va chạm (R = 0,2×scale) không có đáp án Ricks nào mâu thuẫn. Ghi nhận không thành C: PS check có `!(b[6].startsWith('bldg') && false)` — `&& false` làm điều kiện thành no-op (dead code, cosmetic).
- `check_assets.ts` (toàn bộ): gate .glb tồn tại (nhất quán luật no-.glb của repo); `scanSignTexts` chỉ bắt `makeStoreSignTex`/`shopName`/`useMats.title` — S7 sign đang LIVE với 04/05 (title "HÃNG SƠN RESISTANCO" / "VĂN PHÒNG SÀI GÒN", không trúng META_SIGN_RE → không false positive). Ghi nhận không thành C (họ C-30): scanner không quét `sub`/`dispTop`/`dispSub`/`dispTag` (vd 04 dispSub "BỀN ĐẸP · MAU KHÔ" trên kệ sơn) — khoảng trống coverage, chưa có đáp án nào bị vi phạm nên không đếm.
- `check_story.ts` (toàn bộ) + `story_thresholds.ts`: S1 60% (không có số đo Ricks, floor rộng — không xung đột); S2 12% chiều cao (nhân vật Ricks MS đã 23–30%+ chiều cao khung — floor thấp hơn nhiều, không xung đột); S3 2,5s (chứa CJ 2,38s — pass 12 đã ghi, nhất quán); S5 spoiler / S8 beats.json (gate workflow, không có số đo Ricks — không xung đột); S6 caption-overlap >60% beat với tâm vật trong band [0,64, 0,77] (chưa đo được từ video 2D — không đủ bằng chứng, không đếm); S9 ≥2 diffs (cặp CJ main/buddy khác đúng 2: mũ + áo, cùng khuôn — deep_A:358-360 — ngưỡng nằm đúng mức tối thiểu Ricks, nhất quán, không xung đột); S4 minLocations = C-52 (đã có); S4 repeat = C-58 (mới); S7 overlay = C-57 (mới); S7 sign META_SIGN_RE (không có bằng chứng Ricks đặt mốc giờ/ngày lên biển 3D — không đếm).
- `core/staging.ts` (toàn bộ): `pathAt` (x tốc độ đều, z smooth; ease-out đoạn cuối, ease-in đoạn đầu), `carOn`, `seatOf`, `autoGaze` (nhìn partner gần nhất ≤4m, else meter ≤2,5m), `velocities` (cap 1 m/frame) — không có số đo Ricks nào mâu thuẫn (gaze/turn đã xác nhận đúng billboard 3/4 ở pass 13).
- `core/clock.ts` (toàn bộ): FPS=30 (C-11 đúng), TOTAL=ceil(VOICE_END×30), ease smootherstep, `pop()` overshoot — không xung đột.
- `gates.ts` (đọc lại phần story): S7_OVERLAY thuộc HARD (block render) — làm nặng thêm C-57; `overlays` mặc định = whitelist nên gate chỉ nổ khi stage khai báo overlay khác (latent, cùng họ C-48/C-49 — vẫn đếm vì luật cấm thiết bị Ricks).

### 27.5. (d) Demucs — KHÔNG thử lại; tỉ lệ BGM/lời vẫn [CHƯA XN]
- Theo đúng giới hạn nhiệm vụ: không thử lại Demucs (cần phê duyệt riêng của user; options widget đã gửi sau pass 10, user chưa trả lời). Tỉ lệ BGM/lời chính xác **vẫn [CHƯA XN]**; ước tính gián tiếp pass 9 (BGM ≈ −25dB, ~8dB dưới giọng) vẫn đứng.

### 27.6. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). Pass 11: 5 mới (C-48 → C-52). Pass 12: 1 mới (C-53). Pass 13: 3 mới (C-54 → C-56). Pass 14: 0 mới. **Pass 15: 2 mới (C-57 → C-58).**
- **Quy tắc dừng VẪN CHƯA đạt — bộ đếm RESET** (pass 15 tìm 2 mới). Cần **pass 16 = 0 VÀ pass 17 = 0** mới đủ hai lượt liên tiếp để chốt danh sách. Danh sách hiện **58 xung đột (C-1 → C-58)**.
- Pass 16 nên tập trung: (a) rà lại C-57/C-58 sau khi xử lý (nếu repo đã sửa); (b) các hướng chưa làm: đo S6 caption-overlap trên video Ricks thật (tâm bbox mặt/thân vs band caption [0,64, 0,77]); đo S2 với prop nhỏ nhất làm must_show (vd quả cầu đồng Ancient Jar, tỉ lệ % chiều cao khung); (c) thử lại Demucs với TMPDIR nếu được phê duyệt.

## 28. Pass 16 (12/12/2026): rà lại C-57/C-58 độc lập + đo S6 caption-overlap + đo S2 với prop nhỏ nhất (quả cầu đồng Ancient Jar) — 1 xung đột mới (C-59), bộ đếm RESET

- **Kết quả: 1 xung đột mới (C-59: S2 floor 12% chiều cao bị quả cầu đồng Ancient Jar vượt — max ~8,4% ngay cả ở close-up)** + **GIẢI QUYẾT [CHƯA XN] S6** (nhất quán với Ricks ở tỉ lệ nhân vật điển hình — không phải xung đột, nhưng biên mỏng: max cửa sổ 5s đúng 60%, không vượt) + **C-57/C-58 rà lại độc lập đều còn đứng** (CJ đếm lại khớp pass 15 chính xác 100%; ví dụ thứ hai PL xác nhận bằng hình + diff: take mở đầu 1 shot liên tục ~11–12s = 28–31%) + **mở rộng phạm vi C-56 sang route Blender** (playbook:123 + 09:54 kê lip-sync; tool `voice_lipsync.py` dormant — không đếm mới) + Demucs KHÔNG thử lại.

### 28.1. Xung đột MỚI (C-59)

### C-59 — S2 floor 12% chiều cao: quả cầu đồng (vật chính của Ancient Jar) chỉ to nhất ~8,4%, ngay cả ở close-up (MEDIUM)
- **Bằng chứng [ĐO + CODE]:** `story_thresholds.ts` short `s2MinHeightRatio: 0,12`; `check_story.ts` S2: flag `S2_TINY` khi maxH (chiều cao chiếu tối đa của must_show trong beat) < 0,12 — chỉ xét khi S1 đã pass (hiện ≥60% beat). Đo Ancient Jar (VS1Z_Q-Klt8, 64,9s) ở 4 cửa sổ chứa bóng — 0–5s ("put a bronze ball in a dragon's mouth"), 14–19s ("a ball fell"), 34–39s ("a ball dropped... all eight at once"), 54–59s ("the rod snapped the dragon's jaw open, and the ball dropped") — 200 frame @10fps, detector blob vàng tròn nhỏ + kiểm chứng bằng mắt từng ứng viên (2 sheet `pass16/ball_check.png`, `pass16/ball_check2.png`): bóng xác nhận bằng mắt lớn nhất **~8,4%** chiều cao khung ở close-up mõm rồng (b0-1,9s, blob 48×54px trên 360×640); các shot thường 3–7% (b2-34,1s: 6,6%; b2-35,7s: 5,9%); maxima của detector kể cả false positive (chi tiết vàng cung điện, đuốc) cũng chỉ 10,6% — vẫn dưới 12%. Bình đồng (must_show chính còn lại) thì 30–96% chiều cao, qua S2 dễ dàng — lỗi chỉ nằm ở prop nhỏ. Đáp án chốt: floor 12% không tương thích với prop nhỏ đóng vai trò then chốt trong kể chuyện Ricks — hạ floor về ~0,05 (bóng to nhất 8,4% vẫn qua, vật thật sự không đọc được mới rớt) hoặc miễn trừ prop "vật nhỏ" (đo bằng độ nhận diện, không phải chiều cao); không nâng camera/đổi khung chỉ để đạt 12% vì Ricks không làm vậy ngay cả ở close-up.

### 28.2. (b) S6 caption-overlap — GIẢI QUYẾT, nhất quán với Ricks (không phải xung đột), biên mỏng
- Phương pháp: 3 video (Railroads, Ancient Jar, CJ), 1fps, detector mặt pass 14/15 (blob trắng/tím chứa ink) → 78 mặt; tâm bbox nhân vật ước lượng hình học (cao ~3,15 đầu, đầu = bbox mặt, đáy kẹp theo khung — đúng logic projectBox + clamp của `check_story.ts`). Script: `pass16/s6_measure.py`, `s6_measure2.py` (+ JSON).
- Kết quả: tâm MẶT trong band [0,64, 0,77]: **0/78 (0%)**. Tâm bbox nhân vật trong band: Railroads 8/31 = 26%, Ancient Jar 8/26 = 31%, CJ 6/21 = 29%; max cửa sổ 5s liên tiếp: **60% (CJ, RR) — đúng bằng ngưỡng, KHÔNG vượt (>60% mới flag)**; 10s: 40–50%.
- Kiểm chứng bằng mắt loại 3 false positive của detector (f013 tờ 100 đô, f014 panel máy, f028 dial "ONE CLICK SHORT" — xem `pass16/cj_face_check.png`); sau khi loại, chuỗi in-band liên tục dài nhất là **3s** (CJ f015–f017, RR f018–f020).
- Lưu ý biên mỏng: ở tỉ lệ cực đoan 3,8 đầu, CJ có cửa sổ 10s đạt 9/10 (90%) — S6 sẽ flag nếu nhân vật cao + khung thấp; kiểm tra lại nếu đổi tỉ lệ nhân vật. Kết luận: S6 không flag video Ricks thật ở tỉ lệ điển hình — đóng [CHƯA XN] §27.4, không thành xung đột.

### 28.3. (a) Rà lại C-57/C-58 — cả hai còn đứng
- C-57: `core/captions.ts:6` `ALLOWED_OVERLAYS = ['Caption', 'StoryHUD', 'Watermark']` khớp; `gates.ts:26-28` S7_OVERLAY thuộc HARD khớp; `references/06_CHECKS.md:35` nhắc lại đúng whitelist (cùng xung đột, không đếm mới); grep overlay/repeat/whitelist trong `.agents/rules/` = 0 (không có quy tắc nào khác về overlay).
- C-58: chạy lại đếm combo CJ trên frame 1fps độc lập (`pass16/cj_1fps`) — khớp pass 15 chính xác 100%: (1 mặt, CU 30–47%) = **11/31 = 35%**; max share trong bất kỳ dải rộng 10 điểm nào = **9/31 = 29%** (dải 30–40%); cùng danh sách frame (f002, f004, f006–f008, f010, f014–f017, f031). Ví dụ thứ hai PL xác nhận: sheet 1s + diff 10fps 16s đầu cho thấy take mở đầu là **1 shot liên tục ~11–12s** (1s–12s, cùng phòng ghế, Edison ngồi, push-in chậm + swap mặt; spike diff ở 2,5–4s là dissolve swap mặt, không phải cut) = **28–31% / 39,1s > 25%**. C-58 nay có 2 video đo độc lập (CJ 35%, PL ~31%).

### 28.4. (d) Đọc nốt code — không xung đột mới; mở rộng C-56 (không đếm mới)
- `motion_helpers.ts` (đọc toàn bộ, 83 dòng): docstring "≤1,6cm / ≤0,55° / ≤2%" sai 2/3 — đã ghi ở §23.2 (pass 11), không đếm lại; `blinkAt` (chớp 4 frame mỗi 1,2–2,3s) và `idleLife` (bob/tilt) chưa có số đo Ricks — không đủ bằng chứng, không đếm; `M.back` overshoot 5–10% chưa đo.
- `check_assets.ts:73` chỉ là comment nhắc S7_OVERLAY (scanner biển feeding S7 sign) — không xung đột mới. `make_thumbnail.py` là tool thumbnail long-form 1280×720, không liên quan Ricks. `references/06_CHECKS.md:35` nhắc lại whitelist S7 (cùng C-57).
- **Mở rộng C-56 (không đếm mới):** `playbook:123` kê đơn `lipsync.json` "CHỈ đổi dáng miệng (4–5 hình rời rạc: ngậm, hé, mở thấy lưỡi đỏ, chữ O, cười nhe răng)" và `references/09:54` dùng `lipAt()` (`tools/voice_lipsync.py`) cho route Blender — cùng hành vi "miệng đổi theo lời thoại" với C-56 nhưng ở route Blender. Tool `voice_lipsync.py` dormant (grep consumer trong src/ + tools/ = 0, chỉ docs nhắc tới). Sửa C-56 phải gỡ cả đơn kê trong playbook:123 + 09:54, không chỉ viseme() ở rig.tsx.

### 28.5. (e) Demucs — KHÔNG thử lại; tỉ lệ BGM/lời vẫn [CHƯA XN]
- Theo đúng giới hạn nhiệm vụ: không thử lại Demucs (cần phê duyệt riêng của user; options widget sau pass 10 vẫn chưa được trả lời). Tỉ lệ BGM/lời chính xác **vẫn [CHƯA XN]**; ước tính gián tiếp pass 9 (BGM ≈ −25dB, ~8dB dưới giọng) vẫn đứng.

### 28.6. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). Pass 11: 5 mới (C-48 → C-52). Pass 12: 1 mới (C-53). Pass 13: 3 mới (C-54 → C-56). Pass 14: 0 mới. Pass 15: 2 mới (C-57 → C-58). **Pass 16: 1 mới (C-59).**
- **Quy tắc dừng VẪN CHƯA đạt — bộ đếm RESET** (pass 16 tìm 1 mới). Cần **pass 17 = 0 VÀ pass 18 = 0** mới đủ hai lượt liên tiếp để chốt danh sách. Danh sách hiện **59 xung đột (C-1 → C-59)**.
- Pass 17 nên tập trung: (a) rà lại C-59 sau khi xử lý; (b) đo S1 với prop nhỏ (bóng hiện ≥60% beat không?); (c) thử lại Demucs với TMPDIR nếu được phê duyệt.

## 29. Pass 17 (12/12/2026): rà lại C-59 độc lập + đo S1 với prop nhỏ nhất (quả cầu đồng Ancient Jar) + đọc nốt code còn lại — 0 xung đột mới, bộ đếm BẮT ĐẦU

- **Kết quả: 0 xung đột mới (C-60+ = không có)** + **GIẢI QUYẾT [CHƯA XN] S1** (nhất quán với Ricks — không phải xung đột: bóng hiện 77–100% trong mọi beat bóng, trên floor 60%) + **C-59 còn đứng** (spot-check độc lập khớp pass 16) + mở rộng phạm vi C-54/C-56 sang tier Full, C-55 chỉ Lite (không đếm mới) + Demucs KHÔNG thử lại.

### 29.1. (b) S1 với prop nhỏ — GIẢI QUYẾT, nhất quán với Ricks (không phải xung đột)
- Phương pháp: transcribe lại Ancient Jar bằng faster-whisper base, word_timestamps=True (model local `pass6/fw-base`, 235 từ — khớp pass 6) → định nghĩa 5 beat bóng theo câu (start_word/end_word như beats.json): B0 "put a bronze ball in a dragon's mouth" (0,14–2,1s); B1 "each holding a ball over a frog's open mouth" (10,96–13,1s); B2 "Weeks later, a ball fell, but nothing happened" (17,72–19,12s); B3 "a ball dropped. Then another, then all eight at once" (33,94–36,7s); B4 "The rod snapped the dragon's jaw open, and the ball dropped" (55,24–57,8s). Đếm bóng hiện/khung ở 10fps bằng mắt trên 5 contact sheet (`pass17/sheet_b0/b1/b2/b3/b1desc.png`) + phóng to frame gốc các khung mơ hồ (f038–f050 cửa sổ B2; f013–f030 cửa sổ B4; crop miệng rồng f041/f042/f044; f020/f028 phóng to xác nhận bóng trong miệng). Script sàng lọc `pass17/ball_detect.py` (detector màu HSV bắt cả rồng vàng/đuốc nên KHÔNG dùng làm số chính), transcript word-level `pass17/aj_words.json`.
- Kết quả (tỉ lệ khung có bóng / tổng khung beat): B0 **20/20 = 100%** (close-up mõm rồng, bóng trong miệng mọi khung); B1 **19–22/22 = 86–100%** (bóng trong miệng rồng trước, chỉ mơ hồ 3 khung cuối khi rồng ra khỏi mép khung); B2 **10–11/13 = 77–85%** (f038 ban công hoàng đế KHÔNG bóng; f039 dissolve KHÔNG rõ; f040–f050 bóng dưới miệng rồng — xác nhận bằng crop phóng to); B3 **26/28 = 93%** (chỉ f027–f028 chạy về cổng KHÔNG bóng); B4 **22/27 = 81%** (f013–f017 trong bình/đầu rồng mới vào KHÔNG bóng; f018–f039 bóng trong miệng rồi rơi — xác nhận f020/f028 phóng to).
- Kết luận: mọi beat bóng đều **trên floor S1 60%** (thấp nhất B2 77%) — S1 NHẤT QUÁN với Ricks, không phải xung đột. Lưu ý biên phương pháp: nếu định nghĩa beat rộng theo segment (cả câu dài qua hard cut: 0–4,68s → 45%; 33,84–39,04s → 52%; 54,08–59,04s → 46%) thì S1 sẽ fail — nhưng các span đó qua hard cut và đổi hẳn ý visual (close-up rồng → hoàng đế; bình → chạy về cổng; trong bình → dissolve kim tự tháp) nên không phải định nghĩa beat hợp lệ (beat căn theo shot/ý visual). Ghi rõ để pass sau không đo lại sai.

### 29.2. (a) Rà lại C-59 — còn đứng (spot-check độc lập)
- Đo lại bóng lớn nhất ở close-up f020 (1,9s) bằng mắt: bóng ~48–55px cao trên khung 640px = **8,4–8,6%** < floor 12% — khớp pass 16 (48×54px = 8,4%). Lưu ý: mask HSV tự động gộp bóng với vàng rồng → 65×70px = 10,9% (vẫn < 12%) — số mask là chặn trên, số mắt (bóng riêng) mới là số đúng. Logic S2: S1 đã pass nên S2 áp dụng và flag S2_TINY — nhất quán với C-59.

### 29.3. (c) Đọc nốt code — không xung đột mới; mở rộng phạm vi C-54/C-55/C-56 (không đếm mới)
- `stickman_rig.mjs` (763 dòng): không consumer nào trong src/ + tools/ (grep `stickman_rig|mouths` = 0 ngoài chính file) — tool rời, đọc `spec.mouths[frameIdx]` đổi miệng theo lời thoại — cùng họ C-56, đã ghi ở §28.4 (playbook:123 + 09:54), không đếm mới.
- `voice_lipsync.py`: vẫn dormant (chỉ tự nhắc tới chính nó) — không đếm mới.
- `chars_full/` (tier Full): **C-54 mở rộng sang Full** (`chars_full/charparts.ts:734-735`, code catchlight dot/wide giống hệt Lite); **C-56 mở rộng sang Full** (`chars_full/charparts.ts:787,794` talkOpen + `chars_full/rig.tsx:354` viseme + `:367` talk); **C-55 chỉ Lite** — cel band mặt ở Full TẮT qua `dynBand`/`FACE_DYN=true` (`chars_full/charparts.ts:325,631` "FACE-AGENT: off (dynamic face light)") — Full thay bằng faceLight động (vấn đề riêng của nó là fChinK sai ~17 L*, đã ghi ở §24.5). Cả ba đều là mở rộng phạm vi, không đếm thành C mới.
- `.agents/rules/` (đường dẫn đúng ở root repo `vak-check/.agents/rules/`): grep `must_show|S1|S2_TINY|60%|0.12` = 0; whitelist 3 overlay nhắc lại ở `pvm-style.md:9` (instance thứ ba của C-57, không đếm mới); `pvm-production.md:7` quy tắc beats.json (không ngưỡng số); `:10` cổng gates S1–S9 (không ngưỡng số). Không xung đột mới.
- `tools/` còn lại: `fetch_cc0_*.py` (fetcher CC0, chỉ policy license), `restore_models.py`, `typecheck_all.ts` (chạy tsc mọi video), `stay_awake_while_rendering.ps1` (chống sleep Windows) — không claim nào về Ricks. Không xung đột mới.
- `beats.json` chỉ tồn tại ở `_template_*` + `v2_*`, KHÔNG có ở video 02–06 (S1/S2 hiện không enforce được cho video sản xuất — đã biết từ probe pass 12 với beatsFile null, không đếm mới).

### 29.4. (d) Demucs — KHÔNG thử lại; tỉ lệ BGM/lời vẫn [CHƯA XN]
- Theo đúng giới hạn nhiệm vụ: không thử lại Demucs (cần phê duyệt riêng của user; options widget sau pass 10 vẫn chưa được trả lời). Tỉ lệ BGM/lời chính xác **vẫn [CHƯA XN]**; ước tính gián tiếp pass 9 (BGM ≈ −25dB, ~8dB dưới giọng) vẫn đứng.

### 29.5. Kết luận quy tắc dừng
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). Pass 11: 5 mới (C-48 → C-52). Pass 12: 1 mới (C-53). Pass 13: 3 mới (C-54 → C-56). Pass 14: 0 mới. Pass 15: 2 mới (C-57 → C-58). Pass 16: 1 mới (C-59). **Pass 17: 0 mới.**
- **Quy tắc dừng CHƯA đạt — bộ đếm BẮT ĐẦU** (pass 17 = 0, lượt 0 đầu tiên) — cần **pass 18 = 0** nữa mới đủ hai lượt liên tiếp để chốt danh sách. Danh sách hiện **59 xung đột (C-1 → C-59)**.
- Pass 18 nên tập trung: (a) lượt xác nhận cuối — quét lại toàn bộ checklist + repo theo hướng chưa làm (nếu còn); rà lại C-59/S1 sau khi xử lý; (b) thử lại Demucs với TMPDIR nếu được phê duyệt.

## 30. Pass 18 (12/12/2026): lượt xác nhận cuối — 0 xung đột mới, DANH SÁCH CHỐT (59 xung đột C-1 → C-59)

- **Kết quả: 0 xung đột mới (C-60+ = không có)** + **GIẢI QUYẾT MỘT PHẦN [CHƯA XN] tỉ lệ BGM/lời** (aud.json — xem §30.4) + **mở rộng phạm vi C-45** (l01 bản b, v2, s03–s06 — xem §30.1) + **mở rộng phạm vi C-38/C-31** (l01/s03–s06 toàn hard cut, 0 `TRANSITIONS`, 0 `dof:`; v2 có `TRANSITIONS` wipe/time_skip, 0 dissolve — xem §30.2) + **C-47 càng vững** (scripts.txt: 39,5% câu trong 8–16 từ trên 263 câu — xem §30.3) + **spot-check 6 đáp án đã chốt đều khớp** (§30.5) + **S1/B4 xác nhận lại bằng mắt, khớp pass 17 chính xác** (§30.6) + Demucs KHÔNG thử lại.
- Repo HEAD vẫn `428067e` (11/12/2026); `git status` chỉ có `M animated-shorts-kit/code/package-lock.json` (từ pass 6). Không file nào trong repo thay đổi từ pass 17 → mọi đáp án đã chốt vẫn nguyên.

### 30.1. (a) Quét file chưa từng mở — danh sách đã đọc hết + phân phối CAPS/tốc độ mọi timeline còn lại
- Kiểm kê clone: **21.459 file** tổng cộng; **1.191 file** (trừ `.git`/`node_modules`): `animated-shorts-kit/code` 571, `rick-style-short/kit` 502, `reference` 65, `references` 18, `sets` 6, `.agents/rules` 5, `library` 3. Sau pass 18, **không còn file nguồn nào trong clone chưa từng mở** (trừ: `reference/celyxi/sheet1–3.jpg` + `detail_frames.jpg` — cùng 1 video với sheet0, không xem riêng; `rick-style-short/kit/rick-match/kit2/*.py` — kit của skill thứ hai, đã cô lập theo C-14, ngoài phạm vi).
- File chưa từng mở đã đọc ở pass 18 (không xung đột mới):
  - `animated-shorts-kit/CATALOG.md` (16,9 KB, SSOT kit/nhân vật/môi trường): 9 kit (harbor, station, classroom, office, livingroom, mystery_village, downtown, grocery, streetcar), 8 máy tạo tham số, style pack `vietnam_modern`/`vietnam_early_20c`, `vn_props.tsx` 14 món, fx (`Transitions` chỉ wipe/time_skip/flashback — nhất quán C-10; `StoryHUD`, `Emotes3D`, `BrandMark3D`). Quy tắc "Nhân vật người que luôn dựng bằng code (không tải model nhân vật 3D)" nhất quán. Không claim số nào trái đáp án đã chốt.
  - `library/characters/CHARACTERS.md` (20 nhân vật gốc; body 1,5–2 đầu; ink `#241726`; mặt `#fdf9f6`; ghi CATALOG.md là SSOT) và `library/environments/ENVIRONMENTS.md` (kit grocery + downtown, flat toon; "vật chính là thứ chi tiết và sáng nhất") — không xung đột mới.
  - `sets/pudding_guy.md` (1999 California, 4 set; tiền cảnh ~20% khung tạo parallax — nhất quán C-20, không nói "mờ"; nhắc "chuẩn Ricks Clips + Celyxi" — xem ghi chú Celyxi ở §30.3) — không xung đột mới.
  - `references/golden/README.md` + 8 still Ricks trong `ricks_ref/` (1 still/video): quy tắc "CHỈ CHỦ KÊNH mới được thêm/thay ảnh chuẩn" (đã biết, không tự thêm). Xem 1 still Railroads 0–3,9s (strip 10fps): engineer mũ sọc/áo xanh frontal, canyon đỏ phẳng, caption "He sawed / gaps / into a / railroad / every 39 / feet. / You / see, / two / companies" (1–2 từ/chunk — nhất quán deep studies), dissolve canyon → đường ray ở 2,0–2,5s (nhất quán dissolve mặc định). Không xung đột mới.
  - `reference/celyxi/sheet0.jpg` — xem §30.3.
  - Dữ liệu nghiên cứu cũ của chính repo (`reference/ricks-study/data/`, Nov 8) — xem §30.3 + §30.4.
- Phân phối CAPS mọi `*/timeline.ts` (đã tính đủ, không cần tính lại):
  - 02: {1:7, 2:7, 3:56} max 3; 03: {1:9, 2:5, 3:9, 4:41}; 04: {1:7, 2:4, 3:6, 4:44}; 05: {1:3, 2:7, 3:5, 4:24}; 06: {1:6, 2:7, 3:2, 4:34}; 01_example: {3:1, 4:1}; _template_short: {2:2, 3:6, 4:7}; _template_long: {2:1, 3:8, 4:6}.
  - l01_c1–c8: **4 từ là đa số** (34–46 trên ~40–52 chunk; vài chunk 5 từ ở c2, c3, c7, c7b). **l01 bản b (c2b/c4b/c6b/c7b — pass 18 tính thêm): 4 từ chiếm 85–94%** (c2b 42/48, c4b 46/49, c6b 39/46, c7b 37/40, max 5 ở c7b).
  - s03: max 12 ({3:1, 4:4, 5:1, 6:4, 7:3, 8:4, 9:3, 11:3, 12:1}); s04: max 7; s05: max 6 (3 từ là đa số 48/65); s06: max 12.
  - v2_l01_c1: {1:4, 2:41, 3:24, 4:3} (2 từ là đa số — tốt nhất); v2_l01_c2 max 14; c3 max 10; c4 max 13; c5 max 11; v2_s01 max 14; v2_s02 max 10.
  - **Kết luận: C-45 MỞ RỘNG** sang l01 (cả bản chính lẫn bản b), v2 (chunk tới 14 từ), s03–s06 (tới 12 từ) — cùng cơ chế pack-to-max, theo quy ước các pass trước (mở rộng phạm vi thì ghi chú, không đếm số C mới).
- Tốc độ token (token/giây ≈ âm tiết/giây với tiếng Việt): 02: 4,33; 03: 4,75; 04: 4,58; 05: 5,24; 06: 4,96; l01: 4,10–4,63; s03: 4,09; s04: 4,00; s05: 3,97; s06: 4,10; v2_l01_c1: 4,48; c2: 5,30; c3: 4,83; c4: 4,76; c5: 5,12; **v2_s01: 5,52 (nhanh nhất mọi video, trên dải 02–06 là 4,60–5,27)** — ghi nhận là quan sát, không đếm C mới (05 ở 5,24–5,27 đã được dung thứ không thành xung đột; không có trần cứng cho tiếng Việt); v2_s02: 4,25.
- Shot size trong takes của l01_c1 + v2_s01 + v2_l01_c1 + v2_s02: FS 8, MCU 7, MS 21, WS 8 (44 keys) — MS là đa số 48%, MCU chỉ 16% → **C-39 KHÔNG mở rộng sang l01/v2** (kết quả âm, có ích).
- s03–s06 chỉ có timeline.ts 12 dòng (timeline tiếng Việt generated, không stage/takes/set; không được đăng ký ở đâu — `Root.tsx` chỉ có 1 composition `Video` duy nhất, chọn video qua env `VIDEO`). s03 END_REAL 42,341s; s04 34,245s; s05 54,196s; s06 59,517s; l01_c1 34,174s; v2_s01 31,527s.

### 30.2. (a) Mở rộng C-38/C-31 sang l01/v2/s03–s06 — không dissolve ở đâu (không đếm mới)
- `Video.tsx:27,286`: `import {Transitions} from '../fx/Transitions'` và `<Transitions cues={(StorySet as any).TRANSITIONS} rt={rt} />` — TRANSITIONS **đã được wire vào render** (không phải export chết). `Root.tsx:1–5`: 1 composition `Video` duy nhất, video chọn bằng env `VIDEO`, 30fps; `Video.tsx:23` import set qua `@story/set`.
- **l01_c1–c8, 02–06, s03–s06: 0 `TRANSITIONS` ở mọi file** (grep toàn bộ các thư mục này = 0) → mọi join đều là hard cut. Số take: l01 5–6 take/video (34–47s → ~8–9 join/phút, ~2× video Ricks cắt nhanh nhất — cùng mức C-38); v2_s02 8 take/50,6s; v2_s01 6 take/31,5s. → **C-38 MỞ RỘNG sang l01 + s03–s06** (toàn hard cut), không đếm mới.
- **v2 (7 video): CÓ `TRANSITIONS` trong `set.tsx`, nhưng chỉ wipe/time_skip, 0 dissolve** (v2_s01: 3 cue [wipe 2, time_skip 1]; v2_s02: 3 [2/1]; v2_l01_c1–c5: 4 cue mỗi video [wipe 2–3, time_skip 1–2]; dissolve 0, flashback 0). v2_s01 có 6 take = 5 join, 3 join có cue → 2 join còn lại vẫn hard cut. → v2 **không** toàn hard cut như 02–06, nhưng **không có dissolve ở đâu** — phần "không dissolve" của C-38/C-10 mở rộng sang v2; wipe ở đây là panel wipe 0,25s (7,5 frame), khác dải sáng quét 3 frame của Ricks (đã có C-24). Không đếm mới.
- **0 `dof:` ở mọi video l01/v2/s03–s06** → **C-31 MỞ RỘNG** (DOF cInf sai + bật mọi shot), không đếm mới.

### 30.3. (a) Dữ liệu nghiên cứu cũ của repo + Celyxi — ghi chú, không xung đột mới
- `reference/ricks-study/data/stats.json` (19 video, Nov 8): cuts 0–5; cam_moving_pct 70,8–93,5% (TB ~82%); cam_speed 34–139 px/s @1080 (= 3,1–12,9%/s); wps 3,35–4,06 (Railroads 3,35 vs pass 6 đo 3,32; Jar 3,62 vs 3,63 — khớp). **Không rule/code nào trong repo trích stats.json** (grep 0) → chênh lệch với deep studies/pass 8 là khác phương pháp đo, không phải xung đột. Ghi chú, không đếm mới.
- `trans.json`: 532 sự kiện dissolve/whip vs 7 cut (98,7%) — nhãn gộp dissolve+whip; số cut 7 mâu thuẫn chính stats.json (35 cut cho cùng 19 video) → không dùng được làm số đo dissolve share; nhất quán với C-25 (máy đếm sai cả hai chiều). Ghi chú, không đếm mới.
- `scripts.txt` (19 script Ricks đầy đủ): **263 câu, chỉ 39,5% nằm trong 8–16 từ** (so với C-47: 58% trên 3 transcript/66 câu), median 14, range 1–140 — có artefact run-on do thiếu dấu chấm cuối câu trong bản ghi (vd run-on 140 từ ở Storm Oil). **Kết luận C-47 ("quy tắc 8–16 từ quá hẹp") càng vững**; số % chính xác phụ thuộc cách tách câu. Không đếm mới.
- `pass2.json` (18 video): caption_y 1224–1352px (63,7–70,4%), caption_h ~280px → nếu y là đỉnh box thì tâm = 71,5–79,4% (median ~75%), nếu y là tâm thì 63,7–70,4% — cả hai đều lệch ~4 điểm so với đáp án chốt 70–71% đo trực tiếp ~900 frame (pass 3); nhưng hình học box mơ hồ (box 280px cao gấp ~4 lần chữ thật ~60–80px, gồm outline/shadow/padding?) và detector đầu không đáng tin (0-heads 18,5–60,4% frame; headW median 5,2–12,2% tính trên mọi frame kể cả WS; p90 outlier 78,5% ở Job) → **không dùng được để bác đáp án chốt**. dof_top_vs_mid 0,04–0,34 nhỏ, nhất quán C-20. Ghi chú, không đếm mới.
- `reference/celyxi/sheet0.jpg` (đã xem): **Celyxi là 1 creator khác, KHÔNG phải Ricks** — video Wild West "The town made an outlaw its sheriff / Billy the Kid", **landscape 16:9**, caption **2–4 từ** ("The town made", "an outlaw its", "wildest cowtown", "the wolf babysit"), nhân vật đứng **3/4 quay mặt vào nhau** (10,0–13,0s), thế giới chi tiết/texture hơn Ricks. Repo chỉ nhắc Celyxi 1 lần trong `sets/pudding_guy.md` ("chuẩn Ricks Clips + Celyxi") — **không có rule nào trong repo đi theo Celyxi**, không đáp án chốt nào bị vi phạm → **không phải xung đột**. Ghi chú: giữ Celyxi ở mức tham khảo nghiên cứu; đừng để thói staging 3/4 và caption 2–4 từ của nó lọt vào rule Ricks. (sheet1–3.jpg + detail_frames.jpg cùng 1 video, không xem riêng.)
- `sfx_desc.json`: mô tả từng clip 0,9s với nhãn AudioSet (Music/Speech...) — chưa dùng để kết luận gì. `reference/mromidev-repo/` trống (chỉ có listing rỗng).

### 30.4. (c) BGM/lời — GIẢI QUYẾT MỘT PHẦN bằng aud.json (không thành xung đột mới)
- **Phát hiện:** `reference/ricks-study/data/aud.json` (19 video Ricks, nghiên cứu Nov 8 của chính repo) đã có sẵn số đo stem-level: **bed_under_voice_db 14,4–23,5, TB 19,0, median 19,8**; voice_lufs −17,1 đến −18,8; bed_lufs −31,8 đến −40,9; sfx_hits 17–74; sfx_per_10s 2,9–13,8; sfx_rel_voice_db_median −6,9 đến −17,0 (median ~−12); gaps>300ms 0–15, max_gap 0–0,98s.
- **So với repo:** luật repo là BGM −15 dB dưới giọng (§8:265; `pvm_voice.py:502,530/538` — `volume=-15dB` lên track BGM + sidechain ducking threshold 0,03/ratio 4/attack 30/release 350). −15 dB nằm ở **đầu ồn của dải Ricks (14,4–23,5)** nhưng **VẪN TRONG DẢI**; ducking khi có lời sẽ đẩy bed hiệu dụng xuống thêm, về phía median 19,8. Hơn nữa −15 dB của repo là **gain áp lên file BGM nguồn, không phải tỉ lệ đo trên mix cuối** — tỉ lệ hiệu dụng còn phụ thuộc mức LUFS của file BGM nguồn, mà **`public/bgm/` không tồn tại trong clone** (chỉ có `fonts/`, `hdri/`, `pbr_textures/`) nên không đo được phía repo. → **Không chứng minh được mâu thuẫn hệ thống → KHÔNG thành xung đột mới (không đếm C-60).**
- **Caveat (ghi rõ):** aud.json **không có nguồn/phương pháp** (grep `aud.json|bed_lufs|bed_under` = 0 ngoài chính file data; không có script nào trong repo sinh ra nó) — có thể là tách stem, chưa biết công cụ; giá trị LUFS tuyệt đối (voice −17,1→−18,8 trong khi master −14) gợi ý đo trên stem đã tách, nên **số chênh lệch (14,4–23,5) mới là số đáng tin, không phải số tuyệt đối**. Ước tính gián tiếp pass 9 trên t3OX (~8 dB dưới giọng) đo **đại lượng khác** (sàn mix momentary dBFS trong khoảng lặng) nên không mâu thuẫn với aud.json; t3OX cũng không nằm trong 19 video của aud.json.
- **SFX (ghi chú, không thành C):** Ricks SFX median ~−12 dB dưới giọng (dải −6,9→−17,0); repo `build_bed` trộn SFX với `vol` mặc định 0,55 (`pvm_voice.py:511`) — nhưng `public/sfx/` cũng không có trong repo nên tỉ lệ hiệu dụng không đo được.
- **Kết luận:** [CHƯA XN] "tỉ lệ BGM/lời chính xác" **giải quyết MỘT PHẦN** — lần đầu có số trực tiếp (bed 14,4–23,5 dB dưới giọng, median 19,8, n=19), thay cho kế hoạch Demucs; **còn mở một nửa**: cần đo tỉ lệ bed-under-voice trên 1 mix VN render thật (bed.wav/voice) để đóng hẳn. Demucs KHÔNG thử lại ở pass 18 (vẫn chờ phê duyệt riêng của user; options widget sau pass 10 chưa được trả lời).

### 30.5. (a) Spot-check 6 đáp án đã chốt — đều khớp (mở lại file:dòng đã trích)
- **C-32** (viền caption 11px): `code/src/engine/render/Video.tsx:187` vẫn `WebkitTextStroke: ${11 * k}px #000` — khớp.
- **C-33** (ASS MarginV=420): `code/tools/gen_ricks_captions.py:9` vẫn ghi "MarginV=420 on 1080x1920" — khớp.
- **C-53** (halo sau lưng nhân vật): `Video.tsx:113–122` vẫn có mesh halo mỗi người (scale [1,7, 2,3, 1], đặt sau lưng 0,12m, `mats.halo.opacity = H.opacity + 0.1 * k`, `LOOK_HALO` không có knob tắt) — khớp.
- **C-10** (Remotion không có dissolve): `code/src/engine/fx/Transitions.tsx` vẫn chỉ `kind: 'wipe' | 'time_skip' | 'flashback'` — khớp.
- **C-6** (GTAO theo mode — đã đóng pass 5): `code/blender/parts/a_lib.py:78` ("legacy --toon mode: keep use_gtao=False") + `:86` (`('use_gtao', PBR_MODE)`); `scene_director.py:230` (`S.eevee.use_gtao = False`); `toon_world.py:347` (`('use_gtao', False)`) — khớp.
- **C-38** (05 không TRANSITIONS): grep `TRANSITIONS` trong `05_sep_nho_5_phut/` và `03_piggly_wiggly_vi/` = 0 — khớp.

### 30.6. (b) Rà lại S1/C-59 bằng mắt trên `pass17/sheet_b3.png` — khớp pass 17 chính xác
- Sheet hiển thị 50 khung @10fps, t=54,0–59,1s (bao phủ cửa sổ B4 55,24–57,8s). Đếm bằng mắt: bóng **hiện ở f018–f039** (bóng trong miệng rồng rồi rơi xuống ếch, rõ nhất f024–f027 bóng vàng rơi, f034–f036 bóng trong miệng ếch), **vắng ở f013–f017** (trong bình/đầu rồng mới vào) và f041–f050 (dissolve kim tự tháp). Cửa sổ B4 (f013–f039, 27 khung): **22/27 = 81%** — khớp đúng số pass 17 (22/27 = 81%). Cửa sổ rộng 54,0–59,1s (50 khung): 24/50 = 48% — khớp caveat pass 17 (định nghĩa rộng 54,08–59,04s → 46%). → **C-59 còn đứng; S1 còn đứng** (beat định nghĩa theo shot/ý visual, không theo segment rộng).
- Quan sát thêm trên cùng sheet: caption 1 từ là chuẩn ("pendulum", "swung", "into", "a rod.", "The rod", "snapped", "the", "dragons", "jaw", "open", "and the", "ball", "dropped.", "One", "meant") — nhất quán deep studies; dissolve vào kim tự tháp ở f041+ — nhất quán dissolve mặc định.

### 30.7. Kết luận quy tắc dừng — DANH SÁCH CHỐT
- Pass 2: 8 mới. Pass 3: 3 mới. Pass 4: 1 mới. Pass 5: 6 mới. Pass 6: 2 mới. Pass 7: 6 mới. Pass 8: 1 mới (C-43). Pass 9: 0 mới. Pass 10: 4 mới (C-44 → C-47). Pass 11: 5 mới (C-48 → C-52). Pass 12: 1 mới (C-53). Pass 13: 3 mới (C-54 → C-56). Pass 14: 0 mới. Pass 15: 2 mới (C-57 → C-58). Pass 16: 1 mới (C-59). Pass 17: 0 mới. **Pass 18: 0 mới.**
- **Quy tắc dừng ĐÃ ĐẠT — DANH SÁCH CHỐT** (pass 17 = 0 VÀ pass 18 = 0, hai lượt kiểm tra đầy đủ liên tiếp không tìm ra xung đột mới). Danh sách cuối **59 xung đột (C-1 → C-59)**. Không còn pass kiểm tra nào theo quy tắc này; việc tiếp theo là xử lý 59 xung đột theo checklist củng cố Antigravity (Phase 0 chờ 4 quyết định của user: Q1 nhịp cắt, Q2 GTAO, Q3 quarantine PBR, Q4 skill thứ hai) và đóng nốt các [CHƯA XN] còn lại: vị trí đỉnh vận tốc (vĩnh viễn [CHƯA XN] — C-13), engine thật của Ricks (không đo được từ pixel), tỉ lệ BGM/lời (còn một nửa — cần đo trên mix VN render thật), vị trí cài checker Beerwerd ngoài repo.


---

# PHẦN B2 — NGUYÊN VĂN: antigravity-ricks-consolidation-checklist.md

> Nguồn: `~/workspace/antigravity-ricks-consolidation-checklist.md` (263 dòng)

# Checklist củng cố skill Ricks Clips — cho Antigravity

**Repo:** `PVM-05/Vietnam-Animated-Kits`, branch `main`, baseline HEAD `428067e` (11/12/2026).
**Mục đích:** củng cố skill + workflow làm video giống @RicksClips3000 nhất, phiên bản tiếng Việt / người Việt.
**Nguyên tắc lớn nhất: CỦNG CỐ, KHÔNG REBUILD.** Engine Remotion/Three.js trong repo đã chạy được (cài được, type-check được, qua gates, render được video mẫu). Không viết lại engine, không xoá code hay tài liệu hiện có. Chỉ thêm phần thiếu, sửa mâu thuẫn, nối checker vào workflow, và chạy một vòng đo thật.
**Cách làm việc:** làm theo phase, mỗi phase xong thì commit riêng (branch đề xuất: `consolidate-ricks-skill`), báo cáo ngắn gọn theo mẫu ở cuối file. Gặp chỗ nào không rõ thì dừng lại và hỏi user, không tự đoán.
**Cập nhật 12/12 sau audit xung đột (báo cáo đầy đủ: `~/workspace/ricks-conflict-audit/CONFLICTS.md`):** playbook §5 đã tự sửa số camera, chỉ dòng 20 còn sai; dàn nhân vật Việt ĐÃ CÓ (19 ID trong charparts.ts) nên Phase 4 đổi thành kiểm chứng thay vì tạo mới; phát hiện mới: Remotion chưa có dissolve (mục 1.8), repo có skill Ricks thứ hai `rick-style-short/` (Q4), PBR vẫn được lệnh bởi rule ưu tiên cao nhất dù playbook đã cấm.

**Cập nhật 12/12 — BẢN v2, danh sách CHỐT (không còn là bản C-1→C-24):** vòng lặp kiểm tra xung đột đã chạy đủ 18 pass và đạt quy tắc dừng — pass 17 = 0 và pass 18 = 0 xung đột mới, hai lượt liên tiếp. **Danh sách cuối: 59 xung đột đã xác minh (C-1 → C-59)**, checklist đầy đủ 1533 dòng tại `~/workspace/ricks-full-checklist/CHECKLIST_FULL_RICKS_VN.md` (§14–§30 ghi C-25→C-59). Repo HEAD vẫn `428067e` (11/12/2026) — chưa có commit sửa nào từ lúc audit, nên mọi xung đột dưới đây vẫn đang mở. Bản này thêm **Phụ lục A (C-25→C-59, có file:dòng + đáp án chốt)** và các mục Phase 2 mới (2.4–2.8) để Antigravity làm thẳng từ file này mà không phải đọc lại checklist 1533 dòng. Phase 0 vẫn CHƯA được user chốt — Q1 đã sửa đề xuất theo hướng nhịp Oct (xem Q1 bên dưới).

## Đầu vào (user cung cấp kèm checklist này)

- File `finn-x-blender-mcp.md` (~1 MB, 15.388 dòng) — nguồn của phần lớn studio Ricks trong repo. Đọc theo section, không đọc cả file một lúc. Số dòng tham khảo: R ~109, G01 ~298, G10 ~2119, G11 ~2337, F07 ~3221.
- Repo public `https://github.com/berlified/video-skills` (chỉ dùng style 1).
- Repo public `https://github.com/Beerwerd/ricks-clips-checker` (HEAD `aecb50e`) — user nói đã cài vào `animated-shorts-kit/code/tools/ricks-clips-checker/`; kiểm chứng lại ở Phase 1.5.
- Repo này đã có sẵn: `animated-shorts-kit/reference/kit-reports/` (7 báo cáo mromidev), `animated-shorts-kit/references/01–06, 08–10`, `animated-shorts-kit/library/`, `animated-shorts-kit/code/src/engine/` (camera, chars, look/ink, render, check gates, tools).

---

## Phase 0 — Quyết định của USER (Antigravity KHÔNG tự quyết 3 mục này)

Bốn mâu thuẫn dưới đây đang tồn tại song song trong repo. **Antigravity không được tự chọn đáp án.** Đề xuất đã ghi sẵn; user chốt bằng cách tick vào ô tương ứng rồi mới làm Phase 2. Nếu user chưa chốt, làm Phase 1 trước, bỏ qua Phase 2.

### Q1. Ngữ pháp camera — chuẩn nào là đúng?
- [ ] **Đề xuất (khuyến nghị, ĐÃ SỬA 12/12 sau FULL_STUDY + pass 2–3): nhịp Oct làm mặc định, nhịp nhanh chỉ ở cao trào.** Video Oct: ~0–1 hard cut/video, ASL ~4,2s, camera di chuyển ~65–80%. Video Nov–Dec cắt nặng: ~4–7 hard cut/video, ASL 2,3–3,2s — nhưng không đồng đều (video 06/12 chỉ có 1 hard cut, dissolve 91%), nên Nov–Dec không phải chuẩn thống nhất. Dissolve là kiểu nối mặc định cả hai kỷ nguyên (~78–88% số join). Bằng chứng: F03 + Beerwerd (dissolve 113/154 điểm nối, hard cut trung vị ~1/video) cho video Oct; nghiên cứu full kênh 35 video animated (FULL_STUDY.md) cho nhịp Nov–Dec. Đây là C-17/C-27 — user vẫn chưa chốt, Antigravity không tự quyết.
- [ ] Chốt nhịp Nov–Dec làm chuẩn hiện tại (4–7 hard cut/video, ASL 2,3–3,2s).
- [ ] Giữ nguyên playbook hiện tại (14–18 hard cut, 2,5–4 giây/shot). *(Không khuyến nghị: sai theo cả hai nguồn đo độc lập — đây là C-1.)*
- [ ] Phương án khác của user: ___

**Lưu ý kèm Q1 — C-13, vị trí đỉnh vận tốc, chốt [CHƯA XN] vĩnh viễn (pass 10):** đỉnh vận tốc biến thiên thật theo từng move (89 move, median ~50%, IQR 40–60%), không phải một hằng số — estimator mới phân biệt được 40% vs 50% sạch trên dữ liệu tổng hợp, nên giới hạn không phải ở estimator. 40% nằm ở biên dưới (phân vị ~25%), 50% là giá trị trung tâm. Repo đang dùng `ricks_ease_40` (đỉnh ~42%) là lựa chọn kỹ thuật chấp nhận được, nhưng không phải giá trị trung tâm. Việc chọn 40% hay 50% làm mặc định là quyết định của user cùng Q1, không phải kết luận đo được.

### Q2. GTAO bật hay tắt?
- [ ] **Đề xuất (khuyến nghị, đã sửa 12/12): THEO MODE — toon thì TẮT, PBR thì BẬT.** GTAO là ambient occlusion của Blender EEVEE (`use_gtao`): làm tối các khe và chỗ tiếp xúc để có chiều sâu. Route toon chuẩn Ricks: `False` — vì Ricks không có kiểu tối SSAO: bóng phải sáng (~50%), có màu, bằng blob shadow + nét ink, không xám bẩn (mromidev lighting.md: "Do not add SSAO"; code toon của repo: `use_gtao=False`, `a_lib.py` giữ False ở toon mode và chỉ bật theo `PBR_MODE`). Route PBR cinematic: `True` (đúng cho realistic) — nhưng route này đã cất sang một bên ở Q3. Riêng AO trong chuỗi post của Three.js/Remotion (bước AO trong K30) là một cái khác, không phải `use_gtao`: bật nhưng SKIP trên mặt trắng (F08: AO làm mặt tím trong đám đông).
- [ ] Tắt hẳn mọi nơi (False).
- [ ] Bật hẳn mọi nơi (True).
- [ ] Phương án khác của user: ___

### Q3. Nhánh Blender PBR xử lý thế nào?
- [ ] **Đề xuất (khuyến nghị): CẤT SANG MỘT BÊN, không xoá.** Look Ricks là mảng màu phẳng vẽ tay (ink ~3 px, blob shadow, không HDRI, không texture ảnh chụp). Nhánh Blender PBR (texture ảnh 2K, HDRI, high-poly, metallic 0,85–0,94) đi ngược look này. Blender chỉ giữ vai trò làm shot hero theo G01/PDF (X-ray, quả cầu, bàn chiến sự, bản đồ, báo chí). Đánh dấu `references/09_BLENDER_EEVEE_PIPELINE.md` là "reference only", gỡ các claim PBR khỏi playbook + SKILL.md. Code `code/blender/` giữ nguyên.
- [ ] Giữ PBR làm route chính song song với Remotion.
- [ ] Xoá hẳn nhánh PBR. *(Không khuyến nghị.)*
- [ ] Phương án khác của user: ___

### Q4. Skill thứ hai `rick-style-short/` xử lý thế nào? (phát hiện audit 12/12)
- [ ] **Đề xuất (khuyến nghị): CẤT SANG MỘT BÊN (quarantine) làm legacy.** Repo đang có hai skill Ricks không nhắc gì tới nhau: `animated-shorts-kit/` (chuẩn) và `rick-style-short/` (riêng: 24fps, thế giới Poly-Haven-textured real-lit = PBR, Windows + Claude desktop). Skill thứ hai đi ngược look phẳng và không được file nào trỏ tới (grep 0 kết quả). Đánh dấu legacy, không xoá.
- [ ] Giữ cả hai, tách rõ phạm vi từng skill.
- [ ] Gộp hai skill làm một.
- [ ] Phương án khác của user: ___

---

## Phase 1 — Làm ngay, không cần chờ quyết định

### 1.1. Sửa SKILL.md để Antigravity tự discover + trỏ đúng tài liệu
- **Ở đâu:** `animated-shorts-kit/SKILL.md` (hiện chỉ 39 dòng) và `.agents/skills/animated-shorts-kit/SKILL.md` (chưa có).
- **Làm gì:**
  - Mở rộng `SKILL.md`: giữ `name: animated-shorts-kit` và trường `description` (đây là trường Antigravity dùng để định tuyến). Thêm mục trỏ tới `animated-shorts-kit/reference/kit-reports/` (7 báo cáo mromidev — hiện SKILL.md không trỏ tới nên agent có thể không đọc), `animated-shorts-kit/references/01–08`, và `animated-shorts-kit/code/tools/ricks-clips-checker/research/` (dữ liệu đo Beerwerd).
  - Ghi rõ trong SKILL.md: look chuẩn là billboard card 2D trong thế giới 3D low-poly phẳng (không phải PBR), caption tiếng Việt 1–3 từ bắt buộc có, giọng chuẩn Bắc.
  - Tạo `.agents/skills/animated-shorts-kit/SKILL.md` với nội dung **giống hệt** bản trên (copy, không viết lại), kèm dòng ghi chú ở đầu file rằng bản chính nằm ở `animated-shorts-kit/SKILL.md` và hai bản phải đồng bộ.
- **Nghiệm thu:** hai file tồn tại, `diff` giữa chúng trống; `SKILL.md` có nhắc tới `kit-reports` và `references/01`–`08`; Antigravity mở session mới thấy được skill (ghi lại bằng chứng).

### 1.2. Thêm file 07_BASIC_LIGHT.md còn thiếu
- **Ở đâu:** `animated-shorts-kit/references/07_BASIC_LIGHT.md` (hiện repo có 01–06 và 08, thiếu đúng 07).
- **Làm gì:** trích **nguyên văn** section F07 trong `finn-x-blender-mcp.md` (quanh dòng 3221, tới trước F08 ~dòng 3234 — kiểm tra header thực tế, lấy đúng section). Nội dung: một key sun trước-bên ~40° lên, warm key + cool fill, không crush black, mặt trắng đọc được. Thêm dòng đầu file theo đúng phong cách các file reference khác ("Study only...").
- **Nghiệm thu:** file tồn tại, nội dung khớp F07, thư mục `references/` giờ đủ 01–08.

### 1.3. Trích phương pháp R (reference-first) thành file riêng
- **Ở đâu:** `animated-shorts-kit/references/00_METHOD.md` (file mới).
- **Làm gì:** trích section R trong `finn-x-blender-mcp.md` (quanh dòng 109): phương pháp "agree on a picture first, build to that picture, prove it with one frame, then render" — duyệt frame mẫu trước, viết shot brief, dựng theo đúng frame đó, chứng minh bằng 1 frame test, rồi mới render full. Viết thêm một mẫu shot brief ngắn (dưới 20 dòng) theo đúng phương pháp này, dùng ví dụ video 03.
- **Nghiệm thu:** file tồn tại, có đủ 4 bước (frame mẫu → shot brief → 1 frame test → render) + mẫu shot brief.

### 1.4. Trích G01 + G10/G11 thành file reference
- **Ở đâu:** `animated-shorts-kit/references/11_BLENDER_PLAYBOOK.md` (G01, quanh dòng 298) và `animated-shorts-kit/references/12_GUIDES.md` (G10 quanh dòng 2119 + G11 quanh dòng 2337).
- **Làm gì:** trích **nguyên văn** từng section (kiểm tra header thực tế, lấy đúng section, không tóm tắt, không diễn giải lại). G01 là playbook Blender (house rules, cấm tự model hero animal/person/hand, shot câm). G10/G11 là technique handbook + triage guide.
- **Nghiệm thu:** hai file tồn tại, nội dung khớp đúng section gốc.

### 1.5. Nối checker Beerwerd vào workflow + Việt hoá phần cần thiết
- **Ở đâu:** `animated-shorts-kit/code/tools/ricks-clips-checker/`.
- **Làm gì:**
  - Kiểm chứng cài đặt: thư mục phải có `SKILL.md`, `scripts/` (measure.py, compare.py, patterns.py, motion_lib.py, reference.py, transcribe.py), `research/` (registry + data CSV). Nếu trống (như bản clone GitHub HEAD 428067e), cài lại từ `https://github.com/Beerwerd/ricks-clips-checker` (HEAD `aecb50e`), rồi chạy `pip install -r requirements.txt` (numpy, scipy, pandas, Pillow) và kiểm tra ffmpeg/ffprobe có sẵn. Whisper là tuỳ chọn (nặng, cần torch) — chưa cài ở bước này.
  - Việt hoá tối thiểu, **không phá bản gốc tiếng Anh**: thêm tham số `--language` cho `scripts/transcribe.py` (hiện ghim `language='en'`; mặc định `en`, truyền `vi` cho video Việt). Ghi chú vào workflow: ngưỡng tốc độ lời tiếng Anh (201–235 từ/phút) KHÔNG áp dụng cho tiếng Việt; dùng tốc độ âm tiết ~4,9 âm tiết/giây (theo `learnings.md`).
  - Ghi chú rõ trong workflow: Beerwerd **không check caption** (9 pattern caption bị bỏ qua) — caption tiếng Việt vẫn check bằng `code/tools/gen_ricks_captions.py` + kiểm tra mắt.
  - Viết một đoạn ngắn (10–15 dòng) vào `animated-shorts-kit/SKILL.md` hoặc `learnings.md`: sau mỗi lần render, chạy checker như thế nào (lệnh mẫu ở Phase 3.2) và truyền `--shots` từ timeline Remotion (không để detector tự đoán, vì nó hay gộp dissolve dài và tách whip nhanh).
- **Nghiệm thu:** `python3 scripts/measure.py --help` chạy được; chạy thử measure + compare lên một video test bất kỳ và ra được `report.md` (dùng video test có sẵn hoặc shot render từ 01_example).

### 1.6. Trích phần dùng được của berlified style 1
- **Ở đâu:** `animated-shorts-kit/references/13_BERLIFIED_STYLE1.md` (file mới, viết bằng tiếng Việt).
- **Làm gì:** từ repo `https://github.com/berlified/video-skills`, style 1 (Illustrated Survival Story) — trích: bảng beat (hook → context → risk/warning → explanation bằng bản đồ → demonstration → consequence → summary → tease PART 2), ngữ pháp bản đồ/diagram top-down, thẻ cảnh báo đỏ/trắng. Ghi rõ: style 2 (fitness) và style 3 (PBR 3D) KHÔNG dùng cho Ricks. Nguồn này không có số đo — chỉ lấy cấu trúc, số đo vẫn lấy từ finn/mromidev/Beerwerd.
- **Nghiệm thu:** file tồn tại, có đủ bảng beat + map grammar + warning card, có dòng ghi rõ style 2–3 không dùng.

### 1.7. Kiểm chứng dissolve thật có chạy được trong render không
- **Ở đâu:** `animated-shorts-kit/code/src/engine/fx/Transitions.tsx`, video mẫu `videos/01_example` hoặc `videos/_template_short`.
- **Làm gì:** đọc `Transitions.tsx`, xác nhận có cross-dissolve 3–6 frame giữa 2 scene. Render một video test 2 scene và kiểm chứng có dissolve thật (xem frame hoặc chạy checker: `transitions.csv` phải ghi nhận dissolve). Lưu ý: finn ghi short parking-meter v4 vẫn thiếu dissolve thật vì cần render 2 scene — đây đúng là điểm cần kiểm chứng.
- **Nghiệm thu:** có bằng chứng (frame hoặc `transitions.csv`) của ít nhất một dissolve thật. Nếu chưa có, **không tự mở rộng scope** — báo lại thành task riêng kèm ước lượng, để user quyết.

### 1.8. Kiểm chứng dissolve trong engine Remotion (phát hiện audit 12/12 — QUAN TRỌNG)
- **Ở đâu:** `animated-shorts-kit/code/src/engine/fx/Transitions.tsx` (hiện chỉ có `wipe | time_skip | flashback`, nối vào render ở `render/Video.tsx:286`); dissolve thật chỉ có ở nhánh Blender (`code/blender/parts/scene_director.py:553-581`, mặc định 4f).
- **Làm gì:** xác nhận Remotion hiện nối shot bằng hard cut (ngược F03: dissolve là mặc định). Implement cross-dissolve 3–6 frame cho Remotion; nếu việc này lớn thì báo lại thành task riêng kèm ước lượng để user quyết — không tự mở rộng scope. Kiểm chứng bằng render test 2 scene + `transitions.csv` của checker.
- **Nghiệm thu:** có bằng chứng dissolve thật trong render Remotion, hoặc task riêng đã được báo cáo.

---

## Phase 2 — Làm sau khi user chốt Phase 0 (không làm trước)

### 2.1. Sửa số camera trong playbook theo Q1
- **Ở đâu:** `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md` và bất kỳ file nào khác còn ghi số camera cũ (tìm bằng grep `hard cut`, `cắt gắt`, `14–18`).
- **Làm gì (nếu Q1 chốt theo đề xuất):** thay "14–18 shot cắt gắt 2,5–4 giây/shot" bằng số F03: ~1 hard cut/video, ~13 cross-dissolve 3–6 frame, ASL ~4,2 giây, camera di chuyển ~77% thời gian, push-in 53%, đỉnh vận tốc ~40% move. Ghi nguồn (F03 + Beerwerd videos.csv: dissolve 113/154).
- **Nghiệm thu:** grep không còn thấy claim "14–18 hard cut" nào; số trong playbook khớp F03.

### 2.2. Chốt GTAO theo Q2
- **Ở đâu:** `animated-shorts-kit/SKILL.md` và `.agents/rules/pvm-style.md`.
- **Làm gì (nếu Q2 chốt theo đề xuất):** ghi rõ luật theo mode vào cả hai file: route toon (chuẩn Ricks) `use_gtao=False`; route PBR (đã quarantine ở Q3) `use_gtao=True`. `SKILL.md` hiện đã đúng cho route toon — chỉ cần thêm câu "chỉ bật trong route PBR". `pvm-style.md` ghi "bật EEVEE Raytracing GTAO" trong ngữ cảnh PBR — thêm câu "chỉ áp dụng route PBR, route toon giữ False". Riêng AO trong chuỗi post Three.js/Remotion: kiểm tra code có skip AO trên mặt trắng không (theo F08); nếu chưa, ghi thành bug follow-up, không tự sửa render ở bước này.
- **Nghiệm thu:** hai file đều ghi luật theo mode, không còn một giá trị duy nhất gây nhầm; luật skip mặt của AO post-chain được ghi rõ.

### 2.3. Cất nhánh PBR sang một bên theo Q3
- **Ở đâu:** `animated-shorts-kit/references/09_BLENDER_EEVEE_PIPELINE.md`, `10_RICKSCLIPS_PLAYBOOK.md`, `SKILL.md`.
- **Làm gì (nếu Q3 chốt theo đề xuất):** thêm dòng đầu file 09: "Reference only — KHÔNG phải route Ricks". Gỡ các claim PBR khỏi playbook + SKILL.md (texture ảnh chụp 2K, HDRI, high-poly Poly Haven, metallic 0,85–0,94), thay bằng spec look phẳng (mảng màu phẳng vẽ tay, ink ~3 px, blob shadow, không HDRI). **Không xoá** `code/blender/` hay file 09. Ghi rõ vai trò còn lại của Blender: shot hero theo G01/PDF (X-ray, quả cầu, bàn chiến sự, bản đồ, báo chí).
- **Nghiệm thu:** grep `metallic 0.8`, `HDRI`, `PBR` trong playbook + SKILL.md chỉ còn thấy dòng quarantine note; code Blender còn nguyên.

### 2.4. Sửa camera/framing/post theo C-29→C-31, C-36, C-40→C-43, C-53 (code đã kiểm chứng bằng render thật)
- **C-29 + C-36 + C-43 — solver framing fit sai:** bảng SINGLE trong `code/src/engine/camera/camera.ts` đặt đầu quá to; solver fit hộp mũ (`HAT_W`: fedora 1,4; boater 1,32; cloche 1,2; cap 1,15) thay vì mặt, và bỏ qua `SHAPES.w/jaw` nên cùng size vẫn lệch ~8–9,4% theo nhân vật (sep lệch nhiều nhất). Render thật video 05: mặt sep MCU 71,9–73,5% (đo bằng blob, pass 9). **Sửa:** solver fit theo chiều rộng vẽ tối đa của đầu `rx×F` từng nhân vật (tính cả mũ và w/jaw); sau đó sửa bảng SINGLE theo mặt render: MS ~0,17; MCU ~0,3; CU ~0,4; ECU ~0,6–0,8. Lưu ý: phần dư ~+5% của công thức đo đã giải quyết dứt điểm ở pass 11 — cơ chế là `cameraLivingOffset` trong `Video.tsx:36-43` (fovScale sàn 0,965, zoom-in 3,6% + dịch ngang) mà solver không tính; hệ số ×1,05 có cơ chế, không còn là số mò.
- **C-30 — cổng hard cut không enforce:** `qa_motion.py` đo `hard_cuts` nhưng không đặt ngưỡng; `check/*.ts` grep hard cut/dissolve/ASL = 0; video 20 hard cut vẫn pass. **Sửa:** enforce ngưỡng trong `qa_motion.py` và/hoặc `gates.ts`, phân biệt Oct ≤2 và Nov–Dec ≤7 nếu user chốt nhịp đó ở Q1.
- **C-31 — DOF sai + bật mọi shot:** cInf hiệu dụng MS 8,0 (chốt 12–14), FS 5,6 (chốt 8), WS 3,3 (chốt 5); không video nào set `dof:` nên LensBlur bật mọi shot. **Sửa:** sửa bảng DOF, mặc định `dof: 0` cho FS/WS/EWS, chỉ bật DOF ở close-up/macro.
- **C-40/C-41/C-42 — post sai:** bloom threshold 0,92 (chốt 1,0), radius 0,75 (chốt 0,6), intensity 0,33 (chốt 0,5); grain bật 0,035 trong khi đáp án chốt là tắt; grade ngày live gần như identity ở midtone, trong khi curve fitted khớp số đo Ricks nằm chết trong `ink.ts:561` (không file nào import) và `Video.tsx:130` có thêm một curve local thứ ba cũng chết — tổng 3 curve, chỉ 1 đang chạy. **Sửa:** bloom threshold/radius/intensity về 1,0/0,6/0,5, tắt grain, dùng curve grade fitted thay curve identity.
- **C-53 — halo sau lưng nhân vật:** `Video.tsx:113,122` vẽ mặt phẳng glow additive (1,7×2,3m, 0,12m sau lưng từng người), opacity 0,16 ngày / 0,22 hoàng hôn / 0,24 đêm, **không có nút tắt**. Bằng chứng Ricks: nền bình Ancient Jar phẳng trong ±3 điểm luma trên 60px ngay sát đầu; trời Railroads sáng nhất ở giữa hai đầu, hõm trên đầu boss — ngược mẫu halo. **Sửa:** bỏ halo (hoặc `LOOK_HALO.*.opacity = 0` mặc định); tách lớp bằng haze + foreground prop + blob shadow.
- **Nghiệm thu:** render still video 05, đo mặt bằng blob (thr>200) — mặt MCU phải về ~30% thay vì 71,9–73,5%; chạy checker: dissolve xuất hiện, hard cut trong ngưỡng, DOF chỉ ở close-up.

### 2.5. Sửa caption/giọng Việt theo C-32→C-33, C-44→C-45, C-50→C-51
- **C-32/C-33 — caption dày + lệch vị trí (đường ASS):** `Video.tsx` stroke 11px và ASS `Outline=9`, trong khi đáp án chốt ~2–3px; ASS `MarginV=420` đặt tâm caption ~75,9% thay vì đáp án 70–71% (đúng ≈520). Caption in-engine ở 70,3% là đúng — chỉ sửa đường ASS. **Sửa:** `MarginV 420 → ~520`, `Outline 9 → 2–3`, stroke in-engine 11px → ~5px.
- **C-45 — caption chunk 3–4 từ là đa số (HIGH):** đếm trực tiếp CAPS trong `timeline.ts`: video 02 có 80% chunk 3 từ; 4 video Việt có 62–72% chunk **4 từ**. Ricks đo được: 1 từ 65–75%, 2 từ 15–30%, 3 từ hiếm, không bao giờ 4+. Cơ chế 2 lớp: timeline 03–06 đã stale (chunker hiện tại chỉ cho tối đa 3 từ, file được sinh bởi bản cũ) + thuật toán pack-to-max nhồi tới trần. **Sửa:** regenerate timeline 03–06 bằng chunker hiện tại, rồi đổi luật chia (mặc định 1 từ, 2 từ ở ranh giới cụm từ) — chỉ hạ trần không đủ, vì video 02 vẫn 80% chunk 3 từ. Lưu ý: claim pass 7 "chunk max 3: đúng" là sai (đọc nhầm khoảng bao gồm [a,b]). Pass 18 mở rộng: C-45 bao phủ cả l01 (4 từ là đa số, bản b 85–94%), v2 (chunk tới 14 từ), s03–s06 (tới 12 từ).
- **C-44 — video 02 đọc quá nhanh:** 189 từ / 43,64s = **4,33 từ/giây**, vượt cả F02 (3,3–3,8) lẫn mọi video Ricks đã đo (3,32 / 3,63). **Sửa:** giảm nhịp đọc video 02 về 3,3–3,8 từ/giây.
- **C-50 — ASS caption pop-in:** `gen_ricks_captions.py:107-108` gắn scale 94→100%/70ms cho mọi chunk, ngược đáp án "hard swap" và ngược đường in-engine (comment ghi 96% nhưng code ghi 94%). **Sửa:** bỏ `fx` pop-in khỏi ASS.
- **C-51 — estimate timeline sai nhịp Việt:** `estimate_timeline.py:18` mặc định 6,1 âm tiết/giây (đếm kiểu tiếng Anh), nhanh hơn giọng Việt chốt ~4,9 khoảng 24% → timeline ước lượng ngắn hơn giọng thật ~20%. **Sửa:** mặc định 4,9 cho kịch bản Việt (hoặc tham số ngôn ngữ: `vi` = 4,9, `en` = 6,1).
- **Nghiệm thu:** đếm lại CAPS mọi video — 1 từ phải là đa số; ASS render ra caption tâm ~70–71%, viền ~2–3px, đổi tức thì.

### 2.6. Sửa mặt nhân vật theo C-54→C-56 (cả tier Lite và Full)
- **C-54 — catchlight trong mắt:** `charparts.ts:686-687` vẽ chấm trắng `#fff` trong con ngươi ở mắt 'wide'/'dot' (7/16 biểu cảm, 13 lần gán trong `05/stage.ts`), ngược luật "không catchlight". Crop mắt phóng 6× trên still video 05 thấy rõ. Ngoại lệ duy nhất của Ricks là hero moment sniper uvpU0 với mặt shaded không phẳng — repo dùng catchlight thường xuyên trên mặt trắng phẳng. **Sửa:** bỏ chấm `#fff` trong `eyesTex` 'wide'/'dot'. Lưu ý pass 17: C-54 cũng có ở tier Full (`chars_full/charparts.ts:734-735`).
- **C-55 — cel band làm vành mặt tối gấp đôi Ricks:** `charparts.ts:589` `celBand(..., '#ebe7ee')` làm vành mặt tối −2,9 đến −3,4 L* so với rim Ricks −0,5 đến −1,7 L*. Luật repo "~14% gradient bên" (§5 dòng 206) tự thân đã cao hơn số đo Ricks ~7 lần — sửa dòng đó hoặc bỏ band. **Sửa:** bỏ/nhạt cel band mặt về mức rim Ricks. Lưu ý: C-55 chỉ ở Lite (cel band mặt ở Full đã tắt, thay bằng faceLight động — nhưng Full có vấn đề riêng: `fChinK` cho hệ số 0,43× ở đáy cằm, L* ~61 so với đo ~78, sai ~17 L* — không dùng Full nguyên trạng với `REMOTION_LOOK=full`).
- **C-56 — miệng flap 10Hz khi nói:** `rig.tsx:353-366` `viseme()` đổi M/A/E/O mỗi 3 frame, miệng mở ~75% frame lúc nói — ngược luật "không đổi miệng theo lời thoại". Đã xác nhận bằng số đo trực tiếp: miệng Ricks đứng yên trong lúc nói ở 30fps trên 2 video độc lập (Railroads 210 frame, Ancient Jar 80 frame coherent), chỉ đổi khi swap cả mặt. **Sửa:** bỏ viseme flap, giữ miệng theo EXPR, chỉ swap khi đổi biểu cảm. Lưu ý: playbook:123 + 09:54 cũng kê đơn lip-sync ("chỉ đổi dáng miệng") và `stickman_rig.mjs` cùng họ — sửa cả đơn kê đó, không chỉ `viseme()` ở rig.tsx; C-56 cũng có ở tier Full.
- **Nghiệm thu:** render still video 05, crop mắt/mặt kiểm tra — không còn chấm trắng, vành mặt trong ±1,7 L*, miệng không đổi giữa các frame thoại liên tiếp.

### 2.7. Sửa luật câu chuyện/gates theo C-46→C-49, C-52, C-57→C-59
- **C-46 + C-48 — chẩn đoán flop sai + cấm tiêu đề oan:** `learnings.md:54` + playbook:31 cấm tuyệt đối video "giải thích sách giáo khoa <40s" và `pvm-publishing.md:3` cấm mẫu tiêu đề "Khoa học đằng sau...". Transcribe toàn văn cho thấy cả CJ (31s, "The Science Behind Slot Machines") lẫn _sUAX (35s) đều đúng công thức Ricks (hook + leo thang + payoff), không phải kiểu sách giáo khoa. **Sửa:** bỏ cả hai lệnh cấm tuyệt đối; chỉ cấm khi nội dung thật sự là bài giảng khô (không hook, không cảnh cụ thể, không cú lật).
- **C-47 — quy tắc "câu 8–16 từ" quá hẹp:** câu Ricks trải 3–24 từ, chỉ 58% nằm trong 8–16 (pass 18 đo trên 263 câu trong `scripts.txt`: chỉ 39,5%). **Sửa:** viết lại thành hướng dẫn ("câu thường 8–16 từ; cho phép câu ngắn 3–7 từ làm hook/punchline và câu dài tới ~24 từ khi cần dẫn dắt"), không giữ dạng luật cứng.
- **C-49 — DOF ~1/3 cảnh tái xuất ở file rules:** `pvm-environment-quality.md:8` đòi "~1/3 cảnh bật DOF thật" — đúng con số C-20 đã kết luận sai (DOF thật chỉ 10–25%). **Sửa:** sửa dòng 8 theo C-20.
- **C-52 — cổng S4 ≥3 bối cảnh (HIGH):** `story_thresholds.ts` yêu cầu ≥3 bối cảnh/Short (HARD gate), trong khi Ricks có video chỉ 1 set; tệ hơn, `stage()` của cả 5 video 02–06 đều **không có trường `location`** nên mọi frame bị tính là `'unknown'` — gate báo "chỉ có 1 bối cảnh" cho mọi video. **Sửa:** hạ `minLocationsShort` về 1, đồng thời bổ sung trường `location` vào `Stage` từng video.
- **C-57 — whitelist overlay cấm overlay kể chuyện của Ricks:** `captions.ts:6` chỉ cho 3 overlay (Caption/StoryHUD/Watermark), S7_OVERLAY là HARD — video dùng overlay ngoài whitelist FAIL gates. Ricks dùng dashcam (e9No: "● REC 11/07/2026 06:41:53 AM" + MPH + FRONT 1080P), map-overlay (uvpU0: bản đồ mờ + đường đỏ) và tunnel-vision oval (POV đêm). **Sửa:** mở whitelist thêm các overlay diegetic của Ricks hoặc hạ S7-overlay thành cảnh báo.
- **C-58 — cap S4 repeat 0,25 bị video Ricks thật vượt:** combo dominant của CJ (1 mặt, CU 30–47%) chiếm 11/31 = 35% số frame; đếm chặt nhất vẫn 9/31 = 29% > 25%; PL có take mở đầu ~12s = 31% > 25%. **Sửa:** nâng cap lên ~0,40 hoặc miễn trừ take dài >25% thời lượng.
- **C-59 — floor S2 12% chiều cao:** quả cầu đồng, vật chính của Ancient Jar, chỉ to nhất ~8,4% ngay cả ở close-up (shot thường 3–7%). **Sửa:** hạ floor về ~0,05 hoặc miễn trừ prop "vật nhỏ" (đo bằng độ nhận diện, không phải chiều cao).
- **Nghiệm thu:** chạy `checkStory` thật trên video 05 — không còn lỗi "1 bối cảnh" giả; chạy gates trên video CJ-style (1 set, long take, dashcam overlay) — phải pass.

### 2.8. Sửa 4 video Việt theo C-37→C-39
- **C-37:** `05_sep_nho_5_phut` dài 24,45s, dưới sàn 31s của Ricks; tốc độ đọc 5,27 âm tiết/giây, nhanh nhất trong 4 video Việt. Cấu trúc hoàn chỉnh nên là độ dài tác giả đặt — xem lại độ dài trước khi render lại, không tự kéo dài.
- **C-38 (HIGH):** cả 4 video Việt nối mọi shot bằng hard cut vì không định nghĩa `TRANSITIONS` (tốc độ cắt 9–12/phút, ~2× video Ricks cắt nhanh nhất; 03 có 8 cut, vượt cả gate Nov–Dec ≤7). Pass 18 mở rộng: l01/s03–s06 cũng toàn hard cut; v2 có `TRANSITIONS` nhưng chỉ wipe/time_skip, 0 dissolve. **Sửa:** thêm transitions/dissolve cho 02–06 (sau khi có dissolve Remotion ở mục 1.8/2.4).
- **C-39 (HIGH):** lạm dụng MCU 50–92% keys; mặt render thật 71,9–73,5% (blob, pass 9), vượt trần close-up 47% khoảng 24 điểm. Pass 18: C-39 KHÔNG mở rộng sang l01/v2 (MS là đa số 48%, MCU chỉ 16% — kết quả âm, có ích). **Sửa:** giảm MCU, đưa mặt render về khoảng đáp án (MS ~17%, MCU ~30%).
- **Nghiệm thu:** render lại video 05, đo lại bằng checker + blob — hard cut ≤ gate Q1, mặt MCU ~30%.

---

## Phase 3 — Vòng đo đầu tiên trên video Việt 03 (bằng chứng skill có chạy)

### 3.1. Render video 03 đầy đủ
- **Video:** `animated-shorts-kit/code/src/videos/03_piggly_wiggly_vi` (video tiếng Việt đầu tiên).
- **Làm gì:** `npm install` (nếu cần) → `npm run gates` (phải pass, không render khi gates fail) → `npm run still` kiểm tra vài frame → render full video **trên máy user, không render cloud sandbox** (finn ghi render cloud chậm hơn nhiều). Ghi lại thời gian render + đường dẫn file mp4 output.
- **Nghiệm thu:** file mp4 tồn tại, gates pass (dán output).

### 3.2. Đo bằng checker Beerwerd
- **Làm gì:** lấy danh sách shot starts từ timeline/takes của video 03, rồi chạy:
  - `python3 scripts/measure.py <video-03.mp4> --out gauge-03-piggly-vi --shots <danh-sách-shot-starts>`
  - `python3 scripts/compare.py gauge-03-piggly-vi`
  - (Chưa dùng `--transcribe` ở vòng này trừ khi Whisper đã cài; nếu chưa, ghi rõ script patterns bị skip.)
- **Nghiệm thu:** thư mục `gauge-03-piggly-vi/` có `report.md` + `report.json` + `to_judge.md`.

### 3.3. Chấm bằng mắt các pattern chính
- **Làm gì:** theo `to_judge.md`, chấm các pattern look chính từ stills: nhân vật P061–P075, bối cảnh P066–P072, post P119–P123. Viết `gauge-03-piggly-vi/judged.md`, mỗi pattern một dòng `P0xx | yes/no | thấy gì, ở shot mấy`. Đặt stills cạnh frame gốc Ricks cùng loại shot để so.
- **Nghiệm thu:** `judged.md` tồn tại, mỗi pattern chính đều có verdict + bằng chứng shot.

### 3.4. Sửa 3 khác biệt lớn nhất, render lại, đo lại
- **Làm gì:** lấy 3 khác biệt lớn nhất từ `report.md` ("Differences, biggest first"), sửa, render lại, đo lại. Ghi bảng before/after (số trước → số sau) vào báo cáo Phase 3.
- **Nghiệm thu:** có bảng before/after; không có gate nào tụt; điểm đo không tệ đi.
- **Dừng:** chỉ một vòng sửa trong checklist này. Các vòng sau là follow-up.
- **Cấm:** không chỉnh video để "lừa" số đo. Chính Beerwerd cảnh báo: số đo không thấy nét vẽ/outline/shading/bối cảnh — có bản build từng pass 92% số đo mà đặt cạnh bản gốc vẫn trông như kênh khác. Mắt người (judged.md + so side-by-side với stills Ricks) mới là quyết định cuối.

---

## Phase 4 — Kiểm chứng dàn nhân vật Việt ĐÃ CÓ (follow-up, làm sau Phase 3 hoặc song song)

**Sửa 12/12 sau audit: dàn nhân vật Việt đã tồn tại — KHÔNG tạo mới từ đầu.** 19 ID Việt đã implement trong `code/src/engine/chars/charparts.ts` (Who type :29-30, LOOKS :80-83, SHAPES :129-131): `buoi`, `sonha`, `phap`, `tho_vn`, `bac_tu`, `co_lan`, `ba_nam`, `ong_bay`, `teo`, `bi`, `mai`, `hung`, `lan_anh`, `sep`, `shipper`, `co_giao`, `chu_bv`, `tho_xe`, `pvm_host` — tổng 40 nhân vật. Kits Việt cũng đã có (`vn_props.tsx` 14 món, `vn_architecture.tsx`, `vietnam_modern`/`vietnam_early_20c`).
- **Làm gì:** kiểm chứng từng nhân vật Việt render đúng luật L01 (đầu trắng `#fdf9f6`, ink `#241726`, body 1,5–2 đầu, tay chân stick) bằng `npm run still` + contact sheet; kiểm tra video 04–06 có thực sự dùng các nhân vật này không; liệt kê nhân vật/bối cảnh còn thiếu cho từng video (nếu thiếu mới tạo thêm theo phương pháp L01, user chốt danh sách).
- **Nghiệm thu:** stills + contact sheet của 19 nhân vật tồn tại; danh sách thiếu sót (nếu có) được ghi rõ.

---

## Phụ lục A — Danh sách chốt 59 xung đột (C-1 → C-59)

Nguồn đầy đủ: `~/workspace/ricks-full-checklist/CHECKLIST_FULL_RICKS_VN.md` (1533 dòng, §14–§30). Bảng này chỉ tóm tắt C-25→C-59 (C-1→C-24 đã nằm trong các phase trên và trong audit `~/workspace/ricks-conflict-audit/CONFLICTS.md`); mục sửa chi tiết xem Phase 2.4–2.8.

| # | Mức | Xung đột (một dòng) | Bằng chứng / file |
|---|---|---|---|
| C-25 | HIGH | Số cut máy sai cả hai chiều, không phải trần trên (fRiuA máy 4 < mắt 6; Mine Salting máy 12 < Beerwerd 15; R-mWV máy 8 > mắt 1) | Số cut tuyệt đối chỉ lấy từ mắt kiểm chứng; tỉ lệ dissolve ổn định hơn |
| C-26 | MEDIUM | FULL_STUDY §4.2 gán nhầm 24–26% của medium shot sang close-up | Close-up đo được tới 33–47% |
| C-27 | MEDIUM | Đề xuất nhịp cắt mặc định mâu thuẫn (FULL_STUDY vs C-17) — **chờ user chốt Q1** | Đáp án sửa theo hướng nhịp Oct, nhịp nhanh chỉ ở cao trào |
| C-28 | MEDIUM | Bảng duration playbook đếm sai (bucket 40–48s ghi 6, thực tế 5; vùng vàng ghi 26/35, thực tế 24/35; 3 video không rơi vào bucket nào) | Phần tổng view đã đóng ở pass 7: đo đủ 152/152 video = 492.124.974, playbook 489,7M đã xác nhận (+0,5%); nhưng "16/35 >10M" bị bác (thực tế 15/35) |
| C-29 | HIGH | Bảng SINGLE trong `camera.ts` đặt khung quá chặt — sửa ở pass 6 bằng render thật | Mặt MS render ~37% (46% là hộp mũ); bảng chốt mới theo mặt render: MS ~0,17; MCU ~0,3; CU ~0,4; ECU ~0,6–0,8 |
| C-30 | HIGH | Cổng hard cut không enforce ở đâu (`qa_motion.py` đo không đặt ngưỡng; `check/*.ts` grep = 0) | Video 20 hard cut vẫn pass |
| C-31 | MEDIUM | DOF cInf sai + bật mọi shot (MS 8,0 vs chốt 12–14; không video nào set `dof:`) | Xem Phase 2.4 |
| C-32 | MEDIUM | Viền caption dày 2–4 lần (`WebkitTextStroke: 11px`, ASS `Outline=9` vs chốt ~2–3px) | Xem Phase 2.5 |
| C-33 | MEDIUM | ASS `MarginV=420` đặt caption ~75,9% vs đáp án 70–71% (đúng ≈520); checklist §7.1 từng ghi 420 — tự mâu thuẫn | Caption in-engine 70,3% là đúng |
| C-34 | LOW | Ink nhân vật 2,8% head width, dày hơn số đo | Ink hình học qua InkPass đúng; chỉ ink trên texture nhân vật dày |
| C-35 | MEDIUM | Quy tắc "dài >70s → tụt view" bị dữ liệu bác ("Every Memory Has a Price" 78s có 652.851 view) | Pass 9 giải quyết nguyên nhân: video hư cấu duy nhất trong 35 + kết buồn duy nhất + tiêu đề trừu tượng duy nhất; engagement lại cao nên là lỗi reach, không phải khán giả từ chối |
| C-36 | HIGH | Cùng size, mặt render to nhỏ khác nhau tùy mũ (solver fit hộp mũ) | `HAT_W`: fedora 1,4; boater 1,32; cloche 1,2; cap 1,15; 1,08 là sàn cho nhân vật không mũ |
| C-37 | MEDIUM | Video 05 dài 24,45s, dưới sàn 31s của Ricks; đọc 5,27 âm tiết/giây, nhanh nhất 4 video Việt | Cấu trúc hoàn chỉnh — độ dài tác giả đặt |
| C-38 | HIGH | 4 video Việt nối mọi shot bằng hard cut (không `TRANSITIONS`); tốc độ cắt 9–12/phút, ~2× Ricks nhanh nhất | Pass 18 mở rộng sang l01/s03–s06; v2 có TRANSITIONS nhưng 0 dissolve |
| C-39 | HIGH | Lạm dụng MCU 50–92% keys; mặt render thật 71,9–73,5%, vượt trần close-up 47% | Đo blob pass 9; pass 18: không mở rộng sang l01/v2 |
| C-40 | LOW | Bloom threshold 0,92 < 1,0, radius 0,75 > 0,6, intensity 0,33 | Chốt mromidev: 1,0 / 0,6 / 0,5 |
| C-41 | LOW | Grain bật 0,035 trong khi đáp án chốt "grain tắt" | — |
| C-42 | MEDIUM | Grade ngày live gần như identity ở midtone; curve fitted khớp số đo Ricks nằm chết trong code | `ink.ts:561` không file nào import; `Video.tsx:130` có curve local thứ ba cũng chết |
| C-43 | HIGH | Solver không tính `SHAPES.w/jaw` — cùng size vẫn lệch ~8% theo nhân vật dù không đội mũ | Render video 05: sep MCU 70,6%/72,4% (scanline) = 71,9%/73,5% (blob); phần dư ~+5% đã giải quyết: `cameraLivingOffset` (pass 11, xác nhận pass 12) |
| C-44 | MEDIUM | Video 02 đọc 4,33 từ/giây, vượt F02 (3,3–3,8) lẫn mọi video Ricks đã đo (3,32 / 3,63) | `02/timeline.ts`: 189 từ / 43,64s |
| C-45 | HIGH | Caption chunk 3–4 từ là đa số ở cả 5 video repo (02: 80% chunk 3 từ; 03–06: 62–72% chunk 4 từ) | Ricks: 1 từ 65–75%, không bao giờ 4+; pass 18 mở rộng sang l01/v2/s03–s06 (tới 14 từ) |
| C-46 | MEDIUM | Lệnh cấm "giải thích sách giáo khoa <40s" dựa trên chẩn đoán sai (CJ + _sUAX đều đúng công thức Ricks) | Transcribe toàn văn pass 10 |
| C-47 | LOW | Quy tắc "câu 8–16 từ" quá hẹp (câu Ricks 3–24 từ, chỉ 58% trong khoảng; 263 câu: 39,5%) | Xem Phase 2.7 |
| C-48 | MEDIUM | `pvm-publishing.md:3` cấm mẫu tiêu đề "Khoa học đằng sau..." trong khi chính Ricks dùng ("The Science Behind Slot Machines") | C-46 đã xác lập video đó đúng công thức Ricks |
| C-49 | MEDIUM | `pvm-environment-quality.md:8` đòi DOF ~1/3 cảnh — đúng lỗi C-20 đã giết | Xem Phase 2.7 |
| C-50 | LOW | ASS caption pop-in scale 94→100%/70ms mọi chunk, ngược đáp án "hard swap" | `gen_ricks_captions.py:107-108` (comment ghi 96% nhưng code ghi 94%) |
| C-51 | LOW | `estimate_timeline.py` mặc định 6,1 âm tiết/giây, nhanh hơn giọng Việt chốt ~4,9 khoảng 24% | `estimate_timeline.py:18` |
| C-52 | HIGH | S4 yêu cầu ≥3 bối cảnh/Short (HARD gate) trong khi Ricks có video 1 set; `stage()` của 5 video 02–06 đều không có trường `location` nên mọi frame = `'unknown'` | `story_thresholds.ts:23,33`; `check_story.ts:486`; probe `checkStory` thật trên video 05 |
| C-53 | MEDIUM | Halo phát sáng sau lưng mọi nhân vật, luôn bật, không có trong Ricks | `Video.tsx:113,122`; nền Ricks phẳng ±3 luma sát đầu |
| C-54 | MEDIUM | Mắt 'wide'/'dot' có chấm catchlight trắng, ngược luật "không catchlight" | `charparts.ts:686-687`; 7/16 biểu cảm; cũng có ở tier Full |
| C-55 | LOW | Cel band làm vành mặt tối hơn rim Ricks ~2 lần (−2,9 đến −3,4 L* vs −0,5 đến −1,7 L*) | `charparts.ts:589`; chỉ ở Lite; Full có vấn đề cằm riêng (sai ~17 L*) |
| C-56 | LOW | Miệng flap 10Hz khi nói, ngược luật "không đổi miệng theo lời thoại" | `rig.tsx:353-366`; đã xác nhận bằng đo 30fps trên 2 video độc lập; cũng có ở tier Full + `stickman_rig.mjs` |
| C-57 | MEDIUM | Whitelist S7 chỉ cho 3 overlay, cấm dashcam / map-overlay / tunnel-vision mà Ricks dùng | `captions.ts:6`; S7_OVERLAY là HARD |
| C-58 | MEDIUM | Cap S4 repeat 0,25 bị video Ricks thật vượt (CJ 29–35%; PL take mở đầu ~12s = 31%) | `story_thresholds.ts`; đo 1fps trên CJ, 31 frame |
| C-59 | MEDIUM | S2 floor 12% chiều cao: quả cầu đồng (vật chính Ancient Jar) chỉ to nhất ~8,4% ngay cả ở close-up | Đo blob 48×54px trên 360×640; S1 đã giải quyết (quả cầu hiện 77–100% trong mọi beat, trên floor 60%) |

**Đã đóng trong quá trình kiểm tra (không phải xung đột, không làm lại):** mặt Ricks phẳng là đúng (Lite đúng mặc định, pass 8); tốc độ đọc tiếng Anh 3,32/3,63 từ/giây — Beerwerd đúng (pass 6); tổng view playbook 489,7M đã xác nhận (pass 7); C-6 GTAO theo mode + AO post-chain skip mặt trắng (pass 5); phần dư C-43 đã giải quyết bằng `cameraLivingOffset` (pass 11–12); jitter nhất quán với tham chiếu finn K08 (pass 15); flat-field macro/ground/cookie ±1–2 luma và pool gain 0,08 (~+2–4 luma trên tường) đều trong biến thiên tường Ricks (pass 13); blush không render (`alphaTest: 0.5` giết hoàn toàn, pass 13); S1/S6 nhất quán với Ricks (pass 16–17).

**Còn [CHƯA XN] sau khi chốt (ghi rõ, không tự quyết):** C-13 vị trí đỉnh vận tốc — vĩnh viễn (đỉnh biến thiên thật theo move, median ~50%); engine thật của Ricks (không đo được từ pixel); tỉ lệ BGM/lời — giải quyết một nửa: `aud.json` (nghiên cứu Nov 8 của chính repo, 19 video) đã có bed 14,4–23,5 dB dưới giọng, median 19,8 — repo −15 dB + ducking nằm trong dải, không thành xung đột, nhưng cần đo trên 1 mix VN render thật để đóng hẳn (Demucs chưa thử lại — chờ phê duyệt riêng của user, thử với `TMPDIR=~/workspace` vì /tmp chỉ 512MB); vị trí cài checker Beerwerd ngoài repo (user nói đã cài, clone GitHub vẫn trống).

---

## Danh sách CẤM (không làm trong checklist này)

- Không rebuild engine, không viết lại skill từ đầu, không xoá code hay tài liệu hiện có.
- Không copy frame/sheet của mromidev vào repo public (study-only).
- Không copy script, nhân vật hay shot của Ricks — chỉ rút quy tắc dựng chung + số đo.
- Không tự thêm/thay golden image trong `references/golden/` (chỉ chủ kênh được làm).
- Không đổi voice IDs, không đổi timeline video 02–06 ngoài vòng Phase 3.
- Không push file `.glb`, không dùng model 3D tải sẵn cho nhân vật.
- Không tự quyết 4 mục Phase 0 (Q1–Q4) — chờ user chốt.
- Không render video dài trên cloud sandbox; render trên máy user.

---

## Cách báo cáo lại (sau mỗi phase)

Mỗi phase xong, báo cáo ngắn gồm:
1. Đã đổi file nào (đường dẫn đầy đủ).
2. Bằng chứng kiểm chứng (lệnh đã chạy + output, hoặc "diff trống", hoặc đường dẫn file output).
3. Cái nào chưa xong / bị chặn, và cần user quyết gì.
4. Không báo cáo bằng lời chung chung kiểu "đã xong" mà không có bằng chứng.

**Thứ tự làm:** Phase 1 → (chờ user chốt Phase 0) → Phase 2 → Phase 3 → Phase 4.


---

# PHẦN B3 — NGUYÊN VĂN: FULL_STUDY.md

> Nguồn: `~/workspace/ricks-channel-study/FULL_STUDY.md` (209 dòng)

# FULL STUDY — @RicksClips3000 (toàn kênh)

**Ngày nghiên cứu:** 11–12/12/2026. **Study-only** — không upload/publish/reup, không copy script/nhân vật/shot; chỉ rút quy tắc và số đo.
**Thư mục:** `~/workspace/ricks-channel-study/`
- `inventory.csv` (241 video: 152 Shorts + 89 long-form) · `inventory_shorts.csv` · `inventory_long.csv`
- `videos/` — 152/152 Shorts tải về 360p (184 MB)
- `metrics.csv` — đo nhanh 152 video (ffprobe + scene detection + frame-diff + luma)
- `transitions.csv` — ước lượng cut/dissolve 35 video animated (frame-diff 30fps)
- `frames/<id>/` — frame 1fps (360×640) của 15 video mẫu · `sheets/<id>.jpg` — contact sheet 1fps
- `deep_A.md` · `deep_B.md` · `deep_C.md` — nghiên cứu sâu 15 video (5 video/batch, xem bằng mắt)

---

## 1. Inventory toàn kênh — 241 video, 3 kỷ nguyên

| Kỷ nguyên | Số lượng | Thời lượng | Định dạng | Đặc điểm |
|---|---|---|---|---|
| **Movie-clip Shorts** (28/01–08/02/2026) | 7 | 71–109s | 2160×3840 (4K dọc) | Clip phim "#shorts #movie", vd "He Was A Genius", "Life In The Future" |
| **Meme/reaction clip Shorts** (04/2026–01/08/2026) | 101 | 5–34s, median ~10s | dọc | Clip ngắn hài/cảm xúc, vd "He Let Him Down...", "Six Legged Spider", "Oh Nah 💀" |
| **Hiatus** (02/08–06/10/2026) | 0 | — | — | 67 ngày không đăng gì (tháng 9/2026 trống hoàn toàn) |
| **Animated Ricks format** (07/10–07/12/2026) | **35** | 31–78s, median 60,2s | 1080×1920, 30fps | Format đã nghiên cứu — xem §2–§5 |
| **Long-form cũ** | 89 | — | ngang | Gaming/anime commentary (Naruto vs Luffy, Goku vs Saitama…), không phải format Ricks |

- **Tổng Shorts:** 152 (35 animated + 101 meme + 7 movie + 9 thiếu meta do bot-check lúc lấy metadata, trong đó 1 là Ancient Jar — đã xác định từ nghiên cứu trước).
- **Video animated mới nhất:** The Spike Effect (`fRiuArwaa5E`, 07/12/2026, 60s) và The Strangest Tree of World War I (`uvpU0esVoKc`, 06/12/2026, 67s).
- **Khoảng trống đăng bài:** 23/11–05/12/2026 không có video mới nào (2 tuần).
- **Tải về:** 152/152 Shorts ở 360p. 7 video bị bot-check ở lần 1, tải lại lần 2 thành công toàn bộ (kể cả 3 video animated: Mirror Horse Race, Every Memory Has a Price, This Tree Hates You). Client Android hiện chỉ trả storyboard — phải dùng client web mặc định mới tải được.

### 35 video animated (cũ → mới)

| Ngày | Video | Thời lượng |
|---|---|---|
| 07/10 | What If Humans Invented Teleportation? (`WbRdDyaPuAU`) | 54s |
| 08/10 | Would You Upload Your Brain? (`eSRnuL-fVSE`) · The Ancient Jar That Warned an Empire (`VS1Z_Q-Klt8`) | 57s · 65s |
| 10/10 | This Tree Hates You (`uRkLhDrKQeU`) | 68s |
| 11/10 | Your Brain's Secret Idea Zone (`PL-Yro2meY4`) | 39s |
| 14/10 | The Scientist's Insane Time Test (`hdhggSABEws`) · Why Humans Can't Pick Random Numbers (`TgyHSIttwdM`) | 40s · 47s |
| 15/10 | The Window That Breaks Japan's Gambling Law (`eQR3pgMiUF0`) · The Science Behind Slot Machines (`CJwgTrfrHL0`) | 45s · 31s |
| 17/10 | An Unstoppable Spear vs an Unbreakable Shield (`PLe2Gu3FDuA`) · How Painkillers Actually Work (`_sUAXTvJquk`) | 45s · 35s |
| 18/10 | This Knight Found the Ultimate Loophole (`jpFJ8Z_F-qU`) | 41s |
| 19/10 | Levels of Pirate Cannonballs (`lnYLIWP2l-I`) | 64s |
| 21/10 | The Burglar Who Only Moved Furniture (`nzbkkEZFM8g`) | 58s |
| 22/10 | The Job Nobody Wants in Japan (`0m6G8pDtzNs`) | 61s |
| 23/10 | Why Cashiers Keep Winning The Lottery (`VKsamN3Fk4U`) | 58s |
| 24/10 | What the Grave Bell Really Meant (`GM9UKnZ6JFw`) | 60s |
| 25/10 | He Could Spot Winning Tickets Just by Looking (`DEe0iKH4KIw`) | 63s |
| 26/10 | Every Memory Has a Price (`t3OXkhlI6NQ`) — dài nhất | 78s |
| 27/10 | Why the Second Draw Always Wins (`LC8hYwUZ-kU`) | 56s |
| 28/10 | The Town Built Around a Button (`ZDy3xXA2iHk`) | 66s |
| 29/10 | How a Mirror Rigged a Horse Race (`5WMQhPObNqQ`) | 64s |
| 30/10 | Why Sailors Carried Storm Oil (`Mz72MuPgnGY`) | 65s |
| 01/11 | Why Perfect Railroads Don't Work (`7xS87iActkU`) | 65s |
| 04/11 | The Pink Prison Cell Experiment (`HxqtHI62otM`) | 65s |
| 06/11 | This Shape Saved Roller Coasters (`QlDPMzGmYac`) | 63s |
| 08/11 | Why Drivers Started Filming The Road (`e9NoHjAXYIY`) | 62s |
| 11/11 | How One Cart Stopped an Entire Army (`i4hYq1oSXTg`) | 67s |
| 13/11 | How Mine Salting Worked (`TRUkQ1wbV2E`) | 61s |
| 15/11 | The Instinct That Makes You Crash (`aD73kaL_PtY`) — 13,8M views | 59s |
| 17/11 | Why Samurai Feared The Flying Thunder (`R-mWVMM-LAs`) | 59s |
| 20/11 | The Prisoner Who Tunneled Into a Bank (`7dGWuCeZ8Ic`) | 55s |
| 22/11 | Why Astronauts Can't Flush in Space (`NpRAk-5VKlo`) | 61s |
| 06/12 | The Strangest Tree of World War I (`uvpU0esVoKc`) | 67s |
| 07/12 | The Spike Effect (`fRiuArwaa5E`) | 60s |

---

## 2. Đo nhanh — 35 video animated (metrics.csv)

| Chỉ số | Median | Range | Ghi chú |
|---|---|---|---|
| Thời lượng | 60,2s | 30,9–77,8s | 25/35 video ở 55–68s; video đầu kỷ nguyên (07–18/10) ngắn hơn (31–57s), từ 19/10 trở đi chuẩn hoá 55–68s |
| Scene-detection trigger (ngưỡng 0,4) | 1/video | 1–19 | 20/35 video chỉ trigger 1 lần — gần như không có hard cut kiểu cũ. Ngoại lệ: Mine Salting 19, Drivers Filming 15, Astronauts 13, Instinct Crash 13, Spike Effect 9 (xem §3 — một phần là whip/flash, không phải cut thật) |
| Mean frame-diff (2fps, 160×90) | 32,7 | 22,5–42,2 | Frame luôn thay đổi mạnh |
| Tỉ lệ frame gần như đứng yên (diff < 2) | **0,0 ở cả 35 video** | — | Camera không bao giờ đứng yên ở mức lấy mẫu 2fps |
| Độ sáng trung bình (luma) | 114,7 | 61,2–154,7 | Video tối nhất: Astronauts 61; sáng nhất: Upload Brain 155 |
| Độ lệch chuẩn luma (proxy tương phản) | 60,1 | 45,1–71,8 | Tương phản cao, ổn định |

## 3. Transitions — cut vs dissolve (transitions.csv + kiểm chứng bằng mắt 15 video)

**Phương pháp máy (ước lượng):** frame-diff 30fps, spike 1 frame = cut candidate, plateau 2–10 frame = dissolve candidate. Phương pháp này nhầm whip move nhanh thành cut (đã xác nhận qua kiểm chứng mắt), nên con số máy là **trần trên** của hard cut thật.

| | Máy (35 video) | Mắt (mẫu 15 video) |
|---|---|---|
| Tổng hard cut | 66 | ~30 (cộng 3 batch: A ~5, B 5, C ~21) |
| Tổng dissolve | 479 | ~200+ (ước lượng từ ASL × số shot) |
| Tỉ lệ dissolve | **87,9%** | **~78–88%** (Oct ~90–100%, Nov–Dec ~65–91%) |
| Độ dài dissolve (median) | 3–6 frame | **~3 frame (0,10s)** ở video cuối; 3–9 frame ở video giữa; cộng thêm họ dissolve DÀI 0,5–1s (batch A) không có trong F03 |

**Theo tháng (máy):** Oct: 12 cut / 303 dissolve (96% dissolve) · Nov: 49 cut / 143 dissolve (74%) · Dec: 5 cut / 33 dissolve (87%).

**Kết luận transitions:** dissolve vẫn là mặc định tuyệt đối của kênh. Nhưng hard cut đã tăng rõ rệt từ Nov: video Oct thường 0–1 cut (nhiều video 0 cut thật: Mirror, Pirate, Job Japan, Tickets, Railroads), video Nov–Dec có video lên tới 5–7 cut (Drivers Filming 5, Astronauts 6–7, Instinct Crash 7, Spike Effect 6). Tuy nhiên KHÔNG đồng đều: Strangest Tree (06/12) chỉ 1 cut, dissolve 91% — giữ phong cách cũ nhất. Shot trung bình ngắn lại theo thời gian: batch A (Oct 7–17) ASL 3,3–6,5s (tới 10–15s ở video 1 set) → batch B (Oct 19–Nov 8) ASL 3,4–4,3s → batch C (Nov 15–Dec 7) ASL 2,3–3,2s.

**Railroads đối chứng:** finn F03 ghi 1 hard cut ở 10,6s. Kiểm chứng mắt (deep_B) + Beerwerd đều cho **0 hard cut thật**; trigger scene duy nhất ở 44,03s là false positive (tilt liên tục, không phải cut). Cut 10,6s của finn chưa được xác minh — nên coi Railroads là 0-cut.

---

## 4. Phát hiện sâu — mẫu phân tầng 15 video (deep_A/B/C.md)

### 4.1. Thế giới — billboard 2D trong set 3D phẳng (khẳng định trên cả 15 video)

- Nhân vật là card 2D quay mặt về camera, đứng trong thế giới 3D low-poly vẽ tay, mảng màu phẳng. Không có ngoại lệ.
- **Set custom từng video**, không thấy grocery/downtown trong mẫu 15 video — 2 kit đó chỉ là bối cảnh của 2 video cụ thể (shopping-cart, parking-meter), không phải pattern của kênh.
- Chiều sâu tạo bằng **foreground prop lớn + blob shadow + phối cảnh sàn 3D + haze/spotlight**, KHÔNG bằng DOF:
  - DOF blur thật chỉ ~10–25% thời lượng, tập trung ở close-up/macro (vd Slot Machines f0012 macro $100/SPIN; Job Japan f0004 nút FIRE foreground mờ). Batch B chỉ tìm được 1 ví dụ rõ trong 5 video.
  - Số "DOF ~1/3" của mromidev chỉ đúng nếu tính cả haze khí quyển.
- Trời/mây/sương: gradient vẽ tay (vd Pirate: dusk tím–cam); trăng tròn, lửa trại (Samurai); haze thay cho DOF.
- Prop hero 3D thật (không phải billboard): con ruồi game trong Upload Brain, cây giả WWI có rãnh vỏ + cross-section mở ra lộ ống thép (Strangest Tree), nòng pháo foreground (Pirate f0027).

### 4.2. Nhân vật — số đo mắt trên frame 360×640

| Số đo | Kết quả (15 video) | So với bản đo cũ |
|---|---|---|
| Chiều cao nhân vật | **2,4–3,8 đầu, tâm ~3,0–3,3 đầu** | mromidev "3,5 đầu" là đầu trên của khoảng, không phải tâm. Cao nhất: Spear vs Shield 3,5–3,8. Thấp nhất: Railroads 2,4–3,3 (tâm ~3,0). (Lưu ý: 1,5–2 đầu trong repo = chiều cao THÂN, tổng 3,1–3,7 đầu — không mâu thuẫn.) |
| Đầu rộng (medium shot) | **~15–19% chiều rộng khung** (~55px trên 360px); close-up tới 24–26% | Khớp thang đo cũ (đầu ~1/5 khung) |
| Đầu H/W | 0,82–1,0, tâm ~0,93 | Khớp mromidev 0,93 |
| Mắt/miệng/tay/chân | Mắt chấm/lidded, miệng nét đơn, tay chấm hoặc stick ~5% W, chân nét mực đơn co giãn theo tư thế | Khớp mromidev |
| Ink | ~3px, không đổi theo khoảng cách; blob shadow | Khớp |
| Frontal | **Tuyệt đối: 0 shot sau lưng/nghiêng thật trong 226s (batch A)**; cả 15 video không nhân vật nào quay lưng thật | Khẳng định lại kết luận 10/12 |
| Costume = identity | Đổi mũ/áo là đổi người; giữ nguyên đầu/mặt | Khẳng định |
| Biểu cảm | **Swap cả mặt** (hoặc swap mắt+miệng trên cùng pose — chứng minh trực tiếp Job Japan f0028→f0029); không lip-sync | Khẳng định |
| Mới (Dec) | Nhân vật nữ rõ ràng đầu tiên (Spike Effect f0029, tóc bob nâu); mặt shaded chi tiết (mắt xanh sniper, Strangest Tree); sheriff mắt đỏ phát sáng khi giận (Instinct Crash) | Mới so với bản đo cũ |

### 4.3. Bối cảnh

- Nội thất: văn phòng Nhật (Job Japan, dùng lại nhiều góc), lều Samurai, tàu vũ trụ nhiều phòng (Astronauts), phòng giam (Pink Prison), casino (Slot Machines).
- Ngoại thất: biển/tàu (Pirate), đường phố/downtown teal (Spike Effect), chiến trường WWI (Strangest Tree), sa mạc/đường ray (Railroads).
- Shot type mới xuất hiện theo thời gian:
  - **Infographic toàn màn hình** (Winning Tickets: lưới số vé ~6s f0033–38, bản đồ bang ~4s).
  - **Overlay found-footage dashcam** (Drivers Filming f0057–62: REC/ngày/MPH).
  - **Map-overlay dissolve** (Strangest Tree f0038).
  - **Phone UI đọc được** (Spike Effect f0055: 5:47 + tin nhắn).
  - **Split-screen NY|Tokyo** (Teleportation f0030) + **wipe duy nhất** (Teleportation @1,0s) — chỉ có ở video đầu tiên.
  - Biển "DAYS SINCE LAST CRASH" tái dùng giữa Instinct Crash và Spike Effect (đỏ→xanh lá).

### 4.4. Camera + chuyển động

- **Camera di chuyển ~90–95% thời gian** (batch B; batch A video đầu chậm hơn, ~65–80%). Cao hơn 77% của finn F03. Hold dài nhất chỉ 2–3s.
- Move mặc định: **push-in**; pull-back ít hơn; pan/tilt/arc khi cần; whip tilt + dolly nhanh có motion blur (Railroads f0009–12, f0048–52).
- Mới: push-in 0,6s cực nhanh vào mắt sniper (Strangest Tree); tracking dài quanh xe (Drivers Filming); cụm 3 cut trong 2,1s ở cao trào (Spike Effect 26,97→27,93→29,1s).
- POV đêm + tunnel-vision oval (Instinct Crash f0044). Zoom-through mắt (Idea Zone @28,6s: flash mắt 0,1s → cut sang bảng ghim). Lighting dissolve ngày→đêm→ngày trong 1 shot (Spear vs Shield @20–21s).
- **Cảnh báo phương pháp:** ffmpeg scene detection KHÔNG đếm được dissolve ở kênh này (dissolve 3-frame bị bỏ qua; caption đổi chữ và màn hình trong shot đổi nội dung lại trigger nhầm). Phải đếm bằng mắt + diff 30fps.

### 4.5. Caption

- **1 từ là mặc định, 2 từ ở cuối cụm thường gặp**; trắng đậm viền đen, bottom-center; ~1 từ/giây; có ở cả 15 video. Không đổi qua thời gian.
- Không đo được từ/giây lời kể và LUFS trong nghiên cứu này bằng mắt (cần transcript/whisper) — ngoại trừ batch C đo LUFS: **−14,05 → −14,11 LUFS ở cả 5 video**, khớp Beerwerd gần tuyệt đối.

### 4.6. Video đầu tiên của kênh có khác gì không? (Teleportation, 07/10)

Khác ở "độ liều", không khác ngữ pháp: duy nhất có wipe + split-screen, nhiều set/đổi cảnh nhất (cùng Upload Brain), nhân vật có vẻ lùn hơn (2,6–3,0 đầu, chưa kết luận do thiếu full-body close-up). Còn billboard frontal, caption, dissolve, haze/spotlight thay DOF, set hero lặp lại và diagram xen giữa đã đầy đủ từ video 1.

---

## 5. Phong cách thay đổi thế nào theo thời gian — ỔN ĐỊNH vs ĐÃ ĐỔI

### Ổn định (không đổi từ 07/10 tới 07/12)
- Billboard 2D + set 3D phẳng; frontal tuyệt đối; mặt trắng sáng; blob shadow; ink ~3px.
- Caption 1 từ, trắng đậm viền đen, bottom-center.
- Dissolve là join mặc định; push-in là move mặc định; camera gần như không dừng.
- Không intro/outro/CTA; ~60s; −14 LUFS.
- Nhân vật ~3 đầu, đầu H/W ~0,93.

### Đã đổi
1. **Thời lượng chuẩn hoá:** đầu kỷ nguyên 31–57s → từ 19/10 chuẩn 55–68s (25/35 video).
2. **Nhịp cắt nhanh dần (Nov–Dec):** hard cut ~0–1/video (Oct) → ~4–7/video ở các video cut-heavy Nov–Dec; ASL 4,2s → 2,3–3,2s (batch C). NHƯNG không đồng đều — Strangest Tree (06/12) giữ cũ nhất (1 cut, dissolve 91%).
3. **Dissolve ngắn lại ở video cuối:** ~3 frame (0,10s) ở đầu dưới khoảng 3–6f của F03; đồng thời tồn tại họ dissolve dài 0,5–1s (batch A) mà F03 không ghi.
4. **Chi tiết mới ở Dec:** mặt shaded chi tiết, nhân vật nữ rõ, phone UI đọc được, overlay/double-exposure chuyển cảnh, push-in cực nhanh, cụm cut nhanh ở cao trào.
5. **Shot type mới theo thời gian:** infographic toàn màn hình (25/10), dashcam overlay (08/11), map-overlay (06/12).

---

## 6. Đối chiếu với các bản đo cũ (tháng 10–12/2026)

| Claim cũ | Kết quả nghiên cứu full kênh | Kết luận |
|---|---|---|
| finn F03: ~1 hard cut/video, ~13 dissolve, ASL 4,2s | Oct: đúng (~0–1 cut, ASL ~3,3–4,3s). Nov–Dec: nhanh hơn (tới 7 cut, ASL 2,3–3,2s) | **Đúng cho Oct, lỗi thời cho Nov–Dec** |
| finn F03: dissolve 3–6 frame | Đúng khoảng giữa; thực tế 3–9f + họ dài 0,5–1s; video cuối ~3f | Đúng, cần thêm họ dài |
| finn F03: camera di chuyển 77% | Đo được 90–95% (batch B) | **Thấp hơn thực tế** |
| finn F03: Railroads 1 cut @10,6s | Mắt + Beerwerd: 0 cut thật | **Sai** (chưa xác minh) |
| mromidev: nhân vật 3,5 đầu | Tâm ~3,0–3,3 đầu, khoảng 2,4–3,8 | 3,5 là đầu trên, không phải tâm |
| mromidev: DOF ~1/3 thời lượng | DOF blur thật ~10–25%, chỉ close-up/macro; haze làm chiều sâu | **Sai nếu tính DOF thật** |
| mromidev: đầu H/W 0,93; ink ~3px; blob shadow; không SSAO | Khớp toàn bộ | Đúng |
| Beerwerd: dissolve 113/154 (~73%), cut trung vị ~1/video | Full kênh: dissolve ~78–88% (máy 87,9%); cut Oct ~1, Nov–Dec cao hơn | Đúng cho mẫu 10 video cũ; tỉ lệ dissolve toàn kênh cao hơn |
| Beerwerd: caption 1 từ, −14 LUFS, 3,3–3,9 từ/giây | Caption 1 từ khớp; LUFS −14,05→−14,11 khớp gần tuyệt đối | Đúng |
| Playbook repo: 14–18 hard cut | Sai hoàn toàn (cả Oct lẫn Nov–Dec đều dissolve-dominant) | **Sai** |
| Playbook repo: 35/35 animated shorts, 152 video | Khớp: 35 animated (07/10–07/12), 152 Shorts tổng | Đúng |

---

## 7. Ý nghĩa cho video Việt Nam (để đưa vào checklist sản xuất)

1. **Ngữ pháp nền (bắt buộc):** billboard 2D frontal tuyệt đối + set 3D phẳng custom từng video; nhân vật ~3,0–3,3 đầu (thân 1,5–2 đầu), đầu H/W ~0,93, đầu medium ~15–19% khung; ink ~3px; blob shadow; không SSAO; mặt trắng sáng mọi sáng; caption 1 từ trắng đậm viền đen bottom-center; −14 LUFS; dissolve 3–6f là join mặc định; push-in mặc định; camera di chuyển ≥90% thời gian; ~60s.
2. **DOF: đừng đầu tư DOF thật** — kênh gần như không dùng; chiều sâu làm bằng foreground prop lớn + haze + phối cảnh sàn. (Sửa lại claim "DOF ~1/3" trong repo.)
3. **Nhịp cắt: chọn chuẩn nào phải ghi rõ.** Chuẩn Oct (F03: ~1 cut, ASL 4,2s) hay chuẩn Nov–Dec (nhanh hơn, tới 5–7 cut, ASL ~2,5–3s)? Đề xuất: lấy chuẩn Oct làm mặc định, dùng nhịp nhanh chỉ ở cao trào (cụm cut nhanh như Spike Effect). Playbook "14–18 hard cut" phải bỏ.
4. **Set Việt:** set custom từng video là chuẩn của kênh (không có set dùng lại toàn kênh) — nghĩa là mỗi chuyện Việt cần set riêng (làng, chợ, chiến trường…), không cần cố dựng grocery/downtown.
5. **Shot type nên học:** infographic toàn màn hình (số liệu/bản đồ), map-overlay dissolve, overlay found-footage — rất hợp chuyện lịch sử/khoa học Việt.
6. **Dissolve là điểm yếu hiện tại của repo:** Remotion chưa có dissolve thật (Transitions.tsx chỉ wipe/time_skip/flashback) trong khi kênh dùng dissolve 78–88% số join — đây là gap kỹ thuật lớn nhất cần sửa trước khi render video Việt.
7. **Yếu tố mới ở Dec (tuỳ chọn, không bắt buộc):** mặt shaded chi tiết, nhân vật nữ, phone UI đọc được, overlay chuyển cảnh.

---

## 8. Phương pháp & caveat

- **Inventory:** yt-dlp flat extraction (shorts tab 152 ID + videos tab 89 ID) + metadata từng video (142/152 shorts, 85/89 long có meta; 10 shorts thiếu meta do bot-check, đã bổ sung Ancient Jar từ nghiên cứu trước).
- **Tải:** 152/152 Shorts 360p (client web; Android client hiện chỉ trả storyboard). 7 video bot-check lần 1, tải lại lần 2 thành công.
- **Đo nhanh:** ffprobe + ffmpeg scene detection (ngưỡng 0,4) + frame-diff 2fps + luma (metrics.csv); frame-diff profile 30fps phân loại cut/dissolve (transitions.csv) — phương pháp này nhầm whip thành cut, nên số cut máy là trần trên; số mắt trong deep_A/B/C mới là chuẩn.
- **Nghiên cứu sâu:** 15 video phân tầng (đầu/giữa/cuối kỷ nguyên + lịch sử/khoa học/đời thường/explainer + 2 video mới nhất), xem contact sheet 1fps + frame riêng lẻ, đo bằng mắt, kiểm chứng điểm nối bằng tile 10fps (batch B: 12 điểm nối).
- **Chưa đo được:** từ/giây lời kể (cần transcript/whisper — chỉ batch C đo LUFS), F0 giọng, chi tiết VFX nhỏ hơn 1fps. Shot count ước lượng ±1–2/video; dissolve chỉ kiểm chứng trực tiếp một phần điểm nối, còn lại suy từ "không trigger scene".
- **Bằng chứng frame:** `sheets/<id>.jpg` (contact sheet), `frames/<id>/fNNNN.jpg` (1fps), chi tiết frame tham chiếu trong deep_A/B/C.md.


---

# PHẦN B4 — NGUYÊN VĂN: CONFLICTS.md

> Nguồn: `~/workspace/ricks-conflict-audit/CONFLICTS.md` (276 dòng)

# Audit xung đột — Vietnam-Animated-Kits
## Mục tiêu: video giống @RicksClips3000 nhất, chủ đề Việt Nam

- **Repo:** `https://github.com/PVM-05/Vietnam-Animated-Kits`
- **Clone:** `git clone --depth 1` vào `~/workspace/ricks-conflict-audit`
- **HEAD:** `428067e5301f03d3a921ab3094de75cf49f1b810` — 2026-12-11 21:25:29 +0700
- **Số file:** 1.190 (`git ls-files`)
- **Ngày audit:** 11/12/2026 — chỉ đọc, không sửa/push, không render
- **Phương pháp:** đọc file thật + grep, trích dẫn kèm `file:line`. Không suy diễn trước.

## Tóm tắt nhanh

| # | Xung đột | Mức độ | Số đo ủng hộ bên nào |
|---|----------|--------|----------------------|
| C-1 | Playbook: "14–18 shot cắt gắt" vs chính playbook §5 + F03 (~1 hard cut, dissolve là chính) | **CRITICAL** | F03 + Beerwerd + cổng `≤2 hard cuts` |
| C-2 | Nhịp cắt "2–4s/shot" vs ASL ~4,2s (trung bình không thể vượt max) | HIGH | F03 (ASL 4,2s) |
| C-3 | Tỉ lệ dissolve: F03 ~73–87% vs rick-style-short 27% | HIGH | F03 (đo trên video Ricks) — nhưng 2 mẫu khác nhau |
| C-4 | PBR vs look phẳng: §3 đã "chốt" toon (10/12) nhưng PBR vẫn được lệnh ở rule ưu tiên cao nhất + code mặc định | **CRITICAL** | Look phẳng (mromidev + F08 + §3) |
| C-5 | "Khóa 1 nhánh duy nhất: 100% Blender EEVEE" vs cấu trúc 2 engine của repo | HIGH | Không bên nào "đo" được — quyết định kiến trúc |
| C-6 | GTAO: SKILL.md `False` vs pvm-style.md bật GTAO — không file nào ghi rõ theo mode | HIGH | Code đã chia đúng theo mode; tài liệu chưa ghi |
| C-7 | "CẤM viền đen SOLIDIFY trên 3D" vs "74% cạnh hình học có viền mực" | MEDIUM | Mromidev đo được (74%) |
| C-8 | Thời lượng Short: 02 ghi 45–60s vs vùng vàng 55–67s / quy tắc 56–66s | MEDIUM | Playbook (26/35 video ở 55–67s) |
| C-9 | Giọng kể: "DUY NHẤT 1 giọng" vs "hoặc phân vai qua speaker" | MEDIUM | Ricks gốc = 1 narrator (F02/mromidev) |
| C-10 | Dissolve thật: có ở Blender, KHÔNG có ở Remotion (route làm Short) | HIGH | F03 (dissolve là mặc định) |
| C-11 | FPS: kit chính 30fps vs rick-style-short + s06 dùng 24fps | MEDIUM | 30fps là chuẩn kit chính |
| C-12 | BGM: `-15 dB` cố định vs `~-15/-20 dB` | LOW | — |
| C-13 | Đỉnh vận tốc move: `ricks_ease_40` (40%) vs motion.md glide đối xứng (đỉnh 50%) | LOW | Chênh 10 điểm, cùng phủ nhận "burst" |
| C-14 | Hai skill Ricks trong cùng repo, không trỏ nhau (`animated-shorts-kit` vs `rick-style-short/`) | HIGH | — |
| C-15 | SKILL.md 39 dòng, không trỏ kit-reports/04/08/10; không có `.agents/skills/`; rule "PVM luôn thắng" khuếch đại PBR | HIGH | — |
| C-16 | Tốc độ đọc: "3,2–3,5 từ/giây" vs "~4,9 âm tiết/giây" (khác đơn vị, không có chỗ quy đổi) | LOW | — |

**Kết quả đã xác minh là KHÔNG mâu thuẫn:** tỉ lệ nhân vật "1,5–2 đầu" (xem N-1); caption 1–3 từ; LUFS -14; độ phân giải; dàn nhân vật Việt đã có và đã implement (xem N-4).

---

## Bảng chi tiết

### C-1 — "14–18 shot cắt gắt" vs "~1 hard cut/video" (CRITICAL)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:20` | "Mục tiêu chuẩn là **56–66 giây** (~190–225 từ tiếng Việt, tốc độ đọc **3,2–3,5 từ/giây**, 14–18 shot cắt gắt 2,5–4s/shot)." |
| B1 | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:133` (cùng file!) | "Độ dài shot trung bình ~4,2 giây (`14–16 shot / 60s`), CHỈ ~1–2 cú cắt cứng (`hard cut`) đắt giá cả video!" |
| B2 | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:134` | "Chuyển cảnh mặc định là `cross-dissolve` 3–6 frame (`0,10–0,20s`)… tuyệt đối không cắt cứng giật cục mỗi 1,5 giây!" |
| B3 | `animated-shorts-kit/references/03_CAMERA_GRAMMAR.md:35,37,39` | Bảng đo: true hard cuts **1 / 1 / 1** (mean 1); short cross-dissolves **17 / 11 / 11** (mean 13); ASL **3,4 / 4,3 / 5,0 s** (mean 4,2 s). |
| B4 | `animated-shorts-kit/references/03_CAMERA_GRAMMAR.md:56-57` | "There is about one hard cut per video. The other edits are almost all 0.1-0.2 s cross-dissolves…" |
| B5 | `.agents/rules/pvm-production.md:10` | Cổng Blender: Short `≤ 2` hard cuts (đo bằng `qa_motion.py`, `code/tools/qa_motion.py:134,147` đếm `hard_cuts`). |

**Số đo ủng hộ:** bên B. F03 đo trên 3 video (Ancient Jar, Railroads, Storm Oil) bằng HSV+SSIM+MAD+LK flow, kiểm bằng mắt. Beerwerd (không có trong repo — xem M-4) đo độc lập trên 10 video: dissolve 113/154 điểm nối (~73%), hard cut trung vị ~1/video. **Playbook tự mâu thuẫn nội bộ: dòng 20 vs §5 (dòng 133–156) trong cùng một file.** Dòng 20 là tàn dư chưa sửa.

### C-2 — Nhịp cắt "2–4s/shot" vs ASL ~4,2s (HIGH)

| | File + dòng | Trích dẫn |
|---|---|---|
| A1 | `.agents/rules/pvm-style.md:5` | "…cắt nhịp 2–4s/shot…" |
| A2 | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:20` | "…14–18 shot cắt gắt 2,5–4s/shot" |
| B | `animated-shorts-kit/references/03_CAMERA_GRAMMAR.md:39` + `references/10_RICKSCLIPS_PLAYBOOK.md:133` | ASL mean **4,2 s** (3,4 / 4,3 / 5,0 s). |

**Số đo ủng hộ:** bên B. Về số học: nếu mọi shot đều 2–4s (hoặc 2,5–4s) thì trung bình không thể là 4,2s. Hai con số không thể cùng đúng. Lưu ý: `pvm-production.md:5` ghi "đổi góc máy ≤ 2.5s (Short)" — con số này khớp F03 (đổi chủ thể mỗi ~2,2s, playbook:135) và KHÔNG mâu thuẫn với ASL 4,2s, vì đó là nhịp đổi chủ thể trong shot, không phải độ dài shot.

### C-3 — Tỉ lệ dissolve: F03 ~73–87% vs rick-style-short 27% (HIGH)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/03_CAMERA_GRAMMAR.md:35-39` | 13 dissolve / ~15 edits mỗi video (~87% số điểm nối là dissolve; 3 video deep-study). |
| B | `rick-style-short/references/camera.md:40-48` | Bảng "How framings start" (31 shorts): Continuous move 39% \| **Dissolve 27%** \| Cut on an action 26% \| Push-through 4% \| Wipe 2%. Cùng file: "Time changes happen in a held frame, or by a dissolve on the same composition." |

**Số đo ủng hộ:** chưa ngã ngũ tuyệt đối — hai nghiên cứu dùng mẫu khác nhau (F03: 3 video deep-study + 3 đếm tự động; rick-style-short: 31 shorts, đơn vị đếm là "framings" chứ không phải "edits") và phương pháp khác nhau. Nhưng với tư cách hướng dẫn trong cùng một repo, agent đọc hai file sẽ nhận hai tỉ lệ dissolve khác nhau gần 3 lần (27% vs ~73–87%). Cần một quyết định: F03 là nguồn đo trực tiếp trên video Ricks (Ancient Jar, Railroads, Storm Oil) và được Beerwerd xác nhận độc lập; rick-style-short không nêu rõ mẫu 31 shorts gồm những video nào. **Khuyến nghị: lấy F03 làm chuẩn, ghi chú rick-style-short dùng mẫu/phương pháp khác.**

### C-4 — PBR vs look phẳng: đã "chốt" toon nhưng PBR vẫn được lệnh (CRITICAL)

| | File + dòng | Trích dẫn |
|---|---|---|
| A1 (toon) | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:74-81` | "## 3. Tiêu chuẩn Đồ hoạ — THẾ GIỚI TOON VẼ TAY (CHỐT 10/12/2026, THAY THẾ MỌI NỘI DUNG \"PBR\" BÊN DƯỚI)" … "Ricks Clips **KHÔNG dùng PBR ảnh chụp**… **CẤM** cho video mới: texture PBR 2K, HDRI ảnh, displacement…" … "Các đoạn \"Light PBR / Cycles OptiX / HDRI / Puddle Mirror\" phía dưới là lịch sử sai hướng, chỉ giữ để tham khảo." |
| A2 (toon) | `animated-shorts-kit/reference/kit-reports/textures.md` (+ outlines/lighting/grade) | Đo được: mảng màu phẳng + đường vẽ 3–5 px, không grain, không normal/displacement. |
| B1 (PBR) | `.agents/rules/pvm-style.md:5` | "**Ưu tiên Blender 5.x EEVEE Cinematic PBR**… Thế giới 3D dùng **vật liệu PBR ảnh chụp 2K + model high-poly CC0 Poly Haven**… bật `AgX - Punchy` + EEVEE Raytracing GTAO + nắng xiên/HDRI/God-Rays/Gobo/vũng nước phản chiếu…" |
| B2 (PBR) | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:83-102` (§3-OLD) | "## 3-OLD. (Đã thay thế) Hybrid Look Toon + Light PBR 3D" … "Thế giới 3D 100% PBR chân thực (`PBR_MODE = True` mặc định…)" … "Tải Texture PBR ảnh chụp 2K & Model High-Poly CC0 từ Poly Haven" … "Metallic = 0.85–0.94" (dòng 91) … "Bầu trời HDRI 2K thật" (dòng 102). |
| B3 (PBR) | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:146` | "Giữ trọn đồ họa 3D PBR + 2D Look Toon + ngữ pháp camera liền mạch…" (trong mode CINEMATIC_HISTORY — dòng này vẫn giữ PBR sau khi §3 đã cấm). |
| B4 (PBR) | `animated-shorts-kit/code/blender/parts/a_lib.py:2,29` | "Default mode is PBR_MODE=True (AgX - Punchy, zero 3D cartoon outlines…)" / `PBR_MODE = '--toon' not in argv` — mặc định chạy PBR, toon phải truyền cờ `--toon`. |
| B5 (PBR) | `animated-shorts-kit/code/blender/projects/s06_fake_tree/render_s06.py:1-8` | "60s Cycles OptiX Cinema Benchmark… 2K PBR Grounds… Full 1,429f 24fps Cycles OptiX Cinema Short" — route Cycles PBR vẫn sống trong code. |

**Số đo ủng hộ:** bên A (look phẳng). Mromidev đo trực tiếp trên frame Ricks; finn F08 cùng kết luận.
**Vì sao vẫn CRITICAL dù §3 đã "chốt":** (1) `.agents/rules/pvm-style.md` là rule ưu tiên cao nhất — `SKILL.md:7` ghi "Whenever this kit conflicts with `.agents/rules/pvm-*.md`, **PVM rules ALWAYS win**" và `pvm-production.md:2` ghi "Quy tắc `.agents/rules/pvm-*.md` luôn thắng tài liệu kit gốc" — nên lệnh PBR ở pvm-style:5 thắng lệnh cấm PBR ở playbook §3. (2) Code mặc định PBR (a_lib.py:29): agent chạy không cờ sẽ render PBR. (3) Nội dung PBR cũ vẫn nằm trong playbook (§3-OLD, dòng 146) với nhãn "chỉ giữ để tham khảo" nhưng không bị tách file hay xoá. **Bản sửa 10/12 chỉ là một ghi chú, chưa được thực thi.**

### C-5 — "Khóa 1 nhánh duy nhất: 100% Blender EEVEE" vs cấu trúc 2 engine (HIGH)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:136` | "**Khóa 1 nhánh duy nhất:** Dồn 100% lực vào **Blender 5.3.1 EEVEE** (`scene_director.py`, `ricks_vfx.py`, `stickman_rig.mjs`)." |
| B1 | `animated-shorts-kit/SKILL.md:9` | "Prefer **Blender 5.x EEVEE**… Use Three.js/Remotion (`code/src/videos/`) for fast Remotion-native builds." |
| B2 | `.agents/rules/pvm-production.md:8` | "Render `Blender EEVEE 2× Supersampling + Lanczos` (**hoặc** `REMOTION_LOOK=full`)" — "hoặc" = hai lựa chọn. |
| B3 | (thực tế repo) | Engine Remotion đầy đủ `code/src/engine/` (camera, chars, look/ink, render, check gates) + 20+ video trong `code/src/videos/` (01–06, l01, v2, s03–s06). |

**Nhận xét:** playbook:136 ra lệnh bỏ nhánh Remotion, trong khi SKILL.md, pvm-production và toàn bộ code/src tồn tại song song. Đây là quyết định kiến trúc chưa được chốt, không phải vấn đề số đo.

### C-6 — GTAO: `False` vs bật GTAO, không file nào ghi rõ theo mode (HIGH)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/SKILL.md:9` | "…`use_gtao=False`…" (trong câu prefer Blender EEVEE toon: "unlit 2D cards + blob shadow…"). Không ghi "chỉ cho mode toon". |
| B | `.agents/rules/pvm-style.md:5` | "…bật `AgX - Punchy` + EEVEE Raytracing GTAO + nắng xiên/HDRI…" (trong bullet "Ưu tiên Blender 5.x EEVEE Cinematic PBR"). Không ghi "chỉ cho mode PBR". |
| Code | `animated-shorts-kit/code/blender/parts/a_lib.py:77-78,86` | "In PBR_MODE: enable EEVEE Raytracing + Fast GI / AO…" / "In legacy --toon mode: keep use_gtao=False for flat bright cel shadows." / `('use_gtao', PBR_MODE)` — code chia đúng theo mode. |
| Code | `animated-shorts-kit/code/blender/parts/scene_director.py:230` | `S.eevee.use_gtao = False` |
| Code | `animated-shorts-kit/code/blender/parts/toon_world.py:347` | `('use_gtao', False)` |
| Code | `animated-shorts-kit/code/blender/projects/s03_pudding_guy/scene.py:69,77` | "Ricks Clips rule: NO SSAO (use_gtao=False) so shadows stay bright (~50%) & colored, never muddy grey!" / `('use_gtao', False)` |
| Cit. | `animated-shorts-kit/references/09_BLENDER_EEVEE_PIPELINE.md:19` | "…tắt SSAO (`use_gtao=False`), 5 preset `RICKS_LOOKS`… viền mực `#0b0a0c`…" — chính file 09 cũng ghi tắt SSAO, trong khi pvm-style:5 trích 09 làm căn cứ cho lệnh PBR + bật GTAO. |

**Kết luận:** code đã đúng (chia theo mode). Tài liệu mâu thuẫn vì mỗi bên chỉ nêu một nửa quy tắc mà không ghi điều kiện mode. Quy tắc đúng theo bằng chứng: **toon → `False`; PBR → `True`**. Riêng AO trong chuỗi post Three.js/Remotion là một cơ chế khác, không phải `use_gtao` của Blender — xem `references/08_PREMIUM_LIGHT.md:35-36`: "AO skips paper-white faces" (AO làm mặt tím trong đám đông → skip mặt trắng). Không được gộp hai loại AO này thành một.

### C-7 — "CẤM viền đen SOLIDIFY trên 3D" vs "74% cạnh có viền mực" (MEDIUM)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `.agents/rules/pvm-style.md:5` | "…**CẤM** hình hộp sơ khai & **CẤM viền đen `SOLIDIFY` trên 3D**…" |
| B | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:77` | "74% cạnh hình học có viền mực `#0b0a0c` ~3 px; nhân vật KHÔNG bị viền thế giới đè." (nguồn: `reference/kit-reports/outlines.md`) |
| B2 | `animated-shorts-kit/references/09_BLENDER_EEVEE_PIPELINE.md:50` | "…bật mặc định Freestyle Crease Ink `#0b0a0c` + Inverted-Hull (`INKX=3.4`)." |
| B3 | `animated-shorts-kit/code/blender/parts/a_lib.py:30` | `INKX = 0.0 if PBR_MODE else float(arg('--ink', '3.4'))` — toon mode có ink, PBR mode ink = 0. |

**Số đo ủng hộ:** bên B (mromidev đo 74% cạnh hình học có viền). Lệnh cấm ở pvm-style:5 thuộc về route PBR (trong PBR thì đúng là không viền 3D), nhưng vì không ghi rõ mode nên đọc như lệnh cấm chung, mâu thuẫn với spec toon.

### C-8 — Thời lượng Short: 45–60s vs 56–66s / vùng vàng 55–67s (MEDIUM)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/02_STORY_FORMULA.md:28` | "Short (`1080×1920`): `~4.9` âm tiết/giây (`~295` âm tiết/phút → Short 45–60s ≈ `220–290` âm tiết)…" |
| B1 | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:17` | Bảng duration: **55–67 giây (VÙNG VÀNG)** — 26/35 video, TB 10,7M views. Nhóm 40–48s: 6 video, 9,1M. |
| B2 | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:20` + `.agents/rules/pvm-style.md:5` + `animated-shorts-kit/learnings.md:54` | Quy tắc PVM: **56–66 giây** (learnings:54: "Thời lượng vàng 56–66 giây (26/35 video…)"). |

**Số đo ủng hộ:** bên B. Khoảng 45–54s trong 02 nằm ngoài vùng vàng 55–67s; 02 cho phép video ngắn hơn hẳn quy tắc PVM mà không ghi lý do. (Lưu ý: 40–48s vẫn "tốt" 9,1M theo bảng, nhưng không phải vùng vàng.)

### C-9 — Giọng kể: 1 giọng duy nhất vs "hoặc phân vai" (MEDIUM)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:160` | "**DUY NHẤT 1 giọng kể deadpan đồng nhất từ đầu đến cuối**… **KHÔNG đổi sang giọng AI thứ 2 cho lời thoại nhân vật, đúng chuẩn 100% Rick's Clips!**" |
| B1 | `animated-shorts-kit/references/02_STORY_FORMULA.md:41` | "`-14 LUFS` master. One narrator (hoặc phân vai qua `speaker`)." |
| B2 | `animated-shorts-kit/SKILL.md` (bước 4) | "Use host voice… dynamic `mood`…" — mood biến hoá + host voice riêng. |

**Số đo ủng hộ:** bên A đối với chuẩn Ricks (1 narrator; mromidev STYLE_BIBLE: một narrator ổn định). "Phân vai qua speaker" là tính năng của engine, không phải chuẩn Ricks — hai file không phân biệt "tính năng có sẵn" với "chuẩn bắt buộc".

### C-10 — Dissolve thật: có ở Blender, KHÔNG có ở Remotion (HIGH)

| | File + dòng | Trích dẫn |
|---|---|---|
| A (có) | `animated-shorts-kit/code/blender/parts/scene_director.py:553-581` | `def encode_shots_with_dissolve(shot_specs, frames_dir, out_mp4, … default_dissolve_frames=4)`: "3-6 frame (default 4f = 0.133s) smooth cross-dissolves (`xfade=fade`) at location/time edits!" — dissolve thật bằng FFmpeg xfade, mặc định `"dissolve"`. |
| B (không) | `animated-shorts-kit/code/src/engine/fx/Transitions.tsx:10-13` | `kind: 'wipe' \| 'time_skip' \| 'flashback'` — chỉ có 3 loại: wipe (panel đen `#241726` trượt ngang), time_skip (phủ tối `#16111c`), flashback (phủ vàng `#d9b578`). **Không có `dissolve`/`cross-dissolve`.** |
| B2 | `animated-shorts-kit/code/src/engine/render/Video.tsx:286` | `<Transitions cues={…TRANSITIONS…} rt={rt} />` — Transitions.tsx đã được nối vào render Remotion. |
| B3 | grep `dissolve\|xfade\|crossfade` trong `code/src/` | Chỉ trúng: `rig.tsx` (cross-fade giữa các *action* của nhân vật, không phải chuyển cảnh) và `look/ink.ts:596` (blend preset sáng/tối "during a crossfade/time-of-day change", không phải dissolve giữa 2 scene). |
| Claim | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:134,156` | "Chuyển cảnh mặc định là `cross-dissolve` 3–6 frame (qua `encode_shots_with_dissolve()`…)" — claim này **chỉ đúng cho nhánh Blender**, không đúng cho nhánh Remotion. |

**Số đo ủng hộ:** F03 (dissolve là chuyển cảnh mặc định của Ricks). **Hậu quả:** mọi video Remotion hiện tại nối shot bằng hard cut (hoặc wipe phủ tối) — tức là đi ngược F03 ngay cả khi agent tuân thủ đúng playbook. Đây là thiếu sót tính năng, không chỉ là mâu thuẫn chữ.

### C-11 — FPS: kit chính 30fps vs rick-style-short + s06 dùng 24fps (MEDIUM)

| | File + dòng | Trích dẫn |
|---|---|---|
| A (30fps) | `animated-shorts-kit/references/03_CAMERA_GRAMMAR.md:4`; `references/10_RICKSCLIPS_PLAYBOOK.md:112,117,121`; `.agents/rules/pvm-style.md:5`; `animated-shorts-kit/learnings.md:31,61,83` | "1080x1920, 30 fps", "Rig Xương 30fps", "2 khớp IK 30fps", "30fps thật". |
| B (24fps) | `rick-style-short/SKILL.md:3,38` | "Make a ~60 s vertical (1080x1920, **24 fps**) comedy history short…" / "`references/animation.md` | Animation principles as numbers at 24 fps". |
| B2 (24fps) | `animated-shorts-kit/code/blender/projects/s06_fake_tree/render_s06.py:8` | "Full 1,429f **24fps** Cycles OptiX Cinema Short + ricks-clips-checker" (60s × 24fps = 1.440f ≈ 1.429f). |

**Nhận xét:** 30fps nhất quán trong toàn bộ kit chính. 24fps chỉ xuất hiện ở skill/project riêng (rick-style-short là skill Blender Cycles; s06 là cinema benchmark). Không có file nào ghi "khi nào dùng 24fps, khi nào dùng 30fps" — agent có thể lấy nhầm chuẩn fps khi làm việc trong repo.

### C-12 — BGM: `-15 dB` cố định vs `~-15/-20 dB` (LOW)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/02_STORY_FORMULA.md:41` + `animated-shorts-kit/learnings.md:10` | "Nhạc nền chạy liên tục ở mức **`-15 dB`** dưới giọng đọc (khóa trong `code/tools/pvm_voice.py`)" / "BGM chuẩn: **`-15 dB`** (đã khóa chuẩn duy nhất…)". |
| B | `.agents/rules/pvm-production.md:8` | "BGM `~-15/-20 dB`…" |

Chênh lệch nhỏ (khoảng cho phép vs giá trị khóa). Ghi nhận để thống nhất một con số.

### C-13 — Đỉnh vận tốc move: 40% vs đối xứng 50% (LOW)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:135` | "…đường cong tốc độ **đỉnh vận tốc ở 40% (`ricks_ease_40`)**…" (nguồn: F03). |
| B | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:77` (trích §3) | "Camera: theo `motion.md` đo lại — glide ease-in-out đối xứng ~23 f, push-in nền ~0,14%/f (xem mục 5), không phải burst." (nguồn: mromidev motion.md). |

Glide đối xứng có đỉnh ở 50%; F03 đo đỉnh ở ~40%. Chênh 10 điểm phần trăm vị trí đỉnh — cả hai cùng phủ nhận "ease-out burst" (STYLE_BIBLE cũ sai). Đây là khác biệt đo lường nhỏ, không phải mâu thuẫn lớn; cần chốt một con số khi implement `ricks_ease_40` vs glide của mromidev.

### C-14 — Hai skill Ricks trong cùng repo, không trỏ nhau (HIGH)

| | File + dòng | Trích dẫn |
|---|---|---|
| Skill 1 | `animated-shorts-kit/SKILL.md` (39 dòng) | "Production studio for PVM… Blender 5.x EEVEE… + Three.js/Remotion, OmniVoice…" — skill chính, Antigravity chạy qua `.agents/rules/pvm-*.md`. |
| Skill 2 | `rick-style-short/SKILL.md:3` | "Make a ~60 s vertical (1080x1920, **24 fps**) comedy history short in the Rick's Clips STYLE… acting inside a **real-lit, Poly-Haven-textured Blender 5.3 world**…" — skill riêng, kèm `kit/` (`cartoon-daily`, `rick-match`, `ricks-clips-study`, `set_root.py`, `sfx_library`), `references/` (animation, camera, characters, research, world), `scripts/`, `Cartoon_Shorts_Research.pdf` (31 shorts, 300M views), `Cartoon_Shorts_System.pdf`. |
| Khác biệt | — | Skill 2: **24fps** (skill 1: 30fps), thế giới **Poly-Haven-textured, real-lit** = PBR (skill 1 §3: cấm PBR), chạy trên **Windows PC + Claude desktop app, Code tab, Blender 5.3** (skill 2 SKILL.md "FIRST RUN"), cài bằng cách copy vào `.claude/skills/rick-style-short`. |
| Liên kết | grep `rick-style-short` trong `animated-shorts-kit/` + `.agents/` | **0 kết quả** — không file nào của skill chính nhắc tới skill 2, và ngược lại (chưa kiểm tra chiều ngược — xem ghi chú). |

**Nhận xét:** repo chứa hai "skill Ricks" song song với số đo khác nhau (đặc biệt C-3 về dissolve, C-11 về fps, C-4 về PBR). Không có file nào nói khi nào dùng skill nào. Antigravity/Claude có thể chọn nhầm skill.

### C-15 — Skill discovery: SKILL.md mỏng, không trỏ tài liệu đo (HIGH)

| Hạng mục | Bằng chứng |
|---|---|
| Độ dài | `animated-shorts-kit/SKILL.md`: **39 dòng** (đọc toàn bộ). |
| Không trỏ kit-reports | Bảng "Quick Reference Map" liệt kê: pvm-style, pvm-production, pvm-content-safety, pvm-publishing, pvm-environment-quality, 09, code/blender, look_compare.py, CATALOG/CREDITS, 01, 02, 03, 05, 06, _template_short, _template_long. **Không có:** `reference/kit-reports/`, 04, 08, 10, `learnings.md`, checker. |
| Không có `.agents/skills/` | `find .agents -type f` chỉ ra 5 file `.agents/rules/pvm-*.md`; **không tồn tại thư mục `.agents/skills/`**. Antigravity discover skill theo đường `<root>/.agents/skills/<skill>/SKILL.md` — đường này không có. |
| Rule ưu tiên khuếch đại PBR | `SKILL.md:7` + `pvm-production.md:2`: "PVM rules ALWAYS win" — kết hợp với pvm-style:5 (PBR) khiến lệnh PBR thắng lệnh cấm PBR ở playbook §3 (xem C-4). |

### C-16 — Tốc độ đọc: từ/giây vs âm tiết/giây (LOW)

| | File + dòng | Trích dẫn |
|---|---|---|
| A | `animated-shorts-kit/references/10_RICKSCLIPS_PLAYBOOK.md:20` | "tốc độ đọc **3,2–3,5 từ/giây**" |
| B | `animated-shorts-kit/references/02_STORY_FORMULA.md:28` | "`~4.9` âm tiết/giây (`~295` âm tiết/phút…)" |

Hai đơn vị khác nhau (từ vs âm tiết), không có file nào quy đổi. Với tiếng Việt (~1–1,5 âm tiết/từ) hai con số nằm cùng khoảng (~3,5–5 âm tiết/giây), nên đây là thiếu quy đổi chứ chưa chắc là mâu thuẫn số học. Cần chốt một đơn vị duy nhất (khuyến nghị: âm tiết/giây, vì đã đo trong repo).

---

## Đã xác minh là KHÔNG mâu thuẫn

### N-1 — "Thân 1,5–2 đầu" vs "3,5 đầu" (chỉ là thân-vs-toàn-thân)

| Nguồn | Số liệu |
|---|---|
| `animated-shorts-kit/references/04_SHAPE_GUIDE.md:13` | "head : body — body width 0.75-0.9 HW, **body height 1.3-1.9 head heights**, no neck" |
| `animated-shorts-kit/references/04_SHAPE_GUIDE.md:74` | "legs … ~0.8 head heights" |
| `.agents/rules/pvm-style.md:3` + `library/characters/CHARACTERS.md` | "thân `1.5–2` đầu" / "body ~1.5–2 heads" — **thân, không phải toàn thân** |
| `animated-shorts-kit/reference/kit-reports/characters.md:107` (mromidev) | adult median: **total 3.5 HH** (3.3–3.7); torso **1.1** (0.9–1.23); legs **1.4** (1.2–1.54) |
| Beerwerd (không có trong repo) | figure 2,6–4,7 head heights |

**Tính toán:** toàn thân repo = 1 (đầu) + 1,3–1,9 (thân) + 0,8 (chân) = **3,1–3,7 đầu**, chồng lấn với mromidev 3,3–3,7 và Beerwerd 2,6–4,7. **Không phải mâu thuẫn.**
**Khác biệt thật (nhỏ, cần ghi nhận):** phân bổ khác nhau — thân repo dài hơn (1,3–1,9 so với 1,1 của mromidev), chân ngắn hơn (0,8 so với 1,4). Cùng tổng ~3,5 nhưng dáng nhân vật khác: repo "bean" thân dài chân ngắn; Ricks đo được chân dài hơn. Tương tự, `rick-style-short/references/characters.md:11-14` dùng đơn vị **bán kính đầu** (R=1): tổng ~5,93–6,02 R ≈ **~3,0 đường kính đầu** (thân ~1,02; chân ~1,02) — cùng họ số, không phải "6 đầu" như đọc nhầm đơn vị.
**Cảnh báo đọc nhầm:** `kit-reports/characters.md:15` ghi "Ours are 2.7 head-heights" — đó là bản build **của mromidev** lúc viết báo cáo (tự chê là "chibi sticker"), KHÔNG phải số của repo này.

### N-2 — Caption 1–3 từ, LUFS -14, độ phân giải: nhất quán

| Hạng mục | Các file đồng thuận |
|---|---|
| Caption 1–3 từ | playbook:158 ("Phụ đề 1–3 từ… Be Vietnam Pro Black… MarginV=420"); pvm-style:5 ("phụ đề 1–3 từ"); learnings:61; `code/src/engine/render/Video.tsx:169` ("captions (matched to Ricks Clips: 1-3 words, lowercase, white heavy + black outline, ~74px@1080… centre 70% height, hard swap)"). |
| Master -14 LUFS | 02:41; pvm-production:8; pvm-style:10 ("-14 LUFS"); playbook:160; learnings:10. |
| Độ phân giải | Short 1080×1920, Long 1920×1080 (02:28; 06_CHECKS:27; SKILL.md map). |

### N-3 — Dàn nhân vật Việt: ĐÃ CÓ và ĐÃ IMPLEMENT (không phải thiếu sót)

| Bằng chứng | Chi tiết |
|---|---|
| `animated-shorts-kit/library/characters/CHARACTERS.md:3` | "Single Source of Truth: … toàn bộ 40 nhân vật người que PVM (gồm `pvm_host` & dàn nhân vật Việt Nam)… tại CATALOG.md". |
| `animated-shorts-kit/CATALOG.md:61-62` | "`pvm_host` (mũ boater…)" + "Dàn nhân vật Việt Nam dựng bằng code: `buoi`, `sonha`, `phap`, `tho_vn`, `bac_tu`, `co_lan`, `ba_nam`, `ong_bay`, `teo`, `bi`, `mai`, `hung`, `lan_anh`, `sep`, `shipper`, `co_giao`, `chu_bv`, `tho_xe`" (18 nhân vật). |
| `animated-shorts-kit/code/src/engine/chars/charparts.ts:29-30,80-83,129-131` | Cả 19 ID Việt + `pvm_host` đều có trong `Who` type, bảng `LOOKS` (vd `buoi: {… hat: 'fedora', outfit: 'suit', glasses: true, mustache: true…}`) và bảng `SHAPES`. Tổng `Who` = 20 gốc + `mary` + 18 Việt + `pvm_host` = **40 nhân vật** — khớp claim "40 nhân vật". |
| Kits Việt | `code/src/engine/kits/vn_props.tsx`: TubeHouseVN, MovingTrafficVN, TraDaStallVN, CeilingLampVN, WallACUnit, StandingFanVN, CoffeeTableVN, WindowWithCurtainsVN, WallDecorVN, WaterJugStackVN, RoadMarkingsVN, OverheadWiresVN, VendorCartVN, GroceryShelvesVN (14 món); `kits/vn_architecture.tsx`: AlleyGapVN, SchoolGateWallVN, TreeVN (bàng/phượng/tre); `kits/style_packs.ts:35`: `vietnam_modern`, `vietnam_early_20c`; kits classroom/harbor/livingroom/office/station. |
| Biển hiệu đúng ngôn ngữ | pvm-style:7 — biển hiệu theo đúng ngôn ngữ & thời đại bối cảnh; cấm lọt biển tiếng Việt vào cảnh nước ngoài và ngược lại. |

### N-4 — F03 tự nhất quán với playbook §5 (phần đã sửa)

Playbook:133–135 (ASL 4,2s; 1–2 hard cuts; dissolve 3–6f; camera 77%; push-in 53%; đỉnh 40%) khớp số đo F03 (03_CAMERA_GRAMMAR.md:35–44). Phần §5 của playbook đã đúng; chỉ dòng 20 và §3-OLD/pvm-style là chưa sửa.

---

## Danh sách thiếu sót (không phải xung đột chữ, mà là thứ chưa có)

| # | Thiếu sót | Bằng chứng | Mức độ |
|---|---|---|---|
| M-1 | `references/07_BASIC_LIGHT.md` không tồn tại | `ls references/` chỉ có 01–06, 08–10, golden. **Nguồn đã có trong repo:** `finn-x-blender-mcp.md:3221` (`## F07 — …/07_BASIC_LIGHT.md`) và dòng 42 liệt kê F07 — chỉ chưa trích ra file riêng. | Trung bình |
| M-2 | File phương pháp R (reference-frame-first + shot brief + test frame) không tồn tại | Grep `reference-frame-first\|shot brief` trong references/, SKILL.md: 0 kết quả. **Nguồn đã có:** `finn-x-blender-mcp.md:109` (`## R — FINN-X-BLENDER-MCP.md`). | Trung bình |
| M-3 | Trích xuất G01 / G10 / G11 không tồn tại | Grep `BASIC_LIGHT\|G01` trong references/, SKILL.md, .agents/: 0 kết quả. **Nguồn đã có:** `finn-x-blender-mcp.md:298` (G01), `:2119` (G10), `:2337` (G11). | Trung bình |
| M-4 | Checker Beerwerd KHÔNG có trong repo | `code/tools/ricks-clips-checker/` **trống hoàn toàn** (`ls -la`: total 0). Không có `measure.py`/`compare.py`/`research/` ở đâu trong repo. Chỉ một nhắc tới duy nhất: `code/blender/projects/s06_fake_tree/render_s06.py:8` (comment usage: "…+ ricks-clips-checker"). Dữ liệu đo Beerwerd (10 video, dissolve 113/154) **không có trong repo** — các con số dùng ở C-1/C-3 lấy từ bản đọc ngoài repo, cần xác minh lại từ nguồn gốc nếu đưa vào repo. | Cao — vòng đo sau render chưa có công cụ |
| M-5 | Không có file media render nào trong repo | `find . -name "*.wav" -o -name "*.mp4" -o -name "*.webm" -o -name "*.mov"` (trừ `.git`): **0 file**. Chưa có video hoàn chỉnh nào đi qua vòng render → đo → sửa. Voice chỉ nối bằng quy ước tên file (`code/src/videos/03_piggly_wiggly_vi/set.tsx:11-12`: `voice: '03_piggly_wiggly_vi/voice.wav'`); file wav do `code/tools/pvm_voice.py` (OmniVoice, chuẩn hoá tiếng Việt, cắt câu ≤16 từ) sinh ra ngoài repo; SKILL.md bước 4 trỏ host voice tới đường dẫn Windows tuyệt đối `E:\Ommivoice\voices\pvm_host.wav` (chỉ chạy trên máy đó). | Cao |
| M-6 | Dissolve thật thiếu ở nhánh Remotion | Xem C-10. `Transitions.tsx` chỉ có wipe/time_skip/flashback. | Cao |
| M-7 | SKILL.md không trỏ tới tài liệu đo | Xem C-15: không có kit-reports/, 04, 08, 10, learnings.md trong Quick Reference Map. | Cao |
| M-8 | Không có thư mục `.agents/skills/` | `find .agents -type f` chỉ có 5 file rules. Skill không discoverable theo đường chuẩn Antigravity. | Cao |
| M-9 | Không có file LICENSE cho checker (nếu định vendor) | Không kiểm tra trong audit này vì checker không có trong repo (M-4). Ghi nhận để kiểm tra khi cài. | Thấp |

---

## Ghi chú kiểm chứng khác

- **Playbook tự nhận dữ liệu** (chưa kiểm chứng độc lập trong audit này): `references/10_RICKSCLIPS_PLAYBOOK.md:1-9` — "Nghiên cứu toàn bộ 152 video · 35/35 Animated Shorts", kênh 236K subs, 489,7 triệu views, 35 video hoạt hình 07/10–07/12/2026, ~334 triệu views, TB ~9,54M/video. Các con số này là claim trong repo, không phải kết quả audit.
- **Golden images:** `animated-shorts-kit/references/golden/README.md` — "CHỈ CHỦ KÊNH mới được phép thêm hoặc thay đổi ảnh chuẩn" — quy tắc này nhất quán, không xung đột.
- **Caption pipeline đã nối:** `code/src/engine/core/captions.ts` (validator ngữ nghĩa tiếng Việt, dùng bởi `check_story.ts` S6 CAPTION: không tách từ ghép/tên riêng/số+đơn vị) + `code/tools/gen_ricks_captions.py` + render trong `Video.tsx:169`. Caption không phải thiếu sót.
- **Voice pipeline đã nối:** `code/tools/pvm_voice.py` (OmniVoice GPU, chuẩn hoá tiếng Việt trước TTS, chia câu ≤16 từ, `trim_silence`) + `code/tools/voice_lipsync.py`; video nối voice qua `set.tsx` → `AUDIO.voice`. Thiếu sót duy nhất là file voice không có trong repo (M-5) và đường dẫn host voice tuyệt đối Windows.
- **Cổng kiểm đã đúng hướng:** `pvm-production.md:10` — Blender gate `≤ 2 hard cuts` khớp F03; `gates.ts` (`PVM_STRICT_STORY=1`, `hard=0`, S1–S9) cho nhánh Three.js; `06_CHECKS.md:31-32` (S3_STATIC ≤2,5s Short; S4_REPEAT ≤25%, ≥3 locs).
- **08_PREMIUM_LIGHT đã có luật AO-skip-mặt:** `references/08_PREMIUM_LIGHT.md:17` (Lite: "no purple 'AO' on faces") và `:35-36` ("AO skips paper-white faces" — bug mặt tím trong đám đông). Luật này thuộc chuỗi post Three.js, không phải `use_gtao` Blender (xem C-6).
- **Chưa kiểm tra chiều ngược của C-14:** audit chỉ grep `rick-style-short` trong `animated-shorts-kit/` + `.agents/` (0 kết quả). Chưa kiểm tra `rick-style-short/` có trỏ về `animated-shorts-kit` hay không.


---

# PHẦN B5 — NGUYÊN VĂN: Mromidev-Ref-Hoc-Tom-Tat.md

> Nguồn: `~/workspace/your_files/Mromidev-Ref-Hoc-Tom-Tat.md` (163 dòng)

# Học toàn bộ ref mromidev/claude-animated-shorts — Tóm tắt để chỉ ra

Nguồn: https://github.com/mromidev/claude-animated-shorts (MIT, 6.685 star, cập nhật 10/12/2026).
Ngày học: 10/12/2026. Đã tải toàn bộ thư mục `references/` về máy và đọc hết phần chữ, xem mẫu frame.

## 1. Toàn bộ ref gồm những gì — 67 file

| Nhóm | Số file | Dung lượng / nội dung |
|---|---|---|
| `references/STYLE_BIBLE.md` | 1 | 3.615 byte, 44 dòng. Công thức đo từ 20 short mới nhất, 30/10/2026 |
| `references/reports/CONTEXT.md` | 1 | 4.788 byte. Brief chung cho 7 agent đo đạc |
| `references/reports/*.md` | 7 | characters 48.362, depth 32.449, grade 27.287, lighting 42.547, motion 28.092, outlines 36.391, textures 67.164 byte. Tổng ~291 KB, ~4.400 dòng |
| `references/frames/shortNN_0060.jpg` + `shortNN_0180.jpg` | 38 | 2 frame/short (giây 2 và giây 6), 540×960, ~32–115 KB/file. **Lưu ý đã kiểm chứng: `short15_0180.jpg` và `short17_0180.jpg` KHÔNG tồn tại — file chỉ 14 byte, nội dung `404: Not Found`. Thực tế chỉ 38 frame, không phải 40.** |
| `references/sheets/shortNN_sheet.jpg` | 20 | 1 sheet/short, 60 frame/sheet, ~580 KB–1,1 MB/file, tổng ~16 MB = 1.200 frame. **Đã sửa: mỗi sheet KHÔNG phải 60 frame liên tiếp trong 2 giây — là 60 frame lấy 1 frame/giây rải khắp video (~60 giây), caption chạy từ hook tới payoff. Sheet cho thấy toàn bộ cấu trúc shot của video. Khác với sheet `golden/` của PVM (4 giây, 10 fps, 40 frame).** |

**Đọc hết toàn bộ (10/12/2026, theo yêu cầu “đọc tất cả không bỏ qua”):** 7 báo cáo + CONTEXT + STYLE_BIBLE + SKILL.md đọc từng dòng/từng bảng, 38 frame + 20 sheet xem từng ảnh (1.200 frame). Kết quả trích xuất đầy đủ của 6 phần đã lưu trong workspace (agents output). Các điểm sửa so với bản tóm tắt lần đầu: (1) sheet là 1 fps rải khắp video, không phải 2 giây liên tiếp; (2) short15/17 thiếu frame 0180 (404); (3) đầu ref H/W 0,93 — tròn hơn bridge (1,17), không phải “bớt tròn” mà là taper + asymmetry + tilt; (4) STYLE_BIBLE “ease-out burst” là sai, motion.md đo lại là glide đối xứng ~23 f.

Tổng cộng: 20 short gốc, 32.337 frame được đo (motion.md), 357 frame đo outline, 539 frame đo grade, 91 frame đo texture, 96 frame đo nhân vật.

**Quy tắc gốc của ref, phải nhớ đầu tiên:**
- Đây là tài liệu nghiên cứu riêng (private study). Không upload, không publish, không gửi frame/sheet đi đâu.
- Không copy script, nhân vật, shot của kênh gốc. Story, nhân vật, giọng đọc luôn là của mình.
- Không nhắc tên kênh trong voice-over hay mô tả video.
- Code/docs MIT, nhưng frame/sheet chỉ để học style, không phải tài sản dùng lại.

## 2. STYLE_BIBLE — công thức tổng (20/20 short đều theo)

- Định dạng: dọc 1080×1920, 30 fps, 31–78 giây (median ~60 giây), giọng bắt đầu ở frame 1–4, không intro/logo/outro/CTA.
- Giọng: 1 nam narrator, nhanh và đều 3,5–4,1 từ/giây (median 3,7), gần như không ngắt (tổng khoảng lặng >0,25 giây chưa tới 1 giây/video).
- Âm lượng: -14 LUFS, LRA ~2,4 LU (nén mạnh). Nhạc/SFX chỉ thấp hơn giọng ~5–10 dB.
- Caption: 1 từ (đôi khi 2–3 từ) mỗi lần, trắng đậm viền đen mỏng, giữa-dưới, đổi cứng theo từng từ. Lưu ý: SKILL.md của mromidev đặt quy tắc riêng là KHÔNG caption trừ khi user yêu cầu.
- Kịch bản 20/20: (1) Hook = nghịch lý nói như sự thật, câu 1, 10–16 từ. (2) Setting 1–2 dòng, hiện tại, chi tiết cụ thể. (3) Leo thang 3–6 beat, có thoại chế giễu ngắn. (4) Beat bí ẩn “Wait, …?”. (5) Pivot “You see,” (14/20 video) → cơ chế thật + ẩn dụ đời thường. (6) Payoff mỉa mai 1–2 câu cuối, kết ngay ở từ cuối.
- Hình: nhân vật 2D phẳng, mặt đơn giản, viền đen mỏng, đứng trong môi trường 3D toon. Môi trường vẽ tay, màu bão hòa, viền mực đen mỏng trên hình học 3D, DOF nền mềm, sáng ấm + bóng xanh/tím, light pool cũng nhuộm lên nhân vật.
- Màu (median/video): luma mean 0,43–0,54, std 0,21–0,29, p2 0,03–0,11, p98 0,9–1,0, saturation 0,38–0,65. Ánh sáng đổi theo beat (trưa → hoàng hôn → xanh đêm).
- Camera: hard cut gần như 0–1/video (12/20 video). Chuyển cảnh = camera di chuyển liên tục: follow vật thể, whip pan có motion blur, fly-through cửa sổ, hoặc crossfade 6–8 frame khi đổi chỗ. Hold ~80% frame, push-in chậm, camera thấp, dutch tilt khi kịch tính.
- Hiệu ứng: muzzle fire, glow, sparkle, splash, speed lines, dust, nốt nhạc, sao, light shaft — sprite 2D phẳng gắn trong cảnh 3D.

## 3. 7 báo cáo đo đạc — mỗi báo cáo chỉ ra 1 thứ

### 3.1 Characters — nhân vật 2D
- Đầu: H/W 0,94 (rộng hơn cao một chút), chóp nhọn nhẹ, hàm đầy rồi thu về cằm, lệch trái/phải ~10%, nghiêng ±4°. Không phải “bớt tròn” mà là taper + asymmetry + tilt.
- Mực viền: plum #241726, dày 5% W, dày hơn ở phía dưới/phía tối (1 + 0,45·cos), chi tiết trong 0,4–0,9×.
- Mặt: mắt cách nhau 0,26 W, mặc định deadpan có mí, không blush, không catchlight, lông mày dày, miệng nhỏ ở +0,20 W, đặc điểm trượt 0,07–0,08 W về phía đang nhìn.
- Thân: người lớn cao 3,5 đầu (đầu 1 : torso 1,1 : chân 1,4), torso hình hạt đậu, chân là nét đơn 0,058 W, tay 0,052 W, bàn tay là chấm mực 0,055 W. Trẻ em 2,85 đầu.
- Sáng: mặt phải sáng luma ≥0,85, có crescent mềm ×0,89, torso gradient → ×0,6.
- Top 5: (1) sửa thân/chân tay, (2) contour đầu, (3) viền plum dày-mỏng, (4) thư viện mặt, (5) độ sáng/shading.

### 3.2 Outlines — viền mực trên thế giới 3D
- 74% cạnh hình học có viền đen (36/49 scan): silhouette, depth jump, crease lồi, tiếp xúc vật-sàn.
- Rộng ~3 px ở 1080p, gần đen #0b0a0c, gần như không đổi theo khoảng cách, DOF làm mờ nó cùng background.
- Kỹ thuật đúng: InkPass riêng, thứ tự composer bloom → ink → DOF + tone. Ink cũ (Laplacian của 1/z) không thấy crease.
- Layer NOINK cho billboard nhân vật, sky, mây, khói — nhân vật giữ viền vẽ tay 4,6 px của riêng nó, không bị viền thế giới đè lên.
- Top 5: (1) đổi InkEffect → InkPass + đúng thứ tự, (2) crease theo normal, (3) đúng rộng/màu, (4) NOINK, (5) đường vẽ trong texture (plank/mortar) chứ không nhân đôi cạnh hình học.

### 3.3 Textures — bề mặt vẽ tay, KHÔNG phải PBR ảnh chụp
- Mọi bề mặt là vài mảng màu phẳng. Đường vẽ (khe ván, mạch vữa) mỏng 3–5 px ở 1080p.
- Ván gỗ sáng L* 72–80 (bản bridge cũ chỉ 50), khe ván hẹp bằng nửa và tối gấp đôi, ~4% pitch.
- Đá trung tính, sáng (C* ~10, L* ~75 dưới nắng), vữa mỏng và sáng hơn nhiều (ΔL* ~18).
- Sắt/thép không được đen: L* tối thiểu 19 (trừ mực), sắt #4b5468, highlight vẽ tay mới đọc ra kim loại.
- Nước: gradient theo góc nhìn, crest thưa 1,6/1,0/0,8%, không vệt dọc. Nước hoàng hôn tím-xanh bão hòa.
- Trời: 4 stop theo độ cao, đỉnh #3d95ee ban ngày; mây 3 tông, bụng tím lavender.
- Top 5: (1) sky gradient, (2) nước, (3) ván deck, (4) đá, (5) sắt/gỗ thoát khỏi màu đen.

### 3.4 Lighting — ánh sáng 2 tông
- Ban ngày: nắng az 75 / el 48, lit [1,58, 1,5, 1,33], shade [0,30, 0,29, 0,36], bóng ấm Y 0,49–0,52 (không xám, không tối gấp đôi).
- Hoàng hôn: nắng thấp az 6 / el 7, backlit, key #FFB36B ×1,5, bóng tím-xanh (B gấp ~3 lần lit), trời #ffc47c → #8a6f8a, mặt trời #ffcf9e + bloom.
- Bóng nhân vật: blob mềm dưới chân, Y ~0,6, lệch theo hướng nắng; ban ngày tắt cast shadow của card, hoàng hôn bật bóng dài.
- Nhân vật (card phẳng) không phát sáng (no emissive), nhuộm màu theo cảnh, mặt sáng V 0,86–0,97, gradient theo hướng nắng ~14% (đầu) / 20–25% (torso).
- Specular chỉ trên kim loại. Không có SSAO.
- Top 5: (1) bóng 2 tông, (2) hoàng hôn backlight, (3) card shading, (4) nắng ban ngày từ bên + freeze theo shot, (5) blob shadow.

### 3.5 Depth — DOF, sương, bloom, bố cục
- DOF chỉ ở ~1/3 thời lượng (CU/MS/insert), cInf 12–14 px (CU/MS), 8 px (FS), 5 px (WS), foreground 15–24 px, focus vào mắt hàng trước.
- Fog = màu chân trời, tuyến tính 25→420 m (ngày), 20→360 m (hoàng hôn).
- Sky: đỉnh #5e93d9, chân trời sáng hơn 1,28×; hoàng hôn chân trời #ffd08a.
- Bloom chỉ trên nguồn phát sáng thật: threshold 1,0, levels 6, radius 0,6, intensity 0,5. Mặt trắng không bloom.
- Foreground prop ở ~1/3 shot MS/CU, chiếm 10–25% cạnh frame, ở 0,3–0,5× khoảng cách focus.
- Top 5: (1) DOF đúng shot, (2) aerial perspective/fog, (3) sky gradient, (4) foreground framing, (5) bloom chỉ emissive.

### 3.6 Grade — màu và tone (sau tone mapping)
- Ban ngày sau grade: median Y' 0,436 → 0,577 (ref 0,571), p99 0,78 → 0,89, colourfulness 66 → 86 (ref 83), lit C* p90 37 → 53 (ref 55).
- Bóng nhẹ hơn, xanh-tím, tỉ lệ lit/shadow ~3,5:1, shadow L* 42–55.
- Bỏ vật liệu đen thuần, thay bằng dark có màu L* 16–22, mực chỉ chiếm 2–2,6% frame (non-ink p5 0,07 → 0,23).
- Albedo theo hue: đỏ #e85648, xanh lá #7fbc4e, gỗ #e3b684, trời #5997e2.
- Hoàng hôn: trời tím #6a4f8c + chân trời đào, bóng tím, accent đỏ/hồng.
- Top 5: (1) GradeEffect sau tone mapping, (2) nhuộm lại bóng, (3) bỏ đen thuần, (4) tăng chroma/lightness albedo, (5) preset hoàng hôn riêng.

### 3.7 Motion — camera và diễn xuất (BÁO CÁO NÀY SỬA LẠI STYLE_BIBLE)
- **Cảnh báo quan trọng: ngữ pháp “ease-out burst” trong STYLE_BIBLE là SAI.** Nó đến từ phase correlation số nguyên, không thấy chuyển động dưới ~4 px/f. Đo lại đúng: camera reference là ease-in-out đối xứng, ~10 f vào / ~10 f ra, tổng ~23 f, đỉnh median 14–16 px/f.
- Camera gần như không bao giờ đứng yên: 65% frame có chuyển động, hold thật (<0,3 px/f) chỉ 10%, drift 24%, move 65%. Push-in liên tục 0,14%/f ngay cả frame tĩnh. Không có handheld float.
- Move: 6 lần/10 giây, đỉnh p90 16,9 px/f. Whip ≤93 px/f luôn kèm blur nặng.
- Nhân vật animate on ones, không line boil, không squash/stretch, phản ứng landing 0–3 f TRƯỚC từ.
- Đi bộ: bob 3–7% chiều cao, nghiêng 1–7° mỗi bước, bước 9–12 f, chân đứng bám đất (không trượt).
- Chớp mắt: mỗi 0,5–2,3 giây, 4 frame (nửa/nhắm/nhắm/nửa), chớp mỗi lần đổi biểu cảm.
- Impact: kick 6–7 frame, đổi dấu mỗi frame (~3 px ở 720p, roll ±0,23°), không rung 15 frame 6,4 Hz.
- Top 5: (1) snap 3 frame → glide/cut, (2) push-in mọi hold + roll ở beat nhấn, (3) walk/march, (4) blink + reaction lead, (5) impact grammar.

## 4. SKILL.md của mromidev — giá trị look cuối (sau 4 vòng verifier)

Bridge short 67 giây đạt: colour day 7, golden 5–6, lighting 5–6, ink 6, textures 5–6, characters 7, depth 6–7, composition 6–7 (từ 5/3/4/5/4/7/4/6 lúc đầu).
- Light day: az 75/el 48, sky #3e7fd2 → #b8d0ec, fog = horizon, 25→300 m, uSat 1,08.
- Light golden: az 6/el 7, sky #ffc47c → #8a6f8a, sun #ffcf9e + bloom.
- Ink: #030303, 5,1 px gần (6 m) → 3,3 px xa (90 m) ở 1080×1920, crease ×0,8 từ 35°, character trên layer NOINK.
- Lens: cInf ở 1080: CU sông 15–16, close-up 12–14, MS 10–12, park 7, golden sway 5, wide 0.
- Post: ink → lens pre → lens main → bloom (thr 1,0, int 0,5, 6 levels, radius 0,6) → NEUTRAL tone map → grade, MSAA 4. Grain TẮT (ref không có grain; grain làm file 2K từ ~250 MB lên 910 MB).
- Nhân vật: đầu bean h/w 0,94, mực plum #241726, mắt cách 0,26 W, không blush, cao 3,5 đầu, chân 1,4 đầu, bob 5%, nghiêng 1–7°, bước 0,8 m, chớp 0,5–2,3 giây, bóng tiếp xúc ~0,5 dưới chân + đuôi theo hướng nắng.
- Camera: cut ở jump lớn, glide smootherstep 18–40 f, hold nào cũng creep (không hold tĩnh ≥4 f), kick flip decaying 7 f, roll 4–4,6°, foreground prop ~1/3 shot.
- Vòng look-match: đo ref trước → sandbox 1 agent/file (cam/world/mat/char/post) → merge bằng script → verifier Opus chấm /10 từng mảng + list fix theo số frame → lặp lại.
- Gotcha: Kenney teal phải recolour; camera chui vào nhà thì culler phải cắt; ink chung pass với DOF sẽ bị xóa; tham số post phải scale theo chiều cao output; Remotion bundle copy public/ (~1,3 GB) làm đầy ổ (60+ GB), phải đặt TEMP sang ổ lớn; Remotion ghi track audio câm, phải mux `-map 0:v:0 -map 1:a:0`.

## 5. Xem mẫu frame — những gì mắt thấy khớp với số đo

- short01_0060 (giây 2, tàu biển): deck ván sáng L* cao, khe ván mỏng tối, biển xanh, buồm đỏ/trắng, nhân vật nhỏ ở dưới, mặt lớn mờ chồng lên là cross-dissolve đang chuyển cảnh.
- short01_0180 (giây 6, đêm trên tàu): nhân vật treo ở mũi tàu, thân cam có gradient, mặt trắng sáng, nền biển/tàu tối, dây thừng 3D.
- short06_0060/0180 (vé cào/lottery): insert đồ họa phẳng 2D, chữ vàng, sparkle, số phát sáng — Ricks dùng insert phẳng cho dữ liệu, không dựng 3D cho mọi thứ.
- short17_0060 (máy slot): DOF mạnh, foreground (tờ $100, nút SPIN đỏ bóng) nét, background (guồng slot) mờ hẳn — đúng cInf 12–16 px ở CU.

## 6. Đối chiếu với repo PVM của bạn — chỉ ra 3 nhóm

### Đã có (đừng lấy lại)
- 7 báo cáo + CONTEXT.md trong `animated-shorts-kit/reference/kit-reports/` — giống hệt byte-by-byte bản gốc. Nhưng `SKILL.md` không trỏ tới chúng, nên Antigravity không đọc.
- Playbook 35 video của bạn chi tiết hơn về kịch bản/tựa đề/nhóm chủ đề, và đã Việt hoá.

### Chưa có (đây mới là thứ đáng lấy)
- `STYLE_BIBLE.md` — chưa có trong PVM.
- 38 frame + 20 sheet (1.200 frame) — chưa có. PVM chỉ có 8 sheet `golden/ricks_ref` (mỗi sheet 4 giây).
- `templates/bridge/` — code mẫu chạy được, look đã chốt bằng số.
- `templates/audio/` — SFX/nhạc tổng hợp bằng code.
- `templates/scripts/` — `bridge-stills.mjs`, `sbs_sheet.py`, `short_qa.py`, `bridge_merge.py`.
- Vòng look-match có sandbox + verifier chấm /10 (PVM có look_compare.py 6 chỉ số + qa_motion.py nhưng không có vòng này trong SKILL.md).

### Xung đột — phải chốt 1 hướng trước khi lấy thêm
1. **Camera:** STYLE_BIBLE nói ease-out burst (SAI, motion.md đã sửa) vs PVM `ricks_ease_40` (đỉnh 40%) vs `camRicksGlide` smootherstep đối xứng ~23 f. Hướng đúng theo motion.md: ease-in-out đối xứng ~23 f, đỉnh 14–16 px/f, push-in 0,14%/f.
2. **Nhân vật:** mromidev 3,5 đầu, đầu bean 0,94 vs PVM stickman đầu tròn trắng, 1,5–2 đầu. Không thể lấy cả hai.
3. **Thế giới:** mromidev/ref = bề mặt phẳng vẽ tay, L* tối thiểu 19, KHÔNG PBR ảnh chụp. Playbook PVM viết PBR 2K + HDRI + high-poly — đi ngược ref.
4. **Giọng/caption:** mromidev tiếng Anh 3,7 từ/giây, 1 narrator, không caption. PVM tiếng Việt ~4,9 âm tiết/giây (đo thực tế trong learnings.md), caption 1–3 từ, OmniVoice. Số tiếng Anh không bê nguyên sang.
5. **GTAO:** SKILL.md PVM ghi `use_gtao=False`, pvm-style.md ghi bật `True`. Ref nói: không có SSAO, contact = ink + blob.

## 8. Áp dụng cho tiếng Việt / người Việt — đây mới là hướng của PVM

**Nguyên tắc: look hình học (mục 3) giữ nguyên, lớp ngôn ngữ + con người Việt hoá hoàn toàn. Mromidev chỉ là tiếng Anh, không caption, không có yếu tố Việt nào.**

| Hạng mục | Mromidev / Ricks gốc (tiếng Anh) | PVM — tiếng Việt / người Việt (đã có trong repo, cần giữ) |
|---|---|---|
| Kịch bản | Hook nghịch lý câu 1, pivot “You see,”, payoff mỉa mai, 55–70 giây, ~3,7 từ/giây | 56–66 giây, ~190–225 từ tiếng Việt, đọc 3,2–3,5 từ/giây (playbook); đo thực tế OmniVoice ~4,9 âm tiết/giây (learnings.md). Pivot dịch theo nghĩa, không dịch word-by-word: “Chuyện là…”, “Hoá ra…”. 2 mode: `WITTY_RICKS` và `CINEMATIC_HISTORY` (lịch sử bi tráng, anh hùng dân tộc, lời thề/khẩu lệnh thật, kết dư âm 1,5–2 giây + fade chậm, không cắt giật) |
| Giọng đọc | 1 narrator nam tiếng Anh, gần như không ngắt | 1 narrator tiếng Việt giọng chuẩn Bắc (quy tắc chung của user), OmniVoice, -14 LUFS, cắt lặng -58 dB đệm 90 ms, nhân vật `pvm_host` khi phù hợp |
| Caption | Không caption (trừ khi yêu cầu) | **Bắt buộc có:** 1–3 từ, Be Vietnam Pro Black 900, viền đen dày, không hộp nền, MarginV=420, ngắt cụm theo `\|` (không tách từ ghép/tên riêng/số+đơn vị), tô màu `[[Nhân Vật]]` #FFD43B, `{{Địa Danh}}` #4DABF7, `<<Số Liệu>>` #FF922B |
| Nhân vật | Bean 3,5 đầu, đầu H/W 0,94, mặt trắng | **Identity riêng của PVM (không phải Ricks):** đầu tròn trắng #fdf9f6 luôn sáng ~0,97, mắt chấm + miệng nét đơn, thân 1,5–2 đầu, viền mực #241726/#0b0a0c. Mô phỏng sát đặc điểm nhận diện thật của nhân vật lịch sử/nghề nghiệp Việt. Cặp nhân vật cùng khung khác nhau ≥2 đặc điểm hình khối. Cấm khung chỉ thấy chân/thân không thấy mặt (trừ macro đạo cụ) |
| Biển hiệu / đạo cụ chữ | Tiếng Anh | **Đúng ngôn ngữ & thời đại của bối cảnh:** chủ đề VN → tiếng Việt đúng thời kỳ; cấm lọt biển tiếng Việt vào cảnh nước ngoài và ngược lại; cấm nhét câu dẫn chuyện lên biển hiệu |
| Bối cảnh VN | Không có | `vietnam_modern`: phòng đúng tỉ lệ 3,6–3,8 m, cửa hàng có hốc sâu thật, đường phố VN đủ bó vỉa/vạch kẻ/quán trà đá/cột điện/xe di chuyển. Bối cảnh lịch sử VN theo đúng thời kỳ |
| Chống reup | Không có | 3 lớp: watermark `PVM · @pvm219`, BrandMark3D trên đạo cụ hiện đại (cấm sai bối cảnh lịch sử), giọng OmniVoice + câu chốt “kể cho tôi và mọi người nghe ở bình luận nhé” |
| Tiêu đề | Tiếng Anh | 4–8 từ tiếng Việt, gọn dưới 55–65 ký tự, không emoji, không in hoa toàn bộ, không gắn #shorts trên tiêu đề |

**Cái không được Việt hoá bằng cách dịch kịch bản Ricks sang tiếng Việt rồi đọc lại:** story, nhân vật, shot của kênh gốc không được copy — phải viết câu chuyện mới về người Việt / lịch sử Việt / đời sống Việt, chỉ lấy công thức kể (hook → leo thang → beat bí ẩn → pivot → payoff) và look hình học.


- Nhân vật: 3,5 đầu (hoặc giữ 1,5–2 đầu của PVM thì phải ghi rõ là identity riêng, không phải Ricks), đầu bean, mực plum, mặt luma ≥0,85, chớp 0,5–2,3 giây.
- Ink thế giới: ~3 px ở 1080p, #0b0a0c, 74% cạnh có viền, NOINK cho nhân vật.
- Màu: luma median ~0,57, non-ink p5 ~0,23, lit C* p90 ~55, sky đỉnh #5e93d9.
- Sáng: bóng ấm Y ~0,5 ban ngày, bóng tím-xanh hoàng hôn, blob shadow dưới chân.
- DOF: ~1/3 thời lượng, cInf 12–14 px CU, focus mắt.
- Camera: glide ~23 f, đỉnh 14–16 px/f, push-in 0,14%/f, hold không tĩnh ≥4 f, kick 6–7 f.
- Kịch bản: 56–66 giây, hook nghịch lý câu 1, “You see / Chuyện là…” ở giây 3–4 hoặc 42–48, payoff mỉa mai, không CTA sáo rỗng.


---

# PHẦN B6 — NGUYÊN VĂN: report.md (đo thử Beerwerd checker)

> Nguồn: `~/workspace/ricks-checker-test/gauge-test-shot/report.md` (108 dòng)

# Ricks_Shot3D_Parallax_10s.mp4 against Rick's Clips

11 of 20 checks lie inside the range of the ten reference Shorts. 1 shots (automatic draft (shots.py rules)), 10.0 s.

## In words

Measured, this video is still far from Rick's Clips in editing (shot length and joins). 11 of 20 checks are inside the range of the ten originals.

Like theirs: colour, animation rate and loudness.

The biggest differences:

1. Shots are longer: each picture is held longer than theirs — yours 10.0 s, theirs 1.8–5.5 (median 2.6): far outside their range (1.2 times its width). In shot 1 (0:00.0).
2. The picture is flatter: less contrast — yours 133 Y', theirs 165–201 (median 171): clearly outside their range. In shot 1 (0:00.0).
3. The brightness inside a shot is steadier — yours 0.0 Y', theirs 6.1–13.5 (median 9.3): clearly outside their range. In shot 1 (0:00.0).
6 smaller differences are in the table below.

Patterns: 4 of 13 measured patterns of the style hold. Not held: P023 shot count and cutting density: 10–22 shots per video, three density levels (yours: 6.0 shots/min (1 shots)); P024 shot duration profile: short shots mixed with a few long takes that carry about half of the running time (yours: shots of ≥ 5 s hold 100 % of the time); P025 first cut arrives within the first seconds; the video opens directly on the protagonist in motion (yours: frame 0 differs by 0.0 Y′; opening camera speed 0.06 % width/s); P029 the frame is practically never locked off (yours: camera moving 92); P031 push-in is the default move: seven of ten shots end closer than they began (yours: 100 % of shots grow > 3 % (push in)). 4 more in the Patterns table.

117 more patterns (drawing, sets, effects, acting) are judged from the stills, frame strips: see to_judge.md. The script was not checked: there is no transcript.

The numbers cannot judge drawing, outlines, shading or how figures and sets are built. Put the stills beside the originals before calling the video close.

## Differences, biggest first

| # | What | Yours | Theirs: range (median) | Off by |
|---|---|---|---|---|
| 1 | **Shot length (median)**: shots are longer: each picture is held longer than theirs | 10.0 s | 1.8–5.5 (2.6) | 1.2× the range |
| 2 | **Contrast (p95 - p05)**: the picture is flatter: less contrast | 133 Y' | 165–201 (171) | 0.9× the range |
| 3 | **Light change inside a shot (luma IQR)**: the brightness inside a shot is steadier | 0.0 Y' | 6.1–13.5 (9.3) | 0.8× the range |
| 4 | **Shadows (5th percentile luma)**: shadows are lifted: blacks look grey | 67 Y' | 2–39 (30) | 0.8× the range |
| 5 | **Shots per minute**: fewer shots per minute | 6.0 /min | 10.7–21.6 (18.3) | 0.4× the range |
| 6 | **Zoom / push-in rate (median per shot)**: less push-in or pull-out: framing changes less | 0.84 %/s | 5.15–15.93 (9.66) | 0.4× the range |
| 7 | **Camera speed (median per shot)**: the camera moves more slowly | 3.9 % width/s | 12.0–41.4 (27.3) | 0.3× the range |
| 8 | **Sharpness (Laplacian variance)**: the picture is softer | 358  | 527–2499 (1423) | 0.1× the range |
| 9 | **Camera moving (share of time)**: the camera stands still more: their camera almost never stops | 92 % | 92–100 (98) | 0.1× the range |

## Like theirs

| What | Yours | Theirs: range (median) |
|---|---|---|
| Brightness (mean luma) | 119 Y' 0-255 | 60–129 (107) |
| Highlights (95th percentile luma) | 200 Y' | 178–232 (206) |
| Saturation | 0.36 HSV S | 0.31–0.57 (0.47) |
| Colourfulness | 47 M | 40–81 (62) |
| Green / magenta tint (G - (R+B)/2) | -3.1 R'G'B' | -18.9–11.2 (-3.9) |
| Warm / cool balance (R - B) | 43.1 R'G'B' | -42.5–66.7 (14.8) |
| Reds, oranges and yellows (hue 330-60 deg) | 87 % | 12–95 (51) |
| Yellow-greens and greens (hue 60-180 deg) | 2 % | 0–23 (2) |
| Cyans and blues (hue 180-270 deg) | 6 % | 3–82 (33) |
| Fine detail (edge density) | 7.6 % | 5.9–19.6 (12.0) |
| New pictures per second | 25.0 /s | 18.7–25.5 (23.1) |

## Shots outside 90 % of their shots

| Shot | Starts | What | Yours | Their shots, 5–95 % |
|---|---|---|---|---|
| 1 | 0:00.0 | camera speed: stiller | 3.89 | 4.85–100 |

Not measured: Dissolves among transitions, Dissolve length (median), Loudness (integrated), Loudness range.

## Patterns

The research found 183 patterns of the style. 30 are decided here by measure: 4 hold, 9 do not, 17 could not be measured. 117 more are judged by eye (to_judge.md), and 11 need listening. Without a transcript (not requested), 25 script patterns are skipped; the rest is checked as usual.

| Pattern | Holds | Yours | Theirs |
|---|---|---|---|
| P023 Shot count and cutting density: 10–22 shots per video, three density levels | **no** | 6.0 shots/min (1 shots) | 10.7–21.6 shots/min |
| P024 Shot duration profile: short shots mixed with a few long takes that carry about half of the running time | **no** | shots of ≥ 5 s hold 100 % of the time | 26–81 % |
| P025 First cut arrives within the first seconds; the video opens directly on the protagonist in motion | **no** | frame 0 differs by 0.0 Y′; opening camera speed 0.06 % width/s | 0.0–7.0 Y′; 9–156 % width/s |
| P029 The frame is practically never locked off | **no** | camera moving 92 | 92–100 |
| P031 Push-in is the default move: seven of ten shots end closer than they began | **no** | 100 % of shots grow > 3 % (push in) | 48 %–90 % |
| P078 Whole-picture stills of a quarter second or more in about half of the shots, more often late in the shot | **no** | 100 % of shots hold a still of ≥ 8 frames | 35 %–86 % |
| P114 Shot-level tone, contrast and saturation sit in a narrow, repeatable band | **no** | brightness 119; contrast 133; saturation 0.36 | 60–129; 165–201; 0.31–0.57 |
| P136 Every video swings widely in brightness between shots and contains at least one dark shot | **no** | shot brightness spans 0 levels, darkest shot 119 | spans 69–112 levels; at least one shot darker than 70 |
| P141 The opening across all directions: voice, caption, music, camera move and character action all start on the first frame | **no** | first frame luma 118; camera 0.06 % width/s at the start; words not measured | first-frame luma 55–147; camera moving from frame 0; first word at 0.00 s, 6–9 words in 2 s |
| P001 One continuous voice-over carries the whole video at 200-235 words per minute | – | skipped: no transcript (not requested) |  |
| P002 No intro and no outro: voice at full level within 0.1 s, last word 0.04-0.52 s before the end of the file | – | no audio track |  |
| P003 Pauses are short, frequent and sit only at punctuation: about 26 per minute, median 0.23 s, none of 0.5 s | – | skipped: no transcript (not requested) |  |
| P004 Sentence profile: 12-21 sentences per minute, median 9-18.5 words, long sentences broken by 2-5-word beats | – | skipped: no transcript (not requested) |  |
| P007 'You see,' opens an explanation: once per video, either right after the hook or at about two thirds | – | skipped: no transcript (not requested) |  |
| P010 No call to action, greeting, narrator 'I' or closing question anywhere in the ten scripts | – | skipped: no transcript (not requested) |  |
| P013 People are called by role, not by name; no dates; at most three figures per video | – | skipped: no transcript (not requested) |  |
| P015 Spoken-style sentence openers: 29-50 % of sentences start with So / But / And / Then / You see | – | skipped: no transcript (not requested) |  |
| P017 No dramatic pause: the reveal and the last line are preceded by the ordinary 0.2 s gap, and the bed does not drop | – | skipped: no transcript (not requested) |  |
| P030 Shots start and end in motion; moves run through the boundaries | – | no measurable boundary |  |
| P037 Transition repertoire: the short cross-dissolve is the default join; one video is cut-led | – | not measured |  |
| P038 Dissolve length: about six frames (a quarter of a second), 4–8 frames in four cases out of five | – | not measured |  |
| P125 Master: about -14 LUFS integrated, loudness range 1.6-3.5 LU, true peak -1.1 to -2.9 dBTP, 48 kHz stereo, no clipping | – | no audio track |  |
| P126 Loudness is flat over the running time; the loudest moment lies in running speech in the middle, never at the final effect | – | no audio track |  |
| P127 A continuous bed fills every pause: the mix never falls silent, and the pause floor sits 15-19 dB under the voice | – | no audio track |  |
| P128 Stereo: a centred, practically mono mix (correlation 0.98-1.00, side 21-32 dB under mid) that widens only in short bursts | – | no audio track |  |
| P133 Every shot is spoken over: 163 of 164 shots contain narration, at 3.3-3.9 words per second | – | skipped: no transcript (not requested) |  |
| P027 The video ends on a settled final picture, without fade-out or end card | yes | last 12 frames at 0.88 % width/s; last frame differs by 0.0 Y′ | 0.1–7.1 % width/s (9 of 10); within 1.9 Y′ |
| P041 Absent editing devices: no fades through black or white, no geometric wipes, no title or end cards | yes | no fade | no fade through black or white |
| P076 Motion is rendered at the full frame rate: no stepped (on-twos / on-threes) cadence | yes | new pictures per second 25.0 | 18.7–25.5 |
| P142 The ending across all directions: last caption word on the last frame, voice ends 0.04-0.52 s before the file, camera nearly at rest, an effect in the last shot, no fade | yes | camera 0.88 % width/s at the end, last frame step 0.0 Y′ | camera nearly at rest; no fade; last word ends 0.04–0.52 s before the end |

To judge by eye and from the transcript (statements in to_judge.md): stills P028, P044, P045, P047, P048, P049, P050, P061, P062, P063, P064, P065, P066, P067, P068, P069, P175, P070, P071, P072, P073, P074, P176, P177, P178, P179, P075, P180, P095, P096, P101, P102, P104, P105, P109, P112, P113, P119, P120, P122, P138, P145, P146, P147, P148, P150, P154, P181, P182, P165, P166, P169, P170; frames P026, P032, P033, P034, P035, P036, P039, P040, P042, P043, P046, P051, P052, P053, P054, P055, P056, P057, P058, P059, P060, P077, P079, P080, P081, P082, P083, P084, P085, P086, P087, P088, P089, P090, P091, P092, P093, P094, P097, P098, P099, P100, P103, P106, P107, P108, P110, P121, P123, P124, P139, P151, P153, P155, P156, P159, P161, P163, P164, P168, P172; context P149, P152, P183.

Skipped without a transcript: P001, P003, P004, P007, P010, P013, P015, P017, P133, P005, P006, P008, P009, P011, P012, P014, P018, P019, P020, P021, P022, P140, P167, P173, P174.

To listen to (Claude cannot hear the mix): P111, P129, P130, P131, P132, P135, P144, P157, P158, P160, P162.

Not rules of the style, so never counted: R001, R002, R003, R004, R005, R006, R007, R008, O001, R009, U001, O006, R010, R011, U002, R012, R013, U003, R014, O002, O007, O003, O004, O005, U004, R015, R019, R016, U005, R017, R018 (rejected by the research, seen once, or undeterminable).

Captions are not checked, so the caption patterns are left out: P016, P115, P116, P117, P118, P134, P137, P143, P171.


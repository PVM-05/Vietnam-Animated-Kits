# PVM Post-Publish Analytics & Learnings Log (`learnings.md`)

> Sau **3–7 ngày** kể từ khi đăng mỗi video Short hoặc Long-form, tổng hợp số liệu từ YouTube Analytics vào bảng dưới đây và rút ra 1–2 bài học cụ thể để áp dụng ngay cho kịch bản tiếp theo.

## Chuẩn đo lường đã xác lập (từ 16 video tiếng Việt thực tế)
- **Tốc độ đọc tiếng Việt thực tế (OmniVoice):**
  - **Short:** `~4.9` âm tiết/giây (`~295` âm tiết/phút → Short 45–60s ≈ `220–290` âm tiết).
  - **Long-form:** `~4.4` âm tiết/giây (`~265` âm tiết/phút → mỗi chương 60s ≈ `265` âm tiết).
  - **Trung bình chung:** `4.54` âm tiết/giây (`~272` âm tiết/phút).
- **Âm lượng nhạc nền BGM chuẩn:** **`-15 dB`** (đã khóa chuẩn duy nhất trong `code/tools/pvm_voice.py` và `02_STORY_FORMULA.md`, hậu kỳ `-14 LUFS`).

---

## Nhật ký theo dõi video (3–7 ngày sau xuất bản)

| Video ID | Định dạng | Ngách | Ngày đăng | Views (7d) | Giữ chân 3s / 30s | AVD (%) | CTR (%) | Điểm làm tốt | Điểm cần sửa cho tập sau |
|---|---|---|---|---|---|---|---|---|---|
| `06_bach_thai_buoi` | Short | Lịch sử | 2026-12-08 | *(chờ đo)* | *(chờ đo)* | *(chờ đo)* | *(chờ đo)* | Bến sông 3D riêng + bài đăng ảnh tư liệu thật | Áp dụng `beats.json` + `Crowd` + `S1–S9` cho tập sau |


## Bài học Rút kinh nghiệm Kỹ thuật 3D & Hậu cảnh (Bắt buộc đọc trước mỗi video mới)
- **Không để khoảng trống thừa thãi ở rìa hậu cảnh (`2026-12-08`):** Dãy nhà phố không được dừng cụt ở `x = ±9.5` làm lộ mảng trống hai bên mép khung camera; luôn kéo dài nhà/cây nối tiếp vượt mép trái–phải và đặt lớp hậu cảnh tầng 2 (`CityBackdropVN` cho phố thị hoặc núi/cây/đồi cho thiên nhiên).
- **Bầu trời sinh động theo thời tiết (`2026-12-08`):** Mọi cảnh ngoài trời bắt buộc gắn `SkyWeather3D` (`sunny`, `golden`, `cloudy`, `night`, `rain`, `storm`) để có mây trôi, trăng/sao, mưa rơi hoặc chớp theo đúng bối cảnh câu chuyện.
- **Không dùng model sách tấm ván (`bookshelf-5e881a.glb`) hay máy bán nước tiếng Anh (`SODA`) cho nhà/tạp hóa VN:** Luôn dùng `BookshelfVN`, `BeverageCoolerVN`, `LandscapeArtVN`, `GroceryShelvesVN` trong `vn_props.tsx`.
- **Thời lượng Long-form bắt buộc > 8 phút (`2026-12-08`):** Mọi video Long-form (`1920×1080`) phải đạt tối thiểu **trên 8 phút (`>= 480 giây`, khuyến nghị 8–12 phút / 8–12 chương sâu)**, càng dài và có chiều sâu càng tốt (không làm Long-form ngắn 2–3 phút).
- **Câu chốt chuẩn kênh (`2026-12-08`):** Kết video dùng cách xưng hô tự nhiên **"kể cho tôi và mọi người nghe ở bình luận nhé"** (thay vì *"kể cho PVM"*).
- **Chống bóp giọng AI OmniVoice (`2026-12-08`):** Luôn làm sạch dấu `—`, `:`, `;`, dấu nháy, `%` → `phần trăm` bằng `sanitize_tts_text()` và tự kiểm tốc độ đọc thật `2.6–6.2 từ/giây` + retry tự động trong `pvm_voice.py`.

### Bài học rút từ `finn-x-blender-mcp` (`G10` & `G11` — Thứ tự sửa lỗi & Nhịp điện ảnh)
- **Thứ tự sửa ảnh test xấu (`G11 Triage`):** Luôn sửa theo đúng thứ tự **1. Bố cục & góc máy → 2. Vật chính → 3. Ánh sáng (Key + Rim + Fill, không để cảnh tối đen bệt) → 4. Chi tiết/Texture**. Không mất thời gian chỉnh đèn hay texture khi bố cục chưa đạt.
- **Nhịp chuyển động 30fps (`G10`):** Pop-in `8–12 frame` có overshoot `5–10%`, hiện lệch nhóm `3–6 frame`, tối đa **4 vật chuyển động cùng lúc**, luôn chừa 1 nhịp tĩnh ngắn cuối cảnh để dễ cắt dựng.
- **Chuyển thể trọn bộ 10 component kể chuyện điện ảnh vào `kits/story_cards.tsx`:** `Newspaper3D`, `CaseFileDesk3D`, `WarRoomTable3D`, `PhotoParallax3D`, `RetroTV3D`, `PhoneScreen3D`, `CrowdStat3D`, `CalloutLabel3D`, `DominoChain3D`, `LineGraph3D`.

### Bài học rút từ `ricksclips-style` (19 video Ricks Clips thật ~33.000 frame)
- **Cổng đo chuyển động `code/tools/qa_motion.py`:** Chạy trực tiếp trên `.mp4` (tự nhận diện `9:16` Short / `16:9` Long, che vùng phụ đề PVM) để đảm bảo video không có đoạn chết/đứng im quá `0.7s` (Short) hoặc `1.2s` (Long).
- **Cắt khoảng lặng an toàn `-58 dB` đệm `90ms` (`tighten_voice_silence` trong `pvm_voice.py`):** Tuyệt đối không dùng `atempo 1.1x` làm nhòe giọng và không cắt ở ngưỡng `-45 dB` vì sẽ cụt đuôi phụ âm/hơi thở.
- **Triple Hook + Frame 0 đang hành động ngay + xếp chồng `>= 4/7` lớp chuyển động + `~8 SFX / 10s`.**

### Bài học bắt buộc sau kiểm duyệt Short `v2_s02_broken_window` (09/12/2026)
1. **SFX phải đúng hành động thật, khớp đúng frame:** Không bao giờ dùng tạm `boom.wav` (tiếng nổ) hay `shock.wav` (còi báo động) cho cảnh đập vỡ kính — phải tải đúng foley thật (`glass_break.wav`) và đồng bộ chính xác tới từng frame lúc búa chạm kính.
2. **Hành động đinh phải có đạo cụ 3D cầm tay + vật lý 4 nhịp + đổi trạng thái vật thể thật:** Cấm diễn tay không `act: 'work'` cho cảnh đập búa. Phải có búa 3D vung lấy đà → đập mạnh → ô kính xe chuyển thành lỗ vỡ đen có vết nứt răng cưa + mảnh kính mỏng rơi theo trọng lực + rung máy quay + đám đông giật mình ngay sau 4 frame.
3. **Đổi góc/cỡ máy quay mỗi `<= 2.5s` ở Short:** Không giữ một góc máy duy nhất suốt 5 giây (làm trượt `comp_change_every_s` trong `qa_motion.py`); luôn chuyển từ cận hành động (MCU/Macro) sang toàn cảnh phản ứng (WS/MS).
4. **Cấm lọt biển hiệu Việt Nam vào bối cảnh nước ngoài/lịch sử:** Không dùng `StreetRowVN` mặc định (có `"NGÂN HÀNG TMCP"`, `"CẮT TÓC NAM NỮ"`) cho cảnh Palo Alto 1969 hay bối cảnh nước ngoài.

### Bài học & Quy định vĩnh viễn từ phản hồi v2 `v2_s02_broken_window` (09/12/2026)
1. **Dùng giọng AI cho toàn bộ video:** Đã khóa mặc định trong `pvm_voice.py` (không tự clone giọng thật `pvm_host.wav` nữa, chỉ dùng giọng AI OmniVoice đồng nhất).
2. **Lời kể tả hành động gì thì trên màn hình PHẢI diễn thật hành động đó (cấm đứng nhìn/tay không):** Ví dụ lời kể nói *"đua nhau đập phá, tháo lốp"* thì bắt buộc phải dựng cảnh nhiều người cầm gậy/búa vung đập thật, lốp xe bị tháo tách ra lăn đi / có người ôm lốp chạy, mảnh vỡ & khói bốc lên — tuyệt đối không để 2 nhân vật đứng `walk`/`point` nhìn nhau cạnh chiếc xe nguyên vẹn.
3. **Ngõ Việt Nam phải có chiều sâu phối cảnh 3D thật:** Đã nâng cấp tận gốc `AlleyGapVN` trong `vn_architecture.tsx` lên **con ngõ sâu 16m** có 2 dãy nhà hai bên thu sâu, cửa nhỏ, ban công đua ra, cục nóng điều hòa, rãnh thoát nước, dây điện và đèn ngõ nhỏ dần về điểm tụ (xóa lỗi tường phẳng bịt sát cổng ngõ).
4. **Cấm dùng lặp/loạn SFX có sẵn — bắt buộc tự động tìm Foley CC0 đúng từng hành động (`09/12/2026`):** Không bao giờ nhồi dày đặc 18–20 tiếng `whoosh`/`shock`/`bell`/`pop` mặc định gây rối tai; mỗi video bắt buộc chạy `code/tools/fetch_cc0_sfx.py --get <tên> "<từ khóa>"` tìm đúng tiếng foley CC0 khớp từng hành động thật trong kịch bản (đặt gọn 8–11 điểm đắt giá, âm lượng êm `-14` đến `-18 dB` dưới giọng đọc).

## 2026-12-09 — Nghiên cứu toàn bộ 152 video (35/35 Animated Shorts, ~334M views) của `@RicksClips3000`
- Tra [hồ sơ áp dụng](references/18_RICKS_REFERENCE_PROFILE.md) khi dựng video mới và [sổ tay nghiên cứu](references/10_RICKSCLIPS_PLAYBOOK.md) khi cần xem bối cảnh của các thử nghiệm trước.
- **Bài học cốt lõi bắt buộc áp dụng cho mọi Short từ `s05` trở đi:**
  1. **Thời lượng vàng 56–66 giây** (26/35 video đạt TB 10,7M views; video <36s kiểu giải thích sách giáo khoa flop ở 170K–342K views).
  2. **Kịch bản 5 hồi có xung đột người thật:** 0–3s mở thẳng hành động phi lý/nghịch lý → cầu nối *"Chuyện là..."* → 1–2 câu thoại chế giễu ngắn 4–10 từ → 1 phép ẩn dụ đời thường 1 câu → kết thúc đấm thẳng không CTA sáo rỗng.
  3. **Công thức chuẩn "Hybrid Look Toon (Nhân vật) + Light PBR 3D (Bối cảnh)" — KHÔNG cel-shade phẳng 3D, KHÔNG PBR tả thực nặng:**
     - **Nhân vật (Look Toon NPR):** Đầu to hơi ngang, mặt tối giản vẽ tay, viền mực dày–mảnh 3× (dày nhất góc dưới-phải), bóng lưỡi liềm mềm trên mặt tối (tránh bẹt), đổ bóng tiếp xúc indigo rõ xuống mặt đất 3D.
     - **Bối cảnh 3D (Light PBR):** Dùng Texture PBR 2K & Model High-Poly CC0 (`fetch_polyhaven.py`), giữ `Roughness` & vân bề mặt thật nhưng **giảm Normal/Bump xuống mức nhẹ (`norm_s 0.55–0.70`, `bump_s 0.18–0.25`)** và kiềm chế specular trên lá cây để bối cảnh 3D hòa quyện tự nhiên với nhân vật 2D.
     - **Ánh sáng 3D thực tế & Lịch sử:** Đổ bóng dài mềm, phân tách nguồn sáng lạnh (ánh trăng indigo / bầu trời đêm có mây tách lớp + trăng mờ) và nguồn sáng thực tế/điện ảnh phù hợp lịch sử (gỗ mục lân tinh, đèn pin bịt kín, pháo sáng hỏa châu, chớp pháo xa), sương mù Mist & Fog Glow dịu — tuyệt đối không để bóng đêm bị bệt đen (`crushed black`).
  4. **Ánh sáng & Đổ bóng điện ảnh (`AgX - Punchy`):** Đổi ánh sáng theo hồi cảm xúc (ngày nắng xiên / đêm đèn lồng / nội thất God-Rays & Gobo song sắt / hoàng hôn rim-light), bật EEVEE Raytracing GTAO, và nhân vật 2D bắt buộc dùng **đổ bóng 2 lớp** (Contact AO + bóng chiếu hình động theo góc nắng `make_projected_shadow_mat()`), đồng thời đổi tông bóng lưỡi liềm trên đầu 2D theo ánh sáng bối cảnh.
  5. **Hoạt ảnh 2D Rig 2-Bone IK 30fps (`code/tools/stickman_rig.mjs`):** CẤM đổi chớp PNG toàn thân theo giọng nói; tách hoàn toàn lip-sync miệng khỏi tay/chân, chân khoá cứng trên đất khi đứng, tay cong mượt `quadraticCurveTo` + nội suy `smootherstep`, phụ đề 1–3 từ không chồng timing.
  6. **Luật đạo diễn "Lời nói tả gì — Hình PHẢI diễn cận cảnh đúng thứ đó" (rút từ góp ý `s05_to_vinh_dien` 10/12/2026):** TUYỆT ĐỐI CẤM làm "sa bàn đứng yên chỉ lia máy quay". Mọi chi tiết kịch bản đều phải có cảnh quay chuyên biệt + chuyển động biên độ lớn + SFX khớp 1:1:
     - Nói *"kéo pháo"* → nhân vật phải ngả lưng gồng kéo có nhịp (`pull` mạnh toàn thân + tay kéo dây) và pháo lăn tiến rõ rệt `2–3m` với bánh quay rõ.
     - Nói *"vực sâu"* → camera phải thò hẳn ra mép vực chúc thẳng xuống đáy vực mù sương để khán giả cảm nhận độ sâu thật.
     - Nói *"máy bay trinh sát"* → phải có máy bay 3D bay qua mây + luồng đèn pha quét + tiếng động cơ máy bay thật.
     - Nói *"dây đứt"* → phải cắt cận cảnh **Macro** sợi dây căng rung bần bật rồi đứt làm đôi văng tung tóe.
     - Nói *"pháo tụt / hất văng người"* → pháo phải lao lùi rõ rệt `6–8m` ở góc máy bám ngang, nhân vật bị hất phải bay nhào lộn trong khung hình rồi ngã bắn bùn.
     - Nói *"lấy thân chèn pháo / hy sinh"* → phải dựng dáng **nằm ngang ôm chặt bánh xe** (đúng tư liệu bảo tàng) và đổi biểu cảm sang **nhắm mắt thanh thản, kiên trung** (*"Nát thân, nhắm mắt, còn ôm"*), không dùng lại mặt nhăn răng chung chung.

### Bài học Rút kinh nghiệm Kỹ thuật & Cảm xúc sau kiểm duyệt `s05_to_vinh_dien_v2` (10/12/2026 — Bắt buộc cho mọi video sau)
1. **Chùm sáng thể tích (`đèn pha máy bay`, `đèn pin`, `god-rays`) CẤM dùng nón alpha phẳng cứng:** Phải dùng `mat_volumetric_beam()` trong `a_lib.py` kết hợp `Layer Weight (Facing^2.5)` + `Gradient Z` mờ dần mềm rìa hoàn toàn, tuyệt đối không để ra hình tam giác trắng cắt giấy.
2. **Pháo sáng hỏa châu thật (không dùng chấm tròn trắng đơn độc):** Phải dựng **2–3 vệt lửa vàng-cam rơi chéo từ dù nhỏ**, kéo theo **đuôi khói sáng dài uốn lượn** và phủ ánh hào quang vàng-cam ấm lên mây trời xung quanh.
3. **Nhân vật 2D phải THỰC SỰ cầm đạo cụ/dây:** Khi diễn kéo dây, cầm gậy/búa/súng, phải vẽ đoạn dây/đạo cụ đi xuyên thẳng qua đúng 2 cổ tay IK trong rig 2D, nối khớp hướng về vật 3D — cấm để tay vung khoảng không.
4. **Dây thừng 3D mảnh đúng tỷ lệ & đứt dây lộ rõ khoảng tách sợi:** Dây thừng chỉ dày `r = 0.015–0.018m` (dựng bằng đường cong mềm, cấm trụ to thô như cột gỗ). Cảnh đứt dây phải thấy rõ sợi tưa rồi **2 đầu bung tách hẳn lộ khoảng trống**, không đặt quả cầu trắng che điểm đứt.
5. **Bám đất `terrain_z(x, y)` + Vùng cấm rải cây trên đường (`|x - road_cx| >= 3.2m`):** Mọi cây/đá phải tính đúng cao độ mặt đất tại tọa độ đặt để không lơ lửng mép dốc và tuyệt đối không mọc lọt vào mặt đường dốc.
6. **Cảnh đêm điện ảnh phải đủ sáng mờ để đọc rõ hậu cảnh (`+0.35 đến +0.50 EV`):** Không để đêm quá tối mù; luôn giữ ánh trăng xanh dịu + sương mù tách lớp để người xem thấy rõ địa hình, tán rừng và bối cảnh xung quanh.
7. **Không bó máy quay chỉ vào 1 nhân vật chính — BẮT BUỘC có cảnh phản ứng cảm xúc đồng đội/quần chúng:** Khi có cao trào bi tráng/hy sinh, phải cắt riêng shot **các đồng đội cúi đầu/quỳ xuống tiếc thương** (mắt rưng rưng, bỏ mũ, ôm lấy đồng đội) để đẩy trọn cảm xúc.
8. **Quy trình Bắt buộc "Duyệt 4–5 Frame Storyboard trước khi Render Video":** TUYỆT ĐỐI không chạy render cả 800–1.600 frame video trước khi gửi cho chủ kênh duyệt trước **4–5 frame tĩnh tiêu biểu nhất** (mất ~20 giây) để chốt 100% ánh sáng, đạo cụ, góc máy, biểu cảm — tránh lặp lại lỗi và tiết kiệm thời gian render!

### Nâng cấp Kiến trúc Nền tảng Hướng A (`10/12/2026` — Bắt buộc cho mọi Short từ nay trở đi)
1. **100% Model High-Poly CC0 thật cho vật chính (CẤM ghép khối hộp/trụ `mk_cube`):** Dùng `import_real_model()` trong `code/blender/parts/scene_director.py` (đã nạp sẵn kho Poly Haven CC0: `cannon_01`, `ammo_box`, `vintage_radio_transceiver`, `metal_jerrycan_green`, `Lantern_01`, `wooden_table_02`, `Barrel_01`, `covered_car`, `ship_pinnace`, `modular_wooden_pier`, `old_military_crate`, `dead_tree_trunk_02`, `rock_moss_set_02`, `fern_02`, `island_tree_01` + 3 HDRI 2K `kloofendal_48d_partly_cloudy_puresky`, `belfast_sunset_puresky`, `dikhololo_night`).
2. **Đa bối cảnh bắt buộc (`MultiSceneDirector` — 5–7 set tách biệt mỗi Short):** Cấm giữ nguyên 1 địa điểm suốt 54 giây; mỗi Short bắt buộc chia 5–7 Collection/Set thoáng sạch, đổi cảnh mỗi `3–5s` và giữ tối đa **1–2 nhân vật trọng tâm** chiếm `50–65%` chiều cao khung.
3. **Camera 3D mượt 30fps thật + Chuyển dáng `easeOutBack` dứt khoát:** Dùng `setup_ricks_eevee_30fps()` (tốc độ ~0.45s/frame, không khựng 15fps) và bộ rig `stickman_rig.mjs` đã nâng cấp lên đường cong `easeOutBack` (`0.24s` bật dáng + overshoot nhẹ rồi giữ chắc, bỏ nhún `sin()` máy móc).

## 2026-12-10 — S?a hư?ng: th? gi?i toon v? tay, KHÔNG PBR
- Đo reference/kit-reports: b? m?t = m?ng màu ph?ng + đư?ng v? m?ng, 74% c?nh có vi?n m?c ~3px (#0b0a0c), nhân v?t không b? vi?n th? gi?i. PBR ?nh ch?p + HDRI + displacement (làm ? s06 v?ng 1-3) là SAI, t?o c?m giác '?nh th?t + nhân v?t ph?ng'.
- Gi?i pháp đ? ch?ng minh trên s06: code/blender/parts/toon_world.py (EEVEE, Shader-to-RGB 3 tông, inverted-hull ink, sky gradient + mây 3 tông, set_toon_tint theo c?nh). Frame render ~1-2s thay v? 12-20s Cycles.
- L?i c?n l?i c?n s?a: vân g? tư?ng quá thô/u?n lư?n, ?ng thép d?t (thi?u v?t highlight v? tay), nư?c nh?n góc c?nh, n?n ban đêm v?n hơi sáng.
- Tay nhân v?t: IK elbow đ? đư?c làm m?m (soft 0.42-0.75 + bodyWidth) — ki?m tra b?ng frame render, không đoán.

## 2026-12-12 — Nghiệm thu bản xem thử video 03

| Hạng mục | Trước | Sau |
|---|---|---|
| Chiều rộng phần mặt sáng ở khung thử máy quay | 148/270 điểm ảnh | 83/270 điểm ảnh |
| Cảnh giải thích ở khung 1085 | Thanh cửa xoay che mắt | Đã nhìn rõ mặt chính |
| Cảnh kết ở khung 1270 | Mặt sát mép phải | Đã nới bố cục |
| Đỉnh thật | −0,94 dBTP | −2,38 dBTP |
| Độ lớn âm thanh tích hợp | −15,00 LUFS | −15,54 LUFS |
| Số khung hình và thời lượng | 1.327 khung ở 30 khung hình mỗi giây, 44,233 giây | Giữ nguyên |

Bản xem thử đủ chín cảnh. Chuyển cảnh hòa mờ có hai lớp hình và phụ đề ở lớp riêng. Khi ghép các đoạn xuất lại, gán mốc thời gian theo thứ tự khung hình. Kiểm tra riêng số khung hình và thời lượng âm thanh. Ghép tự động theo thời lượng luồng đã làm mất hai khung trong bản trung gian.

Dùng cùng phép chiếu máy quay trong bản dựng và bộ kiểm tra. Phát hiện lỗi cắt mặt ở cảnh kết sau khi tính cả chuyển động vi mô. Giữ ngưỡng kiểm tra, sửa bố cục rồi xuất lại đoạn bị ảnh hưởng.

Còn một lỗi chặn do trạng thái phân cảnh và 128 cảnh báo ở video 03. Video 05 còn bảy lỗi về bố cục, phụ đề và thiếu phân cảnh. Beerwerd chưa chạy qua bước nạp pandas. Số đo bản xem thử lấy từ FFmpeg. Giọng đọc tổng hợp tạm đã căn theo cảnh. Chưa kiểm chứng giọng thu chính thức, nhạc nền và hiệu ứng âm thanh.

## Đợt xử lý xung đột — Bố cục khuôn mặt và nhịp lời dẫn

- Bộ tính bố cục cận dùng biên mặt lấy từ đường bao thực tế. Giữ chiều cao mũ cho khoảng trống phía trên và giữ phần kiểm tra cắt mặt độc lập. Khung 108 ở video 03 đo được 82/270 điểm ảnh, tương đương 30,4% chiều rộng. Bản xem thử đầy đủ hiện có được tạo trước đợt sửa này.
- Kiểm tra nghiêm ngặt không xuất hiện lỗi chặn hình ảnh mới. Video 03 còn một lỗi do trạng thái duyệt phân cảnh và 121 cảnh báo, giảm từ 128 cảnh báo ở lần đo trước.
- Công cụ ước tính lời dẫn lấy 4,9 âm tiết mỗi giây làm mốc tiếng Việt và có chế độ tiếng Anh riêng. Dùng bản thu để xác định thời điểm chính xác, nhất là với số và tên nước ngoài.

## Đợt xử lý xung đột — Mromidev và kiểm định hình ảnh

- Tách ngưỡng kích thước vật thể và độ lặp bố cục thành cảnh báo S2 và S4. Giữ kiểm tra bắt buộc về sự hiện diện của chủ thể, lớp phủ và duyệt kịch bản phân cảnh. Xem cảnh báo bố cục bằng hình ở độ phân giải phát hành.
- Ba điểm hòa mờ của video 03 giữ nguyên cảnh đi ra khi tiến thời gian hoạt ảnh của cảnh đó. Kiểm tra tại 3,656 giây, 17,250 giây và 27,733 giây. Đã xuất đoạn thử 12 khung ở điểm nối thứ ba và xem hình trước, giữa, sau khi hòa mờ.
- Kiểm tra kiểu dữ liệu đạt ở 27 dự án và toàn bộ 28 bài kiểm thử đạt. Kiểm định video 03 ghi một lỗi chặn do trạng thái duyệt kịch bản phân cảnh và 64 cảnh báo. Bản vá quy tắc cấp thư mục cha đã kiểm tra khả năng áp dụng và các tệp gốc vẫn cần quyền ghi.

---

## 2026-12-14 — Bước nhảy V1 → V8.4 Studio Cinema (2.000/2.000f @ 30fps) & Khóa Chuẩn Sản xuất Video Việt Nam
> Toàn bộ đợt huấn luyện chuyên sâu từ V1 đến V8.4 trên benchmark 66,7 giây (`v84_strangest_tree_full_30fps.mp4`) đã chứng minh và khóa vĩnh viễn công thức đồ họa + diễn xuất + đạo diễn cao cấp nhất để áp dụng cho mọi câu chuyện **Người Việt — Lịch sử & Đời sống Việt Nam**:
1. **Hybrid-3D Real-Lit (`Principled BSDF`) thắng tuyệt đối PNG dán phẳng (`Emission=1.0`):** Nhân vật dùng đầu/thân/mũ 3D + tay chân ống cong Bezier mềm qua **World-Space Grip IK** (cầm nắm đạo cụ thật, 0% xuyên thân/xuyên vật thể), nhận ánh sáng thực tế (nắng vàng ấm 1 bên vs bóng lạnh xanh-chàm Split-Complementary bên kia, đèn lồng, đèn hầm, ánh lửa nổ, bóng mũ đổ thật) với cằm bầu tự nhiên (không nhọn).
2. **Triệt tiêu 100% Film Grain & Nhiễu Cycles (`Zero-Grain OIDN` — Rule C-41):** Xóa bỏ hoàn toàn hộp `Principled Volume` bao trùm toàn bầu trời (thủ phạm gây hạt nhiễu đêm); khóa `OpenImageDenoise ACCURATE + fixed seed=0 + clamp direct=10/indirect=3 + adaptive_threshold 0.014–0.020`; bùn/nước dùng gợn sóng cỡ trung (`make_v84_wet_mud_mat`, cấm bump cát tần số cao gây firefly trắng).
3. **Hiệu ứng Khói Lửa / Nổ / Pháo sáng 3 lớp vật lý thực (Cấm bóng cầu rỗng "hành tây"):** Phối đồng bộ (a) tia lửa/luồng sáng định hướng `2f`, (b) đèn `PointLight` thực thời gian (`radius ≥ 0,65`) làm bừng sáng mây, mặt nhân vật, đạo cụ & loang tự nhiên trên mặt nước/bùn ướt, (c) khối `Principled Volume` cục bộ nhỏ gọn chỉ tại nguồn phát (`volume_bounces=0`, `volume_step_rate=1.5`).
4. **Đạo diễn thông minh & CẤM Lip-Sync Nhân vật (`v8_smart_director.py`):** 1 người dẫn truyện duy nhất (giọng Bắc OmniVoice); nhân vật **không bao giờ nhép miệng**, chỉ đổi mặt cứng 1 frame khớp hành động vật lý (`WordSyncActionDirector`). Camera `SmartRicksCamera` di chuyển `91–97%` thời lượng (creep `0,14%/f`, Impact Kick 6–7f đảo dấu, auto rack-focus Optical DOF, Motion Blur `shutter=0,16`, Cross-Dissolve 6–8f giữa các cảnh).
5. **5 Cổng Tự động (`P1..P5`) + Quy trình 2 Pha Duyệt Keyframe Trước Khi Render Full:** Luôn chạy đủ `P1_GROUND`, `P2_ANATOMY` (cấm mất chân dưới bàn/ghế), `P3_CLIP & ORIENT` (cấm xuyên vật thể & ngược hướng 180°), `P4_DENSITY` (`FG/MG/BG ≥ 3` + địa hình nổi `≥ 0,08m`), `P5_CAMERA_PATH` kèm `--python-exit-code 1`. Duyệt đủ ảnh tĩnh `1080×1920` + soi zoom 1:1 (chú ý gọi `key_vis_tree` SAU khi gắn toàn bộ object con và bật `use_smooth=True` cho mọi quầng sáng/khói cầu) rồi mới render full 30fps có chế độ resume tự động.
6. **Chuyển hóa 100% cho Câu chuyện Người Việt:** Dùng toàn bộ nền tảng V8.4 này cho các chủ đề 100% Việt Nam (lịch sử anh hùng, kỳ tích, đời sống ngõ phố/quán trà đá/chợ/công sở Việt), trang phục/mũ bản địa Việt Nam (mũ cối, mũ tai bèo, áo trấn thủ, nón lá, áo bà ba, áo dài), đạo cụ/vũ khí/kiến trúc đúng lịch sử Việt Nam, biển hiệu 100% tiếng Việt đúng thời đại và phụ đề tiếng Việt 1–2 từ căn `70,5%`.

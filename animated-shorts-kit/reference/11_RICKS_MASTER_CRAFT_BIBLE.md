# 11 — Master Craft Bible (Stylised 3D Non-PBR + Hybrid 3D Character System in Blender 5.3 EEVEE)

> Tài liệu chuẩn hóa kỹ thuật đồ họa, màu sắc, ánh sáng, bố cục, tạo hình nhân vật và animation áp dụng cho mọi video dọc 9:16 (`1080×1920 @ 30fps`) của kênh PVM (chủ đề Việt Nam, lịch sử & đời sống Việt Nam).

---

## 1. Kiến trúc Hình ảnh Cốt lõi: Hybrid 3D Character + Stylized 3D Painterly World

- **Nhân vật là Hybrid 3D (KHÔNG dùng tấm PNG phẳng dán lên nền 3D):**
  - **Đầu:** Khối cầu hơi bầu ngang (`H/W ≈ 0.92–0.95`), bề mặt trắng ấm (`#faf7f2`, luma `0.95–0.99`), dán mặt biểu cảm 2D nét mực sắc (không nhép môi từng âm tiết).
  - **Thân:** Khối capsule hạt đậu 3D có hạt vải nhẹ (subtle mottled grain), chi tiết túi/khuy/thắt lưng nét mảnh (`2.5–3.5px` ở 1080p).
  - **Mũ / Đạo cụ đội đầu (nón cối, nón lá, mũ bảo hiểm, mũ ca-lô, mũ sắt...):** **Mesh 3D thật** có highlight specular nhẹ theo hướng nắng/đèn, đổ bóng mềm lên trán và nghiêng thật theo phối cảnh camera.
  - **Tay & Chân:** **3D Bezier Curve Tubes (rubber-hose)** uốn cong mượt ở khuỷu tay và đầu gối (tuyệt đối không dùng que thẳng gãy khúc chữ V), bàn tay là khối cầu mực tròn, bàn chân là móc ngắn uốn mềm.
  - **Viền mực & Rim Light:** Modifier `Solidify` đảo pháp tuyến màu nâu-mận đậm `#22161c` (`6–8px` ở 1080p) cho nhân vật + dải **Fresnel rim-light vàng đào mảnh** ôm sát mép đón sáng bên trong đường viền.
- **Thế giới 3D Painterly (KHÔNG vẽ viền comic dày bao quanh mặt đất/nhà cửa):**
  - Tạo độ sâu và cảm giác "đắt tiền" bằng **hình khối 2 tầng chi tiết** (khối chính + gân/rãnh/đinh tán/mép vát + hạt bề mặt vẽ tay) kết hợp tương phản nhiệt độ **Ánh sáng ấm ↔ Bóng đổ xanh-chàm lạnh**.

---

## 2. Công thức Màu sắc & Ánh sáng Split-Complementary (6 Preset chuẩn Blender 5.3 EEVEE)

### Ngưỡng đo toàn bài bắt buộc
- Luma trung vị toàn video: `0.45 – 0.55` (ban đêm giữ `0.27 – 0.37`, **cấm crush đen bệt**).
- Tỷ lệ pixel mực thuần (`luma < 0.06`): `0.6% – 4.5%` ở cảnh ngoài trời (chỉ nằm ở đường viền nhân vật & khe sâu).
- Tỷ lệ frame có chuyển động: **`≥ 95%`** (frame tĩnh `diff < 1.0` dưới `4%`).

### 6 Preset Ánh sáng chuẩn (HEX mục tiêu)

| Preset | Key Light (Warm/Cool) | Màu Bóng đổ (Shadow HEX) | Màu Vùng sáng (Highlight HEX) | Bầu trời (Sky) | Mặt đất / Sàn |
|---|---|---|---|---|---|
| **Chiều nắng vàng (Hero Day)** | Nắng vàng xiên thấp `#ffbc66` | `#492f30` / `#403136` (nâu-mận) | `#e8c488` / `#c5c4d1` | Đỉnh `#3f85e5` → chân trời kem `#eef2f7`, mây phẳng `#646b8e` | Tiền cảnh đất nung `#7e513d` + vũng nước phản chiếu xanh trời → trung cảnh xám tro `#555464` |
| **Trưa trong xanh (Bright Outdoor)** | Nắng trắng ấm `#ffe4b8` | `#2c385a` (xanh-chàm đậm) | `#dfccba` / `#f5f0e8` | Cobalt tươi `#6b9ee1` + mây trắng sáng | Nền sáng rõ, bóng đổ sắc nét xanh-chàm |
| **Đêm trăng + Đèn thực tế (Night Practical)** | Trăng lạnh `#7094ff` + Đèn dầu/bão ấm `#ffaa44` | `#2a2839` / `#2f2a3b` (`B/R ≈ 1.3`) | `#d9c4b0` (vùng đèn ấm) | Xanh chàm đêm `#3c435f` | Bùn/đường tím-chàm `#39384b`, vùng sáng tụ quanh đèn |
| **Bình minh ngược nắng (Backlit Dawn)** | Nắng thấp phía sau `#ffd6a0` | `#25243c` (`B/R ≈ 1.6` chàm gắt) | `#d5c8c1` + rim trắng | Xanh sáng `#677cc1` + mây rực sáng | Bóng đổ dài cắt ngang tiền cảnh làm bật mặt trắng |
| **Nội thất gỗ / Hầm / Quán (Tungsten Pool)** | 1 đèn bóng dây tóc treo giữa `#ffd084` | `#45271a` (nâu hạt dẻ ấm) | `#cab18b` (`R/B ≈ 1.45`) | Tường/trần gỗ tối dần về 4 góc | Sàn gỗ nâu trầm `#6d4f3a`, tập trung sáng vào bàn/chủ thể |
| **Hoàng hôn cao trào (Golden Sunset)** | Nắng cam rực góc siêu thấp `#ff9442` | `#47262e` / `#2c385a` (mận-chàm) | `#e5c4a9` (`R/B ≈ 1.35`) | Chân trời đào-kem `#dccec2` → đỉnh tím oải hương | Đất đỏ hoàng hôn `#7e513d`, bóng dưới vật thể pha xanh-chàm |

### Quy tắc 4 dải chiều sâu màu (KHÔNG dùng sương mù xám làm đục nền)
1. **Tiền cảnh (`0–4m`):** Màu đất/vật thể ấm, đậm, có chi tiết cận cảnh (gạch, cỏ khô, bao cát vát góc, vũng nước gương).
2. **Trung cảnh (`4–18m`):** Hạ bão hòa chuyển dần sang tông xám-lạnh/tím nhẹ để tự động đẩy chiều sâu.
3. **Hậu cảnh (`18–40m`):** Đường chân trời kiến trúc có silhouette đa dạng (mái nhà, tháp, cột điện dây võng, cột khói cuộn mềm).
4. **Nền trời (`>45m`):** Chân trời sáng màu kem giúp tách silhouette vật thể 100%, đỉnh trời xanh/tím đậm.

---

## 3. Bố cục Khung hình Dọc 9:16 (4 Tầng Cố định)

1. **`0% – 35%` (Trời & Silhouette cao):** Giữ thoáng trên đầu nhân vật, đặt các hình khối cao (mái nhà, ngọn cây, cột khói, khí cầu, biển hiệu xa).
2. **`35% – 68%` (Vùng tiêu điểm hành động):** Mắt nhân vật, biểu cảm, tay tương tác đạo cụ 3D; đường chân trời chuẩn nằm quanh `52% – 60%` (góc máy thấp `0.85–1.1m` giúp cảnh hoành tráng).
3. **`68% – 74%` (Hành lang phụ đề an toàn):** Tâm phụ đề cố định ở `70% – 71%`, nền phía sau luôn sạch/đồng nhất để chữ trắng viền đen đọc tức thì.
4. **`75% – 100%` (Mỏ neo tiền cảnh):** Đóng khung bằng vật thể cận cảnh hoặc bóng đổ dài ở ~35% số shot; **cấm để khoảng trống phẳng đơn điệu chiếm >15% đáy khung**.

---

## 4. Ngữ pháp Camera 3D One-Take & Chuyển cảnh

- **Mục tiêu cho Short 60s:** **Tối đa `1–2` Hard Cut**, còn lại dùng **Cross-Dissolve `7–9 frame`** hoặc **One-Take 3D camera liền mạch (`100–200 frame`)**.
- **6 chiêu di chuyển camera cốt lõi:**
  1. **Pullback → Crane-Up mở rộng bối cảnh** trong cùng 1 cú máy.
  2. **Camera chạy dọc đường dẫn vật lý** (bóng đổ thẳng, đường dây, rãnh đường).
  3. **Crane + Orbit `90°–120°`** vòng quanh đạo cụ để lộ góc nhìn bất ngờ (gương, biển báo, vật giấu sau lưng).
  4. **Cắt lớp địa tầng / Mặt cắt dọc 3D trực tiếp** trượt xuống lòng đất hoặc xuyên tường để hiển thị đồng thời 2 không gian (trên/dưới hoặc trong/ngoài).
  5. **Crash-Zoom (`5–6f`) + Whip-Pan (`2–3f`)** vào cao trào trước khoảnh khắc slow-motion/bullet-time.
  6. **Chuyển cảnh hữu cơ (1 chiêu đặc biệt mỗi video):** Match-cut xoay khớp đường nét, Double-Exposure dissolve từ bản đồ/mô hình sang cảnh thật, hoặc Iris hữu cơ nở trực tiếp từ ống kính/lỗ nhìn.

---

## 5. Luật Animation, Tương tác Đạo cụ 3D & Micro-Gags

1. **100% Đạo cụ tương tác phải là 3D thật gắn vào tay:** Không vẽ phẳng đạo cụ lên mặt nhân vật; tay Bezier phải vươn tới ôm chặt cán/thân vật thể khi nâng, đập, cưa, vẽ, cầm cốc, soi ống nhòm hay kéo dây.
2. **Đòn va chạm 4 nhịp (Impact Grammar):** Lấy đà (`6–8f`) → Vung chớp (`3–4f` + vệt motion smear trắng mờ) → Dừng tác động (`2–3f` + đổi mesh biến dạng/vỡ + hạt mảnh văng đúng điểm chạm) → Hồi (`6f`) + **Camera Kick 6 frame** rung tắt dần.
3. **Chớp mắt cảm xúc (`2–3 frame`, ~1 lần mỗi `4–4.5s`):** Chỉ chớp ngay tại điểm chuyển đổi cảm xúc/suy nghĩ — không chớp theo chu kỳ máy móc.
4. **Cấm nhép miệng (Zero Lip-Flap):** Chỉ đổi dáng miệng khi đổi trạng thái cảm xúc (`deadpan` → `strain` → `shock` → `smug` → `happy` → `yell`).
5. **Nhịp Micro-Gag vật lý (chế độ giải trí/hài):** Mỗi `8–12 giây` cài một chi tiết tương phản vật lý bất ngờ (vật thể mini gây tiếng nổ nhỏ, đập bàn làm bóng đèn lắc & bay mũ nhân vật cạnh bên, phản ứng trễ 10 frame mới biến mắt thành `X X`, ánh lóe tinh quái ở hậu cảnh). *(Với chủ đề Lịch sử bi tráng VN như Tô Vĩnh Diện, thay gag hài bằng chi tiết tương tác vật lý giàu cảm xúc: tay siết dây thừng rung bần bật, mồ hôi rơi, dây đứt bật tung, bánh pháo khựng lại).*


---

## 8. Quy chuẩn Kỹ thuật V6 (Rút từ Pháp y 204 Frame 1:1 & Đối chiếu Pixel 1080p)

1. **Nhịp vi mô Diễn hoạt (30fps):**
   - **Chu kỳ đánh/vung mạnh (Strike Cycle):** `6f lấy đà → 2f vung nhanh kèm quạt motion-smear → 1f đổi trạng thái vật thể tức thì + tia sáng va chạm → 4f giữ lực & mảnh vỡ bay parabol 3D → 1f giật tay về kèm smear`.
   - **Báo hiệu đổi cảm xúc:** Luôn chèn **1 frame chớp mắt nhắm kín** ngay trước khi lật biểu cảm lớn (ví dụ khó chịu → nổi giận), theo sau là `3–4f` vung tay cong Bezier + VFX hơi/mây phồng-mờ liên tục (`4–6f/nhịp`).
   - **Nhịp đưa đạo cụ lên mắt:** Đưa đạo cụ (ống nhòm, cốc, kính tiềm vọng) lên đúng tầm mắt trong **3 frame gọn**, đi kèm **1 frame mở trợn mắt phản ứng** của nhân vật bên cạnh.
   - **Chuyển cảnh không cắt (Zero-Cut World Anchors):** Bay camera xuyên theo chính vệt bóng đổ dài của công trình/cây mốc trên mặt đất, hoặc whip-pan `6f` tách khỏi vật thể đang bay sang mục tiêu va chạm.
2. **Độ dày nét vẽ, Mũ 3D & Ánh sáng ngang trên Nhân vật:**
   - **Nét vẽ chi tiết áo (túi, thắt lưng, nút, cổ áo):** phải đậm **6–8px** (ở 1080p) đồng bộ với viền Solidify `#201419` bên ngoài — tránh nét vector mảnh 2px.
   - **Dáng đầu:** Hơi thuôn cằm và bất đối xứng tự nhiên (~5–8%), không dùng hình cầu tròn đều cơ học.
   - **Ánh nắng hắt ngang rõ rệt:** Đặt hướng nắng lệch ngang mạnh (`L = (±0.92, -0.15, 0.35)`): mép đón nắng sáng vàng ấm + rim sáng mảnh (cam/hồng san hô), nửa khuất nắng trên thân áo tối sâu xuống **35–40%**, má khuất nắng có vệt bóng tím-hồng ấm nhẹ, kèm bóng vành mũ đổ xuống trán.
   - **Mũ 3D giữ đúng trọng lượng sáng tối:** Không đẩy phát sáng làm mũ nhạt màu; tách riêng `IsGlossyRay` trung tính để mũ đen sơn mài không bị ám xanh nền trời.
3. **Chuẩn Bối cảnh & Màu sắc (Cycles RTX OptiX + Bầu trời Toon 3D):**
   - **Mặt đất/Bùn:** Đất sét điêu khắc mịn (stylized clay, không dùng normal map sỏi đá ảnh thật), cân tông đất nâu pha tím tro dịu (`RGB ~ 110–120, 70–72, 49–66`), tránh cam chói.
   - **Bao cát 2 tầng khác hướng:** Hàng tiền cảnh xoay **90° chĩa đầu vuông góc ra camera** kết hợp tường xếp so le phía sau; cho bóng đổ lớn từ vật thể chính (cây/công trình ngoài khung) phủ `60–70%` tường chiến hào tạo độ sâu bóng tím-chàm (`RGB ~ 49, 44, 52`).
   - **Bầu trời & Vỏ cây:** Tách `IsCameraRay` (shader bầu trời Toon 3D phối cảnh toán học vô hạn nét) với ánh sáng HDRI khuếch tán thấp (`0.22–0.28`); vỏ cây điêu khắc rãnh **xoắn đan chéo 2 chiều hình thoi** đón nắng vàng một bên và bóng xám-xanh lạnh bên khuất nắng.


---

## 9. Quy chuẩn Chế độ Ánh sáng, Dàn dựng & Âm thanh (Phần 2 — Toàn bộ 2,000 Frame)

### 9.1. Bảng Mục tiêu Luma & Màu Bóng theo Bối cảnh (Đo từ 10 chế độ thực tế)
- **Ban ngày ngoại cảnh:** `luma_p50 = 0.43–0.64`, bóng đổ nâu-tím hoặc xám-chàm, `ink < 3%`.
- **Đêm trăng có đèn/lửa (Áp dụng cho cảnh lịch sử đêm VN như Tô Vĩnh Diện):**
  - **Cấm tối đen bệt:** giữ `luma_p50 = 0.27–0.37` nhờ vầng trăng mờ trên mây xanh-xám + vệt phản chiếu sáng trăng trên mặt bùn/đất ướt!
  - **Bóng đổ đêm:** xanh-chàm lạnh (`RGB ~ 38–45, 37–39, 51–54`, tỉ lệ `B/R = 1.20–1.34`).
  - **Vũng sáng thực (Practical Light):** đèn bão / đèn pin / hỏa châu màu vàng ấm (`RGB ~ 235, 220, 203`) hắt thẳng vào chủ thể; giữ mặt nhân vật sáng `L* ~88–94` nhuộm nhẹ sắc vàng của nguồn sáng gần nhất.
- **Nội thất / Hầm ngầm đèn vàng:** `luma_p50 = 0.44`, bóng đổ nâu sô-cô-la ấm (`RGB ~ 65, 35, 24`, `B/R = 0.37`), điểm sáng đèn dây tóc `(227, 210, 175)`.
- **Hoàng hôn cao trào / Kết bài:** `luma_p50 = 0.46`, nắng vàng cam thấp + bóng râm xanh-chàm, ánh lóe sao 4 cánh bloom rõ nét.

### 9.2. Bốn Kỹ thuật Dàn dựng Cao cấp (Zero-Cut & Acting)
1. **Cú máy One-Take nhiều nhịp:** Ghép `Pull-back (15f) → Impact + Dust Ring (5f) → Push-in biểu cảm (30f) → Crane-Up phơi bày toàn cảnh (60f)` trong cùng một cảnh 3D duy nhất đúng câu pivot (`"Chuyện là..."` / `"Hóa ra..."`).
2. **Diễn xuất Anticipation & Micro-Acting:** Nhân vật phụ phản ứng mở trợn mắt `O O` **trước cú va chạm 2–4 frame**; khi đập bàn/va chạm mạnh, thêm phản ứng dây chuyền (`1f sau: bóng đèn lắc + mũ nhân vật cạnh bay lên 3f rồi rơi lại`); trong cảnh ngồi tĩnh 3–4 giây phải đổi ít nhất **3–4 micro-biểu cảm** liên tục.
3. **1 Chiêu Chuyển cảnh Độc bản mỗi Video:** Dùng Match-Cut qua cùng một chi tiết vật thể (`9f dissolve`), phóng qua mặt gương phản chiếu thật, bóc lớp cắt mặt cắt địa chất 3–4 tầng, hoặc **Organic Iris Portal 12 frame (`0.4s`)** mở rộng từ lỗ nhìn/ống kính sang bối cảnh mới.
4. **Kỷ luật Âm thanh 30fps:** Giữ mật độ âm thanh kín **~98%** (tổng khoảng lặng toàn video 60s `< 1.5 giây`); đặt đỉnh tiếng động SFX rơi lệch tối đa **`-1f đến +2f`** quanh frame va chạm/chuyển động chính.

---

## 10. Chuẩn Khóa Engine V6 Cycles RTX (`Khronos PBR Neutral` + Automated 12-Region Loop)

Đã kiểm chứng khép kín 3 vòng (`V6.0 → V6.1 → V6.2`) trên RTX 4050 `OPTIX` (`36 samples + OPTIX Denoiser`, `15–24s/frame` tại `1080×1920`), kéo sai số màu 12 vùng 1:1 từ **`49.0 → 31.8 → 20.5 dRGB`** (11/12 vùng `< 35 dRGB`, Shot Finale `11.9`, Shot Binos `19.7`):
1. **3-Way World `LightPath` Split (Bắt buộc trong Cycles):**
   - `IsCameraRay = 1`: Bầu trời 3D phối cảnh vẽ tay vô hạn độ phân giải (dải mây có bụng tím-xanh và đỉnh kem sáng, KHÔNG dùng ảnh HDRI chụp mây thật làm nền).
   - `Diffuse Bounce`: HDRI cường độ thấp `0.22–0.28` nhuộm xanh-chàm `(0.28–0.36, 0.38–0.46, 1.18–1.25)` → bóng đổ luôn có sắc xanh-tím mượt mà.
   - `IsGlossyRay = 1`: Phản chiếu studio trắng-ấm trung tính `(0.78, 0.76, 0.74)` cường độ `0.65` → giữ bề mặt sơn mài/kim loại đen phản chiếu sạch, KHÔNG bị nhuộm xanh nước biển.
2. **Viền mực Inverted-Hull Solidify trong Cycles:** Luôn dùng `Fac = (1.0 - Geometry.Backfacing) * LightPath.IsCameraRay` trộn `Transparent BSDF` với `Emission #1f1318` (mực nâu-mận ấm, tuyệt đối không bỏ `1 - Backfacing`).
3. **Shader Nhân vật & Đạo cụ V6:**
   - Mặt trắng `Khronos PBR Neutral` có bóng vành mũ mềm trên trán (`Normal.Z > 0.36`) + mặt sáng-tối theo vector nắng `From Min=-0.22..0.68`, KHÔNG bật `AgX`.
   - Nét chi tiết quân phục nội bộ dày **`16–22px` trên canvas `1024×1024`** để tương xứng độ dày viền mực Solidify ngoài.
   - Mặt đất dùng **đất sét điêu khắc mịn (`Roughness ~0.50`, `Bump ~0.04`)**, cấm normal bùn đá sạn PBR tả thực; vỏ cây/gỗ điêu khắc dùng **`Geometry -> Pointiness`** tạo rãnh tối sắc và gờ bắt sáng tự nhiên.
4. **Cổng nghiệm thu vòng lặp bắt buộc trước khi render full video:** Chạy `v5_post_and_stitch.py` (hoặc tương đương) để sinh bảng điểm `dRGB` theo vùng và soi trực tiếp ảnh crop 1:1 — chỉ khóa dựng animation khi mọi vùng chủ thể, ánh sáng và bóng đổ chủ đạo đều `< 35 dRGB` và sạch lỗi thị giác.

---

## 11. Phát hiện Cốt lõi V7 — Vì sao Thế giới & Ánh sáng của Ricks Clips "Đắt tiền" hơn hẳn Khối Hộp + Sticker `Emission`

Qua giải phẫu cận cảnh 1:1 (`RICKS_3D_ASSET_ANATOMY.jpg`), đo `Laplacian DOF`, đo `Optical Flow` 2,000 frame và đo RGB khuôn mặt nhân vật qua 6 chế độ ánh sáng khác nhau:
1. **Nhân vật của Ricks KHÔNG dùng `Emission` unlit trơ lì:**
   - Mặt nhân vật **nhận ánh sáng 3D thật từ đèn dầu, bóng đèn hầm và ánh trăng**: đứng gần đèn dầu mặt nhuộm vàng ấm (`RGB 255, 230, 192`), đứng dưới trăng đêm mặt nhuộm xanh lạnh (`RGB 155, 164, 207`), hoàn toàn hòa quyện vào không gian 3D chứ không phát sáng chói như dán ảnh PNG đè lên nền!
   - **Quy tắc V7:** Chuyển nhân vật sang **Real-Lit Hybrid `Principled BSDF`** (`Roughness ~0.86`, `Specular ~0.08`, thêm `Normal/Bump` vải len trên quân phục, chỉ giữ sàn sáng nhẹ `~8–12%` để mặt không bị xám bệt) kết hợp viền mực Solidify ngoài.
2. **Đồ vật & Hậu cảnh là Model 3D Studio thật (Mid-Poly có Bevel/Đinh tán/Khớp nối), CẤM dựng bằng khối hộp thô:**
   - Ricks dùng tài sản 3D hoàn chỉnh có khe nan gỗ, đinh tán thép, lồng dây bảo vệ bóng đèn, cò/khóa súng, vành sắt bánh pháo, đồ lặt vặt trên bàn chiến thuật — kết hợp kho **CC0 Poly Haven 3D Models** (`wooden_military_crate`, `ammo_box`, `caged_hanging_light`, `Lantern_01`, `vintage_binocular`, `bolt_action_rifle_7_62`, `cannon_01`, `wooden_axe`, `WoodenChair_01`, `wooden_table_02`, `bar_chair_round_01`, `Shelf_01`, `russian_food_cans_01`, `can_rusted`, `wooden_ladder`, `stationery_supplies`, `dead_tree_trunk`, `bark_debris_01`, `grass_medium_01`).
3. **Ống kính Điện ảnh thật (Cycles Optical DOF + Motion Blur + Volumetric Mist):**
   - Đo độ nét thực tế xác nhận Ricks bật **DOF thật ở hầu hết các shot** (VD `f0348` nền mờ `lap=3` vs chủ thể `1659`; `f1985` tiền cảnh mờ `lap=7` vs Tướng `2398`), dùng **sương khói thể tích (`Principled Volume`)** ban đêm để đèn dầu/đèn cột tạo vầng sáng mờ trong không khí, và bật **Motion Blur thật** trong các cú lia nhanh/đạn bay.
4. **Camera chuyển động liên tục `94.7%` thời lượng:** Đo Optical Flow trên 2,000 frame (`p50 = 1.30`, `p90 = 5.84`), luôn đi kèm **3 lớp Tiền cảnh mờ (DOF) – Chủ thể nét – Trung/Hậu cảnh đa tầng**.
5. **Cấm tuyệt đối xuyên vật thể (Zero Mesh Clipping) & Bắt tay 3D thật (World-Space Grip IK):**
   - Mọi bàn tay cầm đạo cụ (cán rìu, quai đèn dầu, tay cưa, ống nhòm, cán gậy, mép bàn, dây giật pháo) phải dùng hàm **giải tọa độ thế giới `solve_arm_to_world_target`** uốn khuỷu tay vòng ra ngoài thân (`y < -torso_r - 0.04`) bám đúng điểm nắm 3D, tuyệt đối không đoán tọa độ gây xuyên thân/xuyên mũ/xuyên bao cát/xuyên bánh pháo.
   - Chạy kiểm tra khoảng hở va chạm (`audit_clipping`) trước mỗi lần render chốt frame.


---

## 12. V7.2 → V7.3 Studio Cinema Lock & Quy trình Vòng lặp Nâng cấp Phiên bản (`V-Loop Protocol`)

### 12.1. Kết quả kiểm chứng V7.3 (1080×1920 Cycles RTX OPTIX — 100% PASS 3 Cổng Vật lý)
Toàn bộ lỗi phát hiện ở ảnh zoom 1:1 V7.1 (thiếu chân dưới bàn hầm, bút `stationery_supplies` lơ lửng, bản đồ tràn mép bàn, pháo quay ngược 180°, mất ánh trăng trên bùn ướt, ghế 4 chân lơ lửng trong thân cây, vỏ kính tiềm vọng trồi qua mặt gương) đã được sửa tận gốc trong engine chung (`v7_studio_engine.py` + `v6_core.py`) và kiểm chứng trực tiếp qua ảnh cắt gốc 1:1 (`v7_micro_audit.py`):

| Cảnh kiểm định | V6 `dRGB` | V7.3 `dRGB` | Cổng Vật lý (`P1/P2/P3`) | Cải tiến chốt hạ |
|---|---:|---:|---|---|
| `05_night_cannons` | 15.0 | **10.5** | **4/4 PASS** | Pháo quay đúng phải (`rot_z=+0.22`, `dot=1.00`), càng pháo dốc xuống bùn (`rot_y=-0.28`), hố bao cát cong bán nguyệt, đèn phản xạ trăng Fresnel (`visible_diffuse=False`) tạo vệt bạc lấp lánh trên bùn ướt + mây bão + pallet gỗ tối lì |
| `07_night_saw` | 11.8 | **24.7** (Real-Lit) | **3/3 PASS** | Mặt trăng cao trái có quầng mờ tự nhiên, 3 lính Real-Lit nhận ánh sáng đèn lồng thật, `0.00m` xuyên thân cây, tay cầm cưa không cắt ngang hông, đường chân trời hàng rào kẽm gai + sàn gỗ góc phải |
| `10_periscope_mirror` | 61.4 | **46.1** (`g3=66`) | **PASS** | `glossy_reflects_sky=True`, lùi vỏ `Head/Shaft` ra sau mặt gương, góc 3/4 trái + toàn bộ cây giả & kẽm gai trên đất nâu hiện sắc nét trong gương, nhà thờ Gothic ở chân trời phải |
| `13_table_slam` | 30.3 | **38.2** (Real-Lit) | **3/3 PASS** | Cả 3 nhân vật bật `show_legs=True` chân đứng sát sàn thấy rõ dưới gầm bàn, bản đồ kẹp gọn trong mép gỗ thật, xóa bỏ `stationery_supplies` lơ lửng thay bằng thước gỗ + lọ mực xanh + lính mô hình đội mũ trên đế tròn + hộp thiếc màu & mũ Stahlhelm trên kệ |
| `19_tunnel_seat` | 30.3 | **9.1** | **2/2 PASS** | Thay ghế bar 4 chân lơ lửng bằng ghế da gắn giá đỡ chữ A bắt vít vào vách thép (`make_v7_wall_seat_bracket`), `0.00m` xuyên vách (`closest_point_on_mesh`), nâng nắp đồng có đinh tán rõ khoảng đầu, tay uốn chữ U cầm ống nhòm |

### 12.2. Quy trình nâng cấp phiên bản chính thức đã lưu vào bộ quy tắc
- Đã chuẩn hóa thành quy tắc thường trực tại `.agents/rules/pvm-version-upgrade-loop.md` và liên kết đồng bộ trong `pvm-production.md`, `pvm-environment-quality.md`, và `SKILL.md` (cả 2 bản gốc & `.agents/skills/`).
- Bắt buộc áp dụng đủ 6 giai đoạn (`Giải phẫu 1:1 → Studio Asset & Real-Lit → 3 Cổng Vật lý Tự động P1/P2/P3 → Render + Soi Zoom 1:1 → Vá Phẫu thuật ≤3 pass → Khóa Phiên bản & Thăng hạng Quy tắc`) cho mọi phiên bản nâng cấp về sau.


---

## 13. V8.0 → V8.1 Dense Set Dressing, Multi-Layer World Craft & `GATE_P4_DENSITY`

### 13.1. Thư viện V8 dùng chung (`code/v6_full_movie/v8_density_dressing.py`)
Khắc phục triệt để khoảng cách mật độ bối cảnh (Set Dressing / Environment Detail / Background Detail) so với Ricks Clips:
- **`make_cratered_battlefield_terrain`**: Địa hình 3D biến dạng thật (hố pháo, bờ đất, gờ chân trời `1.9–2.5m`), giữ phẳng vùng diễn trung tâm để nhân vật/pháo/thùng tiếp đất 100%, chấm dứt đường chân trời phẳng kiểu mặt phẳng thước kẻ.
- **`make_ruined_gothic_cathedral`**: Đường chân trời nhà thờ Gothic đổ nát nhiều nhịp vòm, cửa sổ lancet, trụ chống bay + cụm 18 thân cây cụt xơ xác.
- **`make_riveted_trench_wall`**: Vách chiến hào tôn thép mô-đun có khe nối tối, đinh tán lục giác 3D & dầm gỗ chống sau.
- **`make_chevaux_de_frise` & `make_telegraph_line`**: Hàng rào gỗ chữ X, cọc kẽm gai lệch tự nhiên đa lớp & hàng cột điện nghiêng kèm dây chùng catenary.
- **`make_beveled_plank_wall` & `ensure_bunker_wall_papers`**: Ván hầm ngang vát cạnh có rãnh tối thực sự + 6 bản in tài liệu tình báo / sơ đồ cây / bản đồ chiến tuyến đính ghim đỏ.
- **`make_jagged_cutaway_bark` & `scatter_ground_debris`**: Mép vỏ cây xé nham nhở tự nhiên cho cảnh cắt lớp + rải vón bùn mịn / mùn cưa lấp lánh sát mặt đất (`subdivisions=2`, `use_smooth=True`).
- **`audit_set_dressing_density` (`GATE_P4_DENSITY`)**: Khóa cứng yêu cầu `FG ≥ 3, MG ≥ 3, BG ≥ 3` + độ nổi địa hình ngoài trời `≥ 0.08m` vào quy tắc thường trực `.agents/rules/pvm-version-upgrade-loop.md`.

### 13.2. Bảng điểm V7.3 → V8.1 (100% PASS cả 4 cổng `P1/P2/P3/P4`)
| Cảnh (`1080×1920`) | V7.3 `dRGB` | V8.1 `dRGB` | Mật độ 3 lớp (`GATE_P4_DENSITY`) |
|---|---:|---:|---|
| `05_night_cannons` | 10.5 | **9.6** | `FG=8, MG=8, BG=8`, relief `2.36m` (khẩu pháo #2, chiến hào xa, 14 vỏ đạn, vón bùn, rào chữ X, cột điện, 2 lớp mây bão) |
| `07_night_saw` | 24.7 | **21.9** (`g3=35.7`) | `FG=3, MG=4, BG=11`, relief `2.54m` (hố ngập trăng, 55 mảnh mùn cưa, 4 rào chữ X, cột điện dây chùng, 8 gốc cây cụt) |
| `10_periscope_mirror` | 46.1 | **40.0** | `FG=3, MG=6, BG=7`, relief `1.91m` (trời xanh + mây trắng phản xạ trong gương, 30 cọc kẽm gai + chiến hào trong gương, tường tôn tán đinh & nhà thờ Gothic phải) |
| `13_table_slam` | 38.2 | **44.4** (`g3=60.6`) | `FG=6, MG=8, BG=15` (14 ván hầm vát cạnh, 6 bản in tài liệu, kệ đầy đồ, 9 lính bàn cát + khối chiến thuật, chân dưới bàn đủ 3/3) |
| `19_tunnel_seat` | 9.1 | **16.2** | `FG=4, MG=5, BG=6`, relief `2.47m` (mép vỏ cây xé tự nhiên, 48 đinh tán + nắp đồng có thanh bản lề, ngoại cảnh hoàng hôn đầy rào kẽm gai & cột điện 2 bên) |


---

## 14. V8.2 → V8.3 Smart Director, Khử Hạt Tuyệt Đối (Zero-Grain OIDN) & Hiệu Ứng Nổ Pháo Thể Tích Cục Bộ

### 14.1. Đạo diễn thông minh không Lip-Sync (`code/v6_full_movie/v8_smart_director.py`)
- **`WordSyncActionDirector` (Cấm Lip-Sync nhân vật — C-56):** Một người dẫn truyện duy nhất kể chuyện; nhân vật **tuyệt đối không nhép miệng theo lời thoại**, chỉ đổi biểu cảm cứng trong đúng **1 frame** khớp trực tiếp với hành động vật lý trên màn hình (nhăn mặt/bịt tai khi pháo bắn → hé 1 mắt nhìn → cười tự đắc ở gag pháo đồ chơi).
- **`SmartRicksCamera` + `GATE_P5_CAMERA_PATH`:** Khóa đường ray 1-take liên tục chạy qua cả 5 khẩu pháo (`f0374..f0500`, 4.23s @ 30fps): 4 khẩu pháo đại bác khai hỏa nối tiếp đúng từng từ khóa (*"So one" → "while" → "fires" → "every"*) → lướt qua trụ đèn lồng chữ L độc lập → hãm phanh (`ease_out`) dừng gọn trước pháo thủ #5 ngồi trên hòm đạn cạnh khẩu pháo đồ chơi (`f0476` tiếng nổ nhỏ → `f0485` hé 1 mắt → `f0488` cười đắc ý), tích hợp Impact Kick 6–7f đảo dấu, auto rack-focus DOF, Motion Blur (`shutter=0.16`) và cổng kiểm tra đường bay camera tự động (`0 collisions, 0 teleports`).

### 14.2. Giải phẫu & Triệt tiêu 100% Film Grain / Nhiễu Cycles (V8.3 — Rule C-41)
Truy nguyên nhân thực sự gây hạt/nhiễu trên bản V8.2 (dù hậu kỳ không bật grain nhân tạo):
1. **Hộp sương mù `Principled Volume` 44m bao trùm toàn cảnh đêm** tạo hạt nhiễu Monte Carlo khắp bầu trời ở 16 samples. → **Xóa bỏ hoàn toàn hộp volume toàn cảnh**, thay bằng các dải mây bão hình học mịn.
2. **OPTIX denoiser + `adaptive_threshold = 0.04` + seed không khóa** gây sôi nhiễu thời gian (temporal boiling). → **Khóa chuẩn Zero-Grain Cycles:** `samples = 32`, `adaptive_threshold = 0.012`, `denoiser = 'OPENIMAGEDENOISE'`, `denoising_input_passes = 'RGB_ALBEDO_NORMAL'`, `denoising_prefilter = 'ACCURATE'`, `use_animated_seed = False`, `seed = 0`, `sample_clamp_direct = 10.0`, `sample_clamp_indirect = 3.0`.
3. **Bump bùn ướt tần số cao (`Scale=48, Strength=0.14`)** tạo chấm firefly trắng li ti trong vũng ánh trăng. → **Đổi sang gợn nước cỡ trung (`Scale 1.8 + 5.2`, `Bump Strength = 0.065`)**.

### 14.3. Hiệu ứng Nổ Pháo Chuẩn Vật Lý (Cấm bóng cầu rỗng vỏ "hành tây")
Thay vì các lớp cầu bề mặt bán trong suốt tạo bóng cam tròn cứng (V8.2) hoặc vòng đồng tâm "hành tây" (V8.3a), V8.3 chuẩn hóa hiệu ứng bắn pháo 3 lớp đồng bộ theo từng frame `30fps`:
1. **Tia lửa nòng định hướng (`f_fire..f_fire+1`):** Nón lõi trắng-vàng (`Emission=38`) + 3 lưỡi lửa cam nhọn (`Emission=18`) + 10 tia lửa vàng phóng dọc trục nòng `+X`.
2. **Đèn nổ hắt sáng thực thời gian (`f_fire..f_fire+8`):** `PointLight` `~2.800W` ngay ngoài đầu nòng làm bừng sáng mây bão, bao cát cong, bánh pháo, mặt/mũ pháo thủ và hắt phản xạ vàng cam rực lên bùn ướt.
3. **Khối `Principled Volume` khói thuốc súng cục bộ tại đầu nòng (`f_fire..f_fire+13`):** Một khối lập phương thể tích nhỏ gọn (`1.8→4.8m`, `volume_bounces=0`, `volume_step_rate=1.5`) chỉ tồn tại quanh miệng nòng, rơi mật độ hình cầu × nhiễu 3D `Detail=8, Distortion=0.95`, phát sáng lửa cam bên trong 3f đầu rồi nguội thành làn khói thuốc súng xám bạc bay tạt về phía trước và cuộn lên trời đêm (đã kiểm chứng sạch 100% trên toàn bộ 127 frame `v83_cannon_4s_grainfree.mp4` & `V83_CANNON_10FPS_CHECK.jpg`, 5/5 cổng `P1..P5` PASS).


---

## 15. V8.4 Full-Movie Lock (`2.000/2.000f @ 30fps`) & Cẩm nang Chuyển hóa 100% cho Câu chuyện Người Việt (`PVM Vietnam V8.4`)

### 15.1. Nghiệm thu toàn bộ 6 Act / 20 Cảnh / 66,67 giây (`v84_strangest_tree_full_30fps.mp4`)
- **Kiến trúc 2 pha chuẩn công nghiệp:** Toàn bộ 6 file Act (`act1`..`act6`) chạy song song 2 chế độ: `-- keyframes` (render 20 khung hero `1080×1920 @ 32 samples OIDN` + kiểm định 5 cổng `P1..P5` + xuất 4 bảng đối chiếu 3 tầng `REF | V6 | V8.4` qua `v84_audit_all20.py` → vá phẫu thuật sạch 20/20) trước khi chạy `-- full` (render đủ 2.000 frame `30fps` có cơ chế `resume` bỏ qua frame đã lưu).
- **Thành tựu chất lượng V8.4:** `0% film grain` trên toàn bộ 2.000 frame (`OpenImageDenoise ACCURATE + fixed seed=0`), `0% lip-sync`, `100% PASS` toàn bộ 5 cổng (`P1..P5`), `make_v84_wet_mud_mat` phản xạ ánh lửa & ánh trăng tự nhiên không chấm firefly, 14 cú Cross-Dissolve 6–8f + 1 Hard Cut kịch tính ở `f1268`, khớp 2.000/2.000 frame phụ đề 1–2 từ căn `70,5%` chiều cao (`assemble_v84_full_movie.py`).
- **Điểm nhỏ ghi nhớ cho V8.5:** Luôn bật `use_smooth=True` cho mọi mặt cầu quầng sáng/mây/khói xa (`V6_FullMoon_Halo`, `V84_BulHorizonSmoke`) để không bao giờ lộ cạnh đa giác; luôn gọi `key_vis_tree(parent, ...)` SAU khi đã gắn đủ toàn bộ object con (như rìu/vũ khí cầm tay) để không bị sót đạo cụ sang cảnh sau.

### 15.2. Bản thiết kế áp dụng V8.4 để làm Video Đỉnh cao Phong cách Người Việt — Câu chuyện Người Việt
1. **Kịch bản & Nhịp kể Việt Nam (100% nguyên bản, không dịch/copy nước ngoài):**
   - `WITTY_RICKS` (Đời sống VN, chuyện kỳ lạ có thật về người Việt, lịch sử mẹo vặt/trí tuệ Việt, khoa học thường thức): Hook nghịch lý 0–3s mở ngay hành động đang diễn ra → cầu nối *"Chuyện là… / Hóa ra…"* → 3–5 nhịp leo thang có thoại ngắn 4–10 từ → 1 ẩn dụ đời thường 1 câu → kết đấm thẳng cắt cụt (ZERO CTA trong giọng đọc).
   - `CINEMATIC_HISTORY` (Lịch sử dân tộc, anh hùng Việt Nam như Tô Vĩnh Diện, Điện Biên Phủ, Trường Sơn, danh nhân): Tôn nghiêm, hào hùng, lời thề/sự kiện chuẩn tư liệu lịch sử, nhịp cắt chững chạc, kết có dư âm 1,5–2 giây + fade êm.
2. **Nhân vật Người Việt chuẩn V8.4 Hybrid-3D Real-Lit:**
   - Mặt trắng sáng hơi ngang (`H/W ~0,90–0,95`), cằm bầu tự nhiên, `Principled BSDF` nhận nắng vàng ấm bên sáng + bóng lạnh xanh-chàm bên tối, **0% lip-sync**, chỉ swap mặt 1 frame khớp hành động vật lý (gồng kéo, nheo mắt, ngạc nhiên, đắc ý, kiên trung).
   - Tay chân ống cong Bezier mềm qua **World-Space Grip IK** cầm nắm đạo cụ Việt thật (dây kéo pháo, tay lái xe đạp thồ, đũa bát phở, gáo nước, cốc trà đá, đèn dầu, cuốc xẻng, vũ khí đúng thời kỳ).
   - **Costume = Identity Việt Nam:** Mũ cối, mũ tai bèo, áo trấn thủ, nón lá, áo dài, áo bà ba, mũ bảo hiểm, sơ mi/tạp dề đặc trưng — mọi cặp nhân vật cùng khung khác nhau ≥ 2 đặc điểm hình khối.
3. **Bối cảnh & Hiệu ứng Vật lý Việt Nam chuẩn V8.4:**
   - Đồi núi, chiến hào đất đỏ, hầm chữ A kèo gỗ, pháo sáng hỏa châu có dù rơi chậm chiếu sáng bầu trời đêm bằng đèn thực thời gian + khói thể tích cục bộ (không hộp sương mù toàn cảnh gây grain); hoặc ngõ phố Việt sâu 16m, quán trà đá, cột điện dây chùng, biển hiệu 100% tiếng Việt đúng thời đại.
   - Mọi cảnh ngoài trời có độ nổi địa hình 3D thật (`≥ 0,08m`), đủ 3 lớp `FG/MG/BG ≥ 3`, ánh sáng thực tế (Split-Complementary ấm/lạnh), kiểm định đủ 5 cổng `P1..P5` + duyệt toàn bộ khung tĩnh 1080p trước khi render 30fps!

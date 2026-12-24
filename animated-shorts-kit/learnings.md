# PVM Post-Publish Analytics & Master Engineering Learnings (`learnings.md` · Chuẩn V13.1)

> **Bắt buộc đọc trước mỗi video mới.** Sau **3–7 ngày** kể từ khi đăng mỗi video Short hoặc Long-form, tổng hợp số liệu từ YouTube Analytics vào bảng dưới đây và rút ra 1–2 bài học cụ thể.

---

## 1. Chuẩn đo lường âm thanh & nhịp kể chuyện (Từ thực tế tiếng Việt)
- **Tốc độ đọc tiếng Việt:**
  - **Short (`56–66s` mục tiêu):** `~4.9` âm tiết/giây (`~295` âm tiết/phút → `220–290` âm tiết).
  - **Long-form (`> 8 phút` / `≥ 480s`, 8–12 chương):** `~4.4` âm tiết/giây (`~265` âm tiết/phút).
- **Âm thanh chuẩn phát sóng:** Master `-14 LUFS`, BGM `-15` đến `-16 dB` ducked êm dưới lời thoại, Foley CC0 tải đúng hành động (`fetch_cc0_sfx.py`, đặt gọn `8–12` điểm khớp frame, không nhồi lặp).
- **Cắt lặng FFmpeg an toàn trên câu đa mệnh đề:** Dùng `silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse` (hoặc `-58 dB` đệm `90ms` trong `pvm_voice.py`) — **CẤM `stop_periods=1`** vì sẽ cắt cụt câu ngay dấu phẩy đầu tiên! Làm sạch dấu `—`, `:`, `;`, `%` → `phần trăm` khi chạy OmniVoice.
- **Câu chốt mô tả kênh:** *"kể cho tôi và mọi người nghe ở bình luận nhé"* (chỉ đặt trong Mô tả YouTube; **ZERO CTA trong voice-over Short**).

## 2. Luật đạo diễn & Thứ tự sửa lỗi (`G11 Triage`)
- **Thứ tự sửa ảnh test xấu:** Luôn sửa đúng thứ tự **1. Bố cục & góc máy → 2. Vật chính & dáng nhân vật → 3. Ánh sáng & bóng đổ → 4. Chi tiết/Texture**. Không mất thời gian chỉnh đèn hay texture khi bố cục chưa đạt.
- **Kể gì chiếu nấy & Zero khoảng chết:** Frame 0 vào hành động ngay; nhân vật PHẢI tương tác 3D thật với đạo cụ (cấm đứng nhìn tay không); chạy `qa_motion.py` để đảm bảo không đứng im quá `0.7s` (Short) / `1.2s` (Long).
- **Hậu cảnh tràn mép & Bối cảnh đúng ngôn ngữ:** Kéo dài đường/nhà/cây/cánh đồng vượt mép trái–phải khung máy tới sương mù đường chân trời (không để khoảng trống cụt rìa). Cấm lọt biển hiệu Việt Nam vào bối cảnh nước ngoài hoặc ngược lại; cấm bảng chữ giải thích giả.

## 3. Luật Kỹ Thuật & Rig Vĩnh Viễn — `PVM Studio Engine V13.1` (`code/pvm_engine/`)
1. **Thế giới 3D từ scratch đa chi tiết + giàu texture — TỰ TRIỂN KHAI TƯƠNG ỨNG THEO TỪNG CÂU CHUYỆN (`scratch_world.py` + module bối cảnh riêng của tập):**
   - Nhẹ gấp 3× (`~740 KB` Draco GLB ở demo) và render gốc Full HD `1080×1920` nhanh gấp 3–4× (`~2.35s/f` trên RTX 4050) so với nạp model 86k đỉnh; quan trọng hơn là **mọi bộ phận chuyển động độc lập theo đúng kịch bản** (vd. ở demo là lưỡi cưa xoay, 4 bánh xe xoay đúng `-dist / wheel_r` không trượt lốp, rãnh cắt lõm; ở các tập khác phải tự xây cơ cấu/vật thể tương ứng như cửa mở bản lề, bánh pháo lăn, dây đứt bung, kính vỡ tách mảnh, nước đổ tràn...).
   - **Xóa viền hố cắt / bề mặt biến dạng:** Bất kỳ tấm cắt lõm/khớp nối nào ghép vào nền đất/đường/sàn BẮT BUỘC lấy mẫu shader theo **tọa độ thế giới (`ShaderNodeNewGeometry.Position`)** và cao độ `z_surf = 0.0002m` (dùng `Object` hoặc nâng `0.004m` sẽ lộ viền ghép).
   - **Hiệu ứng phản ứng theo hành động (World-Reactive FX):** Luôn thiết kế hiệu ứng tương ứng với câu chuyện và cho bám sát điểm tương tác di chuyển qua `origin_fn(frame)` (tia lửa/bụi/nước/mảnh vỡ/ánh sáng flash, khói bụi mờ dùng `Transparent + Diffuse` 0% nhiễu volume, hiệu ứng thị giác diegetic phục vụ cú twist).
2. **Biểu cảm 29 preset + Blend vô hạn + Morph 11f + Head Squash & Bounce (`cast_rig.py`):**
   - **CẤM snap mặt cứng 1 frame!** Mọi chuyển biểu cảm chạy **11 frame (`f0..f10`)**: cặp `pill ↔ wide` morph mở rộng tròng mắt liên tục (overshoot `f8` → hạ êm `f10`); đổi hình mắt khác (`angry_v`, `happy_arc`, `wink`) thì lông mày dẫn `f0..f3` → chớp mắt giấu đổi `f3..f4` → miệng & hiệu ứng (`vein`, `sweat`, `blush`, `panic`, `steam`, `flush`) theo sau `f5..f9` + **Volume-Preserving Head Squash & Stretch Bounce (`sx = sy = 1/sqrt(sz)`)**. **0% lip-sync (`C-56`).**
   - **Mặt `NOT FLAT` Crisp 2-Tone Cel (`light_cel.py`):** Pha cel emission cao (`0.58` ngày / `0.76` đêm) với `Diffuse BSDF` để vạch phân sáng–tối lưỡi liềm sắc cạnh (không bị bóng cầu xám mờ Lambertian) nhưng vẫn nhận bóng đổ ray-traced thật từ mũ/cây/mái.
3. **5 lỗi rig bắt buộc tránh tuyệt đối (đã khóa trong `cast_rig.py` V13.1):**
   - **Quay 360° quần áo quay theo:** CẤM dùng UV chiếu phẳng mặt trước (`0.5 + x/2R`) vì làm nhân đôi cà vạt/khóa kéo sau lưng! Bắt buộc dùng `_apply_360_cylindrical_uv()` + texture `1024×512` thiết kế riêng mặt trước / hông / lưng.
   - **Cấm lỗi 2 bàn chân càng cua:** Luôn khóa `toe_dir_l = toe_dir_r = (0, 0, 0)` khi gắn `ShoeL`/`ShoeR` để chân cắm gọn vào đúng 1 chiếc giày bo tròn mịn (`20×12` segs, smooth shaded, hướng dọc `-Y`).
   - **Cấm lỗi đi bộ chéo chân chữ X:** `pose_walk()` bước tiến dọc trục `-Y/+Y`, giữ rộng hông cố định (`x = ±0.15m`), vung tay ngược nhịp chân, quay nhân vật đúng hướng di chuyển `atan2(-dx, -dy)`.
   - **Cấm lỗi chân sau móc chữ J & với tay ngang khi quỳ cầm vật:** `pose_kneel_work()` đặt `knee_pole_r = (0.14, -0.35, -0.95)` + `shoe_pitch_r = 0.65` cho góc quỳ 90° thật; khi cầm vật 3D (`grab_prop`), ngực và mặt nhân vật PHẢI xoay đối diện thẳng vật (`±35°`).
   - **Cấm Z-fighting sọc mũ & trùm lông mày:** Đặt vòm mũ cao trên lông mày (`z = 0.21`), sọc ghép ôm ngoài vòm cách `+0.008m`.
4. **Bẫy kỹ thuật Blender 5.3.1 & RTX 4050 6GB:**
   - **BẮT BUỘC `use_persistent_data = False`** ở `1080×1920` OPTIX (bật `True` gây treo cứng frame 2!).
   - `add_vehicle_headlights` (SpotLight xoay X `+78°`) chiếu thẳng về phía trước `+Y` (không xoay ngược Z `180°`).
   - Luôn chạy Pha 1 Check-Frames (đạt `9/9` cổng `G1..G9` + soi 1:1) trước khi render Pha 2 Full 30fps.

---

## 4. Nhật ký theo dõi video (3–7 ngày sau xuất bản)

| Video ID | Định dạng | Ngách | Ngày đăng | Views (7d) | Giữ chân 3s / 30s | AVD (%) | CTR (%) | Điểm làm tốt | Điểm cần sửa cho tập sau |
|---|---|---|---|---|---|---|---|---|---|
| `06_bach_thai_buoi` | Short | Lịch sử | 2026-12-08 | *(chờ đo)* | *(chờ đo)* | *(chờ đo)* | *(chờ đo)* | Bến sông 3D riêng + tư liệu lịch sử | Chuyển sang lõi V13.1 + 9 cổng `G1..G9` |
| `v13_rumble_strip_demo` | Demo Short (`13.73s`) | Cơ chế / Đời sống | 2026-12-17 | *(nội bộ)* | *(nội bộ)* | *(nội bộ)* | *(nội bộ)* | 27/27 PASS, 3D scratch `2.35s/f` FHD, rãnh lõm + tia lửa + nốt nhạc 3D | Đã vá 5 lỗi rig lên V13.1 (360° UV, 1 giày mịn, walk `-Y`, quỳ 90°) |
| `chuyen-bay` | Short dọc (`86s`), ModernGL | Lịch sử | *(chờ Minh duyệt đăng)* | *(chờ đo)* | *(chờ đo)* | *(chờ đo)* | *(chờ đo)* | Nghịch lý có thật làm mạch truyện, cảnh cờ theo tư liệu, bộ đội không trùng nhau | Lập `sources.md` trước kịch bản, viết số thành chữ khi thu giọng, soát con dấu và chữ trong cảnh |

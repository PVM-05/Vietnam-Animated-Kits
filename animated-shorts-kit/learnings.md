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

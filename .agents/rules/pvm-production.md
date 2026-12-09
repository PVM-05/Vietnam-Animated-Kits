# Quy trình Sản xuất & Cổng kiểm PVM
> **Ưu tiên:** Quy tắc `.agents/rules/pvm-*.md` luôn thắng tài liệu kit gốc. Sửa lỗi hệ thống ở engine chung (sao lưu trước khi sửa), không vá riêng từng video. Sao chép từ `_template_short/` hoặc `_template_long/` (cấm chép `01_example/`).

## Quy trình 8 bước bắt buộc
1. **Nguồn (`sources.md`):** Kiểm chứng sự thật cho lịch sử, nhân vật có thật, khoa học, tin tức.
2. **Triple Hook (3–5 phương án) + Kịch bản có `|`:** 3 giây đầu đủ 3 bước (bối cảnh → tò mò → snapback), Frame 0 đang hành động ngay, nhịp 2 ở `2.5s`. Trình duyệt trước khi thu giọng (trừ khi chủ kênh yêu cầu chạy auto).
3. **`beats.json`:** Viết trước khi dựng 3D (`type`, `location`, `time`, `must_show`, `action`, `shot`, `camera`, `forbidden`, `muted_meaning`). Quy tắc **"Kể gì chiếu nấy"**: chỉ `dialogue`/`reaction` dùng cận mặt; `event`/`place`/`quantity`/`abstract` chiếu sự việc/toàn cảnh/vật đếm/sơ đồ 3D; đám đông dùng `Crowd.tsx` (10–100 người).
4. **Giọng đọc & Âm thanh (`code/tools/pvm_voice.py` & `fetch_cc0_sfx.py`):** Câu 8–16 từ, giọng AI OmniVoice đồng nhất, cắt lặng `-58 dB` đệm `90ms`, BGM `~-15/-20 dB`, **SFX vừa đủ, sạch sẽ, ĐÚNG HÀNH ĐỘNG** (`~-12/-16 dB`, không nhồi loạn xạ). **Bắt buộc tự động tìm & tải Foley SFX CC0/Public Domain thật phù hợp cho từng hành động cụ thể trong kịch bản bằng `fetch_cc0_sfx.py --get <tên> "<từ khóa>"`** (VD: tiếng đồng hồ tích tắc, xé giấy, máy tính tiền, tiếng máy bay, đập kính…), cấm phụ thuộc hay lặp đi lặp lại vài file SFX mặc định cho mọi cảnh; ghi nguồn vào `CREDITS.md`, master `-14 LUFS`.
5. **Dựng cảnh & Hành động thật:** Xếp chồng `≥ 4/7` lớp chuyển động; đổi góc máy `≤ 2.5s` (Short). Mọi động từ vật lý phải **diễn thật 4 nhịp** (lấy đà → ra đòn → va chạm đổi trạng thái + rung máy → phản ứng) với đạo cụ 3D thật (cấm đứng nhìn/tay không).
6. **Cổng kiểm cứng:** Nhánh Three.js bắt buộc `gates.ts` (`PVM_STRICT_STORY=1`, `hard=0`, đủ `S1–S9`). Nhánh Blender EEVEE bắt buộc render proxy `WORKBENCH --scale 0.5` → `qa_motion.py` PASS (`Short`: `≥ 95%` động, `≤ 0.7s` im, `≤ 2` hard cuts; `Long`: `≥ 88%`, `≤ 1.2s`). Cấm gian lận cổng.
7. **Look-Dev & Blind Muted Check:** Đo 6 chỉ số Ricks bằng `code/tools/look_compare.py --measure`; đưa bản không tiếng cho agent độc lập tóm tắt kiểm tra hiểu nội dung.
8. **Render Full & Thumbnail:** Render `Blender EEVEE 2× Supersampling + Lanczos` (hoặc `REMOTION_LOOK=full`) + Thumbnail `1280×720` sạch không phụ đề (`make_thumbnail.py`).

## Long-form (`1920×1080`, `PVM_FORMAT=long`)
- Bắt buộc **> 8 phút (`≥ 480s`, khuyến nghị 8–12 phút / 8–12 chương)**; mỗi chương `50–90s` có câu hỏi mở & móc nối chương sau; **15 giây đầu** vào thẳng cao trào; đổi nhịp liên tục (`≤ 30s`/kiểu cảnh); bố cục riêng `16:9`.

## Tài nguyên 3D & Giấy phép
- Tra cứu `CATALOG.md`, ghi `CREDITS.md` (chỉ dùng `Polyfork`, `CC0`, `CC BY`; cấm `NC`; không push `.glb`).

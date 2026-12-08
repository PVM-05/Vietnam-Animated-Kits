---
trigger: always_on
description: Quy trình sản xuất 8 bước, cổng kiểm S1-S9, quy tắc Long-form và chính sách tài nguyên PVM
---

# Quy tắc Sản xuất, Cổng kiểm & Tài nguyên PVM

> **Thứ tự ưu tiên:** Khi có xung đột giữa bộ quy tắc PVM (`.agents/rules/pvm-*.md`) và tài liệu mặc định của bộ kit gốc (`animated-shorts-kit`), **quy tắc PVM luôn thắng**.

## 1. Nguyên tắc kiến trúc & Chống lặp lỗi hệ thống
- **Sửa ở engine chung, không vá riêng từng video:** Mọi cải tiến camera, hành động, đám đông, hiệu ứng, phụ đề hay checker đều đặt trong `code/src/engine/`, `code/tools/` hoặc mẫu dự án `_template_short/` / `_template_long/`.
- **Sao lưu trước khi sửa engine**, giữ nguyên phiên bản cũ để có thể đối chiếu/khôi phục.
- **Không phụ thuộc mẫu cũ 2 người đứng nói:** Video mới sao chép từ `_template_short/` hoặc `_template_long/` (không chép từ `01_example/`).

## 2. Quy trình sản xuất bắt buộc (Short & Long-form)
1. **Kiểm chứng nguồn (`sources.md`):** Bắt buộc với chủ đề lịch sử, nhân vật có thật, khoa học, tin tức.
2. **Đề xuất 3–5 câu mở đầu (Hook) + Kịch bản có dấu ngắt cụm `|`:** Trình chủ kênh duyệt trước khi thu giọng.
3. **Lập bảng phân cảnh bắt buộc (`beats.json`):** Viết trước `stage.ts`. Mỗi beat ghi đủ `type` (`event`, `place`, `quantity`, `abstract`, `dialogue`, `reaction`), `location`, `time`, `must_show`, `action`, `shot`, `camera`, `forbidden`, `muted_meaning`. **Trình chủ kênh duyệt `beats.json` rồi mới dựng 3D.**
4. **Quy tắc "Kể gì chiếu nấy":**
   - Chỉ `dialogue` và `reaction` mới mặc định dùng cận mặt (`MCU`/`CU`) hoặc hai người đứng nói.
   - `event` chiếu sự việc đang diễn ra; `place` chiếu toàn cảnh nhận ra nơi chốn; `quantity` chiếu vật đếm được/cột tăng giảm (`GrowingStack3D`, `CompareScale3D`); `abstract` chiếu phép so sánh/sơ đồ 3D (`MapRoute3D`, `CutawayBox3D`).
   - Đổi `location` hoặc `time` trong lời kể thì hình ảnh phải đổi tương ứng.
   - Đám đông/quy mô lớn dùng `Crowd.tsx` (10–100 người có seed), không chỉ đặt 2–3 người.
5. **Tạo giọng đọc & timeline (`pvm_voice.py`):** Giữ ngữ điệu `mood` động, nhạc nền `code/public/bgm/` + SFX `code/public/sfx/`.
6. **Dựng cảnh + Chạy cổng kiểm `gates.ts` (`PVM_STRICT_STORY=1`):**
   - Bắt buộc `hard=0` cho cả cổng hình học (`LOGIC`, `FLOOR`, `CAMIN`, `CAMFACE`, `CROP`, `OCCL`, `FGBLOCK`) và **9 cổng câu chuyện (`S1_MISSING` → `S9_TWINS`)**.
   - **CẤM gian lận cổng:** Không hạ ngưỡng trong `story_thresholds.ts`, không xóa beat, không bỏ bớt `must_show` hay `forbidden` để ép qua cổng. Ngoại lệ (`GATE_WAIVERS`) phải ghi rõ lý do bằng văn bản và được chủ kênh duyệt.
7. **Kiểm tắt tiếng (Blind Muted Check):** Đưa bản nháp không tiếng cho một agent khác (không đọc kịch bản) tóm tắt lại nội dung chỉ từ hình ảnh; đối chiếu với `muted_meaning` trong `beats.json`, sửa trước khi render Full.
8. **Render Full light (`REMOTION_LOOK=full`)** + xuất Thumbnail `1280×720` sạch không phụ đề bằng `code/tools/make_thumbnail.py`.

## 3. Quy tắc riêng cho Long-form (`1920×1080`, `PVM_FORMAT=long`)
- **Thời lượng tối thiểu bắt buộc: > 8 phút (`>= 480 giây`), càng dài càng tốt** (khuyến nghị **8–12 phút**, tương đương **8–12 chương** hoặc ~2.200–3.200 âm tiết tiếng Việt ở tốc độ ~4.4 âm tiết/giây) để tối ưu độ sâu nội dung, thời gian xem và đủ chuẩn quảng cáo giữa video YouTube.
- Dàn ý theo chương (**50–90 giây/chương**), mỗi chương có câu hỏi mở đầu, kết quả cuối chương và câu mở sang chương sau.
- **15 giây đầu** chiếu ngay tình tiết đáng xem nhất, không giới thiệu dài dòng.
- Đổi nhịp liên tục (toàn cảnh, cận vật, sơ đồ 3D, đối thoại) — không giữ một kiểu cảnh quá 30 giây.
- **Thiết kế bố cục riêng cho khung ngang `16:9`**, tuyệt đối không cắt từ khung dọc `9:16`.
- Render và chạy `gates.ts` theo từng chương, sau đó kiểm toàn bộ.

## 4. Chính sách Tài nguyên 3D & Giấy phép
- Mọi quy trình tra cứu, bù thiếu model 4 bước, máy tạo tham số, danh sách kiểm đồ trước video (`sets/_template_asset_list.md`) và quy tắc giấy phép (`Polyfork License`, `CC0`, `CC BY`, cấm `NC`, không push `.glb`) xem duy nhất tại **[CATALOG.md](file:///e:/Animation/animated-shorts-kit/CATALOG.md)** và **[CREDITS.md](file:///e:/Animation/animated-shorts-kit/CREDITS.md)**.

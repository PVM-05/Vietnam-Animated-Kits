---
trigger: always_on
description: Chỉ mục 5 file quy tắc sản xuất chính thức của kênh PVM (@pvm219)
---

# Bộ quy tắc sản xuất kênh PVM (`@pvm219`) — Chỉ mục

Bộ quy tắc chính thức của kênh PVM đã được tách thành **4 file chuyên biệt** để dễ tra cứu và áp dụng chính xác cho cả Short (`1080×1920`) và Long-form (`1920×1080`):

1. **[pvm-style.md](./pvm-style.md)**: Phong cách người que, bối cảnh 3D, ánh sáng, phụ đề tiếng Việt, chống reup 3 lớp (`Watermark` bám chủ thể, `BrandMark3D` an toàn lịch sử, giọng thật + `pvm_host` + câu chốt kênh).
2. **[pvm-production.md](./pvm-production.md)**: Quy trình sản xuất 8 bước (`sources.md` → `beats.json` → `gates.ts` `S1–S9` → kiểm tắt tiếng), quy tắc Long-form, chính sách tài nguyên `CATALOG.md` + `CREDITS.md` (CC0/CC BY, cấm NC).
3. **[pvm-content-safety.md](./pvm-content-safety.md)**: 10 ngách Animated Storytelling (cấm hài nhảm) và ranh giới an toàn lịch sử, văn hóa, pháp luật Việt Nam.
4. **[pvm-publishing.md](./pvm-publishing.md)**: Quyền duyệt đăng (không tự đăng/tạo playlist), chuẩn SEO không emoji, bài đăng ảnh tư liệu thật cho lịch sử và ghi `learnings.md` sau 3–7 ngày.
5. **[pvm-environment-quality.md](./pvm-environment-quality.md)**: Quy chuẩn chất lượng bối cảnh 3D (`sets/<ten>.md` trước khi code, mức tối thiểu 3 lớp / ≥20 vật cảnh toàn / ≤15% mảng trống, thang tự đánh giá độc lập A–H ≥14/16 với G=2 & H=2, tối đa 4 vòng cải tiến, thư viện ảnh chuẩn `references/golden/`).

> *Bản gốc trước khi tách được lưu dự phòng tại `e:\Animation\backups\engine_v1_20261208\rules\pvm-studio-rules.md`.*

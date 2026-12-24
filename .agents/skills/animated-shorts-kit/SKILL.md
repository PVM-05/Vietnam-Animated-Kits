---
name: animated-shorts-kit
description: Dựng, cải tiến và kiểm định hoạt hình kể chuyện PVM bằng Blender qua pvm.py flow, hoặc bằng engine ModernGL dùng chung (pvm_gl).
---
<!-- synced-from: animated-shorts-kit/SKILL.md sha256:0fcdb891f6a9c8aa3e983be8356ee0523c1d2bc2e6f4b79a157159d449a38899 -->

# PVM V25

Chọn đường dựng trước. Tập mới dùng Blender theo các bước dưới. Khi Minh chọn ModernGL, dùng [engine chung PVM GL](../../../animated-shorts-kit/references/26_PVM_GL.md): mỗi phim một tệp `phim.py`, bỏ qua bước 2. Riêng dự án `chuyen-bay` theo [tài liệu của nó](../../../animated-shorts-kit/references/20_MODERNGL_ROUTE.md). Cả hai đường đều theo [hướng dẫn Minh đã chốt](../../../animated-shorts-kit/references/19_MINH_DIRECTION.md).

Phim về sự kiện hoặc người có thật: làm theo [quy trình phim lịch sử](../../../animated-shorts-kit/references/21_LICH_SU_WORKFLOW.md) trước khi viết kịch bản. Tự tìm bối cảnh và tạo hình nhân vật theo tư liệu, lập `sources.md`, không bịa đặt.

**Chấm kịch bản trước khi dựng, cho mọi đường.** Viết `kich-ban.txt` theo tám nhịp (mẫu ở `code/pvm_gl/mau/`), chạy `python -m pvm_gl kich-ban THU_MUC` trong `code`. Hết LỖI mới dựng. Mục XEM LẠI là gợi ý, người đọc quyết. Chốt giọng trước, dựng hình theo mốc từng từ sau. Dựng thử cảnh khó nhất trước các cảnh khác. Lỗi lặp lại hai lần thì viết phép đo cho nó. Cảnh cười và cảnh cầm đồ vật làm theo mục Diễn xuất trong tài liệu PVM GL.

Với Blender, làm việc ở `E:/Animation/animated-shorts-kit/code`. Dùng một luồng Blender Cycles toon, duyệt không tiếng khi còn sửa hình. Tập mới dùng v25. Giữ thiết lập dự án cũ. Chỉ mở tài liệu liên quan đến bước hiện tại.

1. Xác định ý từng cảnh, vật gây hành động, phản ứng và thay đổi trong cảnh. Kiểm chứng tư liệu khi cần. Xem [mẫu](../../../animated-shorts-kit/code/pvm_engine/examples/impact25.json) hoặc [schema](../../../animated-shorts-kit/code/pvm_engine/FLOW.md).
2. Dùng `python pvm_engine/pvm.py flow TEN --source FILE --stage visual`. Bỏ --source sau lần đầu. Dùng plan để kiểm tra dữ liệu, proof để duyệt khung. V25 chạy proof trước visual. Không tự thêm voice hay phụ đề.
3. Xem review.jpg và video. Kiểm tra chân trụ, nét mặt lệch, bóng nắng, nhịp lia, vật xuyên đầu và độ trễ của mũ. Đọc báo cáo gọn bằng `python tools/review_brief.py TEN`. Sửa lỗi lặp trong engine, thử lại với cảnh khác. Không tuyên bố đạt thẩm mỹ chỉ vì qua cổng kỹ thuật.
4. Trước khi gửi duyệt, đối chiếu [hướng dẫn Minh đã chốt](../../../animated-shorts-kit/references/19_MINH_DIRECTION.md). Bắt buộc thân áo bo tròn, không chèn vào model, chỉ render đoạn ngắn khi chưa được yêu cầu cả phim.
5. Bản đầy đủ có tiếng: đo so với mười Short của Ricks bằng `ricks-clips-checker` trước khi gửi, cách chạy ở [đường ModernGL](../../../animated-shorts-kit/references/20_MODERNGL_ROUTE.md). Nêu chỗ lệch cho Minh.

## Tra đúng phần cần dùng

- [Mặc định, va chạm và giới hạn](../../../animated-shorts-kit/code/pvm_engine/V25.md) · [bối cảnh](../../../animated-shorts-kit/code/pvm_engine/BACKDROP.md) · [đi bộ](../../../animated-shorts-kit/code/pvm_engine/examples/walk151.json).
- [Nguyên lý chuyển động](../../library/animation-basics/SKILL.md) khi cần sửa nhịp, lấy đà, đường cong hoặc chuyển động phụ.
- [Phong cách, nguồn và quy trình chi tiết](../../../animated-shorts-kit/PVM-REFERENCE.md). Với bản đồ, phụ đề hay Three.js dùng [thư viện phụ](../../library/INDEX.md).
- Sau khi sửa bản chính `animated-shorts-kit/SKILL.md`, chạy `python tools/sync_skill.py` rồi thêm `--check`. Không đọc lại bản sao.

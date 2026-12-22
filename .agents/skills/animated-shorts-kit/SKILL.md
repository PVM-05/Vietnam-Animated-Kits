---
name: animated-shorts-kit
description: Dựng, cải tiến và kiểm định hoạt hình kể chuyện PVM bằng Blender qua pvm.py flow.
---
<!-- synced-from: animated-shorts-kit/SKILL.md sha256:63917ae6afce442b4ff38fdd7394a400e83d4f6c5ca0be8f744fcbef2b62fd4b -->

# PVM V25

Làm việc ở `E:/Animation/animated-shorts-kit/code`. Dùng một luồng Blender Cycles toon, mặc định không tiếng. Tập mới dùng v25. Giữ thiết lập dự án cũ. Chỉ mở tài liệu liên quan đến bước hiện tại.

1. Xác định ý từng cảnh, vật gây hành động, phản ứng và thay đổi trong cảnh. Kiểm chứng tư liệu khi cần. Xem [mẫu](../../../animated-shorts-kit/code/pvm_engine/examples/impact25.json) hoặc [schema](../../../animated-shorts-kit/code/pvm_engine/FLOW.md).
2. Dùng `python pvm_engine/pvm.py flow TEN --source FILE --stage visual`. Bỏ --source sau lần đầu. Dùng plan để kiểm tra dữ liệu, proof để duyệt khung. V25 chạy proof trước visual. Không tự thêm voice hay phụ đề.
3. Xem review.jpg và video. Kiểm tra chân trụ, nét mặt lệch, bóng nắng, nhịp lia, vật xuyên đầu và độ trễ của mũ. Đọc báo cáo gọn bằng `python tools/review_brief.py TEN`. Sửa lỗi lặp trong engine, thử lại với cảnh khác. Không tuyên bố đạt thẩm mỹ chỉ vì qua cổng kỹ thuật.
4. Trước khi gửi duyệt, đối chiếu [hướng dẫn Minh đã chốt](../../../animated-shorts-kit/references/19_MINH_DIRECTION.md). Bắt buộc thân áo bo tròn, không chèn vào model, chỉ render đoạn ngắn khi chưa được yêu cầu cả phim.

## Tra đúng phần cần dùng

- [Mặc định, va chạm và giới hạn](../../../animated-shorts-kit/code/pvm_engine/V25.md) · [bối cảnh](../../../animated-shorts-kit/code/pvm_engine/BACKDROP.md) · [đi bộ](../../../animated-shorts-kit/code/pvm_engine/examples/walk151.json).
- [Nguyên lý chuyển động](../../library/animation-basics/SKILL.md) khi cần sửa nhịp, lấy đà, đường cong hoặc chuyển động phụ.
- [Phong cách, nguồn và quy trình chi tiết](../../../animated-shorts-kit/PVM-REFERENCE.md). Với bản đồ, phụ đề hay Three.js dùng [thư viện phụ](../../library/INDEX.md).
- Sau khi sửa bản chính `animated-shorts-kit/SKILL.md`, chạy `python tools/sync_skill.py` rồi thêm `--check`. Không đọc lại bản sao.

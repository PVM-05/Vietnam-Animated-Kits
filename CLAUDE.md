# PVM: hoạt hình kể chuyện theo phong cách Ricks Clips

Trả lời Minh bằng tiếng Việt, ngắn gọn.

## Đọc trước khi làm

1. `animated-shorts-kit/SKILL.md`: quy trình chính (V25, chạy qua `pvm.py flow`).
2. `animated-shorts-kit/references/19_MINH_DIRECTION.md`: các điều Minh đã chốt khi duyệt hình. Khi tài liệu khác mâu thuẫn, theo tệp này.
3. Khi viết code Blender: `.agents/skills/blender-53-cycles/SKILL.md`.
4. Tài liệu phụ về bản đồ, phụ đề, Three.js: `.agents/library/INDEX.md`. Chỉ mở mục cần dùng.

Quy tắc nội dung, phong cách và xuất bản nằm trong `.agents/rules/`. `rick-style-short/` là bản cũ, chỉ để tra cứu.

## Nhân vật giống Ricks

- Đầu là một khối trắng trọn vẹn, viền mực đều. Nhìn từ bên cạnh, phía sau hay trên cao vẫn phải thấy đầu trắng.
- Tóc, mũ, kính là phụ kiện đặt lên đầu trắng. Tóc là mảng nhỏ ở đỉnh đầu, không phải khối tối bọc nửa đầu hay cả gáy.
- Phân biệt vai bằng phụ kiện, trang phục và đạo cụ. Áp dụng cho cả đám đông và lính.
- Kiểm tra mỗi mẫu đầu ở 0, 45, 90, 180 độ và ở góc máy cao của cảnh đám đông.

## Học từ Ricks

Tư liệu ở `animated-shorts-kit/reference/`. Trước khi sửa một cảnh, mở khung hình Ricks có cùng loại hành động và so từng mục: hình nhân vật, bối cảnh, ánh sáng, tư thế chính, nhịp chuyển động, đường máy. Học cách làm, không chép nhân vật, câu chuyện hay hình ảnh.

## Cách làm việc

- Render đoạn ngắn không tiếng để duyệt. Chỉ render cả phim khi Minh yêu cầu.
- Xem hình và chuyển động thật trước khi nói đã đạt. Qua cổng kỹ thuật chưa có nghĩa là đẹp. Nói rõ điểm còn yếu.
- Giữ bản phim và lượt duyệt cũ. Mỗi lượt duyệt có thư mục riêng.
- Xem `git status` trước khi sửa. Không pull, reset hay xóa khi còn thay đổi chưa commit của Minh.
- GitHub chỉ chứa skill và workflow engine. Không đưa dự án video (`projects/`, kịch bản, mã dựng riêng của từng tập) hay tệp media lên.
- Không đưa video gốc của Ricks, model `.glb` hay khóa API lên GitHub.

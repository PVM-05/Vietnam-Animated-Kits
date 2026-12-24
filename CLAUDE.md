# PVM: hoạt hình kể chuyện theo phong cách Ricks Clips

Trả lời Minh bằng tiếng Việt, ngắn gọn.

## Đọc trước khi làm

1. `animated-shorts-kit/SKILL.md`: quy trình chính, giúp chọn đường dựng.
2. `animated-shorts-kit/references/19_MINH_DIRECTION.md`: các điều Minh đã chốt khi duyệt hình. Khi tài liệu khác mâu thuẫn, theo tệp này.
   - Tập mới: Blender V25, chạy qua `pvm.py flow`.
   - Phim ModernGL mới: engine chung `code/pvm_gl`, xem `animated-shorts-kit/references/26_PVM_GL.md`.
   - `projects/chuyen-bay`: ModernGL, xem `animated-shorts-kit/references/20_MODERNGL_ROUTE.md`.
3. Phim về sự kiện hoặc người có thật: `animated-shorts-kit/references/21_LICH_SU_WORKFLOW.md`. Tự tìm tư liệu, lập `sources.md`, không bịa đặt.
4. Khi viết code Blender: `.agents/skills/blender-53-cycles/SKILL.md`.
5. Tài liệu phụ về bản đồ, phụ đề, Three.js: `.agents/library/INDEX.md`. Chỉ mở mục cần dùng.

Quy tắc nội dung, phong cách và xuất bản nằm trong `.agents/rules/`. Tra cứu thêm về Ricks khi cần: `animated-shorts-kit/references/23_RICKS_CAMERA.md` (máy quay), `24_CHUYEN_DONG.md` (chuyển động), `25_NGHIEN_CUU_RICKS.md` (kênh).

## Nhân vật giống Ricks

- Đầu là một khối trắng trọn vẹn, viền mực đều. Nhìn từ bên cạnh, phía sau hay trên cao vẫn phải thấy đầu trắng.
- Tóc, mũ, kính là phụ kiện đặt lên đầu trắng. Tóc là mảng nhỏ ở đỉnh đầu, không phải khối tối bọc nửa đầu hay cả gáy.
- Phân biệt vai bằng phụ kiện, trang phục và đạo cụ. Áp dụng cho cả đám đông và lính.
- Kiểm tra mỗi mẫu đầu ở 0, 45, 90, 180 độ và ở góc máy cao của cảnh đám đông.

## Học từ Ricks

Tư liệu ở `animated-shorts-kit/reference/`. Trước khi sửa một cảnh, mở khung hình Ricks có cùng loại hành động và so từng mục: hình nhân vật, bối cảnh, ánh sáng, tư thế chính, nhịp chuyển động, đường máy. Học cách làm, không chép nhân vật, câu chuyện hay hình ảnh.

## Cách làm việc

- Render đoạn ngắn để duyệt. Không cần tiếng khi còn sửa hình, có tiếng khi đoạn đã có lời kể. Chỉ render cả phim khi Minh yêu cầu.
- Xem hình và chuyển động thật trước khi nói đã đạt. Qua cổng kỹ thuật chưa có nghĩa là đẹp. Nói rõ điểm còn yếu.
- Phim làm khung dọc 1080x1920. Phim `chuyen-bay` có phụ đề kiểu Ricks (Minh yêu cầu 23/12/2026). Phim khác không đặt chữ lên hình khi Minh chưa yêu cầu.
- Người kể chuyện đọc toàn bộ lời. Giọng của `chuyen-bay` là OmniVoice giọng A, không dùng giọng PVM.
- Khi Minh chốt điều mới, ghi vào `19_MINH_DIRECTION.md`. Nếu quy tắc cũ trái với điều đó thì sửa luôn quy tắc.
- Sửa `animated-shorts-kit/SKILL.md` xong thì chạy `python tools/sync_skill.py` trong `animated-shorts-kit/code`, không sửa bản sao trong `.agents`.
- Giữ bản phim và lượt duyệt cũ. Mỗi lượt duyệt có thư mục riêng.
- Xem `git status` trước khi sửa. Không pull, reset hay xóa khi còn thay đổi chưa commit của Minh.
- GitHub chỉ chứa skill và workflow engine. Không đưa dự án video (`projects/`, kịch bản, mã dựng riêng của từng tập) hay tệp media lên.
- Không đưa video gốc của Ricks, model `.glb` hay khóa API lên GitHub.

## Khi cửa sổ ngữ cảnh sắp đầy

- Theo dõi độ dài cuộc trò chuyện. Khi ngữ cảnh đã dùng khoảng 75 đến 80%, hoặc hệ thống báo sắp đầy hay vừa tự tóm tắt, báo Minh ngay trong câu trả lời kế tiếp, không đợi tới lúc hết.
- Lời báo nói rõ nên chọn cách nào: gõ `/compact` nếu đang làm dở một việc, hoặc mở đoạn chat mới nếu việc hiện tại đã xong hay sắp chuyển sang việc khác.
- Trước khi báo, ghi trạng thái vào bộ nhớ dự án: việc đã xong, việc đang dở, lệnh chạy tiếp, thư mục duyệt mới nhất. Đoạn chat mới đọc bộ nhớ là làm tiếp được.
- Không bắt đầu lượt render dài hay sửa lớn khi ngữ cảnh gần đầy mà chưa ghi trạng thái.

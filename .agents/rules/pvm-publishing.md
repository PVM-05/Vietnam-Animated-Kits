---
trigger: always_on
description: Quy tắc duyệt xuất bản, SEO không emoji, ghi công CC BY, ảnh tư liệu lịch sử và learnings.md
---

# Quy tắc Xuất bản, SEO & Đánh giá Hiệu quả Kênh PVM (`@pvm219`)

## 1. Quyền duyệt xuất bản (Bắt buộc)
- **KHÔNG tự động đăng video lên YouTube** và **KHÔNG tự động tạo danh sách phát (Playlist)** khi chưa có xác nhận rõ ràng của chủ kênh.
- Trước khi xuất bản, luôn chuẩn bị sẵn tiêu đề, mô tả, hashtag, thumbnail `1280×720` và tên playlist đề xuất để chủ kênh duyệt.

## 2. Tiêu đề, Mô tả, Hashtag & Danh sách phát
- **Tên kênh:** Giữ nguyên **PVM** (`@pvm219`).
- **Kiểm tiêu đề kể chuyện (Title Test):** Luôn viết 3 phương án tiêu đề và chọn phương án nghe bất ngờ/gợi tò mò nhất. **Nếu tiêu đề nghe giống bài giảng trên lớp (kiểu *"Khoa học đằng sau..."*), bắt buộc viết lại** theo hướng có **1 con người / tình huống cụ thể + 1 nghịch lý hoặc mánh khóe + 1 cú lật**.
- **Không dùng icon/emoji:** Hạn chế tối đa / **không dùng các icon, emoji (như 😂)** trong tiêu đề, mô tả và bài đăng cộng đồng để giữ phong cách chuyên nghiệp, chỉn chu.
- **Hashtag:** Luôn dùng nhóm hashtag chung bao quát chủ đề kênh (kể chuyện hoạt hình, lịch sử, kiến thức, đời sống, châm biếm), **không đưa tên nhân vật cụ thể vào hashtag**.
- **Ghi công tài nguyên CC BY (Bắt buộc):** Nếu video có dùng bất kỳ model **CC BY** nào từ nguồn ngoài (ngoài `Polyfork License` và `CC0`), **bắt buộc đưa đầy đủ dòng ghi công tác giả + tên model + nguồn từ `CREDITS.md` vào phần mô tả video YouTube** (chỉ ghi trong `CREDITS.md` là chưa đủ). Không đẩy thư mục `code/public/models/*.glb` lên kho code công khai.
- **Danh sách phát (khi được duyệt đăng):** Kiểm tra danh sách phát hiện có trên kênh; chỉ tạo mới (chế độ `public`) khi chưa có danh sách phát phù hợp chủ đề và được chủ kênh đồng ý.

## 3. Bài đăng Cộng đồng & Ảnh tư liệu thật cho chủ đề lịch sử
- Với mỗi video thuộc chủ đề **lịch sử / nhân vật có thật**, chuẩn bị sẵn bộ bài đăng lưu tại `code/out/posts/<video_id>/` gồm:
  1. `post.md`: Nội dung bài đăng Cộng đồng YouTube / mạng xã hội (chuẩn xác lịch sử, ngắn gọn cuốn hút, không emoji, có câu hỏi tương tác và chỗ dẫn link video).
  2. Các ảnh tư liệu lịch sử thật ngoài đời (`*_real_*.jpg`) tải từ nguồn công khai / Public Domain như Wikimedia Commons (**KHÔNG dùng hình người que minh họa cho bài đăng lịch sử**).
  3. Thẻ thông tin tư liệu (`card.png`) ghép từ ảnh thật có gắn dấu `PVM · @pvm219` và ghi rõ nguồn tư liệu.

## 4. Đo lường & Học từ dữ liệu thực tế (`learnings.md`)
- Sau **3–7 ngày** kể từ khi video lên sóng, kiểm tra chỉ số YouTube Analytics (tỷ lệ giữ chân 3 giây đầu, tỷ lệ xem trung bình, CTR thumbnail, bình luận nổi bật).
- Ghi nhận điều gì hiệu quả / cần điều chỉnh vào [learnings.md](file:///e:/Animation/animated-shorts-kit/learnings.md) để áp dụng cho các kịch bản tiếp theo.

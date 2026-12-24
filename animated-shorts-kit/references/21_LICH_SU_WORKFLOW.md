# Quy trình phim sự kiện lịch sử

Rút ra từ `projects/chuyen-bay` (23/12/2026). Áp dụng cho mọi phim về sự kiện hoặc người có thật, dựng bằng Blender hay ModernGL. Minh chốt: tự tìm bối cảnh và tạo hình nhân vật theo tư liệu, không bịa đặt.

## 1. Tìm tư liệu trước khi viết

Tự tìm, không đợi Minh đưa. Mỗi phim có `sources.md` trong thư mục dự án, lập trước kịch bản. Mỗi dòng gồm: chi tiết, nguồn (link), ai kể, mức chắc chắn, dùng ở cảnh nào.

Cần tìm đủ các nhóm:

- Ngày, giờ, địa điểm, thứ tự việc xảy ra. Ai có mặt.
- Câu nói thật, lấy từ nguồn in lại lời đó. Rút gọn thì giữ đúng ý.
- Ngoại hình và quần áo của từng người, tuổi lúc đó.
- Xe, máy bay, vũ khí, cờ, quân phục, giấy tờ, biển hiệu đúng năm và đúng phe.
- Ảnh hoặc phim tư liệu của chính địa điểm và hành động đó.
- Một nguồn thứ hai cho chi tiết quan trọng. Nguồn nói khác nhau thì ghi cả hai.

## 2. Phân loại từng chi tiết

| Loại | Cách dùng |
|---|---|
| Có nguồn, các nguồn khớp | Kể như sự thật |
| Một nhân chứng kể | Kể đúng như người đó kể, không thêm |
| Các nguồn khác nhau | Chọn bản có cơ sở hơn, ghi lại chỗ khác. Lời kể tránh khẳng định quá mức |
| Không có nguồn, cần để dựng hình | Để trung tính. Ghi "hình dựng" trong `sources.md` |
| Tin đồn | Không đưa vào như sự thật. Có thể nói "không ai biết" |

Không tự đặt lời thoại, con số, tên người, văn bản hay con dấu rồi trình bày như thật.

## 3. Tạo hình nhân vật

- Đầu vẫn trắng tròn. Nhận ra người thật bằng tóc, ria, kính, trang phục, tư thế, đạo cụ lấy từ ảnh hoặc lời tả.
- Lập bảng cho từng người: chi tiết nhìn thấy, nguồn, phần tự chọn.
- Quân phục, phù hiệu, cờ và con dấu phải đúng phe. Ví dụ lỗi đã gặp: tờ công vụ của chính quyền Sài Gòn bị đóng dấu ngôi sao đỏ.
- Người phụ và đám đông khác nhau ở mũ, tóc, đồ mang, dáng người, nhưng đều là đồ có thật ở thời đó.

## 4. Viết chuyện

- Tìm nghịch lý có thật rồi dựng truyện quanh nó. Ở `chuyen-bay`: lời hứa làm "một chiến sĩ" và việc bỏ đi bốn đêm sau.
- Mở bằng hành động gây tò mò, lùi lại giải thích, rồi mỗi cảnh trả lời hoặc lật lại cảnh trước. Có một vật hay câu nói lặp lại.
- Châm biếm lời nói và hành động có nguồn. Không giễu người lính, người dân, người mất.
- Cảnh kết dựng theo khung tư liệu thật.

## 5. Lời đọc có số

- Viết số thành chữ trước khi đưa vào OmniVoice. Năm đọc đủ, ví dụ "một nghìn chín trăm bảy mươi lăm". Không để `1975`, dấu chấm hay dấu phẩy trong số. Lỗi đã gặp: 1975 bị đọc thành "19 phẩy 75".
- Whisper thường tự sửa thành `1975` nên không phát hiện được lỗi. Cắt riêng đoạn có số, nhận dạng nhiều lần, và so độ dài với cách đọc đúng. Nghe lại từng câu có năm, giờ, số hiệu xe.
- `projects/chuyen-bay/kiem_so.py` chấm điểm từng cách đọc, có và không có chữ "phẩy", nên bắt được lỗi này.
- Thu nhiều lượt, chọn lượt đọc rõ và vừa chỗ. Sau khi thay câu, cập nhật mốc từng từ rồi tạo lại phụ đề.

## 6. Soát trước khi gửi và trước khi đăng

- [ ] Mỗi câu lời kể có một dòng trong `sources.md`.
- [ ] Mỗi cảnh: người, đồ vật, cờ, chữ, con dấu đúng năm và đúng phe.
- [ ] Phần hình dựng không có nguồn được nêu với Minh, và nói ngắn trong mô tả video.
- [ ] Phụ đề không đè lên chữ trong cảnh.
- [ ] Câu có số đã nghe riêng.
- [ ] Vật và nhân vật không xuyên nhau, tay chân không mất hình trên nền tối.
- [ ] Ghi công nhạc và tiếng động có trong mô tả.

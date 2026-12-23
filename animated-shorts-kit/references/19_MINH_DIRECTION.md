# Hướng dẫn Minh đã chốt khi duyệt hình

Rút từ các lượt duyệt dự án `chuyen-bay` (12/2026). Áp dụng cho mọi tập mới theo phong cách Ricks Clips. Khi mục nào khác tài liệu cũ, theo mục ở đây.

## Nhân vật

- Cao khoảng ba đầu, mặt trắng phẳng, ít nét. Người xem nhận ra vai nhờ trang phục, đạo cụ và bối cảnh. Không vẽ chi tiết mặt người thật.
- Thân áo là một bề mặt cong liền, bo ở vai và gấu, thuôn ở hai đầu. Không dùng khối hộp làm thân, kể cả khối hộp giấu giữa các khối tròn vì nhìn nghiêng vẫn lộ cạnh. Kiểm tra góc 0, 45 và 90 độ.
- Đầu là một khối trắng trọn vẹn với viền mực đều, dày hơn một chút ở cằm. Nhìn từ bên cạnh, phía sau hay trên cao vẫn thấy đầu trắng. Không dựng khối tối bọc nửa đầu hoặc gáy.
- Tóc, mũ, kính là phụ kiện đặt lên đầu trắng. Tóc chỉ là mảng nhỏ ở đỉnh. Áp dụng cho cả đám đông và lính.
- Trước khi gửi, xếp mọi vai cạnh nhau và chụp đầu ở 0, 45, 90, 180 độ, thêm một góc máy cao như cảnh đám đông.
- Tay chân mảnh, cong liên tục như nét mực. Khuỷu và gối không gãy góc.
- Mắt đổi hướng trước, rồi tới đầu, rồi tới thân. Giữ tư thế rồi đổi nhanh.
- Khi chạy có chân trụ. Khi nhảy, chân chạm đất trước, thân nhún sau.

## Không để nhân vật chèn vào model

- Chừa khoảng trống thật giữa người với bàn, ghế, lan can, thành xe và đạo cụ. Không dựa vào góc máy để che.
- Người đứng trong khoang xe phải nhô rõ khỏi miệng cửa. Người đứng trên xe đặt giày lên mặt nắp.
- Vali và súng đi theo cổ tay, nằm ngoài đùi và phía trong lan can.
- Trong đám đông, hai đầu cách nhau ít nhất tổng bán kính. Trẻ ngồi trên vai là ngoại lệ có chủ ý.
- Đo bằng số trước khi gửi duyệt, sau đó mới soi mắt. Với cảnh ModernGL tham khảo `projects/chuyen-bay/clearance.py`. Với cảnh Blender đọc `prop-clearance.json` và `contacts.json`.

## Máy quay và nhịp chuyển động

Đo từ tư liệu Ricks trong `reference/`. Đây là đích để so, không phải công thức cho mọi cảnh.

- Máy di chuyển rõ trong khoảng hai phần ba số khung. Mỗi cảnh có một đường lướt chính, tăng và giảm tốc đối xứng, phần còn lại trôi chậm. Tránh để máy đứng yên hẳn.
- Khi máy đi vòng, kiểm tra khung đầu, giữa, cuối để không xuyên tường, không cắt cờ và không mất nhân vật chính.
- Đổi nơi chốn hoặc thời gian thì hòa mờ khoảng 4 khung, cả hai lớp vẫn chuyển động. Cắt thẳng khi còn ở cùng một nơi.
- Nhân vật chuyển động từng khung ở 24 hình/giây. Chớp mắt 4 khung, lệch nhịp giữa các nhân vật.
- Bụi và khói là lớp mờ không viền. Khối tròn có viền trông như bong bóng.
- Ví dụ trong ModernGL: bảng `RIG`, hàm `glide` và `carry` ở `projects/chuyen-bay/film.py`, hòa mờ ở `post.py`.

## Bối cảnh và chất liệu

- Vào thẳng câu chuyện từ khung đầu. Không tựa đề, chữ giải thích hay chữ tượng thanh trên hình. Biển hiệu có thật trong bối cảnh thì được.
- Tán cây bo mềm, nhiều lớp, tránh khối đa diện lộ mặt.
- Gỗ, vải, đá và kim loại phải phân biệt được bằng vân và phản sáng. Bóng đổ lấy từ hình học.
- Đám đông phản ứng dây chuyền từ gần ra xa, trang phục và biểu cảm khác nhau, không há miệng đồng loạt.

## Tư liệu và lịch sử

- Đối chiếu ảnh tư liệu trước khi dựng xe, máy bay, công trình, vị trí và khoảng cách. Hai xe khác loại phải là hai model riêng.
- Người cầm cờ rảnh tay để giữ cờ. Lính bộ binh khác cầm AK-47. Lái xe ở vị trí lái.
- Không đưa tin đồn thành hình ảnh khẳng định. Không đặt lời trích vào miệng người thật.
- Mốc giờ, số xe và vai nào làm việc gì phải khớp nguồn. Chi tiết hư cấu cần ghi chú.

## Cách làm việc

- Render vài đoạn ngắn không tiếng để duyệt. Chỉ render toàn phim khi Minh yêu cầu.
- Trước khi gửi, tự so với ảnh tư liệu và khung hình Ricks Clips, rồi nói rõ điểm còn yếu.
- Giữ nguyên bản phim cũ. Mỗi lượt duyệt có thư mục riêng.

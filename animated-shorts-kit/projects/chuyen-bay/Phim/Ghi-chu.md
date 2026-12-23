# Chuyến Bay Cuối Cùng & Cánh Cổng Sụp Đổ

Hoạt hình châm biếm, 90 giây, 24 hình/giây. Có ba khung chớp sáng lúc 00:59. Bật phụ đề tiếng Việt trong trình phát nếu cần. Tệp SRT đi kèm dùng cho phần mềm dựng.

## Decisions — Các lựa chọn khi dựng

- Dùng yêu cầu tạo hình mới nhất. Nhân vật cao xấp xỉ ba đầu, mặt trắng phẳng, một bên viền đậm, chân tay như nét mực. Ba nhóm chính phân biệt qua kính và vali, vest và ô, quân phục và mũ. Ảnh chân dung chỉ định vai. Không ghép mặt thật hay bắt chước giọng vị tổng thống.
- Đặt lời hứa tiếp tục chiến đấu bên cạnh ngày rời Sài Gòn. Dòng chữ tóm tắt phát biểu, không phải trích dẫn nguyên văn. Không khẳng định động cơ. Cú ngã, hành lý, phi cơ, cuộc gặp trong sảnh và giờ sáng tối là hình ảnh dàn dựng. Không xem các đạo cụ như chứng cứ lịch sử.
- Ưu tiên thứ tự 843 chạm cổng phụ, 390 phá cổng chính. Cờ trên xe và nóc Dinh có nửa đỏ ở trên, nửa xanh ở dưới, sao vàng ở giữa. Bản đồ ghép lại là hình ảnh tượng trưng, không mô tả ranh giới pháp lý. Tựa cuối theo brief.
- Có 36 cảnh đánh số. Tách 5.3 thành ba nhịp 16 khung để kiểm tra. Tại khung 1416, chữ CRASH! bắt đầu hiện, có chớp sáng 3 khung và rung 4 khung. Ảnh áp phích lấy sau nhịp chớp để đọc rõ chữ.
- Giữ 21 câu dẫn tiếng Việt. Dời điểm bắt đầu tối đa 0,65 giây để tránh hai câu đè lên nhau. Giọng dựng bằng OmniVoice trên máy với mẫu PVM có sẵn. Nhạc và tiếng động do chương trình tổng hợp. Đoạn nhạc lặng trước S6 vẫn còn giọng kể. Không có bản dịch tiếng Anh.

## Phạm vi và phần giản lược

Đây là bản hoạt hình 3D dựng bằng mã với ModernGL, chuyển động khớp, biểu cảm hình học và vật liệu ba sắc độ. Không có tệp Blender với xương và shape key. Cử động nhân vật chính lấy mẫu theo cặp khung, camera và hiệu ứng cập nhật từng khung. Một số vai phụ và chuyển động tay dùng chu kỳ giản lược. Khung dọc phối lại bố cục, dùng nền mờ ở cảnh rộng để giữ hành động.

Cổng, cờ, giấy, chim và bụi chuyển động theo công thức. Không dùng mô phỏng va chạm vật rắn, vải hay đàn chim đầy đủ. Sóng cờ, khói sương, bóng đổ, phản chiếu, nét vẽ, bối cảnh và nhiều hành động nhỏ là cách điệu. Một số chi tiết như phản chiếu trong kính, nhặt từng món, cử chỉ riêng của đám đông, tiếp xúc tay, góc buồng lái, xe dân sự, loa và tượng còn rút gọn hoặc chưa có. Mâm xích quay theo quãng đường đặt trước. Chưa đo được sai số trượt và giao cắt trong toàn bộ chuyển động. Bản này không tái dựng chính xác từng chi tiết lịch sử hoặc từng yêu cầu kỹ xảo.

## Nguồn đối chiếu

- [Tư liệu về diễn văn và ngày ra đi](https://www.vietnamvanhien.org/CamThuongTTNguyenVanTHieu.pdf#page=3) và [hồi ức về ngày từ chức](https://www.vietnamvanhien.org/ToiDiTan.pdf#page=6). Dùng để đối chiếu ý, không làm căn cứ trích nguyên văn đoạn dài trên mạng xã hội.
- [Báo Quân đội nhân dân, Trung đoàn 203 ngày ấy, bây giờ](https://www.qdnd.vn/phong-su-dieu-tra/phong-su/trung-doan-203-ngay-ay-bay-gio-450745).
- [Natural Earth 1:50m](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_50m_admin_0_countries.geojson), đường bao giản lược để làm đồ họa. Đây không phải bản đồ hành chính hay tuyên bố về chủ quyền.
- Brief, hình ảnh mẫu và yêu cầu tạo hình do người dùng cung cấp.

## Tệp dự án

Thư mục làm việc chứa mã nguồn, âm thanh, dữ liệu và bản dựng. Gói hồ sơ kèm các mã dựng chính và bảng kiểm. Mẫu giọng riêng, ảnh chân dung và dữ liệu mô hình không được gói vào hồ sơ. Để dựng lại trên máy hiện tại, dùng Python 3.12 với ModernGL, NumPy, OpenCV, SciPy, Pillow, FFmpeg và phông chữ Windows. Từ thư mục dự án chạy lần lượt post.py, lineup.py, mix.py khi đã có host.wav, rồi delivery.py all.

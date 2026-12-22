# Mẹ gửi cả hai

Phim ngắn hư cấu lấy bối cảnh đường Trường Sơn, năm 1972. Nam và Bình là hai người lính giao liên hư cấu. Bức thư và dấu bưu điện đều do đoàn phim sáng tác cho câu chuyện.

Sau trận bom, trạm giao liên chỉ nhận được một lá thư. Trên phong bì là tên Nam. Nhưng dòng cuối mẹ Nam viết cho Bình, người đã mất mẹ. Tối ấy, lần đầu tiên sau bao ngày, Bình lại có nơi để gửi thư về.

## Bản dựng

Video dọc 1080 × 1920, không âm thanh, 30 khung hình/giây. Hoạt hình Blender diễn ở 15 hình/giây, mỗi hình giữ hai khung. Đồ họa tiêu đề và các trang thư chạy ở 30 hình/giây. Tổng cộng 921 khung hình, 30,7 giây.

- 00:00–00:03 • Trường Sơn, 1972.
- 00:03–00:06,4 • Phong thư của Nam.
- 00:06,4–00:09,6 • Bình một mình trên đường rừng.
- 00:09,6–00:13 • Nam chuyển thư cho Bình.
- 00:13–00:22,9 • Dòng nhắn của mẹ.
- 00:22,9–00:26,1 • Hai người nhìn nhau.
- 00:26,1–00:30,7 • Thư hồi âm.

## Dựng lại

Từ thư mục code, chạy lệnh sau để xuất phần hoạt hình Blender theo episode.json và camera_override.json.

    python pvm_engine/pvm.py flow me-gui-ca-hai --stage visual

Sau đó ghép phim bằng lệnh sau. Cần Python, Pillow, NumPy, OpenCV, FFmpeg và phông chữ Windows.

    python -X utf8 ../projects/me-gui-ca-hai/film.py

Bản phim hoàn chỉnh ở Me-gui-ca-hai.mp4. Mốc cắt trong film.py bám theo độ dài ba cảnh hiện tại. Nếu đổi nhịp cảnh, cần cập nhật các mốc tương ứng.

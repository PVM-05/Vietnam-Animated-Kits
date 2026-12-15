# Chuẩn tham chiếu Ricks Clips cho PVM

| Hạng mục | Bằng chứng | Cách áp dụng |
|---|---|---|
| Định dạng | 10 video Beerwerd có tốc độ nguồn khoảng 30 fps | Short PVM dùng 9:16, 30 fps |
| Nhịp nối | 113/154 điểm nối là dissolve theo `type3`, gồm 106 dissolve thuần và 7 kiểu phức hợp. 32 hard cut và 9 kiểu khác | Dùng dissolve khi đổi cảnh hoặc thời điểm. Cho phép hard cut theo hành động và cao trào. Đánh giá nhịp theo câu chuyện |
| Độ dài hòa mờ | Trung vị 0,25 giây trên lưới 24 fps, khoảng tứ phân vị 0,208–0,333 giây | Bắt đầu ở 7–8 khung hình trên timeline 30 fps rồi chỉnh theo cảnh |
| Thời lượng shot | Trung vị của ASL từng video là 3,28 giây. Tổng thời lượng chia tổng shot là 3,52 giây | Dùng khoảng 3–4,5 giây làm điểm xuất phát |
| Máy quay | Finn khoảng 77%, bộ 19 video trung vị 83,5%, Beerwerd trung vị 88,66%. Mromidev đo trung vị 65% với ngưỡng từ 2 điểm ảnh mỗi khung ở chiều rộng 720 điểm ảnh và 30 khung hình mỗi giây | Ghi ngưỡng và mẫu khi đối chiếu. Chọn đường vận tốc theo mục đích cảnh |
| Phụ đề | Beerwerd P115–118 có tâm dọc khoảng 70,3% và đổi tức thì. P137 ghi 76% một từ và 7 cụm từ bốn từ trở lên | Đặt chữ ngoài chuyển cảnh và hậu kỳ. Chia theo cụm nghĩa tiếng Việt. Bảo vệ tên riêng và số đi cùng đơn vị |
| Âm thanh | Trung vị tích hợp −14 LUFS trong Beerwerd. Bộ 19 video ghi nhạc nền thấp hơn giọng trung vị 19,8 dB | Đo mix sau render. Hiệu chỉnh theo giọng Việt |
| Hình ảnh | Khung hình tham chiếu có mặt sáng gần phẳng, phối cảnh rõ, bề mặt cách điệu, phản sáng chọn lọc và DOF tùy shot | Dùng toon trong thế giới 3D cách điệu. Tắt GTAO ở chế độ toon. Giữ PBR chân thực làm tham khảo |

## Nguồn và đo lại

| Mức | Căn cứ | Cách dùng |
|---|---|---|
| A | Video nguồn hoặc dữ liệu từng khung hình có mã video và cách đo | Báo số đo kèm mẫu, đơn vị và mốc thời gian |
| B | Kiểm chứng độc lập bằng khung hình, phép đo hoặc tài liệu kỹ thuật tái lập được | Dùng để đối chiếu hướng và khoảng dao động |
| C | Giá trị triển khai đề xuất hoặc suy luận từ nhiều nguồn | Dùng trong bản thử. Ghi phiên bản, cách thử và điều kiện áp dụng |
| D | Định nghĩa chưa thống nhất, dữ liệu nguồn thiếu hoặc chưa đo lại | Ghi rõ phạm vi và để mở |

Khi tổng hợp giữa các nguồn, lấy mã YouTube làm khóa. Gộp các nhận xét về cùng mã vào một dòng. Với dòng thiếu mã, chỉ ghép khi xác nhận cùng nội dung, thời lượng và thứ tự cảnh. Giữ nguyên mẫu riêng của Finn, Mromidev và Beerwerd khi trích tỷ lệ do từng nguồn công bố. 

Ghi thời gian theo giây, số khung hình kèm tốc độ và tỷ lệ kích thước theo chiều tương ứng của khung hình. Ghi âm lượng chương trình bằng LUFS tích hợp và đỉnh thật bằng dBTP. Ghi chênh lệch giọng và nhạc theo dB trên những đoạn có lời dẫn.

- Beerwerd cung cấp số đo sau render. Dùng `code/tools/ricks-clips-checker/research/results/stage_03_patterns/data/` và phân loại điểm nối từ `transitions.csv:type3`. Bản tổng hợp theo video có cách nhóm khác. Chuyển thời lượng qua giây khi so lưới 24 fps với nguồn 30 fps.
- Mục `dust_cloud_wipe_reveal` của video `V01` nằm trong nhóm `other` ở cột `type3`. Đây là điểm nối phức hợp, khi mây bụi che khung rồi để lộ cảnh sau. Phân biệt với lớp màu quét ngang trong bộ dựng.
- Khi đo bố cục cận, dùng chiều rộng phần mặt so với toàn bộ chiều rộng ảnh. Ghi riêng chiều rộng bao đầu hoặc mũ và ghi rõ cỡ cảnh đã chọn. Tránh lấy số đo bao đầu làm số đo khuôn mặt.
- Mromidev cung cấp quy trình Three.js và Remotion cùng bảy báo cáo trên một bộ nghiên cứu 20 video. Dùng [hướng dẫn áp dụng](18_RICKS_REFERENCE_PROFILE.md#cách-dùng-nghiên-cứu-mromidev) để tra kết luận đã đính chính, phân biệt số đo và cấu hình mẫu. Finn cung cấp phương pháp duyệt khung hình trước khi dựng. Berlified Style 1 cung cấp kỹ thuật minh họa và bản đồ.
- Đối chiếu tiêu đề đã chuẩn hóa cho thấy sáu mục trùng giữa mẫu Beerwerd và bộ 19 video. Mã ở nguồn Beerwerd là `5WMQhPObNqQ`, `eQR3pgMiUF0`, `QlDPMzGmYac`, `7xS87iActkU`, `LC8hYwUZ-kU` và `PL-Yro2meY4`. Mẫu 19 video thiếu mã ở các dòng thống kê địa phương, nên giữ sáu liên kết này ở mức đối chiếu tiêu đề. Giữ tỷ lệ theo từng mẫu và loại sáu dòng lặp trong bảng đối chiếu gộp.
- Xác minh bằng một vòng render A/B dùng cùng timeline và âm thanh. Xem từng shot có tiếng và tắt tiếng. Đo phụ đề và rà ngôn ngữ tiếng Việt riêng.

## Chế độ triển khai thử

| Chế độ | Máy quay | Chuyển cảnh đề xuất |
|---|---|---|
| Classic | Tiến máy nhẹ, hướng nhìn ổn định, phù hợp đoạn giới thiệu và giải thích | 0,25 giây khi đổi cảnh hoặc thời điểm |
| Dynamic | Biên độ vòng máy lớn hơn khi cần làm lộ vật thể hoặc dẫn mắt qua không gian | 0,15 hoặc 0,25 giây theo nhịp |
| Action | Biên độ chuyển động lớn hơn ở đoạn cao trào. Chọn một chủ thể để người xem theo được hành động | Cắt thẳng hoặc hòa mờ nhanh theo hành động |

Hòa mờ dài dùng 0,4 giây làm mốc thử cho khoảng lặng hoặc đổi thời gian. Ba mức là thông số triển khai mức C. Cảnh toon trong Blender dùng cấu hình bóng tiếp xúc theo cảnh với GTAO tắt. Nhánh vật liệu chân thực tùy chọn có thể bật hiệu ứng che khuất môi trường sau khi kiểm tra bóng và mặt nhân vật.

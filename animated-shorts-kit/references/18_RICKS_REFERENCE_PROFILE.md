# Hồ sơ áp dụng phong cách Ricks Clips cho video PVM

## Phạm vi và nguồn

| Nguồn | Bằng chứng dùng để ra quyết định |
|---|---|
| Kênh Ricks Clips và dải khung hình trong `reference/ricks-study/`, `references/golden/ricks_ref/` | Hành động mở cảnh, vùng chú ý, chuyển động, hình ảnh và cách kết. Ghi mã video và thời điểm cho từng ví dụ |
| Beerwerd, tài liệu phân tích và sổ mẫu trong `code/tools/ricks-clips-checker/research/` | Đếm điểm nối, đo thời lượng, phụ đề, cấu trúc lời dẫn và âm thanh. Nguồn gồm 10 video, dùng lưới đo 24 khung hình mỗi giây, video nguồn khoảng 30 |
| [Mromidev, bản lưu trong dự án](../reference/mromidev-repo/references/STYLE_BIBLE.md) | Bảy báo cáo chuyên đề trên cùng bộ nghiên cứu 20 video. `reference/mromidev-repo/references/reports/` là nguồn báo cáo duy nhất |
| Finn và nhóm `00_METHOD.md`, `12_GUIDES.md` | Chọn hình tham chiếu trước, duyệt một khung hình thật và dựng theo yêu cầu từng cảnh |
| `23_RICKS_CAMERA.md`, `24_CHUYEN_DONG.md`, `25_NGHIEN_CUU_RICKS.md` | Bộ tham khảo bổ sung về máy quay, hoạt ảnh và nghiên cứu kênh. Đối chiếu thông số với chuẩn PVM trước khi áp dụng vào dự án chính |

Tra [bảng ghép mẫu](17_REFERENCE_SAMPLE_MAP.csv) để gộp sáu tiêu đề trùng đã tìm được. Số đo của từng nghiên cứu giữ nguyên mẫu và cách tính. Phân tích phong cách giúp dựng câu chuyện và hình ảnh nguyên bản cho PVM. Dùng tư liệu kênh gốc để đối chiếu nội bộ.

Ba dải khung đã xem trực tiếp cho thấy những chức năng khác nhau. `sheets/hooks.jpg` cho thấy chủ thể hoặc đạo cụ vào ngay khi mở lời. `jar_sheet.jpg` cho thấy cách đổi tỷ lệ từ cận vật thể sang toàn cảnh mà vẫn giữ điểm nhìn. `coaster_sheet.jpg` cho thấy cách dùng đường cong, hướng nhìn và vật thể đang chuyển động để giải thích cơ chế. Chọn dải phù hợp với chức năng của cảnh PVM khi so sánh.

## Cách dùng nghiên cứu Mromidev

Đối chiếu theo bản lưu `e3b817b`. `STYLE_BIBLE.md` tóm tắt giai đoạn đầu. Báo cáo chuyển động dùng phép đo dưới mức một điểm ảnh để đính chính kết luận cũ về việc máy quay đứng im khoảng 80% thời gian và luôn giảm tốc sau cú tăng tốc ngay đầu. Ưu tiên báo cáo chuyên đề khi có phần đính chính hoặc mô tả phương pháp rõ hơn. `templates/bridge/` và phần thông số cuối trong hướng dẫn của Mromidev ghi cấu hình của video cây cầu. Thử kỹ thuật tương ứng trên bộ dựng PVM rồi dùng ảnh trước và sau để quyết định. Ảnh tĩnh và dải khung có sẵn để đối chiếu nội bộ. Bản lưu thiếu video nguồn, dữ liệu từng khung và một số tập lệnh mà báo cáo dẫn, vì vậy ghi số liệu dưới tên nghiên cứu Mromidev cho đến khi đo lại.

| Báo cáo | Kết luận dùng khi dựng PVM | Kiểm tra trên bản dựng |
|---|---|---|
| [Chuyển động](../reference/mromidev-repo/references/reports/motion.md) | Ưu tiên tăng tốc và giảm tốc êm cho chuyển động thông thường. Phép đo dưới mức một điểm ảnh cho thấy 62% đợt chuyển động được phân loại là đối xứng, đỉnh vận tốc trung vị 13,7 điểm ảnh mỗi khung ở chiều rộng 720 điểm ảnh và 30 khung hình mỗi giây. Lựa nhịp riêng cho lùi máy tiết lộ, cắt theo hành động hoặc quét máy có nhòe hướng | Ghi tốc độ, thời lượng và chủ thể được tiết lộ. Xem khung vào, giữa và ra khỏi chuyển động. Kiểm tra chân trụ và phản ứng trước khi thêm chuyển động nền |
| [Chiều sâu](../reference/mromidev-repo/references/reports/depth.md) | Dùng ba lớp bằng bố cục, chênh chuyển động và phối cảnh khí quyển. Làm mờ có chọn lọc ở cận cảnh hoặc cảnh chèn. Toàn cảnh định vị cần đủ nét để đọc không gian. Tỷ lệ khoảng một phần ba thuộc phép đo của báo cáo này | So tiền cảnh, chủ thể và hậu cảnh theo từng cỡ cảnh. Kiểm điểm lấy nét và giữ phụ đề ở lớp riêng |
| [Ánh sáng](../reference/mromidev-repo/references/reports/lighting.md) | Giữ hai mảng sáng tối có màu, ưu tiên sáng xiên và bóng đổ có nguồn. Neo chân bằng bóng tiếp xúc hoặc bóng chiếu. Khi dùng nắng thấp, kiểm tra bóng xanh tím và khuôn mặt cùng một lúc | Đo vùng sáng và tối trên cùng vật liệu. Kiểm bóng dưới chân và tránh quầng quanh đầu |
| [Chỉnh màu](../reference/mromidev-repo/references/reports/grade.md) | Giữ chi tiết vùng tối, phân biệt màu của bề mặt với màu do ánh sáng và hậu kỳ. Trung vị độ chói mã hóa `Y′` khoảng 0,571 thuộc nhóm khung ban ngày của báo cáo | So cùng điều kiện sáng, bỏ vùng phụ đề khi đo, kiểm da và vùng sáng gần trắng trước khi nâng bão hòa |
| [Viền mực](../reference/mromidev-repo/references/reports/outlines.md) | Chọn đường bao, chênh độ sâu và nếp gấp có ích. Mốc đo khoảng 3 điểm ảnh ở chiều rộng 1080 thuộc mẫu cạnh môi trường. Viền của nhân vật hai chiều dùng nét vẽ riêng. Viền môi trường cần tham gia làm mờ theo độ sâu | Kiểm viền kép, chân trời và nếp gấp. So ở kích thước xuất mục tiêu. Thử thứ tự hiệu ứng trên chuỗi hậu kỳ hiện có vì báo cáo viền và cấu hình cây cầu dùng thứ tự phát sáng khác nhau |
| [Vật liệu](../reference/mromidev-repo/references/reports/textures.md) | Dùng mảng màu vẽ tay, mạch vật liệu theo tỷ lệ, phản sáng có chọn lọc. Ở toàn cảnh, thêm mái, chi tiết kiến trúc và chuyển động có chức năng kể chuyện | Xem vật liệu ở cận và toàn cảnh. Kiểm bố cục qua các lớp phố và giữ hàng người, phương tiện hoặc đạo cụ chính dễ nhận ra |
| [Nhân vật](../reference/mromidev-repo/references/reports/characters.md) | Dùng dáng đầu bất đối xứng nhẹ, trọng lượng nét thay đổi và hình khối dễ phân biệt. Tỷ lệ cao/rộng đầu khoảng 0,93 và dáng người lớn cao khoảng 3,5 đầu là số đo của mẫu Mromidev, dùng để đối chiếu với mẫu PVM | Đo riêng mặt và đường bao đầu khi có mũ hoặc tóc. Kiểm mặt, mắt, tay cầm vật, bàn chân và biểu cảm ở cả chế độ Lite và Full |

Đọc tỷ lệ máy quay và số điểm nối theo đúng định nghĩa của từng nguồn. Báo cáo `motion.md` dùng ngưỡng từ 2 điểm ảnh mỗi khung để phân loại chuyển động, cho trung vị 65%. Số này có phạm vi riêng so với 77%, 83,5% và 88,66% trong các nghiên cứu khác. Dùng Beerwerd để thống kê điểm nối đã phân loại, dùng Mromidev để hiểu đường vận tốc và bố cục. Tỷ lệ đơn từ, tốc độ đọc tiếng Anh, mức phối từng đường âm thanh và khổ 1440 × 2560 của video cây cầu giữ nguyên phạm vi nguồn. PVM dùng chữ theo cụm nghĩa tiếng Việt, thời điểm từ bản thu và thông số xuất của dự án.

## Quy tắc áp dụng trong dự án

| Chỉ dẫn cũ | Áp dụng khi dựng video PVM |
|---|---|
| `pvm-style.md` (nhánh Blender vs Remotion) | Chọn nhánh theo mục tiêu video (thống nhất với `SKILL.md`): **Nhánh A — PVM Studio Engine V13.1 (`code/pvm_engine/` + Blender 5.3.1 Cycles RTX)** cho video hero/hành động/tương tác 3D thật (thế giới từ scratch giàu texture + nhân vật 360° 29 biểu cảm morph 11f + 1 nguồn Sun đổ bóng realtime + 9 cổng `G1..G9`); **Nhánh B — Three.js + Remotion (`code/src/`)** cho video dựng nhanh, bản đồ/sơ đồ 2D-3D cách điệu phẳng |
| `pvm-environment-quality.md` ấn định tỷ lệ chuyển động, số điểm cắt, tỷ lệ làm mờ và khoảng đổi bố cục | Chọn điểm cắt theo hành động, hòa mờ khi cần nối thời gian hoặc nơi chốn, và chuyển động liên tục để tiết lộ không gian. Ưu tiên tăng và giảm tốc êm. Chọn độ mờ theo chủ thể và chức năng của cảnh |
| `pvm-production.md` ấn định số lớp chuyển động và khoảng đổi góc | Ưu tiên một hành động chính dễ đọc. Thêm chuyển động môi trường hoặc đổi góc khi chúng giúp người xem hiểu hành động, tỷ lệ hoặc hệ quả |
| S2 và S4 dùng ngưỡng kích thước và độ lặp bố cục | Bộ kiểm định đo và báo cảnh báo. Rà khả năng nhận ra vật trên màn hình nhỏ và sự thay đổi điểm chú ý. Giữ S1 là lỗi chặn khi thiếu chủ thể bắt buộc |
| S7 giới hạn lớp phủ | Dùng `Caption`, `StoryHUD` và `Watermark` theo quy tắc xuất bản. Khai báo `Dashcam`, `MapOverlay` hoặc `TunnelVision` khi lớp phủ thuộc diễn biến. Dùng `MapRoute3D` và `CutawayBox3D` cho sơ đồ dựng trong cảnh. Kiểm biển hiệu đúng ngôn ngữ và thời đại |

Các quy tắc sản xuất chuẩn hiện hành (V13.1) nằm trong `../.agents/rules/` tính từ thư mục `animated-shorts-kit` (ưu tiên cao nhất khi có khác biệt với tài liệu nghiên cứu cũ).

## Quyết định sản xuất

| Hạng mục | Áp dụng trong PVM | Kiểm chứng |
|---|---|---|
| Mở và kết | Mở ngay bằng một hành động hoặc nghịch lý có thể thấy. Dùng chi tiết cụ thể để tăng tò mò, giải thích bằng hình, kết bằng hệ quả hoặc cú lật | Xem từ khung đầu và xem lại khi tắt tiếng. Đọc được chủ thể, hành động, hậu quả |
| Nhịp và máy quay | Short dùng 0–2 hard cut và cảnh trung bình khoảng 4 giây. Mặc định đỉnh vận tốc khoảng 40% hành trình. Chọn `PVM_EDIT_PACE = 'climax'` trong `look.ts` khi phân cảnh cần tăng nhịp ở cao trào | Gate giới hạn 2 hard cut ở nhịp thường và 7 ở nhịp cao trào đối với Short bật `PVM_RICKS_LOOK`. Đếm lại bằng mắt trước khi phát hành |
| Hòa mờ | Hai họ 3–6 và 15–30 khung hình ở 30fps. Preset `quick`, `standard` và `long` lần lượt dùng 4, 6 và 20 khung. Giữ chuyển động hai cảnh và phụ đề ở lớp riêng | So ba thời điểm đầu, giữa và cuối của vùng hòa mờ. Mẫu Beerwerd P039 và P043 ghi nhận hai lớp hình chuyển động cùng hòa tuyến tính |
| Nhân vật | Mặt sáng và đơn giản, thân dễ đọc, phân biệt bằng dáng, tóc và trang phục. Đổi mặt theo nhịp phản ứng. Giữ miệng khi lời dẫn ngoài hình và chỉ dùng chuyển động miệng chọn lọc khi nhân vật đang nói trong cảnh | Đo phần mặt riêng với mũ. Kiểm mắt, miệng và tay tiếp xúc đạo cụ |
| Bối cảnh | Không gian ba chiều có phối cảnh, bề mặt cách điệu, viền mực chọn lọc, bóng mềm có màu. Tách lớp bằng bố trí vật thể và ánh sáng. Chọn độ mờ khi cần dẫn mắt | Beerwerd P181 ghi phần lớn cảnh nét sâu. Báo cáo chiều sâu của Mromidev dùng mẫu và cách đánh giá khác. Kiểm theo từng cảnh |
| Phụ đề | Chữ trắng dễ đọc, viền tối, đổi tức thì. Tâm dọc khoảng 70,3% là mốc thử. Giữ tên, cụm nghĩa và số đi với đơn vị | Beerwerd P115–P118 và P137. Dùng phép đo vị trí và đọc thử tiếng Việt. Giữ phụ đề rõ trong lúc hòa mờ |
| Âm thanh | Một giọng dẫn liên tục, đặt hiệu ứng theo hành động nhìn thấy. Duy trì nhạc nền tinh tế khi có nhạc. Mốc thử cho bản phối tổng là khoảng −14 LUFS tích hợp | Beerwerd P125–P129. Ghi rõ đo âm lượng bản phối hay mức chênh giữa các đường âm thanh. Mốc 4,9 âm tiết mỗi giây cho tiếng Việt là giả định PVM |

## Xung đột và giới hạn triển khai

- Trong video 03, máy quay cảnh trước tiếp tục theo hướng chuyển động cuối cảnh. Hoạt ảnh nhân vật và đạo cụ được tính tiếp theo thời gian của chính cảnh đó. Cảnh sau chạy theo thời gian bình thường và phụ đề giữ ở lớp riêng. Khi đối chiếu P039, đo riêng chuyển động máy quay và hoạt ảnh chủ thể.
- Mốc 24 khung hình mỗi giây của bộ hoạt ảnh cũ và của lưới đo là hai ngữ cảnh riêng. Video dọc PVM dùng 30 khung hình mỗi giây. Đổi độ dài chuyển cảnh qua giây trước khi đối chiếu.
- Tài liệu cũ có định mức làm mờ khoảng một phần ba cảnh, máy quay đạt đỉnh cố định, ưu tiên vật liệu ảnh chụp và yêu cầu căn cứng độ dài câu. Áp dụng quyết định trong hồ sơ này cho phong cách PVM. Ghi các mâu thuẫn với quy tắc còn tồn tại trong `.agents` để tránh tiếp tục dùng nhầm.
- Báo cáo P151 phân biệt lời dẫn ngoài hình với lời nhân vật trong cảnh. Bộ dựng đã bỏ chuyển động miệng lặp theo lời dẫn. Kiểm chứng kiểu nói trong cảnh riêng trước khi đưa vào bản phát hành.

## Tiêu chí hồ sơ duyệt

1. Chọn ba cảnh tham chiếu cùng chức năng. Lưu mã nguồn, thời điểm, phạm vi sử dụng và số đo có thể tái lập.
2. Xuất ba mẫu của dự án có chức năng tương đương. Lấy đúng thời điểm và cùng độ phân giải khi đo bố cục, phụ đề, điểm nối hoặc ánh sáng.
3. Lập bảng có cột nguồn, bản dựng, chênh lệch, nguyên nhân và phép thử kế tiếp. Đánh dấu kết luận nào đã kiểm chứng ở cảnh mẫu và kết luận nào đã kiểm chứng ở cả video.
4. Kiểm tra lỗi chặn trước khi phát hành. Nếu thiếu phụ thuộc để chạy Beerwerd, ghi rõ công cụ đo đã dùng và phần phép đo chưa có.

### Áp dụng vào bản xem thử video 03

Timeline có chín phần phân cảnh và khai báo hòa mờ ở ba trong tám điểm nối giữa các phần. Đây là số mốc được viết trong mã. Mốc này giúp chọn điểm nối để xem lại, còn tỷ lệ 113/154 của Beerwerd là số đo trên các điểm nối đã phân loại từ video. Ưu tiên kiểm tra chuyển động của lớp hình đi ra, lý do dẫn sang cảnh mới và độ rõ của phụ đề trước khi đổi thêm điểm cắt.

Ảnh thử máy quay ở khung 108 có phần mặt sáng rộng 82 trên 270 điểm ảnh. Dùng ảnh này làm mốc của cảnh cận trong video 03. Đo các cảnh trung, toàn và vật thể riêng, theo chức năng của mỗi cảnh.

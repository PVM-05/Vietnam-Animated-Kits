# Kiểm tra Ricks Clips ngày 15/12/2026

Skill chính là `animated-shorts-kit`. Có thể dùng để dựng thử. Chưa đủ căn cứ để tự động duyệt bản phát hành. Đợt kiểm tra này giữ nguyên mã nguồn, trạng thái duyệt, dữ liệu tham chiếu và các thay đổi cục bộ.

## Các vấn đề cần xử lý trước khi phát hành

| Ưu tiên | Bằng chứng | Điều kiện để đóng lỗi |
|---|---|---|
| 1. Tách bản nghiên cứu | Trong `animated-shorts-kit/code/v6_full_movie/assemble_v84_full_movie.py` dòng 21–22, 76–117 và 208–216, phụ đề lấy từ blueprint nghiên cứu, âm thanh lấy từ `ref_audio.wav` nếu có. Tương quan âm thanh MP4 và WAV sau khi chuyển mono 8 kHz là 0,99987 trên phần chung. | Tách đầu ra nghiên cứu và phát hành. Chỉ cho xuất bản khi có lời dẫn, nhạc và phụ đề PVM đã duyệt, có nguồn sử dụng rõ ràng. |
| 2. Kiểm định Blender | Mục 15.1 của `reference/11_RICKS_MASTER_CRAFT_BIBLE.md` ghi đạt 5/5. Kiểm tra lời gọi trực tiếp trong 6 Act V8.4 cho kết quả bên dưới. `v8_density_dressing.py` trả danh sách lỗi nhưng Act 1 dòng 321 bỏ qua kết quả. `v84_audit_all20.py` so màu và ghép bảng ảnh, có thể dùng ảnh cũ nếu thiếu ảnh thô. | Ghi kết quả từng cổng theo cảnh và phiên bản. Thiếu kiểm tra hoặc có lỗi phải trả mã thoát khác 0. Kiểm thử bằng một cảnh cố tình sai và một cảnh hợp lệ. |
| 3. Chất lượng đầu ra | Cả 6 Act chạy full ở 540 × 960, Act 1–3 dùng 24 samples, Act 4–6 dùng 20. Ngưỡng thích ứng 0,014. Quy định trong `.agents/rules/pvm-version-upgrade-loop.md` yêu cầu ít nhất 32 và tối đa 0,012. Keyframe Act 1 ở dòng 330 và full ở dòng 337 dùng cấu hình khác nhau. | Tách chế độ xem thử và xuất bản. Kiểm tra cấu hình từng Act và xác nhận MP4 dọc 1080 × 1920 bằng ffprobe. |
| 4. Thiếu khung hình | Trình ghép V8.4 dòng 149–168 và 189–191 bỏ qua frame thiếu, đánh lại số liên tục. Dòng 209 dùng chung thư mục và không giới hạn số ảnh đầu vào. | Thử bỏ một frame trong bộ thử riêng, bắt buộc dừng ghép. Cô lập thư mục theo lần chạy. Bản đã đo có đủ 2.000 frame theo metadata. |
| 5. Hòa mờ | Dòng 174–197 lấy một cặp ảnh cố định cho từng vùng hòa mờ, chỉ thay đổi trọng số. Hồ sơ 18 yêu cầu duy trì chuyển động hai lớp. | Dựng phần chồng lấn có chuyển động. Xem đầu, giữa và cuối mỗi điểm nối. |
| 6. Kiểm định tự động | `.github/workflows/pvm-ci.yml` chỉ chạy hai template và có `|| true` ở cả hai lệnh. | Bỏ nuốt lỗi, thêm dự án thật vào CI, kiểm tra mã thoát với dự án thử có lỗi. |

## Phạm vi kiểm định Blender

Số lời gọi trực tiếp tìm được bằng phân tích cú pháp Python. Một lời gọi có thể kiểm tra nhiều đối tượng. Các số này không chứng minh kết quả chạy từng cảnh.

| Act V8.4 | P1 tiếp đất | P2 giải phẫu | P3 va chạm hoặc hướng | P4 mật độ | P5 camera |
|---|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 1 | 0 |
| 2 | 0 | 0 | 0 | 1 | 0 |
| 3 | 0 | 0 | 0 | 1 | 0 |
| 4 | 0 | 1 | 0 | 3 | 0 |
| 5 | 1 | 1 | 0 | 5 | 0 |
| 6 | 0 | 2 | 0 | 3 | 0 |

Có 6 Act V9 riêng. Ví dụ `act2_v9_full.py` dòng 642–650 in cảnh báo khi có lỗi. Skill vẫn chỉ định V8.4. Chưa chạy lại toàn bộ Blender hoặc duyệt ảnh 1:1.

## Remotion và công cụ

- 28/28 bài kiểm thử đạt. TypeScript đạt cả 3 thư mục có tsconfig. `s06_fake_tree` chỉ có timeline.ts nên không được tính.
- Chạy nghiêm ngặt với VIDEO tương ứng. Template ngắn đạt, template dài đạt khi đặt PVM_FORMAT=long. Nếu bỏ biến định dạng, template dài sinh 133 cảnh báo. Benchmark 07 có 0 lỗi chặn, 0 miễn trừ và 50 lần EDGE của soldier_sapper trong khoảng f622–720.
- Không đặt VIDEO thì `tools/run_gates.cjs:5` chọn 03_piggly_wiggly_vi đã mất, trong khi `remotion.config.ts:13` chọn 07_fake_tree_benchmark. Nên dùng chung cấu hình.
- Trên Windows, `npm.cmd run still:full -- --help` lỗi vì cú pháp gán biến kiểu Unix. `preview:full` có cùng cú pháp. Có thể đặt `$env:REMOTION_LOOK='full'` rồi dùng lệnh thường.
- Beerwerd tại commit aecb50e có ba tệp sửa cục bộ gồm measure.py, patterns.py, transcribe.py. Bản commit chưa hỗ trợ --language vi. Trong bản cục bộ, measure.py ghi summary.json trước khi gán language và chỉ ghi lại khi phiên âm. Cần giữ thay đổi trong phiên bản tái lập được và kiểm thử cả hai chế độ. Python đang dùng thiếu openai-whisper.

## Tài liệu và dữ liệu

Hai bản SKILL.md chính trùng SHA-256. Có đủ tài liệu 00–18 và 6 tệp quy định PVM. Bảy báo cáo Mromidev và CONTEXT trùng bản kit-reports sau chuẩn hóa xuống dòng. Bảng 17 có sáu cặp ghép theo tiêu đề, chưa xác nhận bằng mã ở cả hai kho. Giữ riêng mẫu Beerwerd và Mromidev. Rick-style-short được đánh dấu legacy. Kiểm tra cú pháp 65 tệp Python trong tools, blender và v6_full_movie không thấy lỗi. Máy có Blender 5.3.1.

## Đo trên bản V8.4 hiện có

FFprobe và inspect_render.py xác nhận H.264, AAC, 540 × 960, 30 fps, 66,667 giây, 2.000 frame. Âm lượng tích hợp −14,17 LUFS, đỉnh thật −2,40 dBTP, LRA 1,90 LU. Dùng 16 mốc bắt đầu đoạn theo trình ghép, gồm 14 vùng hòa mờ và một cắt thẳng theo thiết kế. Con số 20 trong bộ so ảnh là số keyframe đối chiếu.

## Lỗi hình học xác nhận trên benchmark Remotion 07

![Khung 670 của cảnh xưởng](RICKS_CLIPS_AUDIT_2026-12-15_f670.png)

Khung 670 dựng mới ở nửa kích thước Preview. Mặt người bên phải bị cắt. Đây là nhân vật phụ nên check_framing.ts dòng 123–130 báo EDGE, khác với lỗi CROP của chủ thể chính. Xem lại bố cục cảnh s08_workshop_cast.

**Thân cây cách sàn khoảng 0,404 đơn vị cảnh.** Đã đọc 46.112 đỉnh từ bộ đệm glTF. Trục X trải từ −1,924417 đến 2,126947. PolyModel.tsx căn tâm X và đáy Y trước khi set.tsx dòng 264–265 xoay 90 độ quanh Z. Lúc đó trục X trở thành chiều đứng. Với chiều cao truyền vào 3,5 ở dòng 402, đáy mới nằm tại 3,5 × 0,48 − (2,126947 + 1,924417) × 3,5 × 0,18 / 2 = 0,40382. Mặt sàn tại Y = 0. Cần căn đáy sau khi xoay và kiểm tra khoảng cách của hình học thật với sàn trong các cảnh dùng chung RealDeadTree.

## Đối chiếu Beerwerd trên toàn bộ MP4 V8.4

Đo 1.600 khung theo lưới 24 fps, chỉ định 16 mốc theo trình ghép, không phiên âm. Có 21/24 chỉ số nằm trong dải 10 video mẫu và 12/21 quy luật đo được đạt. Không quy đổi thành phần trăm giống phong cách. Âm thanh tham chiếu khiến kết quả âm lượng không đại diện cho quy trình giọng Việt.

| Chỉ số | Bản đo | Dải hoặc tỷ lệ tham chiếu |
|---|---:|---:|
| Độ sáng trung bình | 142 | 60–129 |
| Chi tiết ảnh | 235 | 527–2.499 |
| Vùng sáng | 238 | 178–232 |
| Điểm nối có chuyển động cả hai phía theo P030 | 7% | 80% |

Ưu tiên kiểm tra chuyển động quanh điểm nối, sau đó xem chi tiết ở 42,2 giây và độ sáng ở 40,8 giây. Bộ dò gắn nhãn hòa mờ cho cả 15 điểm nối, khác thiết kế tại f1268. Đo trực tiếp từng cặp khung quanh f1268 cho thấy mức chênh sáng tăng từ 18,225 lên 86,835 rồi giảm xuống 0,746, phù hợp với cú cắt thẳng trong mã. Trạng thái language bị thiếu trong summary.json dù đầu ra màn hình có vi. Beerwerd không chấm phụ đề hay hình họa nhân vật. Chưa duyệt thủ công toàn bộ các cảnh có tiếng và tắt tiếng.

# Theo dõi 59 xung đột của bộ tham chiếu

Bảng này giữ mã đối chiếu từ hai checklist nghiên cứu. Trạng thái ghi mức xử lý hiện có. Các số đo từ video nguồn giữ phạm vi mẫu của nghiên cứu.

| Mã | Kết luận cần đối chiếu | Tiến độ |
|---|---|---|
| C-1 | CHỐT: F03 + Beerwerd thắng; playbook:20 sai. | Đã đồng bộ số điểm nối và ngoại lệ trong tài liệu hướng dẫn chính |
| C-2 | CHỐT: phe ASL thắng. | Đã chuẩn hóa phép tính |
| C-3 | CHỐT: phe F03 thắng; 27% của rick-style-short không so được. | Đã ghi rõ khác biệt phương pháp |
| C-4 | CHỐT: look phẳng thắng tuyệt đối; quarantine PBR. | Đã chốt toon cách điệu |
| C-5 | CHỐT: bác "100% Blender EEVEE"; giữ 2 engine có vai trò rõ. | Đã đồng bộ vai trò của Remotion và Blender trong tài liệu hướng dẫn chính |
| C-6 | CHỐT: theo mode — toon False, PBR True; AO post-chain bật + skip mặt trắng. | Đã chốt cấu hình theo chế độ |
| C-7 | CHỐT: viền mực thắng cho route toon; lệnh cấm chỉ đúng cho route PBR. | Đã đối chiếu & đồng bộ trong `10_RICKSCLIPS_PLAYBOOK.md`, `09_BLENDER_EEVEE_PIPELINE.md`, `a_lib.py` |
| C-8 | CHỐT: 56–66s làm mục tiêu; thêm format ngắn và dài. | Đã ghi mốc linh hoạt |
| C-9 | CHỐT: 1 giọng duy nhất cho chuẩn Ricks. | Cần đối chiếu thêm trong mã nguồn hoặc bản dựng |
| C-10 | Hai lớp hình cần chuyển động trong vùng hòa mờ khi đối chiếu mẫu P039. | Ba điểm nối của video 03 tiếp tục máy quay và thời gian hoạt ảnh của cảnh trước trong lúc cảnh sau chạy. Đối chiếu trực tiếp với mẫu P039 vẫn là bước đo riêng |
| C-11 | CHỐT: 30fps thắng. | Đã đối chiếu dữ liệu nguồn |
| C-12 | CHỐT: -15 dB. | Đã phân biệt mức âm lượng tổng và chênh nhạc nền |
| C-13 | Mốc đỉnh vận tốc 40% của Finn và kết luận giảm tốc ngay đầu trong `STYLE_BIBLE.md` có phạm vi khác với báo cáo `motion.md`. Phép đo dưới mức một điểm ảnh của Mromidev cho thấy 62% đợt chuyển động được phân loại là đối xứng. | Dùng tăng và giảm tốc êm làm điểm xuất phát, chỉnh theo chức năng cảnh. Chưa đo lại đường vận tốc của các video đã xuất |
| C-14 | Phân biệt kit sản xuất và bộ legacy. | Đánh dấu `rick-style-short/` là legacy. Giữ toàn bộ thư mục Salted Cows |
| C-15 | Cập nhật hướng dẫn và điểm tìm skill. | Skill chính có mục tra cứu ở `.agents/skills/animated-shorts-kit/` |
| C-16 | CHỐT: đơn vị âm tiết/giây, ~4,9 âm tiết/giây. | Có phép ước tính âm tiết cho tiếng Việt |
| C-17 | F03 "~1 hard cut/video, ASL 4,2s" đã CŨ với video Nov–Dec 2026 (HIGH) | Đã đưa ngoại lệ vào chuẩn tham chiếu |
| C-18 | Dissolve có HAI họ; repo chỉ ghi họ nhanh (HIGH) | Đã thêm ba thời lượng đề xuất và kiểm tra điểm nối |
| C-19 | Tỷ lệ máy quay chuyển động thay đổi theo mẫu và ngưỡng đo. Mromidev ghi trung vị 65% với ngưỡng từ 2 điểm ảnh mỗi khung ở chiều rộng 720 điểm ảnh và 30 khung hình mỗi giây. | Đã ghi riêng các phép đo trong chuẩn tham chiếu. Dùng cùng ngưỡng khi so bản dựng và mẫu |
| C-20 | "DOF ~1/3 thời lượng" sai nếu hiểu DOF = blur ống kính (MEDIUM) | Đã phân biệt hai mẫu đo độ mờ và bỏ tỷ lệ bắt buộc trong hướng dẫn đang dùng |
| C-21 | Luật đầu H/W 0,97–1,08 (F04) sai so với số đo (MEDIUM) | Đã phân biệt tỷ lệ 1,0–1,15 đo trên 12 khung với hệ số tạo đường bao trong mã |
| C-22 | Mỗi video có 1 "chiêu" transition riêng — repo không dạy chiêu nào (MEDIUM) | Đã bổ sung ba mẫu điểm nối theo nội dung. Chưa kiểm chứng từng mẫu bằng bản dựng |
| C-23 | Workflow repo nhấn mạnh tái dùng kits grocery/downtown; Ricks dựng set custom từng video (MEDIUM) | Đã ghi rõ phần có thể dùng lại và phần cần dựng riêng theo địa điểm |
| C-24 | Wipe tồn tại trong Ricks (1 lần, video đầu tiên) nhưng Beerwerd nói không có; wipe của repo khác loại (LOW) | Đã đối chiếu dòng V01 trong CSV. Hiệu ứng mây bụi che khung được phân vào nhóm khác |
| C-25 | "Số cut máy là trần trên" SAI: máy đếm cut sai cả hai chiều (HIGH) | Đã yêu cầu đối chiếu theo cùng cách phân loại |
| C-26 | FULL_STUDY §4.2 gán nhầm số đầu 24–26% sang close-up (MEDIUM) | Đã thống nhất phép đo chiều rộng mặt và bao đầu. Chưa xác minh lại nguồn của mốc 24–26% |
| C-27 | Nhịp cắt mặc định. | Chủ dự án chốt 0–2 hard cut, cảnh trung bình khoảng 4 giây, tăng nhịp ở cao trào và dùng mốc easing 40% |
| C-28 | Bảng duration và tổng lượt xem của playbook. | Đồng bộ số đếm theo nhóm thời lượng và 492.124.974 lượt xem theo checklist ngày 12/12/2026 |
| C-29 | Bảng SINGLE trong camera.ts đặt đầu quá to so với số đo Ricks (HIGH) | Khung 108 của video 03 đo được 30,4% chiều rộng phần mặt sáng với bộ tính bố cục mới |
| C-30 | Cổng hard cut. | Gate dùng cùng cue và mốc cắt đã khớp khung với renderer. Giới hạn 2 ở Short theo profile mặc định và 7 khi khai báo nhịp cao trào |
| C-31 | DOF cInf thực tế thấp hơn số chốt + bật mọi shot (MEDIUM) | Đã giới hạn độ mờ theo cỡ cảnh ở video 03. Chưa đo lại toàn bộ cảnh |
| C-32 | Viền caption trong code dày gấp 2–4 lần số đo (MEDIUM) | Đã đồng bộ hướng dẫn viền phụ đề với thông số trong mã. Chưa đo độ dày trên ảnh |
| C-33 | ASS MarginV=420 đặt caption thấp hơn đáp án chốt pass 3 (MEDIUM) | Đã đồng bộ hướng dẫn lề tệp ASS với mã. Chưa đo vị trí chữ trên ảnh ASS |
| C-34 | Độ dày viền nhân vật. | Giảm nét chính xuống 0,011 m ở Lite và Full. Cần đo lại độ dày theo điểm ảnh |
| C-35 | Quy tắc "dài >70s → tụt view" bị dữ liệu đo được bác (MEDIUM) | Đã bỏ suy luận video trên 70 giây tụt lượt xem khỏi hướng dẫn bắt buộc |
| C-36 | Cùng một size, mặt render ra to nhỏ khác nhau tùy mũ nhân vật (HIGH) | Bố cục cận của bộ thông số tham chiếu dựa trên mặt. Chiều cao mũ vẫn dùng để chừa khoảng trống phía trên |
| C-37 | Thời lượng video 05. | Giữ timeline 24,45 giây của tác giả theo bản tổng hợp 13/12. Thời lượng kể chuyện cần được duyệt trước khi xuất lại. Bản có tiếng thiếu `public/05_sep_nho_5_phut/voice.wav` |
| C-38 | Các bản cũ dùng quá nhiều hard cut. | Đã khai báo hòa mờ cho 02–06 và template Short. Các chương l01 và v2 còn cần duyệt điểm nối từng bản |
| C-39 | Tần suất MCU và chiều rộng mặt. | Video 05 chuyển phần lớn khóa máy sang MS. Hai ảnh kiểm từ bản thử trước đo được 30,09% và 24,72% chiều rộng mặt sáng ở gần khung nguồn 135 và 330. Các khung khác còn cần rà bằng ảnh |
| C-40 | bloom threshold 0,92 < 1,0 (LOW). LOOK_BLOOM mặc định (non-V4) = {intensity 0,33, threshold 0,92, smoothing 0,25, radius 0,75} (look.ts) vs mromidev: threshold 1,0, intensity 0,5, radius 0,6, levels 6 (levels 6 ✓ trong Video.tsx). Mặt trắng ~0,93–0,97 vượt ngưỡng 0,92 → mặt bloom nhẹ; comment trong code tự nhận đã cải thiện 0,82→0,92 ("bloom only on real highlights") nhưng vẫn chưa tới 1,0. Still §18.1 không thấy halo rõ trên mặt → tác động thị giác nhỏ, nhưng là lệch khỏi số đo. | Đã áp dụng cấu hình ánh sáng phản chiếu đề xuất ở video 03 |
| C-41 | grain BẬT 0,035 trong khi đáp án chốt "grain tắt" (LOW). LOOK_NOISE = 0,035 (look.ts) → NoiseEffect overlay trong Video.tsx (n.blendMode.opacity.value = LOOK_NOISE). Đáp án chốt: mromidev "grain tắt", checklist §9 "Không grain", Beerwerd P119–P123 "không grain/lens artefact/shake". 3,5% là nhẹ nhưng grain đang bật trên mọi frame. (Lưu ý riêng, không phải xung đột: multisampling={8} vs mromidev MSAA 4 — hướng mịn hơn, không phải lỗi look.) | Đã tắt hạt nhiễu trên bản kiểm tra video 03 |
| C-42 | grade ngày live gần như identity ở midtone; curve fitted khớp số đo Ricks thì nằm chết trong code (MEDIUM). LOOK_GRADE.day (live, look.ts, non-V5) ky = [0,0, 0,1, 0,25, 0,5, 0,76, 0,905, 0,985] tại KX = [0, 0,1, 0,25, 0,5, 0,75, 0,9, 1] (ink.ts:539) → ánh xạ input 0,436 → ~0,436 (identity), 0,78 → ~0,789. Trong khi GRADE_DAY trong ink.ts:561 (ghi "fitted by scripts/fit2.py") ky = [0,0345, 0,1828, 0,3812, 0,6605, 0,8814, 0,9631, 1] → 0,436 → ~0,589 và 0,78 → ~0,898, khớp gần đúng số đo mromidev (ngày median Y' 0,436→0,577; p99 0,78→0,89). ink.ts GRADE_DAY/GRADE_GOLDEN không file nào import; Video.tsx:132 local GRADE = GRADE_DAY cũng không dùng (chỉ GRADE_NIGHT local được dùng làm blend target ở :149; GradeEffect dựng ở :140 với LOOK_GRADE.day). Đo trên still render thật (§18.1): luma median 0,527 vs mục tiêu 0,577 (thấp 0,05), p99 0,941 vs 0,89; colourfulness 86,9 vs ~86 ✓ (saturation đúng — chỉ thiếu lift luma). Tint shadow live cũng yếu hơn fitted (tintS Cr +0,01 vs +0,041) — cùng nguyên nhân. | Cần đối chiếu thêm trong mã nguồn hoặc bản dựng |
| C-43 | Solver không tính SHAPES w/jaw: mặt render to hơn công thức C-29/C-39, cùng size vẫn khác nhau theo nhân vật dù không đội mũ (HIGH) | Đã lấy biên mặt từ cùng đường bao có chiều rộng và hàm mà phần vẽ sử dụng. Đã xuất thử ở video 03 |
| C-44 | Tốc độ lời dẫn tiếng Anh của video 02. | Hệ số phát 0,86 quy đổi 4,33 xuống khoảng 3,72 từ/giây. Cần nghe bản có tiếng |
| C-45 | Phân phối độ dài phụ đề. | 02–06 dùng chủ yếu cụm một mục. Giữ tên riêng, số kèm đơn vị và cụm tác giả đánh dấu. Công cụ tạo timeline mới ưu tiên một mục |
| C-46 | Lệnh cấm "giải thích sách giáo khoa <40s" dựa trên chẩn đoán sai: CJ và _sUAX KHÔNG phải kiểu sách giáo khoa. | Đã thay lệnh cấm giải thích bằng hướng dẫn minh họa cơ chế. Chưa thử định dạng trên video mới |
| C-47 | Quy tắc "câu 8–16 từ" quá hẹp: câu Ricks trải 3–24 từ, chỉ 58% nằm trong khoảng. | Đã ghi 8–16 đơn vị cách trắng là gợi ý, có chỗ cho câu ngắn và dài |
| C-48 | Title Test và video giải thích cơ chế. | Quy tắc xuất bản cho phép mẫu tiêu đề này khi kịch bản có cơ chế và diễn biến cụ thể |
| C-49 | Tỷ lệ DOF trong quy tắc bối cảnh. | Quy tắc dùng haze và bố cục ba lớp mặc định. Dành DOF ống kính cho cận hoặc macro |
| C-50 | ASS caption có pop-in scale 94→100%/70ms mỗi chunk, ngược đáp án "hard swap" + ngược đường in-engine (LOW) | Đã bỏ hiệu ứng phóng chữ trong ASS |
| C-51 | estimate_timeline.py mặc định 6,1 âm tiết/giây, nhanh hơn giọng Việt đã chốt ~20% (LOW) | Công cụ mặc định 4,9 âm tiết mỗi giây cho tiếng Việt. Đã thử tiếng Anh và tốc độ chỉ định |
| C-52 | S4 và số bối cảnh. | Một bối cảnh là hợp lệ. Stage của 02–06 khai báo địa điểm đang dựng |
| C-53 | Halo phát sáng sau lưng mọi nhân vật, luôn bật, không có trong Ricks (MEDIUM) | Đã tắt quầng sáng sau nhân vật ở video 03 |
| C-54 | Mắt 'wide'/'dot' có chấm catchlight trắng, ngược luật "không catchlight" (MEDIUM) | Đã sửa hai chế độ nhân vật |
| C-55 | Cel band trên mặt làm vành mặt tối hơn rim Ricks ~2 lần (LOW) | Đã làm nhạt dải bóng viền ở chế độ Lite. Chế độ Full giữ cơ chế ánh sáng riêng |
| C-56 | Miệng flap 10Hz khi nói, ngược luật "không đổi miệng theo lời thoại" (LOW) | Đã bỏ vòng lặp miệng khi dẫn chuyện. Mẫu P151 có chuyển miệng ở lời nhân vật trong cảnh, phần này còn cần kiểm chứng |
| C-57 | Lớp phủ có chức năng kể chuyện. | S7 chấp nhận `Dashcam`, `MapOverlay` và `TunnelVision`. Các lớp phủ khác ngoài danh sách vẫn bị chặn |
| C-58 | Trong mẫu CJ, tổ hợp bố cục ghi nhận 29–35%. | S4 Short cảnh báo ở trên 40% thời lượng |
| C-59 | Vật kể chuyện nhỏ có thể rõ ở dưới 12% chiều cao. | S2 Short cảnh báo dưới 5%. S1 vẫn là lỗi chặn khi chủ thể bắt buộc thiếu tỷ lệ hiện diện |

## Kiểm chứng đầu ra

- Blender 5.3.1 xác nhận toon chạy với Fast GI tắt và viền 3,4. Nhánh `--pbr` chạy với Fast GI bật và viền 0. Cả hai dùng thư mục khung riêng để có thể chạy tiếp theo từng mode.
- Các video 02–06 có hai hard cut mỗi bản và không có lỗi thời gian cue. Kiểm tra khung hình 02, 04, 05 và 06 sau khi chỉnh máy chỉ còn cảnh báo `EDGE`.
- Cả năm video 02–06 có bản nháp `beats.json` khớp khóa cảnh và thời điểm trong timeline. Các bản nháp đang chờ duyệt. Các chương l01 và v2 cần rà từng bản trước khi chuyển sang cấu hình nhịp mới.
- FFmpeg đo stem Việt `v2_s02_broken_window` được giọng −14,67 LUFS và bed gồm nhạc lẫn SFX −18,15 LUFS, chênh 3,48 LU. Chạy riêng nhánh nhạc `deep_psych` qua `build_bed` với cùng stem giọng và cấu hình ducking được −39,78 LUFS, chênh 25,11 LU. Đây là phép tái tạo nhạc riêng. Bed lưu sẵn có true peak +0,22 dBTP. Cần stem nhạc riêng từ lần xuất gốc để xác nhận tỉ lệ BGM của bản phát hành.
- Beerwerd chạy được bằng `E:/Ommivoice/.venv/Scripts/python.exe`. Chạy `compare.py` với `-X utf8` trên Windows. Bản kiểm video 03 đã lưu có 18/24 chỉ số trong dải tham chiếu. Ba chênh lệch lớn nhất ở phép đo này là số hình mới mỗi giây, độ rực màu và độ nét. Mẫu là bản xem thử 270 × 480 từ trước đợt sửa, vì vậy cần bản xuất mới ở độ phân giải đích để kết luận độ nét và chấm cuối. Báo cáo ở `code/out/phase0-beerwerd-video03/report.md` tính từ `animated-shorts-kit`. Lượt này chưa có bản chép lời Whisper.

## Đối chiếu bản tổng hợp 13/12 khi hoãn render

| Phase | Bằng chứng tại repo |
|---|---|
| 0 | Bốn quyết định đã duyệt vẫn áp dụng. |
| 1 | Hai bản skill có cùng SHA-256. Đối chiếu nguyên văn F07, G01, G10 và G11 với `finn-x-blender-mcp.md`. Quy trình R có shot brief cho video 03. Bằng chứng Beerwerd và hòa mờ dùng đầu ra đã có. |
| 2 | Bổ sung 29 beat nháp cho 02, 04, 05, 06. Kiểm cấu trúc cho cả năm video 02–06. Video 05 phát theo timeline tác giả. |
| 3 | Hoãn vòng dựng và đo lại theo yêu cầu. |
| 4 | Kiểm tra mã xác nhận 19/19 ID có thiết kế `LOOKS` và `SHAPES` ở cả Lite và Full. Video 04 dùng `sonha`, `phap`, `tho_vn`. Video 05 dùng `hung`, `lan_anh`, `sep`. Video 06 dùng `buoi`, `phap`, `tho_vn`, `bac_tu`, `co_lan`. Đối chiếu ngoại hình bằng contact sheet ở vòng render sau. |

`npm run gates` với `PVM_STRICT_STORY=1` trên các bản nháp cho thấy những điểm cần xử lý sau khi duyệt phân cảnh.

| Video | Lỗi chặn | Điểm cần xử lý |
|---|---:|---|
| 02 | 11 | Lọ mứt thiếu dữ liệu nhìn thấy, một đối thủ xuất hiện 56% cảnh cười nhạo, vùng phụ đề chồng cửa xoay trong 71% beat `ripout`, cùng các lỗi S3/S9 và trạng thái duyệt. |
| 03 | 1 | Trạng thái duyệt phân cảnh. |
| 04 | 9 | Kiểm cảnh cần thấy xe đạp và sơn trong xưởng, cùng các lỗi S3/S9 và trạng thái duyệt. Hộp sơn trưng bày ngoài phố đã qua S1. |
| 05 | 1 | Trạng thái duyệt phân cảnh. Ly cà phê đã qua S1 sau khi nối hình học vào kiểm định. |
| 06 | 12 | Kiểm các cảnh cần thấy ba tàu thuê, khẩu hiệu, Bình Chuẩn và Bạch Thái Bưởi, cùng các lỗi S3/S9 và trạng thái duyệt. |


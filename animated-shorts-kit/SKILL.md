---
name: animated-shorts-kit
description: Dựng và kiểm định video kể chuyện tiếng Việt cho kênh PVM. Dùng khi nghiên cứu phong cách Ricks Clips, viết kịch bản, làm phân cảnh, dựng hình bằng Three.js, Remotion hoặc Blender, tạo giọng đọc, làm phụ đề và kiểm tra trước khi xuất video ngắn hoặc dài.
---

# Bộ công cụ dựng video kể chuyện tiếng Việt của PVM

> Bản chính ở `animated-shorts-kit/SKILL.md`. Giữ bản ở `.agents/skills/animated-shorts-kit/SKILL.md` đồng bộ. Các đường dẫn dưới đây lấy `animated-shorts-kit/` làm mốc.

Thư mục chính của dự án PVM là `E:\Animation\animated-shorts-kit`. Có **2 nhánh dựng hình chuẩn**:
- **Nhánh chất lượng cao nhất — V8.4 Studio Cinema (`Blender 5.3 Cycles RTX OPTIX`, tại `code/v6_full_movie/`):** Dùng cho mọi video hero Việt Nam đòi hỏi chất lượng đồ họa/ánh sáng/diễn xuất đỉnh cao nhất: nhân vật **Hybrid-3D Real-Lit (`Principled BSDF`)** cầm đạo cụ thật qua World-Space Grip IK, **0% film grain (`OpenImageDenoise ACCURATE + fixed seed=0`)**, **0% lip-sync**, đạo diễn `SmartRicksCamera` + `WordSyncActionDirector`, hiệu ứng khói lửa thể tích cục bộ 3 lớp, địa hình & bối cảnh 3 lớp giàu chi tiết (CC0 Poly Haven + kiến trúc Việt Nam) và bắt buộc qua đủ **5 cổng tự động (`P1..P5`) + duyệt keyframe 1080p 1:1** trước khi render full 30fps (đọc `reference/11_RICKS_MASTER_CRAFT_BIBLE.md` mục 12–15 và `../.agents/rules/pvm-version-upgrade-loop.md`).
- **Nhánh dựng nhanh — Three.js và Remotion (`code/src/`):** Nhân vật 2D trong không gian 3D cách điệu nhẹ; chọn hồ sơ áp dụng tại [hồ sơ áp dụng](references/18_RICKS_REFERENCE_PROFILE.md) và [chuẩn số đo](references/14_RICKS_REFERENCE_BASELINE.md). Thư mục `rick-style-short` chỉ lưu quy trình legacy tham khảo.

Dùng nhân vật 2D nhìn thẳng ống kính, bối cảnh 3D low-poly và mảng màu phẳng. Dùng một giọng dẫn tiếng Việt chuẩn Bắc và phụ đề 1–3 từ mỗi lần, giữ liền tên riêng và cụm nghĩa. Blender toon tắt GTAO hoặc Fast GI tùy phiên bản. Chỉ bật trong nhánh `--pbr`. AO hậu kỳ của Remotion có bộ lọc bảo vệ mặt trắng. Bộ tài liệu theo quy trình nằm ở `references/01_WORKFLOW.md` đến `references/08_PREMIUM_LIGHT.md`. Dữ liệu đo Beerwerd nằm ở `code/tools/ricks-clips-checker/research/`.

Áp dụng yêu cầu đã chốt của chủ dự án và các điều kiện an toàn, bản quyền, duyệt, kiểm định, xuất bản trong `../.agents/rules/`. Với lựa chọn hình ảnh của nhánh cách điệu, tra [quy tắc áp dụng trong dự án](references/18_RICKS_REFERENCE_PROFILE.md#quy-tắc-áp-dụng-trong-dự-án) để xử lý những chỉ dẫn cũ về Blender chân thực, tỷ lệ làm mờ, số điểm cắt và tỷ lệ máy quay chuyển động. Tra [bảng xung đột](references/15_RICKS_REFERENCE_AUDIT.md) để biết phần còn cần kiểm chứng.

Khi đối chiếu Ricks Clips, đọc phần **Cách dùng nghiên cứu Mromidev** trong hồ sơ áp dụng. Dùng báo cáo chuyên đề để kiểm tra kết luận của `STYLE_BIBLE.md`. Lấy số đo theo đúng mẫu và thử công thức dựng trên cảnh PVM. Giữ quy trình giọng đọc tiếng Việt, phụ đề theo cụm nghĩa và khổ xuất hiện hành của PVM khi tham khảo video cây cầu.

| Công việc | Tài liệu |
|---|---|
| Chuẩn bị video | `references/00_METHOD.md`, `references/01_WORKFLOW.md` |
| Xây dựng câu chuyện | `references/02_STORY_FORMULA.md`, `references/10_RICKSCLIPS_PLAYBOOK.md`, `../.agents/rules/pvm-content-safety.md` |
| Máy quay và nhân vật | `references/18_RICKS_REFERENCE_PROFILE.md`, `references/03_CAMERA_GRAMMAR.md`, `references/04_SHAPE_GUIDE.md` |
| Kiểm tra khi tắt tiếng | `references/05_AGENT_TEAM.md` |
| Kiểm tra trước khi xuất video | `references/06_CHECKS.md`, `../.agents/rules/pvm-production.md`, `../.agents/rules/pvm-version-upgrade-loop.md` |
| Ánh sáng và bối cảnh | `references/07_BASIC_LIGHT.md`, `references/08_PREMIUM_LIGHT.md`, `reference/mromidev-repo/references/reports/`, `../.agents/rules/pvm-environment-quality.md` |
| Blender | `references/09_BLENDER_EEVEE_PIPELINE.md`, `references/11_BLENDER_PLAYBOOK.md`, `references/12_GUIDES.md`, `reference/11_RICKS_MASTER_CRAFT_BIBLE.md` |
| Bản đồ và sơ đồ | `references/13_BERLIFIED_STYLE1.md` |
| Phong cách và xuất bản | `../.agents/rules/pvm-style.md`, `../.agents/rules/pvm-publishing.md` |

Đọc [bố cục kể chuyện và kiểm tra bản dựng](references/16_PRODUCTION_QA.md) để chọn kiểu mở chuyện, mô tả vật liệu và xử lý mâu thuẫn giữa tài liệu.

## Quy trình

1. Kiểm chứng dữ kiện. Ghi nguồn trong `sources.md` cho nội dung lịch sử, người thật, khoa học và thời sự.
2. Chọn mẫu tham chiếu gần với câu chuyện theo loại hành động, bố cục và nhịp dựng. Ghi mã video, thời điểm, phép đo và lý do chọn. Chuẩn bị ba đến năm câu mở, chọn câu đưa người xem vào hành động sớm, rồi viết lời dẫn có dấu `|` phân cụm nghĩa. Áp dụng quy trình duyệt kịch bản trước khi làm giọng đọc.
3. Lập `beats.json` với sự kiện, nơi chốn, thời điểm, vật cần thấy, hành động, cỡ cảnh, máy quay, chi tiết cần tránh và ý nghĩa khi tắt tiếng. Ghi nhận trạng thái duyệt theo thực tế.
4. Tạo giọng đọc bằng `code/tools/pvm_voice.py`. Giữ liền tên riêng, từ ghép và số đi cùng đơn vị trong phụ đề.
5. Bắt đầu từ `code/src/videos/_template_short/` hoặc `code/src/videos/_template_long/`. Kiểm kê tài sản trong `CATALOG.md`, ghi nguồn và giấy phép cho tài sản ngoài.
6. Đặt biến `VIDEO` theo dự án đang dựng. Dựng khung hình giữa từng cảnh và một dải khung hình quanh điểm nối. Đo theo cùng kích thước với nguồn tham chiếu. Chạy kiểm tra kiểu dữ liệu và `npm run gates` ở chế độ nghiêm ngặt. Rà cảnh báo S2 và S4 bằng hình. Xử lý lỗi chặn trước khi xuất video đủ điều kiện phát hành.
7. Xem bản dựng có tiếng rồi tắt tiếng để xác nhận chủ thể, hành động và kết quả vẫn đọc được. Kiểm tra phụ đề trên màn hình nhỏ. Ở hòa mờ, kiểm tra hai lớp hình ở giữa điểm nối và ghi lớp hình nào còn chuyển động. Xem lại cảnh cận để phát hiện mũ, tay, vật tiền cảnh hoặc phụ đề che điểm nhìn.
8. Xuất video dọc 1080 × 1920 hoặc ngang 1920 × 1080. Tạo ảnh thu nhỏ 1280 × 720 khi cần. Tuân thủ quy trình xuất bản của dự án.

## Đo sau khi xuất video

Chạy Beerwerd với danh sách điểm nối theo giây và tham số `--language vi`. Dùng [hướng dẫn đối chiếu](references/18_RICKS_REFERENCE_PROFILE.md) để ghi kết quả. Kiểm tra phụ đề riêng vì Beerwerd bỏ qua phụ đề đã ghép vào hình. Nếu Beerwerd thiếu gói, dùng `code/tools/inspect_render.py` để đo định dạng, độ lớn âm thanh và độ thay đổi sáng. Ghi rõ đây là phép đo bổ sung.

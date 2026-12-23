# Tra cứu chi tiết cho PVM

## Điểm vào duy nhất cho tập 3D mới

Dùng [PVM Studio Engine V25](code/pvm_engine/V25.md) qua `pvm.py flow`. Mặc định dùng Blender Cycles toon và `director: true`. Lập kế hoạch, xem khung chính rồi duyệt chuyển động không tiếng. Chỉ xử lý voice và phụ đề nếu người dùng yêu cầu. Dự án cũ giữ mã dựng và đầu ra riêng. Nhánh B Three.js/Remotion dùng cho bản đồ, sơ đồ hoặc khi được chọn rõ ràng. PBR là tùy chọn.

Với tập mới, dùng hồ sơ mặc định v25. Khai báo người phản ứng bằng `react` khi có vật rơi, kiểm tra quỹ đạo mũ trong `accessories.json` và giao cắt đầu với đạo cụ trong `prop-clearance.json`. Sửa lỗi dùng chung trong engine và thêm kiểm thử trên cảnh khác trước khi coi là đã khắc phục cho những tập sau.

Đọc [V18](code/pvm_engine/V18.md) khi đổi vai, chỉnh dáng đi, độ lệch mặt theo góc máy hoặc cần sa bàn GPU. Dùng performance.json cho trượt chân và đường máy, portrait.json để xem vùng sáng trên mặt. Sa bàn có phạm vi kiểm định riêng.

V25 dùng chung [kiểm định hình](code/pvm_engine/V17.md) trong luồng trên. Khi soạn tập mới, mô tả rõ chân trụ và vật cản quan trọng theo [mẫu kiểm tra](code/pvm_engine/examples/inspection17.json). Sau proof, xem contacts.json từng cảnh. Sau visual, đọc quality.json, motion.json và các dải ảnh nửa giây. Phân biệt lỗi chặn dựng, cảnh báo cần xem và phần chưa có bằng chứng. Chỉ đánh giá độ giống khi đã xem hình và chuyển động.

Đọc [đạo diễn](code/pvm_engine/DIRECTOR.md), [hợp đồng dữ liệu](code/pvm_engine/FLOW.md), [duyệt hình](code/pvm_engine/VISUAL.md). Xem [cảnh rừng có tương tác](code/pvm_engine/examples/impact25.json) và [mẫu nhiều cảnh](code/pvm_engine/examples/story.json). Với Antigravity dùng [danh mục cảnh](code/pvm_engine/examples/v15_library.json) để chọn đoạn nghiên cứu. Dùng mã nguồn Antigravity tại chỗ. Không chạy các script ghép phim cũ khi làm việc qua flow.

Với cảnh người đi bộ, xem [mẫu đi bộ V15.2](code/pvm_engine/examples/walk151.json) và mục dáng đi trong [V15](code/pvm_engine/V15.md). Dùng kiểm tra cổ chân trên rig sau proof, sau đó so chuyển động và màu của đoạn visual ở tốc độ thật.

Khi thiết kế bối cảnh, đọc [Dàn cảnh theo câu chuyện](code/pvm_engine/BACKDROP.md). Trước khi thêm chi tiết, ghi điều khán giả cần nhận ra ở hậu cảnh, thời điểm nhận ra, phản ứng của nhân vật và thứ còn lại khi sự kiện kết thúc. Kiểm tra bằng khung hình trước, trong và sau sự kiện. Xem [mẫu đường tàu](code/pvm_engine/examples/railway153.json) khi cần một hành động ở xa dẫn đến phản ứng gần.

Với phố làng có vai phụ, dùng [mẫu chợ V15.4](code/pvm_engine/examples/market154.json). Chọn công việc phù hợp với địa điểm, kiểm tra độ rõ của tay và đạo cụ, sau đó chạy [kiểm tra tiếp xúc](code/tools/audit_market.py) theo hướng dẫn dàn cảnh. Không tự thêm quầy hàng hay người quét sân vào nơi không phù hợp.

Với hai vai chuyền đạo cụ, ưu tiên `transfer` trong [bài kiểm tra nhiều bối cảnh](code/pvm_engine/examples/studio16.json). Dùng thư viện mẫu cho vai, vật và bối cảnh tái sử dụng. Đối chiếu events.json với khung rời tay, đỉnh quỹ đạo và lúc bắt. Dùng framing nhóm khi cần thấy cả hai vai. Các tập cũ vẫn dùng được [pass_fruit](code/pvm_engine/examples/market155.json) và [chi tiết bậc cửa](code/pvm_engine/examples/porch155.json).

## Phong cách Ricks Clips cho cảnh mới (nhánh A)

Khi người dùng yêu cầu bám sát mẫu Ricks Clips, ưu tiên cấu hình sau. Giữ nguyên cảnh đã duyệt khi chưa có yêu cầu sửa.

**Chuẩn thị giác ưu tiên** là Short cụ thể do người dùng đưa. Với tập cây giả, xem bản cục bộ `reference/private-study/The Strangest Tree of World War I_1080p.mp4` ở giây 10, 34 và 65. Chọn rig 3D với mặt trắng sáng, bóng nhẹ sát cạnh, viền mực đậm, biểu cảm gọn và tay chân mảnh cong. Giữ mắt đọc được ở kích thước điện thoại, cho áo nhận sáng và bóng theo cảnh. Ưu tiên góc chính diện hoặc 3/4 khi kể bằng biểu cảm. Dùng góc ngang khi cần đọc hành động. So cả trong bối cảnh 9:16 trước khi kết luận về độ giống.

- **Hai vai chuẩn** dùng `from pvm_engine import reference_cast`, sau khi tạo ánh sáng gọi `ch = reference_cast.build("boss", "Director", light_state=light)` hoặc `reference_cast.build("doctor", "Medic", light_state=light)`. Dùng `cast_rig.schedule_face_transitions(ch, [(0, "deadpan")], 0, 60)` cho ông chủ, `neutral` cho bác sĩ. Có thể đặt `blink_frames=(15,16,17)`. Dùng `walk_reference` cho chuyển động. Đây là hai mẫu tỷ lệ, chọn đúng trang phục và vai cho câu chuyện khác. Cần giữ các PNG trong hai thư mục sheets ở gốc workspace.
- **Đi bộ khi máy quay đổi góc** ưu tiên `reference_cast.walking_take(ch, first, last, origin, camera_at, glance_at, period=26, stride=.21, phase=0.)` cho hai vai trên. Hàm `camera_at(frame)` trả vị trí máy theo tọa độ thế giới, `glance_at(frame)` trả góc quay và nghiêng đầu theo radian. Đầu, mắt, kính, ria và tóc cùng xoay, giữ chân trụ cố định. Khi đi đôi, lệch pha bước khoảng 0,3 chu kỳ và đặt mốc nhìn nhau lệch 10–14 frame. Kiểm tra viền cằm, khoảng mắt với kính, dáng chân và vật tiền cảnh ở cả hai đầu cú máy. Bản thử cầu gỗ dùng `code/pvm_engine/pier_walk.py` trong Blender (thêm `-- full` để xuất đủ 120 frame), sau đó chạy `python code/pvm_engine/pier_finish.py` để ghép tiếng và màu trong `code/out/pier_walk/`.
- **Môi trường** dùng `from pvm_engine import reference_fx as fx` trong Blender, chọn theo cảnh. Ví dụ `fx.water((0,0,0),0,90)`, `fx.rain((0,0,0),0,90)`, `fx.pour(origin_fn,target_fn,10,45)`, `fx.burst("splash",target_fn,12)`. Các hàm vị trí nhận frame và trả tọa độ thế giới. Có thể thay splash bằng dust, spark hoặc smoke. Kiểm tra điểm tiếp xúc theo từng frame, đặt âm thanh khớp hành động. Các hiệu ứng này dùng hoạt ảnh thủ tục.
- **Nhân vật chính** dùng `cast_rig.build_v12_char(..., reference_style=True)` để mở rộng khoảng mắt, nhấn lông mày và tăng bề ngang áo. Chỉ đặt `use_360_uv=True` cho ảnh áo quấn trụ. Giữ rig 3D cho cảnh đổi góc, cầm vật, đổi biểu cảm.
- **Đi thẳng trên nền phẳng** dùng `cast_rig.walk_reference(ch, first, last, origin, yaw=0., cycle_frames=24, stride=.20)`. Góc tính bằng radian, hướng gốc là −Y. Một chu kỳ đi được `4 * stride * scale`. Không thêm chuyển động gốc lần hai. Dùng `pose_walk_reference(phase_rad)` khi tự điều khiển quỹ đạo. Kiểm tra chân trụ, tay đối bên và độ trễ của đầu tại 8 pha.
- **Vai phụ đi chính diện** có thể dùng `from pvm_engine import walk_cards` và chọn vai từ `walk_cards.catalog()` trong `sheets_office` và `sheets_random` tại gốc workspace. Sau khi bake camera, gọi `actor = walk_cards.add_walker("doctor", first, last, loc, camera=sc.camera)`. Tự đặt key vị trí cho actor theo đường đi. Ảnh có sẵn mặt và chớp mắt. Tránh cận cảnh nghiêng, xoay lưng hoặc tương tác tay với đạo cụ. Thiếu ảnh thì dùng rig 3D. Không chạy script tạo lại bộ ảnh.

### Hình đầu và nét mực theo ảnh mẫu đã chốt

Dùng `reference_cast.sculpt_portrait` qua `reference_cast.build` cho ông chủ và bác sĩ. Đỉnh đầu ông chủ thấp và hơi nghiêng, hai má bất đối xứng, cằm thu dần, mắt và lông mày lệch nhẹ. Tránh mặt tròn đều. Viền mực dày nhất ở má trái phía dưới theo hướng người xem chính diện, mảnh ở thái dương phải. Giữ độ dày theo khối đầu khi quay. Khi tạo vai mới, giữ đặc điểm này và thay tóc, trang phục, phụ kiện theo vai. Kiểm tra cận mặt bằng Blender với `code/pvm_engine/portrait_check.py` ở 0° và ±35°, xem ảnh trong `code/out/portrait_check/`.

### Dựng máy theo diễn biến câu chuyện

Đối chiếu cảnh gốc ở tốc độ thật và lấy mẫu cách nhau nửa giây. Ghi lại vật mà khán giả cần nhìn, độ lớn của vật trong khung dọc, hướng nhìn của nhân vật và thời điểm đổi cỡ cảnh. Chọn nhịp máy theo hành động của tập mới. Tránh giữ hai nhân vật giữa khung và quay quanh họ suốt đoạn.

Ví dụ triển khai trong `code/pvm_engine/crab_ride.py` và `code/pvm_engine/crab_finish.py` với 180 frame ở 30 fps.

| Frame | Người xem cần thấy | Cách dựng |
|---|---|---|
| 0–24 | Cua rời giỏ | Cận thấp, giỏ ở tiền cảnh, người tới gần phía sau |
| 25–73 | Hai người sắp giẫm trúng cua | Lùi máy, nâng cao, giữ chân và cua trong khung. Sạp hàng, cờ, thuyền tạo chiều sâu |
| 74–108 | Cua khựng lại trước giày | Hạ máy sát mặt sàn, giảm tốc bước chân, chuyển ánh nhìn xuống trước khi dừng |
| 109–142 | Cua bật lên và đáp trên đầu | Máy bám quỹ đạo cong, rung nhẹ khi tiếp xúc. Gắn vị trí đáp theo ma trận thế giới của đầu. Tách thời điểm nhắm mắt, há miệng và co người |
| 143–179 | Bác sĩ bật cười, ông chủ bước tiếp | Trả về cảnh hai người, giữ phản ứng đủ lâu và tiếp tục nhịp chân |

Khi duyệt, lấy thêm ảnh giữa các mốc chuyển máy, nhất là lúc vật đang bay. Kiểm tra mép khung, viền cằm, độ lệch đồng tử so với kính, ria mép khi miệng mở, nền phía sau đường viền tóc và vị trí phụ đề. Thử tắt tiếng để kiểm tra khán giả còn nhận ra nguyên nhân và kết quả. Tạo thư mục đầu ra riêng cho từng tập, thay ba đoạn giọng và các mốc chữ theo nội dung thực tế.

## Tra cứu theo công việc

| Công việc | Tài liệu |
|---|---|
| **Bắt buộc đọc trước mỗi video mới** | [learnings.md](learnings.md) *(nhật ký kỹ thuật lịch sử — bắt buộc đọc trước khi dựng)* |
| Chuẩn bị video & kiểm kê tài sản | [00_METHOD.md](references/00_METHOD.md), [01_WORKFLOW.md](references/01_WORKFLOW.md), [CATALOG.md](CATALOG.md), [CREDITS.md](CREDITS.md) |
| Mẫu lập bối cảnh & danh sách tài sản | [sets/_template_set.md](sets/_template_set.md), [sets/_template_asset_list.md](sets/_template_asset_list.md) |
| Xây dựng câu chuyện & an toàn | [02_STORY_FORMULA.md](references/02_STORY_FORMULA.md), [10_RICKSCLIPS_PLAYBOOK.md](references/10_RICKSCLIPS_PLAYBOOK.md), [pvm-content-safety.md](../.agents/rules/pvm-content-safety.md) |
| Máy quay, hình khối & đối chiếu | [18_RICKS_REFERENCE_PROFILE.md](references/18_RICKS_REFERENCE_PROFILE.md), [03_CAMERA_GRAMMAR.md](references/03_CAMERA_GRAMMAR.md), [04_SHAPE_GUIDE.md](references/04_SHAPE_GUIDE.md) |
| Kiểm tra khi tắt tiếng & xuất xưởng | [06_CHECKS.md](references/06_CHECKS.md), [pvm-production.md](../.agents/rules/pvm-production.md), [pvm-version-upgrade-loop.md](../.agents/rules/pvm-version-upgrade-loop.md) |
| Ánh sáng và bối cảnh | [07_BASIC_LIGHT.md](references/07_BASIC_LIGHT.md), [pvm-environment-quality.md](../.agents/rules/pvm-environment-quality.md) |
| Blender (Nhánh A V25 Cycles RTX) | Skill `blender-53-cycles` (`code/pvm_engine/`) |
| Bản đồ và sơ đồ (Nhánh B) | [13_BERLIFIED_STYLE1.md](references/13_BERLIFIED_STYLE1.md) *(xem [remotion-maps](../.agents/library/remotion-maps/SKILL.md))* |
| Phong cách và xuất bản | [pvm-style.md](../.agents/rules/pvm-style.md), [pvm-publishing.md](../.agents/rules/pvm-publishing.md) |

## Đo sau khi xuất video

Chạy Beerwerd (`code/tools/ricks-clips-checker/research/`) với danh sách điểm nối theo giây và tham số `--language vi`. Dùng [18_RICKS_REFERENCE_PROFILE.md](references/18_RICKS_REFERENCE_PROFILE.md) để ghi kết quả. Kiểm tra phụ đề riêng vì Beerwerd bỏ qua phụ đề đã ghép vào hình. Nếu Beerwerd thiếu gói, dùng `code/tools/inspect_render.py` để đo định dạng, độ lớn âm thanh và độ thay đổi sáng; ghi rõ đây là phép đo bổ sung.

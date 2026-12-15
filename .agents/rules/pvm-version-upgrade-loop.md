# Quy trình Nâng cấp Phiên bản Vòng kín PVM (`V-Loop Protocol`)

> **Áp dụng:** Bắt buộc dùng cho mọi đợt nâng cấp phiên bản đồ họa/engine (`V(n) → V(n+1)`), mọi đợt đối chiếu frame-by-frame theo tham chiếu chuẩn, và mọi cảnh dựng hero trên Blender Cycles / Three.js. Quy tắc này bổ sung trực tiếp cho `pvm-production.md` và `pvm-environment-quality.md`.

## Nguyên tắc bất biến
- **Cấm duyệt đạt chỉ từ ảnh thu nhỏ (360px):** Mọi lỗi cục bộ (mất chân dưới bàn, bút lơ lửng, ghế 4 chân treo giữa không trung, tay xuyên thân, pháo quay ngược) đều bị ẩn trên contact-sheet nhỏ — bắt buộc soi **ảnh cắt zoom gốc 1:1** ở từng vùng tiếp xúc trước khi kết luận.
- **Sửa lỗi ở engine chung & cổng tự động trước khi vá cảnh:** Lỗi vật lý nào từng xảy ra một lần phải được chuyển thành **cổng kiểm tra tự động trước render** để không thể tái diễn ở phiên bản sau.
- **Bảo mật dữ liệu nghiên cứu cục bộ:** Frame/video nghiên cứu riêng đặt ở thư mục cục bộ ngoài repo (`E:\remotion-tmp\study_tree\`, `reference/private-study/`) — tuyệt đối không upload, không publish, không sao chép frame gốc vào repo public hay thư mục artifact.

---

## Vòng lặp Nâng cấp 6 Giai đoạn (`V(n) → V(n+1)`)

### Giai đoạn 1 — Giải phẫu Tham chiếu 1:1 & Dải Chuyển động 10fps (Forensic Reference Anatomy)
1. **Ảnh tĩnh (Look-Dev):** Trích các khung hình chuẩn `1080×1920` (1:1) đại diện đủ mọi điều kiện sáng (ngày, hoàng hôn, đêm trăng, đêm đèn lồng, nội thất hầm/phòng).
2. **Dải chuyển động (Animation & Camera — BẮT BUỘC ≥ 10fps):** **Tuyệt đối cấm suy đoán choreography/camera từ 1 frame tĩnh hay strip nhảy cóc 10–20 frame** (rất dễ hiểu nhầm 4 pháo thủ nối tiếp nhau thành 1 người đứng yên!). Với mọi phân đoạn có diễn xuất hoặc lia máy, bắt buộc cắt dải liên tục **mỗi 2–3 frame (10–15fps)** kèm phụ đề/lời thoại để đọc chính xác: số lượng chủ thể trong cùng một đường ray 1-take, thứ tự từng chủ thể hành động, đường bay camera thật và frame khớp từng từ khóa (*"đọc gì chiếu nấy"*).
3. Đo định lượng trước khi viết code:
   - Độ sáng (`luma_p50`) và tỉ lệ bóng lạnh (`shadow B/R`), phản ứng ánh sáng thật lên mặt/áo nhân vật (phần sáng ấm vs phần tối lạnh).
   - Độ nét DOF (Laplacian theo dải trên/giữa/dưới) và chuyển động máy quay (optical flow).
   - Hình học & hướng đặt đạo cụ chủ chốt (hướng nòng/càng pháo, vị trí bóng phản chiếu ánh trăng/nước theo góc Fresnel, cách gắn ghế/đèn vào tường hay sàn).

### Giai đoạn 2 — Kiến trúc Studio Asset & Real-Lit (Cấm hộp trơn & cấm mặt tự phát sáng giả)
1. **Đạo cụ 3D CC0 chuẩn thời đại:** Nạp model 3D CC0 (Poly Haven / Polyfork / CC0) qua bộ căn đáy chuẩn sàn (`load_v7_asset` tự căn tâm `XY` và đáy `Z=0`). Cấm dùng khối hộp/trụ trơn thay đồ thật; loại bỏ ngay model sai thời đại/tỷ lệ (ví dụ: không dùng pháo thuyền gỗ thế kỷ 18 cho cảnh Thế chiến I).
2. **Nhân vật Real-Lit Hybrid (`Principled BSDF`):** Trên nhánh Blender Cycles, dùng `Principled BSDF` nhận ánh sáng đèn thật (đèn lồng, bóng đèn hầm, ánh trăng, bóng mũ đổ thật) kèm normal vải thô + bump chi tiết áo và sàn ambient nhẹ (`10–20%` nhuộm theo màu cảnh). **Cấm xuất thẳng `Emission=1.0`** làm nhân vật như ảnh PNG dán đè.
3. **Quang học, Khử hạt Tuyệt đối (Zero-Grain OIDN — C-41) & Hiệu ứng Nổ Thể tích Cục bộ (V8.3):**
   - **CẤM 100% Film Grain & Nhiễu Monte Carlo:** Tuyệt đối không thêm grain nhân tạo và **CẤM dựng hộp `Principled Volume` bao trùm toàn cảnh đêm/bầu trời** (nguồn gốc trực tiếp gây hạt lấm tấm & sôi nhiễu thời gian trên mây/trời đêm). Tạo chiều sâu bầu trời đêm bằng lớp mây hình học mịn + `depth haze`.
   - **Chuẩn khử hạt Cycles RTX (bắt buộc cho mọi video 30fps):** `samples ≥ 32`, `adaptive_threshold ≤ 0.012`, `denoiser = 'OPENIMAGEDENOISE'`, `denoising_input_passes = 'RGB_ALBEDO_NORMAL'`, `denoising_prefilter = 'ACCURATE'`, khóa `use_animated_seed = False`, `seed = 0`, `sample_clamp_direct = 10.0`, `sample_clamp_indirect = 3.0`.
   - **Chống đốm lấm tấm trên mặt nước/bùn ướt:** Không dùng bump nhiễu tần số cao kiểu cát (`Scale ≥ 30`) trên nền bóng sáng trăng; chỉ dùng gợn sóng chất lỏng cỡ trung (`Scale 1.8 + 5.2`, `Bump Strength ≤ 0.07`).
   - **Hiệu ứng bắn pháo/nổ chuẩn vật lý (Cấm bóng cầu vỏ chồng "hành tây"):** Phối hợp đúng 3 lớp đồng bộ theo frame: (a) **Tia lửa nòng định hướng** (nón lõi trắng-vàng + lưỡi lửa nhọn + tia lửa phụt dọc trục nòng `2f`), (b) **Đèn hắt sáng nổ thực thời gian (`PointLight` cường độ cao ngay đầu nòng)** làm bừng sáng mây bão, bao cát, mặt lính và phản xạ bùn ướt, và (c) **Khối `Principled Volume` cục bộ nhỏ gọn chỉ đặt tại đầu nòng** (`1.8–4.8m`, `volume_bounces = 0`, `volume_step_rate = 1.5`, mặt nạ rơi cầu × nhiễu 3D `Detail=8`, phát sáng lõi lửa 3f rồi nguội thành khói thuốc súng xám bạc bốc lên).
   - Bật Optical DOF thật (`cam.data.dof.use_dof = True`, `fstop 2.4–3.2`) ở cận/trung cảnh có chiều sâu.
   - Vệt phản chiếu ánh trăng/nước dùng nguồn sáng phản xạ theo đúng vector gương Fresnel kèm `visible_diffuse = False` (giữ nền trời đêm sâu, không làm bạc mây).
   - Cảnh có gương quang học hoặc mặt nước phản chiếu bầu trời bắt buộc bật `glossy_reflects_sky = True` và đặt khối vỏ hộp cách sau mặt gương tối thiểu `3cm`.

### Giai đoạn 3 — 4 Cổng Kiểm định Vật lý & Mật độ Bối cảnh Tự động Trước Render (Bắt buộc 100% PASS)
Mọi script dựng cảnh phải chạy đủ 4 cổng trong `code/v6_full_movie/v7_studio_engine.py` & `v8_density_dressing.py` (kèm cờ `--python-exit-code 1` khi gọi Blender CLI để lỗi Python không thoát mã `0` ngầm) trước khi render hàng loạt:
1. **`GATE_P1_GROUND` (`audit_floating_and_grounding`) — Tiếp đất & Ranh giới bề mặt:**
   - Kiểm tra cả object gốc lẫn đồ thị liên kết chống đỡ của từng sub-mesh con (`min_z <= surface_z + 0.03m` hoặc chạm trực tiếp sub-mesh đang tựa đất). Chặn 100% lỗi sub-mesh lơ lửng độc lập (như hộp bút `stationery_supplies`) và ghế 4 chân treo không sàn.
   - Với đồ đặt trên mặt bàn/kệ, đo chính xác hộp giới hạn thật của bàn (`get_world_aabb`) và kiểm tra mọi bản đồ/đạo cụ nằm gọn trong `surface_bounds_xy` (0 tràn mép).
2. **`GATE_P2_ANATOMY` (`audit_character_anatomy`) — Đủ giải phẫu nhân vật:**
   - Chiếu vùng dưới hông (`hip_z - 0.42m`) vào tọa độ camera NDC (`world_to_camera_view`). **CẤM `show_legs = False`** bất cứ khi nào khoảng không dưới bàn/ghế/thùng xuất hiện trong khung hình.
3. **`GATE_P3_CLIP & ORIENT` (`audit_scene_clipping` + `audit_prop_orientation`) — Chống xuyên thấu, đúng hướng & Grip IK:**
   - Mọi vật cầm tay dùng World-Space Grip IK (`arm_l_world / arm_r_world`) vòng ngoài bán kính thân, không cắt chéo trước ngực/hông.
   - Kiểm tra xuyên thấu theo khoảng cách bề mặt thật (`closest_point_on_mesh`), loại trừ chính cây con của nhân vật & hộp sương mù, xử lý đúng vỏ trụ rỗng/thân cây loe gốc — yêu cầu `0` giao cắt.
   - Kiểm tra vector hướng cho mọi vật có chiều (pháo, xe, gương, bảng chỉ dẫn): `dot(world_fwd_xy, expected_fwd_xy) >= 0.70`, triệt tiêu lỗi quay ngược 180°.
4. **`GATE_P4_DENSITY` (`audit_set_dressing_density`) — Mật độ Set Dressing & Hậu cảnh 3 lớp (Tiền–Trung–Hậu):**
   - Cấm cảnh thưa thớt, tường trơn, chân trời phẳng lỳ kiểu mặt phẳng thước kẻ.
   - Yêu cầu đủ cả 3 lớp (`FG ≥ 3`, `MG ≥ 3`, `BG ≥ 3` cụm chi tiết bối cảnh thật: mảnh vụn/vỏ đạn/mùn cưa, đạo cụ phụ/khẩu pháo thứ 2/tài liệu in đính ghim/kệ đồ đầy, hàng rào kẽm gai/cột điện dây chùng/đường chân trời công trình & cây cụt/ngoại cảnh ngoài mép cắt).
   - Với mọi cảnh ngoài trời, địa hình 3D bắt buộc có độ nổi địa hình thật (`terrain_relief ≥ 0.08m`, dùng `make_cratered_battlefield_terrain` giữ phẳng vùng diễn trung tâm để chân/pháo bám đất nhưng tạo hố/đồi/gờ tự nhiên ra tới chân trời).
5. **`GATE_P5_CAMERA_PATH` (`SmartRicksCamera.audit_camera_path`) & `WordSyncActionDirector` — Đường bay Camera & Diễn xuất không Lip-Sync:**
   - Mọi cảnh có chuyển động camera dùng `v8_smart_director.py` (dolly 1-take, `smootherstep`/`ease_out`, creep `~0,14%/f`, Impact Kick 6–7f đảo dấu, auto rack-focus DOF, Motion Blur `shutter ≈ 0,16` giữ biểu cảm sắc nét).
   - **KHÔNG lip-sync nhân vật:** Một người dẫn truyện duy nhất kể chuyện; nhân vật chỉ đổi biểu cảm cứng trong **1 frame** tương ứng trực tiếp với hành động vật lý trong câu chuyện (kích hoạt qua `WordSyncActionDirector`, không nhép miệng theo lời dẫn).
   - `GATE_P5_CAMERA_PATH` kiểm tra dọc đường ray camera: 0 xuyên vật cản, 0 nhảy dịch chuyển bất thường (teleport), chủ thể chính nằm gọn vùng an toàn trong nhịp cao trào.

### Giai đoạn 4 — Render + Soi Ảnh Zoom 1:1 Điểm Tiếp Xúc (Bắt buộc)
1. Render bộ cảnh chuẩn `1080×1920` với cờ `--python-exit-code 1` (hỗ trợ lọc riêng cảnh bằng `-- <mã_cảnh>` để sửa nhanh ~12–20 giây/cảnh).
2. Sinh đồng thời **2 bảng kiểm định bắt buộc**:
   - **Bảng 3 tầng (`stitch_v7_3way.py`):** `REF | V(n) | V(n+1)` kèm bảng điểm sai lệch màu `dRGB` / `g3`.
   - **Bảng Zoom 1:1 (`v7_micro_audit.py`):** Cắt nguyên gốc điểm ảnh `1:1` từng vùng rủi ro cao (chân dưới gầm bàn, đồ trên mặt bàn, hướng pháo & chân lính, vệt ánh trăng trên bùn/nước, bàn tay cầm đạo cụ, lòng gương quang học, khe hở tường/ghế treo).
3. Đọc trực tiếp cả 2 ảnh bằng mắt (`read_file`), đối chiếu từng chi tiết với khung tham chiếu gốc.

### Giai đoạn 5 — Vá Phẫu thuật Theo Sai lệch (Tối đa 3 pass / phiên bản)
- Nếu **bất kỳ cổng vật lý nào FAIL** hoặc **ảnh zoom 1:1 còn lỗi mắt thường** (vật trồi qua gương, tay cắt ngang ngực, ghế thiếu giá đỡ tường, vệt phản xạ quá rộng, mây bị cháy sáng):
  - Liệt kê đúng danh sách sai lệch theo tọa độ/vật thể.
  - Sửa đúng điểm lỗi, chạy lại riêng cảnh bị lỗi (`-- <mã_cảnh>`), xuất lại 2 bảng kiểm định và soi lại ảnh zoom 1:1.
  - Lặp tối đa 3 pass cho tới khi đạt **100% PASS cổng vật lý + 0 lỗi trên toàn bộ ảnh 1:1**.

### Giai đoạn 6 — Khóa Phiên bản & Thăng hạng Quy tắc (Version Lock & Promotion)
1. Chốt số phiên bản (`V7.3`, `V8.0`, `V8.4`...), ghi tóm tắt thông số, bảng `dRGB` trước/sau và danh sách bẫy kỹ thuật đã hóa giải vào `animated-shorts-kit/reference/11_RICKS_MASTER_CRAFT_BIBLE.md`.
2. Đưa mọi hàm tiện ích & bộ dựng chuẩn đã kiểm chứng (ví dụ: `make_curved_sandbag_arc`, `make_slatted_duckboard`, `make_v7_wall_seat_bracket`, `make_v84_wet_mud_mat`, `WordSyncActionDirector`, `SmartRicksCamera`, 5 cổng `P1..P5`) vào thư viện engine dùng chung trước khi nhân rộng sang toàn bộ phim hoặc render full 30fps hoàn chỉnh.

---

## Nguyên tắc Áp dụng Thực chiến cho Kênh PVM Việt Nam (`V8.4 → Câu chuyện Người Việt`)
Toàn bộ bài học huấn luyện từ `V1 → V8.4 Studio Cinema` (kiểm chứng trọn bộ 2.000 frame / 20 cảnh / 66,7s @ 30fps) là **nền tảng kỹ thuật bắt buộc** để sản xuất mọi video chủ đề Việt Nam về sau:
1. **Giữ trọn DNA kỹ thuật V8.4, Việt hóa 100% nội dung & con người:** Tuyệt đối không sao chép câu chuyện/nhân vật/bối cảnh nước ngoài. Viết chuyện thật về người Việt (lịch sử anh hùng, kỳ tích Việt Nam, chuyện kỳ lạ có thật, khoa học & đời sống Việt Nam) theo cấu trúc kể sắc bén (`WITTY_RICKS` cho đời sống/mẹo thông minh/khoa học; `CINEMATIC_HISTORY` trang nghiêm bi tráng có dư âm 1,5–2s cho lịch sử dân tộc).
2. **Đạo cụ & Trang phục Việt Nam chuẩn xác tuyệt đối:** Kiểm chứng model vũ khí/xe cộ/kiến trúc đúng lịch sử Việt Nam (cấm dùng pháo/mũ/biển hiệu sai phe hay sai thời đại); mỗi nhân vật Việt có trang phục/mũ bản địa nhận diện rõ ràng (mũ cối, mũ tai bèo, áo trấn thủ, nón lá, áo dài, áo bà ba, đồng phục nghề nghiệp VN).
3. **Bối cảnh Việt Nam đa tầng giàu sức sống:** Dùng `v8_density_dressing.py` kết hợp tài sản CC0 Poly Haven + đặc sản kiến trúc VN (đồi núi/hầm chữ A/chiến hào đất đỏ/tre nứa, hoặc ngõ sâu 16m/quán trà đá/cột điện dây chùng/biển hiệu tiếng Việt đúng thời kỳ) — luôn đạt `FG/MG/BG ≥ 3`, ánh sáng nắng vàng ấm 1 bên & bóng lạnh xanh-chàm tự nhiên, 0% film grain.
4. **Duyệt keyframe 1080p + 5 cổng `P1..P5` trước khi render full 30fps:** Luôn chạy 2 pha tách biệt (`-- keyframes` duyệt 100% cảnh ở `1080×1920` + vá phẫu thuật → `-- full` render 30fps chế độ resume tự động + ghép Cross-Dissolve 6–8f + phụ đề tiếng Việt chuẩn `Be Vietnam Pro Black 900` căn `70,5%` + giọng OmniVoice chuẩn Bắc `-14 LUFS`).

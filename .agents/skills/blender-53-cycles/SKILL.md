---
name: blender-53-cycles
description: Dựng cảnh 3D chuẩn Ricks Clips trên Blender 5.3.1 Cycles RTX với PVM Studio Engine V15 (`code/pvm_engine/`, chạy qua `pvm.py flow`): thế giới 3D đa chi tiết từ scratch có texture giàu + model `.glb`/`.gltf` sạch, nhân vật 360° quần áo bọc 3D, 29 biểu cảm morph mượt 11f + Head Squash & Bounce, 11-joint 3D Skeleton (đi bộ trục -Y không chéo chân, 1 chiếc giày bo tròn, quỳ 90° đối mặt đạo cụ cầm 2 tay thật), 1 nguồn Sun đổ bóng realtime, World-Reactive FX, Story Zoom & Creative Angles, và 9 cổng kiểm định `G1..G9`.
---

# Blender 5.3.1 Cycles — Chuẩn Mỹ Thuật & Kỹ Thuật 3D Ricks Clips (`PVM Studio Engine V15`)

> **Phạm vi:** Skill này giữ luật rig, vật liệu và bẫy Blender. Quy trình sản xuất theo [skill chính](../../../animated-shorts-kit/SKILL.md) và [V15](../../../animated-shorts-kit/code/pvm_engine/V15.md). Khi hai bên khác nhau, theo V15.

## Chạy tập mới qua V15

Mọi tập mới đi qua `pvm.py flow`. Làm việc từ `animated-shorts-kit/code`, viết phân cảnh JSON với `director: true` rồi chạy từng bước:

```powershell
python -B -X utf8 pvm_engine/pvm.py flow <slug> --source pvm_engine/examples/v15_contact.json --stage plan
python -B -X utf8 pvm_engine/pvm.py flow <slug> --stage proof
python -B -X utf8 pvm_engine/pvm.py flow <slug> --stage visual
python -B -X utf8 pvm_engine/pvm.py flow <slug> --stage status
```

| Bước | Kết quả | Kiểm tra trước khi đi tiếp |
|---|---|---|
| `plan` | `direction.json`, `plan.json` | Ai hành động, máy nhìn đâu, các mục `review` |
| `proof` | Các khung chính, 4 samples, cạnh dài tối đa 480 px | `proof/review.jpg`, `proof/report.json` |
| `visual` | Bản chuyển động không tiếng, cùng cỡ với proof | `visual/visual.mp4`, `visual/motion.json` |
| `final` | Độ phân giải của tập, mặc định 1080×1920 và 24 samples | Chỉ chạy khi chủ kênh đã duyệt, cần giọng dẫn và `--approved <revision>` |

- `--source` chỉ dùng lần đầu. Sau đó sửa `projects/<slug>/episode.json` và chạy lại từ `plan`.
- Mặc định duyệt hình không tiếng. Giọng, phụ đề và `final` chỉ làm khi được yêu cầu, theo [FLOW](../../../animated-shorts-kit/code/pvm_engine/FLOW.md).
- Trường và mẫu cảnh: [DIRECTOR](../../../animated-shorts-kit/code/pvm_engine/DIRECTOR.md), [VISUAL](../../../animated-shorts-kit/code/pvm_engine/VISUAL.md), [BACKDROP](../../../animated-shorts-kit/code/pvm_engine/BACKDROP.md).
- Gọi `blender.exe` trực tiếp chỉ dành cho công cụ kiểm tra (`tools/check_v15_blender.py`, `tools/audit_stride.py`) và dự án cũ.

> **Luật dựng hình V15 (THẾ GIỚI 3D ĐA CHI TIẾT TỪ SCRATCH + `.glb`/`.gltf` SẠCH · NHÂN VẬT 360° CRISP CEL · 11-JOINT SKELETON CHUẨN GIẢI PHẪU · 0% BẢNG CHỮ GIẢ):**
> 1. **Thế giới 3D dựng 100% từ scratch đa chi tiết & giàu texture — TỰ THIẾT KẾ TƯƠNG ỨNG THEO TỪNG CÂU CHUYỆN (`code/pvm_engine/scratch_world.py` + module bối cảnh của tập) · CẤM khối hộp trơn thô:**
>    - **Nguyên tắc chung cho mọi bối cảnh (đường phố, chiến trường, nhà xưởng, văn phòng, tàu biển, phòng thí nghiệm...):** dựng **tách rời từng bộ phận chuyển động độc lập** trong `bmesh` (bevel cạnh, khe thoáng, ốc vít/nếp nối; mọi bánh xe tự xoay tỷ lệ `-dist / wheel_r` không trượt lốp; cửa/nắp mở theo bản lề thật; cơ cấu máy/dụng cụ xoay hoặc giật thật; bề mặt có thể bị cắt lõm, vỡ tách mảnh, móp méo hay lún vệt thật theo diễn biến).
>    - **Texture thủ tục/canvas giàu chi tiết đúng chất liệu bối cảnh:** mỗi bề mặt (nhựa đường, đất bùn, gỗ ván, tường gạch, kim loại xước, vải/da khâu, cây cỏ 3D, đường chân trời sương mù `aerial perspective`) đều phải có vân & vi chi tiết riêng — **mọi bề mặt nền có hố cắt/lõm 3D ghép vào BẮT BUỘC lấy mẫu theo tọa độ thế giới (`Position`) và cao độ `z_surf = 0.0002m` để xóa sạch 100% viền ghép**.
>    - Có thể kết hợp thêm model `.glb`/`.gltf` sạch (Polyfork / Poly Haven CC0 qua `world_kit.py`), làm dịu về bề mặt cách điệu đồng nhất (không ảnh chụp PBR gai góc, không cắt ảnh).
> 2. **Nhân vật 3D quay 360° — Quần áo, mũ, tóc & ánh sáng quay theo thật (`code/pvm_engine/cast_rig.py` + `light_cel.py`):**
>    - **Đầu trắng Crisp 2-Tone Cel (`NOT FLAT`):** Mặt trắng tinh `#FFFFFF` bên nắng + bóng lưỡi liềm xanh-tím nhạt sắc cạnh chạy theo hướng Sun thực + viền highlight trắng cạnh nắng + **vẫn nhận bóng đổ ray-traced thật** từ mũ/cây/mái + socket `RageFlush` chuyển tím mượt. Ban đêm giữ mặt trắng sạch (không xám bùn).
>    - **29 biểu cảm chuẩn + `blend_emotions(weights, custom={...})` trộn biểu cảm mới vô hạn:** chuyển mượt **11 frame (`f0..f10`, CẤM snap cứng 1f!)** — morph mở rộng tròng mắt liên tục cho cặp `pill ↔ wide` (có overshoot `f8` rồi hạ êm `f10`) hoặc lông mày dẫn `f0..f3` → chớp mắt giấu đổi hình mắt `f3..f4` → miệng & hiệu ứng phụ (`vein`, `sweat`, `blush`, `panic`, `steam`, `flush`) theo sau `f5..f9` + **Volume-Preserving Head Squash & Stretch Bounce (`sx = sy = 1/sqrt(sz)`)**. **0% lip-sync (`C-56`).**
>    - **Quần áo 360° (`_apply_360_cylindrical_uv` + texture `1024×512`):** `u=0.5` Mặt trước (`0°`), `u=0.25/0.75` Hông (`±90°`), `u=0.0/1.0` Lưng (`180°`). Bắt buộc thiết kế riêng mặt trước, hông và mặt sau đúng trang phục từng nhân vật/thời đại (vd. đai thắt lưng áo, dây ba lô, dải phản quang sau lưng — **CẤM UV chiếu phẳng làm nhân đôi chi tiết mặt trước ra sau lưng!**). Shader áo có bên sáng/bên tối theo Sun, nếp gấp vải nổi nhẹ, rim light cạnh nắng & nhận bóng đổ thật.
>    - **Mũ & Tóc (`hard_hat`, `cap_striped`, `hair_spiky`, `brodie`, `pith`, `kepi`):** Gắn chặt trục `ch["head"]` để tự nghiêng/xoay/nhún 1:1 theo đầu và có shader highlight riêng (`make_hat_highlight_mat`). Đỉnh mũ/vành mũ nằm cao hơn lông mày, sọc ghép cách mặt vòm tối thiểu `+0.008m` (0% Z-fighting).
> 3. **Khung xương 3D 11 khớp — Luật giải phẫu & dáng đứng/đi/quỳ/cầm đồ:**
>    - **1 chiếc giày bo tròn mượt mỗi chân (CẤM lỗi 2 bàn chân càng cua):** Luôn khóa `toe_dir_l = toe_dir_r = (0, 0, 0)` trên ống chân NURBS khi gắn `ShoeL`/`ShoeR` để chân cắm gọn vào 1 chiếc giày bo tròn mịn (`20×12` segs, smooth shaded) hướng thẳng dọc `-Y`.
>    - **Dáng đi bộ 3D tiến trục `-Y` (`pose_walk` — CẤM bước ngang trục `X` gây chéo chân chữ X):** Giữ khoảng cách 2 bàn chân rộng bằng hông cố định (`x = ±0.15m`), bước tiến/lùi dọc trục `-Y/+Y`, mặt nhân vật quay theo hướng di chuyển (`atan2(-dx, -dy)`), gối gập ra trước, 2 tay vung ngược nhịp chân (khuỷu hướng sau-ngoài, cấm dang tay chữ V cứng).
>    - **Dáng đứng thả lỏng (`pose_stand_idle`) & Dáng quỳ 1 gối 90° (`pose_kneel_work`):** Khi quỳ, bàn chân trước đặt phẳng phía trước (`y=-0.24`), cực đầu gối sau hướng **xuống-trước (`knee_pole_r = (0.14, -0.35, -0.95)`)** + mũi giày sau gập (`shoe_pitch_r = 0.65`) tạo góc quỳ 90° thật (**CẤM uốn chân sau kiểu móc chữ J!**).
>    - **Cầm Real 3D Objects (`PropGripSocket` + `grab_prop()`):** Khi thao tác/cầm vật thể 3D (máy cưa, vô-lăng, càng pháo, dụng cụ), **ngực và mặt nhân vật PHẢI xoay đối diện thẳng về phía vật (`±35°`)** để cả 2 tay vươn tự nhiên từ vai với khuỷu cong mềm kẹp đúng tay cầm — **CẤM đứng ngang hông rồi với tay chéo qua thân!**
> 4. **Ánh sáng, World-Reactive FX & Camera mượt — TRIỂN KHAI TƯƠNG ỨNG THEO TỪNG CÂU CHUYỆN (`light_cel.py` + `world_kit.py` + `camera_spline.py`):**
>    - **1 nguồn Sun thật (`sun.angle = 0.85°–1.3°`)** đổ bóng realtime sắc nét + `CloudGobo` mây trôi + chuyển thời gian & nguồn sáng cục bộ đúng bối cảnh (đèn pha xe, đèn lồng, đèn bàn, ánh lửa/nổ).
>    - **Thế giới phản ứng với câu chuyện (World-Reactive FX):** mọi hành động nhân vật tác động lên thế giới PHẢI để lại phản ứng vật lý 3D thật tương ứng với kịch bản (bề mặt cắt/đào/lún/nứt mở dần từng frame; va chạm làm móp/gãy/vỡ tách mảnh; điểm tương tác di chuyển phát tia lửa/bụi/nước/khói mờ + đèn flash bám sát qua `origin_fn(frame)`; hiệu ứng thị giác diegetic phục vụ cú twist).
>    - **Camera mượt 1 đường cong (`FlyingCameraSpline` Catmull-Rom):** `add_story_zoom()` zoom êm vào đúng vật/hành động lời thoại đang nói rồi lùi ra nhẹ nhàng + `add_creative_angle()` chọn góc máy sáng tạo khớp không gian câu chuyện (sát mặt đất/đạo cụ, từ trên cao, qua khung cửa, qua vai, góc nhìn thứ nhất POV).
>    - **CẤM TUYỆT ĐỐI bảng chữ / thẻ chữ giải thích giả (Zero Fake Text Cards / Billboards)** trong cảnh 3D.

---

## 1. Bẫy API Blender 5.3.1 (Bắt buộc tránh)
- **Layered Action Slots (Blender 5.x):** `obj.animation_data.action.fcurves` ĐÃ BỊ XÓA trong Blender 5.x — luôn bake keyframe hoặc đọc qua `channelbags`, KHÔNG truy cập `.fcurves` trực tiếp.
- **Shader to RGB:** Chỉ chạy trên EEVEE, KHÔNG có trong Cycles → dùng `light_cel.make_cel_clean_head_mat()` kết hợp `dot(N, L)` crisp terminator + `Diffuse BSDF` nhận bóng ray-traced thực.
- **PIL không cài trong Python tích hợp của Blender:** Mọi bước ghép contact-sheet (`--compose`) chạy bằng Python hệ thống ngoài Blender; sinh texture quần áo ngay trong Blender dùng `bpy.data.images.new()` (như `scratch_world.generate_wrapped_clothing_png()`).
- **`add_vehicle_headlights` (SpotLight hướng trục):** Trong Blender, đèn `SPOT` mặc định chiếu xuống `-Z`; xoay X `+78°` sẽ chiếu **thẳng về phía trước `+Y`** (không cần xoay Z `180°` nếu anchor đã hướng `+Y`).
- **Principled Volume node type:** Trong Blender 5.3, `nd.type` là **`'PRINCIPLED_VOLUME'`** (không phải `'VOLUME_PRINCIPLED'`). Khói bụi mờ nhẹ tại điểm cắt ưu tiên quả cầu mềm `Transparent + Diffuse` (nhanh, sạch 0% nhiễu hạt); chỉ dùng hộp `Principled Volume` cục bộ nhỏ khi cần nổ/cháy lớn (`volume_bounces=0`).
- **Tối ưu tốc độ render RTX 4050 6GB:** Cảnh từ scratch nhẹ (`~740 KB` Draco) render gốc Full HD `1080×1920` chỉ mất **`~2.3s/frame`**. Khi dùng model `.glb` nặng (cây/vách đá 50k–86k đỉnh), KHÔNG gắn `ShaderNodeAmbientOcclusion` lên lưới `> 18k` đỉnh (hoặc decimate hậu cảnh).

## 2. Cấu hình RTX 4050 6GB Không Treo & 0% Film Grain
- **Gọi Blender trực tiếp cho công cụ kiểm tra hoặc dự án cũ, Windows PowerShell 5.1 (không dùng `&&`, tách lệnh bằng `;` và kiểm `$LASTEXITCODE`):**
  ```powershell
  & 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' --background --factory-startup --python-exit-code 1 --python <script.py> -- <mode>
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
  ```
- **Khóa bắt buộc chống deadlock RTX 4050 6GB:** **`use_persistent_data = False`** (BẮT BUỘC ở `1080×1920` OPTIX — bật `True` gây treo cứng frame 2!), `OPTIX`, `denoiser = 'OPENIMAGEDENOISE'`, `denoising_input_passes = 'RGB_ALBEDO_NORMAL'`, `denoising_prefilter = 'FAST'` (hoặc `'ACCURATE'`), `use_animated_seed = False`, `seed = 0`, `max_bounces = 3`, `diffuse = 1`, `glossy = 1`, `volume_bounces = 0`, `sample_clamp_direct = 10.0`, `sample_clamp_indirect = 3.0`, `Start-Sleep -Seconds 3` giữa các tiến trình Blender.
- **Duyệt trước khi render đầy đủ:** Chạy `proof` rồi `visual` (kèm kiểm định 360° / dáng đứng / bước đi / cầm đạo cụ nếu có rig hoặc đạo cụ mới), soi 1:1 và vá tối đa 3 vòng. Chỉ chạy `final` khi mọi cổng áp dụng đều PASS và chủ kênh đã duyệt.

## 3. Kiểm Định Tự Động 9 Cổng (`G1..G9` — `code/pvm_engine/gates_check.py`)

Mỗi cổng trả `PASS`, `FAIL`, `NOT_APPLICABLE` hoặc `NOT_RUN`. Cảnh đạt khi mọi cổng là `PASS` hoặc `NOT_APPLICABLE`, nên 8/9 vẫn có thể hợp lệ. `FAIL` và `NOT_RUN` đều chặn. Luôn ghi rõ cổng nào không áp dụng. Cảnh lưu trữ Antigravity dùng bốn kiểm tra riêng trong V15 và không dùng làm chứng nhận phát hành. Số cổng đạt không phải phần trăm giống Ricks.

1. `G1_GROUND`: Tiếp đất cả object gốc lẫn sub-mesh (`min_z <= surface_z + 0.03m`), đồ trên bàn nằm gọn trong `get_world_aabb`.
2. `G2_ANATOMY`: Cấm `show_legs=False` nếu khoảng dưới bàn/ghế/thùng lọt vào khung hình.
3. `G3_CLIP`: Grip IK vòng ngoài thân (0 xuyên thấu bề mặt vật cản).
4. `G4_DENSITY`: Đủ 3 lớp `FG/MG/BG ≥ 3`, ngoại cảnh có độ nổi địa hình/thảm thực vật thật `≥ 0.08m`.
5. `G5_CAMERA_CLEAR`: Camera không va vật cản, `FlyingCameraSpline` Catmull-Rom 3D.
6. `G6_ANIM_IK`: 0 chìm chân, 0 tuột tay cầm `PropGripSocket`, chuyển động thật trên mọi nhân vật.
7. `G7_CRISP_SHADOW`: Bóng mặt trời ngoại cảnh siêu sắc (`sun.angle <= 2.0°`), không đèn fill xóa bóng.
8. `G8_FACE_TRANSITION`: Mọi nhân vật dùng bộ mặt tham số của `cast_rig.py` (`schedule_face_transitions`) chuyển mượt 11f (`continuous_eye_morph` hoặc `blink_hidden_swap` + brow lead + mouth lag + head squash-bounce, 0% snap 1f thô).
9. `G9_RICKS_PROFILE`: **0 bảng chữ giải thích giả**, tỉ lệ Cross-Dissolve `78–90%` khi tập có từ 5 điểm nối và ngân sách cắt cho phép, trần cận mặt C-39 `<= 47%`, đường bay Catmull-Rom không gãy khúc (hỗ trợ `cut_frames`), đuôi Seamless Loop `<= 0.08s`.

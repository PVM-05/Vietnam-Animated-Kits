# PVM Blender 5.x EEVEE Master Pipeline (Chuẩn Đồ họa Ricks Clips × Celyxi × Việt Nam)

> **Tài liệu chuẩn cho nhánh dựng 3D & render chất lượng cao bằng Blender 5.x EEVEE** tại `code/blender/`.
> Kết hợp toàn bộ tinh tuý đã đo kiểm từ 19 video Ricks Clips (~33.000 frame), chuẩn mật độ bối cảnh Celyxi và hệ thống kit 3D Việt Nam của kênh PVM (`@pvm219`).

---

## 1. Kiến trúc Hybrid: 3D World thật (EEVEE) + 2D Character Cards Unlit
- **Chỉ nhân vật là thẻ 2D khóa nét (`code/blender/web/characters/rick.js` + `rick_ext.js`), mọi thứ khác là hình khối 3D thật:**
  - Nhân vật được render **unlit** (`ShaderNodeEmission`, bù exposure `2**-0.45`) nên **mặt luôn trắng sáng tinh khiết (`~0.97`)**, không bao giờ bị ánh sáng tối hay ám màu của cảnh làm xám xịt.
  - Dưới chân mỗi nhân vật tự động có **bóng chân elip mờ (`blob shadow` màu ấm `#231314`)** trong `parts/e_cards_cam.py` — tuyệt đối không dùng bóng đổ nguyên hình cứng.
  - **Mọi đạo cụ, hiệu ứng, hạt (tiền xu, tờ tiền, khói, giọt mồ hôi, vòng xung kích, tia sáng, dấu `!`, côn trùng) và bối cảnh đều là 3D thật** có viền mực Inverted-Hull (`SOLIDIFY`, `use_flip_normals = True`, `use_backface_culling_shadow = True`) màu gần đen `#0b0a0c`.

---

## 2. Cấu trúc thư mục `code/blender/`
| File | Vai trò |
|---|---|
| `parts/a_lib.py` | Cấu hình EEVEE/Cycles/Workbench, tắt SSAO (`use_gtao=False`), 5 preset `RICKS_LOOKS`, Sky Gradient, Compositor Blender 5.x (Mist Pass + Fog Glow `>=1.35` + Warm Shadow Lift), vật liệu `mat_toon`/`mat_metal`/`mat_planks`/`mat_brick`/`mat_emit`, viền mực `#0b0a0c`, bmesh Y-up |
| `parts/b_props.py` | Đạo cụ tái sử dụng: `room`, `lamp`, `desk`, `books`, `shelf`, `g_rbox`, `tire`, `make_car` |
| `parts/b_vn_sets.py` | Thư viện bối cảnh Việt Nam: `vn_tube_house`, `vn_street_row`, `vn_cafe_sidewalk`, `vn_village_house`, `vn_karst_skyline`, `vn_signpost` |
| `parts/c_fx.py` | Bể hiệu ứng 3D (`COINS`, `BILLS`, `SMOKE`, `SWEAT`, `RINGS`, `TAG`, `BANG`, `AMB`, `FLY`) + đèn `sun` & `fill` |
| `parts/d_sets_example.py` | Nơi khai báo `SETS`, `SET_X`, `SET_LOOK` (preset `'day'|'night'|'golden'|'indoor'|'crowd'`) và `animate_sets(f, setname)` cho từng video |
| `parts/e_cards_cam.py` | Thẻ nhân vật 2D unlit + bóng chân elip mờ (`BLOBS`) + Camera DOF thật |
| `parts/f_drive.py` | Driver từng frame đọc `data/frames.json`, đổi set, áp `RICKS_LOOKS` + Mist, đặt card + blob shadow, trộn moving dissolve, hỗ trợ `--resume` và `--demo` |
| `build.py` | Gộp `parts/*.py` → `scene.py` |
| `export.mjs` + `web/` | Xuất `frames.json`, `cards/*.webp`, `tex/*.png` từ `story.js` qua Playwright |
| `RENDER_BLENDER.bat` | Render 2× Supersampling EEVEE → FFmpeg Lanczos thu về 1080p + Soft Face Glow (`screen 0.4`) + phụ đề + mix âm thanh |

---

## 3. Bộ 6 Số đo Look-Dev Chuẩn Ricks Clips (Bắt buộc kiểm bằng `code/tools/look_compare.py`)
Chạy trước khi khóa bất kỳ bối cảnh nào:
```powershell
python code/tools/look_compare.py --measure <frame.jpg>
# Hoặc so cạnh với khung chuẩn Ricks:
python code/tools/look_compare.py <ricks_ref.jpg> <our_frame.jpg> <out_compare.jpg>
```

| Chỉ số | Ngưỡng chuẩn Ricks Clips | Cách khóa trong Blender EEVEE |
|---|---|---|
| **1. Luma median** | **`~0.57`** (sáng rõ, không bệt tối) | `exposure = 0.45`, `RICKS_LOOKS` (`sun_e` 1.8–2.9), không hạ đèn quá tối |
| **2. Shadow floor RGB** | **Nâng ấm `~(35, 19, 20)`** | Compositor `Color Balance` nâng nhẹ vùng tối ấm + **tắt SSAO (`use_gtao = False`)** |
| **3. Pure black %** (`<12/255`) | **`~0%`** | Không dùng vật liệu `#000000` (kể cả sắt không tối hơn `L* 19`), tắt SSAO |
| **4. Saturation mean** | **`0.35 – 0.55`** | Bảng màu bão hòa sạch; ban đêm dùng **xanh dương bão hòa đọc được** (`'night'`), không xám đen |
| **5. Distinct hue families** | **`≥ 4` nhóm màu** | Phối tương phản nhà cửa, mái hiên, biển hiệu, trang phục, đạo cụ |
| **6. Ink edges %** | **`4% – 14%`** (viền `~3 px` ở 1080p) | Inverted-Hull `#0b0a0c` vẽ **trước DOF** + render **2× Supersampling** rồi thu bằng `lanczos` |

### Quy tắc ánh sáng, Cel-Shading & Diễn xuất chuẩn Forensic Ricks Clips (`reference/kit-reports/` → `code/blender/`)
- **Cel-Shading 2–3 tông thật + Bóng tím xanh hoàng hôn (`a_lib.py`):** Dùng `mat_toon(col, shadow_hex=...)` (`Diffuse BSDF → ShaderToRGB → ColorRamp`): ban ngày bóng giữ màu `~0.50×`, hoàng hôn dùng bóng tím xanh thay thế (`shadow_hex='#5b5173'` trên nền cam `#db9044`), mây 3 tông bụng tím (`make_cloud_3tone`), sàn gỗ sáng `L* 68–74` mạch mảnh 3–4 px (`mat_planks`), bật mặc định Freestyle Crease Ink `#0b0a0c` + Inverted-Hull (`INKX=3.4`).
- **Per-Look Vignette, Sky Gradient & Emissive-Only Glow (`depth.md`, `grade.md`):** Tự động đổi cường độ Vignette theo bối cảnh (`day=0.14`, `golden=0.25`, `indoor=0.33`, `night=0.54`), bầu trời dốc nhanh (`day`: `#5e93d9 → #9fb6e6`, `golden`: `#9a7e7f → #ffd18a`), Mist Pass `~35%`, và **mặt trắng tuyệt đối không bloom** (chỉ nguồn phát sáng thật ≥ `1.35` mới phát Fog Glow).
- **Camera Grammar & Diễn xuất đo từ 32.337 frame (`motion.md` → `web/motion.js`):**
  - Dùng **`camRicksGlide(K, f)`**: chuyển động `smootherstep` đối xứng (~23 frame: 10f vào / 10f ra, **không snap 3 frame**, **không rung lắc sine cầm tay**), giữ nhịp **push-in chậm `0.14%/frame`** ở đoạn tĩnh, rung va chạm **15 Hz đảo dấu mỗi frame trong 6–8 frame**.
  - Dùng **`walkRicks(f, f0)`** (9–12f/bước, nảy 5% chiều cao + nghiêng thân 1–6° đúng pha, vẽ **on ones**), **`blinkShaped()`** (chớp mắt 4 frame `nửa→nhắm→nhắm→nửa` mỗi 0.5–2.3s + tự chớp khi đổi biểu cảm), **`lipAt()`** (`voice_lipsync.py`), **`staggerPop()`**, **`wipeProgress()`**, và `rotY` quay lưng qua vai.
- **Model CC0 thật & Mặt đất có texture (`a_lib.py`):** Dùng `import_glb_toon()` để nạp model `.glb` CC0 tự động bọc Cel-Shading 3 tông + viền mực `#0b0a0c`; dùng `mat_ground_textured()` và `glow_cone()` cho chùm sáng đèn.

---

## 4. Quy chuẩn Bối cảnh Celyxi & Camera 1 Đường Bay Liên Tục
1. **Kiến trúc thật 6–10 chi tiết/công trình:** Khung cửa chia đố, ban công, mái hiên, bậc thềm, cục nóng điều hòa, dây điện, bồn nước, chậu cây — cấm khối hộp trơn.
2. **Mặt đất & tiền cảnh:** Mặt đất có vạch kẻ/gạch lát/vệt bánh xe + đạo cụ 3D rải sát đất. **`~20%` khung hình có vật tiền cảnh mờ sát ống kính** tạo chiều sâu parallax.
3. **DOF thật của Blender:** Bật ở **`~1/3` cảnh** (cận đối thoại/vật đinh dùng khẩu mở `f/2.2` xóa phông mềm; toàn cảnh dùng `f/4.5`).
4. **Ẩn dụ thành nhân vật & set riêng (Analogy Rule):** Mọi câu ví von (*"kiểu như..."*, *"giống như..."*) bắt buộc dựng thành nhân vật/đạo cụ ẩn dụ thật trong bối cảnh riêng.
5. **Ngôn ngữ biển hiệu & bảng thông báo (`textures.js`):** Tuỳ chỉnh hoàn toàn theo chủ đề, quốc gia và thời đại của video (chủ đề VN dùng tiếng Việt với font `Be Vietnam Pro`; Mỹ/Anh dùng tiếng Anh; Nhật/Pháp/Hàn… dùng đúng ngôn ngữ bản địa). Không dùng lại biển hiệu mặc định sai quốc gia/thời đại.
6. **Camera 1 đường bay liên tục:**
   - Camera chuyển động **`≥ 83%` số frame**, không bao giờ đậu im.
   - Đổi bố cục mới mỗi **`≤ 2.2s`** (Short) bằng chuyển động máy quay; **tối đa `≤ 2` hard cuts/video** (cắt đúng nhịp mở đầu từ).
   - Xoay vòng **10 kiểu chuyển cảnh:** moving dissolve (6–10 frame), pull-back reveal từ macro, tilt-up reveal (vật → mặt), follow-object, orbit, foreground wipe, push-through cửa/vật thể, look-through iris, speed whip, X-ray/cutaway dive.
   - Luôn kẹp quỹ đạo camera nằm trong tường và trần của bối cảnh (không bay xuyên tường).

---

## 5. Quy trình Chạy Thực tế (3 Bước Bắt buộc)
1. **Kiểm nhanh bằng Proxy `WORKBENCH` + `qa_motion.py` (siêu nhanh):**
   ```powershell
   cd e:\Animation\animated-shorts-kit\code\blender
   python build.py
   & "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b -P scene.py -- --data data --out frames_proxy --frames 0-449 --aspect 9:16 --engine WORKBENCH --scale 0.5
   ffmpeg -y -framerate 30 -i frames_proxy\f%04d.jpg -c:v libx264 -pix_fmt yuv420p preview.mp4
   python ..\tools\qa_motion.py preview.mp4
   ```
2. **Kiểm Look-Dev & Chấm độc lập A–H (`≥ 14/16`, `G=2, H=2`):**
   - Render ảnh tĩnh giữa mỗi shot bằng `EEVEE --scale 1 --samples 16`, chạy `look_compare.py --measure` kiểm 6 chỉ số Ricks và giao agent chấm độc lập A–H.
3. **Render Full 2× Supersampling + FFmpeg Lanczos:**
   - Chạy `RENDER_BLENDER.bat` (render `--engine EEVEE --scale 2 --samples 16 --resume`, sau đó FFmpeg tự hạ độ phân giải bằng `flags=lanczos` + Soft Face Glow + phụ đề + audio `-14 LUFS`).

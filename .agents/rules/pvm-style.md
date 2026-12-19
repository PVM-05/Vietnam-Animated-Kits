# Phong cách & Mỹ thuật Kênh PVM (`@pvm219` · Chuẩn V15)

Chi tiết môi trường theo [quy chuẩn bối cảnh](pvm-environment-quality.md).
- **Chọn đúng 1 trong 2 nhánh chuẩn (chi tiết tại `animated-shorts-kit/SKILL.md`):**
  - **Nhánh A — PVM Studio Engine V15 (`code/pvm_engine/` + Blender 5.3.1 Cycles RTX, skill `blender-53-cycles`):** Mặc định cho mọi video hero/hành động/tương tác 3D thật.
    - **Nhân vật 360° Crisp Cel:** Đầu trắng tinh `#FFFFFF` **Crisp 2-Tone Cel (`NOT FLAT`)** có bóng lưỡi liềm xanh-tím nhạt theo hướng Sun thực + viền highlight trắng cạnh nắng + nhận bóng đổ thật (ban đêm vẫn trắng sạch) + `RageFlush` tím; **29 biểu cảm + `blend_emotions()` trộn vô hạn** chuyển mượt **11 frame (`f0..f10`, CẤM snap cứng 1f!)** + **Volume-Preserving Head Squash & Stretch Bounce**.
    - **Quần áo 360° & Mũ/Tóc:** UV trụ 360° thật (`1024×512` mặt trước/hông/lưng riêng — không nhân đôi cà vạt/khóa kéo sau lưng), bên sáng/bên tối theo Sun + nếp gấp vải + rim light + nhận bóng đổ thật; mũ/tóc gắn trục đầu tự nghiêng/nhún và có highlight riêng.
    - **Khung xương 3D 11 khớp chuẩn giải phẫu:** 1 chiếc giày bo tròn mịn mỗi chân (không lỗi 2 bàn chân), đi bộ tiến trục `-Y` giữ rộng hông `±0.15m` (không chéo chân chữ X, vung tay ngược nhịp, quay mặt đúng hướng đi), quỳ 1 gối 90° (không móc chữ J), và luôn quay ngực/mặt đối diện vật 3D cầm tay qua `PropGripSocket`.
    - **Ánh sáng & FX:** 1 nguồn Sun thực (`0.85°–1.3°`) đổ bóng realtime + `CloudGobo` + đèn pha đêm; World-Reactive FX (rãnh lõm 3D, tia lửa + khói bụi bám mũi cắt, móp va chạm, nốt nhạc 3D).
  - **Nhánh B — Three.js + Remotion (`code/src/`, skill `remotion-*` + `threejs-*`):** Cho video dựng nhanh, sơ đồ/bản đồ 2D-3D cách điệu mảng phẳng + InkPass `~3 px`.
  - Không lip-sync nhân vật. Hướng dẫn giọng và chữ chỉ áp dụng khi làm bản có tiếng hoặc chữ.
- **Bản sắc Người Việt & Ngôn ngữ Bối cảnh:**
  - Tập phát hành chính thức kể chuyện về người Việt, lịch sử/khoa học/đời sống Việt Nam (hoặc kỳ tích thế giới có góc nhìn kể chuyện tự nhiên cho khán giả Việt) với trang phục & đạo cụ đúng thời đại.
  - Biển hiệu thật trên vật thể ngoài đời (biển báo giao thông, số hiệu pháo, bản đồ) phải đúng ngôn ngữ & thời đại bối cảnh; cấm nhét câu dẫn lên biển hiệu (`S7_OVERLAY`).
- **Tùy chọn phát hành có tiếng và phụ đề:**
  - Phụ đề `Be Vietnam Pro Black 900`, chữ trắng viền đen, đổi tức thì (`Hard-Swap`) theo cụm nghĩa 1–2 từ (tối đa 3 từ với tên riêng/từ ghép/số+đơn vị), tâm dọc `70,5%`. Tô màu: `[[Từ Khóa / Nhân Vật]]` `#FFD43B`, `{{Địa Danh}}` `#4DABF7`, `<<Số Liệu>>` `#FF922B`.
  - Giọng dẫn chuẩn Bắc (`-14 LUFS`, BGM `-15` đến `-16 dB` ducked, Foley CC0 khớp từng hành động); watermark `PVM · @pvm219` góc trên trái cho bản phát hành. **Kết Short cắt cụt ngay câu chốt (ZERO CTA trong voice-over)**; câu kêu gọi bình luận *"kể cho tôi và mọi người nghe ở bình luận nhé"* chỉ đặt ở Mô tả YouTube.

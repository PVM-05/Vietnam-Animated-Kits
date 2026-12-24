# Phong cách & Mỹ thuật Kênh PVM (`@pvm219`)

> Khi mâu thuẫn, theo [hướng dẫn Minh đã chốt](../../animated-shorts-kit/references/19_MINH_DIRECTION.md).

Chi tiết môi trường theo [quy chuẩn bối cảnh](pvm-environment-quality.md).
- **Đầu trắng trọn vẹn nhìn từ mọi phía.** Tóc, mũ, kính chỉ là phụ kiện đặt lên. Tóc là mảng nhỏ ở đỉnh, không bọc nửa đầu hay gáy. Áp dụng cho cả lính và đám đông. Thân áo bo tròn liền khối.
- **Chọn 1 trong các nhánh (chi tiết tại `animated-shorts-kit/SKILL.md`):**
  - **Nhánh A — PVM Studio Engine (`code/pvm_engine/` + Blender 5.3.1 Cycles RTX, skill `blender-53-cycles`):** Mặc định cho tập mới.
    - **Nhân vật 360° Crisp Cel:** Đầu trắng phẳng `#FFFFFF`, chỉ một viền bóng xanh-tím nhạt sát mép khuất nắng, không tô khối tròn + nhận bóng đổ thật (ban đêm vẫn trắng sạch) + `RageFlush` tím; **29 biểu cảm + `blend_emotions()` trộn vô hạn** đổi nét mặt **trong 1 khung rồi giữ**, như số đo trên mười Short của Ricks; đầu nhún nhẹ theo để thấy phản ứng. Kiểu chuyển 11 khung cũ gọi bằng `swap='ease'`.
    - **Quần áo 360° & Mũ/Tóc:** UV trụ 360° thật (`1024×512` mặt trước/hông/lưng riêng — không nhân đôi cà vạt/khóa kéo sau lưng), bên sáng/bên tối theo Sun + nếp gấp vải + rim light + nhận bóng đổ thật; mũ/tóc gắn trục đầu tự nghiêng/nhún và có highlight riêng.
    - **Khung xương 3D 11 khớp chuẩn giải phẫu:** 1 chiếc giày bo tròn mịn mỗi chân (không lỗi 2 bàn chân), đi bộ tiến trục `-Y` giữ rộng hông `±0.15m` (không chéo chân chữ X, vung tay ngược nhịp, quay mặt đúng hướng đi), quỳ 1 gối 90° (không móc chữ J), và luôn quay ngực/mặt đối diện vật 3D cầm tay qua `PropGripSocket`.
    - **Ánh sáng & FX:** 1 nguồn Sun thực (`0.85°–1.3°`) đổ bóng realtime + `CloudGobo` + đèn pha đêm; World-Reactive FX (rãnh lõm 3D, tia lửa + khói bụi bám mũi cắt, móp va chạm, nốt nhạc 3D).
  - **Nhánh B — Three.js + Remotion (`code/src/`, [thư viện tùy chọn](../library/INDEX.md)):** Cho video dựng nhanh, sơ đồ/bản đồ 2D-3D cách điệu mảng phẳng + InkPass `~3 px`.
  - **Nhánh C — ModernGL (`projects/chuyen-bay/`, [hướng dẫn](../../animated-shorts-kit/references/20_MODERNGL_ROUTE.md)):** `projects/chuyen-bay` là phim đầu tiên. Phim ModernGL mới dùng engine chung `code/pvm_gl`, xem [hướng dẫn](../../animated-shorts-kit/references/26_PVM_GL.md).
  - Người kể chuyện đọc toàn bộ lời. Nhân vật nhép miệng theo người kể ở câu nói về lời của họ, ngậm miệng ở câu tường thuật. Rig Blender chưa có nhép miệng thì giữ biểu cảm, không tự nhận là đã có.
- **Bản sắc Người Việt & Ngôn ngữ Bối cảnh:**
  - Tập phát hành chính thức kể chuyện về người Việt, lịch sử/khoa học/đời sống Việt Nam (hoặc kỳ tích thế giới có góc nhìn kể chuyện tự nhiên cho khán giả Việt) với trang phục & đạo cụ đúng thời đại.
  - Biển hiệu thật trên vật thể ngoài đời (biển báo giao thông, số hiệu pháo, bản đồ) phải đúng ngôn ngữ & thời đại bối cảnh; cấm nhét câu dẫn lên biển hiệu (`S7_OVERLAY`).
- **Tùy chọn phát hành có tiếng và phụ đề:** (mặc định không đặt chữ lên hình, chỉ thêm phụ đề hoặc watermark khi Minh yêu cầu)
  - Phụ đề `Be Vietnam Pro Black 900`, chữ trắng viền đen, đổi tức thì (`Hard-Swap`) theo cụm nghĩa 1–2 từ (tối đa 3 từ với tên riêng/từ ghép/số+đơn vị), tâm dọc `70,5%`. Tô màu: `[[Từ Khóa / Nhân Vật]]` `#FFD43B`, `{{Địa Danh}}` `#4DABF7`, `<<Số Liệu>>` `#FF922B`.
  - Giọng dẫn theo lựa chọn của từng dự án. `chuyen-bay` dùng OmniVoice giọng A ở `E:/Ommivoice`, không dùng giọng PVM. Dự án khác chưa chốt giọng thì hỏi Minh. Mức âm (`-14 LUFS`, BGM `-15` đến `-16 dB` ducked, Foley CC0 khớp từng hành động); watermark `PVM · @pvm219` góc trên trái cho bản phát hành. **Kết Short cắt cụt ngay câu chốt (ZERO CTA trong voice-over)**; câu kêu gọi bình luận *"kể cho tôi và mọi người nghe ở bình luận nhé"* chỉ đặt ở Mô tả YouTube.

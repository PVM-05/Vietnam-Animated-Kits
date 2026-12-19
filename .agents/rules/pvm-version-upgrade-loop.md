# Vòng Lặp Nâng Cấp & Kiểm Định PVM (`V-Loop · V15`)

> Áp dụng cho mọi đợt nâng cấp đồ họa (`V(n) → V(n+1)`), đối chiếu frame-by-frame và dựng cảnh hero. Thông số chi tiết Blender 5.3.1 Cycles RTX xem tại skill `blender-53-cycles`.

- **Không duyệt chỉ qua ảnh nhỏ:** Luôn soi ảnh cắt zoom 1:1 tại các điểm tiếp xúc:
  - **Bàn chân & Giày:** đúng 1 chiếc giày bo tròn mịn mỗi cổ chân (0 lỗi 2 bàn chân, 0 chìm đất).
  - **Bước đi & Dáng đứng:** chân bước dọc `-Y` giữ rộng hông (0 bắt chéo chữ X), tay vung tự nhiên.
  - **Quỳ & Cầm vật 3D:** nhân vật quay mặt đối diện vật 3D, 2 khuỷu tay cong tự nhiên kẹp tay cầm, gối sau quỳ 90° (0 móc chữ J).
  - **Quay 360° & Biểu cảm:** kiểm tra 0°/45°/90°/135°/180° khi thêm quần áo/mũ mới, và kiểm tra dải chuyển biểu cảm mượt 11f (`f0..f10`) + Head Squash & Bounce.
- **Check-frame tối thiểu:** Cấm tự render hàng trăm/2.000 frame khi chưa được chủ kênh duyệt; chỉ chạy **Pha 1 Check-Frames** → vá phẫu thuật tối đa 3 pass → chỉ chạy **Pha 2 Full 30fps** (`use_persistent_data=False`, resumable PNG) sau khi chốt.
- Kiểm tra các cổng áp dụng theo [V15](../../animated-shorts-kit/code/pvm_engine/V15.md). Ghi riêng NOT_APPLICABLE và kiểm tra của cảnh lưu trữ.
- **Sửa tận gốc ở engine chung:** Mọi lỗi hệ thống lặp lại (UV 360°, giày, dáng đi/quỳ, seam rãnh cắt, shader đầu/áo/mũ) bắt buộc sửa trực tiếp trong `code/pvm_engine/`, không vá tạm rời rạc từng cảnh.
- **Bảo mật dữ liệu tham chiếu:** Frame gốc video tham chiếu & bảng đối chiếu SBS chỉ lưu cục bộ ngoài repo (`E:\remotion-tmp\study_tree\`), cấm copy/nhúng vào repo hay artifact.

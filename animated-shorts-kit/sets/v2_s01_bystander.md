# Phiếu Thiết kế Bối cảnh 3D — `v2_s01_bystander` (Short 9:16: Hiệu ứng Người ngoài cuộc)

1. **Nơi, thời đại, giờ, thời tiết, không khí:**
   - **Phố Việt Nam hiện đại** (`s01_hook`, `s05_street_tip`, `s06_outro`): buổi chiều nắng dịu / vàng ấm (`SkyWeather3D` `sunny` & `golden`), không khí phố xá tấp nập đối lập với cảm giác cô đơn giữa đám đông.
   - **Phòng thí nghiệm Tâm lý 1968** (`s02_lab`): không gian nội thất cổ điển thập niên 1968 (tường ốp gỗ, bàn thí nghiệm, ghế gỗ, cửa thông gió nhả khói trắng 3D chuyển động).
   - **Phòng phân tích dữ liệu & sơ đồ tâm lý** (`s03_chart`, `s04_brain`): studio ấm áp, tường gạch/panel, giá sách `BookshelfVN`, bàn máy tính, biểu đồ cột 3D `75%` vs `10%` và sơ đồ phân tán trách nhiệm.
2. **Ảnh tham khảo & chi tiết quan sát:**
   - Dựa trên ảnh tư liệu chuẩn Việt Nam hiện đại (`TẠP HÓA MINH ANH`, nhà ống 3 tầng, vỉa hè bó vỉa vàng–đen, quán trà đá, dây điện, xe chạy) và ảnh tư liệu thí nghiệm *Smoke-filled room* (Latané & Darley 1968: phòng chờ có bàn ghế, lỗ thông gió phả khói trắng mờ).
3. **Vật chính của từng cảnh:**
   - `s01_hook`: Người gặp sự cố trên vỉa hè giữa đám đông đi lướt qua.
   - `s02_lab`: Căn phòng thí nghiệm 1968 có làn khói trắng 3D bay ra từ cửa thông gió.
   - `s03_chart`: Biểu đồ cột 3D `CompareScale3D` (`1 MÌNH: 75%` vs `3 NGƯỜI: 10%`).
   - `s04_brain`: Bảng sơ đồ 3D phân tán trách nhiệm giữa nhóm người.
   - `s05_street_tip` & `s06_outro`: `pvm_host` chỉ đích danh người áo xanh giữa phố đông VN.
4. **Đồ vật 3 lớp chiều sâu:**
   - *Tiền cảnh:* vạch kẻ đường, xe chạy (`MovingTrafficVN`), bó vỉa vàng–đen, thùng gỗ/xe đẩy, thảm sàn.
   - *Trung cảnh:* nhân vật chính, đám đông đa dạng (`Crowd`), bàn ghế, biểu đồ 3D, quán trà đá, tủ mát `BeverageCoolerVN`.
   - *Hậu cảnh:* dãy `TubeHouseVN` nối dài vượt mép khung + `CityBackdropVN` tầng 2 + `SkyWeather3D` (mây 3D trôi nhẹ).
5. **Dấu hiệu câu chuyện & chuyển động môi trường:**
   - Dòng xe máy/ô tô chạy liên tục, mây trôi trên trời, làn khói trắng 3D dâng lên ở `s02_lab`, cột dữ liệu 3D tăng/giảm, đám đông đi bộ và phản ứng đồng bộ lời kể.

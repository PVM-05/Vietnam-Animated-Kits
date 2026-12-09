# Phiếu thiết kế bối cảnh 3D — `v2_s02_broken_window` (9:16 Short)

## 1. Nơi, thời đại, giờ, thời tiết, không khí câu chuyện
- **Bối cảnh A (Khu phố giàu Palo Alto, 1969 — ban ngày nắng đẹp):** Đường phố văn minh sạch sẽ (`StreetRowVN context="trung_tam"`), bầu trời xanh mây 3D (`SkyWeather3D weather="sunny"`), đàn chim bay xa (`AmbientLife3D`). Không khí bất ngờ, kịch tính khi kính xe bị đập vỡ ngay Frame 0.
- **Bối cảnh B (Bàn tư liệu & không gian sơ đồ 3D — ánh sáng studio ấm):** Dùng cho `Newspaper3D` (báo cổ 1969), `CrowdStat3D` (thống kê 24 giờ), `DominoChain3D` (chuỗi phản ứng dây chuyền).
- **Bối cảnh C (Con ngõ khu dân cư Việt Nam hiện đại — hoàng hôn sang sáng):** `StreetRowVN context="khu_dan_cu"` có ngõ nhỏ `AlleyGapVN` (`NGÕ 42`), cây bàng `TreeVN`, quán trà đá vỉa hè, bầu trời hoàng hôn `SkyWeather3D weather="golden"` + `AmbientLife3D`. Không khí gần gũi, đời thường, chuyển sang tươi sáng ở câu chốt.

## 2. Tham khảo & Chi tiết đặc trưng
- Dựa theo bộ chuẩn kiến trúc đô thị PVM (`StreetRowVN`, `TubeHouseVN v3`, `CityBackdropVN v2`) và các công thức kể chuyện điện ảnh (`Newspaper3D`, `CrowdStat3D`, `DominoChain3D`).
- Chi tiết nhận diện: ô tô cổ `boxy-sedan-70s-7d55f7.glb` đỗ bên lề, cột đèn, ghế đá, dãy nhà mặt kính/nhà phố liền kề kéo vượt mép khung máy, biển `NGÕ 42`, túi rác đen chồng chất đầu ngõ, thùng rác công cộng.

## 3. Vật chính của cảnh
- **Cảnh 1, 2, 4, 5:** Chiếc ô tô đỗ ven đường (`boxy-sedan-70s-7d55f7.glb`) + giáo sư Zimbardo cầm búa + đám đông vây quanh (`Crowd`).
- **Cảnh 3, 6:** `Newspaper3D` (tít báo *"7 NGÀY NGUYÊN VẸN"*), `CrowdStat3D`, `DominoChain3D`.
- **Cảnh 7, 8:** Con ngõ `NGÕ 42` + đống túi rác đầu ngõ (cảnh 7) → con ngõ sạch đẹp + `pvm_host` (cảnh 8).

## 4. Đồ vật cho 3 lớp chiều sâu
- **Tiền cảnh:** Bó vỉa đường, ghế đá / thùng rác / bụi cây lệch biên khung hình (tạo parallax, không che mặt nhân vật & vùng phụ đề).
- **Trung cảnh:** Ô tô chính, nhân vật giáo sư Zimbardo, đám đông `Crowd`, biển ngõ `NGÕ 42`, xe máy đỗ, quán trà đá, bảng `Newspaper3D` / `DominoChain3D`.
- **Hậu cảnh:** Dãy nhà `StreetRowVN` vượt hai mép khung máy + tầng 2 `CityBackdropVN` + bầu trời `SkyWeather3D` + chim bay `AmbientLife3D`.

## 5. Dấu hiệu câu chuyện & Hoạt động đang diễn ra
- **Dấu hiệu câu chuyện (≥ 5):** (1) Ô tô đỗ không biển số bị đập vỡ kính, (2) Vòng bút sáp đỏ trên tờ báo cổ `"7 NGÀY"`, (3) Đám đông mặc vest vây quanh tháo xe, (4) Hàng domino đổ rạp dây chuyền, (5) Đống túi rác chất cao ngay bên cạnh biển `"NGÕ 42"`.
- **Hoạt động & Chuyển động môi trường (≥ 4):** Giáo sư vung búa đập xe, đám đông xô đẩy phản ứng, dòng xe `MovingTrafficVN` chạy ngang, mây `SkyWeather3D` trôi, chim `AmbientLife3D` bay, hạt bụi trong cảnh sơ đồ 3D.

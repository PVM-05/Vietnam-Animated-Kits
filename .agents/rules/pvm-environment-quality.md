---
trigger: always_on
description: Quy chuẩn chất lượng bối cảnh 3D (sets/<ten>.md, >=20 vật cảnh toàn, thang A-H >=14/16, references/golden/)
---

# Quy chuẩn Chất lượng Bối cảnh 3D & Tự đánh giá PVM (`pvm-environment-quality.md`)

> **Áp dụng cho mọi bối cảnh của mọi video (Short & Long-form).**
> Low-poly được, sơ sài thì không. Người xem tắt tiếng phải biết ngay đang ở đâu, thời nào, chuyện gì đang xảy ra.

---

## 1. Thiết kế trước khi code (`sets/<ten>.md`)
Trước khi viết code cho bất kỳ bối cảnh mới nào, bắt buộc lập phiếu `e:\Animation\animated-shorts-kit\sets\<ten>.md` (theo mẫu `sets/_template_set.md`) gồm đủ 5 mục:
1. **Nơi, thời đại, giờ, thời tiết, không khí câu chuyện.**
2. **3–5 ảnh tham khảo thật** và danh sách chi tiết nhìn thấy trong ảnh (nếu không tìm được ảnh tham khảo phải ghi rõ lý do).
3. **Vật chính của cảnh.**
4. **Đồ vật cho 3 lớp chiều sâu:** tiền cảnh, trung cảnh, hậu cảnh.
5. **Dấu hiệu câu chuyện** và **các hoạt động đang diễn ra**.

---

## 2. Mức tối thiểu cho cảnh toàn và cảnh trung

| Hạng mục | Mức tối thiểu |
|---|---|
| Lớp chiều sâu | **3 lớp** (tiền – trung – hậu), hậu cảnh nhạt hơn vật chính |
| Loại đồ vật khác nhau thấy được | **≥ 20** ở cảnh toàn, **≥ 8** ở cảnh trung |
| Dấu hiệu câu chuyện | **≥ 5** |
| Hoạt động khác nhau cùng lúc (nơi đông người) | **≥ 4** |
| Chuyển động môi trường | **≥ 3** (cây, khói, vải, xe, chim, bụi, đèn, nước) |
| Mảng phẳng trống | **Không mảng nào > 15% khung hình**, trừ bầu trời |

- **Ngoại lệ cảnh cố ý vắng** (đêm khuya, hoang đảo, phòng giam): được phép giảm số người và đồ vật nhưng **phải ghi rõ lý do trong phiếu `sets/<ten>.md`** và bù lại bằng ánh sáng, kết cấu bề mặt và chuyển động môi trường.

---

## 3. Cách dựng 3D
1. Đồ vật phải có hình dáng nhận ra được. **Cấm dùng khối hộp hoặc khối trụ trơn đứng thay cho đồ thật.**
2. Tường phải có cửa, khung, ban công, ống nước, vết cũ / texture gạch–sơn. Mặt đất có gạch, vết nứt, nắp cống, lá, đồ rơi.
3. Đồ vật lặp lại phải thay đổi kích cỡ, màu sắc, góc xoay theo `seed`.
4. Đám đông đứng lệch nhau, quay nhiều hướng, cao thấp khác nhau, cầm đồ, mỗi người một nhịp hành động.
5. Tiền cảnh dùng để tạo khung chiều sâu, tuyệt đối không che vật chính hay vùng phụ đề.
6. Không vật nào xuyên nhau, lơ lửng trên không hay chìm xuống đất.
7. Đúng thời đại và địa phương; **vật thể đời sau và biển hiệu sai quốc gia/ngôn ngữ tuyệt đối không được xuất hiện** (ví dụ: cấm dùng `StreetRowVN` có biển `"NGÂN HÀNG TMCP"` tiếng Việt trong cảnh nước ngoài như Mỹ năm 1969).
8. Dồn chi tiết vào vùng máy quay nhìn thấy; cảnh cận bắt buộc có chi tiết cỡ nhỏ riêng.
9. Khi có số lượng lớn vật thể giống nhau, dùng instancing để không làm chậm render.
10. **CẤM để khoảng trống thừa thãi ở rìa khung máy / cuối dãy hậu cảnh:** Mọi cảnh ngoài trời bắt buộc kéo dài dãy nhà, cây cối, núi đồi hoặc lớp hậu cảnh (`CityBackdropVN` / bối cảnh tương ứng) **vượt khỏi mép trái và mép phải góc máy**, tuyệt đối không để dãy nhà cụt lủn lộ nền trống hai bên.
11. **Bầu trời ngoài trời phải sinh động theo thời tiết (`SkyWeather3D`):** Tuyệt đối không để bầu trời một màu phẳng trơn; bắt buộc có mây 3D chuyển động đúng kiểu thời tiết (nắng đẹp, hoàng hôn, u ám, đêm có mây + trăng/sao, mưa rơi chéo, bão có mây đen & chớp).
12. **Đa dạng kiến trúc, cây cối, giao thông và tường nội thất theo đúng ngữ cảnh câu chuyện:** Cấm lặp lại một khuôn nhà hoặc trộn kiến trúc lệch ngữ cảnh (ví dụ cao ốc kính giữa làng quê). Dùng `StreetRowVN(context, seed)` (`pho_co`, `khu_dan_cu`, `trung_tam`, `ven_do_cho`, `cong_truong`), `CityBackdropVN(context)`, `TreeVN(species, seed)`, `MovingTrafficVN(context)` và `makeInteriorWallTex(style)` sao cho mỗi khu vực vừa đa dạng hình khối/độ cao/thụt thò mặt tiền `Z`/ngõ ngắt phố, vừa đồng nhất tuyệt đối với bối cảnh trong `sets/<ten>.md`.
13. **Ngõ hẻm & lối vào bắt buộc có chiều sâu phối cảnh thật (`AlleyGapVN` sâu 16m):** Cấm dựng cổng ngõ rồi bịt ngay bằng một bức tường phẳng phía sau. Mọi con ngõ/hành lang phải có 2 dãy tường nhà thu sâu vào trong, cửa nhỏ, ban công đua ra, cục nóng điều hòa, rãnh thoát nước, dây điện và đèn ngõ nhỏ dần về điểm tụ xa.

---

## 4. Tự đánh giá độc lập (Thang 8 tiêu chí A–H, tổng 16 điểm)
Sau khi dựng xong bối cảnh, render ảnh tĩnh ở **mọi góc máy của cảnh**. Giao cho **một agent chấm độc lập** — agent này **chỉ nhận ảnh các góc máy + ảnh chuẩn (`references/golden/`)**, **KHÔNG nhận lời giải thích của agent dựng**.

| Tiêu chí | Điểm (0–2) |
|---|---|
| **A.** Nhận ra nơi và thời đại | 0 / 1 / 2 |
| **B.** Thấy được chuyện đang xảy ra | 0 / 1 / 2 |
| **C.** Chiều sâu 3 lớp | 0 / 1 / 2 |
| **D.** Độ dày chi tiết, không mảng trống (> 15%) | 0 / 1 / 2 |
| **E.** Sự sống: hành động, chuyển động | 0 / 1 / 2 |
| **F.** Vật chính nổi bật | 0 / 1 / 2 |
| **G.** Đồ vật ra hình, không khối tạm | 0 / 1 / 2 |
| **H.** Không lỗi xuyên, lơ lửng, che khuất | 0 / 1 / 2 |

- **Thang điểm:** `0` = không đạt, `1` = còn thiếu rõ, `2` = đạt như ảnh chuẩn.
- **Điều kiện ĐẠT bắt buộc:**
  - Tổng điểm **≥ 14 / 16**
  - **Không có tiêu chí nào = 0**
  - **Tiêu chí G = 2 và H = 2**
- Mỗi điểm trừ phải ghi rõ: **góc máy, vị trí trên khung, và cách sửa cụ thể**.
- Đếm đồ vật, đo mảng phẳng trống (`code/tools/check_env_metrics.py`), và kiểm va chạm (`gates.ts`) **bằng code khi làm được**, không đoán bằng mắt.

---

## 5. Vòng tự cải tiến & Lưu trữ sau mỗi video
- **Tối đa 4 vòng cải tiến:** Mỗi vòng sửa **3 lỗi nặng nhất** → render lại các góc máy → chấm độc lập lại. Nếu hết 4 vòng vẫn chưa đạt thì **dừng**, báo chủ kênh còn thiếu gì và vì sao.
- **Contact sheet toàn video:** Luôn kiểm tra contact sheet toàn video vì ảnh tĩnh không lộ lỗi chuyển động.
- **Sau mỗi video:**
  1. Đưa đồ vật, hành động, hiệu ứng mới vào `code/src/engine/kits/` hoặc `code/src/engine/fx/` và ghi vào `CATALOG.md`.
  2. Ghi vào `learnings.md`: lỗi gặp, nguyên nhân, cách sửa.
  3. **Lỗi lặp lại lần thứ 2** bắt buộc sửa tận gốc trong engine hoặc thêm kiểm tra tự động bằng code.
  4. Video tiếp theo bắt buộc đọc `learnings.md` và `CATALOG.md` trước khi dựng.

---

## 6. Thư viện Ảnh chuẩn (`references/golden/`)
- Lưu ảnh đã được chủ kênh duyệt tại `e:\Animation\animated-shorts-kit\references\golden/`, chia 5 loại:
  - `pho/` (phố thị, đường phố, cửa hàng)
  - `trong_nha/` (phòng khách, văn phòng, lớp học, nội thất)
  - `thien_nhien/` (làng quê, sông nước, rừng núi)
  - `lich_su/` (bối cảnh lịch sử Việt Nam / thế giới)
  - `dem/` (ban đêm, mất điện, bí ẩn)
- Chưa có ảnh chuẩn cho loại nào thì gửi chủ kênh duyệt cảnh đầu tiên.
- **CHỈ CHỦ KÊNH mới có quyền thêm hoặc thay ảnh chuẩn.**

---

## 7. Giới hạn & Bàn giao
- **TUYỆT ĐỐI CẤM** tự hạ ngưỡng, sửa thang điểm hay chọn góc máy né chỗ xấu để ép đạt.
- Muốn đổi bất kỳ quy tắc nào phải đề xuất và chờ chủ kênh duyệt.
- Khi bàn giao mỗi bối cảnh/video, luôn gửi kèm: **(1) ảnh tất cả các góc máy, (2) bảng điểm từng vòng chấm, (3) các điểm còn yếu.**

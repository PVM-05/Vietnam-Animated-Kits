---
trigger: always_on
description: Quy tắc phong cách người que 3D, phụ đề tiếng Việt, chống reup 3 lớp và mật độ bối cảnh PVM
---

# Quy tắc Phong cách & Nhận diện Kênh PVM (`@pvm219`)

## 1. Phong cách mỹ thuật cốt lõi (Bắt buộc giữ 100%)
- **Nhân vật người que PVM:**
  - Đầu tròn trắng `#fdf9f6` (**luôn giữ mặt trắng sáng nổi bật**, không bị ánh sáng tối của cảnh làm xám xịt), mắt chấm + miệng nét đơn, tay chân que mảnh tối màu + bàn tay tròn, viền mực `#241726` / `#2b2920` dày hơn ở cạnh dưới, tỷ lệ thân `1.5–2` đầu, nhận diện rõ qua trang phục và phụ kiện.
  - **Cấm khung hình chỉ thấy chân/thân không thấy mặt:** Mọi khung hình phải thấy rõ mặt nhân vật hoặc một đồ vật câu chuyện đang hoạt động có bối cảnh xung quanh (chỉ ngoại lệ cận đồ vật có tên đang diễn ra hành động).
  - **Tạo hình sát đời thực:** Với nhân vật có thật, danh nhân, doanh nhân, nhân vật lịch sử hoặc ngành nghề đặc thù, **bắt buộc tra cứu và mô phỏng đúng đặc điểm nhận diện ngoài đời thật** (kiểu tóc, kính, râu/ria mép, mũ/nón, trang phục, phụ kiện) trong khuôn khổ người que của kênh.
  - **Khác biệt hình khối (`S9_TWINS`):** Mọi cặp nhân vật chính cùng xuất hiện phải khác nhau tối thiểu **2 đặc điểm hình khối** (mũ, kiểu tóc, dáng `scale`/`wide`, trang phục, kính/ria mép) — không chỉ đổi màu áo.
- **Bối cảnh 3D & Ánh sáng:**
  - Low-poly sạch sẽ, vật liệu flat toon (`lookToon`), texture Canvas2D sắc nét, bảng màu tương phản ấm (cam/đỏ/vàng kem) – lạnh (xanh cổ vịt/xanh dương), không đen bệt.
  - Luôn bật khử răng cưa (`gl={{antialias: true}}`, `multisampling={8}`, `SMAAEffect`) và render **Full light** (`REMOTION_LOOK=full`).
  - Điều phối ánh sáng (`look.ts`: `day`, `golden`, `night`, `INTERIOR`, `spot`, `sunsweep`) theo mạch cảm xúc câu chuyện.
- **Biển hiệu trong thế giới 3D & Bộ đếm HUD (`StoryHUD.tsx`):**
  - Biển hiệu cửa hàng/nhà ga/bến tàu trong 3D phải **100% chân thực ngoài đời** (Việt hóa bằng `Be Vietnam Pro` cho bối cảnh VN).
  - **TUYỆT ĐỐI KHÔNG** nhét chữ dẫn chuyện (như *"GIỜ THỨ 12 - 24"*, *"ĐÊM KHÔNG ĐÈN"*) lên biển hiệu cửa hàng (vi phạm lỗi cứng `S7_OVERLAY`).
  - Mọi mốc thời gian/tiến trình câu chuyện dùng **`StoryHUD.tsx`** (`survival_clock`, `history_year`, `mystery_case`, `life_clock`).

## 2. Phụ đề tiếng Việt & Lớp phủ được phép (`S6_CAPTION`, `S7_OVERLAY`)
- **Chỉ cho phép duy nhất 3 lớp phủ trên khung hình:** `Caption`, `StoryHUD`, `Watermark` (không đặt huy hiệu cố định ở góc trên trái vì bị nút Play/Loa YouTube Shorts đè lên).
- **Phụ đề:** Font `Be Vietnam Pro` Black (`900`), tự động viết hoa chữ cái đầu + tô màu 3 nhóm từ khóa:
  - `[[Tên Nhân Vật]]`: Vàng `#FFD43B`
  - `{{Tên Địa Danh}}`: Xanh ngọc `#4DABF7`
  - `<<Kỹ Năng / Sản Phẩm / Số Liệu>>`: Cam sáng `#FF922B`
- **Ngắt dòng theo cụm nghĩa:** Kịch bản dùng dấu `|` đánh dấu điểm ngắt cụm; **cấm tách đôi từ ghép, tên riêng, số + đơn vị hoặc thẻ `[[ ]]/{{ }}/<< >>`**.

## 3. Chống Reup 3 lớp & Chất riêng kênh PVM
1. **Watermark bám vùng nhân vật ([Video.tsx](file:///e:/Animation/animated-shorts-kit/code/src/engine/render/Video.tsx)):** Giữ chữ mờ `PVM · @pvm219` di chuyển theo quỹ đạo nhẹ **quanh vùng mặt/vai chủ thể** (`cc.anchor`), độ rõ vừa phải (không quá mờ dễ bị AI xóa trên nền trơn, không quá đậm gây rối mắt).
2. **Dấu riêng trong thế giới 3D ([BrandMark3D.tsx](file:///e:/Animation/animated-shorts-kit/code/src/engine/fx/BrandMark3D.tsx)):** Gắn biểu tượng `PVM` nhỏ gọn lên thùng hàng, góc tường, sổ tay hoặc đạo cụ hiện đại. **TUYỆT ĐỐI tránh đặt lên công trình, hiện vật hay vị trí làm sai bối cảnh lịch sử** (luôn gắn `era="historical"` cho cảnh lịch sử).
3. **Chất riêng không thể sao chép:**
   - **Giọng đọc AI đồng nhất toàn bộ video:** Mặc định dùng **giọng AI OmniVoice thuần** (KHÔNG clone giọng thật của chủ kênh trừ khi có yêu cầu riêng `PVM_USE_HUMAN_VOICE=1`), tách mệnh đề ngắn 8–16 từ, cắt khoảng lặng sạch `-58 dB` đệm `90ms`, ngữ điệu động `mood` + phân vai `speaker` + hậu kỳ `-14 LUFS` qua `code/tools/pvm_voice.py`.
   - **Nhân vật dẫn chuyện đặc trưng:** Sử dụng **`pvm_host`** (đã dựng bằng code trong `chars/charparts.ts` & `chars_full/charparts.ts`) ở đoạn mở/chuyển/kết khi phù hợp thể loại.
   - **Câu chốt quen thuộc:** Kết video bằng câu chốt tự nhiên, gần gũi theo mẫu **"kể cho tôi và mọi người nghe ở bình luận nhé"** (KHÔNG dùng *"kể cho PVM"* để giữ cảm giác trò chuyện chân thật giữa người kể và khán giả).

## 4. Quy chuẩn Mật độ Bối cảnh 3D & Chi tiết Việt Nam (Bài học rút kinh nghiệm bắt buộc)
1. **Không để khoảng thừa trống rỗng (trần trống / tường trống / đường xám trơn):**
   - Không dựng phòng kiểu nhà kho quá rộng/cao khiến dải trần hoặc sàn trống chiếm phần lớn khung hình; thiết kế phòng đúng tỷ lệ thực (cao ~`3.6–3.8m`) và đặt góc máy đủ gần để đồ đạc + nhân vật lấp đầy khung `16:9` / `9:16`.
2. **Mọi vật treo phải gắn sát kết cấu thật:**
   - Đèn trần bắt buộc có đế chụp gắn sát mặt trần thật và dây nối liền xuống chao đèn; điều hòa, đồng hồ, tranh, lịch bloc áp sát mặt tường — tuyệt đối không để vật thể lơ lửng.
3. **Cửa hàng & lối vào phải có hốc không gian sâu thật sự (KHÔNG dán phẳng lên 1 bức tường):**
   - Mặt tiền cửa hàng phải dựng tường tách khối (trụ trái, trụ phải, đà trên) tạo **hốc cửa mở sâu vào trong** có khung cửa/cửa cuốn, quầy thu ngân, tủ mát, kệ hàng nhiều tầng và nền nhà bên trong — tuyệt đối không dùng 1 khối tường phẳng bịt kín khiến kệ hàng nổi trơ trên tường.
4. **Đường phố Việt Nam hiện đại (`vietnam_modern`, [vn_props.tsx](file:///e:/Animation/animated-shorts-kit/code/src/engine/kits/vn_props.tsx)):**
   - *Áp dụng riêng cho bối cảnh Việt Nam hiện đại; các thời đại/quốc gia/thiên nhiên khác dựng theo đúng phiếu `sets/<ten>.md` và `style_packs.ts`.*
   - Luôn bố trí đủ bó vỉa vàng–đen, vạch kẻ đường trắng, nắp cống, thùng rác xanh, cột điện + dây điện trên không, quán trà đá vỉa hè (ô dù, bàn phích nước, ghế nhựa đỏ/xanh), bình nước lọc 20L, xe đẩy hàng rong, xe máy đỗ, dòng xe di chuyển, mái hiên sọc và dãy nhà phố liền kề.
5. **Nội thất nhà Việt Nam hiện đại (`vietnam_modern`):**
   - *Áp dụng riêng cho bối cảnh nhà ở Việt Nam hiện đại; nội thất cổ đại/lịch sử/nước ngoài dựng theo đúng phiếu `sets/<ten>.md`.*
   - Phòng khách VN hiện đại tối thiểu có sofa, bàn trà (ấm chén, đĩa quả, điều khiển) trên thảm, tivi + loa + router Wi-Fi, điều hòa có đèn LED, quạt cây, đồng hồ treo tường, lịch bloc đỏ–vàng, cửa sổ có rèm, tủ sách, chậu cây; các thiết bị điện (đèn, tivi, điều hòa, quạt, router) phải **tắt/bật khớp đúng mạch câu chuyện**.
6. **Nhà kế bên & Phương tiện chuyển động (áp dụng cho bối cảnh Việt Nam hiện đại; cảnh khác theo phiếu `sets/<ten>.md`):**
   - Mọi ngôi nhà liền kề trong bối cảnh phố Việt Nam hiện đại bắt buộc có **texture tường gạch/sơn nhiều sắc độ**, mái hiên, biển hiệu cửa tiệm thật, cửa chớp/cửa sổ, ban công lan can sắt, chậu cây và cục nóng điều hòa (`TubeHouseVN`).
   - Các phương tiện trên đường phố hiện đại (xe máy, ô tô, xe tải) phải **chuyển động thực tế dọc làn đường** (`MovingTrafficVN`) thay vì chỉ đặt đứng yên hoặc dùng khối hộp đơn điệu.
   - Quy trình tra cứu, tải bổ sung và giấy phép tài nguyên 3D xem duy nhất tại [CATALOG.md](file:///e:/Animation/animated-shorts-kit/CATALOG.md) và [CREDITS.md](file:///e:/Animation/animated-shorts-kit/CREDITS.md).

# Hướng dẫn Minh đã chốt khi duyệt hình

Rút từ các lượt duyệt dự án `chuyen-bay` (12/2026). Áp dụng cho mọi tập mới theo phong cách Ricks Clips. Khi mục nào khác tài liệu cũ, theo mục ở đây.

## Nhân vật

- Cao khoảng ba đầu, mặt trắng phẳng, ít nét. Người xem nhận ra vai nhờ trang phục, đạo cụ và bối cảnh. Không vẽ chi tiết mặt người thật.
- Thân áo là một bề mặt cong liền, bo ở vai và gấu, thuôn ở hai đầu. Không dùng khối hộp làm thân, kể cả khối hộp giấu giữa các khối tròn vì nhìn nghiêng vẫn lộ cạnh. Kiểm tra góc 0, 45 và 90 độ.
- Đầu là một khối trắng trọn vẹn với viền mực đều, dày hơn một chút ở cằm. Nhìn từ bên cạnh, phía sau hay trên cao vẫn thấy đầu trắng. Không dựng khối tối bọc nửa đầu hoặc gáy.
- Tóc, mũ, kính là phụ kiện đặt lên đầu trắng. Tóc chỉ là mảng nhỏ ở đỉnh. Áp dụng cho cả đám đông và lính.
- Trước khi gửi, xếp mọi vai cạnh nhau và chụp đầu ở 0, 45, 90, 180 độ, thêm một góc máy cao như cảnh đám đông.
- Tay chân mảnh, cong liên tục như nét mực. Khuỷu và gối không gãy góc.
- Mắt đổi hướng trước, rồi tới đầu, rồi tới thân. Giữ tư thế rồi đổi nhanh.
- Khi chạy có chân trụ. Khi nhảy, chân chạm đất trước, thân nhún sau.

## Không để nhân vật chèn vào model

- Chừa khoảng trống thật giữa người với bàn, ghế, lan can, thành xe và đạo cụ. Không dựa vào góc máy để che.
- Người đứng trong khoang xe phải nhô rõ khỏi miệng cửa. Người đứng trên xe đặt giày lên mặt nắp.
- Vali và súng đi theo cổ tay, nằm ngoài đùi và phía trong lan can.
- Trong đám đông, hai đầu cách nhau ít nhất tổng bán kính. Trẻ ngồi trên vai là ngoại lệ có chủ ý.
- Đo bằng số trước khi gửi duyệt, sau đó mới soi mắt. Với cảnh ModernGL dùng `projects/chuyen-bay/do_xuyen_moi.py`. Với cảnh Blender đọc `prop-clearance.json` và `contacts.json`.

## Máy quay và nhịp chuyển động

Đo từ tư liệu Ricks trong `reference/`. Đây là đích để so, không phải công thức cho mọi cảnh.

- Máy di chuyển rõ trong khoảng hai phần ba số khung. Mỗi cảnh có một đường lướt chính, tăng và giảm tốc đối xứng, phần còn lại trôi chậm. Tránh để máy đứng yên hẳn.
- Khi máy đi vòng, kiểm tra khung đầu, giữa, cuối để không xuyên tường, không cắt cờ và không mất nhân vật chính.
- Đổi nơi chốn hoặc thời gian thì hòa mờ khoảng 6 khung (4 đến 8, ở 24 fps), cả hai lớp vẫn chuyển động. Cắt thẳng khi còn ở cùng một nơi.
- Nhân vật chuyển động từng khung ở 24 hình/giây. Chớp mắt 4 khung, lệch nhịp giữa các nhân vật.
- Bụi và khói là lớp mờ không viền. Khối tròn có viền trông như bong bóng.
- Ví dụ trong ModernGL: bảng `RIG`, hàm `glide` và `carry` ở `projects/chuyen-bay/film.py`, hòa mờ ở `post.py`.

## Bối cảnh và chất liệu

- Vào thẳng câu chuyện từ khung đầu. Không tựa đề, chữ giải thích hay chữ tượng thanh trên hình. Biển hiệu có thật trong bối cảnh thì được.
- Tán cây bo mềm, nhiều lớp, tránh khối đa diện lộ mặt.
- Gỗ, vải, đá và kim loại phải phân biệt được bằng vân và phản sáng. Bóng đổ lấy từ hình học.
- Đám đông phản ứng dây chuyền từ gần ra xa, trang phục và biểu cảm khác nhau, không há miệng đồng loạt.

## Tư liệu và lịch sử

- Đối chiếu ảnh tư liệu trước khi dựng xe, máy bay, công trình, vị trí và khoảng cách. Hai xe khác loại phải là hai model riêng.
- Người cầm cờ rảnh tay để giữ cờ. Lính bộ binh khác cầm AK-47. Lái xe ở vị trí lái.
- Không đưa tin đồn thành hình ảnh khẳng định. Không đặt lời trích vào miệng người thật.
- Mốc giờ, số xe và vai nào làm việc gì phải khớp nguồn. Chi tiết hư cấu cần ghi chú.

## Cách làm việc

- Render vài đoạn ngắn để duyệt. Không cần tiếng khi còn sửa hình, có tiếng khi đoạn đã có lời kể hoặc Minh góp ý về tiếng động. Chỉ render toàn phim khi Minh yêu cầu.
- Trước khi gửi, tự so với ảnh tư liệu và khung hình Ricks Clips, rồi nói rõ điểm còn yếu.
- Giữ nguyên bản phim cũ. Mỗi lượt duyệt có thư mục riêng.

## Cầm súng và chi tiết nhân vật (22/12/2026)

Minh nhận xét: cầm AK khi chạy và khi đứng đều kì, tạo hình còn sơ sài so với Ricks.

- Súng dài khoảng nửa chiều cao người. Dài hơn sẽ che hết thân và chọc vào mặt.
- Khi chạy: tay phải xách súng dọc bên hông, nòng hướng tới trước, tay trái đánh nhịp. Súng nhún trễ hơn bước chân. Không giữ súng cứng trước ngực.
- Khi đứng: hai tay ôm chéo trước bụng, tay phải ở báng cầm, tay trái ở ốp lót, nòng chếch lên về phía tay trái của nhân vật.
- Chuyển từ xách sang ôm phải có thời gian, khớp với lúc hãm bước.
- Trang phục cần có nét vẽ thật: nẹp áo, cúc, túi, cổ áo, thắt lưng, bao đạn. Mỗi người trong nhóm khác nhau ở ba lô, ruột tượng, nét mặt.
- Mắt, mày, miệng bám theo mặt cong của đầu, nhìn nghiêng không được lơ lửng.
- Nhân vật nói thì miệng mở theo âm lượng lời đọc.
- Ánh sáng: nắng thấp, bóng dài, thân tối dần về phía gấu áo, viền sáng ở mép phía nắng. Cỏ và lá không được chói hơn nhân vật.

## YouTube Short và lời kể (23/12/2026)

- Phim làm khung dọc 9:16 (1080x1920). Đặt máy riêng cho khung dọc, không cắt từ bản ngang. Mặt và hành động chính ở nửa trên hoặc giữa khung, vì phần dưới bị giao diện Short che.
- Người kể chuyện đọc toàn bộ lời. Nhân vật không có giọng riêng, nhưng được nhép miệng theo người kể ở câu nói về lời của họ. Câu tường thuật thì ngậm miệng.

## Mức chi tiết model và texture (23/12/2026)

Minh yêu cầu nâng toàn bộ model và texture lên mức chi tiết nhất. Mức chuẩn là bản duyệt mới nhất trong `projects/chuyen-bay/`, không lùi dưới `Duyet-V7/`.

- Mọi khối cạnh cứng có mép mòn và gờ bo nhỏ. Bề mặt có độ nổi thật theo ánh sáng, không chỉ đổi màu.
- Da có vân và đường chỉ khâu, vỏ máy bay có tấm ghép và đinh tán, thảm có sợi và hoa văn, tường có giấy dán, nền đất có sỏi và vết nứt.
- Bãi cỏ dùng bụi cỏ thật nhiều lá, tán cây phủ lá rời. Không dùng quả cầu trơn hay mầm cỏ thưa.
- Đạo cụ chính cần đủ bộ phận: vali có khóa, góc đồng, quai, lớp lót; giày có đế, gót, dây; bàn có ngăn kéo và đồ dùng.
- Soi khung hình ở 1080x1920 trước khi gửi, vì ảnh thu nhỏ che mất lỗi texture.

## Hậu kỳ, tiếng động, hạt và máy quay kiểu Ricks (23/12/2026)

Minh yêu cầu đưa hậu kỳ, tiếng động, cháy nổ, máy quay và chuyển động lại gần Ricks. Mẫu làm nằm ở `projects/chuyen-bay/`: `hat.py` (hạt, rung máy, chớp sao, nhòe), `dam_cong.py` (húc cổng), `tieng.py` (phối âm).

- Mỗi cú va có đủ lớp: chớp sao một đến ba khung, mảnh có viền mực bay theo đường rơi thật rồi nằm lại, tia lửa, bụi ấm phụt nhanh rồi hãm, vòng bụi sát đất. Máy quay không rung (Ricks không rung máy). Lực của cú va thể hiện bằng vật rung, mảnh vỡ và tiếng. Phim `chuyen-bay` đã rung nhẹ thì giữ nguyên. Mảnh vỡ còn trên đất sau cú va.
- Nhòe chuyển động bằng cách trộn nhiều lát trong nửa khung màn trập. Chỉ nhòe rõ ở cú quét nhanh (6 đến 8 lát, ít hơn sẽ thấy vằn). Cảnh thường giữ hình sắc.
- Máy ở thấp, góc rộng, bám hành động. Sau cú va máy giật lùi rồi quét theo.
- Tiếng: nhạc hút xuống ngay trước cú va, rồi bật lại sau đó. Mỗi hành động thấy được có một tiếng riêng. Nhạc và tiếng nền lùi dưới lời kể.
- Không vẽ mảnh vỡ màu vàng, vì dễ bị hiểu là vàng thỏi.
- Cháy nổ chỉ đặt ở chỗ hợp sử liệu và lời kể: xe 390 húc cổng, khói và lửa ở xa. Không dựng cảnh đánh nhau trong sân Dinh trưa 30/4.
- Nhạc Kevin MacLeod cần ghi công trong mô tả video. Lời ghi công để cạnh bản phim.
- Trước cú va cần lấy đà: máy bắt đầu sát vật sắp vỡ (ổ khoá, xích), thấy xe lớn dần phía sau, rồi lùi nhanh cho kịp cú va. Vật sắp vỡ phải rung trước.
- Cảnh nói quá một giây rưỡi thì máy đi vòng quanh mặt, không chỉ tiến thẳng vào.
- Đoạn không có lời kể giữ ngắn. Cắt bớt quãng chạy khi hình không có thông tin mới.
- Làm nét nhẹ sau bước nhòe. Cỏ trong bóng cây vẫn phải thấy màu xanh ấm, góc khung không tối sập.

## Cả phim và tiếng hô xung phong (23/12/2026)

- Minh đã yêu cầu render toàn bộ phim `chuyen-bay`. Bản ghép đầu tiên nằm ở `Duyet-V9/`, dài khoảng 70 giây.
- (Đã thay ở V13, xem mục cuối) Đoạn bộ đội chạy vào Dinh có tiếng hô "Xung phong!": một người hô rõ trước, cả đội hô theo, thêm kèn. Khi hô, nhạc và tiếng động lùi xuống. Miệng bộ đội mở đúng lúc hô. Chỉ là tiếng hô, không dựng cảnh bắn nhau.

## Phụ đề, chuyện liền mạch và cảnh kết (23/12/2026)

- Minh yêu cầu phụ đề kiểu Ricks cho `chuyen-bay`: một đến hai từ một lần (tên riêng tối đa ba), chữ trắng viền đen, đặt ở khoảng 70% chiều cao khung, đổi tức thì theo lời kể. Vàng cho nhân vật và từ khóa, xanh cho địa danh, cam cho con số.
- Các cảnh phải nối thành một chuyện. Mỗi cảnh trả lời hoặc lật lại cảnh trước, có vật hoặc câu nói lặp lại để dẫn mạch. Ở `chuyen-bay` đó là lời hứa "một chiến sĩ" và chiếc vali.
- Cảnh kết là lá cờ bay trên nóc Dinh, dựng theo tư liệu: ông Bùi Quang Thận cầm cờ chạy lên, hạ cờ cũ, ghi giờ và tên lên góc cờ, rồi kéo cờ.
- Chi tiết lịch sử phải có nguồn. Chi tiết chỉ một nhân chứng kể thì nói đúng như người đó kể, không thêm. Không nói trong vali có gì.
- Châm biếm nhắm vào lời hứa và việc bỏ trốn của ông Thiệu. Đoạn 30/4 giữ giọng nghiêm túc.

## Sửa sau bản V10 (23/12/2026)

- Cảnh trong xe phải có khoang xe thật: ghế, cửa, bảng điều khiển. Vô lăng nghiêng đúng chiều và tay người lái phải nắm vào vô lăng. Không cho người mọc ra từ khối vỏ xe.
- Giấy tờ trong phim phải đọc được nội dung. Tờ công vụ ghi "Đi viếng ông Tưởng Giới Thạch" và có ảnh chân dung.
- Vẫy cờ theo khung phim tư liệu Minh gửi: người lính tựa lan can ban công trắng, hai tay nắm cán dài, quét chéo lá cờ lớn, máy nhìn từ dưới lên. Không dựng hai người vẫy cờ nhỏ đối xứng.
- Nhân vật trong một cảnh không được giống nhau. Đổi mũ, tóc, khăn, đồ mang, màu áo, dáng người và việc đang làm.
- Tay chân màu mực đứng trước nền tối sẽ mất hình, nhìn như vật lơ lửng. Đặt nền sáng phía sau.

## Phim lịch sử và lời đọc số (23/12/2026)

- Minh chốt: sự kiện lịch sử thì tự tìm bối cảnh và tạo hình nhân vật theo tư liệu để dựng, không bịa đặt. Cách làm ở [21_LICH_SU_WORKFLOW.md](21_LICH_SU_WORKFLOW.md).
- Năm 1975 từng bị đọc thành "19 phẩy 75". Mọi số trong lời đọc phải viết thành chữ và nghe lại riêng.
- Video đăng YouTube: soạn tiêu đề và mô tả để Minh duyệt trước, chỉ đăng sau khi Minh đồng ý.
- Minh bỏ tiếng hô "Xung phong". Đoạn chạy vào Dinh dùng tiếng đám đông CrowdCharge, còi hiệu và kèn bagpipe trong bộ SFX của Minh ở `C:/Users/ADMIN/Videos/2D/SFX/SFX`. Kèn bagpipe là nhạc nền, không vẽ nhạc cụ này trên hình. Minh xác nhận 23/12/2026: bộ SFX này lấy từ game Battlefield 1, thuộc bản quyền EA. Bản để đăng không dùng các tệp đó. Dùng đám đông CC0 và còi, kèn tự tổng hợp cùng kiểu (`coi_tong`, `ken_tui` trong `tieng_v3.py`).
- Cảnh đêm theo Ricks (Minh đồng ý 23/12/2026): có trăng, mây được trăng chiếu, sương sát đất, nền ẩm phản chiếu, đèn ấm. Đầu nhân vật vẫn trắng từ mọi phía nhưng ngả xanh theo trăng và ngả ấm khi gần đèn, không tự phát sáng.
- Nét mặt nhân vật đeo kính phải thay đổi: lúc đắc ý thì cười nhếch, lúc hoảng thì kính tụt để lộ mắt. Có khung cận mặt ở cú lật.
- Tay cầm bút chỉ di chuyển khi chữ đang hiện ra dưới đầu bút. Viết xong thì nhấc bút rời khung.
- Lá cờ chỉ có một cán. Hàm vẽ cờ đã kèm sẵn cán, không vẽ thêm cán thứ hai.

- Minh bỏ tiếng kèn bagpipe (23/12/2026). Đoạn chạy vào Dinh chỉ còn còi và tiếng đám đông.
- Nhân vật phải khác nhau rõ (23/12/2026): nhiều nét mặt, kiểu tóc và phụ kiện. Nét mặt gọi bằng `human(..., cx='ngac')`, danh sách trong `CX` của `cast.py`. Kiểu tóc của dân gọi bằng `mu=0..19`. Mỗi lính theo `variant` có một dấu riêng trong `dau_hieu`. Tóc và phụ kiện vẫn nhỏ, đầu vẫn trắng từ mọi phía. Sau khi thêm mẫu, xem bảng `thu_dau.py`.

- Phần giải phóng không có giấy bay, thay bằng lá cây bay. Cảnh vẫy cờ không có vật bay (Minh, 23/12/2026).
- Cảnh vẫy cờ có người chiến sĩ ôm ảnh thật của Bác Hồ và xúc động. Dùng ảnh phạm vi công cộng, không sửa mặt, không để vật gì che ảnh. Nhân vật ôm ảnh là người vô danh.
- Người ngồi ghế: gọi `human(..., rider='ngoi')`, đùi nằm trên nệm và cẳng chân thả trước ghế. Không để chân hay tay xuyên nệm.
- Cửa máy bay phải ôm theo thân tròn, có ô cửa, khoang trong và cánh cửa mở. Không dùng tấm phẳng dựng trước thân.

## Nhân vật chính của kênh (Minh, 24/12/2026)

- Kênh có một nhân vật chính 3D mang tinh thần nhân vật chính Persona 5: tóc đen rối, áo choàng đen lót đỏ, găng đỏ. Mã ở `projects/chuyen-bay/nhan_vat_kenh.py`, gọi `nguoi_ke(M(...))`.
- Giữ nét riêng của PVM: đầu trắng tròn, mặt nạ đen viền vàng, khăn đỏ, ghim sao vàng. Không chép mặt nạ trắng, logo, chữ hay trang phục nguyên mẫu của game.
- Ảnh bìa kênh: nền cờ đỏ sao vàng, không có chữ. Không để nhân vật che ngôi sao.

## Diễn xuất và đồ vật (24/12/2026)

- Minh chê cảnh cười trong đoạn thử còn sơ sài và cách tương tác với đồ vật 3D còn kỳ. Cảnh cười phải có cả thân người, mỗi người một kiểu. Tay phải chạm đúng mặt đồ vật và đồ vật phải phản ứng. Cách làm: `26_PVM_GL.md`, mục Diễn xuất.
- Minh không cần cải tiến `chuyen-bay` nữa, tập trung bộ skill.

## Tiếng động đa dạng (24/12/2026)

Minh nhận xét tiếng động chưa đa dạng. Từ nay mỗi vật liệu và hành động có tiếng riêng lấy từ kho bản ghi thật, không lặp một tiếng va cho mọi thứ, và mỗi cảnh có lớp nền theo nơi chốn. Cách làm: mục "Tiếng động" trong `26_PVM_GL.md`.

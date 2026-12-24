# PVM GL: engine ModernGL dùng chung

Mã ở `code/pvm_gl/`. Mỗi phim là một thư mục trong `projects/` với đúng một tệp mã `phim.py` và `kich-ban.txt`. Nhân vật, vật liệu, ánh sáng, bối cảnh nằm trong `thu_vien/`, tách từ `chuyen-bay`. Sửa thư viện không ảnh hưởng `chuyen-bay`. Khung dọc 1080x1920, 24 hình/giây.

## Thứ tự làm, chạy trong `animated-shorts-kit/code`

1. `python -m pvm_gl may .` kiểm tra máy. `python -m pvm_gl moi ten-phim` tạo thư mục từ mẫu. Phim có thật thì làm [quy trình lịch sử](21_LICH_SU_WORKFLOW.md) trước.
2. **Chuyện.** Viết `kich-ban.txt` theo tám nhịp, chạy `kich-ban` tới khi hết LỖI. Cách làm sai phải trông hợp lý hơn cách làm đúng, để người xem tin nhầm rồi mới lật. Một đồ vật ở đầu phim quay lại ở câu cuối.
3. **Giọng trước, hình sau.** `doc` đọc lời và ghi mốc từng từ. Muốn nhanh hơn thì viết ngắn lại, không tua giọng. Chốt giọng rồi mới dựng, vì thêm một hơi thở là mọi mốc lệch. Sửa câu nào thì `doc DIR 14` đọc lại câu đó.
4. **Cảnh khó nhất trước.** Chọn cảnh dễ hỏng nhất (nhanh, dài, nhiều việc đúng lúc). Ghi vào `canh-kho.md`: máy bắt đầu ở đâu, bám cái gì, ở từ nào thì máy phải tới đâu, khung cuối, một điều nhìn thấy được để biết là đạt. Dựng một cảnh đó, xem xong mới làm các cảnh khác.
5. `anh` xem ảnh tĩnh, so với khung Ricks cùng loại hành động. `kiem` đo ngay khi chưa dựng.
6. `dung` rồi `ghep` bản nháp nửa cỡ. Chỉ cảnh đã đổi mới dựng lại. Thêm `--day-du` cho 1080x1920. Tối đa hai lệnh `dung` cùng lúc.
7. `bang` ra một ô mỗi giây kèm lời đang kể. Đọc từng ô và hỏi: **chỗ nào hình không còn theo kịp chuyện?** Lệnh tự chỉ các đoạn từ hai giây trở lên mà hình gần như đứng yên. Khi sửa, giữ nguyên lời, chỉ đổi hình và máy.
8. `so` đo với mười Short của Ricks, chạy nền.

**Lỗi lặp lại hai lần thì viết phép đo cho nó.** Đặt một con số đích, nghĩ xem điều gì đánh lừa được phép đo, thử nó với một cảnh cố ý sai, rồi mới sửa và đo lại trên đúng khung cũ. Thêm phép đo vào `do.py` và ca thử vào `kiem_thu.py`.

## Tệp phim.py

- `Canh(ten, dai, ve, sang, noi, nhanh, chop)`: số khung, hàm `ve(f)`, ánh sáng, số khung hòa hình, đoạn cần nhòe nhiều, khung chớp sao. Ánh sáng: `ngay`, `nguoc_nang`, `chieu`, `dem`, `trong_nha`, `pho_ngay`, `tren_cao`.
- `ve(f)` tính thẳng từ `f`, gọi được với `f` lẻ và vượt `dai` thêm `noi` khung. Không dùng biến nhớ giữa hai khung.
- `may(f, [(khung, mắt, điểm nhìn, fov), ...])`: đường máy một nét qua mọi mốc, tự lắng ở cuối.
- `di(x, z, hướng, f, bắt đầu, dừng)`: trả ma trận và tham số bước chân cho `human`. Đi bộ luôn dùng hàm này để chân không trượt.
- `human(m, 'civil', variant=, mu=, voc=, coat=, cx=, anchor=, ...)`. Nét mặt `cx`: binh, cuoi, reo, ngac, quyet, gat, nghi, lo, met, cam, khoc, huyt, het, hoang. Hướng `ry=0` quay mặt về +z. Máy đứng phía sau lưng thì mất mặt, hãy xoay nhân vật ba phần tư.
- `L=Loi(D)` lấy lời làm đồng hồ, đưa vào `Phim(..., loi=L)`. `L.tu('cạy ổ khóa', lan=1)` là khung lúc người kể đọc tới cụm đó, `lan=2` cho lần thứ hai. `L.cau(3)` là khung đầu và cuối của câu 3. Đặt độ dài cảnh, mốc `may()` và hành động theo các số này, không gõ số khung tay. Chưa có giọng thì `Loi` tự ước, vẫn dựng nháp được.
- Trong `kich-ban.txt` có thể tô màu phụ đề: `[nhân vật, từ khóa]`, `{địa danh}`, `<con số>`, dấu `|` để tự chia cụm.
- `mieng(D, câu, g)` cho độ mở miệng, chỉ dùng ở câu người kể nói về lời nhân vật.
- `tieng(b)`: `b.put(khung, am.load(...), mức, lệch)` và `b.tiep(đầu, cuối, tệp, mức)`. Lấy mốc theo `phim.dau['ten']`.

## Bối cảnh có sẵn

Trong `boi_canh.py`, gọi ngay trong hàm vẽ. Chừa trống khoảng 1,8 m hai bên gốc tọa độ cho nhân vật.

- `san_lang(rao=False)`: sân đất, nhà ba gian mái ngói, chuối, chum nước, chõng tre. `rao=True` thêm hàng rào.
- `phong_que()`: trong nhà, nền gạch hoa, bàn trà, tủ. Dùng `sang='trong_nha'`, máy đặt trong khoảng z<5.
- `cho_que()`: hai dãy sạp mái bạt, rổ rau quả.
- `dong_lua()`: bờ ruộng, lúa hai bên, núi xa. Thêm `con_trau(p, giây)`.
- Mảnh rời để ghép cảnh mới: `nha_ba_gian`, `mai_ngoi`, `chum_nuoc`, `chong_tre`, `cay_chuoi`.
- Từ `thu_vien`: `pho_dem`, `street`, `airport`, `study`, `grand_hall`, `palace_yard`, chỉ hợp chuyện thời 1975.

Đây là bối cảnh minh họa cho chuyện hư cấu. Phim có thật phải dựng theo tư liệu.

## Diễn xuất: cười và cầm đồ vật (`dien.py`)

Rút từ *The Ancient Jar* giây 5 đến 7 và *Horse Race* giây 0 đến 5. Học cách làm, không chép hình.

**Cả nhóm bật cười**
- Trước tiếng cười phải có mặt nghiêm hoặc liếc, giữ khoảng nửa giây. Bật ra đúng chữ "cười", không cười sẵn từ đầu cảnh.
- Cả thân gập hoặc ngả 15 đến 30 độ, vọt quá đà rồi rung theo nhịp. Chỉ đổi miệng thì trông sơ sài.
- Miệng há to có răng trên và lưỡi, mắt nhắm cong, có giọt nước mắt.
- Mỗi người một kiểu, bật trễ nhau 3 đến 5 khung. Người bị cười đứng nghiêm ở giữa.
- Một người đứng gần máy cho to hơn. Máy lùi ra lúc tiếng cười bật lên.
- `human(M(...),'civil',**cuoi_ngat(f,bat,'gap',v=3),variant=..,mu=..,coat=..)`. Kiểu: `gap`, `ngua` (mũ bật khỏi đầu), `vo_dui`, `chi_tay` (cần `chi=` điểm đặt bàn tay, cách vai dưới 0,95 m).

**Cầm và dùng đồ vật**
- Bàn tay nằm trên mặt vật phía máy nhìn thấy, không chìm vào vật: `huong(p,x,y,z,nx,ny,nz)`.
- Vật đi theo tay, tay đi theo vật. Tính vị trí vật trước, rồi đặt `anchor` (tay trái) và `anchor2` (tay phải) từ ma trận của vật.
- Với tới bằng `voi(f,a,b,tu,den)`: rụt lại lấy đà, đi vòng cung, chạm dứt khoát.
- Mỗi lần tác động thì vật phải phản ứng: khóa nảy, cổng rung, có tiếng.
- Dùng đúng đồ nghề (chìa, que móc) thay vì chạm tay không. Đồ vật quan trọng làm to hơn thật khoảng 1,3 lần.
- Có sẵn `o_khoa(p,mo)`, `chia_khoa(p)`, `moc_sat(p)`. `human` nhận thêm `nga`, `dau`, `tay1`, `tay2`.

## Đồ vật và trò diễn bằng thân (`do_vat.py`, `dien.py`)

Phim mẫu trọn vẹn 52 giây, 23 cảnh: `projects/cai-cong/phim.py`. Tìm cảnh có hành động gần giống rồi đọc hàm của nó trước khi viết cảnh mới.

- Đồ và con vật: `con_cho` (gam, mung, ngoam), `con_ga`, `khuc_xuong`, `bao_tai`, `do_nghe(p,0..5)`, `tuong_gach`, `cong_le`, `giuong`, `den_dau`, `noi_va_vung`, `duoc`, `dong_vang`, `ro_rau`, `choi_tre`.
- Rơi, ném, vỡ: `roi_nay` (độ cao, có nảy), `nem` (đường cong), `vo_tan` (mảnh văng), `bui_dat` (bụi khi chạm đất). Vật nặng chạm đất phải có đủ bụi, tiếng trầm và người đứng gần giật theo.
- Thân người: `giat_minh`, `nga_ngua`, `tay_khoanh`, `tho_dau` (đầu ló qua cửa sổ hay bờ tường), `di_vong` (đi vòng tròn, chân không trượt).
- Nền: gọi `rai_nen` trong hàm `@fixed_set`, không để đất trơn trước mặt máy.
- Đêm: đèn thật khai bằng `finish.den.append((x,y,z,tầm))`, tối đa ba đèn. Cảnh đêm nào cũng cần một đèn ở phía trước nhân vật, nếu không áo và ổ khóa chìm thành mảng đen.
- `**KE_TROM,**kw` báo lỗi khi hai bên cùng có `voc`. Viết `**{**KE_TROM,**kw}`.
- Cụm từ lặp trong lời kể phải ghi lần thứ mấy: `L.tu('khóa cổng',2)`. Bắt nhầm lần đầu thì cảnh đứng im.
- Duyệt từng đoạn: để `Phim` chỉ gồm các cảnh đầu, lời kể tự cắt theo.

## Phản ứng, nét mặt và tư thế có tên

Học cách làm từ kit `cartoon-shorts` (Minh đưa 24/12/2026), mã viết lại từ đầu.

- Mọi lần nhân vật phát hiện điều gì: dùng `phan_ung(f, khung, 'thet', phia=1, tay='om_dau')`. Mắt liếc trước, đầu quay theo 2 khung sau và hơi quá đà, lặng khoảng nửa giây, chớp mắt che lúc đổi mặt, cuối cùng mới tới tay. Người đứng xa phản ứng trễ thêm 4 khung.
- Giữ nét mặt cuối khoảng một giây, đó là lúc người xem cười.
- 26 nét mặt: chọn trong `references/anh/net-mat.jpg`. 16 tư thế `**dang('chong_nanh')`: chọn trong `references/anh/dang.jpg`. Xem ảnh rồi mới chọn, đừng đoán theo tên. Thêm nét mới thì chạy `python -m pvm_gl.bang_mau` để vẽ lại bảng.
- Cỡ đầu so với bề ngang hình: toàn cảnh dưới 11%, cả người khoảng 22 đến 29%, phản ứng 40%, cận mặt 54% và chỉ giữ một nhịp ngắn.
- Hai cảnh liền nhau phải khác hẳn cỡ hình, hoặc góc máy lệch hơn 30 độ. Gần giống nhau thì trông như lỗi dựng.

## Tiếng động (`tieng.py`)

Minh nhắc 24/12/2026: tiếng động chưa đa dạng. Kho có khoảng 900 bản ghi thật, phải dùng kho này, chỉ dùng tiếng máy tạo (`am.boom`, `am.clang`) khi kho không có.

- `T=Tieng(b)` trong hàm `tieng(b)`, rồi `T('gach', khung, độ to, trái phải, cao độ)`. Danh sách loại ở `LOAI`. Lần gọi sau tự lấy bản ghi khác, cao độ lệch nhẹ.
- Chọn tiếng theo vật liệu nhìn thấy: gạch dùng `gach`, túi dùng `bao`, chìa dùng `chum_chia`. Đừng dùng một tiếng va chung cho mọi thứ.
- Một cú va nặng cần ba lớp: tiếng vút trước 4 đến 6 khung, tiếng va, rồi đuôi (đồ lăn, vải sột soạt). Trò cười thêm một tiếng hoạt hình như `boing`, `sao_roi`, `chit`, mỗi cảnh nhiều nhất một.
- Cảnh nào cũng có lớp nền: `T.nen('dem_que'...)`, `ngay_que`, `trong_nha_dem`, `mua`, `gio`, `dam_dong`. Phim không được có chỗ im bặt.
- Cuối hàm in `T.bao_cao()`. Phim 50 giây nên có từ 25 loại trở lên, loại nhiều nhất dưới 20%.
- Chỗ gây cười cần khoảng nghỉ không lời: `Loi(D, them={16:26})` chèn 26 khung trước câu 16.

## Bị hất văng và thời tiết

- `m,k=bi_hat(f, khung, (x,y,z), 1, 'lon')` rồi `human(m, ..., **k)`. Kiểu: `lon` lộn vòng, `sao` lăn nghiêng tay chân dang, `do` văng rồi nằm trượt, `cot` bám cột bay ngang như lá cờ.
- `thoi_tiet('mua')` trong hàm vẽ: `mua`, `tuyet`, `gio`, `suong`. Nhớ thêm lớp tiếng nền tương ứng.
- `con_chuot`, `bay_chuot`: chuột và bẫy phóng to cho cảnh ví von. Câu ví von trong lời kể nên có hình riêng, đừng để nhân vật chính đứng làm việc cũ.

## Các luật máy tự kiểm

| Đo | Ngưỡng |
|---|---|
| Chân trụ trượt trên khung | dưới 2 điểm ảnh ở 1080x1920 |
| Người đi mà không có bước cố định | không có |
| Thấy mặt người gần máy nhất | từ 50% thời gian (nhắc xem lại) |
| Đầu bị góc rộng kéo ngang | rộng không quá 1,15 lần cao (nhắc) |
| Đầu bị mép khung cắt | không quá nửa giây (nhắc) |
| Cánh tay bị kéo dài khi với đồ vật | dưới 0,95 m (nhắc) |
| Mặt tối | sáng từ 150/255 (nhắc) |
| Hình đứng yên khi lời vẫn kể | dưới hai giây (lệnh `bang` nhắc) |
| Người chìm vào vật, hai người chồng nhau | sâu dưới 3 cm, đo mỗi 8 khung (nhắc, kèm khung và màu vật) |
| Máy giật riêng một khung | dưới 0,5 bề rộng/giây |
| Khung cuối phim | trôi dưới 7% bề rộng/giây |
| Âm lượng | khoảng -14 LUFS, đỉnh dưới -1 dBTP |

Qua các phép đo chưa có nghĩa là đẹp. Phép đo không thấy bố cục trống, cảnh tối hay hai đồ vật xuyên nhau.

## Chưa có

- Phép đo xuyên chỉ xét khối hộp, cầu, trụ. Lưới đúc riêng như thân xe chưa đo được. Tay cầm sát đồ vật có thể bị nhắc oan, xem hình rồi quyết.
- Bối cảnh ngoài danh sách dưới đây vẫn phải viết tay bằng khối cơ bản.

Giọng mặc định là giọng A của `chuyen-bay` (`code/pvm_gl/giong/A.wav`, giọng máy tự tạo). Phim mới chưa chốt giọng thì hỏi Minh. Lệnh `doc` dùng GPU, khoảng vài phút, đừng chạy cùng lúc với `dung`.

Nguồn ý tưởng về bộ lệnh, các phép đo, cách làm giọng trước hình và khung tám nhịp: xem `code/pvm_gl/GHI-CONG.md`.

# Đường dựng ModernGL

Bộ dựng riêng bằng Python và ModernGL, đang dùng cho `projects/chuyen-bay/`. Mọi khung hình tính thẳng từ thời gian, 24 hình/giây, khung dọc 1080x1920. Tài liệu này chỉ dành cho `chuyen-bay`. **Phim ModernGL mới dùng engine chung [PVM GL](26_PVM_GL.md)**, không chép thư mục `chuyen-bay`. Tập Blender dùng [SKILL](../SKILL.md) và `pvm.py flow`.

## Tệp chính trong `projects/chuyen-bay/`

| Tệp | Việc |
|---|---|
| `studio.py`, `lighting.py` | khối hình, mã chất liệu, ánh sáng, bóng, hậu kỳ |
| `cast.py`, `equipment.py` | nhân vật, trang phục, đạo cụ |
| `sets.py`, `environment.py` | công trình, xe, cây cỏ |
| `hat.py` | mảnh vỡ, tia lửa, khói, lửa, rung máy, chớp sao, nhòe chuyển động |
| `mo_dau.py`, `vao_dinh.py`, `dam_cong.py` | các đoạn Short đang duyệt |
| `giua.py` | các cảnh giữa và cuối phim: bốn ngày, xe đêm, tờ giấy, máy bay, vào Sài Gòn, kẹt cổng phụ, cầm cờ, cờ trên nóc, kết |
| `tieng_phim.py`, `ho_xung_phong.py`, `ghep_phim.sh` | phối tiếng cả phim, tạo tiếng hô bằng OmniVoice, ghép các đoạn |
| `tieng.py` | phối lời kể, nhạc, tiếng động |
| `do_xuyen_moi.py` | đo nhân vật chèn vào model |
| `film.py`, `Phim/` | phim cũ. Chỉ dùng lại bối cảnh, không ghi đè |

## Lệnh, chạy trong thư mục dự án

```powershell
$env:CB_DRAFT='0'; python dam_cong.py xem OUT.jpg 60 81 90
```

```powershell
$env:CB_DRAFT='0'; python dam_cong.py phim OUT.mp4 0 166
```

```powershell
python tieng.py cong OUT.wav 110
```

`CB_DRAFT=1` là nháp nửa cỡ để xem nhịp. Soi chất liệu ở `CB_DRAFT=0`. Có thể chia đoạn theo khung đầu và cuối rồi ghép, chạy tối đa hai tiến trình cùng lúc vì máy có 15,7 GB RAM và GPU 6 GB.

## Thứ tự làm một đoạn

1. Mở khung Ricks có cùng loại hành động. Ghi điều cần học: cỡ cảnh, đường máy, ánh sáng, nhịp.
2. Dựng khung chính, soi ảnh tĩnh ở cỡ thật. Sửa hình trước khi sửa chuyển động.
3. Render nháp, xem dải khung liên tiếp. Kiểm tra chân trụ, mắt dẫn đầu, vật xuyên nhau.
4. Đo chèn model bằng `do_xuyen_moi.py`. Ghi cảnh nào chưa đo được.
5. Render thật, phối tiếng, kiểm tra số khung, cỡ hình, âm lượng, và nghe lại lời bằng Whisper để chắc lời không bị tiếng động che.
6. Lưu vào `Duyet-V<số>/` mới, kèm `Ghi-cong.txt` nếu có nhạc hay tiếng cần ghi công.

## Bẫy đã gặp

- Cảnh quét nhanh trộn dưới 6 lát sẽ thấy vằn.
- Hai lát của hai cảnh khác nhau không được trộn qua chỗ cắt.
- Vết bùn, đinh tán, mảnh vỡ quá to nhìn thành cúc áo hoặc vàng thỏi. Soi ở cỡ thật.
- Mức rung máy khoảng 0,1 m lúc va là đủ. Lớn hơn sẽ mất chủ thể.
- Bối cảnh tĩnh được nhớ đệm bởi `fixed_set`. Khi đo chèn model đặt `CB_STATIC=0`.
- Xe chạy trên phố phải kiểm tra cả cột điện, cây và cổng trên đường đi. `do_xuyen_moi.py` chỉ đo người, không đo xe.
- Cảnh trong nhà dựng qua `giua.py` không dùng quầng sáng của cảnh ngoài trời, nếu không tường và giấy sẽ cháy trắng.
- Tiếng hô nhiều giọng chồng nhau dễ thành tiếng ồn. Giữ một giọng dẫn rõ, các giọng khác vào sau khoảng 0,4 giây.

## Bản v3: phim có phụ đề (`Duyet-V10`)

- `dem_tron.py`: các cảnh mới và bảng `KB` (cảnh, số khung, câu kể vào khung nào). Đổi nhịp phim thì sửa ở `KB`, phụ đề và tiếng tự theo.
- `voice_v3.py` đọc lời, `giong-v3/tu.txt` giữ mốc từng từ do Whisper đo. Đọc lại câu nào thì phải đo lại mốc câu đó.
- `phu_de.py` lấy chữ từ kịch bản, chỉ lấy thời gian từ Whisper, vì Whisper hay nghe sai chính tả.
- `tieng_v3.py` phối tiếng, `ghep_v3.sh` ghép và đặt phụ đề. Sửa phụ đề không cần render lại hình.
- `do_xuyen_v3.py` đo chèn model cho cảnh mới: `SC=tên_cảnh python do_xuyen_v3.py 24 0 128`.
- Chạy hai luồng render, không đổi `dem_tron.py` khi đang render.

## Bản V11: khoang xe, phất cờ, lính đa dạng

- `cast.py`: bảng `MU`, `KHAN`, `DO`, `AO`, `VOC` theo `variant` 0 đến 11. Dân thường chọn đầu tóc bằng `mu=6..11`, dáng người bằng `voc=(rộng, cao)`. `anchor` và `anchor2` đặt vị trí tay trái, tay phải.
- `giua.py`: `xe(..., trong=True)` dựng khoang xe, `truoc=False` bỏ băng trước khi máy nhìn băng sau. `tay_cam(p)` trả hai điểm nắm vô lăng.
- `dem_tron.py`: `vay_co` phất cờ hai tay, `to_giay` vẽ chữ và ảnh cho tờ công vụ.

## Đo so với Ricks trước khi gửi duyệt

Dùng bản trong `code/tools/ricks-clips-checker` (không ghi giấy phép, không chép vào phần phát hành). Chạy nền, vì phim 86 giây có thể mất hơn 10 phút khi máy bận. Bắt buộc `PYTHONUTF8=1` và `--jobs 2` hoặc 3, nhiều hơn sẽ hết RAM. Đo trên bản đầy đủ, vì bản xem nhanh cho số độ nét sai.

```powershell
$env:PYTHONUTF8='1'; python ../../code/tools/ricks-clips-checker/scripts/measure.py PHIM.mp4 --out DUYET/do-ricks --jobs 2 --shots 0,5.3,13.7
```

```powershell
$env:PYTHONUTF8='1'; python ../../code/tools/ricks-clips-checker/scripts/compare.py DUYET/do-ricks
```

Kết quả V17: 18 trên 24 chỉ số trong khoảng của Ricks. Chỗ lệch: máy quay chưa dừng ở khung cuối, âm lượng dao động 4,7 LU (Ricks 1,6 đến 3,5), nhiều khung giữ hình ở cảnh ban công và cảnh đêm, hình mềm hơn, chuyển cảnh cắt thẳng thay vì hòa hình khoảng 6 khung, ít đẩy máy vào.

Kết quả V18: 24 trên 24 chỉ số trong khoảng. Đã sửa bằng: `duoi_v18.sh` dựng thêm sáu khung đuôi mỗi cảnh, `ghep_v18.py` hòa hình sáu khung ở 11 chỗ nối, làm nét và nén tiếng, máy lắng lại ở khung cuối, thêm cú đẩy vào. Điểm còn yếu: cảnh đêm tương phản thấp hơn Ricks, độ nét nhờ bộ lọc. Các cách này đã đưa vào PVM GL.

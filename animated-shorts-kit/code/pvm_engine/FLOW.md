# PVM Studio Engine V25 · Dựng tập 3D tiếng Việt

> Mặc định theo [V25](V25.md). Phần dưới viết từ thời V15, các tùy chọn vẫn chạy. Chỉ thực hiện phần âm thanh, phụ đề và phát hành khi được yêu cầu.

[Duyệt hình, camera và môi trường 3D](VISUAL.md) bằng `--stage visual`.

Để tự phân tích lời tiếng Việt và dựng đường máy, xem [chế độ đạo diễn](DIRECTOR.md). Các tùy chọn thủ công của V14 dưới đây vẫn dùng được.

Dùng từ thư mục `animated-shorts-kit/code` với Python, Pillow, Blender 5.3, FFmpeg có libass và ffprobe. Có thể đặt biến môi trường `PVM_BLENDER` trỏ tới blender.exe. Nhánh Three.js/Remotion trong `code/src` chạy riêng.

## Từ ý tưởng đến cảnh

Viết câu hỏi mở đầu và hình ảnh trả lời. Đặt một nguyên nhân nhìn thấy được trước mỗi phản ứng. Ví dụ, mở cận chiếc đèn lạ, cho người thợ cúi xuống nhìn, lia lên gương mặt đúng lúc có tiếng động rồi để mắt và tay phản ứng. Xem [mẫu xưởng](examples/lamp.json) và [mẫu rừng chuyển sang bến](examples/ball.json).

1. Chia lời thành các nhịp có thể diễn được khi tắt tiếng. Với mỗi nhịp ghi ai làm gì, nhìn đâu, vật gì thay đổi, máy theo ai, âm nào cần nghe. Dùng đạo cụ lặp lại hoặc hướng đi để nối các góc máy.
2. Nhắm khoảng 4 giây mỗi cảnh quay trong tập thông thường. Rút ngắn khi tới cao trào. Dành thời gian để đọc hình trước khi lia tiếp. Rà mốc easing 40% bằng mắt và đường chuyển động. Đây là chỉ dẫn đạo diễn, engine chưa đo tự động tỷ lệ này.
3. Bố trí lớp gần để tạo thị sai, lớp giữa cho động tác, lớp xa để định vị. Để mặt nổi khỏi nền, hạn chế đường nền cắt ngang mắt. Giữ trục chuyển động, vị trí đạo cụ, nguồn sáng và chi tiết trang phục nhất quán.
4. Viết JSON riêng. CLI nhận dữ liệu đã phân cảnh. Người dựng hoặc trợ lý chọn thế giới và dàn vai. Chế độ director hỗ trợ tách nhịp từ câu tiếng Việt và điền chỉ dẫn ban đầu.

## Chạy một tập

```powershell
python -B -X utf8 -m unittest pvm_engine.test_workflow
python -B -X utf8 pvm_engine/pvm.py flow tap_moi --source pvm_engine/examples/ball.json --stage plan
$base = '../projects/tap_moi'
$run = Join-Path $base (Get-Content "$base/current.json" -Raw | ConvertFrom-Json).path
python -B -X utf8 pvm_engine/pvm.py flow tap_moi --stage proof
python -B -X utf8 pvm_engine/pvm.py flow tap_moi --stage visual
python -B -X utf8 pvm_engine/pvm.py flow tap_moi --stage status
```

Dùng `--source` khi tạo tập. Sau đó sửa `projects/<slug>/episode.json` và chạy lại plan. Đọc lại current.json sau mỗi thay đổi. Thêm `--projects-root <thư mục>` vào mọi lệnh nếu đổi gốc dự án. Revision tính từ kế hoạch gồm camera, mã Python cấp đầu trong pvm_engine và v10_plan.py. Khi dùng cảnh lưu trữ hoặc dressing, tính thêm các module Python trong v6_full_movie và bảng màu V15. Giọng thu, nội dung tệp ngoài và công cụ trong tools có thể thay đổi mà mã vẫn giữ nguyên. Khi thay hình hoặc âm thanh ngoài, tạo slug mới để tránh dùng nhầm cache và duyệt lại.

## Từ điển episode.json

| Phạm vi | Trường và ý nghĩa |
|---|---|
| Tập | `title`, `scenes`, mặc định `fps` 30, `resolution` [1080,1920], `samples` 24 cho final, `max_cuts` 2. Thời gian giây quy về frame nguyên tính từ 0. |
| Cảnh | `id` duy nhất, `world` là forest, workshop hoặc harbor. `light` dùng day_crisp, golden_sunset, dawn_mist, night_moon_clean, night_lantern_drama hoặc interior_warm. Có `cast`, `props` và danh sách `beats`. |
| Người | Khóa là ID. `role` boss, doctor, worker hoặc traveler. `at` là [X,Y,Z] theo mét, Z lên trên. `scale` từ 0.4 đến 1.6. `yaw` theo độ. |
| Vật | `kind` ball, lantern, crate, barrel, wheel hoặc asset có `asset_id`. Đặt `at`, `radius`, `grounded` để kiểm tra mặt đất, `roll` cho vật lăn. |
| Nhịp | `seconds` ít nhất 0.45 giây và 12 frame. `line` là lời dẫn. `caption` có thể chia cụm bằng dấu gạch đứng, tô vàng bằng `[[từ khóa]]`. Giữ nguyên thứ tự từ, tên riêng và số kèm đơn vị. |
| Diễn | Trong `actions` theo ID người, chọn `pose` idle, walk, kneel, bend, brace, carry, sit hoặc recoil. `look` trỏ ID, `emotion` dùng EMOTION_PRESETS trong cast_rig.py. Chỉnh `period` theo giây, `stride` và `lift` theo mét. Kiểm tra chân trụ khi đổi hướng. |
| Tương tác | `hold` trỏ ID vật trong hành động. Trong `move` theo ID vật tự do, đặt `to` và chiều cao cung `arc`. Mỗi vật chỉ có một người cầm. Tránh giao lệnh di chuyển riêng khi đang cầm. |
| Camera | `shot` wide cho không gian, track cho bước đi, face và reaction cho mặt, insert cho vật, low cho góc thấp, overhead cho quan hệ vị trí, reveal để mở cảnh. `focus` là ID hoặc all. `follow` bám chuyển động. `whip` là số frame lấy từ cuối nhịp trước. |
| Tinh chỉnh | `camera` nhận span theo mét, fov, azimuth, elevation, roll theo độ, push theo tỷ lệ, pos, target, end_pos, end_target theo XYZ. `camera_override.json` cạnh episode.json nhận shots theo ID cảnh, keys có t, pos, target, fov. Với tọa độ Three.js khai báo coord_space là three_y_up. Camera ghi đè thay quỹ đạo tự động. Web Studio chưa điều khiển toàn bộ flow. |
| Hiệu ứng | `fx` là danh sách gồm kind, at là ID neo, at_pct từ 0 đến 1. Dùng dust, splash, smoke, spark cho điểm phát, rain và water cho cả nhịp, pour cần thêm to là ID đích. |
| Âm | `sounds` gồm sfx, at theo tỷ lệ nhịp và db. Ví dụ `synth:step`, `synth:ding`. `impact` thêm rung và thud ở giữa nhịp. Tránh nhân đôi tiếng. `audio` cấp tập nhận ambience, ambience_db, bgm_track, bgm_volume_db và cues theo frame. |
| Nối | `transition` ở cảnh đi ra là dissolve hoặc cut. Hòa dùng đệm 7 frame ở 30 fps. Từ 5 điểm nối, ưu tiên đặt cut ở nhịp có impact nếu còn chỗ chưa chỉ định. Mục tiêu hòa 78–90% khi ngân sách cắt cho phép. Cảnh cuối tự kết thúc. |

## Thử hai cách đặt máy

Đối chiếu [máy dịch nhẹ](examples/ball.json) với [máy đi vòng rồi tiến gần](examples/ball_travel.json). Hai bản cùng lời và nhịp để so sánh. Ở bản thứ hai, máy dịch ngang qua nhân vật trong rừng và hạ điểm ngắm để bóng nằm trên dải chữ. Cảnh bến bắt đầu xa rồi tiến vào mặt. Bản này cũng đổi ánh sáng, bỏ tăng bão hòa hậu kỳ và thêm tiếng gió. Để tách riêng tác động của từng thông số, chỉ thay một biến ở mỗi lần thử tiếp theo.

Sau khi tạo preview và chạy compare_motion.py cho cả hai bản với cùng đoạn tham chiếu, dùng hai thư mục phiên bản làm đầu vào. Mở HTML tại chỗ để phát đồng thời, chuyển tiếng A/B và tua từng hình. Giữ nguyên vị trí tương đối của HTML và hai thư mục chứa MP4. Lệnh kiểm thử trang dùng playwright-core của dự án và Edge.

```powershell
$a = Join-Path ../projects/v14_ball (Get-Content ../projects/v14_ball/current.json -Raw | ConvertFrom-Json).path
$b = Join-Path ../projects/v14_travel (Get-Content ../projects/v14_travel/current.json -Raw | ConvertFrom-Json).path
python tools/review_pair.py $a $b ../projects/so-sanh-v14.html
node tools/check_review_pair.cjs ../projects/so-sanh-v14.html
```

## Kiểm định và bàn giao

- **Plan** ghi plan.json, shots.json, editorial.json, timeline.json, captions.ass và audio.json. Xem cảnh báo tốc độ đọc, ID không hợp lệ và âm bị thiếu trước khi chạy Blender.
- **Voice** dùng WAV khớp thời lượng với sai số tối đa 100 ms. Lệnh trên dùng OmniVoice với pvm_host. Xem [thiết lập lời dẫn](DIRECTOR.md). Bản thay thế Microsoft An có trong tools/voice_an.ps1. Có thể thay bằng WAV thu riêng. Chỉ dùng `--tts` khi được phép chuyển lời tới dịch vụ Edge. Khi ghép, spoken.ass ước lượng cụm chữ theo vùng có tiếng từng nhịp. Kiểm tra bằng tai vì đây chưa phải căn từng từ.
- **Proof** mở proof/review.jpg, các PNG và report.json. G5 kiểm tra điểm chiếu và tia che từng frame kể cả đoạn đệm. So mắt dưới mũ, cằm hơi lệch, góc hàm đậm, tiếp xúc tay chân và vùng chữ. NOT_APPLICABLE là kiểm tra ngoài phạm vi cảnh. NOT_RUN là chưa chạy và chặn duyệt.
- **Preview** kiểm tra đầu, giữa và cuối vùng hòa, cảnh tắt tiếng, bản có tiếng và preview/media.json. Preview có thể thiếu giọng. Kiểm tra voice_missing trước khi trình duyệt.
- **So mẫu** cần OpenCV và NumPy. Chọn hai đoạn có hành động tương tự. Lệnh sau tạo review.html và comparison.json trong thư mục phiên bản. Đo chuyển động toàn hình, độ sáng, độ bão hòa và mật độ biên. Đổi --offset cho preview và --start cho mẫu. Dùng các chỉ số để tìm khác biệt cần xem lại.

```powershell
python -X utf8 tools/compare_motion.py $run "../reference/private-study/The Strangest Tree of World War I_1080p.mp4" --start 0 --seconds 3.5
```

- **Final** chỉ sau khi người dùng duyệt đúng bản. Chạy `python -B -X utf8 pvm_engine/pvm.py flow tap_moi --stage final --approved <revision>`. Cần giọng và proof đạt. Kiểm tra số hình, thời lượng tiếng, độ phân giải và âm lượng −14 ± 1 LUFS. Không tự đăng.

Hai ví dụ ngắn kiểm thử các nhánh chính. Chúng chưa bao phủ mọi tổ hợp máy, FX, tài sản và tương tác. Với bối cảnh đặc thù, mở rộng flow_sets.py, direction.py và flow_blender.py cùng bài kiểm thử trước khi dùng cho cả tập.

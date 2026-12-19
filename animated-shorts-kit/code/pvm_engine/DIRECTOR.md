# Đạo diễn theo lời kể · PVM Studio Engine V15

> Theo [V15](V15.md), chỉ thực hiện phần âm thanh, phụ đề và phát hành khi được yêu cầu.

Dùng cho tập Blender mới. Bắt đầu từ [cảnh xưởng](examples/story_short.json) hoặc [xưởng và rừng](examples/story.json). Xem thêm [thư viện tham số](FLOW.md).

## Đặt cảnh trước khi nhập lời

Dùng `"director": true` ở cấp tập hoặc từng cảnh. Chọn `world`, `light`, `cast` và `props`. Gắn `name` hoặc `aliases` cho vai và đồ vật nếu lời dẫn dùng tên riêng. Các vị trí tính bằng mét, Z hướng lên. Nhân vật phụ có thể dùng `background: true` và `task` là ID vật dùng khi làm việc. Đặt họ sau chủ thể, kiểm tra vùng đầu vai và phần họ bị cắt khi đổi góc.

```json
{
  "title": "Đèn của ai?",
  "director": true,
  "scenes": [{
    "id": "x1", "world": "workshop", "light": "interior_warm",
    "cast": {"tho": {"role": "worker", "aliases": ["bác Tư"], "at": [-0.34,0.22,0]}},
    "props": {"den": {"kind": "lantern", "radius": 0.24, "at": [0.36,-0.12,0.24]}},
    "narration": "Bác Tư cúi nhìn đèn. Bỗng bác giật mình!"
  }]
}
```

Dùng `narration` dạng chuỗi hoặc danh sách câu. Khi cần căn giọng, chuyển sang `beats` có `line` và `seconds`. Nếu khai báo cả hai, beats được ưu tiên. Bộ phân tích dùng quy tắc từ khóa tiếng Việt có dấu, ưu tiên phản ứng trước mô tả vật. Tách câu có nhiều động tác thành các nhịp riêng. Tên trùng, đại từ và câu phủ định cần người dựng kiểm tra. Đặt `subject` hoặc `object` là ID để sửa suy luận.

## Kiểm tra bảy quyết định sau bước plan

| Câu hỏi | Dữ liệu cần xem | Cách sửa |
|---|---|---|
| Ai đang làm gì? | decision.actor, actions | subject, pose và hướng yaw |
| Khán giả nhìn vào đâu? | decision.focus | focus là ID hoặc all |
| Đang nói tới vật gì? | decision.object, mentioned | object, aliases và move |
| Máy đi thế nào? | camera.pos, target, drift_pos, drift_target | shot, follow, whip, camera |
| Nhân vật phản ứng ra sao? | emotion, look, delay | delay tính theo frame, mắt đi trước đầu và thân |
| Thế giới thay đổi thế nào? | effects, vị trí vật và tương tác | fx, impact, hit hoặc thêm cơ cấu riêng |
| Âm nào khớp sự kiện? | sounds theo frame tập | sounds theo tỷ lệ nhịp, db, hit từ 0 đến 1 |

Mở `runs/<revision>/direction.json`. Khi `review` bật, kiểm tra lại vai hoặc vật được chọn. Đọc thêm plan.json để thấy chuyển động và mốc nối. Câu có từ khóa bước, chạy, nhảy, cúi, soi, kiểm tra, mang theo, giật mình, lộ ra, tìm và va vào có mẫu hành động riêng. Câu chưa nhận diện dùng góc rộng và tư thế nghỉ. Ghi tay `move` cho điểm đến của vật. Bộ dựng chưa thể tự suy ra quỹ đạo vật lý chỉ từ lời.

## Máy và diễn xuất

- Góc máy được tính từ tọa độ, chiều cao vai, góc nhìn và cỡ cảnh. Máy tiến gần khi bất ngờ, lùi khi hé lộ, đi vòng có thị sai khi chuyển từ toàn sang cận. Các cảnh có nhiều nhịp được làm mềm đường máy tự động, vẫn kiểm tra đổi hướng bằng G9. Khi cung cấp camera tay, tự kiểm tra góc nối. Các khóa override thay đường tự động.
- Đặt `match: true` ở cảnh đi ra để chuyển hướng nhìn và tỷ lệ khoảng cách theo kích thước hai chủ thể. Hai nhịp biên phải theo dõi ID cụ thể, bật follow và không đặt camera tay ở đầu vào. Kiểm tra hai ảnh biên vì hình dáng, phối cảnh và phần đệm có thể khác nhau.
- Chọn walk hoặc run, chỉnh stride, period, lift. Pose jump thêm quỹ đạo lên xuống với height mặc định 0,43 m. Kiểm tra tiếp đất và bóng. Dùng carry cùng hold cho vật gần tay. Đây là chuyển động có khóa theo thời gian, chưa có mô phỏng lực hay phát hiện mọi va chạm.
- Khi có impact, hit định giờ rung máy và âm trầm. Ở xưởng đèn lóe sáng rồi dịu lại. Khung lia nhanh dùng motion blur ngắn. Bộ màu illustrated giảm độ bão hòa, chỉnh tương phản, sắc độ vùng tối và độ nét, có thể tắt bằng audio.grade bằng off.
- Trong thư mục từng cảnh, camera.json lưu đường máy thật, silhouettes.json lưu tỷ lệ khung bao đầu và toàn thân chiếu từ Blender. Chú ý vertical_crop ở cận cảnh. Ước lượng từ khung bao có thể lớn hơn phần thực sự nhìn thấy.

## Chạy và đo

Từ thư mục code, tạo slug mới cho mỗi thử nghiệm độc lập. Mặc định duyệt hình không tiếng.

```powershell
python -B -X utf8 pvm_engine/pvm.py flow demo_director --source pvm_engine/examples/story_short.json --stage plan
$base = '../projects/demo_director'
$run = Join-Path $base (Get-Content "$base/current.json" -Raw | ConvertFrom-Json).path
python -B -X utf8 pvm_engine/pvm.py flow demo_director --stage proof
python -B -X utf8 pvm_engine/pvm.py flow demo_director --stage visual
$ref = "../reference/private-study/The Strangest Tree of World War I_1080p.mp4"
python -X utf8 tools/frame_study.py $run $ref --visual --start 0
```

Mở visual_study.json. Công cụ đo từng khung ở 270 × 480 theo đồng hồ bản xem thử. Chọn đoạn gốc cùng loại hành động và góc máy bằng --start. Dữ liệu gồm độ sáng, tương phản, bão hòa, mật độ biên nền, chuyển động P90, dịch chuyển nền ước lượng từ các điểm bám, độ phóng và khung nghi chuyển cảnh. Vùng mặt sáng có viền được dùng để ước lượng tỷ lệ mặt, độ dày nét và độ lệch trọng tâm ngang. Thiếu bằng chứng được ghi null. Mặt nhỏ, kính, tóc, bầu trời hoặc chữ có thể gây nhận diện nhầm. Không suy tỷ lệ đầu/thân thật của bản gốc từ tỷ lệ mặt.

Đối chiếu speech_onset_ms với điểm bắt đầu nhịp, nghe lại từ khóa và xem thời điểm vật xuất hiện. Công cụ chỉ đo lúc có tiếng và chưa hiểu từng từ. Tránh quy các biến đo thành một điểm giống tổng hợp. Duyệt bản xem thử đúng revision trước khi xuất bản đầy đủ.


## Giọng dẫn PVM bằng OmniVoice

Lệnh --omnivoice chạy Python trong E:/Ommivoice/.venv và dùng mô hình k2-fsa/OmniVoice có sẵn trên máy. Cần hai tệp voices/pvm_host.wav và voices/pvm_host.txt. Dùng PVM_OMNIVOICE_DIR nếu chuyển thư mục cài đặt, PVM_VOICES_DIR nếu chuyển riêng hồ sơ giọng. Trên máy có CUDA, mặc định dùng hybrid để GPU mã hóa và giải mã âm thanh, CPU chạy mô hình tạo lời. Có thể chọn PVM_OMNI_DEVICE là cuda:0 nếu đủ VRAM. Chế độ cpu thuần gặp lỗi trong bước đọc mẫu ở bản cài đặt này. Không cần mở Web UI hoặc tải Whisper. Chạy bước voice trước Blender để nhả bộ nhớ GPU.

Mỗi nhịp có lời được tổng hợp riêng. Thư mục omni chứa âm từng nhịp và manifest.json. Bộ nhớ đệm phụ thuộc nội dung câu, thời lượng và hồ sơ nguồn. Khi thay mô hình, tạo phiên bản mới để tránh dùng lại âm đã lưu. Kiểm tra phát âm tên riêng và câu ngắn trước khi duyệt. Nếu thiếu mô hình hoặc hồ sơ, sửa cấu hình hoặc dùng --voice với bản thu riêng. Không tự chuyển sang dịch vụ trực tuyến.

Để nghe giọng mới trên bản preview đã kiểm tra, thay mã dưới đây bằng tên thư mục phiên bản cũ cùng slug có preview/draft.mp4 và preview/report.json. Chỉ ghép khi plan.json hai bản giống nhau. Đầu ra riêng tại dub/dub.mp4, giữ nguyên preview/preview.mp4. Duyệt lại bản có giọng mới trước khi xuất.

```powershell
python -B -X utf8 pvm_engine/pvm.py flow demo_director --stage dub --reuse <revision> --omnivoice
```

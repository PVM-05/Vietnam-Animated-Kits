# PVM Studio Engine V15 · Duyệt hình

> Theo [V15](V15.md), chỉ thực hiện phần âm thanh, phụ đề và phát hành khi được yêu cầu.

Chạy trong thư mục `animated-shorts-kit/code`. Hai mẫu dùng cùng cơ chế dựng hình với đạo diễn tự động. [Xưởng](examples/story_short.json) dùng cận vật rồi chuyển sang phản ứng. [Rừng và bến](examples/visual_outdoors.json) dùng góc rộng, đi bộ, bóng lăn và góc phản ứng.

```powershell
python -B -X utf8 pvm_engine/pvm.py flow review15studio --source pvm_engine/examples/story_short.json --stage visual
python -B -X utf8 pvm_engine/pvm.py flow review15outdoors --source pvm_engine/examples/visual_outdoors.json --stage proof
$run = Join-Path ../projects/review15studio (Get-Content ../projects/review15studio/current.json -Raw | ConvertFrom-Json).path
# Khi có bản cũ cùng thời lượng, đặt $previous thành thư mục runs tương ứng.
if ($previous) { python -X utf8 tools/visual_review.py $run $previous }
python -X utf8 tools/frame_study.py $run "../reference/private-study/The Strangest Tree of World War I_1080p.mp4" --visual
```

`visual/visual.mp4` là bản duyệt dọc, cạnh dài tối đa 480 px, chỉ có hình. `visual/review.jpg` và `proof/review.jpg` là ảnh mẫu từ Blender trước khi chỉnh màu. Xem video để đánh giá màu thật. Khi có bản so sánh, mở `visual_review.html` để so với phiên bản trước cùng số khung và fps. Trang này sử dụng tệp video tương đối, hãy giữ nguyên cấu trúc thư mục. Tốc độ máy tính theo tọa độ thế giới m/s. Công cụ frame_study đo dịch chuyển nền theo pixel, chịu ảnh hưởng của chiều sâu, xoay máy và che khuất.

## Trình tự rà hình

1. **Đầu và dáng.** Kiểm tra chính diện, nghiêng và cúi. Khối má trên rộng hơn cằm, trọng lượng viền dồn nhẹ sang trái. Xem đường tiếp giáp mũ, vị trí mắt và các ngón tay cách điệu khi chạm vật. Giữ màu áo, phụ kiện đặc trưng từng vai. Áo thợ và du khách dùng UV quấn quanh với túi, nẹp, viền và nếp. Áo bác sĩ và ông chủ tiếp tục dùng mẫu riêng.
2. **Chiều sâu.** Đặt đạo cụ có vai trò trong câu chuyện. Xưởng dùng vân gỗ dọc thớ, bàn thợ, ê-tô, dụng cụ và cửa sổ chiếu sáng. Rừng có rễ, cành, cụm lá thấp và dãy núi xa nhạt màu. Bến có thừng quấn trụ, dây neo và phao. Chi tiết tự sinh theo seed. Khi vật đi qua bộ cảnh cần xem lại vùng va chạm vì không có bộ giải vật lý cho mọi đồ trang trí.
3. **Đường máy.** Máy bám có dự đoán hướng chuyển động trong khoảng 0,17 giây, giới hạn dịch điểm nhìn. Độ cong và thay đổi cao độ phụ thuộc cỡ cảnh. Khi lia vào phản ứng, kiểm tra vai, cằm, hướng mắt và thời điểm vật ra khỏi khung. Khóa camera thủ công khi cần quỹ đạo tuyệt đối. Kiểm tra camera.json, silhouettes.json và gates.json của từng cảnh.
4. **Hậu kỳ.** Bộ màu illustrated dùng mặc định khi bật director. Kiểm tra chiều sâu màu vùng tối, độ trắng mặt, bão hòa và độ rõ viền. Để so tách biệt, đặt audio.grade bằng off trong một bản riêng. Nhãn audio.grade được giữ vì tương thích dữ liệu V14.
5. **Đối chiếu.** Chọn cửa sổ có loại chuyển động tương đương, truyền --start theo giây. Đọc visual_study.json và kiểm tra lại mẫu trực tiếp khi chỉ số bất thường. Đường viền đo ở vùng mặt sáng có thể bị lẫn với tóc và hậu cảnh. Không suy tỷ lệ giống tổng thể từ một đoạn ngắn.


## Đi bộ qua rừng · V15

Chọn [mẫu forest_walk](examples/forest_walk.json). Đặt director ở cấp tập, world bằng forest. Đổi seed để thay cành nhánh, lá cùng lớp cỏ. Bật shot track và focus theo ID người. Không đặt camera tay khi muốn tự tính đường lùi và vòng theo hướng yaw. Cấu trúc rừng trong woodland.py dùng các lưới lá gấp và cành thuôn riêng, chuyển động gió theo cụm. Không cần tải texture ngoài.

- Chỉnh stride theo mét, period theo giây mỗi chu kỳ hai bước và lift theo mét. Giá trị mẫu là 0,176 m, 0,94 giây và 0,129 m. Khoảng cách đi bằng bốn lần stride nhân scale và số chu kỳ đã làm tròn tới nửa chu kỳ.
- Với tư thế walk, tùy chọn glance có at từ 0 đến 1 tính trong nhịp và degrees trong khoảng −36° đến 36°. Khi không có vật nhìn cụ thể, mắt liếc trước rồi đầu và thân xoay theo. Tránh đặt look vào vật khác đồng thời.
- Dùng camera.json kiểm tra hành trình và silhouettes.json xem biến thiên chiều cao nhân vật. Với một cú máy bám, kiểm tra đầu, giữa và cuối cảnh cùng các mốc chân tiếp đất. Kiểm tra chênh lệch vị trí giữa các khung trụ liên tiếp trong stride.json. Phép đo dùng điểm cổ chân trong rig Blender, không tính phần đế giày lăn theo mũi chân. Đọc riêng từng bên khi đổi tư thế giữa các nhịp.

```powershell
python -B -X utf8 pvm_engine/pvm.py flow review15walk --source pvm_engine/examples/forest_walk.json --stage visual
$run = Join-Path ../projects/review15walk (Get-Content ../projects/review15walk/current.json -Raw | ConvertFrom-Json).path
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' -b --factory-startup --python-exit-code 1 -P tools/audit_stride.py -- $run
```

Khi kiểm định tập cũ, chạy mã rig cùng phiên bản với bản đã render. Công cụ kiểm tra dựng lại chuyển động từ plan.json bằng mã hiện tại. Nếu đo lại sau khi đổi mã rig, các kết quả có thể khác.
Với cảnh dưới tán rừng, chạy `python -B tools/forest_grade.py $run` sau visual. Xem `visual/canopy.mp4` cạnh `visual/visual.mp4` để so độ sáng vùng bóng, độ tách của tay áo với cây và màu da. Hai tệp dùng chung bản dựng thô. Bản canopy là tùy chọn riêng cho cảnh rừng tối.

# Kiểm tra bản dựng và điều kiện phát hành
Mã kiểm định nằm trong `code/src/engine/check/`.

## Lỗi chặn về tương tác vật lý
- Nhân vật xuyên qua người, xe, tường, kệ hoặc bàn.
- Tay xuyên kệ, tay rời khỏi tay đẩy khi đẩy xe hoặc hai xe đẩy xuyên nhau.
- Người và xe lơ lửng hoặc chìm sàn, giỏ cầm tay xuyên sàn.

## Lỗi chặn về bố cục
- Mép khung cắt mặt hoặc đầu chủ thể ngoài phần cắt có chủ đích.
- Máy quay xuyên hình khối hoặc cách đầu đang hiện trong ảnh dưới 0,5 mét.
- Chủ thể bị che ít nhất năm khung hình hoặc bị nhân vật tiền cảnh che.

## Cảnh báo bố cục
- Chủ thể lệch, quá nhỏ hoặc quá lớn, chân bị cắt, đầu thiếu khoảng trống, mặt dưới phụ đề hoặc biển hiệu khó đọc.

## Duyệt bản dựng
Xuất khung và đoạn thử để phát hiện lỗi. Trước khi phát hành, xử lý lỗi chặn hoặc ghi ngoại lệ đã được chủ kênh duyệt.


---

## Kiểm định câu chuyện S1–S9

Chạy `npm run gates` với `VIDEO` trỏ đúng video. Bộ kiểm định chạy S1–S9 mặc định. S2 và S4 là cảnh báo cần xem lại bằng hình. Các mục còn lại là lỗi chặn. Ngưỡng nằm trong `code/src/engine/check/story_thresholds.ts`.

| Mã | Nội dung kiểm tra | Video ngắn (`1080×1920`) | Video dài (`1920×1080`) |
|---|---|---|---|
| `S1_MISSING` | Required `must_show` tag missing count, wrong state, or visible `< 60%` of beat frames | `>= 60%` | `>= 60%` |
| `S2_TINY` | **Cảnh báo** khi chủ thể chính hiện diện nhưng nhỏ hơn mốc tham khảo | 5% chiều cao khung (`0.05`, đồng bộ `C-59`) | 18% chiều cao khung (`0.18`) |
| `S3_STATIC` | Too long without new action, movement `> 0.25m`, new prop/state, or shot/location change | `<= 2.5s` | `<= 4.0s` |
| `S4_REPEAT` | **Cảnh báo** khi một tổ hợp nơi chốn, dàn nhân vật và cỡ cảnh chiếm tỷ lệ cao hoặc có ít nơi chốn | Mốc 40% (`0.40`) và tối thiểu 1 nơi (`minLocationsShort = 1`, đồng bộ `C-52`, `C-58`) | Mốc 20% (`0.20`) và 2 nơi mỗi phút |
| `S5_SPOILER` | Any `forbidden` tag visible in frame before its reveal beat | `0` frames | `0` frames |
| `S6_CAPTION` | Caption splits Vietnamese compound/name/number+unit/tag, or covers main subject | `0` splits | `0` splits |
| `S7_OVERLAY` | Kiểm lớp phủ `Caption`, `StoryHUD`, `Watermark` và chặn lời dẫn đặt lên biển hiệu | Cùng quy tắc | Cùng quy tắc |
| `S8_NO_BEAT` | Missing `beats.json`, unmatched `start_word`, or narration uncovered by any beat | `100%` covered | `100%` covered |
| `S9_TWINS` | Two main characters in same beat differ by fewer than 2 silhouette traits | `>= 2` diffs | `>= 2` diffs |

Đánh giá S2 ở kích thước điện thoại. Với S4, xem một bối cảnh có phục vụ câu chuyện qua nhiều hành động, hướng nhìn hoặc quy mô hay không. Dùng hình khối và máy quay trong cảnh cho bản đồ, cảnh cắt lớp và góc nhìn trong xe. Ghi ngoại lệ của lỗi chặn vào `GATE_WAIVERS` khi chủ kênh đã duyệt.

# Dàn cảnh theo câu chuyện · V15.4

## Trước khi dựng

Viết một câu mô tả việc xảy ra phía sau nhân vật và điều người xem sẽ hiểu khi tắt tiếng. Đọc lại lời kể để chọn đúng một sự kiện chính cho mỗi nhịp. Đánh dấu các chi tiết có vai trò giải thích địa điểm, báo trước biến cố hoặc cho thấy hậu quả. Bỏ bớt chi tiết tranh sự chú ý với mắt, bàn tay và vật đang di chuyển.

| Lớp | Vai trò | Chuyến tàu qua đèo |
|---|---|---|
| Sát máy | Đưa người xem vào cảnh, tạo thị sai | Mép thân cây, lá sát đường, nước phản chiếu |
| Khoảng diễn | Cho thấy dáng đi và phản ứng | Lối đi trống, bóng chân, người đi bộ |
| Trung cảnh | Báo cho người xem biết nhìn đâu | Cột báo hiệu sọc sáng và tối, tay đòn đỏ |
| Hậu cảnh chuyển động | Giải thích phản ứng | Đầu máy kéo toa, bánh quay, khói trôi trên cầu |
| Xa nhất | Cho biết địa hình và nơi chốn | Ruộng, nhà mái ngói, dây điện, sườn đồi và trời |

**Giữ liên tục giữa các góc máy.** Dùng cùng seed và vị trí địa vật nếu quay lại cùng nơi. Khi đổi góc, rà hướng chuyển động, khoảng cách, bóng nắng, vị trí tay đòn và đoàn tàu. Mỗi cảnh có đồng hồ riêng. Nếu chuyển cảnh giữa lúc tàu đi qua, cần dàn lại mốc thời gian hoặc giữ trong một cảnh với nhiều nhịp.

## Cấu hình đã triển khai

Trong cảnh `world: forest` có `director: true`, chọn một trong hai cấu hình sau. Ví dụ JSON nằm trong [làng dưới chân đèo](examples/village153.json) và [chuyến tàu qua đèo](examples/railway153.json).

- `"backdrop":{"kind":"village"}` mở khoảng trống xuyên qua rừng. Có dãy nhà, ruộng bậc, mái ngói, cửa sổ, hàng cột và dây võng. Hợp cho cảnh giới thiệu nơi chốn hoặc nhìn từ xa.
- `"backdrop":{"kind":"railway","beat":0,"actor":"linh","at":0.55,"speed":3.65}` thêm cầu, đường ray, tín hiệu và đoàn tàu chạy từ phải sang trái. Chọn khi câu chuyện cần đường sắt. Vị trí cầu và hướng chuyển động cố định trong mẫu này.

| Trường | Ý nghĩa |
|---|---|
| beat | Số thứ tự nhịp trong cảnh, bắt đầu từ 0 |
| at | Vị trí tương đối của thời điểm đầu máy đi qua mốc đã dựng, từ 0,25 đến 0,8 |
| speed | Tốc độ tàu từ 1 đến 7 m/s. Ảnh hưởng đến thời điểm đổi tín hiệu và tốc độ quay bánh |
| actor | Tùy chọn. ID vai đang walk với hướng nhìn tự do. Bỏ trường này nếu chỉ muốn chuyển động nền |

Nếu có actor, hệ thống ưu tiên glance đã viết. Nếu thiếu glance, mắt và đầu quay theo diễn biến, điểm ngoái nhìn rơi sau mốc tàu đi qua khoảng 0,1 giây. Khi đủ số khung, mặt đổi sang ngạc nhiên rồi trở về biểu cảm của nhịp. Chọn góc máy track với focus là actor để máy dịch theo hướng nhìn.

## Phiên chợ và vai phụ

Xem [mẫu chợ đồi](examples/market154.json). Cả làng và đường sắt đều dùng dãy nhà mới. Sáu kiểu mặt tiền gồm nhà gác, nhà có hiên, cửa hàng, nhà đầu hồi, nhà có ban công và nhà mái che. Vị trí nền, góc và chiều rộng thay đổi theo seed. Giữ nguyên seed khi đổi góc quay tại cùng một địa điểm. Các kiểu nhà vẫn theo một thứ tự cố định để tránh hai nhà liền nhau cùng kiểu. Hãy rà khung hình vì mỗi góc chỉ thấy một phần của phố.

Để thêm sinh hoạt, chọn backdrop village và khai báo trong cast. Dùng một vai chính riêng. Đặt người làm việc bên cạnh lối đi để bàn, giỏ và cán chổi còn trong khung. Ví dụ sau dùng hai nhân vật khác nhau.

```json
{
  "mai": {"role":"worker","background":true,"chore":"sweep","at":[-1.22,3.76,0],"scale":0.86,"yaw":12,"start_at":0.18},
  "ba": {"role":"boss","background":true,"chore":"sort","at":[1.26,3.61,0],"scale":0.9,"yaw":-10}
}
```

- sweep dựng chổi tre, bó rơm, dây buộc và lá khô. Một lượt gồm quét sát đất rồi nhấc chổi về. Lá gom lại trong lượt đầu. Hai tay bám cùng cán.
- sort dựng quầy bằng ván, giỏ đan và cam. Người bán với tay, nhấc một quả lên rồi đặt vào giỏ bên kia. Mỗi lượt dài 2,04 giây. Tối đa bốn quả di chuyển, sau đó tay nghỉ. Cần ít nhất 1,4 giây sau lúc bắt đầu để thấy lần đặt đầu tiên.
- start_at tính theo giây từ đầu cảnh. Đổi yaw trên vai để xoay đồng thời cả người và dụng cụ. Engine tự đặt tư thế đứng và điều khiển tay, đầu, hông. Tránh gán thêm pose di chuyển, hold hay hướng nhìn khác cho vai đang làm việc. Công việc chạy xuyên các nhịp trong cùng cảnh.
- Bố trí vai phụ theo hành động chính. Dùng khoảng trống quanh mặt và tay, giữ bàn dưới đường mắt. Dời vai nếu mép quầy, cột hoặc cành cây cắt vào nhân vật. Dùng các khung kiểm tra khi chổi sát đất, khi quả cam lên cao và khi đặt xuống. Chỉ giữ chuyển động giúp người xem hiểu địa điểm.

Từ thư mục code, sau khi có proof, dùng lệnh sau với đúng mã engine của phiên bản đã dựng.

```powershell
$base = '../projects/morning154'
$run = Join-Path $base (Get-Content "$base/current.json" -Raw | ConvertFrom-Json).path
$exe = python -B -c "from pvm_engine.workflow import blender; print(blender())"
& $exe -b --factory-startup --python-exit-code 1 -P tools/audit_market.py -- $run
```

market_grips.json đo khoảng cách từ đầu đường cong cánh tay đến trục cán chổi hoặc tâm quả trong thời gian cầm. Ngưỡng là 2 mm. Phép đo này kiểm tra điểm neo. Vẫn cần xem độ xuyên bề mặt, bóng, cạnh bàn và mức độ che khuất trên hình.

## Hai vai tương tác

Xem [mẫu chuyền cam](examples/market155.json) và [ghi chú V15.5](V15.md) nếu muốn ngắt nhịp làm việc bằng sự kiện chung. Ở chế độ này, người bán chuyển một quả cam sang tay người quét sân. Kiểm tra cả hai điểm tiếp xúc cùng đường bay giữa hai người. Với cảnh thường, thời gian của mỗi lượt làm việc có dao động nhẹ, các con số ở trên là thời lượng danh nghĩa.

## Đọc kết quả

Dùng [quy trình V15](V15.md), thay slug và tệp ví dụ. Trong direction.json trường frame là mốc toàn tập, còn warning, passing, glance và clear là khung cục bộ của cảnh. clear là lúc đuôi toa qua mốc và tay đòn bắt đầu trở về. Nếu nó ở sau khung cuối, cảnh kết thúc khi tàu chưa qua hết. Kéo dài nhịp hoặc cho tàu qua sớm hơn nếu cần thấy trạng thái kết.

1. Xem proof/review.jpg theo thứ tự thời gian. Kiểm tra tín hiệu trước khi tàu xuất hiện, đầu máy lúc sang bên trái, mắt người và khoảng trống cuối cảnh.
2. Xem samples trong gates.json, tìm locomotive. Engine lấy mẫu tâm nồi hơi quanh mốc passing. Nếu tâm bị che hoặc ngoài khung đúng mốc này, kiểm tra camera báo lỗi. Vẫn phải nhìn hình để phát hiện các phần khác bị che, như đèn, bánh xe hoặc ống khói.
3. Chạy visual để xem chuyển động thật. Soi điểm tiếp xúc bánh và ray, tốc độ hơi khói, bóng, mép cắt giữa đầu người và cầu. Đọc motion.json rồi xem lại các khoảng được đánh dấu.
4. Khi làm bối cảnh khác, giữ nguyên cách xác định nguyên nhân và hậu quả. Ví dụ ở xưởng, dây curoa dừng trước khi người thợ quay lại. Ở bến, dây neo căng trước khi thuyền dịch chuyển. Đây là ý tưởng dàn cảnh, chưa có preset tự dựng hai cơ chế này.


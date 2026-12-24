# Quy chuẩn Chất lượng Bối cảnh 3D PVM

> Tên module và thông số Blender dành cho nhánh A. Yêu cầu về chi tiết, ba lớp chiều sâu, tiếp xúc và bối cảnh phản ứng áp dụng cho mọi nhánh.

- **Thiết kế trước khi code:** Lập `sets/<ten>.md` (nơi/thời đại/thời tiết, góc máy sáng tạo, vật chính tương tác 3D, bố cục 3 lớp `FG/MG/BG`, các hiệu ứng bối cảnh phản ứng với câu chuyện).
- **CẤM KHỐI HỘP TRƠN THÔ — CHUẨN THẾ GIỚI 3D ĐA CHI TIẾT TỪ SCRATCH + `.glb`/`.gltf` SẠCH:**
  - **TUYỆT ĐỐI CẤM** đặt khối vuông/trụ/cầu trơn không texture không chi tiết hay mặt đất phẳng một màu.
  - **Ưu tiên #1 — Xây 3D đa chi tiết từ scratch theo đúng bối cảnh từng câu chuyện (`code/pvm_engine/scratch_world.py` + module riêng của tập):** Mọi công trình, địa hình, phương tiện, đạo cụ cầm tay dựng tách rời từng bộ phận để chuyển động độc lập tương ứng với hành động trong kịch bản (bánh xe tự xoay tỷ lệ `-dist/r`, cửa/nắp mở bản lề, cơ cấu máy xoay/giật, vật thể cắt lõm/vỡ/móp thật) + **texture thủ tục/canvas giàu chi tiết đúng chất liệu thật** (vân gỗ, gạch/bê tông, nhựa đường/đất bùn, thép xước, vải/da khâu, cây cỏ 3D, bầu trời & mây 3D).
  - **Hỗ trợ thêm `.glb`/`.gltf` thật (Polyfork / Poly Haven CC0 qua `world_kit.py`):** Cô lập sub-mesh sạch, làm dịu về bề mặt cách điệu đồng nhất (không ảnh chụp PBR gai góc, không dán ảnh cắt ghép).
  - **Khớp bề mặt hố cắt / vùng biến dạng không lộ viền:** Mọi bề mặt nền có cắt lỗ/lõm 3D thật phải lấy mẫu texture theo **tọa độ thế giới (`Position`)** và khớp cao độ `z_surf = 0.0002m` để viền ghép tàng hình 100%.
- **Ánh sáng Sun thực, Thế giới phản ứng câu chuyện & Chiều sâu 3 lớp:**
  - **1 nguồn Sun thật (`sun.angle = 0.85°–1.3°`)** đổ bóng realtime sắc nét trên toàn cảnh và nhân vật + `CloudGobo` mây trôi + chuyển thời gian & đèn cục bộ đúng bối cảnh (đèn pha xe, đèn lồng, đèn nội thất, ánh lửa).
  - **World-Reactive FX tương ứng câu chuyện:** Bối cảnh phải phản ứng vật lý 3D thật với hành động nhân vật (bề mặt bị cắt/lún/nứt dần theo hành động; hạt tia lửa, bụi, nước, mảnh vỡ hoặc khói mờ `Transparent + Diffuse` bám điểm tương tác di chuyển qua `origin_fn(f)`; va chạm gây móp/nghiêng; hiệu ứng thị giác diegetic phục vụ cao trào).
  - Đủ 3 lớp `FG/MG/BG ≥ 3`, có chiều sâu đường chân trời kéo dài vượt mép trái–phải + sương mù `aerial perspective` mịn; độ nổi địa hình/thảm cỏ/cây thật `≥ 0,08m`.
  - Không xuyên thấu, lơ lửng hay chìm đất; không dùng bảng chữ giải thích giả. Chỉ bật DOF ống kính ở cảnh macro có chủ đích.
- **Đánh giá & Tái sử dụng:** Tự chấm độc lập thang A–H (`≥ 14/16`, không tiêu chí nào `0`) từ ảnh tĩnh + soi 1:1 (tối đa 3–4 vòng sửa). Sau mỗi video cập nhật `scratch_world.py`/`kits/`, `CATALOG.md` và `learnings.md`.

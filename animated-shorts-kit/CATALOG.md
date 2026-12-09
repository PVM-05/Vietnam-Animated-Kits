# PVM Shared Asset & Library Catalog (`CATALOG.md`)

> **Quy trình xử lý khi thiếu model (Bắt buộc theo đúng thứ tự — KHÔNG dùng khối hộp thay thế):**
> 1. **a) Tra `CATALOG.md` trước** (tái dùng kit, máy tạo tham số, đạo cụ `.glb` đã có).
> 2. **b) Tìm & tải theo nhu cầu từng video** từ nguồn thương mại hợp lệ: ưu tiên **Polyfork** (hiện có **3.868+ model & bộ kit low-poly miễn phí**, `Polyfork License`), **Kenney** (CC0), **KayKit free** (CC0), **Quaternius** (bộ trước 8/2026 CC0), **Poly Pizza** (CC0 / CC BY). **Cấm NC / không rõ giấy phép.**
> 3. **c) Dựng bằng code theo ảnh tham khảo thật** (ưu tiên mở rộng máy tạo tham số `procedural_gen.tsx` / `vn_props.tsx` hoặc dựng mới trong `code/src/engine/kits/`).
> 4. **d) Vẫn không đạt chuẩn chất lượng** → dừng và báo chủ kênh.
> - **Bắt buộc lập danh sách đồ cần trước mỗi video** (`sets/_template_asset_list.md`: *Đã có / Cần tải / Cần dựng*).
> - **Món mới bổ sung** phải có **ảnh xem trước**, **tag (`vùng`, `thời đại`, `loại`)** và **1 dòng trong `CATALOG.md`**.
> - **Nhân vật người que** luôn dựng bằng code (không tải model nhân vật 3D); **kiến trúc & trang phục lịch sử Việt Nam** luôn dựng bằng code theo ảnh tư liệu thật.

---

## 1. Bộ bối cảnh 3D chuyên biệt (`code/src/engine/kits/`)

| Kit | Đường dẫn | Mô tả 1 dòng |
|---|---|---|
| `harbor` | `code/src/engine/kits/harbor/harbor.tsx` | Bến sông & tàu thủy Việt Nam đầu thế kỷ 20, cầu cảng, kiện hàng, sông nước |
| `station` | `code/src/engine/kits/station/station.tsx` | Nhà ga & sân ga đoàn tàu, biển ga Việt hóa, đường ray |
| `classroom` | `code/src/engine/kits/classroom/classroom.tsx` | Lớp học Việt Nam với bảng xanh, bàn ghế gỗ, cửa sổ |
| `office` | `code/src/engine/kits/office/office.tsx` | Văn phòng công sở hiện đại có bàn máy tính, vách kính, khu làm việc |
| `livingroom` | `code/src/engine/kits/livingroom/livingroom.tsx` | Phòng khách nhà Việt Nam có bàn ghế, tivi & bóng đèn bật/tắt theo kịch bản |
| `mystery_village` | `code/src/engine/kits/mystery_village/mystery_village.tsx` | Làng quê bí ẩn ban đêm, cổng làng, cây đa, đèn lồng |
| `downtown` | `code/src/engine/kits/downtown/downtown.tsx` | Phố thị, đường lớn, tòa nhà, vỉa hè, phù hợp cảnh tắc đường/đô thị |
| `grocery` | `code/src/engine/kits/grocery/store.tsx` | Siêu thị / cửa hàng tạp hóa, quầy kệ, bãi đỗ xe |
| `streetcar` | `code/src/engine/kits/streetcar/streetcar.tsx` | Tuyến tàu điện phố cổ & trạm dừng |

---

## 1B. Máy tạo 3D theo tham số & Gói phong cách Vùng × Thời đại (Sinh hàng trăm biến thể)

| Module | Thành phần | Tag (`vùng, thời đại, loại`) | Công dụng |
|---|---|---|---|
| `code/src/engine/kits/procedural_gen.tsx` | `BuildingGen`, `OpeningGen`, `FurnitureGen`, `MarketStallGen`, `TreeGen`, `TerrainGen`, `WaterGen`, `SimpleVehicleGen` | `global, multi-era, generator` | 8 máy tạo tham số theo seed (nhà & mái, cửa/cửa sổ, nội thất, quầy hàng, cây, địa hình, mặt nước động, thuyền/xe đẩy/xe tải) |
| `code/src/engine/kits/style_packs.ts` | `STYLE_PACKS`, `getStylePack` | `vietnam / east_asia / south_asia / middle_east / europe / north_america / latin_america / africa × ancient..future` | Đăng ký gói phong cách vùng & thời đại (hiện có sẵn `vietnam_modern`, `vietnam_early_20c`; chỉ dựng thêm gói mới từ ảnh tư liệu khi có video cần rồi giữ lại dùng tiếp) |
| `code/src/engine/kits/vn_props.tsx` | `TubeHouseVN`, `MovingTrafficVN`, `TraDaStallVN`, `CeilingLampVN`, `WallACUnit`, `StandingFanVN`, `CoffeeTableVN`, `WindowWithCurtainsVN`, `WallDecorVN`, `WaterJugStackVN`, `RoadMarkingsVN`, `OverheadWiresVN`, `VendorCartVN`, `GroceryShelvesVN` | `vietnam, modern, architecture+props` | Bộ đạo cụ nhà ở & đường phố Việt Nam giàu chi tiết (tường gạch/sơn, ban công, cửa chớp xanh, quán trà đá, xe chạy thật) |

> **Nhóm tài nguyên mở rộng theo nhu cầu từng video (ưu tiên tải từ kho 3.868+ model Polyfork trước, thiếu thì dựng tham số):**
> - *Đạo cụ đời sống:* đồ ăn, tiền, điện thoại, đồ bếp, giường, quần áo.
> - *Sinh vật & thiên nhiên:* chó mèo, trâu bò, chim, núi, đá, sông biển.
> - *Nơi chốn:* chợ, bệnh viện, bếp, phòng ngủ, đền chùa, ruộng, sa mạc, tuyết, vũ trụ, cung điện, chiến trường cổ.

---

## 2. Thư viện kể chuyện & hiệu ứng dùng chung (`code/src/engine/fx/`)

| Module | Thành phần chính | Công dụng |
|---|---|---|
| `Crowd.tsx` | `buildCrowdPeople`, `CrowdBackdrop3D` | Tạo đám đông 10–100 người que có seed (`queue`, `gather`, `run`, `leave`) chống lỗi sai quy mô |
| `Transforms3D.tsx` | `BuildUp3D`, `StateSwap3D`, `VehicleStream3D` | Xây lên/đổ sập, đổi cũ→mới, dòng xe cộ di chuyển liên tục |
| `Explainers3D.tsx` | `GrowingStack3D`, `CompareScale3D`, `MapRoute3D`, `CutawayBox3D` | Minh họa trực quan cho beat `quantity` & `abstract` (cột so sánh, chồng tiền/hàng, bản đồ lộ trình, hộp cắt mặt) |
| `Transitions.tsx` | `Transitions` (`wipe`, `time_skip`, `flashback`) | Chuyển cảnh đổi bối cảnh, nhảy thời gian, hồi tưởng (không chữ thừa) |
| `StoryHUD.tsx` | `StoryHUD` (`survival_clock`, `history_year`, `mystery_case`, `life_clock`) | Đồng hồ / mốc năm / thẻ hồ sơ HUD thay thế chữ dẫn chuyện trên biển hiệu |
| `Emotes3D.tsx` | `Emotes3D`, `SpeedLines` | Biểu tượng cảm xúc 3D (`lightbulb`, `anger`, `question`, `exclaim`, `thought`, `heart`) + tia tốc độ |
| `BrandMark3D.tsx` | `BrandMark3D` (`stencil`, `plaque`, `sticker`) | Dấu `PVM` nhỏ gắn trong thế giới 3D (có khóa `era="historical"` để không phá bối cảnh lịch sử) |

---

## 3. Nhân vật người que & thư viện hành động (`code/src/engine/chars/` & `chars_full/`)

- **Nhân vật dẫn chuyện đặc trưng kênh:** `pvm_host` (mũ boater tối viền cam `#ff922b`, kính tròn, áo ghi-lê xanh cổ vịt `#256c78`, cà vạt cam `#ff6b35`, dáng mảnh `scale: 1.04, wide: 0.94`).
- **Dàn nhân vật Việt Nam dựng bằng code:** `buoi`, `sonha`, `phap`, `tho_vn`, `bac_tu`, `co_lan`, `ba_nam`, `ong_bay`, `teo`, `bi`, `mai`, `hung`, `lan_anh`, `sep`, `shipper`, `co_giao`, `chu_bv`, `tho_xe` (cùng dàn cơ sở `goldman`, `woman`, `man`, ...).
- **28 hành động (`ActName`):**
  - Cơ bản: `idle`, `walk`, `talk`, `push`, `pull`, `point`, `cross`, `flex`, `shrug`, `slump`, `bounce`, `cheer`, `tired`, `tiredWalk`, `wink`, `lookSide`, `think`, `present`, `proud`, `eureka`, `wave`.
  - Mở rộng kể chuyện (Giai đoạn 4): `run`, `carry`, `exchange`, `work`, `fall`, `celebrate`, `despair`.

---

## 4. Đạo cụ 3D `.glb` dùng chung (`code/public/models/` — nạp qua `PolyModel.tsx`)

> Mọi file bên dưới đều tự động chuyển sang vật liệu `lookToon` và đặt sát mặt đất `y = 0` khi dùng `<PolyModel file="..." height={...} />`. Chi tiết nguồn & giấy phép xem tại [CREDITS.md](./CREDITS.md).

| File `.glb` | Nhóm | Gợi ý chiều cao (`height`) | Công dụng chính |
|---|---|---|---|
| `boxy-sedan-70s-7d55f7.glb` | Phương tiện | `1.45` m | Ô tô 4 chỗ (cảnh đường phố, tắc đường) |
| `rental-scooter-031ee2.glb` | Phương tiện | `1.10` m | Xe máy / tay ga (cảnh đường phố VN, giao hàng) |
| `sound-recording-truck-e85459.glb` | Phương tiện | `2.40` m | Xe tải / xe chuyên dụng |
| `traffic-light-b217a2.glb` | Đường phố | `4.20` m | Đèn giao thông ngã tư (cảnh mất điện/tắc đường) |
| `sofa-9c0e7e.glb` | Nội thất nhà | `0.90` m | Ghế sofa phòng khách |
| `flat-screen-television-97b1f3.glb` | Nội thất nhà | `0.85` m | Tivi màn hình phẳng (kết hợp tắt/bật theo câu chuyện) |
| `floor-lamp-f0ba3f.glb` | Nội thất nhà | `1.65` m | Đèn cây phòng khách |
| `wall-lantern-abf2b1.glb` | Đèn & Ngoại thất | `0.45` m | Đèn tường ngoài trời / hiên nhà |
| `bookshelf-5e881a.glb` | Nội thất / Trường | `1.95` m | Tủ sách phòng khách / lớp học / văn phòng |
| `office-desk-021eb3.glb` | Văn phòng | `0.78` m | Bàn làm việc công sở |
| `office-chair-7c9874.glb` | Văn phòng | `0.95` m | Ghế xoay văn phòng |
| `computer-bench-run-lit-87d9cf.glb` | Văn phòng / Lab | `1.35` m | Bàn máy tính / trạm điều khiển |
| `wooden-crate-e46521.glb` | Hàng hóa / Cảng | `0.85` m | Thùng gỗ hàng hóa (hợp gắn `BrandMark3D` dạng `stencil`) |
| `barrel-8d63c4.glb` | Hàng hóa / Cảng | `0.95` m | Thùng phuy / thùng gỗ bến cảng |
| `oak-tree-50ee7c.glb` | Thiên nhiên | `4.80` m | Cây xanh ven đường / sân vườn |
| `potted-shrub-43bd21.glb` | Cây cảnh | `0.85` m | Chậu cây văn phòng / ban công / hiên nhà |
| `street-lamp-29f365.glb` | Đường phố | `4.20` m | Đèn đường phố đô thị |
| `city-bicycle-5b67d1.glb` | Phương tiện | `1.10` m | Xe đạp phố dựng vỉa hè |
| `metal-trash-can-f57043.glb` | Đường phố | `0.85` m | Thùng rác kim loại công cộng |
| `soda-vending-machine-4a5347.glb` | Cửa hàng | `1.95` m | Máy bán nước tự động / tủ nước |
| `park-bench-3059dc.glb` | Đường phố | `0.85` m | Ghế đá / ghế băng công viên vỉa hè |


---

## Thành phần 3D dùng chung mới bổ sung (`kits/vn_props.tsx` & `fx/SkyWeather3D.tsx`)

| Component | File nguồn | Vùng / Thời đại | Loại | Mô tả & Công dụng |
|---|---|---|---|---|
| `SkyWeather3D` | `code/src/engine/fx/SkyWeather3D.tsx` | Toàn cầu · Mọi thời đại | Bầu trời & Thời tiết | Mây 3D chuyển động, mặt trời, trăng + sao đêm, mưa rơi chéo (`rain`) và bão + tia chớp (`storm`). Bắt buộc cho mọi cảnh ngoài trời. |
| `CityBackdropVN` *(v2)* | `code/src/engine/kits/vn_props.tsx` | Việt Nam · Hiện đại / Quê | Hậu cảnh tầng 2 | Dãy hậu cảnh tầng 2 (`x = -28..+28`) thích ứng theo ngữ cảnh (`trung_tam` cao ốc + ăng-ten, `pho_co`/`khu_dan_cu` mái ngói + bồn nước, `ven_do_cho`, `village_hills` đồi núi). |
| `TubeHouseVN` *(v3)* | `code/src/engine/kits/vn_props.tsx` | Việt Nam · Đa ngữ cảnh | Kiến trúc phố | 5 phom kiến trúc (`modern_tube`, `old_tile` mái ngói đỏ, `collective` chuồng cọp + phơi đồ, `low_shop` 1 tầng mái tôn, `glass_office` kính hiện đại), 5 chất liệu mặt tiền (`makeFacadeTex`), biển vẫy dọc, cửa cuốn đóng/mở và bồn nước inox theo `seed`. |
| `StreetRowVN` | `code/src/engine/kits/vn_props.tsx` | Việt Nam · 5 ngữ cảnh | Trình sinh dãy phố | Tự sinh dãy phố đa dạng **đúng ngữ cảnh câu chuyện** (`pho_co`, `khu_dan_cu`, `trung_tam`, `ven_do_cho`, `cong_truong`), thụt thò mặt tiền `Z`, xen kẽ `AlleyGapVN` / `SchoolGateWallVN` và hỗ trợ `excludeXRange` chừa chỗ cho cửa tiệm chính. |
| `AlleyGapVN` & `SchoolGateWallVN` | `code/src/engine/kits/vn_architecture.tsx` | Việt Nam · Phố / Trường | Điểm ngắt phố | Con ngõ sâu (`NGÕ 42`, cổng sắt, đèn ngõ) và tường rào vàng + cổng trường học phá vỡ cảm giác dãy nhà xếp hộp liền tù tì. |
| `TreeVN` | `code/src/engine/kits/vn_architecture.tsx` | Việt Nam · Phố / Quê / Trường | Cây cối đa loài | 4 dáng cây đặc trưng theo ngữ cảnh & `seed`: `bang` (tán tầng ngang), `phuong` (tán dù + hoa đỏ), `tre` (lũy tre nhiều thân), `canopy` (tán lệch tâm). |
| `makeInteriorWallTex` | `code/src/engine/kits/vn_architecture.tsx` | Toàn cầu / VN · Nội thất | Vật liệu tường | 5 chất liệu tường nội thất Canvas2D: `classroom_green_dado` (chân tường xanh lớp học VN), `office_panel`, `old_yellow_plaster`, `vn_cream_paint`, `warm_brick_cafe`. |
| `BookshelfVN` | `code/src/engine/kits/vn_props.tsx` | Toàn cầu / VN · Hiện đại | Nội thất | Giá sách gỗ 4 tầng chuẩn tỷ lệ thật (~20 cuốn sách nhiều cỡ + lọ hoa + hộp đan), thay thế `bookshelf-5e881a.glb`. |
| `BeverageCoolerVN` | `code/src/engine/kits/vn_props.tsx` | Việt Nam · Hiện đại | Cửa hàng | Tủ mát cửa kính `NƯỚC GIẢI KHÁT` có cờ `powerOn` (tắt đèn tối kính khi mất điện), thay thế máy `SODA` tiếng Anh. |
| `LandscapeArtVN` | `code/src/engine/kits/vn_props.tsx` | Việt Nam · Hiện đại | Trang trí tường | Tranh phong cảnh núi non Hạ Long vẽ Canvas2D trong khung gỗ (có chế độ `night`). |
| `GroceryShelvesVN` *(v2)* | `code/src/engine/kits/vn_props.tsx` | Việt Nam · Hiện đại | Cửa hàng | Kệ tạp hóa 3 tầng đa dạng hình khối: chai nước có cổ & nắp đỏ, thùng mì có băng keo, lon sữa/snack trụ tròn. |
| `Newspaper3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Mọi thời đại | Kể chuyện điện ảnh | Chồng báo cổ trên bàn gỗ + tờ báo chính rơi xuống (có overshoot) + vòng bút sáp đỏ tự vẽ khoanh tiêu đề (chuyển thể từ Blender-MCP `G02`). |
| `CaseFileDesk3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Bí ẩn / Lịch sử | Kể chuyện điện ảnh | Bàn gỗ hồ sơ vụ án có kính lúp, bút máy, ảnh ghim chỉ đỏ; trang 1 trượt ngang ra khỏi bàn để lộ sơ đồ/kết luận trang 2 (chuyển thể từ `G03`). |
| `WarRoomTable3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Lịch sử / Chiến lược | Kể chuyện điện ảnh | Bàn bản đồ địa hình + khối quân gỗ gắn cờ trượt theo lộ trình (`StrategyUnit[]`) + que chỉ gỗ (chuyển thể từ `G02`). |
| `PhotoParallax3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Lịch sử / Ký ức | Kể chuyện điện ảnh | Khung ảnh tư liệu 3 lớp chiều sâu trượt parallax + hạt bụi vàng bay nhẹ ở 2 tầng độ sâu (chuyển thể từ `G02`). |
| `RetroTV3D` | `code/src/engine/kits/story_cards.tsx` | Việt Nam 1980s–90s · Hồi tưởng | Kể chuyện điện ảnh | TV CRT vỏ gỗ cổ điển có ăng-ten râu, núm xoay, sọc quét màn hình và nguồn sáng hắt lên bàn (chuyển thể từ `G02`). |
| `PhoneScreen3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Hiện đại / Internet | Kể chuyện điện ảnh | Điện thoại 3D hiển thị tin nhắn chat (`chat`), bài đăng viral (`social`) hoặc cảnh báo/chuyển khoản (`alert`), mở dần theo `progress` (`G06`). |
| `CrowdStat3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Tâm lý / Xã hội | Thống kê trực quan | Lưới nhân vật người que PVM 3D thu nhỏ sáng màu đúng tỷ lệ `highlightRatio` + bảng tiêu đề phần trăm (`G05`). |
| `CalloutLabel3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Khoa học / Lịch sử | Chú thích 3D | Điểm neo + đường chỉ 3D mảnh nối ra thẻ chú thích nổi theo chiều sâu (`G08`). |
| `DominoChain3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Sinh tồn / Tâm lý | Ẩn dụ dây chuyền | Hàng quân domino 3D đổ dây chuyền từng quân theo `progress` minh họa hiệu ứng cánh bướm / khủng hoảng lan rộng (`G09`). |
| `LineGraph3D` | `code/src/engine/kits/story_cards.tsx` | Toàn cầu / VN · Số liệu / Kinh tế | Biểu đồ 3D | Biểu đồ đường 3D tự vẽ tăng vọt / lao dốc qua mảng `points` kèm điểm sáng & nhãn kết quả (`G05`). |
| `AmbientLife3D` | `code/src/engine/fx/AmbientLife3D.tsx` | Toàn cầu · Ngoài trời / Nội thất | Không khí & Sự sống | Đàn chim bay lượn trên bầu trời, hạt bụi nắng trong nhà và sương chiều sâu `<fog>` theo preset thời tiết (`Celyxi study`). |
| `motion_helpers.ts` | `code/src/engine/core/motion_helpers.ts` | Toàn cầu · Engine lõi | Camera & Chuyển động | Đường cong chuyển động (`anticip`, `spring`, `back`, `smooth`), camera rung nhẹ + micro-creep (`cameraLivingOffset`, gắn tự động trong `Video.tsx`), `impactKick` và `idleLife` cho nhân vật. |

# Ký Ức Việt Nam Atlas (1954–1975)

**Cơ sở dữ liệu & Bản đồ tưởng niệm các Chiến dịch lịch sử, Liệt sĩ, Huân chương – Danh hiệu Nhà nước, Hệ thống Nghĩa trang Liệt sĩ Quốc gia và Giải mã Phiên hiệu Đơn vị (1954–1975).**

Dự án được xây dựng như một không gian lưu trữ – tưởng niệm trang nghiêm, kết hợp **cơ sở dữ liệu quan hệ SQLite (`db/ky_uc_viet_nam.sqlite`)** cùng **giao diện bản đồ tĩnh không phụ thuộc máy chủ** để triển khai trực tiếp trên **GitHub Pages** hoặc chạy cục bộ qua REST API Python (`server.py`).

---

## Hệ thống Thiết kế “Hành Trình Trở Về — 500 Ngày Đêm” & Cơ sở Dữ liệu Hiện tại

- **Ngôn ngữ thiết kế đồng hành Đề án “Hành trình trở về” & Chiến dịch “500 ngày đêm” (`QĐ 27/QĐ-BCĐQG`, `2026–2027 → 2045`)**:
  - Bảng màu chuẩn lưu trữ **Xanh Rêu Quân phục (`#233126`)**, **Vàng Đồng Di sản (`#B79727` / `#E3C565` dark / `#7B6210` light)**, **Đá Xám ấm (`#5B5C50`)** và **Giấy Dó (`#F2EEE4` / `#FCFAF5`)** đạt chuẩn tương phản WCAG AA (`≥ 5.04:1`), kết hợp kiểu chữ trưng bày **Cormorant Garamond** cùng `IBM Plex Sans`, `IBM Plex Serif`, `IBM Plex Mono`.
  - Tích hợp chuyên mục **Đề án Hành trình trở về** (`#hanh-trinh-tro-ve-hub`) với nhịp đếm Chiến dịch 500 ngày đêm tới mốc `27/07/2027`, số liệu thực địa (toàn quốc `25.672` mộ đã mở / `46,27%` không đủ điều kiện giám định ADN; Đà Nẵng `19.482` mộ / `53,69%` nhánh ADN vs `46,31%` ngoài ADN), sơ đồ tương tác **7 nhóm “Khoảng trống dấu vết”**, quy trình 6 chặng, 5 ý nghĩa nhân văn, 6 Hợp phần hợp lực, lộ trình `2026 → 2027 → 2045` và thanh **“Nối dấu vết · Hồ sơ Ký ức”** trong từng hồ sơ Liệt sĩ.
- **Bản đồ Địa hình & Thủy hệ Thực tế (`data/vietnam_realistic_geo.js` — `6.540` tọa độ địa lý chuẩn Natural Earth 1:10m)**:
  - Đường bờ biển đất liền độ phân giải cao (`1.393` đỉnh), `24` đa giác đảo ven bờ (Phú Quốc, Côn Đảo, Cát Bà, Cái Bầu, Cù Lao Chàm, Lý Sơn, Phú Quý…), `87` đường ranh giới tỉnh/đảo, phân tầng độ cao địa hình đồi núi (Hoàng Liên Sơn, Trường Sơn Bắc, Bạch Mã – Hải Vân, Ngọc Linh, Tây Nguyên), `53` nhánh sông thực tế và `7` tuyến hành lang chiến lược (*Đường Trường Sơn Tây – Đông*, *Đường Hồ Chí Minh trên biển*, *Quốc lộ 1A*, *Đường 9*, *Đường 14*, *Đường 19*).
  - Tích hợp **3 chế độ nền bản đồ** (*Vector 1:10m*, *Bản đồ Địa hình Nổi Thực tế Shaded Relief không nhãn ngoại lai*, *Leaflet CARTO No-Labels*), thước tỉ lệ động (`km`), la bàn địa lý và tọa độ kinh vĩ độ trực tiếp theo con trỏ chuột; thể hiện trọn vẹn chủ quyền **Quần đảo Hoàng Sa (TP. Đà Nẵng)** và **Quần đảo Trường Sa (tỉnh Khánh Hòa)**.
- **47 chiến dịch & trận đánh trọng điểm (1955–1975)** trải dài khắp 5 giai đoạn lịch sử, gồm **chuyên đề sâu Chiến trường Quảng Nam – Đà Nẵng (`73` Liệt sĩ)** (*Hang Đá Sập – Hà Nha Đại Lộc 1969 & Chiến dịch 500 ngày đêm 2026*, *Giếng Nhà Nhì – 7 Dũng sĩ Điện Ngọc & Gò Nổi*, *Núi Thành*, *Vành đai diệt Mỹ Hòa Vang – Đại Lộc*, *Địa đạo Kỳ Anh 32 km*, *Căn cứ K20 & 7 Dũng sĩ Thanh Khê*, *Khâm Đức – Ngok Tavak*, *Hiệp Đức – Cấm Dơi – Quế Sơn*, *Nông Sơn – Thượng Đức*, *Tiên Phước – Tam Kỳ*, *Giải phóng Đà Nẵng*) cùng các tọa độ tiêu biểu của hành trình **“Nối dấu vết – Kỷ vật trở về”** (*Điểm cao 995 Chư Tan Kra – Trung đoàn 209 Mũ sắt 1968*, *Hố chôn tập thể Sân bay Biên Hòa Tết Mậu Thân 1968*, *Đồi Xuân Sơn – Hoài Ân 1966*, *Truông Bồn 1968*, *Đê Sông Mã 1972*, *Cửa Việt 1973*, *Ba Gia 1965*, *Lộ Vòng Cung Cần Thơ*, *Đầm Dơi – Cái Nước – Chà Là – U Minh*).
- **261 hồ sơ Liệt sĩ & Tập thể Anh hùng (1954–1975)** (`233` hồ sơ cá nhân + `28` tập thể chiến đấu hy sinh tại trận; **100%** hồ sơ có thời điểm tham gia cách mạng/nhập ngũ, địa điểm hy sinh và thông tin tưởng niệm).
- **21 đại gia đình nhiều Liệt sĩ & Bà Mẹ Việt Nam Anh hùng** (`55` hồ sơ Liệt sĩ liên kết trong Atlas), bổ sung các gia đình tiêu biểu tại Điện Bàn – Đại Lộc (*Bà Mẹ VNAH Trần Thị Kiền*), Lam Thành – Nghệ An (*Bà Mẹ VNAH Nguyễn Thị Đương*), Long An – Đồng Nai (*Bà Mẹ VNAH Trần Thị Sang*).
- **1.271 liên kết mạng lưới Liệt sĩ (`martyr_links`)** kết nối theo 3 cấp: **cùng gia đình ruột thịt**, **cùng tiểu đội / kíp xe tăng / tàu Không số / hành trình kỷ vật trở về**, và **cùng phiên hiệu đơn vị** (`36` phiên hiệu).
- **270 bản ghi Huân chương, Huy chương & Danh hiệu Nhà nước đã dẫn nguồn chính thức** trên `193/261` hồ sơ thuộc **8 nhóm khen thưởng** (`Decision 3F`).
- **28 Nghĩa trang Liệt sĩ Quốc gia, Nghĩa trang tỉnh & Khu di tích tưởng niệm đặc biệt** (hơn `100.692` phần mộ quy tập, gồm *NTLS xã Hà Nha – Đại Đồng*, *Khu Tưởng niệm Chư Tan Kra – Sa Thầy*, *Bia Đồi Xuân Sơn – Tăng Bạt Hổ*).
- **Thư viện Đa phương tiện theo kiến trúc *Systema Intelligentiae* (`128` tư liệu)**:
  - **31 Bản đồ Chiến thuật & Địa hình (`maps_catalog`)**: `17` bản vẽ chiến thuật Vector SVG tiếng Việt (`assets/maps/01-*.svg` – `17-*.svg`) + `14` bản đồ tác chiến liên hợp JOG 1:250.000, bản đồ quân sự NARA & USMC 1965 và sơ đồ Địa đạo Vịnh Mốc.
  - **42 Phim Tài liệu & Phóng sự Lịch sử xác thực (`media_videos`)**: Kiểm chứng qua YouTube `oEmbed` từ các đài truyền hình và cơ quan báo chí chính thống (`VTV Đặc biệt`, `VTV24`, `VTV3`, `VTV4`, `VTV8`, `QPVN`, `VOVTV`, `Truyền hình Nhân Dân`, `QRT/DNRT`, `Đài PT-TH Thanh Hóa`, `Đài PT-TH Hà Tĩnh`).
  - **55 Ảnh tư liệu tuyển chọn trong `media_gallery`**, `48` hồ sơ Liệt sĩ có di ảnh / ảnh đài tưởng niệm – chiến trường riêng và **16 bức thư, nhật ký, thơ thời chiến nguyên văn** (*Nguyễn Thị Xuân Mai 25/01/1973*, *Cao Văn Tuất 1966*, *Hoàng Thượng Lân 1971*, *Trần Minh Tiến 1968*, *Vũ Đình Văn 1972*, *Lê Văn Huỳnh 1972*, *Đặng Thùy Trâm 1970*, *Nguyễn Văn Thạc 1972*…).

---

## Nguyên tắc Sử liệu & Xác minh

Hồ sơ chiến dịch, tiểu sử Liệt sĩ và số liệu nghĩa trang được tổng hợp từ các cơ quan lưu trữ, bảo tàng, cổng thông tin chính phủ và báo chí chính thống Việt Nam dưới đây. Mỗi hồ sơ ghi nguồn của nó; việc đối chiếu lại từng hồ sơ với bản gốc vẫn đang làm:
- Cổng Thông tin Điện tử Bộ Quốc phòng (`mod.gov.vn`) & Bảo tàng Lịch sử Quân sự Việt Nam (`btlsqsvn.mod.gov.vn`)
- Cục Di sản văn hóa – Bộ Văn hóa, Thể thao và Du lịch (`dsvh.gov.vn`)
- Cổng Chính sách Quân đội (`chinhsachquandoi.gov.vn`). Cổng `thongtinlietsi.gov.vn` không còn truy cập được (kiểm tra 12/11/2026); tra cứu chính thức hiện qua ứng dụng VNeID → Kết nối thân nhân liệt sĩ.
- Báo Quân đội nhân dân (`qdnd.vn`, `sknc.qdnd.vn`), Báo Nhân Dân (`nhandan.vn`), Thông tấn xã Việt Nam (`vnanet.vn`), Báo Chính phủ (`baochinhphu.vn`), Báo Sài Gòn Giải Phóng (`sggp.org.vn`), Khu di tích Địa đạo Củ Chi (`diadaocuchi.com.vn`), Ban Phục vụ Lễ tang Hà Nội (`banphucvuletanghanoi.vn`).
- Quần đảo **Hoàng Sa** (TP. Đà Nẵng) và **Trường Sa** (tỉnh Khánh Hòa) được thể hiện đầy đủ chủ quyền Việt Nam trên cả bản đồ Vector lẫn nền bản đồ tối giản không nhãn ngoại lai.

---

## Cấu trúc Thư mục

```text
VietnamWar/
├── index.html                                  # SPA v2 (5 mục chính: Trang chủ, Bản đồ, Hành trình, Liệt sĩ, Phiên hiệu + #/500-ngay-dem)
├── css/styles.css                              # Hệ thống thiết kế Giấy Dó Light-first + Dark mode, bản đồ khóa khung hình, 5-Act ramp
├── js/
│   ├── atlas_core.js                           # Lõi thuần UMD (URLSearchParams router, phân trang & sắp xếp toàn bộ, gom 5 chặng)
│   ├── home.js                                 # Trang chủ tưởng niệm (Tìm người thân, 5 chặng kháng chiến, 4 lối vào, dải dấu vết ADN)
│   ├── journey.js                              # Hành trình 47 chiến dịch (thanh 5 chặng, Mạch chuyện & Thư, Kho 128 tư liệu)
│   └── app.js                                  # Bản đồ Vector/Leaflet, danh bạ phân trang 25 dòng/trang, giải mã phiên hiệu, Đề án 500 ngày
├── tests/
│   └── router_and_state.test.mjs               # Kiểm thử tự động Node (node:test) cho router, 6 redirect cũ, phân trang & dữ liệu
├── assets/
│   ├── maps/                                   # 17 sơ đồ chiến thuật SVG + 14 bản đồ địa hình/hành chính lưu trữ gốc
│   ├── quangda/                                # Ảnh tư liệu chiến trường, địa đạo & địa danh Quảng Nam – Đà Nẵng
│   ├── martyrs/                                # Di ảnh Liệt sĩ, đài tưởng niệm & hiện vật bảo tàng
│   ├── gallery/                                # Kho ảnh tư liệu chiến trường & kỷ vật
│   └── cemeteries/                             # Ảnh Nghĩa trang Liệt sĩ & Công viên tưởng niệm
├── data/
│   ├── vietnam_realistic_geo.js                # Dữ liệu địa lý thực tế 1:10m (bờ biển, đảo, sông ngòi, địa hình, đường chiến lược)
│   ├── battles_and_martyrs.js                  # Gói dữ liệu tĩnh tự động sinh cho GitHub Pages
│   ├── ky_uc_viet_nam_liet_si_1954_1975.csv    # Bảng dữ liệu Liệt sĩ chuẩn UTF-8 BOM (mở trực tiếp bằng Excel)
│   └── ky_uc_viet_nam_database.json            # Bản xuất JSON toàn bộ cơ sở dữ liệu
├── db/
│   ├── schema.sql                              # Lược đồ SQLite quan hệ (14 bảng + chỉ mục toàn văn FTS5)
│   ├── base_16_battles.json                    # Dữ liệu nền 16 chiến dịch gốc
│   └── ky_uc_viet_nam.sqlite                   # Cơ sở dữ liệu SQLite biên dịch hoàn chỉnh
├── scripts/
│   ├── build_realistic_vietnam_geo.py          # Trình biên dịch dữ liệu địa lý Natural Earth 1:10m & thủy hệ Việt Nam
│   ├── generate_tactical_maps.py               # Trình sinh 14 sơ đồ chiến thuật SVG tiếng Việt
│   ├── seed_quang_nam_da_nang.py               # Chuyên đề sâu Quảng Nam – Đà Nẵng (Đặc khu Quảng Đà & Tỉnh Quảng Nam)
│   ├── seed_recursive_expansion.py             # Dữ liệu mở rộng đệ quy (9 chiến dịch, 78 Liệt sĩ mới, 6 gia đình & 143 hồ sơ bổ sung)
│   ├── seed_500_day_web_expansion.py           # Mở rộng Chiến dịch 500 ngày đêm (Hang Đá Sập, Chư Tan Kra, Biên Hòa, 33 Liệt sĩ & 5 thư/nhật ký)
│   ├── seed_media_maps_videos.py               # Danh mục bản đồ, phim tài liệu truyền hình & ảnh tư liệu nền
│   ├── seed_cemeteries_awards.py               # Dữ liệu Nghĩa trang Quốc gia, 8 nhóm Huân chương & phiên hiệu mở rộng
│   ├── seed_campaigns_north_central.py         # Dữ liệu chiến dịch & Liệt sĩ miền Bắc, Trường Sơn, Biển, Khu 5, Trị Thiên
│   ├── seed_campaigns_south_highlands.py       # Dữ liệu chiến dịch & Liệt sĩ Nam Bộ (Côn Đảo, Củ Chi, Tây Ninh, Tàu Ô, Rừng Sác)
│   ├── seed_families_meta.py                   # Dữ liệu gia đình nhiều Liệt sĩ & Liệt sĩ gia đình miền Bắc – Trung
│   ├── seed_families_south.py                  # Dữ liệu Liệt sĩ gia đình miền Nam & các tổ/tiểu đội/kíp chiến đấu
│   ├── seed_dossiers_enrichments.py            # Hồ sơ chi tiết Liệt sĩ, chuẩn hóa unit_code & huân chương dẫn nguồn
│   ├── audit_atlas_quality.py                  # Thước đo định lượng chất lượng Atlas (0–1000 điểm) & kiểm tra bất biến
│   ├── verify_v2_browser.sh                    # Kiểm thử trình duyệt không giao diện trên 1440px / 768px / 375px (Sáng & Tối)
│   └── build_database.py                       # Trình biên dịch SQLite + xuất JS/CSV/JSON & kiểm tra toàn vẹn
└── server.py                                   # Máy chủ Web + REST API đọc trực tiếp từ SQLite
```

---

## Hướng dẫn Chạy Cục bộ & Truy vấn SQLite API

### 1. Chạy máy chủ Web kèm SQLite REST API (Khuyên dùng)

```bash
python3 server.py 8090
```

Mở trình duyệt tại `http://localhost:8090`. Các đầu mối REST API sẵn sàng phục vụ:
- `GET /api/stats` — Thống kê tổng quan toàn bộ cơ sở dữ liệu
- `GET /api/battles?period=P3_1965_1968` — Danh sách chiến dịch theo giai đoạn
- `GET /api/martyrs?family_id=fam-me-nguyen-thi-thu-le-thi-tri&unit_code=F325&q=Quảng+Trị` — Truy vấn hồ sơ Liệt sĩ đa tiêu chí (gia đình, phiên hiệu, nghĩa trang, huân chương, từ khóa)
- `GET /api/families` — Danh sách 12 đại gia đình nhiều Liệt sĩ & Bà Mẹ VNAH kèm các hồ sơ thành viên
- `GET /api/martyr-links?martyr_id=ls-dinh-chau-quang-da-1968` — Mạng lưới liên kết đồng đội và thân nhân Liệt sĩ (`family`, `same_squad`, `same_unit`)
- `GET /api/maps?region=quang-nam-da-nang` — Danh mục 18 bản đồ chiến thuật Vector SVG & bản đồ địa hình lịch sử
- `GET /api/videos?region=quang-nam-da-nang` — Danh mục 26 phim tài liệu & phóng sự truyền hình chính thống
- `GET /api/gallery?region=quang-nam-da-nang` — Danh mục 36 ảnh tư liệu chiến trường, di ảnh & di tích
- `GET /api/cemeteries` — Danh sách 19 Nghĩa trang Liệt sĩ Quốc gia & Khu tưởng niệm kèm số lượng hồ sơ liên kết
- `GET /api/awards` — Danh mục 8 nhóm Huân chương, Huy chương & Danh hiệu kèm số người thụ hưởng
- `GET /api/export/martyrs.csv` — Xuất trực tiếp bảng CSV từ SQLite
- `GET /api/export/database.json` — Xuất trực tiếp toàn bộ JSON từ SQLite

### 2. Biên dịch lại Cơ sở Dữ liệu sau khi bổ sung tư liệu

```bash
python3 scripts/build_database.py
```

---

## Trang web công khai

Trang được xuất bản bằng GitHub Pages từ nhánh `main` (thư mục gốc):
**https://tuanucsb.github.io/ky-uc-viet-nam-atlas/**

Dữ liệu (`data/`, `db/`) đã được biên dịch sẵn và đưa vào kho, nên không cần bước build trên GitHub. Sau khi sửa tư liệu:

```bash
python3 scripts/build_database.py
git add -A && git commit -m "data: cập nhật tư liệu"
git push
```

GitHub Pages tự cập nhật sau khoảng một phút.

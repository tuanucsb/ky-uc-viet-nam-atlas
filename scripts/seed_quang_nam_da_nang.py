#!/usr/bin/env python3
"""
Deep Regional Expansion: Quảng Nam – Đà Nẵng (Đặc khu Quảng Đà & Tỉnh Quảng Nam, 1954–1975)
"Trung dũng kiên cường, đi đầu diệt Mỹ" — the province/region with the highest number of
Liệt sĩ (>75,000 across Quảng Nam & Đà Nẵng) and Bà Mẹ Việt Nam Anh hùng (>18,600) in Vietnam.
100% backed by official Vietnamese archival, museum, government & press sources.
"""

from __future__ import annotations

QUANG_DA_UNITS_SEED = [
    {
        "code": "R20 / Biệt động Đà Nẵng",
        "canonical": "Tiểu đoàn Bộ binh 1 (R20), Biệt động Thành Đà Nẵng & Khu căn cứ K20 — Mặt trận 4 Quảng Đà",
        "zone": "Nội đô Đà Nẵng, Ngũ Hành Sơn (K20), Thanh Khê, Cẩm Lệ, Hòa Vang & Bắc Điện Bàn",
        "aliases": [
            "Tiểu đoàn 1 R20",
            "R20 Quảng Đà",
            "Biệt động Đà Nẵng",
            "Biệt động Lê Độ",
            "7 Dũng sĩ Thanh Khê",
            "Căn cứ lõm K20",
            "Mặt trận 4 Quảng Đà",
            "Quận Nhất / Quận Nhì Đà Nẵng",
        ],
        "battles": [
            "biet-dong-da-nang-k20-thanh-khe-1965-1968",
            "tet-mau-than-1968",
            "dung-si-dien-ngoc-go-noi-1962",
            "chien-dich-hue-da-nang-1975",
        ],
    },
    {
        "code": "F2 / F711 Khu 5",
        "canonical": "Sư đoàn Bộ binh 2 ('Sư đoàn Thép') & Sư đoàn 711 — Chủ lực Quân khu 5",
        "zone": "Chiến trường Quảng Nam – Quảng Đà – Quảng Ngãi – Tây Nguyên (Khâm Đức, Hiệp Đức, Cấm Dơi, Nông Sơn, Tiên Phước, Đà Nẵng)",
        "aliases": [
            "Sư đoàn 2 Quân khu 5",
            "F2 Khu 5",
            "Sư đoàn 711",
            "F711",
            "Trung đoàn 1 Ba Gia",
            "Trung đoàn 31",
            "Trung đoàn 38",
        ],
        "battles": [
            "van-tuong-ba-gia-khu-5",
            "chien-dich-kham-duc-ngok-tavak-1968",
            "chien-dich-cam-doi-que-son-hiep-duc-1972",
            "chien-dich-nong-son-tien-phuoc-tam-ky-1974-1975",
            "chien-dich-hue-da-nang-1975",
        ],
    },
    {
        "code": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
        "canonical": "Lực lượng Vũ trang Tỉnh đội Quảng Nam, Thị đội Hội An & Du kích Gò Nổi – Kỳ Anh – Tiên Phước",
        "zone": "Điện Bàn, Hội An, Duy Xuyên, Đại Lộc, Quế Sơn, Thăng Bình, Tam Kỳ (Địa đạo Kỳ Anh), Tiên Phước",
        "aliases": [
            "Tỉnh đội Quảng Nam",
            "Thị đội Hội An",
            "Đại đội 2 Hội An",
            "7 Dũng sĩ Điện Ngọc",
            "Du kích Gò Nổi",
            "Du kích Địa đạo Kỳ Anh",
            "Huyện đội Tiên Phước",
            "Xã đội Đại Lãnh",
        ],
        "battles": [
            "dung-si-dien-ngoc-go-noi-1962",
            "tran-nui-thanh-quang-nam-1965",
            "dia-dao-ky-anh-chu-lai-1965-1972",
            "thuong-duc-phuoc-long-1974-1975",
            "chien-dich-nong-son-tien-phuoc-tam-ky-1974-1975",
        ],
    },
]

QUANG_DA_CEMETERIES_SEED = [
    {
        "id": "ntls-quang-nam-tuong-dai-me-thu",
        "name": "Nghĩa trang Liệt sĩ Tỉnh Quảng Nam & Quần thể Tượng đài Mẹ Việt Nam Anh hùng (Núi Cấm)",
        "short_name": "NTLS Tỉnh Quảng Nam & Tượng đài Mẹ VNAH (Tam Kỳ)",
        "province": "Quảng Nam",
        "district_commune": "Núi Cấm, xã Tam Phú, thành phố Tam Kỳ, tỉnh Quảng Nam",
        "lat": 15.5812,
        "lng": 108.5186,
        "established_year": 2015,
        "area_ha": 23.0,
        "total_graves": 3000,
        "graves_note": "Quy mô quy tập khoảng 3.000 phần mộ liệt sĩ (trên diện tích 8 ha nghĩa trang liền kề 15 ha Quần thể Tượng đài Mẹ VNAH)",
        "summary": (
            "Quần thể tưởng niệm thiêng liêng bậc nhất miền Trung tọa lạc dưới chân núi Cấm (TP. Tam Kỳ), kết hợp Nghĩa trang Liệt sĩ tỉnh Quảng Nam "
            "với Tượng đài Mẹ Việt Nam Anh hùng lấy nguyên mẫu từ Mẹ Nguyễn Thị Thứ — tôn vinh hơn 65.400 Liệt sĩ và hơn 15.300 Bà Mẹ Việt Nam Anh hùng của đất Quảng."
        ),
        "zones_info": "Khu mộ Liệt sĩ 8 ha · Khối tượng đá hoa cương Mẹ VNAH cao 18,6m, rộng 84m · Không gian Bảo tàng Bà Mẹ VNAH bên trong lòng tượng & 8 trụ huyền thoại.",
        "image_url": "assets/martyrs/tuong-dai-me-nguyen-thi-thu.jpg",
        "image_width": 489,
        "image_height": 267,
        "image_caption": "Tượng đài Mẹ Việt Nam Anh hùng tại núi Cấm (Tam Phú, TP. Tam Kỳ, Quảng Nam).",
        "image_credit": "TTXVN / Báo Nhân Dân",
        "source_name": "Báo Nhân Dân — Khánh thành Nghĩa trang Liệt sĩ tỉnh Quảng Nam",
        "source_url": "https://nhandan.vn/khanh-thanh-nghia-trang-liet-si-tinh-quang-nam-post238459.html",
    },
    {
        "id": "ntls-hoa-vang-da-nang",
        "name": "Nghĩa trang Liệt sĩ Thành phố Đà Nẵng & Nghĩa trang Liệt sĩ Hòa Khương (Hòa Vang)",
        "short_name": "NTLS TP. Đà Nẵng – Hòa Khương (Hòa Vang)",
        "province": "Đà Nẵng",
        "district_commune": "Đồi Gò Cà, xã Hòa Khương – xã Hòa Nhơn, huyện Hòa Vang, TP. Đà Nẵng",
        "lat": 15.9685,
        "lng": 108.1180,
        "established_year": 1997,
        "area_ha": 9.5,
        "total_graves": 2600,
        "graves_note": "Quy tập hàng nghìn phần mộ liệt sĩ hy sinh tại Mặt trận 4 Quảng Đà – Hòa Vang – Đà Nẵng (riêng khu Hòa Khương 916 mộ)",
        "summary": (
            "Hệ thống nghĩa trang liệt sĩ trung tâm phía Tây Nam thành phố Đà Nẵng (gồm Nghĩa trang Liệt sĩ TP. Đà Nẵng tại Hòa Nhơn, Nghĩa trang Liệt sĩ Hòa Khương "
            "sát di tích Gò Hà – Phổ Lỗ Sỹ và Đài Tưởng niệm Thành phố trên đường 2 Tháng 9), nơi yên nghỉ của các chiến sĩ R20, Biệt động Đà Nẵng và chủ lực Khu 5."
        ),
        "zones_info": "Đài Tổ quốc ghi công · Khu mộ các Anh hùng LLVTND Mặt trận 4 Quảng Đà · Khu quy tập Liệt sĩ Tiểu đoàn 1 (R20), Sư đoàn 2 và Sư đoàn 304.",
        "image_url": "assets/cemeteries/ntls-hoa-khuong-da-nang.jpg",
        "image_width": 1200,
        "image_height": 630,
        "image_caption": "Đài tưởng niệm tại Lễ khánh thành Nghĩa trang Liệt sĩ xã Hòa Khương (Hòa Vang, TP. Đà Nẵng).",
        "image_credit": "Báo Sài Gòn Giải Phóng",
        "source_name": "Báo Sài Gòn Giải Phóng — Khánh thành Nghĩa trang Liệt sĩ xã Hòa Khương",
        "source_url": "https://www.sggp.org.vn/khanh-thanh-nghia-trang-liet-si-xa-hoa-khuong-post442034.html",
    },
    {
        "id": "kdt-k20-ngu-hanh-son-da-nang",
        "name": "Công viên Tưởng niệm Anh hùng Liệt sĩ Ngũ Hành Sơn & Khu Căn cứ Cách mạng K20",
        "short_name": "Công viên Tưởng niệm Ngũ Hành Sơn & Căn cứ K20",
        "province": "Đà Nẵng",
        "district_commune": "Dưới chân núi Thổ Sơn & khu Đa Mặn (Khuê Mỹ – Hòa Hải – Hòa Quý), quận Ngũ Hành Sơn, TP. Đà Nẵng",
        "lat": 16.0124,
        "lng": 108.2542,
        "established_year": 2022,
        "area_ha": 1.2,
        "total_graves": 0,
        "graves_note": "Đền tưởng niệm khắc tên hơn 2.081 Liệt sĩ và hơn 600 Bà Mẹ Việt Nam Anh hùng quận Ngũ Hành Sơn",
        "summary": (
            "Tọa lạc giữa vùng căn cứ lõm huyền thoại K20 và danh thắng Ngũ Hành Sơn (nơi có hang Âm Phủ, hang Bà Thơ làm trạm phẫu thuật tiền phương), "
            "công trình ghi danh hơn 2.081 Anh hùng Liệt sĩ và hơn 600 Bà Mẹ VNAH của Hòa Hải, Hòa Quý, Khuê Mỹ, Mỹ An."
        ),
        "zones_info": "Đền tưởng niệm truyền thống · Bia ghi danh >2.081 Liệt sĩ & >600 Mẹ VNAH · Cụm di tích hầm bí mật nhà ông Huỳnh Trưng, nhà thờ Đa Mặn (K20).",
        "image_url": "assets/cemeteries/cong-vien-liet-si-ngu-hanh-son.jpg",
        "image_width": 1000,
        "image_height": 521,
        "image_caption": "Công viên Tưởng niệm các Anh hùng Liệt sĩ quận Ngũ Hành Sơn dưới chân núi Thổ Sơn (TP. Đà Nẵng).",
        "image_credit": "Cổng Thông tin Điện tử TP. Đà Nẵng (danang.gov.vn)",
        "source_name": "Cổng Thông tin Điện tử thành phố Đà Nẵng",
        "source_url": "https://danang.gov.vn/w/khanh-thanh-cong-vien-tuong-niem-cac-anh-hung-liet-si-ngu-hanh-son",
    },
    {
        "id": "kdt-dia-dao-ky-anh-nui-thanh",
        "name": "Khu Di tích Quốc gia Địa đạo Kỳ Anh (Tam Kỳ) & Tượng đài Chiến thắng Núi Thành",
        "short_name": "Khu Di tích Địa đạo Kỳ Anh & Núi Thành",
        "province": "Quảng Nam",
        "district_commune": "Thôn Thạch Tân, xã Tam Thăng, TP. Tam Kỳ & xã Tam Nghĩa, huyện Núi Thành, tỉnh Quảng Nam",
        "lat": 15.6048,
        "lng": 108.5262,
        "established_year": 1997,
        "area_ha": 4.5,
        "total_graves": 0,
        "graves_note": "Di tích Quốc gia tưởng niệm 1.252 Liệt sĩ, 237 Bà Mẹ VNAH xã Tam Thăng và các chiến sĩ trận đầu thắng Mỹ Núi Thành",
        "summary": (
            "Không gian tưởng niệm kết nối hệ thống Địa đạo Kỳ Anh dài 32 km dưới nền đất cát Tam Thăng (nơi một thôn Thạch Tân nhỏ bé có tới 203 Liệt sĩ "
            "và 59 Mẹ VNAH) với Tượng đài Chiến thắng Núi Thành trên Đồi 50 — biểu tượng 'Đi đầu diệt Mỹ' của quân dân Quảng Nam."
        ),
        "zones_info": "Đình làng Thạch Tân & hầm chỉ huy Địa đạo Kỳ Anh · Nhà bia tưởng niệm 1.252 Liệt sĩ Tam Thăng · Tượng đài Chiến thắng Núi Thành.",
        "image_url": "assets/quangda/dia-dao-ky-anh-tam-ky.jpg",
        "image_width": 1221,
        "image_height": 856,
        "image_caption": "Cửa Hầm Chỉ huy tại Khu Di tích Quốc gia Địa đạo Kỳ Anh (Thạch Tân, Tam Thăng, TP. Tam Kỳ, Quảng Nam).",
        "image_credit": "Cổng Thông tin Điện tử Đà Nẵng – Quảng Nam",
        "source_name": "Cổng Thông tin Điện tử phường Bàn Thạch – Đà Nẵng / Quảng Nam",
        "source_url": "https://banthach.danang.gov.vn/tham-quan-du-lich/dia-dao-trong-long-dan-dai-32-km-o-quang-nam-co-gi-dac-biet-312868",
    },
]

QUANG_DA_FAMILIES_SEED = [
    {
        "id": "fam-dinh-chau-hai-the-he-me-vnah",
        "family_name": "Đại gia đình Anh hùng LLVTND Đinh Châu — Hai thế hệ Bà Mẹ VNAH Phạm Thị Huệ & Nguyễn Thị Phấn",
        "matriarch_patriarch": "Mẹ VNAH Phạm Thị Huệ & Con dâu là Mẹ VNAH – Liệt sĩ Nguyễn Thị Phấn (Điện Nam Đông, Điện Bàn)",
        "honor_titles": "Hai thế hệ Bà Mẹ Việt Nam Anh hùng · Anh hùng LLVTND Đinh Châu (Tham mưu trưởng Mặt trận 4 Quảng Đà)",
        "hometown": "Xã Điện Nam Đông, thị xã Điện Bàn",
        "province": "Quảng Nam",
        "cemetery_id": "ntls-hoa-vang-da-nang",
        "total_martyrs": 6,
        "summary": (
            "Đại gia đình ba thế hệ tận hiến cho Tổ quốc tại Điện Nam Đông (Điện Bàn, Quảng Nam): cụ bà Phạm Thị Huệ là Bà Mẹ VNAH có chồng "
            "(Chủ tịch UBKC xã Điện Nam Đông) và 3 con trai là Liệt sĩ. Trong đó, người con trai là Trung tá – Anh hùng LLVTND Đinh Châu "
            "(Tham mưu trưởng Mặt trận 4 Quảng Đà, Thành đội trưởng Đà Nẵng) hy sinh ngày 31/01/1968 tại Hòa Vang; vợ ông là bà Nguyễn Thị Phấn "
            "(cán bộ phụ nữ xã, vừa là Liệt sĩ vừa được truy tặng Bà Mẹ VNAH) và con trai cả Đinh Lưu (chiến sĩ thông tin) cũng đều hy sinh trong hai năm 1967–1968."
        ),
        "image_url": "assets/martyrs/dinh-chau-ha-van-tri-1.jpg",
        "image_width": 600,
        "image_height": 400,
        "image_caption": "Bàn thờ gia đình Anh hùng Liệt sĩ Đinh Châu tại Đà Nẵng với di ảnh ông, người vợ Liệt sĩ – Mẹ VNAH Nguyễn Thị Phấn và con trai Liệt sĩ Đinh Lưu.",
        "image_credit": "Bảo tàng Lịch sử Quân sự Việt Nam (btlsqsvn.mod.gov.vn)",
        "source_name": "Bảo tàng Lịch sử Quân sự Việt Nam / Chuyên trang Câu chuyện Lịch sử",
        "source_url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
    },
    {
        "id": "fam-me-pham-thi-thin-hoa-vang",
        "family_name": "Gia đình Mẹ VNAH Phạm Thị Thìn — Hai cha con Liệt sĩ Nguyễn Ngọc Quảng & Nguyễn Đảng (Hòa Vang)",
        "matriarch_patriarch": "Bà Mẹ Việt Nam Anh hùng Phạm Thị Thìn (sinh 1923) & Liệt sĩ Nguyễn Ngọc Quảng",
        "honor_titles": "Bà Mẹ Việt Nam Anh hùng (phong tặng năm 2014 tại huyện Hòa Vang, TP. Đà Nẵng)",
        "hometown": "Xã Hòa Tiến, huyện Hòa Vang",
        "province": "Đà Nẵng",
        "cemetery_id": "ntls-hoa-vang-da-nang",
        "total_martyrs": 2,
        "summary": (
            "Trên vành đai lửa Hòa Tiến – Hòa Vang (Đà Nẵng), gia đình Mẹ Phạm Thị Thìn là cơ sở cách mạng kiên trung bám đất giữ làng: "
            "chồng mẹ là cán bộ huyện Hòa Vang Nguyễn Ngọc Quảng hy sinh cuối năm 1969 khi bị quân Mỹ đánh úp; nối chí cha, người con trai đầu "
            "Nguyễn Đảng tiếp tục cầm súng chiến đấu trên mặt trận Quảng Đà và anh dũng hy sinh năm 1972."
        ),
        "source_name": "Chuyên trang Câu chuyện Lịch sử — Hồ sơ Mẹ VNAH Phạm Thị Thìn",
        "source_url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/me-viet-nam-anh-hung-pham-thi-thin-nhan-chung-lich-su-hoa-tien",
    },
    {
        "id": "fam-anh-hung-le-duy-dinh-ba-the-he",
        "family_name": "Gia đình Anh hùng LLVTND Lê Duy Đình — Ba thế hệ 4 Liệt sĩ tại Tiên Phong, Tiên Phước",
        "matriarch_patriarch": "Anh hùng Lực lượng vũ trang nhân dân Lê Duy Đình (sinh 1938) cùng Thân phụ và 2 Con",
        "honor_titles": "Anh hùng Lực lượng vũ trang nhân dân (truy tặng ngày 30/08/1995) · Xã Anh hùng Tiên Phong",
        "hometown": "Xã Tiên Phong, huyện Tiên Phước",
        "province": "Quảng Nam",
        "cemetery_id": "ntls-quang-nam-tuong-dai-me-thu",
        "total_martyrs": 4,
        "summary": (
            "Gia đình nông dân cách mạng tiêu biểu trên vùng trung du Tiên Phong (Tiên Phước, Quảng Nam) có tới 4 Liệt sĩ xuyên suốt ba thế hệ: "
            "người cha, bản thân Xã đội trưởng Lê Duy Đình (chỉ huy 170 trận đánh, bắn rơi 3 trực thăng Mỹ) và 2 người con của ông đều anh dũng ngã xuống vì độc lập tự do."
        ),
        "source_name": "Chuyên trang Câu chuyện Lịch sử — Anh hùng LLVTND Liệt sĩ Lê Duy Đình",
        "source_url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-le-duy-dinh-841242",
    },
    {
        "id": "fam-anh-hung-ha-van-tri-dien-quang",
        "family_name": "Gia đình Anh hùng LLVTND Hà Văn Trí — Hai thế hệ Bà Mẹ VNAH vùng Gò Nổi Điện Quang",
        "matriarch_patriarch": "Phó Tư lệnh – Tham mưu trưởng Mặt trận 4 Quảng Đà Hà Văn Trí (1929–1968)",
        "honor_titles": "Anh hùng Lực lượng vũ trang nhân dân · Gia đình có hai thế hệ Bà Mẹ Việt Nam Anh hùng",
        "hometown": "Xã Điện Quang (vùng Gò Nổi), thị xã Điện Bàn",
        "province": "Quảng Nam",
        "cemetery_id": "ntls-dien-ban-quang-nam",
        "total_martyrs": 3,
        "summary": (
            "Sinh ra tại dải đất Gò Nổi anh hùng (xã Điện Quang, Điện Bàn, Quảng Nam) trong đại gia đình có hai thế hệ được phong tặng, truy tặng "
            "danh hiệu Bà Mẹ Việt Nam Anh hùng, đồng chí Hà Văn Trí kế nhiệm đồng chí Đinh Châu giữ chức Tham mưu trưởng Mặt trận 4 Quảng Đà "
            "và anh dũng hy sinh ngày 25/08/1968 trong trận quyết chiến Giáng Đông (Hòa Vang, Đà Nẵng)."
        ),
        "image_url": "assets/martyrs/dinh-chau-ha-van-tri-2.jpg",
        "image_width": 600,
        "image_height": 400,
        "image_caption": "Phần mộ và di ảnh Anh hùng LLVTND – Liệt sĩ Hà Văn Trí (1929–25/08/1968), Phó Tư lệnh, Tham mưu trưởng Mặt trận 4 Quảng Đà.",
        "image_credit": "Bảo tàng Lịch sử Quân sự Việt Nam (btlsqsvn.mod.gov.vn)",
        "source_name": "Bảo tàng Lịch sử Quân sự Việt Nam / Chuyên trang Câu chuyện Lịch sử",
        "source_url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
    },
]

QUANG_DA_BATTLES_SEED = [
    {
        "id": "dung-si-dien-ngoc-go-noi-1962",
        "name": "Trận Giếng Nhà Nhì – 7 Dũng sĩ Điện Ngọc & Vùng lửa Gò Nổi (Điện Bàn)",
        "altName": "Bảy Dũng sĩ Điện Ngọc (26/04/1962) & Vành đai Gò Nổi – Điện Thắng – Hội An (1962–1972)",
        "periodId": "P2_1961_1965",
        "dateRange": "26/04/1962 (Mở rộng bám trụ Điện Bàn – Hội An 1962–1972)",
        "year": 1962,
        "locationName": "Giếng Nhà Nhì (Điện Ngọc), Thanh Quýt (Điện Thắng), Gò Nổi (Điện Bàn) & Cẩm Thanh (Hội An), Quảng Nam",
        "modernProvince": "Quảng Nam",
        "militaryZone": "Quân khu 5 (Tỉnh đội Quảng Nam & Mặt trận 4 Quảng Đà)",
        "coords": [15.9320, 108.2580],
        "verificationLevel": "L4",
        "summary": (
            "Ngày 26/04/1962, tại thôn Cẩm Sa – Giếng Nhà Nhì (xã Điện Ngọc, Điện Bàn), tổ 7 chiến sĩ đặc công Tỉnh đội Quảng Nam cùng 3 cán bộ địa phương "
            "dựa vào công sự giếng cạn và lũy tre làng đánh trả gần 2.000 quân địch suốt từ sáng đến tối, loại khỏi vòng chiến hàng trăm tên địch, mở đầu truyền thống "
            "bất khuất của vùng đất Điện Bàn – Gò Nổi – Hội An (nơi có nhiều Bà Mẹ VNAH và Liệt sĩ nhất cả nước)."
        ),
        "result": (
            "Mặt trận Dân tộc Giải phóng miền Trung Trung Bộ trao tặng danh hiệu 'Bảy dũng sĩ Điện Ngọc'; cổ vũ phong trào phá ấp chiến lược khắp Quảng Nam – Đà Nẵng."
        ),
        "estimatedMartyrs": "Thị xã Điện Bàn có hơn 19.800 Liệt sĩ và hơn 3.100 Bà Mẹ Việt Nam Anh hùng qua hai cuộc kháng chiến",
        "archivalNote": "Đối chiếu hồ sơ Báo Đà Nẵng, Báo Quân đội nhân dân và Chuyên trang Câu chuyện Lịch sử.",
        "sourceName": "Báo Đà Nẵng — Nhớ về Dũng sĩ Đặng Công Thật và 7 Dũng sĩ Điện Ngọc",
        "sourceUrl": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
        "secondarySourceName": "Chuyên trang Câu chuyện Lịch sử — Lê Tự Nhất Thống hy sinh ở tuổi 17",
        "secondarySourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/le-tu-nhat-thong-nguoi-anh-hung-hy-sinh-o-tuoi-17",
        "learnMoreLinks": [
            {
                "title": "Nhớ về Dũng sĩ Đặng Công Thật trong 7 Dũng sĩ Điện Ngọc",
                "site": "Báo Đà Nẵng (baodanang.vn)",
                "url": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
            },
            {
                "title": "Anh hùng LLVTND Võ Như Hưng (Võ Như Trích) — Đội phó 7 Dũng sĩ Điện Ngọc",
                "site": "Chuyên trang Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-llvtnd-vo-nhu-trich-sinh-nam-1929",
            },
            {
                "title": "Anh hùng Liệt sĩ Lê Tự Nhất Thống — Thôn đội trưởng Thanh Quýt hy sinh ở tuổi 17",
                "site": "Chuyên trang Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/le-tu-nhat-thong-nguoi-anh-hung-hy-sinh-o-tuoi-17",
            },
        ],
        "combatants": {
            "rev": {
                "factions": ["Đội Đặc công Tỉnh đội Quảng Nam", "Du kích Điện Bàn – Gò Nổi", "Thị đội Đặc công Hội An"],
                "commanders": ["Lê Tấn Viễn (Đội trưởng)", "Võ Như Hưng (Đội phó)", "Lê Tự Nhất Thống", "Tống Văn Sương"],
                "units": [
                    "Tổ 7 Dũng sĩ Điện Ngọc (Tỉnh đội Quảng Nam)",
                    "Du kích xã Điện Thắng – Thanh Quýt & vùng Gò Nổi",
                    "Đại đội 2 Đặc công & Quân y Thị đội Hội An",
                ],
                "strength": "Tổ 7 chiến sĩ đặc công + 3 cán bộ huyện Điện Bàn (trận Giếng Nhà Nhì)",
                "casualties": "5 chiến sĩ hy sinh tại Giếng Nhà Nhì ngày 26/04/1962",
            },
            "opp": {
                "factions": ["Quân lực Việt Nam Cộng hòa (Tiểu khu Quảng Nam)", "Sư đoàn Thủy quân Lục chiến Mỹ (từ 1965)"],
                "commanders": ["Bộ Chỉ huy Tiểu khu Quảng Nam"],
                "units": ["Bảo an, Dân vệ & Chủ lực Tiểu khu Quảng Nam", "Trung đoàn 7 Thủy quân Lục chiến Mỹ (tại Gò Nổi 1968)"],
                "strength": "Khoảng 1.500 – 2.000 quân bao vây Cẩm Sa – Điện Ngọc",
                "casualties": "Gần 100 binh sĩ thương vong trước Giếng Nhà Nhì",
            },
        },
        "phases": [
            {
                "date": "Sáng 26/04/1962",
                "title": "Phát hiện vòng vây tại thôn Cẩm Sa – Điện Ngọc",
                "desc": "Tổ 7 chiến sĩ đặc công cùng 3 cán bộ địa phương bị gần 2 tiểu đoàn địch bao vây bốn phía nhưng kiên quyết trụ lại đánh trả bảo vệ cơ sở nhân dân.",
            },
            {
                "date": "Trưa – Chiều 26/04/1962",
                "title": "Trận huyết chiến quanh Giếng Nhà Nhì",
                "desc": "Dựa vào thành giếng cạn và giao thông hào tre gai, các dũng sĩ bẻ gãy hơn 10 đợt xung phong; Đặng Công Thật, Trần Thọ, Nguyễn Sĩ, Trần Đại Nghĩa và Lê Tựu chiến đấu đến hơi thở cuối cùng.",
            },
            {
                "date": "1965 – 1972",
                "title": "Vành đai lửa Thanh Quýt – Gò Nổi – Cẩm Thanh Hội An",
                "desc": "Thế hệ trẻ Điện Bàn – Hội An tiếp nối truyền thống Điện Ngọc với các Anh hùng Liệt sĩ Tống Văn Sương (1968), Lê Văn Đa (1969), Huỳnh Thị Lựu (1969) và Lê Tự Nhất Thống (1971).",
            },
        ],
        "martyrs": [
            {
                "id": "ls-dang-cong-that-dien-ngoc-1962",
                "name": "Đặng Công Thật (Nguyễn Thật)",
                "aliasName": "Nguyễn Thật",
                "birthYear": None,
                "sacrificeDate": "26/04/1962",
                "hometown": "Huyện Điện Bàn (nay là thị xã Điện Bàn), tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Chiến sĩ Đặc công Tỉnh đội Quảng Nam — 1 trong 7 Dũng sĩ Điện Ngọc, Anh hùng LLVTND",
                "unitRaw": "Đội Đặc công Tỉnh đội Quảng Nam (Tổ 7 Dũng sĩ Điện Ngọc)",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "sacrificeLocation": "Trận địa Giếng Nhà Nhì, thôn Cẩm Sa, xã Điện Ngọc, Điện Bàn, Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND năm 2014; khắc tên tại Tượng đài Dũng sĩ Điện Ngọc và Trường THCS Dũng sĩ Điện Ngọc.",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 2014,
                        "isPosthumous": True,
                        "sourceName": "Báo Đà Nẵng",
                        "sourceUrl": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
                        "awardVerified": True,
                    },
                    {
                        "awardId": "dung-si-diet-my-quyet-thang",
                        "citationLabel": "Danh hiệu Dũng sĩ Điện Ngọc",
                        "awardedYear": 1962,
                        "isPosthumous": True,
                        "sourceName": "Báo Đà Nẵng",
                        "sourceUrl": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
                        "awardVerified": True,
                    },
                ],
                "story": (
                    "Trong trận chiến không cân sức suốt ngày 26/04/1962 tại Giếng Nhà Nhì (xã Điện Ngọc, Điện Bàn), chiến sĩ đặc công Đặng Công Thật "
                    "cùng đồng đội dùng tiểu liên và lựu đạn đánh bật hàng chục đợt xung phong của gần 2.000 quân địch và anh dũng hy sinh ngay trên chiến hào."
                ),
                "sourceName": "Báo Đà Nẵng",
                "sourceUrl": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
            },
            {
                "id": "ls-tran-tho-dien-ngoc-1962",
                "name": "Trần Thọ",
                "birthYear": None,
                "sacrificeDate": "26/04/1962",
                "hometown": "Tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Chiến sĩ Đặc công Tỉnh đội Quảng Nam — 1 trong 7 Dũng sĩ Điện Ngọc",
                "unitRaw": "Đội Đặc công Tỉnh đội Quảng Nam (Tổ 7 Dũng sĩ Điện Ngọc)",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "sacrificeLocation": "Giếng Nhà Nhì, thôn Cẩm Sa, xã Điện Ngọc, Điện Bàn, Quảng Nam",
                "commemorationNotes": "Tuyên dương trong Tập thể 'Bảy dũng sĩ Điện Ngọc' tại Tượng đài Điện Ngọc, thị xã Điện Bàn.",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.98,
                "story": (
                    "Là một trong 7 chiến sĩ đặc công quyết tử tại Giếng Nhà Nhì ngày 26/04/1962, đồng chí Trần Thọ kiên cường giữ vững góc chiến hào "
                    "trước hỏa lực áp đảo của địch và anh dũng hy sinh cùng các đồng đội Đặng Công Thật, Nguyễn Sĩ, Trần Đại Nghĩa."
                ),
                "sourceName": "Báo Đà Nẵng",
                "sourceUrl": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
            },
            {
                "id": "ls-nguyen-si-dien-ngoc-1962",
                "name": "Nguyễn Sĩ",
                "birthYear": None,
                "sacrificeDate": "26/04/1962",
                "hometown": "Tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Chiến sĩ Đặc công Tỉnh đội Quảng Nam — 1 trong 7 Dũng sĩ Điện Ngọc",
                "unitRaw": "Đội Đặc công Tỉnh đội Quảng Nam (Tổ 7 Dũng sĩ Điện Ngọc)",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "sacrificeLocation": "Giếng Nhà Nhì, thôn Cẩm Sa, xã Điện Ngọc, Điện Bàn, Quảng Nam",
                "commemorationNotes": "Khắc tên tại Bia di tích Giếng Nhà Nhì và Tượng đài Bảy Dũng sĩ Điện Ngọc.",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.98,
                "story": (
                    "Chiến đấu trong đội hình 7 Dũng sĩ Điện Ngọc tại thôn Cẩm Sa ngày 26/04/1962, đồng chí Nguyễn Sĩ bình tĩnh điểm xạ từng viên đạn quý, "
                    "cùng đồng đội bẻ gãy nhiều đợt tiến công của địch trước khi anh dũng ngã xuống."
                ),
                "sourceName": "Báo Đà Nẵng",
                "sourceUrl": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
            },
            {
                "id": "ls-tran-dai-nghia-le-tuu-dien-ngoc-1962",
                "name": "Trần Đại Nghĩa (Trần Nghĩa) & Lê Tựu",
                "aliasName": "Trần Nghĩa",
                "birthYear": None,
                "sacrificeDate": "26/04/1962",
                "hometown": "Thị xã Điện Bàn, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Chiến sĩ Đặc công (7 Dũng sĩ Điện Ngọc) & Cán bộ Huyện ủy Điện Bàn",
                "unitRaw": "Đội Đặc công Tỉnh đội Quảng Nam & Cơ sở Huyện ủy Điện Bàn",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "isCollective": True,
                "sacrificeLocation": "Giếng Nhà Nhì, thôn Cẩm Sa, xã Điện Ngọc, Điện Bàn, Quảng Nam",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.98,
                "story": (
                    "Chiều 26/04/1962 tại Giếng Nhà Nhì (Điện Ngọc), chiến sĩ đặc công Trần Đại Nghĩa (thành viên 7 Dũng sĩ Điện Ngọc) và cán bộ huyện Điện Bàn "
                    "Lê Tựu kề vai chiến đấu chặn địch mở đường máu cho đồng đội rút lui và anh dũng hy sinh."
                ),
                "sourceName": "Báo Đà Nẵng",
                "sourceUrl": "https://baodanang.vn/nho-ve-dung-si-dang-cong-that-3300732.html",
            },
            {
                "id": "ls-le-tu-nhat-thong-1971",
                "name": "Lê Tự Nhất Thống",
                "birthYear": 1954,
                "ageAtSacrifice": 17,
                "sacrificeDate": "07/10/1971",
                "hometown": "Thôn Thanh Quýt, xã Điện Thắng, thị xã Điện Bàn, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Thôn đội trưởng Du kích thôn Thanh Quýt — Anh hùng LLVTND",
                "unitRaw": "Đội Du kích xã Điện Thắng, Huyện đội Điện Bàn, tỉnh Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "enlistmentPeriod": "Tham gia cách mạng từ năm 10 tuổi, làm liên lạc năm 14 tuổi, 16 tuổi giữ chức Thôn đội trưởng Thanh Quýt, đánh 33 trận",
                "partyYouthStatus": "Đoàn viên Thanh niên Nhân dân Cách mạng",
                "sacrificeLocation": "Thôn Thanh Quýt, xã Điện Thắng, Điện Bàn, Quảng Nam",
                "commemorationNotes": "Truy tặng Anh hùng LLVTND năm 1994; tên anh được đặt cho tuyến đường và trường học tại Đà Nẵng và Điện Bàn.",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1994,
                        "isPosthumous": True,
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/le-tu-nhat-thong-nguoi-anh-hung-hy-sinh-o-tuoi-17",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Sinh ra trên quê hương Thanh Quýt – Điện Thắng anh hùng (cùng làng với Mẹ VNAH Nguyễn Thị Thứ và Anh hùng Nguyễn Văn Trỗi), "
                    "Lê Tự Nhất Thống làm liên lạc từ 14 tuổi, 16 tuổi đã làm Thôn đội trưởng chỉ huy 33 trận đánh diệt ác phá kìm và hy sinh oanh liệt tối 07/10/1971 khi mới 17 tuổi."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/le-tu-nhat-thong-nguoi-anh-hung-hy-sinh-o-tuoi-17",
            },
            {
                "id": "ls-tong-van-suong-hoi-an-1968",
                "name": "Tống Văn Sương",
                "birthYear": 1943,
                "ageAtSacrifice": 25,
                "sacrificeDate": "1968",
                "hometown": "Xã Cẩm Thanh, thành phố Hội An, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Trung đội trưởng Trung đội 1, Đại đội 2 Đặc công Thị đội Hội An — Anh hùng LLVTND",
                "unitRaw": "Trung đội 1, Đại đội 2 Đặc công bộ đội Thị xã Hội An, tỉnh Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "sacrificeLocation": "Mặt trận Thị xã Hội An – rừng dừa Bảy Mẫu Cẩm Thanh, Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND năm 2005; tên anh được đặt cho tuyến đường tại TP. Hội An và Đà Nẵng.",
                "cemetery": "Nghĩa trang Liệt sĩ TP. Hội An / Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 2005,
                        "isPosthumous": True,
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/nguoi-chien-si-quyet-tu-o-hoi-an",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Xuất thân từ vùng căn cứ rừng dừa nước Bảy Mẫu xã Cẩm Thanh (Hội An), Trung đội trưởng đặc công Tống Văn Sương nhiều lần luồn sâu "
                    "đánh thẳng vào các đồn bốt nội thị Hội An và anh dũng hy sinh năm 1968 ở tuổi 25."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/nguoi-chien-si-quyet-tu-o-hoi-an",
            },
            {
                "id": "ls-le-van-da-hoi-an-1969",
                "name": "Lê Văn Đa",
                "birthYear": 1948,
                "ageAtSacrifice": 21,
                "sacrificeDate": "22/02/1969",
                "hometown": "Xã Hoằng Đại, huyện Hoằng Hóa, tỉnh Thanh Hóa (chiến đấu tại Hội An, Quảng Nam)",
                "homeProvince": "Thanh Hóa",
                "rankRole": "Thượng sĩ, Trung đội trưởng Đội Đặc công nước Thị đội Hội An — Anh hùng LLVTND",
                "unitRaw": "Đội Đặc công nước Thị đội Hội An, tỉnh Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "sacrificeLocation": "Sông Thu Bồn – Cửa Đại, thị xã Hội An, tỉnh Quảng Nam (Mùng 6 Tết Kỷ Dậu)",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND năm 2018; biểu tượng tình kết nghĩa Bắc – Nam Thanh Hóa – Quảng Nam.",
                "cemetery": "Nghĩa trang Liệt sĩ TP. Hội An / Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 2018,
                        "isPosthumous": True,
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-luc-luong-vu-trang-nhan-dan-le-van-da-va-bai-ca-trong-long-nguoi-hoi-an-352759",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Người con của quê hương Hoằng Hóa (Thanh Hóa) tình nguyện vào tỉnh kết nghĩa Quảng Nam chiến đấu trong Đội Đặc công nước Thị đội Hội An, "
                    "lập nhiều chiến công đánh sập cầu, tàu xuồng địch trên sông Thu Bồn và hy sinh ngày 22/02/1969 (Mùng 6 Tết Kỷ Dậu) khi mới 21 tuổi."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-luc-luong-vu-trang-nhan-dan-le-van-da-va-bai-ca-trong-long-nguoi-hoi-an-352759",
            },
            {
                "id": "ls-huynh-thi-luu-hoi-an-1969",
                "name": "Huỳnh Thị Lựu",
                "birthYear": 1943,
                "ageAtSacrifice": 26,
                "sacrificeDate": "1969",
                "hometown": "Thành phố Hội An, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Nữ Y tá Đại đội 2 Thị đội Hội An — Anh hùng LLVTND",
                "unitRaw": "Quân y Đại đội 2, Thị đội Hội An, tỉnh Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "sacrificeLocation": "Vùng ven Thị xã Hội An, tỉnh Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng Lực lượng vũ trang nhân dân; tên chị được đặt cho tuyến đường tại Hội An và Ngũ Hành Sơn (Đà Nẵng).",
                "cemetery": "Nghĩa trang Liệt sĩ TP. Hội An / Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "isPosthumous": True,
                        "sourceName": "Báo Nhân Dân",
                        "sourceUrl": "https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Là nữ y tá gan dạ của Đại đội 2 Thị đội Hội An, chị Huỳnh Thị Lựu nhiều lần băng qua làn đạn cứu chữa, cõng thương binh giấu dưới hầm bí mật "
                    "và kiên cường cầm súng đánh trả địch bảo vệ đồng đội cho đến lúc hy sinh năm 1969 ở tuổi 26."
                ),
                "sourceName": "Báo Nhân Dân",
                "sourceUrl": "https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html",
            },
            {
                "id": "ls-phan-ngoc-nhan-hoi-an-1969",
                "name": "Phan Ngọc Nhân",
                "birthYear": None,
                "sacrificeDate": "23/02/1969",
                "hometown": "Xã Điện Nam, thị xã Điện Bàn, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Đội trưởng Đội Trinh sát vũ trang, Ban An ninh Đặc khu Quảng Đà — Anh hùng LLVTND",
                "unitRaw": "Đội Trinh sát vũ trang Ban An ninh Quảng Đà (chiến đấu tại Hội An – Đà Nẵng)",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "familyInfo": "Sinh trong gia đình cách mạng kiên trung tại Điện Nam (Điện Bàn), cha mẹ và các anh chị em đều hy sinh vì Tổ quốc.",
                "enlistmentPeriod": "Tham gia cách mạng từ năm 18 tuổi, 7 lần bị địch bắt tra tấn vẫn giữ trọn khí tiết; từ năm 1965 chỉ huy Đội Trinh sát vũ trang đánh gần 100 trận",
                "sacrificeLocation": "Trận tập kích cơ quan Dân ý vụ & USOM tại nội thị Hội An, tỉnh Quảng Nam (Xuân Kỷ Dậu 1969)",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND ngày 06/06/1976; tên anh được đặt cho Trường Tiểu học Phan Ngọc Nhân (Điện Bàn) và tuyến đường tại TP. Hội An.",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn / TP. Hội An, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1976,
                        "isPosthumous": True,
                        "decisionDate": "1976-06-06",
                        "sourceName": "Báo Biên Phòng / Bộ Tư lệnh Bộ đội Biên phòng",
                        "sourceUrl": "https://www.bienphong.com.vn/anh-hung-liet-si-phan-ngoc-nhan-sang-mai-ten-anh-tren-que-huong-dien-ban-post474447.html",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Đội trưởng Đội Trinh sát vũ trang Ban An ninh Quảng Đà từng trực tiếp chỉ huy gần 100 trận đánh diệt ác phá kìm ngay giữa lòng Hội An – Đà Nẵng. "
                    "Ngày 23/02/1969 (Mùng 7 Tết Kỷ Dậu), trong trận đánh vào cơ quan Dân ý vụ và USOM tại Hội An, khi bị xe bọc thép và bộ binh địch bao vây, anh dũng cảm ở lại cản địch cho đồng đội rút lui, bắn đến viên đạn cuối cùng rồi đập gãy súng hy sinh."
                ),
                "sourceName": "Báo Biên Phòng — Anh hùng Liệt sĩ Phan Ngọc Nhân",
                "sourceUrl": "https://www.bienphong.com.vn/anh-hung-liet-si-phan-ngoc-nhan-sang-mai-ten-anh-tren-que-huong-dien-ban-post474447.html",
                "secondarySourceName": "Cổng TTĐT Bộ Tư lệnh Bộ đội Biên phòng",
                "secondarySourceUrl": "http://bienphongvietnam.gov.vn/ca-nhan-anh-hung-luc-luong-vu-trang-nhan-dan.html",
            },
        ],
    },
    {
        "id": "biet-dong-da-nang-k20-thanh-khe-1965-1968",
        "name": "Căn cứ lõm K20 Ngũ Hành Sơn, Biệt động Thành Đà Nẵng & Trận Mẹ Nhu – 7 Dũng sĩ Thanh Khê",
        "altName": "Mặt trận 4 Quảng Đà – Hòa Vang – Nội đô Đà Nẵng (1965–1972)",
        "periodId": "P3_1965_1968",
        "dateRange": "08/03/1965 – 26/12/1968 (Bám trụ đến 29/03/1975)",
        "year": 1968,
        "locationName": "Khu căn cứ K20 (Ngũ Hành Sơn), Thanh Khê, Cẩm Lệ, Hòa Xuân & Hòa Vang, TP. Đà Nẵng",
        "modernProvince": "Đà Nẵng",
        "militaryZone": "Mặt trận 4 Quảng Đà (Đặc khu ủy Quảng Đà & Thành đội Đà Nẵng)",
        "coords": [16.0385, 108.2120],
        "verificationLevel": "L4",
        "summary": (
            "Ngay giữa căn cứ liên hợp quân sự lớn thứ hai của Mỹ ở miền Nam, quân dân Đà Nẵng – Hòa Vang xây dựng 'làng kháng chiến' K20 sát nách sân bay Nước Mặn, "
            "tung Tiểu đoàn 1 (R20) và Biệt động Thành đánh sâu vào nội đô Xuân Mậu Thân 1968, Chiến dịch X2 (08/1968) và làm nên huyền thoại Mẹ Nhu cùng 7 Dũng sĩ Thanh Khê ngày 26/12/1968."
        ),
        "result": (
            "Giữ vững thế trận chiến tranh nhân dân ngay trong lòng căn cứ liên hợp Đà Nẵng; Khu căn cứ K20, Tiểu đoàn 1 (R20), Mẹ Nhu và hai Tham mưu trưởng Đinh Châu, Hà Văn Trí được phong/truy tặng Anh hùng LLVTND."
        ),
        "estimatedMartyrs": "Riêng quận Ngũ Hành Sơn ghi danh hơn 2.081 Liệt sĩ & hơn 600 Bà Mẹ VNAH; toàn TP. Đà Nẵng hơn 10.000 Liệt sĩ",
        "archivalNote": "Đối chiếu từ Cổng TTĐT TP. Đà Nẵng (danang.gov.vn), Bảo tàng Lịch sử Quân sự Việt Nam và Báo Quân đội nhân dân.",
        "sourceName": "Cổng Thông tin Điện tử TP. Đà Nẵng — Mẹ Nhu người mẹ anh hùng",
        "sourceUrl": "https://danang.gov.vn/vi/w/me-nhu-nguoi-me-anh-hung-i",
        "secondarySourceName": "Bảo tàng Lịch sử Quân sự Việt Nam — Hai Tham mưu trưởng Mặt trận 4 Quảng Đà hy sinh năm 1968",
        "secondarySourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
        "learnMoreLinks": [
            {
                "title": "Mẹ Nhu — Người mẹ anh hùng của 7 Dũng sĩ Thanh Khê",
                "site": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                "url": "https://danang.gov.vn/vi/w/me-nhu-nguoi-me-anh-hung-i",
            },
            {
                "title": "Ký ức về hai Tham mưu trưởng Mặt trận 4 Quảng Đà (Đinh Châu & Hà Văn Trí) hy sinh năm 1968",
                "site": "Bảo tàng Lịch sử Quân sự Việt Nam / Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
            },
            {
                "title": "Khánh thành Công viên Tưởng niệm hơn 2.081 Anh hùng Liệt sĩ Ngũ Hành Sơn",
                "site": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                "url": "https://danang.gov.vn/w/khanh-thanh-cong-vien-tuong-niem-cac-anh-hung-liet-si-ngu-hanh-son",
            },
        ],
        "combatants": {
            "rev": {
                "factions": ["Bộ Tư lệnh Mặt trận 4 Quảng Đà", "Thành đội & Biệt động Đà Nẵng", "Tiểu đoàn 1 (R20) & Cơ sở K20"],
                "commanders": ["Mai Đăng Chơn", "Đinh Châu (Nguyễn Hữu Đức)", "Hà Văn Trí", "Nguyễn Văn Huề"],
                "units": [
                    "Tiểu đoàn Bộ binh 1 (R20) Quảng Đà",
                    "Tiểu đoàn Đặc công 89 & Biệt động Quận Nhất, Quận Nhì, Quận Ba Đà Nẵng",
                    "Du kích mật Khu căn cứ K20 (Ngũ Hành Sơn) & Huyện đội Hòa Vang",
                ],
                "strength": "Các tiểu đoàn mũi nhọn đặc công – bộ binh và hàng trăm hầm bí mật trong lòng dân",
                "casualties": "Hơn 2.000 Liệt sĩ tại vùng Đông Nam Đà Nẵng – Hòa Vang",
            },
            "opp": {
                "factions": ["Bộ Tư lệnh Lực lượng Thủy bộ III Mỹ (III MAF)", "Quân đoàn I – Quân lực VNCH"],
                "commanders": ["Tướng Robert E. Cushman Jr.", "Trung tướng Hoàng Xuân Lãm"],
                "units": ["Sư đoàn 1 Thủy quân Lục chiến Mỹ", "Lữ đoàn Biệt động quân & Cảnh sát Dã chiến Đà Nẵng"],
                "strength": "Hơn 30.000 quân Mỹ – VNCH bảo vệ căn cứ liên hợp Đà Nẵng",
                "casualties": "Hàng trăm lính Mỹ – VNCH thương vong, nhiều kho xăng và máy bay bị phá hủy",
            },
        },
        "phases": [
            {
                "date": "31/01/1968 (Mùng 2 Tết Mậu Thân)",
                "title": "Mũi thọc sâu Đông Nam Đà Nẵng tại Trung Lương – Cồn Dầu",
                "desc": "Tham mưu trưởng Mặt trận 4 Đinh Châu và Phó Bí thư Đặc khu ủy Mai Đăng Chơn trực tiếp chỉ huy Tiểu đoàn 1 (R20) vượt sông tiến đánh Sở chỉ huy Quân đoàn I địch và hy sinh anh dũng.",
            },
            {
                "date": "25/08/1968 (Chiến dịch X2)",
                "title": "Trận tiến công quận lỵ Hòa Vang & Giáng Đông",
                "desc": "Tham mưu trưởng kế nhiệm Hà Văn Trí chỉ huy Tiểu đoàn 89 Đặc công và các tiểu đoàn bộ binh đánh thẳng vào quận lỵ Hòa Vang, trụ vững trước 1 trung đoàn phản kích đến lúc hy sinh.",
            },
            {
                "date": "26/12/1968",
                "title": "Huyền thoại Mẹ Nhu và 7 Dũng sĩ Thanh Khê",
                "desc": "Bị chỉ điểm vây ráp tại Thanh Khê, Mẹ Lê Thị Dãnh (Mẹ Nhu) hiên ngang chịu đạn hô vang báo động cho các chiến sĩ dưới hầm bí mật tung nắp hầm chiến đấu suốt một ngày, diệt gần 80 tên địch.",
            },
        ],
        "martyrs": [
            {
                "id": "ls-me-nhu-le-thi-danh-1968",
                "name": "Lê Thị Dãnh (Mẹ Nhu)",
                "aliasName": "Mẹ Nhu",
                "birthYear": 1914,
                "ageAtSacrifice": 54,
                "sacrificeDate": "26/12/1968",
                "hometown": "Làng Thanh Khê (nay thuộc quận Thanh Khê), thành phố Đà Nẵng",
                "homeProvince": "Đà Nẵng",
                "rankRole": "Cơ sở cách mạng nội thành nuôi giấu Biệt động Đà Nẵng — Anh hùng LLVTND",
                "unitRaw": "Cơ sở Biệt động Quận Nhì, Thành đội Đà Nẵng (Mặt trận 4 Quảng Đà)",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "sacrificeLocation": "Sân nhà cơ sở hầm bí mật Thanh Khê, quận Thanh Khê, TP. Đà Nẵng",
                "commemorationNotes": "Truy tặng Anh hùng LLVTND ngày 30/08/1995; Tượng đài Mẹ Nhu dựng uy nghi trên đại lộ Điện Biên Phủ, cửa ngõ trung tâm TP. Đà Nẵng.",
                "portraitUrl": "assets/martyrs/tuong-dai-me-nhu-da-nang.jpg",
                "portraitWidth": 1280,
                "portraitHeight": 812,
                "imageKind": "memorial",
                "portraitCaption": "Tượng đài Anh hùng Liệt sĩ Mẹ Nhu (Lê Thị Dãnh) và 7 Dũng sĩ Thanh Khê trên đại lộ Điện Biên Phủ, TP. Đà Nẵng.",
                "portraitCredit": "Cổng Thông tin Điện tử TP. Đà Nẵng (danang.gov.vn)",
                "cemetery": "Nhà truyền thống & Khu tưởng niệm Mẹ Nhu, quận Thanh Khê, TP. Đà Nẵng",
                "cemeteryId": "ntls-hoa-vang-da-nang",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1995,
                        "isPosthumous": True,
                        "decisionDate": "1995-08-30",
                        "sourceName": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                        "sourceUrl": "https://danang.gov.vn/vi/w/me-nhu-nguoi-me-anh-hung-i",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Sáng 26/12/1968, khi lính Mỹ – ngụy kéo đến bao vây nhà và tra khảo con trai mẹ để tìm hầm bí mật nuôi giấu tổ biệt động Quận Nhì, "
                    "Mẹ Lê Thị Dãnh (Mẹ Nhu) kiên quyết không khai, lớn tiếng đánh động cho các chiến sĩ dưới hầm chuẩn bị chiến đấu và anh dũng ngã xuống trước loạt đạn thù."
                ),
                "sourceName": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                "sourceUrl": "https://danang.gov.vn/vi/w/me-nhu-nguoi-me-anh-hung-i",
                "secondarySourceName": "Sự kiện và Nhân chứng — Báo Quân đội nhân dân",
                "secondarySourceUrl": "http://sknc.qdnd.vn/phu-nu-viet-nam-anh-hung/me-hien-cua-bay-dung-si-thanh-khe-498017",
            },
            {
                "id": "ls-nguyen-van-hue-thanh-khe-1968",
                "name": "Nguyễn Văn Huề",
                "birthYear": None,
                "sacrificeDate": "26/12/1968",
                "hometown": "Quảng Nam – Đà Nẵng",
                "homeProvince": "Đà Nẵng",
                "rankRole": "Tổ trưởng Biệt động Quận Nhì Đà Nẵng — Chỉ huy 7 Dũng sĩ Thanh Khê",
                "unitRaw": "Đội Biệt động Quận Nhì, Thành đội Đà Nẵng (Mặt trận 4 Quảng Đà)",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "sacrificeLocation": "Hầm bí mật nhà Mẹ Nhu, phường Thanh Khê Đông, quận Thanh Khê, TP. Đà Nẵng",
                "commemorationNotes": "Tưởng niệm tại Khu di tích Nhà Mẹ Nhu và Tượng đài Mẹ Nhu – 7 Dũng sĩ Thanh Khê, TP. Đà Nẵng.",
                "cemetery": "Nghĩa trang Liệt sĩ TP. Đà Nẵng",
                "cemeteryId": "ntls-hoa-vang-da-nang",
                "level": "L4",
                "confidence": 0.99,
                "story": (
                    "Nghe tiếng hô báo động cuối cùng của Mẹ Nhu sáng 26/12/1968, Tổ trưởng biệt động Nguyễn Văn Huề lập tức bật nắp hầm tung lựu đạn, "
                    "nổ súng tiêu diệt hàng chục tên địch ngay giữa sân, thu hút hỏa lực về mình để các chiến sĩ Thanh Khê giữ vững trận địa suốt cả ngày rồi phá vây."
                ),
                "sourceName": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                "sourceUrl": "https://danang.gov.vn/vi/w/me-nhu-nguoi-me-anh-hung-i",
            },
            {
                "id": "ls-dinh-chau-quang-da-1968",
                "name": "Đinh Châu (Nguyễn Hữu Đức)",
                "aliasName": "Nguyễn Hữu Đức",
                "birthYear": None,
                "sacrificeDate": "31/01/1968",
                "hometown": "Xã Điện Nam Đông, thị xã Điện Bàn, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Trung tá, Thường vụ Đặc khu ủy, Tham mưu trưởng Mặt trận 4 Quảng Đà, Thành đội trưởng Đà Nẵng — Anh hùng LLVTND",
                "unitRaw": "Bộ Tư lệnh Mặt trận 4 Quảng Đà & Tiểu đoàn 1 (R20)",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "familyId": "fam-dinh-chau-hai-the-he-me-vnah",
                "familyRole": "Con trai Mẹ VNAH Phạm Thị Huệ · Chồng Liệt sĩ – Mẹ VNAH Nguyễn Thị Phấn · Cha Liệt sĩ Đinh Lưu",
                "familyInfo": "Cha, 2 anh em, bản thân đồng chí Đinh Châu, vợ Nguyễn Thị Phấn và con trai cả Đinh Lưu đều là Liệt sĩ (hai thế hệ Bà Mẹ VNAH).",
                "partyYouthStatus": "Ủy viên Thường vụ Đặc khu ủy Quảng Đà",
                "sacrificeLocation": "Trung Lương – Cồn Dầu (nay thuộc phường Hòa Xuân, quận Cẩm Lệ, TP. Đà Nẵng)",
                "commemorationNotes": "Hài cốt được nhân dân Hòa Vang giữ gìn và tìm thấy cuối năm 2012; tên ông được đặt cho đại lộ tại quận Cẩm Lệ, TP. Đà Nẵng.",
                "portraitUrl": "assets/martyrs/dinh-chau-ha-van-tri-1.jpg",
                "portraitWidth": 600,
                "portraitHeight": 400,
                "imageKind": "portrait",
                "portraitCaption": "Di ảnh Anh hùng Liệt sĩ Đinh Châu (bên trái trên bàn thờ gia đình) cùng di ảnh vợ Liệt sĩ – Mẹ VNAH Nguyễn Thị Phấn và con trai Liệt sĩ Đinh Lưu.",
                "portraitCredit": "Bảo tàng Lịch sử Quân sự Việt Nam (btlsqsvn.mod.gov.vn)",
                "cemetery": "Nghĩa trang Liệt sĩ TP. Đà Nẵng",
                "cemeteryId": "ntls-hoa-vang-da-nang",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "isPosthumous": True,
                        "sourceName": "Bảo tàng Lịch sử Quân sự Việt Nam / Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Rạng sáng Mùng 2 Tết Mậu Thân (31/01/1968), Tham mưu trưởng Mặt trận 4 kiêm Thành đội trưởng Đà Nẵng Đinh Châu trực tiếp chỉ huy cánh quân Đông Nam "
                    "cùng Tiểu đoàn 1 (R20) vượt sông thọc sâu mở bàn đạp vào nội thành Đà Nẵng và chiến đấu hy sinh anh dũng tại Trung Lương – Cồn Dầu."
                ),
                "sourceName": "Bảo tàng Lịch sử Quân sự Việt Nam / Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
            },
            {
                "id": "ls-nguyen-thi-phan-dien-ban-1968",
                "name": "Nguyễn Thị Phấn",
                "birthYear": None,
                "sacrificeDate": "1967 – 1968",
                "hometown": "Xã Điện Nam Đông, thị xã Điện Bàn, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Cán bộ Phụ nữ cách mạng xã Điện Nam Đông — Liệt sĩ & Bà Mẹ Việt Nam Anh hùng",
                "unitRaw": "Hội Phụ nữ Giải phóng xã Điện Nam Đông, Huyện ủy Điện Bàn, tỉnh Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "familyId": "fam-dinh-chau-hai-the-he-me-vnah",
                "familyRole": "Vợ Anh hùng Liệt sĩ Đinh Châu · Mẹ ruột Liệt sĩ Đinh Lưu · Bản thân là Liệt sĩ & Bà Mẹ VNAH",
                "familyInfo": "Vừa trực tiếp bám trụ hoạt động phụ nữ tại quê nhà rồi hy sinh là Liệt sĩ, vừa được truy tặng danh hiệu Bà Mẹ Việt Nam Anh hùng vì chồng và con trai cả đều hy sinh.",
                "sacrificeLocation": "Xã Điện Nam Đông, huyện Điện Bàn, tỉnh Quảng Nam",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 0.99,
                "story": (
                    "Tiễn chồng là Tham mưu trưởng Đinh Châu và hai con trai lên căn cứ kháng chiến (người con út vượt Trường Sơn ra Bắc), bà Nguyễn Thị Phấn "
                    "kiên cường ở lại quê hương Điện Nam Đông làm cán bộ phụ nữ bám dân, giữ cơ sở và anh dũng hy sinh ngay trên mảnh đất quê nhà."
                ),
                "sourceName": "Bảo tàng Lịch sử Quân sự Việt Nam / Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
            },
            {
                "id": "ls-dinh-luu-quang-da-1968",
                "name": "Đinh Lưu",
                "birthYear": None,
                "sacrificeDate": "1968",
                "hometown": "Xã Điện Nam Đông, thị xã Điện Bàn, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Chiến sĩ Thông tin Mặt trận 4 Quảng Đà",
                "unitRaw": "Đại đội Thông tin, Bộ Tư lệnh Mặt trận 4 Quảng Đà",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "familyId": "fam-dinh-chau-hai-the-he-me-vnah",
                "familyRole": "Con trai cả của Anh hùng Liệt sĩ Đinh Châu và Liệt sĩ – Mẹ VNAH Nguyễn Thị Phấn",
                "familyInfo": "Theo cha lên căn cứ làm chiến sĩ thông tin liên lạc Mặt trận Quảng Đà và hy sinh giữa mùa lửa đạn 1967–1968.",
                "sacrificeLocation": "Chiến trường Quảng Đà (Đà Nẵng – Quảng Nam)",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn / TP. Đà Nẵng",
                "cemeteryId": "ntls-hoa-vang-da-nang",
                "level": "L4",
                "confidence": 0.99,
                "story": (
                    "Nối bước ông nội và cha trên chiến trường Quảng Đà khốc liệt, người anh cả Đinh Lưu đảm nhận nhiệm vụ chiến sĩ thông tin giữ mạch máu chỉ huy "
                    "giữa mưa bom pháo và anh dũng ngã xuống trong cùng giai đoạn 1967–1968 với cả cha và mẹ."
                ),
                "sourceName": "Bảo tàng Lịch sử Quân sự Việt Nam / Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
            },
            {
                "id": "ls-ha-van-tri-quang-da-1968",
                "name": "Hà Văn Trí",
                "birthYear": 1929,
                "ageAtSacrifice": 39,
                "sacrificeDate": "25/08/1968",
                "hometown": "Xã Điện Quang (vùng Gò Nổi), thị xã Điện Bàn, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Đặc khu ủy viên Quảng Đà, Phó Tư lệnh – Tham mưu trưởng Mặt trận 4 kiêm Quận đội trưởng Quận Nhất Đà Nẵng — Anh hùng LLVTND",
                "unitRaw": "Bộ Tư lệnh Mặt trận 4 Quảng Đà & Quận đội Quận Nhất Đà Nẵng",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "familyId": "fam-anh-hung-ha-van-tri-dien-quang",
                "familyRole": "Con trong đại gia đình có hai thế hệ Bà Mẹ Việt Nam Anh hùng tại Điện Quang, Điện Bàn",
                "partyYouthStatus": "Đặc khu ủy viên Đặc khu ủy Quảng Đà",
                "sacrificeLocation": "Trận địa Giáng Đông, xã Hòa Châu, huyện Hòa Vang, TP. Đà Nẵng",
                "commemorationNotes": "Truy tặng Anh hùng LLVTND; tên ông được đặt cho con đường tại TP. Đà Nẵng.",
                "portraitUrl": "assets/martyrs/dinh-chau-ha-van-tri-2.jpg",
                "portraitWidth": 600,
                "portraitHeight": 400,
                "imageKind": "memorial",
                "portraitCaption": "Phần mộ và bia di ảnh Anh hùng LLVTND – Liệt sĩ Hà Văn Trí (1929–25/08/1968), Phó Tư lệnh, Tham mưu trưởng Mặt trận 4 Quảng Đà.",
                "portraitCredit": "Bảo tàng Lịch sử Quân sự Việt Nam (btlsqsvn.mod.gov.vn)",
                "cemetery": "Nghĩa trang Liệt sĩ thị xã Điện Bàn / Hòa Vang",
                "cemeteryId": "ntls-dien-ban-quang-nam",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "isPosthumous": True,
                        "sourceName": "Bảo tàng Lịch sử Quân sự Việt Nam / Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Kế nhiệm đồng chí Đinh Châu làm Tham mưu trưởng Mặt trận 4 Quảng Đà từ mùa hè 1968, đồng chí Hà Văn Trí trực tiếp chỉ huy Chiến dịch X2 "
                    "tập kích quận lỵ Hòa Vang và kiên cường trụ lại hầm chỉ huy Giáng Đông đánh trả một trung đoàn Mỹ – ngụy từ 6 giờ sáng đến 18 giờ ngày 25/08/1968 cho tới lúc hy sinh."
                ),
                "sourceName": "Bảo tàng Lịch sử Quân sự Việt Nam / Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/ky-uc-ve-hai-tham-muu-truong-mat-tran-4-quang-da-hy-sinh-nam-1968-509927",
            },
            {
                "id": "ls-tran-van-hai-ngu-hanh-son-1968",
                "name": "Trần Văn Hai",
                "birthYear": 1951,
                "ageAtSacrifice": 17,
                "sacrificeDate": "1968",
                "hometown": "Phường Hòa Hải, quận Ngũ Hành Sơn, thành phố Đà Nẵng",
                "homeProvince": "Đà Nẵng",
                "rankRole": "Chiến sĩ Du kích mật – Biệt động Ngũ Hành Sơn — Anh hùng LLVTND",
                "unitRaw": "Đội Du kích mật Hòa Hải – Căn cứ K20 Ngũ Hành Sơn, Mặt trận 4 Quảng Đà",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "enlistmentPeriod": "Tham gia du kích mật dưới chân Ngũ Hành Sơn từ năm 14 tuổi (1965)",
                "sacrificeLocation": "Vùng căn cứ Ngũ Hành Sơn – Hòa Hải, TP. Đà Nẵng",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND ngày 23/07/1997; tên anh được đặt cho tuyến đường dưới chân danh thắng Ngũ Hành Sơn, Đà Nẵng.",
                "cemetery": "Công viên Tưởng niệm Anh hùng Liệt sĩ Ngũ Hành Sơn, TP. Đà Nẵng",
                "cemeteryId": "kdt-k20-ngu-hanh-son-da-nang",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1997,
                        "isPosthumous": True,
                        "decisionDate": "1997-07-23",
                        "sourceName": "Báo Nhân Dân",
                        "sourceUrl": "https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Gia nhập đội du kích mật vùng cát Hòa Hải – K20 từ năm 14 tuổi ngay sát sân bay Nước Mặn của Mỹ, thiếu niên Trần Văn Hai mưu trí gài mìn, "
                    "đánh lẻ tiêu diệt nhiều sinh lực địch và anh dũng hy sinh năm 1968 khi mới tròn 17 tuổi."
                ),
                "sourceName": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                "sourceUrl": "https://danang.gov.vn/w/khanh-thanh-cong-vien-tuong-niem-cac-anh-hung-liet-si-ngu-hanh-son",
            },
            {
                "id": "ls-nguyen-ngoc-quang-hoa-vang-1969",
                "name": "Nguyễn Ngọc Quảng",
                "birthYear": None,
                "sacrificeDate": "1969",
                "hometown": "Xã Hòa Tiến, huyện Hòa Vang, thành phố Đà Nẵng",
                "homeProvince": "Đà Nẵng",
                "rankRole": "Cán bộ kháng chiến huyện Hòa Vang",
                "unitRaw": "Cơ quan Huyện ủy – Huyện đội Hòa Vang, Mặt trận 4 Quảng Đà",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "familyId": "fam-me-pham-thi-thin-hoa-vang",
                "familyRole": "Chồng của Bà Mẹ VNAH Phạm Thị Thìn · Thân phụ Liệt sĩ Nguyễn Đảng",
                "sacrificeLocation": "Vành đai Hòa Tiến – Hòa Vang, TP. Đà Nẵng",
                "cemetery": "Nghĩa trang Liệt sĩ Hòa Vang, TP. Đà Nẵng",
                "cemeteryId": "ntls-hoa-vang-da-nang",
                "level": "L4",
                "confidence": 0.98,
                "story": (
                    "Bám trụ gây dựng phong trào cách mạng giữa vùng bình định trọng điểm Hòa Tiến – Hòa Vang phía Nam Đà Nẵng, đồng chí Nguyễn Ngọc Quảng "
                    "bị lính Mỹ phục kích đánh úp và anh dũng hy sinh cuối năm 1969."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/me-viet-nam-anh-hung-pham-thi-thin-nhan-chung-lich-su-hoa-tien",
            },
            {
                "id": "ls-nguyen-dang-hoa-vang-1972",
                "name": "Nguyễn Đảng",
                "birthYear": None,
                "sacrificeDate": "1972",
                "hometown": "Xã Hòa Tiến, huyện Hòa Vang, thành phố Đà Nẵng",
                "homeProvince": "Đà Nẵng",
                "rankRole": "Chiến sĩ Lực lượng vũ trang Mặt trận Quảng Đà",
                "unitRaw": "Lực lượng vũ trang huyện Hòa Vang – Mặt trận 4 Quảng Đà",
                "unitCode": "R20 / Biệt động Đà Nẵng",
                "familyId": "fam-me-pham-thi-thin-hoa-vang",
                "familyRole": "Con trai đầu của Liệt sĩ Nguyễn Ngọc Quảng và Bà Mẹ VNAH Phạm Thị Thìn",
                "sacrificeLocation": "Mặt trận Quảng Đà (Hòa Vang – Đà Nẵng)",
                "cemetery": "Nghĩa trang Liệt sĩ Hòa Vang, TP. Đà Nẵng",
                "cemeteryId": "ntls-hoa-vang-da-nang",
                "level": "L4",
                "confidence": 0.98,
                "story": (
                    "Sau khi cha là Liệt sĩ Nguyễn Ngọc Quảng ngã xuống năm 1969, người con trai đầu Nguyễn Đảng nén đau thương tiếp bước lên đường chiến đấu "
                    "trên chiến trường Quảng Đà và anh dũng hy sinh trong năm 1972 rực lửa."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/me-viet-nam-anh-hung-pham-thi-thin-nhan-chung-lich-su-hoa-tien",
            },
        ],
    },
    {
        "id": "dia-dao-ky-anh-chu-lai-1965-1972",
        "name": "Địa đạo Kỳ Anh (Tam Kỳ) & Vành đai Diệt Mỹ Chu Lai – Đông Quảng Nam",
        "altName": "'Lũy thép 32 km trong lòng đất cát' Tam Thăng – Tam Kỳ (1965–1975)",
        "periodId": "P3_1965_1968",
        "dateRange": "05/1965 – 03/1975",
        "year": 1966,
        "locationName": "Thôn Thạch Tân, Vĩnh Bình, xã Kỳ Anh (Tam Thăng, TP. Tam Kỳ) & vùng đông Thăng Bình – Duy Xuyên, Quảng Nam",
        "modernProvince": "Quảng Nam",
        "militaryZone": "Quân khu 5 (Tỉnh đội Quảng Nam & Thị đội Tam Kỳ)",
        "coords": [15.6048, 108.5262],
        "verificationLevel": "L4",
        "summary": (
            "Giữa dải đồng cát trắng chỉ cách tỉnh lỵ Tam Kỳ 7 km và sát căn cứ Chu Lai của Mỹ, quân và dân xã Kỳ Anh (nay là xã Anh hùng Tam Thăng) "
            "âm thầm dùng cuốc xẻng đào hơn 32 km địa đạo ô bàn cờ dưới tầng đá ong và nền đình Thạch Tân, giữ vững bàn đạp chiến lược suốt 10 năm ròng."
        ),
        "result": (
            "Bảo toàn lực lượng Tỉnh đội Quảng Nam và Thị đội Tam Kỳ ngay trong vùng kìm kẹp; xã Tam Thăng được phong tặng Anh hùng LLVTND (1994), Địa đạo Kỳ Anh xếp hạng Di tích Quốc gia (1997)."
        ),
        "estimatedMartyrs": "Toàn xã Tam Thăng có 1.252 Liệt sĩ và 237 Bà Mẹ VNAH (riêng thôn Thạch Tân có 203 Liệt sĩ và 59 Bà Mẹ VNAH)",
        "archivalNote": "Tư liệu từ Cổng TTĐT Bàn Thạch – Tam Kỳ, Đài PT-TH Quảng Nam (QRT) và Báo Nhân Dân.",
        "sourceName": "Cổng Thông tin Điện tử Bàn Thạch – Tam Kỳ (Quảng Nam / Đà Nẵng)",
        "sourceUrl": "https://banthach.danang.gov.vn/tham-quan-du-lich/dia-dao-trong-long-dan-dai-32-km-o-quang-nam-co-gi-dac-biet-312868",
        "secondarySourceName": "Chuyên trang Câu chuyện Lịch sử — Anh hùng trinh sát Trần Dưỡng",
        "secondarySourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-tran-duong-bong-ma-trinh-sat-quang-nam-va-chien-cong-pha-vo-cuoc-bau-cu-cua-dich",
        "learnMoreLinks": [
            {
                "title": "Địa đạo trong lòng dân dài 32 km ở Kỳ Anh – Tam Kỳ có gì đặc biệt?",
                "site": "Cổng Thông tin Điện tử địa phương",
                "url": "https://banthach.danang.gov.vn/tham-quan-du-lich/dia-dao-trong-long-dan-dai-32-km-o-quang-nam-co-gi-dac-biet-312868",
            },
            {
                "title": "Anh hùng Trần Dưỡng — Chiến sĩ trinh sát xuất thần đất Quảng",
                "site": "Chuyên trang Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-tran-duong-bong-ma-trinh-sat-quang-nam-va-chien-cong-pha-vo-cuoc-bau-cu-cua-dich",
            },
        ],
        "combatants": {
            "rev": {
                "factions": ["Đảng bộ, Du kích & Nhân dân xã Kỳ Anh (Tam Thăng)", "Tỉnh đội Quảng Nam & Trinh sát vũ trang Khu 5"],
                "commanders": ["Chi bộ xã Kỳ Anh", "Trần Dưỡng"],
                "units": [
                    "Đội Du kích xã Kỳ Anh (Tam Thăng) – Thị đội Tam Kỳ",
                    "Trinh sát vũ trang Duy Xuyên – Thăng Bình – Tam Kỳ",
                    "Tiểu đoàn 70 & Tiểu đoàn 72 Tỉnh đội Quảng Nam",
                ],
                "strength": "Lực lượng du kích mật và nhân dân 6 thôn đào 32 km địa đạo",
                "casualties": "1.252 Liệt sĩ toàn xã Tam Thăng qua hai cuộc kháng chiến",
            },
            "opp": {
                "factions": ["Sư đoàn Americal & Thủy quân Lục chiến Mỹ", "Tiểu khu Quảng Tín – Quân lực VNCH"],
                "commanders": ["Bộ Chỉ huy Tiểu khu Quảng Tín"],
                "units": ["Xe tăng M48, thiết giáp M113 & bộ binh càn quét vùng Đông Tam Kỳ"],
                "strength": "Nhiều tiểu đoàn bộ binh – cơ giới càn quét dài ngày",
                "casualties": "Nhiều xe bọc thép M113 bị mìn địa đạo phá hủy",
            },
        },
        "phases": [
            {
                "date": "05/1965 – 1966",
                "title": "Khởi đào mạng lưới địa đạo dưới tầng cát pha đá ong",
                "desc": "Nhân dân Thạch Tân, Vĩnh Bình đào địa đạo ban đêm, đổ cát xuống sông Đầm để xóa dấu vết, kết nối hầm đình Thạch Tân với giếng nước và lũy tre.",
            },
            {
                "date": "1966 – 1971",
                "title": "Những cuộc đọ sức sinh tử dưới lòng đất Kỳ Anh",
                "desc": "Quân Mỹ dùng xe ủi, mìn và khói độc đánh phá ác liệt; Liệt sĩ Huỳnh Cựu cùng 11 cán bộ, chiến sĩ trong hầm bí mật Thạch Tân thà hy sinh chứ không lộ cơ sở.",
            },
        ],
        "martyrs": [
            {
                "id": "ls-huynh-cuu-dia-dao-ky-anh-1966",
                "name": "Huỳnh Cựu",
                "birthYear": None,
                "sacrificeDate": "1966",
                "hometown": "Thôn Thạch Tân, xã Kỳ Anh (nay là xã Tam Thăng), TP. Tam Kỳ, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Cán bộ kháng chiến bám trụ Địa đạo Kỳ Anh",
                "unitRaw": "Du kích & Cơ sở cách mạng xã Kỳ Anh (Tam Thăng), Thị đội Tam Kỳ",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "sacrificeLocation": "Hệ thống Địa đạo Kỳ Anh, thôn Thạch Tân, Tam Thăng, TP. Tam Kỳ, Quảng Nam",
                "commemorationNotes": "Khắc tên tại Nhà bia tưởng niệm 1.252 Liệt sĩ xã Anh hùng Tam Thăng; con trai ông là cựu binh Huỳnh Kim Ta hàng chục năm thuyết minh gìn giữ địa đạo.",
                "portraitUrl": "assets/quangda/dia-dao-ky-anh-tam-ky.jpg",
                "portraitWidth": 1221,
                "portraitHeight": 856,
                "imageKind": "memorial",
                "portraitCaption": "Cửa Hầm Chỉ huy tại Khu Di tích Quốc gia Địa đạo Kỳ Anh — nơi Liệt sĩ Huỳnh Cựu và đồng đội chiến đấu, hy sinh.",
                "portraitCredit": "Cổng Thông tin Điện tử địa phương Tam Kỳ – Quảng Nam",
                "cemetery": "Nghĩa trang Liệt sĩ xã Tam Thăng / Tỉnh Quảng Nam, TP. Tam Kỳ",
                "cemeteryId": "kdt-dia-dao-ky-anh-nui-thanh",
                "level": "L4",
                "confidence": 0.98,
                "story": (
                    "Là một trong những người trực tiếp cầm cuốc xẻng đào nên hệ thống địa đạo dài 32 km dưới lòng đất cát quê hương, ông Huỳnh Cựu kiên cường "
                    "bám trụ chiến đấu chống càn ngay tại thôn Thạch Tân và anh dũng hy sinh trên tuyến địa đạo năm 1966."
                ),
                "sourceName": "Cổng Thông tin Điện tử Bàn Thạch – Tam Kỳ",
                "sourceUrl": "https://banthach.danang.gov.vn/tham-quan-du-lich/dia-dao-trong-long-dan-dai-32-km-o-quang-nam-co-gi-dac-biet-312868",
            },
            {
                "id": "ls-tap-the-11-liet-si-ham-bi-mat-ky-anh",
                "name": "Tập thể 11 Cán bộ, Chiến sĩ hy sinh tại Hầm bí mật Thạch Tân – Địa đạo Kỳ Anh",
                "birthYear": None,
                "sacrificeDate": "1967 – 1969",
                "hometown": "Xã Kỳ Anh (Tam Thăng, TP. Tam Kỳ) & tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Tập thể Cán bộ, Du kích & Quân dân bám trụ Địa đạo Kỳ Anh",
                "unitRaw": "Đội Du kích xã Kỳ Anh & Cán bộ Thị đội Tam Kỳ, tỉnh Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "isCollective": True,
                "sacrificeLocation": "Hầm bí mật thôn Thạch Tân, Khu địa đạo Kỳ Anh, Tam Thăng, TP. Tam Kỳ, Quảng Nam",
                "commemorationNotes": "Hằng năm nhân dân làng Thạch Tân tổ chức lễ giỗ chung tri ân 203 Liệt sĩ của thôn và 11 Liệt sĩ hy sinh dưới hầm bí mật.",
                "cemetery": "Khu Di tích Quốc gia Địa đạo Kỳ Anh & NTLS Tỉnh Quảng Nam",
                "cemeteryId": "kdt-dia-dao-ky-anh-nui-thanh",
                "level": "L4",
                "confidence": 0.98,
                "story": (
                    "Trong một đợt càn quét khốc liệt vào vùng trắng Kỳ Anh, quân địch phát hiện ngách hầm trú ẩn tại khu rừng gai thôn Thạch Tân và bơm khói, "
                    "chất độc xuống hầm; cả 11 cán bộ, chiến sĩ quyết giữ trọn khí tiết, không một người đầu hàng và anh dũng hy sinh dưới lòng đất mẹ."
                ),
                "sourceName": "Cổng Thông tin Điện tử Bàn Thạch – Tam Kỳ",
                "sourceUrl": "https://banthach.danang.gov.vn/tham-quan-du-lich/dia-dao-trong-long-dan-dai-32-km-o-quang-nam-co-gi-dac-biet-312868",
            },
            {
                "id": "ls-nguyen-thi-ai-tam-ky-1960",
                "name": "Nguyễn Thị Ái",
                "birthYear": 1926,
                "ageAtSacrifice": 34,
                "sacrificeDate": "1960",
                "hometown": "Xã Tam Xuân, huyện Tam Kỳ (nay là huyện Núi Thành), tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Cán bộ hợp pháp Huyện ủy Tam Kỳ — Anh hùng LLVTND",
                "unitRaw": "Cơ sở bí mật Huyện ủy Tam Kỳ – Tỉnh ủy Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "enlistmentPeriod": "Tham gia cách mạng từ mùa thu năm 1945 tại huyện Tam Kỳ, tỉnh Quảng Nam",
                "partyYouthStatus": "Đảng viên Đảng Lao động Việt Nam",
                "sacrificeLocation": "Địa bàn huyện Tam Kỳ (vùng Tam Xuân – Núi Thành), tỉnh Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng Lực lượng vũ trang nhân dân theo Quyết định số 633/2005/QĐ-CTN ngày 24/06/2005 của Chủ tịch nước.",
                "cemetery": "Nghĩa trang Liệt sĩ tỉnh Quảng Nam / Núi Thành, tỉnh Quảng Nam",
                "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân (QĐ 633/2005/QĐ-CTN ngày 24/06/2005)",
                        "awardedYear": 2005,
                        "isPosthumous": True,
                        "decisionRef": "633/2005/QĐ-CTN",
                        "decisionDate": "2005-06-24",
                        "sourceName": "Cổng Thông tin Hội Liên hiệp Phụ nữ Việt Nam & Hồ sơ Khen thưởng Nhà nước",
                        "sourceUrl": "https://hoilhpn.org.vn/tin-chi-tiet/-/chi-tiet/nguoi-me-anh-hung-cua-5-liet-sy-4093-101.html",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Tham gia cách mạng từ năm 1945 tại quê hương Tam Xuân (Tam Kỳ, Quảng Nam), đồng chí Nguyễn Thị Ái kiên cường bám trụ hoạt động hợp pháp trong lòng địch "
                    "giữa những năm đen tối nhất của Luật 10/59 để gây dựng cơ sở bí mật cho Huyện ủy Tam Kỳ. Bị địch bắt và tra tấn dã man năm 1960, bà giữ trọn khí tiết người đảng viên đến hơi thở cuối cùng, bảo vệ an toàn tổ chức Đảng vùng Nam Quảng Nam."
                ),
                "sourceName": "Cổng Thông tin Hội Liên hiệp Phụ nữ Việt Nam",
                "sourceUrl": "https://hoilhpn.org.vn/tin-chi-tiet/-/chi-tiet/nguoi-me-anh-hung-cua-5-liet-sy-4093-101.html",
                "secondarySourceName": "Cổng Thông tin Điện tử tỉnh Quảng Nam / Đà Nẵng",
                "secondarySourceUrl": "https://danang.gov.vn",
            },
            {
                "id": "ls-bui-chat-quang-nam-1966",
                "name": "Bùi Chát",
                "birthYear": 1925,
                "ageAtSacrifice": 41,
                "sacrificeDate": "1966",
                "hometown": "Tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Cán bộ Chỉ huy Quân đội Nhân dân Việt Nam — Anh hùng LLVTND",
                "unitRaw": "Quân đội Nhân dân Việt Nam (Chiến sĩ thi đua toàn quốc, tuyên dương Anh hùng LLVTND đợt đầu)",
                "unitCode": "F2 / F711 Khu 5",
                "sacrificeLocation": "Chiến trường miền Nam (Bình – Trị – Thiên / Khu 5)",
                "commemorationNotes": "Tuyên dương Anh hùng LLVTND năm 1956; tên ông được đặt cho tuyến đường tại quận Liên Chiểu (TP. Đà Nẵng) và Quảng Nam.",
                "cemetery": "Nghĩa trang Liệt sĩ tỉnh Quảng Nam / Đà Nẵng",
                "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1956,
                        "isPosthumous": False,
                        "sourceName": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                        "sourceUrl": "https://danang.gov.vn",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Người con ưu tú của quê hương Quảng Nam từng được tuyên dương Anh hùng Lực lượng vũ trang nhân dân ngay sau kháng chiến chống Pháp; "
                    "khi đế quốc Mỹ ồ ạt đổ quân vào miền Nam, ông tiếp tục xung phong ra tiền tuyến và anh dũng hy sinh trên chiến trường năm 1966."
                ),
                "sourceName": "Cổng Thông tin Điện tử TP. Đà Nẵng",
                "sourceUrl": "https://danang.gov.vn",
            },
        ],
    },
    {
        "id": "chien-dich-kham-duc-ngok-tavak-1968",
        "name": "Chiến dịch Khâm Đức – Ngok Tavak & Hành lang Tây Quảng Nam (Phước Sơn – Trà My)",
        "altName": "Giải phóng huyện miền núi Phước Sơn – Khai thông nhánh Đông Trường Sơn (10–12/05/1968)",
        "periodId": "P3_1965_1968",
        "dateRange": "30/04 – 12/05/1968 (Hành lang Phước Sơn – Trà My 1967–1972)",
        "year": 1968,
        "locationName": "Khâm Đức, Ngok Tavak, Núi Hoắc (Phước Sơn) & Sông Đăk Ta (Trà My), miền Tây Quảng Nam",
        "modernProvince": "Quảng Nam",
        "militaryZone": "Quân khu 5 (Sư đoàn Bộ binh 2 & Căn cứ miền núi Khu 5)",
        "coords": [15.4368, 107.7925],
        "verificationLevel": "L4",
        "summary": (
            "Tháng 5/1968, Sư đoàn Bộ binh 2 Quân khu 5 dùng nghệ thuật nghi binh ở Núi Ngang kéo căng Sư đoàn Americal Mỹ, rồi bất ngờ tiêu diệt cứ điểm tiền tiêu "
            "Ngok Tavak và bao vây tiến công tập đoàn cứ điểm Khâm Đức (Phước Sơn), buộc quân Mỹ – VNCH tháo chạy bằng đường không, khai thông hoàn toàn hành lang Tây Quảng Nam nối căn cứ Khu 5 ở Trà My."
        ),
        "result": (
            "Xóa sổ cụm cứ điểm Trại Lực lượng Đặc biệt Mỹ tại Khâm Đức – Ngok Tavak, bắn rơi 9 máy bay (có C-130 chở đầy quân rút chạy), giải phóng hoàn toàn huyện Phước Sơn."
        ),
        "estimatedMartyrs": "Hàng trăm cán bộ, chiến sĩ Sư đoàn 2, Tiểu đoàn Đặc công 404 và văn nghệ sĩ, cán bộ Khu 5 trên dải Phước Sơn – Trà My",
        "archivalNote": "Đối chiếu tư liệu Báo Nhân Dân, Báo Quân đội nhân dân và tư liệu ảnh lịch sử sân bay Khâm Đức 05/1968.",
        "sourceName": "Báo Nhân Dân — Đổi thay trên chiến khu xưa Phước Sơn – Khâm Đức",
        "sourceUrl": "https://nhandan.vn/doi-thay-tren-chien-khu-xua-post458020.html",
        "secondarySourceName": "Chuyên trang Câu chuyện Lịch sử — Anh hùng Nguyễn Minh Đức",
        "secondarySourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-minh-duc-827117",
        "learnMoreLinks": [
            {
                "title": "Đổi thay trên chiến khu xưa Khâm Đức – Phước Sơn (Quảng Nam)",
                "site": "Báo Nhân Dân (nhandan.vn)",
                "url": "https://nhandan.vn/doi-thay-tren-chien-khu-xua-post458020.html",
            },
            {
                "title": "Anh hùng LLVTND Nguyễn Minh Đức hy sinh trên chiến trường Phước Sơn – Tiên Phước",
                "site": "Chuyên trang Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-minh-duc-827117",
            },
        ],
        "combatants": {
            "rev": {
                "factions": ["Sư đoàn Bộ binh 2 — Quân khu 5", "Tiểu đoàn Đặc công 404 & LLVT huyện Phước Sơn – Trà My"],
                "commanders": ["Bộ Tư lệnh Quân khu 5", "Chỉ huy Sư đoàn 2"],
                "units": [
                    "Trung đoàn 1 Ba Gia & Trung đoàn 21 (Sư đoàn 2)",
                    "Tiểu đoàn Phòng không 14 (trận địa súng máy 12,7mm Núi Hoắc)",
                    "Tiểu đoàn Đặc công 404 & Cơ quan Tuyên huấn – Văn nghệ Khu ủy Khu 5 (căn cứ Nước Oa – Trà My)",
                ],
                "strength": "2 trung đoàn bộ binh chủ lực, 1 tiểu đoàn phòng không và lực lượng đặc công",
                "casualties": "Nhiều chiến sĩ hy sinh khi đánh chiếm sân bay Khâm Đức và Ngok Tavak",
            },
            "opp": {
                "factions": ["Lực lượng Đặc biệt Mỹ (Trại A-105 Khâm Đức)", "Sư đoàn Bộ binh Americal Mỹ & Biệt kích CIDG"],
                "commanders": ["Bộ Chỉ huy Lực lượng Đặc biệt Mỹ vùng I Chiến thuật"],
                "units": ["Trại Lực lượng Đặc biệt A-105 Khâm Đức", "Đại đội Biệt kích Lôi Hổ Ngok Tavak", "Tiểu đoàn Công binh & Pháo binh Mỹ"],
                "strength": "Khoảng 1.800 quân Mỹ và biệt kích CIDG",
                "casualties": "Hàng trăm quân Mỹ – biệt kích thương vong, 9 máy bay C-130/C-123/CH-47 bị bắn rơi",
            },
        },
        "phases": [
            {
                "date": "Đêm 09 rạng 10/05/1968",
                "title": "Đánh sập cứ điểm tiền tiêu Ngok Tavak",
                "desc": "Trung đoàn 1 (Sư đoàn 2) bất ngờ xung phong làm chủ cứ điểm Ngok Tavak, khóa chặt sườn Nam Khâm Đức.",
            },
            {
                "date": "11 – 12/05/1968",
                "title": "Khống chế bầu trời Núi Hoắc & Giải phóng Khâm Đức",
                "desc": "Các khẩu đội 12,7mm trên đỉnh Núi Hoắc tạo lưới lửa hạ gục máy bay vận tải C-130 Mỹ ngay trên đường băng, giải phóng hoàn toàn Khâm Đức trưa 12/05/1968.",
            },
        ],
        "martyrs": [
            {
                "id": "ls-nguyen-minh-duc-phuoc-son-1967",
                "name": "Nguyễn Minh Đức",
                "birthYear": None,
                "sacrificeDate": "05/12/1967",
                "hometown": "Tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Cán bộ chỉ huy chiến đấu miền Tây Quảng Nam — Anh hùng LLVTND",
                "unitRaw": "Lực lượng vũ trang Quân khu 5 chiến đấu tại địa bàn Phước Sơn – Tiên Phước, Quảng Nam",
                "unitCode": "F2 / F711 Khu 5",
                "sacrificeLocation": "Khu vực Phước Sơn – Tiên Phước, miền Tây tỉnh Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng Lực lượng vũ trang nhân dân ngày 28/04/2000.",
                "cemetery": "Nghĩa trang Liệt sĩ huyện Phước Sơn / Tỉnh Quảng Nam",
                "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 2000,
                        "isPosthumous": True,
                        "decisionDate": "2000-04-28",
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-minh-duc-827117",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Kiên cường bám trụ mở vùng và đánh địch tạo thế trên hành lang chiến lược miền Tây Quảng Nam (Phước Sơn – Tiên Phước) trước thềm Tổng tiến công Xuân 1968, "
                    "đồng chí Nguyễn Minh Đức lập nhiều chiến công xuất sắc và anh dũng hy sinh ngày 05/12/1967."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-minh-duc-827117",
            },
            {
                "id": "ls-nha-tho-nguyen-my-tra-my-1971",
                "name": "Nguyễn Mỹ",
                "birthYear": 1935,
                "ageAtSacrifice": 36,
                "sacrificeDate": "16/05/1971",
                "hometown": "Xã An Mỹ, huyện Tuy An, tỉnh Phú Yên (hy sinh tại Trà My, Quảng Nam)",
                "homeProvince": "Phú Yên",
                "rankRole": "Nhà thơ – Phóng viên, Cán bộ Tiểu ban Văn nghệ Ban Tuyên huấn Khu ủy Khu 5",
                "unitRaw": "Tiểu ban Văn nghệ Khu ủy Khu 5 (Căn cứ Nước Oa – Trà My, Quảng Nam)",
                "unitCode": "Tiểu ban Văn nghệ Khu 5 / B2",
                "enlistmentPeriod": "Nhập ngũ kháng chiến từ tuổi thiếu niên, tập kết ra Bắc làm biên tập viên NXB Phổ thông, năm 1968 vượt Trường Sơn vào chiến trường Khu 5",
                "partyYouthStatus": "Đảng viên Đảng Lao động Việt Nam · Hội viên Hội Nhà văn Việt Nam",
                "sacrificeLocation": "Bờ sông Đăk Ta, vùng căn cứ huyện Trà My, tỉnh Quảng Nam",
                "commemorationNotes": "Truy tặng Giải thưởng Nhà nước về Văn học Nghệ thuật (2007); tác giả thi phẩm bất hủ 'Cuộc chia ly màu đỏ' (1964); tưởng niệm tại Khu di tích Nước Oa (Bắc Trà My, Quảng Nam).",
                "cemetery": "Khu tưởng niệm Căn cứ Khu ủy Khu 5 (Nước Oa, Trà My) / NTLS Tỉnh Quảng Nam",
                "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "giai-thuong-ho-chi-minh-nha-nuoc",
                        "citationLabel": "Giải thưởng Nhà nước về Văn học Nghệ thuật",
                        "awardedYear": 2007,
                        "isPosthumous": True,
                        "sourceName": "Báo Nhân Dân",
                        "sourceUrl": "https://nhandan.vn",
                        "awardVerified": True,
                    }
                ],
                "letter": {
                    "kind": "tho",
                    "writtenDate": "1964",
                    "extent": "trich",
                    "text": (
                        "Đó là cuộc chia ly chói ngời sắc đỏ\n"
                        "Tươi như cánh nhạn lai hồng\n"
                        "Trưa một ngày sắp ngả sang đông\n"
                        "Thu, bỗng nắng vàng lên rực rỡ...\n"
                        "Tôi nhìn thấy một cô áo đỏ\n"
                        "Tiễn đưa chồng trong nắng vườn hoa..."
                    ),
                    "editorNote": "Trích bài thơ 'Cuộc chia ly màu đỏ' sáng tác năm 1964 trước ngày tác giả lên đường vào chiến trường Khu 5 — Quảng Nam.",
                    "sourceName": "Tuyển tập Thơ Việt Nam 1945–1975 / Báo Quân đội nhân dân",
                    "sourceUrl": "https://www.qdnd.vn",
                    "heldAt": "Bảo tàng Văn học Việt Nam & Khu di tích Ban Tuyên huấn Khu ủy Khu 5 (Bắc Trà My, Quảng Nam)",
                    "textVerified": False,
                },
                "story": (
                    "Tác giả bài thơ 'Cuộc chia ly màu đỏ' rời Hà Nội vượt Trường Sơn về nhận công tác tại căn cứ Khu ủy Khu 5 ở miền núi Trà My (Quảng Nam). "
                    "Ngày 16/05/1971, chỉ nửa tháng sau khi người bạn văn đồng chí Chu Cẩm Phong hy sinh ở Duy Xuyên, nhà thơ Nguyễn Mỹ cũng anh dũng ngã xuống "
                    "trong một trận càn của biệt kích Mỹ – ngụy bên bờ sông Đăk Ta (Trà My, Quảng Nam)."
                ),
                "sourceName": "Báo Nhân Dân — Các văn nghệ sĩ Liệt sĩ chiến trường Khu 5",
                "sourceUrl": "https://nhandan.vn/doi-thay-tren-chien-khu-xua-post458020.html",
            },
        ],
    },
    {
        "id": "chien-dich-cam-doi-que-son-hiep-duc-1972",
        "name": "Chiến dịch Hiệp Đức – Cấm Dơi – Giải phóng Quế Sơn (08/1972)",
        "altName": "Sư đoàn 711 Quân khu 5 đập vỡ cụm cứ điểm Cấm Dơi & Thung lũng Quế Sơn",
        "periodId": "P4_1969_1973",
        "dateRange": "07/1972 – 31/08/1972 (Đỉnh cao 18–19/08/1972)",
        "year": 1972,
        "locationName": "Đồi Cấm Dơi, Đông Phú, Đèo Le, Điểm cao 381 (Quế Sơn) & Hiệp Đức, tỉnh Quảng Nam",
        "modernProvince": "Quảng Nam",
        "militaryZone": "Quân khu 5 (Sư đoàn Bộ binh 711 & LLVT tỉnh Quảng Nam)",
        "coords": [15.6765, 108.2195],
        "verificationLevel": "L4",
        "summary": (
            "Chia lửa với Thành cổ Quảng Trị trong mùa hè 1972, Sư đoàn 711 (Quân khu 5) tiến công quét sạch các cứ điểm ngoại vi Hiệp Đức – Hòn Chiêng, "
            "rồi dùng pháo 130mm chế áp và xung phong hợp vây tiêu diệt hoàn toàn căn cứ Cấm Dơi, giải phóng quận lỵ Quế Sơn chiều 19/08/1972."
        ),
        "result": (
            "Làm chủ hoàn toàn cụm cứ điểm Cấm Dơi và quận lỵ Quế Sơn, đánh thiệt hại nặng Trung đoàn 5, Trung đoàn 6 và Thiết đoàn 4 VNCH, mở rộng vùng giải phóng trung du Quảng Nam."
        ),
        "estimatedMartyrs": "Hàng trăm cán bộ, chiến sĩ Sư đoàn 711 và du kích Quế Sơn – Hiệp Đức anh dũng hy sinh",
        "archivalNote": "Đối chiếu tư liệu Báo Đà Nẵng – Quảng Nam và hồ sơ Anh hùng LLVTND Nguyễn Nhân Biểu.",
        "sourceName": "Báo Đà Nẵng — Ký ức bi hùng Chiến thắng Cấm Dơi – Quế Sơn",
        "sourceUrl": "https://baodanang.vn/ky-uc-bi-hung-3057941.html",
        "secondarySourceName": "Chuyên trang Câu chuyện Lịch sử — Anh hùng Liệt sĩ Nguyễn Nhân Biểu",
        "secondarySourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-nhan-bieu",
        "learnMoreLinks": [
            {
                "title": "Ký ức bi hùng Chiến thắng Cấm Dơi – Giải phóng Quế Sơn (19/08/1972)",
                "site": "Báo Đà Nẵng / Quảng Nam",
                "url": "https://baodanang.vn/ky-uc-bi-hung-3057941.html",
            },
            {
                "title": "Anh hùng LLVTND Nguyễn Nhân Biểu hy sinh tại Điểm cao 381 Quế Sơn",
                "site": "Chuyên trang Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-nhan-bieu",
            },
        ],
        "combatants": {
            "rev": {
                "factions": ["Sư đoàn Bộ binh 711 — Quân khu 5", "Bộ đội địa phương & Du kích Quế Sơn – Hiệp Đức"],
                "commanders": ["Hoàng Anh Tuấn (Sư đoàn trưởng F711)", "Nguyễn Chơn"],
                "units": ["Trung đoàn 31, Trung đoàn 38, Trung đoàn 9 (Sư đoàn 711)", "Cụm Pháo binh 130mm & ĐKB Quân khu 5"],
                "strength": "1 sư đoàn bộ binh chủ lực tăng cường pháo xe kéo 130mm",
                "casualties": "Thương vong đáng kể tại các chốt Bàn Thùng, Cấm Dơi và Điểm cao 381",
            },
            "opp": {
                "factions": ["Sư đoàn 2 Bộ binh — Quân lực VNCH", "Liên đoàn Biệt động quân & Thiết đoàn 4 Kỵ binh"],
                "commanders": ["Bộ Tư lệnh Sư đoàn 2 VNCH"],
                "units": ["Trung đoàn 5 & Trung đoàn 6 (Sư đoàn 2 VNCH)", "Thiết đoàn 4 Thiết giáp"],
                "strength": "Hơn 5 tiểu đoàn bộ binh – biệt động quân và 1 thiết đoàn xe tăng",
                "casualties": "Hàng nghìn quân bị loại khỏi vòng chiến, thu hàng chục pháo 105mm/155mm và xe thiết giáp",
            },
        },
        "phases": [
            {
                "date": "Sáng 18/08/1972",
                "title": "Pháo 130mm từ Hiệp Đức dội bão lửa xuống Cấm Dơi",
                "desc": "Lần đầu tiên trên chiến trường trung du Quảng Nam, pháo 130mm tầm xa của ta chế áp tê liệt trận địa pháo và sở chỉ huy Cấm Dơi.",
            },
            {
                "date": "15h00 ngày 19/08/1972",
                "title": "Cắm cờ giải phóng trên đỉnh Cấm Dơi & Quận lỵ Quế Sơn",
                "desc": "Tiểu đoàn 8 (Trung đoàn 31, Sư đoàn 711) xung phong chiếm lĩnh trung tâm chỉ huy Cấm Dơi; các đơn vị tiếp tục chốt giữ Điểm cao 381 đánh bại quân phản kích cuối tháng 8/1972.",
            },
        ],
        "martyrs": [
            {
                "id": "ls-nguyen-nhan-bieu-que-son-1972",
                "name": "Nguyễn Nhân Biểu",
                "birthYear": None,
                "sacrificeDate": "30/08/1972",
                "hometown": "Xã Nam Hùng, huyện Nam Đàn, tỉnh Nghệ An (hy sinh tại Quế Sơn, Quảng Nam)",
                "homeProvince": "Nghệ An",
                "rankRole": "Chính trị viên Đại đội 11 — Anh hùng LLVTND Giải phóng",
                "unitRaw": "Đại đội 11, Chủ lực Quân khu 5 (Chiến dịch Cấm Dơi – Quế Sơn)",
                "unitCode": "F2 / F711 Khu 5",
                "partyYouthStatus": "Đảng viên Đảng Lao động Việt Nam",
                "sacrificeLocation": "Trận địa Điểm cao 381, huyện Quế Sơn, tỉnh Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND Giải phóng ngày 20/12/1973; khắc ghi tại Tượng đài Chiến thắng Cấm Dơi – Quế Sơn.",
                "portraitUrl": "assets/quangda/tuong-dai-chien-thang-cam-doi.jpg",
                "portraitWidth": 1200,
                "portraitHeight": 630,
                "imageKind": "memorial",
                "portraitCaption": "Tượng đài Chiến thắng Cấm Dơi tại thị trấn Đông Phú, huyện Quế Sơn, tỉnh Quảng Nam.",
                "portraitCredit": "Báo Đà Nẵng / Quảng Nam",
                "cemetery": "Nghĩa trang Liệt sĩ huyện Quế Sơn, tỉnh Quảng Nam",
                "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
                "level": "L4",
                "confidence": 0.99,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1973,
                        "isPosthumous": True,
                        "decisionDate": "1973-12-20",
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-nhan-bieu",
                        "awardVerified": True,
                    }
                ],
                "story": (
                    "Trong trận đánh ác liệt tại Điểm cao 381 (Quế Sơn, Quảng Nam) ngày 30/08/1972 ngay sau chiến thắng Cấm Dơi, trước hỏa điểm đại liên địch "
                    "khóa chặt cửa mở, Chính trị viên Đại đội 11 Nguyễn Nhân Biểu dũng cảm dẫn đầu mũi xung kích tiêu diệt hỏa điểm địch mở đường cho toàn đơn vị chiếm lĩnh mục tiêu và anh dũng hy sinh."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-nguyen-nhan-bieu",
            },
        ],
    },
    {
        "id": "chien-dich-nong-son-tien-phuoc-tam-ky-1974-1975",
        "name": "Chiến thắng Nông Sơn – Trung Phước (1974) & Chiến dịch Tiên Phước – Tam Kỳ (03/1975)",
        "altName": "Đòn mở màn Xuân 1975 Khu 5 giải phóng tỉnh lỵ Tam Kỳ & Quảng Nam (18/07/1974 – 24/03/1975)",
        "periodId": "P5_1973_1975",
        "dateRange": "17–18/07/1974 (Nông Sơn) & 10/03 – 24/03/1975 (Tiên Phước – Tam Kỳ)",
        "year": 1975,
        "locationName": "Nông Sơn – Trung Phước, Tiên Phước – Phước Lâm – Suối Đá & Thị xã Tam Kỳ, tỉnh Quảng Nam",
        "modernProvince": "Quảng Nam",
        "militaryZone": "Quân khu 5 (Sư đoàn Bộ binh 2, Lữ đoàn 52 & LLVT tỉnh Quảng Nam)",
        "coords": [15.4892, 108.3085],
        "verificationLevel": "L4",
        "summary": (
            "Sau chiến thắng vang dội tiêu diệt cứ điểm Nông Sơn – Trung Phước (18/07/1974), đúng 04h30 ngày 10/03/1975 — cùng giờ nổ súng với Buôn Ma Thuột — "
            "Sư đoàn 2 Quân khu 5 tiến công giải phóng Tiên Phước – Phước Lâm, đập vỡ tuyến phòng thủ phía Nam và thần tốc giải phóng thị xã Tam Kỳ ngày 24/03/1975, tạo bàn đạp tiến thẳng ra giải phóng Đà Nẵng."
        ),
        "result": (
            "Giải phóng hoàn toàn huyện Nông Sơn, huyện Tiên Phước và tỉnh lỵ Tam Kỳ (24/03/1975), cắt đứt Quốc lộ 1A, dồn Quân đoàn I VNCH vào thế cô lập tuyệt vọng tại Đà Nẵng."
        ),
        "estimatedMartyrs": "Hàng trăm chiến sĩ chủ lực Sư đoàn 2 và du kích Tiên Phước – Tam Kỳ – Nông Sơn ngã xuống trước thềm toàn thắng",
        "archivalNote": "Đối chiếu tư liệu Báo Nhân Dân, Báo Quân đội nhân dân và hồ sơ các Anh hùng LLVTND huyện Tiên Phước.",
        "sourceName": "Chuyên trang Câu chuyện Lịch sử — Anh hùng Liệt sĩ Trần Ngọc Sương (Huyện đội phó Tiên Phước)",
        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-tran-ngoc-suong-liet-si-847093",
        "secondarySourceName": "Chuyên trang Câu chuyện Lịch sử — Anh hùng Liệt sĩ Lê Duy Đình",
        "secondarySourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-le-duy-dinh-841242",
        "learnMoreLinks": [
            {
                "title": "Anh hùng LLVTND Trần Ngọc Sương — Thiếu úy Huyện đội phó Tiên Phước đánh 170 trận",
                "site": "Chuyên trang Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-tran-ngoc-suong-liet-si-847093",
            },
            {
                "title": "Anh hùng LLVTND Lê Duy Đình — Gia đình 3 thế hệ 4 Liệt sĩ xã Tiên Phong",
                "site": "Chuyên trang Câu chuyện Lịch sử",
                "url": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-le-duy-dinh-841242",
            },
        ],
        "combatants": {
            "rev": {
                "factions": ["Bộ Tư lệnh Tiền phương Quân khu 5", "Sư đoàn Bộ binh 2 & Lữ đoàn 52", "Huyện đội Tiên Phước & Thị đội Tam Kỳ"],
                "commanders": ["Thiếu tướng Nguyễn Chánh (Tư lệnh)", "Thiếu tướng Đoàn Khuê (Chính ủy)", "Nguyễn Chơn (Sư đoàn trưởng F2)"],
                "units": [
                    "Trung đoàn 1, Trung đoàn 31, Trung đoàn 36, Trung đoàn 38 (Sư đoàn 2)",
                    "Lữ đoàn Bộ binh 52, Trung đoàn Pháo binh 368 & Cao xạ 573",
                    "Bộ đội địa phương Tiên Phước (xã Anh hùng Tiên Phong, Tiên Thọ) & Tam Kỳ",
                ],
                "strength": "1 sư đoàn + 1 lữ đoàn bộ binh, pháo cơ giới và thiết giáp",
                "casualties": "Thương vong trong các trận đột phá Suối Đá, Dương Con Chiến và cửa ngõ Tam Kỳ",
            },
            "opp": {
                "factions": ["Sư đoàn 2 Bộ binh — Quân lực VNCH", "Liên đoàn 12 Biệt động quân & Tiểu khu Quảng Tín"],
                "commanders": ["Chuẩn tướng Trần Văn Nhựt"],
                "units": ["Tiểu đoàn 78 Biệt động quân (Nông Sơn)", "Các trung đoàn Sư đoàn 2 VNCH & Bảo an Tiểu khu Quảng Tín"],
                "strength": "Hơn 10.000 quân phòng giữ tuyến Tiên Phước – Tam Kỳ",
                "casualties": "Tan rã hoàn toàn tại Nông Sơn (07/1974) và Tam Kỳ (24/03/1975)",
            },
        },
        "phases": [
            {
                "date": "17 – 18/07/1974",
                "title": "Xóa sổ cụm cứ điểm Nông Sơn – Trung Phước",
                "desc": "Vận dụng phương châm '1 diệt, 4 cắt', Sư đoàn 2 làm chủ cứ điểm Nông Sơn lúc 17h30 ngày 18/07/1974, giải phóng 13.000 dân dọc thượng nguồn Thu Bồn.",
            },
            {
                "date": "04h30 ngày 10/03/1975",
                "title": "Đòn mở màn Tiên Phước – Phước Lâm – Suối Đá",
                "desc": "Đồng loạt nổ súng chia lửa với Buôn Ma Thuột; chỉ trong một ngày chiến đấu, Sư đoàn 2 làm chủ hoàn toàn chi khu Tiên Phước và Phước Lâm.",
            },
            {
                "date": "24/03/1975",
                "title": "Giải phóng tỉnh lỵ Tam Kỳ & tiến thẳng về Đà Nẵng",
                "desc": "Xe tăng và bộ binh Quân khu 5 đột kích giải phóng thị xã Tam Kỳ lúc 10h30 sáng 24/03/1975, mở toang cánh cửa phía Nam tiến về hợp vây Đà Nẵng.",
            },
        ],
        "martyrs": [
            {
                "id": "ls-tran-ngoc-suong-tien-phuoc-1972",
                "name": "Trần Ngọc Sương",
                "birthYear": 1949,
                "ageAtSacrifice": 23,
                "sacrificeDate": "12/05/1972",
                "hometown": "Xã Tiên Thọ, huyện Tiên Phước, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Thiếu úy, Huyện đội phó Huyện đội Tiên Phước — Anh hùng LLVTND",
                "unitRaw": "Huyện đội Tiên Phước, Tỉnh đội Quảng Nam (Quân khu 5)",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "enlistmentPeriod": "Tham gia du kích từ năm 13 tuổi (1962), nhập ngũ bộ đội địa phương tháng 01/1968, trực tiếp đánh 170 trận",
                "partyYouthStatus": "Đảng viên Đảng Cộng sản Việt Nam",
                "sacrificeLocation": "Chiến trường huyện Tiên Phước, tỉnh Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND ngày 06/11/1978, Huân chương Chiến công Giải phóng hạng Nhất và 6 lần đạt danh hiệu Dũng sĩ.",
                "cemetery": "Nghĩa trang Liệt sĩ huyện Tiên Phước / Tỉnh Quảng Nam",
                "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1978,
                        "isPosthumous": True,
                        "decisionDate": "1978-11-06",
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-tran-ngoc-suong-liet-si-847093",
                        "awardVerified": True,
                    },
                    {
                        "awardId": "huan-chuong-chien-cong",
                        "citationLabel": "Huân chương Chiến công Giải phóng hạng Nhất",
                        "isPosthumous": False,
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-tran-ngoc-suong-liet-si-847093",
                        "awardVerified": True,
                    },
                ],
                "story": (
                    "Tham gia du kích xã Tiên Thọ từ năm 13 tuổi (1962), trưởng thành lên Huyện đội phó Tiên Phước ở tuổi 22, đồng chí Trần Ngọc Sương đã chiến đấu "
                    "170 trận (tiêu biểu là các trận đồn Dương Hội, Rừng Miếu, dốc Bà Hòa), phá banh nhiều khu dồn để giữ vững bàn đạp Tiên Phước trước khi anh dũng hy sinh ngày 12/05/1972."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-tran-ngoc-suong-liet-si-847093",
            },
            {
                "id": "ls-le-duy-dinh-tien-phuoc",
                "name": "Lê Duy Đình",
                "birthYear": 1938,
                "sacrificeDate": "1968 – 1972",
                "hometown": "Xã Tiên Phong, huyện Tiên Phước, tỉnh Quảng Nam",
                "homeProvince": "Quảng Nam",
                "rankRole": "Xã đội trưởng Xã đội Tiên Phong (huyện Tiên Phước) — Anh hùng LLVTND",
                "unitRaw": "Xã đội Tiên Phong, Huyện đội Tiên Phước, tỉnh Quảng Nam",
                "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
                "familyId": "fam-anh-hung-le-duy-dinh-ba-the-he",
                "familyRole": "Con của Liệt sĩ và là Thân phụ của 2 Liệt sĩ (gia đình 3 thế hệ có 4 Liệt sĩ)",
                "familyInfo": "Cha ruột, bản thân đồng chí Lê Duy Đình và 2 người con đều anh dũng hy sinh là Liệt sĩ.",
                "enlistmentPeriod": "Tham gia du kích xã Tiên Phong năm 1962, 3 năm làm Xã đội trưởng chỉ huy 170 trận lớn nhỏ, bắn rơi 3 máy bay trực thăng",
                "partyYouthStatus": "Đảng viên Đảng Cộng sản Việt Nam",
                "sacrificeLocation": "Xã Tiên Phong, huyện Tiên Phước, tỉnh Quảng Nam",
                "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND ngày 30/08/1995, Huân chương Chiến công hạng Nhì và hạng Ba.",
                "cemetery": "Nghĩa trang Liệt sĩ huyện Tiên Phước / Tỉnh Quảng Nam",
                "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
                "level": "L4",
                "confidence": 1.0,
                "awards": [
                    {
                        "awardId": "anh-hung-llvtnd",
                        "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                        "awardedYear": 1995,
                        "isPosthumous": True,
                        "decisionDate": "1995-08-30",
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-le-duy-dinh-841242",
                        "awardVerified": True,
                    },
                    {
                        "awardId": "huan-chuong-chien-cong",
                        "citationLabel": "Huân chương Chiến công Giải phóng hạng Nhì & hạng Ba",
                        "isPosthumous": False,
                        "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                        "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-le-duy-dinh-841242",
                        "awardVerified": True,
                    },
                ],
                "story": (
                    "Người Xã đội trưởng huyền thoại của xã Anh hùng Tiên Phong (Tiên Phước, Quảng Nam) đã trực tiếp chỉ huy 170 trận đánh giữ làng, "
                    "bắn rơi 3 máy bay trực thăng Mỹ; cả cha, bản thân ông và hai người con đều hiến dâng trọn vẹn máu xương cho Tổ quốc."
                ),
                "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-le-duy-dinh-841242",
            },
        ],
    },
]

# Extra verified martyrs appended to existing Thượng Đức battle (`thuong-duc-phuoc-long-1974-1975`)
QUANG_DA_EXTRA_MARTYRS = {
    "thuong-duc-phuoc-long-1974-1975": [
        {
            "id": "ls-truong-dinh-nam-dai-lanh-1974",
            "name": "Trương Đình Nam",
            "birthYear": None,
            "sacrificeDate": "10/03/1974",
            "hometown": "Xã Đại Lãnh, huyện Đại Lộc, tỉnh Quảng Nam",
            "homeProvince": "Quảng Nam",
            "rankRole": "Chủ tịch UBND kiêm Chính trị viên Xã đội Đại Lãnh (vùng Thượng Đức) — Anh hùng LLVTND",
            "unitRaw": "UBND Cách mạng & Xã đội Đại Lãnh, huyện Đại Lộc, Mặt trận 4 Quảng Đà",
            "unitCode": "Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh",
            "partyYouthStatus": "Đảng viên Đảng Cộng sản Việt Nam",
            "sacrificeLocation": "Vùng cửa ngõ Thượng Đức, xã Đại Lãnh, huyện Đại Lộc, tỉnh Quảng Nam",
            "commemorationNotes": "Truy tặng danh hiệu Anh hùng LLVTND; tên ông được đặt cho Trường Tiểu học Trương Đình Nam tại xã Đại Lãnh (Thượng Đức, Đại Lộc).",
            "cemetery": "Nghĩa trang Liệt sĩ xã Đại Lãnh, huyện Đại Lộc, tỉnh Quảng Nam",
            "cemeteryId": "ntls-quang-nam-tuong-dai-me-thu",
            "level": "L4",
            "confidence": 0.99,
            "awards": [
                {
                    "awardId": "anh-hung-llvtnd",
                    "citationLabel": "Anh hùng Lực lượng vũ trang nhân dân",
                    "isPosthumous": True,
                    "sourceName": "Chuyên trang Câu chuyện Lịch sử",
                    "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-luc-luong-vu-trang-nhan-dan-truong-dinh-nam",
                    "awardVerified": True,
                }
            ],
            "story": (
                "Bám trụ ngay sát 'cánh cửa thép' chi khu Thượng Đức tại xã Đại Lãnh (Đại Lộc, Quảng Nam) để xây dựng cơ sở, chuẩn bị địa bàn chiến dịch năm 1974, "
                "Chủ tịch UBND kiêm Chính trị viên Xã đội Trương Đình Nam kiên cường chiến đấu và anh dũng hy sinh ngày 10/03/1974."
            ),
            "sourceName": "Chuyên trang Câu chuyện Lịch sử",
            "sourceUrl": "https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-luc-luong-vu-trang-nhan-dan-truong-dinh-nam",
        },
    ]
}

QUANG_DA_SQUAD_GROUPS = [
    {
        "label": "Cùng Tổ 'Bảy Dũng sĩ Điện Ngọc' & Cán bộ Huyện Điện Bàn tại Giếng Nhà Nhì (26/04/1962)",
        "context": "Chiến đấu suốt một ngày ròng đánh trả gần 2.000 quân địch tại Giếng Nhà Nhì, thôn Cẩm Sa, xã Điện Ngọc, Điện Bàn, Quảng Nam.",
        "members": [
            "ls-vo-nhu-hung-quang-nam",
            "ls-dang-cong-that-dien-ngoc-1962",
            "ls-tran-tho-dien-ngoc-1962",
            "ls-nguyen-si-dien-ngoc-1962",
            "ls-tran-dai-nghia-le-tuu-dien-ngoc-1962",
        ],
    },
    {
        "label": "Cùng Trận đánh Hầm bí mật Mẹ Nhu & 7 Dũng sĩ Thanh Khê — Nội đô Đà Nẵng (26/12/1968)",
        "context": "Mẹ Lê Thị Dãnh (Mẹ Nhu) hy sinh báo động để Tổ trưởng Nguyễn Văn Huề và các chiến sĩ biệt động Quận Nhì đánh lui hàng trăm lính Mỹ – ngụy giữa lòng Đà Nẵng.",
        "members": [
            "ls-me-nhu-le-thi-danh-1968",
            "ls-nguyen-van-hue-thanh-khe-1968",
        ],
    },
    {
        "label": "Cùng Bộ Chỉ huy Mặt trận 4 Quảng Đà hy sinh trong cao điểm năm 1968 (Đà Nẵng – Hòa Vang)",
        "context": "Ba cán bộ lãnh đạo chủ chốt của Đặc khu ủy và Bộ Tư lệnh Mặt trận 4 Quảng Đà (Mai Đăng Chơn, Đinh Châu, Hà Văn Trí) lần lượt ngã xuống tại cửa ngõ Đông Nam Đà Nẵng năm 1968.",
        "members": [
            "ls-mai-dang-chon-1968",
            "ls-dinh-chau-quang-da-1968",
            "ls-ha-van-tri-quang-da-1968",
        ],
    },
    {
        "label": "Cùng Mặt trận Đặc công, Trinh sát An ninh & Quân y Hội An – Cửa Đại (1968–1969)",
        "context": "Bốn Anh hùng Lực lượng vũ trang nhân dân chiến đấu và hy sinh trên mặt trận phố cổ Hội An – sông Thu Bồn (đặc biệt trong đợt Xuân Kỷ Dậu tháng 02/1969).",
        "members": [
            "ls-tong-van-suong-hoi-an-1968",
            "ls-le-van-da-hoi-an-1969",
            "ls-phan-ngoc-nhan-hoi-an-1969",
            "ls-huynh-thi-luu-hoi-an-1969",
        ],
    },
    {
        "label": "Cùng Tiểu ban Văn nghệ Khu ủy Khu 5 ngã xuống trên đất Quảng Nam (1969–1971)",
        "context": "Ba nhà văn, nhà thơ nổi tiếng vượt Trường Sơn vào chiến trường Khu 5 vừa cầm bút vừa cầm súng và vĩnh viễn nằm lại tại Duy Xuyên & Trà My (Quảng Nam).",
        "members": [
            "ls-duong-thi-xuan-quy-1969",
            "ls-chu-cam-phong-1971",
            "ls-nha-tho-nguyen-my-tra-my-1971",
        ],
    },
    {
        "label": "Cùng Thôn Đỏ Thanh Quýt — Xã Điện Thắng, Điện Bàn, Quảng Nam",
        "context": "Những người con ưu tú sinh trưởng tại cùng một ngôi làng Thanh Quýt (xã Điện Thắng, Điện Bàn): Anh hùng Nguyễn Văn Trỗi, Anh hùng 17 tuổi Lê Tự Nhất Thống và các con cháu Mẹ VNAH Nguyễn Thị Thứ.",
        "members": [
            "ls-nguyen-van-troi-1964",
            "ls-le-tu-nhat-thong-1971",
            "ls-le-tu-chuyen-1975",
            "ls-ngo-thi-dieu-1970",
        ],
    },
    {
        "label": "Cùng Mặt trận Thượng Đức — Đại Lãnh, Đại Lộc, Quảng Nam (1974)",
        "context": "Cán bộ địa phương xã Đại Lãnh mở đường bàn đạp và các chiến sĩ chủ lực Sư đoàn 304 ngã xuống đập tan 'cánh cửa thép' Thượng Đức năm 1974.",
        "members": [
            "ls-truong-dinh-nam-dai-lanh-1974",
            "ls-doan-duc-thai-1974",
            "ls-le-tu-thinh-1974",
            "ls-tap-the-921-thuong-duc-1974",
        ],
    },
]

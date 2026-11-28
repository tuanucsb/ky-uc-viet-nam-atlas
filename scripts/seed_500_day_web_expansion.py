#!/usr/bin/env python3
"""
Hành Trình Trở Về — 500-Day Campaign Web Research Expansion Seed Module (1954–1975).
Compiled from verified official Vietnamese press, museum, and broadcaster sources (0% Wikipedia):
  - DAY500_UNITS_SEED: 3 new canonical units (E575/K600 Quảng Đà, E209 Mũ sắt, D1 Đặc công U1 Biên Hòa)
  - DAY500_CEMETERIES_SEED: 3 new memorial cemeteries (NTLS Hà Nha – Đại Lộc, Chư Tan Kra, Đồi Xuân Sơn)
  - DAY500_FAMILIES_SEED: 3 new multi-martyr Bà Mẹ VNAH families
  - DAY500_BATTLES_SEED: 3 new verified L4 campaigns (Hang Đá Sập 1969/2026, Chư Tan Kra 1968, Sân bay Biên Hòa 1968)
  - DAY500_EXTRA_MARTYRS: 15 new verified martyrs attached to existing campaigns (total 33 new unique Liệt sĩ)
  - DAY500_SQUAD_GROUPS: 9 tight tactical & 'Nối dấu vết – Kỷ vật trở về' comrade groups
  - DAY500_MAPS_SEED (3 tactical SVGs), DAY500_VIDEOS_SEED (7 oEmbed-verified documentaries), DAY500_GALLERY_SEED (4 verified archival photos)
"""

from __future__ import annotations

DAY500_UNITS_SEED = [{'code': 'E575 Pháo binh / K600 Mặt trận 44 Quảng Đà',
  'canonical': 'Trung đoàn Pháo binh 575 (Đoàn Pháo binh 575 — Anh hùng LLVTND) & Đơn vị Thương nghiệp K600 '
               '— Mặt trận 44 Quảng Đà',
  'zone': 'Chiến trường Đặc khu Quảng Đà — Đại Lộc (Hang Đá Sập – Hà Nha, Đại Hiệp, Đại Cường), Hòa Vang '
          '(Đài kỷ niệm Cẩm Toại Tây) & Cửa ngõ Đà Nẵng',
  'aliases': ['Trung đoàn Pháo binh 575',
              'Đoàn Pháo binh 575',
              'Đơn vị Thương nghiệp K600',
              'Hang Thương nghiệp K600',
              'Mặt trận 44 Quảng Đà',
              'Huyện ủy Đại Lộc'],
  'battles': ['tran-hang-da-sap-ha-nha-dai-loc-1969',
              'vanh-dai-diet-my-hoa-vang-dai-loc-1965-1972',
              'thuong-duc-phuoc-long-1974-1975']},
 {'code': 'E209 Mũ sắt (F312 / B3)',
  'canonical': "Trung đoàn Bộ binh 209 ('Trung đoàn Mũ sắt' / Đoàn Sông Lô — Sư đoàn 312, phối thuộc Sư đoàn "
               '1 Mặt trận Tây Nguyên B3)',
  'zone': 'Mặt trận Bắc Tây Nguyên B3 (Điểm cao 995 Chư Tan Kra, Chư Tan An, Sa Thầy, Kon Tum)',
  'aliases': ['Trung đoàn 209',
              'Trung đoàn Mũ sắt',
              'Trung đoàn Mũ sắt Hà Nội',
              'Tiểu đoàn 7 E209 (K4)',
              'Tiểu đoàn 9 E209',
              'Đoàn Sông Lô',
              'Sư đoàn 1 Mặt trận B3 (Nông trường 1)'],
  'battles': ['tran-chu-tan-kra-e209-kon-tum-1968', 'dak-to-tan-canh-1972']},
 {'code': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
  'canonical': 'Tiểu đoàn 1 Đặc công U1 Biên Hòa, Đội Biệt động 238, Tỉnh ủy Biên Hòa U1 & Trung đoàn 4 – Sư '
               'đoàn 5 (Quân khu 7)',
  'zone': 'Sân bay Biên Hòa, Tổng kho Long Bình, TP. Biên Hòa, Vĩnh Cửu, Trảng Bom & Xuân Lộc (Đồng Nai – '
          'Miền Đông Nam Bộ)',
  'aliases': ['Tiểu đoàn 1 Đặc công U1',
              'Đặc công U1 Biên Hòa',
              'Đại đội 1 Đặc công U1',
              'Đội Biệt động 238 Biên Hòa',
              'Trung đoàn 4 Sư đoàn 5',
              'Trung đoàn Đồng Nai',
              'E4 F5',
              'Tiểu đoàn 1 E4 F5',
              'Tiểu đoàn 2 E4 F5',
              'Tỉnh ủy Biên Hòa U1'],
  'battles': ['tran-san-bay-bien-hoa-tet-mau-than-1968', 'tet-mau-than-1968', 'xuan-loc-ho-chi-minh-1975']}]

DAY500_CEMETERIES_SEED = [{'id': 'ntls-ha-nha-dai-loc',
  'name': 'Nghĩa trang Liệt sĩ xã Hà Nha (Nghĩa trang Liệt sĩ Đại Đồng – Đại Lộc)',
  'short_name': 'NTLS xã Hà Nha – Đại Đồng (Đại Lộc)',
  'province': 'Đà Nẵng',
  'district_commune': 'Thôn Đại Đồng, xã Hà Nha (huyện Đại Lộc, tỉnh Quảng Nam cũ), thành phố Đà Nẵng',
  'lat': 15.8519,
  'lng': 108.0108,
  'established_year': None,
  'area_ha': None,
  'total_graves': 731,
  'graves_note': 'Quy tập 731 phần mộ liệt sĩ (trong đó 206 mộ chưa xác định được danh tính, 282 mộ có một '
                 'phần thông tin); tháng 07/2026 đón nhận, tổ chức lễ truy điệu và an táng trang trọng 9 hài '
                 'cốt liệt sĩ quy tập từ Hang Đá Sập trong Chiến dịch 500 ngày đêm',
  'summary': 'Nghĩa trang liệt sĩ trọng điểm vùng thượng lưu sông Vu Gia (Đại Lộc cũ, nay thuộc xã Hà Nha, '
             'TP. Đà Nẵng), nơi yên nghỉ của hàng trăm cán bộ, chiến sĩ Mặt trận 44 Quảng Đà và địa phương — '
             'hơn 40 năm qua (từ năm 1982) được nữ cựu du kích mật Lê Thị Bốn (gia đình có 11 thân nhân là '
             "liệt sĩ) thầm lặng chăm sóc, hương khói. Trong Chiến dịch '500 ngày đêm đẩy mạnh thực hiện tìm "
             "kiếm, quy tập và xác định danh tính hài cốt liệt sĩ' năm 2026, nơi đây trở thành mái nhà chung "
             'đón 9 hài cốt liệt sĩ quy tập từ Hang Đá Sập (5 hài cốt an táng ngày 14/07/2026 và 4 hài cốt '
             'an táng ngày 31/07/2026).',
  'zones_info': 'Đài Tổ quốc ghi công · Khu phần mộ 731 liệt sĩ Mặt trận 44 Quảng Đà & huyện Đại Lộc · Khu '
                'phần mộ mới tiếp nhận 9 hài cốt liệt sĩ quy tập từ Hang Đá Sập – Hang Thương nghiệp K600 '
                '(tháng 07/2026).',
  'source_name': 'Báo Đà Nẵng — Hơn 40 năm thầm lặng trông nom nghĩa trang liệt sĩ',
  'source_url': 'https://baodanang.vn/hon-40-nam-tham-lang-trong-nom-nghia-trang-liet-si-3345802.html'},
 {'id': 'kdt-chu-tan-kra-ntls-sa-thay-kon-tum',
  'name': 'Khu Tưởng niệm Liệt sĩ Chư Tan Kra & Nghĩa trang Liệt sĩ huyện Sa Thầy (Kon Tum)',
  'short_name': 'Khu Tưởng niệm Chư Tan Kra & NTLS Sa Thầy',
  'province': 'Kon Tum',
  'district_commune': 'Chân núi Chư Tan Kra, xã Ya Xiêr & thị trấn Sa Thầy, huyện Sa Thầy, tỉnh Kon Tum',
  'lat': 14.2825,
  'lng': 108.0398,
  'established_year': 2012,
  'area_ha': 4.0,
  'total_graves': 161,
  'graves_note': 'Quy tập từ 2009–2018 hơn 170 hài cốt liệt sĩ Trung đoàn 209 hy sinh trên đỉnh Chư Tan Kra '
                 '(112 liệt sĩ chưa xác định danh tính an táng tại NTLS huyện Sa Thầy, 49 liệt sĩ tìm thấy '
                 'năm 2017–2018 an táng tại Khu Tưởng niệm Chư Tan Kra, 9 liệt sĩ được đón về quê hương).',
  'summary': 'Công trình tưởng niệm thiêng liêng do UBND TP. Hà Nội và UBND tỉnh Kon Tum đầu tư, Bộ Tư lệnh '
             'Thủ đô Hà Nội làm chủ dự án phối hợp Ban Liên lạc CCB Trung đoàn 209, khởi công đúng ngày '
             '25/03/2011 và khánh thành ngày 18/07/2012 dưới chân núi Chư Tan Kra (xã Ya Xiêr, huyện Sa '
             'Thầy). Khuôn viên rộng 4 ha mang dáng dấp đình làng Bắc Bộ lưng tựa núi Chư Tan Kra, mặt hướng '
             "về Thủ đô Hà Nội, tri ân hơn 200 chiến sĩ 'Trung đoàn Mũ sắt' Hà Nội hy sinh rạng sáng "
             '26/03/1968 cùng các anh hùng liệt sĩ Mặt trận Bắc Tây Nguyên.',
  'zones_info': 'Nhà tưởng niệm kiến trúc đình làng Bắc Bộ · Nhà bia ghi danh liệt sĩ Hà Nội – Mặt trận Bắc '
                'Kon Tum · Hai bức phù điêu trận Chư Tan Kra · Khu mộ tập thể quy tập tại Khu tưởng niệm (49 '
                'liệt sĩ) và Nghĩa trang Liệt sĩ huyện Sa Thầy (112 liệt sĩ).',
  'source_name': 'Bảo tàng Lịch sử Quốc gia — Nhớ những chuyến đi tìm đồng đội trên đỉnh Chư Tan Kra (Phần '
                 '2)',
  'source_url': 'https://baotanglichsu.vn/vi/Articles/3097/71442/nho-nhung-chuyen-dji-tim-djong-djoi-tren-djinh-chu-tan-kra-phan-2-va-het.html'},
 {'id': 'kdt-doi-xuan-son-tang-bat-ho-binh-dinh',
  'name': 'Bia Di tích Đồi Xuân Sơn & Khu Mộ tập thể 60 Liệt sĩ tại NTLS thị trấn Tăng Bạt Hổ (Hoài Ân)',
  'short_name': 'Bia Đồi Xuân Sơn & Mộ tập thể 60 Liệt sĩ Tăng Bạt Hổ',
  'province': 'Bình Định',
  'district_commune': 'Đồi Xuân Sơn (xã Ân Hữu) & Nghĩa trang Liệt sĩ thị trấn Tăng Bạt Hổ, huyện Hoài Ân, '
                      'tỉnh Bình Định',
  'lat': 14.3634,
  'lng': 108.965,
  'established_year': 2023,
  'area_ha': 2.0,
  'total_graves': 60,
  'graves_note': 'Khu mộ tập thể và Bia tưởng niệm ghi danh 60 Anh hùng Liệt sĩ (51 cán bộ, chiến sĩ Trung '
                 'đoàn 22/Sư đoàn 3 Sao Vàng và 9 cán bộ địa phương) hy sinh đêm 26 rạng 27/12/1966 tại Đồi '
                 'Xuân Sơn, được quy tập năm 2022 từ tư liệu và tọa độ cựu binh Việt – Mỹ',
  'summary': 'Khánh thành ngày 27/04/2023 với tổng vốn đầu tư hơn 14,7 tỷ đồng, công trình gồm Khu tưởng '
             'niệm chiến sĩ hy sinh tại cứ điểm Đồi Xuân Sơn (xã Ân Hữu) và Khu mộ tập thể 60 Liệt sĩ tại '
             'Nghĩa trang Liệt sĩ thị trấn Tăng Bạt Hổ (Hoài Ân) — dấu ấn nhân đạo tiêu biểu của hành trình '
             'kết nối ký ức, bản đồ và tọa độ giữa Thiếu tá cựu chiến binh Đặng Hà Thụy với các cựu binh Mỹ '
             'từng tham chiến tại Đồi Xuân Sơn tháng 12/1966.',
  'zones_info': 'Mộ tập thể 60 Liệt sĩ Đồi Xuân Sơn tại NTLS thị trấn Tăng Bạt Hổ · Bia di tích tưởng niệm '
                'trên cứ điểm Đồi Xuân Sơn (xã Ân Hữu) · Bia khắc đầy đủ họ tên 60 Liệt sĩ Trung đoàn 22 (Sư '
                'đoàn 3 Sao Vàng) và quân dân huyện Hoài Ân.',
  'source_name': 'Báo Nhân Dân — Khánh thành bia di tích và mộ tập thể các liệt sĩ hy sinh tại đồi Xuân Sơn',
  'source_url': 'https://nhandan.vn/khanh-thanh-bia-di-tich-va-mo-tap-the-cac-liet-si-hy-sinh-tai-doi-xuan-son-post750106.html'}]

DAY500_FAMILIES_SEED = [{'id': 'fam-me-tran-thi-kien-huynh-xuan-nhi-dai-loc',
  'family_name': 'Gia đình Bà Mẹ VNAH Trần Thị Kiền — Vợ chồng Anh hùng LLVTND Huỳnh Xuân Nhị & Liệt sĩ Hồ '
                 'Thị Ngoạn (Điện Bàn – Đại Lộc)',
  'matriarch_patriarch': 'Bà Mẹ Việt Nam Anh hùng Trần Thị Kiền & Vợ chồng Anh hùng LLVTND Huỳnh Xuân Nhị '
                         '(1924–1969) – Liệt sĩ Hồ Thị Ngoạn (hy sinh 1970)',
  'honor_titles': 'Bà Mẹ Việt Nam Anh hùng (truy tặng cụ Trần Thị Kiền) · Anh hùng Lực lượng vũ trang nhân '
                  'dân (truy tặng Bí thư Huyện ủy Đại Lộc Huỳnh Xuân Nhị tháng 02/2010) · 5 Bằng Tổ quốc ghi '
                  'công qua hai cuộc kháng chiến',
  'hometown': 'Xã Điện Tiến (Điện Bàn) & xã Đại Hiệp (Đại Lộc)',
  'province': 'Quảng Nam',
  'cemetery_id': 'ntls-ha-nha-dai-loc',
  'total_martyrs': 5,
  'summary': 'Đại gia đình cách mạng kiên trung có 5 tấm Bằng Tổ quốc ghi công nối tiếp suốt gần ba thập '
             'niên trên vùng đất lửa Điện Bàn – Đại Lộc (Quảng Nam): cụ bà Trần Thị Kiền được Nhà nước truy '
             'tặng danh hiệu Bà Mẹ Việt Nam Anh hùng khi 3 người con trai ruột lần lượt hy sinh trong kháng '
             'chiến chống Pháp (Hồ Công Trịnh hy sinh 14/12/1944, Hồ Công Đình hy sinh 07/09/1947, Hồ Công '
             'Chinh hy sinh 27/06/1952). Bước sang kháng chiến chống Mỹ, ngôi nhà của gia đình tại Điện Tiến '
             'là trạm giao liên có hầm bí mật dưới bụi gai găng che giấu cán bộ (năm 1960, cậu bé 8 tuổi '
             'Huỳnh Xuân Thanh chịu đòn tra tấn suốt 3 ngày vẫn đánh lừa địch bảo vệ an toàn căn hầm). Con '
             'rể cụ là Anh hùng LLVTND Huỳnh Xuân Nhị (Huỳnh Chúc, sinh 1924, Bí thư Huyện ủy Đại Lộc) hy '
             'sinh tháng 06/1969 khi chủ trì Hội nghị Huyện ủy mở rộng tại xã Đại Cường; đúng một năm sau, '
             'con gái cụ là cán bộ giao liên Quân ủy Hồ Thị Ngoạn anh dũng hy sinh ngày 15/06/1970.',
  'source_name': 'Báo Nhân Dân — Bài 2: Năm tấm Bằng Tổ quốc ghi công và ký ức căn hầm dưới bụi gai găng',
  'source_url': 'https://nhandan.vn/bai-2-nam-tam-bang-to-quoc-ghi-cong-va-ky-uc-can-ham-duoi-bui-gai-gang-post985795.html',
  'learnMoreLinks': [{'title': 'Bài 2: Năm tấm Bằng Tổ quốc ghi công và ký ức căn hầm dưới bụi gai găng',
                      'site': 'Báo Nhân Dân (nhandan.vn)',
                      'url': 'https://nhandan.vn/bai-2-nam-tam-bang-to-quoc-ghi-cong-va-ky-uc-can-ham-duoi-bui-gai-gang-post985795.html'},
                     {'title': 'Nước mắt người cha — Hồ sơ Anh hùng LLVTND Huỳnh Xuân Nhị',
                      'site': 'Báo Quân đội nhân dân Cuối tuần (ct.qdnd.vn)',
                      'url': 'https://ct.qdnd.vn/ho-so-tu-lieu/nuoc-mat-nguoi-cha-532986'},
                     {'title': 'Bài 1: Ba tháng vượt Trường Sơn và một chiều thu bên Bác Hồ',
                      'site': 'Báo Nhân Dân (nhandan.vn)',
                      'url': 'https://nhandan.vn/bai-1-ba-thang-vuot-truong-son-va-mot-chieu-thu-ben-bac-ho-post985231.html'}]},
 {'id': 'fam-me-nguyen-thi-duong-lam-thanh-nghe-an',
  'family_name': 'Gia đình Bà Mẹ VNAH Nguyễn Thị Đương — Hai anh em ruột Liệt sĩ Phạm Đình Chính & Phạm Đình '
                 'Khải (Lam Thành, Nghệ An)',
  'matriarch_patriarch': 'Bà Mẹ Việt Nam Anh hùng Nguyễn Thị Đương (1906–1987) & Cụ ông Phạm Khắc Viên (sinh '
                         '1905)',
  'honor_titles': 'Bà Mẹ Việt Nam Anh hùng (Chủ tịch nước truy tặng; lễ trao tặng tổ chức ngày 08/11/2025 '
                  'tại xã Lam Thành, tỉnh Nghệ An)',
  'hometown': 'Xã Lam Thành',
  'province': 'Nghệ An',
  'cemetery_id': 'ntls-duong-9',
  'total_martyrs': 2,
  'summary': 'Tại xã Lam Thành (tỉnh Nghệ An — vùng đất giàu truyền thống Xô Viết anh hùng với 41 Bà Mẹ '
             'VNAH), Mẹ Nguyễn Thị Đương (1906–1987) và chồng là ông Phạm Khắc Viên (sinh 1905) sinh hạ 7 '
             'người con, trong đó có 4 người tham gia kháng chiến và 2 người con trai anh dũng hy sinh trong '
             'những năm khốc liệt cuối cuộc kháng chiến chống Mỹ: người em Phạm Đình Khải (sinh 1948) hy '
             'sinh năm 1972 tại Mặt trận Đắk Tô – Tân Cảnh (Kon Tum) đến nay vẫn chưa tìm thấy phần mộ, và '
             'người anh Phạm Đình Chính (sinh 1942) hy sinh năm 1973 tại Cam Lộ (Quảng Trị).',
  'source_name': 'Báo Dân trí — Mẹ Nguyễn Thị Đương được truy tặng danh hiệu Bà mẹ Việt Nam anh hùng',
  'source_url': 'https://dantri.com.vn/lao-dong-viec-lam/me-nguyen-thi-duong-duoc-truy-tang-danh-hieu-ba-me-viet-nam-anh-hung-20251108181639686.htm',
  'secondary_source_name': 'Báo Lao Động — Truy tặng danh hiệu Bà mẹ Việt Nam anh hùng cho mẹ Nguyễn Thị '
                           'Đương',
  'secondary_source_url': 'https://laodong.vn/mat-tran/truy-tang-danh-hieu-ba-me-viet-nam-anh-hung-cho-me-nguyen-thi-duong-1606014.ldo'},
 {'id': 'fam-me-tran-thi-sang-long-an-dong-nai',
  'family_name': 'Gia đình Bà Mẹ VNAH Trần Thị Sang — Ba con trai Liệt sĩ từ Đức Huệ (Long An) đến Xuân Lộc '
                 '(Đồng Nai)',
  'matriarch_patriarch': 'Bà Mẹ Việt Nam Anh hùng Trần Thị Sang (sinh 1916) & Ông Phạm Văn Cung (Mỹ Thạnh '
                         'Đức, Đức Huệ, Long An / Bảo Vinh B, Long Khánh, Đồng Nai)',
  'honor_titles': 'Bà Mẹ Việt Nam Anh hùng (Quyết định số 394/KTCTN ngày 17/12/1994) · Huân chương Độc lập '
                  'hạng Ba (1985)',
  'hometown': 'Quê gốc xã Mỹ Thạnh Đức, huyện Đức Huệ, tỉnh Long An · Cư trú ấp Bảo Vinh B, TP. Long Khánh, '
              'tỉnh Đồng Nai',
  'province': 'Đồng Nai',
  'cemetery_id': 'ntls-dong-nai-xuan-loc',
  'total_martyrs': 3,
  'summary': 'Gia đình cách mạng kiên trung gắn liền hai tuyến lửa Đức Huệ (Long An) và Xuân Lộc – Long '
             'Khánh (Đồng Nai). Trong kháng chiến chống Mỹ, ba người con trai của Mẹ Trần Thị Sang và ông '
             'Phạm Văn Cung lần lượt xung phong cầm súng và anh dũng hy sinh khi tuổi đời chưa tròn đôi '
             'mươi: Liệt sĩ Phạm Văn Ní (1949–10/06/1965, chiến sĩ Tiểu đoàn ông Mười Xiểng), Liệt sĩ Phạm '
             'Văn Ghi (1947–01/08/1966, Bộ đội địa phương tỉnh Long An, hy sinh ở tuổi 19 trong trận càn tại '
             'quê nhà) và Liệt sĩ Phạm Văn Sĩ (1953–19/06/1971, chiến sĩ Trinh sát Đặc công Xuân Lộc, hy '
             'sinh trong ổ phục kích tại Ruộng Tre – Bảo Quang, Long Khánh). Năm 1985, gia đình được tặng '
             'Huân chương Độc lập hạng Ba; ngày 17/12/1994, Mẹ Trần Thị Sang được phong tặng danh hiệu Bà Mẹ '
             'Việt Nam Anh hùng.',
  'source_name': 'Chuyên trang Câu chuyện Lịch sử — Hồ sơ Bà Mẹ VNAH Trần Thị Sang',
  'source_url': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/me-tran-thi-sang',
  'secondary_source_name': 'Thư viện tỉnh Đồng Nai — Tuyển tập Bà mẹ Việt Nam Anh hùng đất Đồng Nai (trang '
                           '10)',
  'secondary_source_url': 'https://tailieuso.thuviendongnai.gov.vn/wp-content/uploads/2022/08/Ba-me-Viet-Nam-Anh-hung-dat-Dong-Nai.pdf'}]

DAY500_BATTLES_SEED = [{'id': 'tran-hang-da-sap-ha-nha-dai-loc-1969',
  'name': 'Trận bom Hang Đá Sập (Hà Nha – K600) & Mặt trận Đại Lộc – Quảng Đà (1969)',
  'altName': 'Hang Thương nghiệp K600 (25/04/1969) — Quy tập Chiến dịch 500 ngày đêm TP. Đà Nẵng (2026)',
  'periodId': 'P4_1969_1973',
  'dateRange': '25/04/1969 (Trận bom Hang Đá Sập) & Cao điểm bám trụ Đại Lộc – Mặt trận 44 Quảng Đà '
               '(1969–1970); Quy tập tháng 07/2026',
  'year': 1969,
  'locationName': 'Hang Đá Sập (núi Sơn Gà, thôn Lâm Tây, xã Hà Nha) & các xã Đại Hiệp, Đại Cường, huyện Đại '
                  'Lộc (nay thuộc TP. Đà Nẵng)',
  'modernProvince': 'Đà Nẵng',
  'militaryZone': 'Quân khu 5 (Mặt trận 44 Quảng Đà — Trung đoàn Pháo binh 575, Thương nghiệp K600 & Huyện '
                  'ủy Đại Lộc)',
  'coords': [15.8519, 108.0108],
  'verificationLevel': 'L4',
  'summary': 'Ven chân dãy núi Sơn Gà (thôn Lâm Tây, xã Hà Nha, huyện Đại Lộc cũ, nay thuộc TP. Đà Nẵng), '
             'Hang Đá Sập — còn gọi là Hang Thương nghiệp K600 — giữ vị trí chiến lược đặc biệt quan trọng '
             'trong kháng chiến chống Mỹ: là kho hậu cần, trạm thu mua trung chuyển lương thực, vũ khí và '
             'điểm trú quân cơ động của nhiều đơn vị chủ lực Mặt trận 44 Quảng Đà (Trung đoàn Pháo binh 575, '
             'các Trung đoàn 31, 36, 141, Vận tải 130, Bệnh xá 78 và Thương nghiệp K600). Khoảng 9 giờ sáng '
             'ngày 25/04/1969, máy bay trinh sát địch phát hiện vị trí trú quân, bắn pháo hiệu chỉ điểm để '
             'pháo binh từ Núi Lở cùng máy bay F4 trút bom hạng nặng đánh sập hệ thống vách đá, bịt kín cửa '
             'hang, vùi lấp nhiều cán bộ thương nghiệp và chiến sĩ Trung đoàn Pháo binh 575 trong lòng núi. '
             'Cùng năm 1969–1970, trên địa bàn Đại Lộc, nhiều cán bộ lãnh đạo và giao liên kiên trung như Bí '
             'thư Huyện ủy Huỳnh Xuân Nhị (tháng 06/1969) và vợ là Hồ Thị Ngoạn (15/06/1970) cũng anh dũng '
             "hy sinh. Sau hơn nửa thế kỷ, trong khuôn khổ Chiến dịch '500 ngày đêm' năm 2026, từ lá thư "
             'cung cấp manh mối của thân nhân liệt sĩ Hoàng Tiến Ngũ cùng ký ức nhân chứng cựu chiến binh '
             'Trung đoàn 575 và nữ giao liên Trần Thị Xanh, Bộ CHQS TP. Đà Nẵng đã động thổ ngày 12/07/2026, '
             'vượt rừng rà phá bom mìn còn sót lại để cất bốc, quy tập 9 hài cốt liệt sĩ cùng nhiều di vật '
             'về an táng trang trọng tại Nghĩa trang Liệt sĩ xã Hà Nha.',
  'result': 'Giữ vững hành lang hậu cần và phong trào cách mạng vùng tây bắc Quảng Đà suốt giai đoạn ác liệt '
            '1969–1970; tháng 07/2026, Bộ CHQS TP. Đà Nẵng quy tập thành công 9 hài cốt liệt sĩ từ Hang Đá '
            'Sập (đợt 1: 5 hài cốt ngày 14/07/2026; đợt 2: 4 hài cốt ngày 31/07/2026) và hoàn thành lấy mẫu '
            'ADN 144/144 nghĩa trang liệt sĩ vượt tiến độ 122 ngày.',
  'estimatedMartyrs': 'Đoàn Pháo binh 575 có hơn 800 cán bộ, chiến sĩ hy sinh suốt kháng chiến chống Mỹ; '
                      'riêng tại Hang Đá Sập đã quy tập 9 hài cốt liệt sĩ tính đến ngày 31/07/2026 (đang '
                      'tiếp tục mở rộng tìm kiếm và giám định ADN)',
  'archivalNote': 'Tổng hợp, đối chiếu trực tiếp từ Báo Điện tử Chính phủ (27/07/2026), Báo Nhân Dân, Báo '
                  'Tin tức TTXVN, Báo Quân đội nhân dân, Báo Đà Nẵng và Báo Dân trí về sự kiện 25/04/1969 và '
                  'Chiến dịch 500 ngày đêm tháng 06–10/2026.',
  'sourceName': 'Báo Điện tử Chính phủ — Hành trình đưa các anh trở về từ hang Đá Sập',
  'sourceUrl': 'https://baochinhphu.vn/hanh-trinh-dua-cac-anh-tro-ve-tu-hang-da-sap-102260727192350298.htm',
  'secondarySourceName': 'Báo Nhân Dân — Đà Nẵng tìm kiếm, quy tập hài cốt liệt sĩ tại hang Đá Sập',
  'secondarySourceUrl': 'https://nhandan.vn/da-nang-tim-kiem-quy-tap-hai-cot-liet-si-tai-hang-da-sap-post973084.html',
  'learnMoreLinks': [{'title': 'Hành trình đưa các anh trở về từ hang Đá Sập',
                      'site': 'Báo Điện tử Chính phủ (baochinhphu.vn)',
                      'url': 'https://baochinhphu.vn/hanh-trinh-dua-cac-anh-tro-ve-tu-hang-da-sap-102260727192350298.htm'},
                     {'title': 'Đà Nẵng tìm kiếm, quy tập hài cốt liệt sĩ tại hang Đá Sập',
                      'site': 'Báo Nhân Dân (nhandan.vn)',
                      'url': 'https://nhandan.vn/da-nang-tim-kiem-quy-tap-hai-cot-liet-si-tai-hang-da-sap-post973084.html'},
                     {'title': 'Hành trình đưa các liệt sĩ trở về sau hơn nửa thế kỷ tại Hang Đá Sập',
                      'site': 'Báo Tin tức — TTXVN (baotintuc.vn)',
                      'url': 'https://baotintuc.vn/hanh-trinh-dua-cac-liet-si-tro-ve-sau-hon-nua-the-ky-tai-hang-da-sap-post1090488.html'},
                     {'title': 'Hành trình tìm lại tên cho liệt sĩ - Kỳ 2: Theo dấu những người nằm lại',
                      'site': 'Báo Đà Nẵng (baodanang.vn)',
                      'url': 'https://baodanang.vn/hanh-trinh-tim-lai-ten-cho-liet-si-ky-2-theo-dau-nhung-nguoi-nam-lai-3342663.html'},
                     {'title': 'Đà Nẵng hoàn thành lấy mẫu hài cốt liệt sĩ vượt tiến độ 122 ngày (Chiến dịch '
                               '500 ngày đêm)',
                      'site': 'Báo Nhân Dân (nhandan.vn)',
                      'url': 'https://nhandan.vn/da-nang-hoan-thanh-lay-mau-hai-cot-liet-si-vuot-tien-do-122-ngay-post997610.html'}],
  'combatants': {'rev': {'factions': ['Mặt trận 44 Quảng Đà (Quân khu 5)',
                                      'Trung đoàn Pháo binh 575 (Đoàn Pháo binh 575)',
                                      'Đơn vị Thương nghiệp K600 & Hậu cần Mặt trận 44',
                                      'Huyện ủy và Lực lượng vũ trang huyện Đại Lộc'],
                         'commanders': ['Bộ Tư lệnh Mặt trận 44 Quảng Đà',
                                        'Huỳnh Xuân Nhị (Bí thư Huyện ủy Đại Lộc)',
                                        'Nguyễn Thái Húy (Đội trưởng Du kích xã Đại Cường)'],
                         'units': ['Trung đoàn Pháo binh 575 (Đoàn Pháo binh 575 — Anh hùng LLVTND)',
                                   'Đơn vị Thương nghiệp K600, Vận tải 130 & Bệnh xá 78',
                                   'Các Trung đoàn chủ lực 31, 36, 141 cơ động qua Sơn Gà – Hà Nha',
                                   'Huyện ủy Đại Lộc, Trạm giao liên Quân ủy & Du kích Đại Cường'],
                         'strength': 'Các phân đội trú quân, vận tải, pháo binh và cán bộ hậu cần Thương '
                                     'nghiệp K600 trong hệ thống Hang Đá Sập cùng lực lượng bám trụ Đại Lộc',
                         'casualties': 'Nhiều cán bộ, chiến sĩ mắc kẹt hy sinh ngày 25/04/1969 (Trung đoàn '
                                       '575 mất 4 người trong đợt bom; đến 31/07/2026 đã quy tập 9 hài cốt '
                                       'liệt sĩ từ Hang Đá Sập)'},
                 'opp': {'factions': ['Không quân và Pháo binh Hoa Kỳ',
                                      'Quân lực Việt Nam Cộng hòa (Tiểu khu Quảng Nam – cụm cứ điểm Núi Lở & '
                                      'Ái Nghĩa)'],
                         'commanders': ['Bộ Chỉ huy Quân đoàn I / Vùng I Chiến thuật & lực lượng yểm trợ '
                                        'không quân Mỹ'],
                         'units': ['Máy bay trinh sát OV-10 & cường kích F4 Phantom ném bom hạng nặng',
                                   'Cụm pháo binh Núi Lở bắn phá tọa độ dãy Sơn Gà – Đại Lộc'],
                         'strength': 'Hỏa lực pháo binh tầm xa kết hợp nhiều tốp máy bay phản lực F4 đánh '
                                     'phá hủy diệt hành lang hậu cần tây bắc Đại Lộc',
                         'casualties': 'Không phá vỡ được mạch tiếp tế hậu cần và phong trào cách mạng của '
                                       'Mặt trận 44 Quảng Đà'}},
  'phases': [{'date': '25/04/1969',
              'title': 'Trận bom F4 và pháo kích đánh sập Hang Đá Sập (Hang Thương nghiệp K600)',
              'desc': 'Khoảng 9 giờ sáng 25/04/1969, máy bay trinh sát địch phát hiện khói trú quân tại chân '
                      'dãy núi Sơn Gà (thôn Lâm Tây, Hà Nha), chỉ điểm cho pháo từ Núi Lở và máy bay F4 trút '
                      'bom hạng nặng làm sập các vách đá, bịt kín cửa hang, chôn vùi nhiều chiến sĩ Trung '
                      'đoàn Pháo binh 575 và cán bộ Thương nghiệp K600.'},
             {'date': '06/1969 – 06/1970',
              'title': 'Giữ vững phong trào Đại Lộc trong mưa pháo càn quét',
              'desc': 'Tháng 06/1969, Bí thư Huyện ủy Đại Lộc Huỳnh Xuân Nhị hy sinh khi nhường hầm cho đồng '
                      'đội trong trận pháo kích vào Hội nghị Huyện ủy mở rộng tại xã Đại Cường; ngày '
                      '15/06/1970, vợ ông là cán bộ giao liên Quân ủy Hồ Thị Ngoạn cũng anh dũng hy sinh.'},
             {'date': '05/2026 – 06/2026',
              'title': 'Lá thư từ Hà Nội và Hội thảo xác minh Chiến dịch 500 ngày đêm',
              'desc': 'Giữa tháng 05/2026, bà Nguyễn Thị Liền (em dâu liệt sĩ Hoàng Tiến Ngũ) gửi thư từ Hà '
                      'Nội tới Ban Chỉ đạo Chiến dịch 500 ngày đêm TP. Đà Nẵng. Tháng 06/2026, Bộ CHQS TP. '
                      'Đà Nẵng mời Ban Liên lạc Trung đoàn Pháo binh 575, cựu giao liên Trần Thị Xanh và '
                      'thân nhân liệt sĩ khảo sát thực địa, phát hiện xương ống chân lộ thiên, dép rọ nữ, '
                      'đạn AK, cối 82mm và nhiều di vật trong lòng hang.'},
             {'date': '12/07/2026 – 31/07/2026',
              'title': 'Khai quật Hang Đá Sập và đón 9 Liệt sĩ về Nghĩa trang xã Hà Nha',
              'desc': 'Khởi công ngày 12/07/2026 sau khi công binh rà phá bom mìn, Bộ CHQS TP. Đà Nẵng tìm '
                      'thấy 5 hài cốt ngày 13/07 (truy điệu, an táng ngày 14/07/2026) và 4 hài cốt tiếp theo '
                      'từ 20–22/07 (truy điệu, an táng chiều 31/07/2026) tại Nghĩa trang Liệt sĩ xã Hà Nha, '
                      'đồng thời lấy mẫu sinh phẩm phục vụ giám định ADN trả lại tên cho các anh.'}],
  'martyrs': [{'id': 'ls-tap-the-9-liet-si-hang-da-sap-1969',
               'name': 'Tập thể 9 Liệt sĩ Trung đoàn Pháo binh 575 & Đơn vị Thương nghiệp K600 quy tập tại '
                       'Hang Đá Sập (Hà Nha)',
               'birthYear': None,
               'sacrificeDate': '25/04/1969',
               'hometown': 'Các tỉnh phía Bắc (Hà Nội, Hưng Yên, Bắc Ninh...) và Quảng Nam – Đà Nẵng',
               'homeProvince': 'Đà Nẵng',
               'rankRole': 'Cán bộ, chiến sĩ Trung đoàn Pháo binh 575, Đơn vị Thương nghiệp K600 & lực lượng '
                           'hậu cần Mặt trận 44 Quảng Đà',
               'unit': 'Trung đoàn Pháo binh 575 & Đơn vị Thương nghiệp K600 (Mặt trận 44 Quảng Đà)',
               'unitRaw': 'Trung đoàn Pháo binh 575, Đơn vị Thương nghiệp K600 & các đơn vị trú quân tại '
                          'Hang Đá Sập (Mặt trận 44 Quảng Đà)',
               'unitCode': 'E575 Pháo binh / K600 Mặt trận 44 Quảng Đà',
               'isCollective': True,
               'enlistmentPeriod': 'Đoàn Pháo binh 575 chiến đấu liên tục trên chiến trường Quảng Đà '
                                   '(1965–1975), có hơn 800 cán bộ, chiến sĩ hy sinh; Hang Đá Sập là căn cứ '
                                   'hậu cần trọng yếu của K600 và các trung đoàn chủ lực',
               'sacrificeLocation': 'Hang Đá Sập (Hang Thương nghiệp K600), chân dãy núi Sơn Gà, thôn Lâm '
                                    'Tây, xã Hà Nha (Đại Lộc cũ), TP. Đà Nẵng',
               'commemorationNotes': 'Thực hiện Chiến dịch 500 ngày đêm (2026), Bộ CHQS TP. Đà Nẵng khai '
                                     'quật từ ngày 12/07/2026, quy tập 9 hài cốt liệt sĩ cùng nhiều di vật '
                                     '(dép cao su, dép rọ nữ, vải dù, bút, ví, lọ thuốc, đạn AK), tổ chức '
                                     'truy điệu, an táng đợt 1 (5 hài cốt ngày 14/07/2026) và đợt 2 (4 hài '
                                     'cốt ngày 31/07/2026) tại NTLS xã Hà Nha và lấy mẫu ADN xác định danh '
                                     'tính; Đoàn Pháo binh 575 được phong tặng Anh hùng LLVTND ngày '
                                     '31/03/1973.',
               'cemetery': 'Nghĩa trang Liệt sĩ xã Hà Nha (Đại Đồng – Đại Lộc), TP. Đà Nẵng',
               'cemeteryId': 'ntls-ha-nha-dai-loc',
               'level': 'L4',
               'confidence': 1.0,
               'awards': [{'awardId': 'anh-hung-llvtnd',
                           'citationLabel': 'Đoàn Pháo binh 575 — Mặt trận 44 Quảng Đà: Anh hùng Lực lượng '
                                            'vũ trang nhân dân (31/03/1973)',
                           'awardedYear': 1973,
                           'isPosthumous': False,
                           'decisionDate': '1973-03-31',
                           'sourceName': 'Báo Quân đội nhân dân',
                           'sourceUrl': 'https://www.qdnd.vn/xa-hoi/tin-tuc/dang-huong-tri-an-cac-anh-hung-liet-si-tai-dai-ky-niem-chien-thang-doan-phao-binh-575-mat-tran-44-quang-da-736031',
                           'awardVerified': True}],
               'story': 'Sáng 25/04/1969, sau khi máy bay trinh sát địch phát hiện vị trí trú quân tại Hang '
                        'Đá Sập (Hang Thương nghiệp K600, chân dãy núi Sơn Gà, thôn Lâm Tây, xã Hà Nha), '
                        'pháo binh từ Núi Lở và máy bay F4 của Mỹ trút bom hạng nặng đánh sập cửa hang, chôn '
                        'vùi nhiều cán bộ thương nghiệp và chiến sĩ Trung đoàn Pháo binh 575 trong lòng núi '
                        "suốt hơn 57 năm. Tháng 07/2026, trong Chiến dịch '500 ngày đêm', Bộ CHQS TP. Đà "
                        'Nẵng đã mở đường xuyên rừng, rà phá bom mìn, bóc tách từng khối đá để quy tập thành '
                        'công 9 hài cốt liệt sĩ về an táng trang trọng tại Nghĩa trang Liệt sĩ xã Hà Nha và '
                        'lấy mẫu giám định ADN trả lại tên cho các anh.',
               'sourceName': 'Báo Điện tử Chính phủ',
               'sourceUrl': 'https://baochinhphu.vn/hanh-trinh-dua-cac-anh-tro-ve-tu-hang-da-sap-102260727192350298.htm',
               'secondarySourceName': 'Báo Dân trí',
               'secondarySourceUrl': 'https://dantri.com.vn/noi-vu/dong-doi-nghen-ngao-tien-biet-4-liet-si-duoc-tim-thay-o-hang-da-sap-20260731223408242.htm'},
              {'id': 'ls-hoang-tien-ngu-e575-hang-da-sap-1969',
               'name': 'Hoàng Tiến Ngũ',
               'birthYear': None,
               'sacrificeDate': '25/04/1969',
               'hometown': 'Thành phố Hà Nội (cùng quê với cựu chiến binh Trung đoàn 575 Nguyễn Đình Cáp)',
               'homeProvince': 'Hà Nội',
               'rankRole': 'Chiến sĩ Trung đoàn Pháo binh 575 — Mặt trận 44 Quảng Đà',
               'unit': 'Trung đoàn Pháo binh 575, Mặt trận 44 Quảng Đà',
               'unitRaw': 'Trung đoàn Pháo binh 575, Mặt trận 44 Quảng Đà',
               'unitCode': 'E575 Pháo binh / K600 Mặt trận 44 Quảng Đà',
               'enlistmentPeriod': 'Hành quân từ miền Bắc vào chiến đấu trong đội hình Trung đoàn Pháo binh '
                                   '575 tại Mặt trận 44 Quảng Đà',
               'sacrificeLocation': 'Hang Đá Sập (Hang Thương nghiệp K600), thôn Lâm Tây, xã Hà Nha, huyện '
                                    'Đại Lộc (nay thuộc TP. Đà Nẵng)',
               'commemorationNotes': 'Lá thư của em dâu liệt sĩ (bà Nguyễn Thị Liền, Hà Nội) gửi tháng '
                                     '05/2026 tới Ban Chỉ đạo Chiến dịch 500 ngày đêm TP. Đà Nẵng là manh '
                                     'mối quan trọng kết nối các cựu chiến binh Trung đoàn Pháo binh 575 (Lê '
                                     'Huy Từ, Nguyễn Đình Cáp), trực tiếp góp phần khoanh vùng khai quật 9 '
                                     'hài cốt liệt sĩ tại Hang Đá Sập tháng 07/2026; gia đình đang chờ đối '
                                     'chiếu giám định ADN.',
               'cemetery': 'Nghĩa trang Liệt sĩ xã Hà Nha (khu quy tập Hang Đá Sập — đang đối chiếu ADN)',
               'cemeteryId': 'ntls-ha-nha-dai-loc',
               'level': 'L4',
               'confidence': 0.99,
               'awards': [],
               'story': 'Chiến sĩ Hoàng Tiến Ngũ thuộc Trung đoàn Pháo binh 575 (Mặt trận 44 Quảng Đà) anh '
                        'dũng hy sinh ngày 25/04/1969 trong trận bom pháo đánh sập Hang Đá Sập (xã Hà Nha, '
                        'Đại Lộc) cùng nhiều đồng đội. Suốt 57 năm, gia đình ông tại Hà Nội vẫn trân trọng '
                        'lưu giữ Bằng Tổ quốc ghi công và thông tin nơi hy sinh. Giữa tháng 05/2026, lá thư '
                        'đầy hy vọng của em dâu ông gửi Ban Chỉ đạo Chiến dịch 500 ngày đêm TP. Đà Nẵng đã '
                        'mở ra manh mối quý giá, giúp lực lượng quân sự cùng các cựu chiến binh Trung đoàn '
                        '575 tìm thấy và đưa các đồng đội nằm lại trong lòng núi Hang Đá Sập trở về.',
               'sourceName': 'Báo Dân trí',
               'sourceUrl': 'https://dantri.com.vn/noi-vu/la-thu-tu-ha-noi-he-mo-manh-moi-ve-cac-liet-si-o-hang-da-sap-20260724165829527.htm',
               'secondarySourceName': 'Báo Đà Nẵng',
               'secondarySourceUrl': 'https://baodanang.vn/hanh-trinh-tim-lai-ten-cho-liet-si-ky-2-theo-dau-nhung-nguoi-nam-lai-3342663.html'},
              {'id': 'ls-nguyen-van-nhien-e575-quang-da-1969',
               'name': 'Nguyễn Văn Nhiên',
               'birthYear': None,
               'sacrificeDate': '1969',
               'hometown': 'Xã Đan Phượng, thành phố Hà Nội',
               'homeProvince': 'Hà Nội',
               'rankRole': 'Chiến sĩ Trung đoàn Pháo binh 575 — Mặt trận 44 Quảng Đà',
               'unit': 'Trung đoàn Pháo binh 575, Mặt trận 44 Quảng Đà',
               'unitRaw': 'Trung đoàn Pháo binh 575, Mặt trận 44 Quảng Đà',
               'unitCode': 'E575 Pháo binh / K600 Mặt trận 44 Quảng Đà',
               'enlistmentPeriod': 'Chiến sĩ pháo binh miền Bắc chi viện chiến trường Khu 5, chiến đấu trong '
                                   'đội hình Trung đoàn Pháo binh 575 tại Mặt trận 44 Quảng Đà',
               'sacrificeLocation': 'Mặt trận 44 Quảng Đà (vùng Đại Lộc – Hòa Vang, Quảng Nam – Đà Nẵng)',
               'commemorationNotes': 'Gần 10 năm qua, con trai ông là anh Nguyễn Văn Hải (thành viên thế hệ '
                                     'kế tiếp của Ban Liên lạc Trung đoàn Pháo binh 575) đã gần 20 lần từ Hà '
                                     'Nội vào Mặt trận Quảng Đà tìm cha và cùng Bộ CHQS TP. Đà Nẵng tham dự '
                                     'Hội thảo xác minh Hang Đá Sập tháng 06/2026 trong Chiến dịch 500 ngày '
                                     'đêm.',
               'cemetery': 'Mặt trận Quảng Đà / Nghĩa trang Liệt sĩ khu vực xã Hà Nha – Đại Lộc (đang tìm '
                           'kiếm, xác minh danh tính)',
               'cemeteryId': 'ntls-ha-nha-dai-loc',
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Liệt sĩ Nguyễn Văn Nhiên (quê xã Đan Phượng, Hà Nội) chiến đấu trong đội hình Trung '
                        'đoàn Pháo binh 575 tại Mặt trận 44 Quảng Đà và anh dũng hy sinh năm 1969. Hành '
                        'trình gần một thập kỷ với gần 20 chuyến vào Đà Nẵng – Đại Lộc của con trai ông (anh '
                        'Nguyễn Văn Hải, tham gia Ban Liên lạc Trung đoàn Pháo binh 575 và Hội thảo xác minh '
                        'Hang Đá Sập tháng 06/2026) là biểu tượng cho sự tiếp nối giữa các thế hệ trong '
                        'Chiến dịch 500 ngày đêm tìm kiếm, trả lại tên cho các liệt sĩ.',
               'sourceName': 'Báo Đà Nẵng',
               'sourceUrl': 'https://baodanang.vn/hanh-trinh-tim-lai-ten-cho-liet-si-ky-2-theo-dau-nhung-nguoi-nam-lai-3342663.html',
               'secondarySourceName': 'Báo Tin tức — TTXVN',
               'secondarySourceUrl': 'https://baotintuc.vn/hanh-trinh-dua-cac-liet-si-tro-ve-sau-hon-nua-the-ky-tai-hang-da-sap-post1090488.html'},
              {'id': 'ls-huynh-xuan-nhi-dai-loc-1969',
               'name': 'Huỳnh Xuân Nhị (Huỳnh Chúc)',
               'aliasName': 'Huỳnh Chúc',
               'birthYear': 1924,
               'ageAtSacrifice': 45,
               'sacrificeDate': '06/1969',
               'hometown': 'Xã Đại Hiệp, huyện Đại Lộc, tỉnh Quảng Nam',
               'homeProvince': 'Quảng Nam',
               'rankRole': 'Bí thư Huyện ủy Đại Lộc, Ủy viên Đặc khu ủy Quảng Đà — Anh hùng LLVTND',
               'unit': 'Huyện ủy Đại Lộc, Đặc khu ủy Quảng Đà (Mặt trận 44 Quảng Đà)',
               'unitRaw': 'Huyện ủy Đại Lộc, Đặc khu ủy Quảng Đà (Mặt trận 44 Quảng Đà)',
               'unitCode': 'E575 Pháo binh / K600 Mặt trận 44 Quảng Đà',
               'familyId': 'fam-me-tran-thi-kien-huynh-xuan-nhi-dai-loc',
               'familyRole': 'Con rể Bà Mẹ VNAH Trần Thị Kiền; chồng Liệt sĩ Hồ Thị Ngoạn',
               'familyInfo': 'Gia đình có 5 Bằng Tổ quốc ghi công qua hai cuộc kháng chiến: mẹ vợ là Bà Mẹ '
                             'VNAH Trần Thị Kiền có 3 con trai hy sinh thời chống Pháp; bản thân ông hy sinh '
                             'tháng 06/1969 và vợ là cán bộ giao liên Quân ủy Hồ Thị Ngoạn hy sinh ngày '
                             '15/06/1970.',
               'enlistmentPeriod': 'Phó Bí thư rồi Bí thư Huyện ủy Đại Lộc (1964–1969), xây dựng hàng trăm '
                                   'cơ sở cách mạng, 10 cơ sở nội tuyến và trực tiếp chỉ huy 11 trận đánh '
                                   'diệt 70 tên địch',
               'partyYouthStatus': 'Đảng viên Đảng Cộng sản Việt Nam (Bí thư Huyện ủy Đại Lộc, Ủy viên Đặc '
                                   'khu ủy Quảng Đà)',
               'sacrificeLocation': 'Xã Đại Cường, huyện Đại Lộc, tỉnh Quảng Nam (trúng mảnh pháo địch khi '
                                    'chủ trì Hội nghị Huyện ủy mở rộng)',
               'commemorationNotes': 'Truy tặng danh hiệu Anh hùng LLVTND tháng 02/2010; tặng thưởng Huân '
                                     'chương Quân công hạng Nhì, Huân chương Độc lập hạng Nhì, 2 Huân chương '
                                     'Quyết thắng hạng Nhất và 3 lần danh hiệu Dũng sĩ diệt Mỹ; tên ông được '
                                     'đặt cho tuyến đường Huỳnh Xuân Nhị tại quận Cẩm Lệ, TP. Đà Nẵng.',
               'cemetery': 'Nghĩa trang Liệt sĩ huyện Đại Lộc / xã Hà Nha',
               'cemeteryId': 'ntls-ha-nha-dai-loc',
               'level': 'L4',
               'confidence': 1.0,
               'awards': [{'awardId': 'anh-hung-llvtnd',
                           'citationLabel': 'Anh hùng Lực lượng vũ trang nhân dân (truy tặng tháng 02/2010)',
                           'awardedYear': 2010,
                           'isPosthumous': True,
                           'sourceName': 'Báo Quân đội nhân dân Cuối tuần',
                           'sourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nuoc-mat-nguoi-cha-532986',
                           'awardVerified': True},
                          {'awardId': 'huan-chuong-quan-cong',
                           'citationLabel': 'Huân chương Quân công hạng Nhì',
                           'awardedYear': None,
                           'isPosthumous': False,
                           'sourceName': 'Báo Quân đội nhân dân Cuối tuần',
                           'sourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nuoc-mat-nguoi-cha-532986',
                           'awardVerified': True},
                          {'awardId': 'huan-chuong-ho-chi-minh-doc-lap',
                           'citationLabel': 'Huân chương Độc lập hạng Nhì',
                           'awardedYear': None,
                           'isPosthumous': True,
                           'sourceName': 'Báo Quân đội nhân dân Cuối tuần',
                           'sourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nuoc-mat-nguoi-cha-532986',
                           'awardVerified': True},
                          {'awardId': 'dung-si-diet-my-quyet-thang',
                           'citationLabel': '3 lần danh hiệu Dũng sĩ diệt Mỹ & 2 Huân chương Quyết thắng '
                                            'hạng Nhất',
                           'awardedYear': None,
                           'isPosthumous': False,
                           'sourceName': 'Báo Quân đội nhân dân Cuối tuần',
                           'sourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nuoc-mat-nguoi-cha-532986',
                           'awardVerified': True}],
               'story': 'Sinh ngày 03/01/1924 tại xã Đại Hiệp (Đại Lộc, Quảng Nam), đồng chí Huỳnh Xuân Nhị '
                        '(Huỳnh Chúc) bám đất, bám dân suốt giai đoạn ác liệt 1964–1969 trên cương vị Phó Bí '
                        'thư rồi Bí thư Huyện ủy Đại Lộc. Ông xây dựng hàng trăm cơ sở cách mạng, cảm hóa '
                        'nhiều sĩ quan địch, trực tiếp chỉ huy 11 trận đánh diệt 70 tên địch và từng phải '
                        "giấu thân phận cha con (con trai Huỳnh Xuân Thanh gọi cha là 'Cậu Năm' đến năm 10 "
                        'tuổi để bảo mật). Tháng 06/1969, khi chủ trì Hội nghị Huyện ủy mở rộng tại xã Đại '
                        'Cường bị địch pháo kích, ông lệnh toàn bộ đại biểu xuống hầm trước, bản thân xuống '
                        "sau cùng nên trúng mảnh pháo xuyên đầu và trăn trối: 'Các đồng chí hãy cố gắng giữ "
                        "vững phong trào'.",
               'sourceName': 'Báo Quân đội nhân dân Cuối tuần',
               'sourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nuoc-mat-nguoi-cha-532986',
               'secondarySourceName': 'Báo Nhân Dân',
               'secondarySourceUrl': 'https://nhandan.vn/bai-2-nam-tam-bang-to-quoc-ghi-cong-va-ky-uc-can-ham-duoi-bui-gai-gang-post985795.html'},
              {'id': 'ls-ho-thi-ngoan-dai-loc-1970',
               'name': 'Hồ Thị Ngoạn',
               'birthYear': None,
               'sacrificeDate': '15/06/1970',
               'hometown': 'Xã Điện Tiến, thị xã Điện Bàn, tỉnh Quảng Nam',
               'homeProvince': 'Quảng Nam',
               'rankRole': 'Cán bộ giao liên Quân ủy — Phụ trách trạm giao liên mật Điện Tiến – Đại Lộc',
               'unit': 'Trạm giao liên Quân ủy — Huyện ủy Đại Lộc & Điện Bàn, Mặt trận 44 Quảng Đà',
               'unitRaw': 'Trạm giao liên Quân ủy — Huyện ủy Đại Lộc & Điện Bàn, Mặt trận 44 Quảng Đà',
               'unitCode': 'E575 Pháo binh / K600 Mặt trận 44 Quảng Đà',
               'familyId': 'fam-me-tran-thi-kien-huynh-xuan-nhi-dai-loc',
               'familyRole': 'Con gái Bà Mẹ VNAH Trần Thị Kiền; vợ Anh hùng LLVTND Huỳnh Xuân Nhị',
               'familyInfo': 'Ba anh trai ruột là liệt sĩ thời chống Pháp (1944, 1947, 1952); mẹ là Bà Mẹ '
                             'VNAH Trần Thị Kiền; chồng là Anh hùng LLVTND – Bí thư Huyện ủy Đại Lộc Huỳnh '
                             'Xuân Nhị (hy sinh tháng 06/1969).',
               'enlistmentPeriod': 'Hoạt động giao liên mật ngay trong vùng địch kiểm soát Điện Tiến – Đại '
                                   'Lộc từ cuối thập niên 1950, trực tiếp phụ trách trạm giao liên có hai '
                                   'hầm bí mật nuôi giấu cán bộ Huyện ủy Đại Lộc',
               'sacrificeLocation': 'Chiến trường Quảng Đà (vùng Điện Bàn – Đại Lộc, tỉnh Quảng Nam)',
               'commemorationNotes': 'Bằng Tổ quốc ghi công của bà cùng chồng (Huỳnh Xuân Nhị) và 3 người '
                                     'anh ruột được gia đình lưu giữ trang trọng cùng Bằng Bà Mẹ VNAH của cụ '
                                     'Trần Thị Kiền tại TP. Đà Nẵng.',
               'cemetery': 'Nghĩa trang Liệt sĩ huyện Đại Lộc / xã Hà Nha',
               'cemeteryId': 'ntls-ha-nha-dai-loc',
               'level': 'L4',
               'confidence': 0.99,
               'awards': [],
               'story': 'Con gái của Bà Mẹ VNAH Trần Thị Kiền (có 3 người anh trai hy sinh trong kháng chiến '
                        'chống Pháp) và là người vợ kiên trung của Bí thư Huyện ủy Đại Lộc Huỳnh Xuân Nhị, '
                        'đồng chí Hồ Thị Ngoạn trực tiếp phụ trách trạm giao liên mật có hai hầm bí mật '
                        'trong vườn nhà (nổi tiếng với căn hầm dưới bụi gai găng từng bảo vệ an toàn cán bộ '
                        'suốt 4 ngày bị địch vây ráp năm 1960). Từng bị địch bắt đưa đi thẩm vấn tại Châu '
                        'Sơn nhưng giữ trọn khí tiết, bà tiếp tục làm cán bộ giao liên Quân ủy và anh dũng '
                        'hy sinh ngày 15/06/1970 — tròn một năm sau ngày chồng ngã xuống.',
               'sourceName': 'Báo Nhân Dân',
               'sourceUrl': 'https://nhandan.vn/bai-2-nam-tam-bang-to-quoc-ghi-cong-va-ky-uc-can-ham-duoi-bui-gai-gang-post985795.html',
               'secondarySourceName': 'Báo Quân đội nhân dân Cuối tuần',
               'secondarySourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nuoc-mat-nguoi-cha-532986'},
              {'id': 'ls-nguyen-thai-huy-dai-cuong-dai-loc-1963',
               'name': 'Nguyễn Thái Húy',
               'birthYear': 1926,
               'ageAtSacrifice': 37,
               'sacrificeDate': '04/1963',
               'hometown': 'Xã Đại Cường, huyện Đại Lộc, tỉnh Quảng Nam',
               'homeProvince': 'Quảng Nam',
               'rankRole': 'Đội trưởng Đội Du kích xã Đại Cường (huyện Đại Lộc) — Anh hùng LLVTND',
               'unit': 'Đội Du kích xã Đại Cường, huyện Đại Lộc, tỉnh Quảng Nam',
               'unitRaw': 'Đội Du kích xã Đại Cường, huyện Đại Lộc, tỉnh Quảng Nam',
               'unitCode': 'Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh',
               'enlistmentPeriod': 'Tham gia cách mạng từ tháng 08/1945; gần hai thập niên bám trụ địa bàn, '
                                   'tổ chức lực lượng và chỉ huy Đội Du kích xã Đại Cường',
               'partyYouthStatus': 'Đảng viên Đảng Cộng sản Việt Nam',
               'sacrificeLocation': 'Xã Đại Cường, huyện Đại Lộc, tỉnh Quảng Nam',
               'commemorationNotes': 'Truy tặng danh hiệu Anh hùng LLVTND theo Quyết định số 633/2005/QĐ/CTN '
                                     'ngày 24/06/2005 của Chủ tịch nước; tên ông được đặt cho Trường Tiểu '
                                     'học Nguyễn Thái Húy và tuyến đường tại xã Đại Cường, huyện Đại Lộc.',
               'cemetery': 'Nghĩa trang Liệt sĩ xã Đại Cường / khu vực Đại Lộc – Hà Nha',
               'cemeteryId': 'ntls-ha-nha-dai-loc',
               'level': 'L4',
               'confidence': 1.0,
               'awards': [{'awardId': 'anh-hung-llvtnd',
                           'citationLabel': 'Anh hùng Lực lượng vũ trang nhân dân (Quyết định số '
                                            '633/2005/QĐ/CTN ngày 24/06/2005)',
                           'awardedYear': 2005,
                           'isPosthumous': True,
                           'decisionDate': '2005-06-24',
                           'sourceName': 'Báo Nhân Dân',
                           'sourceUrl': 'https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html',
                           'awardVerified': True}],
               'story': 'Sinh năm 1926 tại xã Đại Cường (huyện Đại Lộc, Quảng Nam), đồng chí Nguyễn Thái Húy '
                        'tham gia cách mạng từ tháng 08/1945 và là người đảng viên kiên trung gắn bó suốt '
                        'gần hai thập niên với phong trào du kích quê hương. Trong những năm đầu chống Mỹ '
                        'đầy gian khổ, với cương vị Đội trưởng Đội Du kích xã Đại Cường, ông kiên trì bám '
                        'trụ bảo vệ cơ sở, giữ vững mạch liên lạc cách mạng vùng ven sông Vu Gia và anh dũng '
                        'hy sinh tháng 04/1963 ở tuổi 37; được Nhà nước truy tặng danh hiệu Anh hùng LLVTND '
                        'ngày 24/06/2005.',
               'sourceName': 'Báo Nhân Dân',
               'sourceUrl': 'https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html',
               'secondarySourceName': 'Chuyên trang Câu chuyện Lịch sử',
               'secondarySourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/nguoi-doi-truong-du-kich-dai-cuong-nguyen-thai-huy'}]},
 {'id': 'tran-chu-tan-kra-e209-kon-tum-1968',
  'name': "Trận Điểm cao 995 Chư Tan Kra (26/03/1968) & Hành trình 'Nối dấu vết – Kỷ vật trở về' Mặt trận "
          'Tây Nguyên B3',
  'altName': "Cuộc tử chiến Điểm cao 995 Chư Tan Kra (FSB 14 / M2) của 'Trung đoàn Mũ sắt' E209 & Kỷ vật trở "
             'về từ Đắk Tô – Plei Ya Bo (1967–1968)',
  'periodId': 'P3_1965_1968',
  'dateRange': '26/03/1968 (Mở rộng Mặt trận Bắc Tây Nguyên B3: Plei Ya Bo – Đắk Tô – Chư Tan Kra 1967–1968)',
  'year': 1968,
  'locationName': 'Điểm cao 995 Chư Tan Kra (xã Ya Xiêr, huyện Sa Thầy), Đồi 724 Đắk Tô (Kon Tum) & Plei Ya '
                  'Bo (Đức Cơ, Gia Lai)',
  'modernProvince': 'Kon Tum',
  'militaryZone': 'Mặt trận Tây Nguyên (B3) — Sư đoàn 1 (Nông trường 1) & Trung đoàn 209 (Sư đoàn 312)',
  'coords': [14.2825, 108.0398],
  'verificationLevel': 'L4',
  'summary': 'Rạng sáng 26/03/1968 (03h20), Tiểu đoàn 7 (K4) được tăng cường Đại đội 11, 13 Tiểu đoàn 9 '
             "(Trung đoàn 209 'Mũ sắt' Hà Nội — Sư đoàn 312, phối thuộc Sư đoàn 1 Mặt trận B3) dũng mãnh đột "
             'kích cụm cứ điểm hỏa lực FSB 14 (mật danh M2) của Tiểu đoàn 3/8 Sư đoàn 4 Bộ binh Mỹ trên sườn '
             'núi Chư Tan Kra (tọa độ YA 939.913, Sa Thầy, Kon Tum). Trận đánh gây thương vong gần 200 lính '
             'Mỹ nhưng hơn 200 cán bộ, chiến sĩ Hà Nội đã anh dũng hy sinh. Gần nửa thế kỷ sau (2009–2023), '
             'nhờ sự bền bỉ của Ban Liên lạc CCB Trung đoàn 209, Đội K53 Kon Tum và sự kết nối bản đồ, kỷ '
             'vật từ các cựu binh Mỹ (Steve Edmunds, John Cimino, Peter Mathews, Clay Andrews), hơn 170 hài '
             'cốt liệt sĩ Chư Tan Kra cùng nhiều bi-đông, bút máy, ví da, nhật ký thời chiến tại Chư Tan '
             'Kra, Đắk Tô và Plei Ya Bo đã tìm lại tên và trở về với gia đình.',
  'result': 'Gây tổn thất nặng cho Tiểu đoàn 3/8 và Đại đội pháo C/6-29 Sư đoàn 4 Bộ binh Mỹ (198 lính Mỹ '
            'chết và bị thương theo nhật ký chiến trường Mỹ); trở thành biểu tượng điển hình bậc nhất của '
            "công tác 'Nối dấu vết – Trả lại tên và kỷ vật' cho Liệt sĩ Tây Nguyên B3.",
  'estimatedMartyrs': 'Hơn 200 cán bộ, chiến sĩ Trung đoàn 209 hy sinh tại Chư Tan Kra (nhật ký chiến trường '
                      'Mỹ ghi 134 bộ đội ta hy sinh trong cứ điểm chôn tại 3 hố tập thể; giai đoạn 2009–2018 '
                      'đã quy tập 170 hài cốt)',
  'archivalNote': 'Đối chiếu tư liệu Bảo tàng Lịch sử Quốc gia Việt Nam (Phần 1 & 2), Báo Nhân Dân, Chuyên '
                  'đề Đặc biệt Báo Nhân Dân, Báo Đại Đoàn Kết và Báo Lao Động.',
  'sourceName': 'Bảo tàng Lịch sử Quốc gia — Nhớ những chuyến đi tìm đồng đội trên đỉnh Chư Tan Kra (Phần 1)',
  'sourceUrl': 'https://baotanglichsu.vn/vi/Articles/3097/71440/nho-nhung-chuyen-dji-tim-djong-djoi-tren-djinh-chu-tan-kra-phan-1.html',
  'secondarySourceName': 'Báo Nhân Dân — Gian nan tìm đồng đội trên đỉnh Chư Tan Kra',
  'secondarySourceUrl': 'https://nhandan.vn/gian-nan-tim-dong-doi-tren-dinh-chu-tan-kra-post638523.html',
  'learnMoreLinks': [{'title': 'Nhớ những chuyến đi tìm đồng đội trên đỉnh Chư Tan Kra (Phần 2 và hết)',
                      'site': 'Bảo tàng Lịch sử Quốc gia (baotanglichsu.vn)',
                      'url': 'https://baotanglichsu.vn/vi/Articles/3097/71442/nho-nhung-chuyen-dji-tim-djong-djoi-tren-djinh-chu-tan-kra-phan-2-va-het.html'},
                     {'title': 'Hành trình tìm mộ liệt sĩ của cựu chiến binh Việt Nam và Mỹ (Chuyên đề Đặc '
                               'biệt)',
                      'site': 'Báo Nhân Dân (special.nhandan.vn)',
                      'url': 'https://special.nhandan.vn/hanh-trinh-tim-mo-liet-si-cua-cuu-chien-binh-VietNam-va-My/'},
                     {'title': 'Hành trình chữa lành vết thương chiến tranh — Trao trả kỷ vật liệt sĩ Tây '
                               'Nguyên',
                      'site': 'Báo Nhân Dân (nhandan.vn)',
                      'url': 'https://nhandan.vn/hanh-trinh-chua-lanh-vet-thuong-chien-tranh-post734520.html'},
                     {'title': 'Hành trình trở về của cuốn sổ tay đặc biệt thời chiến (Liệt sĩ Cao Văn Tuất)',
                      'site': 'Báo Đại Đoàn Kết (daidoanket.vn)',
                      'url': 'https://daidoanket.vn/hanh-trinh-tro-ve-cua-cuon-so-tay-dac-biet-thoi-chien-10244970.html'}],
  'combatants': {'rev': {'factions': ["Trung đoàn Bộ binh 209 ('Trung đoàn Mũ sắt' Hà Nội — Sư đoàn 312)",
                                      'Sư đoàn 1 Chủ lực Mặt trận Tây Nguyên (B3)',
                                      'Trung đoàn 101 — Sư đoàn 325 (Chiến dịch Đắk Tô 1967)'],
                         'commanders': ['Tiểu đoàn trưởng Trương Ân (Tiểu đoàn 7, E209)',
                                        'Chính trị viên Phan Trọng Bắc (Tiểu đoàn 7, E209)'],
                         'units': ['Tiểu đoàn 7 (K4) — mũi chủ công Trung đoàn 209',
                                   'Đại đội 11 & Đại đội 13 Tiểu đoàn 9 — Trung đoàn 209',
                                   'Đội Đặc công & Đội Súng phun lửa Sư đoàn 1 (Mặt trận B3)',
                                   'Đại đội 16, Trung đoàn 101, Sư đoàn 325 (Đắk Tô 1967)'],
                         'strength': 'Tiểu đoàn 7 tăng cường 2 đại đội Tiểu đoàn 9, 1 đội đặc công và 1 đội '
                                     'súng phun lửa (trận Chư Tan Kra)',
                         'casualties': 'Hơn 200 cán bộ, chiến sĩ Trung đoàn 209 hy sinh tại Chư Tan Kra (134 '
                                       'liệt sĩ chôn trong 3 hố tập thể tại cứ điểm M2)'},
                 'opp': {'factions': ['Quân đội Hoa Kỳ — Sư đoàn 4 Bộ binh Mỹ & Lữ đoàn Dù 173'],
                         'commanders': ['Trung tá D.M. Malone (Chỉ huy căn cứ hỏa lực FSB 14 / M2)'],
                         'units': ['Tiểu đoàn 3, Trung đoàn 8, Sư đoàn 4 Bộ binh Mỹ (gồm Đại đội C, D)',
                                   'Đại đội C, Tiểu đoàn 6 Pháo binh 105mm, Trung đoàn 29 Mỹ',
                                   'Không quân chi viện C-47 và 4 trận địa pháo lân cận'],
                         'strength': '1 tiểu đoàn bộ binh tăng cường + 1 đại đội pháo 105mm + lực lượng '
                                     'trinh sát, công binh, thông tin tại FSB 14',
                         'casualties': '198 lính Mỹ chết và bị thương (theo nhật ký chiến trường quân đội '
                                       'Mỹ)'}},
  'phases': [{'date': 'Tháng 07 – 12/1967',
              'title': 'Chiến sự Plei Ya Bo (Gia Lai) & Đồi 724 Đắk Tô (Kon Tum)',
              'desc': 'Trên hướng Bắc Tây Nguyên B3, các đơn vị chủ lực Sư đoàn 1 và Trung đoàn 101 (Sư đoàn '
                      '325) giao chiến quyết liệt với quân Mỹ tại Plei Ya Bo (23/07/1967) và Đồi 724 Đắk Tô '
                      '(11–12/1967). Cuốn nhật ký của liệt sĩ Phạm Tuấn Tài và cuốn sổ tay 104 trang của '
                      'liệt sĩ Cao Văn Tuất lưu lạc sang Mỹ hơn nửa thế kỷ trước khi trở về với gia đình.'},
             {'date': '19 – 26/03/1968',
              'title': 'Trận tập kích căn cứ hỏa lực FSB 14 (M2) trên Điểm cao 995 Chư Tan Kra',
              'desc': 'Sau khi quân Mỹ đổ quân lập cứ điểm FSB 14 ngay giữa khu vực tập kết của Trung đoàn '
                      '209 (19–21/03/1968, ngày liệt sĩ Phạm Bá Thi hy sinh), rạng sáng 26/03/1968 lúc 03h20 '
                      'Tiểu đoàn 7 và Tiểu đoàn 9 đồng loạt xung phong đánh thẳng vào trận địa pháo Mỹ. Địch '
                      'hạ nòng pháo 105mm bắn thẳng và gọi 4 trận địa pháo cùng máy bay C-47 chi viện, khiến '
                      'hơn 200 chiến sĩ Hà Nội anh dũng ngã xuống.'},
             {'date': '2009 – 2023',
              'title': "Hành trình 'Nối dấu vết – Trả lại tên & kỷ vật' Bắc Tây Nguyên",
              'desc': 'Từ email kết nối tháng 03/2009 giữa CCB E209 (Hồ Đại Đồng, Phạm Văn Chúc) và cựu binh '
                      'Sư đoàn 4 Mỹ Steve Edmunds, 170 hài cốt liệt sĩ Chư Tan Kra được quy tập (2009–2018); '
                      'các di vật thiêng liêng như bi-đông khắc hình Tháp Rùa của Tạ Ngọc Giao (2009), ví da '
                      'của Hoàng Quang Lợi (2016), bút kim tinh của Phạm Bá Thi (2017), nhật ký Phạm Tuấn '
                      'Tài (2022) và nhật ký 104 trang của Cao Văn Tuất (2023) lần lượt trở về với người '
                      'thân.'}],
  'martyrs': [{'id': 'ls-ta-ngoc-giao-chu-tan-kra-1968',
               'name': 'Tạ Ngọc Giao',
               'aliasName': '',
               'birthYear': 1948,
               'ageAtSacrifice': 20,
               'sacrificeDate': '26/03/1968',
               'hometown': 'Số 63 phố Đinh Tiên Hoàng, quận Hoàn Kiếm, TP. Hà Nội',
               'homeProvince': 'Hà Nội',
               'rankRole': "Chiến sĩ Tiểu đoàn 7, Trung đoàn 209 ('Trung đoàn Mũ sắt' Hà Nội)",
               'unit': 'Tiểu đoàn 7, Trung đoàn 209 (Sư đoàn 312, phối thuộc Sư đoàn 1 Mặt trận B3)',
               'unitRaw': 'Tiểu đoàn 7, Trung đoàn 209 (Sư đoàn 312, phối thuộc Sư đoàn 1 Mặt trận B3)',
               'unitCode': 'E209 Mũ sắt (F312 / B3)',
               'enlistmentPeriod': 'Nhập ngũ năm 1967 trong lớp thanh niên Hà Nội thuộc Trung đoàn 209 '
                                   "('Trung đoàn Mũ sắt'), huấn luyện tại Thái Nguyên và Tân Lạc (Hòa Bình), "
                                   'hành quân vào Tây Nguyên ngày 05/02/1968',
               'partyYouthStatus': '',
               'familyInfo': 'Gia đình cư trú tại số 63 phố Đinh Tiên Hoàng, ngay trước cửa đền Ngọc Sơn, '
                             'quận Hoàn Kiếm, Hà Nội.',
               'sacrificeLocation': 'Điểm cao 995 Chư Tan Kra (cứ điểm M2 / FSB 14), xã Ya Xiêr, huyện Sa '
                                    'Thầy, tỉnh Kon Tum',
               'commemorationNotes': "Liệt sĩ đầu tiên của 'Trung đoàn Mũ sắt' E209 được Đội K53 Kon Tum và "
                                     'Ban Liên lạc CCB tìm thấy hài cốt (05/2009) nhờ chiếc bi-đông khắc '
                                     'hình Tháp Rùa Hồ Gươm và tên anh; lễ truy điệu tổ chức tại 63 Đinh '
                                     'Tiên Hoàng và an táng tại NTLS TP. Hà Nội (Ngọc Hồi) ngày 29/06/2009 — '
                                     'trực tiếp mở đường cho việc xây dựng Khu Tưởng niệm Chư Tan Kra.',
               'cemetery': 'Nghĩa trang Liệt sĩ Thành phố Hà Nội (Ngọc Hồi) — Quy tập từ Chư Tan Kra tháng '
                           '06/2009',
               'cemeteryId': 'ntls-nhon-mai-dich-ha-noi',
               'isCollective': False,
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Chàng trai Hà Nội sống ngay trước cửa đền Ngọc Sơn (63 Đinh Tiên Hoàng) nhập ngũ '
                        "vào Tiểu đoàn 7, Trung đoàn 209 ('Trung đoàn Mũ sắt') và anh dũng hy sinh ở tuổi 20 "
                        'trong trận tập kích căn cứ Mỹ trên Điểm cao 995 Chư Tan Kra rạng sáng 26/03/1968. '
                        'Tháng 05/2009, sau 41 năm nằm lại đại ngàn Kon Tum, Đội K53 Tỉnh đội Kon Tum cùng '
                        'Đại đội 187 Sa Thầy tìm thấy hài cốt anh bên cạnh mũ sắt, ống thuốc cứu thương, '
                        'tăng dù, nòng súng AK và đặc biệt là chiếc bi-đông khắc hình Tháp Rùa Hồ Gươm cùng '
                        "dòng chữ tên 'Tạ Ngọc Giao'. Ngày 29/06/2009, anh trở thành liệt sĩ đầu tiên của "
                        'Trung đoàn 209 được đón về an táng tại Hà Nội.',
               'sourceName': 'Bảo tàng Lịch sử Quốc gia — Nhớ những chuyến đi tìm đồng đội trên đỉnh Chư Tan '
                             'Kra (Phần 2)',
               'sourceUrl': 'https://baotanglichsu.vn/vi/Articles/3097/71442/nho-nhung-chuyen-dji-tim-djong-djoi-tren-djinh-chu-tan-kra-phan-2-va-het.html',
               'secondarySourceName': 'Báo Lao Động — Từ làng Phù Đổng tới chín tầng mây Kon Tum',
               'secondarySourceUrl': 'https://laodong.vn/lao-dong-cuoi-tuan/tu-lang-phu-dong-toi-chin-tang-may-kon-tum-542588.ldo'},
              {'id': 'ls-hoang-quang-loi-chu-tan-kra-1968',
               'name': 'Hoàng Quang Lợi',
               'aliasName': '',
               'birthYear': None,
               'ageAtSacrifice': None,
               'sacrificeDate': '26/03/1968',
               'hometown': 'Phố Phù Lưu, phường Đông Ngàn, TP. Từ Sơn, tỉnh Bắc Ninh',
               'homeProvince': 'Bắc Ninh',
               'rankRole': 'Chiến sĩ Tiểu đoàn 7, Trung đoàn 209 (Sư đoàn 312 / Sư đoàn 1 Mặt trận B3)',
               'unit': 'Tiểu đoàn 7, Trung đoàn 209 (Sư đoàn 312, phối thuộc Sư đoàn 1 Mặt trận B3)',
               'unitRaw': 'Tiểu đoàn 7, Trung đoàn 209 (Sư đoàn 312, phối thuộc Sư đoàn 1 Mặt trận B3)',
               'unitCode': 'E209 Mũ sắt (F312 / B3)',
               'enlistmentPeriod': 'Nhập ngũ năm 1967, hành quân vào chiến trường Bắc Tây Nguyên cùng đội '
                                   "hình Trung đoàn 209 ('Trung đoàn Mũ sắt')",
               'partyYouthStatus': '',
               'familyInfo': 'Quê tại phố Phù Lưu, phường Đông Ngàn, Từ Sơn, Bắc Ninh; người em trai là ông '
                             'Hoàng Văn Thân cùng gia đình đã đón nhận chiếc ví kỷ vật của anh sau gần 50 '
                             'năm thất lạc.',
               'sacrificeLocation': 'Điểm cao 995 Chư Tan Kra (FSB 14 / M2), xã Ya Xiêr, huyện Sa Thầy, tỉnh '
                                    'Kon Tum',
               'commemorationNotes': 'Chiếc ví da chứa 4 tờ tiền 1 hào, hộp dầu cao sao vàng, 8 bức ảnh và '
                                     'mảnh giấy chép thơ của anh được cựu binh Mỹ John Cimino (Tiểu đoàn '
                                     '3/8, Sư đoàn 4 Bộ binh Mỹ) giữ gần 50 năm và trở lại Việt Nam trao trả '
                                     'cho gia đình năm 2016 qua Ban Liên lạc CCB Trung đoàn 209.',
               'cemetery': 'Khu Tưởng niệm Liệt sĩ Chư Tan Kra & Nghĩa trang Liệt sĩ huyện Sa Thầy, tỉnh Kon '
                           'Tum',
               'cemeteryId': 'kdt-chu-tan-kra-ntls-sa-thay-kon-tum',
               'isCollective': False,
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Chiến sĩ Hoàng Quang Lợi thuộc Tiểu đoàn 7, Trung đoàn 209 anh dũng hy sinh rạng '
                        'sáng ngày 26/03/1968 trong trận tập kích cứ điểm Mỹ trên đỉnh Chư Tan Kra (Sa Thầy, '
                        'Kon Tum). Sau trận đánh, cựu binh Mỹ John Cimino (Tiểu đoàn 3/8, Sư đoàn 4 Bộ binh '
                        'Mỹ) đã giữ lại chiếc ví da của anh — bên trong có 4 tờ tiền 1 hào, hộp dầu cao sao '
                        'vàng, 8 bức ảnh và một mảnh giấy ghi mấy vần thơ — suốt gần nửa thế kỷ với tâm niệm '
                        "'bảo vệ cuộc sống và ký ức của người lính này'. Năm 2016, John Cimino cùng Steve "
                        'Edmunds và Terry Faulkner trở lại Kon Tum đào tìm hài cốt liệt sĩ và trao trả chiếc '
                        'ví cho Ban Liên lạc Trung đoàn 209, giúp xác minh chính xác nơi hy sinh và đưa kỷ '
                        'vật về với gia đình liệt sĩ tại Từ Sơn, Bắc Ninh.',
               'sourceName': 'Báo Nhân Dân (Chuyên đề Đặc biệt) — Hành trình tìm mộ liệt sĩ của cựu chiến '
                             'binh Việt Nam và Mỹ',
               'sourceUrl': 'https://special.nhandan.vn/hanh-trinh-tim-mo-liet-si-cua-cuu-chien-binh-VietNam-va-My/',
               'secondarySourceName': 'Báo Lao Động — Từ làng Phù Đổng tới chín tầng mây Kon Tum',
               'secondarySourceUrl': 'https://laodong.vn/lao-dong-cuoi-tuan/tu-lang-phu-dong-toi-chin-tang-may-kon-tum-542588.ldo'},
              {'id': 'ls-pham-ba-thi-chu-tan-kra-1968',
               'name': 'Phạm Bá Thi',
               'aliasName': '',
               'birthYear': None,
               'ageAtSacrifice': None,
               'sacrificeDate': '21/03/1968',
               'hometown': 'Phố Quán Thánh, quận Ba Đình, TP. Hà Nội',
               'homeProvince': 'Hà Nội',
               'rankRole': 'Tiểu đội phó Đại đội 1, Tiểu đoàn 7, Trung đoàn 209 — Dũng sĩ diệt Mỹ đầu tiên '
                           'của Trung đoàn 209 (nguyên giáo viên tiếng Nga ĐH Tổng hợp Hà Nội)',
               'unit': 'Đại đội 1, Tiểu đoàn 7, Trung đoàn 209 (Sư đoàn 312, phối thuộc Sư đoàn 1 Mặt trận '
                       'B3)',
               'unitRaw': 'Đại đội 1, Tiểu đoàn 7, Trung đoàn 209 (Sư đoàn 312, phối thuộc Sư đoàn 1 Mặt '
                          'trận B3)',
               'unitCode': 'E209 Mũ sắt (F312 / B3)',
               'enlistmentPeriod': 'Nguyên giáo viên tiếng Nga Trường Đại học Tổng hợp Hà Nội; xung phong '
                                   "nhập ngũ tháng 03/1967 vào Trung đoàn 209 ('Trung đoàn Mũ sắt') và hành "
                                   'quân vào Tây Nguyên đầu năm 1968',
               'partyYouthStatus': '',
               'familyInfo': 'Trí thức trẻ sinh sống tại phố Quán Thánh, quận Ba Đình, Hà Nội.',
               'sacrificeLocation': 'Khu vực Điểm cao 995 (cứ điểm M2) Chư Tan Kra, huyện Sa Thầy, tỉnh Kon '
                                    'Tum',
               'commemorationNotes': 'Tháng 12/2017, sau gần 50 năm hy sinh, Ban Liên lạc CCB Trung đoàn 209 '
                                     'quy tập 15 hài cốt liệt sĩ trên đỉnh Chư Tan Kra và tìm thấy chiếc bút '
                                     "kim tinh khắc rõ tên 'Phạm Bá Thi', giúp trả lại danh tính cho người "
                                     'thầy giáo – dũng sĩ diệt Mỹ đầu tiên của Trung đoàn.',
               'cemetery': 'Khu Tưởng niệm Liệt sĩ Chư Tan Kra & Nghĩa trang Liệt sĩ huyện Sa Thầy, tỉnh Kon '
                           'Tum',
               'cemeteryId': 'kdt-chu-tan-kra-ntls-sa-thay-kon-tum',
               'isCollective': False,
               'level': 'L4',
               'confidence': 0.98,
               'awards': [{'awardId': 'dung-si-diet-my-quyet-thang',
                           'citationLabel': 'Dũng sĩ diệt Mỹ đầu tiên của Trung đoàn 209',
                           'awardedYear': 1968,
                           'isPosthumous': False,
                           'sourceName': 'Báo Nhân Dân — Gian nan tìm đồng đội trên đỉnh Chư Tan Kra',
                           'sourceUrl': 'https://nhandan.vn/gian-nan-tim-dong-doi-tren-dinh-chu-tan-kra-post638523.html',
                           'awardVerified': True}],
               'story': 'Từng là giáo viên tiếng Nga tài hoa của Trường Đại học Tổng hợp Hà Nội (sống tại '
                        'phố Quán Thánh), Phạm Bá Thi tình nguyện xếp giáo án nhập ngũ năm 1967 vào Trung '
                        "đoàn 209 ('Trung đoàn Mũ sắt'), giữ chức Tiểu đội phó Đại đội 1, Tiểu đoàn 7 và lập "
                        'công trở thành Dũng sĩ diệt Mỹ đầu tiên của Trung đoàn. Ngày 21/03/1968, khi quân '
                        'Mỹ đổ bộ lập căn cứ hỏa lực FSB 14 (M2) ngay khu vực tập kết của Trung đoàn trên '
                        'núi Chư Tan Kra, anh đã anh dũng hy sinh. Tháng 12/2017, trong chuyến tìm kiếm quy '
                        'tập 15 hài cốt liệt sĩ trên đỉnh Chư Tan Kra, các cựu chiến binh Trung đoàn 209 đã '
                        "vỡ òa xúc động khi nhặt được chiếc bút kim tinh khắc rõ tên 'Phạm Bá Thi' nằm lại "
                        'cùng hài cốt người đồng đội năm xưa.',
               'sourceName': 'Báo Nhân Dân — Gian nan tìm đồng đội trên đỉnh Chư Tan Kra',
               'sourceUrl': 'https://nhandan.vn/gian-nan-tim-dong-doi-tren-dinh-chu-tan-kra-post638523.html',
               'secondarySourceName': 'Bảo tàng Lịch sử Quốc gia — Nhớ những chuyến đi tìm đồng đội trên '
                                      'đỉnh Chư Tan Kra (Phần 1)',
               'secondarySourceUrl': 'https://baotanglichsu.vn/vi/Articles/3097/71440/nho-nhung-chuyen-dji-tim-djong-djoi-tren-djinh-chu-tan-kra-phan-1.html'},
              {'id': 'ls-pham-tuan-tai-plei-ya-bo-1967',
               'name': 'Phạm Tuấn Tài',
               'aliasName': '',
               'birthYear': None,
               'ageAtSacrifice': None,
               'sacrificeDate': '23/07/1967',
               'hometown': 'Thôn Nam Cường, xã Bình Dân (nay là xã Vạn Xuân), huyện Tam Nông, tỉnh Phú Thọ',
               'homeProvince': 'Phú Thọ',
               'rankRole': 'Chiến sĩ Bộ đội Chủ lực Mặt trận Tây Nguyên (B3)',
               'unit': 'Bộ đội Chủ lực Mặt trận Tây Nguyên (B3 — Sư đoàn 1 / Gia Lai – Kon Tum)',
               'unitRaw': 'Bộ đội Chủ lực Mặt trận Tây Nguyên (B3 — Sư đoàn 1 / Gia Lai – Kon Tum)',
               'unitCode': 'E33 / E66 / E320 (B3)',
               'enlistmentPeriod': 'Chiến đấu trên Mặt trận Tây Nguyên (B3) mùa hè năm 1967',
               'partyYouthStatus': '',
               'familyInfo': 'Quê xã Vạn Xuân (trước là xã Bình Dân), huyện Tam Nông, tỉnh Phú Thọ; các anh '
                             'trai ghi trong sổ nhật ký là Phạm Minh Chúc, Phạm Ngọc Mai, Phạm Ngọc Mây và '
                             'anh rể Đặng Ngọc Anh; cháu ruột là anh Phạm Văn Lịch và Phạm Văn Sự.',
               'sacrificeLocation': 'Trận Plei Ya Bo, huyện Đức Cơ, tỉnh Gia Lai (Mặt trận Tây Nguyên B3)',
               'commemorationNotes': 'Cuốn sổ nhật ký ngả vàng ghi lưu bút và địa chỉ người thân, các bức '
                                     'ảnh đen trắng, tranh tự họa bằng bút chì màu cùng con tem in hình máy '
                                     'bay Mỹ bị bắn rơi của anh được cựu trung đội trưởng Mỹ Clay Andrews '
                                     'cất giữ 55 năm và nhờ ông Steve Edmunds phối hợp Báo Nhân Dân trao trả '
                                     'gia đình ngày 08/11/2022.',
               'cemetery': 'Chưa quy tập được phần mộ — An táng tại hố chôn tập thể (khoảng 25–40 liệt sĩ) '
                           'trận Plei Ya Bo, Đức Cơ, Gia Lai',
               'cemeteryId': 'ntls-dak-lak-tay-nguyen',
               'isCollective': False,
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Chiều Chủ nhật ngày 23/07/1967, trong trận chiến đấu ác liệt tại Plei Ya Bo (huyện '
                        'Đức Cơ, tỉnh Gia Lai), chiến sĩ Phạm Tuấn Tài quê huyện Tam Nông (Phú Thọ) đã anh '
                        'dũng hy sinh và được an táng trong hố chôn tập thể khoảng 25–40 liệt sĩ ngay tại '
                        'trận địa. Cựu trung đội trưởng Mỹ Clay Andrews đã lấy từ túi áo ngực và ống tay áo '
                        'anh cuốn sổ nhật ký, nhiều bức ảnh gia đình, những bức tranh tự họa bằng bút chì '
                        'màu và một con tem in hình máy bay Mỹ bị bắn rơi, trân trọng cất giữ suốt 55 năm. '
                        'Tháng 08/2022, qua sự kết nối của cựu binh Mỹ Steve Edmunds, Báo Nhân Dân và Phòng '
                        'LĐ-TB&XH huyện Tam Nông, những cái tên người thân ghi trong cuốn nhật ký đã giúp '
                        'xác minh chính xác thân nhân chỉ sau 4 giờ đăng tin; ngày 08/11/2022, toàn bộ di '
                        'vật đã được trao trả tận tay gia đình liệt sĩ tại tòa soạn Báo Nhân Dân (Hà Nội).',
               'sourceName': 'Báo Nhân Dân — Tìm thân nhân liệt sĩ qua các di vật',
               'sourceUrl': 'https://nhandan.vn/tim-than-nhan-liet-si-qua-cac-di-vat-post715620.html',
               'secondarySourceName': 'Báo Nhân Dân — Hành trình chữa lành vết thương chiến tranh',
               'secondarySourceUrl': 'https://nhandan.vn/hanh-trinh-chua-lanh-vet-thuong-chien-tranh-post734520.html'},
              {'id': 'ls-tap-the-204-e209-chu-tan-kra-1968',
               'name': "Tập thể hơn 200 Liệt sĩ 'Trung đoàn Mũ sắt' (Trung đoàn 209, Sư đoàn 312) trận Điểm "
                       'cao 995 Chư Tan Kra (26/03/1968)',
               'aliasName': 'Lính Mũ sắt Hà Nội — Chư Tan Kra',
               'birthYear': None,
               'ageAtSacrifice': None,
               'sacrificeDate': '26/03/1968',
               'hometown': 'Chủ yếu con em, học sinh, sinh viên, trí thức Thủ đô Hà Nội (Đông Anh, Gia Lâm '
                           'và nội thành Hà Nội)',
               'homeProvince': 'Hà Nội',
               'rankRole': 'Cán bộ, Chiến sĩ Tiểu đoàn 7 (K4) & Đại đội 11, 13 Tiểu đoàn 9 — Trung đoàn 209 '
                           '(Sư đoàn 312 / Sư đoàn 1 Mặt trận B3)',
               'unit': "Trung đoàn Bộ binh 209 ('Trung đoàn Mũ sắt' Hà Nội — Sư đoàn 312, tăng cường Sư đoàn "
                       '1 Mặt trận B3)',
               'unitRaw': "Trung đoàn Bộ binh 209 ('Trung đoàn Mũ sắt' Hà Nội — Sư đoàn 312, tăng cường Sư "
                          'đoàn 1 Mặt trận B3)',
               'unitCode': 'E209 Mũ sắt (F312 / B3)',
               'enlistmentPeriod': 'Đa số nhập ngũ ngày 27/03/1967 tại Hà Nội, huấn luyện 9 tháng tại Thái '
                                   'Nguyên, nhận trang bị mũ sắt Liên Xô, B41, AK47 tại Tân Lạc (Hòa Bình), '
                                   'xuất quân đi B ngày 05/02/1968 (Mùng 2 Tết Mậu Thân)',
               'partyYouthStatus': 'Nhiều cán bộ, đảng viên, đoàn viên, học sinh – sinh viên ưu tú Thủ đô Hà '
                                   'Nội',
               'sacrificeLocation': 'Điểm cao 995 Chư Tan Kra (FSB 14 / M2, tọa độ YA 939.913), xã Ya Xiêr, '
                                    'huyện Sa Thầy, tỉnh Kon Tum',
               'commemorationNotes': 'Từ 2009–2018, nhờ sơ đồ 3 hố chôn tập thể do cựu binh Mỹ Steve Edmunds '
                                     'cung cấp và 31 chuyến tìm đồng đội của Ban Liên lạc CCB E209 cùng Đội '
                                     'K53 Kon Tum, Đại đội 187 Sa Thầy, 170 hài cốt liệt sĩ đã được quy tập '
                                     '(hố lớn 81 hài cốt tháng 12/2010, mộ chung thứ ba 34 liệt sĩ ngày '
                                     '27/07/2018...); Khu Tưởng niệm Chư Tan Kra khánh thành ngày '
                                     '18/07/2012.',
               'cemetery': 'Khu Tưởng niệm Liệt sĩ Chư Tan Kra (xã Ya Xiêr) & Nghĩa trang Liệt sĩ huyện Sa '
                           'Thầy, tỉnh Kon Tum',
               'cemeteryId': 'kdt-chu-tan-kra-ntls-sa-thay-kon-tum',
               'isCollective': True,
               'level': 'L4',
               'confidence': 0.99,
               'awards': [],
               'story': 'Rạng sáng 26/03/1968, những chàng trai trẻ Thủ đô của Tiểu đoàn 7 và Tiểu đoàn 9, '
                        "Trung đoàn 209 ('Trung đoàn Mũ sắt' Hà Nội) đã xung phong đánh thẳng vào căn cứ hỏa "
                        'lực FSB 14 (M2) của Sư đoàn 4 Bộ binh Mỹ trên Điểm cao 995 Chư Tan Kra (Sa Thầy, '
                        'Kon Tum). Dưới làn pháo 105mm bắn thẳng và pháo sáng máy bay C-47, hơn 200 chiến sĩ '
                        'đã anh dũng hy sinh; suốt 7 đêm sau trận đánh (27/03–02/04/1968), đồng đội sống sót '
                        'vẫn bò sát hàng rào căn cứ tìm thi hài anh em. Bốn thập kỷ sau, nhờ sự kiên trì của '
                        'các cựu binh thương binh E209 (Hồ Đại Đồng, Phạm Văn Chúc, Nguyễn Văn Vĩnh...) kết '
                        'nối bản đồ giải mật và sơ đồ 3 hố chôn tập thể từ cựu binh Mỹ Steve Edmunds, từ '
                        '2009 đến 2018 đã tìm thấy và quy tập 170 hài cốt cùng hàng trăm mũ sắt, bi-đông, '
                        'bút máy và kỷ vật về yên nghỉ tại Nghĩa trang Liệt sĩ huyện Sa Thầy và Khu Tưởng '
                        'niệm Chư Tan Kra.',
               'sourceName': 'Bảo tàng Lịch sử Quốc gia — Nhớ những chuyến đi tìm đồng đội trên đỉnh Chư Tan '
                             'Kra (Phần 1 & 2)',
               'sourceUrl': 'https://baotanglichsu.vn/vi/Articles/3097/71442/nho-nhung-chuyen-dji-tim-djong-djoi-tren-djinh-chu-tan-kra-phan-2-va-het.html',
               'secondarySourceName': 'Báo Nhân Dân — Gian nan tìm đồng đội trên đỉnh Chư Tan Kra',
               'secondarySourceUrl': 'https://nhandan.vn/gian-nan-tim-dong-doi-tren-dinh-chu-tan-kra-post638523.html'}]},
 {'id': 'tran-san-bay-bien-hoa-tet-mau-than-1968',
  'name': 'Trận tiến công Sân bay Biên Hòa Tết Mậu Thân (31/01/1968) & Hành trình tìm kiếm hố chôn tập thể '
          'bằng tư liệu cựu binh Mỹ – Việt',
  'altName': 'Battle of Biên Hòa Air Base (Tet Offensive, 31/01/1968) & 2017 Mass-Grave Recovery via '
             'US–Vietnam Veteran Archives',
  'periodId': 'P3_1965_1968',
  'dateRange': '31/01/1968 – 28/02/1968 (Tìm kiếm, quy tập hố chôn tập thể 03–07/2017)',
  'year': 1968,
  'locationName': 'Sân bay Biên Hòa (phường Tân Phong), Tổng kho Long Bình & Căn cứ Tỉnh ủy Biên Hòa U1, TP. '
                  'Biên Hòa – Đồng Nai',
  'modernProvince': 'Đồng Nai',
  'militaryZone': 'Miền Đông Nam Bộ – Quân khu 7 (Tỉnh ủy Biên Hòa U1 & Sư đoàn 5 Chủ lực Miền)',
  'coords': [10.9764, 106.8186],
  'verificationLevel': 'L4',
  'summary': 'Đêm 30 rạng sáng mùng 1 Tết Mậu Thân (31/01/1968), sau loạt pháo phản lực ĐKB 122mm của Trung '
             'đoàn 274 (Pháo binh Miền) giáng xuống căn cứ không quân chiến lược Sân bay Biên Hòa, Đại đội 1 '
             'Tiểu đoàn 1 Đặc công U1 Biên Hòa cùng Tiểu đoàn 1 và Tiểu đoàn 2 (Trung đoàn 4, Sư đoàn 5) '
             'dũng mãnh đột phá nhiều lớp hàng rào kẽm gai, đánh chiếm khu vực phía Đông đường băng, dùng '
             'thủ pháo phá hủy hàng loạt máy bay và xe thiết giáp địch, đồng thời Đội Biệt động 238 tiến '
             'công Tổng kho Long Bình và sở chỉ huy Quân đoàn 3 đối phương. Trước sức phản kích dày đặc của '
             'Sư đoàn Dù 101 Mỹ, thiết giáp Sư đoàn 9 Mỹ và máy bay AC-47, khoảng 150 cán bộ, chiến sĩ ta đã '
             'anh dũng hy sinh ngay trong vòng vây sân bay rồi bị đối phương đốt và chôn tập thể ngày '
             '02/02/1968. Gần nửa thế kỷ sau (2014–2017), từ dòng bình luận và không ảnh năm 1968 của hai '
             'cựu binh Mỹ Bob Connor và Đại tá Martin E. Strones kết nối cùng KTS Nguyễn Xuân Thắng, '
             'AHLLVTND Chế Trung Hiếu, CCB Nguyễn Trọng Khiêm và Đại tá Mai Xuân Chiến, Bộ CHQS tỉnh Đồng '
             'Nai đã phát hiện hố chôn tập thể lúc 10h20 ngày 13/04/2017, xác minh danh tính 72 liệt sĩ '
             'thuộc 23 tỉnh, thành và tổ chức lễ truy điệu, an táng chung trọng thể ngày 12/07/2017 tại '
             'Nghĩa trang Liệt sĩ tỉnh Đồng Nai.',
  'result': 'Giáng đòn chấn động vào căn cứ không quân lớn bậc nhất và Tổng kho hậu cần Long Bình của Mỹ tại '
            'miền Đông Nam Bộ; cuộc quy tập hố chôn tập thể Sân bay Biên Hòa năm 2017 mở ra mô hình nhân đạo '
            'kiểu mẫu kết hợp ký ức cựu binh Việt – Mỹ, bản đồ vệ tinh và không ảnh thời chiến để tìm kiếm '
            'hài cốt liệt sĩ trên cả nước.',
  'estimatedMartyrs': 'Khoảng 150 cán bộ, chiến sĩ Tiểu đoàn 1 Đặc công U1 Biên Hòa & Trung đoàn 4, Trung '
                      'đoàn 5 (Sư đoàn 5) hy sinh đêm 31/01/1968 (phía Mỹ thống kê 139 thi thể trong hàng '
                      'rào sân bay); 72 liệt sĩ đã được xác minh danh tính từ 23 tỉnh, thành và khắc tên bia '
                      'chung tại Nghĩa trang Liệt sĩ tỉnh Đồng Nai',
  'archivalNote': 'Đối chiếu trực tiếp chuyên đề Báo Nhân Dân (special.nhandan.vn, nhandan.vn), Báo Quân khu '
                  '7 (baoquankhu7.vn), Báo Đồng Nai (baodongnai.com.vn), Thư viện tỉnh Đồng Nai '
                  '(thuviendongnai.gov.vn), Báo Tuổi Trẻ, Báo Thanh Niên, Báo VietNamNet, Báo Dân trí và '
                  'Chuyên trang Câu chuyện Lịch sử.',
  'sourceName': 'Báo Nhân Dân (Chuyên đề Đặc biệt) — Hành trình tìm mộ liệt sĩ của cựu chiến binh Việt Nam '
                'và Mỹ',
  'sourceUrl': 'https://special.nhandan.vn/hanh-trinh-tim-mo-liet-si-cua-cuu-chien-binh-VietNam-va-My/',
  'secondarySourceName': 'Báo Quân khu 7 — Tổ quốc mãi ghi công các anh (Trận Sân bay Biên Hòa 31/01/1968 & '
                         'Lễ truy điệu 12/07/2017)',
  'secondarySourceUrl': 'https://baoquankhu7.vn/to-quoc-mai-ghi-cong-cac-anh--565633688-004740s35910gs',
  'learnMoreLinks': [{'title': 'Hành trình tìm mộ liệt sĩ của cựu chiến binh Việt Nam và Mỹ tại Sân bay Biên '
                               'Hòa',
                      'site': 'Báo Nhân Dân Đặc biệt (special.nhandan.vn)',
                      'url': 'https://special.nhandan.vn/hanh-trinh-tim-mo-liet-si-cua-cuu-chien-binh-VietNam-va-My/'},
                     {'title': "Cuộc 'trùng phùng' từ bức ảnh đặc biệt — Hố chôn tập thể Sân bay Biên Hòa",
                      'site': 'Báo Nhân Dân (nhandan.vn)',
                      'url': 'https://nhandan.vn/cuoc-trung-phung-tu-buc-anh-dac-biet-post623326.html'},
                     {'title': 'Tổ quốc mãi ghi công các anh — Trận đánh Sân bay Biên Hòa đêm Giao thừa Mậu '
                               'Thân 1968',
                      'site': 'Báo Quân khu 7 (baoquankhu7.vn)',
                      'url': 'https://baoquankhu7.vn/to-quoc-mai-ghi-cong-cac-anh--565633688-004740s35910gs'},
                     {'title': 'Chiến dịch Mậu Thân ở mặt trận Đồng Nai — Đặc công U1 & Trung đoàn 4 tại Sân '
                               'bay Biên Hòa',
                      'site': 'Báo Đồng Nai (baodongnai.com.vn)',
                      'url': 'https://baodongnai.com.vn/chien-dich-mau-than-o-mat-tran-dong-nai-130545.html'},
                     {'title': 'Truy điệu 72 liệt sĩ hy sinh trong trận đánh Sân bay Biên Hòa (12/07/2017)',
                      'site': 'Báo VietNamNet (vietnamnet.vn)',
                      'url': 'https://vietnamnet.vn/truy-dieu-72-liet-si-hy-sinh-trong-tran-danh-san-bay-bien-hoa-V58566.html'}],
  'combatants': {'rev': {'factions': ['Tiểu đoàn 1 Đặc công U1 Biên Hòa (Tỉnh ủy & Tỉnh đội Biên Hòa U1)',
                                      'Trung đoàn 4 & Trung đoàn 5 — Sư đoàn Bộ binh 5 (Chủ lực Miền)',
                                      'Trung đoàn Pháo tên lửa ĐKB 274 (Pháo binh Miền) & Đội Biệt động 238 '
                                      'thị xã Biên Hòa'],
                         'commanders': ['Nguyễn Văn Trị (Năm Trị — Bí thư Tỉnh ủy Biên Hòa U1)',
                                        'Trần Công An (Tỉnh đội trưởng Biên Hòa U1)',
                                        'Lê Mạnh Dũng (Đại đội trưởng Đại đội 1 Đặc công U1 Biên Hòa)',
                                        'Bùi Văn Hòa (Trung đội phó Đội Biệt động 238 đánh Tổng kho Long '
                                        'Bình)'],
                         'units': ['Đại đội 1, Tiểu đoàn 1 Đặc công U1 Biên Hòa',
                                   'Tiểu đoàn 1 & Tiểu đoàn 2, Trung đoàn 4 (Sư đoàn 5 Chủ lực Miền)',
                                   'Trung đoàn 5 (Sư đoàn 5), Trung đoàn Pháo ĐKB 274 & Đội Biệt động 238 '
                                   'Biên Hòa'],
                         'strength': 'Các mũi đặc công U1, Tiểu đoàn 1 & 2 Trung đoàn 4 (Sư đoàn 5), Đội '
                                     'Biệt động 238 và pháo phản lực ĐKB 122mm',
                         'casualties': 'Khoảng 150 cán bộ, chiến sĩ hy sinh trong trận đánh Sân bay Biên Hòa '
                                       'đêm 31/01/1968 (phía Mỹ ghi nhận 139 thi thể trong hàng rào sân bay '
                                       'và bắt giữ 25 chiến sĩ); Đại đội 1 Đặc công U1 hầu như hy sinh toàn '
                                       'bộ, chỉ còn 2 chiến sĩ trở về'},
                 'opp': {'factions': ['Không quân Hoa Kỳ (Liên đoàn Không quân Chiến thuật số 3 tại Sân bay '
                                      'Biên Hòa)',
                                      'Sư đoàn Dù 101 Mỹ, Chi đội Thiết giáp Sư đoàn 9 Mỹ & Bộ Tư lệnh Dã '
                                      'chiến II Mỹ (Long Bình)',
                                      'Bộ Tư lệnh Quân đoàn 3 Quân lực Việt Nam Cộng hòa (Biên Hòa)'],
                         'commanders': ['Bộ Tư lệnh Dã chiến II Hoa Kỳ (Long Bình) & Chỉ huy căn cứ Sân bay '
                                        'Biên Hòa'],
                         'units': ['Liên đoàn Không quân Chiến thuật số 3 Mỹ (3rd Tactical Fighter Wing)',
                                   '1 Tiểu đoàn Sư đoàn Dù 101 Mỹ & 1 Chi đội Thiết giáp Sư đoàn 9 Mỹ',
                                   'Cảnh sát bảo vệ căn cứ Sân bay Biên Hòa & Quân đoàn 3 VNCH'],
                         'strength': 'Hệ thống phòng thủ đa tầng kiên cố, hỏa lực không quân trực thăng vũ '
                                     'trang, máy bay AC-47 và xe tăng tiếp viện từ Hóc Bà Thức, Long Bình, '
                                     'Tân Sơn Nhất',
                         'casualties': 'Theo Báo Quân khu 7: 49 xe tăng, thiết giáp bị phá hủy, nhiều máy '
                                       'bay và hàng trăm binh sĩ Mỹ – VNCH thương vong; theo Báo Đồng Nai: '
                                       'hàng chục đến 120 máy bay và hàng chục kho đạn Tổng kho Long Bình bị '
                                       'phá hủy trong toàn đợt Mậu Thân Biên Hòa'}},
  'phases': [{'date': '00h00 – 04h00 ngày 31/01/1968',
              'title': 'Pháo ĐKB mở màn & Đột phá hàng rào phía Đông Sân bay Biên Hòa',
              'desc': 'Pháo tên lửa ĐKB 122mm Trung đoàn 274 và súng cối 82mm dội lửa xuống đường băng, bãi '
                      'đậu máy bay; Đại đội 1 Đặc công U1 cùng Tiểu đoàn 1, Tiểu đoàn 2 (Trung đoàn 4, Sư '
                      'đoàn 5) chia 4 mũi xung phong vượt rào đánh chiếm góc Đông sân bay, trong khi Đội '
                      'Biệt động 238 của Bùi Văn Hòa đánh nổ 24 kho đạn tại điểm cao 53 Tổng kho Long Bình.'},
             {'date': 'Sáng – Chiều 31/01/1968 & Tháng 02/1968',
              'title': 'Huyết chiến trong vòng vây Hóc Bà Thức – Xóm Đồng Lách & Hố chôn ngày 02/02/1968',
              'desc': 'Địch điều Sư đoàn Dù 101, thiết giáp Sư đoàn 9 và máy bay AC-47 bịt kín đường rút; '
                      'hàng trăm chiến sĩ Đặc công U1 và E4/F5 chiến đấu đến hơi thở cuối cùng rồi bị đối '
                      'phương chôn tập thể tại cuối đường băng phía Đông ngày 02/02/1968. Tại Long Bình, tổ '
                      'đặc công Bùi Văn Hòa tiếp tục đánh phá 200 nhà đạn đêm 17/02 trước khi ông hy sinh '
                      'ngày 28/02/1968.'},
             {'date': '2014 – 12/07/2017',
              'title': "Cuộc 'trùng phùng' sau 49 năm nhờ ký ức cựu binh Mỹ – Việt & Lễ truy điệu 72 Liệt sĩ",
              'desc': 'Từ bình luận Internet và không ảnh 1968 của cựu trung sĩ Mỹ Bob Connor cùng Đại tá '
                      'Martin E. Strones kết nối qua KTS Nguyễn Xuân Thắng, AHLLVTND Chế Trung Hiếu, CCB '
                      'Nguyễn Trọng Khiêm và Đại tá Mai Xuân Chiến, Bộ CHQS tỉnh Đồng Nai khai quật 3,5 ha '
                      'từ 18/03 đến 17/05/2017, phát hiện hố chôn tập thể lúc 10h20 ngày 13/04/2017 ở độ sâu '
                      'gần 3m cùng cặp nhẫn vỏ đạn, bi-đông, dép rọ; sáng 12/07/2017 tổ chức lễ truy điệu, '
                      'an táng chung 72 liệt sĩ xác minh danh tính tại Nghĩa trang Liệt sĩ tỉnh Đồng Nai.'}],
  'martyrs': [{'id': 'ls-tap-the-150-liet-si-san-bay-bien-hoa-1968',
               'name': 'Tập thể hơn 150 Liệt sĩ Tiểu đoàn 1 Đặc công U1 Biên Hòa & Trung đoàn 4, Trung đoàn '
                       '5 (Sư đoàn 5) tại Hố chôn tập thể Sân bay Biên Hòa',
               'birthYear': None,
               'sacrificeDate': '31/01/1968',
               'hometown': '23 tỉnh, thành phố trên cả nước (chủ yếu miền Bắc và miền Đông Nam Bộ)',
               'homeProvince': 'Đồng Nai',
               'rankRole': 'Tập thể cán bộ, chiến sĩ Đặc công U1 Biên Hòa & Bộ binh chủ lực Trung đoàn 4, '
                           'Trung đoàn 5 (Sư đoàn 5)',
               'unitRaw': 'Đại đội 1 Tiểu đoàn 1 Đặc công U1 Biên Hòa · Tiểu đoàn 1, Tiểu đoàn 2 Trung đoàn '
                          '4 & Trung đoàn 5 (Sư đoàn 5)',
               'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
               'isCollective': True,
               'enlistmentPeriod': 'Các đơn vị nòng cốt chủ lực Miền (Trung đoàn 4 thành lập 03/02/1965 tại '
                                   'Chiến khu Đ, Sư đoàn 5 thành lập 23/11/1965) và Tiểu đoàn 1 Đặc công U1 '
                                   'Biên Hòa',
               'sacrificeLocation': 'Khu vực đường băng phía Đông Sân bay Biên Hòa (nay thuộc phường Tân '
                                    'Phong, TP. Biên Hòa, tỉnh Đồng Nai)',
               'commemorationNotes': 'Hố chôn tập thể được phát hiện lúc 10h20 ngày 13/04/2017 ở độ sâu gần '
                                     '3m nhờ tư liệu cựu binh Mỹ Bob Connor, Martin E. Strones và cựu binh '
                                     'Việt Nam; 72 liệt sĩ đã được xác minh danh tính thuộc 23 tỉnh, thành, '
                                     'khâm liệm vào 72 quách sành và an táng chung trong một huyệt mộ, khắc '
                                     'tên bia chung tại Nghĩa trang Liệt sĩ tỉnh Đồng Nai sáng 12/07/2017.',
               'cemetery': 'Khu Mộ chung Liệt sĩ Sân bay Biên Hòa Mậu Thân 1968 — Nghĩa trang Liệt sĩ tỉnh '
                           'Đồng Nai (phường Tân Biên, TP. Biên Hòa)',
               'cemeteryId': 'ntls-dong-nai-xuan-loc',
               'level': 'L4',
               'confidence': 0.99,
               'featured': True,
               'awards': [{'awardId': 'anh-hung-llvtnd',
                           'citationLabel': 'Trung đoàn 4, Sư đoàn 5 — Đơn vị Anh hùng Lực lượng vũ trang '
                                            'nhân dân (lần thứ nhất, tháng 09/1973)',
                           'awardedYear': 1973,
                           'isPosthumous': False,
                           'sourceName': 'Báo Quân khu 7 — Trung đoàn 4, Sư đoàn 5: Viết tiếp truyền thống '
                                         'anh hùng',
                           'sourceUrl': 'https://baoquankhu7.vn/trung-doan-4-su-doan-5-viet-tiep-truyen-thong-anh-hung--817133573-0056560s35910gs',
                           'awardVerified': True}],
               'story': 'Đêm Giao thừa rạng sáng 31/01/1968 (Tết Mậu Thân), Đại đội 1 (Tiểu đoàn 1 Đặc công '
                        'U1 Biên Hòa) cùng Tiểu đoàn 1, Tiểu đoàn 2 (Trung đoàn 4, Sư đoàn 5) anh dũng đột '
                        'phá hàng rào Sân bay Biên Hòa, chiến đấu ngoan cường giữa vòng vây hỏa lực không '
                        'quân và thiết giáp địch. Khoảng 150 cán bộ, chiến sĩ đã ngã xuống và bị địch chôn '
                        'tập thể ở cuối đường băng phía Đông ngày 02/02/1968. Sau 49 năm miệt mài tìm kiếm, '
                        'nhờ bình luận trên mạng và không ảnh 1968 của hai cựu binh Mỹ Bob Connor và Đại tá '
                        'Martin E. Strones cùng nỗ lực của KTS Nguyễn Xuân Thắng, AHLLVTND Chế Trung Hiếu, '
                        'CCB Nguyễn Trọng Khiêm và Bộ CHQS tỉnh Đồng Nai, sáng 13/04/2017 hố chôn tập thể '
                        'cùng nhiều di vật xúc động (cặp nhẫn vỏ đạn, bi-đông, dép rọ nhựa, tấm tăng cháy, '
                        'bật lửa) đã được phát hiện và đưa về an nghỉ trang trọng tại Nghĩa trang Liệt sĩ '
                        'tỉnh Đồng Nai ngày 12/07/2017.',
               'sourceName': 'Báo Nhân Dân (Chuyên đề Đặc biệt) — Hành trình tìm mộ liệt sĩ của cựu chiến '
                             'binh Việt Nam và Mỹ',
               'sourceUrl': 'https://special.nhandan.vn/hanh-trinh-tim-mo-liet-si-cua-cuu-chien-binh-VietNam-va-My/',
               'secondarySourceName': 'Báo Dân trí — Hàng trăm hài cốt liệt sĩ ở sân bay Biên Hòa được an '
                                      'táng chung mộ (12/07/2017)',
               'secondarySourceUrl': 'https://dantri.com.vn/thoi-su/hang-tram-hai-cot-liet-si-o-san-bay-bien-hoa-duoc-an-tang-chung-mo-2017071214245917.htm',
               'portraitUrl': 'assets/gallery/bien-hoa-f100-tet-1968.jpg',
               'portraitWidth': 1280,
               'portraitHeight': 990,
               'imageKind': 'memorial',
               'portraitCaption': 'Xác máy bay tiêm kích F-100 Mỹ bị phá hủy trong trận tiến công Sân bay '
                                  'Biên Hòa đêm 31/01/1968.',
               'portraitCredit': 'U.S. Air Force Archives / Wikimedia Commons (Public domain)'},
              {'id': 'ls-le-huu-le-san-bay-bien-hoa-1968',
               'name': 'Lê Hữu Lễ',
               'birthYear': None,
               'sacrificeDate': '31/01/1968',
               'hometown': 'Chiến trường miền Đông Nam Bộ (gia đình tại TP. Thủ Dầu Một, tỉnh Bình Dương)',
               'homeProvince': 'Bình Dương',
               'rankRole': 'Cán bộ, chiến sĩ lực lượng tiến công Sân bay Biên Hòa (Tết Mậu Thân 1968)',
               'unitRaw': 'Lực lượng Đặc công U1 Biên Hòa / Trung đoàn 4, Sư đoàn 5 (Mặt trận Sân bay Biên '
                          'Hòa)',
               'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
               'enlistmentPeriod': 'Tham gia chiến đấu trên chiến trường miền Đông Nam Bộ, từng đóng quân '
                                   'tại Chiến khu Dương Minh Châu trước khi xuất kích trận Sân bay Biên Hòa '
                                   'Tết Mậu Thân 1968',
               'sacrificeLocation': 'Sân bay Biên Hòa, TP. Biên Hòa, tỉnh Đồng Nai',
               'commemorationNotes': 'Nằm trong danh sách 72 liệt sĩ được xác minh danh tính từ hố chôn tập '
                                     'thể Sân bay Biên Hòa và an táng chung, khắc tên bia tưởng niệm ngày '
                                     '12/07/2017 tại Nghĩa trang Liệt sĩ tỉnh Đồng Nai; vợ ông là bà Tạ Thị '
                                     'Kiều Chung (Thủ Dầu Một, Bình Dương) dự lễ đón anh sau gần 50 năm xa '
                                     'cách.',
               'cemetery': 'Khu Mộ chung Liệt sĩ Sân bay Biên Hòa Mậu Thân 1968 — Nghĩa trang Liệt sĩ tỉnh '
                           'Đồng Nai',
               'cemeteryId': 'ntls-dong-nai-xuan-loc',
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Lần cuối cùng đồng chí Lê Hữu Lễ gặp người vợ là bà Tạ Thị Kiều Chung diễn ra tại '
                        'Chiến khu Dương Minh Châu trước khi đơn vị hành quân về hướng Biên Hòa chuẩn bị '
                        'Tổng tiến công Xuân Mậu Thân 1968. Đêm 31/01/1968, ông anh dũng hy sinh trong trận '
                        'đánh Sân bay Biên Hòa và nằm lại gần nửa thế kỷ dưới hố chôn tập thể cuối đường '
                        'băng. Sáng 12/07/2017, sau khi Bộ CHQS tỉnh Đồng Nai và các cựu binh Việt – Mỹ tìm '
                        'thấy hố chôn và xác minh danh sách 72 liệt sĩ, bà Tạ Thị Kiều Chung ở tuổi 75 đã '
                        'nghẹn ngào dự lễ truy điệu đón chồng về yên nghỉ tại Nghĩa trang Liệt sĩ tỉnh Đồng '
                        'Nai.',
               'sourceName': 'Báo Quân khu 7 — Tổ quốc mãi ghi công các anh',
               'sourceUrl': 'https://baoquankhu7.vn/to-quoc-mai-ghi-cong-cac-anh--565633688-004740s35910gs',
               'secondarySourceName': 'Báo Thanh Niên — Truy điệu các liệt sĩ trong trận đánh Tết Mậu Thân ở '
                                      'sân bay Biên Hòa',
               'secondarySourceUrl': 'https://thanhnien.vn/truy-dieu-cac-liet-si-trong-tran-danh-tet-mau-than-o-san-bay-bien-hoa-185679201.htm'},
              {'id': 'ls-bui-xuan-thuoc-san-bay-bien-hoa-1968',
               'name': 'Bùi Xuân Thược',
               'aliasName': 'Báo Nhân Dân ghi Bùi Văn Thược',
               'birthYear': None,
               'sacrificeDate': '31/01/1968',
               'hometown': 'Xã Gia Xuân, huyện Gia Viễn, tỉnh Ninh Bình',
               'homeProvince': 'Ninh Bình',
               'rankRole': 'Chiến sĩ lực lượng tiến công Sân bay Biên Hòa (Tết Mậu Thân 1968)',
               'unitRaw': 'Tiểu đoàn Đặc công U1 Biên Hòa / Trung đoàn 4, Sư đoàn 5 (Mặt trận Sân bay Biên '
                          'Hòa)',
               'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
               'enlistmentPeriod': 'Nhập ngũ từ quê hương Gia Xuân (Gia Viễn, Ninh Bình), hành quân vào Nam '
                                   'chiến đấu khi con còn 5 tháng tuổi',
               'sacrificeLocation': 'Sân bay Biên Hòa, TP. Biên Hòa, tỉnh Đồng Nai',
               'commemorationNotes': 'Khắc tên trên bia chung 72 liệt sĩ trận Sân bay Biên Hòa tại Nghĩa '
                                     'trang Liệt sĩ tỉnh Đồng Nai (an táng ngày 12/07/2017); câu chuyện cảm '
                                     'động của vợ ông (bà Bùi Thị Tuyết) và em gái ông (bà Bùi Thị Cải) được '
                                     'ghi lại trên Báo Nhân Dân và Báo Quân khu 7.',
               'cemetery': 'Khu Mộ chung Liệt sĩ Sân bay Biên Hòa Mậu Thân 1968 — Nghĩa trang Liệt sĩ tỉnh '
                           'Đồng Nai',
               'cemeteryId': 'ntls-dong-nai-xuan-loc',
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Rời quê hương Gia Xuân (Gia Viễn, Ninh Bình) lên đường ra trận khi con còn mới 5 '
                        'tháng tuổi, trước lúc chia tay đồng chí Bùi Xuân Thược dặn vợ là bà Bùi Thị Tuyết ở '
                        'nhà chăm nuôi con chờ ngày đất nước bình yên. Đêm Giao thừa Mậu Thân 31/01/1968, '
                        'ông chiến đấu anh dũng và hy sinh ngay trong khu vực Sân bay Biên Hòa. Sau hơn 50 '
                        'năm gia đình ngóng tin trong vô vọng, tháng 07/2017 khi hố chôn tập thể Sân bay '
                        'Biên Hòa được tìm thấy nhờ tư liệu cựu binh Việt – Mỹ, em gái ông là bà Bùi Thị Cải '
                        'cùng gia đình đã ôm di ảnh anh vào Đồng Nai dự lễ truy điệu, đưa anh về an nghỉ '
                        'cùng đồng đội.',
               'sourceName': 'Báo Quân khu 7 — Tổ quốc mãi ghi công các anh',
               'sourceUrl': 'https://baoquankhu7.vn/to-quoc-mai-ghi-cong-cac-anh--565633688-004740s35910gs',
               'secondarySourceName': "Báo Nhân Dân — Cuộc 'trùng phùng' từ bức ảnh đặc biệt",
               'secondarySourceUrl': 'https://nhandan.vn/cuoc-trung-phung-tu-buc-anh-dac-biet-post623326.html'},
              {'id': 'ls-ngo-van-bang-san-bay-bien-hoa-1968',
               'name': 'Ngô Văn Bảng',
               'birthYear': None,
               'sacrificeDate': '31/01/1968',
               'hometown': 'Tỉnh Bắc Ninh',
               'homeProvince': 'Bắc Ninh',
               'rankRole': 'Chiến sĩ lực lượng tiến công Sân bay Biên Hòa (Tết Mậu Thân 1968)',
               'unitRaw': 'Tiểu đoàn 1 Trung đoàn 4 / Trung đoàn 5 (Sư đoàn 5) & Đại đội Đặc công Biên Hòa',
               'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
               'enlistmentPeriod': 'Nhập ngũ tại tỉnh Bắc Ninh, vượt Trường Sơn vào chiến trường miền Đông '
                                   'Nam Bộ tham gia Tổng tiến công Xuân Mậu Thân 1968',
               'sacrificeLocation': 'Sân bay Biên Hòa, TP. Biên Hòa, tỉnh Đồng Nai',
               'commemorationNotes': 'Thuộc danh sách 72 liệt sĩ xác minh danh tính từ hố chôn tập thể Sân '
                                     'bay Biên Hòa và an táng chung ngày 12/07/2017 tại Nghĩa trang Liệt sĩ '
                                     'tỉnh Đồng Nai; con gái ông là bà Ngô Thị Thanh (Bắc Ninh) ôm di ảnh '
                                     'cha dự lễ truy điệu.',
               'cemetery': 'Khu Mộ chung Liệt sĩ Sân bay Biên Hòa Mậu Thân 1968 — Nghĩa trang Liệt sĩ tỉnh '
                           'Đồng Nai',
               'cemeteryId': 'ntls-dong-nai-xuan-loc',
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Trước ngày khoác ba lô rời Bắc Ninh vào Nam chiến đấu, liệt sĩ Ngô Văn Bảng ôm cô '
                        'con gái nhỏ Ngô Thị Thanh vào lòng, dặn dò con ở nhà ngoan với mẹ và bà ngoại rồi '
                        'hứa ngày chiến thắng sẽ trở về. Rạng sáng 31/01/1968, ông anh dũng ngã xuống trong '
                        'trận tập kích Sân bay Biên Hòa. Nhờ hồ sơ rà soát giữa 23 tỉnh, thành sau khi phát '
                        'hiện hố chôn tập thể ngày 13/04/2017 từ manh mối cựu binh Mỹ – Việt, tên tuổi ông '
                        'được xác minh trong danh sách 72 liệt sĩ và tổ chức lễ truy điệu trang trọng ngày '
                        '12/07/2017 tại Nghĩa trang Liệt sĩ tỉnh Đồng Nai.',
               'sourceName': 'Báo VietNamNet — Truy điệu 72 liệt sĩ hy sinh trong trận đánh sân bay Biên Hòa',
               'sourceUrl': 'https://vietnamnet.vn/truy-dieu-72-liet-si-hy-sinh-trong-tran-danh-san-bay-bien-hoa-V58566.html',
               'secondarySourceName': 'Báo VnExpress — Cặp nhẫn bằng vỏ đạn trong hố chôn liệt sĩ ở sân bay '
                                      'Biên Hòa',
               'secondarySourceUrl': 'https://vnexpress.net/cap-nhan-bang-vo-dan-trong-ho-chon-liet-si-o-san-bay-bien-hoa-3612540.html'},
              {'id': 'ls-vu-doan-ket-san-bay-bien-hoa-1968',
               'name': 'Vũ Đoàn Kết',
               'birthYear': None,
               'sacrificeDate': '31/01/1968',
               'hometown': 'Tỉnh Hải Dương',
               'homeProvince': 'Hải Dương',
               'rankRole': 'Chiến sĩ lực lượng tiến công Sân bay Biên Hòa (Tết Mậu Thân 1968)',
               'unitRaw': 'Tiểu đoàn 1 Trung đoàn 4 / Trung đoàn 5 (Sư đoàn 5) & Đại đội Đặc công Biên Hòa',
               'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
               'enlistmentPeriod': 'Nhập ngũ tại tỉnh Hải Dương, hành quân chi viện chiến trường miền Đông '
                                   'Nam Bộ trong kháng chiến chống Mỹ',
               'sacrificeLocation': 'Sân bay Biên Hòa, TP. Biên Hòa, tỉnh Đồng Nai',
               'commemorationNotes': 'Thuộc danh sách 72 liệt sĩ được xác minh danh tính từ hố chôn tập thể '
                                     'Sân bay Biên Hòa và an táng chung ngày 12/07/2017 tại Nghĩa trang Liệt '
                                     'sĩ tỉnh Đồng Nai; em trai ông là ông Vũ Đình Keo (Hải Dương) mang nắm '
                                     'đất quê hương vào đắp lên phần mộ chung.',
               'cemetery': 'Khu Mộ chung Liệt sĩ Sân bay Biên Hòa Mậu Thân 1968 — Nghĩa trang Liệt sĩ tỉnh '
                           'Đồng Nai',
               'cemeteryId': 'ntls-dong-nai-xuan-loc',
               'level': 'L4',
               'confidence': 0.98,
               'awards': [],
               'story': 'Liệt sĩ Vũ Đoàn Kết quê tỉnh Hải Dương, hy sinh anh dũng rạng sáng 31/01/1968 trong '
                        'đội hình tiến công Sân bay Biên Hòa dịp Tết Mậu Thân. Suốt gần nửa thế kỷ, cha mẹ '
                        'và gia đình ông tìm kiếm phần mộ khắp chiến trường phía Nam nhưng không thấy dấu '
                        'tích. Khi hố chôn tập thể tại vườn tràm phía Đông Sân bay Biên Hòa được phát hiện '
                        'ngày 13/04/2017 và danh tính 72 liệt sĩ được xác minh, sáng 12/07/2017 em trai ông '
                        'là ông Vũ Đình Keo đã mang nắm đất quê hương Hải Dương vào Nghĩa trang Liệt sĩ tỉnh '
                        'Đồng Nai rải xuống huyệt mộ chung tiễn đưa anh trai về đất mẹ.',
               'sourceName': 'Báo VietNamNet — Truy điệu 72 liệt sĩ hy sinh trong trận đánh sân bay Biên Hòa',
               'sourceUrl': 'https://vietnamnet.vn/truy-dieu-72-liet-si-hy-sinh-trong-tran-danh-san-bay-bien-hoa-V58566.html',
               'secondarySourceName': 'Báo Dân trí — Hàng trăm hài cốt liệt sĩ ở sân bay Biên Hòa được an '
                                      'táng chung mộ',
               'secondarySourceUrl': 'https://dantri.com.vn/thoi-su/hang-tram-hai-cot-liet-si-o-san-bay-bien-hoa-duoc-an-tang-chung-mo-2017071214245917.htm'},
              {'id': 'ls-bui-van-hoa-bien-hoa-1968',
               'name': 'Bùi Văn Hòa',
               'aliasName': 'Bùi Văn Hai (tên cúng cơm: Bùi Văn Đực)',
               'birthYear': 1940,
               'sacrificeDate': '28/02/1968',
               'hometown': 'Xã Nhị Bình, huyện Châu Thành, tỉnh Tiền Giang',
               'homeProvince': 'Tiền Giang',
               'rankRole': 'Trung đội phó Đội Biệt động 238 thị xã Biên Hòa – Trinh sát Đặc công U1, Anh '
                           'hùng LLVTND Giải phóng',
               'unitRaw': 'Đội Biệt động 238 thị xã Biên Hòa & Đại đội 2 Đặc công U1 Biên Hòa (Tỉnh đội Biên '
                          'Hòa)',
               'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
               'enlistmentPeriod': 'Nhập ngũ ngày 16/05/1961 vào bộ đội miền Đông (đơn vị U50 Tỉnh đội Biên '
                                   'Hòa), sau chuyển sang Đại đội 2 Đặc công U1 và Đội Biệt động 238 thị xã '
                                   'Biên Hòa',
               'partyYouthStatus': 'Đảng viên Đảng Cộng sản Việt Nam',
               'sacrificeLocation': 'Mặt trận Biên Hòa – khu vực Tổng kho Long Bình (hy sinh ngày 28/02/1968 '
                                    'khi đi trinh sát chuẩn bị trận đánh mới)',
               'commemorationNotes': 'Truy tặng danh hiệu Anh hùng Lực lượng vũ trang nhân dân Giải phóng '
                                     'ngày 10/02/1970; năm 2007 TP. Biên Hòa đặt tên đường Bùi Văn Hòa dài 5 '
                                     'km đi ngang qua khu vực Tổng kho Long Bình cũ.',
               'cemetery': 'Nghĩa trang Liệt sĩ tỉnh Đồng Nai, TP. Biên Hòa',
               'cemeteryId': 'ntls-dong-nai-xuan-loc',
               'level': 'L4',
               'confidence': 0.99,
               'featured': True,
               'awards': [{'awardId': 'anh-hung-llvtnd',
                           'citationLabel': 'Anh hùng Lực lượng vũ trang nhân dân Giải phóng (Truy tặng ngày '
                                            '10/02/1970)',
                           'awardedYear': 1970,
                           'isPosthumous': True,
                           'decisionDate': '1970-02-10',
                           'sourceName': 'Chuyên trang Câu chuyện Lịch sử — Anh hùng Bùi Văn Hòa',
                           'sourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-bui-van-hoa',
                           'awardVerified': True},
                          {'awardId': 'huan-chuong-chien-cong',
                           'citationLabel': '2 Huân chương Chiến công Giải phóng hạng Nhất',
                           'awardedYear': None,
                           'isPosthumous': False,
                           'sourceName': 'Chuyên trang Câu chuyện Lịch sử — Anh hùng Bùi Văn Hòa',
                           'sourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-bui-van-hoa',
                           'awardVerified': True}],
               'story': 'Xuất thân nghèo khó ở Nhị Bình (Châu Thành, Tiền Giang), nhập ngũ ngày 16/05/1961, '
                        'Bùi Văn Hòa trở thành mũi trinh sát đặc công quả cảm bậc nhất của Mặt trận Biên Hòa '
                        'U1. Ông đã tham gia 21 trận đánh, trong đó 9 lần tập kích Tổng kho liên hợp hậu cần '
                        'Long Bình; riêng 4 trận lớn đã cùng đồng đội phá hủy 48 nhà kho (hơn 1,24 triệu quả '
                        'đạn pháo, 3.570 thùng thuốc nổ, 47 xe cơ giới) và loại khỏi vòng chiến 705 tên '
                        'địch. Đêm mở màn Tổng tiến công Xuân Mậu Thân 1968, ông chỉ huy mũi 6 chiến sĩ đánh '
                        'nổ 24 kho đạn tại điểm cao 53 Long Bình; đêm 17/02/1968 tiếp tục dùng B40, B41 và '
                        'cối 60mm phá hủy 200 nhà để đạn, trước khi anh dũng hy sinh ngày 28/02/1968 trong '
                        'lúc đi điều tra mục tiêu cho trận đánh mới.',
               'sourceName': 'Chuyên trang Câu chuyện Lịch sử — Anh hùng Bùi Văn Hòa',
               'sourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-bui-van-hoa',
               'secondarySourceName': 'Chuyên trang Câu chuyện Lịch sử — Anh hùng Liệt sĩ Bùi Văn Hòa và con '
                                      'đường mang tên ông tại Long Bình',
               'secondarySourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/anh-hung-liet-si-bui-van-hoa'},
              {'id': 'ls-nguyen-van-tri-u1-bien-hoa-1969',
               'name': 'Nguyễn Văn Trị (Năm Trị)',
               'aliasName': 'Nguyễn Sơn Hà · bí danh Năm Kiệm, Năm Trị',
               'birthYear': None,
               'sacrificeDate': '1969',
               'hometown': 'Xã Tân Triều (nay là xã Tân Bình), huyện Vĩnh Cửu, tỉnh Đồng Nai',
               'homeProvince': 'Đồng Nai',
               'rankRole': 'Khu ủy viên Miền Đông – Bí thư Tỉnh ủy Biên Hòa (U1) giai đoạn 09/1965–10/1968',
               'unitRaw': 'Tỉnh ủy Biên Hòa (mật danh U1) & Khu ủy Miền Đông Nam Bộ',
               'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
               'enlistmentPeriod': 'Tham gia cách mạng từ tháng 10/1945 tại quận Tân Uyên; Tỉnh đội trưởng '
                                   'dân quân Biên Hòa đầu tiên (1947); Bí thư Tỉnh ủy Biên Hòa (1961–1964) '
                                   'và Bí thư Tỉnh ủy U1 (09/1965–10/1968)',
               'partyYouthStatus': 'Đảng viên Đảng Lao động Việt Nam · Khu ủy viên Miền Đông · Bí thư Tỉnh '
                                   'ủy Biên Hòa U1',
               'sacrificeLocation': 'Khu vực huyện Xuân Lộc, tỉnh Đồng Nai (rơi vào ổ phục kích cùng tiểu '
                                    'đội bảo vệ khi đưa Nghị quyết Hội nghị Trung ương Cục lần thứ 9 về '
                                    'chiến trường)',
               'commemorationNotes': 'Tên đồng chí được đặt cho tuyến đường trung tâm ven sông Đồng Nai chạy '
                                     'qua trước UBND tỉnh Đồng Nai tại TP. Biên Hòa; ghi danh trang trọng '
                                     'tại Khu Di tích Căn cứ Tỉnh ủy Biên Hòa U1 (xã Thanh Bình, huyện Trảng '
                                     'Bom).',
               'cemetery': 'Nghĩa trang Liệt sĩ tỉnh Đồng Nai & Khu Di tích Căn cứ Tỉnh ủy Biên Hòa U1 '
                           '(Trảng Bom)',
               'cemeteryId': 'ntls-dong-nai-xuan-loc',
               'level': 'L4',
               'confidence': 0.99,
               'awards': [],
               'story': 'Là con trai duy nhất của thầy giáo yêu nước Nguyễn Văn Vận ở làng Tân Triều (Vĩnh '
                        'Cửu, Đồng Nai) và từng đỗ bằng Diplôme trường Pétrus Ký (Sài Gòn), đồng chí Nguyễn '
                        'Văn Trị dấn thân vào cách mạng từ năm 1945 và giữ trọng trách Bí thư Tỉnh ủy Biên '
                        'Hòa (U1) suốt giai đoạn ác liệt 09/1965–10/1968. Dưới sự lãnh đạo trực tiếp của ông '
                        'cùng Tỉnh ủy U1, lực lượng vũ trang và Đặc công Biên Hòa đã liên tiếp mở những trận '
                        'tập kích chấn động vào Sân bay Biên Hòa, Tổng kho Long Bình và Chiến dịch Tết Mậu '
                        'Thân 1968. Một đêm năm 1969, trên đường cùng tiểu đội bảo vệ đưa Nghị quyết Hội '
                        'nghị Trung ương Cục lần thứ 9 từ Tây Ninh về chiến trường, đồng chí lọt ổ phục kích '
                        'của địch tại Xuân Lộc và anh dũng hy sinh cùng toàn tiểu đội.',
               'sourceName': 'Thư viện tỉnh Đồng Nai — Tiểu sử đồng chí Nguyễn Văn Trị, Nguyên Bí thư Tỉnh '
                             'ủy Biên Hòa',
               'sourceUrl': 'https://www.thuviendongnai.gov.vn/baiviet2016/ncdhthoai/Lists/Posts/Post.aspx?ID=11',
               'secondarySourceName': 'Báo Đồng Nai — Căn cứ địa anh hùng (Tỉnh ủy Biên Hòa U1)',
               'secondarySourceUrl': 'https://baodongnai.com.vn/can-cu-dia-anh-hung-10900.html'}]}]

DAY500_EXTRA_MARTYRS = {'vanh-dai-diet-my-hoa-vang-dai-loc-1965-1972': [{'id': 'ls-nguyen-thi-xuan-mai-hoa-vang-1973',
                                                  'name': 'Nguyễn Thị Xuân Mai',
                                                  'birthYear': 1948,
                                                  'ageAtSacrifice': 25,
                                                  'sacrificeDate': '28/01/1973',
                                                  'hometown': 'Huyện Điện Bàn (nay là thị xã Điện Bàn), tỉnh '
                                                              'Quảng Nam',
                                                  'homeProvince': 'Quảng Nam',
                                                  'rankRole': 'Trung đội trưởng Trung đội nữ Lê Thị Hồng '
                                                              'Gấm, Đại đội 2, Khu II Hòa Vang',
                                                  'unit': 'Trung đội nữ Lê Thị Hồng Gấm, Đại đội 2, Khu II '
                                                          'Hòa Vang (Mặt trận 44 Quảng Đà)',
                                                  'unitRaw': 'Trung đội nữ Lê Thị Hồng Gấm, Đại đội 2, Khu '
                                                             'II Hòa Vang (Mặt trận 44 Quảng Đà)',
                                                  'unitCode': 'R20 / Biệt động Đà Nẵng',
                                                  'enlistmentPeriod': 'Nguyên y tá Bệnh xá 79 (Mặt trận 44 '
                                                                      'Quảng Đà), cuối năm 1968 chuyển về '
                                                                      'Đại đội 2 Khu II Hòa Vang; từ tháng '
                                                                      '02/1972 làm Trung đội trưởng Trung '
                                                                      'đội nữ Lê Thị Hồng Gấm gồm 28 nữ '
                                                                      'chiến sĩ',
                                                  'sacrificeLocation': 'Chốt An Tân – thôn Dương Lâm 2, xã '
                                                                       'Hòa Phong, huyện Hòa Vang, TP. Đà '
                                                                       'Nẵng (căn hầm tránh pháo nhà ông '
                                                                       'Nguyễn Phẩm)',
                                                  'commemorationNotes': 'Bộ Tư lệnh Mặt trận 4 Quảng Đà tặng '
                                                                        "danh hiệu 'Tổ chiến đấu anh dũng "
                                                                        "Nguyễn Thị Xuân Mai'; Đại đội 2 Khu "
                                                                        'II Hòa Vang được phong tặng danh '
                                                                        'hiệu Anh hùng LLVTND năm 2018; Bia '
                                                                        'chiến tích Trung đội nữ Lê Thị Hồng '
                                                                        'Gấm tại thôn Dương Lâm 2 (xã Hòa '
                                                                        'Phong, Hòa Vang) khắc bức họa 3 nữ '
                                                                        'liệt sĩ cùng bức thư của chị; bản '
                                                                        'gốc lá thư được hiến tặng lưu giữ '
                                                                        'tại Bảo tàng Quân khu 5.',
                                                  'cemetery': 'Nghĩa trang Liệt sĩ xã Hòa Phong / Thành phố '
                                                              'Đà Nẵng (Hòa Vang)',
                                                  'cemeteryId': 'ntls-hoa-vang-da-nang',
                                                  'level': 'L4',
                                                  'confidence': 1.0,
                                                  'awards': [{'awardId': 'anh-hung-llvtnd',
                                                              'citationLabel': 'Đại đội 2, Khu II Hòa Vang '
                                                                               '(đơn vị có Trung đội nữ Lê '
                                                                               'Thị Hồng Gấm) — Anh hùng Lực '
                                                                               'lượng vũ trang nhân dân '
                                                                               '(2018)',
                                                              'awardedYear': 2018,
                                                              'isPosthumous': True,
                                                              'sourceName': 'Sự kiện và Nhân chứng — Báo '
                                                                            'Quân đội nhân dân',
                                                              'sourceUrl': 'https://sknc.qdnd.vn/nhan-vat/lan-toa-nhat-ky-thoi-chien-tranh-503706',
                                                              'awardVerified': True}],
                                                  'letter': {'kind': 'thu',
                                                             'writtenDate': '25/01/1973',
                                                             'extent': 'trich',
                                                             'text': 'Chiến Chinh - em yêu quý!... Chị ước '
                                                                     'sao tuổi xuân cứ kéo dài thêm nữa để '
                                                                     'có thể sau chiến tranh tiếp tục vào '
                                                                     'trường thực hiện cho trọn vẹn ước vọng '
                                                                     'của đời mình. Ôi có lớp người nào mang '
                                                                     'nhiều khát vọng như lớp người chúng ta '
                                                                     'đang sống... Hai bông mua chị để trong '
                                                                     'gùi là kỷ vật chị để lại cho em, một '
                                                                     'bông mừng chiến công của em còn một '
                                                                     'bông nếu sau này em còn sống hãy đặt '
                                                                     'lên mộ chị... Hãy chiến đấu như những '
                                                                     'người cộng sản, lời chúc của em cũng '
                                                                     'là lời thề của chị, trận đánh sắp bắt '
                                                                     'đầu.',
                                                             'editorNote': 'Trích lá thư cuối cùng của Trung '
                                                                           'đội trưởng Nguyễn Thị Xuân Mai '
                                                                           'viết đêm 25/01/1973 gửi đồng đội '
                                                                           'Trần Chiến Chinh, đặt dưới hai '
                                                                           'bông hoa mua trong chiếc gùi '
                                                                           "trước trận 'Cắm cờ giữ đất' ngày "
                                                                           '28/01/1973 tại Dương Lâm (Hòa '
                                                                           'Phong, Hòa Vang).',
                                                             'sourceName': 'Báo Nhân Dân & Sự kiện và Nhân '
                                                                           'chứng (Báo Quân đội nhân dân)',
                                                             'sourceUrl': 'https://nhandan.vn/ky-uc-dat-lua-hoa-vang-ky-2-post959947.html',
                                                             'heldAt': 'Bảo tàng Quân khu 5 & khắc trên Bia '
                                                                       'chiến tích Trung đội nữ Lê Thị Hồng '
                                                                       'Gấm (thôn Dương Lâm 2, xã Hòa Phong, '
                                                                       'Hòa Vang, TP. Đà Nẵng)',
                                                             'textVerified': False},
                                                  'story': 'Sinh năm 1948 quê Điện Bàn (Quảng Nam), từ nữ y '
                                                           'tá Bệnh xá 79 trưởng thành làm Trung đội trưởng '
                                                           'Trung đội nữ Lê Thị Hồng Gấm (Đại đội 2, Khu II '
                                                           'Hòa Vang), chị Nguyễn Thị Xuân Mai chỉ huy tổ 3 '
                                                           'nữ chiến sĩ cùng Hồ Thị Hồng Vân (Hòa Tiến) và '
                                                           "Ông Thị Minh Nguyệt (Hòa Châu) đánh trận 'Cắm cờ "
                                                           "giữ đất' ngày 28/01/1973 tại Dương Lâm – An Tân "
                                                           '(Hòa Phong, Hòa Vang), ngay sau ngày ký Hiệp '
                                                           'định Paris. Đánh bật trên 20 đợt phản kích của '
                                                           'cả tiểu đoàn địa phương quân có xe tăng, pháo '
                                                           'binh, máy bay yểm trợ từ 8 giờ sáng đến 15 giờ '
                                                           'chiều, khi hết đạn cả ba chị bẻ gãy súng và anh '
                                                           'dũng hy sinh. Trước lúc xuất trận đêm '
                                                           '25/01/1973, chị để lại hai bông hoa mua cùng bức '
                                                           'thư bất hủ gửi đồng đội Trần Chiến Chinh nay lưu '
                                                           'giữ tại Bảo tàng Quân khu 5.',
                                                  'sourceName': 'Báo Nhân Dân',
                                                  'sourceUrl': 'https://nhandan.vn/ky-uc-dat-lua-hoa-vang-ky-2-post959947.html',
                                                  'secondarySourceName': 'Báo Đà Nẵng',
                                                  'secondarySourceUrl': 'https://baodanang.vn/bia-chien-tich-trung-doi-nu-le-thi-hong-gam-3237317.html',
                                                  'portraitUrl': 'assets/gallery/dai-tuong-niem-hoa-vang.jpg',
                                                  'portraitWidth': 1280,
                                                  'portraitHeight': 718,
                                                  'imageKind': 'memorial',
                                                  'portraitCaption': 'Đài Tưởng niệm Liệt sĩ huyện Hòa Vang '
                                                                     '(TP. Đà Nẵng) — nơi tưởng niệm các Anh '
                                                                     'hùng Liệt sĩ và Trung đội nữ Lê Thị '
                                                                     'Hồng Gấm.',
                                                  'portraitCredit': 'Wikimedia Commons (CC BY-SA 3.0)'}],
 'biet-dong-da-nang-k20-thanh-khe-1965-1968': [{'id': 'ls-tran-thi-chien-k20-da-nang-1972',
                                                'name': 'Trần Thị Chiến',
                                                'birthYear': 1951,
                                                'ageAtSacrifice': 21,
                                                'sacrificeDate': '07/11/1972',
                                                'hometown': 'Xã Điện Thọ, thị xã Điện Bàn, tỉnh Quảng Nam',
                                                'homeProvince': 'Quảng Nam',
                                                'rankRole': 'Đội trưởng Đội Biệt động K20, Quận Nhất, thành '
                                                            'phố Đà Nẵng — Anh hùng LLVTND',
                                                'unit': 'Đội Biệt động K20 (Đại đội Biệt động Lê Độ), Quận '
                                                        'Nhất, TP. Đà Nẵng',
                                                'unitRaw': 'Đội Biệt động K20 (Đại đội Biệt động Lê Độ), '
                                                           'Quận Nhất, thành phố Đà Nẵng',
                                                'unitCode': 'R20 / Biệt động Đà Nẵng',
                                                'enlistmentPeriod': 'Tham gia cách mạng năm 1970 (khi 19 '
                                                                    'tuổi), chiến đấu trong Đại đội Biệt '
                                                                    'động Lê Độ và giữ chức Đội trưởng Đội '
                                                                    'Biệt động K20 Quận Nhất Đà Nẵng',
                                                'partyYouthStatus': 'Đảng viên Đảng Cộng sản Việt Nam',
                                                'sacrificeLocation': 'Cánh đồng Giáng La, xã Điện Thọ, thị '
                                                                     'xã Điện Bàn, tỉnh Quảng Nam',
                                                'commemorationNotes': 'Truy tặng danh hiệu Anh hùng LLVTND '
                                                                      'theo Quyết định số 633/2005/QĐ/CTN '
                                                                      'ngày 24/06/2005 của Chủ tịch nước; '
                                                                      'chân dung chị mặc áo đỏ đứng bên xe '
                                                                      'máy được họa sĩ Giang Nguyên Thái ký '
                                                                      'họa năm 1972 và in trong tập sách '
                                                                      "'Quảng Nam trong ký họa thời kháng "
                                                                      "chiến giai đoạn 1960–1975'.",
                                                'cemetery': 'Nghĩa trang Liệt sĩ thị xã Điện Bàn / Công viên '
                                                            'Tưởng niệm Ngũ Hành Sơn – K20',
                                                'cemeteryId': 'kdt-k20-ngu-hanh-son-da-nang',
                                                'level': 'L4',
                                                'confidence': 1.0,
                                                'awards': [{'awardId': 'anh-hung-llvtnd',
                                                            'citationLabel': 'Anh hùng Lực lượng vũ trang '
                                                                             'nhân dân (Quyết định số '
                                                                             '633/2005/QĐ/CTN ngày '
                                                                             '24/06/2005)',
                                                            'awardedYear': 2005,
                                                            'isPosthumous': True,
                                                            'decisionDate': '2005-06-24',
                                                            'sourceName': 'Báo Nhân Dân',
                                                            'sourceUrl': 'https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html',
                                                            'awardVerified': True}],
                                                'story': 'Sinh năm 1951 tại xã Điện Thọ (Điện Bàn, Quảng '
                                                         'Nam), tham gia cách mạng năm 1970 khi mới 19 tuổi '
                                                         'và nhanh chóng trưởng thành làm Đội trưởng Đội '
                                                         'Biệt động K20 Quận Nhất Đà Nẵng (thuộc lực lượng '
                                                         'Biệt động Lê Độ), chị Trần Thị Chiến lập nhiều '
                                                         'chiến công đánh thẳng vào sào huyệt địch trong nội '
                                                         'đô. Ngày 07/11/1972, bị địch bắt và tra tấn dã man '
                                                         'nhưng kiên quyết không hé răng khai báo đồng đội '
                                                         'hay đường dây, chị mưu trí dẫn địch về đồng Giáng '
                                                         'La quê nhà với hy vọng đồng đội giải vây hoặc được '
                                                         'ngã xuống trên đất quê hương. Khi địch ép cha ruột '
                                                         'khuyên con đầu hàng, ông chỉ thẳng mặt quân thù '
                                                         "nói: 'Nó lớn rồi, tự nó suy nghĩ việc gì đúng, "
                                                         "việc chi sai, tôi không can thiệp'; chị hy sinh "
                                                         'bất khuất ở tuổi 21.',
                                                'sourceName': 'Báo Đà Nẵng',
                                                'sourceUrl': 'https://baodanang.vn/nguoi-con-gai-anh-hung-3034934.html',
                                                'secondarySourceName': 'Báo Nhân Dân',
                                                'secondarySourceUrl': 'https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html'},
                                               {'id': 'ls-dang-lu-son-hai-da-nang-1966',
                                                'name': 'Đặng Lữ (Sơn Hải)',
                                                'aliasName': 'Sơn Hải',
                                                'birthYear': 1938,
                                                'ageAtSacrifice': 28,
                                                'sacrificeDate': '12/09/1966',
                                                'hometown': 'Hòa Cường, quận Hải Châu, thành phố Đà Nẵng',
                                                'homeProvince': 'Đà Nẵng',
                                                'rankRole': 'Bí thư Quận ủy Sông Đà (nay là quận Sơn Trà), '
                                                            'thành phố Đà Nẵng — Anh hùng LLVTND',
                                                'unit': 'Quận ủy Sông Đà (Sơn Trà), Đặc khu ủy Quảng Đà, TP. '
                                                        'Đà Nẵng',
                                                'unitRaw': 'Quận ủy Sông Đà (nay là quận Sơn Trà), Đặc khu '
                                                           'ủy Quảng Đà, thành phố Đà Nẵng',
                                                'unitCode': 'R20 / Biệt động Đà Nẵng',
                                                'enlistmentPeriod': 'Tham gia cách mạng từ năm 1954; bám trụ '
                                                                    'hoạt động bí mật trong nội đô Đà Nẵng, '
                                                                    'xây dựng cơ sở và giữ cương vị Bí thư '
                                                                    'Quận ủy Sông Đà',
                                                'partyYouthStatus': 'Đảng viên Đảng Cộng sản Việt Nam (Bí '
                                                                    'thư Quận ủy Sông Đà)',
                                                'sacrificeLocation': 'Chiến trường nội đô thành phố Đà Nẵng '
                                                                     '(khu vực quận Sông Đà / Sơn Trà)',
                                                'commemorationNotes': 'Truy tặng danh hiệu Anh hùng LLVTND '
                                                                      'theo Quyết định số 633/2005/QĐ/CTN '
                                                                      'ngày 24/06/2005 của Chủ tịch nước.',
                                                'cemetery': 'Nghĩa trang Liệt sĩ Thành phố Đà Nẵng',
                                                'cemeteryId': 'ntls-hoa-vang-da-nang',
                                                'level': 'L4',
                                                'confidence': 1.0,
                                                'awards': [{'awardId': 'anh-hung-llvtnd',
                                                            'citationLabel': 'Anh hùng Lực lượng vũ trang '
                                                                             'nhân dân (Quyết định số '
                                                                             '633/2005/QĐ/CTN ngày '
                                                                             '24/06/2005)',
                                                            'awardedYear': 2005,
                                                            'isPosthumous': True,
                                                            'decisionDate': '2005-06-24',
                                                            'sourceName': 'Báo Nhân Dân',
                                                            'sourceUrl': 'https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html',
                                                            'awardVerified': True}],
                                                'story': 'Sinh năm 1938 tại Hòa Cường (quận Hải Châu, TP. Đà '
                                                         'Nẵng), đồng chí Đặng Lữ (bí danh Sơn Hải) tham gia '
                                                         'cách mạng từ năm 1954 và đảm nhiệm cương vị Bí thư '
                                                         'Quận ủy Sông Đà (nay là quận Sơn Trà) giữa lòng '
                                                         'căn cứ quân sự liên hợp khổng lồ của Mỹ – ngụy tại '
                                                         'Đà Nẵng. Kiên cường bám dân, giữ vững cơ sở và tổ '
                                                         'chức phong trào đấu tranh đô thị trong hoàn cảnh '
                                                         'địch kìm kẹp gắt gao, đồng chí anh dũng hy sinh '
                                                         'ngày 12/09/1966 khi mới 28 tuổi và được Nhà nước '
                                                         'truy tặng danh hiệu Anh hùng LLVTND ngày '
                                                         '24/06/2005.',
                                                'sourceName': 'Báo Nhân Dân',
                                                'sourceUrl': 'https://nhandan.vn/truy-tang-phong-tang-danh-hieu-anh-hung-luc-luong-vu-trang-nhan-dan-cho-313-ca-nhan-va-don-vi-post404946.html',
                                                'secondarySourceName': 'Chuyên trang Câu chuyện Lịch sử',
                                                'secondarySourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/nguoi-bi-thu-tre-giu-lua-da-nang-dang-lu'}],
 'tran-nui-thanh-quang-nam-1965': [{'id': 'ls-ho-truyen-nui-thanh-1967',
                                    'name': 'Hồ Truyền (Hồ Dậu)',
                                    'aliasName': 'Hồ Dậu',
                                    'birthYear': 1920,
                                    'ageAtSacrifice': 47,
                                    'sacrificeDate': '20/05/1967',
                                    'hometown': 'Xã đảo Tam Hải, huyện Núi Thành, tỉnh Quảng Nam',
                                    'homeProvince': 'Quảng Nam',
                                    'rankRole': 'Ủy viên Ban Thường vụ Tỉnh ủy Quảng Nam, Bí thư Huyện ủy '
                                                'Nam Tam Kỳ, Chính ủy Mặt trận Chu Lai — Anh hùng LLVTND',
                                    'unit': 'Tỉnh ủy Quảng Nam, Huyện ủy Nam Tam Kỳ & Bộ Chỉ huy Mặt trận '
                                            'Chu Lai',
                                    'unitRaw': 'Ban Thường vụ Tỉnh ủy Quảng Nam, Huyện ủy Nam Tam Kỳ & Bộ '
                                               'Chỉ huy Mặt trận Chu Lai',
                                    'unitCode': 'D70 Quảng Nam / V16 Đặc công',
                                    'familyInfo': 'Vợ ông là nữ cán bộ cách mạng kiên trung Liệt sĩ Trần Thị '
                                                  'Đoa (1921–1968, hy sinh trong trận càn của địch năm '
                                                  '1968); người con gái cả là Anh hùng LLVTND Hồ Thị Kim '
                                                  'Thanh (phong tặng năm 2018) — gia đình đặc biệt có cả cha '
                                                  'và con gái cùng là Anh hùng LLVTND.',
                                    'enlistmentPeriod': 'Tham gia cách mạng từ năm 1935, vào Đảng năm 1939; '
                                                        'năm 1955 trở lại miền Nam hoạt động bí mật, giữ '
                                                        'chức Bí thư Huyện ủy Tiên Phước, Bí thư Huyện ủy '
                                                        'Nam Tam Kỳ, Chính ủy Mặt trận Chu Lai; chỉ huy 30 '
                                                        'trận đánh và xây dựng 650 cơ sở',
                                    'partyYouthStatus': 'Đảng viên Đảng Cộng sản Việt Nam (kết nạp năm 1939, '
                                                        'Ủy viên Ban Thường vụ Tỉnh ủy Quảng Nam)',
                                    'sacrificeLocation': 'Hầm bí mật cơ sở cách mạng tại xã Tam Hiệp, huyện '
                                                         'Núi Thành, tỉnh Quảng Nam',
                                    'commemorationNotes': 'Truy tặng danh hiệu Anh hùng LLVTND năm 2010 vì '
                                                          'công lao lãnh đạo xây dựng vành đai diệt Mỹ Chu '
                                                          'Lai và trực tiếp chỉ đạo lập phương án đánh thắng '
                                                          'trận đầu diệt Mỹ tại Núi Thành (26/05/1965).',
                                    'cemetery': 'Nghĩa trang Liệt sĩ huyện Núi Thành / Khu Di tích Chiến '
                                                'thắng Núi Thành',
                                    'cemeteryId': 'kdt-dia-dao-ky-anh-nui-thanh',
                                    'level': 'L4',
                                    'confidence': 1.0,
                                    'awards': [{'awardId': 'anh-hung-llvtnd',
                                                'citationLabel': 'Anh hùng Lực lượng vũ trang nhân dân (truy '
                                                                 'tặng năm 2010)',
                                                'awardedYear': 2010,
                                                'isPosthumous': True,
                                                'sourceName': 'Sự kiện và Nhân chứng — Báo Quân đội nhân dân',
                                                'sourceUrl': 'https://sknc.qdnd.vn/nhan-vat/anh-hung-tren-vanh-dai-chu-lai-503095',
                                                'awardVerified': True}],
                                    'story': 'Tên khai sinh Hồ Dậu, sinh năm 1920 tại xã đảo Tam Hải (Núi '
                                             'Thành, Quảng Nam), đồng chí Hồ Truyền giác ngộ cách mạng từ '
                                             'năm 1935, vào Đảng năm 1939 và bị địch bắt tra tấn suốt 8 '
                                             'tháng tại Đà Nẵng cuối năm 1956 nhưng giữ trọn khí tiết. Tháng '
                                             '05/1965, khi quân Mỹ đổ bộ lập căn cứ Chu Lai, trên cương vị '
                                             'Ủy viên BTV Tỉnh ủy Quảng Nam, Bí thư Huyện ủy Nam Tam Kỳ kiêm '
                                             'Chính ủy Mặt trận Chu Lai, ông trực tiếp phối hợp Tỉnh đội '
                                             'Quảng Nam lập phương án đánh chốt điểm Núi Thành (26/05/1965), '
                                             "mở đầu phong trào 'Tìm Mỹ mà đánh, tìm ngụy mà diệt'. Ngày "
                                             '20/05/1967, khi bị địch bao vây hầm bí mật tại xã Tam Hiệp, '
                                             'ông tung nắp hầm dùng súng ngắn, lựu đạn chiến đấu giữa ban '
                                             'ngày và anh dũng hy sinh ở tuổi 47; một năm sau (1968), vợ ông '
                                             'là Liệt sĩ Trần Thị Đoa cũng ngã xuống trong trận càn của '
                                             'giặc.',
                                    'sourceName': 'Sự kiện và Nhân chứng — Báo Quân đội nhân dân',
                                    'sourceUrl': 'https://sknc.qdnd.vn/nhan-vat/anh-hung-tren-vanh-dai-chu-lai-503095',
                                    'secondarySourceName': 'Báo Nhân Dân',
                                    'secondarySourceUrl': 'https://nhandan.vn/chuyen-ca-gia-dinh-lam-cach-mang-ky-2-post874829.html'}],
 'chien-dich-cam-doi-que-son-hiep-duc-1972': [{'id': 'ls-nguyen-bo-que-son-1969',
                                               'name': 'Nguyễn Bờ (ông Bổi)',
                                               'aliasName': 'Ông Bổi',
                                               'birthYear': 1922,
                                               'ageAtSacrifice': 47,
                                               'sacrificeDate': '05/1969',
                                               'hometown': 'Xã Sơn Trung (nay là xã Quế Hiệp), huyện Quế '
                                                           'Sơn, tỉnh Quảng Nam',
                                               'homeProvince': 'Quảng Nam',
                                               'rankRole': 'Huyện ủy viên Quế Sơn, Bí thư Chi bộ kiêm Đội '
                                                           'trưởng Đội công tác xã Sơn Trung — Anh hùng '
                                                           'LLVTND',
                                               'unit': 'Đội công tác & Đội Du kích xã Sơn Trung (Quế Hiệp), '
                                                       'Huyện ủy Quế Sơn, tỉnh Quảng Nam',
                                               'unitRaw': 'Đội công tác & Đội Du kích xã Sơn Trung (nay là '
                                                          'xã Quế Hiệp), Huyện ủy Quế Sơn, tỉnh Quảng Nam',
                                               'unitCode': 'Tỉnh đội Quảng Nam / Du kích Gò Nổi – Kỳ Anh',
                                               'familyInfo': 'Gia đình có hai thế hệ Bà Mẹ VNAH và 3 Liệt sĩ '
                                                             'hy sinh liên tiếp trong hai năm 1969–1970 tại '
                                                             'Quế Sơn: con gái đầu là nữ du kích Nguyễn Thị '
                                                             'Nhỏ hy sinh tháng 04/1969 (trận Mương Đôi); '
                                                             'bản thân ông hy sinh tháng 05/1969; vợ là cán '
                                                             'bộ phụ nữ xã Võ Thị Luyện (1931–12/1970) vừa '
                                                             'là Liệt sĩ vừa là Bà Mẹ VNAH.',
                                               'enlistmentPeriod': 'Tham gia cách mạng từ năm 1940; năm 1954 '
                                                                   'ở lại bám trụ quê hương Quế Sơn; tháng '
                                                                   '12/1964 được bầu Huyện ủy viên, Bí thư '
                                                                   'Chi bộ đầu tiên kiêm Đội trưởng Đội công '
                                                                   'tác xã Sơn Trung',
                                               'partyYouthStatus': 'Đảng viên Đảng Cộng sản Việt Nam (Huyện '
                                                                   'ủy viên Quế Sơn, Bí thư Chi bộ xã Sơn '
                                                                   'Trung)',
                                               'sacrificeLocation': 'Cánh đồng xã Sơn Trung (nay là xã Quế '
                                                                    'Hiệp), huyện Quế Sơn, tỉnh Quảng Nam',
                                               'commemorationNotes': 'Truy tặng danh hiệu Anh hùng LLVTND '
                                                                     'tháng 10/2014 vì thành tích lãnh đạo '
                                                                     'phá ấp chiến lược giải phóng 5/5 thôn '
                                                                     '(hơn 5.000 dân năm 1965), đánh cháy 8 '
                                                                     'xe tăng – thiết giáp M113 và bắn rơi 2 '
                                                                     'máy bay trực thăng UH-1A (1967–1968).',
                                               'cemetery': 'Nghĩa trang Liệt sĩ xã Quế Hiệp / Tỉnh Quảng Nam',
                                               'cemeteryId': 'ntls-quang-nam-tuong-dai-me-thu',
                                               'level': 'L4',
                                               'confidence': 1.0,
                                               'awards': [{'awardId': 'anh-hung-llvtnd',
                                                           'citationLabel': 'Anh hùng Lực lượng vũ trang '
                                                                            'nhân dân (truy tặng tháng '
                                                                            '10/2014)',
                                                           'awardedYear': 2014,
                                                           'isPosthumous': True,
                                                           'sourceName': 'Báo Quân đội nhân dân Cuối tuần',
                                                           'sourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nguoi-con-lai-cua-mot-gia-toc-533320',
                                                           'awardVerified': True}],
                                               'story': 'Sinh năm 1922 tại Quế Sơn (Quảng Nam), tham gia '
                                                        'cách mạng từ năm 1940 và ở lại bám trụ sau năm '
                                                        '1954, đồng chí Nguyễn Bờ (ông Bổi) giữ cương vị '
                                                        'Huyện ủy viên, Bí thư Chi bộ đầu tiên kiêm Đội '
                                                        'trưởng Đội công tác xã Sơn Trung (nay là Quế Hiệp). '
                                                        'Ông vận động nhân dân tiếp tế cho bộ đội bám trụ '
                                                        'núi Hòn Tàu, tổ chức phá ấp chiến lược giải phóng '
                                                        '5/5 thôn năm 1965, chỉ huy du kích đánh cháy 5 xe '
                                                        'thiết giáp M113 năm 1967 và dùng mìn tự tạo đánh '
                                                        'cháy 3 xe tăng, bắn rơi 2 trực thăng UH-1A tháng '
                                                        '05/1968. Tháng 05/1969 — đúng một tháng sau khi con '
                                                        'gái đầu Nguyễn Thị Nhỏ hy sinh trong trận Mương Đôi '
                                                        '— ông ra đồng cùng bà con sản xuất, quyết tâm ở lại '
                                                        'bắn trả máy bay địch để nhân dân kịp trú ẩn và anh '
                                                        'dũng hy sinh (tháng 12/1970, vợ ông là Bà Mẹ VNAH – '
                                                        'Liệt sĩ Võ Thị Luyện cũng hy sinh khi dẫn đầu chị '
                                                        'em phụ nữ đấu tranh trực diện với địch).',
                                               'sourceName': 'Báo Quân đội nhân dân Cuối tuần',
                                               'sourceUrl': 'https://ct.qdnd.vn/ho-so-tu-lieu/nguoi-con-lai-cua-mot-gia-toc-533320'}],
 'duong-9-nam-lao-1971': [{'id': 'ls-hoang-thuong-lan-1971',
                           'name': 'Hoàng Thượng Lân',
                           'aliasName': 'Lâm',
                           'birthYear': 1946,
                           'ageAtSacrifice': 25,
                           'sacrificeDate': '24/10/1971',
                           'hometown': 'Quê gốc xã Cẩm Nhượng, huyện Cẩm Xuyên, tỉnh Hà Tĩnh; lớn lên tại '
                                       'Khu tập thể Nguyễn Công Trứ, TP. Hà Nội',
                           'homeProvince': 'Hà Nội',
                           'rankRole': 'Chiến sĩ Tiểu đoàn 395, Sư đoàn 320B — Họa sĩ, Dũng sĩ diệt Mỹ cấp '
                                       "3, Tác giả 8 tập nhật ký 'Tài hoa ra trận'",
                           'unit': 'Tiểu đoàn 395, Sư đoàn 320B (Mặt trận Quảng Trị – Đường 9 – Nam Lào)',
                           'unitRaw': 'Tiểu đoàn 395, Sư đoàn 320B (Mặt trận Quảng Trị – Đường 9 – Nam Lào)',
                           'unitCode': 'E48 / K3 Tam Đảo / C249',
                           'enlistmentPeriod': 'Nguyên sinh viên Trường Mỹ thuật Hà Nội (cùng khóa Thành '
                                               'Chương, Lê Trí Dũng); xung phong nhập ngũ tháng 07/1967 lúc '
                                               '21 tuổi; chiến đấu tại Gio Linh – Cam Lộ (Quảng Trị), ra Bắc '
                                               'an dưỡng năm 1970 rồi tình nguyện trở lại chiến trường tháng '
                                               '04/1971',
                           'partyYouthStatus': '',
                           'familyInfo': 'Con trai nhà báo, dịch giả Hoàng Nguyên Kỳ (nguyên Thư ký tòa soạn '
                                         'Báo ảnh Việt Nam), trú tại nhà H4, phòng 47–48, Khu tập thể Nguyễn '
                                         'Công Trứ, Hà Nội.',
                           'sacrificeLocation': 'Vượt sông Xê Băng Hiêng (tuyến Đường 9 – Nam Lào) dưới trận '
                                                'bom tọa độ B-52',
                           'commemorationNotes': 'Tám tập nhật ký chiến trường viết trên sổ tay và giấy '
                                                 'pơ-luya gấp nhỏ (mỗi trang đầu đều ghi lời nhắn gửi về cha '
                                                 'nếu hy sinh) được NXB Hội Nhà văn xuất bản tháng 10/2005 '
                                                 "trong tủ sách 'Mãi mãi tuổi hai mươi' với tựa đề 'Tài hoa "
                                                 "ra trận'.",
                           'cemetery': 'Nghĩa trang Liệt sĩ Quốc gia Đường 9, tỉnh Quảng Trị (quy tập từ '
                                       'binh trạm mặt trận Đường 9 – Nam Lào)',
                           'cemeteryId': 'ntls-duong-9',
                           'isCollective': False,
                           'level': 'L4',
                           'confidence': 0.99,
                           'awards': [{'awardId': 'dung-si-diet-my-quyet-thang',
                                       'citationLabel': 'Dũng sĩ diệt Mỹ cấp 3 (trận chống càn xóm Đại Độ, '
                                                        'Cam Lộ ngày 05/03/1968)',
                                       'awardedYear': 1968,
                                       'isPosthumous': False,
                                       'sourceName': "Báo Nhân Dân — Nhật ký 'Tài hoa ra trận' – Niềm kiêu "
                                                     'hãnh thiêng liêng',
                                       'sourceUrl': 'https://nhandan.vn/nhat-ky-tai-hoa-ra-tran-niem-kieu-hanh-thieng-lieng-post421751.html',
                                       'awardVerified': True},
                                      {'awardId': 'huy-chuong-chien-si-giai-phong-ve-vang',
                                       'citationLabel': 'Huân chương Giải phóng (tặng thưởng ngày '
                                                        '04/11/1968)',
                                       'awardedYear': 1968,
                                       'isPosthumous': False,
                                       'sourceName': "Báo Nhân Dân — Nhật ký 'Tài hoa ra trận' – Niềm kiêu "
                                                     'hãnh thiêng liêng',
                                       'sourceUrl': 'https://nhandan.vn/nhat-ky-tai-hoa-ra-tran-niem-kieu-hanh-thieng-lieng-post421751.html',
                                       'awardVerified': True}],
                           'story': 'Họa sĩ trẻ Hoàng Thượng Lân (sinh năm 1946, sinh viên Trường Mỹ thuật '
                                    'Hà Nội, từng đoạt giải vẽ tranh quốc tế tại Ấn Độ và Ba Lan, chơi thành '
                                    'thạo ghi-ta, sáo, ác-mô-ni-ca) xung phong nhập ngũ tháng 07/1967 vào '
                                    'Tiểu đoàn 395, Sư đoàn 320B chiến đấu tại Quảng Trị. Từng bị thương cụt '
                                    'ngón cái tay phải, ngày 05/03/1968 trong trận chống càn ở xóm Đại Độ '
                                    '(Cam Lộ) một mình anh diệt 4 lính Mỹ, được phong Dũng sĩ diệt Mỹ cấp 3 '
                                    'và tặng thưởng Huân chương Giải phóng (04/11/1968). Năm 1970 ra Bắc an '
                                    'dưỡng và được Báo Quân đội nhân dân mời về làm biên tập viên, anh vẫn '
                                    'viết đơn tình nguyện trở lại chiến trường tháng 04/1971. Ngày '
                                    '24/10/1971, khi bơi vượt sông Xê Băng Hiêng mang theo tập bản thảo mới, '
                                    "anh hy sinh dưới loạt bom tọa độ B-52, để lại 8 tập nhật ký 'Tài hoa ra "
                                    "trận' giàu chất lửa và nhân văn.",
                           'letter': {'kind': 'nhat-ky',
                                      'writtenDate': '1969-05-30',
                                      'addressee': 'Ba mẹ (ông Hoàng Nguyên Kỳ, KTT Nguyễn Công Trứ, Hà Nội)',
                                      'extent': 'trich',
                                      'text': 'Con đang chiến đấu, đang bắn vào đầu quân thù dữ dội. Đã hai '
                                              'trận rồi ba mẹ ạ. Nhiều lúc con cứ tưởng như con đang mơ chứ '
                                              'không phải sự thật nó thế này. Con đã xác định kỹ rồi. Con '
                                              'biết con có thể sẽ chết, sẽ không bao giờ trở về với gia đình '
                                              'nữa bởi bom đạn ở đây khốc liệt quá.\n'
                                              '\n'
                                              'Ba mẹ ơi, giờ đây, con cứ muốn được về nhà, con sẽ lê đôi '
                                              'chân của mình (vì mệt mỏi lắm rồi) leo lên cầu thang, gõ cửa '
                                              'phòng 48, con sẽ khuỵu xuống cửa nhà và ... con sẽ òa lên '
                                              'khóc !...\n'
                                              '\n'
                                              '... Sau này, nếu chúng ta không nói lại một cách đầy đủ những '
                                              'gian khổ hy sinh của chúng ta cho con cháu biết và thấm thía '
                                              'hết, thì mỗi chúng ta đây, đều tự có lỗi với mình! — Mình '
                                              'thấy Ngật nói đúng quá và muốn thêm rằng: Có lỗi cả với những '
                                              'người đã ngã xuống, không bao giờ trở về nữa.',
                                      'editorNote': "Trích 8 tập nhật ký chiến trường 'Tài hoa ra trận' của "
                                                    'Liệt sĩ Hoàng Thượng Lân (gồm dòng ghi ngày '
                                                    '30/05/1969).',
                                      'sourceName': "Báo Nhân Dân — Nhật ký 'Tài hoa ra trận' – Niềm kiêu "
                                                    'hãnh thiêng liêng',
                                      'sourceUrl': 'https://nhandan.vn/nhat-ky-tai-hoa-ra-tran-niem-kieu-hanh-thieng-lieng-post421751.html',
                                      'heldAt': 'Gia đình nhà báo Hoàng Nguyên Kỳ (Hà Nội); ấn hành trong tủ '
                                                "sách 'Mãi mãi tuổi hai mươi' (NXB Hội Nhà văn, 2005)",
                                      'textVerified': False},
                           'sourceName': "Báo Nhân Dân — Nhật ký 'Tài hoa ra trận' – Niềm kiêu hãnh thiêng "
                                         'liêng',
                           'sourceUrl': 'https://nhandan.vn/nhat-ky-tai-hoa-ra-tran-niem-kieu-hanh-thieng-lieng-post421751.html',
                           'secondarySourceName': "Báo Thanh Niên — Nhật ký 'Tài hoa ra trận' của Hoàng "
                                                  'Thượng Lân (Kỳ I)',
                           'secondarySourceUrl': 'https://thanhnien.vn/nhat-ky-tai-hoa-ra-tran-cua-hoang-thuong-lan-ky-i-mot-cuoc-doi-huyen-thoai-va-mot-nguoi-linh-tai-hoa-185139687.htm',
                           'learnMoreLinks': [{'title': 'Tài hoa ra trận — Ký sự về Liệt sĩ Hoàng Thượng Lân',
                                               'site': 'Báo Quân đội nhân dân (qdnd.vn)',
                                               'url': 'https://www.qdnd.vn/phong-su-dieu-tra/ky-su/tai-hoa-ra-tran-478150'}]}],
 'duong-9-khe-sanh-1968': [{'id': 'ls-tran-minh-tien-1968',
                            'name': 'Trần Minh Tiến',
                            'aliasName': '',
                            'birthYear': 1945,
                            'ageAtSacrifice': 23,
                            'sacrificeDate': '31/05/1968',
                            'hometown': 'Thị xã Hà Đông, tỉnh Hà Tây (nay là quận Hà Đông, TP. Hà Nội)',
                            'homeProvince': 'Hà Nội',
                            'rankRole': 'Trung đội phó thuộc Sư đoàn 308 (Quân Tiên phong) — Tác giả nhật ký '
                                        "& 109 bức thư 'Trở về trong giấc mơ'",
                            'unit': 'Sư đoàn 308 (Quân Tiên phong — Mặt trận Đường 9 – Khe Sanh, Quảng Trị)',
                            'unitRaw': 'Sư đoàn 308 (Quân Tiên phong — Mặt trận Đường 9 – Khe Sanh, Quảng '
                                       'Trị)',
                            'unitCode': 'F304 / F325 (B5)',
                            'enlistmentPeriod': 'Nhập ngũ năm 1963 khi 17–18 tuổi, từng đá trung vệ cho Đội '
                                                'bóng Sư đoàn 308; sau khi đội bóng giải thể năm 1965 trở về '
                                                'đơn vị chiến đấu, vượt Trường Sơn đi B giữa tháng 03/1968',
                            'partyYouthStatus': '',
                            'familyInfo': 'Xuất thân gia đình nghèo tại thị xã Hà Đông (cựu học sinh Trường '
                                          'cấp II Lê Hồng Phong); người yêu giữ gìn toàn bộ 109 bức thư và '
                                          'cuốn nhật ký suốt hơn nửa thế kỷ là bà Vũ Lưu Liên.',
                            'sacrificeLocation': 'Mặt trận Đường 9 – Khe Sanh, tỉnh Quảng Trị',
                            'commemorationNotes': 'Nhật ký (11/1966–03/1968) và 109 bức thư tình thời chiến '
                                                  'được nhà văn Đặng Vương Hưng sưu tầm, xuất bản thành sách '
                                                  "'Trở về trong giấc mơ' (2005, tái bản 2024 tích hợp QR "
                                                  '109 bức thư); năm 2021 kỹ sư Lâm Hồng Tiên phát hiện thêm '
                                                  "cuốn sổ lịch năm 1968 có chữ ký 'Minh Tiến 20/3/1968' và "
                                                  "'Lưu Liên 7/1/1968' trong kho lưu trữ Đại học Công nghệ "
                                                  'Texas (Mỹ).',
                            'cemetery': 'Nghĩa trang Liệt sĩ Quốc gia Đường 9, TP. Đông Hà, tỉnh Quảng Trị',
                            'cemeteryId': 'ntls-duong-9',
                            'isCollective': False,
                            'level': 'L4',
                            'confidence': 0.99,
                            'awards': [],
                            'story': 'Liệt sĩ Trần Minh Tiến (sinh năm 1945 tại thị xã Hà Đông) nhập ngũ năm '
                                     '1963 vào Sư đoàn 308, từng là trung vệ xuất sắc của đội bóng Sư đoàn '
                                     'trước khi trực tiếp cầm súng vượt Trường Sơn đi B vào giữa tháng '
                                     '03/1968 và anh dũng hy sinh ngày 31/05/1968 trên mặt trận Đường 9 – '
                                     'Khe Sanh (Quảng Trị). Trước ngày lên đường, anh gửi lại cho người yêu '
                                     'là bà Vũ Lưu Liên cuốn nhật ký (11/1966–03/1968) cùng 109 bức thư tình '
                                     'thời chiến và chiếc nhẫn tự gò từ xác máy bay Mỹ (xuất bản thành sách '
                                     "'Trở về trong giấc mơ'). Đặc biệt, năm 2021, kỹ sư Lâm Hồng Tiên còn "
                                     'tìm thấy bản chụp cuốn sổ lịch năm 1968 của anh do quân Mỹ thu giữ tại '
                                     'Quảng Trị lưu tại Đại học Công nghệ Texas, mang trọn chữ ký chung của '
                                     'hai người để nối lại ký ức sau hơn nửa thế kỷ.',
                            'letter': {'kind': 'nhat-ky',
                                       'writtenDate': '1968-03-14',
                                       'addressee': 'Vũ Lưu Liên',
                                       'extent': 'trich',
                                       'text': 'Ai cũng biết chảy máu là đau, anh cũng sợ chảy máu lắm! '
                                               'Nhưng nếu ai cũng sợ chảy máu, thì lấy ai dám đưa tay ra bịt '
                                               'chặt dòng máu mà kẻ thù đang gây ra cho đồng bào ta không bị '
                                               'chảy nữa? Em hãy tin rằng, khi anh đi thì ngày khải hoàn sẽ '
                                               'không còn xa nữa. Câu nói này dựa vào thực tế chiến lược và '
                                               'sự lãnh đạo cách mạng của Đảng như tiên đoán.',
                                       'editorNote': "Trích nhật ký ngày 14/03/1968 trong sách 'Trở về trong "
                                                     "giấc mơ' trước khi Liệt sĩ Trần Minh Tiến vượt Trường "
                                                     'Sơn vào mặt trận Quảng Trị.',
                                       'sourceName': 'Chuyên trang Câu chuyện Lịch sử — Người lính trở về từ '
                                                     'những trang nhật ký',
                                       'sourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/cau-chuyen-thoi-hoa-lua-nguoi-linh-tro-ve-tu-nhung-trang-nhat-ky-194',
                                       'heldAt': 'Gia đình bà Vũ Lưu Liên (Hà Nội) & bản chụp sổ lịch 1968 '
                                                 'lưu tại Trung tâm Việt Nam, ĐH Công nghệ Texas (Mỹ)',
                                       'textVerified': False},
                            'sourceName': 'Chuyên trang Câu chuyện Lịch sử — Người lính trở về từ những '
                                          'trang nhật ký',
                            'sourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/cau-chuyen-thoi-hoa-lua-nguoi-linh-tro-ve-tu-nhung-trang-nhat-ky-194',
                            'secondarySourceName': 'Đài Tiếng nói Việt Nam (VOV2) — Liệt sĩ Trần Minh Tiến '
                                                   'và những giấc mơ có thật',
                            'secondarySourceUrl': 'https://vov2.vov.vn/bai-ca-nguoi-linh/thong-tin-liet-sy/liet-si-tran-minh-tien-va-nhung-giac-mo-co-that-25174.vov2',
                            'learnMoreLinks': [{'title': 'Những lá thư thời chiến của liệt sĩ Trần Minh Tiến',
                                                'site': 'Báo Quân đội nhân dân (qdnd.vn)',
                                                'url': 'https://www.qdnd.vn/van-hoa/sach/nhung-la-thu-thoi-chien-cua-liet-si-tran-minh-tien-783964'}]},
                           {'id': 'ls-kha-van-viet-khe-sanh-1967',
                            'name': 'Kha Văn Việt',
                            'birthYear': 1947,
                            'sacrificeDate': '1967',
                            'hometown': 'Bản Pa Tý, xã Yên Tĩnh, huyện Tương Dương, tỉnh Nghệ An',
                            'homeProvince': 'Nghệ An',
                            'rankRole': 'Chiến sĩ Mặt trận Khe Sanh (Quảng Trị)',
                            'unitRaw': 'Lực lượng chủ lực chiến đấu tại Mặt trận Đường 9 – Khe Sanh (Quảng '
                                       'Trị)',
                            'unitCode': 'F304 / F325 (B5)',
                            'enlistmentPeriod': 'Nhập ngũ năm 17 tuổi tại bản Pa Tý, xã Yên Tĩnh, huyện miền '
                                                'núi Tương Dương, tỉnh Nghệ An',
                            'partyYouthStatus': 'Đoàn viên Thanh niên Lao động Việt Nam (có giấy giới thiệu '
                                                'sinh hoạt Đoàn trong hộp kỷ vật)',
                            'sacrificeLocation': 'Mặt trận Khe Sanh, huyện Hướng Hóa, tỉnh Quảng Trị',
                            'commemorationNotes': "Tối 27/04/2025 trong cầu truyền hình quốc gia 'Vang mãi "
                                                  "khúc khải hoàn' trên VTV, cựu binh Thủy quân lục chiến Mỹ "
                                                  'Adolph Novello đã trao trả chiếc hộp kỷ vật gìn giữ gần '
                                                  '60 năm — gồm CMND, giấy giới thiệu sinh hoạt Đoàn, giấy '
                                                  'chứng nhận bị thương, giấy báo khen thưởng, tem thư và '
                                                  'bức ảnh chân dung duy nhất của liệt sĩ Kha Văn Việt — về '
                                                  'cho gia đình thờ phụng tại bản Pa Tý.',
                            'cemetery': 'Tưởng niệm tại Mặt trận Đường 9 – Khe Sanh (Quảng Trị) & nhà thờ '
                                        'gia đình tại bản Pa Tý, Yên Tĩnh, Tương Dương, Nghệ An',
                            'cemeteryId': 'ntls-duong-9',
                            'level': 'L4',
                            'confidence': 0.99,
                            'featured': True,
                            'awards': [],
                            'story': 'Là người con thứ ba trong gia đình đồng bào dân tộc Thái có 8 anh chị '
                                     'em ở bản Pa Tý (xã Yên Tĩnh, huyện Tương Dương, Nghệ An), Kha Văn Việt '
                                     'lên đường nhập ngũ khi mới 17 tuổi và anh dũng hy sinh năm 1967 ở tuổi '
                                     '20 trên chiến trường Khe Sanh khốc liệt. Suốt gần 60 năm, ngoài Giấy '
                                     'báo tử và Bằng Tổ quốc ghi công, gia đình không có lấy một tấm di ảnh '
                                     'nào để thờ cúng. Giữa chiến trường năm 1967, cựu binh Thủy quân lục '
                                     'chiến Mỹ Adolph Novello đã nhặt được chiếc hộp nhỏ chứa toàn bộ giấy '
                                     'tờ tùy thân, giấy báo khen thưởng, giấy chứng nhận bị thương và bức '
                                     'ảnh chân dung duy nhất của liệt sĩ, âm thầm gìn giữ suốt gần 6 thập kỷ '
                                     'trước khi chủ động liên hệ trao trả. Tối 27/04/2025 trong cầu truyền '
                                     "hình 'Vang mãi khúc khải hoàn', chiếc hộp kỷ vật đã trở về tay chị gái "
                                     'Kha Thị Loan và người thân giữa niềm xúc động của cả nước, mở thêm '
                                     'manh mối tìm kiếm phần mộ của anh.',
                            'sourceName': 'Báo Dân trí — Tấm ảnh chân dung thay liệt sĩ trở về sau nửa thế '
                                          'kỷ lưu lạc trên đất Mỹ',
                            'sourceUrl': 'https://dantri.com.vn/lao-dong-viec-lam/tam-anh-chan-dung-thay-liet-si-tro-ve-sau-nua-the-ky-luu-lac-tren-dat-my-20250501222916323.htm',
                            'secondarySourceName': 'Báo Nghệ An — Cận cảnh những kỷ vật của liệt sĩ người '
                                                   'Nghệ An vừa được cựu binh Mỹ trao trả',
                            'secondarySourceUrl': 'https://baonghean.vn/can-canh-nhung-ky-vat-cua-liet-si-nguoi-nghe-an-vua-duoc-cuu-binh-my-trao-tra-10296334.html'}],
 'dien-bien-phu-tren-khong-1972': [{'id': 'ls-vu-dinh-van-1972',
                                    'name': 'Vũ Đình Văn',
                                    'aliasName': 'Người thơ',
                                    'birthYear': 1951,
                                    'ageAtSacrifice': 21,
                                    'sacrificeDate': '27/12/1972',
                                    'hometown': 'Làng Tư An, xã Đại Thắng, huyện Vụ Bản, tỉnh Nam Định (gia '
                                                'đình sống tại số 47 phố Lãn Ông, Hà Nội)',
                                    'homeProvince': 'Nam Định',
                                    'rankRole': 'Chiến sĩ Bộ đội Tên lửa Phòng không – Không quân — Nhà thơ '
                                                '– Liệt sĩ, Sinh viên Khoa Ngữ văn',
                                    'unit': 'Đơn vị Bộ đội Tên lửa Phòng không – Không quân (trận địa Đồng '
                                            'Mai, Thanh Oai — Chiến dịch Hà Nội – Điện Biên Phủ trên không)',
                                    'unitRaw': 'Đơn vị Bộ đội Tên lửa Phòng không – Không quân (trận địa '
                                               'Đồng Mai, Thanh Oai — Chiến dịch Hà Nội – Điện Biên Phủ trên '
                                               'không)',
                                    'unitCode': 'E921 / E927 / F361 PK-KQ',
                                    'enlistmentPeriod': 'Sinh viên Khoa Ngữ văn khóa 1969–1973; tình nguyện '
                                                        'nhập ngũ tháng 12/1971, huấn luyện tại Hà Trung '
                                                        '(Thanh Hóa), hành quân chiến đấu tại Quảng Trị rồi '
                                                        'điều ra Bắc biên chế bộ đội tên lửa bảo vệ bầu trời '
                                                        'Thủ đô cuối năm 1972',
                                    'partyYouthStatus': '',
                                    'familyInfo': 'Con trai thứ 3 trong gia đình 5 anh chị em của cụ Vũ Văn '
                                                  'Chấp (nghề thuốc bắc phố 47 Lãn Ông, Hà Nội); em gái là '
                                                  'bà Vũ Thị Kim Dung (sinh 1953) gìn giữ di cảo thơ và '
                                                  'những lá thư chiến trường của anh.',
                                    'sacrificeLocation': 'Trận địa tên lửa xã Đồng Mai, huyện Thanh Oai, '
                                                         'tỉnh Hà Tây (nay thuộc TP. Hà Nội)',
                                    'commemorationNotes': 'Di cảo thơ và thư chiến trường của anh được in '
                                                          "chung với nhà thơ Hoàng Nhuận Cầm trong tập 'Tuổi "
                                                          "hai mươi' và tuyển tập 'Nửa sau khoảng đời' (NXB "
                                                          "Quân đội nhân dân, 2007); bài thơ 'Lạy mẹ con đi' "
                                                          'trở thành thi phẩm tiêu biểu của thế hệ sinh viên '
                                                          'xếp bút nghiên lên đường.',
                                    'cemetery': 'Nghĩa trang Liệt sĩ Thành phố Hà Nội & Quê hương Đại Thắng, '
                                                'Vụ Bản, Nam Định',
                                    'cemeteryId': 'ntls-nhon-mai-dich-ha-noi',
                                    'isCollective': False,
                                    'level': 'L4',
                                    'confidence': 0.99,
                                    'awards': [],
                                    'story': 'Sinh năm 1951 trong gia đình làm nghề thuốc bắc gốc Vụ Bản '
                                             '(Nam Định) tại số 47 phố Lãn Ông (Hà Nội), chàng sinh viên '
                                             'Khoa Ngữ văn khóa 1969–1973 Vũ Đình Văn nổi tiếng với biệt '
                                             "danh 'người thơ' trước khi gác giảng đường nhập ngũ tháng "
                                             '12/1971. Trên đường hành quân vào chiến trường Quảng Trị (viết '
                                             "'Đêm gác miền Trung', 'Đêm hành quân qua phà Long Đại') rồi "
                                             'trở ra miền Bắc chiến đấu trong đội hình bộ đội tên lửa bảo vệ '
                                             'Thủ đô, anh gửi về gia đình và bạn gái nhiều bức thư và bài '
                                             'thơ cháy bỏng lý tưởng. Ngày 27/12/1972, giữa những ngày ác '
                                             "liệt nhất của Chiến dịch 'Hà Nội – Điện Biên Phủ trên không', "
                                             'Vũ Đình Văn đã anh dũng hy sinh tại trận địa tên lửa xã Đồng '
                                             'Mai (Thanh Oai) khi mới 21 tuổi.',
                                    'letter': {'kind': 'tho',
                                               'writtenDate': '1972',
                                               'addressee': 'Hương hồn Mẹ (viết sau lần về phép viếng mộ mẹ '
                                                            'tại Vụ Bản, Nam Định)',
                                               'extent': 'trich',
                                               'text': 'Một tia mây trắng cuối trời\n'
                                                       'Cũng không làm lại được đời mẹ đâu\n'
                                                       'Thôi từ nay trở về sau\n'
                                                       'Sống sao cho mẹ khỏi đau cỏ mồ',
                                               'editorNote': "Trích bài thơ 'Lạy mẹ con đi' của Nhà thơ – "
                                                             'Liệt sĩ Vũ Đình Văn viết trên chuyến tàu sau '
                                                             'khi về quê Vụ Bản (Nam Định) viếng mộ mẹ năm '
                                                             '1972, trước khi hy sinh tại trận địa tên lửa '
                                                             'Đồng Mai ngày 27/12/1972.',
                                               'sourceName': 'Báo An ninh Thủ đô — Nhà thơ, liệt sĩ Vũ Đình '
                                                             'Văn: Mà thơ là nợ, mà tình là đau',
                                               'sourceUrl': 'https://anninhthudo.vn/nha-tho-liet-si-vu-dinh-van-ma-tho-la-no-ma-tinh-la-dau-post156843.antd',
                                               'heldAt': 'Gia đình em gái Vũ Thị Kim Dung (phố Lãn Ông, Hà '
                                                         "Nội); tuyển in trong tập 'Nửa sau khoảng đời' (NXB "
                                                         'Quân đội nhân dân, 2007)',
                                               'textVerified': False},
                                    'sourceName': "Báo Quân đội nhân dân (Sự kiện và Nhân chứng) — 'Người "
                                                  "thơ' Vũ Đình Văn",
                                    'sourceUrl': 'https://sknc.qdnd.vn/van-hoc-su-kien/nguoi-tho-vu-dinh-van-504273',
                                    'secondarySourceName': 'Báo An ninh Thủ đô — Nhà thơ, liệt sĩ Vũ Đình '
                                                           'Văn: Mà thơ là nợ, mà tình là đau',
                                    'secondarySourceUrl': 'https://anninhthudo.vn/nha-tho-liet-si-vu-dinh-van-ma-tho-la-no-ma-tinh-la-dau-post156843.antd'}],
 'dak-to-tan-canh-1972': [{'id': 'ls-pham-dinh-khai-dak-to-1972',
                           'name': 'Phạm Đình Khải',
                           'aliasName': '',
                           'birthYear': 1948,
                           'ageAtSacrifice': 24,
                           'sacrificeDate': '1972',
                           'hometown': 'Xã Lam Thành, tỉnh Nghệ An',
                           'homeProvince': 'Nghệ An',
                           'rankRole': 'Chiến sĩ Bộ đội Giải phóng — Mặt trận Đắk Tô – Tân Cảnh (Tây Nguyên '
                                       'B3)',
                           'unit': 'Bộ đội Chủ lực Mặt trận Đắk Tô – Tân Cảnh (Tây Nguyên B3)',
                           'unitRaw': 'Bộ đội Chủ lực Mặt trận Đắk Tô – Tân Cảnh (Tây Nguyên B3)',
                           'unitCode': 'E33 / E66 / E320 (B3)',
                           'familyId': 'fam-me-nguyen-thi-duong-lam-thanh-nghe-an',
                           'familyRole': 'Con trai Bà Mẹ VNAH Nguyễn Thị Đương & em ruột Liệt sĩ Phạm Đình '
                                         'Chính (hy sinh năm 1973 tại Cam Lộ, Quảng Trị)',
                           'familyInfo': 'Con của ông Phạm Khắc Viên (sinh 1905) và Bà Mẹ VNAH Nguyễn Thị '
                                         'Đương (1906–1987) tại xã Lam Thành, Nghệ An; gia đình có 4/7 người '
                                         'con tham gia kháng chiến và 2 con trai hy sinh liên tiếp trong hai '
                                         'năm 1972–1973.',
                           'enlistmentPeriod': 'Nhập ngũ tham gia kháng chiến chống Mỹ, chiến đấu tại Mặt '
                                               'trận Tây Nguyên B3',
                           'partyYouthStatus': '',
                           'sacrificeLocation': 'Mặt trận Đắk Tô – Tân Cảnh, tỉnh Kon Tum',
                           'commemorationNotes': 'Hy sinh năm 1972 tại Mặt trận Đắk Tô – Tân Cảnh, đến nay '
                                                 'gia đình vẫn chưa tìm thấy phần mộ — biểu tượng sâu sắc '
                                                 'cho nỗi khắc khoải của công tác tìm kiếm, quy tập và nối '
                                                 'dấu vết hài cốt liệt sĩ; thân mẫu Mẹ Nguyễn Thị Đương được '
                                                 'truy tặng danh hiệu Bà Mẹ VNAH (lễ trao tặng ngày '
                                                 '08/11/2025 tại xã Lam Thành, Nghệ An).',
                           'cemetery': 'Chưa tìm thấy phần mộ — Tưởng niệm tại Mặt trận Đắk Tô – Tân Cảnh '
                                       '(Kon Tum) & quê nhà Lam Thành, Nghệ An',
                           'cemeteryId': 'ntls-dak-lak-tay-nguyen',
                           'isCollective': False,
                           'level': 'L4',
                           'confidence': 0.98,
                           'awards': [],
                           'story': 'Sinh năm 1948 trên quê hương Xô Viết anh hùng xã Lam Thành (Nghệ An), '
                                    'Phạm Đình Khải là một trong 4 người con của cụ ông Phạm Khắc Viên và Bà '
                                    'Mẹ Việt Nam Anh hùng Nguyễn Thị Đương lên đường tham gia kháng chiến '
                                    'chống Mỹ. Trong mùa hè đỏ lửa năm 1972 trên Mặt trận Đắk Tô – Tân Cảnh '
                                    '(Kon Tum), anh đã anh dũng hy sinh ở tuổi 24 và đến nay vẫn chưa tìm '
                                    'thấy phần mộ. Chỉ một năm sau (1973), người anh ruột của anh là Liệt sĩ '
                                    'Phạm Đình Chính cũng ngã xuống trên chiến trường Cam Lộ, Quảng Trị.',
                           'sourceName': 'Báo Dân trí — Mẹ Nguyễn Thị Đương được truy tặng danh hiệu Bà mẹ '
                                         'Việt Nam anh hùng',
                           'sourceUrl': 'https://dantri.com.vn/lao-dong-viec-lam/me-nguyen-thi-duong-duoc-truy-tang-danh-hieu-ba-me-viet-nam-anh-hung-20251108181639686.htm',
                           'secondarySourceName': 'Báo Lao Động — Truy tặng danh hiệu Bà mẹ Việt Nam anh '
                                                  'hùng cho mẹ Nguyễn Thị Đương',
                           'secondarySourceUrl': 'https://laodong.vn/mat-tran/truy-tang-danh-hieu-ba-me-viet-nam-anh-hung-cho-me-nguyen-thi-duong-1606014.ldo'}],
 'chien-dich-cua-viet-quang-tri-1973': [{'id': 'ls-pham-dinh-chinh-cam-lo-1973',
                                         'name': 'Phạm Đình Chính',
                                         'aliasName': '',
                                         'birthYear': 1942,
                                         'ageAtSacrifice': 31,
                                         'sacrificeDate': '1973',
                                         'hometown': 'Xã Lam Thành, tỉnh Nghệ An',
                                         'homeProvince': 'Nghệ An',
                                         'rankRole': 'Chiến sĩ Bộ đội Giải phóng — Mặt trận Cam Lộ – Quảng '
                                                     'Trị (B5)',
                                         'unit': 'Bộ đội Giải phóng Mặt trận Cam Lộ – Quảng Trị (B5)',
                                         'unitRaw': 'Bộ đội Giải phóng Mặt trận Cam Lộ – Quảng Trị (B5)',
                                         'unitCode': 'F304 / F325 (B5)',
                                         'familyId': 'fam-me-nguyen-thi-duong-lam-thanh-nghe-an',
                                         'familyRole': 'Con trai Bà Mẹ VNAH Nguyễn Thị Đương & anh ruột Liệt '
                                                       'sĩ Phạm Đình Khải (hy sinh năm 1972 tại Đắk Tô – Tân '
                                                       'Cảnh)',
                                         'familyInfo': 'Con của ông Phạm Khắc Viên (sinh 1905) và Bà Mẹ VNAH '
                                                       'Nguyễn Thị Đương (1906–1987) tại xã Lam Thành, Nghệ '
                                                       'An; cùng em ruột Phạm Đình Khải hy sinh liên tiếp '
                                                       'trên hai mặt trận Tây Nguyên và Quảng Trị '
                                                       '(1972–1973).',
                                         'enlistmentPeriod': 'Nhập ngũ tham gia kháng chiến chống Mỹ, chiến '
                                                             'đấu tại Mặt trận Quảng Trị (B5)',
                                         'partyYouthStatus': '',
                                         'sacrificeLocation': 'Huyện Cam Lộ, tỉnh Quảng Trị',
                                         'commemorationNotes': 'Cùng em trai Phạm Đình Khải hiến dâng trọn '
                                                               'đời cho Tổ quốc; ngày 08/11/2025, xã Lam '
                                                               'Thành (Nghệ An) long trọng tổ chức lễ truy '
                                                               'tặng danh hiệu vinh dự Nhà nước Bà Mẹ Việt '
                                                               'Nam Anh hùng cho thân mẫu Nguyễn Thị Đương.',
                                         'cemetery': 'Nghĩa trang Liệt sĩ Quốc gia Đường 9, tỉnh Quảng Trị '
                                                     '(khu vực Cam Lộ – Đường 9)',
                                         'cemeteryId': 'ntls-duong-9',
                                         'isCollective': False,
                                         'level': 'L4',
                                         'confidence': 0.98,
                                         'awards': [],
                                         'story': 'Liệt sĩ Phạm Đình Chính (sinh năm 1942, quê xã Lam Thành, '
                                                  'tỉnh Nghệ An) là con trai Bà Mẹ Việt Nam Anh hùng Nguyễn '
                                                  'Thị Đương và ông Phạm Khắc Viên. Chiến đấu trên tuyến lửa '
                                                  'Quảng Trị, năm 1973 ông anh dũng hy sinh tại huyện Cam '
                                                  'Lộ, tỉnh Quảng Trị — tiếp nối sự hy sinh của người em '
                                                  'ruột là Liệt sĩ Phạm Đình Khải vừa ngã xuống một năm '
                                                  'trước đó (1972) tại Mặt trận Đắk Tô – Tân Cảnh (Kon Tum). '
                                                  'Ghi nhận cống hiến và mất mát to lớn của gia đình, Đảng '
                                                  'và Nhà nước đã truy tặng danh hiệu Bà Mẹ Việt Nam Anh '
                                                  'hùng cho Mẹ Nguyễn Thị Đương.',
                                         'sourceName': 'Báo Dân trí — Mẹ Nguyễn Thị Đương được truy tặng '
                                                       'danh hiệu Bà mẹ Việt Nam anh hùng',
                                         'sourceUrl': 'https://dantri.com.vn/lao-dong-viec-lam/me-nguyen-thi-duong-duoc-truy-tang-danh-hieu-ba-me-viet-nam-anh-hung-20251108181639686.htm',
                                         'secondarySourceName': 'Báo Lao Động — Truy tặng danh hiệu Bà mẹ '
                                                                'Việt Nam anh hùng cho mẹ Nguyễn Thị Đương',
                                         'secondarySourceUrl': 'https://laodong.vn/mat-tran/truy-tang-danh-hieu-ba-me-viet-nam-anh-hung-cho-me-nguyen-thi-duong-1606014.ldo'}],
 'deo-nhong-duong-lieu-binh-dinh-1965': [{'id': 'ls-tap-the-60-liet-si-doi-xuan-son-1966',
                                          'name': 'Tập thể 60 Liệt sĩ Trung đoàn 22 (Sư đoàn 3 Sao Vàng) & '
                                                  'LLVT Hoài Ân tại Hố chôn tập thể Đồi Xuân Sơn',
                                          'birthYear': None,
                                          'sacrificeDate': '27/12/1966',
                                          'hometown': 'Các tỉnh miền Bắc, miền Trung (Bắc Giang, Hà Nội, '
                                                      'Thái Bình, Ninh Bình, Thanh Hóa, Vĩnh Phúc, Quảng '
                                                      'Nam...) và huyện Hoài Ân, Bình Định',
                                          'homeProvince': 'Bình Định',
                                          'rankRole': 'Tập thể 51 cán bộ, chiến sĩ Trung đoàn 22 (Sư đoàn 3 '
                                                      'Sao Vàng) & 9 cán bộ quân, dân, chính đảng huyện Hoài '
                                                      'Ân',
                                          'unitRaw': 'Trung đoàn 22, Sư đoàn 3 Sao Vàng (Quân khu 5) & Lực '
                                                     'lượng vũ trang, quân dân chính đảng huyện Hoài Ân',
                                          'unitCode': 'F3 Sao Vàng / LLVT Bình Định – Phú Yên',
                                          'isCollective': True,
                                          'enlistmentPeriod': 'Các cán bộ, chiến sĩ Trung đoàn 22 (Sư đoàn 3 '
                                                              'Sao Vàng) và du kích, cán bộ địa phương Hoài '
                                                              'Ân chiến đấu trên chiến trường Bắc Bình Định '
                                                              'năm 1966',
                                          'sacrificeLocation': 'Cứ điểm Đồi Xuân Sơn, xã Ân Hữu, huyện Hoài '
                                                               'Ân, tỉnh Bình Định',
                                          'commemorationNotes': 'Tìm thấy hố chôn tập thể tháng 03–04/2022 '
                                                                'nhờ Thiếu tá cựu chiến binh Đặng Hà Thụy '
                                                                'kết nối tài liệu, tọa độ từ cựu binh Mỹ '
                                                                'từng tham chiến tại Đồi Xuân Sơn; xác minh '
                                                                'danh tính đầy đủ 60 liệt sĩ, tổ chức lễ '
                                                                'truy điệu và an táng ngày 17/04/2022 tại '
                                                                'NTLS Tăng Bạt Hổ và khánh thành Bia di tích '
                                                                '– Mộ tập thể ngày 27/04/2023.',
                                          'cemetery': 'Mộ tập thể 60 Liệt sĩ Đồi Xuân Sơn — Nghĩa trang Liệt '
                                                      'sĩ thị trấn Tăng Bạt Hổ, huyện Hoài Ân, tỉnh Bình '
                                                      'Định',
                                          'cemeteryId': 'kdt-doi-xuan-son-tang-bat-ho-binh-dinh',
                                          'level': 'L4',
                                          'confidence': 0.99,
                                          'featured': True,
                                          'awards': [],
                                          'story': 'Đêm 26 rạng sáng 27/12/1966, Trung đoàn 22 (Sư đoàn 3 '
                                                   'Sao Vàng) phối hợp lực lượng địa phương Hoài Ân bất ngờ '
                                                   'tập kích cụm cứ điểm pháo binh – bộ binh Mỹ tại Đồi Xuân '
                                                   'Sơn (xã Ân Hữu, Hoài Ân, Bình Định). Trước đòn phản kích '
                                                   'ác liệt bằng bom pháo của quân Mỹ, hàng chục cán bộ, '
                                                   'chiến sĩ ta đã anh dũng hy sinh và bị vùi lấp trong các '
                                                   'hố chôn tập thể trên sườn đồi. Sau 56 năm, đầu năm 2022 '
                                                   'Thiếu tá cựu chiến binh Đặng Hà Thụy (Hoài Nhơn) kết nối '
                                                   'qua mạng xã hội và email với các cựu binh Mỹ từng tham '
                                                   'chiến tại Đồi Xuân Sơn để thu thập ảnh tư liệu và tọa độ '
                                                   'hố chôn. Từ tháng 03 đến tháng 04/2022, Bộ CHQS tỉnh '
                                                   'Bình Định khai quật tìm thấy hài cốt cùng võng dù, dép '
                                                   'cao su, bi-đông, bút, lược; xác minh danh tính 60 liệt '
                                                   'sĩ (51 chiến sĩ E22/F3 và 9 cán bộ địa phương), tổ chức '
                                                   'lễ truy điệu trọng thể ngày 17/04/2022 và khánh thành '
                                                   'Bia di tích Đồi Xuân Sơn ngày 27/04/2023.',
                                          'sourceName': 'Báo VietNamNet — Lễ truy điệu 60 liệt sĩ hy sinh '
                                                        'tại tỉnh Bình Định (kèm danh sách 60 liệt sĩ Đồi '
                                                        'Xuân Sơn)',
                                          'sourceUrl': 'https://vietnamnet.vn/le-truy-dieu-60-liet-si-hy-sinh-tai-tinh-binh-dinh-2010253.html',
                                          'secondarySourceName': 'Báo Dân trí — Hành trình tìm mộ tập thể 60 '
                                                                 'liệt sĩ: Tấm lòng cựu binh Việt – Mỹ',
                                          'secondarySourceUrl': 'https://dantri.com.vn/lao-dong-viec-lam/hanh-trinh-tim-mo-tap-the-60-liet-si-tam-long-cuu-binh-viet-my-20220417080010212.htm'},
                                         {'id': 'ls-cao-van-tuat-e22-f3-1967',
                                          'name': 'Cao Văn Tuất (Cao Xuân Tuất)',
                                          'aliasName': 'Tên ghi trong cuốn nhật ký thời chiến: Cao Xuân Tuất',
                                          'birthYear': 1942,
                                          'sacrificeDate': '10/12/1967',
                                          'hometown': 'Thôn Cao Thắng, xã Kỳ Xuân, huyện Kỳ Anh, tỉnh Hà '
                                                      'Tĩnh',
                                          'homeProvince': 'Hà Tĩnh',
                                          'rankRole': 'Chiến sĩ Tiểu đoàn 8, Trung đoàn 22 (Sư đoàn 3 Sao '
                                                      'Vàng)',
                                          'unitRaw': 'Tiểu đoàn 8, Trung đoàn 22 (E22), Sư đoàn 3 Sao Vàng '
                                                     '(F3), Quân khu 5',
                                          'unitCode': 'F3 Sao Vàng / LLVT Bình Định – Phú Yên',
                                          'enlistmentPeriod': 'Nhập ngũ ngày 06/04/1963 tại huyện Kỳ Anh, '
                                                              'tỉnh Hà Tĩnh cùng đồng hương thôn Cao Thắng; '
                                                              'hành quân vào chiến trường miền Trung – Tây '
                                                              'Nguyên',
                                          'sacrificeLocation': 'Thôn Tường Lâm, xã Hoài Thanh, huyện Hoài '
                                                               'Nhơn (nay là phường Hoài Thanh Tây, TX. Hoài '
                                                               'Nhơn), tỉnh Bình Định',
                                          'commemorationNotes': 'Cuốn sổ tay nhật ký dày 104 trang ghi chép '
                                                                'từ ngày 20/07/1966 được cựu binh Mỹ Peter '
                                                                'Mathews nhặt dưới chân Đồi 724 (Đắk Tô, '
                                                                'tháng 11/1967), cất giữ suốt 56 năm tại New '
                                                                'Jersey và trực tiếp sang xã Kỳ Xuân trao '
                                                                'trả cho gia đình liệt sĩ sáng 05/03/2023; '
                                                                'hồ sơ hy sinh ngày 10/12/1967 được trích '
                                                                'lục xác minh từ Cục Chính sách, Tổng cục '
                                                                'Chính trị, Bộ Quốc phòng.',
                                          'cemetery': 'Tưởng niệm tại quê nhà xã Kỳ Xuân, Kỳ Anh, Hà Tĩnh / '
                                                      'Chiến trường Hoài Thanh – Hoài Nhơn, Bình Định',
                                          'cemeteryId': 'ntls-quy-nhon-deo-nhong-binh-dinh',
                                          'level': 'L4',
                                          'confidence': 0.99,
                                          'featured': True,
                                          'awards': [],
                                          'letter': {'kind': 'nhat-ky',
                                                     'writtenDate': '1966-07-20',
                                                     'addressee': 'Mẹ Lê Thị Vỹ & Người thương',
                                                     'extent': 'trich',
                                                     'text': 'Mẹ ơi lòng con như sóng dâng cao, như dòng phi '
                                                             'lao góp gió, vì quê mình đấu tranh cho 2 miền '
                                                             'thống nhất yên vui mẹ ơi... Mẹ ơi miền Nam '
                                                             'sóng gió hôm nay, như ngày mai đây mây đất '
                                                             'trời trong sáng, như hai miền với nhịp cầu '
                                                             'Hiền Lương, mẹ con sẽ đoàn viên xóa hết buồn '
                                                             'và thương.\n'
                                                             '\n'
                                                             'Anh biết rồi sẽ phải xa em\n'
                                                             'Vì một lẽ giản đơn em nhỉ\n'
                                                             'Tổ quốc cần anh người chiến sĩ\n'
                                                             'Giải phóng quân chiến đấu vì dân\n'
                                                             'Lúc này, Đảng, Tổ quốc đang cần\n'
                                                             'Thì em ạ! Tình riêng đành đôi ngả...',
                                                     'editorNote': "Trích cuốn sổ tay 104 trang đề tên 'Cao "
                                                                   "Xuân Tuất' khởi viết ngày 20/07/1966, "
                                                                   'nhặt tại Đồi 724 Đắk Tô tháng 11/1967 và '
                                                                   'được cựu binh Mỹ Peter Mathews trao trả '
                                                                   'gia đình tại Hà Tĩnh tháng 03/2023.',
                                                     'sourceName': 'Báo Đại Đoàn Kết & Chuyên trang Câu '
                                                                   'chuyện Lịch sử',
                                                     'sourceUrl': 'https://daidoanket.vn/hanh-trinh-tro-ve-cua-cuon-so-tay-dac-biet-thoi-chien-10244970.html',
                                                     'heldAt': 'Gia đình cháu ruột Hà Huy Mỳ (thôn Cao '
                                                               'Thắng, xã Kỳ Xuân, huyện Kỳ Anh, tỉnh Hà '
                                                               'Tĩnh)',
                                                     'textVerified': False},
                                          'story': 'Là con trai duy nhất trong gia đình 4 chị em tại vùng '
                                                   'biển Cao Thắng (Kỳ Xuân, Kỳ Anh, Hà Tĩnh), Cao Văn Tuất '
                                                   'nổi tiếng ham học và có năng khiếu thơ ca, hội họa. Nhập '
                                                   'ngũ ngày 06/04/1963 vào Trung đoàn 22 (Sư đoàn 3 Sao '
                                                   'Vàng), anh chiến đấu qua chiến trường Tây Nguyên – Khu 5 '
                                                   'và hy sinh ngày 10/12/1967 tại thôn Tường Lâm, xã Hoài '
                                                   'Thanh (Hoài Nhơn, Bình Định) theo bản trích lục của Cục '
                                                   'Chính sách Bộ Quốc phòng. Trước đó vào tháng 11/1967 '
                                                   'dưới chân Đồi 724 (Đắk Tô), cuốn sổ tay bọc nylon ghi '
                                                   "tên 'Cao Xuan Tuat' đầy thơ, lời bài hát và nét vẽ hoa "
                                                   'tinh tế trong ba lô của anh được cựu binh Mỹ Peter '
                                                   'Mathews nhặt và nâng niu suốt 56 năm. Nhờ đối chiếu hồ '
                                                   'sơ lưu trữ và lời xác nhận của đồng đội cùng nhập ngũ '
                                                   'Nguyễn Tiến Huế, sáng 05/03/2023 ông Peter Mathews đã '
                                                   'vượt nửa vòng trái đất về xã Kỳ Xuân trao tận tay kỷ vật '
                                                   'thiêng liêng này cho gia đình liệt sĩ.',
                                          'sourceName': 'Báo Dân trí — Cuốn nhật ký lưu lạc: Ký ức về người '
                                                        'lính cả thanh xuân ở chiến trường',
                                          'sourceUrl': 'https://dantri.com.vn/lao-dong-viec-lam/cuon-nhat-ky-luu-lac-ky-uc-ve-nguoi-linh-ca-thanh-xuan-o-chien-truong-20230208171443288.htm',
                                          'secondarySourceName': 'Báo Thanh Niên — Cựu binh Mỹ xúc động trao '
                                                                 'lại cuốn nhật ký cho thân nhân liệt sĩ Cao '
                                                                 'Văn Tuất (05/03/2023)',
                                          'secondarySourceUrl': 'https://thanhnien.vn/cuu-binh-my-xuc-dong-trao-lai-cuon-nhat-ky-cho-than-nhan-liet-si-cao-van-tuat-toi-thay-nhe-long-185230305114027044.htm',
                                          'ageAtSacrifice': 25,
                                          'familyInfo': 'Con trai duy nhất trong gia đình có 4 chị em; cha '
                                                        'là ông Cao Văn Kế, mẹ là bà Lê Thị Vỹ, ba chị em '
                                                        'gái là Cao Thị Diếu, Cao Thị Nồng và Cao Thị Nành; '
                                                        'cháu gọi bằng cậu là ông Hà Huy Mỳ đang thờ cúng và '
                                                        'lưu giữ cuốn nhật ký.',
                                          'partyYouthStatus': 'Đoàn viên Đoàn Thanh niên Lao động Việt Nam '
                                                              "(ghi 5 chỉ tiêu đoàn viên '5 tốt' trong sổ "
                                                              'tay)',
                                          'learnMoreLinks': [{'title': 'Cựu binh Mỹ trao trả nhật ký của '
                                                                       'liệt sĩ Cao Văn Tuất',
                                                              'site': 'Báo Quân đội nhân dân (qdnd.vn)',
                                                              'url': 'https://www.qdnd.vn/phong-su-dieu-tra/phong-su/cuu-binh-my-trao-tra-nhat-ky-cua-liet-si-cao-van-tuat-720789'}]}],
 'tran-hiep-hoa-long-an-1963': [{'id': 'ls-pham-van-ghi-duc-hue-1966',
                                 'name': 'Phạm Văn Ghi',
                                 'birthYear': 1947,
                                 'sacrificeDate': '01/08/1966',
                                 'hometown': 'Xã Mỹ Thạnh Đức, huyện Đức Huệ, tỉnh Long An',
                                 'homeProvince': 'Long An',
                                 'rankRole': 'Chiến sĩ Bộ đội địa phương tỉnh Long An',
                                 'unitRaw': 'Bộ đội địa phương huyện Đức Huệ – Tỉnh đội Long An',
                                 'unitCode': 'D1 Long An / Đặc công Đức Hòa',
                                 'familyId': 'fam-me-tran-thi-sang-long-an-dong-nai',
                                 'familyRole': 'Con trai lớn hy sinh của Bà Mẹ VNAH Trần Thị Sang · Anh trai '
                                               'ruột các Liệt sĩ Phạm Văn Ní & Phạm Văn Sĩ',
                                 'familyInfo': 'Con trai của Bà Mẹ VNAH Trần Thị Sang (sinh 1916) và ông '
                                               'Phạm Văn Cung; anh ruột hai liệt sĩ chống Mỹ Phạm Văn Ní '
                                               '(1949–10/06/1965) và Phạm Văn Sĩ (1953–19/06/1971).',
                                 'enlistmentPeriod': 'Lớn lên tại vùng căn cứ Đức Huệ (Long An), sớm gia '
                                                     'nhập bộ đội địa phương tỉnh Long An chiến đấu chống Mỹ',
                                 'sacrificeLocation': 'Xã Mỹ Thạnh Đức, huyện Đức Huệ, tỉnh Long An (hy sinh '
                                                      'trong trận càn của địch, chưa tìm thấy hài cốt)',
                                 'commemorationNotes': 'Gia đình Mẹ VNAH Trần Thị Sang được Nhà nước tặng '
                                                       'thưởng Huân chương Độc lập hạng Ba năm 1985 và phong '
                                                       'tặng danh hiệu Bà Mẹ VNAH theo Quyết định số '
                                                       '394/KTCTN ngày 17/12/1994.',
                                 'cemetery': 'Nghĩa trang Liệt sĩ huyện Đức Huệ, tỉnh Long An / Tưởng niệm '
                                             'cùng gia đình tại Long Khánh, Đồng Nai',
                                 'cemeteryId': 'ntls-dong-nai-xuan-loc',
                                 'level': 'L4',
                                 'confidence': 0.98,
                                 'awards': [],
                                 'story': 'Sinh năm 1947 tại xã Mỹ Thạnh Đức (Đức Huệ, Long An), Phạm Văn '
                                          'Ghi sớm nối bước truyền thống yêu nước gia nhập bộ đội địa phương '
                                          'tỉnh Long An, chiến đấu kiên cường giữa vùng bom pháo và chất độc '
                                          'hóa học ác liệt. Hơn một năm sau ngày em trai Phạm Văn Ní hy sinh '
                                          '(10/06/1965), ngày 01/08/1966 anh Phạm Văn Ghi anh dũng hy sinh '
                                          'trong một trận càn lớn của địch ngay trên quê nhà khi vừa tròn 19 '
                                          'tuổi và đến nay vẫn chưa tìm thấy hài cốt.',
                                 'sourceName': 'Chuyên trang Câu chuyện Lịch sử — Hồ sơ Bà Mẹ VNAH Trần Thị '
                                               'Sang',
                                 'sourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/me-tran-thi-sang',
                                 'secondarySourceName': 'Thư viện tỉnh Đồng Nai — Tuyển tập Bà mẹ Việt Nam '
                                                        'Anh hùng đất Đồng Nai (trang 10)',
                                 'secondarySourceUrl': 'https://tailieuso.thuviendongnai.gov.vn/wp-content/uploads/2022/08/Ba-me-Viet-Nam-Anh-hung-dat-Dong-Nai.pdf'}],
 'xuan-loc-ho-chi-minh-1975': [{'id': 'ls-pham-van-si-xuan-loc-1971',
                                'name': 'Phạm Văn Sĩ',
                                'birthYear': 1953,
                                'sacrificeDate': '19/06/1971',
                                'hometown': 'Quê gốc xã Mỹ Thạnh Đức, huyện Đức Huệ, tỉnh Long An · Cư trú '
                                            'ấp Bảo Vinh B, TP. Long Khánh, tỉnh Đồng Nai',
                                'homeProvince': 'Đồng Nai',
                                'rankRole': 'Chiến sĩ Trinh sát Đặc công mặt trận Xuân Lộc – Long Khánh',
                                'unitRaw': 'Lực lượng Trinh sát Đặc công địa phương Xuân Lộc – Long Khánh '
                                           '(Đồng Nai)',
                                'unitCode': 'D1 Đặc công U1 / E4 F5 Biên Hòa',
                                'familyId': 'fam-me-tran-thi-sang-long-an-dong-nai',
                                'familyRole': 'Người con trai liệt sĩ thứ ba của Bà Mẹ VNAH Trần Thị Sang · '
                                              'Em trai ruột các Liệt sĩ Phạm Văn Ghi & Phạm Văn Ní',
                                'familyInfo': 'Con trai của Bà Mẹ VNAH Trần Thị Sang và ông Phạm Văn Cung; '
                                              'sau khi hai anh ruột Phạm Văn Ní (1949–1965) và Phạm Văn Ghi '
                                              '(1947–1966) hy sinh tại Long An, gia đình chuyển về Bảo Vinh '
                                              'B (Long Khánh) và anh tiếp tục lên đường chiến đấu ở tuổi 17.',
                                'enlistmentPeriod': 'Năm 1970, ở tuổi 17, được mẹ trực tiếp đưa vào căn cứ '
                                                    'gửi các đồng chí Tư Chàm, Ba Hương tham gia lực lượng '
                                                    'vũ trang rồi trở thành chiến sĩ trinh sát đặc công Xuân '
                                                    'Lộc',
                                'sacrificeLocation': 'Khu vực Ruộng Tre (nay thuộc xã Bảo Quang, TP. Long '
                                                     'Khánh), tỉnh Đồng Nai',
                                'commemorationNotes': 'Sau khi anh hy sinh, một người mẹ nuôi địa phương đã '
                                                      'bất chấp hiểm nguy đưa thi hài anh về an táng tử tế; '
                                                      'gia đình được tặng Huân chương Độc lập hạng Ba (1985) '
                                                      'và Mẹ Trần Thị Sang được phong tặng Bà Mẹ VNAH '
                                                      '(17/12/1994).',
                                'cemetery': 'Nghĩa trang Liệt sĩ TP. Long Khánh / Nghĩa trang Liệt sĩ tỉnh '
                                            'Đồng Nai',
                                'cemeteryId': 'ntls-dong-nai-xuan-loc',
                                'level': 'L4',
                                'confidence': 0.98,
                                'awards': [],
                                'story': 'Sau khi hai người anh trai Phạm Văn Ní và Phạm Văn Ghi lần lượt hy '
                                         'sinh tại Long An (1965–1966), năm 1967 gia đình Mẹ Trần Thị Sang '
                                         'chuyển về Bảo Vinh B (Long Khánh, Đồng Nai). Đến năm 1970, mới '
                                         'tròn 17 tuổi, chàng trai Phạm Văn Sĩ tha thiết xin mẹ cho đi du '
                                         'kích và nhanh chóng trở thành chiến sĩ trinh sát đặc công gan dạ '
                                         'của chiến trường Xuân Lộc. Ngày 19/06/1971, trong chuyến công tác '
                                         'tại Ruộng Tre (nay thuộc xã Bảo Quang, TP. Long Khánh), anh lọt ổ '
                                         'phục kích của địch và anh dũng hy sinh ở tuổi 18; địch canh giữ '
                                         'thi hài suốt 3 ngày để uy hiếp tinh thần nhân dân và bắt giam cha '
                                         'mẹ anh hơn 40 ngày.',
                                'sourceName': 'Chuyên trang Câu chuyện Lịch sử — Hồ sơ Bà Mẹ VNAH Trần Thị '
                                              'Sang',
                                'sourceUrl': 'https://cauchuyenlichsu.vn/ky-uc-song-mai/me-tran-thi-sang',
                                'secondarySourceName': 'Thư viện tỉnh Đồng Nai — Tuyển tập Bà mẹ Việt Nam '
                                                       'Anh hùng đất Đồng Nai (trang 10)',
                                'secondarySourceUrl': 'https://tailieuso.thuviendongnai.gov.vn/wp-content/uploads/2022/08/Ba-me-Viet-Nam-Anh-hung-dat-Dong-Nai.pdf'}]}

DAY500_SQUAD_GROUPS = [{'label': 'Cùng Mặt trận Hang Đá Sập (Hà Nha, Đại Lộc) & Trung đoàn Pháo binh 575 — Mặt trận 44 Quảng Đà '
           '(1969 / Chiến dịch 500 ngày đêm 2026)',
  'context': 'Các chiến sĩ Trung đoàn Pháo binh 575 và Đơn vị Thương nghiệp K600 hy sinh trong trận bom ngày '
             '25/04/1969 tại Hang Đá Sập và Mặt trận 44 Quảng Đà — được thân nhân, Ban Liên lạc 575 và Bộ '
             'CHQS TP. Đà Nẵng tìm kiếm, quy tập 9 hài cốt về NTLS xã Hà Nha tháng 07/2026.',
  'members': ['ls-tap-the-9-liet-si-hang-da-sap-1969',
              'ls-hoang-tien-ngu-e575-hang-da-sap-1969',
              'ls-nguyen-van-nhien-e575-quang-da-1969']},
 {'label': 'Cùng Mặt trận Đại Lộc – Vành đai Hòa Vang (Đặc khu Quảng Đà 1963–1973)',
  'context': 'Cán bộ lãnh đạo Huyện ủy, giao liên Quân ủy, du kích xã Đại Cường (Đại Lộc) và nữ Trung đội '
             'trưởng Trung đội nữ Lê Thị Hồng Gấm (Hòa Phong, Hòa Vang) kiên cường bám trụ tuyến tây nam Đà '
             'Nẵng.',
  'members': ['ls-huynh-xuan-nhi-dai-loc-1969',
              'ls-ho-thi-ngoan-dai-loc-1970',
              'ls-nguyen-thai-huy-dai-cuong-dai-loc-1963',
              'ls-nguyen-thi-xuan-mai-hoa-vang-1973']},
 {'label': 'Cùng Lực lượng Biệt động K20, Đội Lê Độ & Quận ủy Nội đô Đà Nẵng (1965–1972)',
  'context': 'Những cán bộ, chiến sĩ biệt động bám trụ chiến đấu ngay giữa sào huyệt địch tại nội đô Đà '
             'Nẵng, K20 Ngũ Hành Sơn, Quận Nhất, Thanh Khê và Quận Sông Đà (Sơn Trà).',
  'members': ['ls-le-do-da-nang-1965',
              'ls-dang-lu-son-hai-da-nang-1966',
              'ls-me-nhu-le-thi-danh-1968',
              'ls-nguyen-van-hue-thanh-khe-1968',
              'ls-tran-thi-chien-k20-da-nang-1972']},
 {'label': "Cùng 'Trung đoàn Mũ sắt' (Tiểu đoàn 7, Trung đoàn 209, Sư đoàn 312) trận Điểm cao 995 Chư Tan "
           'Kra (03/1968)',
  'context': "Những chiến sĩ ưu tú của Tiểu đoàn 7, Trung đoàn 209 ('Trung đoàn Mũ sắt' Hà Nội) cùng hành "
             'quân vào Tây Nguyên tháng 02/1968, anh dũng hy sinh trên Điểm cao 995 Chư Tan Kra '
             '(21–26/03/1968) và được tìm thấy, xác định tên qua các kỷ vật thiêng liêng (bi-đông khắc Tháp '
             'Rùa, ví da, bút kim tinh) cùng 170 hài cốt quy tập.',
  'members': ['ls-ta-ngoc-giao-chu-tan-kra-1968',
              'ls-hoang-quang-loi-chu-tan-kra-1968',
              'ls-pham-ba-thi-chu-tan-kra-1968',
              'ls-tap-the-204-e209-chu-tan-kra-1968']},
 {'label': "Cùng Hành trình 'Nối dấu vết – Kỷ vật trở về' từ Cựu binh Mỹ tại Mặt trận Tây Nguyên B3 "
           '(1967–1968)',
  'context': 'Ba Liệt sĩ Mặt trận Tây Nguyên (Plei Ya Bo 07/1967, Đồi 724 Đắk Tô 11–12/1967, Chư Tan Kra '
             '03/1968) có sổ nhật ký, tranh tự họa và chiếc ví da được các cựu binh Mỹ (Clay Andrews, Steve '
             'Edmunds, Peter Mathews, John Cimino) cất giữ hơn 50–56 năm và trao trả tận tay gia đình giai '
             'đoạn 2016–2023.',
  'members': ['ls-hoang-quang-loi-chu-tan-kra-1968',
              'ls-cao-van-tuat-e22-f3-1967',
              'ls-pham-tuan-tai-plei-ya-bo-1967']},
 {'label': "Thế hệ Trí thức – Sinh viên Hà Nội 'Xếp bút nghiên ra trận' để lại Nhật ký, Thư thơ & Kỷ vật "
           'Chiến trường (1968–1972)',
  'context': 'Bốn gương mặt thanh niên – trí thức tiêu biểu của Thủ đô Hà Nội (giảng viên tiếng Nga ĐH Tổng '
             'hợp Phạm Bá Thi, họa sĩ Trường Mỹ thuật Hoàng Thượng Lân, trung vệ Sư đoàn 308 Trần Minh Tiến '
             'và sinh viên Khoa Ngữ văn Vũ Đình Văn) đã ngã xuống trên các mặt trận Chư Tan Kra, Đường 9 – '
             'Khe Sanh – Nam Lào và trận địa tên lửa Đồng Mai, để lại di sản tinh thần vô giá.',
  'members': ['ls-pham-ba-thi-chu-tan-kra-1968',
              'ls-tran-minh-tien-1968',
              'ls-hoang-thuong-lan-1971',
              'ls-vu-dinh-van-1972']},
 {'label': 'Cùng Trận tiến công Sân bay Biên Hòa đêm 31/01/1968 & Khu mộ chung 72 Liệt sĩ quy tập năm 2017',
  'context': 'Các cán bộ, chiến sĩ Tiểu đoàn 1 Đặc công U1 Biên Hòa và Trung đoàn 4, Trung đoàn 5 (Sư đoàn '
             '5) cùng hy sinh đêm Giao thừa Tết Mậu Thân 31/01/1968 tại Sân bay Biên Hòa, được tìm thấy từ '
             'hố chôn tập thể ngày 13/04/2017 nhờ tư liệu cựu binh Mỹ – Việt và an táng chung tại NTLS tỉnh '
             'Đồng Nai ngày 12/07/2017.',
  'members': ['ls-tap-the-150-liet-si-san-bay-bien-hoa-1968',
              'ls-le-huu-le-san-bay-bien-hoa-1968',
              'ls-bui-xuan-thuoc-san-bay-bien-hoa-1968',
              'ls-ngo-van-bang-san-bay-bien-hoa-1968',
              'ls-vu-doan-ket-san-bay-bien-hoa-1968']},
 {'label': 'Cùng Mặt trận Biên Hòa U1 — Tỉnh ủy U1, Đặc công U1 & Đội Biệt động 238 (1968–1969)',
  'context': 'Tập thể lãnh đạo Tỉnh ủy Biên Hòa U1 (Bí thư Nguyễn Văn Trị), Đội Biệt động 238 đánh Tổng kho '
             'Long Bình (Anh hùng Bùi Văn Hòa) và lực lượng Đặc công U1 tiến công Sân bay Biên Hòa trong cao '
             'trào Mậu Thân 1968–1969.',
  'members': ['ls-bui-van-hoa-bien-hoa-1968',
              'ls-nguyen-van-tri-u1-bien-hoa-1969',
              'ls-tap-the-150-liet-si-san-bay-bien-hoa-1968']},
 {'label': 'Cùng Trung đoàn 22, Sư đoàn 3 Sao Vàng trên chiến trường Bắc Bình Định (1966–1967) — Hành trình '
           'tìm mộ & kỷ vật Việt – Mỹ',
  'context': 'Tập thể 60 Liệt sĩ Trung đoàn 22 (Sư đoàn 3 Sao Vàng) hy sinh tại Đồi Xuân Sơn (27/12/1966, '
             'quy tập năm 2022 từ tọa độ cựu binh Mỹ) và chiến sĩ cùng Trung đoàn 22 Cao Văn Tuất (hy sinh '
             '10/12/1967 tại Hoài Thanh, Hoài Nhơn; nhật ký được cựu binh Mỹ Peter Mathews trao trả tháng '
             '03/2023).',
  'members': ['ls-tap-the-60-liet-si-doi-xuan-son-1966', 'ls-cao-van-tuat-e22-f3-1967']}]

DAY500_MAPS_SEED = [{'id': 'map-svg-hang-da-sap-dai-loc-quang-da',
  'title': 'Sơ đồ Hành lang Mặt trận 44 Quảng Đà: Hang Đá Sập – Hà Nha (1969 / 2026)',
  'subtitle': 'Sông Vu Gia, căn cứ Trung đoàn Pháo binh 575 – K600 và khu vực quy tập Chiến dịch 500 ngày '
              'đêm',
  'map_kind': 'tactical_svg',
  'region_tag': 'quang-nam-da-nang',
  'period_id': 'P4_1969_1973',
  'battle_id': 'tran-hang-da-sap-ha-nha-dai-loc-1969',
  'file_url': 'assets/maps/15-hang-da-sap-dai-loc-quang-da-1969.svg',
  'width': 960,
  'height': 600,
  'summary': 'Sơ đồ địa bàn tây Đại Lộc – thượng lưu sông Vu Gia nối Thượng Đức, Hang Đá Sập (xã Hà Nha), '
             'NTLS xã Hà Nha – Đại Đồng và vành đai Hòa Vang – Đà Nẵng nơi Bộ CHQS TP. Đà Nẵng quy tập 9 hài '
             'cốt liệt sĩ tháng 07/2026.',
  'credit': 'Bản vẽ chiến dịch Ký Ức Việt Nam Atlas',
  'license': 'CC BY-NC-SA 4.0 (Ký Ức Việt Nam Atlas)',
  'source_name': 'Báo Tin Tức (TTXVN) & Báo Đà Nẵng',
  'source_url': 'https://baotintuc.vn/hanh-trinh-dua-cac-liet-si-tro-ve-sau-hon-nua-the-ky-tai-hang-da-sap-post1090488.html'},
 {'id': 'map-svg-chu-tan-kra-e209-kon-tum',
  'title': 'Sơ đồ Trận Điểm cao 995 Chư Tan Kra — Trung đoàn 209 Mũ sắt (26/03/1968)',
  'subtitle': 'Mũi tập kích Tiểu đoàn 7 (E209, F312) tây sông Pô Kô và hành trình quy tập hơn 170 hài cốt '
              'qua kỷ vật',
  'map_kind': 'tactical_svg',
  'region_tag': 'national',
  'period_id': 'P3_1965_1968',
  'battle_id': 'tran-chu-tan-kra-e209-kon-tum-1968',
  'file_url': 'assets/maps/16-chu-tan-kra-e209-kon-tum-1968.svg',
  'width': 960,
  'height': 600,
  'summary': 'Sơ đồ bình độ Điểm cao 995 Chư Tan Kra (FSB 14, xã Ya Xiêr, huyện Sa Thầy, Kon Tum), hướng đột '
             "kích rạng sáng 26/03/1968 của Tiểu đoàn 7 (Trung đoàn 209 'Mũ sắt' Hà Nội) và vị trí Khu Tưởng "
             'niệm Liệt sĩ Chư Tan Kra.',
  'credit': 'Bản vẽ chiến thuật Ký Ức Việt Nam Atlas',
  'license': 'CC BY-NC-SA 4.0 (Ký Ức Việt Nam Atlas)',
  'source_name': 'Báo Nhân Dân & Báo Quân đội nhân dân',
  'source_url': 'https://nhandan.vn'},
 {'id': 'map-svg-san-bay-bien-hoa-tet-1968',
  'title': 'Sơ đồ Trận tiến công Sân bay Biên Hòa (31/01/1968) & Hố chôn tập thể',
  'subtitle': 'Đặc công U1 – Trung đoàn 4, Trung đoàn 5 (Sư đoàn 5) và vị trí quy tập 72 hài cốt năm 2017',
  'map_kind': 'tactical_svg',
  'region_tag': 'national',
  'period_id': 'P3_1965_1968',
  'battle_id': 'tran-san-bay-bien-hoa-tet-mau-than-1968',
  'file_url': 'assets/maps/17-san-bay-bien-hoa-tet-mau-than-1968.svg',
  'width': 960,
  'height': 600,
  'summary': 'Sơ đồ hai đường băng căn cứ không quân Sân bay Biên Hòa, các mũi thọc sâu đêm 31/01/1968 của '
             'Tiểu đoàn 1 Đặc công U1 và E4/E5 (Sư đoàn 5) cùng vị trí hố chôn tập thể đầu đông được tìm '
             'thấy năm 2017 nhờ bản đồ cựu binh Mỹ – Việt.',
  'credit': 'Bản vẽ chiến thuật Ký Ức Việt Nam Atlas',
  'license': 'CC BY-NC-SA 4.0 (Ký Ức Việt Nam Atlas)',
  'source_name': 'Báo Nhân Dân & Báo Quân đội nhân dân',
  'source_url': 'https://www.qdnd.vn'}]

DAY500_VIDEOS_SEED = [{'id': 'vid-hang-da-sap-qpvn-2026',
  'title': 'Mãi tri ân những hy sinh vì Tổ quốc, vì Nhân dân — Chiến dịch 500 ngày đêm & Hang Đá Sập',
  'channel': 'Truyền hình Quốc phòng Việt Nam (QPVN)',
  'duration': 'Bản tin QPVN (15/07/2026)',
  'youtube_id': 'd7nwTQAqNQ4',
  'url': 'https://www.youtube.com/watch?v=d7nwTQAqNQ4',
  'thumbnail_url': 'https://i.ytimg.com/vi/d7nwTQAqNQ4/hqdefault.jpg',
  'region_tag': 'quang-nam-da-nang',
  'battle_id': 'tran-hang-da-sap-ha-nha-dai-loc-1969',
  'martyr_id': 'ls-tap-the-9-liet-si-hang-da-sap-1969',
  'family_id': None,
  'cemetery_id': 'ntls-ha-nha-dai-loc',
  'summary': 'Bản tin Truyền hình Quốc phòng Việt Nam (QPVN) ghi nhận Chiến dịch 500 ngày đêm và công tác '
             'tìm kiếm, quy tập 9 hài cốt liệt sĩ tại Hang Đá Sập (xã Hà Nha, TP. Đà Nẵng).'},
 {'id': 'vid-chu-tan-kra-vovtv',
  'title': 'Chư Tan Kra Mây trắng – Lời tri ân cho các anh hùng bảo vệ Tổ quốc',
  'channel': 'Truyền hình Đài Tiếng nói Việt Nam (VOVTV)',
  'duration': 'Phim tư liệu VOVTV',
  'youtube_id': '9ISUjUwyWzA',
  'url': 'https://www.youtube.com/watch?v=9ISUjUwyWzA',
  'thumbnail_url': 'https://i.ytimg.com/vi/9ISUjUwyWzA/hqdefault.jpg',
  'region_tag': 'national',
  'battle_id': 'tran-chu-tan-kra-e209-kon-tum-1968',
  'martyr_id': 'ls-tap-the-204-e209-chu-tan-kra-1968',
  'family_id': None,
  'cemetery_id': 'kdt-chu-tan-kra-ntls-sa-thay-kon-tum',
  'summary': 'Phim tư liệu VOVTV về trận chiến Điểm cao 995 Chư Tan Kra (26/03/1968), Khu Tưởng niệm Chư Tan '
             'Kra và hành trình trở lại chiến trường tìm đồng đội của các cựu chiến binh Trung đoàn 209 Mũ '
             'sắt.'},
 {'id': 'vid-chu-tan-kra-vtv3',
  'title': 'Trận Chư Tan Kra 1968: Cuộc tử chiến của Trung đoàn Mũ sắt Hà Nội',
  'channel': 'VTV3 — Đài Truyền hình Việt Nam',
  'duration': 'Phóng sự tư liệu VTV3',
  'youtube_id': '5FVn9o9JFoM',
  'url': 'https://www.youtube.com/watch?v=5FVn9o9JFoM',
  'thumbnail_url': 'https://i.ytimg.com/vi/5FVn9o9JFoM/hqdefault.jpg',
  'region_tag': 'national',
  'battle_id': 'tran-chu-tan-kra-e209-kon-tum-1968',
  'martyr_id': 'ls-ta-ngoc-giao-chu-tan-kra-1968',
  'family_id': None,
  'cemetery_id': 'kdt-chu-tan-kra-ntls-sa-thay-kon-tum',
  'summary': 'Chương trình tư liệu VTV3 tái hiện trận tập kích rạng sáng 26/03/1968 của Tiểu đoàn 7, Trung '
             'đoàn 209 (Sư đoàn 312) vào căn cứ hỏa lực FSB 14 trên đỉnh Chư Tan Kra.'},
 {'id': 'vid-chu-tan-kra-vtvtalk',
  'title': 'Cuộc tử chiến Chư Tan Kra 1968 & Ký ức tìm đồng đội',
  'channel': 'VTV TALK — Đài Truyền hình Việt Nam',
  'duration': 'Phóng sự tư liệu VTV',
  'youtube_id': 'IGhWupKe9c0',
  'url': 'https://www.youtube.com/watch?v=IGhWupKe9c0',
  'thumbnail_url': 'https://i.ytimg.com/vi/IGhWupKe9c0/hqdefault.jpg',
  'region_tag': 'national',
  'battle_id': 'tran-chu-tan-kra-e209-kon-tum-1968',
  'martyr_id': 'ls-hoang-quang-loi-chu-tan-kra-1968',
  'family_id': None,
  'cemetery_id': 'kdt-chu-tan-kra-ntls-sa-thay-kon-tum',
  'summary': 'Phóng sự VTV ghi lại hành trình cựu chiến binh Trung đoàn 209 tìm kiếm hài cốt và trao trả kỷ '
             'vật liệt sĩ về với thân nhân tại Hà Nội và các tỉnh phía Bắc.'},
 {'id': 'vid-cao-van-tuat-vovtv',
  'title': 'Cựu binh Mỹ Peter Mathews tới Hà Tĩnh trao trả cuốn sổ tay của liệt sĩ Cao Văn Tuất',
  'channel': 'Truyền hình Đài Tiếng nói Việt Nam (VOVTV)',
  'duration': 'Phóng sự VOVTV (03/2023)',
  'youtube_id': 'p0DshGczhhg',
  'url': 'https://www.youtube.com/watch?v=p0DshGczhhg',
  'thumbnail_url': 'https://i.ytimg.com/vi/p0DshGczhhg/hqdefault.jpg',
  'region_tag': 'national',
  'battle_id': 'deo-nhong-duong-lieu-binh-dinh-1965',
  'martyr_id': 'ls-cao-van-tuat-e22-f3-1967',
  'family_id': None,
  'cemetery_id': None,
  'summary': 'Phóng sự ghi lại giây phút xúc động tháng 03/2023 khi cựu binh Mỹ Peter Mathews vượt nửa vòng '
             'trái đất về xã Kỳ Xuân (Hà Tĩnh) trao tận tay gia đình cuốn nhật ký 104 trang của liệt sĩ Cao '
             'Văn Tuất sau 56 năm.'},
 {'id': 'vid-di-anh-vtv24',
  'title': 'Giây phút xúc động di ảnh phục dựng được trao về với gia đình liệt sĩ',
  'channel': 'VTV24 — Đài Truyền hình Việt Nam',
  'duration': 'Phóng sự VTV24',
  'youtube_id': 'JWrD2WRbxwk',
  'url': 'https://www.youtube.com/watch?v=JWrD2WRbxwk',
  'thumbnail_url': 'https://i.ytimg.com/vi/JWrD2WRbxwk/hqdefault.jpg',
  'region_tag': 'national',
  'battle_id': 'duong-9-khe-sanh-1968',
  'martyr_id': 'ls-kha-van-viet-khe-sanh-1967',
  'family_id': None,
  'cemetery_id': None,
  'summary': 'Phóng sự VTV24 về nỗ lực phục dựng di ảnh và trao trả kỷ vật liệt sĩ về với thân nhân — tinh '
             'thần cốt lõi của Hợp phần Gìn giữ chân dung trong Đề án Hành trình trở về.'},
 {'id': 'vid-ky-vat-58-nam-vtv3',
  'title': 'Cựu binh Mỹ trao trả kỷ vật liệt sĩ Việt Nam sau 58 năm giữ kín',
  'channel': 'VTV3 — Đài Truyền hình Việt Nam',
  'duration': 'Phóng sự VTV3',
  'youtube_id': 'dWrfcgnR2hs',
  'url': 'https://www.youtube.com/watch?v=dWrfcgnR2hs',
  'thumbnail_url': 'https://i.ytimg.com/vi/dWrfcgnR2hs/hqdefault.jpg',
  'region_tag': 'national',
  'battle_id': 'duong-9-khe-sanh-1968',
  'martyr_id': 'ls-kha-van-viet-khe-sanh-1967',
  'family_id': None,
  'cemetery_id': 'ntls-duong-9',
  'summary': 'Câu chuyện nhân văn về hành trình những kỷ vật thời chiến vượt qua hơn nửa thế kỷ trở về với '
             'gia đình liệt sĩ tại Mặt trận Khe Sanh – Quảng Trị.'}]

DAY500_GALLERY_SEED = [{'id': 'gal-dai-tuong-niem-hoa-vang',
  'title': 'Đài Tưởng niệm Liệt sĩ huyện Hòa Vang (TP. Đà Nẵng)',
  'category': 'memorial',
  'region_tag': 'quang-nam-da-nang',
  'battle_id': 'vanh-dai-diet-my-hoa-vang-dai-loc-1965-1972',
  'martyr_id': 'ls-nguyen-thi-xuan-mai-hoa-vang-1973',
  'cemetery_id': 'ntls-hoa-vang-da-nang',
  'file_url': 'assets/gallery/dai-tuong-niem-hoa-vang.jpg',
  'width': 1280,
  'height': 718,
  'caption': 'Cổng tam quan và Đài Tưởng niệm Liệt sĩ huyện Hòa Vang (TP. Đà Nẵng) — nơi tưởng niệm hàng '
             'nghìn Anh hùng Liệt sĩ và Trung đội nữ Lê Thị Hồng Gấm trên Vành đai diệt Mỹ Hòa Vang.',
  'credit': 'Wikimedia Commons',
  'license': 'CC BY-SA 3.0',
  'source_name': 'Kho lưu trữ mở Wikimedia Commons',
  'source_url': 'https://commons.wikimedia.org/wiki/File:%C4%90%C3%A0i_T%C6%B0%E1%BB%9Fng_ni%E1%BB%87m_Li%E1%BB%87t_s%C4%A9_huy%E1%BB%87n_H%C3%B2a_Vang,_%C4%90%C3%A0_N%E1%BA%B5ng.jpeg'},
 {'id': 'gal-bien-hoa-f100-tet-1968',
  'title': 'Tiêm kích F-100 Mỹ bị phá hủy trong trận Sân bay Biên Hòa Tết Mậu Thân (31/01/1968)',
  'category': 'battlefield',
  'region_tag': 'national',
  'battle_id': 'tran-san-bay-bien-hoa-tet-mau-than-1968',
  'martyr_id': 'ls-tap-the-150-liet-si-san-bay-bien-hoa-1968',
  'cemetery_id': 'ntls-dong-nai-xuan-loc',
  'file_url': 'assets/gallery/bien-hoa-f100-tet-1968.jpg',
  'width': 1280,
  'height': 990,
  'caption': 'Xác máy bay tiêm kích F-100 thuộc Liên đoàn Không quân Chiến thuật số 3 Mỹ bị phá hủy trên sân '
             'đỗ Sân bay Biên Hòa sau đòn tập kích đêm 31/01/1968 của Đặc công U1 và Sư đoàn 5.',
  'credit': 'U.S. Air Force Historical Archives',
  'license': 'Public domain',
  'source_name': 'Kho lưu trữ mở Wikimedia Commons',
  'source_url': 'https://commons.wikimedia.org/wiki/File:3rd_Tactical_Fighter_Wing_F-100_destroyed_in_VC_mortar_attack.jpg'},
 {'id': 'gal-bien-hoa-504th-hq-tet-1968',
  'title': 'Sở chỉ huy Liên đoàn 504 tại Sân bay Biên Hòa trúng hỏa lực Giải phóng (Tết Mậu Thân 1968)',
  'category': 'battlefield',
  'region_tag': 'national',
  'battle_id': 'tran-san-bay-bien-hoa-tet-mau-than-1968',
  'martyr_id': 'ls-le-huu-le-san-bay-bien-hoa-1968',
  'cemetery_id': None,
  'file_url': 'assets/gallery/bien-hoa-504th-hq-tet-1968.jpg',
  'width': 1280,
  'height': 889,
  'caption': 'Khu Sở chỉ huy Liên đoàn Hỗ trợ Không quân Chiến thuật 504 tại căn cứ Sân bay Biên Hòa bị phá '
             'hủy nặng trong đợt Tổng tiến công Xuân Mậu Thân 1968.',
  'credit': 'U.S. Air Force Historical Archives',
  'license': 'Public domain',
  'source_name': 'Kho lưu trữ mở Wikimedia Commons',
  'source_url': 'https://commons.wikimedia.org/wiki/File:504th_Tactical_Air_Support_Group_HQ_at_Bien_Hoa_Air_Base_hit_by_VC_mortar_fire.jpg'},
 {'id': 'gal-bien-hoa-19th-billets-tet-1968',
  'title': 'Khu doanh trại Phi đội 19 tại Sân bay Biên Hòa sau trận tập kích 31/01/1968',
  'category': 'battlefield',
  'region_tag': 'national',
  'battle_id': 'tran-san-bay-bien-hoa-tet-mau-than-1968',
  'martyr_id': 'ls-bui-xuan-thuoc-san-bay-bien-hoa-1968',
  'cemetery_id': None,
  'file_url': 'assets/gallery/bien-hoa-19th-billets-tet-1968.jpg',
  'width': 1280,
  'height': 1001,
  'caption': 'Khu doanh trại Phi đội 19 trong căn cứ Sân bay Biên Hòa bị hỏa lực đánh sập mái trong đêm Giao '
             'thừa Tết Mậu Thân 1968.',
  'credit': 'U.S. Air Force Historical Archives',
  'license': 'Public domain',
  'source_name': 'Kho lưu trữ mở Wikimedia Commons',
  'source_url': 'https://commons.wikimedia.org/wiki/File:19th_Tactical_Air_Support_Squadron_billets_at_Bien_Hoa_Air_Base_hit_by_VC_mortar_fire.jpg'}]


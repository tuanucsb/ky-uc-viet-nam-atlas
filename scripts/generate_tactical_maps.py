#!/usr/bin/env python3
"""
Generate 8 publication-grade Vietnamese vector tactical & regional maps (SVG plates)
in the Systema Intelligentiae / Systema Ratio cartographic style for Ký Ức Việt Nam Atlas,
with deep focus on Quảng Nam – Đà Nẵng (Đặc khu Quảng Đà & Tỉnh Quảng Nam, 1954–1975).
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
MAPS_DIR = ROOT_DIR / "assets" / "maps"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def svg_frame(
    title: str,
    subtitle: str,
    plate_no: str,
    scale_label: str,
    body_svg: str,
    legend_items: list[tuple[str, str]],
) -> str:
    legend_rows = []
    for idx, (color, label) in enumerate(legend_items):
        ly = 508 + idx * 20
        legend_rows.append(
            f'<rect x="652" y="{ly - 10}" width="14" height="10" rx="2" fill="{color}" />'
            f'<text x="674" y="{ly - 1}" font-size="12" fill="#e2e8f0" font-family="IBM Plex Sans, system-ui, sans-serif">{esc(label)}</text>'
        )
    legend_block = "\n    ".join(legend_rows)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 600" width="960" height="600" role="img" aria-label="{esc(title)}">
  <title>{esc(title)}</title>
  <desc>{esc(subtitle)}</desc>
  <defs>
    <linearGradient id="seaGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b192c"/>
      <stop offset="100%" stop-color="#091322"/>
    </linearGradient>
    <linearGradient id="landGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#17202b"/>
      <stop offset="100%" stop-color="#111822"/>
    </linearGradient>
    <marker id="arrowRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#f43f5e"/>
    </marker>
    <marker id="arrowGold" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#f59e0b"/>
    </marker>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
    </marker>
    <pattern id="gridPat" width="60" height="60" patternUnits="userSpaceOnUse">
      <path d="M 60 0 L 0 0 0 60" fill="none" stroke="#334155" stroke-width="0.6" stroke-opacity="0.45"/>
    </pattern>
  </defs>

  <rect x="0" y="0" width="960" height="600" rx="10" fill="url(#seaGrad)"/>
  <rect x="0" y="0" width="960" height="600" rx="10" fill="url(#gridPat)"/>

  {body_svg}

  <!-- Top Cartographic Title Cartouche -->
  <rect x="18" y="16" width="630" height="66" rx="8" fill="#0f172a" fill-opacity="0.92" stroke="#475569" stroke-width="1"/>
  <text x="32" y="37" font-size="11.5" font-weight="600" fill="#fbbf24" font-family="IBM Plex Mono, monospace">{esc(plate_no)}</text>
  <text x="32" y="57" font-size="18" font-weight="700" fill="#f8fafc" font-family="IBM Plex Serif, Georgia, serif">{esc(title)}</text>
  <text x="32" y="74" font-size="12" fill="#cbd5e1" font-family="IBM Plex Sans, system-ui, sans-serif">{esc(subtitle)}</text>

  <!-- Compass Rose & Scale -->
  <g transform="translate(904, 54)">
    <circle cx="0" cy="0" r="24" fill="#0f172a" fill-opacity="0.88" stroke="#475569" stroke-width="1"/>
    <path d="M0 -18 L5 0 L0 -4 L-5 0 Z" fill="#fbbf24"/>
    <path d="M0 18 L4 0 L0 4 L-4 0 Z" fill="#64748b"/>
    <text x="0" y="-27" text-anchor="middle" font-size="11" font-weight="700" fill="#f8fafc" font-family="IBM Plex Mono, monospace">BẮC</text>
  </g>

  <!-- Legend Box -->
  <rect x="638" y="474" width="304" height="{28 + len(legend_items) * 20}" rx="8" fill="#0f172a" fill-opacity="0.92" stroke="#475569" stroke-width="1"/>
  <text x="652" y="492" font-size="11.5" font-weight="700" fill="#fbbf24" font-family="IBM Plex Mono, monospace">CHÚ GIẢI BẢN ĐỒ · {esc(scale_label)}</text>
  {legend_block}

  <rect x="1" y="1" width="958" height="598" rx="10" fill="none" stroke="#475569" stroke-width="1.5"/>
</svg>
"""


def pin(x: int, y: int, label: str, sub: str = "", color: str = "#f43f5e", align: str = "start") -> str:
    dx = 11 if align == "start" else (-11 if align == "end" else 0)
    dy = -12 if align == "middle" else 4
    sub_svg = (
        f'<text x="{x + dx}" y="{y + dy + 14}" text-anchor="{align}" font-size="11" fill="#cbd5e1" font-family="IBM Plex Sans, system-ui, sans-serif">{esc(sub)}</text>'
        if sub
        else ""
    )
    return f"""
  <g>
    <circle cx="{x}" cy="{y}" r="8" fill="{color}" fill-opacity="0.24"/>
    <circle cx="{x}" cy="{y}" r="4.8" fill="{color}" stroke="#f8fafc" stroke-width="1.3"/>
    <text x="{x + dx}" y="{y + dy}" text-anchor="{align}" font-size="12.5" font-weight="700" fill="#f8fafc" font-family="IBM Plex Sans, system-ui, sans-serif">{esc(label)}</text>
    {sub_svg}
  </g>"""


def build_all_plates() -> list[str]:
    MAPS_DIR.mkdir(parents=True, exist_ok=True)
    plates = []

    # Plate 01: Tổng đồ Chiến trường Quảng Nam – Đà Nẵng (1954–1975)
    body_01 = f"""
  <!-- Western Truong Son & Quang Nam - Da Nang landmass -->
  <path d="M 0,0 L 520,0 L 545,42 L 525,75 L 555,95 L 598,86 L 612,108 L 585,126 L 615,182 L 662,258 L 718,358 L 775,455 L 820,545 L 845,600 L 0,600 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <!-- Highland ridge contours -->
  <path d="M 30,90 Q 170,130 230,220 T 280,410 T 350,580" fill="none" stroke="#334155" stroke-width="22" stroke-linecap="round" opacity="0.45"/>
  <path d="M 95,120 Q 240,180 310,275 T 390,460" fill="none" stroke="#334155" stroke-width="14" stroke-linecap="round" opacity="0.38"/>
  <!-- Cu Lao Cham -->
  <ellipse cx="696" cy="222" rx="16" ry="9" transform="rotate(-22 696 222)" fill="#1e293b" stroke="#94a3b8" stroke-width="1.3"/>
  <text x="718" y="225" font-size="11.5" fill="#93c5fd" font-family="IBM Plex Sans, sans-serif">Cù Lao Chàm</text>
  <text x="735" y="138" font-size="15" font-style="italic" fill="#60a5fa" opacity="0.8" font-family="IBM Plex Serif, serif">BIỂN ĐÔNG (Hướng Hoàng Sa – Đà Nẵng)</text>

  <!-- Rivers: Han, Vu Gia, Thu Bon, Truong Giang, Tam Ky -->
  <path d="M 140,215 Q 290,220 420,210 Q 515,205 636,232" fill="none" stroke="#38bdf8" stroke-width="2.6" opacity="0.8"/>
  <path d="M 220,290 Q 370,275 495,235 Q 575,232 636,232" fill="none" stroke="#38bdf8" stroke-width="2.8" opacity="0.85"/>
  <path d="M 568,125 L 575,185 L 598,215" fill="none" stroke="#38bdf8" stroke-width="2" opacity="0.75"/>
  <path d="M 636,232 L 705,365 L 772,468" fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5,3" opacity="0.75"/>
  <text x="335" y="203" font-size="11" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Sông Vu Gia</text>
  <text x="415" y="268" font-size="11" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Sông Thu Bồn</text>

  <!-- Highway 1A & Strategic Corridor 14B / 14E -->
  <path d="M 532,68 L 568,122 L 586,195 L 642,295 L 706,395 L 778,498" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="6,4" opacity="0.8"/>
  <path d="M 568,122 L 415,208 L 255,310 L 165,375" fill="none" stroke="#f59e0b" stroke-width="1.8" stroke-dasharray="3,3" opacity="0.75"/>

  <!-- Guerrilla Base Zones -->
  <ellipse cx="556" cy="212" rx="44" ry="18" fill="#f43f5e" fill-opacity="0.16" stroke="#f43f5e" stroke-dasharray="4,3"/>
  <ellipse cx="432" cy="272" rx="46" ry="20" fill="#f43f5e" fill-opacity="0.14" stroke="#f43f5e" stroke-dasharray="4,3"/>
  <ellipse cx="712" cy="396" rx="34" ry="15" fill="#10b981" fill-opacity="0.18" stroke="#10b981" stroke-dasharray="4,3"/>

  {pin(532, 82, "Đèo Hải Vân", "Cửa ngõ Bắc Đà Nẵng", "#fbbf24", "end")}
  {pin(572, 118, "Nội đô Đà Nẵng & Thanh Khê", "Mẹ Nhu & 7 Dũng sĩ (26/12/1968)", "#f43f5e", "start")}
  {pin(604, 146, "Căn cứ lõm K20 – Ngũ Hành Sơn", "Đinh Châu, Lê Độ, Trần Văn Hai", "#f43f5e", "start")}
  {pin(564, 196, "Điện Bàn – Gò Nổi – Điện Ngọc", "Mẹ Thứ · 7 Dũng sĩ Điện Ngọc (1962)", "#f43f5e", "start")}
  {pin(634, 232, "Hội An – Cẩm Thanh", "Huỳnh Thị Lựu, Lê Văn Đa, Tống Văn Sương", "#f59e0b", "start")}
  {pin(395, 208, "Thượng Đức – Đại Lộc", "Sư đoàn 304 & 324 đập tan 'Cánh cửa thép' (1974)", "#f43f5e", "end")}
  {pin(508, 252, "Duy Xuyên – Thu Bồn", "Mẹ Văn Thị Thừa, Chu Cẩm Phong, Dương Thị Xuân Quý", "#10b981", "start")}
  {pin(358, 286, "Nông Sơn – Trung Phước", "Sư đoàn 2 giải phóng 18/07/1974", "#f59e0b", "end")}
  {pin(468, 322, "Hiệp Đức – Cấm Dơi – Quế Sơn", "Sư đoàn 711 giải phóng 19/08/1972", "#f43f5e", "start")}
  {pin(172, 368, "Khâm Đức – Ngok Tavak (Phước Sơn)", "Chiến thắng 10–12/05/1968", "#f43f5e", "start")}
  {pin(545, 412, "Tiên Phước – Phước Lâm", "Mở màn Xuân 1975 Khu 5 (10/03/1975)", "#f43f5e", "end")}
  {pin(712, 396, "Địa đạo Kỳ Anh – Tam Kỳ", "32 km địa đạo đất cát · Tượng đài Mẹ VNAH", "#10b981", "start")}
  {pin(345, 495, "Trà My – Sông Đăk Ta", "Nơi Nhà thơ Nguyễn Mỹ hy sinh (16/05/1971)", "#fbbf24", "start")}
  {pin(778, 492, "Núi Thành – Chu Lai", "Trận đầu thắng Mỹ đêm 25/05/1965", "#f43f5e", "end")}
"""
    p1 = "assets/maps/01-tong-do-chien-truong-quang-nam-da-nang.svg"
    (ROOT_DIR / p1).write_text(
        svg_frame(
            "Tổng đồ Chiến trường Quảng Nam – Đà Nẵng (1954–1975)",
            "Đặc khu Quảng Đà & Tỉnh Quảng Nam — 'Trung dũng kiên cường, đi đầu diệt Mỹ'",
            "BẢN ĐỒ CHUYÊN ĐỀ SỐ 01 · KHU 5 / QUẢNG ĐÀ",
            "TỶ LỆ KHÁI QUÁT 1:500.000",
            body_01,
            [
                ("#f43f5e", "Chiến dịch & Trận đánh quyết chiến tiêu biểu"),
                ("#10b981", "Vùng căn cứ địa đạo, hành lang & Tượng đài Liệt sĩ"),
                ("#f59e0b", "Quốc lộ 1A & Trục cơ động Đông – Tây (14B, 14E)"),
                ("#38bdf8", "Hệ thống sông Hàn, Vu Gia, Thu Bồn, Trường Giang"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p1)

    # Plate 02: Sơ đồ Trận Núi Thành (Đêm 25 rạng 26/05/1965)
    body_02 = f"""
  <path d="M 0,0 L 620,0 L 675,140 L 735,310 L 795,470 L 820,600 L 0,600 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <text x="775" y="185" font-size="14" font-style="italic" fill="#60a5fa" font-family="IBM Plex Serif, serif">Vịnh Dung Quất – Kỳ Hà</text>
  <!-- Chu Lai USMC Airfield -->
  <rect x="575" y="210" width="96" height="22" transform="rotate(24 575 210)" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
  <text x="580" y="198" font-size="12.5" font-weight="700" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Căn cứ Thủy quân Lục chiến Mỹ Chu Lai</text>
  <text x="580" y="213" font-size="11" fill="#94a3b8" font-family="IBM Plex Sans, sans-serif">(Lữ đoàn Viễn chinh TQLC số 9 Mỹ đổ bộ 07/05/1965)</text>

  <!-- Hill 50 Nui Thanh -->
  <ellipse cx="445" cy="335" rx="105" ry="62" fill="#334155" fill-opacity="0.45" stroke="#94a3b8" stroke-dasharray="5,4"/>
  <ellipse cx="445" cy="335" rx="62" ry="34" fill="#f43f5e" fill-opacity="0.22" stroke="#f43f5e" stroke-width="1.8"/>
  <text x="445" y="330" text-anchor="middle" font-size="15" font-weight="700" fill="#fef08a" font-family="IBM Plex Serif, serif">ĐỒI NÚI THÀNH (CAO ĐIỂM 50)</text>
  <text x="445" y="348" text-anchor="middle" font-size="11.5" fill="#fecdd3" font-family="IBM Plex Sans, sans-serif">Đại đội 2, Tiểu đoàn 2, Trung đoàn 4 TQLC Mỹ chốt giữ</text>

  <!-- Attack arrows of Company 2, Battalion 70 Quang Nam -->
  <path d="M 195,255 Q 300,275 378,318" fill="none" stroke="#f43f5e" stroke-width="3.2" marker-end="url(#arrowRed)"/>
  <path d="M 185,395 Q 295,388 380,352" fill="none" stroke="#f43f5e" stroke-width="3.2" marker-end="url(#arrowRed)"/>
  <path d="M 275,475 Q 365,435 425,374" fill="none" stroke="#f59e0b" stroke-width="2.6" stroke-dasharray="6,3" marker-end="url(#arrowGold)"/>

  {pin(188, 252, "Mũi Chủ công 1 (Đại đội 2, Tiểu đoàn 70)", "Tiềm nhập qua 3 lớp rào kẽm gai lúc 23h30", "#f43f5e", "start")}
  {pin(178, 398, "Mũi Thọc sâu 2 (Đặc công V16 & C2/D70)", "Đánh thủ pháo, bộc phá cận chiến 30 phút", "#f43f5e", "start")}
  {pin(272, 480, "Tổ Chặn viện & Du kích Kỳ Liên – Kỳ Anh", "Cắm cờ 'Quyết chiến quyết thắng giặc Mỹ xâm lược'", "#f59e0b", "start")}
  {pin(492, 136, "Vành đai diệt Mỹ Chu Lai", "Mở đầu cao trào 'Tìm Mỹ mà đánh, lùng Mỹ mà diệt'", "#10b981", "end")}
"""
    p2 = "assets/maps/02-so-do-tran-nui-thanh-1965.svg"
    (ROOT_DIR / p2).write_text(
        svg_frame(
            "Sơ đồ Trận Núi Thành (Đêm 25 rạng 26/05/1965)",
            "Đại đội 2 Tiểu đoàn 70 Tỉnh đội Quảng Nam tiêu diệt gọn Đại đội Thủy quân lục chiến Mỹ đầu tiên",
            "BẢN ĐỒ CHIẾN THUẬT SỐ 02 · NÚI THÀNH – CHU LAI",
            "ĐÊM 25 – 26/05/1965",
            body_02,
            [
                ("#f43f5e", "Mũi tiềm nhập tiến công của Đại đội 2 (Tiểu đoàn 70)"),
                ("#f59e0b", "Mũi phối hợp Đặc công & Du kích địa phương"),
                ("#38bdf8", "Căn cứ Sân bay Chu Lai của Thủy quân Lục chiến Mỹ"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p2)

    # Plate 03: Vùng lửa Gò Nổi – Điện Ngọc – K20 Ngũ Hành Sơn – Thanh Khê Đà Nẵng
    body_03 = f"""
  <path d="M 0,0 L 650,0 L 615,85 L 675,112 L 705,88 L 732,125 L 700,175 L 742,360 L 785,560 L 795,600 L 0,600 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <!-- Han, Cam Le, Vinh Dien, Thu Bon rivers forming Go Noi delta -->
  <path d="M 650,118 L 635,245 L 595,335 L 748,465" fill="none" stroke="#38bdf8" stroke-width="4" opacity="0.82"/>
  <path d="M 220,315 Q 410,315 595,335" fill="none" stroke="#38bdf8" stroke-width="3.2" opacity="0.8"/>
  <path d="M 190,465 Q 415,455 565,452 L 748,465" fill="none" stroke="#38bdf8" stroke-width="4.2" opacity="0.85"/>
  <path d="M 385,458 Q 455,392 595,335" fill="none" stroke="#38bdf8" stroke-width="2.5" opacity="0.75"/>

  <!-- Go Noi Island Highlight -->
  <polygon points="385,458 465,392 585,355 565,452" fill="#f43f5e" fill-opacity="0.22" stroke="#f43f5e" stroke-width="1.8" stroke-dasharray="5,3"/>
  <text x="488" y="425" text-anchor="middle" font-size="13.5" font-weight="700" fill="#fef08a" font-family="IBM Plex Serif, serif">VÙNG LỬA GÒ NỔI – ĐIỆN BÀN</text>

  <!-- K20 Secret Base Zone -->
  <ellipse cx="688" cy="242" rx="38" ry="22" fill="#10b981" fill-opacity="0.24" stroke="#10b981" stroke-width="1.8"/>

  <!-- R20 Tet Mau Than Attack Arrow -->
  <path d="M 555,285 Q 590,235 620,175" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>

  {pin(545, 132, "Thanh Khê – Nội đô Đà Nẵng", "Mẹ Nhu (Lê Thị Dãnh) & 7 Dũng sĩ Thanh Khê (26/12/1968)", "#f43f5e", "end")}
  {pin(562, 198, "Sân bay Quân sự Đà Nẵng", "Mục tiêu tập kích pháo cối & đặc công Quảng Đà", "#38bdf8", "end")}
  {pin(688, 242, "Căn cứ lõm K20 – Ngũ Hành Sơn", "Bắc Mỹ An – Hòa Hải · Trần Văn Hai, Lê Độ", "#10b981", "start")}
  {pin(572, 275, "Trung Lương – Cồn Dầu (Hòa Xuân)", "Tham mưu trưởng Đinh Châu & Mai Đăng Chơn hy sinh 31/01/1968", "#f43f5e", "end")}
  {pin(435, 295, "Giáng Đông – Hòa Châu (Hòa Vang)", "Tham mưu trưởng Hà Văn Trí hy sinh 25/08/1968 · Mẹ Phạm Thị Thìn", "#f59e0b", "end")}
  {pin(542, 342, "Thôn Thanh Quýt – Điện Thắng (Điện Bàn)", "Quê hương Mẹ VNAH Nguyễn Thị Thứ, Nguyễn Văn Trỗi, Lê Tự Nhất Thống", "#fbbf24", "end")}
  {pin(696, 345, "Giếng Nhà Nhì – Điện Ngọc (26/04/1962)", "7 Dũng sĩ Điện Ngọc (Võ Như Hưng, Đặng Công Thật, Trần Thọ...)", "#f43f5e", "start")}
  {pin(725, 458, "Hội An – Cẩm Thanh – Cửa Đại", "Anh hùng Huỳnh Thị Lựu, Lê Văn Đa, Tống Văn Sương", "#10b981", "start")}
"""
    p3 = "assets/maps/03-vung-lua-go-noi-dien-ngoc-k20-da-nang.svg"
    (ROOT_DIR / p3).write_text(
        svg_frame(
            "Bản đồ Vùng lửa Điện Bàn – Gò Nổi, K20 Ngũ Hành Sơn & Nội đô Đà Nẵng",
            "Không gian lịch sử kết nối các Đại gia đình Bà Mẹ VNAH, Biệt động Thành Đà Nẵng và Tiểu đoàn 1 (R20)",
            "BẢN ĐỒ CHUYÊN ĐỀ SỐ 03 · ĐÀ NẴNG – ĐIỆN BÀN – HỘI AN",
            "1960 – 1975",
            body_03,
            [
                ("#f43f5e", "Điểm quyết chiến & Nơi các Anh hùng Liệt sĩ hy sinh"),
                ("#10b981", "Căn cứ lõm cách mạng K20 & Rừng dừa Bảy Mẫu Cẩm Thanh"),
                ("#fbbf24", "Làng Đỏ Thanh Quýt – Điện Thắng (12 Liệt sĩ nhà Mẹ Thứ)"),
                ("#38bdf8", "Sông Hàn – Cẩm Lệ – Vĩnh Điện – Thu Bồn"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p3)

    # Plate 04: Sơ đồ Hệ thống Địa đạo Kỳ Anh (32 km, Tam Thăng – Tam Kỳ)
    body_04 = f"""
  <rect x="24" y="96" width="912" height="362" rx="10" fill="#141d29" stroke="#334155"/>
  <!-- Ground level line (Cross section top half + network bottom half) -->
  <path d="M 40,215 Q 260,208 490,216 T 920,212" fill="none" stroke="#10b981" stroke-width="3"/>
  <rect x="40" y="215" width="880" height="230" fill="#1e1b18" fill-opacity="0.88"/>
  <text x="54" y="198" font-size="12.5" font-weight="700" fill="#86efac" font-family="IBM Plex Sans, sans-serif">MẶT ĐẤT: ĐÌNH LÀNG THẠCH TÂN · LÙM TRE · GIẾNG NƯỚC · NỀN NHÀ DÂN XÃ KỲ ANH (TAM THĂNG, TAM KỲ)</text>

  <!-- Underground tunnel chambers -->
  <path d="M 115,215 L 115,295 L 285,295 L 315,345 L 520,345 L 555,290 L 765,290 L 825,215" fill="none" stroke="#f59e0b" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M 115,215 L 115,295 L 285,295 L 315,345 L 520,345 L 555,290 L 765,290 L 825,215" fill="none" stroke="#1e293b" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Water trap / airtight choke point & command bunker -->
  <rect x="180" y="272" width="88" height="44" rx="6" fill="#0f172a" stroke="#fbbf24" stroke-width="1.8"/>
  <text x="224" y="292" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fef08a" font-family="IBM Plex Sans, sans-serif">Hầm Chỉ huy</text>
  <text x="224" y="307" text-anchor="middle" font-size="10.5" fill="#cbd5e1" font-family="IBM Plex Sans, sans-serif">Đình Thạch Tân</text>

  <rect x="368" y="322" width="118" height="46" rx="6" fill="#0f172a" stroke="#f43f5e" stroke-width="1.8"/>
  <text x="427" y="342" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fda4af" font-family="IBM Plex Sans, sans-serif">Hầm Quân y &amp; Cứu thương</text>
  <text x="427" y="357" text-anchor="middle" font-size="10.5" fill="#cbd5e1" font-family="IBM Plex Sans, sans-serif">Sâu 1,8–2,5m dưới tầng đá ong</text>

  <rect x="615" y="268" width="118" height="44" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.8"/>
  <text x="674" y="288" text-anchor="middle" font-size="11.5" font-weight="700" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Nút Eo thắt &amp; Hầm lương</text>
  <text x="674" y="303" text-anchor="middle" font-size="10.5" fill="#cbd5e1" font-family="IBM Plex Sans, sans-serif">Chống lựu đạn &amp; khí độc</text>

  <!-- Ventilation bamboo shafts -->
  <line x1="330" y1="215" x2="330" y2="338" stroke="#86efac" stroke-width="2.2" stroke-dasharray="3,2"/>
  <line x1="590" y1="215" x2="590" y2="288" stroke="#86efac" stroke-width="2.2" stroke-dasharray="3,2"/>
  <text x="342" y="252" font-size="11" fill="#86efac" font-family="IBM Plex Sans, sans-serif">Ống thông hơi ngụy trang bụi tre</text>
  <text x="65" y="422" font-size="13" font-weight="600" fill="#f8fafc" font-family="IBM Plex Sans, sans-serif">Tổng chiều dài ~32 km ô bàn cờ nối Thạch Tân – Vĩnh Bình – Xuân Quý – Bãi Sậy Sông Đầm · Xã Tam Thăng: 1.252 Liệt sĩ &amp; 237 Bà Mẹ VNAH</text>
"""
    p4 = "assets/maps/04-he-thong-dia-dao-ky-anh-tam-ky.svg"
    (ROOT_DIR / p4).write_text(
        svg_frame(
            "Sơ đồ Cấu trúc & Mạng lưới Địa đạo Kỳ Anh (32 km — Tam Kỳ, Quảng Nam)",
            "'Lũy thép trong lòng đất cát' giữa vùng đông Quảng Nam (1965–1975) — Di tích Lịch sử Quốc gia",
            "BẢN ĐỒ ĐỊA ĐẠO SỐ 04 · KỲ ANH – TAM THĂNG – TAM KỲ",
            "DÀI ~32 KM · RỘNG 0,5–0,8M",
            body_04,
            [
                ("#f59e0b", "Trục địa đạo đào xuyên tầng cát pha sét & đá ong"),
                ("#f43f5e", "Hầm quân y, hầm bí mật (nơi Huỳnh Cựu & 11 Liệt sĩ hy sinh)"),
                ("#86efac", "Cửa hầm giếng nước, nền đình & ống thông hơi lùm tre"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p4)

    # Plate 05: Khâm Đức (1968) & Hiệp Đức – Cấm Dơi – Quế Sơn (1972)
    body_05 = f"""
  <rect x="20" y="96" width="920" height="365" rx="10" fill="url(#landGrad)" stroke="#475569"/>
  <line x1="478" y1="96" x2="478" y2="461" stroke="#475569" stroke-width="1.5" stroke-dasharray="6,4"/>
  <text x="44" y="124" font-size="14" font-weight="700" fill="#fbbf24" font-family="IBM Plex Serif, serif">A. CHIẾN DỊCH KHÂM ĐỨC – NGOK TAVAK (10–12/05/1968)</text>
  <text x="502" y="124" font-size="14" font-weight="700" fill="#fbbf24" font-family="IBM Plex Serif, serif">B. CHIẾN DỊCH HIỆP ĐỨC – CẤM DƠI – QUẾ SƠN (08/1972)</text>

  <!-- Left panel: Kham Duc -->
  <rect x="205" y="255" width="110" height="22" rx="4" fill="#1e293b" stroke="#38bdf8" stroke-width="1.8"/>
  <text x="260" y="246" text-anchor="middle" font-size="12" font-weight="700" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Cụm cứ điểm &amp; Sân bay Khâm Đức</text>
  <path d="M 105,190 Q 165,220 202,252" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>
  <path d="M 115,355 Q 175,320 215,282" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>
  <path d="M 380,365 Q 320,320 288,282" fill="none" stroke="#f59e0b" stroke-width="2.6" marker-end="url(#arrowGold)"/>
  {pin(128, 392, "Cứ điểm Ngok Tavak", "Trung đoàn 1 (F2) diệt gọn 10/05/1968", "#f43f5e", "start")}
  {pin(285, 178, "Đỉnh Núi Hoắc (Phòng không 12,7mm)", "Khống chế đường không vận Mỹ suốt 42 ngày", "#10b981", "start")}
  {pin(365, 388, "Khu chiến nghi binh Núi Ngang", "Kéo căng Sư đoàn Americal Mỹ tại Tiên Phước", "#f59e0b", "end")}

  <!-- Right panel: Cam Doi - Que Son -->
  <ellipse cx="725" cy="272" rx="58" ry="34" fill="#f43f5e" fill-opacity="0.22" stroke="#f43f5e" stroke-width="1.8"/>
  <text x="725" y="269" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fef08a" font-family="IBM Plex Serif, serif">CĂN CỨ CẤM DƠI</text>
  <text x="725" y="285" text-anchor="middle" font-size="11" fill="#fecdd3" font-family="IBM Plex Sans, sans-serif">&amp; Quận lỵ Quế Sơn</text>
  <path d="M 548,220 Q 618,242 664,262" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>
  <path d="M 565,355 Q 635,325 675,296" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>
  <path d="M 855,210 Q 805,238 778,258" fill="none" stroke="#f43f5e" stroke-width="2.6" marker-end="url(#arrowRed)"/>
  {pin(545, 212, "Pháo 130mm & ĐKB từ Hiệp Đức", "Chế áp Cấm Dơi sáng 18/08/1972", "#f59e0b", "start")}
  {pin(562, 368, "Sư đoàn 711 (E31, E38) tiến công", "Cắm cờ chiến thắng 15h00 ngày 19/08/1972", "#f43f5e", "start")}
  {pin(868, 358, "Điểm cao 381 Quế Sơn", "Chính trị viên Nguyễn Nhân Biểu hy sinh 30/08/1972", "#10b981", "end")}
"""
    p5 = "assets/maps/05-chien-dich-kham-duc-cam-doi-que-son.svg"
    (ROOT_DIR / p5).write_text(
        svg_frame(
            "Hành lang Tây & Trung du Quảng Nam: Khâm Đức (1968) – Hiệp Đức & Cấm Dơi (1972)",
            "Sư đoàn 2 & Sư đoàn 711 Quân khu 5 đập vỡ lá chắn phía Tây, mở thông hành lang chiến lược Bắc – Nam",
            "BẢN ĐỒ CHIẾN DỊCH SỐ 05 · PHƯỚC SƠN – HIỆP ĐỨC – QUẾ SƠN",
            "1968 & 1972",
            body_05,
            [
                ("#f43f5e", "Hướng tiến công chủ yếu của Sư đoàn 2 & Sư đoàn 711"),
                ("#f59e0b", "Hỏa lực pháo binh & Khu chiến nghi binh kéo giãn địch"),
                ("#10b981", "Trận địa phòng không Núi Hoắc & Điểm cao 381 Quế Sơn"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p5)

    # Plate 06: Nông Sơn – Trung Phước & Thượng Đức – Đồi 1062 (07–11/1974)
    body_06 = f"""
  <path d="M 0,90 L 960,90 L 960,600 L 0,600 Z" fill="url(#landGrad)"/>
  <!-- Vu Gia, Con & Thu Bon rivers -->
  <path d="M 85,245 Q 285,258 465,245 Q 695,232 925,222" fill="none" stroke="#38bdf8" stroke-width="4.5" opacity="0.85"/>
  <path d="M 340,115 Q 395,185 435,246" fill="none" stroke="#38bdf8" stroke-width="3" opacity="0.8"/>
  <path d="M 195,455 Q 435,418 755,395" fill="none" stroke="#38bdf8" stroke-width="3.6" opacity="0.8"/>
  <text x="615" y="224" font-size="12" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Sông Vu Gia → Ái Nghĩa (Đại Lộc) → Đà Nẵng (40 km)</text>
  <text x="355" y="152" font-size="11.5" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Sông Côn</text>

  <!-- Thuong Duc Steel Door -->
  <ellipse cx="428" cy="252" rx="64" ry="36" fill="#f43f5e" fill-opacity="0.26" stroke="#f43f5e" stroke-width="2"/>
  <text x="428" y="248" text-anchor="middle" font-size="13.5" font-weight="700" fill="#fef08a" font-family="IBM Plex Serif, serif">CHI KHU THƯỢNG ĐỨC</text>
  <text x="428" y="264" text-anchor="middle" font-size="11" fill="#fecdd3" font-family="IBM Plex Sans, sans-serif">'Cánh cửa thép' Tây Nam Đà Nẵng</text>

  <!-- Hill 1062 Airborne clash -->
  <ellipse cx="622" cy="188" rx="56" ry="28" fill="#f59e0b" fill-opacity="0.22" stroke="#f59e0b" stroke-width="1.8"/>
  <text x="622" y="185" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fef08a" font-family="IBM Plex Sans, sans-serif">CAO ĐIỂM 1062 – ĐỒI BÀN CỜ</text>
  <text x="622" y="200" text-anchor="middle" font-size="10.5" fill="#fde68a" font-family="IBM Plex Sans, sans-serif">Bẻ gãy Sư đoàn Dù phản kích (08–11/1974)</text>

  <!-- Division 304 & 324 & Division 2 arrows -->
  <path d="M 245,175 Q 318,205 365,235" fill="none" stroke="#f43f5e" stroke-width="3.2" marker-end="url(#arrowRed)"/>
  <path d="M 255,332 Q 332,302 375,276" fill="none" stroke="#f43f5e" stroke-width="3.2" marker-end="url(#arrowRed)"/>
  <path d="M 795,210 Q 725,198 682,192" fill="none" stroke="#38bdf8" stroke-width="2.6" stroke-dasharray="5,3" marker-end="url(#arrowBlue)"/>
  <path d="M 235,432 Q 315,425 382,422" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>

  {pin(242, 168, "Trung đoàn 66 – Sư đoàn 304 (Quân đoàn 2)", "Bao vây đánh lấn, làm chủ Thượng Đức 07/08/1974", "#f43f5e", "start")}
  {pin(555, 305, "Sư đoàn 324 & Trung đoàn 24 (F304)", "Chốt chặn quyết tử giữ vững Đồi 1062 · >900 Liệt sĩ hy sinh", "#f59e0b", "start")}
  {pin(398, 422, "Nông Sơn – Trung Phước (Sư đoàn 2 Khu 5)", "Xóa sổ Tiểu đoàn 78 BĐQ chiều 18/07/1974", "#10b981", "start")}
  {pin(412, 315, "Xã Đại Lãnh – Chùa Hà Tân (Đền thờ Thượng Đức)", "Anh hùng Liệt sĩ Trương Đình Nam hy sinh 10/03/1974", "#fbbf24", "start")}
"""
    p6 = "assets/maps/06-chien-dich-nong-son-thuong-duc-1974.svg"
    (ROOT_DIR / p6).write_text(
        svg_frame(
            "Chiến dịch Nông Sơn – Trung Phước & Thượng Đức – Đồi 1062 (Hè – Thu 1974)",
            "Sư đoàn 2, Sư đoàn 304 & Sư đoàn 324 đập tan 'Cánh cửa thép' bảo vệ Đà Nẵng và đánh bại chủ lực Sư đoàn Dù",
            "BẢN ĐỒ CHIẾN DỊCH SỐ 06 · ĐẠI LỘC – NÔNG SƠN (07–11/1974)",
            "TRỤC SÔNG VU GIA – THU BỒN",
            body_06,
            [
                ("#f43f5e", "Mũi tiến công của Sư đoàn 304 (E66) & Sư đoàn 2"),
                ("#f59e0b", "Trận địa giữ chốt Cao điểm 1062 (F304 & F324)"),
                ("#38bdf8", "Hướng phản kích tái chiếm bị bẻ gãy của Sư đoàn Dù VNCH"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p6)

    # Plate 07: Tiên Phước – Tam Kỳ & 5 Cánh quân giải phóng Đà Nẵng (10–29/03/1975)
    body_07 = f"""
  <path d="M 0,0 L 495,0 L 535,62 L 568,125 L 622,112 L 642,145 L 605,172 L 655,310 L 732,465 L 785,600 L 0,600 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <ellipse cx="590" cy="168" rx="48" ry="30" fill="#f43f5e" fill-opacity="0.25" stroke="#f43f5e" stroke-width="2"/>
  <text x="648" y="162" font-size="14" font-weight="700" fill="#fef08a" font-family="IBM Plex Serif, serif">GIẢI PHÓNG ĐÀ NẴNG</text>
  <text x="648" y="178" font-size="11.5" fill="#fecdd3" font-family="IBM Plex Sans, sans-serif">15h00 ngày 29/03/1975 (32 giờ thần tốc)</text>

  <!-- 5 Converging Columns into Da Nang + Tien Phuoc -> Tam Ky -->
  <path d="M 488,52 Q 528,96 565,142" fill="none" stroke="#f43f5e" stroke-width="3.4" marker-end="url(#arrowRed)"/>
  <path d="M 335,148 Q 445,155 542,166" fill="none" stroke="#f43f5e" stroke-width="3.4" marker-end="url(#arrowRed)"/>
  <path d="M 355,245 Q 465,218 552,185" fill="none" stroke="#f43f5e" stroke-width="3.4" marker-end="url(#arrowRed)"/>
  <path d="M 652,335 Q 622,258 595,202" fill="none" stroke="#f43f5e" stroke-width="3.4" marker-end="url(#arrowRed)"/>
  <path d="M 485,438 Q 595,432 688,418" fill="none" stroke="#f59e0b" stroke-width="3" marker-end="url(#arrowGold)"/>
  <path d="M 696,405 Q 672,368 656,342" fill="none" stroke="#f59e0b" stroke-width="2.8" stroke-dasharray="6,3" marker-end="url(#arrowGold)"/>

  {pin(482, 52, "Cánh Bắc (Sư đoàn 325 – Quân đoàn 2)", "Vượt Đèo Hải Vân đánh chiếm Liên Chiểu – Sơn Trà", "#f43f5e", "end")}
  {pin(332, 145, "Cánh Tây Bắc (Trung đoàn 9 – F304)", "Đột kích Sở chỉ huy Quân đoàn 1 VNCH & Sân bay Đà Nẵng", "#f43f5e", "end")}
  {pin(352, 248, "Cánh Tây Nam (F304 chủ lực từ Thượng Đức)", "Tiến dọc Ái Nghĩa – Hòa Cầm – Ngã ba Huế", "#f43f5e", "end")}
  {pin(662, 332, "Cánh Nam – Đông Nam (Sư đoàn 2 Khu 5 & R20)", "Giải phóng Vĩnh Điện – Non Nước – Bán đảo Sơn Trà", "#f43f5e", "start")}
  {pin(482, 442, "Tiên Phước – Phước Lâm – Suối Đá", "Sư đoàn 2 nổ súng mở màn 04h30 ngày 10/03/1975", "#f59e0b", "end")}
  {pin(705, 416, "Giải phóng Thị xã Tam Kỳ (24/03/1975)", "Đập vỡ tuyến phòng thủ Nam Quảng Nam, thần tốc ra Đà Nẵng", "#10b981", "start")}
"""
    p7 = "assets/maps/07-tien-phuoc-tam-ky-giai-phong-da-nang-1975.svg"
    (ROOT_DIR / p7).write_text(
        svg_frame(
            "Chiến dịch Tiên Phước – Tam Kỳ & Hợp điểm Giải phóng Đà Nẵng (10–29/03/1975)",
            "Quân đoàn 2 & Quân khu 5 hợp vây 4 hướng làm tan rã 10 vạn quân địch, giải phóng Đà Nẵng trong 32 giờ",
            "BẢN ĐỒ ĐẠI THẮNG MÙA XUÂN SỐ 07 · QUẢNG NAM – ĐÀ NẴNG 1975",
            "10/03 – 29/03/1975",
            body_07,
            [
                ("#f43f5e", "Bốn cánh quân hợp điểm giải phóng Đà Nẵng (28–29/03/1975)"),
                ("#f59e0b", "Đòn mở màn Tiên Phước – Tam Kỳ (10–24/03/1975)"),
                ("#10b981", "Bàn đạp tiến công thần tốc dọc Quốc lộ 1A"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p7)

    # Plate 08: Tổng đồ Chiến dịch Việt Nam & Chủ quyền Biển Đông (1954–1975)
    body_08 = f"""
  <!-- Stylized S-curve mainland of Vietnam + Hoang Sa & Truong Sa -->
  <path d="M 250,95 L 345,98 L 385,132 L 355,168 L 335,205 L 385,265 L 448,325 L 468,385 L 445,452 L 382,495 L 322,545 L 295,522 L 345,468 L 395,418 L 392,345 L 345,275 L 298,215 L 245,152 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <!-- DMZ 17th Parallel -->
  <line x1="348" y1="268" x2="412" y2="268" stroke="#fbbf24" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="420" y="271" font-size="11" fill="#fde68a" font-family="IBM Plex Mono, monospace">Vĩ tuyến 17 (Bến Hải)</text>
  <!-- Truong Son Trail -->
  <path d="M 332,212 Q 348,268 382,315 Q 405,368 388,438" fill="none" stroke="#f59e0b" stroke-width="3" stroke-dasharray="6,3"/>
  <!-- Sea Trail -->
  <path d="M 372,152 Q 495,245 502,375 Q 475,468 355,528" fill="none" stroke="#38bdf8" stroke-width="2.2" stroke-dasharray="5,4"/>

  <!-- Sovereign Archipelagos -->
  <rect x="548" y="272" width="175" height="54" rx="6" fill="#0f172a" fill-opacity="0.7" stroke="#fbbf24" stroke-dasharray="4,3"/>
  <circle cx="578" cy="296" r="4" fill="#fbbf24"/><circle cx="602" cy="304" r="3.5" fill="#fbbf24"/><circle cx="624" cy="292" r="3.5" fill="#fbbf24"/>
  <text x="642" y="294" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fef08a" font-family="IBM Plex Sans, sans-serif">QUẦN ĐẢO HOÀNG SA</text>
  <text x="642" y="311" text-anchor="middle" font-size="10.5" fill="#cbd5e1" font-family="IBM Plex Sans, sans-serif">(TP. Đà Nẵng · Việt Nam)</text>

  <rect x="555" y="402" width="188" height="56" rx="6" fill="#0f172a" fill-opacity="0.7" stroke="#fbbf24" stroke-dasharray="4,3"/>
  <circle cx="582" cy="428" r="4" fill="#fbbf24"/><circle cx="608" cy="422" r="3.5" fill="#fbbf24"/><circle cx="632" cy="434" r="3.5" fill="#fbbf24"/>
  <text x="656" y="424" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fef08a" font-family="IBM Plex Sans, sans-serif">QUẦN ĐẢO TRƯỜNG SA</text>
  <text x="656" y="441" text-anchor="middle" font-size="10.5" fill="#cbd5e1" font-family="IBM Plex Sans, sans-serif">(Tỉnh Khánh Hòa · Việt Nam)</text>

  {pin(332, 134, "Hà Nội – Hải Phòng", "Điện Biên Phủ trên không (12/1972)", "#f43f5e", "end")}
  {pin(346, 226, "Ngã ba Đồng Lộc & Hang Tám Cô", "Huyết mạch Trường Sơn (1968, 1972)", "#f59e0b", "end")}
  {pin(378, 266, "Khe Sanh – Thành cổ Quảng Trị", "Mùa hè đỏ lửa 1972 & NTLS Trường Sơn", "#f43f5e", "end")}
  {pin(418, 305, "Tâm điểm Quảng Nam – Đà Nẵng", "Núi Thành · K20 · Thượng Đức · Giải phóng Đà Nẵng", "#10b981", "start")}
  {pin(405, 368, "Đắk Tô – Ia Đrăng – Buôn Ma Thuột", "Mặt trận Tây Nguyên B3 (1965–1975)", "#f43f5e", "end")}
  {pin(382, 468, "Củ Chi – Xuân Lộc – Sài Gòn", "Chiến dịch Hồ Chí Minh toàn thắng 30/04/1975", "#f43f5e", "end")}
  {pin(365, 535, "Ấp Bắc – Côn Đảo (Hàng Dương)", "Đồng bằng Nam Bộ & Đảo thiêng", "#fbbf24", "end")}
"""
    p8 = "assets/maps/08-tong-do-chien-dich-viet-nam-1954-1975.svg"
    (ROOT_DIR / p8).write_text(
        svg_frame(
            "Tổng đồ Chiến trường Việt Nam, Đường Trường Sơn & Biển Đông (1954–1975)",
            "Hệ thống Chiến dịch lịch sử, Nghĩa trang Liệt sĩ Quốc gia, Đường 559 & Đoàn Tàu Không Số",
            "BẢN ĐỒ TỔNG QUAN SỐ 08 · TOÀN LÃNH THỔ & BIỂN ĐẢO VIỆT NAM",
            "1954 – 30/04/1975",
            body_08,
            [
                ("#f43f5e", "Các chiến dịch & mặt trận quyết chiến chiến lược"),
                ("#10b981", "Tâm điểm chuyên đề Quảng Nam – Đà Nẵng (Quảng Đà)"),
                ("#f59e0b", "Đường Trường Sơn (Đoàn 559) & Chủ quyền Hoàng Sa – Trường Sa"),
                ("#38bdf8", "Đường Hồ Chí Minh trên biển (Đoàn 125 Tàu Không Số)"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p8)

    # Plate 09: Tọa độ lửa Truông Bồn – Ngã ba Đồng Lộc – Tuyến lửa Khu 4 (1965–1972)
    body_09 = f"""
  <path d="M 0,0 L 580,0 L 635,140 L 690,305 L 748,470 L 795,600 L 0,600 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <path d="M 55,95 Q 165,195 245,325 T 395,575" fill="none" stroke="#334155" stroke-width="26" stroke-linecap="round" opacity="0.45"/>
  <text x="725" y="168" font-size="14" font-style="italic" fill="#60a5fa" font-family="IBM Plex Serif, serif">Vịnh Bắc Bộ (Tuyến lửa Khu 4)</text>
  <!-- Song Lam & Song La & Song Gianh -->
  <path d="M 120,165 Q 345,195 628,215" fill="none" stroke="#38bdf8" stroke-width="3.2" opacity="0.82"/>
  <path d="M 225,295 Q 415,255 545,212" fill="none" stroke="#38bdf8" stroke-width="2.4" opacity="0.78"/>
  <path d="M 245,485 Q 485,472 742,475" fill="none" stroke="#38bdf8" stroke-width="3.0" opacity="0.82"/>
  <!-- Route 15A Truong Son & QL1A -->
  <path d="M 265,95 L 335,172 L 408,308 L 448,445 L 415,565" fill="none" stroke="#f59e0b" stroke-width="3.2" stroke-dasharray="7,4"/>
  <path d="M 548,95 L 615,215 L 668,355 L 732,485 L 768,575" fill="none" stroke="#fbbf24" stroke-width="2" stroke-dasharray="4,4" opacity="0.75"/>
  <!-- Fire Coordinates -->
  <circle cx="335" cy="172" r="24" fill="#f43f5e" fill-opacity="0.22" stroke="#f43f5e" stroke-dasharray="4,3"/>
  <circle cx="408" cy="308" r="24" fill="#f43f5e" fill-opacity="0.22" stroke="#f43f5e" stroke-dasharray="4,3"/>
  {pin(335, 172, "Tọa độ lửa Truông Bồn (Đô Lương, Nghệ An)", "13 chiến sĩ TNXP Đại đội 317 hy sinh rạng sáng 31/10/1968", "#f43f5e", "start")}
  {pin(615, 215, "TP. Vinh – Phà Bến Thủy (Sông Lam)", "Cửa ngõ chi viện tiền tuyến lớn miền Nam", "#38bdf8", "start")}
  {pin(408, 308, "Ngã ba Đồng Lộc (Can Lộc, Hà Tĩnh)", "10 cô gái TNXP Tiểu đội 4 C552 hy sinh 24/07/1968", "#f43f5e", "start")}
  {pin(702, 412, "Đèo Ngang – Hoành Sơn", "Yết hầu giao thông Bắc – Nam trên Quốc lộ 1A", "#fbbf24", "start")}
  {pin(732, 478, "Bến phà Sông Gianh – Xuân Sơn", "Trọng điểm phá bom từ trường & thủy lôi", "#10b981", "start")}
  {pin(415, 548, "Đường 20 Quyết Thắng – Hang Tám Cô", "8 TNXP & 5 pháo thủ hy sinh ngày 14/11/1972", "#f59e0b", "start")}
"""
    p9 = "assets/maps/09-toa-do-lua-truong-bon-dong-loc-khu-4.svg"
    (ROOT_DIR / p9).write_text(
        svg_frame(
            "Bản đồ Tuyến lửa Quân khu 4: Truông Bồn – Đồng Lộc – Đường 20 (1965–1972)",
            "Hành lang huyết mạch Quốc lộ 15A & Quốc lộ 1A qua Nghệ An – Hà Tĩnh – Quảng Bình",
            "BẢN ĐỒ CHIẾN DỊCH SỐ 09 · TUYẾN LỬA KHU 4 & TRƯỜNG SƠN BẮC",
            "1965 – 1972",
            body_09,
            [
                ("#f43f5e", "Tọa độ lửa trọng điểm (Truông Bồn, Ngã ba Đồng Lộc)"),
                ("#f59e0b", "Đường 15A Trường Sơn & Đường 20 Quyết Thắng"),
                ("#10b981", "Cụm bến phà vượt sông & trận địa công binh phá bom"),
                ("#38bdf8", "Sông Lam, Sông La, Sông Gianh & Vịnh Bắc Bộ"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p9)

    # Plate 10: Chiến thắng Hàm Rồng – Nam Ngạn – Đê Sông Mã (Thanh Hóa, 1965–1972)
    body_10 = f"""
  <rect x="0" y="0" width="960" height="600" rx="10" fill="url(#landGrad)"/>
  <rect x="0" y="0" width="960" height="600" rx="10" fill="url(#gridPat)"/>
  <!-- Song Ma meandering curve -->
  <path d="M 45,355 Q 245,335 425,285 Q 585,242 755,295 Q 865,330 945,345" fill="none" stroke="#38bdf8" stroke-width="26" stroke-linecap="round" opacity="0.32"/>
  <path d="M 45,355 Q 245,335 425,285 Q 585,242 755,295 Q 865,330 945,345" fill="none" stroke="#38bdf8" stroke-width="5" opacity="0.88"/>
  <text x="165" y="322" font-size="13" font-style="italic" fill="#7dd3fc" font-family="IBM Plex Serif, serif">Dòng Sông Mã anh hùng</text>
  <!-- Rail & Highway 1A crossing Ham Rong Bridge -->
  <path d="M 485,85 L 472,268 L 458,485" fill="none" stroke="#fbbf24" stroke-width="4" stroke-dasharray="8,4"/>
  <rect x="454" y="252" width="36" height="34" rx="4" fill="#f43f5e" fill-opacity="0.32" stroke="#fef08a" stroke-width="2"/>
  <!-- Hills Ngoc & Rong & C4 -->
  <ellipse cx="412" cy="312" rx="48" ry="24" fill="#334155" stroke="#94a3b8" stroke-dasharray="4,3"/>
  <ellipse cx="525" cy="228" rx="46" ry="22" fill="#334155" stroke="#94a3b8" stroke-dasharray="4,3"/>
  {pin(472, 268, "Cầu Hàm Rồng (Thanh Hóa)", "Bắn rơi 47 máy bay Mỹ trong 2 ngày 03–04/04/1965 (Tổng cộng 117 chiếc)", "#f43f5e", "start")}
  {pin(405, 315, "Đồi C4 – Núi Ngọc (Bờ Nam)", "Trận địa pháo cao xạ bảo vệ cầu suốt 7 năm", "#f59e0b", "end")}
  {pin(528, 218, "Núi Rồng – Tả ngạn Sông Mã", "Lưới lửa phòng không ba thứ quân", "#fbbf24", "start")}
  {pin(585, 312, "Làng Nam Ngạn – Yên Vực", "Dân quân tải đạn & Phân đội Hải quân sông Mã", "#10b981", "start")}
  {pin(695, 345, "Công trường Đê Sông Mã (14/06/1972)", "64 giáo viên, học sinh & dân công hy sinh dưới bom B-52/phản lực Mỹ", "#f43f5e", "start")}
"""
    p10 = "assets/maps/10-chien-thang-ham-rong-thanh-hoa-1965-1972.svg"
    (ROOT_DIR / p10).write_text(
        svg_frame(
            "Sơ đồ Trận địa Phòng không Cầu Hàm Rồng – Nam Ngạn – Đê Sông Mã (1965–1972)",
            "Biểu tượng ý chí 'Quyết thắng' bảo vệ mạch máu giao thông Bắc – Nam tại Thanh Hóa",
            "BẢN ĐỒ CHIẾN THUẬT SỐ 10 · HÀM RỒNG – SÔNG MÃ (THANH HÓA)",
            "03/04/1965 – 1972",
            body_10,
            [
                ("#f43f5e", "Trọng điểm Cầu Hàm Rồng & Đê Sông Mã (14/06/1972)"),
                ("#f59e0b", "Cụm cao điểm phòng không Đồi C4, Núi Ngọc, Núi Rồng"),
                ("#10b981", "Trận địa dân quân Nam Ngạn & Hải quân tuần tiễu"),
                ("#38bdf8", "Sông Mã & Tuyến đường sắt – Quốc lộ 1A xuyên Việt"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p10)

    # Plate 11: Mặt trận Thành cổ Quảng Trị (81 ngày đêm 1972) & Chiến dịch Cửa Việt (01/1973)
    body_11 = f"""
  <path d="M 0,0 L 685,0 L 748,225 L 812,455 L 845,600 L 0,600 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <text x="775" y="148" font-size="14" font-style="italic" fill="#60a5fa" font-family="IBM Plex Serif, serif">Biển Đông (Cửa Việt)</text>
  <!-- Thach Han & Hieu River -->
  <path d="M 145,465 Q 325,415 445,355 Q 555,285 742,218" fill="none" stroke="#38bdf8" stroke-width="7" opacity="0.45"/>
  <path d="M 145,465 Q 325,415 445,355 Q 555,285 742,218" fill="none" stroke="#38bdf8" stroke-width="2.8" opacity="0.9"/>
  <path d="M 135,195 Q 365,205 568,238 L 742,218" fill="none" stroke="#38bdf8" stroke-width="2.6" opacity="0.82"/>
  <!-- Quang Tri Citadel Square -->
  <rect x="448" y="342" width="38" height="38" rx="4" fill="#f43f5e" fill-opacity="0.3" stroke="#fef08a" stroke-width="2.2"/>
  <!-- Counterattack arrows at Cua Viet Jan 1973 -->
  <path d="M 625,165 Q 685,185 726,208" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>
  <path d="M 638,285 Q 695,262 732,232" fill="none" stroke="#f59e0b" stroke-width="2.8" marker-end="url(#arrowGold)"/>
  {pin(467, 361, "Thành cổ Quảng Trị (81 Ngày Đêm)", "28/06 – 16/09/1972 · K3 Tam Đảo, Trung đoàn 48, Sư đoàn 325", "#f43f5e", "start")}
  {pin(412, 342, "Bến vượt sông Thạch Hãn (Nhan Biều)", "Hàng nghìn chiến sĩ hy sinh giữa dòng sông lửa (Lê Văn Huỳnh, C249)", "#fbbf24", "end")}
  {pin(365, 205, "Đông Hà – Ngã tư Sòng (Đường 9)", "Tuyến bàn đạp chiến dịch Trị – Thiên 1972", "#10b981", "end")}
  {pin(738, 218, "Quân cảng Cửa Việt (25–31/01/1973)", "Đập tan cuộc hành quân Tango City trước giờ Hiệp định Paris", "#f43f5e", "end")}
  {pin(325, 445, "Căn cứ Ái Tử – Triệu Phong", "Quê hương gia đình Mẹ VNAH Trần Thị Mít & Anh hùng Trần Thị Tâm", "#10b981", "start")}
"""
    p11 = "assets/maps/11-thanh-co-quang-tri-cua-viet-1972-1973.svg"
    (ROOT_DIR / p11).write_text(
        svg_frame(
            "Bản đồ Mặt trận Thành cổ Quảng Trị (1972) & Chiến thắng Cửa Việt (01/1973)",
            "Dòng sông Thạch Hãn, Thành cổ 81 ngày đêm và trận quyết chiến giữ cảng Cửa Việt",
            "BẢN ĐỒ CHIẾN DỊCH SỐ 11 · MẶT TRẬN B5 – TRỊ THIÊN – QUẢNG TRỊ",
            "06/1972 – 01/1973",
            body_11,
            [
                ("#f43f5e", "Thành cổ Quảng Trị & Trận phản đột kích Cửa Việt"),
                ("#fbbf24", "Bến vượt sông Thạch Hãn dưới pháo bầy & B-52"),
                ("#10b981", "Cụm cứ điểm Đông Hà – Ái Tử – Triệu Phong"),
                ("#38bdf8", "Sông Thạch Hãn, Sông Hiếu & Cửa biển Cửa Việt"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p11)

    # Plate 12: Chiến thắng Ba Gia – Vạn Tường (Quảng Ngãi) & Đèo Nhông – Dương Liễu (Bình Định, 1965)
    body_12 = f"""
  <path d="M 0,0 L 595,0 L 645,145 L 685,315 L 725,485 L 745,600 L 0,600 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <ellipse cx="745" cy="112" rx="18" ry="8" fill="#1e293b" stroke="#94a3b8" stroke-width="1.3"/>
  <text x="770" y="116" font-size="11.5" fill="#93c5fd" font-family="IBM Plex Sans, sans-serif">Đảo Lý Sơn</text>
  <!-- Tra Khuc & Ve rivers -->
  <path d="M 165,205 Q 395,202 652,212" fill="none" stroke="#38bdf8" stroke-width="3" opacity="0.85"/>
  <path d="M 215,285 Q 435,282 672,292" fill="none" stroke="#38bdf8" stroke-width="2.2" opacity="0.78"/>
  <!-- QL1A -->
  <path d="M 575,45 L 628,165 L 655,285 L 692,435 L 718,565" fill="none" stroke="#fbbf24" stroke-width="2.2" stroke-dasharray="6,4"/>
  <!-- Attack arrows -->
  <path d="M 415,175 Q 485,182 542,192" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>
  <path d="M 555,135 Q 595,138 625,142" fill="none" stroke="#f43f5e" stroke-width="3" marker-end="url(#arrowRed)"/>
  <path d="M 565,455 Q 635,458 682,462" fill="none" stroke="#f59e0b" stroke-width="3" marker-end="url(#arrowGold)"/>
  {pin(632, 142, "Chiến thắng Vạn Tường (18–19/08/1965)", "Trung đoàn 1 (F2) bẻ gãy cuộc hành quân Ánh Sáng Sao của TQLC Mỹ", "#f43f5e", "start")}
  {pin(548, 195, "Chiến thắng Ba Gia – Sơn Tịnh (28–31/05/1965)", "Tiêu diệt Chiến đoàn Bộ binh VNCH đầu tiên tại Khu 5", "#f43f5e", "end")}
  {pin(315, 138, "Trà Bồng – Tây Quảng Ngãi", "Khởi nghĩa Trà Bồng (28/08/1959) & Đơn vị vũ trang 339", "#10b981", "start")}
  {pin(595, 338, "Đức Phổ – Bệnh xá Đặng Thùy Trâm", "Bác sĩ – Anh hùng Liệt sĩ Đặng Thùy Trâm hy sinh 22/06/1970", "#fbbf24", "end")}
  {pin(690, 462, "Đèo Nhông – Dương Liễu (Phù Mỹ, Bình Định)", "Tiền thân Sư đoàn 3 Sao Vàng đại thắng tháng 02/1965", "#f59e0b", "end")}
"""
    p12 = "assets/maps/12-chien-thang-van-tuong-ba-gia-deo-nhong-khu-5.svg"
    (ROOT_DIR / p12).write_text(
        svg_frame(
            "Lược đồ Chiến trường Trung Trung Bộ: Ba Gia – Vạn Tường – Đèo Nhông (1959–1972)",
            "Cái nôi Trung đoàn 1 Ba Gia (Sư đoàn 2) và Sư đoàn 3 Sao Vàng anh hùng Quân khu 5",
            "BẢN ĐỒ CHIẾN DỊCH SỐ 12 · QUẢNG NGÃI – BÌNH ĐỊNH (KHU 5)",
            "1959 – 1972",
            body_12,
            [
                ("#f43f5e", "Chiến thắng Vạn Tường & Ba Gia (Mùa hè 1965)"),
                ("#f59e0b", "Trận vận động phục kích Đèo Nhông – Dương Liễu"),
                ("#fbbf24", "Khu bệnh xá Đức Phổ & Trục Quốc lộ 1A"),
                ("#10b981", "Căn cứ miền núi Trà Bồng – Ba Tơ"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p12)

    # Plate 13: Sơ đồ Biệt động Sài Gòn – Gia Định & Phong trào Đô thị (1963–1975)
    body_13 = f"""
  <rect x="0" y="0" width="960" height="600" rx="10" fill="url(#landGrad)"/>
  <rect x="0" y="0" width="960" height="600" rx="10" fill="url(#gridPat)"/>
  <!-- Saigon River & Ben Nghe / Tau Hu Canal -->
  <path d="M 645,45 Q 695,165 665,275 Q 635,385 715,495 L 745,585" fill="none" stroke="#38bdf8" stroke-width="14" stroke-linecap="round" opacity="0.42"/>
  <path d="M 645,45 Q 695,165 665,275 Q 635,385 715,495 L 745,585" fill="none" stroke="#38bdf8" stroke-width="3.5" opacity="0.88"/>
  <path d="M 145,435 Q 395,418 655,365" fill="none" stroke="#38bdf8" stroke-width="3" opacity="0.82"/>
  <text x="705" y="245" font-size="13" font-style="italic" fill="#7dd3fc" font-family="IBM Plex Serif, serif">Sông Sài Gòn</text>
  <!-- Urban arterial grid -->
  <path d="M 245,145 L 485,295 L 652,362" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="4,4" opacity="0.55"/>
  <path d="M 195,395 L 495,315 L 595,248" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="4,4" opacity="0.55"/>
  {pin(365, 138, "Bộ Tổng Tham mưu & Sân bay Tân Sơn Nhất", "Mũi tiến công Cụm Biệt động J9 & Phân khu 1 (Tết Mậu Thân)", "#f43f5e", "start")}
  {pin(385, 212, "Cầu Công Lý (nay là Cầu Nguyễn Văn Trỗi)", "Chiến công đặt mìn ngày 09/05/1964 của Anh hùng Nguyễn Văn Trỗi", "#fbbf24", "end")}
  {pin(492, 292, "Dinh Độc Lập (Đội 5 Biệt động & Xe tăng 390/843)", "Tô Hoài Thanh hy sinh Tết Mậu Thân 1968 · Toàn thắng 30/04/1975", "#f43f5e", "end")}
  {pin(558, 268, "Tòa Đại sứ Mỹ & Đài Phát thanh Sài Gòn", "Đội 11 & Đội 4 Biệt động cảm tử đánh chiếm đêm 30 rạng 31/01/1968", "#f43f5e", "start")}
  {pin(662, 318, "Bộ Tư lệnh Hải quân & Cảng Sài Gòn", "Đội 3 Biệt động thành đánh sập lô cốt đầu cầu", "#f59e0b", "start")}
  {pin(488, 362, "Bùng binh Chợ Bến Thành", "Nữ sinh Quách Thị Trang (15 tuổi) hy sinh ngày 25/08/1963", "#10b981", "start")}
  {pin(278, 412, "Quận 5 – Chợ Lớn – Đường Hồng Bàng", "Nơi Lê Thị Riêng, Lê Thị Bạch Cát, Trần Văn Đang chiến đấu & hy sinh", "#f43f5e", "end")}
"""
    p13 = "assets/maps/13-biet-dong-sai-gon-tet-mau-than-1968.svg"
    (ROOT_DIR / p13).write_text(
        svg_frame(
            "Sơ đồ Tác chiến Nội đô Biệt động Sài Gòn – Gia Định & Phong trào Đô thị (1963–1975)",
            "5 Mục tiêu chiến lược Tết Mậu Thân 1968 (Đoàn F100) và các địa danh lịch sử nội thành",
            "BẢN ĐỒ CHIẾN THUẬT SỐ 13 · ĐẶC KHU SÀI GÒN – GIA ĐỊNH",
            "1963 – 30/04/1975",
            body_13,
            [
                ("#f43f5e", "5 mục tiêu tiến công chiến lược Tết Mậu Thân 1968"),
                ("#fbbf24", "Địa điểm trận đánh Cầu Công Lý & Hầm vũ khí bí mật"),
                ("#10b981", "Tâm điểm phong trào học sinh, sinh viên & nhân dân đô thị"),
                ("#38bdf8", "Sông Sài Gòn & Kênh Bến Nghé – Tàu Hủ"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p13)

    # Plate 14: Chiến trường ĐBSCL: Ấp Bắc – Lộ Vòng Cung Cần Thơ – U Minh Cà Mau (1960–1975)
    body_14 = f"""
  <path d="M 65,45 L 745,45 L 715,185 L 655,325 L 545,455 L 365,565 L 255,552 L 278,415 L 215,285 L 145,165 Z" fill="url(#landGrad)" stroke="#94a3b8" stroke-width="2"/>
  <text x="735" y="385" font-size="14" font-style="italic" fill="#60a5fa" font-family="IBM Plex Serif, serif">Biển Đông (Côn Đảo)</text>
  <text x="85" y="425" font-size="13.5" font-style="italic" fill="#60a5fa" font-family="IBM Plex Serif, serif">Vịnh Thái Lan</text>
  <!-- Song Tien & Song Hau -->
  <path d="M 325,52 Q 485,135 685,198" fill="none" stroke="#38bdf8" stroke-width="4" opacity="0.86"/>
  <path d="M 245,75 Q 415,195 628,295" fill="none" stroke="#38bdf8" stroke-width="4.5" opacity="0.88"/>
  <text x="495" y="132" font-size="11.5" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Sông Tiền</text>
  <text x="385" y="198" font-size="11.5" fill="#7dd3fc" font-family="IBM Plex Sans, sans-serif">Sông Hậu</text>
  <!-- Lo Vong Cung arc around Can Tho -->
  <path d="M 428,238 Q 452,285 508,272" fill="none" stroke="#f43f5e" stroke-width="3.2" stroke-dasharray="5,3"/>
  <!-- U Minh Forest -->
  <ellipse cx="315" cy="405" rx="52" ry="62" fill="#10b981" fill-opacity="0.18" stroke="#10b981" stroke-dasharray="4,3"/>
  {pin(585, 152, "Chiến thắng Ấp Bắc – Cai Lậy (02/01/1963)", "Tiểu đoàn 261 & 514 đánh bại chiến thuật 'Trực thăng vận, Thiết xa vận'", "#f43f5e", "start")}
  {pin(638, 198, "Đồng Khởi Bến Tre & Rạch Gầm – Mỹ Tho", "Đội quân tóc dài · Quê hương Anh hùng Lê Thị Hồng Gấm", "#fbbf24", "start")}
  {pin(475, 255, "Vành đai lửa Lộ Vòng Cung – Cần Thơ", "Tiểu đoàn Tây Đô bám trụ quyết chiến Xuân Mậu Thân 1968 – 1975", "#f43f5e", "end")}
  {pin(315, 395, "Căn cứ Rừng U Minh Thượng – U Minh Hạ", "Hậu cứ Khu 9 che chở bộ đội chủ lực miền Tây", "#10b981", "end")}
  {pin(348, 495, "Đầm Dơi – Cái Nước – Chà Là & Thị xã Cà Mau", "Quê hương Anh hùng Liệt sĩ Hồ Thị Kỷ, Lý Văn Lâm, Nguyễn Việt Khái", "#f43f5e", "start")}
  {pin(312, 556, "Bến Vàm Lũng – Rạch Gốc (Đoàn 962 Tàu Không Số)", "Điểm cuối Đường Hồ Chí Minh trên biển tại mũi Cà Mau", "#38bdf8", "start")}
"""
    p14 = "assets/maps/14-lo-vong-cung-can-tho-ap-bac-ca-mau-dbscl.svg"
    (ROOT_DIR / p14).write_text(
        svg_frame(
            "Tổng đồ Chiến trường Đồng bằng Sông Cửu Long: Khu 8 & Khu 9 (1960–1975)",
            "Từ Ấp Bắc – Đồng Khởi đến Vành đai lửa Lộ Vòng Cung Cần Thơ và Đầm Dơi – Cái Nước – Cà Mau",
            "BẢN ĐỒ CHIẾN DỊCH SỐ 14 · MIỀN TÂY NAM BỘ (KHU 8 – KHU 9)",
            "1960 – 30/04/1975",
            body_14,
            [
                ("#f43f5e", "Chiến dịch & Vành đai lửa trọng điểm (Ấp Bắc, Lộ Vòng Cung, Đầm Dơi)"),
                ("#10b981", "Căn cứ kháng chiến Rừng U Minh Thượng – U Minh Hạ"),
                ("#38bdf8", "Sông Tiền, Sông Hậu & Bến Tàu Không Số Vàm Lũng"),
                ("#fbbf24", "Không gian Đồng Khởi Bến Tre – Mỹ Tho"),
            ],
        ),
        encoding="utf-8",
    )
    plates.append(p14)
    return plates


if __name__ == "__main__":
    generated = build_all_plates()
    for g in generated:
        sz = (ROOT_DIR / g).stat().st_size
        print(f"Generated {g} ({sz:,} bytes)")

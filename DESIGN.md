# Ký Ức Việt Nam Atlas v2: Design System (Systema Intelligentiae Edition × Hành Trình Trở Về)

Source: v1 design decisions (2026-11-10 to 2026-11-13), superseded where updated by the 2026-11-27/28 design and engineering review.
Tokens live in `css/styles.css` and the `tailwind.config` block in `index.html`.
Use semantic tokens only; no raw hex values in new markup.

## Purpose, audience, and tone

A Vietnamese memorial and historical archive of the campaigns and battles of the Vietnam War (1954–1975) and the martyrs (*Liệt sĩ*) who fell in them. All UI counts derive live from `window.AtlasCore.getAtlasData(window)` (zero hardcoded counts, 0% Wikipedia).

- **Primary audience:** Families of fallen soldiers searching for where a relative fought and died (starting from a name, hometown, or unit code on a wartime death notice, *Giấy báo tử*), alongside students, educators, historians, and veterans.
- **Core editorial rule:** Story first, proof on demand. Default view is quiet, plain Vietnamese; archival IDs, coordinates, raw CSV/JSON/SQLite exports, and verification matrices sit one switch away behind the header **`Đối chiếu nguồn`** switch (`body.expert`, `localStorage` key `kvn-expert`).
- **Tone:** Quiet, archival, and respectful. No weapons iconography, no radar-pulse loops, no neon glow, no emoji in UI chrome, no colored `border-left: 3px solid` card stripes, and no mood copy above an action [4A].
- **Theme polarity:** **Light Giấy Dó** (`#F2EEE4` paper ground, `#FCFAF5` cards, `#233126` ceremonial olive header) is the `:root` default for daytime archival reading when no OS dark preference is set; **Dark Mode** (`html.dark-theme`, `#141A15` ground, `#1D251E` cards, `#101611` header) honors `prefers-color-scheme: dark` on first visit via a synchronous `<head>` anti-FOUC script, persists in `localStorage("vn-atlas-theme")`, and recolors both DOM surfaces and canvases.

## Honesty rules (permanently visible even when `Đối chiếu nguồn` is OFF)

- **No invented values [2A].** Unknown reads `"Chưa rõ"`. No default dates, awards, sources, or verification levels.
- **Verification badge in words [3A]:** L4 `"Hồ sơ chính thức"`, L3 `"Đối chiếu đơn vị"`, L2 `"Gợi ý, chưa xác nhận"`, none `"Chưa xác minh"`. No percentages. On the record the badge opens the legend, followed by the source name.
- **Dates show their precision [3B]:** day `"02/01/1973"`, month `"tháng 8/1972"`, year `"năm 1962"`, range `"trong khoảng 28/04/1975 – 30/04/1975"`, unknown `"Chưa rõ ngày hy sinh"`. Disputed dates append `"(đang đối chiếu)"`.
- **Wartime texts are labelled [3C]:** title built from data (`"Thư gửi mẹ, 19/07/1968"`), `"Toàn văn"` or `"Trích"`, verification note, neutral `2px solid var(--border)` left hairline, no decorative quote marks, no italics for long passages.
- **Awards print only with a source [3F].** Filters count sourced awards only; a filter at 0 is hidden.
- **Rounded figures say so:** `"khoảng 15.000 phần mộ"` [1F].
- **Official family lookup route:** Application **VNeID → Dịch vụ khác → Kết nối thân nhân liệt sĩ** and `http://chinhsachquandoi.gov.vn` (marked `trang http`). Never link `thongtinlietsi.gov.vn` (NXDOMAIN).

## Color tokens (Hành Trình Trở Về — 500 Ngày Đêm)

Aligned with *Đề án Hợp lực cộng đồng cùng Chiến dịch “500 ngày đêm”* (22-slide deck) and *Thư Mời Đồng Hành — Hành Trình Trở Về*:

| Token | Light default (Giấy Dó `:root`) | Dark (`html.dark-theme`) | Contrast on `--card` | Use |
|---|---|---|---|---|
| `--surface` (`--background`) | `#F2EEE4` | `#141A15` | — | Page ground |
| `--surface-raised` (`--card`) | `#FCFAF5` | `#1D251E` | — | Panels, dialogs, tables, cards |
| `--card-elevated` | `#EBE6DA` | `#273128` | — | Hover / active surface |
| `--header-bg` | `#233126` | `#101611` | >= 12:1 (`#FAF7EE`) | Ceremonial military olive header + `2px solid #B79727` rule |
| `--band-dark-bg` | `#1F241E` | `#0F1410` | >= 12:1 (`#FAF7EE`) | Full-width Slide 07 ADN trace band |
| `--input-bg` | `#FCFAF5` | `#141A15` | >= 13.6:1 | Form inputs & selects |
| `--text` (`--foreground`) | `#1E251F` | `#F3EFE5` | >= 13.6:1 | Primary text |
| `--text-muted` (`--muted-foreground`) | `#525B4F` | `#B8BEB0` | >= 6.7:1 | Secondary copy, captions |
| `--border` | `#D0C5A7` | `#3D4A3E` | — | Warm brass-olive hairline dividers |
| `--accent` | `#7B6210` | `#E3C565` | 5.60:1 / 9.31:1 | Antique Bronze / Heritage Brass selection & focus ring |
| `--link-visited` | `#6B4258` | `#D6A8BE` | 7.8:1 / 7.6:1 | Visited editorial & archive links (`main a:visited`) |
| `--side-a` | `#A82925` | `#EB7B74` | 6.69:1 / 5.70:1 | Lực lượng Cách mạng |
| `--side-b` | `#1F5FBF` | `#78B0EC` | >= 5.7:1 | Đối phương |
| `--ok` | `#267049` | `#66C790` | >= 5.5:1 / 7.59:1 | `"Hồ sơ chính thức"` badge (L4) |

### 5-Act Archival Ramp (bound 1:1 to `P1_1954_1960`..`P5_1973_1975`)

| Token | Period | Light | Dark |
|---|---|---|---|
| `--act-1` | `1954–1960` (Đồng Khởi) | `#2B6E63` | `#63B8A9` |
| `--act-2` | `1961–1965` (Chiến tranh Đặc biệt) | `#4B6F36` | `#8CC06D` |
| `--act-3` | `1965–1968` (Chiến tranh Cục bộ & Tết Mậu Thân) | `#8E6D14` | `#E3C565` |
| `--act-4` | `1969–01/1973` (Việt Nam hóa & Hiệp định Paris) | `#A44B2A` | `#E68F6B` |
| `--act-5` | `01/1973–30/04/1975` (Tổng tiến công Mùa Xuân 1975) | `#A82925` | `#EB7B74` |

## Typography & motion

- **Editorial headings & wordmark:** `Cormorant Garamond` 500/600/700 (`.font-editorial`).
- **UI & body:** `IBM Plex Sans` 400/500/600/700.
- **Memorial prose & wartime texts:** `IBM Plex Serif` 400/600.
- **Dates, coordinates, unit codes & counts:** `IBM Plex Mono` (`font-variant-numeric: tabular-nums`).
- **Scale & floor:** `0.875rem` (14px) minimum floor across all UI text; sentence case for all buttons, tabs, labels, and headings; visible `<label for>` on all form controls.
- **Restrained archival motion (`@media (prefers-reduced-motion: no-preference)` only):** (1) `180ms ease-out` inline disclosure reveal on the Home 5-Stage Spine, (2) one-shot `600ms ease-out` SVG `stroke-dashoffset` draw on Slide 07 converging brass curves.

## Information architecture & module boundaries

1. **5 canonical top-level hash views + secondary mission route:**
   - `#/` (`Trang chủ`, `js/home.js`): Asymmetric 45/55 hero (visible-label Family Search + quiet unit chips `F325`, `E209`, `R20`, `E575` left; hairline 5-Stage Spine with inline expand right), flat 4-Door typographic index (`01`–`04`), and full-width dark-olive ADN trace band (`46,27%`). Header search is hidden on Home.
   - `#/ban-do` (`Bản đồ`, `js/app.js`): Viewport-locked `calc(100dvh - 96px)` desktop grid (`1fr 480px`) with internally scrolling inspector (`|mapColH - mapPanelH| === 0`), wrapped period pills, `rAF` `ResizeObserver`, and `<= 48px` mobile filter bar.
   - `#/hanh-trinh` (`Hành trình`, `js/journey.js`): 3 segmented tracks (`?track=stops|stories|media`) covering the 47-stop chronological walker with 5-Act proportional rail (`min-width: 48px` phone floor), `kvn-last-stop` resume banner, sticky mobile thumb bar, 16 wartime letters + 21 Mẹ VNAH families, and the 128-item Multimedia Archive (`31` maps, `42` videos, `55` photos).
   - `#/liet-si` (`Liệt sĩ`, `js/app.js` + `js/atlas_core.js`): URL-synced `?q=&page=&all=&sort=&dir=&cat=&fam=&unit=&cem=&aw=&prov=&mode=` numbered pagination (`25` rows/page + `"Hiện tất cả"` toggle), unified full-dataset sorting before slicing, and exact page + `scrollY` restore when closing `#/liet-si/<id>`.
   - `#/phien-hieu` (`Phiên hiệu`, `js/app.js`): Death-notice unit decoder with visible `<label>` and interactive unit-to-battle network canvas.
   - `#/500-ngay-dem` (`Đề án 500 ngày đêm`, `js/app.js`): Ceremonial campaign telemetry, Slide 07 converging traces, 6-step pipeline, 5 meanings, symmetric `3×2` Hợp phần grid (`>= 1024px`), 2026→2027→2045 roadmap, and `<table class="sr-only">` numeric fallbacks.
   - **Legacy hash redirects preserved:** `#/map`, `#/battles/<id>`, `#/martyrs`, `#/letters`, `#/lineage`, `#/compare`, `#/nghia-trang`.
2. **Header:**
   - `>= 1240px`: single `64px` sticky row (wordmark, 5 tabs, inline search [hidden on Home], `Đối chiếu nguồn` switch, `44px` theme toggle).
   - `768–1239px`: single `64px` row; search behind `44px` icon; compact `Đối chiếu` toggle.
   - `<= 767px`: wordmark + utility row scrolls away; `48px` sticky horizontally scrollable 5-tab bar (`overflow-x: auto`) + `44px` search icon (hidden on Home).
3. **Pure testable core (`js/atlas_core.js`):** UMD module (`window.AtlasCore` in browser, `module.exports` in Node `node:test`) powering `getAtlasData()`, `bucketBattlesByPeriod()`, `parseHashRoute()`, `buildHashFromState()`, `paginateAndSortMartyrs()`, and `safeStorage*`.

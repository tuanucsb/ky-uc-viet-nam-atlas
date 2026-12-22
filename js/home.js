/**
 * Ký Ức Việt Nam Atlas v2 — Editorial Memorial Home (#/ — Trang chủ)
 * Implements locked Variant A-Final (Editorial Memorial Chronicle):
 *  1. Asymmetric 2-col hero: visible-label Family Search + quiet hairline unit chips (left)
 *     and hairline 5-Stage Spine bound 1:1 to P1_1954_1960..P5_1973_1975 with inline expand (right)
 *  2. Flat 4-Door typographic archive index (01–04, zero decorative icons)
 *  3. Full-width dark-olive ADN trace band ("Khi ADN không thể lên tiếng, hồ sơ lịch sử sẽ lên tiếng")
 *     with Slide 07 converging brass SVG curves, sr-only numeric fallback table, and reduced-motion guard.
 */
(function () {
  "use strict";

  let expandedStageId = null;
  let boundDelegation = false;
  let traceObserver = null;

  function getApp() {
    return window.AtlasApp || null;
  }

  function escapeHtml(str) {
    const app = getApp();
    if (app && typeof app.escapeHtml === "function") return app.escapeHtml(str);
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function renderHomeView() {
    const container = document.getElementById("view-trang-chu");
    const app = getApp();
    const core = window.AtlasCore;
    if (!container || !app || !core) return;

    const data = core.getAtlasData(window);
    const allMartyrs = app.getAllMartyrsFlat();
    const stages = core.bucketBattlesByPeriod(data.battles);
    const letterCount = allMartyrs.filter((m) => m.hasLetter).length;
    const officialCount = allMartyrs.filter((m) => m.verificationLevel === "L4").length;
    const photoCount = allMartyrs.filter((m) => Boolean(m.portraitUrl)).length;
    const prog = app.getCampaign500Progress();
    const c500 = app.CAMPAIGN_500_DATA;
    const nt = c500.nationalTelemetry;
    const dn = c500.daNangPilot;

    const totalGraves = data.cemeteries.reduce(
      (sum, c) => sum + (Number(c.total_graves || c.estimated_graves) || 0),
      0
    );

    const quickUnits = [
      { code: "F325", label: "F325" },
      { code: "E209", label: "E209" },
      { code: "R20", label: "R20" },
      { code: "E575", label: "E575" }
    ];

    const traceChannels = [
      { kind: "ho-so", label: "Hồ sơ lịch sử", meta: `${officialCount} hồ sơ L4` },
      { kind: "so-do", label: "Sơ đồ trận đánh", meta: `${data.maps.length} bản đồ` },
      { kind: "thu-tu", label: "Thư từ thời chiến", meta: `${letterCount} bút tích` },
      { kind: "nhat-ky", label: "Nhật ký chiến trường", meta: "Đối chiếu ngày hy sinh" },
      { kind: "anh", label: "Di ảnh & Chân dung", meta: `${photoCount} tư liệu ảnh` },
      { kind: "di-vat", label: "Di vật & Địa danh", meta: `${data.photos.length} ảnh tư liệu` },
      {
        kind: "ky-uc",
        label: "Ký ức đồng đội & gia đình",
        meta: `${data.families.length} gia đình · ${data.links.length.toLocaleString("vi-VN")} liên kết`
      }
    ];

    const doors = [
      {
        num: "01",
        title: "Bản đồ chiến trường & Nghĩa trang",
        desc: "Khảo cứu không gian 1:10m các mặt trận từ Quảng Đà, Quảng Trị tới Sài Gòn và hệ thống nghĩa trang liệt sĩ.",
        stat: `${data.battles.length} chiến dịch · ${data.cemeteries.length} nghĩa trang (~${totalGraves.toLocaleString("vi-VN")} phần mộ)`,
        href: "#/ban-do",
        action: "open-view",
        target: "ban-do"
      },
      {
        num: "02",
        title: "Danh bạ Liệt sĩ & Gia đình Mẹ VNAH",
        desc: "Hồ sơ cá nhân, đại gia đình Bà Mẹ Việt Nam Anh hùng, mạng lưới đồng đội cùng đơn vị và huân chương có nguồn.",
        stat: `${allMartyrs.length} hồ sơ · ${data.families.length} đại gia đình · ${data.links.length.toLocaleString("vi-VN")} liên kết`,
        href: "#/liet-si",
        action: "open-view",
        target: "liet-si"
      },
      {
        num: "03",
        title: "Giải mã Phiên hiệu Giấy báo tử",
        desc: "Đối chiếu ký hiệu Sư đoàn (F), Trung đoàn (E), Tiểu đoàn (D), Đại đội (C) trên giấy báo tử với lịch sử chiến dịch.",
        stat: `${data.units.length} phiên hiệu đơn vị · sơ đồ liên kết mặt trận`,
        href: "#/phien-hieu",
        action: "open-view",
        target: "phien-hieu"
      },
      {
        num: "04",
        title: "Hành trình Chiến dịch, Thư thời chiến & Tư liệu",
        desc: "Bước qua từng chặng kháng chiến 1954–1975 cùng thư tay nguyên văn, bản đồ lưu trữ gốc và phóng sự chính thống.",
        stat: `${letterCount} thư & nhật ký · ${data.maps.length} bản đồ · ${data.videos.length} phim · ${data.photos.length} ảnh`,
        href: "#/hanh-trinh",
        action: "open-view",
        target: "hanh-trinh"
      }
    ];

    const currentQuery = (app.getState().searchQuery || "").trim();

    container.innerHTML = `
      <div class="home-editorial-shell">
        <!-- 1. ASYMMETRIC 2-COL HERO: FAMILY SEARCH (LEFT) + 5-STAGE SPINE (RIGHT) -->
        <section class="home-hero-grid" aria-label="Tra cứu người thân và năm chặng kháng chiến">
          <!-- Left 45%: Primary Family Search -->
          <div class="home-hero-search-col">
            <div class="home-hero-eyebrow">
              <span>Lưu trữ sử liệu &amp; tưởng niệm (1954–1975)</span>
              <span class="home-eyebrow-sep" aria-hidden="true">·</span>
              <span class="font-mono-num">0% Wikipedia</span>
            </div>
            <h2 class="home-hero-title">Tìm người thân</h2>
            <p class="home-hero-lead">
              Tra cứu từ họ tên, quê quán, nghĩa trang hoặc phiên hiệu đơn vị trên <em>Giấy báo tử</em>.
            </p>

            <form class="home-search-card" data-home-search-form novalidate>
              <label for="home-search-input" class="home-search-label">
                Tìm người thân theo họ tên, quê quán hoặc phiên hiệu đơn vị
              </label>
              <div class="home-search-row">
                <div class="home-search-input-wrap">
                  <input
                    id="home-search-input"
                    type="search"
                    role="combobox"
                    autocomplete="off"
                    aria-expanded="false"
                    aria-autocomplete="list"
                    aria-controls="home-search-listbox"
                    value="${escapeHtml(currentQuery)}"
                    placeholder="Ví dụ: Lê Văn Huỳnh, Điện Bàn, F325, Quảng Trị…"
                    class="home-search-input"
                  />
                  <div id="home-search-listbox" role="listbox" aria-label="Kết quả gợi ý tra cứu" class="search-dropdown hidden custom-scroll"></div>
                </div>
                <button type="submit" class="home-search-submit tap-target">
                  Tìm kiếm
                </button>
              </div>

              <div class="home-unit-chips" role="group" aria-label="Phiên hiệu đơn vị tra cứu nhanh">
                <span class="home-unit-chips-label">Phiên hiệu thường gặp:</span>
                ${quickUnits
                  .map(
                    (u) => `
                  <button type="button" class="home-unit-chip font-mono-num" data-action="open-unit" data-unit="${escapeHtml(u.code)}">
                    ${escapeHtml(u.label)}
                  </button>
                `
                  )
                  .join("")}
              </div>
            </form>

            <div class="home-hero-links">
              <a href="#/ban-do" class="home-text-link" data-action="open-view" data-target="ban-do">
                Mở Bản đồ chiến trường (${data.battles.length} chiến dịch) →
              </a>
              <a href="#/hanh-trinh" class="home-text-link" data-action="open-view" data-target="hanh-trinh">
                Đọc Hành trình 5 chặng (1954–1975) →
              </a>
            </div>

            <dl class="home-archive-ledger" aria-label="Quy mô cơ sở dữ liệu hiện có">
              <div class="home-ledger-item">
                <dt>Hồ sơ Liệt sĩ</dt>
                <dd class="font-mono-num">${allMartyrs.length}</dd>
              </div>
              <div class="home-ledger-item">
                <dt>Gia đình Mẹ VNAH</dt>
                <dd class="font-mono-num">${data.families.length}</dd>
              </div>
              <div class="home-ledger-item">
                <dt>Nghĩa trang</dt>
                <dd class="font-mono-num">${data.cemeteries.length}</dd>
              </div>
              <div class="home-ledger-item">
                <dt>Thư &amp; Nhật ký</dt>
                <dd class="font-mono-num">${letterCount}</dd>
              </div>
            </dl>
          </div>

          <!-- Right 55%: Interactive Hairline 5-Stage Spine -->
          <div class="home-spine-col" aria-labelledby="home-spine-heading">
            <div class="home-spine-head">
              <h3 id="home-spine-heading" class="home-spine-heading">Năm chặng kháng chiến 1954–1975</h3>
              <span class="home-spine-meta font-mono-num">${data.battles.length} chiến dịch</span>
            </div>

            <ol class="home-spine-list">
              ${stages
                .map((st) => {
                  const isOpen = expandedStageId === st.id;
                  const sampleBattles = st.battles.slice(0, 4);
                  const letterMartyr = st.featuredLetterMartyr;
                  const letterExcerpt =
                    letterMartyr && letterMartyr.letter && letterMartyr.letter.content
                      ? String(letterMartyr.letter.content).slice(0, 150).trim() + "…"
                      : "";

                  return `
                  <li class="home-spine-item ${isOpen ? "is-open" : ""}" style="--stage-accent: var(${st.actVar});">
                    <button
                      type="button"
                      class="home-spine-trigger"
                      aria-expanded="${isOpen ? "true" : "false"}"
                      aria-controls="home-spine-panel-${st.id}"
                      data-action="toggle-stage"
                      data-stage-id="${st.id}"
                    >
                      <span class="home-spine-num font-mono-num">${st.num}</span>
                      <span class="home-spine-main">
                        <span class="home-spine-years font-mono-num">${escapeHtml(st.years)}</span>
                        <span class="home-spine-title">${escapeHtml(st.title)}</span>
                      </span>
                      <span class="home-spine-count font-mono-num">${st.battleCount} chiến dịch</span>
                      <span class="home-spine-chevron" aria-hidden="true">${isOpen ? "−" : "+"}</span>
                    </button>

                    <div id="home-spine-panel-${st.id}" class="home-spine-panel ${isOpen ? "" : "hidden"}">
                      <p class="home-spine-desc">${escapeHtml(st.turningPoint)}</p>
                      <div class="home-spine-battles">
                        ${sampleBattles
                          .map(
                            (b) => `
                          <a href="#/ban-do/${encodeURIComponent(b.id)}/tong-quan" class="home-spine-battle-link">
                            ${escapeHtml(b.name)} <span class="font-mono-num">(${escapeHtml(String(b.year || ""))})</span>
                          </a>
                        `
                          )
                          .join("")}
                      </div>
                      ${
                        letterMartyr && letterExcerpt
                          ? `<div class="home-spine-letter">
                              <div class="home-spine-letter-meta">Bút tích tiêu biểu · <a href="#/liet-si/${encodeURIComponent(letterMartyr.id)}">${escapeHtml(letterMartyr.fullName)}</a></div>
                              <p class="letter-text home-spine-letter-quote">${escapeHtml(letterExcerpt)}</p>
                            </div>`
                          : ""
                      }
                      <div class="home-spine-actions">
                        <button type="button" class="home-spine-action-btn tap-target" data-action="stage-map" data-stage-id="${st.id}">
                          Xem trên bản đồ →
                        </button>
                        <button type="button" class="home-spine-action-btn is-primary tap-target" data-action="stage-journey" data-stop-index="${st.firstStopIndex}">
                          Mở chặng này →
                        </button>
                      </div>
                    </div>
                  </li>
                `;
                })
                .join("")}
            </ol>
          </div>
        </section>

        <!-- 2. FLAT 4-DOOR TYPOGRAPHIC ARCHIVE INDEX (01–04) -->
        <section class="home-doors-section" aria-labelledby="home-doors-heading">
          <div class="home-doors-head">
            <h3 id="home-doors-heading" class="home-section-heading">Bốn lối vào kho lưu trữ</h3>
            <span class="home-section-note">Mọi số liệu đối chiếu từ sử liệu quân đội, lưu trữ quốc gia và báo chí chính thống.</span>
          </div>
          <div class="home-doors-grid">
            ${doors
              .map(
                (d) => `
              <a href="${d.href}" class="home-door-item" data-action="${d.action}" data-target="${d.target}">
                <span class="home-door-num font-mono-num">${d.num}</span>
                <h4 class="home-door-title">${escapeHtml(d.title)}</h4>
                <p class="home-door-desc">${escapeHtml(d.desc)}</p>
                <span class="home-door-stat font-mono-num">${escapeHtml(d.stat)}</span>
                <span class="home-door-go" aria-hidden="true">Mở mục này →</span>
              </a>
            `
              )
              .join("")}
          </div>
        </section>

        <!-- 3. FULL-WIDTH DARK-OLIVE ADN TRACE BAND (SLIDE 07 + 500-DAY MISSION) -->
        <section class="home-adn-band" aria-labelledby="home-adn-heading">
          <div class="home-adn-inner">
            <div class="home-adn-header">
              <div class="home-adn-copy">
                <div class="home-adn-eyebrow">Hành Trình Trở Về · Chiến dịch 500 ngày đêm (${escapeHtml(c500.decisionRef)})</div>
                <h3 id="home-adn-heading" class="home-adn-title">
                  Khi ADN không thể lên tiếng, hồ sơ lịch sử sẽ lên tiếng
                </h3>
                <p class="home-adn-desc">
                  Trong <strong class="font-mono-num">${nt.openedGraves.toLocaleString("vi-VN")}</strong> phần mộ đã mở toàn quốc (đến ${escapeHtml(nt.asOf)}), có <strong class="font-mono-num">${nt.nonDnaPct}</strong> (<span class="font-mono-num">${nt.nonDnaCount.toLocaleString("vi-VN")}</span> trường hợp) không đủ điều kiện giám định ADN. Tại địa bàn thí điểm Đà Nẵng (${escapeHtml(dn.asOf)}), tỷ lệ này là <strong class="font-mono-num">${dn.nonDnaPct}</strong> so với <strong class="font-mono-num">${dn.dnaEligiblePct}</strong> nhánh ADN.
                </p>
              </div>

              <div class="home-adn-stat-block">
                <div class="home-adn-stat-pair">
                  <div>
                    <div class="home-adn-big-num font-mono-num">${nt.nonDnaPct}</div>
                    <div class="home-adn-big-label">mộ cần dấu vết lịch sử ngoài ADN</div>
                  </div>
                  <div>
                    <div class="home-adn-big-num font-mono-num">${prog.remainingDays > 0 ? `${prog.remainingDays}` : "80"}</div>
                    <div class="home-adn-big-label">${prog.remainingDays > 0 ? "ngày tới mốc 27/07/2027" : "năm Thương binh – Liệt sĩ"}</div>
                  </div>
                </div>
                <div class="home-adn-split-caption">Thí điểm Đà Nẵng, đến ${escapeHtml(dn.asOf)}</div>
                <div class="home-adn-split" aria-hidden="true">
                  <span class="home-adn-seg-dna" style="width: 53.69%;">53,69% ADN</span>
                  <span class="home-adn-seg-hist" style="width: 46.31%;">46,31% Hồ sơ &amp; Ký ức</span>
                </div>
              </div>
            </div>

            <!-- Screen-reader accessible numeric fallback for Slide 06/07 telemetry -->
            <table class="sr-only">
              <caption>Số liệu giám định ADN và khoảng trống dấu vết lịch sử trong Chiến dịch 500 ngày đêm</caption>
              <thead>
                <tr><th scope="col">Phạm vi</th><th scope="col">Tổng mộ mở</th><th scope="col">Đủ điều kiện ADN</th><th scope="col">Không đủ điều kiện ADN</th></tr>
              </thead>
              <tbody>
                <tr><td>Toàn quốc (${escapeHtml(nt.asOf)})</td><td>${nt.openedGraves.toLocaleString("vi-VN")}</td><td>${(nt.openedGraves - nt.nonDnaCount).toLocaleString("vi-VN")} (53,73%)</td><td>${nt.nonDnaCount.toLocaleString("vi-VN")} (${nt.nonDnaPct})</td></tr>
                <tr><td>Thí điểm Đà Nẵng (${escapeHtml(dn.asOf)})</td><td>${dn.excavatedGraves.toLocaleString("vi-VN")}</td><td>${dn.dnaEligible.toLocaleString("vi-VN")} (${dn.dnaEligiblePct})</td><td>${dn.nonDnaTotal.toLocaleString("vi-VN")} (${dn.nonDnaPct})</td></tr>
              </tbody>
            </table>

            <div class="home-adn-diagram" data-trace-stage>
              <div class="htv-trace-pills" role="group" aria-label="Bảy nhóm dấu vết lịch sử hội tụ">
                ${traceChannels
                  .map(
                    (ch) => `
                  <button type="button" class="htv-trace-pill-btn" data-action="trace-channel" data-channel="${escapeHtml(ch.kind)}">
                    <span>${escapeHtml(ch.label)}</span>
                    <span class="htv-trace-pill-count">${escapeHtml(ch.meta)} →</span>
                  </button>
                `
                  )
                  .join("")}
              </div>

              <div class="htv-trace-svg-wrap" aria-hidden="true">
                <svg viewBox="0 0 200 350" class="home-trace-svg w-full h-full max-h-[340px]" fill="none" xmlns="http://www.w3.org/2000/svg">
                  <defs>
                    <linearGradient id="home-gold-beam" x1="0" y1="0" x2="200" y2="0" gradientUnits="userSpaceOnUse">
                      <stop offset="0%" stop-color="#b79727" stop-opacity="0.45" />
                      <stop offset="100%" stop-color="#e3c565" stop-opacity="0.98" />
                    </linearGradient>
                  </defs>
                  <path class="trace-beam-path" d="M 4 25 C 95 25, 110 175, 178 175" stroke="url(#home-gold-beam)" stroke-width="1.6" />
                  <path class="trace-beam-path" d="M 4 75 C 90 75, 110 175, 178 175" stroke="url(#home-gold-beam)" stroke-width="1.6" />
                  <path class="trace-beam-path" d="M 4 125 C 88 125, 112 175, 178 175" stroke="url(#home-gold-beam)" stroke-width="1.6" />
                  <path class="trace-beam-path" d="M 4 175 C 80 175, 115 175, 178 175" stroke="url(#home-gold-beam)" stroke-width="2" />
                  <path class="trace-beam-path" d="M 4 225 C 88 225, 112 175, 178 175" stroke="url(#home-gold-beam)" stroke-width="1.6" />
                  <path class="trace-beam-path" d="M 4 275 C 90 275, 110 175, 178 175" stroke="url(#home-gold-beam)" stroke-width="1.6" />
                  <path class="trace-beam-path" d="M 4 325 C 95 325, 110 175, 178 175" stroke="url(#home-gold-beam)" stroke-width="1.6" />
                  <circle cx="178" cy="175" r="14" fill="rgba(227, 197, 101, 0.22)" />
                  <circle cx="178" cy="175" r="5.5" fill="#f5df8c" stroke="#1f241e" stroke-width="1.5" />
                </svg>
              </div>

              <div class="home-adn-focal">
                <div class="home-adn-focal-kicker">Điểm hội tụ ký ức</div>
                <h4 class="home-adn-focal-title">Thêm một dấu vết là thêm một cơ hội để người lính được trở về</h4>
                <p class="home-adn-focal-desc">
                  Tra cứu chính thức trên ứng dụng <strong>VNeID → Dịch vụ khác → Kết nối thân nhân liệt sĩ</strong> hoặc đối chiếu trực tiếp tại kho phiên hiệu và hồ sơ lưu trữ của Atlas.
                </p>
                <div class="home-adn-cta-row">
                  <a href="#/phien-hieu" class="home-adn-btn-primary tap-target" data-action="open-view" data-target="phien-hieu">
                    Giải mã Phiên hiệu Giấy báo tử →
                  </a>
                  <a href="#/500-ngay-dem" class="home-adn-btn-secondary tap-target" data-action="open-view" data-target="500-ngay-dem">
                    Xem Đề án 500 ngày đêm →
                  </a>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- 4. QUIET EDITORIAL FOOTER STRIP -->
        <footer class="home-footer-strip" aria-label="Thông tin dự án và nguồn chính thống">
          <div class="home-footer-links">
            <a href="#/500-ngay-dem" data-action="open-view" data-target="500-ngay-dem">Đề án 500 ngày đêm &amp; Minh bạch sử liệu</a>
            <a href="http://chinhsachquandoi.gov.vn" target="_blank" rel="noopener">Cổng Chính sách Quân đội (trang http)</a>
            <a href="DESIGN.md" target="_blank" rel="noopener">Hệ thống thiết kế</a>
          </div>
          <div class="home-footer-note">
            Toàn bộ dữ liệu đối chiếu từ sử liệu quân đội, lưu trữ quốc gia và báo chí chính thống · Không sử dụng Wikipedia.
          </div>
        </footer>
      </div>
    `;

    bindHomeEvents(container);
    observeTraceSvgDraw(container);
  }

  function observeTraceSvgDraw(container) {
    if (traceObserver) {
      traceObserver.disconnect();
      traceObserver = null;
    }
    const stage = container.querySelector("[data-trace-stage]");
    if (!stage) return;
    const prefersReduced =
      window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (prefersReduced || typeof IntersectionObserver === "undefined") {
      stage.classList.add("is-drawn");
      return;
    }
    traceObserver = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            stage.classList.add("is-drawn");
            if (traceObserver) traceObserver.disconnect();
          }
        });
      },
      { threshold: 0.25 }
    );
    traceObserver.observe(stage);
  }

  function bindHomeEvents(container) {
    if (boundDelegation) return;
    boundDelegation = true;

    container.addEventListener("input", (e) => {
      if (e.target && e.target.id === "home-search-input") {
        const app = getApp();
        if (app) app.handleSearchInput(e.target.value, "home");
      }
    });

    container.addEventListener("focusin", (e) => {
      if (e.target && e.target.id === "home-search-input") {
        const app = getApp();
        if (app && e.target.value.trim()) {
          app.handleSearchInput(e.target.value, "home");
        }
      }
    });

    container.addEventListener("keydown", (e) => {
      if (e.target && e.target.id === "home-search-input") {
        const app = getApp();
        if (app) app.handleSearchKeydown(e, "home");
      }
    });

    container.addEventListener("submit", (e) => {
      if (e.target && e.target.matches("[data-home-search-form]")) {
        e.preventDefault();
        const app = getApp();
        const input = document.getElementById("home-search-input");
        if (!app || !input) return;
        const val = input.value.trim();
        app.submitFamilySearch(val);
      }
    });

    container.addEventListener("click", (e) => {
      const target = e.target.closest("[data-action]");
      if (!target) return;
      const app = getApp();
      if (!app) return;

      const action = target.dataset.action;

      if (action === "open-unit") {
        e.preventDefault();
        app.openUnitInPhienHieu(target.dataset.unit || "");
        return;
      }

      if (action === "open-view") {
        e.preventDefault();
        app.switchMainView(target.dataset.target || "ban-do");
        return;
      }

      if (action === "toggle-stage") {
        e.preventDefault();
        const sid = target.dataset.stageId;
        expandedStageId = expandedStageId === sid ? null : sid;
        renderHomeView();
        const focusBtn = container.querySelector(
          `[data-action="toggle-stage"][data-stage-id="${sid}"]`
        );
        if (focusBtn) focusBtn.focus({ preventScroll: true });
        return;
      }

      if (action === "stage-map") {
        e.preventDefault();
        const sid = target.dataset.stageId || "ALL";
        app.openMapFilteredByPeriod(sid);
        return;
      }

      if (action === "stage-journey") {
        e.preventDefault();
        const idx = Number.parseInt(target.dataset.stopIndex || "0", 10) || 0;
        app.openJourneyAtStop(idx);
        return;
      }

      if (action === "trace-channel") {
        e.preventDefault();
        app.openTraceChannel(target.dataset.channel || "ho-so");
      }
    });
  }

  window.AtlasHome = {
    render: renderHomeView,
    getExpandedStage: () => expandedStageId,
    setExpandedStage: (id) => {
      expandedStageId = id;
    }
  };
})();

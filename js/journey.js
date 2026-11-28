/**
 * Ký Ức Việt Nam Atlas v2 — Hành trình, Mạch chuyện & Kho Tư liệu (#/hanh-trinh)
 * Implements Systema Intelligentiae chronological walker + 3 segmented tracks:
 *  - track=stops:   47-stop chronological folio, 5-Act proportional rail (min 44px mobile),
 *                   Back/Next/Arrow-key navigation, sticky mobile thumb bar, kvn-last-stop resume banner
 *  - track=stories: 16 verbatim wartime letters/diaries (DESIGN.md 3C honesty rules) &
 *                   21 Bà Mẹ VNAH multi-martyr families directory
 *  - track=media:   128-item Multimedia Archive (31 maps, 42 verified documentaries, 55 photos)
 *                   relocated cleanly off #/ban-do (Decision D11/7A)
 */
(function () {
  "use strict";

  const LAST_STOP_KEY = "kvn-last-stop";
  let resumeBannerDismissed = false;
  let boundEvents = false;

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

  function getSavedStopIndex() {
    const core = window.AtlasCore;
    if (!core) return 0;
    const raw = core.safeStorageGet(window.localStorage, LAST_STOP_KEY, "0");
    const parsed = Number.parseInt(raw, 10);
    return Number.isFinite(parsed) && parsed > 0 ? parsed : 0;
  }

  function saveLastStopIndex(idx) {
    const core = window.AtlasCore;
    if (!core) return;
    if (Number.isFinite(idx) && idx > 0) {
      core.safeStorageSet(window.localStorage, LAST_STOP_KEY, String(idx));
    }
  }

  function renderJourneyView() {
    const container = document.getElementById("view-hanh-trinh");
    const app = getApp();
    const core = window.AtlasCore;
    if (!container || !app || !core) return;

    const st = app.getState();
    const data = core.getAtlasData(window);
    const orderedBattles = core.sortBattlesChronologically(data.battles);
    const stages = core.bucketBattlesByPeriod(data.battles);
    const allMartyrs = app.getAllMartyrsFlat();
    const letterMartyrs = allMartyrs.filter((m) => m.hasLetter && m.letter);
    const track = st.journeyTrack || "stops";
    const totalMedia = data.maps.length + data.videos.length + data.photos.length;

    const maxStopIdx = Math.max(0, orderedBattles.length - 1);
    const currentIdx = Math.min(maxStopIdx, Math.max(0, Number(st.journeyStopIndex) || 0));
    if (st.journeyStopIndex !== currentIdx) {
      st.journeyStopIndex = currentIdx;
    }

    const savedIdx = getSavedStopIndex();
    const showResumeBanner =
      !resumeBannerDismissed &&
      track === "stops" &&
      currentIdx === 0 &&
      savedIdx > 0 &&
      savedIdx < orderedBattles.length;
    const savedBattle = showResumeBanner ? orderedBattles[savedIdx] : null;

    if (track === "stops" && currentIdx > 0) {
      saveLastStopIndex(currentIdx);
    }

    container.innerHTML = `
      <div class="journey-shell">
        <header class="journey-top-bar">
          <div>
            <div class="journey-kicker">Hành trình sử liệu 1954–1975</div>
            <h2 class="journey-page-title">Từng chặng chiến dịch, Bút tích &amp; Kho Tư liệu</h2>
          </div>

          <div class="journey-track-tabs" role="tablist" aria-label="Phân mục Hành trình">
            <button type="button" role="tab" aria-selected="${track === "stops" ? "true" : "false"}" class="journey-track-btn tap-target ${track === "stops" ? "is-active" : ""}" data-action="set-track" data-track="stops">
              Từng chặng <span class="font-mono-num">(${orderedBattles.length})</span>
            </button>
            <button type="button" role="tab" aria-selected="${track === "stories" ? "true" : "false"}" class="journey-track-btn tap-target ${track === "stories" ? "is-active" : ""}" data-action="set-track" data-track="stories">
              Mạch chuyện &amp; Thư <span class="font-mono-num">(${letterMartyrs.length + data.families.length})</span>
            </button>
            <button type="button" role="tab" aria-selected="${track === "media" ? "true" : "false"}" class="journey-track-btn tap-target ${track === "media" ? "is-active" : ""}" data-action="set-track" data-track="media">
              Kho Bản đồ, Ảnh &amp; Phim <span class="font-mono-num">(${totalMedia})</span>
            </button>
          </div>
        </header>

        ${
          showResumeBanner && savedBattle
            ? `<div class="journey-resume-banner" role="status">
                <span>Bạn đang đọc dở <strong>Chặng ${savedIdx + 1}: ${escapeHtml(savedBattle.name)}</strong> (${escapeHtml(savedBattle.dateText || "")}).</span>
                <div class="journey-resume-actions">
                  <button type="button" class="cf-btn tap-target" data-action="goto-stop" data-stop-index="${savedIdx}">Tiếp tục chặng ${savedIdx + 1} →</button>
                  <button type="button" class="cf-btn tap-target" data-action="dismiss-resume" aria-label="Ẩn gợi ý đọc tiếp">Bỏ qua</button>
                </div>
              </div>`
            : ""
        }

        <div id="journey-track-body">
          ${
            track === "stops"
              ? renderStopsTrack(orderedBattles, stages, currentIdx, app, core)
              : track === "stories"
              ? renderStoriesTrack(letterMartyrs, data.families, app)
              : renderMediaTrack(data, st, app)
          }
        </div>
      </div>
    `;

    bindJourneyEvents(container);
  }

  function renderStopsTrack(orderedBattles, stages, currentIdx, app, core) {
    if (!orderedBattles.length) {
      return `
        <div class="journey-empty-card">
          <p>Chưa có chiến dịch nào trong dữ liệu hiện tại.</p>
          <button type="button" class="cf-btn tap-target" data-action="open-map-all">Mở toàn bộ bản đồ</button>
        </div>
      `;
    }

    const battle = orderedBattles[currentIdx];
    const normPeriod = core.normalizePeriodId(battle.periodId);
    const activeStage = stages.find((s) => s.id === normPeriod) || stages[0];
    const media = app.getMediaForBattle(battle.id);
    const martyrs = Array.isArray(battle.martyrs) ? battle.martyrs : [];
    const letters = martyrs.filter((m) => m.hasLetter && m.letter);
    const total = orderedBattles.length;
    const prevIdx = currentIdx > 0 ? currentIdx - 1 : null;
    const nextIdx = currentIdx < total - 1 ? currentIdx + 1 : null;
    const prevBattle = prevIdx !== null ? orderedBattles[prevIdx] : null;
    const nextBattle = nextIdx !== null ? orderedBattles[nextIdx] : null;

    return `
      <!-- 5-Act Proportional Rail (min-width 44px enforced on phone so Act 1 stays tappable) -->
      <nav class="journey-act-rail" aria-label="Năm chặng lịch sử 1954–1975">
        ${stages
          .map((st) => {
            const isActive = st.id === activeStage.id;
            const weight = Math.max(1, st.battleCount);
            return `
            <button
              type="button"
              class="journey-act-seg ${isActive ? "is-active" : ""}"
              style="--act-color: var(${st.actVar}); --act-weight: ${weight};"
              aria-current="${isActive ? "step" : "false"}"
              data-action="goto-stop"
              data-stop-index="${st.firstStopIndex}"
            >
              <span class="journey-act-num font-mono-num">${st.num}</span>
              <span class="journey-act-years font-mono-num">${escapeHtml(st.years)}</span>
              <span class="journey-act-name">${escapeHtml(st.title)}</span>
              <span class="journey-act-count font-mono-num">${st.battleCount}</span>
            </button>
          `;
          })
          .join("")}
      </nav>
      <div class="journey-act-mobile-caption">
        <span class="font-mono-num" style="color: var(${activeStage.actVar});">Chặng ${activeStage.num} · ${escapeHtml(activeStage.years)}</span>
        <span>${escapeHtml(activeStage.title)}</span>
      </div>

      <!-- Active Stop Folio -->
      <article class="journey-folio" style="--active-act: var(${activeStage.actVar});">
        <div class="journey-folio-head">
          <div class="journey-folio-meta">
            <span class="journey-stop-counter font-mono-num">Điểm dừng ${currentIdx + 1} / ${total}</span>
            <span class="journey-act-badge" style="--act-color: var(${activeStage.actVar});">${escapeHtml(activeStage.years)} · ${escapeHtml(activeStage.title)}</span>
            <span class="expert-only font-mono-num journey-expert-id">ID: ${escapeHtml(battle.id)} · ${battle.coordinates ? `${battle.coordinates.lat}, ${battle.coordinates.lng}` : "Chưa rõ tọa độ"}</span>
          </div>

          <h3 class="journey-folio-title">${escapeHtml(battle.name)}</h3>
          <div class="journey-folio-sub">
            <span class="font-mono-num">${escapeHtml(battle.dateText || "Chưa rõ thời gian")}</span>
            <span aria-hidden="true">·</span>
            <span>${escapeHtml(battle.locationName || "Chưa rõ địa bàn")}</span>
          </div>

          <div class="journey-folio-head-actions">
            <a href="#/ban-do/${encodeURIComponent(battle.id)}/tong-quan" class="cf-btn tap-target">
              Xem trên Bản đồ chiến trường →
            </a>
            <div class="journey-step-controls">
              <button type="button" class="cf-btn tap-target" ${prevIdx === null ? "disabled" : ""} data-action="goto-stop" data-stop-index="${prevIdx ?? 0}" aria-label="Chiến dịch trước">
                ← Trước
              </button>
              <button type="button" class="cf-btn tap-target" ${nextIdx === null ? "disabled" : ""} data-action="goto-stop" data-stop-index="${nextIdx ?? total - 1}" aria-label="Chiến dịch tiếp theo">
                Tiếp →
              </button>
            </div>
          </div>
        </div>

        <div class="journey-folio-grid">
          <!-- Left narrative column -->
          <div class="journey-folio-narrative">
            <p class="journey-folio-summary">${escapeHtml(battle.summary || "")}</p>

            ${
              battle.significance
                ? `<div class="journey-significance">
                    <div class="journey-subhead">Ý nghĩa chiến lược</div>
                    <p>${escapeHtml(battle.significance)}</p>
                  </div>`
                : ""
            }

            ${
              battle.tacticalHighlights && battle.tacticalHighlights.length
                ? `<div class="journey-highlights">
                    <div class="journey-subhead">Mốc diễn biến chính</div>
                    <ul class="journey-highlights-list">
                      ${battle.tacticalHighlights
                        .map((item) => {
                          if (item && typeof item === "object") {
                            return `<li><strong>${escapeHtml(item.date ? `${item.date} — ` : "")}${escapeHtml(item.title || "")}:</strong> ${escapeHtml(item.desc || "")}</li>`;
                          }
                          return `<li>${escapeHtml(item)}</li>`;
                        })
                        .join("")}
                    </ul>
                  </div>`
                : ""
            }

            <div class="journey-source-line">
              <span>Nguồn chính:</span>
              ${
                battle.sourceUrl
                  ? `<a href="${escapeHtml(battle.sourceUrl)}" target="_blank" rel="noopener">${escapeHtml(battle.sourceName || battle.sourceUrl)}</a>`
                  : `<span>${escapeHtml(battle.sourceName || "Chưa rõ")}</span>`
              }
            </div>

            <div class="expert-only journey-expert-box">
              <div class="journey-subhead">Đối chiếu nguồn &amp; chỉ mục lưu trữ</div>
              <div class="journey-expert-grid font-mono-num">
                <span>periodId: ${escapeHtml(battle.periodId || "Chưa rõ")}</span>
                <span>Liệt sĩ gắn kết: ${martyrs.length}</span>
                <span>Bản đồ: ${media.maps.length} · Phim: ${media.videos.length} · Ảnh: ${media.photos.length}</span>
              </div>
            </div>
          </div>

          <!-- Right visual & archival proof column -->
          <div class="journey-folio-plates">
            ${
              media.maps.length > 0
                ? `<div class="journey-plate-group">
                    <div class="journey-subhead">Bản đồ chiến thuật (${media.maps.length})</div>
                    ${media.maps.slice(0, 2).map((mp) => app.renderMapPlateCard(mp, battle.id)).join("")}
                  </div>`
                : ""
            }
            ${
              media.videos.length > 0
                ? `<div class="journey-plate-group">
                    <div class="journey-subhead">Phim tài liệu đối chiếu (${media.videos.length})</div>
                    ${media.videos.slice(0, 2).map((vd) => app.renderVideoAvCard(vd)).join("")}
                  </div>`
                : ""
            }
            ${
              media.photos.length > 0
                ? `<div class="journey-plate-group">
                    <div class="journey-subhead">Ảnh tư liệu &amp; di tích (${media.photos.length})</div>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                      ${media.photos.slice(0, 4).map((gl) => app.renderPhotoGalleryCard(gl, battle.id)).join("")}
                    </div>
                  </div>`
                : ""
            }
            ${
              media.maps.length === 0 && media.videos.length === 0 && media.photos.length === 0
                ? `<div class="journey-plate-empty">
                    <div class="journey-subhead">Vị trí địa lý trên Atlas</div>
                    <p class="text-sm text-[var(--muted-foreground)]">Chiến dịch này được đánh dấu tọa độ trực tiếp trên bản đồ địa hình 1:10m.</p>
                    <a href="#/ban-do/${encodeURIComponent(battle.id)}/tong-quan" class="cf-btn tap-target mt-2">Mở tọa độ trên Bản đồ →</a>
                  </div>`
                : ""
            }
          </div>
        </div>

        ${
          letters.length > 0
            ? `<div class="journey-letters-band">
                <div class="journey-subhead">Bút tích thời chiến tại chiến dịch này (${letters.length})</div>
                <div class="journey-letters-grid">
                  ${letters
                    .map(
                      (m) => `
                    <div class="journey-letter-card">
                      ${app.renderLetterBlock(m.letter, { preview: true, martyrId: m.id })}
                      <div class="journey-letter-author">
                        <a href="#/liet-si/${encodeURIComponent(m.id)}">${escapeHtml(m.fullName)}</a>
                        <span class="font-mono-num">${escapeHtml(app.formatLifeYears(m))}</span>
                      </div>
                    </div>
                  `
                    )
                    .join("")}
                </div>
              </div>`
            : ""
        }

        ${
          martyrs.length > 0
            ? `<div class="journey-martyrs-band">
                <div class="journey-martyrs-head">
                  <div class="journey-subhead">Liệt sĩ gắn với chiến dịch này (${martyrs.length})</div>
                  <a href="#/ban-do/${encodeURIComponent(battle.id)}/liet-si" class="text-sm text-[var(--accent)] underline">Xem đầy đủ trên Bản đồ →</a>
                </div>
                <ul class="journey-martyr-list">
                  ${martyrs
                    .slice(0, 12)
                    .map((m) => {
                      const badge = app.formatVerificationBadge(m);
                      return `
                      <li>
                        <a href="#/liet-si/${encodeURIComponent(m.id)}" class="journey-martyr-item">
                          <span class="journey-martyr-name">${escapeHtml(m.fullName)}</span>
                          <span class="journey-martyr-meta font-mono-num">${escapeHtml(app.formatLifeYears(m))}</span>
                          <span class="journey-martyr-sub">${escapeHtml(m.hometown || "Chưa rõ")} · ${escapeHtml(m.unit || "Chưa rõ")}</span>
                          <span class="${badge.badgeClass}">${escapeHtml(badge.shortText)}</span>
                        </a>
                      </li>
                    `;
                    })
                    .join("")}
                </ul>
              </div>`
            : ""
        }

        <!-- Stop-by-Stop Footer Navigation -->
        <nav class="journey-stop-footer" aria-label="Chuyển chiến dịch trước hoặc sau">
          ${
            prevBattle
              ? `<button type="button" class="journey-footer-nav tap-target" data-action="goto-stop" data-stop-index="${prevIdx}">
                  <span class="journey-footer-dir">← Chặng trước (${prevIdx + 1}/${total})</span>
                  <span class="journey-footer-name">${escapeHtml(prevBattle.name)}</span>
                </button>`
              : `<span></span>`
          }
          ${
            nextBattle
              ? `<button type="button" class="journey-footer-nav is-next tap-target" data-action="goto-stop" data-stop-index="${nextIdx}">
                  <span class="journey-footer-dir">Chặng tiếp theo (${nextIdx + 1}/${total}) →</span>
                  <span class="journey-footer-name">${escapeHtml(nextBattle.name)}</span>
                </button>`
              : `<span></span>`
          }
        </nav>
      </article>

      <!-- Quick Chronological Index Disclosure -->
      <details class="memorial-disclosure bg-[var(--card)] border border-[var(--border)] rounded-[10px]">
        <summary>Mục lục đầy đủ ${total} chiến dịch theo trình tự thời gian (1954–1975)</summary>
        <div class="journey-index-grid p-4 border-t border-[var(--border)]">
          ${orderedBattles
            .map(
              (b, idx) => `
            <button type="button" class="journey-index-btn ${idx === currentIdx ? "is-current" : ""}" data-action="goto-stop" data-stop-index="${idx}">
              <span class="font-mono-num journey-index-num">${String(idx + 1).padStart(2, "0")}</span>
              <span class="journey-index-text">
                <strong>${escapeHtml(b.name)}</strong>
                <span class="font-mono-num">${escapeHtml(b.dateText || "")}</span>
              </span>
            </button>
          `
            )
            .join("")}
        </div>
      </details>

      <!-- Sticky Mobile Bottom Thumb Bar (< 768px) -->
      <div class="journey-mobile-bar" role="navigation" aria-label="Điều hướng chặng trên điện thoại">
        <button type="button" class="journey-mobile-btn tap-target" ${prevIdx === null ? "disabled" : ""} data-action="goto-stop" data-stop-index="${prevIdx ?? 0}">
          ← Trước
        </button>
        <span class="journey-mobile-pos font-mono-num">Chặng ${currentIdx + 1} / ${total}</span>
        <button type="button" class="journey-mobile-btn tap-target" ${nextIdx === null ? "disabled" : ""} data-action="goto-stop" data-stop-index="${nextIdx ?? total - 1}">
          Tiếp →
        </button>
      </div>
    `;
  }

  function renderStoriesTrack(letterMartyrs, families, app) {
    return `
      <div class="journey-stories-wrap">
        <!-- Collector's Deck: 16 Verbatim Wartime Letters & Diaries -->
        <section class="journey-stories-section" aria-labelledby="stories-letters-heading">
          <div class="journey-stories-head">
            <div>
              <div class="journey-kicker">Bút tích nguyên văn · Nguyên tắc trung thực [3C]</div>
              <h3 id="stories-letters-heading" class="journey-section-title">Thư thời chiến, Nhật ký &amp; Thơ (${letterMartyrs.length} tư liệu)</h3>
            </div>
            <p class="text-sm text-[var(--muted-foreground)] max-w-[56ch]">
              Tiêu đề tạo từ dữ liệu thực tế; ghi rõ Toàn văn hoặc Trích, kèm trạng thái đối chiếu bản gốc và nguồn lưu trữ.
            </p>
          </div>

          <div class="journey-letters-deck">
            ${letterMartyrs
              .map(
                (m) => `
              <article class="journey-story-card">
                <div class="journey-story-card-top">
                  <div>
                    <a href="#/liet-si/${encodeURIComponent(m.id)}" class="journey-story-name">${escapeHtml(m.fullName)}</a>
                    <div class="text-sm text-[var(--muted-foreground)]">
                      <span class="font-mono-num">${escapeHtml(app.formatLifeYears(m))}</span> · ${escapeHtml(m.battleName || "")}
                    </div>
                  </div>
                  <a href="#/liet-si/${encodeURIComponent(m.id)}" class="cf-btn tap-target shrink-0">Mở hồ sơ →</a>
                </div>
                <div class="journey-story-letter-body">
                  ${app.renderLetterBlock(m.letter, { preview: true, martyrId: m.id })}
                </div>
              </article>
            `
              )
              .join("")}
          </div>
        </section>

        <!-- 21 Multi-Martyr Bà Mẹ VNAH Families -->
        <section class="journey-stories-section" aria-labelledby="stories-families-heading">
          <div class="journey-stories-head">
            <div>
              <div class="journey-kicker">Ký ức gia đình &amp; Mẹ Việt Nam Anh hùng</div>
              <h3 id="stories-families-heading" class="journey-section-title">Đại gia đình nhiều Liệt sĩ (${families.length} gia đình)</h3>
            </div>
            <a href="#/liet-si?cat=families" class="cf-btn tap-target">Lọc toàn bộ trong Danh bạ →</a>
          </div>

          <div class="journey-families-grid">
            ${families
              .map(
                (f) => `
              <article class="family-card">
                <div class="flex flex-wrap items-baseline justify-between gap-2">
                  <h4 class="font-serif-archival text-lg font-semibold text-[var(--foreground)] m-0">${escapeHtml(f.family_name || "")}</h4>
                  <span class="badge-family font-mono-num">${escapeHtml(String(f.total_martyrs_in_family || ""))} liệt sĩ</span>
                </div>
                ${
                  f.matriarch_patriarch
                    ? `<div class="text-sm text-[var(--accent)] font-medium">${escapeHtml(f.matriarch_patriarch)}</div>`
                    : ""
                }
                <div class="text-sm text-[var(--muted-foreground)]">${escapeHtml(f.hometown || f.province || "Chưa rõ")}</div>
                <p class="text-sm text-[var(--foreground)] leading-relaxed m-0">${escapeHtml(f.summary || "")}</p>
                <div class="pt-1 mt-auto">
                  <a href="#/liet-si?fam=${encodeURIComponent(f.id)}" class="text-sm font-medium text-[var(--accent)] underline underline-offset-2">
                    Xem các Liệt sĩ của gia đình này →
                  </a>
                </div>
              </article>
            `
              )
              .join("")}
          </div>
        </section>
      </div>
    `;
  }

  function renderMediaTrack(data, st, app) {
    const reg = st.mediaHubRegion || "all";
    const tab = st.mediaHubTab || "maps";
    const matchReg = (item) =>
      reg === "all"
        ? true
        : reg === "quang-nam-da-nang"
        ? item.region_tag === "quang-nam-da-nang"
        : item.region_tag !== "quang-nam-da-nang";

    const filteredMaps = data.maps.filter(matchReg);
    const filteredVideos = data.videos.filter(matchReg);
    const filteredPhotos = data.photos.filter(matchReg);

    let gridHtml = "";
    if (tab === "maps") {
      gridHtml = filteredMaps.length
        ? `<div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">${filteredMaps
            .map((mp) => app.renderMapPlateCard(mp, mp.battle_id || null))
            .join("")}</div>`
        : `<p class="p-4 text-sm text-[var(--muted-foreground)]">Không có bản đồ khớp vùng lọc hiện tại.</p>`;
    } else if (tab === "videos") {
      gridHtml = filteredVideos.length
        ? `<div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">${filteredVideos
            .map((vd) => app.renderVideoAvCard(vd))
            .join("")}</div>`
        : `<p class="p-4 text-sm text-[var(--muted-foreground)]">Không có phim tài liệu khớp vùng lọc hiện tại.</p>`;
    } else {
      gridHtml = filteredPhotos.length
        ? `<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">${filteredPhotos
            .map((gl) => app.renderPhotoGalleryCard(gl, gl.battle_id || null))
            .join("")}</div>`
        : `<p class="p-4 text-sm text-[var(--muted-foreground)]">Không có ảnh tư liệu khớp vùng lọc hiện tại.</p>`;
    }

    return `
      <section id="atlas-multimedia-hub" class="journey-media-shell" aria-labelledby="multimedia-hub-heading">
        <div class="flex flex-wrap items-start justify-between gap-3 border-b border-[var(--border)] pb-3.5">
          <div>
            <div class="journey-kicker">Tư liệu trực quan đa phương tiện · Đối chiếu sử liệu gốc</div>
            <h3 id="multimedia-hub-heading" class="journey-section-title mt-0.5">
              Kho Bản đồ Chiến thuật (${data.maps.length}), Phim Tài liệu (${data.videos.length}) &amp; Ảnh Lịch sử (${data.photos.length})
            </h3>
            <p class="text-sm text-[var(--muted-foreground)] mt-0.5">
              Nhấp vào bản đồ hoặc ảnh tư liệu để mở hộp soi chi tiết (phím mũi tên trái/phải); nhấp vào phim tài liệu để xem hoặc mở kênh chính thống.
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-1.5" role="group" aria-label="Lọc vùng tư liệu">
            <button type="button" class="cf-btn tap-target" aria-pressed="${reg === "all" ? "true" : "false"}" data-action="media-region" data-region="all">Tất cả vùng</button>
            <button type="button" class="cf-btn tap-target" aria-pressed="${reg === "quang-nam-da-nang" ? "true" : "false"}" data-action="media-region" data-region="quang-nam-da-nang">Quảng Nam – Đà Nẵng</button>
            <button type="button" class="cf-btn tap-target" aria-pressed="${reg === "national" ? "true" : "false"}" data-action="media-region" data-region="national">Mặt trận khác</button>
          </div>
        </div>

        <div class="flex flex-wrap items-center gap-2" role="group" aria-label="Loại hình tư liệu">
          <button type="button" class="cf-btn tap-target" aria-pressed="${tab === "maps" ? "true" : "false"}" data-action="media-tab" data-tab="maps">Bản đồ chiến thuật &amp; địa hình (${filteredMaps.length})</button>
          <button type="button" class="cf-btn tap-target" aria-pressed="${tab === "videos" ? "true" : "false"}" data-action="media-tab" data-tab="videos">Phim tài liệu &amp; phóng sự (${filteredVideos.length})</button>
          <button type="button" class="cf-btn tap-target" aria-pressed="${tab === "photos" ? "true" : "false"}" data-action="media-tab" data-tab="photos">Kho ảnh chiến trường &amp; di tích (${filteredPhotos.length})</button>
        </div>

        <div id="multimedia-hub-body">${gridHtml}</div>
      </section>
    `;
  }

  function bindJourneyEvents(container) {
    if (boundEvents) return;
    boundEvents = true;

    container.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-action]");
      if (!btn) return;
      const app = getApp();
      if (!app) return;
      const st = app.getState();
      const action = btn.dataset.action;

      if (action === "set-track") {
        e.preventDefault();
        st.journeyTrack = btn.dataset.track || "stops";
        app.syncHashFromState();
        renderJourneyView();
        return;
      }

      if (action === "goto-stop") {
        e.preventDefault();
        const idx = Number.parseInt(btn.dataset.stopIndex || "0", 10) || 0;
        st.journeyTrack = "stops";
        st.journeyStopIndex = idx;
        saveLastStopIndex(idx);
        app.syncHashFromState();
        renderJourneyView();
        container.scrollIntoView({ behavior: "auto", block: "start" });
        return;
      }

      if (action === "dismiss-resume") {
        e.preventDefault();
        resumeBannerDismissed = true;
        renderJourneyView();
        return;
      }

      if (action === "media-region") {
        e.preventDefault();
        st.mediaHubRegion = btn.dataset.region || "all";
        app.syncHashFromState({ replace: true });
        renderJourneyView();
        return;
      }

      if (action === "media-tab") {
        e.preventDefault();
        st.mediaHubTab = btn.dataset.tab || "maps";
        app.syncHashFromState({ replace: true });
        renderJourneyView();
        return;
      }

      if (action === "open-map-all") {
        e.preventDefault();
        app.switchMainView("ban-do");
      }
    });

    // ArrowLeft / ArrowRight chronological stepping when #/hanh-trinh stops track is active
    document.addEventListener("keydown", (e) => {
      const app = getApp();
      const core = window.AtlasCore;
      if (!app || !core) return;
      const st = app.getState();
      if (st.activeMainView !== "hanh-trinh" || st.journeyTrack !== "stops") return;
      if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName || "")) return;
      if (document.querySelector("dialog[open]")) return;
      if (e.target && e.target.closest && e.target.closest('#view-tabs [role="tab"]')) return;

      const total = core.getAtlasData(window).battles.length;
      if (e.key === "ArrowRight" && st.journeyStopIndex < total - 1) {
        e.preventDefault();
        st.journeyStopIndex += 1;
        saveLastStopIndex(st.journeyStopIndex);
        app.syncHashFromState();
        renderJourneyView();
      } else if (e.key === "ArrowLeft" && st.journeyStopIndex > 0) {
        e.preventDefault();
        st.journeyStopIndex -= 1;
        saveLastStopIndex(st.journeyStopIndex);
        app.syncHashFromState();
        renderJourneyView();
      }
    });
  }

  window.AtlasJourney = {
    render: renderJourneyView
  };
})();

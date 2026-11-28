/**
 * Ký Ức Việt Nam Atlas v2 — Pure Core Module (UMD: browser window.AtlasCore + Node module.exports)
 * Owns canonical data access, 5-stage period bucketing, URLSearchParams hash routing,
 * full-dataset sorting & pagination, and safe storage helpers with zero DOM side effects.
 */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.AtlasCore = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const CANONICAL_VIEWS = [
    "trang-chu",
    "ban-do",
    "hanh-trinh",
    "liet-si",
    "phien-hieu",
    "500-ngay-dem"
  ];

  const SUBTAB_SLUGS = {
    overview: "tong-quan",
    forces: "luc-luong",
    martyrs: "liet-si",
    sources: "nguon"
  };

  const SLUG_SUBTABS = Object.fromEntries(
    Object.entries(SUBTAB_SLUGS).map(([k, v]) => [v, k])
  );

  // Bound 1:1 to canonical periodId values in data/battles_and_martyrs.js (sum === 47 battles)
  const CANONICAL_STAGES = [
    {
      id: "P1_1954_1960",
      num: "01",
      years: "1954–1960",
      title: "Đồng Khởi",
      actVar: "--act-1",
      turningPoint:
        "Đấu tranh chính trị kết hợp vũ trang tự vệ sau Hiệp định Genève, bùng nổ cao trào Đồng Khởi từ Trà Bồng, Tua Hai đến Bến Tre (1959–1960)."
    },
    {
      id: "P2_1961_1965",
      num: "02",
      years: "1961–1965",
      title: "Chiến tranh Đặc biệt",
      actVar: "--act-2",
      turningPoint:
        "Đánh bại chiến thuật 'Trực thăng vận', 'Thiết xa vận' và 'Ấp chiến lược' qua Ấp Bắc, Bình Giã, Ba Gia, Đồng Xoài và mở đầu chống chiến tranh phá hoại miền Bắc."
    },
    {
      id: "P3_1965_1968",
      num: "03",
      years: "1965–1968",
      title: "Chiến tranh Cục bộ & Tết Mậu Thân",
      actVar: "--act-3",
      turningPoint:
        "Đương đầu trực tiếp quân viễn chinh Mỹ từ Núi Thành, Vạn Tường, Ia Đrăng đến Khe Sanh, Ngã ba Đồng Lộc và Tổng tiến công Tết Mậu Thân 1968."
    },
    {
      id: "P4_1969_1973",
      num: "04",
      years: "1969–01/1973",
      title: "Việt Nam hóa chiến tranh & Hiệp định Paris",
      actVar: "--act-4",
      turningPoint:
        "Đường 9 – Nam Lào 1971, 81 ngày đêm Thành cổ Quảng Trị 1972 và 12 ngày đêm 'Điện Biên Phủ trên không' buộc Mỹ ký Hiệp định Paris ngày 27/01/1973."
    },
    {
      id: "P5_1973_1975",
      num: "05",
      years: "01/1973–30/04/1975",
      title: "Tổng tiến công & Nổi dậy Mùa Xuân 1975",
      actVar: "--act-5",
      turningPoint:
        "Từ Thượng Đức, Phước Long mở màn tới Buôn Ma Thuột, giải phóng Huế – Đà Nẵng, phòng tuyến Xuân Lộc và Chiến dịch Hồ Chí Minh lịch sử thống nhất đất nước."
    }
  ];

  const VI_COLLATOR =
    typeof Intl !== "undefined" && typeof Intl.Collator === "function"
      ? new Intl.Collator("vi", { sensitivity: "base", numeric: true })
      : { compare: (a, b) => String(a || "").localeCompare(String(b || "")) };

  function normalizePeriodId(periodId) {
    if (!periodId) return "P3_1965_1968";
    if (periodId === "P4_1969_1972") return "P4_1969_1973";
    return periodId;
  }

  function safeStorageGet(storage, key, fallback = null) {
    if (!storage || typeof storage.getItem !== "function") return fallback;
    try {
      const val = storage.getItem(key);
      return val === null || val === undefined ? fallback : val;
    } catch (_) {
      return fallback;
    }
  }

  function safeStorageSet(storage, key, value) {
    if (!storage || typeof storage.setItem !== "function") return false;
    try {
      storage.setItem(key, String(value));
      return true;
    } catch (_) {
      return false;
    }
  }

  function safeStorageRemove(storage, key) {
    if (!storage || typeof storage.removeItem !== "function") return false;
    try {
      storage.removeItem(key);
      return true;
    } catch (_) {
      return false;
    }
  }

  // Canonical single-source dataset accessor (eliminates FAMILIES_LIST vs MARTYR_FAMILIES_DATA drift)
  function getAtlasData(rootObj) {
    const r = rootObj || (typeof globalThis !== "undefined" ? globalThis : {});
    const battles = Array.isArray(r.VIETNAM_WAR_BATTLES)
      ? r.VIETNAM_WAR_BATTLES
      : Array.isArray(r.BATTLES_DATA)
      ? r.BATTLES_DATA
      : [];
    const families = Array.isArray(r.MARTYR_FAMILIES_LIST)
      ? r.MARTYR_FAMILIES_LIST
      : Array.isArray(r.MARTYR_FAMILIES_DATA)
      ? r.MARTYR_FAMILIES_DATA
      : [];
    const links = Array.isArray(r.MARTYR_LINKS_LIST)
      ? r.MARTYR_LINKS_LIST
      : Array.isArray(r.MARTYR_LINKS_DATA)
      ? r.MARTYR_LINKS_DATA
      : [];
    const cemeteries = Array.isArray(r.CEMETERIES_LIST)
      ? r.CEMETERIES_LIST
      : Array.isArray(r.CEMETERIES_DATA)
      ? r.CEMETERIES_DATA
      : [];
    const units = Array.isArray(r.UNIT_DECODER_DICTIONARY)
      ? r.UNIT_DECODER_DICTIONARY
      : Array.isArray(r.UNIT_AUTHORITY_DICT)
      ? r.UNIT_AUTHORITY_DICT
      : [];
    const awards = Array.isArray(r.AWARDS_LIST)
      ? r.AWARDS_LIST
      : Array.isArray(r.AWARDS_CATALOG)
      ? r.AWARDS_CATALOG
      : [];
    const maps = Array.isArray(r.MAPS_LIST)
      ? r.MAPS_LIST
      : Array.isArray(r.MAPS_CATALOG_DATA)
      ? r.MAPS_CATALOG_DATA
      : [];
    const videos = Array.isArray(r.VIDEOS_LIST)
      ? r.VIDEOS_LIST
      : Array.isArray(r.MEDIA_VIDEOS_DATA)
      ? r.MEDIA_VIDEOS_DATA
      : [];
    const photos = Array.isArray(r.GALLERY_LIST)
      ? r.GALLERY_LIST
      : Array.isArray(r.MEDIA_GALLERY_DATA)
      ? r.MEDIA_GALLERY_DATA
      : [];
    const periods = Array.isArray(r.WAR_PERIODS) ? r.WAR_PERIODS : [];

    return {
      battles,
      families,
      links,
      cemeteries,
      units,
      awards,
      maps,
      videos,
      photos,
      periods
    };
  }

  function sortBattlesChronologically(battles) {
    return [...(battles || [])].sort((a, b) => {
      const ya = Number(a.year) || 0;
      const yb = Number(b.year) || 0;
      if (ya !== yb) return ya - yb;
      const da = String(a.startDate || a.dateSort || a.dateText || "");
      const db = String(b.startDate || b.dateSort || b.dateText || "");
      return da.localeCompare(db);
    });
  }

  function bucketBattlesByPeriod(battles) {
    const ordered = sortBattlesChronologically(battles);
    const byId = new Map(CANONICAL_STAGES.map((st) => [st.id, []]));

    ordered.forEach((b, globalIndex) => {
      const pid = normalizePeriodId(b.periodId);
      const bucket = byId.get(pid) || byId.get("P3_1965_1968");
      bucket.push({ ...b, journeyIndex: globalIndex });
    });

    return CANONICAL_STAGES.map((st) => {
      const list = byId.get(st.id) || [];
      let martyrCount = 0;
      let letterCount = 0;
      let featuredLetterMartyr = null;
      list.forEach((b) => {
        const ms = Array.isArray(b.martyrs) ? b.martyrs : [];
        martyrCount += ms.length;
        ms.forEach((m) => {
          if (m.hasLetter || (m.letter && m.letter.content)) {
            letterCount += 1;
            if (!featuredLetterMartyr) {
              featuredLetterMartyr = {
                id: m.id,
                fullName: m.fullName,
                battleId: b.id,
                battleName: b.name,
                letter: m.letter || null
              };
            }
          }
        });
      });

      return {
        ...st,
        battles: list,
        battleCount: list.length,
        martyrCount,
        letterCount,
        firstStopIndex: list.length > 0 ? list[0].journeyIndex : 0,
        featuredLetterMartyr
      };
    });
  }

  function safeDecode(segment) {
    try {
      return decodeURIComponent(segment);
    } catch (_) {
      return segment;
    }
  }

  function parsePositiveInt(raw, fallback) {
    if (raw === null || raw === undefined || raw === "") return fallback;
    const n = Number.parseInt(String(raw), 10);
    return Number.isFinite(n) && n >= 1 ? n : fallback;
  }

  function parseNonNegativeInt(raw, fallback) {
    if (raw === null || raw === undefined || raw === "") return fallback;
    const n = Number.parseInt(String(raw), 10);
    return Number.isFinite(n) && n >= 0 ? n : fallback;
  }

  function parseHashRoute(rawHash, opts = {}) {
    const hashStr = String(rawHash || "").trim();
    const withoutPrefix = hashStr.replace(/^#\/?/, "");
    const qIdx = withoutPrefix.indexOf("?");
    const pathPart = qIdx === -1 ? withoutPrefix : withoutPrefix.slice(0, qIdx);
    const queryPart = qIdx === -1 ? "" : withoutPrefix.slice(qIdx + 1);
    const params = new URLSearchParams(queryPart);
    const segments = pathPart.split("/").filter(Boolean).map(safeDecode);

    const root = (segments[0] || "").toLowerCase();
    const second = segments[1] || null;
    const third = segments[2] || null;
    const fourth = segments[3] || null;
    const battleExists =
      typeof opts.battleExists === "function" ? opts.battleExists : () => true;

    // 1. Martyr record overlay (#/liet-si/:id or legacy #/martyrs/:id)
    if ((root === "liet-si" || root === "martyrs") && second) {
      return {
        kind: "record",
        martyrId: second,
        view: "liet-si",
        legacy: root === "martyrs"
      };
    }

    // 2. Canonical Home (#/ or #/trang-chu or empty hash)
    if (root === "" || root === "trang-chu" || root === "home") {
      return {
        kind: "view",
        view: "trang-chu",
        legacy: root === "home"
      };
    }

    // 3. Map Workspace (#/ban-do + legacy #/map, #/battles/:id, #/nghia-trang, #/cemeteries, #/compare)
    if (root === "map") {
      return {
        kind: "view",
        view: "ban-do",
        selectedBattleId: null,
        focusedCemeteryId: null,
        battleSubTab: "overview",
        mapFullView: false,
        period: params.get("period") || null,
        focus: params.get("focus") || null,
        legacy: true
      };
    }

    if (root === "battles") {
      const validId = second && battleExists(second) ? second : null;
      return {
        kind: "view",
        view: "ban-do",
        selectedBattleId: validId,
        focusedCemeteryId: null,
        battleSubTab: "overview",
        mapFullView: false,
        legacy: true
      };
    }

    if (root === "compare") {
      return {
        kind: "view",
        view: "ban-do",
        selectedBattleId: opts.defaultCompareBattleId || "thanh-co-quang-tri-1972",
        focusedCemeteryId: null,
        battleSubTab: "sources",
        mapFullView: false,
        legacy: true
      };
    }

    if (root === "nghia-trang" || root === "cemeteries") {
      return {
        kind: "view",
        view: "ban-do",
        selectedBattleId: null,
        focusedCemeteryId: second || null,
        scrollToCemeteryList: !second,
        battleSubTab: "overview",
        mapFullView: false,
        legacy: true
      };
    }

    if (root === "ban-do") {
      let selectedBattleId = null;
      let focusedCemeteryId = null;
      let battleSubTab = "overview";
      let mapFullView = false;

      if (second === "nghia-trang" && third) {
        focusedCemeteryId = third;
        mapFullView = fourth === "ban-do";
      } else if (second && battleExists(second)) {
        selectedBattleId = second;
        if (third === "ban-do") {
          mapFullView = true;
        } else if (third && SLUG_SUBTABS[third]) {
          battleSubTab = SLUG_SUBTABS[third];
        }
      }

      return {
        kind: "view",
        view: "ban-do",
        selectedBattleId,
        focusedCemeteryId,
        battleSubTab,
        mapFullView,
        period: params.get("period") || null,
        focus: params.get("focus") || null,
        legacy: false
      };
    }

    // 4. Journey, Stories & Media (#/hanh-trinh + legacy #/letters)
    if (root === "letters") {
      return {
        kind: "view",
        view: "hanh-trinh",
        journeyTrack: "stories",
        journeyStopIndex: 0,
        mediaHubTab: "maps",
        mediaHubRegion: "all",
        legacy: true
      };
    }

    if (root === "hanh-trinh") {
      const rawTrack = (params.get("track") || "stops").toLowerCase();
      const journeyTrack =
        rawTrack === "letters" || rawTrack === "stories"
          ? "stories"
          : rawTrack === "media"
          ? "media"
          : "stops";
      const rawMediaTab = (params.get("mediaTab") || "maps").toLowerCase();
      const mediaHubTab = ["maps", "videos", "photos"].includes(rawMediaTab)
        ? rawMediaTab
        : "maps";
      const rawMediaReg = (params.get("mediaReg") || "all").toLowerCase();
      const mediaHubRegion = ["all", "quang-nam-da-nang", "national"].includes(
        rawMediaReg
      )
        ? rawMediaReg
        : "all";

      return {
        kind: "view",
        view: "hanh-trinh",
        journeyTrack,
        journeyStopIndex: parseNonNegativeInt(params.get("stop"), 0),
        mediaHubTab,
        mediaHubRegion,
        legacy: false
      };
    }

    // 5. Martyrs Roll (#/liet-si + legacy #/martyrs)
    if (root === "liet-si" || root === "martyrs") {
      const rawDir = (params.get("dir") || "asc").toLowerCase();
      const rawMode = (params.get("mode") || "table").toLowerCase();
      return {
        kind: "view",
        view: "liet-si",
        q: params.get("q") || "",
        page: parsePositiveInt(params.get("page"), 1),
        showAll: params.get("all") === "1" || params.get("all") === "true",
        sortKey: params.get("sort") || "",
        sortDir: rawDir === "desc" ? "desc" : "asc",
        cat: params.get("cat") || "all",
        fam: params.get("fam") || "ALL",
        unit: params.get("unit") || "ALL",
        cem: params.get("cem") || "ALL",
        aw: params.get("aw") || "ALL",
        prov: params.get("prov") || "ALL",
        mode: rawMode === "cards" ? "cards" : "table",
        legacy: root === "martyrs"
      };
    }

    // 6. Death-Notice Unit Decoder (#/phien-hieu + legacy #/lineage)
    if (root === "phien-hieu" || root === "lineage") {
      return {
        kind: "view",
        view: "phien-hieu",
        selectedUnitCode: second || null,
        legacy: root === "lineage"
      };
    }

    // 7. 500-Day Campaign Mission & Transparency Hub (#/500-ngay-dem)
    if (root === "500-ngay-dem" || root === "500-ngay") {
      return {
        kind: "view",
        view: "500-ngay-dem",
        legacy: root === "500-ngay"
      };
    }

    // Fallback to Home
    return {
      kind: "view",
      view: "trang-chu",
      legacy: false
    };
  }

  function buildHashFromState(st) {
    const view = st && st.activeMainView ? st.activeMainView : "trang-chu";

    if (view === "trang-chu") {
      return "#/";
    }

    if (view === "500-ngay-dem") {
      return "#/500-ngay-dem";
    }

    if (view === "phien-hieu") {
      return st.selectedUnitCode
        ? `#/phien-hieu/${encodeURIComponent(st.selectedUnitCode)}`
        : "#/phien-hieu";
    }

    if (view === "hanh-trinh") {
      const params = new URLSearchParams();
      const track = st.journeyTrack || "stops";
      if (track !== "stops") params.set("track", track);
      if (track === "stops" && Number(st.journeyStopIndex) > 0) {
        params.set("stop", String(Number(st.journeyStopIndex)));
      }
      if (track === "media") {
        if (st.mediaHubTab && st.mediaHubTab !== "maps") {
          params.set("mediaTab", st.mediaHubTab);
        }
        if (st.mediaHubRegion && st.mediaHubRegion !== "all") {
          params.set("mediaReg", st.mediaHubRegion);
        }
      }
      const qs = params.toString();
      return qs ? `#/hanh-trinh?${qs}` : "#/hanh-trinh";
    }

    if (view === "liet-si") {
      const params = new URLSearchParams();
      const q = (st.searchQuery || "").trim();
      if (q) params.set("q", q);
      if (st.martyrShowAll) {
        params.set("all", "1");
      } else if (Number(st.martyrPage) > 1) {
        params.set("page", String(Number(st.martyrPage)));
      }
      if (st.martyrSortKey) {
        params.set("sort", st.martyrSortKey);
        if (st.martyrSortDir === "desc") params.set("dir", "desc");
      }
      if (st.martyrListFilter && st.martyrListFilter !== "all") {
        params.set("cat", st.martyrListFilter);
      }
      if (st.martyrFamilyFilter && st.martyrFamilyFilter !== "ALL") {
        params.set("fam", st.martyrFamilyFilter);
      }
      if (st.martyrUnitFilter && st.martyrUnitFilter !== "ALL") {
        params.set("unit", st.martyrUnitFilter);
      }
      if (st.martyrCemeteryFilter && st.martyrCemeteryFilter !== "ALL") {
        params.set("cem", st.martyrCemeteryFilter);
      }
      if (st.martyrAwardFilter && st.martyrAwardFilter !== "ALL") {
        params.set("aw", st.martyrAwardFilter);
      }
      if (st.martyrProvinceFilter && st.martyrProvinceFilter !== "ALL") {
        params.set("prov", st.martyrProvinceFilter);
      }
      if (st.martyrDisplayMode === "cards") {
        params.set("mode", "cards");
      }
      const qs = params.toString();
      return qs ? `#/liet-si?${qs}` : "#/liet-si";
    }

    // Default: ban-do
    if (st.focusedCemeteryId) {
      return `#/ban-do/nghia-trang/${encodeURIComponent(st.focusedCemeteryId)}${
        st.mapFullView ? "/ban-do" : ""
      }`;
    }
    if (st.selectedBattleId) {
      if (st.mapFullView) {
        return `#/ban-do/${encodeURIComponent(st.selectedBattleId)}/ban-do`;
      }
      const slug = SUBTAB_SLUGS[st.battleSubTab] || "tong-quan";
      return `#/ban-do/${encodeURIComponent(st.selectedBattleId)}/${slug}`;
    }
    const params = new URLSearchParams();
    if (st.activePeriod && st.activePeriod !== "ALL") {
      params.set("period", st.activePeriod);
    }
    if (st.mapFocusMode && st.mapFocusMode !== "all") {
      params.set("focus", st.mapFocusMode);
    }
    const qs = params.toString();
    return qs ? `#/ban-do?${qs}` : "#/ban-do";
  }

  function extractDeathYearSortNum(m) {
    if (!m) return 9999;
    if (m.deathYear && Number.isFinite(Number(m.deathYear))) {
      return Number(m.deathYear);
    }
    const iso = String(m.deathDate || "");
    const y = Number.parseInt(iso.slice(0, 4), 10);
    return Number.isFinite(y) ? y : 9999;
  }

  function verificationRank(m) {
    const lv = (m && (m.verificationLevel || m.level)) || "";
    if (lv === "L4") return 1;
    if (lv === "L3") return 2;
    if (lv === "L2") return 3;
    return 4;
  }

  function compareMartyrs(a, b, sortKey, sortDir) {
    const factor = sortDir === "desc" ? -1 : 1;
    let cmp = 0;
    if (sortKey === "name") {
      cmp = VI_COLLATOR.compare(a.fullName || "", b.fullName || "");
    } else if (sortKey === "death") {
      const ya = extractDeathYearSortNum(a);
      const yb = extractDeathYearSortNum(b);
      cmp = ya !== yb ? ya - yb : String(a.deathDate || "9999").localeCompare(String(b.deathDate || "9999"));
    } else if (sortKey === "battle") {
      cmp = VI_COLLATOR.compare(a.battleName || "", b.battleName || "");
    } else if (sortKey === "home") {
      cmp = VI_COLLATOR.compare(
        a.homeProvince || a.hometown || "",
        b.homeProvince || b.hometown || ""
      );
    } else if (sortKey === "unit") {
      cmp = VI_COLLATOR.compare(a.unit || "", b.unit || "");
    } else if (sortKey === "verify") {
      cmp = verificationRank(a) - verificationRank(b);
    }
    if (cmp !== 0) return cmp * factor;
    return VI_COLLATOR.compare(a.fullName || "", b.fullName || "");
  }

  // Unified full-dataset sort BEFORE pagination slice (fixes cross-page DOM-only sort bug)
  function paginateAndSortMartyrs(records, opts = {}) {
    const list = Array.isArray(records) ? [...records] : [];
    const sortKey = opts.sortKey || "";
    const sortDir = opts.sortDir === "desc" ? "desc" : "asc";
    const pageSize = Math.max(1, Number(opts.pageSize) || 25);
    const showAll = Boolean(opts.showAll);

    if (sortKey) {
      list.sort((a, b) => compareMartyrs(a, b, sortKey, sortDir));
    }

    const total = list.length;
    if (total === 0) {
      return {
        items: [],
        allSorted: [],
        total: 0,
        page: 1,
        totalPages: 1,
        pageSize,
        startIndex: 0,
        endIndex: 0,
        showAll
      };
    }

    if (showAll) {
      return {
        items: list,
        allSorted: list,
        total,
        page: 1,
        totalPages: 1,
        pageSize,
        startIndex: 1,
        endIndex: total,
        showAll: true
      };
    }

    const totalPages = Math.max(1, Math.ceil(total / pageSize));
    const requestedPage = parsePositiveInt(opts.page, 1);
    const page = Math.min(totalPages, Math.max(1, requestedPage));
    const offset = (page - 1) * pageSize;
    const items = list.slice(offset, offset + pageSize);

    return {
      items,
      allSorted: list,
      total,
      page,
      totalPages,
      pageSize,
      startIndex: offset + 1,
      endIndex: offset + items.length,
      showAll: false
    };
  }

  return {
    CANONICAL_VIEWS,
    CANONICAL_STAGES,
    SUBTAB_SLUGS,
    SLUG_SUBTABS,
    normalizePeriodId,
    safeStorageGet,
    safeStorageSet,
    safeStorageRemove,
    getAtlasData,
    sortBattlesChronologically,
    bucketBattlesByPeriod,
    parseHashRoute,
    buildHashFromState,
    paginateAndSortMartyrs
  };
});

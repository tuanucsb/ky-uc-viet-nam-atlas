import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const AtlasCore = require("../js/atlas_core.js");

const dbPath = path.resolve(process.cwd(), "data/ky_uc_viet_nam_database.json");
const db = JSON.parse(fs.readFileSync(dbPath, "utf8"));

test("getAtlasData() resolves MARTYR_FAMILIES_DATA without returning 0 (regression guard for 0 gia đình bug)", () => {
  const mockGlobal = {
    BATTLES_DATA: db.battles,
    MARTYR_FAMILIES_DATA: db.martyr_families,
    MARTYR_LINKS_DATA: db.martyr_links,
    CEMETERIES_DATA: db.cemeteries,
    UNIT_AUTHORITY_DICT: db.units,
    AWARDS_CATALOG: db.awards_catalog,
    MAPS_CATALOG_DATA: db.maps_catalog,
    MEDIA_VIDEOS_DATA: db.media_videos,
    MEDIA_GALLERY_DATA: db.media_gallery
  };

  const data = AtlasCore.getAtlasData(mockGlobal);
  assert.equal(data.battles.length, 47);
  assert.equal(data.families.length, 21);
  assert.ok(data.links.length >= 1200, `Expected >= 1200 links, got ${data.links.length}`);
  assert.equal(data.cemeteries.length, 28);
  assert.equal(data.units.length, 36);
  assert.equal(data.maps.length, 31);
  assert.equal(data.videos.length, 42);
  assert.equal(data.photos.length, 55);
});

test("bucketBattlesByPeriod() maps all 47 battles 1:1 across 5 canonical stages with zero drops", () => {
  const stages = AtlasCore.bucketBattlesByPeriod(db.battles);
  assert.equal(stages.length, 5);
  assert.deepEqual(
    stages.map((s) => s.id),
    ["P1_1954_1960", "P2_1961_1965", "P3_1965_1968", "P4_1969_1973", "P5_1973_1975"]
  );
  const sum = stages.reduce((acc, s) => acc + s.battleCount, 0);
  assert.equal(sum, db.battles.length);
  assert.deepEqual(
    stages.map((s) => s.battleCount),
    [2, 10, 18, 10, 7]
  );
  // P4_1969_1972 legacy normalization
  assert.equal(AtlasCore.normalizePeriodId("P4_1969_1972"), "P4_1969_1973");
});

test("parseHashRoute() handles all 6 canonical routes + record overlay + 6 legacy redirects", () => {
  const battleIds = new Set(db.battles.map((b) => b.id));
  const opts = { battleExists: (id) => battleIds.has(id) };

  // Canonical views
  assert.equal(AtlasCore.parseHashRoute("", opts).view, "trang-chu");
  assert.equal(AtlasCore.parseHashRoute("#/", opts).view, "trang-chu");
  assert.equal(AtlasCore.parseHashRoute("#/ban-do", opts).view, "ban-do");
  assert.equal(AtlasCore.parseHashRoute("#/hanh-trinh", opts).view, "hanh-trinh");
  assert.equal(AtlasCore.parseHashRoute("#/liet-si", opts).view, "liet-si");
  assert.equal(AtlasCore.parseHashRoute("#/phien-hieu/F325", opts).selectedUnitCode, "F325");
  assert.equal(AtlasCore.parseHashRoute("#/500-ngay-dem", opts).view, "500-ngay-dem");

  // Record overlay
  const rec = AtlasCore.parseHashRoute("#/liet-si/ls-le-van-huynh-1972", opts);
  assert.equal(rec.kind, "record");
  assert.equal(rec.martyrId, "ls-le-van-huynh-1972");

  // All 6 legacy redirects (CRITICAL REGRESSION GUARD)
  assert.equal(AtlasCore.parseHashRoute("#/map", opts).view, "ban-do");
  const legacyBattle = AtlasCore.parseHashRoute("#/battles/thanh-co-quang-tri-1972", opts);
  assert.equal(legacyBattle.view, "ban-do");
  assert.equal(legacyBattle.selectedBattleId, "thanh-co-quang-tri-1972");
  assert.equal(AtlasCore.parseHashRoute("#/martyrs", opts).view, "liet-si");
  const legacyLetters = AtlasCore.parseHashRoute("#/letters", opts);
  assert.equal(legacyLetters.view, "hanh-trinh");
  assert.equal(legacyLetters.journeyTrack, "stories");
  assert.equal(AtlasCore.parseHashRoute("#/lineage/E66", opts).view, "phien-hieu");
  assert.equal(AtlasCore.parseHashRoute("#/lineage/E66", opts).selectedUnitCode, "E66");
  const legacyCompare = AtlasCore.parseHashRoute("#/compare", opts);
  assert.equal(legacyCompare.view, "ban-do");
  assert.equal(legacyCompare.battleSubTab, "sources");
});

test("parseHashRoute() & buildHashFromState() round-trip URLSearchParams cleanly and clamp invalid numbers", () => {
  const parsed = AtlasCore.parseHashRoute(
    "#/liet-si?q=Qu%E1%BA%A3ng+Nam&page=3&sort=name&dir=desc&cat=families&mode=cards"
  );
  assert.equal(parsed.view, "liet-si");
  assert.equal(parsed.q, "Quảng Nam");
  assert.equal(parsed.page, 3);
  assert.equal(parsed.sortKey, "name");
  assert.equal(parsed.sortDir, "desc");
  assert.equal(parsed.cat, "families");
  assert.equal(parsed.mode, "cards");

  const rebuilt = AtlasCore.buildHashFromState({
    activeMainView: "liet-si",
    searchQuery: "Quảng Nam",
    martyrPage: 3,
    martyrShowAll: false,
    martyrSortKey: "name",
    martyrSortDir: "desc",
    martyrListFilter: "families",
    martyrFamilyFilter: "ALL",
    martyrUnitFilter: "ALL",
    martyrCemeteryFilter: "ALL",
    martyrAwardFilter: "ALL",
    martyrProvinceFilter: "ALL",
    martyrDisplayMode: "cards"
  });
  const reparsed = AtlasCore.parseHashRoute(rebuilt);
  assert.equal(reparsed.q, "Quảng Nam");
  assert.equal(reparsed.page, 3);
  assert.equal(reparsed.sortKey, "name");
  assert.equal(reparsed.sortDir, "desc");
  assert.equal(reparsed.cat, "families");
  assert.equal(reparsed.mode, "cards");

  // Clamping invalid page/stop numbers
  assert.equal(AtlasCore.parseHashRoute("#/liet-si?page=0").page, 1);
  assert.equal(AtlasCore.parseHashRoute("#/liet-si?page=abc").page, 1);
  assert.equal(AtlasCore.parseHashRoute("#/hanh-trinh?stop=-5").journeyStopIndex, 0);

  // Journey media round-trip
  const mediaHash = AtlasCore.buildHashFromState({
    activeMainView: "hanh-trinh",
    journeyTrack: "media",
    mediaHubTab: "videos",
    mediaHubRegion: "quang-nam-da-nang"
  });
  assert.equal(mediaHash, "#/hanh-trinh?track=media&mediaTab=videos&mediaReg=quang-nam-da-nang");
  const parsedMedia = AtlasCore.parseHashRoute(mediaHash);
  assert.equal(parsedMedia.journeyTrack, "media");
  assert.equal(parsedMedia.mediaHubTab, "videos");
  assert.equal(parsedMedia.mediaHubRegion, "quang-nam-da-nang");
});

test("paginateAndSortMartyrs() sorts across ALL 261 records BEFORE slicing 25/page (regression guard)", () => {
  const flat = [];
  db.battles.forEach((b) => {
    (b.martyrs || []).forEach((m) => {
      flat.push({ ...m, battleId: b.id, battleName: b.name });
    });
  });
  assert.equal(flat.length, 261);

  const page1Asc = AtlasCore.paginateAndSortMartyrs(flat, {
    sortKey: "death",
    sortDir: "asc",
    page: 1,
    pageSize: 25
  });
  const page11Asc = AtlasCore.paginateAndSortMartyrs(flat, {
    sortKey: "death",
    sortDir: "asc",
    page: 11,
    pageSize: 25
  });
  const page1Desc = AtlasCore.paginateAndSortMartyrs(flat, {
    sortKey: "death",
    sortDir: "desc",
    page: 1,
    pageSize: 25
  });

  assert.equal(page1Asc.totalPages, 11);
  assert.equal(page1Asc.items.length, 25);
  assert.equal(page11Asc.items.length, 11);
  assert.equal(page1Asc.startIndex, 1);
  assert.equal(page1Asc.endIndex, 25);
  assert.equal(page11Asc.startIndex, 251);
  assert.equal(page11Asc.endIndex, 261);

  // Earliest dated martyr on page 1 asc must precede latest dated martyr on page 1 desc
  const firstAscYear = Number(String(page1Asc.items[0].deathDate || "9999").slice(0, 4));
  const firstDescDated = page1Desc.items.find((m) => m.deathDate && /^\d{4}/.test(m.deathDate));
  const firstDescYear = Number(String(firstDescDated.deathDate).slice(0, 4));
  assert.ok(firstAscYear < firstDescYear, `Expected ${firstAscYear} < ${firstDescYear}`);

  // Page clamping & showAll toggle
  const clamped = AtlasCore.paginateAndSortMartyrs(flat, { page: 999, pageSize: 25 });
  assert.equal(clamped.page, 11);
  const allShown = AtlasCore.paginateAndSortMartyrs(flat, { showAll: true, pageSize: 25 });
  assert.equal(allShown.items.length, 261);
  assert.equal(allShown.totalPages, 1);
});

test("safeStorageGet/Set catch private-browsing SecurityError without throwing", () => {
  const brokenStorage = {
    getItem() {
      throw new Error("SecurityError");
    },
    setItem() {
      throw new Error("QuotaExceededError");
    }
  };
  assert.equal(AtlasCore.safeStorageGet(brokenStorage, "kvn-expert", "0"), "0");
  assert.equal(AtlasCore.safeStorageSet(brokenStorage, "kvn-expert", "1"), false);
});

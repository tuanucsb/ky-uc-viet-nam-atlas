#!/usr/bin/env bash
set -euo pipefail

export PATH="$HOME/.nvm/versions/node/v22.22.1/bin:$PATH"
B="$HOME/.claude/skills/gstack/browse/dist/browse"
BASE_URL="${1:-http://127.0.0.1:8090}"
CACHE_BUST="v2_$(date +%s)"
OUT_DIR="/private/tmp/vw-v2-verify"
mkdir -p "$OUT_DIR"

if [ ! -x "$B" ]; then
  echo "ERROR: headless browse binary not found at $B" >&2
  exit 1
fi

echo "==> Verifying Ký Ức Việt Nam Atlas v2 on $BASE_URL (cache bust: $CACHE_BUST)"

# 1. Desktop 1440x900 Light default (Trang chủ)
"$B" viewport 1440x900
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/"
"$B" wait --load
"$B" console --errors
"$B" screenshot "$OUT_DIR/desktop-home-light.png"

HOME_CHECK=$("$B" js '(() => {
  const isDark = document.documentElement.classList.contains("dark-theme");
  const headerH = Math.round(document.getElementById("app-bar").getBoundingClientRect().height);
  const headerSearchVisible = getComputedStyle(document.getElementById("app-search")).display !== "none";
  const spineCount = document.querySelectorAll(".home-spine-item").length;
  const doorsCount = document.querySelectorAll(".home-door-item").length;
  const homeInput = document.getElementById("home-search-input");
  const homeLabel = homeInput && document.querySelector(`label[for="${homeInput.id}"]`);
  const tabs = [...document.querySelectorAll("#view-tabs .app-tab")].map(b => b.textContent.trim());
  const hOverflow = document.documentElement.scrollWidth > window.innerWidth + 1;
  return JSON.stringify({ isDark, headerH, headerSearchVisible, spineCount, doorsCount, hasHomeLabel: Boolean(homeLabel), tabs, hOverflow });
})()')
echo "HOME_CHECK: $HOME_CHECK"

# Expand Stage 3 inline on Home
"$B" click 'button.home-spine-trigger[data-stage-id="P3_1965_1968"]'
"$B" screenshot "$OUT_DIR/desktop-home-stage3-open.png"

# 2. Desktop 1440x900 Map Workspace (#/ban-do)
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/ban-do"
"$B" wait --load
"$B" screenshot "$OUT_DIR/desktop-map-light.png"

MAP_CHECK=$("$B" js '(() => {
  const colH = Math.round(document.getElementById("map-col").getBoundingClientRect().height);
  const panelH = Math.round(document.getElementById("map-panel").getBoundingClientRect().height);
  const diff = Math.abs(colH - panelH);
  const pillsWrap = getComputedStyle(document.getElementById("period-filter-pills")).flexWrap;
  const hOverflow = document.documentElement.scrollWidth > window.innerWidth + 1;
  return JSON.stringify({ colH, panelH, diff, pillsWrap, hOverflow });
})()')
echo "MAP_CHECK: $MAP_CHECK"

# 3. Desktop 1440x900 Hành trình (#/hanh-trinh) + all 3 tracks
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/hanh-trinh"
"$B" wait --load
"$B" screenshot "$OUT_DIR/desktop-journey-stops.png"
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/hanh-trinh?track=stories"
"$B" wait --load
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/hanh-trinh?track=media"
"$B" wait --load
MEDIA_CHECK=$("$B" js '(() => {
  const cards = document.querySelectorAll("#multimedia-hub-body .si-media-card").length;
  const heading = document.getElementById("multimedia-hub-heading")?.textContent?.trim() || "";
  return JSON.stringify({ mapCardsRendered: cards, heading });
})()')
echo "MEDIA_CHECK: $MEDIA_CHECK"

# 4. Desktop 1440x900 Liệt sĩ pagination, Honesty Rules, Đối chiếu nguồn, & Back-button restore
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/liet-si?page=2"
"$B" wait --load
"$B" screenshot "$OUT_DIR/desktop-lietsi-page2.png"

LIETSI_CHECK=$("$B" js '(() => {
  const rows = document.querySelectorAll("#all-martyrs-tbody tr.martyr-row").length;
  const pager = document.getElementById("martyrs-pagination-top")?.textContent?.trim() || "";
  const expertOff = !document.body.classList.contains("expert");
  const csvHiddenWhenOff = getComputedStyle(document.querySelector("#view-liet-si a[download$=\".csv\"]")).display === "none";
  const honestyVisible = document.getElementById("all-martyrs-tbody").textContent.includes("Hồ sơ chính thức");
  const unlabeled = [...document.querySelectorAll("input, select")].filter(el => {
    const id = el.id;
    return !id || !document.querySelector(`label[for="${id}"]`);
  }).map(el => el.id || el.name || el.tagName);
  return JSON.stringify({ rows, pager, expertOff, csvHiddenWhenOff, honestyVisible, unlabeled });
})()')
echo "LIETSI_CHECK: $LIETSI_CHECK"

# Open a martyr link from page 2 and close dialog -> verify page=2 preserved
"$B" click '#all-martyrs-tbody tr.martyr-row:first-child a.row-link'
"$B" wait --load
DIALOG_OPEN=$("$B" js 'document.getElementById("martyr-dialog").open')
"$B" js 'document.getElementById("martyr-dialog").close()'
sleep 0.3
AFTER_CLOSE_HASH=$("$B" js 'window.location.hash')
echo "DIALOG_RESTORE_CHECK: open=$DIALOG_OPEN after_close_hash=$AFTER_CLOSE_HASH"

# 5. Desktop 1440x900 500-Day Hub (#/500-ngay-dem) — verify 21 gia đình & 3x2 grid & 0 blank boxes
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/500-ngay-dem"
"$B" wait --load
"$B" screenshot "$OUT_DIR/desktop-500-day.png"
HUB500_CHECK=$("$B" js '(() => {
  const txt = document.getElementById("hanh-trinh-tro-ve-body")?.textContent || "";
  const has21Families = txt.includes("21 gia đình");
  const has0Families = /(?:^|\D)0 gia đình/.test(txt);
  const pillarCols = getComputedStyle(document.querySelector(".htv-pillar-grid")).gridTemplateColumns.split(" ").length;
  const hasContentVisibilityAuto = [...document.querySelectorAll("*")].some(el => getComputedStyle(el).contentVisibility === "auto");
  return JSON.stringify({ has21Families, has0Families, pillarCols, hasContentVisibilityAuto });
})()')
echo "HUB500_CHECK: $HUB500_CHECK"

# 6. Toggle Dark Mode + Đối chiếu nguồn on Desktop Home
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/"
"$B" wait --load
"$B" click '#theme-toggle-btn'
"$B" click '#expert-mode-switch'
"$B" screenshot "$OUT_DIR/desktop-home-dark-expert.png"
DARK_EXPERT_CHECK=$("$B" js 'JSON.stringify({ dark: document.documentElement.classList.contains("dark-theme"), expert: document.body.classList.contains("expert"), stripVisible: !document.getElementById("expert-status-strip").classList.contains("hidden") })')
echo "DARK_EXPERT_CHECK: $DARK_EXPERT_CHECK"
# Reset back to Light + default mode
"$B" click '#theme-toggle-btn'
"$B" click '#expert-mode-switch'

# 7. Tablet 768x1024 header check
"$B" viewport 768x1024
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/ban-do"
"$B" wait --load
TABLET_CHECK=$("$B" js 'JSON.stringify({ headerH: Math.round(document.getElementById("app-bar").getBoundingClientRect().height), hOverflow: document.documentElement.scrollWidth > window.innerWidth + 1 })')
echo "TABLET_CHECK: $TABLET_CHECK"

# 8. Mobile 375x812 checks across Home, Map, Journey, Liệt sĩ
"$B" viewport 375x812
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/"
"$B" wait --load
"$B" screenshot "$OUT_DIR/mobile-home-light.png"
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/ban-do"
"$B" wait --load
"$B" screenshot "$OUT_DIR/mobile-map-light.png"
MOBILE_MAP_CHECK=$("$B" js '(() => {
  const focusBarH = Math.round(document.getElementById("map-focus-bar").getBoundingClientRect().height);
  const filterRowVisible = getComputedStyle(document.getElementById("filter-row")).display !== "none";
  const tabsRowH = Math.round(document.getElementById("tabs-row").getBoundingClientRect().height);
  const hOverflow = document.documentElement.scrollWidth > window.innerWidth + 1;
  return JSON.stringify({ focusBarH, filterRowVisible, tabsRowH, hOverflow });
})()')
echo "MOBILE_MAP_CHECK: $MOBILE_MAP_CHECK"

"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/liet-si"
"$B" wait --load
"$B" screenshot "$OUT_DIR/mobile-lietsi-light.png"
MOBILE_LIETSI_CHECK=$("$B" js 'JSON.stringify({ scrollHeight: document.documentElement.scrollHeight, rows: document.querySelectorAll("#all-martyrs-tbody tr.martyr-row").length, hOverflow: document.documentElement.scrollWidth > window.innerWidth + 1 })')
echo "MOBILE_LIETSI_CHECK: $MOBILE_LIETSI_CHECK"

# 9. Legacy hash redirect smoke check
"$B" goto "${BASE_URL}/?r=${CACHE_BUST}#/letters"
"$B" wait --load
LEGACY_LETTERS_HASH=$("$B" js 'window.location.hash')
echo "LEGACY_LETTERS_HASH: $LEGACY_LETTERS_HASH"

ERRORS=$("$B" console --errors || true)
echo "CONSOLE_ERRORS: ${ERRORS:-NONE}"

# Assert all critical invariants via Node one-liner
node -e '
const home = JSON.parse(process.argv[1]);
const map = JSON.parse(process.argv[2]);
const lietsi = JSON.parse(process.argv[3]);
const hub500 = JSON.parse(process.argv[4]);
const darkExp = JSON.parse(process.argv[5]);
const tablet = JSON.parse(process.argv[6]);
const mobMap = JSON.parse(process.argv[7]);
const mobLs = JSON.parse(process.argv[8]);
const afterClose = process.argv[9];
const legacyLetters = process.argv[10];

const errs = [];
if (home.isDark !== false) errs.push("Expected Light default on first load");
if (home.headerH > 68) errs.push("Desktop headerH=" + home.headerH + " > 68");
if (home.headerSearchVisible !== false) errs.push("Header search must be hidden on Home");
if (home.spineCount !== 5) errs.push("Expected 5 spine stages, got " + home.spineCount);
if (home.doorsCount !== 4) errs.push("Expected 4 doors, got " + home.doorsCount);
if (!home.hasHomeLabel) errs.push("Home search missing visible label");
if (home.hOverflow) errs.push("Horizontal overflow on desktop Home");
if (map.diff >= 40) errs.push("Desktop map height delta=" + map.diff + " >= 40");
if (map.hOverflow) errs.push("Horizontal overflow on desktop Map");
if (lietsi.rows !== 25) errs.push("Expected 25 rows/page on Liệt sĩ, got " + lietsi.rows);
if (!lietsi.csvHiddenWhenOff) errs.push("Raw CSV export should be hidden when Đối chiếu nguồn is OFF");
if (!lietsi.honestyVisible) errs.push("Honesty rules must stay visible when Đối chiếu nguồn is OFF");
if (lietsi.unlabeled.length > 0) errs.push("Unlabeled inputs/selects: " + lietsi.unlabeled.join(","));
if (!afterClose.includes("page=2")) errs.push("Dialog close lost page=2: " + afterClose);
if (!hub500.has21Families || hub500.has0Families) errs.push("500-Day Hub family count bug");
if (hub500.pillarCols !== 3) errs.push("Expected 3x2 Hợp phần grid, got cols=" + hub500.pillarCols);
if (hub500.hasContentVisibilityAuto) errs.push("Found leftover content-visibility: auto");
if (!darkExp.dark || !darkExp.expert || !darkExp.stripVisible) errs.push("Dark/Expert toggle failed");
if (tablet.headerH > 68 || tablet.hOverflow) errs.push("Tablet header failed: " + JSON.stringify(tablet));
if (mobMap.focusBarH > 58 || mobMap.filterRowVisible || mobMap.tabsRowH > 52 || mobMap.hOverflow) errs.push("Mobile map chrome failed: " + JSON.stringify(mobMap));
if (mobLs.scrollHeight >= 4500 || mobLs.rows !== 25 || mobLs.hOverflow) errs.push("Mobile Liệt sĩ height/overflow failed: " + JSON.stringify(mobLs));
if (!legacyLetters.includes("hanh-trinh") || !legacyLetters.includes("stories")) errs.push("Legacy #/letters redirect failed: " + legacyLetters);

if (errs.length) {
  console.error("VERIFICATION FAILED:\n - " + errs.join("\n - "));
  process.exit(1);
}
console.log("ALL V2 BROWSER ASSERTIONS PASSED!");
' "$HOME_CHECK" "$MAP_CHECK" "$LIETSI_CHECK" "$HUB500_CHECK" "$DARK_EXPERT_CHECK" "$TABLET_CHECK" "$MOBILE_MAP_CHECK" "$MOBILE_LIETSI_CHECK" "$AFTER_CLOSE_HASH" "$LEGACY_LETTERS_HASH"

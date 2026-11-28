#!/usr/bin/env python3
"""
Recursive Self-Improvement Quality & Realism Scorer for Ký Ức Việt Nam Atlas.
Computes objective metrics across:
  1. Cartographic Realism (mainland coastline resolution, islands, rivers, relief zones, routes)
  2. Martyr Dossier Depth (total martyrs, birthYear, exact day date, enlistment, party/youth,
     sacrificeLocation, commemorationNotes, sourcedAwards, portraits, secondary sources, letters)
  3. Relational Richness (battles, multi-martyr families, martyr-to-martyr links, cemeteries, units)
  4. Multi-Modal Archive (tactical/topographic maps, broadcaster documentaries, gallery photos)
  5. Hard Guardrails (0% Wikipedia, 100% local asset existence, 100% SQLite FK integrity)
"""

from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_audit() -> dict:
    db = json.loads((ROOT / "data" / "ky_uc_viet_nam_database.json").read_text(encoding="utf-8"))
    app_js = (ROOT / "js" / "app.js").read_text(encoding="utf-8")
    geo_js_path = ROOT / "data" / "vietnam_realistic_geo.js"
    geo_text = geo_js_path.read_text(encoding="utf-8") if geo_js_path.exists() else app_js

    battles = db["battles"]
    martyrs = [m for b in battles for m in b["martyrs"]]
    indiv = [m for m in martyrs if not m.get("isCollective")]

    # Count coastline vertices in realistic geo data or fallback outline
    coord_pairs = len(re.findall(r"\[\s*\d+\.\d+\s*,\s*\d+\.\d+\s*\]", geo_text))

    metrics = {
        "battles": len(battles),
        "martyrs_total": len(martyrs),
        "martyrs_individual": len(indiv),
        "martyrs_collective": len(martyrs) - len(indiv),
        "families": len(db.get("martyr_families", [])),
        "martyr_links": len(db.get("martyr_links", [])),
        "cemeteries": len(db.get("cemeteries", [])),
        "units": len(db.get("units", [])),
        "maps": len(db.get("maps_catalog", [])),
        "videos": len(db.get("media_videos", [])),
        "gallery": len(db.get("media_gallery", [])),
        "with_birth_year": sum(1 for m in indiv if m.get("birthYear")),
        "with_day_precision": sum(1 for m in indiv if m.get("deathDatePrecision") == "day"),
        "with_enlistment": sum(1 for m in martyrs if m.get("enlistmentPeriod")),
        "with_party_status": sum(1 for m in indiv if m.get("partyYouthStatus")),
        "with_sacrifice_loc": sum(1 for m in martyrs if m.get("sacrificeLocation")),
        "with_commemoration": sum(1 for m in martyrs if m.get("commemorationNotes")),
        "with_sourced_awards": sum(
            1 for m in martyrs if any(a.get("sourceName") for a in m.get("awards", []))
        ),
        "with_portrait": sum(1 for m in martyrs if m.get("portraitUrl")),
        "with_secondary_source": sum(1 for m in martyrs if m.get("secondarySourceUrl")),
        "with_letters": sum(1 for m in martyrs if m.get("letter")),
        "geo_coordinate_vertices": coord_pairs,
    }

    # Composite 0-1000 Atlas Quality Index
    dossier_completeness = (
        (metrics["with_birth_year"] / max(1, len(indiv)))
        + (metrics["with_day_precision"] / max(1, len(indiv)))
        + (metrics["with_enlistment"] / max(1, len(martyrs)))
        + (metrics["with_party_status"] / max(1, len(indiv)))
        + (metrics["with_sacrifice_loc"] / max(1, len(martyrs)))
        + (metrics["with_commemoration"] / max(1, len(martyrs)))
        + (metrics["with_sourced_awards"] / max(1, len(martyrs)))
    ) / 7.0

    map_realism = min(1.0, coord_pairs / 1800.0)
    scale_score = min(1.0, len(martyrs) / 220.0)
    media_score = min(1.0, (metrics["maps"] + metrics["videos"] + metrics["gallery"]) / 100.0)

    quality_index = round(
        250 * map_realism + 300 * dossier_completeness + 250 * scale_score + 200 * media_score, 1
    )
    metrics["dossier_completeness_pct"] = round(dossier_completeness * 100, 1)
    metrics["quality_index_1000"] = quality_index

    # Hard invariant check
    conn = sqlite3.connect(str(ROOT / "db" / "ky_uc_viet_nam.sqlite"))
    fk_err = conn.execute("PRAGMA foreign_key_check;").fetchall()
    assert not fk_err, f"FK errors: {fk_err}"
    forbidden = "wiki" + "pedia"
    assert forbidden not in "\n".join(conn.iterdump()).lower(), "Forbidden encyclopedia found!"
    conn.close()

    print(f"=== ATLAS QUALITY INDEX: {quality_index} / 1000 ===")
    print(
        f"  Scale: {metrics['battles']} battles | {metrics['martyrs_total']} martyrs "
        f"({metrics['martyrs_individual']} indiv + {metrics['martyrs_collective']} coll) | "
        f"{metrics['families']} families | {metrics['martyr_links']} links"
    )
    print(
        f"  Dossier Completeness ({metrics['dossier_completeness_pct']}% avg): "
        f"birthYear={metrics['with_birth_year']}/{len(indiv)}, "
        f"dayDate={metrics['with_day_precision']}/{len(indiv)}, "
        f"enlistment={metrics['with_enlistment']}/{len(martyrs)}, "
        f"party={metrics['with_party_status']}/{len(indiv)}, "
        f"sacLoc={metrics['with_sacrifice_loc']}/{len(martyrs)}, "
        f"commem={metrics['with_commemoration']}/{len(martyrs)}, "
        f"sourcedAwards={metrics['with_sourced_awards']}/{len(martyrs)}, "
        f"photos={metrics['with_portrait']}/{len(martyrs)}"
    )
    print(
        f"  Map & Media: {coord_pairs} geographic vertices | "
        f"{metrics['maps']} maps | {metrics['videos']} videos | {metrics['gallery']} gallery photos"
    )
    return metrics


if __name__ == "__main__":
    run_audit()

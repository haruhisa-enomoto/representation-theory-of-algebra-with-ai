"""Build the standalone HTML presentation from the certified rank-four data."""

from datetime import datetime
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.g_fan_geometry import canonical, coordinate_subfan


def main():
    data = ROOT / "data/g-fan-classification"
    raw = (data / "rank-four-classification.json").read_bytes()
    catalog = json.loads(raw)
    certificates = json.loads((data / "rank-four-silting-certificates.json").read_text())
    assert certificates["catalog_sha256"] == hashlib.sha256(raw).hexdigest()
    assert len(catalog["classes"]) == 395
    products = json.loads((data / "rank-four-products.json").read_text())
    source_classes = {}
    for row in products["rank_three_fans"]:
        fan = tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))
        source_classes[canonical(fan)] = row["source_table_number"]

    @lru_cache(None)
    def source_number(fan):
        return source_classes[canonical(fan)]

    corners = {}
    for row in catalog["classes"]:
        transform = row["algebra_to_representative"]
        rays = []
        for w in row["rays"]:
            v = [0] * 4
            for i, j in enumerate(transform["permutation"]):
                v[j] = transform["sign"] * w[i]
            rays.append(tuple(v))
        fan = tuple(rays), tuple(map(tuple, row["maximal_cones"]))
        corners[row["number"]] = []
        for omitted in range(4):
            keep = tuple(i for i in range(4) if i != omitted)
            corner = coordinate_subfan(fan, keep)
            corners[row["number"]].append({"source": source_number(corner),
                "rays": corner[0], "cones": corner[1], "keep": keep})

    note_dir = ROOT / "threads/g-fan-classification/notes"
    evidence = {}
    for name in ["2026-09-06-125954-shorter-rank-four-proof.md",
                 "2026-09-06-113456-classification-of-convex-rank-four-g-fans.md"]:
        evidence[name] = (note_dir / name).read_text()
    for name in ["rank-four-classification.md", "rank-four-silting-certificates.md",
                 "rank-four-completion-frontier.md"]:
        evidence[name] = (ROOT / "results/g-fan-classification" / name).read_text()
    payload = {"catalog": catalog, "corners": corners,
               "witnesses": {r["number"]: r for r in certificates["connected_string_witnesses"]},
               "verification": certificates["totals"], "evidence": evidence,
               "built": datetime.now().astimezone().isoformat()}
    assets = Path(__file__).with_name("html")
    html = (assets / "index.html").read_text()
    html = html.replace("/* EMBED_CSS */", (assets / "style.css").read_text())
    html = html.replace("/* EMBED_APP */", (assets / "app.js").read_text())
    html = html.replace("__EMBED_DATA__", json.dumps(payload, ensure_ascii=False,
        separators=(",", ":")).replace("<", "\\u003c"))
    out = ROOT / "results/g-fan-classification/rank-four-explorer.html"
    out.write_text(html)
    print(f"Built {out}: {out.stat().st_size:,} bytes; 395 classes, 1,580 corners.")


if __name__ == "__main__":
    main()

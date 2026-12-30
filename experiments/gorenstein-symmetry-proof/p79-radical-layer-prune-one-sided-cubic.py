#!/usr/bin/env python3
"""P-79: radical-layer finitistic-dimension prune on P-76 targets."""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
from collections import Counter
from importlib.metadata import version
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P77 = load("p77_repeat", "p77-repeat-certificates-one-sided-cubic.py")
LAYER = load("p72_layer", "p72-radical-layer-prune.py")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--repeats", type=Path, required=True)
    parser.add_argument("--bound", type=int, default=6)
    parser.add_argument("--dimension-cap", type=int, default=120)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    source = json.loads(arguments.input.read_text())
    repeat_data = json.loads(arguments.repeats.read_text())
    already_closed = {
        int(row["input_row"])
        for row in repeat_data["rows"]
        if row["verdict"] == "repeat"
    }
    counts = Counter()
    rows = []
    for index, row in enumerate(source["rows"]):
        if index in already_closed:
            counts["skipped_repeat_certified"] += 1
            continue
        algebra = P77.rebuild(row)
        if row["cartan_profile"] == "right-infinite-only":
            report = LAYER.layer_report(
                algebra.opposite(), arguments.bound, arguments.dimension_cap
            )
            relevant_side = "A^op: finite findim would force id_left finite => id_right finite"
        elif row["cartan_profile"] == "left-infinite-only":
            report = LAYER.layer_report(
                algebra, arguments.bound, arguments.dimension_cap
            )
            relevant_side = "A: finite findim would force id_right finite => id_left finite"
        else:
            raise ValueError(row["cartan_profile"])
        closes = report["at_most_three_infinite"]
        counts["tested"] += 1
        counts["closes_gsc_by_contrapositive"] += int(closes)
        rows.append(
            {
                "input_row": index,
                "quiver": row["quiver"],
                "dimension": row["dimension"],
                "cartan_profile": row["cartan_profile"],
                "cartan": row["cartan"],
                "relevant_side": relevant_side,
                "closes_gsc_by_contrapositive": closes,
                "radical_layer_report": report,
            }
        )

    payload = {
        "schema_version": 1,
        "engine": {
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "scope": {
            "field": "GF(2)",
            "source": str(arguments.input),
            "repeat_certificates": str(arguments.repeats),
            "test": "certificate C10 plus the opposite Cartan-infinite certificate",
            "bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
        },
        "counts": dict(counts),
        "rows": rows,
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(dict(counts), indent=2))
    print(f"wrote {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

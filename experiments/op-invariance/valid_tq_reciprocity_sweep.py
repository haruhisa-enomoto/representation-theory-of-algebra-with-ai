"""Mesh reciprocity on VALID translation quivers, stratified by IT A-D.

Sharpened follow-up to `mesh_pivot_reciprocity_sweep.py`: that sweep's
reciprocity failures all violated translation incidence (they were not
valid valued translation quivers in the sense of [IT2] Definition 1.7).
This experiment samples only VALID translation quivers (validated by
`it_abcd_battery.validate_valued_translation_quiver`), computes the mesh
matrix `K`, sets `H = K^{-1}` (unimodular in every sample), and compares
the graded numerical families `Q_num(H)` vs `Q_num(H^T)` exhaustively,
stratifying by the full Igusa-Todorov numerical realizability test A-D
and by Hom-likeness of `H`.

Structural identity: `H^T = (K^T)^{-1}` and `K^T` is the mesh matrix of
the REVERSED translation quiver (translation incidence makes the tau-part
transpose correctly), so the tested statement is reversal-invariance of
the graded numerical family at Definition-1.7 generality.

Run at repository root:

    uv run python experiments/op-invariance/valid_tq_reciprocity_sweep.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
sys.path.insert(0, str(ROOT / "experiments/op-invariance"))

from it_abcd_battery import (  # noqa: E402
    it_abcd_ok,
    validate_valued_translation_quiver,
)
import mesh_pivot_reciprocity_sweep as base  # noqa: E402

OUT_JSON = ROOT / "data/op-invariance/valid_tq_reciprocity_sweep.json"
OUT_MD = ROOT / "results/op-invariance/valid_tq_reciprocity_sweep.md"
COMMAND = (
    "uv run python experiments/op-invariance/valid_tq_reciprocity_sweep.py"
)
CONVENTIONS = (
    "valid valued translation quivers per [IT2] Definition 1.7 "
    "(validator from it_abcd_battery), knitted generator and exact "
    "rational Q_num/S_num from mesh_pivot_reciprocity_sweep; H = K^{-1}; "
    "strata by full IT A-D and Hom-likeness; reciprocity = equality of "
    "the two size generating functions; exhaustive over all subsets"
)

SEED = 424242
SWEEP_SMALL = 600
SWEEP_LARGE = 60


def main() -> None:
    rng = random.Random(SEED)
    strata = Counter()
    failures = []
    seen = set()
    count_small = 0
    count_large = 0

    def process(tq):
        r = base.analyze_tq(tq)
        if r["status"] != "ok":
            strata[("nonunimodular",)] += 1
            return
        abcd, _ = it_abcd_ok(tq)
        strata[(bool(abcd), r["hom_like"], r["reciprocity"])] += 1
        if not r["reciprocity"]:
            failures.append(
                {
                    "tq": {
                        "n": tq["n"],
                        "arrows": tq["arrows"],
                        "tau": {str(a): b for a, b in tq["tau"].items()},
                    },
                    "it_abcd": bool(abcd),
                    **r,
                }
            )

    while count_small < SWEEP_SMALL:
        tq = base.knit_random(rng, cap=8, max_mult=1)
        if tq["n"] < 3:
            continue
        ok, _ = validate_valued_translation_quiver(tq)
        if not ok:
            continue
        sig = (
            tq["n"],
            tuple(sorted(tq["arrows"])),
            tuple(sorted(tq["tau"].items())),
        )
        if sig in seen:
            continue
        seen.add(sig)
        process(tq)
        count_small += 1
    while count_large < SWEEP_LARGE:
        tq = base.knit_random(rng, cap=11, max_mult=1)
        if tq["n"] < 9:
            continue
        ok, _ = validate_valued_translation_quiver(tq)
        if not ok:
            continue
        sig = (
            tq["n"],
            tuple(sorted(tq["arrows"])),
            tuple(sorted(tq["tau"].items())),
        )
        if sig in seen:
            continue
        seen.add(sig)
        process(tq)
        count_large += 1

    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/valid_tq_reciprocity_sweep.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "seed": SEED,
        "counts": {
            "small": count_small,
            "large": count_large,
            "strata (IT-ABCD, hom-like, reciprocity)": {
                str(k): v for k, v in sorted(strata.items(), key=str)
            },
        },
        "failures": failures,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Valid-translation-quiver mesh reciprocity sweep",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        f"Specimens: {count_small} (cap 8) + {count_large} (cap 11), all "
        "valid Definition-1.7 translation quivers.",
        "",
        "| IT A-D | Hom-like H | reciprocity | count |",
        "|---|---|---|---:|",
    ]
    for k, v in sorted(strata.items(), key=str):
        if len(k) == 1:
            lines.append(f"| — | — | {k[0]} | {v} |")
        else:
            lines.append(f"| {k[0]} | {k[1]} | {k[2]} | {v} |")
    lines.append("")
    lines.append(f"Reciprocity failures: {len(failures)} (data in JSON)")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(
        f"strata={dict(strata)} failures={len(failures)}"
    )
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
